"""Move three real potential controls to solve both homogeneous returns
and the physical quadratic obstruction, with a full regular-cap calculation."""
import numpy as np,hashlib,zipfile,pathlib,json,io,os
from itertools import combinations
word=int(os.environ['CLOSED_THREE'])
ids=[[16402302489,22283,"098edf48dc46d98c91b211b02d10726b5ba6f8d8f94d4bb4e3c0aeb5e25477c3"],[16402487350,22614,"4e80b087c4f1d97f21d00ec32acbc94f18cfbc96879c2ef6d001c3be02251ac8"],[16402807136,22877,"655aa737e235357cd975e8de702d52a3ec3f8e2342aa80fe86d1cf376272bd9f"],[16403212892,23790,"9915b2d7fdc64d0717f444d203a3f99d090c49a4b1f1edcd3d583908a2afd226"],[16402242512,23764,"608e5bab9308c345154030f0a22a548e57d3f7103869243b192edb7a1f488535"],[16402958408,24515,"c3905e3bd13b5fe915611384a9594b65f35b40d7658c491405c55cc6d713451c"]]
aid,sz,sha=ids[word]
z=pathlib.Path('search.zip').read_bytes()
assert len(z)==sz and hashlib.sha256(z).hexdigest()==sha
with zipfile.ZipFile(io.BytesIO(z)) as zp:
    nm,=[n for n in zp.namelist() if n.split('/')[-1]=='three.npz']
    parents=np.load(io.BytesIO(zp.read(nm)))
j=np.array([1,2,4])
T,H=np.polynomial.legendre.leggauss(96)
x=np.r_[0.,.5+.5*T,1.];H=H*.5
X=np.vander(x,35,increasing=True)
Xd=X[:,:-1]*np.arange(1,35)
def fields(v,cost=False):
    L=v[:,0];b=v[:,1];k=np.column_stack((v[:,2:],-b*b))
    h=np.ones((len(v),3),dtype=v.dtype);d=h*0
    c=np.zeros((35,len(v),3),dtype=v.dtype)
    moment=d[:,0].copy();r=(j/N)**2
    cal=[];Z=0.
    for i in range(N):
        M=k[:,i,None];D=k[:,i+1,None]-M
        c[0]=h;c[1]=d/N
        for l in range(33):
            p=M*c[l]
            if l>=2:p+=3*D*c[l-2]
            if l>=3:p-=2*D*c[l-3]
            c[l+2]=-(r/((l+1)*(l+2)))*p
        Y=(X@c.reshape(35,-1)).reshape(len(x),len(v),3)
        J=(Xd@c[1:].reshape(34,-1)).reshape(len(x),len(v),3)*N
        h=Y[-1];d=J[-1]
        g,A,U=Y.transpose(2,0,1);p,m,_=J.transpose(2,0,1)
        q=M.T+(x*x*(3-2*x))[:,None]*D.T
        f=q*U*(p*A-g*m*.25)*(g*m-p*A)
        moment-=8*(H@f[1:-1])/N
        if cost:
            V=np.sqrt(1+(p/L)**2);ch=g/V
            zz=Z+L*np.r_[0.,np.cumsum(H/g[1:-1,0]**2),sum(H/g[1:-1,0]**2)]/N
            Z=zz[-1]
            cal.append([2*np.max(np.hypot(1/g[:,0],zz)),max(np.max(ch),np.max(abs(q)*ch**3/L**2)),
                        np.max(abs(V**2*A)),np.max(abs(V**2*U)),np.min(g),np.min(A)])
    ge=h[:,0]
    P=ge+d[:,0]/b;M=ge-d[:,0]/b
    moment-=b**3*h[:,1]**2*h[:,2]*(1.5*P**2-.1*M**2)
    F=np.c_[d[:,1:]+j[1:]*b[:,None]*h[:,1:],moment]
    if not cost:return F
    w=np.linspace(1.,0.,1025)
    G=.5*(P+M*w*w);U=.5*(P-M*w*w)
    E=np.sqrt(w*w+(b*U/L)**2)
    z=Z+L*(1-w*w)/(2*b*ge*G)
    ce=G/E;diam=2*np.hypot(w/G,z).max()
    arr=np.asarray(cal)
    DD=max(diam,arr[:,0].max())
    CC=max(np.max(ce),np.max(ce**3*b**2/L**2),arr[:,1].max())
    return dict(F=F[0].tolist(),D=DD,C=CC,CD=DD*CC,g=arr[:,4].min(),
         plus=P.item(),h2min=arr[:,5].min(),P2=max(np.max(abs(E**2*h[0,1])),arr[:,2].max()),
         P4=max(np.max(abs(E**2*w*w*h[0,2])),arr[:,3].max()))
def slopes(v):
    return fields(v[None,:]+1e-18j*np.eye(len(v))).imag.T*1e18
records=[];out={}
for ii in range(5):
    v=parents['u%d_12'%ii].copy();N=len(v)-2
    try:
        A=slopes(v)
        ix=list(max(combinations(range(2,len(v)),3),key=lambda q:abs(np.linalg.det(A[:,q]))))
        moved=v.copy()
        for _ in range(8):
            delta=np.linalg.solve(slopes(v)[:,ix],fields(v[None,:])[0])
            v[ix]-=delta
            if abs(delta).max()<1.e-13:break
        rec=dict(seed=ii,ix=ix,maxmove=abs(v-moved).max(),**fields(v[None,:],True))
        out['v%d'%ii]=v;out['ix%d'%ii]=np.array(ix)
    except (RuntimeError,ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        rec=dict(seed=ii,guard=str(e))
    print('SOLVED',json.dumps(rec));records.append(rec)
np.savez_compressed('zero.npz',**out)
pathlib.Path('newton.json').write_text(json.dumps(records))
for name in ['newton.json','zero.npz']:
    q=pathlib.Path(name).read_bytes()
    print('DIGEST',name,len(q),hashlib.sha256(q).hexdigest())
