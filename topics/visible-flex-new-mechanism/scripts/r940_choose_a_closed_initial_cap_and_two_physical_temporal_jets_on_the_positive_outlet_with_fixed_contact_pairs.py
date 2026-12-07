"""Fit an initial physical cap and its first two time jets on the same material disk."""
from pathlib import Path
import importlib.util
import json
import sys
import numpy as np
from scipy.spatial import cKDTree, distance
from scipy.optimize import least_squares

def load_module():
    p=Path(__file__).with_name('r940_fit_a_whole_free_polar_cap_to_the_new_positive_disk_with_its_marked_rim_and_a_regular_material_pole.py')
    s=importlib.util.spec_from_file_location("cap",p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
m=load_module()
R=.300
m.RADIUS=R
ANGLE=np.pi/8

def get_bases(r,u,order=0,new=True):
    arr=[]
    for n in range(7 if new else 5):
        for j in range(3):
            p=m.profile([n+2*j+i for i in (0,2,4,6)],[1.,-3.,3.,-1.],r)
            v=m.polar_jet(n,p,r,u)*(1j*n)**order
            arr.append(v.real)
            if n:arr.append(v.imag)
    return np.stack(arr,axis=2)
def seed(data,c,r,u,order):
    L,acc,height=c['seed_parameters']
    rim=data['six'][-1];cf=np.fft.rfft(np.stack([rim[:,0],-L*rim[:,1],L*L*rim[:,3]+acc*rim[:,1]]),axis=1)/len(rim)
    Y=np.zeros((len(r),6,3))
    for n in range(len(rim)//2+1):
        a,g,e=cf[:,n];b=(n*a-g)/2;d=(e-n*(n-1)*a+(4*n+2)*b)/8
        mats=np.array([a+b+d,-b-2*d,d])
        for j in range(3):
            vec=m.profile([n,n+2,n+4],mats[:,j],r)
            jet=m.polar_jet(n,vec,r,u+ANGLE)*(1j*n)**order
            Y[:,:,j]+=(1 if n==0 or n==len(rim)//2 else 2)*jet.real
    B=get_bases(r,u,order,False)
    if not order:Y[:,:,2]+=height*B[:,:,0]
    return Y+np.einsum('njb,bc->njc',B,c['coefficients'][1])

def bil(a,b):
    x,y=a[:,1],a[:,2];X,Y=b[:,1],b[:,2]
    dot=lambda v,w:np.einsum('ij,ij->i',v,w)
    return np.column_stack([dot(x,X),.5*(dot(x,Y)+dot(y,X)),dot(y,Y)])
def whites(g):
    E,F,G=g.T;det=np.maximum(E*G-F*F,1e-10)
    W=np.zeros((len(g),3,3))
    W[:,0,0]=1/E
    W[:,1,0]=-np.sqrt(2)*F/E/np.sqrt(det);W[:,1,1]=np.sqrt(2)/np.sqrt(det)
    W[:,2,0]=F**2/E/det;W[:,2,1]=-2*F/det;W[:,2,2]=E/det
    return W
def biljac(a,Q):
    D1=Q[:,1,:,None];D2=Q[:,2,:,None];A=a[:,1,None,:];B=a[:,2,None,:]
    return np.stack([A*D1,.5*(B*D1+A*D2),B*D2],axis=1).reshape(len(a),3,-1)
def coords_jet(y,Q):
    N,area,_,_=m.geometry(y)
    tang1=y[:,1];tang2=y[:,2]
    P=np.eye(3)-np.einsum('ni,nj->nij',N,N)
    der=[]
    for axis in np.eye(3):
        d=np.cross(axis,tang2)[:,None,:]*Q[:,1,:,None]+np.cross(tang1,axis)[:,None,:]*Q[:,2,:,None]
        der.append(np.einsum('nij,nbj->nbi',P,d)/np.maximum(area[:,None,None],1e-12))
    return (Q[:,0,:,None,None]*np.eye(3)[None,None]).reshape(len(y),-1,3),np.stack(der,axis=2).reshape(len(y),-1,3)

def support_set(x,n):
    p=x+R*n;q=x-R*n;k=cKDTree(q)
    dst,ix=k.query(p,k=9)
    i=np.repeat(np.arange(len(x)),9);j=ix.ravel();d=dst.ravel()
    mask=(d<2*R+.023)&(np.linalg.norm(x[i]-x[j],axis=1)>.06)
    i=i[mask];j=j[mask]
    # Extreme pairs for the compulsory inward-ball diameter, complementing
    # angular support witnesses with actual farthest-point pairs.
    dirs=[]
    for j0 in range(256):
        zz=1-2*(j0+.5)/256;aa=j0*np.pi*(3-np.sqrt(5.))
        dirs.append([np.sqrt(1-zz*zz)*np.cos(aa),np.sqrt(1-zz*zz)*np.sin(aa),zz])
    pro=q@np.array(dirs).T;ends=np.unique(np.r_[pro.argmax(axis=0),pro.argmin(axis=0)])
    far=distance.cdist(q[ends],q).argmax(axis=1)
    return i,j,ends,far

def posrow(y):
    n,area,g,k=m.geometry(y)
    # Smooth hinge; unit-scale principal curvatures below .97 incur no cost.
    val=np.maximum(np.abs(k)*R-.97,0.)
    return np.column_stack([np.sign(k)*np.log1p(val),np.maximum(.18-area,0.)])
def pjac(y,Q):
    a=np.empty((len(y),3,5,3))
    for i in range(5):
        for j in range(3):
            h=2e-6*(1+abs(y[:,i+1,j]))
            v=y.copy();v[:,i+1,j]+=h;v1=posrow(v);v[:,i+1,j]-=2*h;v2=posrow(v)
            a[:,:,i,j]=(v1-v2)/(2*h[:,None])
    return np.einsum('nljc,njb->nlbc',a,Q[:,1:]).reshape(len(y),3,-1)

def main(inp,out):
    data=m.records(inp);c=np.load(next(Path(inp).rglob('all-three-entire-cap-states.npz')))
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    r,u=m.grid(16,48);rh,uh=m.grid(41,128)
    Q=get_bases(r,u);Bh=get_bases(rh,uh);nb=Q.shape[-1];sz=3*nb
    Y,V,A=[seed(data,c,r,u,i) for i in range(3)]
    Yh,Vh,Ah=[seed(data,c,rh,uh,i) for i in range(3)]
    gr=bil(Y,Y);gr[:,0]+=.05;gr[:,2]+=.05;W=whites(gr)
    hard=data['six'][::6,::6,0].reshape(-1,3);hn=-data['normal'][::6,::6].reshape(-1,3)
    ids=np.arange(0,len(r),2)
    coeff=np.zeros((3,nb,3));hist=[]
    def expand(z):return np.array([Y,V,A])+np.einsum('njb,tbc->tnjc',Q,z.reshape(3,nb,3))
    def frozen(z):
        y=expand(z)[0];n=m.geometry(y)[0]
        return support_set(np.r_[y[ids,0],hard],np.r_[n[ids],hn])
    def rows(z,idx,stage,jac=False,grouped=False):
        y,v,a=expand(z);n=m.geometry(y)[0];i,j,ei,ej=idx
        x=np.r_[y[ids,0],hard];N=np.r_[n[ids],hn]
        dpos=(x+R*N)[i]-(x-R*N)[j];dp=np.maximum(np.linalg.norm(dpos,axis=1),1e-12)
        dneg=(x-R*N)[ei]-(x-R*N)[ej];dn=np.maximum(np.linalg.norm(dneg,axis=1),1e-12)
        flight=2*R-dp;diam=dn-8*R
        # First time derivative and second Taylor coefficient of the actual
        # metric. Both are whitened by a single positive local scale.
        wm=(0.,.25,.65)[stage];wa=(0.,.025,.12)[stage]
        weight=np.array([1.,1.,3.])*(1.6 if stage==0 else 1.)
        wt=lambda v:np.einsum('nij,nj...->ni...',W,v)
        reg=np.r_[np.full(sz,.012),np.full(sz,.004),np.full(sz,.001)]
        if not jac:
            parts=[(posrow(y)*weight).ravel(),10*np.maximum(0.,flight)/R,9*np.maximum(0.,diam)/R,
                  wm*wt(2*bil(y,v)).ravel(),wa*wt(bil(y,a)+bil(v,v)).ravel(),reg*z]
            return parts if grouped else np.concatenate(parts)
        def block(aa,bb=None,cc=None):
            zz=np.zeros_like(aa)
            return np.concatenate([aa,zz if bb is None else bb,zz if cc is None else cc],axis=-1).reshape(-1,3*sz)
        C=block(pjac(y,Q)*weight[:,None])
        dx,nn=coords_jet(y[ids],Q[ids])
        dp0=np.pad(dx+R*nn,((0,len(hard)),(0,0),(0,0)));dm0=np.pad(dx-R*nn,((0,len(hard)),(0,0),(0,0)))
        Jp=-10/R*np.einsum('ni,nbi->nb',dpos/dp[:,None],dp0[i]-dm0[j]);Jp[flight<=0]=0
        Jd=9/R*np.einsum('ni,nbi->nb',dneg/dn[:,None],dm0[ei]-dm0[ej]);Jd[diam<=0]=0
        DY=wt(biljac(y,Q));DV=wt(biljac(v,Q));DA=wt(biljac(a,Q))
        parts=[C,block(Jp),block(Jd),2*wm*block(DV,DY),wa*block(DA,2*DV,DY),np.diag(reg)]
        return parts if grouped else np.vstack(parts)
    for stage,calls in [(0,10),(0,10),(1,12),(1,12),(2,14),(2,14)]:
        z0=coeff.ravel();active=frozen(z0)
        if not hist:
            J=rows(z0,active,2,True,True);direction=np.cos(np.arange(len(z0))+.9)
            hi=rows(z0+2e-7*direction,active,2,False,True);lo=rows(z0-2e-7*direction,active,2,False,True)
            test=[float(np.linalg.norm((a-b)/4e-7-jj@direction)/max(1.,np.linalg.norm((a-b)/4e-7))) for a,b,jj in zip(hi,lo,J)]
            print('BLOCK_DERIVATIVE_RELATIVE',test,flush=True)
        opt=least_squares(lambda z:rows(z,active,stage),z0,jac=lambda z:rows(z,active,stage,True),
             max_nfev=calls,method='trf',tr_solver='lsmr',tr_options={'maxiter':220},x_scale='jac')
        coeff=opt.x.reshape(coeff.shape);y,v,a=expand(opt.x)
        E1=2*bil(y,v);E2=bil(y,a)+bil(v,v)
        item=dict(stage=stage,evals=opt.nfev,squared=2*opt.cost,contacts=len(active[0]),
          initial_shape=m.evaluate(data,y,False),first_strain=float(abs(np.einsum('nij,nj->ni',whites(bil(y,y)),E1)).max()),
          second_coefficient=float(abs(np.einsum('nij,nj->ni',whites(bil(y,y)),E2)).max()))
        hist.append(item);print('JET_STAGE',json.dumps(item),flush=True)
    zh=np.array([Yh,Vh,Ah])+np.einsum('njb,tbc->tnjc',Bh,coeff)
    y,v,a=zh;g=bil(y,y);Wh=whites(g);E1=2*bil(y,v);E2=bil(y,a)+bil(v,v)
    states=[]
    for t in [0.,.01,.05,.12,np.pi/8,np.pi/4]:
        # Exact same prescribed hard rim at every time with three new
        # freely fitted smooth cap fields, rather than truncating the hard rim.
        true=m.end_lift(data,rh,uh+ANGLE+t,*c['seed_parameters'])
        true+=np.einsum('njb,bc->njc',get_bases(rh,uh+t,0,False),c['coefficients'][1])
        true+=np.einsum('njb,bc->njc',Bh,coeff[0]+t*coeff[1]+t*t*coeff[2]/2)
        rr=m.evaluate(data,true,True,g);rr['time']=t;states.append(rr)
    report=dict(derivative_block_errors=test,stages=hist,reference_initial=m.evaluate(data,y,True),
        first_strain_held=float(abs(np.einsum('nij,nj->ni',Wh,E1)).max()),
        second_coefficient_held=float(abs(np.einsum('nij,nj->ni',Wh,E2)).max()),
        full_physical_states=states,r=R,material_start=ANGLE)
    (out/'whole-reference-velocity-acceleration.json').write_text(json.dumps(report,indent=2))
    np.savez_compressed(out/'full-closed-cap-two-time-jets.npz',radius=rh,angle=uh,jets=zh,coefficients=coeff,
         first_first_form_variation=E1,second_first_form_coefficient=E2,reference_metric=g)
    print('WHOLE_JETS',json.dumps(report),flush=True)
if __name__=='__main__':main(*sys.argv[1:])
