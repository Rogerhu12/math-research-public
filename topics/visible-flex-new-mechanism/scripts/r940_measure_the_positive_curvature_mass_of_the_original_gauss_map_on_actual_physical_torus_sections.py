"""Measure registered-invariant positive curvature mass on the true raw physical time sections."""
import json
from pathlib import Path
import numpy as np
from actual_focal_samples import approx
from affine_conformal_rows import rational_jets
from interval_material_anchors import exact_parameter
from actual_integrated_conormal_change import Parent
from joint_first_and_later_torus_odd_supports import report
from initial_normal_support_cover import main as initial_cover


from math import gcd
import numpy as np
from scipy.ndimage import label


def marked_components(J,diagonals=False):
    """Signed mass, component count, and rank of the sampled material winding subgroup."""
    nx,ny=J.shape;out={}
    for sign in (-1,1):
        v=sign*J;mask=v>0
        lab,num=label(mask,structure=np.ones((3,3),int) if diagonals else np.array([[0,1,0],[1,1,1],[0,1,0]]))
        adj=[[] for _ in range(num+1)]
        X,Y=np.indices(J.shape)
        for dx,dy in (((1,0),(0,1),(1,1),(1,-1)) if diagonals else ((1,0),(0,1))):
            xx=X+dx;yy=Y+dy;cross=(xx>=nx)|(yy>=ny)|(yy<0)
            aa=lab[cross];bb=lab[xx[cross]%nx,yy[cross]%ny]
            edges=set(zip(aa.tolist(),bb.tolist(),(xx[cross]//nx).tolist(),(yy[cross]//ny).tolist()))
            for a,b,h,k in edges:
                if a and b:adj[a].append((b,h,k));adj[b].append((a,-h,-k))
        masses=np.bincount(lab.ravel(),weights=np.where(mask,v,0).ravel(),minlength=num+1)/J.size
        counts=np.bincount(lab.ravel(),minlength=num+1)
        placed={};summary=[]
        for seed in range(1,num+1):
            if seed in placed:continue
            placed[seed]=(0,0);q=[seed];comp=[];winding=set()
            while q:
                a=q.pop();comp.append(a);x,y=placed[a]
                for b,h,k in adj[a]:
                    z=(x+h,y+k)
                    if b in placed:
                        u=z[0]-placed[b][0];w=z[1]-placed[b][1]
                        if u or w:winding.add((u,w))
                    else:placed[b]=z;q.append(b)
            basis=sorted(winding);rank=0;index=0;direction=None
            if basis:
                u,v0=basis[0];c=gcd(abs(u),abs(v0));direction=(u//c,v0//c)
                if direction[0]<0 or (direction[0]==0 and direction[1]<0):direction=(-direction[0],-direction[1])
                index=0
                for a,b in basis:
                    for d,e in basis:index=gcd(index,abs(a*e-b*d))
                rank=2 if index else 1
                if rank==1:
                    for i,j in basis:index=gcd(index,gcd(abs(i),abs(j)))
                else:direction=None
            summary.append(dict(mass=float(masses[comp].sum()),cells=int(counts[comp].sum()),rank=rank,index=index,direction=direction))
        summary.sort(key=lambda a:-a['mass'])
        out[str(sign)]=dict(total=float(sum(a['mass'] for a in summary)),count=len(summary),components=summary)
    return out


def check_periodic_components():
    x,y=np.meshgrid((np.arange(19)+.2)/19,(np.arange(23)+.3)/23,indexing='ij')
    for J,n,kind in ((np.ones_like(x),1,2),(np.sin(4*np.pi*y),2,1),((.071-(x-.5)**2-(y-.5)**2),1,0)):
        for diagonal in (False,True):
            row=marked_components(J,diagonal)['1']
            if row['count']!=n or any(c['rank']!=kind for c in row['components']):
                raise ArithmeticError(('periodic Gauss-mass component test',row,n,kind))
            if kind==1 and any(c['direction']!=(1,0) or c['index']!=1 for c in row['components']):
                raise ArithmeticError('incorrect marked winding generator')


def sample_mass(K,b,shape,phase):
    nx,ny=shape
    u,v=np.meshgrid((np.arange(nx)+phase)/nx,(np.arange(ny)+1-phase)/ny,indexing='ij')
    q=np.column_stack((u.ravel(),v.ravel()))
    parts=[]
    for local in np.array_split(q,(len(q)+719)//720):
        X=rational_jets(approx(K,local),b)
        n=np.cross(X[:,1],X[:,2]);j=np.linalg.norm(n,axis=1);n/=j[:,None]
        B=(X[:,3:]@n[:,:,None])[:,:,0]
        f=(B[:,0]*B[:,2]-B[:,1]**2)/j
        parts.append(f)
    w=np.concatenate(parts).reshape(nx,ny)
    plus=np.maximum(w,0).mean();minus=np.maximum(-w,0).mean()
    fields=[marked_components(w,d) for d in (False,True)]
    return [float(plus),float(minus),float(w.mean()),float(w.min()),float(w.max()),*fields]


def main():
    check_periodic_components()
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    A=Parent(p,expected=48532695219);source=A.rec['source_world']
    if A.B.bound['sha256']!='606f2fb442a8e88dfe4db5540ae2be9c0d0500c8f2a55261d7db7d120976e658' or A.h>=0:
        raise ArithmeticError('unexpected original Gauss map')
    ids=sorted(set([0,1,48,96,140,164,192,230,292,328,len(A.ts)-1]))
    result=[]
    for j in ids:
        b=np.array(list(map(float,exact_parameter(A.B.g['maps'],float(A.ts[j])))))
        values=[sample_mass(A.B.K[j],b,s,a) for s,a in [((103,107),.417),((241,251),.619)]]
        result.append([j,float(A.ts[j]),*values])
    pp=np.array([row[-1][0] for row in result]);i,j=np.argsort(pp)[[0,-1]]
    print('positive curvature mass on actual raw torus sections',[(r[0],r[2][:3],r[3][:3]) for r in result],'largest measured difference',result[i][0],result[j][0],float(pp[j]-pp[i]),flush=True)
    report(o,'positive_gaussian_curvature_mass_on_eleven_true_parent_time_sections_of_the_regular_odd_support_torus.json',
           dict(source=source,parent=A.B.bound,columns=['positive_mass','negative_mass','signed_mass','minimum','maximum','four_neighbor_periodic_components','eight_neighbor_periodic_components'],
                grids=[[103,107],[241,251]],sections=result,measured_extrema=[result[i][0],result[j][0]],
                scope='Two independent numerical quadratures of the immutable signed curvature density; sampled component topology and mass comparisons are not directed proofs.'))
    initial_cover()


if __name__=='__main__':main()
