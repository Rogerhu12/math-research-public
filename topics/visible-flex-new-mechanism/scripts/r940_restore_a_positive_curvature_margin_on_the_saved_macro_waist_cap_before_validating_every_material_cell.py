"""Choose a genuine feasible cap on the already fixed 0.15 waist by damping only the saved clamped interior field."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from r940_move_both_entire_caps_on_the_macro_preserving_convex_space_waist_using_actual_principal_curvature_rows import World,Waist,Cap,ROLL
from r940_exchange_true_radial_seams_and_angular_extrema_of_the_last_27_step_macro_waist_cap_against_its_unchanged_physical_metric import Exchange,fill
def run(root,out):
    out.mkdir(exist_ok=True);f,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz');d,=root.rglob('actual-cap-015-geometry-return.npz')
    if hashlib.sha256(d.read_bytes()).hexdigest()!='b88268e44deb3fd3fd8a1769a2f1d05c7f290aff13d55da2144502e7cc4a877e':raise ValueError('different 27th contained world')
    sv=np.load(d);initial=sv['world'];ns,mm=int(sv['ns']),int(sv['mm']);w=World(f);waist=Waist(w)
    # Exact convex cap combinations preserve the entire actual waist 2-jet.
    candidates=[(k/16)*initial for k in range(16)]
    bank=Cap(w,waist,np.unique(np.r_[np.arange(512)/512,(np.arange(239)+.193)/239,np.arange(ns)/ns,1-1.2e-7]),2*np.pi*(np.arange(239)+.391)/239,.15,ns,mm)
    outrows=[];admissible=[]
    for k,x in enumerate(candidates):
        p,seeds=fill(bank,w,x);outrows.append((k,p));print('INTERIOR COEFFICIENT RAY',k,json.dumps(p),flush=True)
        if p['focal']<.945 and p['support']>.30:admissible.append((p['peak'],k))
    if not admissible:
        k=min(outrows,key=lambda z:z[1]['focal'])[0];admissible=[(outrows[k][1]['peak'],k)]
    ex=Exchange(w,waist,ns,mm);chosen=None
    for _,k in sorted(admissible):
        x=candidates[k];p,seeds=fill(bank,w,x);refined=ex.refine(seeds,x)
        mmx=max([p['focal']]+[v for i,y,u,v in refined if i<2]);p['refined_focal']=mmx
        if mmx<.954 and p['support']>.30:chosen=(k,p);break
    if chosen is None:chosen=(admissible[0][1],outrows[admissible[0][1]][1])
    k,p=chosen;x=candidates[k];h=Cap(w,waist,np.r_[0.,(np.arange(207)+.631)/207,1-1.3e-7],2*np.pi*(np.arange(347)+.729)/347,.15,ns,mm);held=h.audit(x,True)
    file=out/'actual-015-closed-cap-with-geometric-margin.npz';np.savez_compressed(file,world=x,t=.15,ns=ns,mm=mm,waist=sv['waist'],coefficient_scale=k/16)
    result=dict(parent='b88268e44deb3fd3fd8a1769a2f1d05c7f290aff13d55da2144502e7cc4a877e',scale=k/16,chosen=p,held=held,sweep=outrows,sha=hashlib.sha256(file.read_bytes()).hexdigest())
    (out/'actual-015-coefficient-ray-with-focal-margin.json').write_text(json.dumps(result,separators=(',',':')))
    print('ACTUAL SEPARATE GEOMETRY MARGIN CAP',json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
