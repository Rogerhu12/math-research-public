"""Change actual compact Cartesian control patches around both spectral peaks of the held conformal torus."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,os,time
import numpy as np
from flint import ctx
from scipy.optimize import linprog
import physical_product_coframe_update as law
import physical_bottleneck as movie
from actual_conformal_crossover import RUN,HASH,REPORT,PARAMETERS
from returned_marked_physical_shears import target
OUT='physical_eigenvector_patches_on_the_crossover_against_its_single_fixed_log_metric.json'
PAR='accepted_cartesian_control_patches_on_the_true_conformal_crossover.npz'
def mix(K,t):
    i=min(len(K)-2,int(t));a=t-i
    return (1-a)*K[i]+a*K[i+1]
def delta(a,b):
    return (a-b+.5)%1.-.5
def fields(K,den,t,bank,coeff=None):
    x=K[t].astype(float)/den;ans=np.zeros_like(x) if coeff is not None else []
    for k,m in enumerate(bank):
        h=max(0.,1-((t-m['t'])/m['time_width'])**2)**3
        if h==0:continue
        z=m['basis'].jets(x)[:,0][0];loc=x[m['ix'],m['iy']]-z
        for idx,v in enumerate((m['direction'],m['normal'])):
            j=2*k+idx
            val=h*m['cut'][:,None]*(loc@v)[:,None]*v
            if coeff is None:ans.append((j,m['ix'],m['iy'],val))
            elif coeff[j]:ans[m['ix'],m['iy']]+=coeff[j]*val
    return ans
def net(K,den,k,bank,x):
    return K[k].astype(np.int64)+np.rint(den*fields(K,den,k,bank,x)).astype(np.int64)
def coframes(X,W):
    T=X[:,1:3];Z=W@T
    return T,np.linalg.eigh(Z@Z.swapaxes(-1,-2))
def find_centers(K,den,q,W,frames):
    b=law.Basis(q,*law.SH,1);peaks=[]
    for t in frames:
        X=b.jets(mix(K,t)/den)
        T,(ev,v)=coframes(X,W);N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        for sign,j in ((-1,0),(1,1)):
            err=sign*(ev[:,j]-1)
            for a in np.argsort(-err)[:9]:
                w=v[a,:,j]@W[a]@T[a];w/=np.linalg.norm(w)
                peaks.append((float(err[a]),sign,float(t),q[a].copy(),w,N[a].copy()))
    picks=[]
    for score,sg,t,site,u,n in sorted(peaks,key=lambda x:-x[0]):
        if sum(m['sign']==sg for m in picks)>=12:continue
        if any(abs(t-m['t'])<27 and np.linalg.norm(delta(site,m['q']))<.08 for m in picks):continue
        picks.append(dict(sign=sg,t=t,q=site,direction=u,normal=n,score=score))
        if len(picks)==24:break
    coords=law.grid(law.SH,0.).reshape(*law.SH,2)
    for a,m in enumerate(picks):
        m['time_width']=30.;d=delta(coords,m['q']);r2=(d**2).sum(axis=2)/(.104**2)
        ix,iy=np.where(r2<1);m.update(ix=ix,iy=iy,cut=(1-r2[ix,iy])**4,basis=law.Basis(m['q'][None,:],*law.SH,0))
    return picks
def focus(X):
    T=X[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    G=T@T.swapaxes(-1,-2);W=np.linalg.inv(np.linalg.cholesky(G));z=X[:,3:6]@N[:,:,None];z=z[:,:,0]
    b=np.stack([z[:,0],z[:,1],z[:,1],z[:,2]],axis=1).reshape(-1,2,2)
    ev,v=np.linalg.eigh(W@b@W.swapaxes(-1,-2))
    return N,G,ev,v.swapaxes(-1,-2)@W
def cuts(K,den,q,W,frames,bank,x,r,rows=True):
    base=law.Basis(q,*law.SH,2);A=[];B=[];ns=len(x);I=len(K);worst=0.
    for t in frames:
        k=min(I-2,int(t));u=t-k
        Y=((1-u)*net(K,den,k,bank,x)+u*net(K,den,k+1,bank,x))/den
        X=base.jets(Y);T,(lam,V)=coframes(X,W)
        worst=max(worst,1-float(lam[:,0].min()),float(lam[:,1].max())-1)
        if not rows:continue
        N,G,cur,Vc=focus(X)
        specs=[]
        for sign,col in ((-1,0),(1,1)):
            err=sign*(lam[:,col]-1);worst=max(worst,float(max(err)))
            for i in np.argsort(-err)[:8]:
                specs.append((int(i),V[i,:,col]@W[i],sign,float(err[i]),False))
            for i in np.argsort(-sign*cur[:,col])[:6]:
                if sign*r*cur[i,col]>=.85:specs.append((int(i),Vc[i,col],sign,float(sign*r*cur[i,col]),True))
        ids=np.array(sorted(set(v[0] for v in specs)),dtype=int);local=law.Basis(q[ids],*law.SH,2);m={i:a for a,i in enumerate(ids)}
        L=np.zeros((ns,len(ids),6,3));jump={}
        for j,vv in ((k,1-u),(k+1,u)):
            if vv==0:continue
            for col,ix,iy,val in fields(K,den,j,bank):
                if col not in jump:jump[col]=np.zeros((*law.SH,3))
                jump[col][ix,iy]+=vv*val
        for col,d in jump.items():L[col]=local.jets(d)
        for i,v,sign,old,is_focus in specs:
            E=L[:,m[i]];dT=E[:,1:3];tv=v@T[i];dt=np.einsum('i,sij->sj',v,dT)
            if is_focus:
                c=np.array([v[0]**2,2*v[0]*v[1],v[1]**2]);h=c@X[i,3:6]
                dn=-(dT@N[i])@np.linalg.solve(G[i],T[i]@h)
                dH=(E[:,3:6]@N[i])@c
                d=sign*r*(dn+dH)/np.dot(tv,tv)-old*2*(dt@tv)/np.dot(tv,tv)
                # This sampled focal row guides directions; actual geometry is certified after the finite update.
                A.append(np.r_[d,0.]);B.append(1.-old+d@x)
            else:
                d=sign*2*(dt@tv);A.append(np.r_[d,-1.]);B.append(-old+d@x)
    return np.array(A),np.array(B),worst
def main():
    ctx.prec=190;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    receipt=json.loads((p/REPORT).read_text());j=receipt['selected'];row=receipt['trials'][j];geo=row['tube'];ep=row['ep']
    if not receipt['finished'] or not ep['valid'] or set(geo['certified_slabs'])!=set(range(435)) or geo['remaining_box_counts']!=[0,0]:raise ValueError('original physical torus not certified')
    raw=json.loads((p/law.parent.OUT).read_text())
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]];clock=z['clock']
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        K=z['controls'];den=int(z['spatial_denominator']);rd=int(z['reference_spatial_denominator']);f=z['log_metric'];fd=int(z['log_metric_denominator']);prod=tuple(map(int,z['initial_product']))
        if not np.array_equal(ref,z['reference_controls']) or not np.array_equal(clock,z['clock']) or int(z['choice'])!=j or not np.array_equal(f.ravel(),row['f']) or hashlib.sha256(K.tobytes(order='C')).hexdigest()!=str(z['world_sha256'].item()):raise ValueError('held metric or physical coefficients changed')
    w=prod[0]/8;c=prod[1]/prod[2];cap=F(*ep['D_rational']);r=float(cap)/10
    fine=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    hot=[];seeds=[]
    for k,t,i in row['independent']['arg']:
        seeds.append(k+t)
        for a in (-.006,-.002,0.,.002,.006):
            for b in (-.006,-.002,0.,.002,.006):hot.append((fine[i]+[a,b])%1.)
    q=np.unique(np.vstack([law.grid((37,43),.312),law.grid((31,37),.733),hot]),axis=0)
    wh=target(q,ref,rd,w,c,f,fd);frames=np.unique(np.r_[0,435,np.arange(0,436,8),np.array(seeds)])
    bank=find_centers(K,den,q,wh,frames)
    frames=np.unique(np.r_[frames,*[m['t'] for m in bank]])
    specs=[{a:(v.tolist() if isinstance(v,np.ndarray) else v) for a,v in m.items() if a not in ('basis','ix','iy','cut')} for m in bank]
    rr=dict(finished=False,source=RUN,archive=HASH,initial=row['independent'],held_log_sha256=hashlib.sha256(f.tobytes()).hexdigest(),patches=specs,trials=[],selected=None)
    def save():(o/OUT).write_text(json.dumps(rr))
    # Check actual material and focal rows of the two compact Cartesian columns before solving.
    m=bank[0];k=int(m['t']);i=int(np.argmin(np.linalg.norm(delta(q,m['q']),axis=1)))
    imp=law.Basis(q[i:i+1],*law.SH,2);baseX=imp.jets(K[k]/den)
    E,(e,v)=coframes(baseX,wh[i:i+1]);N,G,b,V=focus(baseX)
    E=E[0];N=N[0];G=G[0];tc=v[0,:,0]@wh[i];vc=V[0,1];fields_all=fields(K,den,k,bank)
    errors=[]
    for c0,ix,iy,values in [a for a in fields_all if a[0] in (0,1)]:
        rawcol=np.zeros((*law.SH,3));rawcol[ix,iy]=values;J=imp.jets(rawcol)[0];td=J[1:3]
        direction=vc@E;length=direction@direction;tw=np.array([vc[0]**2,2*vc[0]*vc[1],vc[1]**2]);hess=tw@baseX[0,3:6]
        exact=np.array([2*(tc@E)@(tc@td),r*((tw@J[3:6])@N-(td@N)@np.linalg.solve(G,E@hess))/length-r*b[0,1]*2*(direction@(vc@td))/length])
        def probe(step):
            xx=baseX[0]+step*J;tt=xx[1:3];nn=np.cross(tt[0],tt[1]);nn/=np.linalg.norm(nn);ww=vc@tt
            return np.array([np.linalg.norm(tc@tt)**2,r*((tw@xx[3:6])@nn)/(ww@ww)])
        step=2.e-5;probe_derivative=(probe(step)-probe(-step))/(2*step)
        errors.append(float(np.max(abs(probe_derivative-exact)/(1+abs(exact)))))
    if len(errors)!=2 or max(errors)>2.e-6:raise ArithmeticError('the Cartesian metric or principal-normal-load derivative is inconsistent')
    rr['centered_difference']=errors;save()
    save();ns=2*len(bank);zero=np.zeros(ns);A,B,base=cuts(K,den,q,wh,frames,bank,zero,r)
    law.DEN=den;cert=law.parent.certified;cert.DEN=den;cover=law.parent.cover;cover.DEN=den
    bf=law.Basis(fine,*law.SH,1);wf=target(fine,ref,rd,w,c,f,fd)
    candidates=[];seen=set()
    for trust in (.025,.0625,.125):
        x=zero.copy();a,b=A,B
        for it in range(2):
            sol=linprog(np.r_[np.zeros(ns),1.],A_ub=a,b_ub=b,bounds=[(-trust,trust)]*ns+[(0.,2.)],method='highs')
            if not sol.success:break
            xx=sol.x[:-1]
            for gain in (1.,.5,.25):
                v=x+gain*(xx-x);v=np.rint(v*(1<<24))/(1<<24);key=tuple(v)
                if key in seen or not np.any(v):continue
                seen.add(key);_,_,price=cuts(K,den,q,wh,frames,bank,v,r,rows=False)
                rec=dict(trust=trust,exchange=it,gain=gain,training=price,coeff=v.tolist());idx=len(rr['trials']);rr['trials'].append(rec);save()
                candidates.append((price,idx,v))
            x=xx;an,bn,_=cuts(K,den,q,wh,frames,bank,x,r);a=np.vstack([a,an]);b=np.r_[b,bn]
    cert.prepare();chosen=[]
    for _,idx,v in sorted(candidates,key=lambda z:z[0])[:6]:
        rec=rr['trials'][idx];Y=np.stack([net(K,den,k,bank,v) for k in range(len(K))]);changed=np.where(np.any(Y!=K,axis=(1,2,3)))[0]
        if not len(changed):continue
        hi=cert.diameter(Y[0]) if 0 in changed else cap
        endpoint=law.endpoints(Y,raw,hi);real=law.prices(Y,bf,wf)
        rec.update(independent=real,changed_knots=changed.tolist(),endpoint=endpoint);save()
        print('actual compact eigenvector patch peak, diameter, marks',idx,real,hi,endpoint['signed'],flush=True)
        if endpoint['valid'] and real['peak']<rr['initial']['peak']-1.e-9:chosen.append((real['peak'],idx,v,hi))
    stop=int(os.environ['BOUR_SCIENCE_START'])+306*60
    for _,idx,v,hi in sorted(chosen,key=lambda z:z[0]):
        rec=rr['trials'][idx];Y=np.stack([net(K,den,k,bank,v) for k in range(len(K))])
        inherited={k:0 for k in range(len(K)-1) if hi<=cap and np.array_equal(Y[k:k+2],K[k:k+2])}
        visited=sorted(set(range(435))-set(inherited));check=law.Basis(q,*law.SH,2);bad=None
        for k in visited:
            for t in (0.,.5,1.):
                X=check.jets(((1-t)*Y[k]+t*Y[k+1])/den);N,G,ev,V=focus(X);i,d=np.unravel_index(np.abs(ev).argmax(),ev.shape)
                if float(hi/10)*abs(ev[i,d])>1. and cert.certify_overload(Y[k],Y[k+1],F(t),q[i],V[i,d],hi/10):
                    bad=[k,t,q[i].tolist(),V[i,d].tolist()];break
            if bad is not None:break
        if bad is not None:rec['focal_violation_at_proposed_radius']=bad;save();continue
        ep=rec['endpoint'];tube=dict(inherited=sorted(inherited));rec['tube']=tube;save()
        if not movie.geometry(cover,Y,ep,inherited,[int(a[0]) for a in rec['independent']['arg']],stop,tube,save,'eigenvector-patch-'+str(idx)):continue
        rr['selected']=idx;np.savez_compressed(o/PAR,controls=Y,spatial_denominator=den,clock=clock,reference_controls=ref,reference_spatial_denominator=rd,log_metric=f,log_metric_denominator=fd,initial_product=prod,coefficients=v,world_sha256=hashlib.sha256(Y.tobytes(order='C')).hexdigest(),choice=idx);save();break
    rr['finished']=True;save();print('full world and unchanged conformal metric on the eigenvector patch movie',rr['selected'],flush=True)
if __name__=='__main__':main()
