"""Full R945 physical continuation, three fixed-input refinements and true meshes."""
import argparse
import json
import os
from pathlib import Path

import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
from scipy.spatial import cKDTree

import r945_signed_return_and_moving_island_geometry as src
from r945_signed_return_and_moving_island_geometry import AlignedGeometry
from r945_true_cartesian_island_and_free_shoulders import Finite,Grid,scalar
from r945_complete_closed_sphere_mesh_and_normal_pairs import (Layout,balls,whole,metrics,norm,
                six,unit,periods,write,meshfile,diskref)
from r945_true_island_frontier_turns_and_material_routes import ports,routes,positive_stations

LEVELS=[
[14,64,10,3,3,6,2,2,6,8,9,20,12,14],
[22,104,17,4,5,9,3,3,9,12,17,32,20,22],
[32,152,26,5,8,12,4,4,13,16,34,48,30,32]]
MODES=("standard-forward","standard-reverse","enriched-forward","enriched-reverse")


def dot(a,b):return np.sum(a*b,axis=-1)


def true_original(grid):
    c=[]
    for s in grid.s:
        i,k=grid.sf.addr(s)
        if i in (0,4):
            x=abs(k-src.SE)
            t=src.theta0(x,1 if i==0 else -1,der=True)
            c.append(-t)
        elif i in (2,6):c.append(0.)
        else:
            q=k if i in (1,5) else src.END.length-k
            c.append(-src.END.speed(q))
    d=np.asarray([grid.sf.g.rad(v)[0] for v in grid.u])
    H=1-np.asarray(c)[:,None]*d
    one=np.ones_like(H);zero=np.zeros_like(H)
    target=np.stack((H*H,zero,one),-1)
    return np.broadcast_to(target,(2,*target.shape))


def refweights(grid):
    target=true_original(grid)
    return np.stack((target[...,0],np.sqrt(target[...,0]),target[...,2]),-1)


def form(d):return np.stack((dot(d[...,0,:],d[...,0,:]),dot(d[...,0,:],d[...,1,:]),dot(d[...,1,:],d[...,1,:])),-1)


def gram_lsmr(grid,C,F,weight,iters):
    shape=grid.shape
    X,Y=F[...,1,:],F[...,2,:]
    def mv(v):
        q=grid.correction(v.reshape(shape),first=True)
        x,y=q[...,1,:],q[...,2,:]
        return (np.stack((2*dot(X,x),dot(x,Y)+dot(X,y),2*dot(Y,y)),-1)/weight).ravel()
    def rm(v):
        r=v.reshape(weight.shape)/weight
        return grid.adjoint(2*r[...,0,None]*X+r[...,1,None]*Y,
                            r[...,1,None]*X+2*r[...,2,None]*Y).ravel()
    residual=(form(F[...,1:3,:])-true_original(grid))/weight
    operator=LinearOperator((residual.size,C.size),matvec=mv,rmatvec=rm,dtype=float)
    ans=lsmr(operator,-residual.ravel(),damp=.019,atol=1e-10,btol=1e-10,maxiter=iters)
    return ans[0].reshape(shape),[int(ans[1]),int(ans[2]),float(ans[3])]


def fixed_cloud(sf,layout):
    s=layout.s
    fm=sf.center(s,np.zeros_like(s))
    ref=sf.sec(s)
    # Plane-disk interior material marks lie on vertical material columns.
    q=sf.sec(s);d=sf.g.dL
    xy=q[:,:2]+d*q[:,2:4]
    x=(1-layout.vert)*xy[layout.bot,None,0]+layout.vert*xy[layout.top,None,0]
    z=(1-layout.vert)*xy[layout.bot,None,1]+layout.vert*xy[layout.top,None,1]
    by=[fm[...,0,:]];bn=[six(fm)[2]]
    for sg in (-1,1):
        cf=sf.cap(scalar(x.ravel(),1),scalar(z.ravel(),2),sg)
        by.append(cf[...,0,:]);bn.append(-sg*six(cf)[2])
    return np.concatenate(by),np.concatenate(bn)


def candidate_pairs(F,fixed,nmax):
    p=F[...,0,:].reshape(-1,3);n=six(F)[2]
    n[0]*=-1
    n=n.reshape(-1,3)
    q=np.concatenate((p,fixed[0]));m=np.concatenate((n,fixed[1]))
    tree=cKDTree(q);out=[]
    # Remove copied seam locations from the fitting set only. The closed
    # topological mesh supplies the independent complete all-pair readout.
    for sg in (-1,1):
        cc=q+1.*sg*m
        dd,j=tree.query(cc,k=min(8,len(q)))
        sep=norm(q[j]-q[:,None])
        good=(sep>.03)&(j!=np.arange(len(q))[:,None])
        dd=np.where(good,dd,1e9)
        k=np.argmin(dd,axis=1);i=np.arange(len(q))
        take=np.argsort(dd[i,k])[:nmax]
        out.append((sg,take,j[take,k[take]]))
    dd,j=cKDTree(q-1.*m).query(q+1.*m,k=min(8,len(q)))
    good=(norm(q[j]-q[:,None])>.03)&(j!=np.arange(len(q))[:,None])
    dd=np.where(good,dd,1e9);k=np.argmin(dd,axis=1);i=np.arange(len(q));take=np.argsort(dd[i,k])[:nmax]
    out.append((0,take,j[take,k[take]]))
    return out


def objective(F,target,weight,active,fixed):
    raw=(form(F[...,1:3,:])-target)/weight
    g,k,n,area=six(F);n[0]*=-1
    p=np.concatenate((F[...,0,:].reshape(-1,3),fixed[0]))
    n=np.concatenate((n.reshape(-1,3),fixed[1]))
    rows=[raw.ravel()/np.sqrt(raw.size),
          .025*np.maximum(abs(k)-1.,0.).ravel()/np.sqrt(k.size)]
    for sign,i,j in active:
        d=norm(p[i]+1.*(n[i] if sign==0 else sign*n[i])-
               (p[j]-1.*n[j] if sign==0 else p[j]))
        rows.append(.18*np.maximum((2. if sign==0 else 1.)-d,0.)/np.sqrt(len(i)))
    return np.concatenate(rows)


def fit(grid,layout,initial,rounds,nd,seed):
    c=initial.copy();w=refweights(grid);target=true_original(grid);fixed=fixed_cloud(grid.sf,layout)
    rng=np.random.default_rng(seed);record=[]
    for k in range(rounds):
        F=grid.actual(c);active=candidate_pairs(F,fixed,4*nd)
        r=objective(F,target,w,active,fixed)
        allstep,ls=gram_lsmr(grid,c,F,w,24+3*nd) if k==0 else (None,None)
        vv=[]
        if allstep is not None and np.max(abs(allstep))>1e-10:
            vv.append(allstep/max(1.,np.max(abs(allstep))))
        # Directions cover all physical component blocks and both axial ends;
        # new independent dense directions at every round preserve all modes.
        while len(vv)<nd:
            v=rng.normal(size=c.shape)
            v/=np.maximum(1.,np.arange(1,c.shape[2]+1))[None,None,:,None,None]**.7
            v/=np.maximum(1.,np.arange(1,c.shape[3]+1))[None,None,None,:,None]**.6
            v/=max(1.,np.max(abs(v)));vv.append(v)
        jets=[grid.correction(v) for v in vv]
        cols=[(objective(F+2e-5*q,target,w,active,fixed)-r)/2e-5 for q in jets]
        mat=np.stack(cols,1);h=mat.T@mat
        y=np.linalg.solve(h+(.00004+np.trace(h)*2e-5/nd)*np.eye(nd),-mat.T@r)
        q=np.tensordot(y,jets,axes=1);v=np.tensordot(y,vv,axes=1)
        old=float(np.dot(r,r));best=old;step=0.
        for a in (1.,.5,.25,.125,.0625):
            z=objective(F+a*q,target,w,active,fixed);value=float(z@z)
            if value<best:best=value;step=a
        c+=step*v
        record.append(dict(round=k+1,before=old,after=best,step=step,all_coefficient_lsmr=ls,
                           selected_signed_pairs=sum(len(row[1]) for row in active)))
    return c,record


def relative(g,F,O):
    gram,k,n,ar,delta=metrics(F,O)
    i=np.unravel_index(np.argmax(gram),gram.shape);j=np.unravel_index(np.argmax(np.max(abs(k),axis=-1)),ar.shape)
    def addr(t):return [int(2*t[0]-1),float(g.s[t[1]]),float(g.u[t[2]])]
    tg=true_original(g)
    raw=(form(F[...,1:3,:])-tg)/np.stack((tg[...,0],np.sqrt(tg[...,0]),tg[...,2]),-1)
    true_eig=np.max(abs(np.linalg.eigvalsh(raw[...,[0,1,1,2]].reshape((*raw.shape[:-1],2,2)))),axis=-1)
    true_site=np.unravel_index(np.argmax(true_eig),true_eig.shape)
    return dict(true_original_relative_gram=float(true_eig[true_site]),true_gram_material_address=addr(true_site),
            max_relative_gram=float(gram[i]),max_abs_principal=float(np.max(abs(k))),
            min_relative_area=float(np.min(ar)),gram_material_address=addr(i),curvature_material_address=addr(j),
            normalized_gram_component_max=np.max(abs(delta),axis=(0,1,2)).tolist())


def seam(sf,g,F):
    # Express cap Cartesian six-jets in the same actual material(s,u) chart.
    # sf.references uses the finite original q,j,d and the derivative-complete
    # cap composition. Reconstruct the middle/cap extensions independently.
    s=g.s;S,U=np.meshgrid(s,[0.,src.L],indexing='ij')
    _,uj,q,d,p=sf.material(S,U)
    from r945_true_cartesian_island_and_free_shoulders import prod
    X=q[0]+prod(d,q[2]);Z=q[1]+prod(d,q[3])
    out={}
    for i,sg in enumerate((-1,1)):
        cm=sf.center(s,np.full_like(s,sg*src.B))
        # derivative in outward u has dy/du=sg.
        cm[...,2,:]*=sg;cm[...,4,:]*=sg
        cf=sf.cap(X[:,1],Z[:,1],sg)
        ends=[norm(F[i,:,0]-cm).max(axis=0),norm(F[i,:,-1]-cf).max(axis=0)]
        out[str(sg)]=np.array(ends).tolist()
    return out


def support_scan(sf,grid,F,xyz,names):
    upper=[]
    for i,s in enumerate(grid.s):
        block,k=sf.addr(s)
        if block!=0:continue
        loc=abs(k-src.SE)
        if src.SCUT[1]-1e-10<=loc<=src.SCUT[2]+1e-10:upper.append(i)
    ids=np.flatnonzero(grid.u<=src.U1+1e-10)
    subset=F[:,upper][:,:,ids,0,:].reshape(-1,3)
    worst=-np.inf;record={}
    count=0
    for a in np.linspace(-.09,.09,13):
        for b in np.linspace(-.09,.09,13):
            n=np.array([a,b,1.])
            h=xyz@n;p=subset@n
            i=int(np.argmax(h));j=int(np.argmax(p))
            excess=float(h[i]-p[j])
            if excess>worst:
                worst=excess;record=dict(a=float(a),b=float(b),whole_label=i,
                   whole_chart=str(names[i]),whole_position=xyz[i].tolist(),
                   paid_position=subset[j].tolist(),whole_support=float(h[i]),paid_support=float(p[j]))
            count+=1
    return dict(maximum_whole_over_paid=float(worst),worst_direction_and_points=record,
                directions=count,paid_sampled_marks=len(subset))


def scan(sf,layout,grid,C,quad,radius_max=1.):
    F=grid.actual(C);O=grid.reference
    p,n,p0,faces,names,regions=whole(sf,layout,F,O)
    r=relative(grid,F,O);bs={str(x):balls(p,n,x) for x in (.899,.987,radius_max)}
    a=cKDTree(p).query(p0)[0];b=cKDTree(p0).query(p)[0]
    far=int(np.argmax(a));farb=int(np.argmax(b))
    idx=np.argmin(p0[:,0]);pair=int(cKDTree(p).query(p0[idx])[1])
    vol=float(np.sum(dot(p[faces[:,0]],np.cross(p[faces[:,1]],p[faces[:,2]])))/6)
    stage=dict(**r,chart_count=len(regions),charts=regions,whole_normal_pairs=bs,
               held=float(max(a[far],b[farb])),old_to_new=float(a[far]),new_to_old=float(b[farb]),
               old_extreme_to_whole=float(norm(p0[idx]-p[pair])),old_extreme_nearest_chart=str(names[pair]),
               support_shift=float(np.min(p[:,0])-np.min(p0[:,0])),
               signed_mesh_volume=vol,vertices=len(p),faces=len(faces),
               D0_lower=30.10,D0_upper=33.20,grip_lower=2*(src.B+sf.g.pL))
    S,U=np.meshgrid(grid.s,grid.u,indexing="ij")
    from r945_true_cartesian_island_and_free_shoulders import scalar as jet
    wave_rows=[]
    actual_gram,actual_k,_,_,_=metrics(F,O)
    for j,i,unused,loc,gate,take in sf.wave_windows(jet(S,1),jet(U,2)):
        w=sf.waves[j,i]
        held=gate[...,0]>1-1e-10
        if not np.any(held):raise ValueError("physical output grid missed a paid hyperbolic wave core")
        wave_rows.append(dict(arm=j,component=i,angular_cells=w.ns-1,radial_steps=w.nu-1,
            max_cfl=w.max_cfl,min_characteristic_gap=w.min_gap,
            max_invariant_change=w.end_amplitude,cartesian_displacement=w.peak,
            held_material_marks=int(np.sum(held)),core_gram=float(np.max(actual_gram[:,held])),
            core_max_abs_principal=float(np.max(abs(actual_k[:,held])))))
    stage["true_hyperbolic_wave"]=wave_rows
    stage["actual_exposed_support"]=support_scan(sf,grid,F,p,names)
    sites=positive_stations(sf,grid.s)
    radmask=np.flatnonzero(grid.u<=src.U1+1e-10)
    paid,_,_,_,_=metrics(F[:,sites][:,:,radmask],O[:,sites][:,:,radmask])
    stage["positive_island_max_represented_gram"]=float(np.max(paid))
    stage["global_max_relative_gram"]=max(row[0] for row in regions.values())
    stage["global_true_or_represented_gram"]=max(stage["true_original_relative_gram"],stage["global_max_relative_gram"])
    stage["global_max_abs_principal"]=max(row[1] for row in regions.values())
    route=routes(sf,grid,F,quad)
    po=ports(sf,grid,F,quad)
    trans=periods(sf,layout,F,O);trans["both_actual_seam_six_jets"]=seam(sf,grid,F)
    trans["actual_cap_end_translation"]=sf.g.lens.shift.tolist()
    trans["actual_middle_corrections"]={str(j):sf.g.act[j].tolist() for j in (-1,1)}
    trans["half_moment_residual_max"]=max(norm(v) for v in sf.g.error.values())
    trans["waist_translation"]=np.array([sf.g.delta/2,0.,sf.g.bz])
    return stage,route,po,trans,(p,faces)


def independent_fibers(sf,c,na,nu,nj):
    # Separate angular/radial/endpoint quadratures on all four physical arms.
    sh=src.SE
    q=np.unique(np.r_[np.linspace(-sh,sh,na),src.SCUT,-src.SCUT])
    ss=np.unique(np.r_[sf.cuts[0]+sh+q,sf.cuts[4]+sh-q])
    uu=np.unique(np.r_[np.linspace(0.,src.L,nu+1),src.radial_marks()])
    g=Grid(sf,ss,uu,(c.shape[2]-1)//2,c.shape[3]);F=g.actual(c)
    rr=relative(g,F,g.reference)
    # Real complete cap foot and its literal T,B are compared at all four
    # lens modules and their finite probe marks, on both material branches.
    ids=np.unique(np.rint(np.linspace(0,len(ss)-1,nj)).astype(int))
    mx=np.zeros(3);witness={}
    ma=0.;actual_height=0.
    for j in ids:
        ox,z=g.reference[1,j,-1,0,[0,2]]
        p,T,D,N,foot,k=sf.g.lens.surface(float(ox),float(z))
        cp=p+np.array([0.,src.B+sf.g.pL,0.])
        f=sf.cap(scalar(np.asarray(ox),1),scalar(np.asarray(z),2),1)
        errors=np.array([norm(f[0]-cp),norm(f[1]-T),norm(f[2]-D)])
        for h,e in enumerate(errors):
            if e>mx[h]:mx[h]=e;witness[str(h)]=[float(ss[j]),float(foot)]
        ma=max(ma,abs(k));actual_height=max(actual_height,abs(float(p[1])))
    return dict(separate_grid=rr,angular_marks=len(ss),radial_marks=len(uu),
                true_cap_probes=len(ids),cap_raw_position_columns_error=mx,
                raw_error_addresses=witness,max_abs_foot_k=ma,actual_cap_axial_excursion=actual_height)


def enlarged(previous,shape):
    out=np.zeros(shape)
    if previous is not None:
        a=min(shape[2],previous.shape[2]);b=min(shape[3],previous.shape[3])
        out[:,:,:a,:b]=previous[:,:,:a,:b]
    return out


def run(mode,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    reverse=mode.endswith("reverse");enriched=mode.startswith("enriched")
    oldtimes=None;oldstates=None
    for level,row in enumerate(LEVELS):
        qu,ns,nr,nsoft,af,rf,extra_a,extra_r,rounds,ndir,nphase,nx,nu,nj=row
        if enriched:af+=extra_a;rf+=extra_r
        times=np.linspace(0,.9,nphase+1);full=np.linspace(0,.9,2*nphase+1)
        geom_cache={}
        def geom(t):
            key=round(float(t),13)
            if key not in geom_cache:geom_cache[key]=AlignedGeometry(float(t),tol=2e-11/2**level)
            return geom_cache[key]
        states={};logs={};last=None
        for t in (times[::-1] if reverse else times):
            key=round(float(t),13);sf=Finite(geom(t),ns+nx+nj)
            lt=Layout(sf,ns,nr,nsoft)
            grid=Grid(sf,lt.s,lt.u,af,rf)
            prev=None
            if oldstates is not None:
                op=int(np.argmin(abs(oldtimes-t)));prev=enlarged(oldstates[op],grid.shape)
            if last is None:c=enlarged(prev,grid.shape)
            else:c=last if prev is None else .65*last+.35*prev
            if t==0:c=np.zeros(grid.shape)
            if t!=0:
                c,hist=fit(grid,lt,c,rounds,ndir,1945+int(2e6*t)+41*level+197*int(enriched)+5*int(reverse))
            else:hist=[]
            states[key]=c.copy();logs[key]=hist;last=c.copy()
        oldtimes=times.copy();oldstates=[states[round(float(t),13)] for t in times]
        rows={k:[] for k in ("ports","routes","transfer","stage","meshes")}
        targets=set(np.rint(np.linspace(0,len(full)-1,7)).astype(int))
        for it,t in enumerate(full):
            key=round(float(t),13)
            if key in states:c=states[key]
            else:
                i=it//2;c=.5*(oldstates[i]+oldstates[i+1])
            outrows={k:{"t":float(t)} for k in ("ports","routes","transfer","stage")}
            for factor,label in ((1,"native"),(2,"doubled")):
                sf=Finite(geom(t),(ns+nx+nj)*factor)
                lt=Layout(sf,ns*factor,nr*factor,nsoft*factor)
                grid=Grid(sf,lt.s,lt.u,af,rf)
                st,ro,po,tr,mesh=scan(sf,lt,grid,c,qu*factor)
                po['independent_physical_fibers']=independent_fibers(sf,c,nx*factor,nu*factor,nj*factor)
                for cat,value in (("ports",po),("routes",ro),("transfer",tr),("stage",st)):
                    outrows[cat][label]=value
                if factor==1 and it in targets:
                    rec=meshfile(out/f"whole-{level}-{it}.ply.gz",*mesh)
                    rows["meshes"].append(dict(t=float(t),**rec))
            outrows["stage"]["GN_history"]=logs.get(key,[])
            for cat,entry in outrows.items():rows[cat].append(entry)
        for cat,values in rows.items():
            write(out/f"{cat}-{level}.json",dict(mode=mode,level=level,rows=values,
                  true_phase_count=len(full),actual_solved_count=len(times),actual_budget=row,
                  from_rules_commit=os.environ.get("R945_RULES_COMMIT","")))
        print(json.dumps(dict(mode=mode,level=level,full_phases=len(full),mesh_count=len(rows["meshes"]))),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--mode",required=True,choices=MODES);p.add_argument("--out",required=True)
    a=p.parse_args();run(a.mode,a.out)
