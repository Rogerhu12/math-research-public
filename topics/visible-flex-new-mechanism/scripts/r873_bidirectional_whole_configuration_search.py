"""R873. A simultaneous, bidirectional configuration obstruction under the entire Euclidean group."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import isqrt

import numpy as np

from r873_whole_PL_anchor_and_triangle_covers import SCALE, cell_reader, make_tree, marked_vertices


def box_key(x):
    return tuple(tuple(int(t) for t in row) for row in x)


@lru_cache(maxsize=32768)
def squared_distance(a,b):
    lower=upper=0
    for al,au,bl,bu in zip(a[0],a[1],b[0],b[1],strict=True):
        lower+=max(0,al-bu,bl-au)**2
        upper+=max(abs(al-bu),abs(au-bl))**2
    return lower,upper


def separated(big,small,two_scaled_epsilon):
    # sqrt(big) > sqrt(small) + 2*SCALE*epsilon.
    p,q=two_scaled_epsilon.numerator,two_scaled_epsilon.denominator
    residue=(big-small)*q*q-p*p
    return residue>0 and residue*residue>4*small*p*p*q*q


def witness(a,b,pairs,tolerance):
    for i,j in pairs:
        al,au=squared_distance(a[i],a[j])
        bl,bu=squared_distance(b[i],b[j])
        if separated(al,bu,tolerance):
            return i,j,1,al,bu
        if separated(bl,au,tolerance):
            return i,j,-1,bl,au
    return None


def margin_floor(record):
    big,small=record[-2:]
    u=isqrt(small<<48)
    return isqrt(big<<48)-u-int(u*u!=small<<48)


def block(frontier,readers,anchors,epsilon,limit):
    if type(limit) is not int or not 1<=limit<=4096:
        raise ValueError('invalid checkpoint block size')
    fixed_a,fixed_b=anchors
    na,nb=len(fixed_a),len(fixed_b)
    pairs=list(combinations(range(na+nb),2))
    tol=2*SCALE*epsilon
    stack=list(frontier)
    refusals=[]
    floor=None
    splits=0
    held=None
    for _ in range(limit):
        if not stack:break
        state=stack.pop()
        if len(state)!=na+nb:raise ValueError('wrong number of genuine anchors')
        candidates=[readers[1 if i<na else 0](int(node),int(path))
                    for i,(node,path) in enumerate(state)]
        a=fixed_a+[box_key(candidates[i][0]) for i in range(na,na+nb)]
        b=[box_key(candidates[i][0]) for i in range(na)]+fixed_b
        failed=witness(a,b,pairs,tol)
        if failed is not None:
            i,j,sign,big,small=failed
            refusals.append(dict(cell=state,pair=[i,j],sign=sign,big=str(big),small=str(small)))
            local=margin_floor(failed)
            floor=local if floor is None else min(floor,local)
            continue
        changeable=[i for i,(_,children) in enumerate(candidates) if children]
        if not changeable:
            held=state
            stack.append(state)
            break
        def size(i):
            x=candidates[i][0]
            return sum(int(v)**2 for v in x[1]-x[0])
        i=max(changeable,key=size)
        for child in reversed(candidates[i][1]):
            new=list(state)
            new[i]=list(child)
            stack.append(new)
        splits+=1
    return dict(frontier=stack,pruned=refusals,splits=splits,held=held,
                minimum_scaled_floor=None if floor is None else str(floor))


def prepare_search(book,parent_id,paid_key,meshes,epsilon,subdivision=6,block_size=256,barycentric_sites=((),())):
    """Read both previously saved R865 meshes at their literal phase and material identity.

    parent_id must be the provider-verified R865 input fingerprint. paid_key is the original
    r865_same_upper_arrays_new_complete_bottom_two_phase_images semantic key. No old unit
    is invoked in this consumer. Supply epsilon as an exact nonnegative rational, not float.
    """
    if type(epsilon) not in (int,Fraction) or epsilon<0 or len(meshes)!=2:
        raise ValueError('expected an exact trial tolerance and both original images')
    epsilon=Fraction(epsilon)
    if not isinstance(parent_id,str) or len(parent_id)!=64 or any(c not in '0123456789abcdef' for c in parent_id):
        raise ValueError('the original R865 scientific identity is required')
    key=[parent_id,'r865_same_upper_arrays_new_complete_bottom_two_phase_images',paid_key]
    if len(barycentric_sites)!=2:raise ValueError('each received image needs its own anchor list')
    trees=[]
    labels=[]
    for phase,mesh in enumerate(meshes):
        trees.append(book.unit('r873_bound_all_native_faces',key+[phase],lambda:make_tree(mesh)))
        sites=[list(x) for x in barycentric_sites[phase]]
        labels.append(book.unit('r873_select_both_real_heights_bottoms_and_rims',key+[phase,sites],lambda:marked_vertices(mesh,sites)))
    readers=[cell_reader(tree,subdivision) for tree in trees]
    anchors=[[box_key(v) for v in label['boxes']] for label in labels]
    n=sum(len(side) for side in anchors)
    settings=key+[str(epsilon.numerator),str(epsilon.denominator),subdivision,block_size,
                  [label['additional_barycentric_sites'] for label in labels]]
    return dict(readers=readers,anchors=anchors,n=n,labels=labels,settings=settings,
                epsilon=epsilon,block_size=block_size)


def advance_one(book,search,prior):
    epsilon=search['epsilon']
    threshold=[str(epsilon.numerator),str(epsilon.denominator)]
    state=prior or dict(frontier=[[[0,1] for _ in range(search['n'])]],blocks=0,pruned=0,
                        scaled_floor=None,finished=False,discharged=False,lower=None,threshold=threshold)
    if state['finished']:return state
    step=state['blocks']
    block_result=book.unit('r873_complete_bidirectional_distance_block',search['settings']+[step],
                         lambda:block(state['frontier'],search['readers'],search['anchors'],
                                      epsilon,search['block_size']))
    local=block_result['minimum_scaled_floor']
    floors=[int(z) for z in (state['scaled_floor'],local) if z is not None]
    floor=min(floors) if floors else None
    frontier=block_result['frontier']
    new=dict(threshold=threshold,blocks=step+1,pruned=state['pruned']+len(block_result['pruned']),
             frontier=frontier,scaled_floor=None if floor is None else str(floor),
             held=block_result['held'],finished=not frontier or block_result['held'] is not None,
             discharged=not frontier,lower=None)
    if not frontier:
        if floor is None:raise ArithmeticError('a nonempty image pair needs a rejection witness')
        value=max(epsilon,Fraction(floor,2*SCALE*(1<<24)))
        new.update(lower=[str(value.numerator),str(value.denominator)],
                   anchor_ids=[label['vertices'].tolist() for label in search['labels']],
                   extra_sites=[label['additional_barycentric_sites'] for label in search['labels']],
                   applies_to='two whole native PL images')
    return new
