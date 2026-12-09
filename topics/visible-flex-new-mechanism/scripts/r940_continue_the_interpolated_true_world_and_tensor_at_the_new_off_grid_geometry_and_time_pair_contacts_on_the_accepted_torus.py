"""Extend the returned world at new material points and times using every actual layer."""
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
from flint import ctx
import r940_search_the_actual_returned_torus_for_off_grid_spatial_and_temporal_contacts_and_rebuild_their_complete_material_bank as prior
import r940_minimize_the_actual_all_time_pair_metric_distortion_and_full_registered_tensor_together_after_the_accepted_world_step as pair

field=pair.field;first=prior.first;base=prior.base;roll=prior.critical;CLOCK=prior.CLOCK
OUT="true-off-grid-physical-and-temporal-pair-contacts-on-the-new-complete-gaussian-torus"

def one(folder,end):
    hits=[f for f in Path(folder).glob("*"+end) if "-proposal-" not in f.name]
    if len(hits)!=1:raise ValueError((folder,end,[str(p) for p in hits]))
    return hits[0]
def report(folder):return json.loads(one(folder,".json").read_text())

class Model:
    def __init__(self):
        self.parent=prior.World();self.compact=[];self.gauss=[];self.tensor=[]
        self.lower=Q(946901725,10**8)
        with np.load(one("real-nonuniform",".npz")) as f:
            z=f["material"]
            for j in range(report("real-nonuniform")["accepted"]):
                get=lambda n:f["stage_"+str(j)+"_"+n]
                q=tuple(get(a) for a in ("centers","linear","quadratic","normal","radius","translation","anchor_xy"))
                co,sim,ts=get("world_co"),get("sim"),get("real_knot_times")
                self.compact.append((ts,q,co,sim))
                self.tensor.append((z[get("shared_basis_material")],get("full_shared_coeff")))
                factor=1+Q.from_float(float(sim[0]))
                if factor<=0:raise ValueError("positive world scaling required")
                def qdy(value):return Q.from_float(float(value))
                def norm(array):return base.sqrt_bound(sum(qdy(v)**2 for v in np.ravel(array)))
                loss=Q(0)
                for j,a in enumerate(co[0]):
                    if not a:continue
                    R=qdy(q[4][j]);mag=R*norm(q[1][0,j])+R**2*norm(q[2][0,j])*norm(q[3][0,j])/2+norm(q[5][0,j])
                    loss+=abs(qdy(a))*mag
                self.lower=self.lower*factor-2*loss
        self.actual=None
        for folder in ("real-first-vector","real-pair-vector"):
            r=report(folder)
            if not r["complete"]:raise ValueError(("unfinished true parent",folder))
            if not r["accepted"]:continue
            with np.load(one(folder,".npz")) as f:
                z=f["material"];self.tensor.append((z[f["shared_basis_material"]],f["shared_coefficients"]))
                v=f["complete_vectors"];self.lower-=field.exact_diameter(v[0])
                self.gauss.append((f["real_knot_times"],f["world_centers"],v,float(f["gaussian_width"])))
            self.actual=folder
        if not self.gauss:raise ValueError("the first Gaussian update must have returned")
    def at(self,stamp,z):
        t=float(stamp)/CLOCK;w=self.parent.at(stamp,z)
        for ts,q,co,sim in self.compact:
            d=np.zeros_like(w)
            for k,a in field.knot_pair(t,ts):
                d+=a*sim[k]*w
                for j in np.flatnonzero(co[k]):d+=a*co[k,j]*prior.released.marked_template(q,w,k,j)
            w=w+d
        for ts,c,v,h in self.gauss:
            d=np.zeros_like(w)
            for k,a in field.knot_pair(t,ts):
                for k0 in range(0,len(w),256):
                    d[k0:k0+256]+=a*field.global_field.unit_field(w[k0:k0+256],c[k],v[k],h)
            w=w+d
        return w
    def target(self,z):
        h=self.parent.target(z)
        for center,co in self.tensor:h=h+field.joint.delta_metric(field.joint.make_full(h,first.f_basis(z,center)),co)
        return h

def pair_value(w,v):
    T=w[:,1:3];U=v[:,1:3];A=T@base.transpose(T);B=U@base.transpose(U)
    L=np.linalg.inv(np.linalg.cholesky(A));return .5*abs(np.log(np.linalg.eigvalsh(L@B@base.transpose(L)))).max(axis=1)

def paired_search(model,W,z,ts):
    gap,lo,hi,_,_=pair.all_pairs(W)
    ids=base.top_sites(gap,z,7,.048)
    records=[[int(ts[lo[k]]),int(ts[hi[k]]),z[k].copy(),float(gap[k])] for k in ids]
    history=[]
    for vel,du,dv in ((9,.0018,.0027),(3,.00065,.00091),(1,.00024,.00031)):
        queue={};cases=[]
        for n,(i,j,uv,_) in enumerate(records):
            for dr,ds in ((0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,1),(1,-1),(-1,-1)):
                q=tuple((uv+np.array([du*dr,dv*ds]))%1)
                for di in (-vel,0,vel):
                    for dj in (-vel,0,vel):
                        a=int(np.clip(i+di,0,CLOCK));b=int(np.clip(j+dj,0,CLOCK))
                        queue.setdefault(a,set()).add(q);queue.setdefault(b,set()).add(q);cases.append((n,a,b,q))
        data={}
        for stamp,coords in queue.items():
            coords=list(coords);w=model.at(stamp,np.asarray(coords))
            data.update({(stamp,q):v for q,v in zip(coords,w,strict=True)})
        w=np.asarray([data[a,q] for n,a,b,q in cases]);v=np.asarray([data[b,q] for n,a,b,q in cases])
        cost=pair_value(w,v)
        for (n,a,b,q),x in zip(cases,cost,strict=True):
            if x>records[n][3]:records[n]=[a,b,np.asarray(q),float(x)]
        history.append(dict(true_twojets=len(data),evaluated_pairs=len(cases),maximum=max(k[3] for k in records)))
        print("ACTUAL NEW COINCIDENT-MATERIAL TEMPORAL PAIRS",history[-1],flush=True)
    return records,history

def main():
    ctx.prec=170;prior.OUT=OUT
    model=Model();rec=report(model.actual)
    cert=rec["endpoint_certificate"];rad=float(Q(cert["D0_upper"])/10);roll.R=base.RADIUS=rad
    with np.load(one(model.actual,".npz")) as f:W,H,z,ts=[f[k] for k in ("final_six","final_common_two","material","phases")]
    ticks=np.rint(ts*CLOCK).astype(int)
    if max(abs(ticks/CLOCK-ts))>2e-14:raise ValueError("physical phases outside the material clock")
    # Check the independently replayed expression on actual stored points before adding any samples.
    ids=[0,1,len(z)//3,len(z)//2,len(z)-1]
    h=model.target(z[ids]);err=np.max(abs(h-H[ids])/(1+abs(H[ids])))
    for i in (0,len(ts)//3,len(ts)//2,len(ts)-1):
        w=model.at(ticks[i],z[ids]);err=max(err,np.max(abs(w-W[i,ids])/(1+abs(W[i,ids]))))
    if err>3e-7:raise ArithmeticError(("physical or comparison replay",err))
    tab=prior.rank(W,H,rad);seeds=prior.shortlist(tab,ticks,z);hist=prior.search(model,seeds,rad)
    seeds2,hist2=paired_search(model,W,z,ticks)
    best0=sorted((v for v in seeds if v[3]==0),key=lambda a:-a[2])[:4]
    best1=sorted((v for v in seeds if v[3]==1),key=lambda a:-a[2])[:4]
    pk=sorted(seeds2,key=lambda a:-a[3])[:4]
    keepcoords=[j[1] for j in [*best0,*best1]]+[j[2] for j in pk]
    order=list(dict.fromkeys(tuple(row) for row in keepcoords));known={tuple(row) for row in z}
    more=np.asarray([q for q in order if q not in known]).reshape(-1,2)
    zz=np.row_stack((z,more));HH=model.target(zz)
    want=[v[0] for v in [*best0,*best1]]+[a for i,j,q,d in pk for a in (i,j)]
    tt=np.array(sorted(set(map(int,ticks))|set(want)),int)
    old={int(v):i for i,v in enumerate(ticks)}
    out=np.lib.format.open_memmap(OUT+"-temporary.npy",mode="w+",dtype=float,shape=(len(tt),len(zz),6,3))
    prices=[]
    for i,k in enumerate(tt):
        if k in old:
            out[i,:len(z)]=W[old[k]]
            if len(more):out[i,len(z):]=model.at(k,more)
        else:out[i]=model.at(k,zz)
        K=prior.rank(out[i],HH,rad);T=out[i,:,1:3];N=base.unit(np.cross(T[:,0],T[:,1]))
        o,x=roll.critical_pairs(out[i],T,N,rad);prices.append([K[:,0].max(),K[:,1].max(),o[0][0],x[0][0]])
        if i%50==0:print("NEW PHYSICAL CROSS PRODUCT",i,len(tt),np.max(prices,axis=0).tolist(),flush=True)
    group=pair.all_pairs(out);desc=pair.describe(group)
    rr=dict(complete=True,accepted_parent=model.actual,directed_endpoint=cert,initial_diameter_lower=str(model.lower),
       counts=[len(tt),len(zz)],previous_counts=[len(ticks),len(z)],physical_replay=float(err),physical_stage_counts=[len(model.compact),len(model.gauss)],
       four_independent_spatial_searches=hist,three_two_phase_searches=hist2,new_full_pair=desc,actual_peak_focal_log_ordinary_opposite=np.max(prices,axis=0).tolist())
    np.savez_compressed(OUT+".npz",final_six=out,final_common_two=HH,material=zz,phases=tt/CLOCK,
       time_prices=np.asarray(prices),real_knot_times=model.gauss[-1][0],pair_score=group[0],pair_low=group[1],pair_high=group[2],pair_ray=group[3])
    del out
    Path(OUT+"-temporary.npy").unlink()
    Path(OUT+".json").write_text(json.dumps(rr,separators=(",",":")))
    print("COMPLETE INDEPENDENT TENSOR AND PHYSICAL REGISTRY",rr,flush=True)
if __name__=="__main__":main()
