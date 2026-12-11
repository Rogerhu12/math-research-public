"""Verify actual spatial neighborhoods of the tight registered feet on one retained physical edge."""
import numpy as np
from scipy.spatial.transform import Rotation
from flint import arb
from forward_bounds import I,down,up
from directed_registered_section_jets import Section,integral_controls
from certify_complete_areas_and_material_motion import moments,gauss10
from affine_conformal_rows import DEN
import section_edge_polynomials as edge


def choose(F,G,ticks,fun):
    R=Rotation.from_quat(ticks).as_matrix()
    active=set()
    contacts=[]
    for t in (0.,.5,1.):
        J=(1.-t)*F+t*(G@R)
        T=J[:,1:3];normal=np.cross(T[:,0],T[:,1])
        normal/=np.linalg.norm(normal,axis=1)[:,None]
        L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
        b=np.einsum('pik,pk->pi',J[:,[3,4,4,5]],normal).reshape(-1,2,2)
        principal=np.linalg.eigvalsh(L@b@L.swapaxes(1,2))
        active.update((int(np.argmin(principal[:,0])),int(np.argmax(principal[:,1]))))
        X=np.ascontiguousarray(J[:,0]);N=np.ascontiguousarray(normal)
        near=np.empty((len(X),2),dtype=np.int32);score=np.empty((len(X),2))
        fun(len(X),X,N,score,near)
        d=X[near]-X[:,None]
        curvature=2*np.einsum('pib,pb->pi',d,N)/np.einsum('pib,pib->pi',d,d)
        for k in (0,1):
            p=int(np.argmax(abs(curvature[:,k])));q=int(near[p,k])
            active.update((p,q));contacts.append((p,q))
    ids=np.array(sorted(active),int)
    local={p:i for i,p in enumerate(ids)}
    pairs=np.array(sorted({(local[a],local[b]) for a,b in contacts}),dtype=int)
    return ids,pairs


def run(qg,jets,gi,vertices,K,ts,g,layers,new_sections,endpoint_nets,proof,i,j,ticks,profile):
    F=jets[i][gi];G=jets[j][gi]
    ids,pairs=choose(F,G,ticks,g['fun'])
    centers=qg[ids]
    width=2**-22
    domain=I(down(centers-width),up(centers+width))
    # Use actual surface area at each endpoint, including the common source scale.
    star=moments(integral_controls(g['source'][0])/DEN,gauss10(),2)
    def vertex(v):
        k,m=vertices[v];Y=K;ls=layers
        if m:
            Y=K.copy()
            if m>0:
                ends,M=endpoint_nets[m];Y[k]=ends[0 if k==0 else -1];ls=layers+[M]
            else:Y[k]=new_sections[k][m]
        obj=Section(Y,ts,k,g,ls,area_star=star)
        exact=obj.at(domain)
        return edge.I(exact.l,exact.h),[float(obj.scale.l),float(obj.scale.h)]
    A,scale0=vertex(i)
    B,scale1=vertex(j)
    r=float(up(float((arb(proof['initial_physical_diameter'])/10).upper())))
    check=[]
    if 'q_ticks' in profile:
        q=np.asarray(profile['q_ticks'],dtype=float)/int(profile['denominator'])
        mesh=len(q)-1
        for k in range(mesh):
            check.append(edge.verify_spatial_piece(A,B,ticks,r,pairs[:,0],pairs[:,1],k,mesh,
                                                    (float(q[k]),float(q[k+1]))))
    else:
        beta=int(profile['beta_ticks'])/2**20
        R=edge.pose(ticks)
        check.append(dict(focal=edge.focal(A,B,R,r,beta=beta),
                          ordered=edge.two_feet(A,B,R,r,pairs[:,0],pairs[:,1],beta=beta)))
    passed=all(w['negative']==0 and w['undecided']==0 for c in check for z in c.values() for w in z)
    return dict(vertices=[vertices[i],vertices[j]],relative_quaternion=list(map(int,ticks)),
                endpoint_scales=[scale0,scale1],half_width=width,material_centers=centers.tolist(),
                ordered_material_boxes=pairs.tolist(),mesh=check,passed=passed,physical_radius=r)
