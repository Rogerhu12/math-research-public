"""Position-only full-disk audit after inverse curvature mass. No fits."""
import numpy as np,hashlib,json,os,pathlib,zipfile
from scipy.integrate import solve_ivp
from scipy.fft import fft,ifft,fftfreq,dct
from scipy.linalg import solve
wrd=int(os.environ['MASS_READER'])
meta=[[16393635157,4460633,"aea0d85af54920aabf4f8dfe2097cc44a7e8a6f4c67b2722700d2df43b7ef65e"],[16393330328,4650286,"07b7cc2173463937800551b6ca6245b44ab4b3e12a13d6c6a52aecd8c685bbc1"],[16393015460,4649969,"2ad55f21b0263d396a71e31aca6d9e595a74f82e416a6fd18c56a81ed4081602"],[16393305431,4650239,"5e8cb236dfc1af6eb071e4bc47674946dcd4e9bc1c5fdcd741b1761302f6cdb9"],[16393765101,4650305,"3139bf4400a4853269608356c4be2f65445fa40455ef035074b5a8b25e4f0ae9"],[16393325367,4649821,"be8b2d93085d6bbbfadcf0df3d9f593dbdb0775176351b6543a76616bca1520e"]]
zid,size,dig=meta[wrd]
raw=pathlib.Path('mass-origin.zip').read_bytes()
assert len(raw)==size and hashlib.sha256(raw).hexdigest()==dig
with zipfile.ZipFile('mass-origin.zip') as ar:
    for name in ['mass.npz','return.json','source.py','orig_p_source.py']:
        key,=[j for j in ar.namelist() if j.split('/')[-1]==name]
        pathlib.Path('input_'+name).write_bytes(ar.read(key))
s=pathlib.Path('input_source.py').read_bytes()
assert hashlib.sha256(s).hexdigest()=='29097c508b5925de5d90819e5777ff4b5751f113262a654df1bda7bf292c7faa'
ap=pathlib.Path('input_orig_p_source.py').read_bytes()
assert hashlib.sha256(ap).hexdigest()=='c095f4c30e96b69710bb1216dc7b8ec49481f0f4ed796317228e59dd9490361b'
ns={};p=ap.decode();os.environ['CAP_WORD']='5'
exec(p[:p.index('def shoot')]+p[p.index('class Grid'):p.index('allrows=')],ns)
s=s.decode();word=wrd
exec(s[s.index('orig=('):s.index('out=[];states=')])
setm(1)
g=Grid(62,21)
rr=[r for r in json.loads(pathlib.Path('input_return.json').read_text()) if r['N']==62]
saved=np.load('input_mass.npz')
def development(g,v,W,Nu,Q):
    a=v[-1]
    J=g.J
    cv=dct(g.full(v,W),type=1,axis=0)/g.N;cv[[0,-1]]*=.5
    q=2*np.pi*np.arange(Q)/Q
    k=g.k[1:,None]
    worst=[0.]
    def rhs(t,Y):
        x=np.cos(t)
        z=np.polynomial.chebyshev.chebval(1-2*x,cv)
        pp=z[1:J+1];b0=z[0]
        th=q.copy()
        for _ in range(18):
            p=b0+pp@np.cos(k*th)
            sn=np.sin(k*th)
            F=b0*(th-q)+(pp/g.k[1:])@sn
            if np.max(abs(F))<5.e-15:break
            th-=np.clip(F/p,-.38,.38)
        worst[0]=max(worst[0],np.max(abs(F)))
        assert np.max(abs(F))<2.e-13
        y=z[J+1:]@sn
        B,c,L,chi,U=geom(x,a)
        l=L*p+y*y/p;m=y/p
        E,T,R,X=Y.reshape(4,3,Q)
        return np.stack([H/U*l*R,H/U*m*R,-H/U*(l*E+m*T),H/(U*chi)*E]).ravel()
    y0=np.zeros((4,3,Q))
    y0[0,0]=y0[1,1]=np.cos(q);y0[0,1]=np.sin(q);y0[1,0]=-y0[0,1]
    y0[2,2]=-1
    u=(1-np.cos(np.arange(Nu+1)*np.pi/Nu))*np.pi/4
    u[-1]=np.pi/2
    s=solve_ivp(rhs,[0.,np.pi/2],y0.ravel(),method='DOP853',rtol=5.e-14,atol=2.e-15,t_eval=u,max_step=.022)
    assert s.success
    Z=s.y.T.reshape(Nu+1,4,3,Q);P=Z[:,3].copy()
    P[:,2]-=P[-1,2].mean()
    w=(-1.)**np.arange(Nu+1);w[[0,-1]]*=.5
    D=w[None,:]/w[:,None]/(u[:,None]-u[None,:]+np.eye(Nu+1))
    D-=np.diag(D.sum(1))
    B,c,L,chi,U=geom(np.cos(u),a)
    ds=H/(U*chi);r=U*np.sin(u)
    du=np.einsum('ij,jak->iak',D,P)/ds[:,None,None]
    dq=ifft(1j*fftfreq(Q,d=1/Q)*fft(P,axis=2),axis=2).real
    dq[1:]/=r[1:,None,None];dq[0]=np.roll(du[0],-Q//4,axis=-1)
    gram=np.stack([(du**2).sum(1)-1,(du*dq).sum(1),(dq**2).sum(1)-1])
    P1=np.roll(P,-Q//4,axis=-1)
    rot=np.stack([-P[:,1],P[:,0],P[:,2]],axis=1)
    dist=np.linalg.norm(P1-rot,axis=1)
    i,j=np.unravel_index(np.argmax(dist),dist.shape)
    d=np.linalg.norm(P,axis=1)
    sup=-(Z[:,2]*P).sum(1)
    D0=2*d.max()
    return dict(gram=np.abs(gram).max(axis=(1,2)).tolist(),D=D0,delta=dist[i,j],du=u[i],dq=q[j],
                deltaR=dist[-1].max(),ratio=dist[i,j]/D0,sup=sup.min(),
                m=d.min(),L=np.max(d*d/sup),angle=worst[0],waist=max(abs(P[-1,2]).max(),abs(Z[-1,0,:2]).max()))
res=[]
for i,r in enumerate(rr):
    if not r['ok'] or r['W'] not in [.56,.64,.72,.8,.88]:continue
    z=development(g,saved['w62_%d'%i],r['W'],128,256)
    z.update(W=r['W'],C=r['C'],a=r['a'],gc=r['off'])
    z.update(CD=r['C']*z['D'],reach_proxy=min(1/r['C'],z['m']*np.sin(np.pi/2/(r['C']*z['L']))))
    print('WORLD',json.dumps(z));res.append(z)
data=json.dumps(res).encode()
pathlib.Path('actual-world.json').write_bytes(data)
print('DIGEST',len(data),hashlib.sha256(data).hexdigest())
