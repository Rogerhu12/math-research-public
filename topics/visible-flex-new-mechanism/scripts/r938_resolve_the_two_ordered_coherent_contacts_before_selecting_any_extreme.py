"""Compute both signed ball inequalities before selecting active fitted pairs.

Equal material rays are identified by exact source arithmetic. Distinct rays
with a tiny material chord are evaluated from the same coherent Cartesian map
and all its spatial first and second derivatives. The source and target can
belong to different chart faces.
"""
from itertools import combinations
import numpy as np
from scipy.spatial import cKDTree
from r938_all_material_charts_and_cap_frames_of_the_coherent_reversed_strong_sphere import CoherentLoops

class ResolvedLoops(CoherentLoops):
    def attach_material_pairs(self,world):
        self.contact_world=world
        pairs=cKDTree(self.material[:,0]).query_pairs(2.e-7,output_type='ndarray')
        self.material_near=[(int(i),int(j)) for i,j in pairs]
        self.near_pairs=set(self.material_near)
        self.accurate_key=None

    def parity(self,packet):
        if self.phase==1. and getattr(self,'accurate_key',None) is not None and self.accurate_result[1] is packet:
            return self.registered_endpoint
        return super().parity(packet)

    def sample(self,q,dummy,tau):
        original,packet=super().sample(q,dummy,tau)
        if not hasattr(self,'contact_world'):return original,packet
        key=self.phase,q[0].tobytes(),float(tau)
        if key==self.accurate_key:return self.accurate_result
        row=dict(original);Y,n,G,dirs,lam,F,K,ball,P,ns=packet
        extra_pairs=set()
        groups={}
        for i,point in enumerate(P):
            groups.setdefault(tuple(point),[]).append(i)
        for group in groups.values():
            if len(group)>1:extra_pairs.update(combinations(group,2))
        candidates=set(self.material_near)|extra_pairs
        detailed=[];resolved=[];diagonal=[];coincident=[]
        for i,j in sorted(candidates):
            for a,b in ((i,j),(j,i)):
                A=tuple(self.labels[a]);B=tuple(self.labels[b])
                data=self.contact_world.setup_pair(A,B,8)
                if data is None or data['one_material_point']:
                    diagonal.append([self.label(a),self.label(b)]);continue
                if (i,j) not in self.near_pairs:
                    # Equal binary positions on remote material labels may be a genuine self-intersection.
                    coincident.append([self.label(a),self.label(b)]);continue
                res=self.contact_world.pair(A,B,self.phase,q[0],tau,8)
                if res is None:raise ArithmeticError('distinct source rays lost their contact')
                _,info=res;speed2=info['average_tangent_squared']
                if speed2<=0 or not np.isfinite(speed2):
                    coincident.append([self.label(a),self.label(b)]);continue
                orient=1 if ns[a]@np.array(info['normalized_cofactor'])>=0 else -1
                proj=info['signed_physical_projection_per_material_length_squared']*orient
                score=2*tau*abs(proj)/speed2
                if not np.isfinite(score):raise ArithmeticError('unresolved signed near contact')
                resolved.append((float(score),a,b,1 if proj>=0 else -1))
                detailed.append(dict(source=self.label(a),target=self.label(b),q_ratio=float(score),
                    physical_squared_chord_per_material_squared=speed2,
                    corrected_projection_per_material_squared=float(proj),
                    level_residual_over_length_squared=info['level_residual_over_length2']))
        ordinary=[tuple(r) for r in ball if tuple(sorted((r[1],r[2]))) not in candidates]
        # Once any unaltered order statistic remains, all omitted ordinary scores
        # are bounded by the last original retained score. Preserve >=16 for the cone selector.
        if len(ordinary)<16:
            ordinary=[]
            for start in range(0,len(P),96):
                ids=np.arange(start,min(len(P),start+96))
                d=P[None,:,:]-P[ids,None,:];rr=np.einsum('ijk,ijk->ij',d,d)
                proj=np.einsum('ijk,ik->ij',d,ns[ids])
                rr[np.arange(len(ids)),ids]=np.inf
                for a,b in candidates:
                    if start<=a<start+len(ids):rr[a-start,b]=np.inf
                    if start<=b<start+len(ids):rr[b-start,a]=np.inf
                safe=np.where(rr>0,rr,np.inf)
                score=2*tau*abs(proj)/safe
                flat=np.argpartition(score.ravel(),-min(24,score.size))[-min(24,score.size):]
                i,j=np.unravel_index(flat,score.shape)
                ordinary.extend((float(score[a,b]),int(ids[a]),int(b),1 if proj[a,b]>=0 else -1) for a,b in zip(i,j,strict=True))
        active=sorted(ordinary+resolved,reverse=True)[:max(16,len(ball))]
        if not active:raise ArithmeticError('empty ordered contact set')
        worst,i,j,sign=active[0]
        row.update(native_direct_ball=original['balls'],native_direct_coincidences=original['coincidences'],
            balls=[worst,self.label(i),self.label(j),sign],coincidences=coincident,
            material_diagonal=diagonal,resolved_near_orders=detailed)
        self.accurate_result=row,(Y,n,G,dirs,lam,F,K,active,P,ns)
        self.accurate_key=key
        return self.accurate_result
