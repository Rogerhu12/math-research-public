"""R871 interval marching in the two true characteristic labels.

The caller supplies once(kind,key,build), saving arbitrary JSON and resuming it
verbatim. Its identity must include both modules' bytes, mesh and amplitude.
No state is integrated on import. All interval endpoint outputs are integers
times 2**-88. Returning an unresolved crossing retains its cell and both traces.
"""
from fractions import Fraction as F
from r871_enneper_interval_equations import (
    DEN,I,val,union,constants,initial,rhs,relative_rhs,six_polar
)


def pack(z):
    return [a.pack() for a in z]


def unpack(z):
    return [I(int(a),int(b)) for a,b in z]


def labels(level):
    if not 0 <= level <= 8:
        raise ValueError("level must lie between 0 and 8")
    a=F(1,64)
    delta=a*a/16
    knots={a*F(i,16) for i in range(-80,17)}
    knots.update(delta*F(i,8) for i in range(-8,9))
    coarse=sorted(knots)
    n=1<<level
    return [x+(y-x)*F(i,n) for x,y in zip(coarse,coarse[1:]) for i in range(n)]+coarse[-1:]


def setup(epsilon):
    t,a,h,delta,c=constants()
    e=val(abs(epsilon))
    initial(0,epsilon)
    p0=c-a
    yc=c+a+delta
    # The initial cone has |P-1|,|Q+1|<=2e through time 5a.
    # Integrating dX/d(-eta)=dY/dxi=XY*omega_p*(1+PQ) over at most
    # 6a from 1/(P-Q) gives .49<=X,Y<=.51 by a first-exit argument.
    # Thus p-p0<=.51*6a<5a, and |y-yc|<=5a+.51*6a*(1+2e)<9a.
    two=union(-2*e,2*e)
    jac=union(F(49,100),F(51,100))
    anchor=[two,two,jac,jac,union(p0,p0+5*a),union(yc-9*a,yc+9*a)]
    # Initial y path length <=6a and subsequent xi path <=6a, |w|_1<=2.
    # With |u|,|v|<=2e, each |Delta b|<=6e. For the relative orthogonal
    # frame, ||A'||_2 <= ||Delta Omega||_2 <= 9e |w|_1.
    # Hence entries of A-I <= 200e and those of F-F_E <= 200e on this patch.
    world=[union(-200*e,200*e) for _ in range(12)]
    return t+h,p0,yc,anchor,world


def advances(start,rate,length):
    return [a+length*b for a,b in zip(start,rate)]


def intersection(a,b):
    return [x.meet(y) for x,y in zip(a,b)]


def initial_line(lo,hi,last,env):
    epsilon,p0,yc,_,wb=env
    step=val(hi-lo)
    phase=union(lo,hi)
    u,v,x,y=initial(phase,epsilon)
    fld=(u,v,x,y,p0,yc+phase)
    world=wb
    unit=(val(0),val(1))
    for _ in range(3):
        wdot=relative_rhs(fld,world,unit)
        world=intersection(world,advances(last,wdot,union(0,step)))
    wdot=relative_rhs(fld,world,unit)
    return {"range":pack(world),"end":pack(intersection(world,advances(last,wdot,step)))}


def state_cell(i,j,k,diag,left,top,env):
    eps,p0,yc,canvas,wcanvas=env
    di,dj=val(k[i+1]-k[i]),val(k[j+1]-k[j])
    if i==j:
        eta=union(k[j],k[j+1])
        u,v,x,y=initial(eta,eps)
        start=[u,v,x,y,p0,yc+eta]
        world0=unpack(diag["range"])
    else:
        row=unpack(left["east"])
        col=unpack(top["south"])
        start=[col[z] if z in (1,2) else row[z] for z in range(6)]
        world0=unpack(left["east_world"])
    times=[union(0,dj) if z in (1,2) else union(0,di) for z in range(6)]
    box=canvas
    for _ in range(4):
        rates=rhs(box)
        box=intersection(box,[start[z]+times[z]*rates[z] for z in range(6)])
    rates=rhs(box)
    east=list(box)
    south=list(box)
    # On the initial triangle a path to either edge starts at its own variable
    # diagonal label. Only the range length is known, not the full cell width.
    if i!=j:
        for z in (0,3,4,5):
            east[z]=box[z].meet(start[z]+di*rates[z])
        for z in (1,2):
            south[z]=box[z].meet(start[z]+dj*rates[z])
    direction=(box[2],(1-box[1])*box[2])
    world=wcanvas
    for _ in range(3):
        rate=relative_rhs(box,world,direction)
        world=intersection(world,advances(world0,rate,union(0,di)))
    rate=relative_rhs(box,world,direction)
    east_world=world if i==j else intersection(world,advances(world0,rate,di))
    return {"range":pack(box),"east":pack(east),"south":pack(south),
            "world":pack(world),"east_world":pack(east_world)}


def read_cut(cell,R,centre_slice):
    fields,world=unpack(cell["range"]),unpack(cell["world"])
    u,v,X,Y,p,y=fields
    h2=p.sq()+y.sq()-R.sq()
    if h2.hi<0 or h2.lo>0:
        return None
    radius=p.sq()+y.sq()
    mean=(-4/(2+u-v))*(v-u+u*v)/(2*(1+radius).sq())
    six=six_polar(fields,world)
    return {"true_radius_squared_residual":h2.pack(),
            "mean_curvature":mean.pack(),
            "jacobian":((2+u-v)*X*Y).pack(),
            "physical_area_density":((1+radius).sq()*(2+u-v)*X*Y).pack(),
            "six_polar":[pack(t) for t in six],
            "relative_world":pack(world),
            "touches_chosen_Q_ray":centre_slice}


def run(once,level=0,epsilon=F(1,67108864)):
    epsilon=F(epsilon)
    k=labels(level)
    R,p0,yc,canvas,wcanvas=setup(epsilon)
    env=(epsilon,p0,yc,canvas,wcanvas)
    prefix=[level,str(epsilon.numerator),str(epsilon.denominator)]
    last=[val(0) for _ in range(12)]
    diag=[]
    for i in range(len(k)-1):
        row=once("initial_world",prefix+[i],
                 lambda:initial_line(k[i],k[i+1],last,env))
        diag.append(row)
        last=unpack(row["end"])
    prev={}
    cuts=[]
    ray=[]
    for width in range(len(k)-1):
        cur={}
        for j in range(len(k)-1-width):
            i=j+width
            row=once("characteristic_cell",prefix+[i,j],
                     lambda:state_cell(i,j,k,diag[i],prev.get((i-1,j)),prev.get((i,j+1)),env))
            cur[i,j]=row
            obs=once("outer_cut_candidate",prefix+[i,j],
                     lambda:read_cut(row,R,k[i]<=0<=k[i+1]))
            if obs is not None:
                cuts.append([i,j])
                if obs["touches_chosen_Q_ray"]:
                    ray.append([i,j,obs["mean_curvature"],obs["six_polar"]])
        prev=cur
    # In the real disk the four caps are disjoint. In this cap every potentially
    # changed point has y=2c-p+k, delta/4 < k <= sqrt(2)*h. Tracing the two
    # characteristics to p0 gives initial offsets xi=(k-delta)+err and
    # eta=(k-delta)-2*(p-p0)+err with |err|<=4*a*|epsilon|. Both labels are
    # inside [-5a,a]. Outside the four half-planes the unchanged disk cuts are
    # connected to the rigid inner disk, so the Enneper world frame is exact.
    # Interval candidates may include additional points; they are retained.
    return {"new_material":"R871 complete inner Enneper disk and actual packet sector",
            "level":level,"epsilon":prefix[1:],"scale_bits":88,
            "label_domain":[str(k[0]),str(k[-1])],"label_nodes":[str(t) for t in k],
            "cell_count":(len(k)-1)*len(k)//2,
            "possible_outer_cut_cells":cuts,"chosen_ray_outer_cut_cells":ray,
            "quarter_turn_extension":"rotate material by powers of pi/2 and negate the pulled-back second form for odd powers",
            "complement_world":"exact Enneper on disk outside all active cap half-planes",
            "whole_outer_marked_cap_solved":False}
