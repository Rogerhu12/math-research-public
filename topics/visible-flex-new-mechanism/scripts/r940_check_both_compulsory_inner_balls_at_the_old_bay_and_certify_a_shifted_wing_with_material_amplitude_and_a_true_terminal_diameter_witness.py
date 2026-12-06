"""Initial diameter of mandatory interior balls and signed all-phase geometry of a shifted material wing."""
import json,sys,math
from pathlib import Path
from fractions import Fraction as Q
from bay import ar,interval,step,root,low,up,arb,r,q,H,P,ell,rs,side
r0=ar('.42')
ua,ub,uc,ud=map(ar,['-1.024','-.984','-.963','-.850'])
def outer(t):return q+(P-q)*step((t-ua)/(ub-ua))*step((ud-t)/(ud-uc))
def center(p,u,j):
    co=u.cos();si=u.sin();z=H+p*p*(2*u).cos();a=2*j*p/(1+p*p)
    return [(p-a)*co-p**3*(3*u).cos()/3,(p+a)*si+p**3*(3*u).sin()/3,z+j*(1-p*p)/(1+p*p)]
def distances(x,y):
    sq=sum(abs(a-b).upper()*abs(a-b).upper() for a,b in zip(x,y))
    return root(sq)
def roll_witness(x,j=arb(0)):
    h=root(x[0]*x[0]+x[1]*x[1]);s=rs/root(arb(2))
    return root((h+ell+s)**2+(x[2]+rs+side+s)**2)+j
def old_gate():
    # Whichever normal points into the bounded component, its open and closed radius-r0 ball
    # lies in the bounded component and its closure. Diameter equals diameter of the boundary.
    Dmin=roll_witness(center(q,arb(0),arb(0)))
    assert Dmin>10*r0
    B=[roll_witness(center(P,ar('-.815'),sign*r0),r0) for sign in (-1,1)]
    assert min(low(v) for v in B)>5.06
    out=dict(known_surface_chord_lower=low(Dmin),necessary_radius=str(Q('.42')),both_normal_choices_diameter_lower=[low(v) for v in B])
    print('FORMER_BAY_COMPULSORY_DIAMETER',json.dumps(out),flush=True);return out
def boxes():
    new=[];signed=[];static=[];zmins=[]
    # For 2u in (-pi,0) and 2u+pi in (0,pi), the phase interval crosses the maximum.
    for j in range(240):
        u=interval(Q('-1.024')+Q('.174')*j/240,Q('-1.024')+Q('.174')*(j+1)/240)
        top=outer(u);cs=abs((2*u).cos())
        for k in range(10):
            p=q+(top-q)*interval(Q(k,10),Q(k+1,10));zmin=H-p*p*cs;nz=(1-p*p)/(1+p*p)
            # lower surface has max height 0, offset +r <=r, and offset -r <=-r
            # for the top roll using d>=rs(1-cos(angle)); bottom roll only decreases this maximum.
            gaps=[zmin-r*nz-3*r,zmin+r*nz-r,zmin-2*r,zmin-r*nz-r,zmin+r*nz-r]
            signed.append(min(low(g) for g in gaps));zmins.append(low(zmin))
            C=center(p,u,-r);new.append(C)
            h1=root(C[0]**2+C[1]**2);h2=root(C[0]**2+(C[1]-ar('.05'))**2)
            hmax=ar(str(max(up(h1),up(h2))))
            hi=r+rs+root((hmax+ell+ar('.0007'))**2+(C[2]+rs+side+ar('.001'))**2)
            static.append(up(hi))
    # Store full integer-indexed groups. Pairwise AABB bounds, then narrow hulls only if needed.
    if not all(math.isfinite(v) for v in signed+static+zmins):raise ArithmeticError("Invalid directed bay bound")
    def pack(a):return [v[0].union(v[-1]) for v in zip(*a)] if len(a)==2 else [hull(v) for v in zip(*a)]
    def hull(a):
        lo=min(x.lower() for x in a);hi=max(x.upper() for x in a)
        return lo.union(hi)
    old=[]
    for i in range(20):
        p=interval(Q('.865766')*i/20,Q('.865766')*(i+1)/20)
        for j in range(64):
            u=arb.pi()*interval(Q(j,32),Q(j+1,32))
            old.append(center(p,u,-r))
    groups=[pack(new[i:i+40]) for i in range(0,len(new),40)]
    oldgroups=[pack(old[i:i+4]) for i in range(0,len(old),4)]
    oldpair=max(up(2*r+distances(A,B)) for A in groups for B in oldgroups)
    selfpair=max(up(2*r+distances(A,B)) for i,A in enumerate(groups) for B in groups[i:])
    assert min(signed)>0 and max(static)<4.992856228 and oldpair<4.992856228 and selfpair<4.992856228,(min(signed),max(static),oldpair,selfpair)
    X=center(P,ub,arb(0));X[2]=2*H-X[2];terminal=roll_witness(X)
    assert terminal>ar('5.15')
    data=dict(signed_vertical_surplus=min(signed),minimum_height=min(zmins),old_new_compulsory_ball_diameter=oldpair,
              new_new_compulsory_ball_diameter=selfpair,new_compulsory_ball_to_static_diameter=max(static),
              complete_initial_hard_hull_upper=up(ar('4.992856228')),terminal_chord_lower=low(terminal),
              unmarked_lower_of_every_closure_under_limit=low((terminal-ar('4.99699'))/2),
              material_radial_extension=low(P+P**3/3-q-q**3/3),new_boxes=len(new),old_boxes=len(old))
    print('SHIFTED_WING_ALL_HARD_BALLS',json.dumps(data),flush=True)
    return data
if __name__=='__main__':
    out=Path(sys.argv[1]);out.mkdir(exist_ok=True,parents=True)
    # The previous job has already published the two compulsory ball orientations.
    new=boxes();(out/'shifted-bay-real-extent-and-tubes.json').write_text(json.dumps(new))
