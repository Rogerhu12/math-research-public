"""Independently verify the finite weighted skin using integer predicates and rational powers."""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
import json
from math import isqrt
from pathlib import Path
import time
import numpy as np
import gudhi
from torsion_helix_skin_actual_state import State,read
from torsion_helix_skin_active_orbit_bundle import Moving
from torsion_helix_whitney_constrained_center_repair import symmetry
from torsion_helix_true_band_minimax import ScientificCheckpoint,json_safe


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])


def det(G):
    if not G:return 1
    if len(G)==1:return G[0][0]
    if len(G)==2:return G[0][0]*G[1][1]-G[0][1]*G[1][0]
    return dot(G[0],cross(G[1],G[2]))


def dyadic(c,w):
    pp=[[float(v).as_integer_ratio() for v in row] for row in c]
    ww=[float(v).as_integer_ratio() for v in w]
    E=max(max(b.bit_length()-1 for row in pp for a,b in row),
          max((b.bit_length())//2 for a,b in ww))
    S=1<<E
    p=[tuple(a*(S//b) for a,b in row) for row in pp]
    weight=[a*(S*S//b) for a,b in ww]
    if any(S%b for row in pp for _,b in row) or any(S*S%b for _,b in ww):raise ArithmeticError('Dyadic lift failed')
    return S,p,weight


class Exact:
    def __init__(self,c,q2,ts):
        self.S,self.p,self.w=dyadic(c,2*q2)
        self.lift=[dot(a,a)-w for a,w in zip(self.p,self.w)]
        self.tets=[tuple(sorted(map(int,k))) for k in ts]
        if len(set(self.tets))!=len(self.tets):raise ArithmeticError('Duplicate tetrahedron')
        blocks=[set() for _ in range(4)]
        for s in self.tets:
            for d in range(1,5):blocks[d-1].update(combinations(s,d))
        self.blocks=[sorted(x) for x in blocks]
        if set(s[0] for s in self.blocks[0])!=set(range(len(c))):
            raise ArithmeticError('An unverified invisible input site occurs')
        self.cof=defaultdict(list)
        for d in range(1,4):
            for s in self.blocks[d]:
                for face in combinations(s,d):self.cof[face].append(s)
        self.sphere={};self.plane={};self.bounds={};self.hull=set()

    def ball(self,ids):
        if ids in self.sphere:return self.sphere[ids]
        p=self.p;w=self.w;i=ids[0];P=p[i]
        if len(ids)==1:
            rec=(P,1,-Q(w[i]),[1])
        else:
            v=[sub(p[j],P) for j in ids[1:]];G=[[dot(x,y) for y in v] for x in v]
            g=det(G)
            if g<=0:raise ArithmeticError('A reported regular simplex has dependent original vertices')
            rhs=[G[j][j]+w[i]-w[ids[j+1]] for j in range(len(v))]
            nums=[]
            for j in range(len(v)):
                mat=[row.copy() for row in G]
                for k in range(len(v)):mat[k][j]=rhs[k]
                nums.append(det(mat))
            b=2*g;delta=tuple(sum(z*vv[k] for z,vv in zip(nums,v)) for k in range(3))
            a=tuple(b*P[k]+delta[k] for k in range(3))
            rec=(a,b,Q(dot(delta,delta),b*b)-w[i],[b-sum(nums)]+nums)
        self.sphere[ids]=rec
        return rec

    def gap(self,a,b,i,j):
        p=self.p;l=self.lift
        return (l[j]-l[i])*b-2*(a[0]*(p[j][0]-p[i][0])+a[1]*(p[j][1]-p[i][1])+
                                      a[2]*(p[j][2]-p[i][2]))

    def supporting(self,a,b,i):
        p=self.p;l=self.lift
        z0=l[i]*b-2*dot(a,p[i]);u,v,w=2*a[0],2*a[1],2*a[2]
        return all(k*b-u*x-v*y-w*z>=z0 for (x,y,z),k in zip(p,l))

    def face_plane(self,key):
        if key not in self.plane:
            p=self.p;n=cross(sub(p[key[1]],p[key[0]]),sub(p[key[2]],p[key[0]]))
            self.plane[key]=(n,dot(n,p[key[0]]))
        return self.plane[key]

    def triangulation(self):
        planes=defaultdict(list);outer=interior=zero_fold=0
        for face in self.blocks[2]:
            around=self.cof[face];n,h=self.face_plane(face)
            if len(around) not in (1,2):raise ArithmeticError('Invalid triangle incidence')
            sl=[]
            for simplex in around:
                k=next(i for i in simplex if i not in face);side=dot(n,self.p[k])-h
                if not side:raise ArithmeticError('Zero exact tetrahedral volume')
                orient=1 if side<0 else -1
                planes[simplex].append((tuple(orient*z for z in n),orient*h))
                sl.append((k,side))
            if len(sl)==1:
                outer+=1;sgn=1 if sl[0][1]<0 else -1
                if any(sgn*(dot(n,x)-h)>0 for x in self.p):raise ArithmeticError('Boundary plane fails support')
                for d in range(1,4):self.hull.update(combinations(face,d))
            else:
                interior+=1
                if sl[0][1]*sl[1][1]>=0:raise ArithmeticError('Interior tetrahedra are on one side')
                a,b,_,_=self.ball(around[0]);gap=self.gap(a,b,around[0][0],sl[1][0])
                if gap<0:raise ArithmeticError('The locally weighted lifted graph is nonconvex')
                zero_fold+=int(gap==0)
        # All oriented interior triangular chains cancel. Off their lower
        # skeleton the number of containing positive tetrahedra is a constant
        # throughout the convex-hull interior. Recover that degree once.
        seed=self.tets[len(self.tets)//2];found=None
        for z in (2,3,5,7,11,17,23):
            ws=[1,z,z*z,z**3];den=sum(ws)
            pt=tuple(sum(w*self.p[j][k] for w,j in zip(ws,seed)) for k in range(3))
            hit=0;on=False
            for half in planes.values():
                signs=[dot(n,pt)-h*den for n,h in half]
                if max(signs)<0:hit+=1
                elif max(signs)==0:on=True;break
            if not on:
                if hit!=1:raise ArithmeticError('The signed cover does not have degree one')
                found=z;break
        if found is None:raise ArithmeticError('No generic exact coverage test point')
        return dict(outer_facets=outer,interior_facets=interior,exact_flat_regular_folds=zero_fold,
               degree_one_witness_tetrahedron=seed,degree_one_witness_integer_parameter=found,
               regular_simplex_counts=[len(a) for a in self.blocks])

    def evaluate(self):
        A={};U={};B={};good=[];alpha0=[[] for _ in range(4)]
        gabriel=blocked=0
        for d in range(3,-1,-1):
            for s in self.blocks[d]:
                a,b,R,w=self.ball(s)
                if d==3:
                    # The validated degree-one triangulation with nonnegative
                    # local regular folds gives global lifted support.
                    A[s]=R;B[s]=R
                else:
                    children=self.cof[s]
                    inherited=min(A[k] for k in children)
                    if R>inherited:raise ArithmeticError('Inherited dual minimum violates its affine lower bound')
                    if R==inherited or self.supporting(a,b,s[0]):
                        A[s]=R;gabriel+=1
                    else:A[s]=inherited;blocked+=1
                    B[s]=None if s in self.hull else max(B[k] for k in children if B[k] is not None)
                if A[s]<=0:alpha0[d].append(s)
        for d in range(4):
            for s in self.blocks[d]:
                a,b,R,w=self.ball(s)
                U[s]=R if d==0 else max(U[k] for k in combinations(s,d))
                if min(w)>=0:U[s]=max(U[s],R)
                lo=max(A[s],-U[s]);hi=max(self.w[i] for i in s)
                if B[s] is not None:hi=min(hi,B[s])
                if lo<=hi:good.append((lo,s))
        if not good:raise ArithmeticError('The zero surface has no feasible power faces')
        low,key=min(good)
        if low<=0:raise ArithmeticError('There is no positive certified reach')
        ties=[s for x,s in good if x==low]
        p=low/(self.S*self.S)
        ell=p/2
        return ell,alpha0,dict(critical_simplex=key,all_exact_ties=ties,feasible_mixed_faces=len(good),
               exact_Gabriel_faces=gabriel,inherited_alpha_faces=blocked,
               exact_reach_squared_numerator=str(ell.numerator),exact_reach_squared_denominator=str(ell.denominator),
               minimum_power_decimal=float(p),critical_alpha=float(A[key]/self.S**2),
               critical_simplex_upper_power=float(U[key]/self.S**2))

    def diameter(self):
        best=0;pair=None
        for i,(x,y,z) in enumerate(self.p):
            for j in range(i):
                a,b,c=self.p[j]
                d=(x-a)**2+(y-b)**2+(z-c)**2
                if d>best:best=d;pair=(j,i)
        return Q(best,self.S**2),pair



def bit_rank(cols,rows):
    idx={s:j for j,s in enumerate(rows)};piv={}
    for key in cols:
        v=0
        for face in combinations(key,len(key)-1):
            if face not in idx:raise ArithmeticError('The exact alpha threshold is not closed under faces')
            v^=1<<idx[face]
        while v:
            k=v.bit_length()-1
            if k not in piv:piv[k]=v;break
            v^=piv[k]
    return len(piv)


def betti(blocks):
    ranks=[0]+[bit_rank(blocks[d],blocks[d-1]) for d in (1,2,3)]+[0]
    return [len(b)-ranks[i]-ranks[i+1] for i,b in enumerate(blocks)],ranks


def directed_sqrt(value,digits=15):
    if value<0:raise ArithmeticError('Negative squared quantity')
    ten=10**digits;low=isqrt(value.numerator*ten**2//value.denominator)
    hi=low if low**2*value.denominator==value.numerator*ten**2 else low+1
    return Q(low,ten),Q(hi,ten)


def display(frac,digits=15):
    scale=10**digits
    if scale%frac.denominator:raise ValueError('Rational does not lie on stated decimal grid')
    v=frac.numerator*(scale//frac.denominator)
    return ('-' if v<0 else '')+str(abs(v)//scale)+'.'+str(abs(v)%scale).zfill(digits)


def raw_hash(a):
    return sha256(np.ascontiguousarray(a).tobytes()).hexdigest()


def tetrahedra(c,q2):
    reg=gudhi.DelaunayComplex(points=c.tolist(),weights=(2*q2).tolist(),precision='exact')
    tree=reg.create_simplex_tree(filtration='alpha',output_squared_values=True)
    return np.asarray([sorted(s) for s,a in tree.get_filtration() if len(s)==4],dtype=np.int64)


def verify(c,q2,ts,cp=None):
    X=Exact(c,q2,ts)
    tri=X.triangulation()
    if cp:cp.save('integer_mesh_degree_convexity_and_weighted_Delaunay',tri)
    reach2,al,report=X.evaluate()
    groups,ranks=betti(al)
    diam2,pair=X.diameter()
    radius=directed_sqrt(Q.from_float(float(q2.max())))
    cent=directed_sqrt(diam2);R=directed_sqrt(reach2)
    Dh=(cent[1]+2*radius[1]);Dl=(cent[0]+2*radius[0])
    exact_D_formula=(q2[pair[0]]==q2.max() and q2[pair[1]]==q2.max())
    out=dict(source_dyadic_precision_exponent=X.S.bit_length()-1,
       regular=tri,exact_alpha_zero_counts=[len(x) for x in al],boundary_F2_ranks=ranks,
       exact_body_Betti_F2=groups,critical=report,center_diameter_pair=pair,
       max_site_radius_interval=[display(x) for x in radius],
       center_diameter_interval=[display(x) for x in cent],
       exact_diameter_formula_attained=bool(exact_D_formula),
       skin_D_lower=display(Dl) if exact_D_formula else None,skin_D_upper=display(Dh),
       reach_interval=[display(x) for x in R],
       R_over_D_gt_one_tenth=bool(100*reach2>Dh*Dh),
       R_over_D_lower_numeric=float(R[0]/Dh),
       certified_reach_minus_D_over_ten_lower=str(R[0]-Dh/10))
    if cp:cp.save('exact_integer_regular_skin_reach_diameter_and_homology',out)
    return out


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input-checkpoint',required=True);ap.add_argument('--equal-repair',required=True)
    ap.add_argument('--weighted-repair',required=True);ap.add_argument('--radius-return',required=True)
    ap.add_argument('--bundle-return',help='Optional full official active-bundle JSON with state_parameter/extra sites')
    ap.add_argument('--save-state',required=True,help='Save the exact finite dataset as IEEE binary arrays plus verified candidate tetrahedra')
    ap.add_argument('--checkpoint-file',default='exact_whitney_finite_checkpoints.jsonl')
    o=ap.parse_args();cp=ScientificCheckpoint(o.checkpoint_file);start=time.perf_counter_ns()
    try:
        if gudhi.__version__!='3.11.0':raise ValueError('Use the original gudhi==3.11.0 candidate generator')
        # A thickened four-site spatial control has an exactly determined neck squared radius 1/2.
        control=np.array([[0.,0,0],[2.,0,0],[0.,7.,0],[0.,0.,8.]])
        cq=np.ones(4)
        co=verify(control,cq,tetrahedra(control,cq))
        if (Q(int(co['critical']['exact_reach_squared_numerator']),
              int(co['critical']['exact_reach_squared_denominator']))!=Q(1,2) or
            co['exact_body_Betti_F2'][0]!=3):raise ArithmeticError('Exact independent ball-chain control failed')
        cp.save('exact_analytic_ball_chain',co)
        st=State(o.input_checkpoint,o.equal_repair,o.weighted_repair)
        rr=read(o.radius_return)['best'];r=rr['r'];t=st.t
        base,q0,meta=st.build(r,fraction_scale=np.asarray(rr['all_weight_scales']))
        M=Moving(base,q0,len(st.p),st.n,r,t,symmetry(st.ns,st.nu))
        # Official active-orbit result 46909251219/job143559862627; this rounded
        # real tuple specifies the reproducible finite input independently of any true Frenet closure.
        x=np.array([.3683109064785504,.20715940007444364,.00008075189006497886,.060416556453568915])
        target=.22427986793764293;c,q2=M.data(x)
        if o.bundle_return:
            returned=read(o.bundle_return)
            if np.max(abs(x-returned['state_parameter']))>1.e-12 or np.max(abs(c[len(st.p):]-
                 returned['all_extra_centers']))>2.e-9 or np.max(abs(q2[len(st.p):]-returned['all_extra_q2']))>1.e-10:
                raise ArithmeticError('The true official active orbit or sites did not reconstruct')
        ts=tetrahedra(c,q2);dest=Path(o.save_state);dest.parent.mkdir(parents=True,exist_ok=True)
        np.savez_compressed(dest,centers=c,squared_radii=q2,tetrahedra=ts,shrink=.5,
                            original_site_count=len(st.p),material_ribbon_points=st.p,material_ribbon_normals=st.n,
                            material_ribbon_parameters=st.labels)
        digests=dict(centers=raw_hash(c),squared_radii=raw_hash(q2),tetrahedra=raw_hash(ts),
                      native_npz=sha256(dest.read_bytes()).hexdigest())
        cp.save('saved_exact_binary_finite_input_before_rational_verification',dict(hashes=digests,
                    vertices=len(c),tetrahedra=len(ts),shrink=.5))
        result=verify(c,q2,ts,cp)
        agrees=abs(float(result['reach_interval'][0])-target)<2.e-8
        if not agrees:raise ArithmeticError('Directed finite result differs from the official power computation')
        result.update(source_hashes=digests,exact_geometry_agrees_with_archived_numeric=agrees,
             science_ns=time.perf_counter_ns()-start,
             scope='Exact rational finite input and mixed-cell geometry. Exact Frenet closure, continuous ribbon contacts, material action, smoothing and a common metric require independent proofs.')
        print(json.dumps(json_safe(result),sort_keys=True,allow_nan=False),flush=True)
    finally:
        cp.close();print('FINITE_EXACT_SKIN_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    main()
