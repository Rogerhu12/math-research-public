"""Directed upper bound on the power of every two-ended pursuer at the scale of the enlarged cap."""
import hashlib
import io
import json
import sys
import time
import zipfile
from pathlib import Path

import numpy as np
from flint import arb,ctx
from r940_enclose_every_native_signed_ball_and_every_short_chord_of_the_full_twisted_disk_using_intrinsic_routes import arrays,subids,root_up,cdiv,upper
ctx.prec=144
S=100000
R=81400
B=arb(100010042)/10**8

def read(name,info,member,fields):
    blob=Path(name).read_bytes()
    if len(blob)!=info[0] or hashlib.sha256(blob).hexdigest()!=info[1]:raise ArithmeticError(name)
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        p=next(a for a in z.namelist() if a.endswith(member))
        with np.load(io.BytesIO(z.read(p))) as ar:return {k:ar[k] for k in fields}

def constants():
    # theta=2 atan(j/24). The k term is rounded up in Fk and down in the tangent speed.
    out=[]
    for j in range(25):
        t=arb(j)/24
        k=(1-t*t)/(1+t*t);si=2*t/(1+t*t)
        kklo=(24*24-j*j)*S//(24*24+j*j)
        kkhi=cdiv((24*24-j*j)*S,24*24+j*j)
        free=upper(2*arb(R)/S*(si-2*t.atan()*k))
        out.append((kklo,kkhi,free))
    return out

def material_bounds(bank,dr,du,boundary):
    cur=arrays(bank,dr,du,boundary)
    l0=np.full(len(cur["u"]),256) if boundary else np.repeat(np.arange(0,256,dr),1024//du)
    l1=l0 if boundary else l0+dr
    lr=(l0+l1)//2;uc=(cur["u"]+du//2)%1024
    dl=np.maximum(lr-l0,l1-lr);da=cdiv(du,2)
    # Physical distance from this real node to every material point of the cell.
    rad=cdiv(4*dl*S,256)+cdiv(4*l1*44*da*S,256*7*1024)
    en=cdiv(bank["eX_N"][lr,uc,1],1000)+cdiv(1000101*rad,1000000)+1
    # The real angular displacement is common to p and q. Its second derivative has the bank bound.
    rr=np.minimum(lr,255)
    cur.update(lr=lr,uc=uc,rhi=l1,n=bank["N"][lr,uc],
               nerr=en,radius=rad,duu=bank["cell_derivative_upper"][rr,3])
    return cur

def far_u(bank,cur,i,j,d):
    step=16 if d<3 else 8
    mx=np.zeros(len(i),dtype=np.int64);lr,ua=cur["lr"],cur["uc"]
    for k in range(-128,129,step):
        a,b=(ua[i]+k)%1024,(ua[j]+k)%1024
        vec=(bank["X"][lr[j],b]-bank["X"][lr[i],a]+500)//1000
        length=root_up((vec*vec).sum(axis=1))+2
        eps=cdiv(bank["eX_N"][lr[i],a,0]+bank["eX_N"][lr[j],b,0],1000)
        mx=np.maximum(mx,length+eps)
    interp=cdiv((cur["duu"][i]+cur["duu"][j])*(44*step)**2,8*(7*1024)**2*1000)
    return mx+cur["radius"][i]+cur["radius"][j]+interp+1

def certify_axis(cur,i,j,axis,length,pars,only_zero=False):
    # Arbitrary proposed axes may come from floats. All certificates below use their exact integers.
    sc=root_up((axis*axis).sum(axis=1));good=sc>0;ss=np.maximum(sc,1)
    xp=cur["data"][0][i];xq=cur["data"][0][j]
    low=(np.min(np.einsum("nik,nk->ni",xq,axis),axis=1)-np.max(np.einsum("nik,nk->ni",xp,axis),axis=1))//ss
    low-=cur["pad"][i]+cur["pad"][j]
    tang=[]
    for k in (i,j):
        dn=np.abs(np.einsum("ni,ni->n",cur["n"][k],axis))//(ss*1000)
        nah=np.clip(dn-cur["nerr"][k],0,S)
        tang.append(root_up(S*S-nah*nah))
    fit=np.zeros(len(i),dtype=bool)
    for klo,khi,cost in (pars[-1:] if only_zero else pars):
        z1=np.maximum(tang[0]-klo,0);z2=np.maximum(tang[1]-klo,0)
        hyp=root_up(S*S+z1*z1)+root_up(S*S+z2*z2)-2*S
        right=cost+cdiv(length*khi,S)+cdiv(R*hyp,S)
        fit|=low>=right
    return fit&good

def axis(d):
    return np.rint(100000*d/np.maximum(np.linalg.norm(d,axis=1),1e-30)[:,None]).astype(np.int64)

def test(bank,routes,pars,out,boundary):
    levels=([(1,k) for k in [64,32,16,8,4,2,1]] if boundary else
            [(16,64),(8,32),(4,16),(2,8),(1,4),(1,2),(1,1)])
    rec=[];pending=None;prev=None
    for lv,(dr,du) in enumerate(levels):
        cur=material_bounds(bank,dr,du,boundary);n=len(cur["pad"])
        if pending is None:
            i,j=np.triu_indices(n);pairs=np.column_stack([i,j])
        else:
            i=subids(pending[:,0],prev,cur,boundary);j=subids(pending[:,1],prev,cur,boundary)
            pairs=np.stack([np.broadcast_to(i[:,:,None],(len(i),i.shape[1],j.shape[1])),
                            np.broadcast_to(j[:,None,:],(len(i),i.shape[1],j.shape[1]))],axis=-1).reshape(-1,2)
        pending=[];stats=np.zeros(4,dtype=np.int64)
        for aa in np.array_split(pairs,1+len(pairs)//4000):
            i,j=aa.T
            length=routes[cur["lc"][i],cur["lc"][j],(cur["uc"][j]-cur["uc"][i])%256]+cur["reach"][i]+cur["reach"][j]
            # Exact universal near-diagonal lemma, independent of phase, tangent order and both step lengths.
            keep=length>65000;stats[0]+=np.count_nonzero(~keep)
            if not keep.any():continue
            i,j,length=i[keep],j[keep],length[keep]
            dx=cur["data"][0][j].sum(axis=1)-cur["data"][0][i].sum(axis=1)
            ax=axis(dx);ok=certify_axis(cur,i,j,ax,length,pars,True);stats[1]+=np.count_nonzero(ok)
            if ok.all():continue
            i,j,length,ax=i[~ok],j[~ok],length[~ok],ax[~ok]
            length=np.minimum(length,far_u(bank,cur,i,j,lv))
            ok=certify_axis(cur,i,j,ax,length,pars)
            stats[2]+=np.count_nonzero(ok)
            if ok.all():continue
            i,j,length,ax=i[~ok],j[~ok],length[~ok],ax[~ok]
            dd=ax.astype(float)/S;np0=cur["n"][i]/1e8;nq=cur["n"][j]/1e8
            pp=np.sign((dd*np0).sum(axis=1))[:,None]*np0;qq=np.sign((dd*nq).sum(axis=1))[:,None]*nq
            ok=np.zeros(len(i),bool)
            for a,b in [(.30,.30),(.55,.55),(.25,0),(0,.25),(.7,0),(0,.7)]:
                ok|=certify_axis(cur,i,j,axis(dd+a*pp+b*qq),length,pars)
            stats[3]+=np.count_nonzero(ok)
            if not ok.all():pending.append(np.column_stack([i[~ok],j[~ok]]))
        pending=np.vstack(pending) if pending else np.empty((0,2),dtype=np.int64)
        row=dict(dr=dr,du=du,considered=len(pairs),classified=stats.tolist(),remaining=len(pending))
        rec.append(row);print("TRUE_ALL_PURSUIT_PATCHES",boundary,row,flush=True)
        prev=cur
        if len(pending)==0 or len(pending)>75000:break
    np.savez_compressed(out/("remaining-pursuit-rim.npz" if boundary else "remaining-pursuit-all.npz"),pairs=pending,dr=dr,du=du)
    return rec

from r940_pursue_both_actual_geodesic_feet_from_the_nonreal_twisted_disk_and_prove_a_completion_obstruction_from_directed_world_data import proposals,choose,directed,uppernorm,true_lower,dot

def strict_actual(a,bank):
    px,pu,qx,qu,k=a["mat"];R=arb(8133237)/10**7;ee=bank["eX_N"]
    P=directed(bank,ee,"X",px,pu);Q=directed(bank,ee,"X",qx,qu);N=directed(bank,ee,"N",px,pu);M=directed(bank,ee,"N",qx,qu)
    PF=directed(bank,ee,"X",px,(pu+k)%1024);QF=directed(bank,ee,"X",qx,(qu+k)%1024)
    low=true_lower([b-a for a,b in zip(PF,QF)])*((arb(999999)/1000001).sqrt())
    added=arb(0);ds=[];world=[]
    for x,n,vec,num in zip((P,Q),(N,M),a["world_directions_integer"],a["tanhalf_num"]):
        v=[arb(int(vv))/10**6 for vv in vec]
        z=dot(n,v);v=[a-z*b for a,b in zip(v,n)];unit=dot(v,v).sqrt()
        if not unit>arb(1)/100:raise ArithmeticError("singular proposed tangent")
        v=[b/unit for b in v];t=arb(num)/20
        ds.append(2*R*t.atan());sn=2*t/(1+t*t);om=2*t*t/(1+t*t);added+=R*om
        world.append([b+R*sn*vv for b,vv in zip(x,v)])
    dist=uppernorm([b-a for a,b in zip(world[0],world[1])])+added
    residual=low-ds[0]-ds[1]
    if residual>=R*arb.pi():wall=2*R
    elif residual>0:wall=2*R*(residual.lower()/(2*R)).sin().lower()
    else:wall=arb(0)
    a.update(far_chord_lower=str(true_lower([b-a for a,b in zip(PF,QF)])),near_chord_upper=str(uppernorm([b-a for a,b in zip(P,Q)])),
        pursued_chord_upper=str(dist),remaining_intrinsic_lower=str(residual),required_chord_lower=str(wall),
        strictly_rejected=bool(wall>dist),strict_gap=str(wall-dist),signed_rim_angles=[str(s) for s in ds])
    return a


def main(c,out):
    start=time.perf_counter()
    bank=read("input-native.zip",c["bank"],"directed-native-entire-disk-and-both-normal-centers.npz",["X","N","eX_N","cell_derivative_upper"])
    routes=read("input-costs.zip",c["routes"],"directed-intrinsic-native-route-costs.npz",["costs"])["costs"]
    X=bank["X"]/1e8;N=bank["N"]/1e8;rmin=.8133237
    allrows=proposals(X,N,rmin,8,16)
    oldpair=[(0,256,496,256,0,k) for k in (-128,-96,-64,64,96,128)]
    selected=[strict_actual(v,bank) for v in choose(allrows,X,N,rmin)]
    original=[strict_actual(v,bank) for v in choose(oldpair,X,N,rmin)]
    (out/"two-ended-pursuit-of-selected-actual-cap.json").write_text(json.dumps(dict(selected=selected,original=original),indent=2))
    print("REPRICE_ACTUAL_D_CAP_PURSUIT",selected[0]["strict_gap"],original[0]["strict_gap"],sum(i["strictly_rejected"] for i in selected+original),flush=True)
    rad=arb(81365)/100000+arb(0,arb(35)/100000);L=arb(65)/100
    gate=(1/rad**2-B**2)/24-L**2/(1920*rad**4)-L/(64*rad**3)
    if not gate>0:raise ArithmeticError("local uniform scalar")
    pars=constants()
    rim=test(bank,routes,pars,out,True);whole=test(bank,routes,pars,out,False)
    res=dict(rim=rim,whole=whole,local_coefficient=str(gate),seconds=time.perf_counter()-start,
             scope="This directed dual proves that the specified geodesic ball comparison cannot reject a pair. It does not construct the closed common-metric extension.")
    (out/"summary.json").write_text(json.dumps(res,indent=2))
    print("PROVED_OR_RETAINED_DOUBLE_PURSUITS",rim[-1]["remaining"],whole[-1]["remaining"],res["seconds"],flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))