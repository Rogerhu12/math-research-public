"""Exchange complete physical peaks of one fixed material map without changing the Cartesian Fourier source."""
from pathlib import Path
import argparse,hashlib,json
import numpy as np
from scipy.interpolate import BSpline
from c9e73f4a_native_cartesian import BANDS,RELEASE,Frame,WorldBank,fit,observations,restored,world
from c9e73f4a_transport_solve import fg
class StreamFrame(Frame):
    def block(self,z,sl):
        C=z.reshape(3,-1,self.m)
        from c9e73f4a_native_cartesian import ORDER
        return np.stack([self.X[k,sl]+np.stack([self.B[a][sl]@C[j]@self.T[j][b].T for j in range(3)],axis=-1) for k,(a,b) in enumerate(ORDER)])
    def diag(self,z,detail=False):
        rows=range(0,len(self.t),18);peak=inv=cur=rad=total=0.;ee=[];kk=[];dd=[]
        for i in rows:
            sl=slice(i,i+18);e,k,d=self.values(self.block(z,sl),self.W[sl])
            peak=max(peak,float(abs(e).max()));inv=max(inv,float(abs(1/(1+e)-1).max()));cur=max(cur,float(k.max()));rad=max(rad,float(d.max()));total+=float(np.sum(e*e))
            if detail:ee.append(e);kk.append(k);dd.append(d)
        out=np.array([peak,inv,cur,rad,2*cur*rad,np.sqrt(total/(2*len(self.t)*len(self.u)))])
        return (out,(np.concatenate(ee,axis=1),np.concatenate(kk),np.concatenate(dd))) if detail else out

class Fixed:
    def __init__(self,g,ch,c):
        self.g=g;self.ch=ch;self.c=c;ar=ch.R
        self.ref=BSpline(ar.t,ar.c@np.column_stack((c[ch.nv+ch.nq:ch.nv+ch.nq+ch.nr],c[-ch.nr:])),ar.k)
        t=np.array([.0029,.1,.2284090909090909,.341,.701]);u=np.array([0.,.44,1.43])
        raw,ref=observations(g,ch,c,t,u);world0,W=self.rows(t,u)
        if np.max(abs(W-ref))>2e-11 or np.max(abs(raw-world0))>2e-12:raise ArithmeticError('fixed material reconstruction changed')
    def rows(self,t,u):
        g,ch,c=self.g,self.ch,self.c
        old=ch.basis;ch.basis=lambda t,u:([],[])
        try:b=WorldBank(g,ch,t,u)
        finally:ch.basis=old
        ff=[]
        for B,k,coef,odd in [(ch.V,ch.k,c[:ch.nv],False),(ch.Q,ch.k[1:],c[ch.nv:ch.nv+ch.nq],True)]:
            C=coef.reshape(-1,len(k));p=k[:,None]*u
            T=np.sin(p) if odd else np.cos(p);D=k[:,None]*(np.cos(p) if odd else -np.sin(p))
            a=fg.meridian(B,t)@C;d=fg.meridian(B,t,1)@C;ff.extend([(a@T).ravel(),(d@T).ravel(),(a@D).ravel()])
        v,vt,vu,_,qt,qu=b.base+np.stack(ff);p=self.ref(np.clip(v,ch.R.t[0],1.))*(v>=ch.R.t[0])[:,None]
        w=fg.cut(v,ch.flat,.91)[0];R=w*ch.fixed_radius+(1-w)*(ch.rho+ch.L*(1-v))+p[:,0];A=ch.L+p[:,1]
        w=fg.cut(v,ch.hard,ch.transition)[0];R=w*ch.fixed_radius+(1-w)*R;A=w*ch.L+(1-w)*A
        M=np.stack([A*vt,A*vu,R*qt,R*qu],axis=-1).reshape(-1,2,2);W=np.linalg.inv(M).reshape(len(t),len(u),2,2)
        if not np.all(np.isfinite(W)):raise ValueError('material frame')
        return world(g,t,u),W
    def frame(self,t,u,bands):
        ww=[];xx=[]
        for j in range(0,len(t),8):
            x,w=self.rows(t[j:j+8],u);xx.append(x);ww.append(w)
        return StreamFrame(t,u,np.concatenate(xx,axis=1),np.concatenate(ww,axis=0),bands)

def original_grid(g,ch):
    a,u1=fg.grid(g,ch,42,1);b,u2=fg.grid(g,ch,56,3);v=ch.guide.t;v=np.unique(np.r_[v,v[:-1]+.5*np.diff(v)])
    l=np.unique(np.r_[0.,*[np.linspace(0,x,13) for x in (.0035,.006,.045,.18)]])
    return np.unique(np.r_[a,b,v,v[:-1]+.37*np.diff(v),l,1-l]),np.unique(np.r_[u1,u2,np.linspace(0,np.pi/2,80),(np.arange(79)+.37)*np.pi/2/79])

def survey(f,t,u,bands,states):
    hits=[dict(peak=-1.,physical_relative=0.,kappa=0.,radius=0.,sum=0.,where=None) for z in states]
    for i in range(0,len(t),6):
        tt=t[i:i+6];x,w=f.rows(tt,u);p=StreamFrame(tt,u,x,w,bands)
        for h,z in zip(hits,states):
            d,(e,kk,rr)=p.diag(z,True)
            if d[0]>h['peak']:
                a,b,c=np.unravel_index(abs(e).argmax(),e.shape);h.update(peak=d[0],where=[int(a),float(tt[b]),float(u[c])])
            if d[2]>h['kappa']:
                b0,c0=np.unravel_index(kk.argmax(),kk.shape);h['kappa_location']=[float(tt[b0]),float(u[c0])]
            if d[3]>h['radius']:
                b0,c0=np.unravel_index(rr.argmax(),rr.shape);h['radius_location']=[float(tt[b0]),float(u[c0])]
            h['physical_relative']=max(h['physical_relative'],d[1]);h['kappa']=max(h['kappa'],d[2]);h['radius']=max(h['radius'],d[3]);h['sum']+=d[5]**2*len(tt)*len(u)
    for h in hits:h['rms']=np.sqrt(h.pop('sum')/(len(t)*len(u)));h['kD']=2*h['kappa']*h['radius']
    return hits
def ray_survey(f,t,u,bands,states,steps):
    peak=np.zeros((len(states),len(steps)));where=np.zeros((*peak.shape,2))
    for i in range(0,len(t),7):
        tt=t[i:i+7];X,W=f.rows(tt,u);bank=Frame(tt,u,X,W,bands)
        def white(T,U):
            return T*W[...,0,0,None]+U*W[...,1,0,None],T*W[...,0,1,None]+U*W[...,1,1,None]
        dot=lambda x,y:np.sum(x*y,axis=-1)
        T,U=white(X[1],X[2]);base=(dot(T,T)-1,dot(T,U),dot(U,U)-1)
        for h,z in enumerate(states):
            C=z.reshape(3,len(bands),bank.m)
            rates=[np.stack([bank.B[ds]@C[j]@bank.T[j][du].T for j in range(3)],axis=-1) for ds,du in ((1,0),(0,1))]
            P,Q=white(*rates);b1=(2*dot(T,P),dot(T,Q)+dot(P,U),2*dot(U,Q));b2=(dot(P,P),dot(P,Q),dot(Q,Q))
            for j,a in enumerate(steps):
                v,b,d=[x+a*y+a*a*zq for x,y,zq in zip(base,b1,b2)];op=.5*(abs(v+d)+np.hypot(v-d,2*b));pk=op.max()
                if pk>peak[h,j]:
                    k,l=np.unravel_index(op.argmax(),op.shape);peak[h,j]=pk;where[h,j]=tt[k],u[l]
    return peak,where
def invoke(args,pilot=None):
    g,ch,c=restored(args);f=Fixed(g,ch,c);bands=BANDS+RELEASE
    t=np.unique(np.r_[0.,1.,np.linspace(0,1,121),g.base.ends,g.sp.t,g.conformal_breaks,.08923911051063052,.04522727272727273,.3754184275081755])
    u=np.unique(np.r_[np.linspace(0,np.pi/2,121),.11802316506648582,.8283917099791759,.07376869063175646])
    if pilot is None:
        oldX,oldW=observations(g,ch,c,t,u);base=Frame(t,u,oldX,oldW,BANDS)
    else:base=f.frame(t,u,BANDS)
    I=np.unique(np.r_[np.arange(0,len(t),2),len(t)-1,np.searchsorted(t,[.08923911051063052,.04522727272727273,.3754184275081755])])
    J=np.unique(np.r_[np.arange(0,len(u),2),len(u)-1,np.searchsorted(u,[.11802316506648582,.8283917099791759,.07376869063175646])])
    if pilot is None:
        train=Frame(t[I],u[J],base.X[:,I[:,None],J],base.W[I[:,None],J]);z0=np.zeros(base.n)
        for tr in (train,base,base):z0=fit(tr,base,z0,2)
    else:
        with np.load(pilot,allow_pickle=False) as st:
            if str(st['parent'])!=hashlib.sha256(args.state.read_bytes()).hexdigest() or str(st['metric'])!=hashlib.sha256(args.frozen.read_bytes()).hexdigest():raise ValueError('pilot')
            z0=st['coefficients']
    z=np.zeros((3,len(bands),base.m));z[:,:len(BANDS)]=z0.reshape(3,len(BANDS),base.m);z=z.ravel()
    err=np.max(abs(Frame(t,u,base.X,base.W,bands).full(z)-base.full(z0)))
    if err>2e-12:raise ValueError('Cartesian six-jet transfer')
    ident=hashlib.sha256(args.frozen.read_bytes()).hexdigest();parent=hashlib.sha256(args.state.read_bytes()).hexdigest()
    def save(name,zz,stats=[]):
        tmp=args.output/(name+'.tmp.npz');np.savez_compressed(tmp,coefficients=zz,bands=bands,modes=6,parent=parent,metric=ident,guard=stats);tmp.replace(args.output/(name+'.npz'))
    save('warm',z);del base
    node=(1-np.cos(np.linspace(0,np.pi,15)))/2
    gt=np.unique(np.r_[t,.5*(t[1:]+t[:-1]),*[a+(b-a)*node for a,b in bands],.13075757575757574,.12375])
    gu=np.unique(np.r_[u,.5*(u[1:]+u[:-1]),21.75*np.pi/512]);zt=z.copy();counter=0;candidates=[zt]
    for j in range(3):
        guard=f.frame(gt,gu,bands);before=guard.diag(z)
        def accepted(zz,stats):
            nonlocal counter
            counter+=1;save('latest',zz,stats)
        z=fit(guard,guard,z,2,accepted);after=guard.diag(z);del guard
        wt=np.unique(np.r_[gt,gt[:-1]+(.37 if j%2==0 else .63)*np.diff(gt)]);wu=np.unique(np.r_[gu,gu[:-1]+(.37 if j%2==0 else .63)*np.diff(gu)])
        scan=survey(f,wt,wu,bands,[0*z,zt,z]);print(json.dumps(dict(stage='exchange',round=j,working=[len(gt),len(gu)],shifted=[len(wt),len(wu)],accepted=counter,before=before.tolist(),after=after.tolist(),actual=scan)),flush=True)
        moving=[site for e in scan for site in (e['where'][1:],e['kappa_location'],e['radius_location'])]
        gt=np.unique(np.r_[gt,[p[0] for p in moving]]);gu=np.unique(np.r_[gu,[p[1] for p in moving]])
        save('round'+str(j+1),z,after);candidates.append(z.copy())
    tt,uu=original_grid(g,ch);dt=np.unique(np.r_[gt,gt[:-1]+.213*np.diff(gt)]);du=np.unique(np.r_[gu,gu[:-1]+.213*np.diff(gu)])
    steps=np.array([0.,.0625,.125,.25,.5,.75,1.])
    old,wo=ray_survey(f,tt,uu,bands,candidates,steps);new,wn=ray_survey(f,dt,du,bands,candidates,steps)
    print(json.dumps(dict(stage='two_full_ray_surveys',original_grid=[len(tt),len(uu)],independent_grid=[len(dt),len(du)],amplitudes=steps.tolist(),original=old.tolist(),independent=new.tolist())),flush=True)
    if len(tt)!=4886 or len(uu)!=253 or max(abs(old[:,0]-.0038812803557163756))>3e-11:raise ArithmeticError('original material audit did not reproduce')
    rank=np.maximum(old/old[0,0],new/new[0,0]);rank[:,0]=np.inf
    for rr in np.argsort(rank.ravel())[:3]:
        h,a=np.unravel_index(rr,rank.shape)
        if rank[h,a]>=1:break
        trial=candidates[h]*steps[a];old_geom=survey(f,tt,uu,bands,[trial])[0];new_geom=survey(f,dt,du,bands,[trial])[0]
        print(json.dumps(dict(stage='prospective_shape',epoch=int(h),multiplier=float(steps[a]),old=old_geom,independent=new_geom)),flush=True)
        if max(old_geom['kD'],new_geom['kD'])>=9.99995:continue
        save('finite-winner',trial)
        print(json.dumps(dict(stage='finite_winner',epoch=int(h),multiplier=float(steps[a]),old_peak=float(old[h,a]),independent_peak=float(new[h,a]),relative_score=float(rank[h,a]))),flush=True)
        return
    print(json.dumps(dict(stage='no_joint_finite_winner',working_states_saved=len(candidates))),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for v in 'source warm collar state anchor frozen guide harmonic carrier metadata output'.split():p.add_argument(v,type=Path)
    p.add_argument('--pilot',type=Path);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True);invoke(a,a.pilot)
