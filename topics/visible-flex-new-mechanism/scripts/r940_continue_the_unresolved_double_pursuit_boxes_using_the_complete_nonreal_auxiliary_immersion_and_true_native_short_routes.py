"""Retain the true donor and classify only previously open double-pursuit boxes by the complete extension."""
import hashlib
import io
import json
import sys
import time
import zipfile
from pathlib import Path
import numpy as np
from flint import arb
from r940_enclose_every_native_signed_ball_and_every_short_chord_of_the_full_twisted_disk_using_intrinsic_routes import subids,root_up,cdiv
from r940_screen_all_two_ended_geodesic_pursuits_at_the_actual_enlarged_cap_scale_using_a_directed_dual_tangent_inequality import read,constants,material_bounds,certify_axis,far_u,axis

S=100000
def residuals(bank,routes,cur,pairs,pars,full,stats):
    if not len(pairs):return pairs
    i,j=pairs.T
    length=routes[cur["lc"][i],cur["lc"][j],(cur["uc"][j]-cur["uc"][i])%256]+cur["reach"][i]+cur["reach"][j]
    good=length<=314120
    # The proved original .82 window already puts geodesic distance below pi/B whenever the whole world chord is short.
    xp,xq=cur["data"][0][i],cur["data"][0][j]
    vv=(xp[:,0]-xq[:,0]);d2=np.zeros(len(i),np.int64)
    for ia in range(4):
        for ib in range(4):
            ww=xp[:,ia]-xq[:,ib];d2=np.maximum(d2,np.einsum("ni,ni->n",ww,ww))
    good|=root_up(d2)+cur["pad"][i]+cur["pad"][j]<164000
    stats[0]+=int(good.sum());i,j,length=i[~good],j[~good],length[~good]
    if not len(i):return np.empty((0,2),dtype=int)
    dx=(cur["data"][0][j].sum(axis=1)-cur["data"][0][i].sum(axis=1)).astype(float)/(4*S)
    ax=axis(dx);ok=certify_axis(cur,i,j,ax,length,pars,True);stats[1]+=int(ok.sum())
    i,j,length,dx=i[~ok],j[~ok],length[~ok],dx[~ok]
    if not len(i):return np.empty((0,2),dtype=int)
    # This is a new optimized *proposal* axis; all support/group tests on it use directed integer dots.
    n0=cur["n"][i]/1e8;n1=cur["n"][j]/1e8
    v=axis(dx)/S
    for k in range(7):
        a=np.sum(v*n0,axis=1)/np.linalg.norm(n0,axis=1);b=np.sum(v*n1,axis=1)/np.linalg.norm(n1,axis=1)
        v=axis(dx+.814*(a/np.sqrt(np.maximum(1e-10,2-a*a)))[:,None]*n0+
                  .814*(b/np.sqrt(np.maximum(1e-10,2-b*b)))[:,None]*n1)/S
    ok=certify_axis(cur,i,j,axis(v),length,pars,True);stats[2]+=int(ok.sum())
    i,j,length,dx,v=i[~ok],j[~ok],length[~ok],dx[~ok],v[~ok]
    if not len(i):return np.empty((0,2),dtype=int)
    length=np.minimum(length,far_u(bank,cur,i,j,4))
    ok=certify_axis(cur,i,j,axis(dx),length,pars)|certify_axis(cur,i,j,axis(v),length,pars)
    stats[3]+=int(ok.sum())
    return np.column_stack([i[~ok],j[~ok]])

def classify(bank,routes,prevdat,pars,boundary,out):
    dr=int(prevdat["dr"]);du=int(prevdat["du"]);pending=prevdat["pairs"]
    levels=[(dr,du)] if boundary else [(dr,du),(4,16),(2,8),(1,4),(1,2),(1,1)]
    prev=None;records=[]
    for ix,(dr,du) in enumerate(levels):
        cur=material_bounds(bank,dr,du,boundary)
        new=[];before=len(pending);stats=np.zeros(4,np.int64);considered=0
        for b in np.array_split(pending,1+len(pending)//1400):
            if prev is not None:
                a=subids(b[:,0],prev,cur,boundary);d=subids(b[:,1],prev,cur,boundary)
                b=np.stack([np.broadcast_to(a[:,:,None],(len(a),a.shape[1],d.shape[1])),
                            np.broadcast_to(d[:,None,:],(len(a),a.shape[1],d.shape[1]))],axis=-1).reshape(-1,2)
            considered+=len(b)
            for bb in np.array_split(b,1+len(b)//4000):
                remain=residuals(bank,routes,cur,bb,pars,not boundary,stats)
                if len(remain):new.append(remain)
        pending=np.vstack(new) if new else np.empty((0,2),dtype=int)
        rec=dict(dr=dr,du=du,old=before,considered=considered,saved=stats.tolist(),remaining=len(pending))
        records.append(rec);print("COMPLETE_AUXILIARY_PURSUIT",boundary,rec,flush=True);prev=cur
        if not len(pending) or len(pending)>800000:break
    np.savez_compressed(out/("remaining-rim.npz" if boundary else "remaining-whole.npz"),pairs=pending,dr=dr,du=du)
    return records

def main(c,out):
    start=time.perf_counter()
    B=arb(100010042)/10**8
    if not arb(314120)/S*B<arb.pi():raise ArithmeticError("auxiliary length threshold")
    kapre=arb(1)/10;kapim=arb(1)/25
    x=1-16*kapre;y=16*kapim;mod=(x*x+y*y).sqrt()
    realw=((mod+x)/(2*mod**2)).sqrt()
    if not realw<arb(1)/2:raise ArithmeticError("global radial amplitude monotonicity")
    bank=read("input-native.zip",c["bank"],"directed-native-entire-disk-and-both-normal-centers.npz",["X","N","eX_N","cell_derivative_upper"])
    costs=read("input-costs.zip",c["routes"],"directed-intrinsic-native-route-costs.npz",["costs"])["costs"]
    rec={}
    for boundary,name in ((True,"rim"),(False,"all")):
        prev=read("input-prev.zip",c["previous"],"remaining-pursuit-"+name+".npz",["pairs","dr","du"])
        rec[name]=classify(bank,costs,prev,constants(),boundary,out)
    rec.update(seconds=time.perf_counter()-start,actual_Re_w4=str(realw),scope="Every algebraically classified cell has no obstruction from this two-ended pursuit comparison. The independent whole closed initial metric remains subject to its own PDE and path constraints.")
    (out/"summary.json").write_text(json.dumps(rec,indent=2))
    print("AUXILIARY_FREE_GEODESICS_FINAL",rec["rim"][-1]["remaining"],rec["all"][-1]["remaining"],rec["seconds"],flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
