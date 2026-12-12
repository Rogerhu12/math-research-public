"""Directed tensor Gauss integrals of the physical three-arc calibrated sphere."""
from math import comb
import json
import numpy as np
from flint import arb as A, arb_poly as Poly
import r940_calibrate_the_three_complete_mirror_arcs_on_every_time_of_the_certified_118_chord_motion as arc
import r940_118_physical_source as src


def split_bernstein(line):
    left=[];right=[]
    while line:
        left.append(line[0]);right.append(line[-1])
        line=[(a+b)*A('.5') for a,b in zip(line,line[1:])]
    return left,right[::-1]


def gauss_rule(count):
    """Enclose every Legendre root and weight. Weights sum to one on [-1,1]."""
    def recurrence(x):
        p,q=A(1),x
        dp,dq=A(0),A(1)
        for k in range(2,count+1):
            p,q,dp,dq=q,((2*k-1)*x*q-(k-1)*p)/k,dq,((2*k-1)*(q+x*dq)-(k-1)*dp)/k
        return q,dq
    rule=[]
    for root in np.polynomial.legendre.leggauss(count)[0]:
        x=src.exact(float(root));rad=A(1)/2**45
        lo,hi=x-rad,x+rad
        if not recurrence(lo)[0]*recurrence(hi)[0]<0:
            raise ArithmeticError('Legendre root isolation')
        if rule and not lo>rule[-1][0].upper():raise ArithmeticError('overlapping nodes')
        for _ in range(3):
            box=lo.union(hi);center=box.mid()
            rootbox=center-recurrence(center)[0]/recurrence(box)[1]
            lo=max(lo,rootbox.lower());hi=min(hi,rootbox.upper())
        box=lo.union(hi);der=recurrence(box)[1]
        rule.append((box,1/((1-box**2)*der**2)))
    return rule


class Jet:
    """Normalized Taylor coefficients, with independent directed remainders."""
    def __init__(self,c):self.c=c
    def __add__(self,v):return Jet([x+y for x,y in zip(self.c,v.c)])
    def __sub__(self,v):return Jet([x-y for x,y in zip(self.c,v.c)])
    def __mul__(self,v):
        if not isinstance(v,Jet):return Jet([x*v for x in self.c])
        a,b=self.c,v.c
        return Jet([sum(a[i]*b[j-i] for i in range(j+1)) for j in range(len(a))])
    def __truediv__(self,v):
        if not isinstance(v,Jet):return Jet([x/v for x in self.c])
        a,b,z=self.c,v.c,[]
        for j,x in enumerate(a):
            z.append((x-sum(z[i]*b[j-i] for i in range(j)))/b[0])
        return Jet(z)
    def sqrt(self):
        z=[self.c[0].sqrt()]
        for j in range(1,len(self.c)):
            z.append((self.c[j]-sum(z[i]*z[j-i] for i in range(1,j)))/(2*z[0]))
        return Jet(z)


def densities(fields,radius):
    U,V,P,Q,D=[fields[i:i+3] for i in range(0,15,3)]
    dot=lambda a,b:a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
    n=src.cross(V,U);det=dot(n,n)
    if not (det.c[0] if isinstance(det,Jet) else det)>0:return None
    g,h,k=dot(U,U),dot(U,V),dot(V,V)
    area=det.sqrt()*radius
    mean=(h*dot(n,Q)*2-k*dot(n,P)-g*dot(n,D))*radius/(det*2)
    return area,mean


def bound_derivative(fields,angle,anglehalf,rho,rhol,rhor,axis,order):
    series=[]
    for line in fields:
        coeff=[];row=line
        if axis=='radial':
            for j in range(min(order,len(line)-1)+1):
                coeff.append(src.hull([p(angle) for p in row])*(A(comb(len(line)-1,j))/2**j))
                row=[v-u for u,v in zip(row,row[1:])]
        else:
            step=A(1)
            for j in range(order+1):
                coeff.append(src.hull([p(angle) for p in row])*step)
                if j!=order:
                    row=[p.derivative() for p in row];step*=anglehalf/(j+1)
        series.append(Jet(coeff+[A(0)]*(order+1-len(coeff))))
    dr=(rhor-rhol)/2 if axis=='radial' else A(0)
    jet=Jet([rho,dr]+[A(0)]*(order-1))
    value=densities(series,jet)
    return None if value is None else [abs(x.c[-1]).upper() for x in value]


def integrate_rectangle(fields,left,right,rl,rr,rule,gauss_constant,limits,depths,tolerance):
    middle=(left+right)/2;half=(right-left)/2;angle=left.union(right)
    re=bound_derivative(fields,angle,half,rl.union(rr),rl,rr,'radial',2*len(rule))
    ae=bound_derivative(fields,angle,half,rl.union(rr),rl,rr,'angular',2*len(rule))
    good=re is not None and ae is not None
    if good:
        errs=[gauss_constant*(x+y) for x,y in zip(re,ae)]
        good=all(x<tolerance for x in errs)
    if good:
        result=[A(0),A(0)]
        radial={}
        for row in fields:
            degree=len(row)-1
            if degree not in radial:
                radial[degree]=[[A(comb(degree,i))*((1+t)/2)**i*((1-t)/2)**(degree-i)
                                 for i in range(degree+1)] for t,weight in rule]
        for ang,aw in rule:
            base=[[p(middle+half*ang) for p in row] for row in fields]
            for iv,(v,vw) in enumerate(rule):
                vals=[sum(x*h for x,h in zip(line,radial[len(line)-1][iv])) for line in base]
                out=densities(vals,(rl*(1-v)+rr*(1+v))/2)
                if out is None:raise ArithmeticError('singular quadrature node')
                for i in range(2):result[i]+=aw*vw*out[i]
        return [x+A(0,1)*e for x,e in zip(result,errs)],1
    nr,na=depths
    if nr>=limits[0] and na>=limits[1]:raise ArithmeticError(('Gauss remainder unresolved',depths,str(re),str(ae)))
    prefer_rad=(nr<=na if re is None or ae is None else max(re)>=max(ae))
    if nr<limits[0] and (na>=limits[1] or prefer_rad):
        parts=[split_bernstein(row) for row in fields];rm=(rl+rr)/2
        one=integrate_rectangle([x[0] for x in parts],left,right,rl,rm,rule,gauss_constant,limits,(nr+1,na),tolerance)
        two=integrate_rectangle([x[1] for x in parts],left,right,rm,rr,rule,gauss_constant,limits,(nr+1,na),tolerance)
    else:
        one=integrate_rectangle(fields,left,middle,rl,rr,rule,gauss_constant,limits,(nr,na+1),tolerance)
        two=integrate_rectangle(fields,middle,right,rl,rr,rule,gauss_constant,limits,(nr,na+1),tolerance)
    return [(x+y)/2 for x,y in zip(one[0],two[0])],one[1]+two[1]


def physical_scale(options,root,cfg,V,K,n,scale,shared,index,theta,rows,old):
    if theta==0 and not options.get('refine_scale'):
        return [A(x).exp()*scale for x in old['endpoints'][index]['log_scale']]
    ref=[A(x) for x in old['exact_reference_arc_enclosures']]
    weights=[(1-theta)*x+theta*y for x,y in zip(rows[index],rows[index+1])]
    poses=[arc.make_arcs(cfg,v,shared,K,n,scale,96,15)[0] for v in V]
    original=arc.combine(poses,weights)
    center=[A(0)]*3
    for _ in range(3):
        current=[]
        for (ix,iy),curve in zip(((0,2),(1,2),(0,1)),original):
            a,b=center[ix].exp(),center[iy].exp()
            current.append([([v[0]*a,v[1]*b],e*max(a.upper(),b.upper())) for v,e in curve])
        lengths=arc.evaluate(current)
        moment=[x/y for x,y in zip(arc.evaluate(current,True),lengths)]
        box=arc.solve_box([(x/y).log() for x,y in zip(lengths,ref)],moment)
        outer=[x+y for x,y in zip(center,box)];center=[x.mid() for x in outer]
    return [x.exp()*scale for x in outer]


def run(options,root,out,cfg,V,K,n,scale,shared,old):
    spec=options['directed_moments'];nang=options['quadrant'];degree=options['angular_order'];ng=spec['gauss_order']
    if degree%2!=1 or degree<2*ng+3:raise ValueError('two position derivatives and a rigorous final quadrature remainder required')
    cfg.update(L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),k0=A(1),
               top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n),mesh=[A(str(x)) for x in cfg['knots']],h=src.pi/(4*nang))
    weights=arc.cardinal_rows(cfg);index=int(spec['chord']);frac=A(str(spec['fraction']))
    if frac<0 or frac>1 or not 0<=index<len(weights)-1:raise ValueError('invalid time')
    diag=physical_scale(spec,root,cfg,V,K,n,scale,shared,index,frac,weights,old)
    row=[(1-frac)*x+frac*y for x,y in zip(weights[index],weights[index+1])]
    active=[(v,w) for v,w in zip(V,row) if w!=0]
    fields=[]
    for pose,w in active:
        B=src.bernstein(cfg,pose[n:],K)*w
        A0=src.angles(A(0),pose[:n],cfg['top'],2*nang,degree,cfg['C'])[1]
        fields.append((B,A0))
    rule=gauss_rule(ng);constant=A(4**ng)/((2*ng+1)*comb(2*ng,ng)**2)
    def panel_coefficients(j):
        ma=fields[0][0]*fields[0][1][j]
        for b,a in fields[1:]:ma+=b*a[j]
        return ma.tolist()
    return integrate_position_panels(spec,out,cfg,nang,ng,rule,constant,diag,index,frac,panel_coefficients)


def integrate_position_panels(spec,out,cfg,nang,ng,rule,constant,diag,index,frac,panel_coefficients):
    total=[A(0),A(0)];leaves=0;last=len(cfg['mesh'])-2
    first,end=spec.get('panels',[0,nang])
    if not 0<=first<end<=nang:raise ValueError('invalid angular sector')
    for j in range(first,end):
        raw=panel_coefficients(j)
        for k,(left,right) in enumerate(zip(cfg['mesh'],cfg['mesh'][1:])):
            dw=right-left
            M=[r[:] for r in raw[18*k:18*k+18]]
            data=[]
            for i in range(3):
                x=[Poly(c)*diag[i] for c in M[6*i:6*i+6]]
                u=[p*(1/cfg['L']) for p in src.grad(x,dw)]
                v=[p.derivative()*(1/(cfg['h']*cfg['C'])) for p in x]
                pp=[p*(1/cfg['L']) for p in src.grad(u,dw)]
                if k==last:
                    q=[p*(1/cfg['L']) for p in src.down(src.down(src.zipadd(src.mulh(src.grad(v,dw),1-left,1-right),v),dw),dw)]
                    d=src.down(src.down(src.zipsub([p.derivative()*(1/(cfg['h']*cfg['C'])) for p in v],
                              [p*(cfg['L']/cfg['C']**2) for p in src.mulh(u,1-left,1-right)]),dw),dw)
                    v=src.down(v,dw)
                else:
                    q=[p*(1/cfg['L']) for p in src.grad(v,dw)]
                    d=[p.derivative()*(1/(cfg['h']*cfg['C'])) for p in v]
                data.append([u,v,pp,q,d])
            complete=[s for group in zip(*data) for s in group]
            rl,rr=(1-left,1-right) if k==last else (A(1),A(1))
            density,count=integrate_rectangle(complete,A(-1),A(1),rl,rr,rule,constant,
                              spec['max_depth'],(0,0),A(spec['density_tolerance']))
            weight=8*cfg['L']*cfg['C']*(2*cfg['h'])*dw
            total=[x+weight*y for x,y in zip(total,density)];leaves+=count
        if (j-first+1)%8==0:print('CERTIFIED MOMENT PANEL',j,leaves,flush=True)
    ret=dict(chord=index,fraction=str(frac),calibration=list(map(str,diag)),angular_range=[first,end],
             total_angular_panels=nang,area=str(total[0]),integrated_mean_curvature=str(total[1]),
             leaves=leaves,gauss_order=ng)
    (out/'directed-area-and-integrated-mean-curvature-of-the-true-calibrated-sphere.json').write_text(json.dumps(ret,indent=2)+'\n')
    print('DIRECTED QUADRATURE ON THE TRUE THREE-ARC SPHERE',json.dumps(ret),flush=True)
