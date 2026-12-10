"""Complementary-arc polar degree at a known rim foot."""
import numpy as np,json,sys,hashlib
from pathlib import Path
def foot_scan(z,sub):
    # Remove a neighborhood of the order-three zero on both sides;
    # put in the analytic limiting directions, and record join angles.
    J=float(z['J']);q=float(z['Jp'])
    X,T,V,N=np.split(z['spatial'],4,axis=1);N=-N
    k,m=z['field'].T;k=k/J;m=m/J**2
    o=J*(k[:,None]*V-m[:,None]*T)-q*N
    n=len(X)
    der=(8*(np.roll(o,-1,axis=0)-np.roll(o,1,axis=0))+np.roll(o,2,axis=0)-np.roll(o,-2,axis=0))*(n/(24*np.pi))
    alpha=np.sum(der*T,axis=1);beta=np.sum(der*V,axis=1)
    # L(T)(a,b)=(ka/2+mb,-kb/2), then positive quarter turn.
    b=J**2*np.column_stack([k*beta,k*alpha+2*m*beta])/6
    mag=np.linalg.norm(b,axis=1)
    rows=[]
    for i in range(0,n//4+1,max(1,n//512)):
        if mag[i]<.0003:continue
        u=np.arange(sub,n-sub+1);ix=(i+u)%n
        B=J*(T[ix]-T[i])-np.cross(o[ix],X[ix]-X[i])
        xy=B@np.column_stack([T[i],V[i]])
        w=xy[:,0]+1j*xy[:,1]
        a=b[i,0]+1j*b[i,1]
        path=np.r_[a,w,-a];d=np.angle(path[1:]*path[:-1].conjugate())
        mult=np.sum(d)/np.pi
        dist=abs(w);reach=2*np.pi*np.minimum(u,n-u)/n
        relief=float((dist/np.minimum(.2,reach)**3).min())
        rows.append([i,float(mult),float(np.max(abs(d))),float(mag[i]),float(min(dist)),relief])
    if not rows:raise ValueError('empty trace')
    rows=np.array(rows)
    low=rows[rows[:,1]<2.5]
    def pick(a):
        if len(a)==0:return None
        return a[np.argmax(a[:,5]/(.2+a[:,2]))].tolist()
    best=pick(low)
    if best:
        i=int(best[0]);distance=abs(np.arange(n)-i)
        ix=np.minimum(distance,n-distance)>=sub
        B=J*(T[ix]-T[i])-np.cross(o[ix],X[ix]-X[i])
        w=B@T[i]+1j*(B@V[i])
        # Cross-check the sign convention with the actual fixed foot basis.
        assert np.dot(np.cross(T[i],V[i]),N[i])>.99999
    return dict(cut=sub,n=n,total=len(rows),failed=len(low),
       clean=int(np.sum((rows[:,2]<.6)&(rows[:,1]<2.5))),
       low=float(rows[:,1].min()),high=float(rows[:,1].max()),best=best),rows
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    records=[]
    for a,p in enumerate([cfg]+cfg['more']):
        f=Path(p['input']);assert hashlib.sha256(f.read_bytes()).hexdigest()==p['sha']
        packet=np.load(f,allow_pickle=False)
        values={}
        for width in cfg['cut']:
            rec,rows=foot_scan(packet,width)
            values['cut'+str(width)]=rows
            rec.update(name=f.name)
            print('FOOT_TEST',json.dumps(rec),flush=True)
            records.append(rec)
        np.savez_compressed(dest/f'physical-contact-results-{a}.npz',**values)
    (dest/'contact-comparison.json').write_text(json.dumps(records,indent=2))
if __name__=='__main__':main()
