"""Price the actual period-improving 80/256 physical step, independent of all subsequent ambient conformal changes."""
from directed_energy_pairs import *
from supported_world_step import receiver

def main():
    ctx.prec=177;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);read=lambda n:np.load(p/n)
    f,base,parent,_,_,_=receiver(read)
    u=read('feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')
    ids=np.flatnonzero(u['tested_steps']==80)
    if len(ids)!=1:raise ArithmeticError('physical gain')
    j=int(ids[0]);K=parent+(u['gains'][j,:,None,None,None]*u['unit_control_update']+128)//256
    old=json.loads((p/'strict_harmonic_energy_comparison_on_the_actual_post_focal_spectral_world.json').read_text())
    history=json.loads((p/'strict_parent_and_changed_harmonic_class_energy_and_full_hodge_comparison_on_the_actual_physical_update.json').read_text())
    ref=next(k for k in history['matrices'] if k.startswith('reference_'));R=list(map(arb,history['matrices'][ref]))
    coarse=(33,39);B=Basis(points(coarse),*SH,1)
    inds=np.unique(np.r_[0,140,np.arange(0,len(K),4),len(K)-1])
    H=np.stack([fit(K[i],coarse,B) for i in inds])
    pmax=max(((i,k) for i in range(len(inds)) for k in range(i)),key=lambda x:eigvalsh(H[x[0]],H[x[1]])[-1])
    rnum=fit(base[int(ref.split('_')[1])],coarse,B);jmax=max(range(len(inds)),key=lambda i:max(eigvalsh(H[i],rnum)[-1],eigvalsh(rnum,H[i])[-1]))
    chosen=sorted(set(map(int,[0,140,inds[pmax[0]],inds[pmax[1]],inds[jmax]])))
    dig={i:hashlib.sha256(K[i].astype('<i8').tobytes()).hexdigest() for i in chosen}
    known={v:list(map(arb,old['H'][k])) for k,v in old['physical_hashes'].items()}
    fresh=[i for i in chosen if dig[i] not in known];M,counts=integrate([K[i] for i in fresh],o)
    for i,b in zip(fresh,M):known[dig[i]]=b
    MM={i:known[dig[i]] for i in chosen};low,hi=ratio(MM[140],MM[0],(11,12));oldlow=arb(old['class_interval'][0])
    pair=[];target=[]
    for m,i in enumerate(chosen):
        for k in chosen[:m]:
            l,h=distance(MM[i],MM[k]);pair.append([i,k,str(l),str(h),str(((l-1)/(l+1)).lower())])
        l,h=distance(MM[i],R);target.append([i,str(l),str(h),str(((l*l-1)/(l*l+1)).lower())])
    cmin=((low-1)/(low+1)).lower();gain=(oldlow-hi).lower()
    print('directed new bounded physical energy progress before and after every conformal correction',
          str(low),str(hi),str(gain),str(cmin),max(target,key=lambda a:float(arb(a[-1]).mid())),counts,flush=True)
    report(o,'directed_full_torus_marked_energy_after_the_nonzero_eighty_over_256_world_correction_and_its_entire_conformal_orbit.json',
           dict(index=j,physical_hashes=dig,counts=counts,H={i:list(map(str,b)) for i,b in MM.items()},
                class_interval=[str(low),str(hi)],gain=str(gain),any_registration_lower=str(cmin),pair=pair,reference=target))
if __name__=='__main__':main()
