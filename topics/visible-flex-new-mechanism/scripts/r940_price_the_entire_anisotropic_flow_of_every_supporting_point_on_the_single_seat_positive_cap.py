"""Verify the anisotropic normal-flow margin of every supporting element on the visible spherical disk."""
from pathlib import Path
import math,json,sys,hashlib
import numpy as np
from flint import arb,ctx
from r940_enclose_a_single_periodic_five_jet_rim_and_the_entire_binormal_caustic_of_its_rolling_centers import ex,hu,angle,bins
from r940_certify_every_local_and_separated_rolling_contact_of_the_periodic_single_seat_rim import bounds,dotbox,group
ctx.prec=130
def ar(v):return hu(ex(v[0]),ex(v[1]))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    z=np.load(f);Y=z['Y'];N=z['N'];nr=len(Y)
    groups=group(Y,nr//cfg['rolling_groups'])
    centers=Y[::nr//1024];ng=len(groups);az_bins=cfg['normal_angle_bins']
    floor=np.full(az_bins,np.inf)
    for i in range(nr):
        for j in bins(angle(ar(N[i,0]),ar(N[i,1])),az_bins):floor[j]=min(floor[j],N[i,2,0])
    assert np.isfinite(floor).all()
    r0,tau,sh,q,delta,r,gamma,cusp=map(ex,[cfg[k] for k in ['base_radius','tau','shift','q','delta','reach','gamma','cusp_loss']])
    donor=list(map(ex,cfg['donor']))
    assert q<0 and r0>r
    # Directed fixed constants and a forward-rounding pad for the bounded vector operations below.
    eta=float((1025*arb(-40).exp()).upper())+1e-14;cut=cfg['hard_nz_upper'];tol=1e-12
    rseed=float((r0-r).lower())-tol;tc=40*float(tau)+tol;soft_pad=float((tau*arb(1025).log()).upper())+tol
    cLo=float(cusp.upper())+tol;sh0=float(sh);q0=float(q);gg=float(gamma)
    NA=cfg['na'];NB=cfg['nb'];bounds_checked=[];remain=[];worst=[]
    pairs=np.array([(i,j) for i in range(NA) for j in range(NB)],int);small=np.inf
    for depth in range(cfg['depth']+1):
        if not len(pairs):break
        na,nb=NA*2**depth,NB*2**depth
        phitab=[];bettab=[]
        for j in np.unique(pairs[:,0]):
            nn=hu(2*arb.pi()*int(j)/na,2*arb.pi()*(int(j)+1)/na)
            az=list(bins(nn,az_bins));phitab.append((j,(nn.cos(),nn.sin(),min(floor[k] for k in az))))
        for j in np.unique(pairs[:,1]):
            v=hu(arb.pi()*(arb(int(j))/nb-arb(1)/2),arb.pi()*(arb(int(j)+1)/nb-arb(1)/2))
            bettab.append((j,(v.cos(),v.sin())))
        phitab=dict(phitab);bettab=dict(bettab);todo=[];skip=0;passed=0
        for ia,ib in pairs:
            co,si,fb=phitab[ia];cb,sb=bettab[ib]
            if float(sb.upper())+tol<fb:skip+=1;continue
            nn=bounds([cb*co,cb*si,sb]);an=nn.copy();an[2]*=gg;an[2,0]-=tol;an[2,1]+=tol
            nr2=dotbox(nn,an);radlo=rseed*max(gg-tol,nr2[0])-tol
            Hg=dotbox(groups,nn);Cc=dotbox(centers,nn);ac=Cc[:,0].max();AH=Hg[:,1].max()
            Z=[ar(v) for v in nn];de=sum((d*d*x*x for d,x in zip(donor[1:],Z)),arb(0))
            # A spherical direction has norm one, hence the ellipsoid gauge is at least its shortest semiaxis.
            dg=hu(max(min(donor[1:])**2,de.lower()),max(min(donor[1:])**2,de.upper())).sqrt()
            hd=donor[0]*Z[2]+dg;YX=[v*d*d/dg for v,d in zip(Z,donor[1:])];YX[2]+=donor[0]
            hdlo,hdhi=[float(v) for v in [hd.lower(),hd.upper()]];hdlo-=tol;hdhi+=tol
            thermal_floor=max(ac,hdlo)
            HBlo=thermal_floor+sh0*(nn[2,0]+q0)-tol
            HBhi=max(Cc[:,1].max(),hdhi)+soft_pad+sh0*(nn[2,1]+q0)+tol
            HA_active=nn[2,0]<=cut and HBlo-AH<=float(delta)+tol
            HB_active=ac-HBhi<=float(delta)+tol
            lows=[]
            if HA_active:
                ok=Hg[:,1]>=ac-tol
                lows.append(dotbox(groups[ok],an)[:,0].min())
            if HB_active:
                ok=Cc[:,1]>=thermal_floor-tc; candidates=[]
                if np.any(ok):candidates.append(dotbox(centers[ok],an)[:,0].min())
                if hdhi>=thermal_floor-tc:candidates.append(dotbox(bounds(YX),an)[0])
                assert candidates
                trans=sh0*(gg*nn[2,0]+q0*min(1+tol,nr2[1]))-tol
                lows.append(min(candidates)-3*eta+trans)
            assert lows
            margin=min(lows)+radlo-cLo-tol
            if margin>0:small=min(small,margin);passed+=1
            else:
                todo.append([ia,ib])
                if depth==cfg['depth'] and len(worst)<12:worst.append([int(ia),int(ib),float(margin)])
        bounds_checked.append([depth,len(pairs),skip,passed,len(todo)])
        if not todo:remain=[];break
        remain=todo;pairs=(np.array(todo)[:,None,:]*2+np.array([[[0,0],[0,1],[1,0],[1,1]]])).reshape(-1,2)
    ans=dict(levels=bounds_checked,unresolved=len(remain),positive_min=small,first=worst)
    f=out/'remaining-spherical-flow-addresses-of-the-single-seat-cap.npz';np.savez_compressed(f,remainder=np.array(remain),input=cfg['sha'])
    ans['member']=hashlib.sha256(f.read_bytes()).hexdigest();(out/'all-supporting-elements-on-the-visible-normal-disk.json').write_text(json.dumps(ans));print(json.dumps(ans),flush=True)
if __name__=='__main__':main()
