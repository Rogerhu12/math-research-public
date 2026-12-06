"""Balanced material derivative readback of the three retained membrane velocities.

Interpolating both XYZ and velocity with the same tensor polynomial reproduces
all six infinitesimal rigid motions before assessing the saved nonrigid fields.
"""
from pathlib import Path
import sys,json
import numpy as np
from scipy.spatial import cKDTree
from math import comb

P=2*np.pi*(1+22*comb(64,32)/2**64)
OMEGA=np.array([.32,-.17,.80])

def hold_coordinates(n,level):
    count=n+9
    s=((np.arange(count)*2048//count+2048//(2*count))%2048)*P/2048
    vv=np.unique(np.r_[np.arange(9)*.30/8,np.linspace(.30,1.10,67),.30,.48,.66,.82,1.10])
    vv=vv[np.r_[True,np.diff(vv)>1.e-7]]
    j=np.where(vv>.30000001)[0];ids=np.unique(np.r_[np.where(vv>.300000001)[0][1::2],j[-1]])
    def grid(k):return np.r_[(np.arange(k)+.5)/k,1.]
    blocks=[('belt',[.225,.2625,.30]),('return',vv[ids]),('vertical',grid(6*level)),
            ('round',grid(9*level)),('roof',grid(13*level)[:-1])]
    reg=[];st=[]
    for key,a in blocks:
        reg.extend([key]*len(a));st.extend(a)
    rr=np.r_[np.repeat(reg,count),['pole']];tt=np.r_[np.repeat(st,count),[1.]];ss=np.r_[np.tile(s,len(reg)),[0.]]
    ix=np.linspace(0,len(rr)-1,min(7000,len(rr)),dtype=int)
    return rr[ix],tt[ix],ss[ix]

def cardinal(x):
    m=len(x);S=max(abs(x));v=x/S
    powers=np.arange(m)[:,None]
    V=v[None,:]**powers
    rhs=np.zeros((m,2));rhs[0,0]=1;rhs[1,1]=1/S
    return np.linalg.solve(V,rhs)

def rows(data,n):
    out={}
    for name in np.unique(data['reg']):
        if name=='pole':continue
        ix=np.flatnonzero(data['reg']==name)
        t=data['st'][ix][::n]
        a=data['P'][ix].reshape(-1,n,3);f=data['V'][ix].reshape(-1,n,3)
        out[name]=t,data['s'][ix][:n],np.concatenate((a,f,np.cross(OMEGA,a)),axis=2)
    return out

def read_sample(groups,name,t,s,n,order,world,n0):
    ts,ss,a=groups[name]
    ds=(ss-s+P/2)%P-P/2
    it=np.argsort(abs(ts-t))[:min(order,len(ts))]
    iu=np.argsort(abs(ds))[:order]
    A=cardinal(ts[it]-t);B=cardinal(ds[iu])
    w=a[it[:,None],iu[None,:]]
    D=np.asarray([np.einsum('i,j,ijk->k',A[:,0],B[:,0],w),
                  np.einsum('i,j,ijk->k',A[:,0],B[:,1],w),
                  np.einsum('i,j,ijk->k',A[:,1],B[:,0],w)])
    d0,d1=D[1:,:3]
    l=np.linalg.norm(d0)
    if l<1e-13:return None
    e0=d0/l;h=d1@e0;cross=d1-h*e0;c=np.linalg.norm(cross)
    if c<1e-13:return None
    e1=cross/c
    def strain(a,b):
        v=a/l;w=(b-h*v)/c
        M=np.array([[v@e0,(v@e1+w@e0)/2],[(v@e1+w@e0)/2,w@e1]])
        return max(abs(np.linalg.eigvalsh(M)))
    nv=np.cross(e0,e1)
    return [strain(D[1,3:6],D[2,3:6]),strain(D[1,6:],D[2,6:]),
            np.linalg.norm(D[0,:3]-world),abs(nv@n0),min(l,c)/max(l,c)]

def pole_sample(raw,order):
    t,s,a=raw['roof'];P0,V0=raw['pole'];ix=np.argsort(1-t)[:order]
    phi=np.arange(0,len(s),max(1,len(s)//24))
    dd=(a[ix[:,None],phi[None,:],:3]-P0).reshape(-1,3)
    ww=(a[ix[:,None],phi[None,:],3:6]-V0).reshape(-1,3)
    x,z=dd[:,0],dd[:,2];sizes=np.maximum([max(abs(x)),max(abs(z))],1e-14);x=x/sizes[0];z=z/sizes[1]
    B=np.stack((x,z,x*x,x*z,z*z,dd[:,1]),axis=1)
    # Fit the actual quadratic graph normal coordinate also; this enforces the
    # cancellation of the normal component of every ambient rigid velocity.
    coeff=np.linalg.lstsq(B,np.c_[ww,np.cross(OMEGA,dd)],rcond=5e-14)[0]
    a,b=coeff[:2]/sizes[:,None]
    def strain(i):
        return np.max(abs(np.linalg.eigvalsh([[a[i],(a[i+2]+b[i])/2],[(a[i+2]+b[i])/2,b[i+2]]])))
    return [strain(0),strain(3),0.,1.,1.]

def report(values,reg):
    res={}
    for name in np.unique(reg):
        J=values[reg==name];finite=np.all(np.isfinite(J),axis=1)
        adm=finite&(J[:,1]<1e-7)&(J[:,2]<.02)&(J[:,3]>.98)
        j=J[adm]
        res[name]=dict(total=len(J),admitted=len(j),max_rigid=float(np.nanmax(J[:,1])),
            max_pos=float(np.nanmax(J[:,2])),min_normal_alignment=float(np.nanmin(J[:,3])),
            median=float(np.median(j[:,0])) if len(j) else None,
            q90=float(np.quantile(j[:,0],.9)) if len(j) else None,
            q99=float(np.quantile(j[:,0],.99)) if len(j) else None,
            peak=float(max(j[:,0])) if len(j) else None)
    return res

def run(z,n,out):
    n=int(n);out=Path(out);out.mkdir(parents=True,exist_ok=True)
    level={96:1,128:2,192:3}[n]
    with np.load(z) as f:data={k:f[k] for k in ('P','N','V','s','st','reg','heldP','heldN','reg_held')}
    reg,t,s=hold_coordinates(n,level)
    if not np.array_equal(reg,data['reg_held']):raise ValueError(('held material ordering',len(reg),len(data['reg_held'])))
    G=rows(data,n);G['pole']=(data['P'][-1],data['V'][-1])
    summary={};records={}
    for order in (3,5):
        vals=[]
        for j,key in enumerate(reg):
            q=(pole_sample(G,order) if key=='pole' else read_sample(G,key,t[j],s[j],n,order,data['heldP'][j],data['heldN'][j]))
            vals.append(q if q is not None else [np.nan]*5)
        val=np.asarray(vals);records[f'stencil_{order}']=val;summary[order]=report(val,reg)
    a=records['stencil_3'];b=records['stencil_5']
    for key in np.unique(reg):
        keep=(reg==key)&(a[:,1]<1e-7)&(b[:,1]<1e-7)&(a[:,2]<.02)&(b[:,2]<.02)&(a[:,3]>.98)&(b[:,3]>.98)
        if np.any(keep):
            err=abs(a[keep,0]-b[keep,0]);summary['agreement_'+key]=[int(sum(keep)),float(np.median(err)),float(np.quantile(err,.9)),float(np.quantile(err,.99))]
    (out/'frozen-velocity-receiver.json').write_text(json.dumps(summary,indent=2))
    np.savez_compressed(out/'frozen-velocity-receiver.npz',reg=reg,t=t,s=s,**records)
    print('BALANCED_RECEIVER',n,json.dumps(summary,separators=(',',':')))
if __name__=='__main__':run(*sys.argv[1:])
