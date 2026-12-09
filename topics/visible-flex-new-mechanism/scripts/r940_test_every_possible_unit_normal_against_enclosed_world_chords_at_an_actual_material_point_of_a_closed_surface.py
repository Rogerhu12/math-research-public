"""Exact necessary rolling-ball test at a material point using only enclosed world positions."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def dot(a, b):
    return sum(u*v for u,v in zip(a,b))


def slabs(boxes, quantization, radius):
    if quantization<=0 or radius<=0 or len(boxes)<2:
        raise ValueError("positive scale and a material foot are required")
    for box in boxes:
        if len(box)!=3 or any(a>b for a,b in box):
            raise ValueError("unordered world position enclosure")
    center=boxes[0]
    rows=[]
    for index, point in enumerate(boxes[1:],1):
        chord=tuple(a+b-u-v for (a,b),(u,v) in zip(point,center))
        error=tuple(b-a+v-u for (a,b),(u,v) in zip(point,center))
        squared=sum((abs(a)+e)**2 for a,e in zip(chord,error))
        limit=Fraction(squared,4*quantization)/radius+sum(error)
        bound=-(-limit.numerator//limit.denominator)
        if any(chord):
            divisor=gcd(gcd(gcd(abs(chord[0]),abs(chord[1])),abs(chord[2])),bound)
            rows.append((tuple(a//divisor for a in chord),bound//divisor,index))
    return rows


def enclose_normals(rows):
    """Enumerate all possible extreme points, including multiply active vertices."""
    if any(b<=0 for _,b,_ in rows):
        raise ValueError("nonpositive widths require an affine-dimension reduction")
    full_rank=False
    compatible=0
    best_num=-1
    best_den=1
    active=None
    for triple in combinations(range(len(rows)),3):
        (a,h,_),(b,k,_),(c,l,_)=(rows[j] for j in triple)
        bc,ca,ab=cross(b,c),cross(c,a),cross(a,b)
        det=dot(a,bc)
        if det==0:
            continue
        full_rank=True
        square=det*det
        for s,t in product((-1,1),repeat=2):
            # Central symmetry accounts for the complementary four sign choices.
            numerator=tuple(h*u+s*k*v+t*l*w for u,v,w in zip(bc,ca,ab))
            if any(abs(dot(axis,numerator))>width*abs(det) for axis,width,_ in rows):
                continue
            compatible+=1
            scal=dot(numerator,numerator)
            if scal*best_den>best_num*square:
                best_num,best_den=scal,square
                active=dict(rows=[rows[j][2] for j in triple],signs=[1,s,t],
                            vector_numerator=list(numerator),vector_denominator=det)
    if not full_rank:
        return dict(full_rank=False,strict_exclusion=False)
    if compatible==0:
        raise ArithmeticError("a bounded full-dimensional symmetric polytope has vertices")
    ratio=Fraction(best_num,best_den)
    return dict(full_rank=True,compatible_vertex_representatives=compatible,
                maximum_squared_normal_length=str(ratio),strict_exclusion=ratio<1,
                maximum_rows_and_vector=active,number_of_slabs=len(rows))


def price(boxes, quantization, radius):
    rows=slabs(boxes,quantization,radius)
    return enclose_normals(rows)
