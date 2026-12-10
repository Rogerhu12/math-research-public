"""Insert actual spatial degrees around the detected internal focus and refit the complete disk."""
from pathlib import Path
import hashlib,json,numpy as np,sys
import r940_rebuild_the_regular_pole_lid_on_one_turn_adapted_grid_with_all_interior_knots_active as one
import r940_release_the_signed_radial_density_of_the_full_disk_using_the_018_true_rim_and_all_preserved_layers as core
import r940_check_the_six_literal_derivatives_from_the_exact_arc_across_two_developments_to_the_whole_physical_lid as lift

def refine(z,cfg):
    yr=z["radial0"];ar=z["angular0"]
    b=core.SavedLayer((yr,ar),len(yr)-1,len(ar)-1)
    p=z["level0"];b.coef=p[cfg["order"]+2:]
    assert len(b.coef)==sum(b.sizes)
    # Knot insertion changes only the available physical directions, not the incoming shape.
    y=np.unique(np.r_[yr,cfg["new_y"]]);a=np.unique(np.r_[ar,cfg["new_a"]])
    new=core.SavedLayer((y,a),len(y)-1,len(a)-1)
    py=core.samples(y,[.11,.29,.54,.72,.91],False)
    pa=core.samples(a,[.02,.31,.56,.83],True)
    L=np.linalg.pinv(new.rad(py))@b.rad(py)
    T=[]
    for i,d in enumerate(np.split(b.coef,np.cumsum(b.sizes)[:2])):
        R=np.linalg.pinv(new.ang[i](pa))@b.ang[i](pa)
        t=d.reshape(b.rad.c.shape[1],-1)
        T.append((L@t@R.T).ravel())
    new.coef=np.concatenate(T)
    py=core.samples(y,[.213,.678],False)
    pa=core.samples(a,[.041,.594],True)
    jets=new.jets(new.ops(py,pa))-b.jets(b.ops(py,pa))
    core.out(insert_max=np.max(abs(jets),axis=(1,2)).tolist(),unknowns=len(new.coef))
    return new

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    assert hashlib.sha256(Path(cfg['input']).read_bytes()).hexdigest()==cfg['sha']
    raw=np.load(cfg['input'],allow_pickle=False)
    z=dict(raw)
    J=float(z['J']);q=float(z['Jp'])
    X,E,V,N=np.split(z['spatial'],4,axis=1)
    k,m=z['field'].T
    c,sym,xp=core.entry(np.column_stack([k/J,m/J**2,X,E,V,-N]))
    b=refine(z,cfg)
    nu=cfg['order']+2
    x=np.r_[z['level0'][:nu],b.coef]
    old=dict(weights=z["weights"],level2=x)
    rho=one.Constrained(J,q,cfg,old)
    records=[];my=cfg['miss_y'];ma=cfg['miss_a']
    for j,stage in enumerate(cfg['schedule']):
        cfg.update(stage)
        off=cfg['offset']
        y=np.unique(np.r_[b.r[1:-1],core.samples(b.r,off,False),my])
        a=np.unique(np.r_[b.a,core.samples(b.a,off,True),ma])
        obj=one.Coupled(cfg,rho,c,[b],y,a)
        core.out(stage=j,start=obj.eval(x,detail=True))
        x,hist=core.solve(obj,x,cfg["iterations"],cfg["eta"])
        train=obj.eval(x,detail=True);del obj
        z.update(level0=x,weights=np.array(train["weights"]),radial0=b.r,angular0=b.a,history=np.array(hist))
        fn=dest/f'inserted-real-meridian-{j}.npz'
        np.savez_compressed(fn,**z)
        core.out(stage=j,sha=hashlib.sha256(fn.read_bytes()).hexdigest())
        cfg["new_grid"]=[len(b.r)-1,len(b.a)-1]
        _,L,evaluate=lift.disk(z,cfg)
        off=(np.arange(cfg["verify"])+.391)/cfg["verify"]
        yt=np.unique(np.r_[b.r[1:],core.samples(b.r,off,False),my])
        at=np.unique(np.r_[b.a,core.samples(b.a,off,True),ma])
        tests=[]
        for ys in np.array_split(yt,1+len(yt)//30):
            jets,w=evaluate(ys,at)
            rec=lift.inspect(jets,ys,at,L,w,cfg)
            tests.append(rec)
        ind=lift.merge(tests)
        for key in ("spec","radius","focal"):
            _,Y,A=ind[key]
            if Y<1:my.append(Y)
            ma.append(A)
        result=dict(level=j,train=train,independent=ind)
        core.out(**result);records.append(result)
        (dest/'inserted-meridian-checks.json').write_text(json.dumps(records,indent=2))
if __name__=='__main__':main()
