"""Price and correct the squared radius on the actual 79-ppm 142-link closed sphere.

The positional input is the original 40-span family, with all earlier physical
layers restored by the pinned workflow. No reparameterization is applied.
Both the true initial metric and the true symmetric middle metric are compared.
The scalar correction has zero value at the long-axis waist label. Reported
quadratures and whole-mesh curvature checks are sampled diagnostics.
"""
from r940_joint_area_null_physical_and_material_corrections_at_every_angular_half_knot import (
    np,sys,json,hashlib,Path,Files,Domain,corrected,basis,dot)
from scipy.special import lpmv,gammaln
from scipy.linalg import solve
PI=np.pi


def swap(F):
    out=F[:,:,:,::-1].copy()
    out=out[:,[1,0,2]]
    out[[2,4]]*=-1.
    return out


def raw_model(X,D):
    E,F,G=dot(X[1],X[1]),dot(X[1],X[2]),dot(X[2],X[2])
    det=E*G-F*F
    inverse=[G/det,-F/det,E/det]
    normal=np.cross(X[2],X[1],axis=0)/np.sqrt(det)
    def tang(Z):
        a,b=dot(Z,X[1]),dot(Z,X[2])
        return (G*a-F*b)/det,(E*b-F*a)/det
    christ=[tang(Z) for Z in X[3:]]
    second=[dot(Z,normal) for Z in X[3:]]
    K=(second[0]*second[2]-second[1]**2)/det
    # Integrate the original polar material coordinates. Quadrature is
    # open on the pole. The full azimuth uses all eight mirror copies.
    v=D.N.v
    dv=np.diff(np.r_[v,1.])
    dy=np.ones(len(D.N.phi));dy[[0,-1]]=.5
    weights=8./(4*PI)*np.sqrt(det)*D.N.L*D.lam*dv[:,None]*dy[None,:]*(D.N.phi[1]-D.N.phi[0])
    return (E,F,G,det,inverse,christ,K,weights)


def scalar_basis(D,degree):
    v=D.N.v[:,None];phi=D.N.phi[None,:];L=D.N.L;W=D.lam
    beta=PI*v/2;z=np.sin(beta);c=np.cos(beta)
    cols=[]
    for l in range(2,degree+1,2):
        for k in range(0,l+1,2):
            norm=np.sqrt(2*l+1)*np.exp(.5*(gammaln(l-k+1)-gammaln(l+k+1)))
            P=norm*lpmv(k,l,z)
            prev=norm*lpmv(k,l-1,z) if l>k else np.zeros_like(z)
            b1=((l+k)*prev-l*z*P)/c
            b2=(z/c)*b1-(l*(l+1)-(k/c)**2)*P
            a=np.cos(k*phi);s=np.sin(k*phi)
            cols.append([P*a-norm*lpmv(k,l,0.),b1*a*PI/(2*L),-k*s*P/W,
                         b2*a*(PI/(2*L))**2,-k*s*b1*PI/(2*L*W),-k*k*P*a/(W*W)])
    return np.asarray(cols).transpose(1,2,3,0)


def scalar_jets(Y):
    X,V,W,P,Q,S=Y
    return np.asarray([.5*dot(X,X),dot(X,V),dot(X,W),
                       dot(V,V)+dot(X,P),dot(V,W)+dot(X,Q),dot(W,W)+dot(X,S)])


def report_price(Z,model,B=None,ids=None):
    u,u1,u2,u11,u12,u22=Z
    E,F,G,d,inv,C,K,wt=model
    if B is not None:
        sl=ids
        u,u1,u2,u11,u12,u22=(x.ravel()[sl] for x in Z)
        E,F,G,d,K,wt=(x.ravel()[sl] for x in (E,F,G,d,K,wt))
        inv=[a.ravel()[sl] for a in inv]
        C=[(a.ravel()[sl],b.ravel()[sl]) for a,b in C]
    v1=inv[0]*u1+inv[1]*u2;v2=inv[1]*u1+inv[2]*u2
    p2=2*u-u1*v1-u2*v2
    pos=(2*u>0)&(p2>0)
    pclip=np.maximum(p2,.008)
    den=np.maximum(2*u,.008)**1.25/pclip**1.75
    h=[g-U+a*u1+b*u2 for g,U,(a,b) in zip((E,F,G),(u11,u12,u22),C)]
    h1,h2,h3=h
    det=(h1*h3-h2*h2)/d
    residual=det-K*p2
    if B is not None:
        t=[b-a[...,None]*B[1]-c[...,None]*B[2] for b,(a,c) in zip(B[3:],C)]
        j=-(h3[:,None]*t[0]-2*h2[:,None]*t[1]+h1[:,None]*t[2])/d[:,None]
        j-=2*K[:,None]*(B[0]-v1[:,None]*B[1]-v2[:,None]*B[2])
        # Positive fixed weight for the local normal equations.
        return den*residual,j*den[:,None],wt
    tr=inv[0]*h1+2*inv[1]*h2+inv[2]*h3
    focus=.29870*(abs(tr)/2+np.sqrt(np.maximum(0.,tr*tr/4-det)))/np.sqrt(pclip)
    full=quart=area=None
    if np.all(pos):
        angular_weight=wt*np.sqrt(p2)/(2*u)**1.5
        curvature_error=-(2*u)**2*residual/(p2*p2)
        full=float(np.sqrt(np.sum(angular_weight*curvature_error**2)))
        quart=float(np.sum(angular_weight*curvature_error**4)**.25)
        area=float(np.sum(angular_weight))
    return dict(rms=full,l4=quart,minimum_b2=float(p2.min()),
                focus=float(focus.max()),F_max=float(abs(residual).max()),
                angle_area=area)


def one_pose(Y,model,BB,idx,solveit):
    Z=scalar_jets(Y)
    norm=np.cross(Y[2],Y[1],axis=0);norm/=np.sqrt(dot(norm,norm))
    raw=report_price(Z,model)
    raw['real_support']=float(dot(Y[0],norm).min())
    if not solveit:return dict(input=raw)
    B=BB.reshape(6,-1,BB.shape[-1])[:,idx]
    ctrl=np.zeros(B.shape[-1])
    old=raw
    for _ in range(4):
        q,J,wt=report_price(Z+np.einsum('vijk,k->vij',BB,ctrl),model,B,idx)
        H=J.T@(wt[:,None]*J)
        step=solve(H+np.diag(1.e-8+5.e-12*np.diag(H)),-J.T@(wt*q),assume_a='pos')
        for h in (1.,.5,.125,.03125):
            change=ctrl+h*step
            new=report_price(Z+np.einsum('vijk,k->vij',BB,change),model)
            if new['rms'] is not None and (old['rms'] is None or new['rms']<old['rms']):
                ctrl,old=change,new
                break
        else:break
    return dict(input=raw,adjusted=old,coeff=ctrl.tolist())


def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 base=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 x=np.zeros((143,base.shape[1]));x[::2]=base;x[1::2]=.5*(base[1:]+base[:-1])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 old=dict(knots=[setup.sites[i] for i in fine],angular=40)
 n,az,degree=map(int,sys.argv[6:9])
 D=Domain(setup,setup.sites,az,n)
 V=basis(D,old,False)
 first=middle=None
 for j,(label,t,F,Z) in enumerate(corrected(D,V,plan,x,2)):
  if j==0:first=F.copy()
  middle=F.copy() if j>=141 else middle
 assert j==142 and first is not None and middle is not None
 first[0,2]-=.70
 middle[0,2]-=.70
 models=[raw_model(first,D),raw_model(middle,D)]
 BB=scalar_basis(D,degree)
 m,p=BB.shape[1:3]
 idx=np.arange(m*p).reshape(m,p)[::2,::2].ravel()
 records=[]
 for j,(label,t,F,Z) in enumerate(corrected(D,V,plan,x,2)):
  F=F.copy();F[0,2]-=.70
  for side,Y in enumerate((F,swap(F))):
   for m,model in enumerate(models):
    fit=j in (0,8,22,44,64,86,104,126,142) and (side==0 or m==0)
    row=one_pose(Y,model,BB,idx,fit)
    records.append(dict(node=j,side=side,target=['initial','middle'][m],**row))
    if fit:print('RADIUS_79',json.dumps({k:v for k,v in records[-1].items() if k!='coeff'}),flush=True)
  if j%25==0:print('PROGRESS',j,flush=True)
 Path('whole-79-half-radius.json').write_text(json.dumps(records,separators=(',',':')))
 for m in ('initial','middle'):
  table=[r['input'] for r in records if r['target']==m]
  vals=[r['rms'] for r in table if r['rms'] is not None]
  print('ACTUAL',m,json.dumps(dict(max_rms=max(vals) if vals else None,count=len(table),invalid=len(table)-len(vals),
        support=min(x['real_support'] for x in table),min_b2=min(x['minimum_b2'] for x in table),
        focal=max(x['focus'] for x in table))),flush=True)


if __name__=='__main__':main()
