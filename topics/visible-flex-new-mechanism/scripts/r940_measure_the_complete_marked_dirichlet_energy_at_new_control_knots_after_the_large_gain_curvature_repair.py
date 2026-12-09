"""Price actual marked energies on the selected complete world, reusing previous exact knot integrals."""
from directed_energy_pairs import *
from supported_world_step import receiver

def main():
    ctx.prec=175;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);read=lambda n:np.load(p/n)
    f,base,K,frame,j,seed=receiver(read)
    old=json.loads((p/'strict_parent_and_changed_harmonic_class_energy_and_full_hodge_comparison_on_the_actual_physical_update.json').read_text())
    ref=next(k for k in old['matrices'] if k.startswith('reference_'))
    rid=int(ref.split('_')[1]);known={k:list(map(arb,v)) for k,v in old['matrices'].items()}
    saved={v[1]:known[k] for k,v in old['physical_control_hashes'].items()}
    grid=(35,41);bst=Basis(points(grid),*SH,1)
    ids=np.unique(np.r_[np.arange(0,len(K),6),140,rid,len(K)-1]);hm=np.stack([fit(K[i],grid,bst) for i in ids])
    tr=fit(base[rid],grid,bst);pair=max(((i,j) for i in range(len(ids)) for j in range(i)),key=lambda z:eigvalsh(hm[z[0]],hm[z[1]])[-1])
    fr=max(range(len(ids)),key=lambda i:max(eigvalsh(tr,hm[i])[-1],eigvalsh(hm[i],tr)[-1]))
    sel=sorted(set(map(int,[0,140,ids[pair[0]],ids[pair[1]],ids[fr]])))
    keys={i:hashlib.sha256(K[i].astype('<i8').tobytes()).hexdigest() for i in sel}
    new=[i for i in sel if keys[i] not in saved];counts=[]
    if new:
        bounds,counts=integrate([K[i] for i in new],o)
        for i,b in zip(new,bounds):saved[keys[i]]=b
    M={i:saved[keys[i]] for i in sel};u,v=ratio(M[140],M[0],(11,12))
    before=arb(old['directed_comparison']['changed']['class_140_over_0'][0])
    out=[];target=[]
    for k,i in enumerate(sel):
        for j in sel[:k]:
            lo,hi=distance(M[i],M[j]);out.append([i,j,str(lo),str(hi),str(((lo-1)/(lo+1)).lower())])
        lo,hi=distance(M[i],known[ref]);z=lo*lo;target.append([i,str(lo),str(hi),str(((z-1)/(z+1)).lower())])
    print('specific physical seed, class ratio and strict gain over previous exact enclosure',seed,str(u),str(v),str((before-v).lower()),flush=True)
    print('new comparative whole-surface class obstruction',max(out,key=lambda z:float(arb(z[-1]).mid())),flush=True)
    report(o,'strict_harmonic_energy_comparison_on_the_actual_post_focal_spectral_world.json',
           dict(seed=seed,selected=int(frame['selected']),class_interval=[str(u),str(v)],strict_gain=str((before-v).lower()),
                physical_hashes=keys,integrated=new,counts=counts,H={i:list(map(str,x)) for i,x in M.items()},
                all_pairs=out,against_frozen_reference=target))
if __name__=='__main__':main()
