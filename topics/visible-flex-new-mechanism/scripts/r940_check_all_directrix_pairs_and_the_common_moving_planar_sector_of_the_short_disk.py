"""Directed two-tip continuation and a whole disk with a common planar mouth."""
from functools import lru_cache
from fractions import Fraction
from pathlib import Path
import json,sys
from flint import arb,ctx
from r940_build_an_asymmetric_flat_u_disk_with_a_true_open_center_and_two_signed_mark_certificates import Directed,ar

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def norm(x):
    return dot(x,x).sqrt()

def upper_old(p):
    d=Directed(p);r=d.l/4
    q,t=d.at(d.l);a,v=d.at(-d.l)
    delta=[x-y for x,y in zip(q,a)]
    raw=[ar(-6393),ar(7690)];e=[x/norm(raw) for x in raw]
    ts=[[v.cos(),v.sin()],[t.cos(),t.sin()]]
    grad=list(delta);budget=dot(e,delta);length=arb(0)
    for tau in ts:
        c=dot(e,tau)
        assert c<0 or c>0
        if c>0:tau=[-x for x in tau];c=-c
        k=(1-c*c).sqrt()
        length+=r*(-c).asin()
        budget+=r*(k-1)
        grad=[x-r*c*y/k for x,y in zip(grad,tau)]
    bound=budget+norm(grad)-dot(e,grad)
    eps=ar('0.000001')
    free=2*d.l*d.ph.sin()*((1-eps)/(1+eps)).sqrt()-length-arb.pi()*r
    assert free>ar('2.8') and bound<ar('1.9392') and bound<2*r
    return dict(free_intrinsic=str(free.lower()),all_directions=str(bound.upper()))

def lower_new(p):
    d=Directed(p);r=d.r
    @lru_cache(None)
    def data(level,k):
        x=-d.l+d.l*(2*k+1)/(2**level)
        pos,t=d.at(x)
        # Sharp primitive and regularized primitive differ by at most 2 delta max jump.
        t+=arb(0,2*ar(p['half_smoothing']))
        return x,pos,[t.sin(),-t.cos()]
    leaves=0;depth=0;stack=[(0,0,0,0)]
    while stack:
        m,i,n,j=stack.pop()
        x,X,N=data(m,i);y,Y,M=data(n,j);depth=max(depth,m,n)
        rho=d.l/(2**m)+d.l/(2**n)
        v=[b-a for a,b in zip(X,Y)]
        a=(sum(max(arb(0),abs(t).lower())**2 for t in v)).sqrt()-abs(y-x)+arb.pi()*r
        # Both criteria are 2-Lipschitz in the sum of the two parameter widths.
        target=2*r+ar('.004')+2*rho
        ok=bool(a>target)
        if not ok:
            for s in (-1,1):
                for b in (-1,1):
                    z=[v[t]+r*(s*N[t]+b*M[t]) for t in range(2)]
                    if norm(z)>target+2*r:ok=True;break
                if ok:break
        if ok:leaves+=1;continue
        if max(m,n)>19:raise ArithmeticError((m,i,n,j))
        if m==n and i==j:
            for k,l in [(2*i,2*j),(2*i,2*j+1),(2*i+1,2*j+1)]:
                stack.append((m+1,k,n+1,l))
        elif m<=n:stack.extend([(m+1,2*i,n,j),(m+1,2*i+1,n,j)])
        else:stack.extend([(m,i,n+1,2*j),(m,i,n+1,2*j+1)])
    return dict(leaves=leaves,max_depth=depth,all_pairs_slack='.004')

def planar(p,projection=None):
    d=Directed(p);ell=d.l;ph=d.ph;r=d.r;dent=p.get('rolling_dent',{});s0=ar(dent.get('center_radius','4.13'))
    theta=arb.pi()-ph/2+ar('.01');w=ar(dent.get('width','.34'));alpha=ar(dent.get('height','.014'))
    xmax=ell-s0*(ph/2+ar('.01')).cos();xmin=ell-s0
    assert all(v==0 for v in d.k[:4])
    flat_end=8*ell/len(d.k)-ar(p['half_smoothing'])
    G,t0=d.at(0);C=[G[0]-r*t0.sin(),G[1]+r*t0.cos()]
    L=ar(p.get('kernel_left_extension','-.81'));right,t=d.at(ell+ar(p.get('right_extension','.016')))
    P=[right[0]-r*t.sin(),right[1]+r*t.cos()]
    e=[L-P[0],r-P[1]]
    turns=[t.cos()*e[1]-t.sin()*e[0],-e[1]]
    assert min(turns)>ar(p.get('min_core_cross','.039')) and arb.pi()<t and t<2*arb.pi()
    # Over the entire moving graph, include both the outer-ball shadow and all inner centers.
    env=ar(dent.get('shadow','.358'));chunks=1024
    for j in range(chunks):
        lo=ar(j)/chunks;hi=ar(j+1)/chunks
        A=alpha*(1-lo*lo)**4;g=8*alpha/w*hi*(1-lo*lo)**3
        assert w*hi+r*g+(2*r*A+(r*g)**2).sqrt()<env
    d0=ar('.04');xlo=xmin-env;xhi=xmax+env
    assert L<xlo and xhi<flat_end and C[0]>flat_end
    Lpr=ar(p.get("left_prism_extension","-.81"))
    assert Lpr<xlo and r<C[1] and (xlo-Lpr)*(C[1]-r)>d0*(C[0]-Lpr)
    ym=s0*(ph/2+ar('.01')).sin()+env
    if projection is None: OC=C;RS=ell+ar('.016')
    else: OC=[ar(projection[0]),ar(projection[2])];RS=ar(projection[3])-ar('.0001')
    assert max(abs(xlo-OC[0]),abs(xhi-OC[0]))**2+ym**2+max(abs(r-OC[1]),abs(r+d0-OC[1]))**2<RS**2
    assert 8*alpha/w**2<1/r and 2*alpha<d0
    gradient=8*alpha/w*(ar(1)/7).sqrt()*(ar(6)/7)**3
    mass=2*arb.pi()*(1-1/(1+gradient**2).sqrt())
    assert mass>0
    ctr=[s0*theta.cos(),s0*theta.sin()]
    mark_charge=arb(0)
    for marks in (p['positive'],p['negative']):
        for rad,u,_ in marks:
            a=ell*ar(rad);u=ar(u)
            if not norm([a*u.cos()-ctr[0],a*u.sin()-ctr[1]])>w:mark_charge=2*alpha
    dx=s0*((theta+ph).cos()-theta.cos())
    assert dx>0
    pos=d.mark(p['positive'],1);neg=d.mark(p['negative'],-1)
    D=2*(ell+ar(p['sphere_pad'])+r) if projection is None else 2*(ar(projection[3])+r)
    pos-=mark_charge;neg-=mark_charge
    assert r>D/10 and min(pos,neg)>ar('.3')*D
    return dict(plane_x_max=str(xmax.upper()),centroid_x_shift=str(dx.lower()),
                core_cross=list(map(str,turns)),cap_shadow_upper=str(env),prism_depth=str(d0),
                graph_mass=str(mass),D_upper=str(D.upper()),reach_lower=str(r.lower()),
                signed_lower=list(map(str,[pos,neg])))

def main():
    ctx.prec=160;data=json.loads(Path(sys.argv[1]).read_text())['waists']
    cfg=json.loads(Path(sys.argv[2]).read_text());out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    w=data['revised_tip_fan_input'];w2=dict(w,k=list(w['k']));w2['k'][2]=0
    report=dict(old=upper_old(data['short_free_cap_input']),revised=lower_new(w),
                moving_mouth=planar(w2),moving_mouth_pairs=lower_new(w2))
    print(json.dumps(report),flush=True)
    (out/'geometric-bounds.json').write_text(json.dumps(report))
if __name__=='__main__':main()
