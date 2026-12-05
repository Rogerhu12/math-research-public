"""Continue the accepted quarter-normal world with three independent C2 Cartesian splines."""
import argparse
import json
from pathlib import Path

import clarabel
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline

from c9e73f4a_native_cartesian import Frame, ORDER
from c9e73f4a_native_exchange import original_grid
from c9e73f4a_normal_fit import AXIAL, CAP, METRIC, PHYSICAL, XYZ, digest, frozen, mesh, psd
from c9e73f4a_normal_schur import Carrier, apply_q, congruence, dot, symmetric_components

NORMAL = 'e13b74b83d58ed2ae11649369daf79a07f874239bd73e5f7eaacdc2b23393dac'
FILES = dict(source='step3.json', warm='shape4.json', collar='collar.json', state='wide-final.json',
             anchor='refined-final.json', frozen='frozen-reference.json', guide='mixed-guide.json',
             harmonic='guide.json', carrier='material-transport.json', metadata='state-model.json',
             axial='axial-local.npz', physical='physics-2.npz', xyz='state-2.npz')
KWALL, RWALL = 3.892038, 1.284622


def report(stage, **values):
    print(json.dumps(dict(stage=stage, **values), allow_nan=False), flush=True)


def restored_quarter(directory):
    g, chart, parent = frozen(argparse.Namespace(**{k: directory / v for k, v in FILES.items()}))
    path = directory / 'normal' / 'model' / 'direction.npz'
    if digest(path) != NORMAL:
        raise ValueError('wrong physical normal ancestor')
    with np.load(path, allow_pickle=False) as state:
        if tuple(str(state[k]) for k in ('parent','geometry','material','metric','cap_metric')) != (XYZ,PHYSICAL,AXIAL,METRIC,CAP):
            raise ValueError('inconsistent identity in quarter-normal ancestor')
        carrier = Carrier(state['carrier_knots'], state['carrier_coefficients'])
        profile = BSpline(state['scalar_knots'], state['scalar_coefficients'], 3, extrapolate=False)
    modes = 2*np.arange(profile.c.shape[1])

    def physical(t, u):
        X, W = parent(t, u)
        Y = [carrier.on_tensor_grid(t,u,*d) for d in ORDER]
        inside = (t >= profile.t[3]) & (t <= profile.t[-4])
        fields = []
        for a,b in ORDER:
            value = np.zeros((len(t),len(u)))
            value[inside] = profile(t[inside],a) @ (np.cos(u[:,None]*modes+b*np.pi/2)*modes**b).T
            fields.append(value)
        return apply_q(X,Y,fields,.25), W

    for t,u,reference in ((.21284174647512638,.498057371910577,.0038601659390055587),
                          (.21280708520717953,.49881291855841436,.003860417939970855)):
        X,W = physical(np.array([t]),np.array([u]))
        if abs(np.max(abs(Frame.values(X,W)[0]))-reference) > 3e-11:
            raise ArithmeticError('quarter-normal ancestor failed exact-station replay')
    return g,chart,physical


class VectorSplines:
    def __init__(self,modes=9,refine=0):
        cuts = np.array([.0001,.0018,.004,.008,.015,.026,.040,.056,.073,.093,.115,.137,
                         .161,.187,.215,.247,.282,.322,.37,.425,.49,.56,.64,.73,.81,.89,.956,.997])
        for _ in range(refine):
            cuts = np.sort(np.r_[cuts,(cuts[1:]+cuts[:-1])/2])
        self.cuts = cuts
        knots = np.r_[np.repeat(cuts[0],3),cuts,np.repeat(cuts[-1],3)]
        self.spline = BSpline(knots,np.eye(len(knots)-4)[:,3:-3],3,extrapolate=False)
        self.radials = self.spline.c.shape[1]
        self.modes = modes
        self.size = 3*self.radials*modes
        # A narrow support bounds displacement on the scale of its first derivative.
        widths = knots[7:-3]-knots[3:-7]
        self.scale = np.repeat(np.minimum(1.,widths/.12),modes)

    def tables(self,t,u):
        ok = (t>=self.cuts[0]) & (t<=self.cuts[-1])
        radial=[]
        for d in range(3):
            r=np.zeros((len(t),self.radials)); r[ok]=self.spline(t[ok],d); radial.append(r)
        angular=[]
        for axis in range(3):
            k=2*np.arange(self.modes)+(axis!=0)
            trig=np.sin if axis==1 else np.cos
            angular.append([trig(u[:,None]*k+d*np.pi/2)*k**d for d in range(3)])
        return radial,angular

    def jets(self,t,u,z):
        R,A=self.tables(t,u); coeff=(z.reshape(3,-1)*self.scale).reshape(3,self.radials,self.modes)
        return np.stack([np.stack([R[a]@coeff[k]@A[k][b].T for k in range(3)],axis=-1) for a,b in ORDER])

    def cardinal(self,t,u,i,j):
        R,A=self.tables(t,u)
        return [[sparse.csr_matrix((R[a][i,:,None]*A[k][b][j,None,:]).reshape(len(i),-1)*self.scale)
                 for a,b in ORDER] for k in range(3)]


def fetch(physical,t,u):
    pieces = [physical(t[i:i+6],u) for i in range(0,len(t),6)]
    return np.concatenate([x for x,_ in pieces],axis=1),np.concatenate([w for _,w in pieces])


def local_matrices(X,W):
    T,U=X[1:3]
    grad=np.stack((T,U),axis=-1)
    normal=np.cross(T,U); normal/=np.linalg.norm(normal,axis=-1)[:,None]
    I=grad.swapaxes(-1,-2)@grad
    dual=np.linalg.solve(I,grad.swapaxes(-1,-2))
    gamma=np.stack([(dual@V[...,None])[...,0] for V in X[3:]],axis=1)
    B=symmetric_components(*(dot(normal,V) for V in X[3:]))
    return congruence(I,W),congruence(B,W),normal,gamma


def jacobian(X,W,card):
    I,B,N,gamma=local_matrices(X,W); di=[];db=[];jr=[]
    # Each Cartesian axis supplies one independent scalar. In the constant axis frame
    # delta II_ij = n_axis (delta x_axis,ij - Gamma^k_ij delta x_axis,k).
    for axis,qs in enumerate(card):
        dI=[2*qs[1].multiply(X[1,:,axis,None]),qs[1].multiply(X[2,:,axis,None])+qs[2].multiply(X[1,:,axis,None]),
            2*qs[2].multiply(X[2,:,axis,None])]
        dB=[(qs[k+3]-qs[1].multiply(gamma[:,k,0,None])-qs[2].multiply(gamma[:,k,1,None])).multiply(N[:,axis,None]) for k in range(3)]
        for source,out in ((dI,di),(dB,db)):
            cols=[]
            for i,j in ((0,0),(0,1),(1,1)):
                weights=(W[:,0,i]*W[:,0,j],W[:,0,i]*W[:,1,j]+W[:,1,i]*W[:,0,j],W[:,1,i]*W[:,1,j])
                cols.append(sum((a.multiply(w[:,None]) for a,w in zip(source,weights)),sparse.csr_matrix(source[0].shape)))
            out.append(cols)
        jr.append(qs[0].multiply(2*X[0,:,axis,None]))
    combine=lambda matrices: [sparse.hstack(v,format='csr') for v in zip(*matrices)]
    return I,B,combine(di),combine(db),sparse.hstack(jr,format='csr')


def finite_check(physical,basis):
    t=np.array([.002,.075,.162,.21280708520717953,.48,.86]);u=np.array([.08,.31,.49881291855841436,1.21])
    X,W=physical(t,u);i,j=np.indices((len(t),len(u))).reshape(2,-1)
    xi=X[:,i,j];wi=W[i,j]; _,_,di,db,_=jacobian(xi,wi,basis.cardinal(t,u,i,j))
    z=2e-5*np.cos(np.arange(basis.size)*.7253);Y=basis.jets(t,u,z)[:,i,j];h=1e-4
    plus=local_matrices(xi+h*Y,wi); minus=local_matrices(xi-h*Y,wi);errors=[]
    for k,J in enumerate((di,db)):
        diff=(plus[k]-minus[k])/(2*h)
        errors.append(max(float(np.max(abs(diff[:,i,j]-v@z)/(1+abs(v@z)))) for (i,j),v in zip(((0,0),(0,1),(1,1)),J)))
    if max(errors)>1e-7:raise ArithmeticError(('Cartesian derivative',errors))
    report('full_spatial_derivative',scaled_errors=errors,columns=basis.size)


def select(field,count,blocks=(18,6)):
    ids=list(np.argpartition(field.ravel(),-min(count,field.size))[-min(count,field.size):])
    for rows in np.array_split(np.arange(field.shape[0]),blocks[0]):
        for cols in np.array_split(np.arange(field.shape[1]),blocks[1]):
            a,b=np.unravel_index(field[np.ix_(rows,cols)].argmax(),(len(rows),len(cols)))
            ids.append(rows[a]*field.shape[1]+cols[b])
    return np.unique(ids)


def direction(t,u,X,W,basis,trust,waves,mobile_radius=False):
    ev,K,R=Frame.values(X,W);measure=np.max(abs(ev),axis=0);shape=K.shape
    gram=np.union1d(select(abs(ev[0]),55),select(abs(ev[1]),55));cur=select(K,35);rad=select(R,18,(9,4))
    # Put all radial supports and their middles in the initial exchange. This suppresses
    # spurious high-curvature excursions between nearly coincident peak rows.
    radial = np.unique(np.searchsorted(t,np.r_[basis.cuts,(basis.cuts[:-1]+basis.cuts[1:])/2]).clip(0,len(t)-1))
    for angles,kind in ((21,'metric'),(13,'curvature')):
        angular=np.linspace(0,len(u)-1,angles,dtype=int)
        grid=(radial[:,None]*len(u)+angular).ravel()
        if kind=='metric':gram=np.union1d(gram,grid)
        else:cur=np.union1d(cur,grid)
    n=basis.size
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_threads=1;settings.max_iter=100
    settings.tol_gap_abs=settings.tol_gap_rel=settings.tol_feas=2e-8
    variables=n+int(mobile_radius)
    radius_scale=.0003
    box=sparse.hstack([sparse.vstack([sparse.eye(variables),-sparse.eye(variables)]),sparse.csr_matrix((2*variables,1))])
    # Relative-weighted metric curvature and physical radius constraints retain separate site sets.
    add=lambda v,old:np.setdiff1d(v,old)
    for wave in range(waves):
        sites=np.unique(np.r_[gram,cur,rad]);i,j=np.unravel_index(sites,shape)
        I,B,JI,JB,JR=jacobian(X[:,i,j],W[i,j],basis.cardinal(t,u,i,j))
        JI=[a*trust for a in JI];JB=[a*trust for a in JB]
        g,c,r=[np.searchsorted(sites,z) for z in (gram,cur,rad)]
        out=[box];rhs=[np.ones(2*variables)];cones=[clarabel.NonnegativeConeT(2*variables)]
        for s in (1.,-1.):
            metric_jac=[s*x[g] for x in JI]
            curvature_jac=[KWALL*a[c]+s*b[c] for a,b in zip(JI,JB)]
            if mobile_radius:
                # Linearize C(r)I with C(r)=KWALL*RWALL/r and r=RWALL+radius_scale*eta.
                metric_jac=[sparse.hstack([v,sparse.csr_matrix((len(g),1))]) for v in metric_jac]
                curvature_jac=[sparse.hstack([v,(-KWALL*radius_scale/RWALL*I[c,i,j])[:,None]])
                               for v,(i,j) in zip(curvature_jac,((0,0),(0,1),(1,1)))]
            A,b=psd(s*(I[g]-np.eye(2)),metric_jac,True)
            out.append(A);rhs.append(b);cones.extend(clarabel.SecondOrderConeT(3) for _ in g)
            A,b=psd(KWALL*I[c]+s*B[c],curvature_jac)
            out.append(A);rhs.append(b);cones.extend(clarabel.SecondOrderConeT(3) for _ in c)
        radius_jac=[JR[r]*trust]
        if mobile_radius:radius_jac.append(np.full((len(r),1),-2*RWALL*radius_scale))
        out.append(sparse.hstack([*radius_jac,sparse.csr_matrix((len(r),1))]));rhs.append(RWALL**2-R.ravel()[rad]**2)
        cones.append(clarabel.NonnegativeConeT(len(r)))
        # Scaled coefficients in the trust box. Weak Tikhonov penalty selects smooth small steps
        # in the unconstrained null space of the current station exchange.
        P=sparse.diags(np.r_[np.full(variables,9e-7),0.],format='csc');q=np.r_[np.zeros(variables),1.]
        sol=clarabel.DefaultSolver(P,q,sparse.vstack(out,format='csc'),np.concatenate(rhs),cones,settings).solve()
        if str(sol.status) not in ('Solved','AlmostSolved'):raise ArithmeticError(str(sol.status))
        dz=np.asarray(sol.x[:n])*trust
        ee,kk,rr=Frame.values(X+basis.jets(t,u,dz),W);energy=np.max(abs(ee),axis=0)
        predicted_radius=RWALL+(radius_scale*sol.x[n] if mobile_radius else 0.)
        predicted_curvature=KWALL*RWALL/predicted_radius
        tol=4e-7
        new=[]
        for field,cap,existing in ((energy,sol.x[-1],gram),(kk,predicted_curvature,cur),(rr,predicted_radius,rad)):
            choices=add(select(field,60),existing);new.append(choices[field.ravel()[choices]>cap+tol])
        report('vector_exchange',wave=wave,stations=[len(gram),len(cur),len(rad)],model=sol.x[-1],design_radius=predicted_radius,peak=float(energy.max()),
               curvature=float(kk.max()),radius=float(rr.max()),new_sites=[len(a) for a in new])
        if not any(len(a) for a in new):break
        gram,cur,rad=[np.union1d(a,b) for a,b in zip((gram,cur,rad),new)]
    return dz


def audit(physical,basis,t,u,states):
    rows=[dict(peak=0.,curvature=0.,radius=0.) for _ in states]
    for k in range(0,len(t),6):
        ti=t[k:k+6]; X,W=physical(ti,u)
        for z,row in zip(states,rows):
            ee,kk,rr=Frame.values(X+basis.jets(ti,u,z),W)
            ix=np.unravel_index(abs(ee).argmax(),ee.shape);v=float(abs(ee[ix]))
            if v>row['peak']:row.update(peak=v,station=[float(ti[ix[1]]),float(u[ix[2]])])
            row['curvature']=max(row['curvature'],float(kk.max()));row['radius']=max(row['radius'],float(rr.max()))
    for row in rows:row['kD']=2*row['curvature']*row['radius']
    report('full_independent_grid',grid=[len(t),len(u)],states=rows);return rows


def guard(row,parent,mobile_radius=False):
    independent=(row['curvature']<3.89205 and row['radius']<1.284623)
    return row['peak']<parent['peak']-1e-8 and (mobile_radius or independent) and row['kD']<9.99975


def independent_audits(g,ch,physical,basis,candidates,mobile):
    t0,u0=mesh(g);t1,u1=original_grid(g,ch)
    t2=np.unique(np.r_[t0,t0[:-1]+.213*np.diff(t0)]);u2=np.unique(np.r_[u0,u0[:-1]+.213*np.diff(u0)])
    first=audit(physical,basis,t1,u1,candidates);second=audit(physical,basis,t2,u2,candidates)
    if max(abs(first[0]['peak']-.0038601659390055587),abs(second[0]['peak']-.003860417939970855))>3e-11:
        raise ArithmeticError('independent parent replay')
    win=[i for i in range(1,len(first)) if all(guard(v[i],v[0],mobile) for v in (first,second))]
    report('two_grid_outcome',accepted=win,ancestor=NORMAL,ancestor_step=.25,material=AXIAL,metric=METRIC,cap_metric=CAP)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('directory',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--modes',type=int,default=9);p.add_argument('--refine',type=int,default=0);p.add_argument('--trust',type=float,default=.00065)
    p.add_argument('--waves',type=int,default=7);p.add_argument('--rounds',type=int,default=3)
    p.add_argument('--mobile-radius',action='store_true')
    p.add_argument('--verify',nargs='+',type=Path)
    a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True);g,ch,physical=restored_quarter(a.directory)
    basis=VectorSplines(a.modes,a.refine);finite_check(physical,basis)
    if a.verify:
        basis.scale=np.ones_like(basis.scale)
        states=[np.zeros(basis.size)]
        for path in a.verify:
            with np.load(path,allow_pickle=False) as saved:
                if not (np.array_equal(saved['knots'],basis.spline.t) and saved['coefficients'].shape==(3,basis.radials,basis.modes) and
                    tuple(str(saved[k]) for k in ('ancestor','material','metric','cap_metric'))==(NORMAL,AXIAL,METRIC,CAP) and saved['ancestor_step']==.25):
                    raise ValueError('unexpected vector audit input')
                states.append(saved['coefficients'].ravel().copy())
        independent_audits(g,ch,physical,basis,states,a.mobile_radius);return
    t0,u0=mesh(g);t=np.unique(np.r_[np.linspace(0,1,117),t0[::3],(basis.cuts[:-1]+basis.cuts[1:])/2,g.base.ends,g.sp.t,g.conformal_breaks,basis.cuts,
        .11464285714285716,.182957672,.21284174647512638,.21280708520717953,.2284090909090909,.25390178571428573]);u=np.unique(np.r_[
        np.linspace(0,np.pi/2,109),u0[::5],.027240391996316563,.1324,.498057371910577,.49881291855841436,.21871847588283372])
    X,W=fetch(physical,t,u);z=np.zeros(basis.size);candidates=[z.copy()]
    for it in range(a.rounds):
        cur=X+basis.jets(t,u,z);dz=direction(t,u,cur,W,basis,a.trust,a.waves,a.mobile_radius)
        steps=[0.,1.,.5,.25,.125,.05,.02,.006,.002];zs=[z+d*dz for d in steps]
        views=audit(physical,basis,t0,u0,zs);win=[i for i,r in enumerate(views[1:],1) if guard(r,views[0],a.mobile_radius)]
        if not win:break
        ix=min(win,key=lambda j:views[j]['peak']);z=zs[ix];candidates.append(z.copy())
        # Save the complete finite physical candidate immediately; certification is separate.
        out=a.output/f'state-{it+1}.npz';np.savez_compressed(out,coefficients=(z.reshape(3,-1)*basis.scale).reshape(3,basis.radials,basis.modes),
            knots=basis.spline.t,ancestor=NORMAL,ancestor_step=.25,material=AXIAL,metric=METRIC,cap_metric=CAP)
        report('work_grid_step',iteration=it+1,alpha=steps[ix],candidate=digest(out),**views[ix])
    if len(candidates)==1:return
    independent_audits(g,ch,physical,basis,candidates,a.mobile_radius)


if __name__=='__main__':main()
