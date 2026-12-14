"""Read the very same Hermite tensor as the three calibrated poses.
Freeze all binary64 entries. Test the leading intrinsic Gauss curvature
coefficient exactly at every midpoint of the polar angular grid. Test a
possible alternative by cutting to the isotropic polar limit.
"""
from r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target import (
 np,sys,time,start,json,hashlib,Path,report,Files,input_poses,refined_graph,
 stretch,velocity,physical,memory,common_tensor,transport,dot,norm,sym_frame,sp)
from fractions import Fraction as Q
from r940_fix_the_symmetric_cubics_with_zero_center_derivatives_and_reprice_each_material_chord import controls
from flint import arb as A,ctx
ctx.prec=180

def exact(v):
 return Q.from_float(float(v))

def arc(x):
 return A(x.numerator)/x.denominator

def triple(H,j):
 # The angular midpoint. The value and its first two angular
 # derivatives are exact linear expressions in w and 1/w.
 ans=[]
 for f in H.ref:
  a,b=map(exact,f.values[0][1][-1,j:j+2])
  u,v=map(exact,f.values[1][1][-1,j:j+2])
  ans.append(((a+b)/2,(u-v)/8,3*(b-a)/2,-(u+v)/4,v-u))
 return ans

def poly(terms):
 # w times (X_a-X_a''-4X_b'-2X_c).
 # X contains v derivatives at the pole.
 a,b,c=terms
 return -a[4]-4*b[2],a[0]-4*b[3]-2*c[0],a[1]-2*c[1]

def logcoef(H):
 n=len(H.p)-1
 assert n>0 and abs(H.p[-1]-np.pi/2)<1.e-12
 a,b,c=H.ref
 h=exact(H.alpha)
 assert h>0
 for j,f in enumerate((a,b,c)):
  assert np.all(f.values[0][0][-1]==(0. if j==1 else float(h)))
  assert not np.any(f.values[1][0][-1])
 top=[];pos=neg=sym=0
 for j in range(n):
  terms=triple(H,j)
  u,v,w=poly(terms)
  d=exact(H.p[j+1])-exact(H.p[j])
  S=u/d+v+w*d
  if S>0:neg+=1
  elif S<0:pos+=1
  if u or v or w:sym+=1
  top.append((S,j))
 for S,j in [max(top),min(top)]:
  terms=triple(H,j)
  u,v,w=map(arc,poly(terms))
  d=A.pi()/(2*n)
  scale=-1/(arc(h)**2*A.pi())
  result=scale*arc(S)
  ideal=scale*(u/d+v+w*d)
  report('WITNESS',index=j,argument=float(.5*(H.p[j]+H.p[j+1])),numerator=str(S.numerator),
         denominator=str(S.denominator),rho_K=str(result),uniform=str(ideal))
 report('LEADING',positive=pos,negative=neg,symbolic=sym,alpha=str(h))

def curves(B,h,w):
 # Evaluate at all left corners of rectangular cells.
 a=B[0,0]
 r=3.*(B[1,0]-a)/h
 p=3.*(B[0,1]-a)/w
 t=6.*(B[2,0]-2.*B[1,0]+a)/h**2
 u=9.*(B[1,1]-B[0,1]-B[1,0]+a)/(h*w)
 v=6.*(B[0,2]-2.*B[0,1]+a)/w**2
 return a,r,p,t,u,v

def curv(H,B,r,h,w):
 # Convert the spherical orthonormal frame to the northern
 # material chart and use the first kind Christoffel symbols.
 A,X,Y,XX,XY,YY=curves(B,h,w)
 U=np.pi/2.;V=np.cos(U*r)
 Vx=-U*np.sin(U*r)
 W=np.zeros_like(V)+U
 W0=np.stack([W*W,W*V,V*V])
 W1=np.stack([0.*W,W*Vx,2.*V*Vx])
 W2=np.stack([0.*W,-W**3*V,2.*(Vx*Vx-W*W*V*V)])
 E,F,G=W0*A
 du=W0*X+W1*A;dv=W0*Y
 uu=W0*XX+2.*W1*X+W2*A
 uv=W0*XY+W1*Y
 vv=W0*YY
 D=E*G-F*F
 a=(.5*du[0],du[1]-.5*dv[0])
 b=(dv[1]-.5*du[2],.5*dv[2])
 c=(.5*dv[0],.5*du[2])
 def prod(m,n):
  return (G*m[0]*n[0]+E*m[1]*n[1]-F*(m[0]*n[1]+m[1]*n[0]))/D
 return (uv[1]-.5*(uu[2]+vv[0])+prod(c,c)-prod(a,b))/D

def test(H):
 values=[np.stack([f.values[j][i] for f in H.ref]) for i,j in ((0,0),(1,0),(0,1),(1,1))]
 arrays=[H.r,H.p,*values]
 digest=hashlib.sha256()
 for a in arrays:digest.update(a.astype('<f8').tobytes())
 np.savez('frozen.npz',r=H.r,p=H.p,A=values[0],X=values[1],Y=values[2],Z=values[3])
 report('FROZEN',entries=digest.hexdigest(),file=hashlib.sha256(Path('frozen.npz').read_bytes()).hexdigest(),
        sizes=[list(a.shape) for a in arrays])
 logcoef(H)
 K=[];jump=[]
 for i in range(0,len(H.r)-1,16):
  l=min(len(H.r)-1,i+16)
  B=controls(values,H.r,H.p,i,l)
  r=H.r[i:l,None];h=np.diff(H.r)[i:l,None]
  w=np.diff(H.p)[None,:]
  K.append(curv(H,B,r,h,w))
  if i:
   jump.append(K[-1][0]-last)
  if l<len(H.r)-1:
   last=curv(H,B[::-1],H.r[i+1:l+1,None],-h,w)[-1]
  if l==len(H.r)-1:
   # Replace only the polar derivatives and mixed derivatives.
   # A separate regularization is needed at the seams.
   C=[u.copy() for u in values]
   for t in (1,3):C[t][:,-1]=0.
   P=controls(C,H.r,H.p,l-1,l)
   a,b,c=np.moveaxis(B[:,:,:, -1:,:],2,0)
   margin=(.5*(a+c)-np.hypot(.5*(a-c),b)).min()
   a,b,c=np.moveaxis(B[:,:,:, -1:,:]-P,2,0)
   cost=(abs(.5*(a+c))+np.hypot(.5*(a-c),b)).max()/margin
   report('LAST',margin=float(margin),slope_cost_ppm=1.e6*float(cost),h=float(h[-1,0]))
 K=np.concatenate(K)
 assert np.isfinite(K).all()
 for k in [K,-K]:
  i,j=np.unravel_index(int(np.argmax(k)),k.shape)
  report('EXTREME',v=float(H.r[i]),p=float(H.p[j]),i=int(i),j=int(j),K=float(K[i,j]))
 for q in (1,10,11.21,20,40,100,1000):
  m=np.abs(K)>q
  report('DIAGNOSTIC',above=q,count=int(m.sum()),away=int(m[:-7].sum()),
         first=float(H.r[np.nonzero(m)[0][0]]) if m.any() else None)
 report('SEAMS',sampled=float(np.max(np.abs(jump))),elapsed=time.monotonic()-start)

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
 which=[0,6,8,18,44,48,75,90,142]

 path=Path('quarter-interior.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='16cf664b47df1e58d266de9fb1d26fc4e7bd5f01694d8a5889398518d7cb0811'
 with np.load(path,allow_pickle=False) as P:
  params=P['params'];weights=P['controls'];assert list(P['which'])==which

 path=Path('hermite-center.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='793af97adad1875fbb03fd5829981c45737b1ed36eb614ec668116d006c7f4a2'
 D,data=input_poses(setup,old,plan,x,[142],7,1200,params[-1:])
 with np.load(path,allow_pickle=False) as P:ref,common=common_tensor(D,data[-1],P)
 test(ref[0].H)
if __name__=='__main__':main()
