"""Start at the physical cylindrical waist and sweep the whole hemisphere in its own orthogonal area coordinates."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import RectBivariateSpline,CubicSpline,PchipInterpolator
from whole_ray_connector import Ring
from joined_material import member
from original_mass_vectors import WholePhysicalMass


def angular(v,order=1):
    n=len(v)
    return np.fft.irfft((1j*np.arange(n//2+1))**order*np.fft.rfft(v),n=n)


def actual_K(e,h,ee,eh,hh):
    v=np.cross(e,h);d=np.linalg.norm(v,axis=1);n=v/d[:,None]
    return ((ee*n).sum(1)*(hh*n).sum(1)-(eh*n).sum(1)**2)/(d*d)


class Coefficients:
    def __init__(self,R,n,sub,nz):
        self.H=H=WholePhysicalMass(R,n,sub);W=R.W;u=H.omega
        cap=np.unique(np.concatenate([np.linspace(a,b,sub+1) for a,b in zip(W.breaks,W.breaks[1:])]))
        ring=np.unique(np.r_[np.linspace(0,R.w,12*sub+1),np.geomspace(1e-7,.08,5*sub),.02])
        ks=[]
        for v in cap:
            ks.append(actual_K(*W.jets(max(v,1e-7),u)))
        for v in ring[1:]:
            X,U,V,UU,UV,VV=R.chart(R.w-v,u)
            ks.append(actual_K(U,V,UU,UV,VV))
        ks.extend(np.zeros((16,n)))
        K=np.array(ks)
        z=np.linspace(0,1,nz)
        uu=np.r_[u[-5:]-2*np.pi,u,u[:5]+2*np.pi]
        self.afields=[]
        for j,items in enumerate((H.af,H.bf,[PchipInterpolator(H.af[i].x,K[:,i]) for i in range(n)])):
            v=np.column_stack([f(z*H.tot[i]) for i,f in enumerate(items)])
            self.afields.append(RectBivariateSpline(z,uu,np.c_[v[:,-5:],v,v[:,:5]],kx=3,ky=3,s=0))
        self.me=CubicSpline(np.r_[u,2*np.pi],np.r_[H.tot,H.tot[0]],bc_type='periodic')
        self.R=R.R;self.h=R.h;self.ae=np.mean(H.tot)

    def evaluate(self,M,u):
        uv=np.mod(u,2*np.pi)
        mu=self.me(uv);z=M/mu
        if np.min(z)<=1e-5 or np.max(z)>1+1e-7:
            raise ArithmeticError(('chart reached a native-coordinate endpoint',float(z.min()),float(z.max())))
        aa,bb,kg=(p.ev(z,uv) for p in self.afields)
        a=aa/M;b=bb;c=(1+b*b)/a
        return a,b,c,kg,z


def sweep(C,n,cfl):
    omega=np.arange(n)*2*np.pi/n
    start=C.ae-C.R*C.h
    Y=np.stack([C.me(omega)-C.R*C.h,np.zeros(n)],axis=1)
    a0=start;rows=[];fields=[];step=0;failure=None
    bin_edges=np.linspace(start,0,241);save_index=0
    pred=C.R**2;sp=0.;
    def rhs(Y):
        M=Y[:,0];v=omega+Y[:,1]
        p=angular(M);q=1+angular(Y[:,1])
        a,b,c,K,z=C.evaluate(M,v);bv=a*p+b*q;cv=b*p+c*q
        s=bv*p+cv*q
        if not np.isfinite(s).all() or s.min()<=2e-6:
            raise ArithmeticError(('transverse speed ceased to be positive',float(s.min())))
        return np.stack([cv/s,-bv/s],axis=1),(s,K,z,q)
    while a0>1e-5 and step<36000:
        try:V,(s,K,z,q)=rhs(Y)
        except ArithmeticError as ex:failure=str(ex);break
        if a0<=bin_edges[save_index]+1e-9:
            avg=s.mean();mid=.5*(s.min()+s.max());log=.5*np.log(s.max()/s.min())
            # In an orthogonal, exact-area chart the two relative diagonal entries are
            # reciprocal for every radial target. Their minimax radial choice is geometric mean.
            row=dict(area=a0,remaining_fraction=a0/C.ae,s=[float(s.min()),float(avg),float(s.max())],
                     best_radial_absolute_log=float(log),physical_K=[float(K.min()),float(K.mean()),float(K.max())],
                     min_native_mass_fraction=float(z.min()),min_native_angular_speed=float(q.min()),predicted_mean_s=pred,
                     mean_flux_error=float(avg-pred),angular_modes=[float(v) for v in abs(np.fft.rfft(s/avg)/n)[1:7]])
            rows.append(row);fields.append((a0,Y.copy(),s.copy(),K.copy()));save_index=min(save_index+1,len(bin_edges)-1)
        h=min(.045,cfl*s.min()*2*np.pi/n,a0/12,max(1.e-10,a0-bin_edges[save_index]))
        if h<1e-9:
            failure='adaptive step reached the declared diagnostic floor';break
        try:
            v2,(s2,k2,_,_)=rhs(Y-.5*h*V);v3,(s3,k3,_,_)=rhs(Y-.5*h*v2);v4,(s4,k4,_,_)=rhs(Y-h*v3)
        except ArithmeticError as ex:failure=str(ex);break
        # Integral identity: with A=area/(2pi), s=|F_alpha|^2, K=-(s_AA+(1/s)_alphaalpha)/2.
        # Integrate its mean equation by the same RK stages, independently from the physical map.
        g1=-2*K.mean();g2=-2*k2.mean();g3=-2*k3.mean();g4=-2*k4.mean()
        pred+=-h*(sp+2*(sp-h*g1/2)+2*(sp-h*g2/2)+(sp-h*g3))/6
        sp-=h*(g1+2*g2+2*g3+g4)/6
        Y-=h*(V+2*v2+2*v3+v4)/6
        a0-=h;step+=1
    report=dict(angles=n,steps=step,last_area=a0,first_stop=failure,complete_pole=False,
                initial=rows[0],last_saved=rows[-1],largest_best_radial_log=max(g['best_radial_absolute_log'] for g in rows),
                first_over_001=next((g for g in rows if g['best_radial_absolute_log']>.01),None),
                first_over_010=next((g for g in rows if g['best_radial_absolute_log']>.1),None))
    result=dict(A=np.array([v[0] for v in fields]),native_mass_and_longitude_shift=np.array([v[1] for v in fields]),
                angular_speed_squared=np.array([v[2] for v in fields]),world_gaussian_curvature=np.array([v[3] for v in fields]))
    return report,rows,result


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root/str(cfg['parent_archive']),cfg['parent_member'])) as z:data={k:z[k] for k in z}
    R=Ring(data,root,4096);R.initialize_chart(root);summaries=[]
    for n,sub,nz,cfl in ((128,7,1025,.22),(256,10,2049,.17)):
        C=Coefficients(R,n,sub,nz);rep,rows,bank=sweep(C,n,cfl)
        print('TARGET_FREE_ORTHOGONAL_WHOLE_WAIST_SWEEP',json.dumps(rep),flush=True)
        summaries.append(dict(report=rep,stations=rows))
        np.savez_compressed(out/('whole-waist-orthogonal-area-and-latitude-traces-'+str(n)+'.npz'),**bank)
    A=summaries[0]['stations'];B=summaries[1]['stations']
    keep=min(len(A),len(B))
    checkpoints=[]
    for i in np.unique(np.r_[np.arange(0,keep,max(1,keep//12)),keep-1]):
        checkpoints.append(dict(coarse_area=A[i]['area'],fine_area=B[i]['area'],coarse_error=A[i]['best_radial_absolute_log'],
               fine_error=B[i]['best_radial_absolute_log'],fine_flux_error=B[i]['mean_flux_error']))
    print('TWO_INDEPENDENT_WHOLE_ORBIT_FOLIATIONS_AT_MATCHING_AREA_FRACTIONS',json.dumps(checkpoints),flush=True)
    (out/'target-free-orthogonal-orbit-diagnostic.json').write_text(json.dumps(summaries))


if __name__=='__main__':main()
