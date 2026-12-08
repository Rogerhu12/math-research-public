"""Price the new physical force on the complete continuous P6 radial complement."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball
from r596_selected_meridian_adjoint import gauss10

def integral_center(co,z):
    a=Ball(co[:,8])/9
    for k in range(7,-1,-1):a=a*z+Ball(co[:,k])/(k+1)
    return z*a

def run(root,high):
    j=np.arange(47,355) if high else np.arange(25)
    field="force" if high else "packed"
    files=list((root/"force").rglob(field+"-*.json"))
    if len(files)!=16:raise ValueError("missing signed physical section")
    tape=[]
    for p in files:
        rows=json.loads(p.read_text());f=p.with_suffix(".bin")
        if f.stat().st_size!=len(rows)*len(j)*80:raise ValueError("wrong harmonic normalization")
        co=np.memmap(f,"<f8","r",shape=(len(rows),len(j),10))
        tape.extend((l,r,co[k]) for k,(l,r,*_) in enumerate(rows))
    tape.sort(key=lambda r:r[0])
    mesh=next((root/"mesh").rglob("nodes.npy"))
    if hashlib.sha256(mesh.read_bytes()).hexdigest()!="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff":raise ValueError("different material time")
    nodes=np.load(mesh);h=np.diff(nodes)
    if tape[0][0]!=nodes[0] or tape[-1][1]!=nodes[-1] or any(a[1]!=b[0] for a,b in zip(tape,tape[1:])):raise ValueError("incomplete physical meridian")
    zeros=lambda:Ball(np.zeros(len(j)))
    gl,gw=gauss10();x,w=[Ball(t.c[:,:,0],t.r[:,:,0]) for t in (gl,gw)]
    m=np.where(j,.5,1.);om=1+9*j*j
    cost=np.zeros((len(h),len(j),3));pos=0
    for i,(a,b) in enumerate(zip(nodes[:-1],nodes[1:])):
        width=Ball(b)-a;at=a;shift=zeros()
        full=[zeros(),zeros()];mom=[[zeros() for k in range(6)] for n in range(2)]
        rad=np.zeros(len(j))
        while at<b:
            L,R,c=tape[pos];end=min(R,b);dh=Ball(end)-at
            assert L<=at<end<=R and np.min(c[:,9])>=0
            local=lambda t,u:((Ball(at)-t)+(Ball(end)-u)+dh*x)/(Ball(u)-t)
            tt=local(a,b);z=local(L,R);scale=(Ball(R)-L)/2
            z0=(Ball(at)-L)/scale-1;z1=(Ball(end)-L)/scale-1
            v=Ball(c[:,8])
            for k in range(7,-1,-1):v=v*z+c[:,k]
            iv0=integral_center(c,z0)
            iv=shift+scale*(integral_center(c,z)-iv0)
            shift=shift+scale*(integral_center(c,z1)-iv0)
            legs=[Ball(np.ones_like(tt.c)),tt]
            for k in range(2,6):legs.append(((2*k-1)*tt*legs[-1]-(k-1)*legs[-2])/k)
            for k,f in enumerate((v,iv)):
                pair=w*dh*f/2
                full[k]=full[k]+(pair*f).sum(axis=0)
                for n in range(5+k):mom[k][n]=mom[k][n]+(pair*legs[n]).sum(axis=0)
            rad+=dh.mag()*c[:,9]**2*(1+2e-12)+1e-160
            at=end
            if at==R:pos+=1
        factor=np.maximum(om,(11/width.mag())**2)
        for k in range(2):
            sub=sum((2*n+1)*np.maximum(0.,abs(z.c)-z.r)**2 for n,z in enumerate(mom[k][:5+k]))*(1-3e-12)/width.mag()
            cost[i,:,k]=np.maximum(0.,full[k].mag()-sub)/(m*(factor if k==0 else 1.))*(1+1e-10)+1e-155
        cost[i,:,2]=rad/(m*factor)*(1+1e-10)+1e-155
    if pos!=len(tape):raise ValueError("unused end panel")
    nominal=np.minimum(cost[:,:,0],cost[:,:,1])
    z=(np.sqrt(nominal)+np.sqrt(cost[:,:,2]))**2
    out=root/("complement-"+field+".npz");np.savez_compressed(out,nodes=nodes,order=j,cellZ2=z*(1+1e-9))
    print(json.dumps(dict(range=[int(j[0]),int(j[-1])],sourceCells=len(tape),oldProjection=float(np.sqrt(cost[:,:,0].sum())*(1+1e-9)),primitiveProjection=float(np.sqrt(cost[:,:,1].sum())*(1+1e-9)),model=float(np.sqrt(cost[:,:,2].sum())*(1+1e-9)),combined=float(np.sqrt(z.sum())*(1+1e-9)),sha=hashlib.sha256(out.read_bytes()).hexdigest())),flush=True)

if __name__=="__main__":run(Path(sys.argv[1]),sys.argv[2]=="high")
