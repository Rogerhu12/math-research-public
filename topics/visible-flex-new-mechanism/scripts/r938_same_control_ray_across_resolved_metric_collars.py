"""Compare the same public R938 ray on each mesh and resolve both short metric collars."""
import argparse
from functools import lru_cache
import hashlib
import io
import json
from math import comb
import os
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import urlsplit
from urllib.request import Request, HTTPRedirectHandler, build_opener
from zipfile import ZipFile

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline
from scipy.linalg import qr
from scipy.optimize import least_squares,brentq
from scipy.special import expit
from r938_registered_darboux_shooting_and_true_enneper_frames import (
    Model,L,EPS,LIMIT,SCALE,hard,hard_pose,gram_radius,smooth,physical,F1,P1)
from r938_refine_real_positive_darboux_ray_and_relative_pose import Fourth,inputs,pose

OUT=Path('resolved-positive-ray')
RUN=46333225643
ART=15338149844
SHA='8746867d3b329217352d73ebb0d5983fd0039f1a29cbdc6967302938ed1c3a03'
N=16
KNOT=np.r_[np.zeros(4),np.linspace(0.,1.,N-2)[1:-1],np.ones(4)]
LD=np.longdouble
SPAN=LD(47)/40
E=LD(1)/2048
RM=LD(1)/32-E
SC=(LD(6)/5)/(LD(1)/32+(LD(1)/32)**3)


def source():
    class Safe(HTTPRedirectHandler):
        def redirect_request(self,req,fp,code,msg,headers,url):
            r=super().redirect_request(req,fp,code,msg,headers,url)
            if urlsplit(url).netloc!=urlsplit(req.full_url).netloc:r.remove_header('Authorization')
            return r
    opener=build_opener(Safe())
    def fetch(tail):
        u='https://api.github.com/repos/Rogerhu12/math-research-public/actions/artifacts/'+str(ART)+tail
        req=Request(u,headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'User-Agent':'r938-same-q'})
        with opener.open(req,timeout=60) as f:return f.read()
    rec=json.loads(fetch(''));assert rec['workflow_run']['id']==RUN and rec['size_in_bytes']==603292 and rec['digest']=='sha256:'+SHA
    data=fetch('/zip');assert len(data)==603292 and hashlib.sha256(data).hexdigest()==SHA
    with ZipFile(io.BytesIO(data)) as z:history=json.loads(z.read('iterations.json'))
    for a in history:
        q=np.asarray(a['controls'],dtype='<f8')
        assert len(q)==32 and hashlib.sha256(q.tobytes()).hexdigest()==a['q_sha']
    return history


def radius(y):return 2*np.sinh(np.arcsinh(LD('1.5')*y)/3)
def cub(r):return r+r**3/3
def jet(r,sc):return sc*r*(1+r*r),(1+3*r*r)/(1+r*r),4*r/(sc*(1+r*r)**3)
start=radius(cub(LD(3)/4)+LD(1)/200)
l,ul,al=jet(start,LD(1));r,ur,ar=jet(RM,SC)
CTRL=np.array([l,l+SPAN*ul/5,l+2*SPAN*ul/5+SPAN**2*al/20,
            r-2*SPAN*ur/5+SPAN**2*ar/20,r-SPAN*ur/5,r],dtype=LD)
CTRL1=5*np.diff(CTRL)/SPAN;CTRL2=20*np.diff(CTRL,2)/SPAN**2


def law(s):
    q=np.atleast_1d(np.asarray(s,dtype=LD));x=q/SPAN
    def poly(c):
        n=len(c)-1
        return sum(comb(n,j)*v*(1-x)**(n-j)*x**j for j,v in enumerate(c))
    d,u,acc=poly(CTRL),poly(CTRL1),poly(CTRL2)
    for side in (0,1):
        dist=SPAN-q if side else q;ix=dist<2*E
        if not np.any(ix):continue
        rr=radius(cub(RM)+(q[ix]-SPAN)/SC) if side else radius(cub(LD(3)/4)+LD(1)/200+q[ix])
        h,v,a=jet(rr,SC if side else LD(1));z=np.clip((dist[ix]-E)/E,0,1)
        w=z**3*(10-15*z+6*z*z);dw=(1-2*side)*30*z*z*(1-z)**2/E;dd=60*z*(1-z)*(1-2*z)/E**2
        diff=d[ix]-h;acc[ix]=a+w*(acc[ix]-a)+2*dw*(u[ix]-v)+dd*diff
        u[ix]=v+w*(u[ix]-v)+dw*diff;d[ix]=h+w*diff
    return np.asarray(-acc/d,float)


def structural_cuts():
    return np.unique(np.r_[0.,EPS,2*EPS,EPS+.055,KNOT*L,L-EPS-.055,L-2*EPS,L-EPS,L])


def zeros():
    found=[]
    for a,b in zip(structural_cuts()[:-1],structural_cuts()[1:]):
        points=np.linspace(a,b,65);K=law(points)
        for i,(l,r) in enumerate(zip(points[:-1],points[1:])):
            if K[i]==0:found.append(l)
            if K[i]*K[i+1]<0:found.append(brentq(lambda x:law(x)[0],l,r,xtol=5.e-16))
    return np.unique(found)


def guard_points(roots):
    x=list(structural_cuts())
    for a in roots:
        x.append(a)
        v=float((law(a+1.e-8)-law(a-1.e-8))[0]/2.e-8)
        if v:
            for k in (1,16,256,4096,65536):
                d=k*1.e-8/abs(v)
                for t in (a-d,a+d):
                    if 0<t<L:x.append(t)
    # Avoid artificial sub-ulp steps from independently constructed equivalent breakpoints.
    result=[]
    for s in sorted(x):
        if not result or abs(s-result[-1])>8*np.finfo(float).eps:result.append(s)
    return np.array(result)


class Resolved(Fourth):
    def __init__(self,base,width_cells,roots):
        self.n,self.sign=N,1
        e=np.unique(np.r_[guard_points(roots),np.linspace(0,L,base+1),
                np.linspace(EPS,2*EPS,width_cells+1),np.linspace(L-2*EPS,L-EPS,width_cells+1)])
        self.edges=e[np.r_[True,np.diff(e)>8*np.finfo(float).eps]]
        self.ds=np.diff(self.edges);self.s=self.edges[:-1]+self.ds/2
        def sample(x):
            m=inputs(x,N,KNOT);m.K=law(x);m.floor=np.hypot(m.K,1.e-8)/LIMIT
            return m
        self.mid=sample(self.s);self.K=self.mid.K
        self.gauss=[sample(self.s+sg*self.ds*np.sqrt(3)/6) for sg in (-1,1)]
        self.engine=SimpleNamespace(ds=np.repeat(self.ds/2,2),K=np.zeros(2*len(self.s)),
                        exact_edges={},cached=None,coefficients=self.stages)
        for i,(a,b) in enumerate(zip(self.edges[:-1],self.edges[1:])):
            if a<L-EPS and b>EPS:continue
            side=a>=L-EPS;m=(a+b)/2
            for j,(lo,hi) in enumerate(((a,m),(m,b))):
                p,f=hard_pose(lo,side);q,g=hard_pose(hi,side)
                self.engine.exact_edges[2*i+j]=(f.T@g,f.T@(q-p))
        self.cached=None


def operands(q,x):
    xx=np.atleast_1d(x);m=inputs(xx,N,KNOT);K=law(xx);floor=np.hypot(K,1.e-8)/LIMIT
    ell=expit(m.offset+m.W@q[:N]);p=floor+(LIMIT-floor)*ell
    angle=m.angle_base+m.W@q[N:];cs=np.cos(angle);sn=np.sin(angle);b=K/p
    return p*cs**2+b*sn**2,(p-b)*cs*sn,ell,p,b


def independent(q,gate):
    # DOP853 integrates tangent, second director, normal, and position. Split at hard edges,
    # spline knots, all located K sign changes and saturation layers. No CF4 product is used.
    from math import cos,sin
    sp=BSpline(KNOT,q[:N],3);st=BSpline(KNOT,q[N:],3)
    @lru_cache(maxsize=4096)
    def curvature(x):
        K=law(x)[0];floor=np.hypot(K,1.e-8)/LIMIT
        l=smooth((x-EPS)/.055);r=smooth((L-x-EPS)/.055);off=0.
        for side,w in ((False,1-l),(True,1-r)):
            if not w:continue
            z=hard(x,side);magnitude=2/((SCALE if side else 1.)*(1+z*z)**2)
            lower=np.hypot(magnitude*magnitude,1.e-8)/LIMIT;t=(magnitude-lower)/(LIMIT-lower)
            off+=w*np.log(t/(1-t))
        p=floor+(LIMIT-floor)*expit(off+l*r*sp(x/L));b=K/p
        t=np.pi/2+l*r*st(x/L);c=cos(t);s=sin(t)
        return p*c*c+b*s*s,(p-b)*s*c
    def rhs(x,y):
        k,o=curvature(x);T,B,N0,P=y.reshape(4,3)
        return np.array([k*N0,o*N0,-k*T-o*B,T]).ravel()
    p,f=hard_pose(EPS,False);y=np.vstack([f.T,p]).ravel();calls=0
    svals=[0.,EPS];p0,f0=hard_pose(0,False)
    frame=[np.vstack([f0.T,p0]),y.reshape(4,3).copy()]
    knots=guard_points(gate);knots=knots[(knots>=EPS)&(knots<=L-EPS)]
    if knots[0]!=EPS or knots[-1]!=L-EPS:raise ValueError('independent propagation lost a hard edge')
    for a,b in zip(knots[:-1],knots[1:],strict=True):
        sol=solve_ivp(rhs,(a,b),y,method='DOP853',rtol=8.e-12,atol=3.e-13,max_step=min(.018,b-a))
        if not sol.success:raise ValueError(sol.message)
        calls+=sol.nfev;y=sol.y[:,-1].copy();svals.append(b);frame.append(y.reshape(4,3).copy())
    p,f=hard_pose(L-EPS,True);p1,f1=hard_pose(L,True);state=y.reshape(4,3)
    final=state[:3].T@(f.T@f1);pos=state[3]+state[:3].T@(f.T@(p1-p))
    svals.append(L);frame.append(np.vstack([final.T,pos]))
    g=F1.T@final
    rv=np.r_[pos-P1,(g[2,1]-g[1,2])/2,(g[0,2]-g[2,0])/2,(g[1,0]-g[0,1])/2]
    return rv,float(np.linalg.norm(final-F1)),np.asarray(svals),np.asarray(frame),calls


def areas(edges):
    bands=(0.,EPS,2*EPS,EPS+.055,L-EPS-.055,L-2*EPS,L-EPS,L)
    return [sum((edges[:-1]>=a)&(edges[1:]<=b)).item() for a,b in zip(bands[:-1],bands[1:])]


def report(m,q):
    d=m.integrate(q);p=d['positions'][-1];F=d['frames'][-1]
    return dict(position=float(np.linalg.norm(p-P1)),frame=float(np.linalg.norm(F-F1)),
                material_cells=areas(m.edges),total_cells=len(m.s))


def local_errors(m,ss,truth,q):
    # Remove accumulated pose error before comparing consecutive true pieces.
    t=m.integrate(q);edges=m.edges
    matches=[(j,int(np.argmin(abs(edges-v)))) for j,v in enumerate(ss)]
    matches=[(j,i) for j,i in matches if abs(edges[i]-ss[j])<3.e-13]
    out=[]
    for (j,i),(h,k) in zip(matches[:-1],matches[1:],strict=True):
        f,g=t['frames'][i],t['frames'][k];p,r=t['positions'][i],t['positions'][k]
        F,G=truth[j,:3].T,truth[h,:3].T;P,R=truth[j,3],truth[h,3]
        out.append(dict(interval=[float(ss[j]),float(ss[h])],cells=int(k-i),
               rotation=float(np.linalg.norm(f.T@g-F.T@G)),position=float(np.linalg.norm(f.T@(r-p)-F.T@(R-P)))))
    return sorted(out,key=lambda v:max(v['rotation'],v['position']),reverse=True)[:12]


def main():
    OUT.mkdir(exist_ok=True);history=source();roots=zeros()
    state=dict(real_source=SHA,stage_candidates=[],located_K_zeros=roots.tolist(),continuous_certificate=False)
    def save():(OUT/'diagnosis-and-selected-ray.json').write_text(json.dumps(state,allow_nan=False)+'\n')
    for a in history:
        q=np.asarray(a['controls']);actual,frame,ss,tr,calls=independent(q,roots)
        row=dict(stage=a['stage'],q_sha=a['q_sha'],public_coarse=a['coarse'],public_check=a['independent_six'],
                 independent_six=actual.tolist(),position=float(np.linalg.norm(actual[:3])),frame=frame,ode_evaluations=calls,
                 legacy_by_uniform_cells={},resolved={},K_zero_samples=[])
        for n in (192,384,768,1536,3072):
            m=Fourth(n)
            if n in (a['coarse_nodes'],a['independent_nodes']):
                rv=np.asarray(a['coarse'] if n==a['coarse_nodes'] else a['independent_six'])
                row['legacy_by_uniform_cells'][n]=dict(six=rv.tolist(),material_cells=areas(m.edges),original_measurement=True)
            else:
                z=report(m,q);z['local_errors']=local_errors(m,ss,tr,q);row['legacy_by_uniform_cells'][n]=z
        for n,nc in ((192,12),(384,24),(768,48)):
            m=Resolved(n,nc,roots);d=report(m,q);d['local_errors']=local_errors(m,ss,tr,q);row['resolved'][str([n,nc])]=d
        for r in roots:
            v=[r-2.e-7,r-1.e-9,r,r+1.e-9,r+2.e-7]
            k,o,el,p,b=operands(q,v)
            row['K_zero_samples'].append(dict(s=v,target=law(v).tolist(),ell=el.tolist(),principal=p.tolist(),other=b.tolist(),
                k=k.tolist(),omega=o.tolist(),original_binary_minus_stable=(gram_radius(np.array(v))[3]-law(v)).tolist()))
        state['stage_candidates'].append(row);save()
        print('R938_SAME_Q',json.dumps({k:row[k] for k in ('stage','q_sha','position','frame','ode_evaluations')}),flush=True)
    best=min(state['stage_candidates'],key=lambda h:np.linalg.norm(h['independent_six']))
    q0=np.asarray(history[best['stage']]['controls']);q=q0.copy();state['selected_parent']=best['q_sha'];state['corrections']=[]
    for n,cn in ((384,24),(768,64)):
        m=Resolved(n,cn,roots);base=q.copy();r,J,_=pose(m,q)
        _,_,perm=qr(J,mode='economic',pivoting=True);idx=np.sort(perm[:6])
        def trial(x):
            t=base.copy();t[idx]=x;return t
        def ev(x):
            residual,j,trace=pose(m,trial(x))
            if trace<2:raise ValueError('endpoint chart crosses half-turn')
            return residual,j[:,idx]
        fit=least_squares(lambda x:ev(x)[0],q[idx],jac=lambda x:ev(x)[1],xtol=1.e-14,ftol=1.e-14,gtol=1.e-14,max_nfev=14)
        cand=trial(fit.x);rr,ff,s,t,calls=independent(cand,roots)
        simpler=np.linalg.norm(rr)<np.linalg.norm(best['independent_six'])
        out=dict(base=n,collar_panels=cn,q=cand.tolist(),q_sha=hashlib.sha256(cand.astype('<f8').tobytes()).hexdigest(),
            independent_six=rr.tolist(),position=float(np.linalg.norm(rr[:3])),frame=ff,retained=bool(simpler))
        state['corrections'].append(out)
        if simpler:best=out;q=cand
        save()
    check=Resolved(1536,96,roots);field=check.integrate(q)
    # The sub-nanometre root guards are numerical integration breakpoints, not new physical labels.
    marks=np.unique(np.r_[np.linspace(0.,L,1537),structural_cuts()])
    marks=marks[np.r_[True,np.diff(marks)>8*np.finfo(float).eps]]
    ix=np.array([np.argmin(abs(check.edges-s)) for s in marks])
    if max(abs(check.edges[ix]-marks))>3.e-13 or len(set(ix))!=len(ix):raise ValueError('different observation marks')
    pp=field['positions'][ix];nn=field['frames'][ix,:,2];worst=(-1.,);bad=0
    for i,p in enumerate(pp):
        delta=pp-p;rr=np.sum(delta**2,axis=1);others=np.arange(len(rr))!=i
        if np.any(rr[others]<=0):raise ValueError('coincident distinct physical arclength marks')
        ratio=np.zeros_like(rr);ratio[others]=.24*(delta[others]@nn[i])/rr[others];j=int(np.argmax(abs(ratio)))
        if abs(ratio[j])>worst[0]:worst=(float(abs(ratio[j])),i,j,float(ratio[j]))
        bad+=int(np.sum(abs(ratio[others])>1.))
    state['best_q']=q.tolist();state['best_q_sha']=hashlib.sha256(q.astype('<f8').tobytes()).hexdigest()
    state['independent_pose']=dict(six=best['independent_six'],frame=best['frame'],position=best['position'])
    state['ordered_radius_012']=dict(worst=worst,bad=bad,observed_material_arclengths=marks.tolist())
    state['maximum_sampled_principal']=float(max(np.max(abs(field['principal_large'])),np.max(abs(field['principal_other']))));save()
    print('R938_SELECTED_RESOLVED_RAY',json.dumps(dict(q=state['best_q_sha'],pose=state['independent_pose'],worst=worst,bad=bad,principal=state['maximum_sampled_principal'])),flush=True)


if __name__=='__main__':main()
