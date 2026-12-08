"""Assemble the actual changed disk, a Cauchy-matched movable annulus, the round seat, and the second cap as one closed C2 physical map."""
from pathlib import Path
import json
import sys

import numpy as np
from scipy.optimize import linprog

from joined_material import member
from actual_closed_waist import restored_gamma
from physical_saddle_shoulder import shoulder,SERIES
from green_mixed_parent import add,setgrid,adjust_jets,raddesign
from geodesic_step import Changed
from axial_lengths import extra


def hermite(left,right,w):
    a,b,c=left[0],w*left[1],w*w*left[2]/2
    D=right[0]-a-b-c;E=w*right[1]-b-2*c;Q=w*w*right[2]-2*c
    return np.stack([a,b,c,10*D-4*E+Q/2,-15*D+7*E-Q,6*D-3*E+Q/2])


def val(c,t,w,d):
    F=np.zeros_like(c[0])
    for j in range(5,d-1,-1):
        z=1 if d==0 else j if d==1 else j*(j-1)
        F=F*t+c[j]*z
    return F/w**d


def rim(data,n):
    C=data['parent_fourier'];c,R,J,L,_=data['arc_constants']
    j=np.arange(C.shape[1])[:,None]
    radius=L*(1-7*c/15)
    cp=j*C[0]-2*C[1]
    cpp=j*(j-1)*C[0]-(4*j+2)*C[1]+8*C[2]
    modes=[C[0],-cp/radius,(cpp+c*cp)/radius**2]
    return np.stack([[np.fft.irfft(n*v*(1j*j)**k,axis=0,n=n) for v in modes] for k in range(3)])


class Whole:
    def __init__(self,data,root,n):
        self.data=data
        self.n=n;self.W=Changed(data);self.W.delta=data['new_ray_world_coefficients'].copy()
        self.ori=float(data['orientation']);self.c,self.R,J,self.L,_=data['arc_constants']
        self.w=.45;self.h=1.08;self.save=[];self.support=[];self.stats={}
        self.T=np.tile([0.,1.,0.],(n,1));zeros=np.zeros_like(self.T)
        self.u=2*np.pi*np.arange(n)/n
        C,T,A=restored_gamma(root,self.R*2*np.pi,dict(waist_parameters=[0.,0.]))(self.R*self.u)
        self.G=[C,T*self.R,A*self.R**2]
        C=C+self.h*self.T
        self.left=np.stack([[C,self.T,zeros],[self.G[1],zeros,zeros],[self.G[2],zeros,zeros]])
        self.right=rim(data,n)
        self.cp=[hermite(l,r,self.w) for l,r in zip(self.left,self.right)]
        cut=.43
        j,jp,_,_=shoulder(cut)
        jpp=sum(4*k*(4*k-1)*float(a)*cut**(4*k-2) for k,a in enumerate(SERIES) if k)
        self.jtail=hermite((j,jp,jpp),(self.L*(1-7*self.c/15)/self.R,(self.c-1)/self.R,0.),self.w-cut)

    def j(self,v):
        if v<=.43:
            j,jp,_,_=shoulder(v)
            jpp=sum(4*k*(4*k-1)*float(a)*v**(4*k-2) for k,a in enumerate(SERIES) if k)
            return j,jp,jpp
        return tuple(val(self.jtail,(v-.43)/.02,.02,k) for k in range(3))

    def shoulder_data(self,v):
        j,jp,jpp=self.j(v);a=self.R*j
        c,d,e=self.cp;t=v/self.w
        pos=val(c,t,self.w,0);dv=val(c,t,self.w,1);dvv=val(c,t,self.w,2)
        du=val(d,t,self.w,0);duv=val(d,t,self.w,1);duu=val(e,t,self.w,0)
        F=np.stack([pos,du/a,dv,(duu+a*self.R*jp*dv)/a**2,(duv-jp/j*du)/a,dvv])
        return F,-jpp/j

    def check(self,label,q,K,ori,save=True):
        X,E,V,D0,D1,D2=q
        n=np.cross(E,V);ar=np.linalg.norm(n,axis=1);N=ori*n/np.maximum(ar,1e-18)[:,None]
        g0=(E*E).sum(1);g1=(E*V).sum(1);g2=(V*V).sum(1)
        a=np.sum(N*D0,axis=1);b=np.sum(N*D1,axis=1);c=np.sum(N*D2,axis=1)
        det2=ar*ar
        kg=(a*c-b*b)/np.maximum(det2,1.e-30)
        tr=(g2*a-2*g1*b+g0*c)/np.maximum(det2,1.e-30)
        curv=(abs(tr)+np.sqrt(np.maximum(tr*tr-4*kg,0)))/2
        hi=(g0+g2+np.hypot(g0-g2,2*g1))/2;lo=det2/np.maximum(hi,1e-30)
        S=[ar.min(),lo.min(),hi.max(),curv.max(),2*np.linalg.norm(X,axis=1).max(),kg.min(),kg.max(),
           abs(K-kg).max(),float(K)]
        rec=self.stats.setdefault(label,dict(min_jac=1e20,gmin=1e20,gmax=0.,maxcurvature=0.,point_d=0.,minK=1e9,maxK=-1e9,Kdiff=0.,targetKmin=1e9,targetKmax=-1e9))
        for field,value in zip(('min_jac','gmin','gmax','maxcurvature','point_d','minK','maxK','Kdiff','targetKmin','targetKmax'),S+[S[-1]]):
            func=min if field in ('min_jac','gmin','minK','targetKmin') else max
            rec[field]=func(rec[field],float(value))
        self.support.append(N*(X-.955*N))
        if save:self.save.append(X[::self.n//128].copy())

    def run(self):
        C,T,A=self.G
        for v in np.linspace(0,self.h,25):
            self.check('cylinder',np.stack([C+v*self.T,T/self.R,self.T,A/self.R**2,0*A,0*A]),0.,-self.ori)
        for v in np.unique(np.r_[np.linspace(0.,self.w,257),np.linspace(.43,.45,81)])[1:]:
            q,K=self.shoulder_data(v)
            self.check('joining_annulus',q,K,-self.ori)
        q1=self.shoulder_data(self.w)[0];j,jp,_=self.j(self.w);a=self.R*j
        # Revert connection terms to check the complete raw first and second boundary jets.
        got=[q1[0],a*q1[1],q1[2],a*a*q1[3]-a*self.R*jp*q1[2],a*q1[4]+jp/j*a*q1[1],q1[5]]
        need=[self.right[0,0],self.right[1,0],self.right[0,1],self.right[2,0],self.right[1,1],self.right[0,2]]
        interface=[float(np.linalg.norm(x-y,axis=1).max()) for x,y in zip(got,need)]
        z=self.data;m=int(z['mmax']);parts=int(z['parts']);t=z['radial_nodes'][::-1]
        b,kg,rho,f,_=raddesign(t,self.W.shape,self.W.h)
        for k in range(0,len(t),8):
            chunk=slice(k,k+8);B,F,_,_=setgrid(z['parent_fourier'],self.W.shape,t[chunk],self.n,self.n,m,parts,z['scale'])
            F+=add(B,z['added_bspline'],self.n)+extra(rho[chunk],t[chunk],self.W.shape,self.n,z['axis_control_coefficients'])
            for j,(r,ss) in enumerate(zip(rho[chunk],t[chunk])):
                xx,dr,du,drr,dru,duu=self.W.displacement_jets(r,self.u);lam=self.L*f[k+j]/r;fp=1-2*self.c*ss*ss+self.c*ss**4
                F[j]+=np.stack([xx,du/lam,dr/lam,(duu+(fp-1)*dr/r)/lam**2,(dru+(1-fp)*du/r)/lam**2,(drr+(1-fp)*dr/r)/lam**2])
            F=adjust_jets(F,b[chunk])
            for j,row in enumerate(F):
                self.check('polar_disk',row,kg[k+j],self.ori,save=k+j!=0)
        data=np.concatenate(self.support);keep=np.array([np.argmin(data.sum(axis=1))])
        for count in range(64):
            lp=linprog([0.,0.,0.,-1.],A_ub=np.c_[-data[keep],np.ones(len(keep))],b_ub=np.zeros(len(keep)),
                       A_eq=[[1.,1.,1.,0.]],b_eq=[3.],bounds=[(.003,2.994)]*3+[(None,None)],method='highs')
            if not lp.success:raise ArithmeticError(lp.message)
            values=data@lp.x[:3];bad=int(values.argmin())
            if float(lp.x[3]-values[bad])<1e-9:break
            keep=np.unique(np.r_[keep,bad])
        return dict(regions=self.stats,raw_rim_C2_errors=interface,diagonal_SPD=lp.x[:3].tolist(),
                    inward_SPD_margin=float(values.min()),onsurface_SPD_requires_separate_test=True,
                    tube_trial=.955,whole_mirror='reflection across y=0',azimuths=self.n,
                    material_collar_half_height=self.h,connector_width=self.w,strict_rim_arity='one literal tensor-product physical interpolant')


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root/str(cfg['parent_archive']),cfg['parent_member'])) as z:data={k:z[k] for k in z}
    W=Whole(data,root,4096);diag=W.run()
    upper=np.asarray(W.save,dtype=np.float32)
    # The retained original polynomial pole, not 128 copies of the smallest circle, closes the mesh.
    P=data['parent_fourier'][:,0,:].sum(0).real
    merged=np.concatenate([upper[:0:-1]*np.array([1.,-1.,1.]),upper])
    nv=merged.shape[1];nr=len(merged);ring=np.arange((nr-1)*nv).reshape(-1,nv);side=np.roll(ring,-1,axis=1)
    t0=np.stack([ring,side,ring+nv],-1).reshape(-1,3);t1=np.stack([side,side+nv,ring+nv],-1).reshape(-1,3)
    pole0=nr*nv;pole1=pole0+1;i=np.arange(nv);j=np.roll(i,-1)
    fac=np.vstack([t0,t1,np.stack([j,i,0*i+pole0],-1),np.stack([i+(nr-1)*nv,j+(nr-1)*nv,0*i+pole1],-1)])
    pts=np.vstack([merged.reshape(-1,3),P*[1,-1,1],P]).astype('float32')
    diag['mesh_vertices']=len(pts);diag['mesh_faces']=len(fac)
    print('ONE_C2_CLOSED_SPHERE_WITH_THE_ACTUAL_WEAK_SEAT_NEW_JOINED_ANNULUS_AND_MIXED_CAP',json.dumps(diag),flush=True)
    np.savez_compressed(out/'one-complete-seat-and-two-actual-geodesic-caps-mesh.npz',vertices=pts,faces=fac.astype('int32'))
    np.savez_compressed(out/'literal-waist-to-true-geodesic-cap-seam-polynomial-data.npz',
                        collar_angular_Hermite_jet_coefficients=np.asarray(W.cp)[:,:,::32],
                        target_end_tail=W.jtail,fine_index=np.arange(0,4096,32),period=2*np.pi*W.R)
    (out/'whole-C2-closed-sphere-and-all-three-region-tests.json').write_text(json.dumps(diag))


if __name__=='__main__':
    main()
