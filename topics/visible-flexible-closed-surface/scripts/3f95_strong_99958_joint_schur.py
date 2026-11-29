#!/usr/bin/env python3
"""Joint meridional/angular chart and Schur-driven actual XYZ correction of the R327 bridge."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[name]="1"
import numpy as np
from scipy.linalg import solve
S=Path(__file__).resolve().parent
def module(name):
    sp=importlib.util.spec_from_file_location(name,S/(name+".py"));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def say(stage,**items):print(json.dumps(dict(stage=stage,**items),allow_nan=False),flush=True)
def dot(a,b):return np.einsum("...i,...i->...",a,b)
def op(q):
    e,f,g=q.transpose(2,0,1)
    return abs(e+g)/2+np.hypot((e-g)/2,f)
def normmetric(V,U,g):
    return np.stack((dot(V,V)/g[...,0]-1,dot(V,U)/np.sqrt(g[...,0]*g[...,1]),dot(U,U)/g[...,1]-1),axis=-1)

def run(o):
    loc=module("3f95_strong_local_bridge");rp=loc.replay;st=module("3f95_strong_streamed_inlet")
    chart=module("3f95_strong_material_warp");br,mat,ends=st.physical_ports(rp,o.collar,o.port,1.55)
    ids=[st.digest(p) for p in (o.collar,o.port,o.frozen,o.seed,o.core,o.overlay)]
    tag=hashlib.sha256(f"{ids[1]}/{float(1.55).hex()}/{st.digest(S/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
    frozen,seed=[rp.read_state(p,ids[0],tag) for p in (o.frozen,o.seed)];L=seed[0];half=np.pi/3
    with np.load(o.core,allow_pickle=False) as z:
        if str(z["seedSHA"])!=ids[3] or str(z["frozenSHA"])!=ids[2]:raise ValueError("Inner field mismatch")
        core=z["region"].copy(),int(z["modes"]),z["C"].copy()
    with np.load(o.overlay,allow_pickle=False) as z:
        if str(z["previousSHA"])!=ids[4] or str(z["seedSHA"])!=ids[3] or str(z["frozenSHA"])!=ids[2]:raise ValueError("Outer field mismatch")
        rg=z["window"].copy();M=int(z["modes"]);W=z["overlapC"].copy()
    if not np.array_equal(rg,[0.,.72]):raise ValueError("Unexpected physical support")
    cap=rg[1];nw=len(W)+1;desc=[(i,3*j) for j in range(M+1) for i in range(3) if i!=1 or j]
    ref=rp.Replay(br,ends,(np.arange(181)+.5)*half/181)
    target=lambda t:np.concatenate([chart.fixed_metric(ref,frozen,t[i:i+8]) for i in range(0,len(t),8)])
    keys=((1,0),(0,1),(2,0),(1,1),(0,2))
    def rect(t,u,C=W,k=keys):
        ev=rp.Replay(br,ends,u);parts=[[] for _ in k]
        for j in range(0,len(t),10):
            v=t[j:j+10];raw=ev.jets(seed,v,k);inn=loc.extension(br,*core,v,u,k,L);wide=loc.extension(br,rg,M,C,v,u,k,L)
            for p,a,b,c in zip(parts,raw,inn,wide):p.append(a+b+c)
        return [np.concatenate(p) for p in parts]
    def shape_data(t,u):
        V,U,A,B,D=rect(t,u);g=target(t);E,F,G=dot(V,V),dot(V,U),dot(U,U)
        N=np.cross(V,U);N/=np.linalg.norm(N,axis=-1)[...,None];c=F/G;l,m,n=[dot(N,q) for q in (A,B,D)]
        e=E/g[:,0,None]-1;f=F/np.sqrt(g[:,0,None]*g[:,1,None]);gg=G/g[:,1,None]-1
        sch=e-f*f/(1+gg);bh=(l-2*c*m+c*c*n)/g[:,0,None];bg=n/g[:,1,None]
        circ=np.mean(np.sqrt(G),axis=1)**2/g[:,1]-1
        return N,sch,bh,bg,circ,E,np.sqrt(g[:,0])
    tt=cap*(np.arange(4*nw)+.5)/(4*nw);uu=(np.arange(max(3*M+1,219))+.5)*half/max(3*M+1,219)
    N,sch,bh,bg,circ,E,gt_mer=shape_data(tt,uu);ks,ku=np.unravel_index(np.argmax(abs(sch)),sch.shape);ri=np.argmax(abs(circ))
    line=np.trapezoid(np.sqrt(E),x=L*tt,axis=0);want=np.trapezoid(gt_mer,x=L*tt);dev=line/want-1
    say("measured-meridional-defect",identity=ids,shape=[len(tt),len(uu)],hotspot=[float(tt[ks]),float(uu[ku])],
        signed_schur=float(sch[ks,ku]),normalized_normal_curvature=float(bh[ks,ku]),ring_t=float(tt[ri]),signed_ring_quadrature=float(circ[ri]),
        fixed_u_meridian_relative_min=float(dev.min()),fixed_u_meridian_relative_max=float(dev.max()),fixed_u_meridian_t_range=[float(tt[0]),float(tt[-1])],target_segment_length=float(want),
        Schur_sector_integrals=np.trapezoid(sch,x=tt,axis=0)[::max(1,len(uu)//8)].tolist())
    radial=br.radial(tt/cap,nw,0);lift=np.linalg.pinv(radial);ang=br.angular(desc,uu,0);freq=np.array(desc)[:,1]
    shape=[];labels=[]
    for reg,scale in ((.15,35.),(.6,85.)):
        ring=circ[:,None]*bg/(2*(np.mean(bg*bg,axis=1)[:,None]+reg))
        mer=sch*bh/(2*(bh*bh+reg))
        for label,p in (("meridional",mer),("circumference",ring),("meridional-hotspots",mer*(abs(sch)/np.max(abs(sch)))**2)):
            h=np.clip(p,-.0005,.0005)
            proj=np.einsum("tuc,uck->tk",h[...,None]*N,ang,optimize=True)/len(uu)
            shape.append(lift@(proj*np.where(freq,2.,1.)/(1+(freq/scale)**4)));labels.append((label,reg,scale))
    if o.exchange:
        # The actual all-circle peak and independently measured Schur peak are distinct orbits.
        hotspots=[(.08817671517671517,2*half-1.517530324929109),(.0871875,.10211262428680516)]
        for sign in (-1.,1.):
            merit=sign*sch.copy()
            for t0,u0 in hotspots:merit-=.001*np.exp(-((tt[:,None]-t0)/.055)**2-((uu[None,:]-u0)/.14)**2)
            for _ in range(3):
                i,j=np.unravel_index(merit.argmax(),merit.shape);t0,u0=float(tt[i]),float(uu[j]);hotspots.append((t0,u0))
                merit-=.001*np.exp(-((tt[:,None]-t0)/.055)**2-((uu[None,:]-u0)/.14)**2)
        for t0,u0 in hotspots:
            win=np.exp(-((tt[:,None]-t0)/.038)**2)*(np.exp((np.cos(3*(uu-u0))-1)/.08)+np.exp((np.cos(3*(uu+u0))-1)/.08))[None,:]
            h=.0008*win
            proj=np.einsum("tuc,uck->tk",h[...,None]*N,ang,optimize=True)/len(uu)
            shape.append(lift@(proj*np.where(freq,2.,1.)/(1+(freq/100.)**4)));labels.append(("local-normal",t0,u0))
    ds=np.stack(shape);ns=len(shape);sp=o.spans;mo=o.modes;ch=2*mo+1;nc=(sp-1)*ch;nd=nc+ns
    def design(t,u):
        V,U,A,B,D=rect(t,u);gg=target(t);gt=gg[:,None,:]
        E,F,G=dot(V,V),dot(V,U),dot(U,U)
        Es,Eu,Fs,Fu,Gs,Gu=2*dot(V,A),2*dot(V,B),dot(A,U)+dot(V,B),dot(B,U)+dot(V,D),2*dot(U,B),2*dot(U,D)
        q=normmetric(V,U,gt);v,b,db=chart.angular(u,mo);rs=[br.radial(t/cap,sp,j)/(L*cap)**j for j in (0,1)]
        shapejac=np.empty((*q.shape,ns))
        # Contract each physical first-jet variation directly; genuine old-chart XYZ.
        for k,C in enumerate(ds):
            dV,dU=loc.extension(br,rg,M,C,t,u,keys[:2],L)
            shapejac[:,:,:,k]=np.stack((2*dot(V,dV)/gt[...,0],(dot(dV,U)+dot(V,dU))/np.sqrt(gt[...,0]*gt[...,1]),2*dot(U,dU)/gt[...,1]),axis=-1)
        zero=np.zeros_like(E)
        terms=[((Es,Eu),(2*E,2*F),(zero,zero)),((Fs,Fu),(F,G),(E,F)),((Gs,Gu),(zero,zero),(2*F,2*G))]
        grids=[]
        for i in range(len(t)):
            act=np.flatnonzero(abs(rs[0][i])+abs(rs[1][i]));ix=(act[:,None]*ch+np.arange(ch)).ravel()
            ix=np.r_[ix,np.arange(nc,nd)];a,da=[z[i,act] for z in rs]
            blocks=[]
            for k,row in enumerate(terms):
                val,sj,uj=[np.where(v[None,:],x[i,:,None],y[i,:,None]) for x,y in row]
                J=((val*b+uj*db)[:,None,:]*a[None,:,None]+(sj*b)[:,None,:]*da[None,:,None]).reshape(len(u),-1)
                scale=(gg[i,0],np.sqrt(np.prod(gg[i])),gg[i,1])[k]
                blocks.append(np.column_stack((J/scale,shapejac[i,:,k,:])))
            grids.append((ix,np.stack(blocks,axis=1)))
        return dict(t=t,u=u,g=gg,q=q,rows=grids)
    def train_grid(a):
        tt=np.unique(np.r_[np.linspace(0,cap,sp+1),np.linspace(0,.36,41),np.linspace(.055,.115,22),cap*(np.arange(79+32*a)+(.29 if a else .63))/(79+32*a),.095])
        u=np.unique(np.r_[0.,half,(np.arange(83+32*a)+(.317 if a else .59))*half/(83+32*a),half-np.linspace(mat.PLATEAU,mat.JOINS[1],21+8*a)])
        orig_t,orig_u=tt,u
        if o.exchange:
            tt=np.unique(np.r_[tt,.08817671517671517,.0871875,.4678125])
            u=np.unique(np.r_[u,2*half-1.517530324929109,.10211262428680516])
        grid=design(tt,u)
        if o.exchange:
            it=np.searchsorted(tt,orig_t);iu=np.searchsorted(u,orig_u)
            grid["previous"]={"t":orig_t,"u":orig_u,"q":grid["q"][it][:,iu],
                              "rows":[(grid["rows"][j][0],grid["rows"][j][1][iu]) for j in it]}
        return grid
    sets=[train_grid(k) for k in (0,1)]
    def predicted(d,x):
        return np.stack([q+J@x[ix] for q,(ix,J) in zip(d["q"],d["rows"])])
    def linear_peak(x):return max(float(op(predicted(d,x)).max()) for d in sets)
    def proposal(x,mode,power):
        H=np.zeros((nd,nd));g=np.zeros(nd)
        for data in sets:
            trial=predicted(data,x);err=op(trial);pk=max(float(err.max()),1e-12)
            for i,(ix,J) in enumerate(data["rows"]):
                raw=data["q"][i];a=raw[:,1]/(1+raw[:,2]);hp=raw[:,0]-raw[:,1]*a
                hj=J[:,0]-2*a[:,None]*J[:,1]+a[:,None]**2*J[:,2]
                wt=(.01+(err[i]/pk)**power)/err.size
                vh=np.stack((J[:,0],np.sqrt(2)*J[:,1],J[:,2],1.25*hj),axis=1).reshape(-1,len(ix))
                rhs=np.stack((raw[:,0],np.sqrt(2)*raw[:,1],raw[:,2],1.25*hp),axis=1).ravel()
                w=np.repeat(wt,4);H[np.ix_(ix,ix)]+=(vh.T*w)@vh;g[ix]+=(vh.T*w)@rhs
        active=np.arange(nd if mode=="joint" else nc+6 if mode=="previous-joint" else nc)
        M0=H[np.ix_(active,active)];sc=1/np.sqrt(np.maximum(M0.diagonal(),1e-17))
        sm=sc[:,None]*M0*sc[None,:];sm.flat[::len(sm)+1]+=.0008
        p=np.zeros(nd);p[active]=-sc*solve(sm,sc*g[active],assume_a="pos",check_finite=False)
        if np.max(abs(p[nc:]))>2:p*=2/np.max(abs(p[nc:]))
        return p
    xp=np.zeros(nd);base=linear_peak(xp);short=[]
    exch=module("3f95_strong_99958_schur_exchange") if o.exchange else None
    for mode in ("chart","joint"):
        x=np.zeros(nd);pk=base
        if exch:
            expanded=sets;sets=[d["previous"] for d in expanded];previous_peak=linear_peak(x)
            q0=exch.fields(sets,x);best_ls=None
            for power in (2,5,10,18,27):
                p=proposal(x,"previous-joint" if mode=="joint" else mode,power);q1=exch.fields(sets,p)
                a,val,slope=exch.maxray(q0,q1)
                oldray=min(linear_peak(t*p) for t in (1.,.75,.5,.25,.125,.0625))
                say("audited-old-weighted-direction",mode=mode,power=power,current=previous_peak,smallest_old_length=.0625,
                    best_old_candidate=oldray,initial_max_derivative=slope,continuous_alpha=a,continuous_peak=val)
                if val<previous_peak and (best_ls is None or val<best_ls[0]):best_ls=(val,p*a)
            sets=expanded
            if best_ls is not None and linear_peak(best_ls[1])<base:short.append((linear_peak(best_ls[1]),mode,best_ls[1]))
            x,pk=exch.search(sets,mode,base,nc,sp,mo,x,say)
            if pk<base:
                for a in (1.,.75,.45,.20):short.append((linear_peak(a*x),mode,a*x))
            say("material-shape-linear",mode=mode,before=base,after=pk)
            continue
        for power in (2,5,10,18,27):
            p=proposal(x,mode,power);candidates=[]
            for a in (1.,.75,.5,.25,.125,.0625):
                y=x+a*(p-x);val=linear_peak(y)
                if val<pk:candidates.append((val,a,y))
            if not candidates:continue
            pk,alpha,x=min(candidates,key=lambda z:z[0])
        if pk<base:
            for a in (1.,.65,.35):short.append((linear_peak(a*x),mode,a*x))
        say("material-shape-linear",mode=mode,before=base,after=pk)
    hu=np.unique(np.r_[0.,half,(np.arange(193)+.317)*half/193,half-np.linspace(mat.PLATEAU,mat.JOINS[1],47)])
    angles=np.unique(np.concatenate([j*half+(hu if j%2==0 else half-hu) for j in range(6)]))
    sites=np.unique(np.r_[0.,1.,.095,np.linspace(0,1,seed[1]+1),np.linspace(0,1,frozen[1]+1),(np.arange(481)+.413)/481,
        .0001*np.linspace(0,1,25),1-.0001*np.linspace(0,1,25),np.linspace(*core[0],len(core[2])+2),np.linspace(*rg,nw+1)])
    def paired(t,u,layer):
        r,m,C=layer;a,b=r;mask=(t>=a)&(t<=b);out=[np.zeros((len(t),3)) for _ in range(2)]
        if not np.any(mask):return out
        d=[(i,3*j) for j in range(m+1) for i in range(3) if i!=1 or j];ss=(t[mask]-a)/(b-a)
        for k,(x,y) in enumerate(keys[:2]):
            cf=(br.radial(ss,len(C)+1,x)@C)/(L*(b-a))**x;out[k][mask]=np.einsum("ik,ick->ic",cf,br.angular(d,u[mask],y),optimize=True)
        return out
    def observed(t,u,x,point=False):
        C=x[:nc].reshape(sp-1,ch);WW=W+np.tensordot(x[nc:],ds,axes=1);v,b,db=chart.angular(u,mo)
        g=target(t);peak=-1.;place=None
        for i in range(0,len(t),4):
            ts=t[i:i+4];valid=(ts>=0)&(ts<=cap);ofs=[]
            for k,angular in ((0,b),(1,b),(0,db)):
                rr=br.radial(np.clip(ts/cap,0,1),sp,k)/(L*cap)**k;rr[~valid]=0
                prod=rr@C;ofs.append(np.stack((prod[:,v]@angular[:,v].T,prod[:,~v]@angular[:,~v].T),axis=-1))
            shift,dr,du=ofs;ss=(ts[:,None]+shift[:,:,0]/L).ravel();ang=(u[None,:]+shift[:,:,1]).ravel()
            if np.any(ss< -2e-15) or np.any(ss>1+2e-15):raise ArithmeticError("Material map left the bridge")
            ss=np.clip(ss,0,1);V,U=chart.pair_jets(br,ends,seed,ss,ang)
            for layer in (core,(rg,M,WW)):
                a0,b0=paired(ss,ang,layer);V+=a0;U+=b0
            V=V.reshape(len(ts),len(u),3);U=U.reshape(V.shape)
            nv=(1+dr[:,:,0,None])*V+dr[:,:,1,None]*U;nu=du[:,:,0,None]*V+(1+du[:,:,1,None])*U
            components=normmetric(nv,nu,g[i:i+len(ts),None,:])
            if point:
                if components.shape!=(1,1,3):raise ValueError("One physical site required")
                return components[0,0]
            e=op(components);ir,iu=np.unravel_index(e.argmax(),e.shape)
            if e[ir,iu]>peak:peak=float(e[ir,iu]);place=[float(ts[ir]),float(u[iu])]
        return peak,place
    # A canonical zero-step witness on a shifted guide validates both paired layers against the tensor evaluator.
    guard=sets[1];direct0,where=observed(guard["t"],guard["u"],xp);rect0=float(op(guard["q"]).max())
    if abs(direct0-rect0)>4e-12:raise ArithmeticError(("Source paired zero-step mismatch",direct0,rect0))
    def geo(T,U,C):
        P,V,Wu,A,B,D=rect(T,U,C,((0,0),*keys))
        n=np.cross(V,Wu);area=np.linalg.norm(n,axis=2);n/=area[...,None]
        E,F,G=dot(V,V),dot(V,Wu),dot(Wu,Wu);l,m,g=[dot(n,v) for v in (A,B,D)]
        tr=(G*l-2*F*m+E*g)/area**2;K=abs(tr)/2+np.sqrt(np.maximum(0.,tr*tr/4-(l*g-m*m)/area**2))
        return dict(K=float(K.max()),support=float((-dot(P,n)).min()),area=float(area.min()),height=float(P[...,2].min()),norm=float(np.linalg.norm(P,axis=2).max()),mixed=float(np.hypot(np.linalg.norm(P[...,:2],axis=2)+2.197,abs(P[...,2])+.233).max()))
    if o.exchange:
        test=np.zeros(nd);i=np.arange(nc)
        test[:nc]=.000025*np.sin(1.21*i+.8)/(1+np.tile(np.r_[np.arange(mo+1),np.arange(1,mo+1)],sp-1)/5)
        test[nc:]=.17*np.cos(.37*np.arange(ns)+.4)
        eps=.0004;worst=0.
        for locrow in (0,1):
            data=sets[locrow];i,j=np.unravel_index(op(data["q"]).argmax(),data["q"].shape[:2])
            ix,J=data["rows"][i];tt=data["t"][i:i+1];uu=data["u"][j:j+1]
            a0=observed(tt,uu,-eps*test,True);a1=observed(tt,uu,eps*test,True)
            actual=(a1-a0)/(2*eps);theory=J[j]@test[ix];err=float(np.max(abs(actual-theory)));worst=max(worst,err)
            say("actual-field-jacobian-fixture",grid=locrow,t=float(tt[0]),u=float(uu[0]),observed=actual.tolist(),predicted=theory.tolist(),max_error=err)
        if worst>2e-8:raise ArithmeticError("Actual complete field first-jet Jacobian mismatch")
    options=[]
    for pred,mode,x in sorted(short,key=lambda q:q[0]):
        C=x[:nc].reshape(sp-1,ch)
        try:cert=chart.diffeo(C,sp,mo,cap,L)
        except ValueError:continue
        geom=None
        if mode=="joint" and np.any(x[nc:]):
            Cphysical=W+np.tensordot(x[nc:],ds,axes=1)
            bounds=[geo(data["t"],data["u"],Cphysical) for data in sets]
            if not all(q["K"]<8.84 and q["support"]>.23 and q["area"]>.54 and q["height"]>.49 and q["norm"]<1.737 and q["mixed"]<3.590 for q in bounds):
                say("sampled-shape-budget-failed",mode=mode,geometry=bounds);continue
            geom=bounds
        val,site=observed(guard["t"],guard["u"],x)
        say("true-material-shape-guide",mode=mode,linear=pred,actual=val,site=site,norm_form=cert["squaredFrobeniusUpper"],geometry=geom)
        if val<direct0:options.append((val,mode,x,cert))
    if o.baseline is None:raise ValueError("Supply actual complete-grid predecessor peak")
    best=o.baseline;selected=None
    ordered=sorted(options,key=lambda q:q[0]);trials=[]
    for label in ("chart","joint"):
        matches=[j for j,item in enumerate(ordered) if item[1]==label]
        if matches:trials.append(matches[0])
    trials+= [j for j in range(len(ordered)) if j not in trials][:3-len(trials)]
    chart_fallback=None
    for j in trials:
        val,mode,x,cert=ordered[j]
        pk,site=observed(sites,angles,x)
        say("actual-joint-canonical",mode=mode,peak=pk,site=site,baseline=o.baseline,grid=[len(sites),len(angles)])
        if mode=="chart" and pk<o.baseline*(1-1e-8) and (chart_fallback is None or pk<chart_fallback[0]):
            chart_fallback=(pk,x.copy(),cert,site)
        if pk<best*(1-1e-8):best=pk;selected=(mode,x,cert,site)
    record=dict(field=ids,baseline=o.baseline,selected=selected is not None,full_peak=best,source=st.digest(Path(__file__)))
    if chart_fallback:
        pk,point,clock,where=chart_fallback;cf=o.out.with_suffix(".unchanged-physical-chart.npz")
        with cf.open("xb") as f:np.savez_compressed(f,C=point[:nc].reshape(sp-1,ch),cap=cap,L=L,spans=sp,modes=mo,physicalSHA=ids[5],frozenSHA=ids[2],sourceSHA=record["source"])
        record["unchanged_physical_alternative"]={"peak":pk,"site":where,"physical_sha":ids[5],"chart_sha":st.digest(cf),"positive_map":clock}
    if selected:
        mode,x,cert,site=selected;C=x[:nc].reshape(sp-1,ch);actual=o.overlay
        if mode=="joint" and np.any(x[nc:]):
            actual=o.out.with_suffix(".physical.npz");WC=W+np.tensordot(x[nc:],ds,axes=1)
            with actual.open("xb") as f:np.savez_compressed(f,overlapC=WC,window=rg,modes=M,seedSHA=ids[3],frozenSHA=ids[2],previousSHA=ids[4],effectiveMouthSHA=tag,sourceSHA=record["source"],previousOverlaySHA=ids[5])
        path=o.out.with_suffix(".chart.npz")
        with path.open("xb") as f:np.savez_compressed(f,C=C,cap=cap,L=L,spans=sp,modes=mo,physicalSHA=st.digest(actual),frozenSHA=ids[2],sourceSHA=record["source"])
        record.update(mode=mode,physical=str(actual),physical_sha=st.digest(actual),chart_sha=st.digest(path),positive_map=cert,site=site,normal_directions=labels,
                      normal_coefficients=x[nc:].tolist(),continuous_physical_geometry_requires_own_enclosure=(mode=="joint"))
    with o.out.open("x") as f:json.dump(record,f,indent=2,allow_nan=False)
    say("joint-schur-result",**record)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("collar","port","frozen","seed","core","overlay","out"):p.add_argument(k,type=Path)
    p.add_argument("--exchange",action="store_true");p.add_argument("--spans",type=int,default=20);p.add_argument("--modes",type=int,default=16);p.add_argument("--baseline",type=float,required=True)
    run(p.parse_args())
