"""Support donors and full relative-rotation fluxes of the real two-cell ports."""
from pathlib import Path
import numpy as np, sys, json, hashlib
pi=np.pi
def dot(a,b):return np.einsum('ij,ij->i',a,b)
def length(a):return np.sqrt(dot(a,a))

def benchmark(p,cfg):
    F=p["spatial"];X,T,V,N=np.split(F,4,axis=1)
    n=len(X);J=float(p['J']);q=float(p['Jp'])
    k=p['field'][:,0]/J;b=p['field'][:,1]/J**2
    r=cfg['R'];limit=cfg['ceiling']-r
    angle=np.arange(n)*(2*pi/n)
    Y=X+r*N;U=-N
    axes=[(0,0),(n//4,1)]
    def flux(B,theta):
        # Check on actual support center candidates under the necessary sign test.
        def shifted(z,f):
            return np.fft.irfft(np.conj(np.fft.rfft(z,axis=0))*np.fft.rfft(f,axis=0)[:,None],axis=0)/n
        # Each column is an affine coefficient in (1,point).
        def aug(z):return np.column_stack([dot(X,z),-z])
        A=shifted(aug(-V),k)+shifted(aug(T),b)
        Z=(A[:1]-A)*(2*pi*J)
        def inspect(level):
            hgt=Z[:n//2:level]
            m0=np.r_[np.arange(0,n//2,level)]
            out=[]
            for i in range(0,len(hgt),128):
                z=hgt[i:i+128];score=z[:,0]+(B@z[:,1:].T).min(axis=0)
                out.extend(score)
            val=np.asarray(out[1:])/(1.-np.cos(2*theta[m0[1:]]))[:,None].ravel().clip(min=1.e-10)
            # The boundary is symmetric by half-turn but its curvature can have
            # extra stabilizers. Include both parities except exact zero shift.
            j=int(val.argmin())+1
            return [float(val[j-1]),int(m0[j])]
        return inspect(1)
    F0=flux(X,angle)
    Nq=cfg['angles']
    curves=[]
    for i,j in axes:
        beta=np.arctan2(U[i,2],U[i,j])
        db=(pi/2-beta)/Nq
        t=beta+db*(np.arange(Nq)+.5)
        tng=X[i,2]*np.cos(beta)-X[i,j]*np.sin(beta)
        W=np.stack([np.cos(t),np.sin(t)],axis=0)
        ref=np.maximum.reduce([np.max(Y[o:o+128,[j,2]]@W,axis=0) for o in range(0,len(X),128)])
        curves.append((W,ref,db,tng))
    z=np.linspace(cfg['base'],limit-cfg['gap'],cfg['nz'])
    diam=np.sqrt((limit-cfg['gap'])**2-z*z)
    caps=[];V0=dot(U,Y)
    for j in range(2):
        widths=diam.copy()
        for i in range(0,n,256):
            G=U[i:i+256]
            sup=V0[i:i+256,None]-cfg['gap']-G[:,2,None]*z
            widths=np.minimum(widths,np.min(sup/np.maximum(1.e-10,abs(G[:,j,None])),axis=0))
        caps.append(widths)
    lo=z>max(.75,float(Y[:,2].max()))
    records=[];best_centers=[]
    for axis in (0,1):
        mask=(caps[axis]>.0001)
        fields=[]
        for j,(W,ref,db,tng) in enumerate(curves):
            width=caps[axis] if j==axis else np.zeros_like(z)
            D0=width[:,None]*W[0]+z[:,None]*W[1]
            D0[~mask]=-1e20
            maximum=np.maximum(np.maximum.accumulate(D0,axis=0),ref[None,:])
            fields.append((maximum+r).sum(axis=1)*db-tng)
        gap=fields[0]-fields[1];idx=np.flatnonzero(lo&mask)
        q0=idx[np.argmax(gap[idx]*(1-2*axis))]
        records.append(dict(axis=axis,height=float(z[q0]),gap=float(gap[q0]),L=[float(x[q0]) for x in fields]))
        use=np.flatnonzero(mask&(np.arange(len(z))<=q0))
        owner=np.zeros((len(use),3));owner[:,2]=z[use];owner[:,axis]=caps[axis][use]
        owner=np.vstack([owner,owner*[-1,-1,1]])
        check=min(float(np.min(V0[o:o+128,None]-U[o:o+128]@owner.T)) for o in range(0,n,128))
        records[-1].update(slack=check)
        assert check>cfg['gap']-.000001
        best_centers.append(owner)
    report=dict(flux=F0,max_radius=float(length(Y).max()),donors=records)
    return report,best_centers

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    results=[]
    for e in cfg['inputs']:
        fn=Path(e['file']);assert hashlib.sha256(fn.read_bytes()).hexdigest()==e['sha']
        p=np.load(fn,allow_pickle=False)
        row,data=benchmark(p,cfg)
        row["input"]=fn.name;results.append(row)
        print("LENGTH_PRICE",json.dumps(row),flush=True)
        np.savez_compressed(out/("centers-"+fn.name),long=data[0],short=data[1])
    (out/'lengths.json').write_text(json.dumps(results,indent=2))
if __name__=='__main__':main()
