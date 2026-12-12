"""Enclose the physical three-arc scale correction over every one of the 118 affine time intervals."""
from pathlib import Path
from math import comb
import json,os,sys
import numpy as np
from flint import arb as A,arb_poly as Poly,arb_mat as Matrix,ctx
import r940_118_physical_source as source

one=A(1);zero=A(0);sym=A(0,1);pi=A.pi()


def tangent(w,center,half,d):
    def values(theta):
        waves=source.waves(theta,2*len(w),d,half)
        alpha=theta+sum(z*waves[2*j][1][0]/(2*j) for j,z in enumerate(w,1))
        turn=[int(k==0)+sum(z*waves[2*j][0][k] for j,z in enumerate(w,1)) for k in range(d)]
        c=[alpha.cos()];s=[alpha.sin()]
        for i in range(1,d+1):
            c.append(-half/i*sum(turn[k]*s[i-1-k] for k in range(i)))
            s.append( half/i*sum(turn[k]*c[i-1-k] for k in range(i)))
        return [-x for x in s],c
    at=values(center);whole=values(center+sym*half)
    return [Poly(a[:d]) for a in at],[abs(a[d]).upper() for a in whole]


def integral(poly,left,right):
    return sum(c*(right**(i+1)-left**(i+1))/(i+1) for i,c in enumerate(poly.coeffs()))


def transformed(poly,center,half):
    affine=Poly([center,half]);result=Poly([])
    for coefficient in reversed(poly.coeffs()):
        result=result*affine+coefficient
    return result


def even_integral(poly):
    return sum((2*poly[i]/(i+1) for i in range(0,len(poly),2)),zero)


def speed(e,center,half,axis=None,numerator_override=None):
    # The velocity is a polynomial on center+-half. Its squared-speed range controls a convergent integrated series.
    D=sum((v*v for v in e),Poly([zero]))
    window=center+sym*half;mid=D(center)
    if not mid>0:raise ArithmeticError('vanishing central speed')
    mid=source.exact(float(mid))
    z=(D-Poly([mid]))*(one/mid)
    # Shift the independent variable before evaluating the bound, avoiding cancellation in an absolute power basis.
    offset=transformed(z,center,half)
    rho=sum((abs(c).upper() for c in offset.coeffs()),zero).upper()
    if not rho<A('.42'):
        return speed(e,center-half/2,half/2,axis,numerator_override)+speed(e,center+half/2,half/2,axis,numerator_override)
    weighted=axis is not None or numerator_override is not None
    numerator=transformed(numerator_override,center,half) if numerator_override is not None else transformed(e[axis]*e[axis],center,half) if axis is not None else Poly([one])
    num_bound=sum((abs(v).upper() for v in numerator.coeffs()),zero)
    prefactor=one/mid.sqrt() if weighted else mid.sqrt()
    exponent=-one/2 if weighted else one/2
    factor=one;power=Poly([one]);answer=even_integral(numerator);den=one-rho
    for j in range(1,90):
        factor=factor*(exponent-(j-1))/j;power*=offset
        answer+=factor*even_integral(power*numerator)
        tail=2*num_bound*rho**(j+1)/den
        if tail<A('1e-16'):
            return half*prefactor*(answer+sym*tail)
    raise ArithmeticError('square-root tail did not reach requested tolerance')


def control_polynomial(B):
    a=list(B);coeff=[]
    while a:
        coeff.append(comb(len(B)-1,len(coeff))*a[0]);a=[y-x for x,y in zip(a,a[1:])]
    return Poly(coeff)


def angle_data(w,count,degree,C):
    parts=[];dx=zero;dy=zero;h=pi/(4*count)
    for j in range(count):
        P,tail=tangent(w,(2*j+1)*h,h,degree);parts.append((P,tail))
        # The top Taylor remainder is point-dependent, including for odd powers. Integrate only its absolute bound.
        dx-=C*h*(integral(P[0],-one,one)+sym*2*tail[0]);dy+=C*h*(integral(P[1],-one,one)+sym*2*tail[1])
    return parts,dx,dy


def boundary_vector(w,shared,dx,dy,C,n,side):
    axis_x=1-side;turn=one+sum(v*((-1)**(j+1) if side else 1) for j,v in enumerate(w))
    q=C*sum(shared)/turn
    out=[dx*axis_x,dy*side,q*axis_x,q*side,one]
    for m in range(1,n+1):
        k=(m*side)%4
        out.extend((A((1,0,-1,0)[k]),A((0,1,0,-1)[k])))
    return out


from itertools import product


def controls(cfg,raw):
    V,shared,K,n=source.bycontrol(cfg,raw);count=len(cfg['knots'])-2;nr=cfg['modes']+1
    assert cfg['odd_terms']==0
    for k in range(8,-1,-1):
        v=V[k];components=[v[n+3+j*count*nr:n+3+(j+1)*count*nr] for j in range(3)]
        out=[q*(-1)**(i+1) for i,q in enumerate(v[:n])]+[v[n],K.log()-v[n+1],zero]
        for W in (components[1],components[0],components[2]):out.extend(q*(-1)**(i%nr) for i,q in enumerate(W))
        V.append(out)
    return V,shared,K,n


def cardinal_rows(cfg):
    nodes=[(pi*j/18).cos() for j in range(19)];answer=[]
    for t in cfg['breakpoints']:
        y=one-2*A(t)/cfg['den']
        if t==0 or 2*t==cfg['den']:
            m=0 if t==0 else 9;answer.append([A(j==m) for j in range(19)])
            continue
        weights=[]
        for i,v in enumerate(nodes):
            b=one
            for j,w in enumerate(nodes):
                if j!=i:b*=(y-w)/(v-w)
            weights.append(b)
        answer.append(weights)
    return answer


def make_arcs(cfg,v,shared,K,n,scale,panels,degree):
    part,x,y=angle_data(v[:n],panels,degree,cfg['C'])
    B=source.bernstein(cfg,v[n:],K);arcs=[]
    for side in range(2):
        P=B*Matrix([[z] for z in boundary_vector(v[:n],shared,x,y,cfg['C'],cfg['top'],side)])
        arc=[]
        for i in range(len(cfg['mesh'])-1):
            vel=[control_polynomial([5*scale*(P[18*i+6*j+k+1,0]-P[18*i+6*j+k,0]) for k in range(5)]) for j in (side,2)]
            arc.append((vel,zero))
        arcs.append(arc)
    width=pi/(4*panels)
    # All cells now use the normalized material variable [0,1]. Absorb its length into the velocity.
    angle=[]
    for P,tail in part:
        Q=[transformed(q,-one,2*one)*(2*width*scale*cfg['C']) for q in P]
        angle.append((Q,(tail[0]+tail[1])*2*width*scale*cfg['C']))
    return arcs+[angle],(scale*x,scale*y)


def combine(controls,weights):
    out=[]
    for j in range(3):
        arc=[]
        for i in range(len(controls[0][j])):
            rows=[z[j][i] for z in controls]
            V=[sum((w*p[0][k] for p,w in zip(rows,weights)),Poly([zero])) for k in range(2)]
            err=sum(abs(w).upper()*p[1] for p,w in zip(rows,weights))
            arc.append((V,err))
        out.append(arc)
    return out


def evaluate(arcs,weighted=False):
    result=[]
    for cells in arcs:
        value=zero
        for V,e in cells:
            value+=speed(V,one/2,one/2,0 if weighted else None)+sym*(2 if weighted else 1)*e
        result.append(value)
    return result


def references(A0,weights):
    results=[]
    for j in range(2):
        L=zero
        for i in range(len(A0[0][j])):
            V=[q*w.sqrt() for arc,w in zip(A0,weights) for q in arc[j][i][0]]
            L+=speed(V,one/2,one/2)
        results.append(L)
    return results


def time_second(mid,delta,eps):
    out=[]
    for i,arc in enumerate(delta):
        price=zero
        for (V,e),(D,d) in zip(mid[i],arc):
            # |V| is bounded below by the constant waist speed on angular cells. Radial V,D are exact polynomials.
            if i==2:
                cm=V[0](one/2)**2+V[1](one/2)**2
                vr=cm.sqrt()-e
                # The *true* speed of the middle waist is constant, so any point gives its lower bound.
                denom=vr.lower()
                if not denom>0:raise ArithmeticError('zero reference angular speed')
                S=sum((a*a for a in D),Poly([zero]))
                ub=sum(abs(a).upper() for q in D for a in transformed(q,one/2,one/2).coeffs())
                price+=(integral(S,zero,one)+2*ub*d+d*d)/denom
            else:
                S=sum((a*a for a in D),Poly([zero]))
                price+=speed(V,one/2,one/2,numerator_override=S)
        out.append((price*((one+eps)/(one-eps)).sqrt()).upper())
    return out


def sample(t,old,new):
    z=combine([old,new],[one-t,t]);L=evaluate(z);M=evaluate(z,True)
    return L,[v/w for v,w in zip(M,L)]


def solve_box(f,w):
    a,b,c=w
    if not all(z>0 and z<1 for z in w):raise ArithmeticError('fraction ranges need shorter time intervals')
    det=a*(1-b)*(1-c)+(1-a)*b*c
    adj=[[-(1-b)*(1-c),(1-a)*(1-c),-(1-a)*b],
         [(1-b)*c,-(1-a)*c,-a*(1-b)],[-b*c,-a*(1-c),a*b]]
    # det(J)=-det. Thus -J^{-1}f=adj(J) f / det.
    Y=[sum(q*u for q,u in zip(row,f))/det for row in adj]
    peak=max(abs(x).upper() for x in Y);N=max(sum(abs(x).upper() for x in row) for row in adj)/det.lower()
    if not det.lower()>0:raise ArithmeticError('undetermined Jacobian determinant')
    if not 4*N*peak<1:raise ArithmeticError('reduce chord subinterval for root bound')
    s=(2*peak/(1+(1-4*N*peak).sqrt())).upper()+A('1e-18');radius=(N*s*s).upper()
    if not peak+radius<s:raise ArithmeticError('root box did not close')
    return [q+sym*radius for q in Y]


def polar_labels(V,n,scale,K,rows):
    kx=[v[n+1].exp()/scale for v in V];ky=[(K/v[n+1].exp())/scale for v in V]
    full=rows+[r[::-1] for r in rows[-2::-1]]
    value=[(sum(a*b for a,b in zip(r,kx)),sum(a*b for a,b in zip(r,ky))) for r in full]
    if not all(x>0 and y>0 for x,y in value):return {'positive':False,'nodes':[(str(x),str(y)) for x,y in value]}
    labels=[(y/x).sqrt() for x,y in value]
    signs=[];at=[]
    for i,((x,y),(X,Y)) in enumerate(zip(value,value[1:])):
        v=Y*x-y*X
        signs.append(1 if v>0 else -1 if v<0 else 0)
        if i and signs[-2]!=signs[-1]:at.append(i)
    cuts=sorted(set(float(y) for y in labels));best=[];level=None
    for a,b in zip(cuts,cuts[1:]):
        q=source.exact((a+b)/2);hits=[i for i,(v,w) in enumerate(zip(labels,labels[1:])) if (v<q and q<w) or (w<q and q<v)]
        if len(hits)>len(best):best=hits;level=str(q)
    return dict(positive=True,root_height_range=[str(min(x.lower() for x in labels)),str(max(x.upper() for x in labels))],
                monotone_intervals=[signs.count(v) for v in (-1,0,1)],turns=at,
                maximum_certified_multiplicity=len(best),level=level,chords=best,
                simple_axis=bool(all(v>0 for v in signs) or all(v<0 for v in signs)),
                physical_polar_curvatures=[[str(x),str(y)] for x,y in value])


def main():
    c=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    root=Path(sys.argv[2]);cfg=json.loads((root/'controls.json').read_text());ctx.prec=c['precision']
    src=cfg['sources'][0];import hashlib
    if hashlib.sha256((root/src['input']).read_bytes()).hexdigest()!=src['sha']:raise ValueError('frozen member')
    raw=np.load(root/src['input']);V,shared,K,n=controls(cfg,raw);scale=source.exact(raw['x'][0]).exp()
    cfg['L']=A(str(cfg['length']));cfg['C']=A(str(cfg['perimeter_scale']));cfg['k0']=one
    cfg['top']=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n);cfg['mesh']=[A(str(v)) for v in cfg['knots']]
    rows=cardinal_rows(cfg)
    pole=polar_labels(V,n,scale,K,rows)
    (out/'actual-polar-elliptic-symbol-across-all-118-time-segments.json').write_text(json.dumps(pole,indent=2)+'\n')
    print('ACTUAL WHOLE POLAR ELLIPTIC SHAPE',json.dumps({k:v for k,v in pole.items() if k!='physical_polar_curvatures'}),flush=True)
    if c.get('symbol_angles'):
        import r940_trace_the_complete_elliptic_curvature_shape_arcs_of_the_actual_118_piece_sphere as shape
        shape.run(c,cfg,V,n,K,shared,rows,out)
    if c.get('polar_only'):return
    pos=[];intercepts=[]
    for v in V:
        a,xy=make_arcs(cfg,v,shared,K,n,scale,c['panels'],c['degree']);pos.append(a);intercepts.append(xy)
    rows=cardinal_rows(cfg)
    weights=[A(str(cfg['fraction']))/18*(one/2 if i in (0,18) else one)+(one-A(str(cfg['fraction'])) if i==9 else zero) for i in range(19)]
    ref=references(pos,weights)+[scale*cfg['C']*pi/2]
    # Each original control has equal waist speed. The convex reference is pointwise the same on this circle.
    center_lengths=evaluate(pos[9]);eps=A(str(cfg['limit']));record=[]
    old=pos[0];nsub=int(c['time_subdivision']);fail=[]
    endpoints=[];max_distortion=one;peak=zero;small=zero
    for si in range(len(rows)-1):
        new=combine(pos,rows[si+1]);D=combine([new,old],[one,-one]);B=time_second(pos[9],D,eps)
        nodes=[sample(A(j)/nsub,old,new) for j in range(nsub+1)]
        for endpoint,ix in ((0,si),(-1,si+1)):
            if not endpoints or ix==si+1:
                LL,WW=nodes[endpoint];bx=solve_box([(u/v).log() for u,v in zip(LL,ref)],WW)
                xy=[sum(rows[ix][j]*intercepts[j][k] for j in range(19))*bx[k].exp() for k in range(2)]
                endpoints.append((bx,xy))
        distortion=one;smax=zero
        for j in range(nsub):
            L0,W0=nodes[j];L1,W1=nodes[j+1];ff=[];ww=[]
            for i in range(3):
                hull=L0[i].union(L1[i]);lo=(hull.lower()-B[i]/(8*nsub*nsub)).lower();hi=hull.upper()
                f=(lo/ref[i]).log().union((hi/ref[i]).log());ff.append(f)
                # Numerator of the first projected weight is 2-Lipschitz in velocity.
                # D1^2 <= integral(|D|^2/|V_mid|) times the true middle length.
                D1=(B[i]*center_lengths[i]).sqrt().upper()
                ww.append(W0[i].union(W1[i])+sym*3*D1/(2*nsub*lo))
            bx=solve_box(ff,ww);high=max(q.upper() for q in bx);low=min(q.lower() for q in bx)
            ratio=(high-2*low).exp().upper()
            distortion=max(distortion,ratio);smax=max(smax,max(abs(v).upper() for v in bx))
        max_distortion=max(max_distortion,distortion);peak=max(peak,smax)
        row=dict(chord=si,log_scale=smax.str(14),reach_loss_factor=distortion.str(14));record.append(row)
        print('WHOLE TRUE TIME CHORD',json.dumps(row),flush=True)
        (out/'actual-continuous-mirror-calibrations.json').write_text(json.dumps(record,indent=2))
        old=new
    x0,xy0=endpoints[0];Dnew=2*A(str(cfg['outer']))*max(q.upper() for q in x0).exp()
    Rnew=A(str(cfg['R']))/max_distortion
    mark=xy0[0]-xy0[1];separate=abs(endpoints[1][1][0]-xy0[0]).lower()
    result=dict(exact_reference_arc_enclosures=list(map(str,ref)),absolute_log_scale_bound=str(peak),
                initial_diameter_upper=str(Dnew.upper()),reach_lower=str(Rnew.lower()),
                original_reach_sufficient=str((Dnew*max_distortion/10).upper()),marked_lower=str(mark.lower()),
                marked_margin=str((mark-A('.3')*Dnew).lower()),first_chord_axis_change=str(separate),
                underlying_fixed_registration_error_upper=str(((1+eps)*(2*peak).exp()-1).upper()),
                extent_test=bool(Rnew>Dnew/10),endpoints=[dict(log_scale=list(map(str,b)),axis=list(map(str,w))) for b,w in endpoints])
    (out/'certified-118-interval-three-arc-correction.json').write_text(json.dumps(result,indent=2)+'\n')
    print('COMPLETE 118-INTERVAL THREE-MIRROR FAMILY',json.dumps({k:v for k,v in result.items() if k!='endpoints'}),flush=True)
if __name__=='__main__':main()
