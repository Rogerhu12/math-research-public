"""Fit one globally positive material metric induced by an explicit product
map on the recently repaired parallel torus. Every update keeps the
three-dimensional movie and both endpoint material registrations unchanged.
The target has the genuine initial area and a directly evaluable curvature."""
from pathlib import Path
import gc,json
import numpy as np
from scipy.optimize import linprog
from scipy.interpolate import PchipInterpolator
from compact_world_parallel_repair import Phase
from constant_area_parallel_repair import Shape,Target,pos,reg_jet,material,report
from geometry import Basis
GSH=(7,9)
def base_functions(f,p):
 out=[];ini=[];lower=[]
 for t in (0.,1.):
    b=pos(f,t,p);T,H=reg_jet(b,dict(W=b.W,s=b.s));Z=np.concatenate((T,H),axis=1)
    axes=list(np.eye(3))
    for i,j in ((0,1),(0,2),(1,2)):
        for sg in [-1,1]:axes.append((np.eye(3)[i]+sg*np.eye(3)[j])/np.sqrt(2))
    out.append(Z@np.array(axes).T);ini.extend([.5]*3+[0.]*6);lower.extend([.035]*3+[0.]*6)
 B=Basis(p,*GSH,2);jets=np.stack([b.toarray() for b in B.b[1:6]],axis=1).reshape(len(p),5,*GSH)
 for dx,dy in ((0,0),(1,1),(1,-1)):
    z=jets if (dx,dy)==(0,0) else (jets+np.roll(jets,(dx,dy),axis=(2,3)))
    out.append(.65*z.reshape(len(p),5,-1));ini.extend([0.]*np.prod(GSH));lower.extend([0.]*np.prod(GSH))
 Z=np.concatenate(out,axis=2);x,y,xx,xy,yy=np.moveaxis(Z,1,0)
 return np.stack([x*x,x*y,y*y,xx*x,xx*y,xy*x,xy*y,yy*x,yy*y,xx*yy-xy*xy],axis=1),np.array(ini),np.array(lower)
def gd(h):
 return h[...,0]*h[...,2]-h[...,1]**2
def curvature(h,s):
 x,b,y,j0,j1,l0,l1,m0,m1,v=np.moveaxis(h,-1,0);a,ax,ay,axx,axy,ayy=np.moveaxis(s,-1,0)
 det=x*y-b*b;iv=y/det;iu=-b/det;iw=x/det
 def bil(a,b,c,d):return iv*a*c+iu*(a*d+b*c)+iw*b*d
 k=(v-bil(j0,j1,m0,m1)+bil(l0,l1,l0,l1))/det
 div0=iv*j0+2*iu*l0+iw*m0;div1=iv*j1+2*iu*l1+iw*m1
 lap=iv*axx+2*iu*axy+iw*ayy-bil(ax,ay,div0,div1)
 return k/a-lap/(2*a*a)+bil(ax,ay,ax,ay)/(2*a**3)
class Goal:
 def __init__(self,f,p,dc):
    self.B,self.init,self.floor=base_functions(f,p)
    self.s=np.stack([u@dc for u in Basis(p,11,13,2).b],axis=1);self.p=p
 def raw(self,c):return self.B@c
 def integral(self,c):
    h=self.raw(c)[:,:3];det=gd(h);vol=self.s[:,0]*np.sqrt(det)
    cof=np.stack((h[:,2],-2*h[:,1],h[:,0]),axis=1)/det[:,None]
    dlog=np.einsum('n,nj,nji->i',vol,cof,self.B[:,:3])/(2*vol.sum())
    return vol.mean(),dlog
 def at(self,c,sc):
    z=self.raw(c);a=self.s[:,0];m=(sc*a)[:,None]*z[:,:3];return m,curvature(z,self.s)/sc
def eig_bank(G,h):
 det=gd(h);tr=(G[:,:,0]*h[:,2]-2*G[:,:,1]*h[:,1]+G[:,:,2]*h[:,0])/det
 prod=gd(G)/det;root=np.sqrt(np.maximum(0,tr**2-4*prod));hi=(tr+root)/2;lo=prod/hi
 n=np.arange(len(h));i=lo.argmin(axis=0);j=hi.argmax(axis=0)
 return lo[i,n],hi[j,n],i,j
def mat(h):
 return h[..., [0,1,1,2]].reshape(*h.shape[:-1],2,2)
def sparse_peaks(x,p,top=120):
 hi=list(np.argsort(-x)[:top]);key=np.floor(p*[15,17]).astype(int)@np.array([17,1])
 for k in np.unique(key):
    ids=np.flatnonzero(key==k);hi.append(ids[x[ids].argmax()])
 return np.unique(hi)
def prices(goal,quad,A0,G,c,rad,grad=False):
 area,dl=quad.integral(c);scale=A0/area;h,k=goal.at(c,scale);k=rad**2*k
 lo,hi,li,ui=eig_bank(G,h);err=max(1-lo.min(),hi.max()-1)
 z=[err,abs(k).max(),lo.min(),hi.max(),scale]
 if not grad:return z
 J=[];v=[];types=[];Q=np.linalg.inv(np.linalg.cholesky(mat(h)));ar=goal.s[:,0]
 for a,se,ix,sg in [(lo,1-lo,li,-1),(hi,hi-1,ui,1)]:
    ids=sparse_peaks(se,goal.p);A=mat(G[ix[ids],ids]);q=Q[ids]
    vals,U=np.linalg.eigh(q@A@q.transpose(0,2,1));u=q.transpose(0,2,1)@U[:,:,0 if sg<0 else 1,None];u=u[:,:,0]
    E=np.stack([u[:,0]**2,2*u[:,0]*u[:,1],u[:,1]**2],axis=1)
    J0=(scale*ar[ids,None])*np.einsum('ni,nij->nj',E,goal.B[ids,:3])
    J.extend(sg*(-a[ids,None])*(J0-dl));v.extend(se[ids]);types.extend([0]*len(ids))
 ids=sparse_peaks(abs(k),goal.p,50);zz=goal.raw(c)[ids];b=goal.B[ids].transpose(0,2,1);dc=1e-23
 DK=rad**2*curvature(zz[:,None,:]+1j*dc*b,goal.s[ids,None,:]).imag/(scale*dc)+k[ids,None]*dl
 J.extend(np.sign(k[ids,None])*DK);v.extend(abs(k[ids]));types.extend([1]*len(ids))
 return z,np.array(J),np.array(v),np.array(types)
def physical(f,ts,p,n,tg,dc,interp,spec,c):
    old,_=tg.price(dc);bank=[]
    for t in ts:
        z=Phase(f,t,p,n,tg,old,interp,spec);W=z.W.copy()
        if len(z.ids):W+=np.einsum('nis,ic->nsc',z.b,c[z.ids,None]*z.dirs,optimize=True)
        T=W[:,1:3];g=T@T.transpose(0,2,1);rho=np.sqrt(np.linalg.det(g))
        bank.append((z.area/rho[:n].mean())*g[:,[0,0,1],[0,1,1]])
    return np.array(bank)
def unpack(raw):
 return [(z[0],z[1],z[2:5],z[5:8],z[8:11],int(z[11]),z[12]) for z in raw]
def main():
 p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
 k=np.load(p/'time_localized_ambient_second_jet_controls_on_the_actual_area_normalized_parallel_torus.npz');old=np.load(p/'true_area_preserving_parallel_torus_schedule_and_one_positive_common_density.npz')
 f=Shape(p);f.setup({'control':k['reference']});f.measure(0.);dc=k['density'];off=PchipInterpolator(k['time'],k['offset']);spec=unpack(k['spec']);r=.263241983
 ts=k['held'][:,1,0];allw=k['witness'].reshape(-1,2);extra=np.unique(allw,axis=0)
 grid=material((31,37),.215);q=np.vstack((grid,extra));goal=Goal(f,q,dc);quad=Goal(f,material((49,59),.332),dc)
 workt=np.unique(np.r_[ts[::3],ts[-1],ts[np.argsort(-(k['held'][:,1,2]-1))[:45]],ts[np.argsort(k['held'][:,1,1])[:45]]])
 G=physical(f,workt,q,len(grid),Target(f,q),dc,off,spec,k['control']);c=goal.init.copy();A0=f.area0;hist=[]
 original,kk=Target(f,q).price(dc);tg=Target(f,q);S=np.linalg.inv(tg.Q);startH=(original[:,None,None])*(S@S.transpose(0,2,1));base=goal.raw(c)[:,:3]*original[:,None]
 if np.max(abs(startH[:,[0,0,1],[0,1,1]]-base))>2e-11:raise ArithmeticError('baseline two-jet tensor')
 test=(np.arange(len(c))%11+1)/900.;a0,da=quad.integral(c);step=2e-6
 if abs((np.log(quad.integral(c+step*test)[0])-np.log(quad.integral(c-step*test)[0]))/(2*step)-da@test)>3e-7:raise ArithmeticError('target area derivative')
 for i in range(14):
    a,J,b,typ=prices(goal,quad,A0,G,c,r,True);m=len(c);cap=max(.998,a[1]+.0001);trust=.095 if i<3 else .055
    mask=(typ==0).astype(float);M=np.column_stack((J,-J,-mask));rhs=(1-mask)*cap-b
    res=linprog(np.r_[np.full(2*m,.0004),1.],A_ub=M,b_ub=rhs,bounds=[(0,trust)]*m+[(0,min(trust,max(0.,x-y))) for x,y in zip(c,goal.floor)]+[(.10,.85)],method='highs')
    if not res.success:hist.append([i,'lp',res.message]);break
    v=res.x[:m]-res.x[m:2*m];tries=[];ok=False
    for h in (1.,.5,.25,.125,.0625,.03125):
        y=np.maximum(goal.floor,np.rint((c+h*v)*2**34)/2**34);pr=prices(goal,quad,A0,G,y,r);tries.append([h,*pr])
        if pr[0]<a[0]-2e-6 and pr[1]<=cap+.00012:c=y;ok=True;break
    hist.append([i,ok,tries]);print('positive-product-target-step',i,ok,a,tries[-1],flush=True)
    if not ok:break
 del goal,quad,G;gc.collect()
 st=np.unique(np.r_[ts,(np.arange(91)+.138)/91]);grid=material((57,71),.813);p0=np.vstack((grid,extra));tg=Target(f,p0)
 goal=Goal(f,p0,dc);quad=Goal(f,material((83,97),.442),dc);G=physical(f,st,p0,len(grid),tg,dc,off,spec,k['control']);a,_=tg.price(dc)
 S=np.linalg.inv(tg.Q);H=S@S.transpose(0,2,1);ll,uu,*_=eig_bank(G,a[:,None]*H[:,[0,0,1],[0,1,1]])
 rr=dict(controls=len(c),nonzero=int(np.count_nonzero(c)),work_times=len(workt),held_times=len(st),held_points=len(p0),area_quadrature=len(quad.p),unchanged_physical_parent=True,
     prior_fixed_target_error=max(1-ll.min(),uu.max()-1),area_normalized_initial_product=prices(goal,quad,A0,G,goal.init,r),
     final_area_normalized_product=prices(goal,quad,A0,G,c,r),reference_initial_area=A0,min_coordinate_floor=float(c[:3].min()),history=hist)
 np.savez_compressed(out/'globally_positive_area_normalized_product_metric_on_the_actual_compact_world_torus.npz',controls=c,anchor=k['control'],density=dc,frames=st,report=np.array(rr['final_area_normalized_product']))
 report(out,'new-positive-product-metric-including-its-real-curvature-on-the-repaired-torus.json',rr)
 print('complete-area-constrained-product-metric',{z:v for z,v in rr.items() if z!='history'},flush=True)
if __name__=='__main__':main()
