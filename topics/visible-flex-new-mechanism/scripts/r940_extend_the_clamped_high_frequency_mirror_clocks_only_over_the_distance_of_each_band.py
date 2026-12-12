"""Damp clamped edge-clock bands before they propagate across the eight free material faces."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline, PPoly
import r940_rebuild_the_entire_mirror_graph_clock_and_adjust_only_the_open_faces_of_the_calibrated_spheres as base

HALF=base.HALF


def decomposition(source, counts):
    data=np.load(source)
    V=data['vertices'];a=data['arc_knots'];curves=[PPoly(c,a) for c in data['edge_cubics']]
    bands=[]
    for (i,j,_),spl in zip(base.EDGES,curves):
        def residual(t):
            return spl(t)-np.cos(t)[:,None]**2*V[i]-np.sin(t)[:,None]**2*V[j]
        levels=[]
        for count in counts:
            x=np.linspace(0.,HALF,count+1);z=residual(x);z[[0,-1]]=0.
            levels.append(CubicSpline(x,z,bc_type=((1,np.zeros(3)),(1,np.zeros(3)))))
        bands.append((spl,levels))
    return V,bands


def spherical_terms(q,decomp,counts):
    V,bands=decomp
    v,a=q.T;theta=HALF*(1-v)
    c,s=np.cos(a),np.sin(a);h,z=np.sin(theta),np.cos(theta)
    n=np.column_stack((h*c,h*s,z));dn=np.stack((HALF*np.column_stack((-z*c,-z*s,h)),np.column_stack((-h*s,h*c,np.zeros_like(h)))),axis=2)
    w=n*n;dw=2*n[:,:,None]*dn
    factors=[]
    for (i,j,k),(spl,levels) in zip(base.EDGES,bands):
        A=w[:,i]+w[:,j];dA=dw[:,i]+dw[:,j]
        alpha=np.arctan2(n[:,j],n[:,i]);den=np.where(A>0,A,1.)
        du=(n[:,i,None]*dn[:,j]-n[:,j,None]*dn[:,i])/den[:,None]
        sn,cs=np.sin(alpha),np.cos(alpha)
        lists=[(q(alpha),q(alpha,1)) for q in levels]
        lists.append((spl(alpha)-cs[:,None]**2*V[i]-sn[:,None]**2*V[j],spl(alpha,1)+(2*cs*sn)[:,None]*(V[i]-V[j])))
        last=np.zeros((len(n),3));der=np.zeros_like(last)
        for freq,(current,slope) in zip([0,*counts],lists):
            law=current-last;dlaw=slope-der
            ell=A[:,None]**3*law
            dell=(3*A*A)[:,None,None]*law[:,:,None]*dA[:,None,:]+A[:,None,None]**3*dlaw[:,:,None]*du[:,None,:]
            factors.append((k,freq,ell,dell))
            last=current;der=slope
    return n,dn,w@V,np.einsum('nij,ik->nkj',dw,V),factors


def compose(data,tangent,normal):
    n,dn,start,ds,factors=data;ell=start.copy();dell=ds.copy()
    for k,freq,value,derivative in factors:
        size=np.full(3,tangent,dtype=float);size[k]=normal
        alpha=(freq/HALF)/size
        y=n[:,k,None]*alpha[None,:]
        chi=1/(1+y*y)
        cp=-2*alpha[None,:]*y*chi**2
        ell+=value*chi
        dell+=derivative*chi[:,:,None]+(value*cp)[:,:,None]*dn[:,k,None,:]
    P=n*np.exp(ell);dP=np.exp(ell)[:,:,None]*(dn+n[:,:,None]*dell)
    h=np.hypot(P[:,0],P[:,1]);dh=(P[:,0,None]*dP[:,0]+P[:,1,None]*dP[:,1])/h[:,None]
    f=np.column_stack((1-np.arctan2(h,P[:,2])/HALF,np.arctan2(P[:,1],P[:,0])))
    df=np.stack(((h[:,None]*dP[:,2]-P[:,2,None]*dh)/(HALF*np.sum(P*P,axis=1)[:,None]),
                 (P[:,0,None]*dP[:,1]-P[:,1,None]*dP[:,0])/h[:,None]**2),axis=1)
    return f,df


def derivative_bounds(decomp, counts):
    V,bands=decomp;terms=[]
    for (i,j,k),(s,levels) in zip(base.EDGES,bands):
        x=np.unique(np.concatenate([p.x for p in [s,*levels]]))
        mid=(x[1:]+x[:-1])/2;h=np.diff(x)[:,None]/2
        last=[np.zeros((len(mid),3)) for _ in range(4)]
        for block,(freq,cur) in enumerate(zip([0,*counts],[*levels,s])):
            jet=[cur(mid,d) for d in range(4)]
            fourth=np.zeros(3)
            if block==len(levels):
                jet[0]-=np.cos(mid)[:,None]**2*V[i]+np.sin(mid)[:,None]**2*V[j]
                for d in range(1,4):
                    jet[d]-=(2**(d-1)*np.cos(2*mid+d*np.pi/2))[:,None]*(V[i]-V[j])
                fourth=8*np.abs(V[i]-V[j])
            d0,d1,d2,d3=[np.abs(a-b) for a,b in zip(jet,last)]
            value=np.max(d0+h*(d1+h*(d2/2+h*(d3/6+h*fourth/24))),axis=0)
            grad=np.max(d1+h*(d2+h*(d3/2+h*fourth/6)),axis=0)
            terms.append((k,freq,value,grad))
            last=jet
    def bound(tangent,normal):
        q=2*np.linalg.norm(V,axis=0)
        for k,freq,val,grad in terms:
            size=np.full(3,tangent,dtype=float);size[k]=normal
            q+=grad+val*(6+.65*freq/(HALF*size))
        return float(np.linalg.norm(q))
    return bound


def change(t,controls,raw,knots,g,q):
    f,j=compose(t,*controls)
    x=base.clock.jets(raw,knots,f)[:,1:3];x=np.einsum('nai,nam->nim',j,x)
    E=base.clock.spectrum(x@x.transpose(0,2,1),*g)[0]
    i=np.argmin(E[:,0]);k=np.argmax(E[:,1])
    return np.array([-E[i,0],E[k,1]]),q[[i,k]].tolist()


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=Path(sys.argv[2]),Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    model=base.clock.near.coefficients(root,json.loads((root/'actual-fixed-nine-ppm-input.json').read_text()))
    center,knots=base.clock.near.tabulate(model,2,cfg['physical_panels']);counts=cfg['band_spans']
    sets=[base.clock.sites(*size,shift) for size,shift in zip(cfg['damped_grids'],(.413,.769))]
    refs=[base.clock.freeze(center,knots,q) for q in sets]
    tables=[]
    for pose,scales in enumerate(cfg['active_scales']):
        surface,mesh=base.clock.near.tabulate(model,pose,cfg['physical_panels'])
        surface*=np.exp(scales)[None,None,None,:,None]
        file=root/'mirror-clocks'/cfg['selector']/f'actual-material-graph-and-interior-pose-{pose}.npz'
        D=decomposition(file,counts)
        lip=derivative_bounds(D,counts)
        options=[tuple(row) for row in cfg['width_multipliers']]
        work=spherical_terms(sets[0],D,counts)
        result=[]
        for control in options:
            bound=lip(*control)
            if bound>=.5:continue
            peak,address=change(work,control,surface,knots,refs[0],sets[0])
            result.append(dict(widths=control,working=peak.tolist(),worst=address,spherical_log_lipschitz=bound))
        del work
        ranked=sorted(result,key=lambda q:max(q['working']))
        cut=ranked[:cfg['guard_count']];audit=spherical_terms(sets[1],D,counts)
        for row in cut:
            peak,address=change(audit,row['widths'],surface,knots,refs[1],sets[1])
            row.update(independent=peak.tolist(),independent_worst=address)
        del audit
        record=dict(pose=(0,9)[pose],family=cfg['selector'],all_fields=result,chosen_on_working_grid=ranked[0])
        tables.append(record)
        print('CLAMPED BAND EXTENSION OF THE TRUE MIRROR CLOCK',json.dumps(record['chosen_on_working_grid']),flush=True)
        (out/'material-face-results-by-clamped-angular-band.json').write_text(json.dumps(tables,indent=2)+'\n')
if __name__=='__main__':main()
