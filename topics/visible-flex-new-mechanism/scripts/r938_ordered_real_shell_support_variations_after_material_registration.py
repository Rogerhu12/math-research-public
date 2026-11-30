"""Actual orbit supports and both signed material normal-ball differentials for the spatial correction."""
from functools import lru_cache
from types import SimpleNamespace
import numpy as np
from scipy.spatial import cKDTree
from r859_material_two_jets_with_variations import Jet,variable
from r910_entire_wider_stationary_shell_and_hard_jets import sample
from r929_actual_broadened_Enneper_connector_and_whole_world import unpack
from r938_constant_positive_phase_witness_rows_and_complete_retests import frozen_support
from r938_postregistered_cartesian_fields_on_both_complete_bridges import M,SIZE,basis,limits
from r938_two_buffered_spaces_without_the_retired_R924_reference import EXTENSION,RING_END


def operand_columns(port,grid,Y,i,need_normal=False):
    first=int(np.flatnonzero(grid['piece']==1)[0]);G=np.zeros((3,SIZE))
    if grid['piece'][i]!=1:return G,G.copy()
    t,p=grid['t'],grid['phi'];k,j=divmod(i-first,len(p));s=port.clock.at(variable(np.array([[t[k]]]),(1,0,0)))
    for arm,origin in enumerate((EXTENSION,RING_END)):
        x=float(s.value[0,0])-float(origin);lo,hi=limits(arm)
        if lo<x<hi:
            slots=slice(3*M*arm,3*M*(arm+1))
            def cols(ir,ip):
                vals=basis(np.array([x]),np.array([p[j]]),arm,ir,ip)[0,0]
                return (vals[None,:,None]*np.eye(3)[:,None,:]).reshape(3,M*3)
            G[:,slots]=cols(0,0)
            if not need_normal:return G,None
            T,C=Y[1,k,j],Y[2,k,j];cross=np.cross(T,C);mag=np.linalg.norm(cross)
            if not np.isfinite(mag) or mag<=0:raise ArithmeticError('singular material normal at support')
            N=cross/mag
            dT=cols(1,0)*float(np.asarray(s.at(1,0)).ravel()[0]);dC=cols(0,1)
            dc=np.cross(dT.T,C)+np.cross(T,dC.T)
            dN=((dc-(dc@N)[:,None]*N)/mag).T
            if grid['normals'][i]@N<0:dN=-dN
            NG=np.zeros_like(G);NG[:,slots]=dN
            return G,NG
    return G,G.copy()


def operands(port,z,grid,phases,tau,top):
    q,a,b=unpack(z);t=grid['t'];p=grid['phi'];Y=port.meridians(t,p,a,port.split(q)[-1])['six']
    pts,N,cur,lab,faces=sample(SimpleNamespace(t=t,s=p),{'Y':Y},grid['stats']['rim_order'],phase=0.,static_angles=p)
    if (not np.array_equal(lab,grid['piece']) or not np.array_equal(faces,grid['faces'])
        or np.max(abs(pts-grid['vertices']))>2.e-9):
        raise ValueError('signed supports and the authentic orbit geometry disagree')
    grid=dict(grid,normals=N)
    @lru_cache(maxsize=128)
    def deriv(i):return operand_columns(port,grid,Y,i,True)
    gap,diam,address=frozen_support(grid,lambda i:pts[i])
    dgap,ddiam,_=frozen_support(grid,lambda i:deriv(i)[0]);L=float(np.linalg.norm(gap));D=float(np.linalg.norm(diam))
    if min(L,D)<=0:raise ValueError('degenerate attained orbit distance')
    dD=(diam/D)@ddiam;ratio_rate=((gap/L)@dgap-(L/D)*dD)/D
    guards=[('attaining direction toward full opposite orbital shell',ratio_rate)]
    record=dict(orbit_operand=address,positive_contact_witnesses=[],coincident_distinct_vertex_ids=[])
    active=lab<=1
    for phase in phases:
        c=np.cos(phase);s=np.sin(phase);R=np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])
        P=pts.copy();norm=N.copy();P[active]=P[active]@R.T;norm[active]=norm[active]@R.T
        # Pairs with either deformable material node, in both orders. At a constant
        # phase this union rotates the moving mesh while the stationary mesh stays fixed.
        ii=np.flatnonzero(lab==1)
        neighbors=cKDTree(P).query_ball_point(P[ii],2*tau)
        best={}
        for i,near in zip(ii,neighbors,strict=True):
            i=int(i)
            jj=np.asarray([int(j) for j in near if j!=i],dtype=int)
            if not len(jj):continue
            d=P[jj]-P[i];sq=np.einsum('ij,ij->i',d,d)
            coinc=jj[sq==0.]
            if len(coinc) and len(record['coincident_distinct_vertex_ids'])<8:
                record['coincident_distinct_vertex_ids'].append([float(phase),i,int(coinc[0])])
            for rev in (False,True):
                nd=np.einsum('ij,ij->i',-d,norm[jj]) if rev else d@norm[i]
                for sign in (-1,1):
                    val=2*tau*sign*nd-sq
                    for piece in np.unique(lab[jj]):
                        ids=np.flatnonzero((lab[jj]==piece)&(val>0.))
                        if not len(ids):continue
                        candidates=ids[np.argsort(-val[ids],kind='stable')[:top]]
                        name=(bool(rev),int(piece),int(sign));old=best.get(name,[])
                        old.extend((float(val[k]),int(jj[k]) if rev else i,i if rev else int(jj[k])) for k in candidates)
                        best[name]=sorted(set(old),reverse=True)[:top]
        for (rev,piece,sign),items in best.items():
            for debit,i,j in items:
                P0,N0=deriv(i);P1,_=deriv(j)
                if active[i]:P0,N0=R@P0,R@N0
                if active[j]:P1=R@P1
                d=P[j]-P[i];dd=P1-P0
                change=2*tau*sign*(d@N0+norm[i]@dd)-2*d@dd
                if np.linalg.norm(change)>1.e-12:
                    guards.append(('decrease existing sampled signed excess',-change))
                    record['positive_contact_witnesses'].append(dict(phase=float(phase),source=i,target=j,
                                sign=sign,excess=debit,source_piece=int(lab[i]),target_piece=int(lab[j])))
    return guards,record
