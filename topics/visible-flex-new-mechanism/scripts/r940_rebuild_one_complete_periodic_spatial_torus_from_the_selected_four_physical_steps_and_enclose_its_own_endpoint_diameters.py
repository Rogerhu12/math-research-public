"""Build a complete periodic spatial Hermite torus from the true returned nodal jets and audit its own geometry."""
from fractions import Fraction as Q
from itertools import product
from math import comb,isqrt
from pathlib import Path
import json
import numpy as np
N,M=49,31
SHIFT=(Q(2717,10000),Q(8179,10000))
UNIT=2**35
DEN=48*400*UNIT
SECOND=((0,0),(0,1),(1,1))
OUT="entire-biquintic-spatial-torus-from-the-actual-four-world-steps-on-the-fine-returned-grid"
def tr(x):return np.swapaxes(x,-1,-2)
def jmul(x,y):
    a=np.empty_like(x*y);a[:,0]=x[:,0]*y[:,0]
    for j in (1,2):a[:,j]=x[:,j]*y[:,0]+x[:,0]*y[:,j]
    for k,(u,v) in enumerate(SECOND,3):
        a[:,k]=x[:,k]*y[:,0]+x[:,0]*y[:,k]+x[:,u+1]*y[:,v+1]+x[:,v+1]*y[:,u+1]
    return a
def scalar(x,mode):
    v=x[:,0]
    if mode=="log":f=np.log(v);d=1/v;h=-d*d
    elif mode=="exp":f=np.exp(v);d=f;h=f
    else:f=v**mode;d=mode*v**(mode-1);h=mode*(mode-1)*v**(mode-2)
    a=x.copy();a[:,0]=f
    for j in (1,2):a[:,j]=d*x[:,j]
    for k,(u,w) in enumerate(SECOND,3):a[:,k]=d*x[:,k]+h*x[:,u+1]*x[:,w+1]
    return a
def metric_coordinates(H):
    a=scalar(H[:,:,0,0],.5);b=jmul(H[:,:,0,1],scalar(a,-1))
    c=H[:,:,1,1]-jmul(b,b)
    return np.stack((.5*scalar(H[:,:,0,0],"log"),b,.5*scalar(c,"log")),axis=2)
def gram_from_log(T):
    L=np.zeros((len(T),2,2));L[:,0,0]=np.exp(T[:,0,0]);L[:,1,0]=T[:,0,1];L[:,1,1]=np.exp(T[:,0,2])
    return L@tr(L)
def registry(z):
    g=np.array([N,M]);v=z*g-np.array(list(map(float,SHIFT)))
    i=np.rint(v).astype(int);keep=abs(v-i).max(axis=1)<1e-9
    a=np.full((N,M),-1);a[i[keep,0]%N,i[keep,1]%M]=np.flatnonzero(keep)
    if np.min(a)<0:raise ArithmeticError(("missing genuine regular lattice sites",int((a<0).sum())))
    return a,np.flatnonzero(~keep)
def fixed_nodal(w,idx):
    scale=np.array((1,1/N,1/M,1/N**2,1/(N*M),1/M**2))
    a=w[idx]*scale[None,None,:,None]
    if not np.isfinite(a).all() or abs(a).max()>20000:raise ArithmeticError("scaled input outside integer budget")
    return np.rint(a*UNIT).astype(np.int64)
def df(a,axis):
    return -np.roll(a,-2,axis)+8*np.roll(a,-1,axis)-8*np.roll(a,1,axis)+np.roll(a,2,axis)
def d2(a,axis):
    return -np.roll(a,-2,axis)+16*np.roll(a,-1,axis)-30*a+16*np.roll(a,1,axis)-np.roll(a,2,axis)
def net(w,factor):
    v={(0,0):48*w[:,:,0],(1,0):48*w[:,:,1],(0,1):48*w[:,:,2],(2,0):48*w[:,:,3],(1,1):48*w[:,:,4],(0,2):48*w[:,:,5]}
    v[2,1]=2*factor*df(w[:,:,3],1);v[1,2]=2*factor*df(w[:,:,5],0)
    v[2,2]=factor*(d2(w[:,:,3],1)+d2(w[:,:,5],0))
    hi=max(int(np.max(abs(q))) for q in v.values())
    if hi>=(2**63-1)//841:raise ArithmeticError("integer Bezier coefficient range")
    weights=[(0,[20]),(0,[20,4]),(0,[20,8,1]),(1,[20,-8,1]),(1,[20,-4]),(1,[20])]
    B=np.zeros((N,M,6,6,3),dtype=np.int64)
    for u,(su,wu) in enumerate(weights):
        for t,(sv,wv) in enumerate(weights):
            x=sum(wu[i]*wv[j]*v[i,j] for i in range(len(wu)) for j in range(len(wv)))
            B[:,:,u,t]=np.roll(x,(-su,-sv),axis=(0,1))
    return B
def degt(u,n):
    return np.column_stack([comb(n,j)*u**j*(1-u)**(n-j) for j in range(n+1)])
def basis(t,n):
    b=degt(t,5);v=degt(t,4);s=degt(t,3)
    d=np.zeros_like(b);d[:,1:]+=5*n*v;d[:,:-1]-=5*n*v
    h=np.zeros_like(b);h[:,2:]+=20*n*n*s;h[:,1:-1]-=40*n*n*s;h[:,:-2]+=20*n*n*s
    return b,d,h
class Evaluation:
    def __init__(self,z):
        x=z*np.array([N,M])-np.array(list(map(float,SHIFT)));k=np.floor(x).astype(int)
        self.i=k[:,0]%N;self.j=k[:,1]%M;u=x-k;a=basis(u[:,0],N);b=basis(u[:,1],M)
        self.B=np.stack([a[i][:,:,None]*b[j][:,None,:] for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)
    def eval(self,net):
        return np.einsum("psij,pijc->psc",self.B,net[self.i,self.j].astype(float)/DEN,optimize=True)
def geometric(w,H):
    T=w[:,1:3];G=T@tr(T);t=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(t,axis=1)
    if np.min(area)<=1e-12:return dict(rank=False,worst_focal=None)
    n=t/area[:,None];b=np.einsum("pi,pai->pa",n,w[:,3:6])
    B=b[:,[0,1,1,2]].reshape(-1,2,2)
    L=np.linalg.inv(np.linalg.cholesky(G));k=np.linalg.eigvalsh(L@B@tr(L))
    A=np.linalg.inv(np.linalg.cholesky(H));log=np.log(np.linalg.eigvalsh(A@G@tr(A)))
    return dict(rank=True,min_area=float(area.min()),peak_log=float(abs(log).max()),squared=float(np.sum(log*log)),
               n=int(log.size),worst_focal=float(.9531*abs(k).max()),worst_site=int(np.unravel_index(abs(k).argmax(),k.shape)[0]))
def upper_sqrt(q):
    scale=10**10;q=Q(q);v=isqrt((q.numerator*scale*scale)//q.denominator)
    return Q(v+int(v*v*q.denominator<q.numerator*scale*scale),scale)
def lower_sqrt(q):
    scale=10**10;q=Q(q);return Q(isqrt((q.numerator*scale*scale)//q.denominator),scale)
class Node:
    def __init__(self,xy):
        self.lo=list(map(int,xy.min(axis=0)));self.hi=list(map(int,xy.max(axis=0)))
        self.size=len(xy);self.xy=None
        if self.size<=12:self.xy=xy.tolist();return
        ax=int(np.argmax(np.subtract(self.hi,self.lo)));n=len(xy)//2;i=np.argpartition(xy[:,ax],n)
        self.a=Node(xy[i[:n]]);self.b=Node(xy[i[n:]])
def farthest(xy):
    root=Node(np.unique(xy.reshape(-1,3),axis=0));best=0;visits=0
    def upper(a,b):
        return sum(max(abs(x-y),abs(u-v))**2 for x,y,u,v in zip(a.lo,b.hi,a.hi,b.lo))
    def visit(a,b,up):
        nonlocal best,visits
        if up<=best:return
        visits+=1
        if a.xy is not None and b.xy is not None:
            for p in a.xy:
                for q in b.xy:
                    best=max(best,sum((u-v)**2 for u,v in zip(p,q)))
            return
        if a is b:pairs=[(a.a,a.a),(a.a,a.b),(a.b,a.b)]
        elif a.xy is None and (b.xy is not None or a.size>=b.size):pairs=[(a.a,b),(a.b,b)]
        else:pairs=[(a,b.a),(a,b.b)]
        for u,p,q in sorted([(upper(p,q),p,q) for p,q in pairs],key=lambda v:-v[0]):visit(p,q,u)
    visit(root,root,upper(root,root));return best,visits
def at_mark(B,uv):
    q=[];k=[]
    for a,n,s in zip(uv,(N,M),SHIFT):
        x=Q.from_float(float(a))*n-s;i=x.numerator//x.denominator;z=x-i
        k.append(i%n);q.append([comb(5,l)*z**l*(1-z)**(5-l) for l in range(6)])
    cell=B[k[0],k[1]]
    return [sum(q[0][i]*q[1][j]*int(cell[i,j,d])/DEN for i,j in product(range(6),repeat=2)) for d in range(3)]
def endpoint(P,E,marks):
    D,calls=farthest(P);d0=upper_sqrt(Q(D,DEN**2))
    e,c2=farthest(E[:,:,0,0,:]);d1=lower_sqrt(Q(e,DEN**2))
    Qs=[]
    for net in (P,E):
        a,b=[at_mark(net,m) for m in marks]
        src=sum((x-y)**2 for x,y in zip(a,b));Qs.append((lower_sqrt(src),upper_sqrt(src)))
    m=max(Qs[1][0]-Qs[0][1],Qs[0][0]-Qs[1][1])/2
    return dict(initial_control_hull_diameter_upper=str(d0),terminal_nodal_diameter_lower=str(d1),
        material_lower=str(m),image_lower=str((d1-d0)/2),diameter_exact_tree_visits=[calls,c2],
        endpoint_chord_intervals=[[str(a),str(b)] for a,b in Qs],working_radius=float(d0/10))
def lattice(dx,dy):
    x,y=np.meshgrid((np.arange(N)+float(SHIFT[0])+dx)/N,(np.arange(M)+float(SHIFT[1])+dy)/M,indexing="ij")
    return np.column_stack((x.ravel()%1,y.ravel()%1))
def main():
    path=Path("parent")
    state=json.loads(next(path.glob("*.json")).read_text())
    if not state["complete"] or state["accepted_physical_layers"]!=4:raise ValueError("require the entire four-layer parent")
    with np.load(next(path.glob("*.npz"))) as f:
        w=f["final_six"];z=f["material"];h=f["final_common_two"];t=f["phases"]
    grid,held=registry(z)
    stamps=np.unique(np.r_[np.linspace(0,len(t)-1,13,dtype=int),33,34,218,234])
    world=np.stack([fixed_nodal(row,grid) for row in w])
    common=fixed_nodal(metric_coordinates(h),grid)
    test=np.row_stack([z[held],lattice(.5,.5),lattice(.2113248654051871,.2113248654051871),
        lattice(.7886751345948129,.2113248654051871),lattice(.2113248654051871,.7886751345948129),lattice(.7886751345948129,.7886751345948129)])
    V=Evaluation(test);nodes=Evaluation(z[grid.ravel()])
    check=[];out=dict(parent=48248867071,phases=len(t),knots=N*M,held_existing=len(held),independent_new_by_phase=len(test)-len(held),
                      integer_normalized_jet_unit=UNIT,common_shape_coordinates="log L00, L10, log L11")
    def write():Path(OUT+".json").write_text(json.dumps(out,indent=2))
    def ev(wi,H):
        y=V.eval(wi)
        try:g=geometric(y,H)
        except np.linalg.LinAlgError:g=dict(rank=False,worst_focal=None)
        return y,g
    for fac in (0,1,2):
        hnet=net(common,fac);newH=gram_from_log(V.eval(hnet));p=net(world[0],fac);e=net(world[-1],fac)
        end=endpoint(p,e,z[:2]);rows=[]
        for i in stamps:
            y,g=ev(net(world[i],fac),newH)
            g.update(phase=int(i),physical_position_holdout_peak=float(np.linalg.norm(y[:len(held),0]-w[i,held,0],axis=1).max()))
            rows.append(g)
        hull=generation_error=None
        for i,field in ((0,p),(len(t)-1,e)):
            yy=nodes.eval(field)
            err=float(np.max(abs(yy-w[i,grid.ravel()])/(1+abs(w[i,grid.ravel()]))))
            generation_error=max(err,generation_error or 0.)
        item=dict(factor=fac,geometry_on_phase_subset=rows,endpoint_certificate=end,
                  worst_focal_factor_at_radius_09531=max((v["worst_focal"] if v["rank"] else 1e16) for v in rows),
                  worst_log_on_subset=max(v.get("peak_log",1e16) for v in rows),
                  original_knot_reconstruction_relative_error=generation_error,
                  held_common_metric_error=float(np.max(abs(newH[:len(held)]-h[held,0])/(1+abs(h[held,0])))))
        check.append(item);out["candidate_fills"]=check;write()
        print("TRUE CLOSED SPATIAL CANDIDATE",fac,item["worst_focal_factor_at_radius_09531"],item["worst_log_on_subset"],end,generation_error,flush=True)
    selected=min(check,key=lambda v:(v["worst_focal_factor_at_radius_09531"],v["worst_log_on_subset"]))
    fac=selected["factor"];newH=gram_from_log(V.eval(net(common,fac)))
    result=[];worst=None;worst_log=None;squared=0;total=0
    for i in range(len(t)):
        y,g=ev(net(world[i],fac),newH)
        g.update(phase=int(i),position_holdout=float(np.linalg.norm(y[:len(held),0]-w[i,held,0],axis=1).max()))
        if g["rank"]:
            squared+=g["squared"];total+=g["n"]
            if worst is None or g["worst_focal"]>worst["factor"]:
                worst=dict(factor=g["worst_focal"],phase=i,uv=test[g["worst_site"]].tolist(),site=g["worst_site"])
            if worst_log is None or g["peak_log"]>worst_log[0]:worst_log=[g["peak_log"],i]
        result.append(g)
    out.update(selected_spatial_fill=fac,all_returned_phases=result,worst_focal=worst,max_log=worst_log,rms=float(np.sqrt(squared/total)) if total else None,
               evaluated_geometry_rows=len(t)*len(test),true_time_or_full_surface_reach_certified=False,original_knot_3d_indices=grid.ravel().tolist())
    write()
    np.savez_compressed(OUT+".npz",world_normalized_jets=world,positive_metric_coordinates=common,phases=t,
        normalized_jet_power_two=35,selected_spatial_mixed_fill=fac,knots_u=z[grid[:,0],0],knots_v=z[grid[0,:],1],two_material_marks=z[:2],held_material=z[held])
    print("FULL SPATIAL RECONSTRUCTION",json.dumps(dict(factor=fac,worst=worst,log=worst_log,rms=out["rms"],
        max_holdout=max(a["position_holdout"] for a in result),rank_failures=sum(not a["rank"] for a in result),rows=out["evaluated_geometry_rows"],
        exact_endpoints=selected["endpoint_certificate"])),flush=True)
if __name__=="__main__":
    main()
