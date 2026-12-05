"""Optimize the actual annulus against both boundary quadratic forms using finite nonparallel full-width shears."""
import hashlib,json,sys,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy import sparse
from scipy.linalg import eigh
from scipy.spatial import cKDTree
import clarabel
import r939_transport_the_whole_polar_spindle_by_unconditionally_invertible_transverse_shears_which_translate_the_true_upper_cap_rigidly as geom
import r939_restore_the_whole_spindle_film_after_joint_positive_material_and_exact_cap_fixing_spatial_cone_updates as film
import r939_fit_both_the_actual_spatial_annulus_and_two_positive_material_coordinates_with_exact_two_cone_spectral_rows_and_the_complete_marked_polar_cap_fixed as base
import r939_exact_finite_two_by_two_spectral_epigraph_and_complete_conic_dual_loads as soc


def cut(F,idx):
    return {k:v[idx] for k,v in F.items() if isinstance(v,np.ndarray) and v.ndim and len(v)==len(F['X'])}


class Energy:
    def __init__(self,folder,lev):
        self.F=base.base.read(folder/f'joint-terminal-boundary-{lev}.npz')
        self.raw=base.base.area_mesh(folder,16,lev);d=self.raw;m=base.base.earlier.previous.energy.Mesh.__new__(base.base.earlier.previous.energy.Mesh)
        m.tri=d['triangle'];m.area=d['area'];m.grad=d['gradient'];m.na=len(d['hard_trace'])//2;m.n=len(d['radial_grid'])*m.na
        m.rows=np.repeat(m.tri,3,axis=1).ravel();m.cols=np.tile(m.tri,(1,3)).ravel()
        with np.load(folder/f'bounded-reference-{lev}-mesh-0.npz') as z:m.U0,m.L0=z['upper'],z['lower']
        self.m=m;self.nq=len(d['X'])//len(m.tri)
    def measure(self,F,prior=None):
        G=F['G'];inv=np.linalg.inv(G);den=np.sqrt(np.linalg.det(G));A=(den[:,None,None]*inv).reshape(-1,self.nq,2,2).mean(axis=1)
        if prior is None:
            U,L,p,s,f,*_=self.m.solve(A,self.raw['hard_trace'])
        else:U,L,p,s,f=[prior[k] for k in ('upper','lower','primal','stream','flux')]
        rates=[eigh(L,self.m.U0),eigh(self.m.L0,U)]
        return dict(ratios=[float(v[0][-1]) for v in rates],area=float(self.raw['weights']@den/self.raw['area0'])),dict(upper=U,lower=L,primal=p,stream=s,flux=f),rates
    def rows(self,F,R,eigs,systems):
        inv=np.linalg.inv(F['G']);w=self.raw['weights']*np.sqrt(np.linalg.det(F['G']))
        cov=lambda S:np.concatenate([a.stress(F,S) for a in systems])
        data=[];m=self.m
        for k,(v,V) in enumerate(eigs):
            p=R['primal'] if k else R['stream']
            for j in (-3,-2,-1):
                q=np.einsum('ni,nij->nj',(p@V[:,j])[m.tri],m.grad)
                if k==0:q[:,1]+=R['flux']@V[:,j]
                q=np.repeat(q,self.nq,axis=0);b=np.einsum('nij,nj->ni',inv,q);d=(b*q).sum(axis=1)
                Q=(w*(-v[j] if k else -1.))[:,None,None]*(d[:,None,None]*inv-2*b[:,:,None]*b[:,None,:])
                data.append((k,j,float(v[j]),cov(Q@F['T'])))
        area=cov(w[:,None,None]*(inv@F['T']))/self.raw['area0']
        return data,area


def pairs(F,hard,r,maxn,seed):
    rng=np.random.default_rng(seed);n=len(F['X'])
    ids=np.sort(rng.choice(n,min(maxn,n),replace=False));lens=len(ids)
    g={k:np.concatenate((F[k][ids],hard[k]),axis=0) for k in ('X','T','N')}
    sign=np.array([1.,1.,-1.]);X=np.concatenate((g['X'],g['X']*sign));N=np.concatenate((g['N'],g['N']*sign))
    tree=cKDTree(X);out=[];n0=len(g['X'])
    for sg in (-1,1):
        dst,ix=tree.query(X+sg*r*N,k=16)
        good=np.linalg.norm(X[ix]-X[:,None],axis=2)>.055
        v=np.where(good,dst,np.inf);col=np.argmin(v,axis=1);row=np.arange(len(X));d=v[row,col];j=ix[row,col]
        for i in np.argsort(d):
            if not np.isfinite(d[i]):break
            jj=j[i];dist=X[i]+sg*r*N[i]-X[jj]
            out.append((float(r-d[i]),int(i),int(jj),sg,dist/d[i]))
            if sum(1 for a in out[-100:] if a[3]==sg)>=72:break
    return out,g,n0


def ball_deriv(F,n0,pairs,systems,r):
    n=len(pairs);ids=np.array([v[1] for v in pairs]);js=np.array([v[2] for v in pairs])
    sg=np.array([v[3] for v in pairs]);ray=np.array([v[4] for v in pairs]);D=[]
    sign=lambda i:np.column_stack((np.ones(n),np.ones(n),np.where(i<n0,1.,-1.)))
    i,j=ids%n0,js%n0
    for system in systems:
        a,b,c=system.table(F['X'][i],1);t=system.table(F['X'][j],0)[0]
        normal=F['N'][i];N_e=(normal@system.e)
        gradN=b*normal[:,2,None]+c*(normal@system.n)[:,None]
        h=ray*sign(ids);ht=ray*sign(js)
        # dN=-(N.e)(Id-NN^T)grad f, reflected in the appropriate copy.
        hd=(b*h[:,2,None]+c*(h@system.n)[:,None]-(h*normal).sum(axis=1)[:,None]*gradN)
        D.append((ht@system.e)[:,None]*t-(h@system.e)[:,None]*a+(sg*r*N_e)[:,None]*hd)
    return np.concatenate(D,axis=1)


def derivatives(F,G0,systems):
    L=np.linalg.inv(np.linalg.cholesky(G0));Z=L@F['T'];H=Z@Z.transpose(0,2,1)-np.eye(2)
    blocks=[[],[],[]]
    for sys in systems:
        _,V=sys.columns(F);V=L@V;q=Z@sys.e
        for target,(i,j) in zip(blocks,((0,0),(0,1),(1,1))):
            target.append(q[:,i,None]*V[:,j]+q[:,j,None]*V[:,i])
    return H,L,[np.concatenate(b,axis=1) for b in blocks]


def bends(F,systems,count):
    L=np.linalg.inv(np.linalg.cholesky(F['G']));e,q=np.linalg.eigh(L@F['II']@L.transpose(0,2,1));V=L.transpose(0,2,1)@q
    peak=abs(e).max(axis=1);order=np.argsort(-peak);t=np.floor(F['X'][order]*16)
    _,idx=np.unique(t,axis=0,return_index=True)
    idx=np.unique(np.r_[order[:count],order[np.sort(idx)[:count]],np.linspace(0,len(e)-1,count,dtype=int)])
    ids=np.repeat(idx,2);m=np.tile([0,1],len(idx));k=e[ids,m]
    D=np.concatenate([s.bend(F,ids,V[ids,:,m],k) for s in systems],axis=1)
    return ids,abs(k),np.sign(k)[:,None]*D


def master(F,G0,hard,energy,S,E,systems,op,trust,out,index):
    p=len(systems)*systems[0].size;nv=p+4;r=op['r'];units=np.concatenate([np.r_[np.tile(op['scale']/(1+np.r_[0,np.repeat(np.arange(1,op['modes']+1),2)])**1.5,a.nrad),op['cap_translation']] for a in systems])*trust
    L=np.linalg.inv(np.linalg.cholesky(G0));I=L@F['G']@L.transpose(0,2,1);mu=np.linalg.eigvalsh(I)
    score=abs(mu-1).max(axis=1);ids=np.unique(np.r_[np.argsort(-score)[:420],np.arange(0,len(score),op['stride'])])
    H,L,blocks=derivatives(cut(F,ids),G0[ids],systems)
    deriv=[sparse.hstack((sparse.csr_matrix(b*units),sparse.csr_matrix((len(H),4)))) for b in blocks]
    rows=[];rhs=[]
    def row(d,epi,base):
        v=np.zeros(nv);v[:p]=d*units
        if epi is not None:v[epi]=-1
        rows.append(v);rhs.append(-base)
    R=energy.rows(S,E[1],E[2],systems)
    for side,j,value,d in R[0]:
        row(d,p+2,value-1)
        if j==-1:row(d,None,op['energy_fraction']*(value-1))
    are=E[0]['area']-1;area=R[1];amax=op['area_budget']
    row(area,None,are-amax);row(-area,None,-are-amax)
    bendids,bv,bd=bends(F,systems,op['bend_points'])
    for d,v in zip(bd,bv):row(r*d,p+1,r*v-1.)
    ps,g,n0=pairs(F,hard,r,op['ball_work'],817);bd=ball_deriv(g,n0,ps,systems,r)
    for d,v in zip(bd,ps):row(d*100,p+3,100*v[0])
    obj=np.r_[np.zeros(p),op['spectrum_weight'],op['bend_weight'],op['energy_weight'],op['ball_weight']]
    lo=np.r_[-np.ones(p),np.zeros(4)];hi=np.r_[np.ones(p),score.max()+op['strain_room'],2.,.4,.6]
    A,b,meta=soc.assemble(H,deriv,obj,lo,hi,p,sparse.csr_matrix(rows),np.asarray(rhs))
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=180;settings.max_threads=1
    settings.tol_gap_abs=2e-10;settings.tol_gap_rel=2e-10;settings.tol_feas=2e-10
    ans=clarabel.DefaultSolver(sparse.csc_matrix((nv,nv)),obj,A,b,[clarabel.NonnegativeConeT(meta['linear_rows'])]+[clarabel.SecondOrderConeT(3)]*(2*len(H)),settings).solve()
    z=np.asarray(ans.x);audit=soc.audit(A,b,obj,z,ans.z,ans.s,meta)
    gate=max(audit['maximum_stationarity'],abs(audit['signed_primal_dual_gap']),audit['maximum_primal_equation'],-audit['minimum_actual_soc_margin'],-audit['minimum_actual_linear_margin'],-audit['minimum_dual_soc_margin'],-audit['minimum_dual_linear_margin'])
    np.savez_compressed(out/f'full-width-shape-direction-{index}.npz',coeff=z[:p]*units,z=z,dual=ans.z,slack=ans.s,b=b,units=units,objective=obj,ids=ids,bend_ids=bendids,energy_rows=np.array([d[3] for d in R[0]]),energy_rates=np.array([d[2] for d in R[0]]),area_row=area,**soc.dual_covectors(ans.z,meta,L,F['G'][ids]))
    sparse.save_npz(out/f'full-width-shape-cones-{index}.npz',A)
    return z[:p]*units,dict(kkt=gate,status=str(ans.status),iterations=ans.iterations,seconds=ans.solve_time,predicted=z[p:].tolist(),**audit),R[0],area

def gate_initial(movie):
    cap,_,_=movie.prepare(1.)
    return cap

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder,out=map(Path,sys.argv[2:4]);op=cfg['whole_horizontal_shear'];start=time.perf_counter();rows=[]
    M=film.Movie(cfg,folder);cap=gate_initial(M)
    work=base.base.read(folder/'joint-terminal-source-0.npz');F=base.base.from_w(work['W']);G0=work['reference_G']
    hard=base.hard_frame(*M.hard(1.));B=hard;S0=F;allsteps=[];E=Energy(folder,'coarse');cur=E.F
    prior={k:cur[k] for k in ('primal','upper','lower','stream','flux')};cur={k:cur[k] for k in ('X','T','N','G','II')}
    def emit(kind,**data):
        r=dict(kind=kind,seconds=time.perf_counter()-start,**data);rows.append(r)
        (out/'summary.json').write_text(json.dumps(dict(rows=rows),default=base.mat.scalar,allow_nan=False))
        print('REGISTERED_UNCONDITIONAL_SHEARS',kind,json.dumps(r,default=base.mat.scalar)[:6000],flush=True)
    ids=np.linspace(0,len(F['X'])-1,41,dtype=int);audit=M.eval(1.,work['x'][ids],work['u'][ids],True)
    err=float(np.max(abs(base.base.jets(audit)-work['W'][:,ids])))
    if err>5e-7:raise ArithmeticError(('Joint source frame mismatch',err))
    emit('start',full_jet_replay=err,cap_height_ceiling=geom.safe_ceiling(cap,op['smoothing']))
    R=E.measure(cur,prior);base_contact=lambda y,h,seed:np.array([max(v[0] for v in pairs(y,h,op['r'],op['ball_work'],seed)[0] if v[3]==s) for s in (-1,1)])
    for it in range(op['steps']):
        theta=np.asarray(op['angles'])+it*op['turn']
        systems=[geom.Shear(a,cap,op) for a in theta]
        direction,rec,loads,grad=master(F,G0,B,E,cur,R,systems,op,op['trust'],out,it)
        oldK=float(abs(F['K']).max()) if 'K' in F else float(abs(base.base.spatial.frame(F)['K']).max())
        oldg=base.mat.metric(G0,F['G'])['gram'];oldball=base_contact(F,B,817);oldE=np.asarray(R[0]['ratios'])
        emit('direction',iteration=it,angles=theta,previous_energy=R[0],previous_gram=oldg,previous_bend=oldK,previous_balls=oldball,model=rec)
        if rec['kkt']>2e-8:break
        co=direction.reshape(len(systems),-1)
        # Compare the two independent boundary covectors to the full newly solved trial in one signed direction.
        if it==0:
            vals=[]
            for a in [-2e-4,2e-4]:
                y=geom.compose(cur,list(zip(systems,a*co)));ee=E.measure(y)[0];vals.append(np.r_[ee['ratios'],ee['area']])
            dd=(vals[1]-vals[0])/.0004;ex=np.array([loads[2][3]@direction,loads[5][3]@direction,grad@direction])
            emit('physical_energy_differences',actual=dd,linear=ex,error=float(abs(dd-ex).max()))
            if abs(dd-ex).max()>2e-5:raise ArithmeticError('Physical energy and area finite difference failed')
        accepted=False
        for a in op['amplitudes']:
            actions=list(zip(systems,a*co));Y=geom.compose(F,actions);BB=geom.compose(B,actions);ball=base_contact(Y,BB,817)
            ek=float(abs(Y['K']).max());gr=base.mat.metric(G0,Y['G'])['gram']
            if ek>oldK+op['k_room'] or np.any(ball>np.maximum(0.,oldball)+op['ball_room']) or gr>oldg+op['strain_room']:
                emit('shape_guard',iteration=it,amplitude=a,bend=ek,gram=gr,balls=ball);continue
            V=geom.compose(cur,actions);s=E.measure(V);nr=np.asarray(s[0]['ratios'])
            good=(np.all(nr<oldE-1e-8) and abs(s[0]['area']-1)<op['area_budget'] and (ek<=oldK+.0005 or np.max(nr)<np.max(oldE)-.00018))
            emit('trial',iteration=it,amplitude=a,bend=ek,gram=gr,balls=ball,energy=s[0],accepted=good,actual_displacement=float(np.linalg.norm(Y['X']-F['X'],axis=1).max()))
            if good:
                allsteps+=actions;F=Y;B=BB;cur=V;R=s;accepted=True
                np.savez_compressed(out/f'accepted-global-shears-{it}.npz',angles=theta,coeff=a*co,knots=op['knots'],modes=op['modes'],frequency=op['frequency'],lower=op['lower'],smoothing=op['smoothing'],time_activation=op['time_activation'])
                break
        if not accepted:break
    for i in range(4):
        d=base.base.read(folder/f'joint-terminal-source-{i}.npz');before=base.base.from_w(d['W']);Y=geom.compose(before,allsteps)
        np.savez_compressed(out/f'whole-width-terminal-registered-{i}.npz',x=d['x'],u=d['u'],W=base.base.jets(Y),reference_G=d['reference_G'])
        bb=base_contact(Y,B,8102+i);emit('layout',index=i,initial=base.mat.metric(d['reference_G'],before['G']),final=base.mat.metric(d['reference_G'],Y['G']),curvature=float(abs(Y['K']).max()),balls=bb)
    for lev in ('coarse','fine'):
        e=Energy(folder,lev);b=e.F;y=geom.compose(b,allsteps);res,full,_=e.measure(y,b if not allsteps else None)
        emit('energy',level=lev,**res)
        np.savez_compressed(out/f'whole-width-terminal-energy-{lev}.npz',**full,**{k:y[k] for k in ('X','T','G','II','N')})
    files=[]
    for p in sorted(out.glob('*.npz')):
        with p.open('rb') as ff:files.append(dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.file_digest(ff,'sha256').hexdigest()))
    emit('complete',accepted_pairs=len(allsteps)//len(op['angles']),files=files)
if __name__=='__main__':main()
