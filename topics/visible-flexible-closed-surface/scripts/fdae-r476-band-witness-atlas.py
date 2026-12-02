"""Finite radial component atlas of the whole fixed 53d positive-curvature set and both physical principal signs."""
import argparse
import hashlib
import importlib
import json
from pathlib import Path
import sys

import numpy as np


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('scripts','native','reference','overlay','warp','field','out'):ap.add_argument('--'+name,type=Path,required=True)
    ap.add_argument('--allow-field',required=True);ap.add_argument('--radial',type=int,default=401);ap.add_argument('--angular',type=int,default=96)
    ap.add_argument('--time',type=float,default=0.);ap.add_argument('--positive',type=float,default=1e-5)
    a=ap.parse_args();sys.path[:0]=[str(Path(__file__).resolve().parent),str(a.scripts)]
    names=lambda n:importlib.import_module(n if Path(__file__).resolve().with_name(n+'.py').exists() else 'fdae-'+n.replace('_','-'))
    M=names('r476_chiral_release');tm=names('r476_temporal_cartesian')
    ax=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-axial');dd=ax.A.dd
    F=ax.CurvedFamily(a.native,a.reference,a.overlay);flat=M.nearby(['flat_meridian_registration.py','fdae-fixed-flat-meridian-registration.py'])
    with np.load(a.warp) as z:w=flat.Warp(int(z['spans']));w.anchor=1/40;wp=z['coeff'];wid=hashlib.sha256(wp.tobytes()).hexdigest()
    with np.load(a.field) as z:
        timed='temporal' in z;raw=z['temporal'] if timed else z['c']
        if hashlib.sha256(raw.tobytes()).hexdigest()!=a.allow_field or str(z['overlay'])!=F.field_id or str(z['warp'])!=wid:raise ValueError('wrong physical field')
        rel=M.Chiral(ax.A,F,int(z['spans']),len(z['ks']))
        rel.c=np.tensordot(tm.weights(len(raw)-1,a.time),np.stack([rel.phy.unpack(v) for v in raw]),1) if timed else rel.phy.unpack(raw)
    charts=(4,1,5,0);ang=2*np.pi*np.arange(a.angular)/(3*a.angular)
    refU=np.arange(2*len(F.original.reference[0].ks)+3)*2*np.pi/(2*len(F.original.reference[0].ks)+3)
    v=np.unique(np.r_[np.linspace(0,1,a.radial),[.015,.017,.025,.03125,.032,.3,.46,.47]])
    results=[]
    for j in charts:
        isflat=j in (4,1);z=wp[charts.index(j)]
        def coord(v):
            if j==4:return (1.02+.1*v-1)/F.m.flat
            if j==1:return (F.m.rf-1.02-.1*v)/F.m.flat
            return v if j==5 else 1-v
        if isflat:
            q=(F.real.base.cap-1.02)/.1;s=(v-q)/(1-q);wv=v+(1-q)*(w.b(np.clip(s,0,1))@z)*((s>=0)&(s<=1))
        else:wv=v+w.jets(v)[0]@z
        kg=[];left=[];right=[];neg=[];rayneg=[];rayleft=[];rayright=[]
        for i in range(0,len(v),16):
            x=np.clip(coord(v[i:i+16]),0,1);y=np.clip(coord(wv[i:i+16]),0,1)
            _,V,U,A,B,H=np.moveaxis(F.original._jets(j,x,refU,0.,F.original.reference,False),-2,0)
            mean=lambda z:z.mean(axis=1)
            E=mean(dd(V,V));G=mean(dd(U,U));ep=2*mean(dd(V,A));gp=2*mean(dd(U,B));gpp=2*mean(dd(B,B)-dd(A,H))
            kg.extend(((ep*gp/E+gp**2/G-2*gpp)/(4*E*G)).tolist())
            _,V,U,A,B,H=np.moveaxis(rel._jets(j,y,ang,0.,None,False),-2,0)
            N=-np.cross(V,U);norm=np.linalg.norm(N,axis=-1);N/=norm[...,None];e=dd(V,V);g=dd(U,U)
            ll=dd(N,A)/e;bb=dd(N,B)/np.sqrt(e*g);hh=dd(N,H)/g
            dif=np.hypot((ll-hh)/2,bb);mid=(ll+hh)/2;mi=mid-dif;ma=mid+dif
            left.extend(mi.min(axis=1).tolist());right.extend((-ma.max(axis=1)).tolist())
            kx=(dd(N,A)*dd(N,H)-dd(N,B)**2)/norm**2;neg.extend(kx.min(axis=1).tolist())
            rayneg.extend(kx.argmin(axis=1).tolist());rayleft.extend(mi.argmin(axis=1).tolist());rayright.extend(ma.argmax(axis=1).tolist())
        kg=np.array(kg);left=np.array(left);right=np.array(right);neg=np.array(neg)
        ids=np.flatnonzero(kg>a.positive)
        groups=np.split(ids,np.flatnonzero(np.diff(ids)>1)+1) if len(ids) else []
        rows=[]
        for ix in groups:
            anchor=.3 if isflat else .025
            sign=(1 if isflat else -1) if v[ix[0]]<=anchor<=v[ix[-1]] else (1 if left[ix].min()>=right[ix].min() else -1)
            s=left if sign==1 else right;worst=ix[np.argmin(s[ix])];bk=ix[np.argmin(neg[ix])]
            rows.append(dict(lo=float(v[ix[0]]),hi=float(v[ix[-1]]),numerical_orientation=sign,rows=len(ix),minimum=float(s[worst]),
                             worst_v=float(v[worst]),other_min=float((right if sign==1 else left)[ix].min()),min_extrinsic_K=float(neg[bk]),
                             min_K_v=float(v[bk]),min_K_angular_index=rayneg[bk],worst_angular_index=(rayleft if sign==1 else rayright)[worst],longitude_denominator=3*a.angular,wrong=[float(v[h]) for h in ix if s[h]<0]))
        data=dict(chart=j,components=rows)
        print(json.dumps(dict(chart=j,components=[{k:v for k,v in it.items() if k!='wrong'} for it in rows])),flush=True);results.append(data)
    a.out.write_text(json.dumps(dict(field=a.allow_field,time=a.time,radial=a.radial,angular=a.angular,floor=a.positive,charts=results))+'\n')


if __name__=='__main__':main()
