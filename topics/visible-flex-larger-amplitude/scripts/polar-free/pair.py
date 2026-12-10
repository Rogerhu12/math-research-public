"""Continue complete two-frequency polar branches on selected frozen eigen
seeds, assigning two independent equatorial curvature-radius harmonics."""
import os,json,numpy as np,hashlib,zipfile,pathlib
from scipy.linalg import solve
from scipy.fft import dct
from scipy.special import comb
word=int(os.environ['PAIR_WORD'])
inputs=[(0,0),(0,2),(1,4),(2,1),(6,0),(6,3)]
wx,seed=inputs[word]
meta=[[16396435844,6149,"4f1c966910787aa3a0ce1bdad6489c6b54a33c9db6da8a9367eb46a9e7b19bcc"],[16394399289,6666,"6ea3d5f9d336dc571425f2b249119e14cab7c90cdcd64fba4ccce2102f71ab7b"],[16395471517,6469,"78076f96ff4a3c744157b036b39bd8a45637eef2a6bd8ae5fc7726ae77747447"],[16397295017,6973,"a806a00cd0603608aadd8a127506484f20f0923f99e1eebde2e447992c3449eb"],[16395491461,7497,"a72c613b5bbc01bb81d353cf9af1501a9b5eee05d78706e9779989bac4b94212"],[16397325017,6058,"a9f46ec660f3630b75cd3923bb5406b3c26dc67faa2c8439f49b85eab7b4ecf2"],[16395291679,7030,"9b62a7a8f74feb0081d233093ff37c8a2fc4396940b07df385fefb947a6e265f"],[16396330952,6675,"f4e63ac5d480051982adc3066788fde998411795cb06134d72c9c7f533464e6a"]]
def get(arc,name):
    with zipfile.ZipFile(arc) as z:
        k,=[n for n in z.namelist() if n.split('/')[-1]==name]
        return z.read(k)
def literal(arc,name,sha):
    p=get(arc,name)
    assert hashlib.sha256(p).hexdigest()==sha
    return p.decode()
def verify(name,sz,sha):
    p=pathlib.Path(name).read_bytes()
    assert len(p)==sz and hashlib.sha256(p).hexdigest()==sha
verify('cont.zip',4460633,'aea0d85af54920aabf4f8dfe2097cc44a7e8a6f4c67b2722700d2df43b7ef65e')
verify('seed.zip',*meta[wx][1:])
es=literal('seed.zip','source.py','a1163928bcd0bc4b852bcc21cfe71c53293bc17ecff653ce2df51cbad9b3a488')
os.environ['SPECTRAL_WORD']=str(wx)
ev={};exec(es[:es.index('runs=[];out=')],ev)
pathlib.Path('data.npz').write_bytes(get('seed.zip','eigen.npz'))
w0=np.load('data.npz')['v%d_25.0'%seed]
os.environ['CAP_WORD']='5'
ns={}
p=literal('cont.zip','orig_p_source.py','c095f4c30e96b69710bb1216dc7b8ec49481f0f4ed796317228e59dd9490361b')
exec(p[:p.index('def shoot')]+p[p.index('class Grid'):p.index('allrows=')],ns)
ms=literal('cont.zip','source.py','29097c508b5925de5d90819e5777ff4b5751f113262a654df1bda7bf292c7faa')
exec(ms[ms.index('def project'):ms.index('out=[];states=')])
# The literal source of the original mass grid is imported only up
# to the class definitions; no fit from either parent is invoked.
def geom(x,a):
    y=x*x;v=1-y
    F=base+a*da+extra*db
    D=np.diff(F)*deg;E=np.diff(D)*(deg-1)
    def ev(co):
        k=len(co)-1;j=np.arange(k+1)
        return (comb(k,j)*np.asarray(y)[...,None]**j*np.asarray(v)[...,None]**(k-j))@co
    U=ev(F);Up=x*(2*ev(D));Upp=2*ev(D)+4*y*ev(E)
    P=v*Up-x*U
    S=np.sqrt(H*H*v+P*P)
    return v*U/S,-P/S,U*(U+2*x*v*Up-v*v*Upp)/(S*S),H/(U*S),U
def evaluate(g,Z,W,R,jac=False):
    global extra
    extra=Z[-1];v=Z[:-1]
    if not jac:
        return np.r_[g.fun(v,W),v[1]-R]
    F,A=g.fun(v,W,True)
    extra=Z[-1]+1j*1.e-19
    col=g.fun(v.astype(complex),W).imag*1.e19
    extra=Z[-1]
    G=np.zeros((len(Z),len(Z)))
    G[:-1,:-1]=A;G[:-1,-1]=col;G[-1,1]=1
    return np.r_[F,v[1]-R],G
def find(g,z,W,R):
    global extra
    for it in range(21):
        F,A=evaluate(g,z,W,R,True)
        err=max(abs(F))
        if err<2.e-11:return z,it,err,True
        dz=solve(A,-F,overwrite_a=True,check_finite=False)
        for i in range(13):
            x=z+2.**-i*dz
            if abs(x[-3])>.66 or np.max(abs(x[-2:]))>8:continue
            p=g.full(x[:-1],W)[:,:g.J+1]@g.C
            if np.min(p)<.10 or np.max(p)>8:continue
            if np.min(base+da*x[-2]+db*x[-1])<.22:continue
            v=evaluate(g,x,W,R)
            if max(abs(v))<err:
                z=x;break
        else:break
    v=evaluate(g,z,W,R)
    return z,it,max(abs(v)),False
def start(g,W,R):
    global extra
    extra=0.
    u=np.zeros(g.free.shape);u[:,0]=1
    v=g.vec(u,0.,0.)
    F,A=g.fun(v,0.,True)
    # Determine first-field profiles directly with assigned equatorial
    # coefficients. Rank loss at the two chosen lines is harmless here.
    col=g.fun(v.astype(complex),1j*1e-19).imag*1e19
    cols=np.ones(len(v),bool);cols[1]=cols[-1]=False
    import scipy.linalg as sl
    r=-W*col-R*A[:,1]
    v[1]=R
    v[cols]+=sl.lstsq(A[:,cols],r,lapack_driver='gelsy')[0]
    return np.r_[v,0.]
def perform(i0,w,dl,b4,dirtype):
    global H,base,da,db,deg,extra
    deg=len(w)-1
    H=w[0];base=np.r_[1.,w[1:]]
    # Minimum roughness dual directions to the two Ritz rows.
    M=np.eye(deg+1)[:,1:]
    Q=M.T@M+dirtype*np.diff(M,n=2,axis=0).T@np.diff(M,n=2,axis=0)
    D=dl[:2,1:]
    Y=solve(Q,D.T)
    B=Y@np.linalg.inv(D@Y)
    B/=np.linalg.norm(B,axis=0)
    da=np.r_[0.,B[:,0]];db=np.r_[0.,B[:,1]]
    outputs['d%d'%i0]=np.stack([da,db,base])
    for N,J in [(28,7),(44,12),(56,17)]:
        g=Grid(N,J);oldz=None;lastz=None;lastw=None
        for i,W in enumerate([.003,.012,.03,.06,.10,.15,.20,.25,.30,.36,.42,.48,.54,.60,.66,.72,.78,.84,.90,.94,.98,1.02]):
            R=b4*W
            if lastz is None:z=start(g,W,R)
            elif oldz is None:z=start(g,W,R);z[-2:]=lastz[-2:]
            else:z=lastz+(lastz-oldz)*(W-lastw)/(lastw-oldw)
            zz,it,err,ok=find(g,z,W,R)
            extra=zz[-1]
            row=dict(case=i0,b4=b4,H=H,N=N,J=J,W=W,b=zz[-1],ok=ok,it=it,err=err,**g.audit(zz[:-1],W))
            print('MIX',json.dumps(row));rows.append(row)
            outputs['s%d_%d_%d'%(i0,J,i)]=zz
            if not ok:break
            oldz,oldw=lastz,lastw;lastz,lastw=zz,W
rows=[];outputs={}
root,gder=ev['check'](w0)
print('INPUT',word,wx,seed,root.tolist())
for ii,(ratio,smooth) in enumerate([(.18,3.),(.275,10.),(.35,30.)]):
    perform(ii,w0,gder,ratio,smooth)
pathlib.Path('mixture.json').write_text(json.dumps(rows))
np.savez_compressed('mixture.npz',**outputs)
for name in ['mixture.json','mixture.npz']:
    data=pathlib.Path(name).read_bytes();print('DIGEST',name,len(data),hashlib.sha256(data).hexdigest())
