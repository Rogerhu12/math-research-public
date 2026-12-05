"""Start from the aligned compact sphere, balance true area and tune the physical meridian length using circular radii."""
import json
import os
from urllib.request import Request, build_opener, HTTPRedirectHandler, urlopen
from urllib.error import HTTPError
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.spatial import cKDTree
from scipy.spatial.distance import pdist
import r938_exchange_transverse_section_width_for_actual_spine_length_in_a_complete_pole_distance_calibrated_sphere_movie as ref

el=ref.el
A,L,TH,D,CUT,RAD,P=ref.A,ref.L,ref.TH,ref.D,ref.CUT,ref.RAD,ref.P
def j(a):return a[:,None]


def taper(x,first,last):
    y=np.clip((x-first)/(last-first),0,1)
    f,fp,fpp=el.smoother(y);inside=(x>first)&(x<last)
    return 1-f,-fp*inside/(last-first),-fpp*inside/(last-first)**2


def angle_data(x):
    return TH*el.profiles.cdf(x,ref.EPS),TH*el.profiles.density(x,ref.EPS)/L


class Circular:
    def __init__(self,first,last):
        self.first=first;self.last=last
        x,ws=ref.quad(np.unique([0,first,last,ref.EPS,ref.XC-ref.WIDTH/2,ref.XC+ref.WIDTH/2,1-ref.EPS,1]),23)
        self.x=x;self.weights=ws
        self.dep=ref.deposit(x)[0];self.f,self.fp,_=taper(x,first,last)
        self.bx=angle_data(x)[1]*L
        u,du=ref.quad(np.linspace(0,2*np.pi,13),15);self.cu=np.cos(u);self.du=du
        self.target=2*self.arm_area(0,0)+2*np.pi*D*A
    def arm_area(self,length,drop):
        r=A-drop*self.f;rx=-drop*self.fp
        axial=(L+length*self.dep)[:,None]-j(r*self.bx)*self.cu
        return self.weights@(r*(np.hypot(axial,j(rx))@self.du))
    def area(self,length,drop):
        return 2*self.arm_area(length,drop)+2*np.pi*D*(A-drop)
    def radius_drop(self,length):
        if length==0:return 0.
        return brentq(lambda drop:self.area(length,drop)-self.target,0,.47,xtol=3e-14)
    def sections(self,s):
        x=np.clip((abs(s)-D/2)/L,0,1);inside=abs(s)>D/2
        f,fx,fxx=taper(x,self.first,self.last)
        b,bx=angle_data(x)
        vel,vp=ref.deposit(x)
        return x,f,fx/L,fxx/L**2,b,bx*inside,vel/L,vp/L**2
    def metric(self,values,s,u,phase,length,drop):
        x,f,fx,fxx,b,bx,vel,vp=values
        v=u-np.where(s<0,phase,0.);r=A-drop*f
        return (1+length*vel-r*bx*np.cos(v))**2+(drop*fx)**2,r*r
    def aligned_distance(self,length,drop):
        r=A-drop*self.f;rx=-drop*self.fp
        arm=self.weights@np.hypot(L+length*self.dep-r*self.bx,rx)
        return 2*(RAD-CUT)+2*(arm+P['extension'])+D
    def true_jets(self,s,u,t,length,drop,tag):
        s,u=np.broadcast_arrays(s,u);s=s.ravel();u=u.ravel();x,f,fx,fxx,b,bx,vel,vp=self.sections(s)
        # t=0 compact.  The donor's angle variable is 1-t and its two arms initially point in the same world direction.
        t0=1-t
        g=np.where(s<0,np.pi*t,0.)
        if tag=='symmetric':
            # Common transported azimuth throughout, including two caps which rotate in their own tangent frames.
            # Southern local donor angle is U-pi, hence physical circle angle is U-pi+phase.
            z,z1,z2=el.smoother((s+D/2)/D)
            mask=abs(s)<D/2
            change=np.pi*t0*(1-z)+np.pi*t/2
            us=-np.pi*t0*z1/D*mask;uss=-np.pi*t0*z2/D**2*mask
        elif tag=='spread':
            z,z1,z2=el.smoother((s+D/2)/D);m=abs(s)<D/2
            h=CUT-.015;v,v1,v2=el.smoother((s+h)/(2*h));a=abs(s)<h
            change=np.pi*t0*(v-z);us=np.pi*t0*(v1*a/(2*h)-z1*m/D)
            uss=np.pi*t0*(v2*a/(2*h)**2-z2*m/D**2)
        else:
            change=np.zeros_like(s);us=np.zeros_like(s);uss=np.zeros_like(s)
        U=u+change
        X,ys,yu,ss,su,uu=[v.copy() for v in el.jets(P,s,U,t0)]
        lower=s<0;sg=np.where(lower,-1.,1.)
        er=np.column_stack([np.cos(g),np.sin(g),s*0]);ey=np.column_stack([-np.sin(g),np.cos(g),s*0]);ez=j(sg)*el.Z_AXIS
        T=j(np.sin(b))*er+j(np.cos(b))*ez;B=j(np.cos(b))*er-j(np.sin(b))*ez
        v=U-np.where(lower,np.pi,0.)
        a,bv=np.cos(v),np.sin(v)
        n=j(a)*B+j(bv)*ey;tan=-j(bv)*B+j(a)*ey
        moving=abs(s)>D/2
        shift=ref.center_shift(x)
        C=length*(j(shift[:,0])*er+j(shift[:,1])*ez)
        y=np.clip(np.minimum(x,1-x)/ref.EPS,0,1)
        bxx=TH*np.where(x<.5,1,-1)*30*y*y*(1-y)**2/(ref.EPS*(1-ref.EPS)*L**2)
        dr=-drop*f;rs=-drop*fx;rss=-drop*fxx
        qs=length*vel-dr*a*bx
        X[moving]+=(C+j(dr)*n)[moving]
        ys[moving]+=(j(sg)*(j(qs)*T+j(rs)*n))[moving]
        yu[moving]+=j(dr[moving])*tan[moving]
        ss[moving]+=(j(length*vp-2*rs*a*bx-dr*a*bxx)*T+j(qs*bx)*B+j(rss)*n)[moving]
        su[moving]+=(j(sg)*(j(dr*bv*bx)*T+j(rs)*tan))[moving]
        uu[moving]-=j(dr[moving])*n[moving]
        mid=~moving
        if np.any(mid):
            # Uniform reduction of the true free cylinder, including its original material twist.
            z,z1,z2=el.smoother((s[mid]+D/2)/D)
            phi=U[mid]-np.pi*t0*(1-z)
            k=np.pi*t0*z1/D;kk=np.pi*t0*z2/D**2
            n=np.stack([np.cos(phi),np.sin(phi),phi*0],axis=1);tan=np.stack([-np.sin(phi),np.cos(phi),phi*0],axis=1)
            X[mid]-=drop*n;ys[mid]-=drop*j(k)*tan;yu[mid]-=drop*tan
            ss[mid]+=drop*(j(k*k)*n-j(kk)*tan);su[mid]+=drop*j(k)*n;uu[mid]+=drop*n
        return X,ys+j(us)*yu,yu,ss+2*j(us)*su+j(us*us)*uu+j(uss)*yu,su+j(us)*uu,uu

class Paths:
    def __init__(self,c,n,order):
        p=ref.Paths(n,order);self.c=c;self.B=p.B;self.Bp=p.Bp;self.s=p.s;self.weights=p.d
        self.nodes=p.nodes;self.v=c.sections(self.s)
    def minimize(self,phase,length,drop):
        from scipy.optimize import minimize
        x,f,fx,_,b,bx,vel,_=self.v
        r=A-drop*f;R0=1+length*vel;rs=-drop*fx
        shifts=np.where(self.s<0,phase,0.)
        def func(co):
            v=self.B@co-shifts;dv=self.Bp@co
            axial=R0-r*bx*np.cos(v)
            vel0=np.sqrt(axial*axial+rs*rs+(r*dv)**2)
            fu=axial*r*bx*np.sin(v)/vel0
            fp=r*r*dv/vel0
            return self.weights@vel0,self.B.T@(self.weights*fu)+self.Bp.T@(self.weights*fp)
        seed=.5*phase*(1-np.tanh(self.nodes/(.26*CUT)))
        ans=minimize(func,seed,jac=True,method='L-BFGS-B',options={'ftol':2e-14,'gtol':4e-10,'maxiter':300})
        return float(ans.fun+2*(RAD-CUT))


def compact_bound(c,length,drop,mesh):
    # A sphere centered in the common plane sees its maximum at normal angles 0 or pi.
    # This is true on every circular meridian, including both rigid polar caps.
    x=np.linspace(0,RAD,mesh)
    pts=c.true_jets(x[:,None],np.array([0,np.pi])[None,:],0.,length,drop,'symmetric')[0]
    # The compact symmetric chart only rotates all meridian angles by its constant global t*pi/2=0.
    f=lambda ox:np.max(np.linalg.norm(pts-np.array([ox,0,0]),axis=1))
    out=minimize_scalar(f,method='bounded',bounds=(0,5))
    speed=1+length*(2.1875/ref.WIDTH)/L+A/(P['R'])+drop*(1.875/(c.last-c.first))/L
    return float(2*(f(out.x)+speed*RAD/(2*(mesh-1))+.000015)),float(out.x)


def prior_families(job):
    class NoRedirect(HTTPRedirectHandler):
        def redirect_request(self,req,fp,code,msg,headers,newurl):
            return None
    url=f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}/actions/jobs/{job}/logs"
    hdr={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'User-Agent':'r938-restore-complete-frames','Accept':'application/vnd.github+json'}
    try:
        data=build_opener(NoRedirect).open(Request(url,headers=hdr)).read()
    except HTTPError as e:
        if e.code not in (301,302,303,307,308):raise
        data=urlopen(Request(e.headers['Location'],headers={'User-Agent':'r938-restore-readonly'})).read()
    marker='REVERSED_CIRCULAR_MOVIE {'
    rows=[json.loads(line[line.index(marker)+len(marker)-1:]) for line in data.decode('utf-8-sig').splitlines() if marker in line]
    if len(rows)!=2 or any(len(row['frames'])!=9 for row in rows):raise ValueError('incomplete two-family recovery')
    return rows


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2]);families=prior_families(cfg['recovery_job']) if cfg.get('recovery_job') else []
    if families:
        (out/'restored_two_complete_families.json').write_text(json.dumps(families,indent=2)+'\n')
        print('RESTORED_PRIOR',len(families),[v['taper'] for v in families],flush=True)
    for first,last in cfg['tapers']:
        c=Circular(first,last);path=Paths(c,*cfg['path']);fine=Paths(c,*cfg['fine_path'])
        target=families[0]['target'] if families else path.minimize(np.pi,0,0)
        def dist(ext):return c.aligned_distance(ext,c.radius_drop(ext))-target
        hi=.30
        for bound in [.30,.45,.60,.75,.90,1.05,1.20]:
            if c.area(bound,.47)>c.target:break
            hi=bound
            if dist(hi)>0:break
        max_ext=brentq(dist,0,hi,xtol=3e-13)
        capbound,cen=compact_bound(c,max_ext,c.radius_drop(max_ext),cfg['diam_mesh'])
        radius=.1*capbound
        rows=[];refG={k:[] for k in cfg['tags']}
        for t in np.linspace(0,1,cfg['times']):
            phase=np.pi*t
            def residual(ext):return path.minimize(phase,ext,c.radius_drop(ext))-target
            if t==0:ext=max_ext
            elif t==1:ext=0.
            else:
                low=residual(0);high=residual(max_ext)
                if low>=0:ext=0.
                elif high<=0:ext=max_ext
                else:ext=brentq(residual,0,max_ext,xtol=6e-8)
            drop=c.radius_drop(ext);fu=fine.minimize(phase,ext,drop)
            ns,nu=cfg['held']
            ss=(np.arange(ns)+.5)*2*RAD/ns-RAD;uu=(np.arange(nu)+t*.013)*2*np.pi/nu
            # All reference reads share the identical grid of material points.
            uu=np.unique(np.r_[(np.arange(nu)+.073)*2*np.pi/nu, np.arange(8)*np.pi/4])
            ss=np.unique(np.r_[ss,0,D/2,-D/2,D/2+L*np.array([ref.EPS/2,first,last,1-ref.EPS/2])])
            S,U=np.meshgrid(ss,uu,indexing='ij');r={}
            for tag in cfg['tags']:
                X,ys,yu,aa,ab,bb=c.true_jets(S,U,t,ext,drop,tag)
                N=np.cross(ys,yu);N/=np.linalg.norm(N,axis=1)[:,None]
                dot=lambda a,b:np.einsum('ni,ni->n',a,b)
                I=np.stack([dot(ys,ys),dot(ys,yu),dot(yu,yu)],axis=1);refG[tag].append(I)
                if tag==cfg['tags'][0]:
                    II=np.stack([dot(aa,N),dot(ab,N),dot(bb,N)],axis=1);k=el.profiles.eigen(II,I)
                    k_abs=np.maximum(abs(k[0]),abs(k[1]));idx=np.argmax(k_abs)
                    tree=cKDTree(X);bal=[]
                    for sign in [-1,1]:
                        dd,ix=tree.query(X+sign*radius*N,k=2)
                        bal.append(float(radius-np.min(np.where(ix[:,0]==np.arange(len(X)),dd[:,1],dd[:,0]))))
                    poles=c.true_jets(np.array([-RAD,RAD]),np.zeros(2),t,ext,drop,tag)[0]
                    r=dict(kmax=float(k_abs[idx]),location=[float(S.ravel()[idx]),float(U.ravel()[idx])],
                           balls=bal,Dlower=float(np.max(pdist(np.vstack([X[::max(1,len(X)//3000)],poles])))),
                           pole=float(np.linalg.norm(poles[1]-poles[0])))
            rows.append(dict(t=t,length=ext,drop=drop,measured_area_residual=c.area(ext,drop)-c.target,
                        independent_pole_path=fu,path_difference=fu-target,**r))
        for tag,forms in refG.items():
            G=np.mean(np.stack(forms)[::2],axis=0)
            for row,h in zip(rows,forms):
                ev=el.profiles.eigen(h,G);row['metric_'+tag]=float(max(abs(ev[0]-1).max(),abs(ev[1]-1).max()))
        fam=dict(taper=[first,last],compact_diameter_upper_read=capbound,enclosing_center=cen,
                test_radius=radius,target=target,area=c.target,frames=rows)
        families.append(fam);print('REVERSED_CIRCULAR_MOVIE',json.dumps(fam),flush=True)
    (out/'summary.json').write_text(json.dumps(families,indent=2)+'\n')
    np.savez_compressed(out/'compact_initial_closed_spheres.npz',base=ref.A0,controls=np.array(
        [[[q['t'],q['length'],q['drop']] for q in f['frames']] for f in families]),tapers=[f['taper'] for f in families])
if __name__=='__main__':main()
