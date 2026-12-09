"""Perturb the area-preserving parallel physical return by compact Cartesian
maps in its actual tangent/curvature coordinates. Constrain full spectral
strain, both focal signs, and both ordered normal balls on the same field."""
from pathlib import Path
import gc,json
import numpy as np
from scipy.optimize import linprog
from scipy.interpolate import PchipInterpolator
from scipy.spatial import cKDTree
from constant_area_parallel_repair import Shape,Target,pos,scalar_jets,frame,material,report
R=0.263241983
def covariant(f,t,p,d):
    v=pos(f,t,p);D=v.dN;T=v.T;z=np.sqrt(1-2*d*v.H)
    A=(T+d*D)/z;B=-(A@D.transpose(0,2,1))
    W=np.empty((len(p),6,3));W[:,0]=(v.X+d*v.N)/z;W[:,1:3]=A
    W[:,3:]=B[:,[0,0,1],[0,1,1],None]*v.N[:,None,:]
    return W
def bump(t,center,width):
    if t==0 or t==1:return 0.
    return max(0.,1-((t-center)/width)**2)**4
def reps(score,q,count):
    seen=set();out=[]
    for j in np.argsort(-score):
        key=tuple(np.floor(25*q[j]).astype(int))
        if key in seen:continue
        seen.add(key);out.append(j)
        if len(out)==count:break
    return out
def choose(f,q,tg,a,off,times,old):
    out=[];gates=np.maximum(old[:,4],old[:,5]);strain=np.maximum(1-old[:,2],old[:,3]-1)
    def add(t,X,axis,dire,kind,tw):
        axis=axis/np.linalg.norm(axis);dire=dire/np.linalg.norm(dire)
        if not any(kind==k and abs(t-ct)<.021 and np.linalg.norm(X-c)<.16 and abs(axis@v)>.84 for ct,h,c,v,d,k,w in out):
            tw=min(tw,.985*t,.985*(1-t))
            if tw>1e-6:out.append((t,tw,X.copy(),axis.copy(),dire.copy(),kind,.29 if kind else .37))
    for j in np.unique(np.r_[np.argsort(-gates)[:34],np.argsort(-strain)[:16]]):
        t=times[j]
        if not 0<t<1:continue
        W=covariant(f,t,q,float(off(t)));N,rho,g,k,U=frame(W)
        for i in reps(abs(k).max(axis=1),q,4):
            a1=abs(k[i]).argmax();add(t,W[i,0],U[i,:,a1]@W[i,1:3],N[i],1,.075)
        Q=tg.Q;v,V=np.linalg.eigh((Q@g@Q.transpose(0,2,1))/a[:,None,None]);V=Q.transpose(0,2,1)@V
        for h,sgn in [(0,-1),(1,1)]:
            for i in reps(sgn*(v[:,h]-1),q,1):
                e=V[i,:,h]@W[i,1:3];add(t,W[i,0],e,e,0,.12)
    return out
class Phase:
 def __init__(self,f,t,q,n,tg,a,off,spec):
    self.t=t;self.q=q;self.n=n;self.Q=tg.Q/np.sqrt(a[:,None,None])
    self.W=covariant(f,t,q,float(off(t)));T=self.W[:,1:3];self.area=np.linalg.norm(np.cross(T[:n,0],T[:n,1]),axis=1).mean()
    bs=[];self.ids=[];self.dirs=[]
    for j,(ct,h,c,v,d,k,w) in enumerate(spec):
        h=bump(t,ct,h)
        if not h:continue
        idx=np.flatnonzero(np.sum((self.W[:,0]-c)**2,axis=1)<w*w)
        if not len(idx):continue
        sc=np.zeros((len(q),6));sc[idx]=h*scalar_jets(self.W[idx],k,c,v,w)
        bs.append(sc);self.ids.append(j);self.dirs.append(d)
    self.b=np.stack(bs,axis=1) if bs else np.zeros((len(q),0,6));self.dirs=np.array(self.dirs).reshape(-1,3);self.ids=np.asarray(self.ids,int);self.cnt=len(spec)
 def evaluate(self,coef,rows=False):
    W=self.W.copy()
    if len(self.ids):W+=np.einsum('nis,ic->nsc',self.b,coef[self.ids,None]*self.dirs,optimize=True)
    N,rho,g,k,v=frame(W);n=self.n;s=np.sqrt(self.area/rho[:n].mean());rad=R/s
    Q=self.Q;T=W[:,1:3];G=Q@g@Q.transpose(0,2,1);val,U=np.linalg.eigh(s*s*G);U=Q.transpose(0,2,1)@U
    X=W[:,0];tree=cKDTree(X);bs=[];ip=[]
    for sg in (-1,1):
       _,ii=tree.query(X+sg*rad*N,k=min(20,len(X)));d=X[ii]-X[:,None];dd=(d*d).sum(axis=2)
       score=2*sg*rad*np.einsum('nki,ni->nk',d,N)/np.maximum(dd,1e-20);score[dd<1e-12]=-np.inf
       j=score.argmax(axis=1);ip.append(ii[np.arange(len(X)),j]);bs.append(score[np.arange(len(X)),j])
    focus=rad*abs(k);ball=np.array(bs).T
    summary=[self.t,val[:,0].min(),val[:,1].max(),focus.max(),ball.max(),s]
    ir=np.unravel_index(focus.argmax(),focus.shape);ib=np.unravel_index(ball.argmax(),ball.shape)
    wit=self.q[[ir[0],ib[0],ip[ib[1]][ib[0]],val[:,0].argmin(),val[:,1].argmax()]].copy()
    if not rows or not len(self.ids):return summary,wit,[]
    b=self.b;dirs=self.dirs;dual=np.linalg.solve(g,T);tr=(b[:,:,1:3]*(dual@dirs.T).transpose(0,2,1)).sum(axis=2)
    dl=rho[:n]@tr[:n]/rho[:n].sum();row=[]
    def add(y,value,typ):
       z=np.zeros(self.cnt);z[self.ids]=y;row.append((z,value,typ))
    for h,sg in [(0,-1),(1,1)]:
       for i in reps(sg*(val[:,h]-1),self.q,4):
          e=U[i,:,h];value=val[i,h];dy=2*s*s*(b[i,:,1:3]@e)*(dirs@(e@T[i]))-value*dl
          add(sg*dy,sg*(value-1),'g')
       for i in reps(sg*k[:,h],self.q,5):
          e=v[i,:,h];hh=np.array([e[0]*e[0],2*e[0]*e[1],e[1]*e[1]])
          dd=dual[i]@(hh@W[i,3:]);y=(dirs@N[i])*(b[i,:,3:]@hh-b[i,:,1:3]@dd)-2*k[i,h]*(b[i,:,1:3]@e)*(dirs@(e@T[i]))
          add(sg*rad*(y+.5*k[i,h]*dl),sg*rad*k[i,h],'f')
       for i in reps(ball[:,h],self.q,5):
          j=ip[h][i];x=X[j]-X[i];d2=x@x;c=x@N[i];a=dual[i]@x
          y=(b[j,:,0]-b[i,:,0])*(dirs@(N[i]-2*c*x/d2))-(b[i,:,1:3]@a)*(dirs@N[i])
          add(2*rad*sg*y/d2+.5*ball[i,h]*dl,ball[i,h],'b')
    return summary,wit,row
def score(z):
 z=np.asarray(z);return np.array([max(1-z[:,1].min(),z[:,2].max()-1),z[:,3].max(),z[:,4].max()])
def main():
 p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
 base=np.load(p/'true_area_preserving_parallel_torus_schedule_and_one_positive_common_density.npz')
 f=Shape(p);f.setup({'control':base['reference_controls']});f.measure(0.);off=PchipInterpolator(base['time'],base['offset'])
 old=base['full_audit'][:,1,:];ts=old[:,0];extra=base['contact_points'];q=np.vstack((material((39,49),.717),extra))
 tg=Target(f,q);a,_=tg.price(base['density_controls']);spec=choose(f,q,tg,a,off,ts,old)
 selected=np.unique(np.r_[np.argsort(-np.maximum(old[:,4],old[:,5]))[:80],np.argsort(-np.maximum(1-old[:,2],old[:,3]-1))[:34],np.arange(0,len(ts),7),len(ts)-1])
 wq=material((27,35),.514);q=np.vstack((wq,extra));tg=Target(f,q);a,_=tg.price(base['density_controls'])
 bank=[Phase(f,t,q,len(wq),tg,a,off,spec) for t in ts[selected]]
 v=np.zeros(len(spec));hist=[]
 def allrows(v,der):return [ph.evaluate(v,der) for ph in bank]
 for k in range(8):
    z=allrows(v,True);pr=score([r[0] for r in z]);rows=[w for rr in z for w in rr[2]]
    geo=max(pr[1:])>=.99965;bound=max(.99960,max(pr[1:])+.000001);boundg=pr[0]+.00010
    A=np.array([np.r_[u,-u,-float((typ!='g')==geo)] for u,val,typ in rows])
    B=np.array([(0. if ((typ!='g')==geo) else (boundg if typ=='g' else bound))-val for u,val,typ in rows])
    m=len(v);res=linprog(np.r_[np.full(2*m,.00025),1.],A_ub=A,b_ub=B,bounds=[(0,.0035)]*(2*m)+[(.97,1.04) if geo else (.20,.70)],method='highs')
    if not res.success:hist.append([k,'lp',str(res.message)]);break
    dv=res.x[:m]-res.x[m:2*m];tries=[];ok=False
    for h in (1.,.5,.25,.125,.0625):
        y=np.rint((v+h*dv)*2**35)/2**35;c=score([r[0] for r in allrows(y,False)]);tries.append([h,*c.tolist()])
        if (geo and max(c[1:])<max(pr[1:])-1e-6 and c[0]<boundg) or (not geo and c[0]<pr[0]-1e-6 and max(c[1:])<bound):
            ok=True;v=y;break
    hist.append([k,pr.tolist(),ok,tries]);print('compact-parallel-world-step',hist[-1],flush=True)
    if not ok:break
 use=allrows(v,False);feet=np.unique(np.vstack([x[1] for x in use]),axis=0);del use,bank;gc.collect()
 # Include the entire earlier 400-time bank and its interleaved checks without
 # replacing any time with its closest stored neighbor.
 times=np.unique(np.r_[ts,(np.arange(83)+.679)/83]);r=material((55,69),.613);q=np.vstack((r,extra,feet));tg=Target(f,q);a,_=tg.price(base['density_controls'])
 data=[];marks=[]
 for t in times:
    ph=Phase(f,t,q,len(r),tg,a,off,spec);zz=[ph.evaluate(y) for y in [v*0,v]];data.append([h[0] for h in zz]);marks.append(zz[1][1])
 aa=np.array(data);ss=[score(aa[:,i]) for i in (0,1)];specarr=np.array([[t,h,*c,*a,*d,k,w] for t,h,c,a,d,k,w in spec])
 np.savez_compressed(o/'time_localized_ambient_second_jet_controls_on_the_actual_area_normalized_parallel_torus.npz',control=v,spec=specarr,reference=base['reference_controls'],density=base['density_controls'],offset=base['offset'],time=base['time'],held=aa,witness=marks)
 summary=dict(fields=len(v),active=int(np.count_nonzero(v)),work_times=len(selected),held_times=len(times),held_points=len(q),history=hist,
     original_and_new_held=[x.tolist() for x in ss],old_and_new_focal_times=[float(times[aa[:,i,3].argmax()]) for i in range(2)],radius=R,
     constant_area='World map has integral area correction using the actual unperturbed parallel area divided by its deformed area. Reported values use the registered mesh quadrature.',
     endpoints_preserved=all(bump(0.,s[0],s[1])==0 and bump(1.,s[0],s[1])==0 for s in spec))
 report(o,'compact-world-corrections-on-the-parallel-torus-with-full-registered-metric-and-balls.json',summary)
 print('physical-geodesic-jet-parallel-repair', {k:v for k,v in summary.items() if k!='history'},flush=True)
if __name__=='__main__':main()
