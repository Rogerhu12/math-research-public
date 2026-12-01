"""Outward full-surface distance graph with unrestricted unlabelled material partners.

The source vertices are true surface-point boxes. Each colour may use every
target cell, including cells simultaneously used by other colours. All edge
decisions use integer squared distances. Floating choices select landmarks and
the order in which the exact graph is searched.
"""
from fractions import Fraction
from math import ceil, floor, isqrt
from time import monotonic
import numpy as np
from r938_outward_binary_intervals_for_the_actual_registered_strip import total
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import (
    cylindrical,helical,Spine,N0,L,R,SIGMA,packed,Box,up)

SCALE=1<<24


def encode(box):
    a=np.asarray(box.lo);b=np.asarray(box.hi)
    if not np.all(np.isfinite(a)) or not np.all(np.isfinite(b)) or np.any(a>b):
        raise ArithmeticError('nonfinite or reversed whole-position box')
    if max(np.max(abs(a)),np.max(abs(b)))>=8.:raise ArithmeticError('integer coordinate budget')
    return np.floor(a*SCALE).astype(np.int64),np.ceil(b*SCALE).astype(np.int64)


def pair2(lo,hi,p,q):
    gap=np.maximum(0,np.maximum(lo[p]-hi[q],lo[q]-hi[p]))
    far=np.maximum(abs(lo[p]-hi[q]),abs(lo[q]-hi[p]))
    return np.sum(gap*gap,axis=-1),np.sum(far*far,axis=-1)


class InitialCover:
    def __init__(self,nu,np_,spine=None):
        if nu*np_>2300 or min(nu,np_)<2:raise ValueError('requested target cover outside the declared memory bound')
        spine=Spine(N0) if spine is None else spine
        lim=up(up(L/2+R)+SIGMA)
        U=np.linspace(-lim,lim,nu+1);P=np.linspace(-4.,4.,np_+1)
        ii,jj=np.indices((nu,np_));ii=ii.ravel();jj=jj.ravel()
        lo=[];hi=[]
        for k in range(0,len(ii),96):
            i=ii[k:k+96];j=jj[k:k+96]
            M=cylindrical(Box(U[i],U[i+1]),Box(P[j],P[j+1]))
            X=packed(helical(M,N0,(0.,0.),spine)[0]);a,b=encode(X)
            lo.extend(a);hi.extend(b)
        self.lo=np.asarray(lo,np.int64);self.hi=np.asarray(hi,np.int64)
        self.minimum=np.empty((len(ii),len(ii)),np.int64);self.maximum=np.empty_like(self.minimum)
        for k in range(0,len(ii),40):
            i=np.arange(k,min(len(ii),k+40))[:,None];j=np.arange(len(ii))[None,:]
            self.minimum[i,j],self.maximum[i,j]=pair2(self.lo,self.hi,i,j)
        self.shape=nu,np_
        self.material=[(float(U[i]),float(U[i+1]),float(P[j]),float(P[j+1])) for i,j in zip(ii,jj,strict=True)]

    def cover_error_units(self,position_error):
        # The interval code encloses the native source at each covered label.
        # An extra error permits a declared position companion, independently of
        # landmark interval errors already included by their actual evaluator.
        return ceil(Fraction(position_error)*SCALE)


def select_landmarks(P,maximum=7):
    P=np.asarray(P,dtype=float);center=P.mean(axis=0);X=P-center
    if len(P)<4:raise ValueError('at least four distinct true terminal labels required')
    seed=int(np.argmax(np.sum(X*X,axis=1)))
    selected=[seed]
    for rank in range(1,min(maximum,len(P))):
        distances=np.min(np.sum((P[:,None]-P[selected][None])**2,axis=2),axis=1)
        if rank==2:
            a=P[selected[1]]-P[seed]
            score=np.linalg.norm(np.cross(P-P[seed],a),axis=1)
        elif rank==3:
            axis=np.cross(P[selected[1]]-P[seed],P[selected[2]]-P[seed])
            score=abs((P-P[seed])@axis)
        else:score=distances
        score[selected]=-1
        ix=int(np.argmax(score))
        if score[ix]<=0:break
        selected.append(ix)
    return selected


def length_box(a,b):
    a,b=int(a),int(b);u=isqrt(b)
    return isqrt(a),u+int(u*u<b)


def graph(cover,landmarks,threshold,source_error=0,target_error=0,limit=50000,seconds=8):
    """Exhaust or return a surviving assignment. Errors are Euclidean radii."""
    if threshold<0 or source_error<0 or target_error<0:raise ValueError('nonnegative distance budgets required')
    L=[];H=[]
    for p in landmarks:
        a,b=encode(p);L.append(a);H.append(b)
    L=np.asarray(L);H=np.asarray(H);n=len(L);m=len(cover.lo)
    if n<2:raise ValueError('two distinct source colours required')
    allowance=ceil(2*(Fraction(threshold)+Fraction(source_error)+Fraction(target_error))*SCALE)
    maximum=cover.maximum;minimum=cover.minimum
    adjacency={};target_counts={};windows={}
    for i in range(n):
        for j in range(i):
            a,b=length_box(*pair2(L,H,i,j));l=max(0,a-allowance);h=b+allowance
            if h>=1<<31:raise ArithmeticError('integer distance square budget')
            compatible=(maximum>=l*l)&(minimum<=h*h)
            rows=np.packbits(compatible,axis=1,bitorder='little')
            adjacency[i,j]=adjacency[j,i]=[int.from_bytes(v.tobytes(),'little') for v in rows]
            target_counts[i,j]=int(np.count_nonzero(compatible));windows[i,j]=(a,b)
    visits=0;solution=None;expired=False;deadline=monotonic()+seconds
    def search(domains,selected):
        nonlocal visits,solution,expired
        if not domains:solution=dict(selected);return True
        if visits>=limit or monotonic()>=deadline:expired=True;return True
        visits+=1
        colour=min(domains,key=lambda i:domains[i].bit_count())
        remaining=domains[colour]
        while remaining:
            bit=remaining&-remaining;remaining^=bit;cell=bit.bit_length()-1
            left={i:d&adjacency[colour,i][cell] for i,d in domains.items() if i!=colour}
            if any(not d for d in left.values()):continue
            selected[colour]=cell
            if search(left,selected):return True
            del selected[colour]
        return False
    stopped=search(dict.fromkeys(range(n),(1<<m)-1),{})
    excluded=not stopped
    result=dict(target_cover=list(cover.shape),scale=SCALE,threshold=str(threshold),colours=n,
        source_position_allowance=str(source_error),target_position_allowance=str(target_error),visited_nodes=visits,
        termination='all_assignments_excluded' if excluded else ('node_or_time_limit' if expired else 'unresolved_full_assignment'),
        image_lower=str(threshold) if excluded else '0',finite_material_partners=None,blocked_candidate=None,
        compatible_ordered_pairs={str(k):v for k,v in target_counts.items()})
    if solution is not None:
        assignment=[solution[i] for i in range(n)]
        result['finite_material_partners']=[list(cover.material[j]) for j in assignment]
        options=[]
        for i in range(n):
            for j in range(i):
                a,b=windows[i,j];p,q=assignment[i],assignment[j]
                c,d=length_box(minimum[p,q],maximum[p,q])
                # Relative to the witnessed assignment: increase source chord
                # past d, or decrease below c. A new proof still uses all cells.
                options.extend(((d+allowance-a,1,i,j,d),(b+allowance-c,-1,i,j,c)))
        gap,sign,i,j,edge=min(options)
        result['blocked_candidate']=dict(indices=[i,j],sign=sign,needed_change_units=gap,
            corresponding_cell_edge_units=edge,pair_fraction=float(Fraction(gap,SCALE)))
    return result

class ImageFit:
    def __init__(self,facets,c,limits,size):
        self.facets=facets
        X=facets.float_base+facets.float_basis@c
        self.ids=select_landmarks(X,size)
        self.labels=[facets.labels[i] for i in self.ids]
        self.base=facets.G[self.ids];self.B=facets.B[self.ids]
        spine=Spine(N0)
        self.covers=[InitialCover(n,p,spine) for n,p in limits]

    def read(self,c,D,source_error,targets,target_error=0):
        X=self.base+total(self.B[:,:,None]*c[None,:,:],axis=1)
        points=[X[i] for i in range(len(self.ids))]
        result=dict(labels=self.labels,initial_diameter_upper=str(D),lower='0',relative_lower='0',proposal=None,reports=[])
        for idx,frac in enumerate(targets):
            e=Fraction(frac)*D
            if e<=Fraction(result['lower']):continue
            for cover in self.covers:
                # This tests the terminal landmarks against every true initial
                # material cell. A terminal common translation is immaterial.
                rec=graph(cover,points,e,source_error,target_error,limit=55000,seconds=6.)
                result['reports'].append(rec)
                if rec['termination']=='all_assignments_excluded':
                    result['lower']=str(e);result['relative_lower']=str(Fraction(frac));break
                blk=rec['blocked_candidate']
                if blk and (result['proposal'] is None or idx==len(targets)-1):
                    result['proposal']=dict(blk,labels=[self.labels[j] for j in blk['indices']],
                        target_relative=str(frac),target_resolution=rec['target_cover'])
        return result
