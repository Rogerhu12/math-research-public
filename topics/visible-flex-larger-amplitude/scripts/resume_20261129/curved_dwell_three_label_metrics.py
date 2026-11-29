"""R974. All three physical Gram coefficients and two material slopes on labelled triples."""
import numpy as np
import curved_dwell_sphere_torus as field


NAMES=("g_ll","g_lpsi","g_psipsi","dl_g_lpsi","dl_g_psipsi")


def row_values(j):
    fl,fq,fll,flq=(j[...,i,:] for i in (1,2,3,4))
    dot=lambda a,b:np.sum(a*b,axis=-1)
    return np.stack((dot(fl,fl),dot(fl,fq),dot(fq,fq),
                     dot(fll,fq)+dot(fl,flq),2*dot(fq,flq)),axis=-1)


def covectors(j):
    fl,fq,fll,flq=(j[:,i,:] for i in (1,2,3,4))
    a=np.zeros((len(j),5,6,3),dtype=j.dtype)
    a[:,0,1]=2*fl
    a[:,1,1],a[:,1,2]=fq,fl
    a[:,2,2]=2*fq
    a[:,3,3],a[:,3,2],a[:,3,1],a[:,3,4]=fq,fll,flq,fl
    a[:,4,2],a[:,4,4]=2*flq,2*fq
    return a


def model(w,side,q,t,z):
    shell=field.Shell(w,side,float(t))
    words=field.Words(w,q,t).values(z)
    return field.Model(w,side,shell.collar,q,words,t)


def banks(m,w,side,q,spec,include_history=True):
    """Each bank is an array of true upper-to-lower material labels at fixed material angles."""
    out=[]
    for i in range(6):
        start,_,length,_,_=m.segments[2*i]
        lo=start.v.real+w.edge
        hi=lo+length.v.real
        labels=lo[:,None]+length.v.real[:,None]*np.array([.25,.5,.75])
        valid=(lo<labels[:,0])&(labels[:,0]<labels[:,1])&(labels[:,1]<labels[:,2])&(labels[:,2]<hi)
        if valid.any():
            out.append((i,np.flatnonzero(valid),labels[valid]))
    if include_history:
        old=spec["observed_three_material_labels"][side]
        angle=float(old["psi"])
        which=np.flatnonzero(q==angle)
        if len(which)!=1:
            raise ValueError("the required Run120 material angle is absent from the current grid")
        out.append(("observed",which,np.asarray(old["upper_to_lower_arclength"],float)[None,:]))
    return out


def addressed(m,b,w,q,t,bank,scales):
    i,indices,lengths=bank
    where=np.repeat(indices,3)
    local=lengths.ravel()-w.edge
    j=m.read(local,where).real.reshape(len(indices),3,6,3)
    j0=j if m is b else b.read(local,where).real.reshape(j.shape)
    v,u=row_values(j),row_values(j0)
    diff=v-u
    weighted=diff*scales
    if not np.isfinite(weighted).all():
        raise ArithmeticError("nonfinite true Gram or physical derivative at labelled triple")
    site,slot,column=np.unravel_index(np.argmax(abs(weighted)),weighted.shape)
    ang=int(indices[site])
    l=lengths[site]
    kinds=[]
    for x in l:
        local_x=x-w.edge
        s=next((h for h,(a,_,length,_,_) in enumerate(m.segments)
                if local_x<(a.v[ang]+length.v[ang]).real),10)
        kinds.append(["turn" if s%2 else "curved_dwell",s//2])
    rec=dict(assigned_bank=i,phase=float(t),psi=float(q[ang]),
             upper_to_lower_arclength=l.tolist(),actual_segments=kinds,
             angles_examined=len(indices),physical_columns=list(NAMES),
             actual=v[site].tolist(),own_initial=u[site].tolist(),signed_difference=diff[site].tolist(),
             maximum_weighted_difference=float(abs(weighted[site,slot,column])),
             worst_label=int(slot),worst_column=NAMES[column],
             maxima_abs_over_bank=np.max(abs(diff),axis=(0,1)).tolist())
    return rec,ang,j[site],j0[site]


class SelectedTriples:
    def __init__(self,w,side,q,t,z,selected,scales):
        self.w,self.side,self.t,self.z=w,side,t,z
        self.angles,self.qi=np.unique([q[k] for _,k,_,_ in selected for _label in range(3)],return_inverse=True)
        self.v,self.vi=np.unique([l for r,_,_,_ in selected for l in r["upper_to_lower_arclength"]],return_inverse=True)
        j=np.concatenate([b for _,_,b,_ in selected])
        j0=np.concatenate([b for _,_,_,b in selected])
        self.scales=scales
        self.r=(row_values(j)-row_values(j0))*scales
        self.grad=(covectors(j)*scales[None,:,None,None],-covectors(j0)*scales[None,:,None,None])
        self.cur=self.base=None

    def tiles(self):
        if self.cur is None:
            self.cur=field.Tile(self.w,self.side,self.angles,self.v,self.t,None)
            self.base=self.cur if self.t==0 else field.Tile(self.w,self.side,self.angles,self.v,0.,None)
            self.cur.words(self.z)
            if self.base is not self.cur:
                self.base.words(self.z)

    def mat(self,dz):
        self.tiles()
        a=self.cur.mat(dz)
        b=a if self.base is self.cur else self.base.mat(dz)
        return sum(np.einsum("skjc,sjc->sk",g,j[self.vi,self.qi]) for g,j in zip(self.grad,(a,b)))

    def adj(self,f):
        self.tiles()
        result=0
        for tile,g in zip((self.cur,self.base),self.grad):
            force=np.zeros_like(tile.guide)
            np.add.at(force,(self.vi,self.qi),np.einsum("sk,skjc->sjc",f,g))
            result=result+tile.adj(force)
        return result

    def real_check(self,z):
        self.tiles()
        d=np.zeros_like(z)
        new=d[-field.CURVE_WORDS:]
        new[:]=np.sin(.413+np.arange(new.size)).reshape(new.shape)/np.sqrt(new.size)
        f=np.cos(.623+np.arange(self.r.size)).reshape(self.r.shape)
        tangent=self.mat(d)
        contraction=abs(float(np.sum(f*tangent)-np.sum(d*self.adj(f))))
        steps=[]
        for h in (2.e-5,1.e-5):
            samples=[]
            for sign in (-1,1):
                x=z+sign*h*d
                j=self.cur.words(x)
                b=j if self.base is self.cur else self.base.words(x)
                samples.append((row_values(j[self.vi,self.qi])-row_values(b[self.vi,self.qi]))*self.scales)
            steps.append(np.max(abs((samples[1]-samples[0])/(2*h)-tangent),axis=0).tolist())
        self.cur.words(z)
        if self.base is not self.cur:
            self.base.words(z)
        return dict(phase=float(self.t),columns=list(NAMES),transpose_gap=contraction,
                    maximum_each_column_real_secant_error=steps,
                    actual_new_word_tangent_maximum_each_column=np.max(abs(tangent),axis=0).tolist())


def summarize(w,phases,q):
    out={}
    scales=np.asarray(w.sp["curved_dwell_metric_weights"],dtype=float)
    for side,name in enumerate(("outer","inner")):
        r=dict(requested_phases=len(phases),returned_phases=0,positive_triples=0,
               column_names=list(NAMES),maximum_abs_by_column=[0.]*5,worst_by_bank={},errors=[])
        out[name]=r
        for time in phases:
            try:
                t=float(time)
                m=w.shell(side,t).model(q)
                b=m if t==0 else w.shell(side,0.).model(q)
                rows=[addressed(m,b,w,q,t,bank,scales)[0] for bank in banks(m,w,side,q,w.sp)]
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                r["errors"].append(dict(phase=float(time),type=type(err).__name__,message=str(err)))
                continue
            r["returned_phases"]+=1
            r["positive_triples"]+=sum(v["angles_examined"] for v in rows if v["assigned_bank"]!="observed")
            for v in rows:
                r["maximum_abs_by_column"]=np.maximum(r["maximum_abs_by_column"],v["maxima_abs_over_bank"]).tolist()
                key=str(v["assigned_bank"])
                old=r["worst_by_bank"].get(key)
                if old is None or v["maximum_weighted_difference"]>old["maximum_weighted_difference"]:
                    r["worst_by_bank"][key]=v
    return out
