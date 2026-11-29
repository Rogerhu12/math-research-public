"""Validated sector transport of the R907 second form, along its two distinct characteristic families."""
from fractions import Fraction as Q

from r907_true_material_on_two_complete_collars import DEN, I, val, union, hull, endpoints

START=Q(1,2)
STOP=Q(83,100)
FORM_RANGE=union(Q(976,1000),1)
SOURCE=Q(83,1000)


def array_index(x,n):
    return max(0,min(n-1,int((x+1)*n//2)))


def clipped(a,b):
    return max(a,Q(-1)),min(b,Q(1))


def gather(rows,a,b,coordinate):
    if a>b:
        raise ArithmeticError('empty material characteristic interval')
    n=len(rows)
    i,j=array_index(a,n),array_index(b,n)
    return hull([row[coordinate] for row in rows[i:j+1]])


def previous_value(rows,foot,coordinate):
    a,b=endpoints(foot)
    low,high=clipped(a,b)
    parts=[]
    if low<=high:
        parts.append(gather(rows,low,high,coordinate))
    if a<-1 or b>1:
        parts.append(val(1))
    return hull(parts)


def unpack(rows):
    return [(I(*map(int,p)),I(*map(int,q))) for p,q in rows]


def pack(rows):
    return [[p.pack(),q.pack()] for p,q in rows]


def sector_sources(collar,y,v,p,q):
    norm=(1+v.sq()).sqrt()
    ur,lr=collar.transport(y*norm)
    unitx,unity=v/norm,1/norm
    pair=1-p*q
    half=(p+q)/2
    return (-(unitx+unity*p)*ur*pair+half*lr*(unity-unitx*p),
            (unitx-unity*q)*ur*pair+half*lr*(unity+unitx*q))


def step(collar,old,y0,y1):
    """Enclose P,Q on a whole y-slab and on its upper face, for every v=x/y."""
    delta=y1-y0
    n=len(old)
    if n<2 or not START<=y0<y1<=STOP:
        raise ValueError('invalid closed R907 sector strip')
    faces=[Q(2*i,n)-1 for i in range(n+1)]
    whole=[]
    err=union(-SOURCE*delta,SOURCE*delta)
    for i in range(n):
        lo,hi=faces[i:i+2]
        # |dv/dy|<=4. An earlier entering ray has the exact value 1.
        deps=union(lo-4*delta,hi+4*delta)
        whole.append(tuple((previous_value(old,deps,j)+err).meet(FORM_RANGE) for j in (0,1)))
    end=[]
    for i in range(n):
        lo,hi=faces[i:i+2]
        a,b=clipped(lo-4*delta,hi+4*delta)
        p,q=(gather(whole,a,b,j) for j in (0,1))
        f,g=sector_sources(collar,union(y0,y1),union(a,b),p,q)
        top=union(lo,hi)*y1
        record=[]
        for j,vel,rate in ((0,q,f),(1,-p,g)):
            # Extend velocity with any value in the same tube if the true backward
            # path reaches its incoming boundary before y0. Its artificial origin
            # then stays outside: velocity Q>0 at the left boundary and -P<0 at right.
            foot=(top-delta*vel)/y0
            fraction=union(0,delta) if foot.lo < -DEN or foot.hi > DEN else val(delta)
            if foot.lo==-DEN or foot.hi==DEN:
                fraction=union(0,delta)
            source=previous_value(old,foot,j)
            record.append((source+fraction*rate).meet(whole[i][j]))
        end.append(tuple(record))
    return pack(whole),pack(end)


class Atlas:
    """One named paid operation per complete strip. No science on import."""
    def __init__(self,book,identity,collar,radial_strips,angular_parts):
        if not isinstance(radial_strips,int) or radial_strips<8 or not isinstance(angular_parts,int) or angular_parts<8:
            raise ValueError('explicit sector partition required')
        self.collar=collar;self.n=angular_parts
        self.levels=[START+(STOP-START)*i/radial_strips for i in range(radial_strips+1)]
        self.slabs=[]
        old=[(val(1),val(1))]*angular_parts
        for i,(l,h) in enumerate(zip(self.levels,self.levels[1:])):
            key=[identity,collar.name,len(collar.knots),str(collar.end),radial_strips,angular_parts,i]
            full,top=book.unit('R907_entire_characteristic_strip_and_two_upper_traces',key,
                                lambda:step(collar,old,l,h))
            self.slabs.append(unpack(full))
            old=unpack(top)

    def query(self,r,v):
        a,b=endpoints(v)
        if a < -1 or b > 1:
            raise ValueError('v=cot(phi) must be in the registered upper sector')
        if a==b and abs(a)==1:
            return val(1),val(1)
        w=r/(1+v.sq()).sqrt()
        ya,yb=endpoints(w)
        if ya < START or yb > STOP:
            raise ValueError('material ray outside verified slabs')
        h=(STOP-START)/len(self.slabs)
        i=max(0,min(len(self.slabs)-1,int((ya-START)//h)))
        j=max(0,min(len(self.slabs)-1,int((yb-START)//h)))
        return tuple(hull([gather(s,a,b,k) for s in self.slabs[i:j+1]]) for k in (0,1))
