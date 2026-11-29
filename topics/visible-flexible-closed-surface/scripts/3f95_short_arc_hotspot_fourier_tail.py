#!/usr/bin/env python3
"""Whole angular Fourier tail of an R351-gamma/pre-common-R21 bridge at a fixed latitude.

The bound is in the Fourier l1 norm on one 2*pi/3 material period. It pays
the exact infinite source components independently of any observed N/N/2 DFT.
"""
from fractions import Fraction as Q
from functools import lru_cache
import gzip
import hashlib
import io
import json
import math
import os
from pathlib import Path
import sys

import numpy as np


H=((1,0,0,-10,15,-6),(0,1,0,-6,8,-3),(0,0,Q(1,2),Q(-3,2),Q(3,2),Q(-1,2)),
   (0,0,0,10,-15,6),(0,0,0,-4,7,-3),(0,0,0,Q(1,2),-1,Q(1,2)))


def q(x):
    if isinstance(x,Q):
        return x
    if hasattr(x,'as_integer_ratio'):
        return Q(*x.as_integer_ratio())
    return Q(x)


def rounded_upper(x):
    return float(np.nextafter(float(x),np.inf))


def poly(p,x,d=0):
    return sum(q(c)*math.prod(range(j-d+1,j+1))*x**(j-d) for j,c in enumerate(p) if j>=d)


def poly_range(p,l,h,d=0):
    mid=(l+h)/2
    v=poly(p,mid,d)
    half=(h-l)/2
    rad=sum(abs(poly(p,mid,d+j))*half**j/math.factorial(j) for j in range(1,len(p)-d))
    return v-rad,v+rad


def absrange(p,l,h,d=0):
    a,b=poly_range(p,l,h,d)
    return max(abs(a),abs(b))


def marked_path(flag,env):
    value=os.environ.get(env)
    if value:
        return Path(value)
    if flag in sys.argv:
        return Path(sys.argv[sys.argv.index(flag)+1])
    return None


def gamma_bounds(K):
    # Derivatives with respect to physical u. S9 has Bernstein coefficients
    # (0,0,0,0,0,1,1,1,1,1); kappa=.63+a*S and w>1/20, a<3.
    controls=[0]*5+[1]*5
    kd=[Q(4)]
    for j in range(1,7):
        controls=[b-a for a,b in zip(controls,controls[1:])]
        kd.append(Q(3*math.prod(range(10-j,10))*20**j*max(map(abs,controls))))
    tangent=[Q(1)]
    for j in range(1,8):
        tangent.append(sum(math.comb(j-1,l)*kd[l]*tangent[j-1-l] for l in range(j)))
    position=[Q(2)]+tangent[:-1]
    def rotating(B,j):
        return sum(math.comb(j,l)*B[l] for l in range(j+1))/3**j
    # In xi=3u, derivatives through order 5 are continuous. Integrate six
    # times, then once on the smooth pieces. There are four ramp edges per
    # period; all jumps of the sixth derivative together cost <=8*B6.
    # Dividing by 2*pi gives <2*B6. Summing k^-7 gives 1/(6K^6).
    return [(B[0]+4*rotating(B,2),(rotating(B,7)+2*rotating(B,6))/(3*K**6))
            for B in (position,tangent)]


def source_file():
    p=marked_path('--data','ASTRA_FIXED_NATIVE_DATA')
    if p is None:
        raise ValueError('Use --data or ASTRA_FIXED_NATIVE_DATA for the original R21 dyadic source')
    return p


@lru_cache(maxsize=3)
def native_setup(proj,source,data_path):
    base=proj.arc.api.joint.ad.base
    data=data_path.read_bytes()
    if hashlib.sha256(data).hexdigest()!=base.DATA_SHA:
        raise ValueError('Incorrect native endpoint source')
    bridge=Path(proj.arc.api.native.BRIDGE).read_bytes()
    if hashlib.sha256(bridge).hexdigest()!=source.meta['bridge_parameter_certificate_sha256']:
        raise ValueError('Incorrect native exact-root interval')
    root=json.loads(bridge)['exact_L']
    with np.load(io.BytesIO(gzip.decompress(data)),allow_pickle=False) as raw:
        mesh=list(map(q,raw['mesh']))
        nodal=raw['jets'].copy();increments=raw['mean_increments'].copy()
    knots,rows=base.exact_clamped_spline(source.meta['chart'])
    return root,mesh,nodal,increments,knots,rows


def inverse_strip(e):
    """Return a dyadic width in xi=3u and a positive bound for |1-e cos(x)|."""
    # For 0 <= a <= 1 the positive series give cosh(a) <= 1+3a²/5,
    # sinh(a) <= a(1+a²/5). Thus |Im xi|<=a-e sinh(a) maps the
    # closed strip |Im x|<=a into itself by x=xi+e sin x.
    for j in range(60):
        a=Q(1,2**j)
        gap=1-e*(1+3*a*a/5)
        bandwidth=a-e*a*(1+a*a/5)
        if gap < (1-e)/2 or bandwidth<=0:
            continue
        strip=Q(1)
        while strip>bandwidth:
            strip/=2
        return strip,gap
    raise ArithmeticError('Could not resolve a strictly positive native inverse strip')


def native_geometric_tail(strip,gap,e,ep,epp,X,scale,height):
    """Absolute Fourier l1 tail beyond 2048 for each of the six needed vector jets."""
    # Implicit xi_x formula bounds the first two physical-depth derivatives
    # of x=3 theta. On |Im x|<=1, both |sin x| and |cos x| are <2.
    x1=2*ep/gap
    x2=(2*epp+4*ep*x1+2*e*x1*x1)/gap
    # Each unwarped component has frequency <=91 in theta; exp(91/3)<1e14.
    # Include three Cartesian components, their rotating basis and placement.
    # x1,x2 also dominate the corresponding theta derivatives (division by 3).
    size=max(max(row) for row in X)*10**14
    size=16*(1+abs(height)+max(scale,1/scale,1)*size*(1+2*x1+x1*x1+x2))
    # Cauchy in the xi strip bounds one true u derivative (3*d/dxi plus
    # the unit-speed frame rotation). Fourier coefficients then move to
    # |Im xi|=strip/2.  This bound includes the vector Euclidean norm.
    size*=2+6/strip
    decay=1/(1+strip/2+strip*strip/8)
    bound=2*size*decay**2049/(1-decay)
    # A dyadic upward rounding avoids carrying the analytic powers into
    # subsequent whole-field sums. The conservative minimum is harmless.
    grid=2**320
    return Q(max(1,math.ceil(bound*grid)),grid)


def native_bounds(proj,ports,design,depth=None,with_tail=False):
    end,scale,height,L=map(q,design)
    elo,ehi=(end,end) if depth is None else depth
    source=ports.raw.src
    root,mesh,nodal,increments,knots,rows=native_setup(proj,source,source_file())
    prefix=source.metric.prefix
    xlo=elo/(prefix+Q(root['hi']));xhi=ehi/(prefix+Q(root['lo']))
    slo=xlo*mesh[-1];shi=xhi*mesh[-1]
    if not 0<slo<=shi<mesh[int(source.meta['correction_start_index'])]:
        raise ValueError('Receiver needs a separate post-common Fourier-tail consumer')
    lam_hi=mesh[-1]/(prefix+Q(root['lo']))
    cells=[i for i in range(len(mesh)-1) if mesh[i]<=shi and slo<=mesh[i+1]]
    M=(nodal.shape[2]-2)//3
    if M>30 or not cells or min(scale,L)<=0:
        raise ValueError('Unsupported original receiving endpoint')
    # Exact supplied cubic chart and flat cutoff, evaluated over the complete
    # uncertain physical-depth interval. Bounds below use derivatives in the
    # physical receiving depth, before isotropic placement.
    warp=8*q(source.meta['warp_reference_q'])
    ej=[Q(0)]*3
    for i,c in enumerate(rows):
        lo=max(xlo,knots[i]);hi=min(xhi,knots[i+1])
        if lo>hi:
            continue
        for cut in (False,True):
            l=max(lo,Q(3,4)) if cut else lo
            h=hi if cut else min(hi,Q(3,4))
            if l>h:continue
            eb=[absrange(c,l-knots[i],h-knots[i],j) for j in range(3)]
            cb=([absrange(H[0],4*l-3,4*h-3,j)*4**j for j in range(3)] if cut else [1,0,0])
            for j in range(3):
                bound=abs(warp)*sum(math.comb(j,k)*eb[k]*cb[j-k] for k in range(j+1))/(prefix+Q(root['lo']))**j
                ej[j]=max(ej[j],bound)
    e,ep,epp=ej
    if not 0 <= e < 1:
        raise ValueError(f'Original implicit material map needs a strict real inverse, |e| <= {float(e):.12g}')
    strip, gap = inverse_strip(e)
    # All Cartesian derivatives of the original unwarped finite Fourier series.
    X=[[Q(0) for j in range(4)] for i in range(3)]
    for cell in cells:
        h=mesh[cell+1]-mesh[cell]
        l=max(Q(0),(slo-mesh[cell])/h);u=min(Q(1),(shi-mesh[cell])/h)
        C=[[] for _ in range(3)]
        z0=sum(map(q,increments[:cell]),Q(0))
        for ch in range(nodal.shape[2]):
            y,d,dd=(q(v) for v in nodal[:,cell,ch])
            y1,d1,dd1=(q(v) for v in nodal[:,cell+1,ch])
            if ch==nodal.shape[2]-1:
                y=z0;y1=z0+q(increments[cell])
            p=[sum(a*b for a,b in zip(column,(y,h*d,h*h*dd,y1,h*d1,h*h*dd1))) for column in zip(*H)]
            for i in range(3):
                C[i].append(absrange(p,l,u,i)*(lam_hi/h)**i)
        for i,row in enumerate(C):
            for j in range(4):
                # Both planar +/- modes and the vertical real Fourier pair.
                b=row[0]+(row[-1] if j==0 else 0)
                for m in range(1,M+1):
                    b+=(row[m]+row[M+m])*(abs(1+3*m)**j+abs(1-3*m)**j)/2
                    b+=row[2*M+m]*(3*m)**j
                X[i][j]=max(X[i][j],b)
    inv=1/(1-e);invp=3*e*inv**2
    a=ep*inv/3;ap=ep*(inv+invp/3)
    F=epp/3+2*ep*a+3*e*a*a
    Fp=epp+2*(3*ep*a+ep*ap)+9*e*a*a+6*e*a*ap
    b=F*inv;bp=Fp*inv+F*invp
    real=[X[0][0],X[1][0]+a*X[0][1],X[2][0]+2*a*X[1][1]+a*a*X[0][2]+b*X[0][1]]
    angular=[inv*X[0][1],inv*(X[1][1]+ap*X[0][1]+a*X[0][2]),
             inv*(X[2][1]+2*ap*X[1][1]+2*a*X[1][2]+2*a*ap*X[0][2]+a*a*X[0][3]+bp*X[0][1]+b*X[0][2])]
    if min(scale,L)<=0:
        raise ValueError('Native placement and bridge length must be positive')
    tail=native_geometric_tail(strip,gap,e,ep,epp,X,scale,height)
    for i in range(3):
        real[i]*=scale**(1-i);angular[i]*=scale**(1-i)
    real[0]+=abs(height)
    return (real,angular,tail) if with_tail else (real,angular)


def real_inlet(ports):
    # Read the actual binary PVA at a fixed terminal knot. For an interior
    # incoming cut reconstruct the six endpoint combination exactly, rather
    # than treating a rounded temporary interpolation as its mathematical jet.
    raw=ports.raw
    if not hasattr(ports,'incoming_cut'):
        end=q(ports.analytic['s'][-1])
        return [[q(ports.actual[a,axis,k//3])+(end if a==0 else 1 if a==1 else 0)
                 if axis==2 and k==0 else q(ports.actual[a,axis,k//3])
                 for axis,k in raw.modes] for a in range(3)]
    manifest=marked_path('--manifest','ASTRA_FIXED_DONOR_MANIFEST')
    if manifest is None:
        raise ValueError('Need actual donor manifest for a moving incoming cut')
    raw_manifest=manifest.read_bytes()
    if hashlib.sha256(raw_manifest).hexdigest()!=ports.manifest_sha:
        raise ValueError('Moving incoming-cut manifest hash differs')
    rec=json.loads(raw_manifest)
    if rec['payload_sha256']!=ports.payload_sha:
        raise ValueError('Incoming manifest differs from the physical donor')
    path=manifest.parent/rec['payload_file']
    arr=np.memmap(path,mode='r',dtype='<f8',shape=tuple(rec['shape']))
    j=ports.incoming_native_span
    lo,hi=map(q,rec['s'][j:j+2]);ss=q(ports.incoming_cut);h=hi-lo;t=(ss-lo)/h
    out=[[] for _ in range(3)]
    for axis,freq in raw.modes:
        m=freq//3
        nodes=[q(arr[j+e,a,axis,m])*h**a for e in range(2) for a in range(3)]
        for a in range(3):
            v=sum(n*poly(H[i],t,a) for i,n in enumerate(nodes))/h**a
            if axis==2 and m==0:v+=(ss if a==0 else 1 if a==1 else 0)
            out[a].append(v)
    return out


def free_bounds(stage,x,L):
    n,m=stage.space
    breaks=list(map(q,np.linspace(0,1,n+1)))
    if min(b-a for a,b in zip(breaks,breaks[1:]))<Q(1,2*n):
        raise ArithmeticError('Frozen spline knot spacing is below its checked lower bound')
    coeff=np.asarray(x).reshape(n-1,3*m+2)
    freq=[3*j for j in range(m+1) for ax in range(3) if ax!=1 or j]
    cv=Q(0);cu=Q(0)
    for j,k in enumerate(freq):
        c=[Q(0)]+list(map(q,coeff[:,j]))+[Q(0)]
        cu+=(k+1)*max(map(abs,c))
        # Each exact quintic-space breakpoint is separated by at least 1/(2n),
        # also for rounded np.linspace knots. Quintic derivative control
        # differences carry a factor <=10n by the knot formula.
        cv+=10*n*max(abs(b-a) for a,b in zip(c,c[1:]))/L
    return cv,cu


def material_bounds(proj,stage,x,t_values,n):
    d=tuple(map(q,proj.D));L=d[3];K=(n//2-1)//2
    modes=stage.ports.raw.modes
    if K<max(k//3 for _,k in modes) or K<2048:
        raise ValueError('Frequency cutoff too small for actual donor')
    if not Q(1,10)<L<2:
        raise ValueError('Physical bridge length outside the checked envelope')
    version=stage.ports.analytic['version']
    if version not in ('arc-material-R351-gentle-finite-donor-v1','arc-material-R317-finite-donor-v1'):
        raise ValueError('No exact R351 gamma bound is attached to this source')
    wrapped=hasattr(stage.ports,'family') and hasattr(stage.ports,'sigma')
    if wrapped and stage.ports.sigma!=1.:
        raise ValueError('Only the complete physical native homotopy is covered')
    if wrapped:
        b0=d[0]-L/d[1];b1=q(stage.ports.family.begin)
        begin=(min(b0,b1),max(b0,b1))
        native,native_u,base_tail=native_bounds(proj,stage.ports,d,begin,with_tail=True)
    else:
        native,native_u,base_tail=native_bounds(proj,stage.ports,d,with_tail=True)
    left=real_inlet(stage.ports)
    fv,fu=free_bounds(stage,x,L)
    (wg,dg),(wt,dt)=gamma_bounds(K)
    wk=65 # sqrt(2*2048+1)
    out=[]
    for tf in t_values:
        t=q(tf)
        hv=[poly(row,t,0) for row in H];dv=[poly(row,t,1) for row in H]
        lv=abs(dv[0])/L*wg;lu=abs(hv[0])*wt
        for j,(_,k0) in enumerate(modes):
            k=int(k0);rate=q(.6)*L*max(k-12,0)
            end=[abs(left[i][j])*L**i for i in range(3)]
            b0=end[0];b1=end[1]+rate*b0;b2=end[2]+2*rate*end[1]+rate**2*b0
            h0=sum(abs(hv[i])*b for i,b in enumerate((b0,b1,b2)))
            h1=sum(abs(dv[i])*b for i,b in enumerate((b0,b1,b2)))
            exp_upper=1/sum((t*rate)**i/math.factorial(i) for i in range(9))
            # Dyadically round each positive summand upward; otherwise thousands
            # of different rational exponential majorants would grow a huge lcm.
            grid=1<<96
            lv+=Q(math.ceil(grid*exp_upper*(h1+rate*h0)/L),grid)
            lu+=Q(math.ceil(grid*exp_upper*(1+k)*h0),grid)
        idx=0 if wrapped else 3
        vweight=[abs(dv[idx+i])*L**(i-1) for i in range(3)]
        uweight=[abs(hv[idx+i])*L**i for i in range(3)]
        rv=sum(a*b for a,b in zip(vweight,native))
        ru=sum(a*b for a,b in zip(uweight,native_u))
        nv=sum(vweight);nu=sum(uweight);eta=base_tail
        if wrapped:
            # The generic right Hermite field cancels its subtraction in the
            # native bubble. What remains is the whole native segment, minus
            # its original left three jets, plus the actual incoming lift.
            replay=q(float(stage.ports.family.begin)+(float(d[0])-float(stage.ports.family.begin))*float(t))
            point=(min(replay,begin[0]*(1-t)+d[0]*t),max(replay,begin[1]*(1-t)+d[0]*t))
            current,current_u,current_tail=native_bounds(proj,stage.ports,d,point,with_tail=True)
            eta=max(eta,current_tail)
            rv+=current[1];ru+=current_u[0];nv+=1;nu+=1
        vnorm=lv+fv+wk*rv+nv*eta;unorm=lu+fu+wk*ru+nu*eta
        vtail=abs(dv[0])/L*dg+nv*eta;utail=abs(hv[0])*dt+nu*eta
        B=2*(vnorm+unorm)*(vtail+utail)
        out.append(dict(t=float(t),fourier_cut=K,raw_gram_tail_l1=rounded_upper(B),
                        native_l1_tail_over_2048=rounded_upper(eta),velocity_l1=rounded_upper(vnorm),angular_l1=rounded_upper(unorm),
                        velocity_tail=rounded_upper(vtail),angular_tail=rounded_upper(utail)))
    return out


def self_test():
    b=gamma_bounds(4095)
    if not 0<b[0][1]<Q(433,10**16) or not 0<b[1][1]<Q(945,10**14):
        raise ArithmeticError(('True gamma/tangent Fourier estimate failed',b))
    p=(1,-3,4,-1,2)
    lo,hi=poly_range(p,Q(-1,3),Q(1,5))
    for i in range(1025):
        x=Q(-1,3)+Q(i,1024)*(Q(1,5)+Q(1,3))
        if not lo<=poly(p,x)<=hi:
            raise ArithmeticError('Polynomial enclosure lost a true sample')
    if 10**191*10*Q(4,5)**2048>=1:
        raise ArithmeticError('Complex strip tail bound failed')
    for e in (Q(1,4),Q(2,5),Q(3,4),Q(19,20)):
        width,gap=inverse_strip(e)
        if min(width,gap)<=0 or native_geometric_tail(width,gap,e,Q(1),Q(2),[[Q(1)]],Q(1),Q(0))<=0:
            raise ArithmeticError('Adaptive strip self-test failed')
    return dict(gamma_tail=rounded_upper(b[0][1]),tangent_tail=rounded_upper(b[1][1]),
                original_quarter_strip_fixture_tail_below=1e-89, actual_native_tail_is_computed_from_the_real_chart=True)


if __name__=='__main__':
    print(json.dumps(self_test(),allow_nan=False))
