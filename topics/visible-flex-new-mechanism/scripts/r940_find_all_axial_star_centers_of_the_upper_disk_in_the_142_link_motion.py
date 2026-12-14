"""Axial star centers of the complete upper physical disk on all the original 79 ppm links.

The sample includes the true physical meridian normals and the entire changing
waist. End values at the north regular chart are obtained from the fine radial
mesh, so the printed bounds here are finite-grid diagnostics.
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



def axial(F,r):
    X=F[0];N=np.cross(F[2],F[1],axis=0);N/=np.sqrt(dot(N,N))
    S=dot(X,N);vz=N[2]
    min_i=np.unravel_index(S.argmin(),S.shape)
    def interval(b):
        pos=vz>1.e-9;neg=vz<-1.e-9;flat=~(pos|neg)
        lo=np.max((S[neg]-b)/vz[neg],initial=-50.)
        hi=np.min((S[pos]-b)/vz[pos],initial=50.)
        ok=bool((not flat.any() or np.min(S[flat])>=b) and lo<=hi)
        return float(lo),float(hi),ok
    bottom,top=-.25,1.
    for _ in range(40):
        b=(bottom+top)/2
        if interval(b)[2]:bottom=b
        else:top=b
    return dict(best=bottom,centers_best=interval(bottom),centers_needed=interval(r),
        original_min=float(S[min_i]),original_arg=list(map(int,min_i)),normal_at=N[:,min_i[0],min_i[1]].tolist(),
        position_at=X[:,min_i[0],min_i[1]].tolist())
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
 n,az=map(int,sys.argv[6:8])
 D=Domain(setup,setup.sites,az,n)
 V=basis(D,old,False)
 data=[]
 for j,(label,t,F,Z) in enumerate(corrected(D,V,plan,x,2)):
  entry=axial(F,.29875)
  entry['node']=j
  entry['spot']=[float(D.N.v[entry['original_arg'][0]]),float(D.N.phi[entry['original_arg'][1]])]
  data.append(entry)
  if j in [0,24,43,72,100,124,142]:print('AXIAL',json.dumps(entry),flush=True)
 lo=max(x['centers_needed'][0] for x in data)
 hi=min(x['centers_needed'][1] for x in data)
 print('ALL_CENTERS',json.dumps(dict(fixed=[lo,hi],worst=min(data,key=lambda x:x['best']),failed=sum(not x['centers_needed'][2] for x in data))),flush=True)
 Path('axial-cap-centers.json').write_text(json.dumps(data))
if __name__=='__main__':main()
