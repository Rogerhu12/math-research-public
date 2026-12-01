"""Locate possible orientation obstructions on a fitted waist's two curved outer charts."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m


F=module('3f95_strong_waist_rich_revolution_family')
C=module('3f95_strong_waist_rich_equator_cauchy')


def main():
    p=argparse.ArgumentParser()
    for name in ('native','reference','field'):p.add_argument(name,type=Path)
    p.add_argument('--rad',type=int,default=503);p.add_argument('--angles',type=int,default=721)
    o=p.parse_args()
    f=F.Family(o.native,o.reference,o.field)
    jdict=[]
    u=2*np.pi*(np.arange(o.angles)+.173)/o.angles
    phases=np.array([0,np.pi/3])
    t=np.unique(np.r_[np.linspace(0,1,o.rad+1),(np.arange(o.rad)+.37)/o.rad])
    for chart in (0,5):
        g=C.FittedMetric(f.original,chart)
        oriented_ranges=[];strongest=None;indefinite=None
        for group in np.array_split(t,max(1,len(t)//6)):
            E,Et,r,rs,K=g.jets(group).T
            yy=np.flatnonzero(K>1e-6)
            if len(yy)==0:continue
            pts=group[yy];x=g.x(pts)
            forms=[]
            for h in phases:
                _,v,w,a,b,d=f.six(chart,x,u,h)
                n=np.cross(v,w);n/=np.linalg.norm(n,axis=-1)[...,None]
                e=np.einsum('...k,...k->...',n,a)/E[yy,None]
                mix=np.einsum('...k,...k->...',n,b)/np.sqrt(E[yy,None])/r[yy,None]
                cc=np.einsum('...k,...k->...',n,d)/r[yy,None]**2
                forms.append((e,mix,cc))
            for i,ii in enumerate(yy):
                e,b,c=forms[0];e1,b1,c1=forms[1]
                for axis,A,B in [('latitude',c[i],c1[i]),('meridian',e[i],e1[i])]:
                    value=np.maximum(np.minimum(A,-B),np.minimum(-A,B))
                    k=value.argmax()
                    if value[k]>0:
                        hit=dict(chart=chart,t=float(group[ii]),chart_x=float(x[i]),u=float(u[k]),
                                 target_K=float(K[ii]),axis=axis,first=float(A[k]),last=float(B[k]),
                                 margin=float(value[k]))
                        if strongest is None or strongest['margin']<hit['margin']:strongest=hit
                eigmin=(e[i]+c[i]-np.hypot(e[i]-c[i],2*b[i]))/2
                eigmax=(e[i]+c[i]+np.hypot(e[i]-c[i],2*b[i]))/2
                dist=np.maximum(0,np.minimum(eigmax,-eigmin));k=dist.argmax()
                if indefinite is None or indefinite['distance']<dist[k]:
                    indefinite=dict(t=float(group[ii]),chart_x=float(x[i]),u=float(u[k]),target_K=float(K[ii]),
                                    smallest=float(eigmin[k]),largest=float(eigmax[k]),distance=float(dist[k]))
                oriented_ranges.append([float(group[ii]),float(K[ii]),float(min(c[i])),float(max(c[i]))])
        rows=np.asarray(oriented_ranges)
        blocks=np.split(rows,np.flatnonzero(np.diff(rows[:,0])>1.5/o.rad)+1) if len(rows) else []
        jdict.append(dict(chart=chart,sampled_positive_components=[dict(t=[a[0,0],a[-1,0]],
                          K_max=a[:,1].max(),latitude_II=[a[:,2].min(),a[:,3].max()]) for a in blocks],
                          differing_endpoint_signs=strongest,indefinite=indefinite))
    print(json.dumps(dict(physical=f.physical,metric=f.identity['metric'],rad=o.rad,angles=o.angles,
                          target_positive_cutoff=1e-6,charts=jdict,interval_certificate=False)),flush=True)


if __name__=='__main__':main()
