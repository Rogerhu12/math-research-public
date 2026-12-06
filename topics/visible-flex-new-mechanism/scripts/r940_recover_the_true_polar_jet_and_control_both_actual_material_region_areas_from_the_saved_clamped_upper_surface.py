"""Read exact-chart pole jets and solve vertical area equations on the actual two material subdomains."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq

import entire
import joint
import move
import twist


def domains(o,nr,na):
    ev=list(o.knots)+list(o.edges)
    for j in range(o.cfg['layout_tail_depth']):
        ell=.125/2**j
        for v in [0.,.375,.5,.875,1.]:ev.append(o.kt*o.body.r0*(-np.expm1(-ell*(1+v))))
    for i in [1,3,5]:
        for v in [.024,.976]:ev.append(o.edges[i]+v*o.lengths[i])
    E=np.unique(np.round(ev,14));E=E[(E>=0)&(E<=o.edges[-1]+1.e-14)];E[0]=0.;E[-1]=o.edges[-1]
    g,w=np.polynomial.legendre.leggauss(nr)
    x=np.ravel(E[:-1,None]+np.diff(E)[:,None]*(1+g)/2);m=np.ravel(np.diff(E)[:,None]*w/2)
    p=x>o.edges[3];order=np.r_[np.flatnonzero(p),np.flatnonzero(~p)]
    return np.repeat(m[order]*2*np.pi/na,na),np.repeat(p[order],na)


def jac(Y):
    C=np.cross(Y[:,1],Y[:,2]);g=np.linalg.norm(C,axis=1)
    return g,abs(C[:,2])/g


def collar(z,lo,hi):
    D=min((hi-lo)/4,.17);l=(z-lo)/D;r=(hi-z)/D
    u,ud,_=entire.quintic(l);v,vd,_=entire.quintic(r)
    return u*v,(ud*v-u*vd)/D


def roots(Y,M,region,A0,bounds):
    area,m=jac(Y);base=M*area;reports=[]
    for i,(a,b) in enumerate(bounds):
        mask=(region==bool(i));w,d=collar(Y[:,0,2],a,b)
        if np.any(w[~mask]>0):raise ValueError(('supports mix material regions',i))
        inside=mask&(w>0);A=base[mask].sum();goal=A0[mask].sum()
        inf=A-base[inside]@(1-m[inside]);e=(A-goal)/(A+goal)
        def err(v):
            s=np.exp(np.maximum(-700.,v*w[inside]))
            return A+base[inside]@(np.sqrt(m[inside]**2+(1-m[inside]**2)*s**2)-1)-goal
        val=None
        if abs(A-goal)<1.e-11:val=0.
        elif inf<goal:
            low=-1.;high=1.
            while err(low)>0 and low> -1e6:low*=2
            while err(high)<0 and high<32:high*=2
            if err(low)*err(high)<=0:val=float(brentq(err,low,high,xtol=2.e-12))
        reports.append(dict(region=['lower','upper'][i],actual=A,target=goal,positive_speed_infimum=inf,
            common_metric_tolerance=abs(e),lambda_value=val,area_root_error=None if val is None else err(val)))
    return reports


class Height:
    def __init__(self,bounds,values):
        self.bounds=bounds;self.values=values;self.cum=[]
        for (a,b),v in zip(bounds,values):
            x=np.linspace(a,b,4097);p=collar(x,a,b)[0];s=np.exp(v*p)-1
            h=cumulative_simpson(s,x=x,initial=0.)
            self.cum.append(PchipInterpolator(x,h))
    def change(self,X):
        Y=X.copy();z=X[:,0,2]
        for (lo,hi),v,G in zip(self.bounds,self.values,self.cum):
            w,d=collar(z,lo,hi);s=np.exp(v*w);sd=s*v*d
            Y[:,0,2]+=G(np.clip(z,lo,hi))
            Y[:,1:3,2]+=(s-1)[:,None]*X[:,1:3,2]
            for l,i,j in [(3,1,1),(4,1,2),(5,2,2)]:
                Y[:,l,2]+=(s-1)*X[:,l,2]+sd*X[:,i,2]*X[:,j,2]
        return Y


def run(cfg,source,budgets,out):
    out.mkdir(parents=True,exist_ok=True);o=entire.Body(cfg['body']);o.waves=[]
    if np.linalg.norm(o.pole[:2])<=o.body.r0:raise ValueError('polar chart is in the radial shear support')
    b=next(x for x in json.loads(next(budgets.rglob('three-rigid-invariant-spatial-motion-budgets.json')).read_text())
           if x['case']==cfg['case'])
    tr=json.loads(next(source.rglob('actual-heavy-shoulder-with-the-entire-bottom-fixed.json')).read_text())
    ref=np.load(next(source.rglob('same-eccentric-reference-and-full-rigid-patches.npz')))
    pole=np.zeros((1,6,3));pole[0,0]=o.pole;pole[0,1]=entire.EY;pole[0,2]=entire.EZ
    polar=SimpleNamespace(h=np.ones(1),p=np.ones(1));z0=o.body.zv+o.cfg['vertical']
    # The second upper clock may move the pole rigidly. The first upper clock
    # is zero in an open height collar of the reference/terminal tip.
    all_reports=[];curves=[]
    for state in tr['states']:
        t=state['time'];c=np.array(state['parameters']);P=twist.body_map(o,pole,c)
        _,_,_,_,_,_,k,_,e,_=joint.basic(P,polar)
        data=np.load(next(source.rglob(f'upper-only-whole-surface-{t:.5f}.npz')))
        layers=[]
        for key,nr,na in [('held',3,37),('independent',4,53)]:
            Y=data[key];X=ref[key];E=ref[key+'_static'];M,region=domains(o,nr,na)
            W=M*jac(X)[0];A,m=jac(Y);z=Y[:,0,2]
            whole_floor=np.sum(M*A*np.where(z>0,m,1.))
            ia=np.flatnonzero(region);yup=Y[ia];g,zz=jac(yup)
            adm=np.sum(M[ia]*g*zz)
            layer=dict(layout=key,whole_handle_area=float(M@A),initial=float(W.sum()),
                global_vertical_infimum=float(whole_floor),upper_projected_floor=float(adm),options=[])
            for name,stop in [('fixed-pole',float(P[0,0,2])-.13),('all-upper',float(max(z))+.22)]:
                bounds=[(.015,z0-.49),(z0+.91,stop)]
                if stop<=z0+.93:continue
                res=roots(Y,M,region,W,bounds)
                info=dict(clock=name,windows=bounds,areas=res)
                if all(a['lambda_value'] is not None and abs(a['lambda_value'])<5. for a in res):
                    V=[a['lambda_value'] for a in res];F=Height(bounds,V)
                    G=F.change(Y);Z=F.change(P);mark=np.zeros((5,6,3));mark[:,0]=data['measured']
                    mark=F.change(mark)[:,0];room=twist.matches.witness(b,mark)
                    mesh=SimpleNamespace(h=np.linalg.norm(np.vstack([X,E])[:,1],axis=1),p=np.linalg.norm(np.vstack([X,E])[:,2],axis=1))
                    stats=move.measured(np.vstack([G,E]),mesh,.9854)
                    info.update(actual_geometry=stats.tolist(),marked=room[0],unmarked=room[1],
                                pole_signed_curvature=joint.basic(Z,polar)[6].ravel().tolist(),markers=mark.tolist())
                    if t>0:np.savez_compressed(out/f'area-corrected-{key}-{t:.5f}-{name}.npz',jets=G,pole=Z,mark=mark)
                layer['options'].append(info)
            layers.append(layer)
        row=dict(time=t,polar_gram_errors=e.ravel().tolist(),polar_curvatures=k.ravel().tolist(),layouts=layers)
        all_reports.append(row)
        z=layers[-1];print('TWO_TRUE_REGION_AREAS_AND_THE_ACTUAL_POLAR_POINT',t,e.ravel().tolist(),
            [[u['clock'],[[a['actual'],a['target'],a['positive_speed_infimum'],a['lambda_value']] for a in u['areas']],
              u.get('actual_geometry')] for u in z['options']],flush=True)
    (out/'two-region-attainability-and-original-polar-geometry.json').write_text(json.dumps(all_reports,indent=1)+'\n')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),*[Path(v) for v in sys.argv[2:]])
