"""Extract actual high-curvature and high-Gram sites on all retained shifted material grids."""
import argparse
import hashlib
import importlib
import json
from pathlib import Path
import sys
import numpy as np


class EquatorialAdapter:
    def __init__(self,F,rel,cs,w,warp,width):
        self.F,self.rel,self.w,self.warp,self.width=F,rel,w,warp,width
        rel.c=cs[0]
        count=4096;theta=2*np.pi*np.arange(count)/count
        x=np.array([1.]);_,V,U,B,M,H=np.moveaxis(rel._jets(5,x,theta,0.,None,False)[0],-2,0)
        dd=rel.A.dd;n=np.cross(V,U);z=dd(n,n);ll,mm,hh=(dd(n,t) for t in (B,M,H))
        mref=len(F.original.reference[0].ks);ur=2*np.pi*np.arange(2*mref+3)/(2*mref+3)
        _,vr,ut,bt,mt,ht=np.moveaxis(F.original._jets(5,x,ur,0.,F.original.reference,False)[0],-2,0)
        e,g=dd(vr,vr).mean(),dd(ut,ut).mean();de=2*dd(vr,bt).mean();dg=2*dd(ut,mt).mean()
        d2g=2*(dd(mt,mt)-dd(bt,ht)).mean();kg=(de*dg/e+dg*dg/g-2*d2g)/(4*e*g)
        data=F._data(5,x);qp=np.hypot(data[4],data[5])[0]/rel.s.L
        den=z*hh*qp**2;top=n*(kg*z*z-ll*hh+mm**2)[:,None]
        if abs(hh).min()<2.:raise ValueError('unseparated physical equator')
        mx=max(len(rel.s.ks),75)+1;full=np.rint(np.fft.fftfreq(count)*count).astype(int)
        self.freq=full[abs(full)<=10*mx]
        both=np.column_stack((top,den));co=np.fft.fft(both,axis=0)/count
        if abs(co[abs(full)>10*mx]).max()>1e-7:raise ValueError('undersampled finite trigonometric numerator')
        self.coeff=co[abs(full)<=10*mx];self.kg=kg
    def angular(self,u):
        ang=np.exp(1j*u[:,None]*self.freq);values=[(ang@((1j*self.freq[:,None])**d*self.coeff)).real for d in range(3)]
        n0,d0=values[0][:,:3],values[0][:,3:];n1,d1=values[1][:,:3],values[1][:,3:];n2,d2=values[2][:,:3],values[2][:,3:]
        p0=n0/d0;p1=(n1-p0*d1)/d0;p2=(n2-2*p1*d1-p0*d2)/d0
        return p0,p1,p2
    def radial(self,j,x):
        F=self.F;rel=self.rel
        if j in (4,1):return None
        v=x if j==5 else 1-x;vp=1 if j==5 else -1;co=self.warp[(4,1,5,0).index(j)]
        a,b,c=[z@co for z in self.w.jets(v)]
        xx=x+a/vp;dq1=1+b;dq2=c*vp;ss=rel.A.qpos(rel.s,j,xx)-.5;z=ss/self.width
        if np.all(abs(z)>=1):return None
        h=np.maximum(1-z*z,0.);f=.5*ss*ss*h**3;fp=ss*(h**3-3*z*z*h*h)
        fpp=h**3-15*z*z*h*h+12*z**4*h
        data=F._data(j,xx);sp=np.hypot(data[4],data[5]);ac=(data[4]*data[8]+data[5]*data[9])/sp
        q1=sp/rel.s.L*dq1;q2=(ac*dq1**2+sp*dq2)/rel.s.L
        return f,fp*q1,fpp*q1*q1+fp*q2
    def add(self,Y,j,x,angles):
        rr=self.radial(j,x)
        if rr is None:return
        for k,(i,l) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
            Y[...,k,:]+=rr[i][:,None,None]*angles[l][None,:,:]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('scripts','native','reference','overlay','warp','field','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--definition',type=Path,required=True);p.add_argument('--allow-field',required=True);p.add_argument('--times',type=int,default=9)
    p.add_argument('--gauss',type=float,default=.04);p.add_argument('--curvature',type=float,default=2.679);p.add_argument('--metric',type=float,default=.0016);p.add_argument('--pool',type=int,default=150);p.add_argument('--new-grid',type=float,nargs=3,action='append',default=[])
    a=p.parse_args();sys.path[:0]=[str(Path(__file__).resolve().parent),str(a.scripts)]
    def mod(x):
        return importlib.import_module(x if Path(__file__).resolve().with_name(x+'.py').exists() else 'fdae-'+x.replace('_','-'))
    M=mod('r476_chiral_release');T=mod('r476_temporal_cartesian');cache=mod('r476_grid_cache');st=mod('r476_stream_refinement')
    ax=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-axial');F=ax.CurvedFamily(a.native,a.reference,a.overlay)
    flat=M.nearby(['flat_meridian_registration.py','fdae-fixed-flat-meridian-registration.py'])
    with np.load(a.warp) as z:w=flat.Warp(int(z['spans']));w.anchor=1/40;warp=z['coeff'];wid=hashlib.sha256(warp.tobytes()).hexdigest()
    with np.load(a.field) as z:
        raw=z['temporal'];field=hashlib.sha256(raw.tobytes()).hexdigest()
        if field!=a.allow_field or str(z['overlay'])!=F.field_id or str(z['warp'])!=wid:raise ValueError('wrong trajectory')
        rel=M.Chiral(ax.A,F,int(z['spans']),len(z['ks']));cs=np.stack([rel.phy.unpack(c) for c in raw])
    cfg=[(256,89,0.),(256,92,.5),(268,95,.217),(256,103,0.),(256,106,.5),(268,109,.217),
         (521,129,.7291),(601,143,.3511),(757,157,.417),(887,193,.913)]+[(int(r),int(n),o) for r,n,o in a.new_grid]
    from fractions import Fraction as Q
    receipt=json.loads(a.definition.read_text());pd=receipt['definition'];pid=hashlib.sha256(json.dumps(pd,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    if receipt['field']!=pid or pd['parent']!=field or pd['reference']!=F.metric_id or pd['warp']!=wid:raise ValueError('foreign explicit equator field')
    patch=EquatorialAdapter(F,rel,cs,w,warp,float(Q(pd['width'])))
    # A separate held-out angular cut evaluates the actual K of the analytic
    # jet at the seam. This reports numerical agreement with its exact identity.
    ug=(np.arange(777)+.251)*2*np.pi/(3*777);eq=rel._jets(5,np.ones(1),ug,0.,None,False)
    patch.add(eq,5,np.ones(1),patch.angular(ug));_,vv,uu,bb,mm,hh=np.moveaxis(eq[0],-2,0)
    nv=np.cross(vv,uu);d=ax.A.dd;kk=(d(nv,bb)*d(nv,hh)-d(nv,mm)**2)/d(nv,nv)**2
    print(json.dumps(dict(exact_patch=pid,heldout_equator_numerical_gap=float(abs(kk-patch.kg).max()))),flush=True)
    if abs(kk-patch.kg).max()>1e-9:raise ValueError('wrong physical field at joining knot')
    def material(j,x):
        if j==4:return (1.+F.m.flat*x-1.02)/.1
        if j==1:return (F.m.rf-F.m.flat*x-1.02)/.1
        return x if j==5 else 1-x
    refU=2*np.pi*np.arange(2*len(F.original.reference[0].ks)+3)/(2*len(F.original.reference[0].ks)+3)
    refk={}
    baseids=dict(field=pid,parent=field,grids=[list(x) for x in cfg],times=a.times,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),curvature=a.curvature,metric=a.metric,pool=a.pool,gauss=a.gauss)
    rows=[];sites={}
    if a.out.exists():
        old=json.loads(a.out.read_text())
        if old['identity']!=baseids:raise ValueError('foreign selected sites')
        rows=old['rows'];sites=old['sites']
    for idx,spec in enumerate(cfg[len(rows):],start=len(rows)):
        grid=st.Grid(ax,rel,w,warp,*spec);orig=grid.u.copy();m=grid.angle.shape[0]
        freq=np.rint(np.fft.fftfreq(m)*m).astype(int)
        measurements=[];refk={}
        for t in np.linspace(0,1,a.times):
            c=np.tensordot(T.weights(len(cs)-1,t),cs,1);kv=0.;mv=0.;gv=0.;counts=[0,0,0]
            grid.u=orig-np.pi*t/3;grid.harm=[rel.phy.angular(grid.u,k) for k in range(3)]
            grid.angle=np.exp(3j*freq[:,None]*grid.u);grid.turn=np.exp(1j*grid.u);angles=patch.angular(grid.u)
            for j,x,rb,base,E,G in grid.records:
                Y=np.stack([base[...,k,:]+np.einsum('rk,ukd->rud',rb[i]@c,grid.harm[l],optimize=True) for k,(i,l) in enumerate(ax.A.W.JET)],axis=-2)
                patch.add(Y,j,x,angles)
                sig,_,K,*_=ax.A.evaluate(Y,E,G);metric=sig.max(axis=-1)
                key0=(j,x.tobytes())
                if key0 not in refk:
                    _,V,U,B,M,H=np.moveaxis(F.original._jets(j,x,refU,0.,F.original.reference,False),-2,0)
                    dd=ax.A.dd;avg=lambda z:z.mean(axis=1)
                    e=avg(dd(V,V));g=avg(dd(U,U));de=2*avg(dd(V,B));dg=2*avg(dd(U,M));d2g=2*avg(dd(M,M)-dd(B,H))
                    refk[key0]=(de*dg/e+dg**2/g-2*d2g)/(4*e*g)
                target=refk[key0][:,None]
                _,V,U,B,M,H=np.moveaxis(Y,-2,0);nvec=np.cross(V,U);nn=ax.A.dd(nvec,nvec)
                actual=(ax.A.dd(nvec,B)*ax.A.dd(nvec,H)-ax.A.dd(nvec,M)**2)/nn**2
                gap=np.abs(actual-target)
                kv=max(kv,float(K.max()));mv=max(mv,float(metric.max()));gv=max(gv,float(gap.max()))
                for typ,values,threshold in [('shape',K,a.curvature),('metric',metric,a.metric),('gauss',gap,a.gauss)]:
                    counts[('shape','metric','gauss').index(typ)]+=int(np.sum(values>threshold))
                    for ir in np.flatnonzero(values.max(axis=1)>threshold):
                        # Preserve the strongest violation in every radial cell,
                        # four cyclic angular strips and observer type. Store the
                        # literal native chart coordinate and true body longitude.
                        v=float(material(j,x[ir]));ux=np.remainder(grid.u,2*np.pi/3)
                        strips=np.minimum(3,(ux*6/np.pi).astype(int))
                        for strip in range(4):
                            good=(strips==strip)&(values[ir]>threshold)
                            if not good.any():continue
                            kk=np.flatnonzero(good);iu=int(kk[np.argmax(values[ir,kk])]);val=float(values[ir,iu])
                            key=f'{j}/{round(v*1500)}/{strip}/{typ}'
                            if key not in sites or sites[key]['value']<val:
                                sites[key]=dict(chart=j,v=v,x=float(x[ir]),theta=float(ux[iu]),value=val,observer=typ,kg=float(target[ir,0]),kx=float(actual[ir,iu]),time=float(t),grid=idx)
            measurements.append(dict(time=float(t),shape=kv,gram=mv,gauss=gv,counts=counts))
        del grid;cache.trim()
        # One recoverable checkpoint per completed spatial grid. Keep separated
        # material offenders in every chart instead of storing a large field.
        sites={k:v for j in (4,1,5,0) for typ in ('shape','metric','gauss') for k,v in sorted(
            ((k,v) for k,v in sites.items() if v['chart']==j and v['observer']==typ),key=lambda q:-q[1]['value'])[:a.pool]}
        rows.append(dict(grid=idx,shape=max(q['shape'] for q in measurements),gram=max(q['gram'] for q in measurements),
                         gauss=max(q['gauss'] for q in measurements),times=measurements))
        output=dict(identity=baseids,sites=sites,rows=rows,shape_max=max(r['shape'] for r in rows),gram_max=max(r['gram'] for r in rows),gauss_max=max(r['gauss'] for r in rows))
        tmp=a.out.with_suffix('.tmp');tmp.write_text(json.dumps(output));tmp.replace(a.out);print(json.dumps(rows[-1]),flush=True)
    for typ in ('shape','metric','gauss'):
        selected=sorted((r for r in sites.values() if r['observer']==typ),key=lambda q:-q['value'])
        unique={}
        for r in selected:
            key=(r['chart'],round(r['v']*500))
            if key not in unique:unique[key]=r
        print(json.dumps(dict(observer=typ,highest=list(unique.values())[:12])),flush=True)


if __name__=='__main__':main()
