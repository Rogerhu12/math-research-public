"""Change the true initial surface and hard-cap velocity, then test the resulting complete motion."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.spatial.transform import Rotation
from scipy.sparse.linalg import lsmr

import r939_prescribe_only_the_pole_separation_and_eliminate_interior_velocities_for_two_freely_moving_spindle_caps as polar

path, lib, tr = polar.path, polar.lib, polar.tr


def arrays(filepath):
    with np.load(filepath) as table:
        return {name: table[name] for name in table.files}


def budget_basis(body, cfg):
    relative = body.Y0.copy()
    relative[0] -= np.array([2433437, -159725, -75724]) / 1048576
    mask = lib.patch.taper(lib.patch.square(relative),
                           cfg['design_flat']**2, cfg['design_stop']**2)
    return lib.mixed_basis(body.system.B, mask)


def field(basis, coefficients):
    controls = coefficients.reshape(3, -1).T
    return np.stack([matrix @ controls for matrix in basis])


def peak_control(coefficients):
    return float(np.linalg.norm(coefficients.reshape(3, -1), axis=0).max())


def whiten(jets):
    P = lib.cap.tangent(jets)
    return tr(np.linalg.inv(np.linalg.cholesky(tr(P) @ P)))


def directions(P, ids):
    a, b = P[ids, :, 0], P[ids, :, 1]
    return (a, b, (a+b)/np.sqrt(2), (a-b)/np.sqrt(2))


def component(P, ids, v):
    return np.einsum('nik,nk->ni', P[ids], v)


def differential(basis, ids, v):
    return lib.scale(basis[1][ids], v[:, 0]) + lib.scale(basis[2][ids], v[:, 1])


def solve_sparse(matrix, target, out, name, iterations):
    matrix = matrix.tocsr()
    sparse.save_npz(out/(name+'-matrix.npz'), matrix)
    np.save(out/(name+'-rhs.npy'), target)
    scale = np.maximum(np.sqrt(np.asarray(matrix.power(2).sum(axis=0)).ravel()), .025)
    sol = lsmr(matrix @ sparse.diags(1/scale), target, atol=8e-8, btol=8e-8,
               maxiter=iterations)
    return sol[0]/scale, dict(iterations=int(sol[2]), residual=float(sol[3]),
                                rows=matrix.shape[0], columns=matrix.shape[1])


class Design:
    def __init__(self, body, saved, cfg):
        self.body, self.saved, self.cfg = body, saved, cfg
        self.B = budget_basis(body, cfg)
        self.hard = body.columns(0, np.zeros(7), with_distance=True)
        self.ids = np.unique(np.linspace(0, len(body.system.s)-1, cfg['design_points']).astype(int))
        self.frames = np.unique(np.argmin(abs(saved['times'][:, None]
                                 -np.array([.25, .375, .5, .625, .75, .875, 1.])), axis=0))
        self.tangent = lib.cap.tangent

    def velocity(self, f, c):
        return np.tensordot(self.hard, np.r_[1., f], axes=(-1, 0)) + field(self.body.system.B, c)

    def scores(self, U, f, c):
        du = field(self.B, U)
        initial = self.body.Y0+du
        C = whiten(initial)
        P, W = self.tangent(initial)@C, self.tangent(self.velocity(f, c))@C
        d = tr(P)@W + tr(W)@P
        rate = np.linalg.eigvalsh(d)
        actual_k = float(abs(lib.md.core.prev.shape.principal(initial)[0]).max())
        vals = []
        for i in self.frames:
            Q = self.tangent(self.saved['jets'][i]+du)@C
            vals.append(np.linalg.eigvalsh(tr(Q)@Q)-1)
        vals = np.stack(vals)
        return dict(rate_rms=float(np.mean(rate**2)**.5), rate_peak=float(abs(rate).max()),
                    trajectory_rms=float(np.mean(vals**2)**.5),
                    trajectory_peak=float(abs(vals).max()), k0=actual_k)

    def cost(self, a):
        return (a['rate_rms']+.1*a['rate_peak']+.3*a['trajectory_rms']+
                .15*a['trajectory_peak']+1.6*max(0., a['k0']-self.cfg['design_ksoft']))

    def anchor_step(self, U, f, c, out, name):
        move = field(self.B, U)
        anchor = self.body.Y0+move
        P, W = self.tangent(anchor), self.tangent(self.velocity(f,c))
        ids = self.ids
        M, rhs = [], []
        for v in directions(whiten(anchor),ids):
            dB = differential(self.B,ids,v)
            w = component(W,ids,v)
            p = component(P,ids,v)
            M.append(lib.columns(dB, 2*w))
            rhs.append(-2*np.sum(p*w, axis=1))
            for it in self.frames:
                q = component(self.tangent(self.saved['jets'][it]+move),ids,v)
                mismatch = np.sum((q-p)*(q+p), axis=1)
                weight = self.cfg['design_secant_weight']*(1+4*np.minimum(abs(mismatch)/.2,1)**2)
                M.append(lib.columns(dB,2*(q-p)*weight[:,None]))
                rhs.append(-weight*mismatch)
        M.extend((.045*self.body.system.smooth,.075*sparse.eye(len(U),format='csr')))
        rhs.extend((-.045*(self.body.system.smooth@U),-.075*U))
        delta, stat = solve_sparse(sparse.vstack(M), np.concatenate(rhs), out, name, 280)
        radius = peak_control(delta)
        delta *= min(1., self.cfg['design_anchor_trust']/max(radius,1e-30))
        return delta, stat

    def speed_step(self, U, f, c, out, name):
        anchor = self.body.Y0+field(self.B,U)
        P = self.tangent(anchor)
        W = self.tangent(self.velocity(f,c))
        ids = self.ids
        blocks, rhs = [], []
        for v in directions(whiten(anchor), ids):
            p, w = component(P,ids,v), component(W,ids,v)
            dv = (self.hard[1,ids,:,1:]*v[:,0,None,None]+
                  self.hard[2,ids,:,1:]*v[:,1,None,None])
            H = 2*np.einsum('ni,nik->nk',p,dv)
            residual = 2*np.sum(p*w,axis=1)
            weight = 1+3*np.minimum(abs(residual)/.09,1)**2
            I = lib.columns(differential(self.body.system.B,ids,v), 2*p)
            B = sparse.hstack((I,sparse.csr_matrix(H)),format='csr')
            blocks.append(sparse.diags(weight)@B)
            rhs.append(-weight*residual)
        smooth = self.body.system.smooth
        blocks.append(sparse.hstack((.006*smooth,sparse.csr_matrix((smooth.shape[0],7)))))
        rhs.append(np.zeros(smooth.shape[0]))
        blocks.append(.01*sparse.eye(len(c)+7, format='csr'))
        rhs.append(np.zeros(len(c)+7))
        d,stat=solve_sparse(sparse.vstack(blocks),np.concatenate(rhs),out,name,340)
        d*=min(1.,.24/max(peak_control(d[:-7]),abs(d[-7:]).max(),1e-30))
        return d[-7:],d[:-7],stat

    def optimize(self, f, c, out, rep, save):
        U=np.zeros(self.body.system.D)
        rep['initial_design']=self.scores(U,f,c)
        for k in range(self.cfg['design_cycles']):
            for kind in ('initial_shape','cap_and_interior_velocity'):
                name=f'cycle-{k}-{kind}'
                if kind=='initial_shape':
                    du,info=self.anchor_step(U,f,c,out,name)
                    df,dc=np.zeros_like(f),np.zeros_like(c)
                else:
                    df,dc,info=self.speed_step(U,f,c,out,name)
                    du=np.zeros_like(U)
                before=self.scores(U,f,c)
                best=self.cost(before);winner=None
                row=dict(stage=name,system=info,before=before,trials=[])
                for a in (1.,.65,.35,.15,.06):
                    up,fp,cp=U+a*du,f+a*df,c+a*dc
                    if peak_control(up)>self.cfg['design_anchor_bound']:continue
                    max_ell=(self.body.g.end-self.body.cap.ell)*self.cfg['design_join_end']
                    if not self.body.cap.admissible(max_ell*fp,self.cfg['bend_gate']):continue
                    test=self.scores(up,fp,cp)
                    row['trials'].append(dict(amplitude=a,**test))
                    if self.cost(test)<best-1e-9 and test['k0']<=max(before['k0'],self.cfg['design_kmax'])+1e-8:
                        best=self.cost(test);winner=(a,up,fp,cp,test)
                if winner:
                    a,U,f,c,test=winner
                    row.update(accepted=a,after=test)
                else:row.update(accepted=0,after=before)
                rep['stages'].append(row)
                np.savez_compressed(out/'moving-initial-and-velocity.npz',anchor=U,cap=f,velocity=c)
                save()
                print('DESIGNED_INITIAL_AND_VELOCITY',json.dumps(dict(stage=name,accepted=row['accepted'],
                      anchor_bound=peak_control(U),**row['after'])),flush=True)
        return U,f,c


def clock_sample(t, clock, values):
    j=np.clip(np.searchsorted(clock,t,side='right')-1,0,len(clock)-2)
    v=(t-clock[j])/(clock[j+1]-clock[j]);q=v**3*(10-15*v+6*v*v)
    return (1-q)*values[j]+q*values[j+1]


def target(body, side, R, C, h):
    ids,nar,_,wh,ref=body.section[side]
    s,u=body.system.s,body.system.u
    Y=body.Y0[:,ids].copy();Y[0]-=body.cap.C[side]
    delta=body.cap.jet(side,h,s[ids[nar]],u[ids[nar]])-ref
    Y[:,nar]+=polar.multiply(wh,delta)
    Y=Y@R.T;Y[0]+=C
    return Y


def whole(body, saved, history, move, f, c, end):
    # A true normalized initial tangent branch meets the archived complete family through
    # the analytic cap parameter domains. Its cap positions are never interpolated as surfaces.
    for it,t in enumerate(saved['times']):
        t=float(t)
        if t>=end:
            yield saved['jets'][it]+move,saved['poles'][it],saved['pole_normals'][it]
            continue
        h=t/end
        q=h**3*(10+h*(-15+6*h))
        ell=body.g.distance(t);delta=ell-body.cap.ell
        pa=delta*f
        pb=clock_sample(t,history['clock'],history['pose'])
        if not body.cap.admissible(pa,body.cfg['bend_gate']):
            raise ValueError(f'initial velocity leaves regular cap collar before splicing at {t}')
        A,Ca,Na=body.raw(0,pa,ell)
        A=body.system.jets(A,delta*c)
        B,Cb=saved['jets'][it],saved['poles'][it]
        C=Ca.copy()
        direction=(1-q)*(Ca[1]-Ca[0])+q*(Cb[1]-Cb[0])
        if np.linalg.norm(direction)<.4*ell:raise ValueError('cap heading interpolation degenerates')
        C[1]=C[0]+ell*direction/np.linalg.norm(direction)
        Ra=Rotation.from_matrix(body.g.pose(0.,pa,ell)[1])
        Rb=Rotation.from_matrix(body.g.pose(t,pb,ell)[1])
        rel=(Rb*Ra.inv()).as_rotvec()
        if np.linalg.norm(rel)>2.5:raise ValueError('cap orientation leaves selected rotation chart')
        Rn=(Rotation.from_rotvec(q*rel)*Ra).as_matrix()
        N=Na.copy();N[1]=Rn@body.z['pole_normals'][0,1]
        Y=(1-q)*A+q*B
        for side,(ids,_,w,_,_) in enumerate(body.section):
            h0=body.cap.h[side]
            ar,br,r=(Ra.as_matrix(),Rb.as_matrix(),Rn) if side else (np.eye(3),)*3
            ta=target(body,side,ar,Ca[side],h0+pa[5+side])
            tb=target(body,side,br,Cb[side],h0+pb[5+side])
            ty=target(body,side,r,C[side],h0+(1-q)*pa[5+side]+q*pb[5+side])
            Y[:,ids]+=polar.multiply(w,ty-(1-q)*ta-q*tb)
        yield Y+move,C,N


def run(cfg,out):
    rep=dict(parent=47529311571,stages=[],layouts=[])
    def save(): (out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    save()
    cap=polar.CapData()
    cfg['deform_end']=min(cfg['deform_end'],cap.pole-cap.S*cap.inner-.012)
    files=[cfg['shoot_training']]+cfg['shoot_held']
    z=arrays(Path('pathworld')/files[0])
    g=polar.Gauges(z,cap,cfg); train=polar.Body(z,g,cfg)
    H=arrays('polarpath/free-polar-pose-path.npz')
    speed=arrays('polarpath/eight-polar-velocity-responses.npz')
    stored=arrays('polarpath/free-polar-initial-metric-0.npz')
    design=Design(train,stored,cfg)
    U,f,c=design.optimize(speed['chosen_velocity'][1:].copy(),
                          speed['chosen_interior_velocity'].copy(),out,rep,save)
    rep['protected_initial']=dict(center=[2433437,-159725,-75724],denominator=1048576,
          cutoff=cfg['design_stop'],max_control=peak_control(U),
          protected_radius=3.570956612,spare=3.570956612-cfg['design_stop']-peak_control(U))
    if rep['protected_initial']['spare']<=0:raise ValueError('protected initial diameter support exhausted')
    for j,filename in enumerate(files):
        body=train if j==0 else polar.Body(arrays(Path('pathworld')/filename),g,cfg)
        z=stored if j==0 else arrays(f'polarpath/free-polar-initial-metric-{j}.npz')
        if not all(np.array_equal(z[k],body.z[k]) for k in ('times','s','u')):
            raise ValueError('inconsistent recovered material layout')
        B=budget_basis(body,cfg);move=field(B,U)
        initial=body.Y0+move
        P=lib.cap.tangent(initial)
        body.system.G=tr(P)@P;body.system.C=whiten(initial)
        YY=[];CC=[];NN=[];rows=[]
        for t,(Y,C,N) in zip(z['times'],whole(body,z,H,move,f,c,cfg['design_join_end'])):
            row=body.system.summary(Y,C,N,True)
            rows.append(dict(time=float(t),pole_distance=float(np.linalg.norm(C[1]-C[0])),**row))
            YY.append(Y);CC.append(C);NN.append(N)
        stats={k:max(q[k] for q in rows) for k in ('e','k','ball')}
        hard=(cap.pole-abs(body.system.s))/cap.S<cap.inner-.004
        V=body.columns(0,np.zeros(7),True)
        W=np.tensordot(V,np.r_[1.,f],axes=(-1,0))+field(body.system.B,c)
        p=lib.cap.tangent(initial)@body.system.C;v=lib.cap.tangent(W)@body.system.C
        strain=np.linalg.eigvalsh(tr(p)@v+tr(v)@p)
        stats.update(initial_metric_error=rows[0]['e'],terminal_pole_distance=rows[-1]['pole_distance'],
            rate_rms=float(np.mean(strain**2)**.5),rate_peak=float(abs(strain).max()),
            hard_rate_peak=float(abs(strain[hard]).max()),hard_anchor_motion=float(abs(move[:,hard]).max()))
        rep['layouts'].append(dict(file=filename,statistics=stats,frames=rows))
        np.savez_compressed(out/f'designed-actual-spindle-film-{j}.npz',s=z['s'],u=z['u'],times=z['times'],
                 jets=np.stack(YY),poles=np.stack(CC),pole_normals=np.stack(NN),G=body.system.G,velocity=W)
        save();print('INITIAL_DESIGN_WHOLE_FILM',json.dumps(dict(layout=j,**stats)),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
