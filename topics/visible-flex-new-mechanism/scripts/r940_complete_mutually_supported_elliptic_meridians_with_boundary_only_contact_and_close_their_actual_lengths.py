"""Retain the true boundary rolling-center exposure only. The smooth maximum permits the physical bulk to overtake the ribbon in its interior. Solve the remaining real axis-length equation in the full support field."""
import json,hashlib,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r940_match_the_actual_two_full_convex_meridian_lengths_by_global_support_controls_on_the_new_reflected_elliptic_cap import Controls,length,mesh,table
from r940_project_the_true_elliptic_meridian_generators_behind_the_entire_exposed_rim_and_join_two_convex_supports_by_a_regularized_maximum import Projected
from r940_complete_the_stronger_elliptic_waist_by_rolling_the_actual_two_meridians_and_matching_all_normal_radii_at_the_positive_rim import Support,vecdot

class BoundaryOnly(Support):
    normal_map=Projected.normal_map
    def __init__(self,data,r,temp,width,delta,bias,margin,mul):
        super().__init__(data,r,temp,width,delta,1)
        self.bias=bias;self.eta=.08*bias;self.seammax=-1e9;self.outermin=1e9
        n=len(self.w.fields[0]);P=self.donors[n:];C=np.array([0.,0.,.5]);tt=np.ones(len(P))
        top=np.arange(n*mul)*2*np.pi/(n*mul);Rim,_,_=self.centers(top)
        lift=-1e30
        for j in range(0,len(top),256):
            U=top[j:j+256];ed=self.edge(U);N=ed['N'];Y=ed['Y'];cut=vecdot(Y,N)-N@C-margin
            assert cut.min()>0
            vals=N@(P-C).T
            lift=max(lift,float((vals-cut[:,None]).max()))
            tt=np.minimum(tt,np.min(np.where(vals>0,cut[:,None]/np.maximum(vals,1e-16),2.),axis=0))
        P=C+tt[:,None]*(P-C);self.donors=np.vstack((Rim,P));self.outer=np.linalg.norm(self.donors,axis=1).max()+r
        self.max_projection=lift;self.scale=tt.min()
def close(S,C,h,d,L,dc,trust):
    n=C.n;g=dc[0]-dc[1]
    # Complete equal meridian length is affine in this common support representation.
    eq=np.r_[g,0][None,:];b=np.array([L[1]-L[0]])
    A=[];ay=[];target=.275
    for angle in np.arange(6)*np.pi/6:
        v=np.array([np.cos(angle),np.sin(angle)])
        val=h[:,3]*v[0]**2+2*h[:,4]*v[0]*v[1]+h[:,5]*v[1]**2;ii=np.argsort(val)[:260]
        ring=d[ii,3]*v[0]**2+2*d[ii,4]*v[0]*v[1]+d[ii,5]*v[1]**2
        A.append(np.c_[-ring,np.ones(len(ii))]);ay.append(val[ii])
    o=np.r_[np.zeros(n),-1.]
    for j in range(11):
        res=linprog(o,A_ub=np.vstack(A),b_ub=np.concatenate(ay),A_eq=eq,b_eq=b,bounds=[(-trust,trust)]*n+[(.15,.315)],method='highs')
        if not res.success:return None
        x=res.x[:-1];q=h+np.einsum('ijk,k->ij',d,x);eig,vec=np.linalg.eigh(table(q));ii=np.argsort(eig[:,0])[:320];ii=ii[eig[ii,0]<res.x[-1]-1e-5]
        if not len(ii):return x
        a=vec[ii,0,0];b0=vec[ii,1,0];B=d[ii,3]*a[:,None]**2+2*d[ii,4]*(a*b0)[:,None]+d[ii,5]*b0[:,None]**2
        A.append(np.c_[-B,np.ones(len(ii))]);ay.append(h[ii,3]*a*a+2*h[ii,4]*a*b0+h[ii,5]*b0*b0)
    return x
def price(h,d,x):
    h=h+np.einsum('ijk,k->ij',d,x);e=np.linalg.eigvalsh(table(h));return dict(min_R=float(e[:,0].min()),max_R=float(e[:,1].max()),D_sample=2*np.linalg.norm(h[:,:3],axis=1).max(),min_h=float(h[:,0].min()))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    files={hashlib.sha256(f.read_bytes()).hexdigest():f for f in root.rglob('*.npz')};rows=[];saved=[]
    C=Controls(18,4)
    for member in cfg['members']:
        d0=np.load(files[member]);r=float(d0['rolling_radius'])
        for prof in cfg['soft']:
            S=BoundaryOnly(d0,r,*prof)
            L,dc=length(S,C,12);L2,dc2=length(S,C,20)
            H,D=mesh(S,C,*cfg['grid'])
            # Test both compact-max selectors at the true boundary and outer edge.
            u=np.arange(257)*2*np.pi/257;ub,ed=S.rim(u)
            for l in [ed['b'][:,0],ed['b'][:,0]+S.width]:S.normal_map(u,l,ub,ed)
            row=dict(member=member,profile=prof,rolling_radius=r,intended=d0['HL'].tolist(),before=L2.tolist(),quadrature_difference=(L-L2).tolist(),projection=S.max_projection,minimum_scale=S.scale,branch=[S.seammax,S.outermin,S.eta],original=price(H,D,np.zeros(C.n)))
            if S.seammax < -S.eta and S.outermin>S.eta:
                x=close(S,C,H,D,L2,dc2,cfg['trust'])
                if x is not None:
                    H1,D1=mesh(S,C,*cfg['audit'],off=.5);q=price(H1,D1,x);q.update(arclength=(L2+dc2@x).tolist(),independent_order=(L+dc@x).tolist(),maximum_coefficient=float(abs(x).max()))
                    row['changed']=q;f=out/f'boundary-only-elliptic-rolling-cap-with-actual-equal-meridians-{member[:8]}-{S.width}.npz'
                    np.savez_compressed(f,member=member,r=r,profile=prof,coefficients=x,radial=18,modes=4);saved.append([f.name,hashlib.sha256(f.read_bytes()).hexdigest()])
            rows.append(row);print(json.dumps(row),flush=True)
            (out/'boundary-only-elliptic-support-caps-and-their-actual-closed-lengths.json').write_text(json.dumps(dict(rows=rows,saved=saved)))
if __name__=='__main__':main()
