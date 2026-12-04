"""Direct homogeneous support annuli: one scalar F generates every Cartesian derivative."""
import hashlib,json,sys,time
from math import factorial
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline,BPoly
from r938_build_complete_cartesian_annuli_on_the_new_supported_core_with_exact_saved_open_collars import (
    core_nine,Ports,norm,dot,plain,info,metric_report,balls)
TAU=2*np.pi
DEG=[(i,j) for i in range(4) for j in range(4-i)]
ORD=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]

def jmake(v):
    out=np.zeros((4,4)+np.shape(v),dtype=np.result_type(v,float));out[0,0]=v;return out
def jmul(a,b):
    out=np.zeros_like(a+b)
    for i,j in DEG:
        for k in range(i+1):
            for l in range(j+1):out[i,j]+=a[k,l]*b[i-k,j-l]
    return out
def jpow(a,p):
    v=a[0,0];d=a/v;d[0,0]-=1
    q=jmake(np.ones_like(v));out=q.copy();c=1.
    for k in range(1,4):
        c*=(p-k+1)/k;q=jmul(q,d);out+=c*q
    return out*v**p
def jintpow(a,p):
    out=jmake(np.ones_like(a[0,0]));base=a
    while p:
        if p%2:out=jmul(out,base)
        p//=2
        if p:base=jmul(base,base)
    return out
def jdiff(a,axis):
    out=np.zeros_like(a)
    for i,j in DEG:
        if axis==0 and i+j<3:out[i,j]=(i+1)*a[i+1,j]
        if axis==1 and i+j<3:out[i,j]=(j+1)*a[i,j+1]
    return out
def coeff(a):
    n=len(a);c=np.fft.rfft(a,axis=0)/n;c[1:-1]*=2;return c
def evaluate(c,u,order=3):
    k=np.arange(len(c));out=np.empty((order+1,len(u))+c.shape[1:])
    for first in range(0,len(u),64):
        sl=slice(first,first+64);E=np.exp(1j*np.outer(u[sl],k))
        for d in range(order+1):out[d,sl]=(E@(c*(1j*k).reshape((-1,)+(1,)*(c.ndim-1))**d)).real
    return out
def periodic_sample(x,z,target):
    if np.min(np.diff(np.r_[x,x[0]+TAU]))<=0:raise ArithmeticError('A hard angular parameter is not strictly monotone')
    pp=CubicSpline(np.r_[x,x[0]+TAU],np.concatenate((z,z[:1])),bc_type='periodic',axis=0)
    return pp((target-x[0])%TAU+x[0])
def azimuth(N):
    a=np.unwrap(np.arctan2(N[:,1],N[:,0]))
    if np.min(np.diff(np.r_[a,a[0]+TAU]))<=0:raise ArithmeticError('A hard Gauss azimuth folds')
    return a

class Boundary:
    def __init__(self,left,right,par,radius,n):
        phi=TAU*np.arange(n)/n;fields=[];material=[];records=[]
        for rec in (left,right):
            X,N,u=rec['X'],rec['N'],rec['u'];a=azimuth(N)
            a-=TAU*np.round(np.mean(a-u)/TAU)
            C=X-radius*N;nh=norm(N[:,:2]);y=N[:,2]/nh
            er=np.column_stack((np.cos(a),np.sin(a),np.zeros_like(a)))
            z=C[:,2];b=dot(er,C)+y*z
            values=periodic_sample(a,np.column_stack((y,b,z)),phi)
            fields.append(values)
            material.append(periodic_sample(u,(a-u)[:,None],phi)[:,0])
            records.append(dict(minimum_normal_horizontal=float(nh.min()),
                minimum_gauss_angle_increment=float(np.min(np.diff(np.r_[a,a[0]+TAU]))),
                gauss_height_range=[float(N[:,2].min()),float(N[:,2].max())]))
        raw=np.column_stack((fields[0],fields[1]))
        self.coeff=coeff(raw);self.material=coeff(np.column_stack(material));self.radius=radius
        self.records=records;self.n=n;self.jet_cache={};self.material_cache={}
        y0,b0,z0,y1,b1,z1=raw.T;d=y1-y0;dz=z1-z0
        if min(d.min(),dz.min())<=0:raise ArithmeticError('The same-longitude hard heights are not ordered')
        m=(b1-b0-d*z0)/(d*dz)
        if min(m.min(),1-m.max())<=0:raise ArithmeticError('The two strict hard support moments fail')
        self.moment=dict(y_gap=[float(d.min()),float(d.max())],
            center_height_gap=[float(dz.min()),float(dz.max())],
            normalized_moment=[float(m.min()),float(m.max())])
        self.margin=float(min(m.min(),1-m.max()))
    def jets(self,phi):
        key=hashlib.sha256(np.asarray(phi).tobytes()).hexdigest()
        if key in self.jet_cache:return self.jet_cache[key]
        v=evaluate(self.coeff,phi);out=[]
        for k in range(6):
            a=jmake(v[0,:,k])
            for d in range(1,4):a[0,d]=v[d,:,k]/factorial(d)
            out.append(a)
        self.jet_cache[key]=out
        return out

class HomogeneousWorld:
    def __init__(self,B,k,epsilon,L):
        self.B=B;self.k=k;self.epsilon=epsilon;self.L=L
    def chart(self,x,phi):
        x=np.asarray(x);phi=np.asarray(phi);one=jmake(np.ones_like(x));xx=jmake(x);xx[1,0]=1.
        y0,b0,z0,y1,b1,z1=self.B.jets(phi)
        d=y1-y0;dz=z1-z0;invd=jpow(d,-1);m=jmul(b1-b0-jmul(d,z0),jpow(jmul(d,dz),-1))
        mb=(m-self.epsilon*.5*one)/(1-self.epsilon)
        beta=((self.k+1)*one-(self.k+2)*mb)/self.k
        a=jintpow(one-xx,self.k+2);c=jintpow(xx,self.k+2)
        W=jmul(one-beta,xx-(one-a)/(self.k+2))+jmul(beta,c)/(self.k+2)
        W=self.epsilon*jmul(xx,xx)/2+(1-self.epsilon)*W
        F=b0+jmul(d,jmul(z0,xx)+jmul(dz,W))
        y=y0+jmul(xx,d);Fx=jdiff(F,0);Fy=jmul(Fx,invd)
        yp=jdiff(y0,1)+jmul(xx,jdiff(d,1))
        Fphi=jdiff(F,1)-jmul(Fy,yp)
        radial=F-jmul(y,Fy)
        er=[jmake(np.zeros_like(x)) for _ in range(3)]
        ep=[jmake(np.zeros_like(x)) for _ in range(3)]
        for j in range(4):
            er[0][0,j]=np.cos(phi+j*np.pi/2)/factorial(j)
            er[1][0,j]=np.sin(phi+j*np.pi/2)/factorial(j)
            ep[0][0,j]=-np.sin(phi+j*np.pi/2)/factorial(j)
            ep[1][0,j]=np.cos(phi+j*np.pi/2)/factorial(j)
        inv=jpow(one+jmul(y,y),-.5)
        normal=[jmul(er[0],inv),jmul(er[1],inv),jmul(y,inv)]
        X=[jmul(radial,er[c])+jmul(Fphi,ep[c])+self.B.radius*normal[c] for c in range(3)]
        X[2]+=Fy
        field=np.array([np.stack([q[i,j]*factorial(i)*factorial(j) for q in X],axis=-1) for i,j in ORD])
        # The linear homogeneous convexity matrix, in the actual (y,phi) variables.
        dv=d[0,0];cx=d[0,1]/dv;cc=yp[0,0]/dv
        cphi=(y0[0,2]*2+x*d[0,2]*2)/dv-cc*cx
        fxx=2*F[2,0];fxp=F[1,1];fpp=2*F[0,2]
        ayy=fxx/dv**2
        ayp=fxp/dv-F[1,0]*d[0,1]/dv**2-cc*fxx/dv
        app=F[0,0]+fpp-2*cc*fxp+cc**2*fxx+(cc*cx-cphi)*F[1,0]-y[0,0]*Fy[0,0]
        tensor=np.stack((ayy,ayp,ayp,app),axis=-1).reshape((-1,2,2))
        return field,np.stack([q[0,0] for q in normal],axis=-1),tensor
    def physical(self,s,u):
        s=np.asarray(s);u=np.asarray(u);x=s/self.L
        a=evaluate(self.B.material,u,2);a[0]+=u[:,None];a[1]+=1.
        b=x*x*(3-2*x);bx=6*x*(1-x);bxx=6-12*x
        phi=(1-b[:,None])*a[0,:,0]+b[:,None]*a[0,:,1]
        phix=bx[:,None]*(a[0,:,1]-a[0,:,0])
        phixx=bxx[:,None]*(a[0,:,1]-a[0,:,0])
        phiu=(1-b[:,None])*a[1,:,0]+b[:,None]*a[1,:,1]
        phixu=bx[:,None]*(a[1,:,1]-a[1,:,0])
        phiuu=(1-b[:,None])*a[2,:,0]+b[:,None]*a[2,:,1]
        q,N,K=self.chart(np.broadcast_to(x[:,None],phi.shape).ravel(),phi.ravel())
        q=q.reshape((6,len(s),len(u),3))
        X,A,B,C,D,E=q;px=phix[...,None];pu=phiu[...,None]
        W=np.array([X,(A+B*px)/self.L,B*pu,
            (C+2*D*px+E*px**2+B*phixx[...,None])/self.L**2,
            (D*pu+E*px*pu+B*phixu[...,None])/self.L,
            E*pu**2+B*phiuu[...,None]])
        return W,N.reshape((len(s),len(u),3)),K.reshape((len(s),len(u),2,2)),phiu
    def save(self,path):
        np.savez_compressed(path,boundary_coefficients=self.B.coeff,
            material_gauss_azimuth_coefficients=self.B.material,
            radius=self.B.radius,degree=self.k,uniform_density=self.epsilon,physical_length=self.L)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_shoulder_developments=0,
        old_hermite_world_evaluations=0,old_metric_clock_fits=0,candidates=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        leftpath=tmp/'core'/cfg['paid_left_cloud']['name'];cppath=tmp/'core'/cfg['paid_core']['name']
        state=tmp/'native'/cfg['paid_native_state']['name']
        for p,r in [(leftpath,cfg['paid_left_cloud']),(cppath,cfg['paid_core']),(state,cfg['paid_native_state'])]:
            if info(p)!=r:raise ValueError('A saved complete hard source changed '+str(p))
        with np.load(leftpath,allow_pickle=False) as a:left={k:a[k].copy() for k in ('X','N','u')}
        with np.load(cppath,allow_pickle=False) as a:
            par={k:float(a[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')}
            cu=a['u'].copy();cw=a['six_physical_jets'].copy()
        u=TAU*np.arange(cfg['right_source_angles'])/cfg['right_source_angles']
        W=core_nine(par,0.,u);N=np.cross(W[0,1],W[1,0]);N/=norm(N)[:,None]
        right=dict(X=W[0,0],N=N,u=u)
        B=Boundary(left,right,par,cfg['support_radius'],cfg['boundary_fourier_angles'])
        doc.update(hard_gauss_records=B.records,same_longitude_moments=B.moment);save()
        k=max(2,int(np.ceil(1/B.margin)))
        if k>cfg['maximum_density_degree']:raise ArithmeticError('The first positive moment construction needs too large a degree')
        layouts=[(k,0.),(k,.5),(2*k,.25),(2*k,.75)]
        L=cfg['physical_length'];ports=Ports(state,par,L,cfg['flat_distance'])
        p0=ports.left.p0+ports.left.v*cfg['flat_distance']
        pref=BPoly.from_derivatives([0.,L],[[p0,ports.left.v,0.],[par['P'],-par['t'],-par['P']/par['S']**2]])
        iu=TAU*(np.arange(cfg['independent_boundary_angles'])+.419)/cfg['independent_boundary_angles']
        hard=[ports.nine(side,iu) for side in range(2)]
        for degree,frac in layouts:
            epsilon_max=(B.margin-1/(degree+2))/(.5-1/(degree+2))
            epsilon=frac*epsilon_max
            if epsilon<0:raise ArithmeticError('The constant positive density violates an endpoint moment')
            world=HomogeneousWorld(B,degree,epsilon,L)
            rec=dict(degree=degree,uniform_density=epsilon,uniform_density_maximum=epsilon_max,layouts=[],hard_boundaries=[])
            for nr,nu,shift in cfg['new_layouts']:
                ss=L*(np.arange(nr)+.397)/nr;uu=TAU*(np.arange(nu)+shift)/nu
                W,expected,K,jac=world.physical(ss,uu);rep,Nactual=metric_report(W,pref(ss))
                eig=np.linalg.eigvalsh(K)
                rec['layouts'].append(dict(**rep,radial_points=nr,angles=nu,
                    minimum_homogeneous_convexity=float(eig.min()),
                    maximum_homogeneous_convexity=float(eig.max()),
                    normal_difference=float(np.max(norm(Nactual-expected))),
                    minimum_material_azimuth_derivative=float(jac.min())))
                save()
            for side in range(2):
                W,expected,K,jac=world.physical(np.array([side*L]),iu);true=hard[side]
                actualN=np.cross(W[2,0],W[1,0]);actualN/=norm(actualN)[:,None]
                trueN=np.cross(true[0,1],true[1,0]);trueN/=norm(trueN)[:,None]
                rec['hard_boundaries'].append(dict(side=side,
                    position_error=float(np.max(norm(W[0,0]-true[0,0]))),
                    normal_error=float(np.max(norm(actualN-trueN))),
                    angular_tangent_error=float(np.max(norm(W[2,0]-true[0,1]))),
                    radial_tangent_error=float(np.max(norm(W[1,0]-true[1,0]))),
                    scope='This direct support fixes its scalar endpoint value and slope. Original radial jets and open collars are not yet restored.'))
            ss=L*(np.arange(cfg['ball_radial'])+.311)/cfg['ball_radial']
            uu=TAU*(np.arange(cfg['ball_angles'])+.571)/cfg['ball_angles']
            W,expected,K,jac=world.physical(ss,uu)
            N=np.cross(W[2],W[1]);N/=norm(N)[...,None]
            X=W[0].reshape(-1,3);N=N.reshape(-1,3)
            ci=np.arange(0,len(cu),cfg['core_ball_stride'])
            cX=cw[0,:,ci].reshape(-1,3)
            cN=np.cross(cw[2,:,ci],cw[1,:,ci]);cN/=norm(cN)[...,None];cN=cN.reshape(-1,3)
            li=np.arange(0,len(left['X']),cfg['left_ball_stride'])
            X=np.vstack((X,cX,left['X'][li],[0.,0.,par['H']]))
            N=np.vstack((N,cN,left['N'][li],[0.,0.,1.]))
            reflection=np.array([1.,1.,-1.])
            X=np.vstack((X,X*reflection));N=np.vstack((N,N*reflection))
            rec['normal_balls']=balls(X,N,cfg['test_tube_radius'],cfg['ball_batch'])
            rec['normal_balls']['scope']='The same direct annulus, genuine core samples, original lower hard circle, poles and their reflection. The retained shoulder interior is not included.'
            f=out/('direct-homogeneous-support-world-'+str(len(doc['candidates']))+'.npz');world.save(f)
            rec['definition']=info(f);doc['candidates'].append(rec);save()
        doc['status']='complete_direct_scalar_support_annuli'
        doc['scope']='Four complete actual smooth Cartesian position functions generated directly from the same scalar support, with no radial Hermite interpolant and no independent XYZ correction. This is a spatial seed test; exact registered open collars, a common intrinsic metric, continuous support enclosures and the protected entire shoulder still have to be attained.'
    finally:
        save();print('DIRECT_HOMOGENEOUS_SUPPORT_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
