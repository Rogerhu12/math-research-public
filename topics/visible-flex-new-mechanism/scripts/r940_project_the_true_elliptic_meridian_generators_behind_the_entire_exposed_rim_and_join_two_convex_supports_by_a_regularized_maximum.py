"""Keep one convex local radius tensor and one convex bulk tensor through the change of support. Test all real terminal planes before applying the change."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from r940_complete_the_stronger_elliptic_waist_by_rolling_the_actual_two_meridians_and_matching_all_normal_radii_at_the_positive_rim import Support,sphere,vecdot,step,const_correct

class Projected(Support):
    def __init__(self,data,r,temp,width,delta,spacing,bias,margin):
        super().__init__(data,r,temp,width,delta,spacing);self.bias=bias;self.eta=bias*.08
        u,ed=self.rim(np.arange(384)*2*np.pi/384);ph=ed['az'];P=self.donors.copy();nr=len(self.w.fields[0][::spacing]);P=P[nr:]
        C=np.array([0.,0.,.5]);L=len(P);tt=np.ones(L)
        for y in np.linspace(0,width,7):
            nn=sphere(ph,ed['b'][:,0]+y)[0];U=u.copy()
            for _ in range(7):
                _,yp,ypp=self.centers(U);U-=np.clip(vecdot(yp,nn)/vecdot(ypp,nn),-.07,.07)
            Y,yp,ypp=self.centers(U);cut=vecdot(Y,nn)-nn@C-margin
            assert np.min(cut)>0
            vals=nn@(P-C).T;quot=np.where(vals>1e-14,cut[:,None]/np.maximum(vals,1e-14),2.)
            tt=np.minimum(tt,np.min(quot,axis=0))
        P=C+tt[:,None]*(P-C);self.donors=np.concatenate([self.donors[:nr],P]);self.outer=np.linalg.norm(self.donors,axis=1).max()+r
        self.ge0['minimum_physical_donor_scale']=float(tt.min());self.ge0['moved_generators']=int(np.sum(tt<1));self.seammax=-1e9;self.outermin=1e9
    def normal_map(self,phi,lat,ub=None,edge=None):
        if ub is None:ub,edge=self.rim(phi)
        n,e,v=sphere(phi,lat);h=self.thermal(n,e,v);b,bp,bpp=edge['b'].T;K,kp,kpp=edge['kap'].T;y=lat-b;c=np.cos(lat);t=np.tan(lat)
        # A small support lift across the collar permits the compact regularized maximum to select the prescribed owner on each exact boundary.
        ds,d1,d2=step(y/self.width);x0=self.bias*(2*ds-1);d1*=2*self.bias/self.width;d2*=2*self.bias/self.width**2
        mask=(y>0)&(y<self.width);ij=np.where(mask)[0]
        h[:,0]+=x0;h[:,3]+=x0;h[:,5]+=x0
        if len(ij):
            yu=-bp[ij]/c[ij];hxx=-bpp[ij]/c[ij]**2-t[ij];hxy=-bp[ij]*t[ij]/c[ij]
            h[ij,1]+=d1[ij]*yu;h[ij,2]+=d1[ij]
            h[ij,3]+=d2[ij]*yu**2+d1[ij]*hxx;h[ij,4]+=d2[ij]*yu+d1[ij]*hxy;h[ij,5]+=d2[ij]
        m=y<=self.width*(1+1e-9)+1e-12;cost=0.
        if np.any(m):
            U=ub[m].copy();nn=n[m]
            for _ in range(6):
                _,yp,ypp=self.centers(U);de=vecdot(ypp,nn);U-=np.clip(vecdot(yp,nn)/de,-.07,.07)
            Y,yp,ypp=self.centers(U);den=-vecdot(ypp,nn);a=vecdot(yp,e[m]);d=vecdot(yp,v[m])
            assert den.min()>0
            loc=np.stack((self.r+vecdot(Y,nn),vecdot(Y,e[m]),vecdot(Y,v[m]),self.r+a*a/den,a*d/den,self.r+d*d/den),1)
            cost=float(np.abs(vecdot(yp,nn)).max())
            d=h[m]-loc;v0=d[:,0];et=self.eta;q=np.clip((v0+et)/(2*et),0,1)
            w=q**3*(10-15*q+6*q*q);ww=15*q*q*(1-q)**2/et
            cmax=np.where(v0>et,v0,2*et*q**4*(2.5-3*q+q*q))
            res=loc+w[:,None]*d;res[:,0]=loc[:,0]+cmax
            cur=cmax-w*v0;res[:,3]+=cur+ww*d[:,1]**2;res[:,4]+=ww*d[:,1]*d[:,2];res[:,5]+=cur+ww*d[:,2]**2
            h[m]=res;vv=y[m]
            if np.any(abs(vv)<1e-10):self.seammax=max(self.seammax,float(v0[abs(vv)<1e-10].max()))
            if np.any(abs(vv-self.width)<1e-10):self.outermin=min(self.outermin,float(v0[abs(vv-self.width)<1e-10].min()))
        m=y<.45
        if np.any(m):
            yy=y[m];a=K[m];d1=kp[m]/c[m];d2=kpp[m]/c[m]**2;d12=d1*t[m]
            yu=-bp[m]/c[m];yu2=-bpp[m]/c[m]**2-t[m];ym=-bp[m]*t[m]/c[m]
            f,fp,fpp=const_correct(yy,self.delta);h[m,0]+=a*f
            h[m,1]+=d1*f+a*fp*yu;h[m,2]+=a*fp
            h[m,3]+=a*(f+fpp*yu**2+fp*yu2)+2*d1*fp*yu+f*d2
            h[m,4]+=a*(fpp*yu+fp*ym)+d1*fp+f*d12
            h[m,5]+=a*(f+fpp)
        X=h[:,0,None]*n+h[:,1,None]*e+h[:,2,None]*v
        return X,h,n,e,v,cost

def run(data,profile,n):
    r,temp,wd,delta,bias,margin=profile;S=Projected(data,r,temp,wd,delta,1,bias,margin)
    rows=[]
    for off in [0.,.5]:
        u=(np.arange(n)+off)*2*np.pi/n;ub,E=S.rim(u);b=E['b'][:,0]
        spans=[b+y for y in np.unique(np.r_[np.linspace(0,wd,29),delta*np.arange(6)/4,.002,.005,.01])]
        spans.extend(b+(np.pi/2-1e-5-b)*s for s in np.linspace(.10,1,43))
        floor=1e20;large=0.;norm=0.;supp=1e9;seam=0.;where=None
        for l in spans:
            X,h,N,eu,el,err=S.normal_map(u,l,ub,E)
            rv=np.stack([h[:,3],h[:,4],h[:,4],h[:,5]],axis=-1).reshape(-1,2,2);eig=np.linalg.eigvalsh(rv);j=np.argmin(eig[:,0])
            if eig[j,0]<floor:floor=eig[j,0];where=[float(u[j]),float(l[j]-b[j])]
            large=max(large,eig[:,1].max());norm=max(norm,np.linalg.norm(X,axis=1).max());supp=min(supp,h[:,0].min())
            if np.max(abs(l-b))<1e-10:seam=float(np.max(abs(rv-E['R'])))
        rows.append(dict(minR=floor,maxR=large,diameter=2*norm,min_h=supp,contact=where,seam_diff=seam))
    return dict(profile=profile,donor=S.ge0,outer=S.outer,prices=rows,inner_switch_max=S.seammax,outer_switch_min=S.outermin,switch_radius=S.eta)
def main():
    c=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    files={hashlib.sha256(f.read_bytes()).hexdigest():f for f in inp.rglob('*.npz')};rows=[]
    for m in c['members']:
        for pr in c['profiles']:
            row=run(np.load(files[m]),pr,c['n']);row['member']=m;rows.append(row);print(json.dumps(row),flush=True)
    (out/'rolling-elliptic-caps-with-projected-generators-and-curvature-preserving-change.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
