"""Material-indexed closed meshes, before common-metric matching. No raw array input except sections-2."""
from pathlib import Path
import numpy as np
import hashlib,json,sys
from r940_horizontally_convex_sections_with_the_exact_same_moving_oval_waist_and_one_intrinsic_chart import oval,free,piece,l

def surface(cfg,X,t):
    nr,na=cfg["nr"],cfg["na"]
    v0=np.repeat(np.arange(nr-1,-1,-1)/nr,na)
    b0=np.tile(np.arange(na)*2*np.pi/na,nr)+l*t
    s=free(cfg["knots"]);k=s([0.]).shape[1];m=cfg["modes"]
    p,q=X[k:].reshape(2,-1)
    h,d,f=np.split((1-t)*p+t*q,[(m+1)*k,2*(m+1)*k])
    h=h.reshape(k,m+1);d=d.reshape(k,m+1);f=f.reshape(k,m)
    H,P,L=cfg['height'],cfg['pole'],cfg['length']
    j=2*np.arange(m+1)
    def dot(u,v):return np.sum(u*v,axis=1)
    def chart(u,a):
        C,alpha,_,rho=oval(cfg,t,a)
        c=np.cos(np.outer(a,j));w=np.sin(np.outer(a,j))
        N=s(u);Nu=s(u,1);r=1-u
        v=piece(r,0)+(H*l*piece(u,1)-P*l*piece(r,1))/L+dot(N@d,c)
        b=a+piece(u,0)*(alpha-a)+dot(N@f,w[:,1:])
        vu=-piece(r,0,1)+(H*l*piece(u,1,1)+P*l*piece(r,1,1))/L+dot(Nu@d,c)
        va=-dot(N@d,j*w)
        bu=piece(u,0,1)*(alpha-a)+dot(Nu@f,w[:,1:])
        ba=1+piece(u,0)*(rho[0]/C-1)+dot(N@f,(j*c)[:,1:])
        return v,b,vu,va,bu,ba
    u=v0.copy();a=b0.copy()
    for it in range(28):
        v,b,vu,va,bu,ba=chart(u,a)
        jac=vu*ba-va*bu
        assert min(jac)>.22
        r=v-v0;z=b-b0
        err=np.hypot(r,z)
        if max(err)<2e-13:break
        du=(ba*r-va*z)/jac;da=(vu*z-bu*r)/jac
        step=np.ones_like(u)
        for k0 in range(11):
            y=np.clip(u-du*step,0,1);x=a-da*step
            v,b,*_=chart(y,x)
            bad=np.hypot(v-v0,b-b0)>np.maximum(.999*err,1.e-14)
            if not bad.any():break
            step[bad]*=.5
        u,a=y,x
    v,b,*_=chart(u,a)
    err=float(max(np.hypot(v-v0,b-b0)))
    assert err<1.e-11
    C,alpha,h0,rho0=oval(cfg,t,a)
    c=np.cos(np.outer(a,j));w=np.sin(np.outer(a,j))
    N=s(u)
    phi=-cfg['start_K']*(H*l)**2*np.exp(-cfg['fade']*u)*piece(u,2)
    A=piece(u,0)*h0[0]+P*l*piece(1-u,1)+phi*rho0[0]+dot(N@h,c)
    D=piece(u,0)*h0[1]+phi*rho0[1]-dot(N@h,j*w)
    upper=np.column_stack((A*np.cos(a)-D*np.sin(a),A*np.sin(a)+D*np.cos(a),H*np.sin(l*u)))
    lower=upper.reshape(nr,na,3)[-2::-1].reshape(-1,3)*np.array([1,1,-1])
    return np.vstack(([0,0,H],upper,lower,[0,0,-H])),err

def faces(nr,na):
    F=[];last=(2*nr-1)*na+1
    for j in range(na):
        k=(j+1)%na
        F.append([0,1+j,1+k])
        for i in range(2*nr-2):
            b=1+na*i
            F.extend([[b+j,b+na+j,b+na+k],[b+j,b+na+k,b+k]])
        F.append([last,last-na+k,last-na+j])
    F=np.array(F,dtype='<i4')
    e=F[:,[0,1,1,2,2,0]].reshape(-1,2)
    l,r=e.T;p=l*(last+1)+r;q=r*(last+1)+l
    assert len(np.unique(p))==len(p) and np.all(np.sort(p)==np.sort(q))
    assert last+1-len(p)//2+len(F)==2
    return F

def write(path,X,F):
    head=("ply\nformat binary_little_endian 1.0\nelement vertex %d\nproperty float x\nproperty float y\nproperty float z\nelement face %d\nproperty list uchar int vertex_indices\nend_header\n"%(len(X),len(F)))
    W=np.empty(len(F),dtype=[("count","u1"),("index","<i4",3)])
    W["count"]=3;W["index"]=F
    path.write_bytes(head.encode()+X.astype("<f4").tobytes()+W.tobytes())
    assert path.stat().st_size<5000000
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    f=Path(cfg['sources'][0]['input'])
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sources'][0]['sha']
    X=np.load(f,allow_pickle=False)["X"]
    F=faces(cfg['nr'],cfg['na'])
    for i,t in enumerate(cfg['times']):
        P,e=surface(cfg,X,t)
        path=dest/f"horizontal-{i}.ply"
        sha=write(path,P,F)
        p,q,r=P.astype('f4').astype('f8')[F].transpose(1,0,2)
        n=np.cross(q-p,r-p)
        m=float(np.linalg.norm(n,axis=1).min());vol=float((n*p).sum()/6)
        assert m>0 and vol>0
        print("REGISTERED_PLY",json.dumps(dict(t=t,sha=sha,size=path.stat().st_size,vertices=len(P),
            faces=len(F),min_double_area=m,volume=vol,label_error=e)),flush=True)
if __name__=="__main__":main()
