"""Directed lengths of all three invariant mirror arcs in the actual corrected five-pose sphere."""
from pathlib import Path
from math import comb
import json,os,sys
import numpy as np
from flint import arb as A,arb_poly as Poly,arb_mat as Matrix,ctx
import r940_near_five_ball_input as source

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


def speed(e,center,half):
    # The velocity is a polynomial on center+-half. Its squared-speed range controls a convergent integrated series.
    D=sum((v*v for v in e),Poly([zero]))
    window=center+sym*half;mid=D(center)
    if not mid>0:raise ArithmeticError('vanishing central speed')
    mid=source.exact(float(mid))
    z=(D-Poly([mid]))*(one/mid)
    # Shift the independent variable before evaluating the bound, avoiding cancellation in an absolute power basis.
    linear=Poly([center,half]);offset=Poly([])
    for coefficient in reversed(z.coeffs()):offset=offset*linear+coefficient
    rho=sum((abs(c).upper() for c in offset.coeffs()),zero).upper()
    if not rho<A('.42'):
        return speed(e,center-half/2,half/2)+speed(e,center+half/2,half/2)
    factor=one;power=Poly([one]);answer=2*one;den=one-rho
    for j in range(1,90):
        factor=factor*(A(1)/2-(j-1))/j;power*=offset
        answer+=factor*sum(2*power[i]/(i+1) for i in range(0,len(power),2))
        tail=2*rho**(j+1)/den
        if tail<A('1e-16'):
            return half*mid.sqrt()*(answer+sym*tail)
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


def spline4(x):
    s=one/6
    return [s*(1-x)**3,s*(3*x**3-6*x*x+4),s*(-3*x**3+3*x*x+3*x+1),s*x**3]


def actual_lengths(cfg,V,shared,K,n,scale,layers,id,panels,degree):
    w=V[id][:n]
    angle,x0,y1=angle_data(w,panels,degree,cfg['C'])
    radial=source.bernstein(cfg,V[id][n:],K);arcs=[]
    for side in range(2):
        pos=radial*Matrix([[v] for v in boundary_vector(w,shared,x0,y1,cfg['C'],cfg['top'],side)])
        for m,mats in layers:
            j=side*(m-1)
            pos+=mats[id][j]*Matrix([[v] for v in spline4(A(side))])
        length=zero
        for i in range(len(cfg['mesh'])-1):
            velocity=[control_polynomial([5*scale*(pos[18*i+6*a+j+1,0]-pos[18*i+6*a+j,0]) for j in range(5)]) for a in range(3)]
            length+=speed(velocity,one/2,one/2)
        arcs.append(length)
    length=zero;h=pi/(4*panels)
    for j,(P,tail) in enumerate(angle):
        vec=[p*(scale*cfg['C']) for p in P]
        for m,mats in layers:
            if panels%m:raise ValueError('angular panels cross a cubic knot')
            cell=j*m//panels
            u=Poly([A((2*j+1)*m)/(2*panels)-cell,A(m)/(2*panels)])
            weights=spline4(u)
            for a in range(2):
                # Control table is in the unscaled frame. Divide the polynomial derivative by the angular half-width.
                correction=sum((weights[b]*mats[id][cell][6*a,b] for b in range(4)),Poly([zero]))
                vec[a]+=(scale/h)*correction.derivative()
        err=scale*cfg['C']*(tail[0]+tail[1])
        length+=h*(speed(vec,zero,one)+2*sym*err)
    return arcs+[length]


def main():
    here=Path.cwd();c=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]).resolve();out=Path(sys.argv[3]).resolve();out.mkdir(parents=True,exist_ok=True)
    os.chdir(root);ctx.prec=c['precision'];cfg=json.loads(Path('actual-fixed-nine-ppm-input.json').read_text())
    import hashlib
    for f in cfg['sources']:
        if hashlib.sha256(Path(f['input']).read_bytes()).hexdigest()!=f['sha']:raise ValueError('incorrect frozen member')
    raw=np.load(cfg['sources'][0]['input']);V,shared,K,n=source.bycontrol(cfg,raw);scale=source.exact(raw['x'][0]).exp()
    cfg['L']=A(str(cfg['length']));cfg['C']=A(str(cfg['perimeter_scale']))
    cfg['fine']=sorted(set(cfg['knots']+sum((s['add'] for s in cfg['corrections']),[])))
    cfg['mesh']=[A(str(p)) for p in cfg['fine']];cfg['top']=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n);cfg['k0']=one
    layers=source.local_coefficients(cfg,scale);results={};center=None
    for p in (2,0,1):
        arcs=actual_lengths(cfg,V,shared,K,n,scale,layers,p,c['panels'],c['degree'])
        if p==2:center=arcs
        signed=[((v/w)**2-1)*1000000 for v,w in zip(arcs,center)]
        result=dict(lengths=list(map(str,arcs)),squared_ratio_minus_one_ppm=list(map(str,signed)))
        results[str((0,9,18)[p])]=result
        (out/'three-full-true-mirror-arcs-vs-one-middle-sphere.json').write_text(json.dumps(results,indent=2)+'\n')
        print('DIRECTED COMPLETE THREE MARKED ARC LENGTHS',p,json.dumps(result),flush=True)
if __name__=='__main__':main()
