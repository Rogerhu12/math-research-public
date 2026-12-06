"""Use a placed complete convex material cap as radial data for the original smooth sphere.

The convex body supplies every upper subtriangle and the previous physical
registration. A single three-dimensional translation in the body's own
coordinates controls all its face supports and every receiver radius.
"""
from pathlib import Path
import json
import numpy as np
import cvxpy as cp
from scipy.spatial.transform import Rotation
from scipy.spatial import cKDTree
from scipy.signal import resample
from scipy import sparse as sp
import psi
from psi import h, surf, RHO

def length(x):return np.linalg.norm(x,axis=-1)
def radial(x):return np.sqrt(np.maximum(0.,np.sum(x*x,axis=-1)-RHO**2))
def place(data):
    verts=data['world_overlay_xyz'];f=data['upper_faces'];ff=verts[f];p=ff[:,0]
    cross=np.cross(ff[:,1]-p,ff[:,2]-p);m=length(cross);N=cross/m[:,None]
    center=verts.mean(axis=0)
    N*=np.where(np.sum(N*(p-center),axis=1)>=0,1.,-1.)[:,None]
    w0=np.sum(N*p,axis=1)
    d=data['upper_x'];hpos=data['hard_x'];l=data['U']*np.sqrt((1+1.e-6)/(1-1.e-6))
    vh=radial(hpos);lo=np.hypot(RHO,np.maximum(vh-l,0));hi=np.hypot(RHO,vh+l)
    def measure(c):
        r=length(d+c);ws=w0+N@c
        valid=length(ff+c)**2-RHO**2
        minw=np.min(ws);den=np.maximum(valid,1.e-15);v=1.+(RHO**2-ws[:,None]**2)/den
        return dict(minimum_face_support=float(minw),maximum_piecewise_gradient=float(np.sqrt(np.maximum(v,0)).max()),
            min_ray_budget=float(np.min(l-abs(radial(d+c)-vh))),min_face_vertex_scalar=float(radial(ff+c).min()),
            physical_upper_radius_gap=float(np.min(hi-r)),physical_lower_radius_gap=float(np.min(r-lo)),
            maximum_farthest_gap=float(np.max(N@verts.T-np.sum(p*N,axis=1)[:,None])))
    cs=[];rows=[]
    for key in ['optimal_pose','initial_pose']:
        a=data[key];c=Rotation.from_rotvec(a[:3]).as_matrix().T@a[3:]
        cs.append(c);rows.append(dict(kind=key,c=c.tolist(),**measure(c)))
    cvar=cp.Variable(3);margin=cp.Variable()
    for iteration in range(5):
        cons=[w0+N@cvar>=RHO+margin,cp.norm(d+cvar,axis=1)<=hi-margin]
        if iteration:
            last=cs[-1];v=(d+last)/np.maximum(length(d+last),1.e-12)[:,None]
            cons.append(cp.sum(cp.multiply(v,d+cvar),axis=1)>=lo+margin)
        prob=cp.Problem(cp.Maximize(margin-1.e-7*cp.sum_squares(cvar)),cons)
        prob.solve(solver=cp.CLARABEL,max_iter=170,tol_feas=2.e-10,tol_gap_abs=2.e-10)
        if cvar.value is None:break
        c=np.array(cvar.value);cs.append(c);rows.append(dict(kind='convex_relaxation' if iteration==0 else 'all_upper_and_lower_balls',
            center_margin=float(margin.value),c=c.tolist(),**measure(c)))
    ranks=[min(r['minimum_face_support']-RHO,r['physical_upper_radius_gap'],r['physical_lower_radius_gap']) for r in rows]
    i=int(np.argmax(ranks))
    return dict(rows=rows,chosen=i,grade=float(ranks[i])),cs[i]

def original_sites(stem,data):
    src=np.load(str(stem)+'-source.npz');orig=src['reference_xyz'];order=np.loadtxt(str(stem)+'.initial-order',dtype=int,ndmin=2)
    face=np.empty_like(order[:,1:]);face[order[:,0]]=order[:,1:]
    lines=Path(str(stem)+'.overlay').read_text().splitlines();nv,nf=map(int,lines[0].split())
    vv=np.loadtxt(lines[1:nv+1]);vv=vv[np.argsort(vv[:,0])]
    tri=face[vv[:,4].astype(int)];weight=vv[:,5:8]
    idx=np.unique(data['upper_faces']);xyz=[]
    upper_faces=data['upper_faces'];parent=data['upper_material_face_final_face_gram_error'][:,0].astype(int)
    chosen_parent=np.full(nv,-1)
    for f,j in zip(upper_faces,parent):
        chosen_parent[f]=j
    for i in idx:
        p=face[chosen_parent[i]];same=(tri[i,:,None]==p[None,:]);w=(weight[i,:,None]*same).sum(axis=0)
        if abs(w.sum()-1)>2.5e-6:raise ValueError('unregistered intrinsic parent')
        xyz.append(w@orig[p]/sum(w))
    x=np.array(xyz);xy=x[:,[0,2]]/(length(x)+x[:,1])[:,None]
    return xy,idx

def scalar(ref,stem,reg,c,out):
    ref0,xi,r0,_=h.reference_fields(ref,None,'reference');b=h.Boundary(ref.raw[0],ref.hard.j)
    old=resample(ref.raw[0],len(ref.hard.j),axis=0);rh,_=h.stereographic(ref.hard.j);ro,_=h.stereographic(old)
    tr=b.rim_decomposition(psi.psi(rh)-psi.psi(ro));mask,ls=b.lifts(xi,[tr],True)
    field=psi.psi(r0)+ls[0];area,_=h.weights(xi,b);o=h.Basis(xi,mask,.115,b)
    x2,ids=original_sites(stem,reg);target=radial(reg['world_overlay_xyz'][ids]+c)
    # Evaluate the exact same smooth scalar basis at the actual material
    # points. Each original smooth radial distance is obtained by local
    # interpolation on the true reference sphere and recorded separately.
    ii=np.flatnonzero(ref.labels!=0);near=cKDTree(xi[ii,0]).query(x2,k=4)
    dg,p=near;alpha=1/np.maximum(dg,1.e-11)**2;alpha/=alpha.sum(axis=1)[:,None]
    xj=np.zeros((len(x2),6,2));xj[:,0]=x2
    ms,lv=b.lifts(xj,[tr],True);oo=h.Basis(xj,ms,.115,b);srcval=np.sum(psi.psi(r0)[ii[p],0]*alpha,axis=1)+lv[0][:,0]
    cc=cp.Variable(o.dim);sl=cp.Variable(nonneg=True)
    O=oo.op[0];rhs=target-srcval
    mat=O.T@O/len(rhs)+sp.eye(o.dim,format='csr')*.0006
    for i in (3,4,5):
        k=o.op[i];mat+=k.T@k.multiply((3.e-5*area/max(area.sum(),1.e-12))[:,None])
    L=np.linalg.cholesky(mat.toarray()).T;lin=np.asarray(O.T@rhs).ravel()/len(rhs)
    act=set();ccval=np.zeros(o.dim);rows=[];price=None
    xx,zz=xi[:,0].T
    group=ref.labels*10000+np.floor((xx+1)*18).astype(int)*48+np.floor((zz+1)*18).astype(int)
    order=np.argsort(group,kind='stable');parts=np.split(order,np.flatnonzero(np.diff(group[order]))+1)
    for i in range(12):
        J,score,price=psi.price(field,o,ccval,ref);cost=float(np.sqrt(np.mean((O@ccval-rhs)**2)))
        row=dict(i=i,match_rms=cost,**price);rows.append(row)
        print('MACRO_SMOOTH_SCALAR',json.dumps(row),flush=True)
        np.savez_compressed(out/('smooth-scalar-phase95-'+str(i)+'.npz'),coeff=ccval,centers=o.cen,sites=x2,target=target)
        if i and (max(score)<=0 or (i>4 and abs(rows[-1]['maximum_violation']-rows[-2]['maximum_violation'])<5e-7)):break
        act.update(int(p[np.argmax(score[p])]) for p in parts if max(score[p])>-.015)
        att=np.array(sorted(act),dtype=int)
        constraints=[]
        if len(att):
            x,g,k=field[att,:3].T
            constraints=[cp.SOC(np.ones(len(att))*(.99990+sl),cp.vstack((g+o.op[1][att]@cc,k+o.op[2][att]@cc)),axis=0),x+o.op[0][att]@cc>=.052]
        prob=cp.Problem(cp.Minimize(100*sl+cp.sum_squares(L@cc)-2*lin@cc),constraints)
        prob.solve(solver=cp.CLARABEL,max_iter=200)
        if cc.value is None:break
        ccval=np.array(cc.value)
    outrow=dict(exchange=rows,interpolation_distance=float(np.max(dg[:,0])))
    if price['maximum_violation']<=0:
        rr=h.mul(J,J);rr[:,0]+=RHO**2;r=h.root(rr)
        for hard in (False,True):
            info=h.harmonic(ref,ref0,xi,r0,r,b,area,.115,hard,'macro0p95-'+str(int(hard)),phase=.95)
            outrow['world-'+str(hard)]=info;print('MACRO_PL_SEEDED_WORLD',json.dumps(info),flush=True)
    return outrow

def main():
    out=Path('out');out.mkdir(exist_ok=True);rec={};keys=[]
    paths=sorted(Path('register').rglob('*n64*upper-rim-all-registration.npz'))
    if len(paths)!=3:raise ValueError(('three genuine n64 cards required',paths))
    for path in paths:
        name=path.name.split('-upper-rim-all-registration')[0];data=np.load(path)
        row,c=place(data);rec[name]=row;keys.append((row['grade'],name,path,c))
        print('MACRO_FULL_FACE_SUPPORT',json.dumps(dict(stem=name,**row)),flush=True)
        (out/'registered-support.json').write_text(json.dumps(rec,indent=2))
    grade,name,path,c=max(keys,key=lambda a:a[0]);src=next(Path('poly').rglob(name+'-source.npz'))
    if grade<0:
        print('No sampled scalar working center for these whole polyhedral caps',flush=True);return
    ref=surf.Reference(.95);one=scalar(ref,src.with_name(name),np.load(path),c,out)
    (out/'macro-physical.json').write_text(json.dumps(one,indent=2))
if __name__=='__main__':main()
