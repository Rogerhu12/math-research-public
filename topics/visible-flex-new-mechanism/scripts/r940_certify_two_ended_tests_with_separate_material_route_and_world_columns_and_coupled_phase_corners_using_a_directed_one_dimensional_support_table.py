"""Certify two-ended native comparisons from full products with distinct world and intrinsic indices."""
import json,sys,time
from pathlib import Path
import numpy as np
from flint import arb
from r940_enclose_every_native_signed_ball_and_every_short_chord_of_the_full_twisted_disk_using_intrinsic_routes import arrays,subids,root_up,cdiv,upper
from r940_screen_all_two_ended_geodesic_pursuits_at_the_actual_enlarged_cap_scale_using_a_directed_dual_tangent_inequality import read,axis
S=100000; R=81400
def constants():
    # On each subinterval the maximum of sigma*sin(a)+cos(a)-1-k*a
    # is bounded by the larger endpoint value plus h^2/4 (absolute second derivative <=2).
    steps=128;unit=10**9;hi=[];co=[];al=[]
    def cap(x):
        v=int(np.ceil(float(x.upper())*unit))+1
        if not x<arb(v)/unit:raise ArithmeticError("upper table")
        return v
    for l in range(steps+1):
        t=arb.pi()*l/(4*steps)
        hi.append(cap(t.sin()));co.append(cap(t.cos()-1));al.append(-cap(-t))
    hi=np.array(hi,np.int64);co=np.array(co,np.int64);al=np.array(al,np.int64)
    error=cdiv(unit*22**2,4*(7*4*steps)**2)
    rows=[]
    for j in range(25):
        pk=576-j*j;qk=576+j*j;z=arb(j)/24
        cosine=arb(pk)/qk;s=2*z/(1+z*z)
        kin=cdiv(pk*S,qk);cost=upper(2*arb(R)/S*(s-2*z.atan()*cosine))
        table=[]
        for ix in range(201):
            if ix*qk<=200*pk:v=0
            else:
                num=ix*qk*hi+200*qk*co-200*pk*al
                tick=cdiv(int(num.max()),200*qk)+error
                v=max(0,cdiv(R*tick,unit))
            table.append(v)
        rows.append((kin,cost,np.asarray(table,dtype=np.int64)))
    return rows
def frame(bank,dr,du,rim):
    a=arrays(bank,dr,du,rim)
    start=np.full(len(a["u"]),256) if rim else np.repeat(np.arange(0,256,dr),1024//du)
    end=start if rim else start+dr
    mid=(start+end)//2;mu=(a["u"]+du//2)%1024
    if not np.all(a["uc"]==((2*a["u"]+du+4)//8)%256):raise AssertionError("route center corrupted")
    route_du=((a["u"]+du//2-4*a["uc"]+512)%1024)-512
    if np.max(np.abs(route_du))>3:raise AssertionError("route/world coordinate mismatch")
    rad=root_up(cdiv(4*np.maximum(mid-start,end-mid)*S,256)**2+
                cdiv(4*end*44*cdiv(du,2)*S,256*7*1024)**2)
    dd=bank["cell_derivative_upper"]; B=np.repeat([int(dd[min(l,255):max(min(l,255)+1,min(256,l+dr)),4].max()) for l in np.unique(start)],a["nu"])
    en=cdiv(bank["eX_N"][mid,mu,1],1000)+cdiv(rad*B,10**8)+1
    a.update(start=start,end=end,world_u=mu,world_r=mid,n=bank["N"][mid,mu],nerr=en,
      cr=np.stack([start,start,end,end],axis=1),cu=np.column_stack([a["u"],(a["u"]+du)%1024,a["u"],(a["u"]+du)%1024]))
    return a
def canonical(pairs,n):
    quarter=n//4
    x,y=pairs[:,0],pairs[:,1]
    rx,ux=np.divmod(x,n);ry,uy=np.divmod(y,n)
    # Quarter rotations and swapping both endpoints preserve every distance, radius and phase shift.
    a=rx*n+ux%quarter;b=ry*n+(uy-ux//quarter*quarter)%n
    d=ry*n+uy%quarter;e=rx*n+(ux-uy//quarter*quarter)%n
    rev=(d<a)|((d==a)&(e<b))
    p=np.column_stack([np.where(rev,d,a),np.where(rev,e,b)])
    return np.unique(p,axis=0)
def far_corners(bank,f,i,j,steps):
    r=f["cr"];u=f["cu"];X=bank["X"];dd=bank["cell_derivative_upper"];out=[]
    for h in range(4):
        for g in range(4):
            lp,lq=r[i,h],r[j,g];up,uq=u[i,h],u[j,g];mx=np.zeros(len(i),np.int64)
            for k in range(-128,129,steps):
                dx=(X[lq,(uq+k)%1024]-X[lp,(up+k)%1024]+500)//1000
                # rounding of a 3-vector is less than one S unit.
                val=root_up((dx*dx).sum(1))+1
                mx=np.maximum(mx,val)
            interp=cdiv((dd[np.minimum(lp,255),3]+dd[np.minimum(lq,255),3])*(44*steps)**2,
                         8*(7*1024)**2*1000)
            # Corner bank position errors are already included in each material interpolation pad.
            out.append(mx+interp)
    return np.column_stack(out)
def classify_batch(bank,routes,f,p,pars,deep,stats):
    i,j=p.T
    length=routes[f["lc"][i],f["lc"][j],(f["uc"][j]-f["uc"][i])%256]+f["reach"][i]+f["reach"][j]
    done=(length<=314120)|(deep[f["end"][i]]&deep[f["end"][j]])
    stats[0]+=int(done.sum());i,j,length=i[~done],j[~done],length[~done]
    if not len(i):return np.empty((0,2),np.int64)
    x=f["data"][0];d=(x[j,None,:,:]-x[i,:,None,:]).reshape(len(i),16,3)
    pad=f["pad"][i]+f["pad"][j]
    done=root_up(np.max((d*d).sum(2),axis=1))+pad<164000
    stats[1]+=int(done.sum());i,j,length,d,pad=i[~done],j[~done],length[~done],d[~done],pad[~done]
    if not len(i):return np.empty((0,2),np.int64)
    dx=d.mean(axis=1)/S
    vm=axis(dx)/S
    n0=f["n"][i]/1e8;n1=f["n"][j]/1e8
    def proposal(v,weight):
        for rep in range(4):
            a=np.sum(v*n0,axis=1);b=np.sum(v*n1,axis=1)
            v=axis(dx+weight*.814*((a/np.sqrt(np.maximum(.5,2-a*a)))[:,None]*n0+
                                    (b/np.sqrt(np.maximum(.5,2-b*b)))[:,None]*n1))/S
        return axis(v)
    axes=[axis(dx),proposal(vm,1),proposal(vm,.45)]
    def certificate(v,far,rows):
        vh=root_up((v*v).sum(1));vl=np.maximum(vh-2,1)
        dn=np.einsum("nij,nj->ni",d,v)
        lo=np.where(dn>=0,dn//vh[:,None],dn//vl[:,None])-pad[:,None]
        tg=[]
        for h in (i,j):
            nn=np.abs(np.einsum("ni,ni->n",f["n"][h],v))//(vh*1000)
            t=root_up(S*S-np.clip(nn-f["nerr"][h],0,S)**2)
            tg.append(np.minimum(200,cdiv(t,500)))
        ok=np.zeros(len(i),bool)
        for k,cost,tab in rows:
            required=cost+tab[tg[0]]+tab[tg[1]]
            ok|=np.min(lo-cdiv(k*far,S),axis=1)>=required
        return ok
    good=np.zeros(len(i),bool)
    for v in axes[:2]:good|=certificate(v,length[:,None],pars[-1:])
    stats[2]+=int(good.sum())
    if good.all():return np.empty((0,2),np.int64)
    i,j,length,d,pad=i[~good],j[~good],length[~good],d[~good],pad[~good]
    axes=[v[~good] for v in axes]
    far=far_corners(bank,f,i,j,16)+pad[:,None]
    # If the exact native route length l can be longer than pi/B, the far chord F suffices
    # whenever l+F <= 2pi/B. The sine lower bound at l+h uses its reflected endpoint.
    good=length+np.max(far,axis=1)<=628240
    stats[3]+=int(good.sum())
    far=np.minimum(far,length[:,None])
    for v in axes:good|=certificate(v,far,pars)
    stats[4]+=int(good.sum())
    return np.column_stack([i[~good],j[~good]])
def run(bank,routes,pars,deep,rim,out):
    levels=[(1,v) for v in (64,32,16,8,4,2,1)] if rim else [(16,64),(8,32),(4,16),(2,8),(1,4),(1,2),(1,1)]
    prev=None;p=None;records=[]
    for dr,du in levels:
        f=frame(bank,dr,du,rim);n=f["nu"];stats=np.zeros(5,np.int64);left=[];total=0;raw=0
        if prev is None:
            i,j=np.triu_indices(len(f["start"]));blocks=[np.column_stack([i,j])]
        else:
            blocks=[]
            for q in np.array_split(p,1+len(p)//13000):
                a=subids(q[:,0],prev,f,rim);b=subids(q[:,1],prev,f,rim)
                blocks.append(np.stack([np.broadcast_to(a[:,:,None],(len(q),a.shape[1],b.shape[1])),
                                        np.broadcast_to(b[:,None,:],(len(q),a.shape[1],b.shape[1]))],axis=-1).reshape(-1,2))
        for q in blocks:
            raw+=len(q);q=canonical(q,n);total+=len(q)
            for z in np.array_split(q,1+len(q)//1200):
                h=classify_batch(bank,routes,f,z,pars,deep,stats)
                if len(h):left.append(h)
        p=np.unique(np.vstack(left),axis=0) if left else np.empty((0,2),np.int64)
        row=dict(dr=dr,du=du,raw=raw,canonical=total,account=stats.tolist(),remaining=len(p))
        records.append(row);print("NATIVE_TWO_ENDED_TRUE_COLUMNS",rim,row,flush=True);prev=f
        if not len(p) or len(p)>180000:break
    np.savez_compressed(out/("still-open-rim.npz" if rim else "still-open-disk.npz"),pairs=p,dr=dr,du=du)
    return records
def main(c,out):
    t=time.perf_counter();B=arb(100010042)/10**8; pars=constants()
    if not 314120*B/100000<arb.pi():raise AssertionError("auxiliary threshold")
    bank=read("input-native.zip",c["bank"],"directed-native-entire-disk-and-both-normal-centers.npz",["X","N","eX_N","cell_derivative_upper"])
    costs=read("input-costs.zip",c["routes"],"directed-intrinsic-native-route-costs.npz",["costs"])["costs"]
    deep=np.array([bool(((4*B).asinh()-(arb(i)*B/64).asinh())/B>arb(R)/S*arb.pi()/4) for i in range(257)])
    result={}
    for rim,name in ((True,"rim"),(False,"disk")):
        result[name]=run(bank,costs,pars,deep,rim,out)
    result["seconds"]=time.perf_counter()-t;result["scope"]="Entire original products regenerated with separate 256-route and 1024-world angular coordinates. Array intervals and phase supports are fully directed; strictly positive results only for classified products."
    (out/"summary.json").write_text(json.dumps(result,indent=2));print("GENUINE_NATIVE_PURSUIT_ACCOUNT",json.dumps(result),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
