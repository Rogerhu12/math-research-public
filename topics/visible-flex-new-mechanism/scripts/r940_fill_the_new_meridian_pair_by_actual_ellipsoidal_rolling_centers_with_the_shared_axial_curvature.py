"""Use genuine convex ellipsoid generators along both new arcs. Their transverse radii are prescribed by one positive meridian metric. Preserve the terminal normal data by checking where the local support wins."""
import json,hashlib,sys
from pathlib import Path
import numpy as np
from scipy.special import logsumexp
from r940_install_both_actual_turning_meridians_and_their_joint_polar_curvature_on_one_angular_support_cap import Axis,radial_c
from r940_project_the_true_elliptic_meridian_generators_behind_the_entire_exposed_rim_and_join_two_convex_supports_by_a_regularized_maximum import Projected
from r940_complete_the_stronger_elliptic_waist_by_rolling_the_actual_two_meridians_and_matching_all_normal_radii_at_the_positive_rim import Support,sphere,vecdot
class Sheets(Support):
    normal_map=Projected.normal_map
    def __init__(self,D,budget,temp,ng,r,bias):
        super().__init__(D,r,temp,.15,1e-7,1);self.bias=bias;self.eta=.08*self.bias;self.seammax=-1e9;self.outermin=1e9
        N=self.edge(self.th[:-1]);cen=N['Y'];points=[cen];dirs=[np.zeros_like(cen)];wd=[np.zeros(len(cen))];dp=[np.zeros(len(cen))];s_axis=[np.full(len(cen),2)];K=radial_c(D)
        for i,mer in enumerate(self.w.axes):
            ax=Axis(mer,K);t=np.unique(np.r_[np.linspace(0,mer.angle,ng),mer.angle*(1-mer.q)])
            h,d,h2,rt=ax.at(t);sn,cs=np.sin(t),np.cos(t);R=h+h2;a=np.maximum(0.,rt-r)
            gap=np.maximum(0.,R-r);w=budget*np.sin(np.pi*t/mer.angle)**2
            dc=np.minimum(.2*gap,np.minimum(.1*a,w*w/np.maximum(a,1e-30)));wc=np.sqrt(a*dc)
            for sign in [1,-1]:
                n=np.zeros((len(t),3));n[:,i]=sign*sn;n[:,2]=cs;v=np.zeros_like(n);v[:,i]=sign*cs;v[:,2]=-sn
                center=(h-r)[:,None]*n+d[:,None]*v
                points.append(center);dirs.append(n);wd.append(wc);dp.append(dc);s_axis.append(np.full(len(t),i))
        self.P=np.vstack(points);self.normal=np.vstack(dirs);self.wd=np.concatenate(wd);self.dp=np.concatenate(dp);self.side=np.concatenate(s_axis)
        # x-axis keeps y-transverse curvature, y-axis keeps x-transverse curvature.
        self.transverse=np.zeros_like(self.P);self.transverse[self.side==0,1]=1;self.transverse[self.side==1,0]=1
        cut=vecdot(cen,N['N']);scale=np.ones(len(self.P));gmax=-1e9
        for k in range(0,len(cen),64):
            nn=N['N'][k:k+64];base=nn@self.P.T-cut[k:k+len(nn),None];g=nn@self.normal.T;v=nn@self.transverse.T;dd=self.dp[None,:];ww=self.wd[None,:]
            val=base-dd*g+np.hypot(dd*np.sqrt(np.maximum(0,1-v*v)),ww*v);gmax=max(gmax,float(val.max()))
            active=np.where((val>self.bias/4).any(axis=0))[0]
            if not len(active):continue
            a,b=base[:,active],g[:,active];vv=v[:,active];dd=dd[:,active];ww=ww[:,active];lo=np.zeros(len(active));hi=scale[active].copy()
            for _ in range(28):
                t=(lo+hi)/2;d0=dd*t*t;w0=ww*t
                good=np.max(a-d0*b+np.hypot(d0*np.sqrt(np.maximum(0,1-vv*vv)),w0*vv),axis=0)<=self.bias/4
                lo=np.where(good,t,lo);hi=np.where(good,hi,t)
            scale[active]=lo
        self.dp*=scale**2;self.wd*=scale;self.O=self.P-self.dp[:,None]*self.normal;self.assess=[float(gmax),float(scale.min()),int(np.sum(scale<.9999))]
    def thermal(self,n,e,v):
        rows=[];count=len(self.P);T=self.temp;delta=self.wd**2-self.dp**2;ty=self.transverse.T
        for i in range(0,len(n),24):
            N,E,V=n[i:i+24],e[i:i+24],v[i:i+24];z=N@ty;a=E@ty;b=V@ty;d=np.sqrt(np.maximum(0.,self.dp**2+delta*z*z));di=np.divide(1.,d,out=np.zeros_like(d),where=d>1e-30)
            hh=N@self.O.T+d;mx=hh.max(axis=1,keepdims=True);ex=np.exp((hh-mx)/T);ww=ex/ex.sum(axis=1,keepdims=True);mean=lambda f:np.sum(ww*f,axis=1)
            h=self.r+mx[:,0]+T*np.log(ex.mean(axis=1));du=E@self.O.T+delta*z*a*di;dv=V@self.O.T+delta*z*b*di
            gu=mean(du);gv=mean(dv);du-=gu[:,None];dv-=gv[:,None];c=self.dp**2*di;d1=c*delta*di**2
            base=h-mean(hh)+mean(c)
            rows.append(np.stack((h,gu,gv,base+mean(d1*a*a+du*du/T),mean(d1*a*b+du*dv/T),base+mean(d1*b*b+dv*dv/T)),1))
        return np.vstack(rows)
def axial_boundary_germs(S):
    u=np.array([0.,np.pi/2]);theta,e=S.rim(u);X=e['X'];N=e['N'];x=np.pi/2-e['b'][:,0];xp=-e['b'][:,2];sn=np.sin(x);cs=np.cos(x)
    nr=np.stack([np.cos(u),np.sin(u),0*u],1);et=np.stack([-np.sin(u),np.cos(u),0*u],1);v=cs[:,None]*nr;v[:,2]=-sn
    # At either reflection axis d(azimuth)/dtheta has zero theta derivative; its contribution also contracts with an orthogonal tangent.
    Xp=S.co[0](theta,1)/e['pu'][:,None];Xpp=S.co[0](theta,2)/e['pu'][:,None]**2
    h=vecdot(X,N);d=vecdot(X,v);r0=e['R'][:,1,1];rt=e['R'][:,0,0];hxx=r0-h
    dd=vecdot(Xpp,v)+2*cs*vecdot(Xp,et)+vecdot(X,-cs[:,None]*nr-xp[:,None]*N);hpp=sn**2*(rt-h-cs/sn*d)
    rtx=(1-1/sn**2)*d+(cs/sn)*hxx+(dd-hxx*xp)/sn**2-2*cs/sn**3*hpp
    K=1/(r0*rt);slope=-K*rtx/(rt*r0)
    return dict(K=K.tolist(),Rparallel=r0.tolist(),Rtrans=rt.tolist(),Rtrans_x=rtx.tolist(),K_arclength_derivative_if_zero_Rparallel_slope=slope.tolist(),Rparallel_x_if_Ks_zero=(-r0*rtx/rt).tolist())
def main():
    c=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);files={hashlib.sha256(f.read_bytes()).hexdigest():f for f in Path(sys.argv[2]).rglob('*.npz')};rows=[]
    for m in c['members']:
        D=np.load(files[m])
        for width,T,r,bias in c['shapes']:
            S=Sheets(D,width,T,c['arc_nodes'],r,bias)
            report=dict(member=m,width=width,temperature=T,rolling=r,bias=bias,donors=len(S.O),axial_boundary_germs=axial_boundary_germs(S),forward_contact=S.assess,grids=[])
            for n,o in c['grids']:
                u=(np.arange(n)+o)*2*np.pi/n;ub,ed=S.rim(u);b=ed['b'][:,0];data=[];seam=0.;spos=0.
                for y in np.unique(np.r_[0.,1e-8,1e-7,2e-7,.0001,.001,.01,.04,.08,.1,.15,.2,.35,.45,np.linspace(.005,.995,54),.9999]):
                    lat=b+y*(np.pi/2-b);x,h,*_=S.normal_map(u,lat,ub,ed);eig=np.linalg.eigvalsh(h[:,[3,4,4,5]].reshape(-1,2,2));j=eig[:,0].argmin()
                    data.append([eig[j,0],eig[:,1].max(),np.linalg.norm(x,axis=1).max(),h[:,0].min(),y,u[j]])
                    if y==0:seam=float(abs(h[:,[3,4,4,5]].reshape(-1,2,2)-ed['R']).max());spos=float(abs(x-ed['X']).max())
                d=np.array(data);j=d[:,0].argmin();report['grids'].append(dict(n=n,off=o,minR=d[j,0],maxR=d[:,1].max(),D=2*d[:,2].max(),minsupport=d[:,3].min(),worst=d[j,4:].tolist(),seam_R=seam,seam_X=spos))
            az=2*np.pi*np.arange(257)/257;ub,ee=S.rim(az);S.normal_map(az,ee['b'][:,0]+S.width,ub,ee)
            axes=[];n=c['axis_nodes'];t=np.linspace(0,1,n+1)
            for i,ph in enumerate([0.,np.pi/2]):
                u,ed=S.rim(np.array([ph]));theta=np.pi/2-ed['b'][0,0];k=theta*t;hess=[];P=1.;M=0.
                for j in range(0,len(t),128):
                    lat=np.pi/2-k[j:j+128];g={k:np.repeat(v,len(lat),axis=0) for k,v in ed.items()};X,h,*_=S.normal_map(np.full(len(lat),ph),lat,np.full(len(lat),u[0]),g);hess.extend(h.tolist())
                H=np.array(hess);step=theta/n;integ=np.r_[0,np.cumsum((H[1:,0]+H[:-1,0])*step/2)];s=integ-H[:,2]+H[0,2]
                for j in range(n):
                    sm=(s[j]+s[j+1])/2;k2=step*(1/H[j,3]+1/H[j+1,3])/2;J=M+sm*P;M+=sm*k2*J;P-=k2*J
                aa=Axis(S.w.axes[i],radial_c(D));hh,dd,hh2,rt=aa.at(k)
                report.setdefault('axis_radius_comparison',[]).append(dict(radial_quantiles=np.quantile(H[:,5]/(hh+hh2),[0,.1,.5,.9,1]).tolist(),transverse_quantiles=np.quantile(H[:,3]/rt,[0,.1,.5,.9,1]).tolist()))
                axes.append([s,k]);report.setdefault('jacobi',[]).append([s[-1],M+s[-1]*P,P,np.diff(s).min()])
            f=np.arange(129)/128;kt=np.min([np.diff(np.interp(f*s[-1],s,k)) for s,k in axes],axis=0);report['shared_normal_turn']=float(kt.sum());report['seam_branches']=[S.seammax,S.outermin,S.eta]
            rows.append(report);print(json.dumps(report),flush=True);(out/'actual-shallow-transverse-ellipsoid-caps.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
