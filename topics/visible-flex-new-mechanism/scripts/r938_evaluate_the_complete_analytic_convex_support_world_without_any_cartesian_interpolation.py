"""Evaluate one smooth convex support directly, without any Cartesian interpolation or endpoint correction."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.special import logsumexp
from scipy.interpolate import BPoly
from r938_build_the_new_supported_core_annulus_directly_from_one_homogeneous_scalar_support import (
    Boundary,jmake,jmul,jpow,jdiff,evaluate,ORD)
from r938_build_complete_cartesian_annuli_on_the_new_supported_core_with_exact_saved_open_collars import (
    Ports,core_nine,norm,dot,plain,info,metric_report,balls)
TAU=2*np.pi

class GaussMap:
    def __init__(self,path,L):
        with np.load(path,allow_pickle=False) as a:
            self.B=Boundary.__new__(Boundary);self.B.coeff=a['boundary_coefficients']
            self.B.material=a['material_gauss_azimuth_coefficients']
        self.B.jet_cache={};self.L=L;self.cache={}
    def chart(self,x,phi):
        y0,_,_,y1,_,_=self.B.jets(phi)
        xx=jmake(x);xx[1,0]=1;one=jmake(np.ones_like(x))
        y=y0+jmul(xx,y1-y0);inv=jpow(one+jmul(y,y),-.5)
        a=jmake(np.cos(phi));b=jmake(np.sin(phi))
        a[0,1]=-np.sin(phi);a[0,2]=-np.cos(phi)/2
        b[0,1]=np.cos(phi);b[0,2]=-np.sin(phi)/2
        q=[jmul(a,inv),jmul(b,inv),jmul(y,inv)]
        factors=[1,1,2]
        return np.array([np.stack([v[i,j]*factors[i]*factors[j] for v in q],axis=-1) for i,j in ORD])
    def physical(self,s,u):
        import hashlib
        key=(hashlib.sha256(np.asarray(s).tobytes()).hexdigest(),hashlib.sha256(np.asarray(u).tobytes()).hexdigest())
        if key in self.cache:return self.cache[key]
        s=np.asarray(s);u=np.asarray(u);x=s/self.L
        a=evaluate(self.B.material,u,2);a[0]+=u[:,None];a[1]+=1
        b=x*x*(3-2*x);bx=6*x*(1-x);bxx=6-12*x
        phi=(1-b[:,None])*a[0,:,0]+b[:,None]*a[0,:,1]
        px=bx[:,None]*(a[0,:,1]-a[0,:,0]);pxx=bxx[:,None]*(a[0,:,1]-a[0,:,0])
        pu=(1-b[:,None])*a[1,:,0]+b[:,None]*a[1,:,1]
        pxu=bx[:,None]*(a[1,:,1]-a[1,:,0]);puu=(1-b[:,None])*a[2,:,0]+b[:,None]*a[2,:,1]
        q=self.chart(np.broadcast_to(x[:,None],phi.shape).ravel(),phi.ravel()).reshape((6,len(s),len(u),3))
        N,A,B,C,D,E=q;px=px[...,None];pu=pu[...,None]
        result=np.array([N,(A+B*px)/self.L,B*pu,
            (C+2*D*px+E*px**2+B*pxx[...,None])/self.L**2,
            (D*pu+E*px*pu+B*pxu[...,None])/self.L,
            E*pu**2+B*puu[...,None]])
        self.cache[key]=result
        return result

class ConvexWorld:
    def __init__(self,gauss,centers,radius,temperature,batch=24):
        self.gauss=gauss;self.C=centers;self.r=radius;self.tau=temperature;self.batch=batch
    def physical(self,s,u):
        Q=self.gauss.physical(s,u);shape=Q.shape;flat=Q.reshape((6,-1,3));out=np.empty_like(flat)
        curvature_min=np.inf;curvature_max=-np.inf;minradius=np.inf;maxentropy=0.
        for start in range(0,flat.shape[1],self.batch):
            sl=slice(start,start+self.batch);n,v,w,a,b,c=flat[:,sl]
            C=self.C;tau=self.tau;z=n@C.T/tau;lg=logsumexp(z,axis=1);p=np.exp(z-lg[:,None])
            center=p@C;gap=self.r+tau*lg-dot(n,center)
            out[0,sl]=center+gap[:,None]*n
            raws=[v@C.T,w@C.T];d=[r-np.sum(p*r,axis=1)[:,None] for r in raws]
            first=[(p*dj)@C/tau for dj in d]
            gaps=[-dot(n,q) for q in first]
            out[1,sl]=first[0]+gaps[0][:,None]*n+gap[:,None]*v
            out[2,sl]=first[1]+gaps[1][:,None]*n+gap[:,None]*w
            for j,(q,i,k) in enumerate([(a,0,0),(b,0,1),(c,1,1)]):
                raw=q@C.T;dv=raw-np.sum(p*raw,axis=1)[:,None]
                weight=p*(d[i]*d[k]/tau**2+dv/tau)
                second=weight@C-np.sum(weight,axis=1)[:,None]*center
                # gap_ik=-n_k dot center_i - n dot center_ik.
                g2=-dot((v,w)[k],first[i])-dot(n,second)
                out[3+j,sl]=second+g2[:,None]*n+gaps[i][:,None]*(v,w)[k]+gaps[k][:,None]*(v,w)[i]+gap[:,None]*q
            nh=norm(n[:,:2]);er=n[:,:2]/nh[:,None]
            ephi=np.column_stack((-er[:,1],er[:,0],np.zeros_like(nh)))
            ey=np.column_stack((-n[:,2,None]*er,nh))
            p1=ey@C.T;p2=ephi@C.T
            d1=p1-np.sum(p*p1,axis=1)[:,None];d2=p2-np.sum(p*p2,axis=1)[:,None]
            aa=gap+np.sum(p*d1*d1,axis=1)/tau
            bb=np.sum(p*d1*d2,axis=1)/tau
            cc=gap+np.sum(p*d2*d2,axis=1)/tau
            rad=np.linalg.eigvalsh(np.stack((aa,bb,bb,cc),axis=-1).reshape((-1,2,2)))
            minradius=min(minradius,float(rad.min()))
            curvature_min=min(curvature_min,float(1/rad.max()))
            curvature_max=max(curvature_max,float(1/rad.min()))
            maxentropy=max(maxentropy,float(np.max((gap-self.r)/tau)))
        return out.reshape(shape),dict(minimum_support_radius=minradius,
            support_curvature_range=[curvature_min,curvature_max],maximum_weight_entropy=maxentropy)
    def save(self,path):
        np.savez_compressed(path,centers=self.C,radius=self.r,temperature=self.tau,
            physical_length=self.gauss.L,boundary_coefficients=self.gauss.B.coeff,
            material_gauss_azimuth_coefficients=self.gauss.B.material)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_shoulder_developments=0,
        old_cartesian_interpolants=0,old_positive_moment_fields=0,candidates=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        records=[('native','paid_native_state'),('core','paid_core'),('core','paid_left_cloud'),('direct','paid_boundary_map')]
        for folder,key in records:
            if info(tmp/folder/cfg[key]['name'])!=cfg[key]:raise ValueError('An archived physical source changed '+key)
        with np.load(tmp/'core'/cfg['paid_left_cloud']['name'],allow_pickle=False) as a:
            leftX=a['X'].copy();leftN=a['N'].copy();leftU=a['u'].copy()
        with np.load(tmp/'core'/cfg['paid_core']['name'],allow_pickle=False) as a:
            par={k:float(a[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')}
            CW=a['six_physical_jets'].copy();cu=a['u'].copy()
        coreX=CW[0].reshape(-1,3);coreN=np.cross(CW[2],CW[1]);coreN/=norm(coreN)[...,None];coreN=coreN.reshape(-1,3)
        r=cfg['support_radius']
        centers=np.vstack((leftX-r*leftN,coreX-r*coreN,[0.,0.,par['H']-r]))
        center_radius=float(np.max(norm(centers)))
        doc.update(center_count=len(centers),center_radius=center_radius)
        L=cfg['physical_length'];gauss=GaussMap(tmp/'direct'/cfg['paid_boundary_map']['name'],L)
        ports=Ports(tmp/'native'/cfg['paid_native_state']['name'],par,L,cfg['flat_distance'])
        p0=ports.left.p0+ports.left.v*cfg['flat_distance']
        pref=BPoly.from_derivatives([0.,L],[[p0,ports.left.v,0.],[par['P'],-par['t'],-par['P']/par['S']**2]])
        iu=TAU*(np.arange(cfg['independent_boundary_angles'])+.293)/cfg['independent_boundary_angles']
        hard=[ports.nine(side,iu) for side in range(2)]
        for temperature in cfg['new_temperatures']:
            world=ConvexWorld(gauss,centers,r,temperature,cfg['support_batch'])
            rec=dict(temperature=temperature,analytic_origin_radius_bound=center_radius+r+temperature*np.log(len(centers)),
                analytic_principal_curvature_upper=1/r,layouts=[],hard_boundaries=[])
            for nr,nu,shift in cfg['new_layouts']:
                s=L*(np.arange(nr)+.413)/nr;u=TAU*(np.arange(nu)+shift)/nu
                W,rad=world.physical(s,u);rep,N=metric_report(W,pref(s))
                Q=gauss.physical(s,u)
                rec['layouts'].append(dict(**rep,**rad,radial_points=nr,angles=nu,
                    actual_to_support_normal_error=float(np.max(norm(N-Q[0])))))
                save()
            for side in range(2):
                W,rad=world.physical(np.array([side*L]),iu);T=hard[side]
                N=np.cross(W[2,0],W[1,0]);N/=norm(N)[:,None]
                trueN=np.cross(T[0,1],T[1,0]);trueN/=norm(trueN)[:,None]
                rec['hard_boundaries'].append(dict(side=side,
                    position_error=float(np.max(norm(W[0,0]-T[0,0]))),
                    angular_tangent_error=float(np.max(norm(W[2,0]-T[0,1]))),
                    radial_tangent_error=float(np.max(norm(W[1,0]-T[1,0]))),
                    normal_error=float(np.max(norm(N-trueN))),
                    scope='Actual softmax positions have the stated boundary error. No hard collar correction is present.'))
            s=L*(np.arange(cfg['ball_radial'])+.523)/cfg['ball_radial'];u=TAU*(np.arange(cfg['ball_angles'])+.719)/cfg['ball_angles']
            W,rad=world.physical(s,u);N=np.cross(W[2],W[1]);N/=norm(N)[...,None]
            X=W[0].reshape(-1,3);N=N.reshape(-1,3)
            ref=np.array([1.,1.,-1.]);XX=np.vstack((X,X*ref));NN=np.vstack((N,N*ref))
            rec['own_reflected_balls']=balls(XX,NN,cfg['test_tube_radius'],cfg['ball_batch'])
            rec['minimum_both_offset_height']=float(np.min(X[:,2]-cfg['test_tube_radius']*abs(N[:,2])))
            ci=np.arange(0,len(coreX),cfg['core_ball_stride']);li=np.arange(0,len(leftX),cfg['left_ball_stride'])
            Y=np.vstack((X,coreX[ci],leftX[li],[0.,0.,par['H']]))
            M=np.vstack((N,coreN[ci],leftN[li],[0.,0.,1.]))
            YY=np.vstack((Y,Y*ref));MM=np.vstack((M,M*ref))
            rec['mixed_true_core_and_rim_balls']=balls(YY,MM,cfg['test_tube_radius'],cfg['ball_batch'])
            rec['mixed_scope']='This mixed cloud includes different hard donors with a nonzero positional mismatch. It diagnoses the cost of joining them; it is not a continuous completed surface.'
            file=out/('direct-analytic-convex-support-world-'+str(len(doc['candidates']))+'.npz');world.save(file);rec['definition']=info(file)
            doc['candidates'].append(rec);save()
        doc['status']='complete_direct_analytic_convex_support_positions'
        doc['scope']='One analytic finite-center log-sum-exp support defines each entire world and all six derivatives directly. The positive radius tensor is an identity, and the actual spatial derivatives are checked independently. The Gauss chart, hard-join errors, provisional common-metric error, and reflected pair tests are explicit. No complete hard-joined isometric carrier is asserted.'
    finally:
        save();print('DIRECT_ANALYTIC_CONVEX_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
