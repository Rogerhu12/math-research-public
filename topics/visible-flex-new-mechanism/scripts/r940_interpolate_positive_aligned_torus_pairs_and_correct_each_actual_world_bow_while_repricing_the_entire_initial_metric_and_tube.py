"""Positive two-section interpolation and 624 independent physical directions.

Every time in a subinterval uses an explicitly aligned material chart and
proper world frame. The double spatial differences are actual Cartesian
deformations vanishing at both defining slices, with all two-jets.
"""
from pathlib import Path
import numpy as np
from scipy.ndimage import map_coordinates
from geometry import Basis
from co_moving_rational_torus import aligned,get_phase
from new_actual_rational_time_torus import OUTFILE,weightjets
from direct_registered_dyadic_area_torus import raw_stats
from curvature_controlled_registered_area_torus import modes
from canonical_joint_normal import material,report

ALIGN='integer_material_translations_and_rational_world_rotations_for_all_five_actual_sections.npz'
def shape_fields(C):
    def diff(a,b):
        return np.roll(C,(a,b),axis=(0,1))+np.roll(C,(-a,-b),axis=(0,1))-2*C
    return np.stack([diff(2,0),diff(0,2),diff(2,2)])
def base_jet(A,B,eta,u):
    d=1+u*eta[:,0];w=u*(1+eta[:,0])/d;b=u*(1-u)/d**2
    wx,wy=b*eta[:,1],b*eta[:,2]
    wxx=b*eta[:,3]-2*u*b/d*eta[:,1]**2
    wxy=b*eta[:,4]-2*u*b/d*eta[:,1]*eta[:,2]
    wyy=b*eta[:,5]-2*u*b/d*eta[:,2]**2
    delta=B-A;W=A+w[:,None,None]*delta
    W[:,1]+=wx[:,None]*delta[:,0];W[:,2]+=wy[:,None]*delta[:,0]
    W[:,3]+=2*wx[:,None]*delta[:,1]+wxx[:,None]*delta[:,0]
    W[:,4]+=wx[:,None]*delta[:,2]+wy[:,None]*delta[:,1]+wxy[:,None]*delta[:,0]
    W[:,5]+=2*wy[:,None]*delta[:,2]+wyy[:,None]*delta[:,0]
    return W

class World:
    def __init__(self,p):
        a=np.load(p/OUTFILE);r=np.load(p/ALIGN);self.K=a['controls'].astype(float)/int(a['denominator']);self.shape=self.K.shape[1:3]
        self.time=a['time'];self.weights=a['material_weight_controls'];self.sh=r['shift'];self.quat=r['quaternion'];self.cap=int(a['dnum'])/int(a['dden'])
        self.log=a['log_coefficients'];self.B=a['base_tensor'];self.l=a['log_increment']
        q=material((139,151),.356);T=Basis(q,*self.shape,1).jets(self.K[0])[:,1:3]
        self.A0=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1).mean()
        self.Ah=self.dens(material((229,247),.428)).mean()*np.sqrt(np.linalg.det(self.B))
    def dens(self,q):return np.exp(map_coordinates(self.log,q.T*np.asarray(self.log.shape)[:,None],order=5,mode='grid-wrap',prefilter=False)+modes(q)[0]@self.l)
    def pieces(self,j):
        C=self.K[4*j:4*j+5];return aligned(C,self.sh[j],self.quat[j])

class Grid:
    def __init__(self,f,shape,off):
        self.f=f;self.q=material(shape,off);self.b=Basis(self.q,*f.shape,2);self.eta=weightjets(self.q,f.weights)/32
    def setup(self,seg,k):
        f=self.f;Y,cc=f.pieces(seg);A=self.b.jets(Y[k]);B=self.b.jets(Y[k+1]);mid=(Y[k]+Y[k+1])/2
        V=np.array([self.b.jets(c) for c in shape_fields(mid)])
        return A,B,V,cc
    def table(self,j,k,params,st):
        f=self.f;A,B,V,cc=self.setup(j,k);ret=[]
        for uu in st:
            u=float(uu);v=(k+u)/4;t=f.time[j]+v*(f.time[j+1]-f.time[j])
            shift,_,_=get_phase(f.sh[j],f.quat[j],cc,v,f.shape)
            H=f.B*(f.A0/f.Ah*f.dens((self.q+shift)%1)[:,None,None])
            W=base_jet(A,B,self.eta,u)
            if np.any(params):W+=4*u*(1-u)*np.tensordot(params,V,axes=1)
            ret.append([t,j,k,u,*raw_stats(W,H,f.cap/10,f.A0)])
        return np.array(ret)
def summary(a):
    return np.array([max(1-a[:,6].min(),a[:,7].max()-1),a[:,8].max(),a[:,9].max()])
def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);f=World(p)
    work=Grid(f,(33,41),.421);coeff=[];wr=[];hard=.99965
    choices=np.array([[0,0,0],[.12,0,0],[-.12,0,0],[0,.12,0],[0,-.12,0],[0,0,.12],[0,0,-.12],[.09,.09,0],[-.09,-.09,0],[.07,.07,.07],[-.07,-.07,-.07]])
    for j in range(len(f.time)-1):
        for k in range(4):
            probes=[.21,.5,.79];a=work.table(j,k,choices[0],probes);ref=summary(a)
            best=0;score0=tuple([max(0.,max(ref[1:])-hard),ref[0]]);score=score0
            # Each tested direction changes actual Cartesian positions,
            # while both shared five-section knots stay fully fixed.
            for l,x in enumerate(choices[1:],1):
                z=summary(work.table(j,k,x,probes))
                if z[0]>ref[0]+.001:continue
                sc=(max(0.,max(z[1:])-hard),z[0])
                if sc<score:score=sc;best=l
            coeff.append(choices[best]);wr.append([j,k,best,*ref,*score])
    coeff=np.asarray(coeff).reshape(-1,4,3);held=Grid(f,(71,83),.612);parents=[];children=[]
    for j in range(len(f.time)-1):
        for k in range(4):
            u=np.unique(np.r_[0.,.128,.379,.625,.869,1.,(.193+j*.137+k*.27)%.99])
            parents.append(held.table(j,k,np.zeros(3),u));children.append(held.table(j,k,coeff[j,k],u))
    a,b=np.vstack(parents),np.vstack(children);knots=(b[:,3]==0)|(b[:,3]==1)
    fine=Grid(f,(97,101),.319);hot=np.unique(np.r_[np.argsort(-b[:,8])[:10],np.argsort(-b[:,9])[:8],np.argsort(-b[:,7])[:5],np.argsort(b[:,6])[:5]])
    extra=[]
    for i in hot:
        _,j,k,u=b[i,:4];j=int(j);k=int(k)
        extra.extend(fine.table(j,k,coeff[j,k],[u]))
    ex=np.array(extra);names=['ordinary metric','focal','directed ball']
    np.savez_compressed(out/'positive_pairwise_aligned_torus_and_actual_curvature_reserved_world_bows.npz',control=coeff,sampled_parent=a,sampled_changed=b,extra=ex,work=wr,
        directions=np.array([[2,0],[0,2],[2,2]]),denominator_reduction=32)
    rr=dict(segments=coeff.size//3,active_physical_segments=int(np.any(coeff,axis=-1).sum()),same_defining_slices=len(f.K),unchanged_initial_diameter_and_terminal_marks=True,
      guaranteed_material_denominator_above=.984,site_count=len(held.q),independent_times=len(np.unique(b[:,0])),fine_site_count=len(fine.q),
      before=summary(a).tolist(),after=summary(b).tolist(),held_knots=summary(b[knots]).tolist(),additional_fine=summary(ex).tolist(),
      fail_times={name:b[int(i),:4].tolist() for name,i in zip(names,[np.argmax(np.maximum(1-b[:,6],b[:,7]-1)),np.argmax(b[:,8]),np.argmax(b[:,9])])},
      maximum_cartesian_coefficient=float(abs(coeff).max()),endpoint_data='Identical integer arrays, exact inverse rigid frame and exact inverse material translation at all defining slices.')
    report(out,'positive-rational-pairs-with-real-spatial-world-bows-and-separated-knot-interior-prices.json',rr)
    print('positive-aligned-pairwise-world',rr,flush=True)
if __name__=='__main__':main()
