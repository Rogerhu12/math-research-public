"""Price the exterior angular output using every stored signed material harmonic."""
import hashlib,json,mmap,struct,sys
from pathlib import Path
import numpy as np

def digest(p):
    with p.open("rb") as src:return hashlib.file_digest(src,"sha256").hexdigest()

def bank(paths,nodes):
    bank=np.zeros((len(nodes)-1,4,709));error=np.zeros((len(nodes)-1,4));coverage=[]
    for file in paths:
        with file.open("rb") as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as mm:
            if mm[:10]!=b'MTERM001\x08\x04':raise ValueError("invalid signed bank")
            off=10;start=None;last=None
            while off<len(mm):
                l,r,*err=struct.unpack_from('<10d',mm,off);off+=80
                if not (l<r and min(err)>=0 and (last is None or l==last)):raise ValueError("bank gap")
                if start is None:start=l
                last=r
                terms=np.zeros((4,709))
                for k in range(8):
                    for t in range(4):
                        width=struct.unpack_from('<H',mm,off)[0];off+=2
                        if width>709:raise ValueError("unpriced angular coefficient")
                        if k<4:terms[k,:width]+=abs(np.frombuffer(mm,'<f8',width,off))
                        off+=8*width
                i=np.searchsorted(nodes,l,'right')-1;j=np.searchsorted(nodes,r,'left')
                if not 0<=i<j<len(nodes):raise ValueError("material time outside mesh")
                bank[i:j]=np.maximum(bank[i:j],terms)
                error[i:j]=np.maximum(error[i:j],err[:4])
            if off!=len(mm):raise ValueError("bank trailer")
            coverage.append((start,last))
    coverage.sort()
    if coverage[0][0]!=nodes[0] or coverage[-1][1]!=nodes[-1] or any(a[1]!=b[0] for a,b in zip(coverage,coverage[1:])):raise ValueError("missing time section")
    # Entire trigonometric projection of the 4096 grid residual, continuous
    # alias and a separate analytic tail of the four unrestricted symbols.
    S=np.array([18.,3.,20.,45.])
    tail=2*170*np.exp(-.07158*709)/(1-np.exp(-.07158))
    return (bank*(1+1e-10)+1e-145,(8.63*error+1417*9.692e-26*S+tail)*(1+1e-9)+1e-145)

def op(d,s,g):return (d+g+np.hypot(d-g,2*s))/2

def outer(z):return np.concatenate([z[:0:-1],z])

def output(matrix,er,energy):
    l1=outer(matrix)
    x=np.sqrt(energy*.5);x[0]=np.sqrt(energy[0])
    convolution=np.convolve(l1,outer(x))
    # The convolution indices [-1062,1062]; the two sides are conjugate.
    result={}
    for j in (355,400,512,768):
        positive=convolution[1062+j:]
        result[j]=(np.sqrt(2*np.sum(positive*positive))+er*np.sqrt(np.sum(energy)))*(1+2e-9)+1e-135
    return result

def run(root):
    nodes=next((root/"mesh").rglob("nodes.npy"));assert digest(nodes)=="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff"
    nodes=np.load(nodes)
    paths=sorted((root/"bank").rglob("rows.bin"))
    if len(paths)!=24:raise ValueError("missing signed physical bank")
    coeff,error=bank(paths,nodes);print("all signed material cells covered",flush=True)
    shape=coeff.shape
    if shape!=(4119,4,709):raise ValueError(shape)
    result={}
    for label,checksum in (("narrow","8af0a2c228d480f3b3a188d234e51fe3d66e0e48abd43937fcbb2e87d9d11fde"),("original","dd24ee4a508f982d455171660f93f8d9fbd4a5bfd744c1693381c0a7a1d080de")):
        p=next((root/label).rglob("trial-mode-energies.npy"));assert digest(p)==checksum
        spectrum=np.load(p,mmap_mode='r')
        assert spectrum.shape==(4119,355,2,3)
        local=np.zeros((4119,4,2,3))
        for i,(d,s,g,v) in enumerate(coeff):
            for b in range(3):
                for k,(mult,err) in enumerate(((op(d,s,g),op(*error[i,:3])),(v,error[i,3]))):
                    z=output(mult,err,spectrum[i,:,k,b]);local[i,:,k,b]=list(z.values())
        np.savez_compressed(root/("outside-"+label+".npz"),nodes=nodes,norms=local,cut=np.array([355,400,512,768]))
        sums=np.sqrt(np.sum(local**2,axis=0))*(1+1e-9)
        result[label]=[(sums[k,0]+sums[k,1]/np.sqrt(1+9*j*j)).tolist() for k,j in enumerate((355,400,512,768))]
    print(json.dumps(dict(orders=[355,400,512,768],fourOriginalChannels=result)),flush=True)

if __name__=="__main__":run(Path(sys.argv[1]))
