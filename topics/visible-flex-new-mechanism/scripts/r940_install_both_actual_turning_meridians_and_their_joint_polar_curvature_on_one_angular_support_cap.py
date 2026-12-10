"""One physical support h on the complete cap with both prescribed mirror arcs, a regular polar jet, and the true boundary two-jet in normal coordinates. Compare physically different transverse-curvature loads."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BPoly,make_interp_spline
from r940_complete_the_stronger_elliptic_waist_by_rolling_the_actual_two_meridians_and_matching_all_normal_radii_at_the_positive_rim import Support,Jet,vecdot,sphere
from r940_fill_all_angles_of_the_stronger_elliptic_cap_from_both_physical_meridians_and_the_complete_terminal_two_jet import Whole,S

def radial_c(D):
    s,c,j=D['s_axis'],D['p_over_s_smooth'],D['Jnodes'];b=BPoly(np.stack((c[:-1],c[:-1],c[:-1],c[1:],c[1:],c[1:])),s)
    def K(x):
        # J(s) = s - integral_0^s (s-t)t c(t)dt, calculated cell-locally from the saved J,Jprime.
        x=np.clip(x,0,s[-1]);i=np.maximum(0,np.minimum(len(s)-2,np.searchsorted(s,x,side='right')-1));d=x-s[i]
        q=(x[:,None]-s[i,None])*G+s[i,None];I=np.sum(W*(x[:,None]-q)*q*b(q),axis=1)*d
        J=j[i]+D['Jprime_nodes'][i]*d-I
        return np.divide(x*b(x),J,out=b(x),where=x!=0)
    return K
G,W=leggauss(12);G=(G+1)/2;W=W/2
class Axis:
    def __init__(self,a,K):
        self.a=a;self.K=K
    def at(self,x):
        a=self.a;end=a.angle;q=np.clip(1-x/end,0,1);i=np.clip(np.searchsorted(a.q,q,side='right')-1,0,len(a.q)-2);dq=q-a.q[i]
        t=a.q[i,None]+dq[:,None]*G;rr=a.rad(i[:,None],t);v=a.start+end*t
        pt=a.table[i]+end*dq[:,None]*np.stack((np.sum(W*rr*np.cos(v),1),np.sum(W*rr*np.sin(v),1),np.sum(W*rr,1)),1)
        R=a.rad(i,q);X,Z=pt[:,0],pt[:,1];L=np.clip(a.length-pt[:,2],0,a.length);extra=np.maximum(x-end,0.)
        X+=R*(np.sin(end+extra)-np.sin(end));Z+=R*(np.cos(end+extra)-np.cos(end))
        sn,cs=np.sin(x),np.cos(x);h=X*sn+Z*cs;d=X*cs-Z*sn
        return h,d,R-h,1/(R*self.K(L))
class Cap:
    def __init__(self,D,angular):
        self.D=D;self.S=Support.__new__(Support);s=self.S;s.w=Whole(D);s.r=float(D['rolling_radius']);n=len(s.w.fields[0]);th=np.arange(n+1)*2*np.pi/n
        s.co=[make_interp_spline(th,np.vstack((a,a[:1])),k=7,bc_type='periodic') for a in s.w.fields];e=s.edge(th[:-1]);az=np.unwrap(np.arctan2(e['N'][:,1],e['N'][:,0]));s.az=np.r_[az,az[0]+2*np.pi];s.th=th
        self.axis=[Axis(a,radial_c(D)) for a in s.w.axes];end=max(a.a.angle for a in self.axis)+.02
        x=np.unique(np.r_[np.linspace(0,end,32769),*[a.a.angle*(1-a.a.q) for a in self.axis]]);x=x[np.r_[True,np.diff(x)>1e-13]]
        ab=[a.at(x) for a in self.axis];self.trans=[]
        for i,(h,d,dd,rtrans) in enumerate(ab):
            # R_phi_phi=h+cot(x) h_x+h_phi_phi/sin(x)^2; h_base,phi_phi is +/-2(h1-h0).
            tar=np.sin(x)**2*(rtrans-h)-np.sin(x)*np.cos(x)*d-2*(ab[1-i][0]-h)
            tar[0]=0.
            self.trans.append(make_interp_spline(x,tar,k=3))
        self.ng=angular;self.fields={}
    def bulk(self,u,x,scale):
        xs=Jet(x,s=1);phi=Jet(u,t=1);t=(2*phi).cs();z=(1-t)*.5;P=((2*phi).sn()**2)*(1+t)*(1/16);Q=((2*phi).sn()**2)*(1-t)*(1/16)
        pair=[xs.comp(*a.at(x)[:3]) for a in self.axis];h=(1-z)*pair[0]+z*pair[1]
        for p,b in zip((P,Q),self.trans):h=h+scale*p*xs.comp(b(x),b(x,1),b(x,2))
        return h
    def collar(self,u,scale):
        # The exact scalar correction uses the continuous inverse Gauss longitude. Periodic spline derivatives are its numerical realization.
        n=self.ng
        if scale not in self.fields:
            grid=np.arange(n+1)*2*np.pi/n;_,e=self.S.rim(grid[:-1]);b=e['b'][:,0];x=np.pi/2-b;N,E,V=sphere(grid[:-1],b)
            H=self.bulk(grid[:-1],x,scale);h=vecdot(e['X'],N);d=-vecdot(e['X'],V);cur=e['R'][:,1,1]-h
            residual=np.stack((h-H.a[0],d-H.a[1],cur-H.a[3]),1)
            self.fields[scale]=make_interp_spline(grid,np.vstack((residual,residual[:1])),axis=0,k=7,bc_type='periodic')
        spl=self.fields[scale];_,ed=self.S.rim(u);b=ed['b'];x=np.pi/2-b[:,0]
        # Literal matching value/first/second normal jets at every requested rim direction, independently of longitude derivative approximation.
        H=self.bulk(u,x,scale);N,E,V=sphere(u,b[:,0]);h=vecdot(ed['X'],N);di=-vecdot(ed['X'],V)
        real=np.stack((h-H.a[0],di-H.a[1],ed['R'][:,1,1]-h-H.a[3]),1)
        ds=spl(u,1);dd=spl(u,2)
        return [Jet(real[:,i],t=ds[:,i],tt=dd[:,i]) for i in range(3)],Jet(x,t=-b[:,1],tt=-b[:,2]),ed
    def test(self,n,off,scale,width):
        u=(np.arange(n)+off)*2*np.pi/n;d,xe,ed=self.collar(u,scale);rows=[];seam=[];axes=[]
        fine=np.unique(np.r_[np.linspace(.001,.999,122),1-np.geomspace(1e-8,.2,101),1.,.00001,.0001])
        for frac in fine:
            x=xe.a[0]*frac;xs=Jet(x,s=1);y=xe-xs
            t=np.clip(y.a[0]/width,0,1);inside=(y.a[0]>=0)&(y.a[0]<width)
            t=y.comp(t,inside/width,0.);chi=1-S(t)
            h=self.bulk(u,x,scale)+chi*(d[0]-d[1]*y+.5*d[2]*y**2)
            a,hx,hp,hxx,hxp,hpp=h.a;sn,cs=np.sin(x),np.cos(x);rr=hxx+a;rt=(hxp-cs/sn*hp)/sn;rpp=a+hpp/sn**2+cs/sn*hx
            val=np.stack((rpp,-rt,-rt,rr),1).reshape(-1,2,2);eig=np.linalg.eigvalsh(val)
            N,E,V=sphere(u,np.pi/2-x);X=a[:,None]*N+(hp/sn)[:,None]*E-hx[:,None]*V
            i=np.argmin(eig[:,0]);rows.append([float(eig[i,0]),float(eig[:,1].max()),float(np.linalg.norm(X,axis=1).max()),float(a.min()),float(frac),float(u[i])])
            if frac==1:seam=[float(abs(X-ed['X']).max()),float(abs(val-ed['R']).max())]
            if off==0:
                ids=[0,n//4];K=[self.axis[j].at(x[k:k+1]) for j,k in enumerate(ids)]
                axes.append([float(frac),*[float(rr[k]-(v[0]+v[2])[0]) for k,v in zip(ids,K)],*[float(rpp[k]-v[3][0]) for k,v in zip(ids,K)]])
        a=np.array(rows);ix=np.argmin(a[:,0]);return dict(n=n,off=off,transverse_fraction=scale,collar=width,min_radius=a[ix,0],worst=a[ix,4:].tolist(),max_radius=a[:,1].max(),D_bound_sample=2*a[:,2].max(),min_support=a[:,3].min(),seam=seam,max_axis_meridian_R_error=float(np.max(np.abs(np.array(axes)[:,1:3]))) if axes else None,axis_transverse_error_outside_collar=float(np.max([abs(v) for row in axes if row[0]<.45 for v in row[3:]])) if axes else None)
def main():
    c=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);files={hashlib.sha256(f.read_bytes()).hexdigest():f for f in inp.rglob('*.npz')};rows=[]
    for m in c['members']:
        cap=Cap(np.load(files[m]),c['collar_derivative_nodes'])
        for a in c['loads']:
            for w in c['widths']:
                for n,off in c['grid']:
                    z=cap.test(n,off,a,w);z['member']=m;rows.append(z);print(json.dumps(z),flush=True)
                    (out/'whole-physical-supports-and-curvature-compatible-beta-meridians.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
