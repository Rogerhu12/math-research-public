"""Retain the one Hermite comparison tensor from the nine-pose fit.
Interpolate the two material components and the physical graph through
every real half link. Measure both true signed curvatures, graph norms
and the strain without refitting the common tensor.
"""
from r940_all_angular_quarter_knots_in_the_coupled_true_interior_height_and_full_inverse_material_chart import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,whiten,corrected,dot,basis,factor,input_poses,make_frame,
 graph_basis,velocity,area_weights,scalar,volume,stretch,norm,profile,
 compute,sym_frame,area_row)
from r940_a_fixed_hermite_reference_for_both_material_coordinates_including_the_last_polar_span import full_reference,transport,physical,measure
from scipy.interpolate import RectBivariateSpline

def present(k,D,T,N,c,Y,extra,ref,common):
 n=N[0].shape[1]
 v,p,i,j,u,l=transport(D,T,c[:-n])
 det=i*l-j*u
 lam,A=physical(D,N,c[-n:],Y,extra)
 X=(l*A[1]-u*A[2])/det
 W=(i*A[2]-j*A[1])/det
 G=(dot(X,X),dot(X,W),dot(W,W))
 base=[z.ev(v,p) for z in ref];C=np.stack([z.ev(v,p) for z in common])
 H=sym_frame(base,G);H[0]-=1.
 price=measure(H*1.e6,C)
 a,b=np.unravel_index(np.argmax(price),price.shape)
 shift=A[0]-Y[0]
 V=np.cross(A[1],A[2],axis=0);V/=np.sqrt(dot(V,V))
 P=dot(A[1],A[1]),dot(A[1],A[2]),dot(A[2],A[2])
 B=[dot(V,z) for z in A[3:]]
 margin=1.-.29871*norm(sym_frame(P,B)).max()
 w,u,t=[(z@c[-n:]).reshape(shift.shape[1:])*1.e-6 for z in N[:3]]
 x=stretch(w*Y[1]+u*Y[0]);y=stretch(w*Y[2]+t*Y[0])
 old=dot(Y[1],Y[1]),dot(Y[1],Y[2]),dot(Y[2],Y[2])
 raw=dot(x,x),dot(x,y),dot(y,y)
 slope=np.sqrt(norm(sym_frame(old,raw)).max())
 return np.array([.5*k,price[a,b],D.N.v[a],D.N.phi[b],margin,np.sqrt(dot(shift,shift).max()),
                   slope,lam,det.min(),det.max()])

def audit(setup,old,plan,x,which,params,weights,area,common,ref,n,az):
 out=[];affine=[]
 for k,z,F,D,V,dr,da in compute(setup,old,plan,x,n,az,2):
  if not k:
   N=graph_basis(D,old);T=velocity(D,80,D.f.sites)
  pos=np.searchsorted(which,k)
  if k in which:
   h=params[pos]
   C=weights[pos]
   Y=F*np.exp(h[:3])[None,:,None,None]
   Y=Y+h[3]*profile(Y)
   extra=area[pos]
  else:
   a=(k-which[pos-1])/(which[pos]-which[pos-1])
   C=(1.-a)*weights[pos-1]+a*weights[pos]
   Y=F*np.exp(z)[None,:,None,None]
   ell,Y=scalar(Y,dr,da,23.06099610645241)
   h=np.r_[z,ell];extra=None
  affine.append(h)
  row=present(k,D,T,N,C,Y,extra,ref,common)
  out.append(row)
  if k%10==0 or k in which:
   report("POSE",clock=.5*k,anchor=k in which,error=float(row[1]),margin=float(row[4]),
          displacement=float(row[5]),slope=float(row[6]),memory=memory(),elapsed=time.monotonic()-start)
 table=np.asarray(out,dtype="<f8")
 assert len(table)==143
 for label,items in [('anchor',table[which]),('omitted',np.delete(table,which,axis=0))]:
  a=items[items[:,1].argmax()]
  report('TABLE',group=label,peak=float(a[1]),clock=float(a[0]),location=a[2:4].tolist(),
         above=[int((items[:,1]>z).sum()) for z in (77.5,100.,125.,150.)],
         minmargin=float(items[:,4].min()),maxposition=float(items[:,5].max()),
         maxslope=float(items[:,6].max()),area=float(abs(items[:,7]).max()),
         det=[float(items[:,8].min()),float(items[:,9].max())],elapsed=time.monotonic()-start)
 path=Path('all-times.npz')
 np.savez(path,retained=np.asarray(affine),table=table)
 report('SAVE',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),table=hashlib.sha256(table.tobytes()).hexdigest())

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
 with np.load(path,allow_pickle=False) as P:
  common=[RectBivariateSpline(P['v'],P['phi'],z) for z in P['center']]
  area=P['area']
 D,data=input_poses(setup,old,plan,x,[142],7,1200,params[-1:])
 ref=full_reference(D,data[-1])
 del D,data
 audit(setup,old,plan,x,which,params,weights,area,common,ref,5,720)
if __name__=='__main__':main()
