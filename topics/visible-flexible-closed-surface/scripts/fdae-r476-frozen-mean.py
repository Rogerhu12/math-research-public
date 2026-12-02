"""Evaluate the complete frozen cyclic first-form mean of one physical position, with its mixed term."""
import argparse
import hashlib
import importlib
import json
from pathlib import Path
import sys

import numpy as np


def inc(names):
    for name in names:
        if Path(__file__).resolve().with_name(name+'.py').is_file():return importlib.import_module(name)
    raise FileNotFoundError(names)


def entry(a,b):return np.einsum('rud,rud->ru',a,b)


def relative(v,u,e,f,g):
    one=v/np.sqrt(e)[:,:,None]
    two=(u-(f/e)[:,:,None]*v)/np.sqrt(g-f*f/e)[:,:,None]
    a=entry(one,one)-1;b=entry(one,two);d=entry(two,two)-1
    return np.abs((a+d)/2)+np.hypot((a-d)/2,b)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('scripts','native','reference','overlay','warp','field','cache','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--allow-field',required=True);ap.add_argument('--mean-sector',type=int,default=127)
    ap.add_argument('--indices',type=int,nargs='+');ap.add_argument('--price-sector',type=int,default=385);ap.add_argument('--new-grid',type=float,nargs=3,action='append',default=[])
    a=ap.parse_args();sys.path[:0]=[str(Path(__file__).resolve().parent),str(a.scripts)]
    M=inc(['r476_chiral_release','fdae-r476-chiral-release']);st=inc(['r476_stream_refinement','fdae-r476-stream-refinement'])
    cache=inc(['r476_grid_cache','fdae-r476-grid-cache']);ax=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-axial')
    F=ax.CurvedFamily(a.native,a.reference,a.overlay);flat=M.nearby(['flat_meridian_registration.py','fdae-fixed-flat-meridian-registration.py'])
    with np.load(a.warp) as z:w=flat.Warp(int(z['spans']));w.anchor=1/40;warp=z['coeff'];wid=hashlib.sha256(warp.tobytes()).hexdigest()
    with np.load(a.field) as z:
        raw=z['c'];digest=hashlib.sha256(raw.tobytes()).hexdigest()
        if digest!=a.allow_field or not bool(z['cyclic_threefold']) or str(z['overlay'])!=F.field_id or str(z['warp'])!=wid:raise ValueError('unexpected field')
        rel=M.Chiral(ax.A,F,int(z['spans']),len(z['ks']));c=rel.phy.unpack(raw)
    deg=max(4,len(F.real.s.ks),len(F.original.field[0].ks),len(rel.s.ks))
    if a.mean_sector*3<=2*deg:raise ValueError('mean spectrum aliases')
    specs=[(256,89,0.),(256,92,.5),(268,95,.217),(256,103,0.),(256,106,.5),(268,109,.217),
           (521,129,.7291),(601,143,.3511),(757,157,.417),(887,193,.913)]+[(int(r),int(k),o) for r,k,o in a.new_grid]
    indices=a.indices if a.indices is not None else range(len(specs))
    known={tuple(json.loads(p.read_text())['identity']['grid']):p.parent for p in a.cache.glob('*/meta.json')}
    def load_grid(spec):
        path=known[tuple(spec)];gr=cache.Cached(st,ax,rel,path);meta=gr.header['identity']
        if (meta['base'],meta['metric'],meta['warp'],meta['modes'],meta['radial'])!=(F.field_id,F.metric_id,wid,len(rel.s.ks),rel.s.spans):
            raise ValueError('unmatched Fourier jet cache')
        return gr
    def basis(grid,angles):
        ns=grid.maps[0].shape[-1];freq=np.rint(np.fft.fftfreq(ns)*ns).astype(int)
        return np.exp(3j*freq[:,None]*angles),np.exp(1j*angles),[rel.phy.angular(angles,k) for k in (0,1)]
    def du(grid,co,rb,tables):
        grid.angle,grid.turn,ang=tables
        v=grid.decode(co,1)[:,:,0]+np.einsum('ik,ukd->iud',rb[1]@c,ang[0],optimize=True)
        u=grid.decode(co,2)[:,:,0]+np.einsum('ik,ukd->iud',rb[0]@c,ang[1],optimize=True)
        return v,u
    result=[]
    for ig in indices:
        spec=specs[ig];gr=load_grid(spec)
        tab=basis(gr,np.arange(a.mean_sector)*2*np.pi/(3*a.mean_sector));old=basis(gr,gr.orig_u)
        priced=basis(gr,np.arange(a.price_sector)*2*np.pi/(3*a.price_sector));best=np.zeros(9);site=None;bad=[];bad_old=[];npositive=[0,0]
        for j,x,rb,co,E,G in gr.blocks:
            vv,uu=du(gr,co,rb,tab)
            ee=entry(vv,vv).mean(axis=1)[:,None];gg=entry(uu,uu).mean(axis=1)[:,None];ff=entry(vv,uu).mean(axis=1)[:,None]
            mean_angular2=rel.phy.angular(np.arange(a.mean_sector)*2*np.pi/(3*a.mean_sector),2)
            aa=gr.decode(co,3)[:,:,0]+np.einsum('ik,ukd->iud',rb[2]@c,tab[2][0],optimize=True)
            bb=gr.decode(co,4)[:,:,0]+np.einsum('ik,ukd->iud',rb[1]@c,tab[2][1],optimize=True)
            dd=gr.decode(co,5)[:,:,0]+np.einsum('ik,ukd->iud',rb[0]@c,mean_angular2,optimize=True)
            avg=lambda arr: arr.mean(axis=1)[:,None]
            ep=2*avg(entry(vv,aa));fp=avg(entry(aa,uu)+entry(vv,bb));gp=2*avg(entry(uu,bb))
            gpp=2*avg(entry(bb,bb)-entry(aa,dd))
            E0=ee-ff**2/gg;E0p=ep-2*ff*fp/gg+ff**2*gp/gg**2
            Kg=((E0p*gp/E0+gp**2/gg-2*gpp)/(4*E0*gg))[:,0]
            normal=np.cross(vv,uu);area=np.linalg.norm(normal,axis=-1);normal/=area[...,None]
            ll=entry(aa,normal);mm=entry(bb,normal);hh=entry(dd,normal);Kx=(ll*hh-mm**2)/area**2
            for iz in np.where(Kg>.0001)[0]:
                neg=int(np.argmin(Kx[iz]));score=min(Kg[iz],-Kx[iz,neg])
                if score>.0001:
                    bad.append(dict(score=float(score),chart=int(j),x=float(x[iz]),u_over_2pi=str(__import__('fractions').Fraction(neg,3*a.mean_sector)),
                                    Kg=float(Kg[iz]),actual_K=float(Kx[iz,neg]),meridian_min=float(ll[iz].min()),meridian_max=float(ll[iz].max())))
            tr=2*np.pi*np.arange(2*len(F.original.reference[0].ks)+3)/(2*len(F.original.reference[0].ks)+3)
            yz=F.original._jets(j,x,tr,0.,F.original.reference,False)
            _,V0,U0,A0,M0,H0=np.moveaxis(yz,-2,0)
            e1=2*avg(entry(V0,A0));g1=2*avg(entry(U0,M0));g2=2*avg(entry(M0,M0)-entry(A0,H0))
            k53=((e1*g1/E+g1**2/G-2*g2)/(4*E*G))[:,0]
            npositive[0]+=int((k53>.0001).sum());npositive[1]+=int((Kg>.0001).sum())
            for iz in np.where(k53>.0001)[0]:
                neg=int(np.argmin(Kx[iz]));score=min(k53[iz],-Kx[iz,neg])
                if score>.0001:
                    bad_old.append(dict(score=float(score),chart=int(j),x=float(x[iz]),u_over_2pi=str(__import__('fractions').Fraction(neg,3*a.mean_sector)),
                                        Kg=float(k53[iz]),actual_K=float(Kx[iz,neg]),meridian_min=float(ll[iz].min()),meridian_max=float(ll[iz].max())))
            diff_e=ee/E-1;diff_g=gg/G-1;diff_f=ff/np.sqrt(E*G)
            md=(abs((diff_e+diff_g)/2)+np.hypot((diff_e-diff_g)/2,diff_f)).max()
            v,u=du(gr,co,rb,old)
            old_fixed=relative(v,u,E,np.zeros_like(E),G).max();old_new=relative(v,u,ee,ff,gg).max()
            vv,uu=du(gr,co,rb,priced)
            dense_fixed=relative(vv,uu,E,np.zeros_like(E),G).max();p=relative(vv,uu,ee,ff,gg)
            ii,kk=np.unravel_index(p.argmax(),p.shape);new_peak=p[ii,kk]
            if new_peak>best[3]:site=[j,float(x[ii]),int(kk)]
            best=np.maximum(best,[old_fixed,old_new,dense_fixed,new_peak,md,abs(diff_f).max(),abs(diff_e).max(),abs(diff_g).max(),np.max(Kg)])
        gr.drop();cache.trim()
        row=dict(grid=spec,matched_fixed=best[0],matched_frozen_mean=best[1],dense_fixed=best[2],dense_frozen_mean=best[3],
                 target_difference=best[4],normalized_mixed=best[5],normalized_E_drift=best[6],normalized_G_drift=best[7],target_Kmax=best[8],site=site,
                 incompatible_rows=len(bad),strongest=sorted(bad,key=lambda z:-z['score'])[:3],
                 positive_counts=npositive,old_incompatible_rows=len(bad_old),old_examples=[max([z for z in bad_old if z['chart']==j],default=None,key=lambda z:z['score']) for j in (4,5,0,1)],
                 old_radial_masks={str(j):[z['x'] for z in bad_old if z['chart']==j] for j in (4,5,0,1)})
        result.append(row);print(json.dumps(row),flush=True);del gr;cache.trim()
    out=dict(field=digest,baseline=F.metric_id,frozen_map=wid,sector_mean=a.mean_sector,sector_score=a.price_sector,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),rows=result)
    a.out.write_text(json.dumps(out)+'\n')


if __name__=='__main__':main()
