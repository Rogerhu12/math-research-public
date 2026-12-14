"""Shared material formulas, with original caller dependencies passed explicitly."""


def put(Path, hashlib, json, os, path, obj):
    s=(json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
    p=Path(path);p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_suffix(p.suffix+".tmp");tmp.write_bytes(s);os.replace(tmp,p)
    return {"path":str(p.name),"bytes":len(s),"sha256":hashlib.sha256(s).hexdigest()}


def base_fields(fld, np, sysfit, table, d, ts, order):
    tables=[];values=[]
    for key,u,v,z,zh,Bh,C in table:
        weight=(1. if key=="cylinder" else .52)/np.sqrt(len(u))
        tables.append((Bh,np.full(len(u),weight),z[:,0]))
    for t in ts:
        part=[]
        for key,u,v,z,zh,Bh,C in table:
            vv=fld.base(key,u,v,float(t),order,d) if t else z
            part.append(sysfit.transformed(vv,C))
        values.append((float(t),part,fld.floor(t,order)))
    return tables,values


def transfer(np, sysfit, old, nodes, ns):
    out=np.zeros((len(nodes)-1,len(ns),3))
    if old is None:return out
    prev,oldnodes,keys=old;W=sysfit.clock(oldnodes,nodes[1:]);new=np.einsum("tn,nkd->tkd",W,prev)
    ids={key:i for i,key in enumerate(ns)}
    for k,j in enumerate(keys):out[:,ids[j]]=new[:,k]
    return out


def stage_fit(base_fields, charts, fld, np, sysfit, transfer, conf, par, d, old, progress):
    order=conf["order"];table=charts(conf,order,False,d);ns=fld.names(conf["level"])
    T=conf["time_intervals"];nodes=np.linspace(0.,np.pi/2,T+1)
    # Half-knot phases enter the actual normal equations, not just reporting.
    ts=np.linspace(0.,np.pi/2,2*T+1)[1:];W=sysfit.clock(nodes,ts)
    Z=transfer(old,nodes,ns)
    if old is None:
        for key,dim,value in d["seed"]:
            j=ns.index(tuple(key));Z[:,j,dim]=value*np.sin(nodes[1:])
    tabs,vals=base_fields(table,d,ts,order);hist=[]
    for it in range(conf["iterations"]):
        step,read=sysfit.shape_step(tabs,vals,W,Z,par)
        best=read["current_objective"];picked=0.;newpeak=read["raw_max_gram"]
        for k in range(par["line_trials"]):
            f=2.**(-k);v,p=sysfit.objective(tabs,vals,W,Z+f*step,par)
            if v<best:
                best,picked,newpeak=v,f,p;Z=Z+f*step;break
        read.update(accepted_line_scale=picked,actual_new_objective=best,actual_new_peak=newpeak)
        hist.append(read);progress({"iteration":it,"objective":best,"accepted_scale":picked,"training_gram":newpeak})
    return Z,nodes,ns,hist


def true_eval(cKDTree, charts, fld, np, sysfit, conf, d, Z, nodes, ns):
    other=dict(conf,ns=conf["check_ns"],nv=conf["check_nv"])
    table=charts(other,conf["check_order"],True,d);times=np.linspace(0.,np.pi/2,conf["check_phases"])
    W=sysfit.clock(nodes,times);by={};peaks={};phase_rows=[];initial=None;held=[];mark=[];support=[]
    for i,t in enumerate(times):
        co=np.tensordot(W[i],Z,axes=1);gmx=0.;kmx=0.;amin=float("inf");cloud=[]
        for key,u,v,z,zh,Bh,C in table:
            vv=fld.base(key,u,v,float(t),conf["check_order"],d) if t else z
            F=sysfit.transformed(vv,C)
            F=fld.apply(F,Bh,co,fld.floor(float(t),conf["check_order"]),False)[0]
            op,pk,ar=sysfit.stats(F);cloud.append(F[:,0])
            m0=np.einsum("nid,njd->nij",z[:,1:3],z[:,1:3])
            ab=np.einsum("nij,njd->nid",np.linalg.inv(np.swapaxes(C,1,2)),F[:,1:3])
            gm=np.einsum("nid,njd->nij",ab,ab);err=gm-m0
            den=np.sqrt(np.maximum(m0[:,0,0]*m0[:,1,1],1.e-30))
            for met,arr,sg in (("gram",op,1),("curvature",pk,1),("area",ar,-1),
                   ("covariant_ee",abs(err[:,0,0])/m0[:,0,0],1),
                   ("covariant_mixed",abs(err[:,0,1])/den,1),("covariant_vv",abs(err[:,1,1])/m0[:,1,1],1)):
                j=int(np.argmax(sg*arr));val=float(arr[j]);rec={"value":val,"phase":float(t),
                        "chart":key,"u":float(u[j]),"v":float(v[j])}
                cp=by.setdefault(key,{})
                if met not in cp or val*sg>sg*cp[met]["value"]:cp[met]=rec
                if met not in peaks or val*sg>sg*peaks[met]["value"]:peaks[met]=rec
            gmx=max(gmx,float(op.max()));kmx=max(kmx,float(pk.max()));amin=min(amin,float(ar.min()))
        pts=np.concatenate(cloud);yf=fld.floor(float(t),conf["check_order"]);support.append([float(t),yf,float(pts[:,1].min()),float(pts[:,1].min()-yf)])
        phase_rows.append([float(t),gmx,kmx,amin])
        if initial is None:initial=pts;c0=cKDTree(pts)
        if i in (0,len(times)//2,len(times)-1):
            ct=cKDTree(pts)
            held.append([float(t),float(c0.query(pts)[0].max()),float(ct.query(initial)[0].max())])
    return dict(peaks=peaks,charts=by,phase_gram_curvature_area=phase_rows,finite_two_directed_held=held,
                evaluation_order=conf["check_order"],station_count=other["ns"],bridge_subdivisions=other["nv"],
                finite_points_per_phase=sum(len(x[1]) for x in table),phase_axis_floor_minimum_margin=support)


def init(j, jax, logsumexp, np, self, M, cfg):
    m=M.mesh;self.cfg=cfg
    E,C,G=[j.asarray(x) for x in m.g0];su=j.sqrt(j.maximum(E,1.e-22))
    ratio=C/E;sv=j.sqrt(j.maximum(G-C*C/E,1.e-22))
    # Equal chart totals, with explicit additional endpoint and nearby collar rows.
    weights=m.weight**2
    onedge=np.zeros(len(weights),bool)
    for name,u,v,sl in m.cases:
        if name.startswith("end"):onedge[sl]=v>=m.delay.END_LENGTH*.96
        elif name in ("cap+","cap-"):onedge[sl]=v>=.96
    weights=weights*(1+cfg["rim_weight"]*onedge);wt=j.asarray(weights/weights.sum())
    def dot(a,b):return j.sum(a*b,axis=-1)
    def pp(x):return 2*(j.sqrt(1+x*x)-1)
    def tail(x,p):return (logsumexp(p*x)-j.log(x.size))/p
    def loss(F,pairs):
        a,b=F[:,1],F[:,2]
        aa=a/su[:,None];bb=(b-ratio[:,None]*a)/sv[:,None]
        e=dot(aa,aa)-1;c=dot(aa,bb);g=dot(bb,bb)-1
        norm=j.sqrt(e*e+2*c*c+g*g+1.e-24)
        gradn=j.cross(a,b);det=dot(gradn,gradn);safe=j.maximum(det,1.e-20)
        normal=gradn/j.sqrt(safe)[:,None]
        ii=j.sum(F[:,3:6]*normal[:,None],axis=-1)
        eg=dot(a,a);cg=dot(a,b);gg=dot(b,b)
        K=(ii[:,0]*ii[:,2]-ii[:,1]**2)/safe
        H=(gg*ii[:,0]-2*cg*ii[:,1]+eg*ii[:,2])/(2*safe)
        princ=j.sqrt(H*H+1.e-16)+j.sqrt(j.maximum(H*H-K,1.e-16))
        excess=j.maximum(princ/cfg["curvature_cap"]-1,0.)
        ar=j.sqrt(safe)/(su*sv)
        x,y=pairs.T;ch=F[y,0]-F[x,0]
        charge=2*cfg["tube_radius"]*j.abs(dot(normal[x],ch))/j.maximum(dot(ch,ch),1.e-14)
        bad=j.maximum(charge-1,0.)
        return (cfg["gram_weight"]*j.sum(wt*pp(norm))+
                cfg["gram_peak"]*pp(tail(norm,4.))+
                cfg["bend_weight"]*j.sum(wt*pp(excess))+
                cfg["bend_peak"]*pp(tail(excess,2.))+
                cfg["area_weight"]*j.sum(wt*pp(j.maximum(.54-ar,0.)))+
                cfg["pair_weight"]*(j.mean(pp(bad))+.20*pp(tail(bad,2.))))
    self.eval=jax.jit(jax.value_and_grad(loss,0))


def shape_step(LinearOperator, cg, field, np, system_at, tables, base, W, Z, par):
    K=Z[0].size;nt=len(Z);H=[];g=[];value=0.;peak=0.;npair=0;pairpeak=0.
    for i,(t,rows,floor) in enumerate(base):
        c=np.tensordot(W[i],Z,axes=1);v,k,HH,gg,n,r=system_at(tables,rows,c,floor,par,True)
        H.append(HH);g.append(gg);value+=v;peak=max(peak,k);npair+=n;pairpeak=max(pairpeak,r)
    H=np.array(H);g=np.array(g);G=W.T@g
    diag=np.einsum("tp,ti->pi",W*W,np.diagonal(H,axis1=1,axis2=2))
    reg=par["damping"]*max(np.mean(diag),1.e-7)
    def mul(x):
        b=W@x.reshape(nt,K)
        return (W.T@np.einsum("tij,tj->ti",H,b)+reg*x.reshape(nt,K)).ravel()
    A=LinearOperator((nt*K,nt*K),matvec=mul);M=LinearOperator(A.shape,matvec=lambda x:x/(diag.ravel()+reg))
    its=[0]
    def count(_):its[0]+=1
    update,info=cg(A,-G.ravel(),M=M,rtol=par["cg_tol"],atol=0.,maxiter=par["cg_max"],callback=count)
    out=update.reshape(Z.shape);move=0.;slope=0.
    for i,(t,rows,floor) in enumerate(base):
        c=np.tensordot(W[i],Z,axes=1);dx=np.tensordot(W[i],out,axes=1)
        for (B,w,pos),f0 in zip(tables,rows):
            for j in range(0,len(B),par["jac_chunk"]):
                ix=slice(j,j+par["jac_chunk"]);_,D=field.apply(f0[ix],B[ix],c,floor,True)
                d=np.einsum("nrkd,kd->nrd",D,dx)
                move=max(move,float(np.linalg.norm(d[:,0],axis=-1).max()))
                slope=max(slope,float(np.linalg.norm(d[:,1:3],axis=-1).max()))
    fac=min(1.,par["step_displacement"]/max(move,1.e-15),par["step_tangent"]/max(slope,1.e-15))
    return fac*out,dict(current_objective=value,raw_max_gram=peak,cg_status=int(info),cg_iterations=its[0],
           raw_update_norm=float(np.linalg.norm(out)),raw_physical_move=move,
           raw_orthonormal_tangent_move=slope,trust_factor=fac,active_global_ordered_pairs=npair,worst_pair_residual=pairpeak)


def charts(fld, sysfit, conf, order, ind, d):
    grid=fld.grid(conf["ns"],conf["nv"],order,ind);ns=fld.names(conf["level"])
    out=[]
    for key,u,v in grid:
        z=fld.target(key,u,v,order)
        anchor=fld.target(key,u,v,20) if order!=20 else z
        B=fld.basis(key,u,v,anchor,ns,d,20)
        zh,Bh,C=sysfit.fixed(z,B);out.append((key,u,v,z,zh,Bh,C))
    return out
