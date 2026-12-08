"""Separate arbitrary physical source radii from arithmetic on the retained signed P6 loads."""
from pathlib import Path
import hashlib
import json
import sys
import numpy as np
from r596_selected_meridian_adjoint import gauss10
from r508_material_scalar import Ball

SHA=['43ea3d17e48d3889f087131459bc7b76bbf0d0de6d6963b0217bf7910f6ba09a',
     '7303daad35e1c51d20ec7a5b174f82034f8cb5c43938936b17aca201c9a0eeb9',
     '27af9a34c596052ca0e76d604b28c367f8c0c03444c7a47aabac447d218eb45a']

def read(folder,band):
    tag,start,end,idx={'low':('packed',0,25,0),'middle':('tail',25,47,1),'high':('force',47,355,2)}[band]
    rows=[]
    for f in sorted((folder/'in').rglob(tag+'-*.json')):
        boxes=json.loads(f.read_text())
        x=np.memmap(f.with_suffix('.bin'),dtype='<f8',mode='r',shape=(len(boxes),end-start,10))
        rows.extend((float(r[0]),float(r[1]),x[k]) for k,r in enumerate(boxes))
    rows.sort(key=lambda r:r[0])
    assert rows and all(a[1]==b[0] for a,b in zip(rows,rows[1:]))
    path=next((folder/'retained').rglob('body.bin'))
    with path.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==SHA[idx]
    original=np.memmap(path,'<f8','r',8,(4119,7,end-start))
    return np.arange(start,end),rows,original

def run(folder,band):
    j,rows,old=read(folder,band)
    ff=next(folder.rglob('nodes.npy'))
    with ff.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()=='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'
    nodes=np.load(ff);assert rows[0][0]==nodes[0] and rows[-1][1]==nodes[-1]
    omega=1+9*j*j;m=np.where(j,.5,1.);nodes10=gauss10();x,w=[Ball(z.c[:,:,0],z.r[:,:,0]) for z in nodes10];one=Ball(np.ones_like(x.c))
    pos=0;sectors=np.zeros((4,len(j)))
    for cell,(left,right) in enumerate(zip(nodes[:-1],nodes[1:])):
        h=Ball(right)-left;a=left
        moment=[Ball(np.zeros(len(j))) for _ in range(7)]
        P=[Ball(np.zeros(len(j))) for _ in range(5)];q2=np.zeros(len(j))
        model=np.zeros(len(j));modelZ=np.zeros(len(j))
        while a<right:
            l,r,c=rows[pos];b=min(r,right);assert l<=a<b<=r
            dh=Ball(b)-a
            loc=lambda u,v:((Ball(a)-u)+(Ball(b)-v)+dh*x)/(Ball(v)-u)
            z=loc(l,r);t=loc(left,right)
            v=Ball(c[:,8])
            for k in range(7,-1,-1):v=v*z+c[:,k]
            v=-v
            L=[one,t]
            for k in range(2,7):L.append(((2*k-1)*t*L[-1]-(k-1)*L[-2])/k)
            basis=[(1-t)/2,(1+t)/2]+[(L[k]-L[k-2])/(2*k-1) for k in range(2,7)]
            for k,bi in enumerate(basis):
                moment[k]=moment[k]+(w*bi*v).sum(axis=0)*dh/2
            for k in range(5):P[k]=P[k]+(w*L[k]*v).sum(axis=0)*dh/2
            q2+=((w*v*v).sum(axis=0)*dh/2).mag()*(1+3e-12)+1e-175
            rr=c[:,9]
            assert np.min(rr)>=0
            model+=dh.mag()*rr**2/(m*omega)*(1+3e-12)+1e-175
            modelZ+=dh.mag()*rr**2/(m*np.maximum(omega,(11/h.mag())**2))*(1+3e-12)+1e-175
            a=b
            if b==r:pos+=1
        wt=[m*omega*h.mag()/56]*2+[4*m/(h.mag()*(2*k-1)) for k in range(2,7)]
        # Compare the isolated signed polynomial integral with the literal
        # retained array; the arbitrary material remainder is budgeted in its
        # own physical space, independently of the trial basis.
        ar=sum((z-old[cell,k]).mag()**2/wt[k] for k,z in enumerate(moment))
        lower=sum((2*k+1)*np.maximum(0.,np.abs(z.c)-z.r)**2 for k,z in enumerate(P))*(1-2e-12)/h.mag()
        comp=np.maximum(0.,q2-lower)/(m*np.maximum(omega,(11/h.mag())**2))
        sectors+=np.stack([ar,model,comp,modelZ])*(1+2e-11)+1e-175
    assert pos==len(rows)
    results={}
    for a in [int(j[0]),129,257,300,333]:
        if a<j[0] or a>j[-1]:continue
        results[str(a)]=(np.sqrt(sectors[:,j>=a].sum(axis=1))*(1+5e-10)+1e-140).tolist()
    print('PHYSICAL_SIGNED_FORCE_MODEL',json.dumps(dict(band=band,rows=len(rows),ranges=results)),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),sys.argv[2])
