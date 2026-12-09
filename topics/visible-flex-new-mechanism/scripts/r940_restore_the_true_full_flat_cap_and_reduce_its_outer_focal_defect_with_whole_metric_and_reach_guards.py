"""Restore the selected full flat-cap weld and pay its actual focal deficit in the complete outer annulus."""
import sys,json
from pathlib import Path
import numpy as np
from r940_sew_a_complete_developable_polar_disk_to_the_actual_185_step_sphere_using_only_jets_from_one_side import Actual,Grid,FreeWorld,measurements,open_knots,monotone

def correct(A,g,fine,cfg,args,out,newgrid):
    from r940_release_the_actual_elliptic_polar_height_and_jointly_correct_both_grids_of_the_frozen_complete_metric import Collection,samples
    from r940_move_the_full_elliptic_annulus_and_its_two_material_shears_at_one_fixed_curvature_and_flux_screened_metric import metrics
    from scipy.optimize import linprog
    seam,kx,kz,width,ten=args
    k=np.sort(np.r_[open_knots(3,18),1-np.array([.14,.10,.07,.045,.028,.017,.010,.005,.002]) / seam])
    kc=open_knots(3,20);nx=len(kc)-10
    free=np.flatnonzero(np.tile(np.repeat(kc[np.arange(3,len(kc)-7)+4]<=seam,4),2))
    p=np.zeros(2*nx*4)
    def base(grid):
        grid.prepare(seam,(1-seam)*.40);grid.form(kx,kz)
        return FreeWorld(grid,grid.field(width,ten),seam,k)
    G=Collection([base(g),base(fine)]);z=np.zeros(len(G.sets[0].cols))
    def price(zz,pp):
        w=G.world(zz);return w,measurements(w,G.s,G.u,A.C,A.c,kc,pp,A.A)
    w,v=price(z,p);h=1e-6;done=0;keep=[set() for _ in range(6)];trust=1.;history=[]
    eps0=v[:,:2].max()
    def merit(h):return max(h[:2])+8*max(0.,max(h[2:4])-.988)
    def witness():
        hi=v.max(0);return [[float(G.s[np.argmax(v[:,j])]),float(G.u[np.argmax(v[:,j])])] for j in range(6)]
    def save(a):
        peak=[v[i:j].max(0).tolist() for i,j in zip(G.cuts,G.cuts[1:])]
        row=dict(steps=done,factor=a,peaks=peak,material_factors=monotone(kc,p,A.C.vs),witness=witness())
        print('NEW_FREE_ANNULUS_WITH_EXACT_PLANAR_METRIC',json.dumps(row),flush=True);history.append(row)
        np.savez_compressed(out/'remaining-annulus-physical-controls-and-third-material-chart.npz',world=z,material=p,world_knots=k,material_knots=kc)
        (out/'annulus-steps.json').write_text(json.dumps(history))
    save(0.)
    for it in range(cfg['iterations']):
        active=samples(v,G,keep);items=np.unique(np.concatenate(active));ss=G.s[items];uu=G.u[items]
        ids=[np.searchsorted(items,a) for a in active]
        def select(val):return np.concatenate([val[m,j] for j,m in enumerate(ids)])
        w0=w[items];old=select(v[items]);cols=[]
        for axis,col in G.directions(items):
            q=w0.copy();q[:,:,axis]+=h*col
            cols.append((select(measurements(q,ss,uu,A.C,A.c,kc,p,A.A))-old)/h)
        for j in free:
            q=p.copy();q[j]+=h;nv=v[items].copy()
            nv[:,:2]=metrics(w0,ss,uu,A.C,A.c,kc,q);cols.append((select(nv)-old)/h)
        jac=np.stack(cols,1);m=len(active[0])+len(active[1])
        mf=len(active[2])+len(active[3]);rest=len(old)-m-mf
        rows=np.c_[jac,np.r_[-np.ones(m),np.zeros(mf+rest)],np.r_[np.zeros(m),-np.ones(mf),np.zeros(rest)]]
        rhs=-old+np.r_[np.zeros(m+mf),np.full(len(active[4]),.9995),np.full(len(active[5]),-.025)]
        step=np.r_[np.full(len(z),.024),np.where(free<len(p)//2,.025,.009)]*trust
        lp=linprog(np.r_[np.zeros(len(step)),1.,8.],A_ub=rows,b_ub=rhs,bounds=[(-d,d) for d in step]+[(0,max(.42,eps0+.04)),(.988,None)],method='highs')
        if not lp.success:
            print('NO_ACCEPTED_LINEAR_PROPOSAL',lp.message,flush=True);break
        dp=np.zeros_like(p);dp[free]=lp.x[len(z):-2];accepted=False;prior=v.max(0);initial=merit(prior)
        for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125):
            zz=z+a*lp.x[:len(z)];pp=p+a*dp
            if min(monotone(kc,pp,A.C.vs))<=.1:continue
            nw,nv=price(zz,pp);hi=nv.max(0)
            if merit(hi)<initial-1e-7 and max(hi[2:4])<=max(.991,max(prior[2:4])+.0002) and max(hi[:2])<max(.42,eps0+.04) and hi[4]<=.9995 and hi[5]<=-.025:
                z,p,w,v=zz,pp,nw,nv;done+=1;accepted=True;save(a);trust=min(1.,1.15*trust);break
            for j in range(6):keep[j].update(map(int,np.argpartition(nv[:,j],-6)[-6:]))
        if not accepted:
            trust*=.5
            if trust<.008:break
    del G,w,v
    import gc
    gc.collect()
    last=newgrid(219,188,.183);f=base(last)
    final=measurements(f.world(z),f.s,f.u,A.C,A.c,kc,p,A.A).max(0)
    print('INDEPENDENT_FINAL_EXACT_POLAR_DISK',final.tolist(),flush=True)
    (out/'independent-final.json').write_text(json.dumps(final.tolist()))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());sd,wd,td,cd=[np.load(x) for x in sys.argv[2:6]]
    priced=json.loads(Path(sys.argv[6]).read_text());out=Path(sys.argv[7]);out.mkdir(parents=True,exist_ok=True)
    row=next(s for s in priced['per_seam'] if s[0]==.95);params=row[:5]
    if params!=[.95,-1.6,-1.6,.32,.035]:raise ValueError('full-flat donor selection mismatch')
    A=Actual(sd,wd,td,cd)
    def newgrid(nr,nu,offset):
        focus=.95+np.arange(-79,33)*.05/32
        rad=np.unique(np.r_[np.arange(21)/20,(np.arange(nr)+offset)/nr,focus])
        return Grid(A,rad,(np.arange(nu)+.461*offset)*2*np.pi/nu)
    g=newgrid(84,96,.721);fine=newgrid(147,142,.239)
    correct(A,g,fine,cfg,params,out,newgrid)
if __name__=='__main__':main()
