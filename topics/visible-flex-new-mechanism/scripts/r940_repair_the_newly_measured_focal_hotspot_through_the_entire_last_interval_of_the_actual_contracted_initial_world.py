"""Repair the returned focal counterexample with supported physical Hessians, at one frozen changed initial metric."""
from pathlib import Path
import sys
import json
import numpy as np
from r940_continue_the_contracted_true_initial_sphere_by_rotating_its_saved_full_world_load_and_correcting_all_height_sections import Tail,Bank,report,price,inverse_frame,diverse
from r940_transport_the_macro_waist_at_a_depth_dependent_time_on_the_attained_full_world_with_both_actual_partial_derivatives import raw,normalized

def positive_cut(x):
    a=np.maximum(0.,1-x)
    return a**4,-4*a**3,12*a**2

def smooth(x):
    v=np.clip(x,0.,1.);return v**3*(10-15*v+6*v*v),30*v**2*(1-v)**2,60*v*(1-v)*(1-2*v)

def normal_curvature(X):
    T=X[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    L=inverse_frame(T);h=np.einsum('na,nja->nj',N,X[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
    k,vec=np.linalg.eigh(L@h@L.transpose(0,2,1));idx=np.argmax(abs(k),axis=1);n=np.arange(len(k))
    e=np.einsum('ni,nia->na',vec[n,:,idx],L@T)
    return k[n,idx],e,N

def patch(X,center,tangent,normal,radius,split):
    pos=X[:,0]-center;dist=(pos*pos).sum(axis=1)/radius**2;q=pos@tangent
    b,d,dd=positive_cut(dist);v=2*pos/radius**2
    A=q*q*.5;g=q[:,None]*tangent;B=A*b
    gb=g*b[:,None]+(A*d)[:,None]*v
    h=b[:,None,None]*np.outer(tangent,tangent)
    h+=d[:,None,None]*(g[:,:,None]*v[:,None,:]+v[:,:,None]*g[:,None,:])
    h+=A[:,None,None]*(dd[:,None,None]*v[:,:,None]*v[:,None,:]+2*d[:,None,None]*np.eye(3)/radius**2)
    l,u=split
    z,dz,ddz=smooth((X[:,0,2]-l)/(u-l));dZ=np.zeros_like(gb);dZ[:,2]=dz/(u-l)
    HH=h*z[:,None,None]+dZ[:,:,None]*gb[:,None,:]+gb[:,:,None]*dZ[:,None,:]
    HH[:,2,2]+=B*ddz/(u-l)**2
    G=z[:,None]*gb+B[:,None]*dZ
    T=X[:,1:3];S=T@HH@T.transpose(0,2,1)
    second=np.einsum('na,nja->nj',G,X[:,3:])+S[:,[0,0,1],[0,1,1]]
    D=np.c_[B*z,np.einsum('na,nia->ni',G,T),second]
    return D[:,:,None]*normal

def apply_fields(x,t,y,weights,controls,start,end):
    f=smooth((t-start)/(end-start))[0];delta=np.zeros_like(x)
    if not controls or not f:return x
    for c in controls:
        delta+=f*c['alpha']*patch(x,np.asarray(c['point']),np.asarray(c['tangent']),np.asarray(c['normal']),c['radius'],c['split'])
    v,dy,dyy=smooth((y-.32)/.22);H=raw(weights,delta);B=H*(1-v[:,None,None])
    B[:,1]-=dy[:,None]*H[:,0]/.22;B[:,3]-=2*dy[:,None]*H[:,1]/.22+dyy[:,None]*H[:,0]/.22**2;B[:,4]-=dy[:,None]*H[:,2]/.22
    return x+normalized(weights,B)

def follow(M,controls,initial):
    peak,t,y,u=initial
    for step in (.006,.0015,.00035):
        yy=np.unique(np.clip(np.r_[y+step*np.arange(-1,2),np.floor(y*512)/512,np.ceil(y*512)/512],0.,1-4e-7))
        ys,us=np.meshgrid(yy,u+step*6*np.arange(-1,2));ys=ys.ravel();us=us.ravel()
        group=M.sh.group(ys,us);weights=group.seg.P.Q.sites.w
        for T in np.unique(np.clip(t+step*.25*np.arange(-1,2),M.sh.start,M.start)):
            amp,q=M.phase(float(T));Y=M.P.position(group.field(float(T),amp,q),M.P.time(float(T))@M.old,14)
            X=apply_fields(Y,T,ys,weights,controls,M.sh.start,M.start);k=abs(normal_curvature(X)[0])*M.r;j=int(k.argmax())
            if k[j]>peak:peak,t,y,u=float(k[j]),float(T),float(ys[j]),float(us[j])
    return [peak,t,y,u]

class Window:
    def __init__(self,M,n,m,phase,seeds,times):
        self.M=M;self.B=Bank(M,n,m,phase,seeds);self.times=np.asarray(times);self.base=[]
        for t in times:
            a,q=M.phase(t);Y=np.concatenate([p.field(t,a,q) for p in self.B.parts])
            self.base.append(M.P.position(Y,M.P.time(t)@M.old,14))
        self.anchor=M.sh.start
        self.weights=[np.concatenate([p.seg.P.Q.sites.w[k] for p in self.B.parts]) for k in range(4)]

    def timeweight(self,t):return smooth((t-self.anchor)/(self.M.start-self.anchor))[0]
    def fields(self,controls):
        return [apply_fields(x,t,self.B.y,self.weights,controls,self.anchor,self.M.start) for x,t in zip(self.base,self.times)]
    def measures(self,X,feet):
        records=[]
        for t,x in zip(self.times,X):
            g,k,_=self.B.physical(x,self.B.L);peak=np.abs(np.linalg.eigvalsh(g)-1).max(axis=1)
            curv,d,N=normal_curvature(x);z=np.abs(curv)*self.M.r;i=int(np.argmax(z))
            sp=np.abs(np.einsum('na,na->n',x[:,0],N));mir=x[:,0,2]-self.M.r*abs(N[:,2])
            # All displacements vanish near the unchanged pole if their supporting world balls miss its position.
            a,q=self.M.phase(t)
            from scipy.spatial.transform import Rotation
            from r940_continue_the_contracted_true_initial_sphere_by_rotating_its_saved_full_world_load_and_correcting_all_height_sections import rotation
            cz=np.r_[a,Rotation.from_matrix(rotation(q)@self.M.R.T).as_rotvec(),self.M.P.time(t)@self.M.old]
            rec=dict(t=float(t),g=float(max(peak.max(),self.B.pole(t,cz))),f=float(z[i]),above=float(np.mean(np.maximum(z-.998,0.)**2)),
                     hot=[float(z[i]),float(t),float(self.B.y[i]),float(self.B.u[i])],support=float(sp.min()),mirror=float(mir.min()))
            if feet:
                rr,_,_=price(np.stack((self.B.A,x)),self.M.r,True)
                rec.update(ordinary=float(max(v[0] for v in rr['held_ordinary_and_opposite'])),opposite=float(min(v[1] for v in rr['held_ordinary_and_opposite'])))
            records.append(rec)
        return records
    def propose(self,X,rows,width):
        order=sorted(range(len(rows)),key=lambda j:rows[j]['f'],reverse=True);out=[]
        for j in order[:3]:
            if self.timeweight(self.times[j])<.015:continue
            x=X[j];k,e,n=normal_curvature(x)
            for i in np.argsort(abs(k))[::-1][:140]:
                if abs(k[i])*self.M.r<.996:break
                p=x[i,0];dz=p[2]-.025
                if dz<.0007 or self.B.y[i]>.89:continue
                if any(np.linalg.norm(p-np.array(v['point']))<width*.7 for v in out):continue
                out.append(dict(point=p.tolist(),normal=(-np.sign(k[i])*n[i]).tolist(),tangent=e[i].tolist(),
                                radius=width,split=[.025+.15*dz,.025+.65*dz],alpha=0.,peak=[self.times[j],self.B.y[i],self.B.u[i]]))
                if len(out)>=20:return out
        return out

def independent_amplitudes(W,all_x,modes,budget):
    from scipy.optimize import linprog
    rows=[];rhs=[];size=len(modes)
    for t,x,x0 in zip(W.times,all_x,W.base):
        if W.timeweight(t)<.01:continue
        T=x[:,1:3];U=inverse_frame(T);N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        h=np.einsum('na,nja->nj',N,x[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
        k,v=np.linalg.eigh(U@h@U.transpose(0,2,1));L=W.B.L;LT=L@T
        g,vv=np.linalg.eigh(LT@LT.transpose(0,2,1))
        ids=np.unique(np.r_[np.argsort(abs(k).max(axis=1))[-32:],np.argsort(abs(g-1).max(axis=1))[-12:]])
        T=T[ids];Num=N[ids];U=U[ids];x=x[ids];x0=x0[ids];L=L[ids];v=v[ids];vv=vv[ids];g=g[ids];k=k[ids]
        weights=[z[ids] for z in W.weights];yy=W.B.y[ids]
        D=np.stack([apply_fields(x0,t,yy,weights,[dict(z,alpha=1.)],W.anchor,W.M.start)-x0 for z in modes],axis=-1)
        T1=D[:,1:3];G1=np.einsum('nia,njak->nijk',T,T1);G1+=G1.swapaxes(1,2).copy()
        inv=U.transpose(0,2,1)@U;Gamma=x[:,3:]@T.transpose(0,2,1)@inv
        h1=np.einsum('na,njak->njk',Num,D[:,3:]-np.einsum('nji,niak->njak',Gamma,T1))[:,[0,1,1,2]].reshape(len(ids),2,2,size)
        for axis in range(2):
            e=(U.transpose(0,2,1)@v)[:,:,axis];eq=(L.transpose(0,2,1)@vv)[:,:,axis]
            dk=W.M.r*np.einsum('ni,nijk,nj->nk',e,h1-k[:,axis,None,None,None]*G1,e)
            dg=np.einsum('ni,nijk,nj->nk',eq,G1,eq)
            for sign in (-1.,1.):
                rows.append(np.c_[sign*dk,-np.ones(len(ids))]);rhs.extend(-sign*W.M.r*k[:,axis])
                rows.append(np.c_[sign*dg,np.zeros(len(ids))]);rhs.extend(budget+.0008-sign*(g[:,axis]-1))
    if not rows:return None
    lp=linprog(np.r_[np.zeros(size),1.],A_ub=np.vstack(rows),b_ub=np.asarray(rhs),bounds=[(-.18,.25)]*size+[(.994,None)],method='highs')
    return lp.x[:size] if lp.success else None

def totals(rows):
    return dict(g=max(x['g'] for x in rows),f=max(x['f'] for x in rows),support=min(x['support'] for x in rows),mirror=min(x['mirror'] for x in rows),
                ordinary=max(x.get('ordinary',0.) for x in rows),opposite=min(x.get('opposite',1.) for x in rows),penalty=sum(x['above'] for x in rows))

def objective(z):
    return (max(0.,z['f']-.998)+12*max(0.,z['ordinary']-1.000003)+12*max(0.,.999997-z['opposite'])
            +max(0.,-z['mirror'])+4e-3*z['g']+3*z['penalty'])

def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Tail(root,aux)
    refused=report(aux,'rotated-existing-world-and-positive-profile-after-the-unique-contracted-initial-metric.json')
    first=refused['start']
    if abs(first['f']-1.0026227951338573)>2e-11 or abs(first['t']-M.start)>1e-12:raise ValueError('wrong measured focal counterexample')
    seeds=diverse([first['hit']]+M.hits,30)
    # Nodes surrounding the actual rejected radial spline knot are present in both proposal and validation.
    y,u=first['hit'][2:];new=[[1.01,M.start,y+dy,u+du] for dy in (-.004,-.001,0.,.001,.004) for du in (-.11,-.035,0.,.035,.11)]
    seeds+=new
    W=Window(M,26,41,.32,seeds,np.linspace(M.sh.start,M.start,9))
    H=Window(M,40,59,.737,seeds,np.linspace(M.sh.start,M.start,17))
    controls=[];base=totals(H.measures(H.fields(controls),True));peak=max(base['g'],M.old_peak)
    info=dict(refusal=first,working_radius=M.r,initial_D_bound=M.D,anchor=W.anchor,base=base,history=[])
    file=out/'new-initial-stationary-curvature-repair-across-the-complete-last-time-segment.json'
    file.write_text(json.dumps(info));print('INHERITED TRUE FOCAL REFUSAL AND ACTUAL LAST TIME ARC',base,flush=True)
    current=base
    for it in range(14):
        X=W.fields(controls);rows=W.measures(X,False);best=None;tests=[]
        for width in np.array((.026,.048,.075))*(1.+.11*(it%3)):
            new=W.propose(X,rows,width)
            if not new:continue
            coeff=[(a,np.full(len(new),a)) for a in (.018,.045,.09,.17)]
            vector=independent_amplitudes(W,X,new,peak)
            if vector is not None:coeff.extend([(lab,s*vector) for lab,s in ((11.,1.),(12.,.5),(13.,.25))])
            for alpha,amplitudes in coeff:
                cc=controls+[dict(z,alpha=float(a)) for z,a in zip(new,amplitudes) if abs(a)>1e-9]
                g=totals(W.measures(W.fields(cc),False));tests.append([width,alpha,g['f'],g['g']])
                if g['g']>peak+.001:continue
                cost=objective(g)
                if best is None or cost<best[0]:best=cost,cc,float(width),alpha
        step=dict(it=it,work=tests);info['history'].append(step)
        if best is not None:
            rr=H.measures(H.fields(best[1]),True);g=totals(rr)
            hits=diverse([r['hot'] for r in rr],3)
            tracked=[follow(M,best[1],hit) for hit in hits]
            g['f']=max([g['f']]+[v[0] for v in tracked]);step['held']=g;step['tracked_physical_extrema']=tracked
            if g['g']<=peak+.001 and objective(g)<objective(current)-1e-9:
                controls=best[1];current=g;step.update(accepted=[best[2],best[3]],controls=controls,rows=rr)
                (out/'last-actual-local-world-control-on-the-contracted-sphere.json').write_text(json.dumps(dict(controls=controls,anchor=W.anchor,end=M.start)))
            else:
                hits=diverse(tracked+[r['hot'] for r in rr]+seeds,36)
                W=Window(M,26,41,.32,hits+new_neighborhood(rr),np.linspace(M.sh.start,M.start,9))
                H=Window(M,40,59,.737,hits+new_neighborhood(rr),np.linspace(M.sh.start,M.start,17))
        file.write_text(json.dumps(info));print('TRUE LAST-ARC HESSIAN WORLD CORRECTION',it,step.get('accepted'),step.get('held'),flush=True)
        if current['f']<.9982 or best is None:break
    B=Window(M,58,89,.859,seeds+new_neighborhood(H.measures(H.fields(controls),False)),np.linspace(M.sh.start,M.start,29))
    info['new_independent_all_time_rows']=B.measures(B.fields(controls),True)
    info['last_tracked_extrema']=[follow(M,controls,hit) for hit in diverse([r['hot'] for r in info['new_independent_all_time_rows']],6)]
    info['new_all_gates']=all(hit[0]<1 for hit in info['last_tracked_extrema']) and all(r['f']<1 and r['ordinary']<1.000003 and r['opposite']>.999997 and r['support']>M.r and r['mirror']>=0 for r in info['new_independent_all_time_rows'])
    file.write_text(json.dumps(info));print('INDEPENDENT 29 PHASE CURVATURE REPAIR',totals(info['new_independent_all_time_rows']),info['last_tracked_extrema'],flush=True)

def new_neighborhood(rows):
    _,t,y,u=max((r['hot'] for r in rows),key=lambda r:r[0])
    return [[1.01,t,max(0.,min(.995,y+dy)),u+du] for dy in (-.0015,0.,.0015) for du in (-.05,0.,.05)]

if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))