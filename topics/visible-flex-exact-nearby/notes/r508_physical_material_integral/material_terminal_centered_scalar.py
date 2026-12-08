"""Centered meridian P6 assembly and exact dyadic endpoint changes of basis."""
import numpy as np
from material_terminal_dyadic_blocks import pair,plus,scale,tr
LD=np.longdouble
n=355
j=np.arange(n,dtype=int);nn=3*j;w=np.where(j,0.5,1.).astype(LD)
ad=j[:,None]+j;df=abs(j[:,None]-j);sg=np.sign(j[None,:]-j[:,None])
def masses():
    t=np.zeros((7,7),dtype=LD);t[0,0]=t[1,1]=1
    for k in range(2,7):t[k,k]=1/LD(2*k-1);t[k,k-2]=-t[k,k]
    return (t/(2*j[:7]+1))@t.T,np.diag([0]+[4/LD(2*k-1) for k in range(1,7)])
MV,MD=masses()
def twotrace(arr):
    a,b=arr[0],arr[1]
    arr[0]=scale(plus(a,scale(b,-1)),.5);arr[1]=scale(plus(a,b),.5)
def symbols(bank,l,r,m):
    bank.prepare(l,r,6,m.nodes);a=bank.samples.astype(LD);qw=m.weights.astype(LD)
    v=m.val.astype(LD);d=m.der.astype(LD)
    for f in (v,d):
        t=f[:,0].copy();f[:,0]=t+f[:,1];f[:,1]-=t
    h=LD(r)-LD(l)
    def terms(a,b,k):
        ab=(a[:,:,None]*b[:,None,:]).reshape(13,49)
        return (ab.T@(qw[:,None]*bank.samples[:,k].astype(LD))).reshape(7,7,709)
    return (terms(d,d,0)/h,terms(d,v,1),terms(v,v,2)*h,terms(v,v,3)*h,
        (d.T@(qw[:,None]*a[:,4,:n])+h*v.T@(qw[:,None]*(a[:,5,:n]+a[:,6,:n])))/16,
        h*v.T@(qw[:,None]*a[:,7,:n]))
def cell(bank,m,l,r,which,aux,field,q,mid,s):
    h=LD(r)-LD(l);d,sm,ag,pot,eta,kw=symbols(bank,l,r,m)
    pref=np.array(aux,dtype=LD)
    if which<0:pref+=5*field
    add=lambda a,k: w*(MD[a,k]*pref[0]/h+MV[a,k]*h*(pref[1]*nn**2+pref[2]))
    load=np.stack([eta,kw],axis=-1);G=np.zeros((2,2),dtype=LD)
    if which<0:
        q=q.astype(LD)
        t=q[0].copy();q[0]=(t+q[1])/2;q[1]=(q[1]-t)/2
        kq=np.einsum('ak,kjt->ajt',MD,q)*(w*field[0]/h)[None,:,None]
        kq+=np.einsum('ak,kjt->ajt',MV,q)*(w*h*(field[1]*nn**2+field[2]))[None,:,None]
        G=q.reshape(-1,2).T@kq.reshape(-1,2);load=np.concatenate([load,kq],axis=-1)
        H=np.array([w*(x+nn**2*(y+nn**2*z)) for x,y,z in mid],dtype=LD)
        z=H[:,:,None]*q;g=q.reshape(-1,2).T@z.reshape(-1,2)
        sel=np.flatnonzero(np.diag(g)>1e-70)
        if len(sel):
            rat=s[sel]/np.diag(g)[sel]
            if len(sel)==2 and (abs(g[0,1])>.985*np.sqrt(g[0,0]*g[1,1]) or max(rat)>.12):sel=sel[[np.argmin(rat)]]
            if len(sel)==1 and s[sel[0]]>.12*g[sel[0],sel[0]]:sel=[]
        e=0.;Y=None
        if len(sel):
            norm=np.sqrt(np.diag(g)[sel]);gs=g[np.ix_(sel,sel)]/(norm[:,None]*norm[None,:])
            ss=len(sel)*s[sel]/norm**2
            e=float(min(.25,max(.005,np.sqrt(max(ss)/max(.01,np.linalg.eigvalsh(gs.astype(float))[0])))))
            v=e*gs+np.diag(ss+2e-14)
            if len(sel)==1:iv=1/v
            else:
                det=v[0,0]*v[1,1]-v[0,1]*v[1,0]
                if not det>5e-7*max(v[0,0],v[1,1])**2:raise ArithmeticError("ill-conditioned two-column update")
                iv=np.array([[v[1,1],-v[0,1]],[-v[1,0],v[0,0]]])/det
            Y=z[:,:,sel]/norm
            Z=(Y@iv)*(e*(1+e))
    blocks=[[None]*7 for _ in range(7)]
    for a in range(7):
        for b in range(a,7):
            v=-(d[a,b][df]+d[a,b][ad])/2
            v+=1.5*j*(sm[a,b][ad]+sg*sm[a,b][df])+1.5*j[:,None]*(sm[b,a][ad]-sg*sm[b,a][df])
            v-=4.5*j[:,None]*j*(ag[a,b][df]-ag[a,b][ad])+(pot[a,b][df]+pot[a,b][ad])/2
            v[j,j]+=which*add(a,b)
            if which<0:
                if a==b:v[j,j]-=(1+LD(e)+3e-9)*H[a]
                if Y is not None:v+=Z[a]@Y[b].T
            A=pair(v)
            if a==b:
                A=scale(plus(A,tr(A)),.5)
            blocks[a][b]=A;blocks[b][a]=tr(A)
    for a in range(7):twotrace(blocks[a])
    for b in range(7):
        rr=[blocks[i][b] for i in range(7)];twotrace(rr)
        blocks[0][b],blocks[1][b]=rr[:2]
    rhs=[pair(a) for a in load];twotrace(rhs)
    return blocks,rhs,G
