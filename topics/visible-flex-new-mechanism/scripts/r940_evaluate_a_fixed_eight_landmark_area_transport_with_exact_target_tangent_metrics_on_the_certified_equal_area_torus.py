"""A genuine relative Moser registration of the complete equal-area movie.

Its mathematical definition uses the true density, periodic Poisson solve
and flux. Fourier sampling and artificial-time RK integration below price
this definition on two independent resolutions. The continuum determinant
and the exact eight landmark differentials follow from the flux identity.
"""
from pathlib import Path
import numpy as np
from scipy.ndimage import spline_filter,map_coordinates
from geometry import Basis
from registered_harmonic_balanced import points,mix
from direct_positive_harmonic_torus import SH,DEN
from verify_changed_exact_area_prefix import rebuilt
from constant_area_parallel_repair import report
ROT=np.array([[0.,-1.],[1.,0.]])
EYE=np.eye(2)

def spdf(M,fun):
    w,v=np.linalg.eigh(M)
    if np.min(w)<=0:raise ArithmeticError('nonpositive actual tangent metric')
    return (v*fun(w)[...,None,:])@v.swapaxes(-1,-2)

def field(P,z,b):
    J=Basis(z+b,*SH,1).jets(P)[:,1:3];G=J@J.swapaxes(1,2)
    return G,np.sqrt(np.linalg.det(G))
def low(x):
    k=np.array([(i,j) for i in range(3) for j in range(-2,3) if i>0 or j>0])
    f=2*np.pi*k;d=(k@ROT.T)/np.linalg.norm(k,axis=1)[:,None]
    th=x@f.T;co=np.cos(th);si=np.sin(th);n=len(x)
    W=np.concatenate((np.broadcast_to(np.eye(2),(n,2,2)),co[:,None,:]*d.T,si[:,None,:]*d.T),axis=-1)
    B=d.T[:,None,:]*f.T[None,:,:]
    D=np.concatenate((np.zeros((n,2,2,2)),-si[:,None,None,:]*B,co[:,None,None,:]*B),axis=-1)
    return W,D
class Curves:
    def __init__(self,P0,P,b,shape,anchor,radius,with_marks):
        self.anc=anchor if with_marks else np.empty((0,2))
        self.radius=radius if with_marks else np.empty(0)
        self.shape=shape;z=points(shape);self.P=P;self.b=b
        _,j0=field(P0,z,np.zeros(2));_,j=field(P,z,b)
        self.area0=j0.mean();self.area=j.mean()
        m0=(j0/self.area0).reshape(shape);mt=(j/self.area).reshape(shape)
        ff=[2j*np.pi*np.fft.fftfreq(k,d=1/k) for k in shape]
        dx,dy=np.meshgrid(*ff,indexing='ij');D=dx**2+dy**2;D[0,0]=1.
        pot=np.fft.fft2(m0-mt)/D;pot[0,0]=0.
        def back(f):return np.fft.ifft2(f).real
        h0=np.fft.fft2(m0);ht=np.fft.fft2(mt)
        arr=[m0,mt,back(dx*h0),back(dy*h0),back(dx*ht),back(dy*ht),
             back(dx*pot),back(dy*pot),back(dx*dx*pot),back(dx*dy*pot),back(dy*dy*pot)]
        self.arr=[spline_filter(a,order=3,mode='grid-wrap') for a in arr]
        if not with_marks:return
        bases=self.base(anchor);m,dm,W,DW=bases
        G0,_=field(P0,anchor,np.zeros(2));G,_=field(P,anchor,b);G*=self.area0/self.area
        S=spdf(G,np.sqrt);Q=np.linalg.inv(S)
        L=Q@spdf(S@G0@S,np.sqrt)@Q
        B=spdf(L,np.log);B-=.5*np.trace(B,axis1=1,axis2=2)[:,None,None]*EYE
        self.L=L;self.B=B;U,DU=low(anchor)
        weights=radius[:,None,None,None]*.65
        A=np.concatenate((U,(DU*weights).reshape(len(anchor),4,-1)),axis=1).reshape(6*len(anchor),-1)
        inv=np.linalg.solve(A.T@A+.017**2*np.eye(A.shape[1]),A.T)
        self.payload=[]
        for z in (0.,1.):
            mu=(1-z)*m[:,0]+z*m[:,1]
            desired=mu[:,None,None]*B-.5*(m[:,1]-m[:,0])[:,None,None]*EYE
            v=desired-DW
            rhs=np.concatenate((-W,(v*weights[:,:,:,0]).reshape(len(anchor),4)),axis=1).ravel()
            c=inv@rhs
            g=(-W-U@c)@ROT
            need=v-DU@c;H=ROT.T@need;H=.5*(H+H.swapaxes(1,2))
            self.payload.append((c,g,H))
    def base(self,x):
        coords=(x*np.asarray(self.shape)).T
        y=np.stack([map_coordinates(v,coords,order=3,prefilter=False,mode='grid-wrap') for v in self.arr],axis=1)
        return y[:,:2],y[:,2:6].reshape(-1,2,2),y[:,6:8],y[:,[8,9,9,10]].reshape(-1,2,2)
    def eval(self,x,z,jac):
        m,dmu,W,DW=self.base(x)
        mu=(1-z)*m[:,0]+z*m[:,1];dm=(1-z)*dmu[:,0]+z*dmu[:,1]
        if mu.min()<=0:raise ArithmeticError('sampled density loss')
        if len(self.anc):
            c,g,H=[(1-z)*a+z*b for a,b in zip(*self.payload)]
            U,DU=low(x);W+=U@c;DW+=DU@c
            for a,r,ga,ha in zip(self.anc,self.radius,g,H):
                d=(x-a+.5)%1.-.5;rr=(d*d).sum(1)/(r*r);k=np.flatnonzero(rr<1.)
                if not len(k):continue
                d=d[k];h0=1-rr[k];v=d@ha.T
                poly=d@ga+.5*(d*v).sum(1);dp=v+ga;ds=2*d/r**2
                hc=h0**6;dg=-6*h0[:,None]**5*ds
                ddc=30*h0[:,None,None]**4*ds[:,:,None]*ds[:,None,:]-12/r**2*h0[:,None,None]**5*EYE
                grad=hc[:,None]*dp+poly[:,None]*dg
                hess=hc[:,None,None]*ha+poly[:,None,None]*ddc+dg[:,:,None]*dp[:,None,:]+dp[:,:,None]*dg[:,None,:]
                W[k]+=grad@ROT.T;DW[k]+=ROT@hess
        v=W/mu[:,None];dv=(DW-v[:,:,None]*dm[:,None,:])/mu[:,None,None]
        return v,dv@jac
    def flow(self,x,n):
        y=x.copy();J=np.broadcast_to(EYE,(len(x),2,2)).copy();h=1./n
        for it in range(n):
            z=it*h;u,A=self.eval(y,z,J);v,B=self.eval(y+.5*h*u,z+.5*h,J+.5*h*A)
            w,C=self.eval(y+.5*h*v,z+.5*h,J+.5*h*B);xx,D=self.eval(y+h*w,z+h,J+h*C)
            y+=h/6*(u+2*v+2*w+xx);J+=h/6*(A+2*B+2*C+D)
        return y,J
def measure(P0,P,b,shape,anc,rad,q,steps,marks):
    obj=Curves(P0,P,b,shape,anc,rad,marks);z=np.vstack((q,anc));y,J=obj.flow(z,steps)
    G0,den0=field(P0,z,np.zeros(2));G,den=field(P,y,b)
    G*=obj.area0/obj.area;G=J.swapaxes(1,2)@G@J
    W=np.linalg.inv(np.linalg.cholesky(G0));v=np.linalg.eigvalsh(W@G@W.swapaxes(1,2))
    area=den*np.linalg.det(J)*obj.area0/(den0*obj.area)
    if not np.isfinite(v).all():raise ArithmeticError('nonfinite material ODE')
    stat=[v[:-len(anc),0].min(),v[:-len(anc),1].max(),np.max(abs(area-1)),
          np.linalg.det(J).min(),np.max(abs(y[-len(anc):]-anc)),np.max(abs(v[-len(anc):]-1))]
    return stat,y,J
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    b=np.load(p/'released_initial_world_tori_and_their_exact_area_normalized_tails.npz')
    mk=np.load(p/'true_material_points_for_area_and_complete_tangent_matching_on_the_equal_area_movie.npz')
    K=f['world']+v['world_increment'];K[:int(b['prefix'])+1]=rebuilt(f,v,b,5)
    anc=mk['points'];radius=mk['radii']/int(mk['radius_denominator'])
    ts=np.unique(np.r_[f['time'][:9],np.linspace(0,1,15)])
    q=points((19,23),.391);cases=[];maps=[];diff=[];P0=K[0]/DEN
    for marks in (False,True):
        table=[];ys=[];js=[]
        for t in ts:
            P=mix(f['time'],t,K)/DEN;beta=mix(f['shift_time'],t,f['registered_shift'])
            val,y,J=measure(P0,P,beta,(65,75),anc,radius,q,48,marks)
            table.append(val);ys.append(y);js.append(J)
        table=np.array(table);cases.append(table);maps.append(ys);diff.append(js)
        print('actual smooth area registration landmark differential mode',marks,len(ts),
               table.min(0).tolist(),table.max(0).tolist(),flush=True)
    ids=np.unique([0,len(ts)-1,np.argmax(cases[1][:,1]),np.argmax(cases[1][:,2])]);ind=[]
    for j in ids:
        t=ts[j];P=mix(f['time'],t,K)/DEN;beta=mix(f['shift_time'],t,f['registered_shift'])
        qh=points((29,33),.623);val,y,J=measure(P0,P,beta,(101,113),anc,radius,qh,112,True)
        ind.append(val)
        print('independent exact density registered torus and anchor Gram numerical check',float(t),val,flush=True)
    np.savez_compressed(o/'actual_relative_area_and_full_anchor_gram_transport_on_the_certified_thick_torus.npz',
        material=q,time=ts,anchors=anc,working=cases,positions=maps,differentials=diff,
        independent_times=ts[ids],independent=ind)
    report(o,'actual_pointwise_area_and_protected_full_tangent_matching_on_a_complete_thick_torus.json',
          dict(states=len(ts),anchors=len(anc),work_min=np.min(cases,axis=1).tolist(),
               work_max=np.max(cases,axis=1).tolist(),independent=np.asarray(ind).tolist()))
if __name__=='__main__':main()
