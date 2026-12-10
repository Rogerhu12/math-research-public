"""Read retained actual exits. Enclose no unsampled curvature. Price the exact two planar turning inequalities, then build the two physical profiles."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog,minimize_scalar
from numpy.polynomial.legendre import leggauss
from r940_develop_noninfinitesimal_analytic_elliptic_waists_to_a_herglotz_admissible_positive_exit import dth
def axis_data(y,i,axis,inp):
    F=y[:,2:5];V=y[:,8:11];nu=y[:,11:14]
    fu=dth(F)[i];cross=np.cross(fu,V[i]);N=cross/np.linalg.norm(cross)
    k,m=y[i,:2];eps,mag,L=inp;K=mag*(L**2-1);Fzz=-(K+m*m)/k*nu[i]
    tangent=V[i]-fu*(fu@V[i])/(fu@fu);tangent/=np.linalg.norm(tangent)
    return dict(A=F[i,axis],z=F[i,2],beta=np.arctan2(tangent[axis],tangent[2]),Rend=(V[i]@V[i])/(-N@Fzz),
        normal=N.tolist(),angle_err=abs(tangent[1-axis]))
def curve_bounds(d,H,r):
    A,z,b=d['A'],d['z'],d['beta'];theta=np.pi/2+b;dh=H-z;cs=np.cos(b);sn=np.sin(b)
    edge=r*theta+np.hypot(A-r*cs,dh-r*(1+sn))
    hi=A+(1+sn)/cs*dh-r*(2*np.tan(theta/2)-theta)
    return edge,hi
def effective(H,ds):return max(.2*H,.2*max(d['A'] for d in ds))
def solve(ds,rho,Hcap,boxR):
    q=np.unique(np.r_[0.,.000003,.00003,.0003,.002,np.linspace(.012,1,42)])
    nq=len(q);N=2*nq+2;idxH=N-2;idxL=N-1
    beds=[];eq=[];er=[];ub=[];ur=[];gx,gw=leggauss(10);support_dirs=np.arange(65)*2*np.pi/65
    for i,d in enumerate(ds):
        A,z,b=d['A'],d['z'],d['beta'];D=np.pi/2+b;th0=np.pi/2-b;loc=slice(i*nq,(i+1)*nq)
        full=np.zeros((3,nq));prefix=[];places=[]
        for j,(v,w) in enumerate(zip(q,q[1:])):
            u=(gx+1)/2;ang=th0+D*(v+u*(w-v));B=u**3*(10-15*u+6*u**2)
            weight=gw/2*D*(w-v)
            for f,st in enumerate([np.cos(ang),np.sin(ang),np.ones_like(ang)]):
                full[f,j]+=np.dot(weight*st,1-B);full[f,j+1]+=np.dot(weight*st,B)
            prefix.append(full[:2].copy());places.append(w)
        for j,ref in enumerate([-A,-z,0.]):
            row=np.zeros(N);row[loc]=full[j]
            if j==1:row[idxH]=-1
            if j==2:row[idxL]=-1
            eq.append(row);er.append(ref)
        # The end curvature matches the true terminal meridional two-jet on each axis.
        row=np.zeros(N);row[i*nq]=1;eq.append(row);er.append(d['Rend'])
        for pos in prefix:
            for th in support_dirs:
                u,v=np.cos(th),np.sin(th);row=np.zeros(N);row[loc]=u*pos[0]+v*pos[1]
                ub.append(row);ur.append(boxR*np.cos(np.pi/65)-u*A-v*z)
        beds.append((np.array(prefix),places))
    # Minimize the upper end of the permitted height interval under simultaneous curvature, radius and common-length constraints.
    c=np.zeros(N);c[idxH]=1
    opt=linprog(c,A_ub=ub,b_ub=ur,A_eq=eq,b_eq=er,bounds=[(rho,None)]*(2*nq)+[(max(d['z'] for d in ds),Hcap),(.1,None)],method='highs')
    if not opt.success:return dict(success=False,status=opt.message),{}
    a=opt.x;store={};rows=[]
    for i,d in enumerate(ds):
        prefix,places=beds[i];vals=a[i*nq:(i+1)*nq];coords=np.array([d['A'],d['z']])+(prefix@vals)
        rows.append(dict(Rmin=float(vals.min()),Rmax=float(vals.max()),node_maxnorm=float(np.linalg.norm(coords,axis=1).max())))
        store['R'+str(i)]=vals;store['az'+str(i)]=coords
    store.update(q=q,HL=a[-2:])
    return dict(success=True,H=a[idxH],common_length=a[idxL],meridians=rows,equality_residual=float(np.max(abs(np.array(eq)@a-er)))),store
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    f=next(inp.rglob('actual-elliptic-exits.json'));raw=json.loads(f.read_text());sha=dict(raw['members']);rows=[];saved=[]
    for group in cfg['inputs']:
        good=[z for z in raw['rows'] if [z['eps'],z['mag'],z['L']]==group and z['complete'] and z['last']['gram']<1e-7];m=max(good,key=lambda z:z['N'])
        N=m['N'];e,mu,L=group;name=f'actual-analytic-elliptic-exit-{e}-{mu}-{L}-{N}.npz';fp=next(inp.rglob(name));assert hashlib.sha256(fp.read_bytes()).hexdigest()==sha[name]
        Y=np.load(fp)['world'];ds=[axis_data(Y,0,0,group),axis_data(Y,N//4,1,group)]
        def gap(H,mode):
            r=effective(H,ds) if mode=='actual_chords' else cfg['rho']
            box=[curve_bounds(d,H,r) for d in ds]
            return min(q[1] for q in box)-max(q[0] for q in box)
        tests={}
        for Hmax,mode in [(cfg['H'],'design'),(.8845/.6,'actual_chords')]:
            lo=max(d['z'] for d in ds);v=minimize_scalar(lambda h:-gap(h,mode),bounds=(lo,Hmax),method='bounded')
            h=max([lo,Hmax,v.x],key=lambda z:gap(z,mode))
            tests[mode]=dict(H=h,max_gap=gap(h,mode),r=effective(h,ds) if mode=='actual_chords' else cfg['rho'])
        ans,mem=solve(ds,cfg['rho'],cfg['H'],cfg['H'])
        row=dict(input=group,N=N,actual_field_sha=sha[name],rim=ds,turning=tests,built=ans)
        if mem:
            file=out/f'common-length-positive-elliptic-meridians-{e}-{mu}-{L}.npz';np.savez_compressed(file,**mem);saved.append([file.name,hashlib.sha256(file.read_bytes()).hexdigest()])
        rows.append(row);print(json.dumps(row),flush=True)
    (out/'real-terminal-meridian-height-and-length-budget.json').write_text(json.dumps(dict(rows=rows,saved=saved)))
if __name__=='__main__':main()
