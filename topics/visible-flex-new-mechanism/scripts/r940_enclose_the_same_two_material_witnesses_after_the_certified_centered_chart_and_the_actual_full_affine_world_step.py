"""Transport both literal marked coordinates to the centered chart with directed arithmetic."""
from fractions import Fraction as F
from math import isqrt,prod
from pathlib import Path
import json
import numpy as np

def point(x):return x,x
def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[1],-x[0]
def mul(x,y):
    z=[a*b for a in x for b in y];return min(z),max(z)
def square(v):
    a,b=v
    return (0 if a<=0<=b else min(a*a,b*b)),max(a*a,b*b)
def exact(x):return F(*float(x).as_integer_ratio())
def root(z):
    u=F(z);Q=2**65;k=isqrt((u.numerator*Q*Q)//u.denominator)
    return F(k,Q),F(k+1,Q)
def norm(v):
    z=[square(x) for x in v];return root(sum(t[0] for t in z))[0],root(sum(t[1] for t in z))[1]
def dot(q,v):return tuple(map(sum,zip(*[mul(a,point(b)) for a,b in zip(q,v)])))
def read(name):return json.loads(next(Path('.').rglob(name)).read_text())

def world(data,j,x):
    if 'world_controls' not in data:return x,F(1),F(1),F(0),F(1)
    k=(len(data['world_controls'])-1)*j
    c,e,n,sq=[data[f'field_{k}_{i}'] for i in range(4)];co=data['world_controls'][k]
    count=len(c);rad=exact(1.13);h=exact(1.40)
    if len(co)!=count+12:raise ValueError('world control data')
    terms=[(v,u,b,exact(kappa),rad,2 if flag else 1) for (v,u,b,flag),kappa in zip(zip(c,e,n,sq),co[:count])]
    for p,v in enumerate(data['pins'][k]):
        for a,b in enumerate(np.eye(3)):terms.append((v,[0]*3,b,exact(co[count+3*p+a]),h,0))
    M=[[F(0) for i in range(3)] for j in range(3)]
    for w,(p,q) in zip(co[-6:],((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))):
        M[p][q]=M[q][p]=exact(w)
    a0=max(sum(map(abs,row)) for row in M)
    if a0>=1:raise ValueError('constant affine stretch')
    y=list(x);off=[add(v,point(-exact(a))) for v,a in zip(x,data['affine_centers'][k])]
    for v,row in enumerate(M):y[v]=add(y[v],dot(off,row))
    budget=F(0);stretch=1+a0
    for c,e,n,w,r,degree in terms:
        if not w:continue
        e=list(map(exact,e));n=list(map(exact,n))
        q=[add(a,point(-exact(b))) for a,b in zip(x,c)]
        s=[square(y) for y in q];low=max(F(0),1-sum(y[1] for y in s)/r**2)
        high=max(F(0),1-sum(y[0] for y in s)/r**2)
        poly=(low**5,high**5);val=point(1);size=F(1)
        if degree==1:
            val=dot(q,e);size=F(19,100)*r*root(sum(z*z for z in e))[1]
        if degree==2:
            val=mul(square(dot(q,e)),point(F(1,2)));size=r*r*sum(z*z for z in e)*F(5**5,2*6**6)
        coeff=mul(poly,mul(val,point(w)))
        for v,nv in enumerate(n):y[v]=add(y[v],mul(coeff,point(nv)))
        norm=root(sum(z*z for z in n))[1];axis=root(sum(z*z for z in e))[1]
        deriv=F(21,10)/r if degree==0 else (axis*F(5,4) if degree==1 else axis**2*r*F(39,100))
        budget+=abs(w)*norm*size;stretch+=abs(w)*norm*deriv
    return y,1-a0,1+a0,budget,stretch

def run(fourth,verified_D0=None):
    old=read('true-actual-two-mark-and-unmarked-motion-of-the-third-released-torus.json')
    L=read('complete-three-stage-world-derivative-enclosures.json')
    scale_words=list(map(int,Path('all-terminal-scale-factors.txt').read_text().split()))
    if len(scale_words)!=6:raise ValueError('signed scale factor endpoints')
    Q=int(old['raw_grid_denominator'])
    if Q!=2**40:raise ValueError('integer position denominator')
    # |V-N|<.022, N unit. The sine of the angle between V and N is <.022.
    # Thus 4 sin^2(angle/2) <= 2(1-sqrt(1-.022^2)) < .02201^2.
    e=F(2201,100000);v=F(22,1000)
    assert (1-e**2/2)**2<1-v*v
    offset=F(17,625);chords=[];factors=[];details=[];boxes=[]
    for j in range(2):
        a=F(scale_words[1],Q) if j==0 else F(scale_words[3]*scale_words[5],Q*Q)
        lip=a*prod(1+F(t['all_knots'][-1 if j else 0][0]) for t in L.values() if isinstance(t,dict))
        log=old['dyadic_endpoints'][j];points=[];errors=[];endpoint=[]
        for i in (0,4):
            eo=F(log[i][1],Q)
            err=lip*offset*(eo+2*eo*eo+e+2*e*e)
            x=[(F(z[0],Q),F(z[1],Q)) for z in log[i+1:i+4]]
            y,amin,amax,amount,stretch=world(fourth,j,x);points.append(y);errors.append(stretch*err)
            endpoint.append(dict(center_box=[[str(a),str(b)] for a,b in y],euclidean_error=str(stretch*err)))
            details.append(dict(stage=j,old_guide_error_upper=str(eo),raw_to_world_lipschitz_upper=str(lip),
                                old_to_centered_world_position_error_upper=str(err)))
        boxes.append(endpoint)
        lo,hi=norm([add(b,neg(a)) for a,b in zip(*points)])
        chords.append((max(F(0),lo-sum(errors)),hi+sum(errors)));factors.append((amin,amax,amount))
    D=F(old['D0_upper'])*factors[0][1]+2*factors[0][2]
    if verified_D0 is not None:D=min(D,F(verified_D0))
    endD=F(old['terminal_diameter_lower'])*factors[1][0]-2*factors[1][2]
    dm=(chords[1][0]-chords[0][1])/2;im=(endD-D)/2
    out=dict(stage=3+int('world_controls' in fourth),D0_upper=str(D),end_diameter_lower=str(endD),
             true_mark_centers_and_ball_errors=boxes,registered_marks=old['registered_marks'],
             chord_bounds=[[str(x) for x in c] for c in chords],delta_mat_lower=str(dm),delta_E_lower=str(im),
             headroom_to_required_macro=str(dm-3*D/10),both_proved=bool(dm>3*D/10 and im>0),endpoint_transfer=details,
             bounds_for_display=[float(x) for x in (D,endD,chords[0][1],chords[1][0],dm,im,dm-3*D/10)])
    Path('current-centered-materials-and-affine-image-motion.json').write_text(json.dumps(out,indent=2))
    print('ACTUAL CENTERED MACRO '+json.dumps({k:out[k] for k in ('stage','both_proved','bounds_for_display')}),flush=True)
    return out
