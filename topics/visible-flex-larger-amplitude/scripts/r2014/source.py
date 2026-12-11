"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r2002/whole.py"
if base.name=="whole.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    "\"\"\"Whole sphere with a material quarter turn reflecting the vertical direction.\"\"\"",
    [1,12],
    "from scipy.linalg import null_space,solve_triangular\nX=np.pi/4\nseam=(-1.,-1.)\ndef dot(x,y):return np.sum(x*y,axis=-1)\ndef length(x):return np.sqrt(dot(x,x))",
    [69,91],
    "def position_space(D,M,K,sign):",
    [92,98],
    "        # sign = +1 or -1 separates the two horizontal coefficients.\n        even=(sign>0) if m%2 else (m%4==2)\n        H=np.vstack([E[[1] if even else [0,3],0],E[0,1]-E[0,2],",
    [99,115],
    "def seed(data,D,M,K,L):\n    # The first modes of a single regular sphere with vertical alternating heights.\n    R,Z,H,d,B,b=data\n    x=np.linspace(0,X,217);y=np.linspace(0,1,109)\n    t=np.r_[np.sin(x),np.sqrt(1-y*y*.5)]\n    h=np.r_[np.cos(x),y*np.sqrt(.5)]\n    r=R*h*(1+B*t*t)\n    A=d*t*h**3/(1+b*t*t)\n    field={(0,1):r,(1,1):-1.5*A,(1,3):-.5*A,(2,0):Z*t,(2,2):H*h*h}\n    w=np.sqrt(np.r_[np.gradient(x),np.gradient(y)])[:,None]*np.array([1.,.15])[None,:]\n    conf=[]\n    for j in range(3):\n        for m in range(int(j!=2),M+1,2):\n            if (j,m) not in field:\n                conf.append(np.zeros(L[j][m].shape[1]));continue\n            f=field[j,m]\n            g=np.r_[np.gradient(f[:len(x)],x,edge_order=2),np.gradient(f[len(x):],y,edge_order=2)]\n            U=radial(x,y,m,D,K)[:2].transpose(1,0,2)@L[j][m]\n            T=(U*w[:,:,None]).reshape(-1,L[j][m].shape[1])\n            conf.append(np.linalg.lstsq(T,(np.stack([f,g],axis=1)*w).ravel(),rcond=2e-12)[0])",
    [156,164],
    "    for m in range(int(h!=2),len(L[h]),2):\n        pair=[]\n        for flag in range(1 if h==2 else 2):\n            U,Q=axes(x,y,q,m,flag,D,K,L[h][m])\n            if flag:Q*=(-1)**((m-1)//2+h)\n            pair.append(U[:,:,None,:]*Q[:,None,:,None])\n        parts.append(np.stack(pair,axis=-2))\n    return np.concatenate(parts,axis=-1).transpose(1,2,0,3,4).copy()",
    [168,172],
    "        for m in range(int(h!=2),len(L[h]),2):\n            for flag in range(1 if h==2 else 2):\n                U,Q=axes(x,y,q,m,flag,D,K,L[h][m])\n                if flag:Q*=(-1)**((m-1)//2+h)\n                r=p+U.shape[-1]\n                A[:,:,:,2 if h==2 else flag]+=((U@z[p:r])[:,:,None]*Q[:,None,:]).transpose(1,2,0)",
    [176,199],
    "    wit=float(P[0,0,2]-P[0,nq//4,2])\n    anchor=float(P[-1,0,2])\n    radius=float(P[0,0,0])\n    flip=np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,-1.]])\n    mask=np.array([1.,-1.,1.,1.,-1.,1.])\n    jump=np.roll(A[0],-nq//4,axis=0)-A[0]@flip.T*mask[None,:,None]\n    D0=float(2*length(P).max())\n    W=np.array([1.,1.,support_w])\n    out=dict(peaks=list(map(peak,[de,df,dg,spec,k])),metric=[float(e.min()),float(e.max()),float(g.min()),float(g.max())],\n        disk=float(spec[nx:].max()),area=float(area.min()),weighted=float((dot(P*W,N)-.332*dot(W*N,N)).min()),\n        seam=float(abs(join-A[nx-1]).max()),waist=float(abs(jump).max()),rad=radius,height=anchor,pair_min=float(min(radius**2-.5*wit**2,2*anchor**2-wit**2)),",
    [205,215],
    "    W=j.array([1.,1.,support_w])",
    [216,222],
    "        .5*sp(100*(.34-E/initial[0]))/100,\n        .5*sp(100*(.34-G/initial[1]))/100,\n        .5*sp(100*(E/initial[0]-2.2))/100,\n        .5*sp(100*(G/initial[1]-2.2))/100])",
    [226,239],
    "        self.wit=np.r_[np.zeros(len(w[0])+len(w[1])),self.I[2][0,0,0,0]-self.I[2][0,-1,0,0]]\n    def eval(self,z):\n        p,m,a=np.split(z,self.split)\n        return np.concatenate([self.I[0]@p+self.I[1]@m,self.I[2]@a],axis=-1)",
    [242,255],
    "        pen=.25*(self.wit@z-target)",
    [256,259],
    "        J=np.outer(self.wit,self.wit)*.25**2\n        grad=(.25*pen)*self.wit\n        for i in range(0,len(E),7):\n            p=slice(i,i+7)\n            T=np.ascontiguousarray(H[p,:,:,:,:2]).reshape(len(H[p]),self.nq,V.shape[2],12)\n            R=np.concatenate([T@self.I[h][p].reshape(len(T),self.nq,12,-1) for h in range(2)]+[H[p,:,:,:,2]@self.I[2][p,:,:,0]],axis=-1)",
    [264,278],
    "    global support_w\n    D,M,K,nx,ny,nq,data,support_w,phases=[\n        (19,17,7,44,21,40,(1.10,1.38,.148,.30,.56,2.4),.65,[(.32,.2,54),(.49,.025,54),(.667,.005,112)]),\n        (22,21,8,51,23,46,(1.19,1.29,.316,.49,.1,1.4),.82,[(.653,.23,64),(.667,.014,74),(.667,.0014,105)]),\n        (24,23,8,55,24,50,(.99,1.55,.23,.57,.89,2.7),.38,[(.43,.16,56),(.63,.022,72),(.667,.0028,108)]),\n        (23,21,10,55,26,48,(1.30,1.23,.316,.25,-.14,3.3),1.,[(.58,.17,65),(.667,.035,78),(.667,.003,115)])][part]\n    lo=position_space(D,M,K,1);hi=position_space(D,M,K,-1)\n    L=(lo,hi,lo)\n    z=seed(data,D,M,K,L)\n    init=dict(D=D,M=M,K=K,nx=nx,ny=ny,nq=nq,part=part,seed=data,support=support_w,phases=phases)",
    [287,326]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
