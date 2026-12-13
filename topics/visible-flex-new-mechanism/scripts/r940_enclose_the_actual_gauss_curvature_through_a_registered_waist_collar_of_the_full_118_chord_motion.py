"""Bound the complete curvature and physical height barrier of the calibrated thick sphere's waist band."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from flint import arb as A,arb_poly as Poly,arb_mat as Matrix,ctx
import r940_calibrate_the_three_complete_mirror_arcs_on_every_time_of_the_certified_118_chord_motion as arc
import r940_118_physical_source as src

def halves(a):
    return src.split(a)

def divide(a,depth):
    rows=[a]
    for _ in range(depth):
        rows=[c for r in rows for c in halves(r)]
    return rows


def jets_on_spans(data,cfg,parts):
    out=[];width=cfg['mesh'][1];h=cfg['h']
    for axis in range(3):
        f=[Poly(d) for d in data[6*axis:6*axis+6]]
        v=src.grad(f,width);a=[s.derivative()*(1/h) for s in f]
        fields=[f,v,a,src.grad(v,width),[s.derivative()*(1/h) for s in v],[s.derivative()*(1/h) for s in a]]
        out.append([divide([s(src.unit) for s in series],parts) for series in fields])
    blocks=[]
    for k in range(2**parts):
        fields=[[src.hull(out[i][j][k]) for i in range(3)] for j in range(6)]
        blocks.append((fields,out[2][0][k][-1]))
    return blocks


def curv(x,y):
    a,b=x[1:3];c,d=y[1:3]
    n0=src.cross(a,b);n2=src.cross(c,d)
    n1=[(u+v)/2 for u,v in zip(src.cross(a,d),src.cross(c,b))]
    n=[a.union(b).union(c) for a,b,c in zip(n0,n1,n2)]
    sq=sum(q**2 for q in n)
    if not sq>0:raise ArithmeticError('singular area enclosure')
    bil=[]
    for a,b in zip(x[3:],y[3:]):
        bil.append(src.hull([src.dot(n0,a),(src.dot(n0,b)+2*src.dot(n1,a))/3,
                             (src.dot(n2,a)+2*src.dot(n1,b))/3,src.dot(n2,b)]))
    l,m,e=bil
    return (l*e-m*m)/sq**2


def cosine(K,x):
    if K==0:return A(1)
    return (K.sqrt()*x).cos() if K>0 else ((-K).sqrt()*x).cosh()


def certified_width(lo,hi,barrier,r,eps,free):
    # Use outward dyadic bisection on physical width. The comparison ratio is increasing.
    a,b=A(0),min(A('.2'),barrier.lower(),r)
    for _ in range(46):
        x=(a+b)/2
        H=cosine(lo,x);L=cosine(hi,x)
        if L>0 and (H*H-L*L < eps*(H*H+L*L) if free else H*H<(1+eps)*L*L):a=x
        else:b=x
    return a.lower()



def power_rows(mat):
    """Take radial differences before evaluating angular intervals shared by the rows."""
    from math import comb
    rows=[]
    for axis in range(3):
        b=mat[6*axis:6*axis+6]
        for k in range(6):
            rows.append([comb(5,k)*q for q in b[0]])
            b=[[v-u for u,v in zip(x,y)] for x,y in zip(b,b[1:])]
    return Matrix(rows)


def cutoff_jet(v,small,large,zone):
    if zone=='core':
        return A(0),A(0),A(0),A(-1)
    span=(large/small).log()
    s=(v/small).log()/span
    # The remaining two quantities are v*l' and v^2*l''.
    def smoothstep(t):return t**3*(10+t*(-15+6*t))
    left=max(A(0),s.lower());right=min(A(1),s.upper())
    f=smoothstep(left).union(smoothstep(right))
    loss=(-smoothstep(1-left)).union(-smoothstep(1-right))
    first=30*s**2*(1-s)**2
    second=60*s*(1-s)*(1-2*s)
    return f,first/span,second/(span**2)-first/span,loss


def direct_flat_core_constants(cfg0,root,out,cfg,V,K,n,scale,old):
    """Actual Cartesian jet sizes for the finite-width equatorial replacement."""
    from math import factorial
    nt=cfg0['quadrant'];degree=cfg0['angular_order']
    if degree%2!=1:raise ValueError('odd angle Taylor remainder required')
    cfg.update(L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),k0=A(1),
               top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n),
               mesh=[A(str(k)) for k in cfg['knots']],h=src.pi/(4*nt))
    weights=Matrix(arc.cardinal_rows(cfg))
    coeff=[power_rows(src.bernstein(cfg,v[n:],K).tolist()[:18])*scale for v in V]
    az=[src.angles(A(0),v[:n],cfg['top'],2*nt,degree,cfg['C'])[1] for v in V]
    span=cfg['mesh'][1];outer=A('.001')
    assert span>outer
    factors=[[(A(factorial(k)//factorial(k-i))/span**i*(outer/span)**(k-i)
               if k>=i else A(0)) for k in range(6)] for i in range(4)]
    f=A(old['absolute_log_scale_bound']).upper().exp()
    bound=A(1);mu=A(1);tested=0
    for j in range(nt):
        base=[(c*m[j]).tolist() for c,m in zip(coeff,az)]
        raw=(weights*Matrix([[v for row in a for v in row] for a in base])).tolist()
        rows=[[Poly(x[k:k+degree+1]) for k in range(0,len(x),degree+1)] for x in raw]
        prev=None
        for row in rows:
            U=angular_box(row,A(0,1),cfg['h'])
            # The actual time model is a convex interpolation of these control
            # rows. An arbitrary calibrated diagonal has operator norm <= f.
            for i in range(4):
                for m in range(3):
                    b=sum(sum(abs(U[d][k][m])*factors[i][k] for k in range(i,6))
                          for d in range(3))
                    bound=max(bound,(f*b).upper())
            waist=[U[2][1][0]/span,U[0][0][1],U[1][0][1]]
            if prev is not None:
                dz,xa,ya=[q.union(r) for q,r in zip(prev,waist)]
                sq=xa**2+ya**2
                if not (dz>0 and sq>0):raise ValueError(('enclose waist tangent',j))
                mu=min(mu,(dz/f).lower(),(sq.sqrt()/f).lower())
                tested+=1
            prev=waist
    # Use outward decimal/integer constants so the published finite-width
    # construction need not reproduce the final binary outward rounding.
    B=A(int(float(bound))+2)
    if not B>bound:raise ArithmeticError('integer upper bound')
    mu0=A(int(float(mu)*1000)-1)/1000
    if not 0<mu0<mu:raise ArithmeticError('decimal lower bound')
    L=(A('5e-11')*mu0**3/B**2).lower()
    q=(A('1e-9')*mu0**2/B).lower()
    core=(q*L).lower();r=A('.29872095');R=A('.298721')
    assert 0<L<outer and 0<q<A(1)/32 and 4*B*L<mu0/4
    foc=512*B**2*L/mu0**3+256*B*q/mu0**2
    d=B*L**2;dn=24*B*L/mu0;b=R/8
    far=(4*d+2*r*dn)/b+4*r*d/b**2
    assert 1/R+foc<1/r and 2*d<b and far<1-r/R
    assert A('2.987208791422')+2*d<A('2.987209')
    result=dict(sharp_jet_bound=str(bound),lower_waist_speed=str(mu),
        integer_jet_bound=str(B),rounded_lower_speed=str(mu0),chord_panels=tested,
        source_comparison_width=str(outer),exterior_material_width=str(L),
        core_material_width=str(core),core_world_half_height=str((mu0*core/2).lower()),
        focal_increase=str(foc),far_ratio_cost=str(far),position_change=str(d),
        tube=str(r),uniform_initial_diameter='2.987209')
    print('FINITE WIDTH FOR THE ACTUAL CYLINDER BY TWO MOMENTS',json.dumps(result),flush=True)
    (out/'true-two-moment-curvature-cutoff-and-certified-core-width.json').write_text(json.dumps(result,indent=2)+'\n')


def radial_factors(v,span,small,large,zone):
    y=v/span
    f,df,ddf,loss=cutoff_jet(v,small,large,zone)
    result=[]
    for k in range(6):
        plain=[y**k,k*y**(k-1)/span if k else A(0),
               k*(k-1)*y**(k-2)/span**2 if k>=2 else A(0)]
        if k>=2:
            mod=[f*plain[0],(k*f+df)*y**(k-1)/span,
                 (k*(k-1)*f+2*k*df+ddf)*y**(k-2)/span**2]
            delta=[loss*plain[0],(k*loss+df)*y**(k-1)/span,
                   (k*(k-1)*loss+2*k*df+ddf)*y**(k-2)/span**2]
        else:
            mod=plain
            delta=[A(0)]*3
        result.append((plain,mod,delta))
    return result


def angular_box(row,angle,h):
    return [[(s(angle),s.derivative()(angle)/h,s.derivative().derivative()(angle)/h**2)
             for s in row[6*j:6*j+6]] for j in range(3)]


def world_box(a,factors):
    fields=[[] for _ in range(8)]
    for j,rows in enumerate(a):
        f=[A(0) for _ in range(8)]
        for k,rr in enumerate(rows):
            base,mod,delta=factors[k]
            if j<2 and k==1:
                # Every horizontal radial velocity at the reflective equator vanishes exactly.
                continue
            m=mod if j<2 else base
            x,xt,xtt=rr
            for i,q in enumerate([m[0]*x,m[1]*x,m[0]*xt,m[2]*x,m[1]*xt,m[0]*xtt]):
                f[i]+=q
            if j<2 and k>=2:
                f[6]+=delta[1]*x
                f[7]+=delta[0]*xt
        for i,q in enumerate(f):
            fields[i].append(q)
    return fields


def merged(x,y):
    return [[a.union(b) for a,b in zip(u,v)] for u,v in zip(x,y)]


def checked_patch(fields,R,metric_limit):
    x,v,a,p,q,d,dv,da=fields
    if not v[2]>0:return 'height'
    n=src.cross(a,v)
    area=src.dot(n,n)
    if not area>0:return 'area'
    root=area.sqrt();nh=src.dot(n[:2],n[:2])
    if not root*src.dot(n[:2],x[:2])>R*nh:return 'positive horizontal flow'
    g=[src.dot(v,v),src.dot(v,a),src.dot(a,a)]
    b=[R*src.dot(n,jet) for jet in (p,q,d)]
    for sign in (-1,1):
        if not src.pos(*[root*t+sign*s for t,s in zip(g,b)]):return 'focal'
    oldv=[t-s for t,s in zip(v,dv)];olda=[t-s for t,s in zip(a,da)]
    og=[src.dot(oldv,oldv),src.dot(oldv,olda),src.dot(olda,olda)]
    dg=[2*src.dot(oldv,dv)+src.dot(dv,dv),
        src.dot(oldv,da)+src.dot(olda,dv)+src.dot(dv,da),
        2*src.dot(olda,da)+src.dot(da,da)]
    for sign in (-1,1):
        if not src.pos(*[metric_limit*t+sign*s for t,s in zip(og,dg)]):return 'metric change'
    return None


def cylinder_certificate(cfg0,root,out,cfg,V,K,n,scale,old):
    nt=cfg0['quadrant'];d=cfg0['angular_order']
    cfg.update(L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),k0=A(1),
               top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n),
               mesh=[A(str(k)) for k in cfg['knots']],h=src.pi/(4*nt))
    weights=Matrix(arc.cardinal_rows(cfg))
    coeff=[power_rows(src.bernstein(cfg,v[n:],K).tolist()[:18])*scale for v in V]
    az=[src.angles(A(0),v[:n],cfg['top'],2*nt,d,cfg['C'])[1] for v in V]
    small=A(cfg0['cylinder_core']);large=A(cfg0['cylinder_outer']);span=cfg['mesh'][1]
    assert 0<small<large<span
    ratio=(large/small).log();slices=cfg0['logarithmic_slices']
    bounds=[small]*(slices+1);bounds[-1]=large
    for i in range(1,slices):bounds[i]=small*(ratio*i/slices).exp()
    intervals=[(A(0).union(small),'core')]+[(a.union(b),'transition') for a,b in zip(bounds,bounds[1:])]
    factors=[radial_factors(v,span,small,large,name) for v,name in intervals]
    chord_radii=None
    if cfg0.get('actual_per_chord'):
        table=json.loads((root/'actual-continuous-mirror-calibrations.json').read_text())
        if [q['chord'] for q in table]!=list(range(len(cfg['breakpoints'])-1)):raise ValueError('different corrected time partition')
        chord_radii=[(A('.298721')*A(q['reach_loss_factor'])).upper() for q in table]
        assert max(chord_radii)<A('.298925')
    height_factor=radial_factors(small,span,small,large,'core')
    R=A(cfg0['local_original_radius']);eps=A(cfg0['local_relative_metric'])
    f=A(old['absolute_log_scale_bound']).upper().exp()
    radius0=A(cfg0['initial_diameter_budget'])/(2*f)
    stats={'passed':0,'failures':0,'maximum_angular_depth':0}
    failed=[];minimum_height=None
    for j in range(nt):
        base=[(c*m[j]).tolist() for c,m in zip(coeff,az)]
        raw=(weights*Matrix([[v for row in a for v in row] for a in base])).tolist()
        rows=[[Poly(x[k:k+d+1]) for k in range(0,len(x),d+1)] for x in raw]
        def cover(t,a,b,depth):
            nonlocal minimum_height
            angle=a.union(b)
            left=angular_box(rows[t],angle,cfg['h']);right=angular_box(rows[t+1],angle,cfg['h'])
            for k,F in enumerate(factors):
                w0=world_box(left,F);w1=world_box(right,F)
                required=chord_radii[t] if chord_radii is not None else R
                failure=checked_patch(merged(w0,w1),required,eps)
                def time_check(x,y,room):
                    verdict=checked_patch(merged(x,y),required,eps)
                    if not verdict or not room:return verdict
                    mid=[[(s+t)/2 for s,t in zip(a,b)] for a,b in zip(x,y)]
                    return time_check(x,mid,room-1) or time_check(mid,y,room-1)
                if failure and cfg0.get('time_depth',0):
                    failure=time_check(w0,w1,cfg0['time_depth'])
                if failure and cfg0.get('local_radial_depth',0):
                    vl,vh=intervals[k][0].lower(),intervals[k][0].upper()
                    zone=intervals[k][1]
                    def refine_radial(vl,vh,remaining):
                        sf=radial_factors(vl.union(vh),span,small,large,zone)
                        a0=world_box(left,sf);b0=world_box(right,sf)
                        res=time_check(a0,b0,cfg0.get('time_depth',0))
                        if not res or not remaining:return res
                        vm=(vl+vh)/2
                        return refine_radial(vl,vm,remaining-1) or refine_radial(vm,vh,remaining-1)
                    failure=refine_radial(vl,vh,cfg0['local_radial_depth'])
                if not failure and t==0 and not src.dot(w0[0],w0[0])<radius0**2:
                    failure='initial diameter'
                if failure:
                    if depth<cfg0['angle_depth']:
                        m=(a+b)/2
                        cover(t,a,m,depth+1)
                        cover(t,m,b,depth+1)
                    else:
                        stats['failures']+=1
                        if len(failed)<20:
                            am=(a+b)/2;vr=intervals[k][0].mid()
                            fact=radial_factors(vr,span,small,large,intervals[k][1])
                            a0=world_box(angular_box(rows[t],am,cfg['h']),fact)
                            b0=world_box(angular_box(rows[t+1],am,cfg['h']),fact)
                            sample=[[(v+w)/2 for v,w in zip(Aa,Bb)] for Aa,Bb in zip(a0,b0)]
                            point_verdict=checked_patch(sample,required,eps)
                            x,v,Aa,pp,qq,dd,dv,da=sample
                            nn=src.cross(Aa,v);area2=src.dot(nn,nn)
                            G=[src.dot(v,v),src.dot(v,Aa),src.dot(Aa,Aa)]
                            B=[-src.dot(nn,f)/area2.sqrt() for f in (pp,qq,dd)]
                            tr=(G[0]*B[2]+G[2]*B[0]-2*G[1]*B[1])/area2
                            det=(B[0]*B[2]-B[1]**2)/area2
                            discr=tr**2-4*det
                            peak=((abs(tr)+discr.sqrt())/2*required if discr>0 else A(0))
                            failed.append([j,t,k,str(a),str(b),failure,point_verdict,str(peak)])
                    return
            z=min(world_box(left,height_factor)[0][2].lower(),world_box(right,height_factor)[0][2].lower())/f
            minimum_height=z if minimum_height is None else min(z,minimum_height)
            stats['passed']+=len(factors)
            stats['maximum_angular_depth']=max(stats['maximum_angular_depth'],depth)
        for t in range(len(rows)-1):
            cover(t,A(-1),A(1),0)
            if stats['failures']>=cfg0['stop_after']:break
        if stats['failures']>=cfg0['stop_after']:break
    complete=(stats['failures']==0 and minimum_height is not None and minimum_height>0)
    report=dict(complete=bool(complete),stats=stats,first_remaining=failed,
                tested_angles=j+1,material_core=str(small),outer_span=str(large),
                complete_height_lower=str(minimum_height) if complete else None,
                geometric_radius=str(R),local_relative_metric=str(eps),initial_diameter_budget=str(2*f*radius0))
    print('ACTUAL CHANGED FLAT CYLINDER',json.dumps(report),flush=True)
    (out/'complete-literal-cylinder-and-compact-join.json').write_text(json.dumps(report,indent=2)+'\n')


def reference_clock_bounds(cfg0,root,out,cfg,V,K,n,scale):
    """Enclose the angular derivative and correlation of this one fixed full middle metric."""
    nt=cfg0['quadrant'];degree=cfg0['angular_order']
    cfg.update(L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),k0=A(1),
               top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n),
               mesh=[A(str(k)) for k in cfg['knots']],h=src.pi/(4*nt))
    # A common fixed world scale has no effect on either dimensionless price.
    coeff=[src.bernstein(cfg,v[n:],K) for v in V]
    angles=[src.angles(A(0),v[:n],cfg['top'],2*nt,degree,cfg['C'])[1] for v in V]
    m=9
    mix=A(str(cfg['fraction']))
    weights=[mix/(2*m)*(A(1)/2 if i in (0,2*m) else 1)+(1-mix if i==m else 0) for i in range(2*m+1)]
    assert len(V)==len(weights)
    maxc=A(0);maxP=A(0);seen=0;remain=[];last=len(cfg['mesh'])-2
    for j in range(nt):
        pos=[(B*A0[j]).tolist() for B,A0 in zip(coeff,angles)]
        for k,(lo,hi) in enumerate(zip(cfg['mesh'],cfg['mesh'][1:])):
            fields=[]
            for row in pos:
                axes=[]
                for axis in range(3):
                    start=18*k+6*axis
                    p=[Poly(x) for x in row[start:start+6]]
                    U=src.grad(p,hi-lo)
                    Va=[x.derivative()*(1/cfg['h']) for x in p]
                    if k==last:
                        Va=src.down(Va,hi-lo)
                    dU=[x.derivative()*(1/cfg['h']) for x in U]
                    dV=[x.derivative()*(1/cfg['h']) for x in Va]
                    axes.append([U,Va,dU,dV])
                fields.append(axes)
            if cfg0.get('correlated_reference'):
                Wpolys=[]
                for weight,pose in zip(weights,fields):
                    uu,vv,ux,vx=[[axis[jj] for axis in pose] for jj in range(4)]
                    terms=[src.dots(uu,uu),src.dots(uu,vv),src.dots(vv,vv),
                           [2*f for f in src.dots(uu,ux)],src.zipadd(src.dots(ux,vv),src.dots(uu,vx)),
                           [2*f for f in src.dots(vv,vx)]]
                    if not Wpolys:Wpolys=[[s*weight for s in rr] for rr in terms]
                    else:Wpolys=[src.zipadd(rr,[s*weight for s in yy]) for rr,yy in zip(Wpolys,terms)]
                def assess_true(H,depth,final):
                    nonlocal maxc,maxP,seen
                    a,b,c,d,e,f=[src.hull(row) for row in H]
                    if a>0 and c>0:
                        cor=(abs(b).upper()/(a.lower()*c.lower()).sqrt()).upper()
                        if cor<1:
                            lo=A(0);up=A(cfg0['reference_log_slope'])
                            def good(p):
                                return all(src.pos(p*a+sign*d,p*b+sign*e,p*c+sign*f) for sign in (1,-1))
                            if final:
                                while not good(up) and up<A(1e4):up*=2
                            if good(up) and (cor<A(cfg0['reference_corr']) or final):
                                for _ in range(10):
                                    mid=(lo+up)/2
                                    if good(mid):up=mid
                                    else:lo=mid
                                maxc=max(maxc,cor);maxP=max(maxP,up);seen+=1
                                return True
                    if depth>=cfg0['reference_radial_depth']:return False
                    ab=[src.split(row) for row in H]
                    return assess_true([a for a,b in ab],depth+1,final) and assess_true([b for a,b in ab],depth+1,final)
                def cover_true(a,b,depth):
                    angular=a.union(b)
                    H=[[s(angular) for s in row] for row in Wpolys]
                    final=depth>=cfg0['reference_angular_depth']
                    if assess_true(H,0,final):return
                    if final:remain.append([j,k,str(a),str(b)]);return
                    mid=(a+b)/2
                    cover_true(a,mid,depth+1);cover_true(mid,b,depth+1)
                cover_true(A(-1),A(1),0)
                if len(remain)>=cfg0['stop_after']:break
                continue
            def assess(data,depth):
                nonlocal maxc,maxP,seen
                G=[A(0) for _ in range(6)]
                for W,pose in zip(weights,data):
                    U,Vv,dU,dV=[[src.hull(axis[bit]) for axis in pose] for bit in range(4)]
                    t=[src.dot(U,U),src.dot(U,Vv),src.dot(Vv,Vv),2*src.dot(U,dU),
                       src.dot(dU,Vv)+src.dot(U,dV),2*src.dot(Vv,dV)]
                    for i,s in enumerate(t):G[i]+=W*s
                a,b,c,ax,bx,cx=G
                if a>0 and c>0:
                    z=(a.lower()*c.lower()).sqrt()
                    cor=(abs(b).upper()/z).upper()
                    if cor<1:
                        P=((max(abs(ax).upper()/a.lower(),abs(cx).upper()/c.lower())+abs(bx).upper()/z)/(1-cor)).upper()
                        if cor<A(cfg0['reference_corr']) and P<A(cfg0['reference_log_slope']):
                            maxc=max(maxc,cor);maxP=max(maxP,P);seen+=1
                            return True
                if depth>=cfg0['reference_radial_depth']:return False
                children=[[[[[] for field in axis] for axis in pose] for pose in data] for branch in (0,1)]
                for t,pose in enumerate(data):
                    for i,axis in enumerate(pose):
                        for b,band in enumerate(axis):
                            left,right=src.split(band)
                            children[0][t][i][b]=left;children[1][t][i][b]=right
                return assess(children[0],depth+1) and assess(children[1],depth+1)
            def cover(a,b,depth):
                box=a.union(b)
                projected=[[[[s(box) for s in row] for row in axis] for axis in pose] for pose in fields]
                if assess(projected,0):return
                if depth>=cfg0['reference_angular_depth']:
                    remain.append([j,k,str(a),str(b)]);return
                mid=(a+b)/2
                cover(a,mid,depth+1);cover(mid,b,depth+1)
            cover(A(-1),A(1),0)
            if len(remain)>=cfg0['stop_after']:break
        if len(remain)>=cfg0['stop_after']:break
    good=not remain
    report=dict(complete=good,positive_rectangles=seen,remaining=remain[:20],tested_angles=j+1)
    if good:
        D=A('.000813')*((1+maxc)/(1-maxc)).sqrt();eta=A('.001622158')
        report.update(c=str(maxc),P=str(maxP),normalized_derivative=str(D),
                      global_lower=str(((1-eta)*(-A('.000639')*maxP).exp()*(1-D)**2).lower()),
                      global_upper=str(((1+eta)*(A('.000639')*maxP).exp()*(1+D)**2).upper()))
    print('ACTUAL FULL REFERENCE FOR ONE COMMON CYLINDRICAL CLOCK',json.dumps(report),flush=True)
    (out/'global-reference-prices-for-the-exact-cylindrical-clock.json').write_text(json.dumps(report,indent=2)+'\n')


def trig_jets(v,shared,fmax,C,fft_count,num_angle):
    """Numerical periodic reconstruction; the endpoint and basin data use separate finer grids."""
    # Use the smallest fine grid above the requested resolution containing the entire angular test net.
    multiple=4*num_angle
    fft_count=multiple*((fft_count+multiple-1)//multiple)
    k=np.fft.fftfreq(fft_count,1/fft_count)
    a=np.arange(fft_count)*(2*np.pi/fft_count)
    alpha=a.copy();turn=np.ones_like(a)
    for j,w in enumerate(v,1):
        alpha+=w*np.sin(2*j*a)/(2*j);turn+=w*np.cos(2*j*a)
    if np.min(turn)<=0:raise ValueError('nonpositive waist turning')
    nx=np.cos(alpha);ny=np.sin(alpha)
    turnK=sum(q*np.cos(4*j*a) for j,q in enumerate(shared))
    tangent=np.stack([-C*ny,C*nx]);velocity=np.fft.fft(tangent,axis=1)
    position=velocity.copy();position[:,0]=0
    position[:,1:]/=1j*k[None,1:];curve=np.fft.ifft(position,axis=1).real
    values=[*curve,C*turnK*nx/turn,C*turnK*ny/turn,np.ones_like(a)]
    for m in range(1,fmax+1):values.extend([np.cos(m*a),np.sin(m*a)])
    fourier=np.fft.fft(np.array(values),axis=1)
    idx=np.arange(num_angle+1)*(fft_count//(4*num_angle))
    return np.stack([np.fft.ifft(fourier*(1j*k[None,:])**der,axis=1).real[:,idx] for der in range(4)])


def donor_jet(v,a):
    def bump(x,c,w):
        t=(x-c)/w;z=np.maximum(0,1-t*t)
        return z**4,-8*t*z**3/w,(-8*z**3+48*t*t*z**2)/w**2
    fields=[];meta=[]
    for vc,vw in ((.22,.18),(.54,.23),(.80,.14)):
        u,du,ddu=bump(v[:,None],vc,vw)
        for ac,aw in ((np.pi/8,.295),(3*np.pi/8,.295)):
            t,dt,ddt=bump(a[None,:],ac,aw)
            f=[u*t,du*t,u*dt,ddu*t,du*dt,u*ddt]
            for axis in ('horizontal','vertical'):
                if axis=='vertical':
                    W=np.zeros((len(a),3));W[:,2]=1;Wa=np.zeros_like(W);Waa=Wa
                else:
                    W=np.column_stack([np.cos(a),np.sin(a),np.zeros_like(a)])
                    Wa=np.column_stack([-np.sin(a),np.cos(a),np.zeros_like(a)])
                    Waa=-W
                g=np.stack([x[:,:,None]*W[None,:,:] for x in f])
                g[2]+=f[0][:,:,None]*Wa;g[4]+=f[1][:,:,None]*Wa
                g[5]+=2*f[2][:,:,None]*Wa+f[0][:,:,None]*Waa
                fields.append(g);meta.append([vc,vw,ac,aw,axis])
    return np.stack(fields),meta


def sampled_area_model(cfg,V,K,n,scale,shared,control,nrad,nang):
    from math import comb
    nodes,gw=np.polynomial.legendre.leggauss(nrad)
    nodes=(nodes+1)/2;gw=gw/2
    def B(deg):
        return np.array([[comb(deg,k)*x**k*(1-x)**(deg-k) for k in range(deg+1)] for x in nodes])
    basis=[B(5),B(4),B(3),B(2)]
    mesh=np.array([float(v) for v in cfg['mesh']]);sp=np.diff(mesh)
    v=(mesh[:-1,None]+sp[:,None]*nodes[None,:]).ravel()
    rv=(sp[:,None]*gw[None,:]).ravel()
    a=np.arange(nang+1)*np.pi/(2*nang)
    wa=np.full(len(a),np.pi/(2*nang));wa[[0,-1]]*=.5
    ang=cfg['top']
    allposes=[];waists=[]
    for pose in V:
        harmonic=trig_jets(np.array([float(x) for x in pose[:n]]),shared,ang,
                           float(cfg['C']),control['fft_count'],nang)
        coeff=np.array(src.bernstein(cfg,pose[n:],K).tolist(),dtype=float).reshape(len(sp),3,6,-1)*float(scale)
        fields=[]
        radial=[coeff,5*np.diff(coeff,axis=2)/sp[:,None,None,None],
                20*np.diff(coeff,n=2,axis=2)/sp[:,None,None,None]**2,
                60*np.diff(coeff,n=3,axis=2)/sp[:,None,None,None]**3]
        orders=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        if control.get('normal_moments'):orders.extend([(3,0),(2,1),(1,2),(0,3)])
        for vd,ad in orders:
            controls=np.einsum('kicm,ma->kica',radial[vd],harmonic[ad],optimize=True)
            z=np.einsum('qc,kica->kqai',basis[vd],controls,optimize=True)
            fields.append(z.reshape(len(v),len(a),3))
        waist=np.einsum('im,ma->ai',coeff[0,:,0,:],harmonic[1])
        allposes.append(np.stack(fields));waists.append(waist)
    fields,meta=donor_jet(v,a)
    return dict(vcoords=v,angles=a,data=np.stack(allposes),waists=np.stack(waists),rv=rv,wa=wa,
                area_weights=8*rv[:,None]*wa[None,:],donors=fields,meta=meta)


def actual_calibration(J,T,rv,wa,targets):
    curves=[J[1,:,0],J[1,:,-1],T];quadratures=[rv,rv,wa]
    x=np.zeros(3)
    for _ in range(8):
        vals=[];jac=[]
        for V,q in zip(curves,quadratures):
            p=(V*np.exp(x))**2
            speed=np.sqrt(np.sum(p,axis=1));vals.append(np.dot(q,speed))
            jac.append(np.sum((q/speed)[:,None]*p,axis=0))
        residual=np.array(vals)-targets
        if np.max(abs(residual))<=2e-14:break
        x-=np.linalg.solve(jac,residual)
    if np.max(abs(residual))>1e-11:raise ValueError('three-arc solve')
    return J*np.exp(x),x


def integral_rows(jets,model,gradient=True):
    dot=lambda a,b:np.sum(a*b,axis=-1)
    x,v,a,p,q,d=jets
    n=np.cross(a,v);area=np.sqrt(dot(n,n));normal=n/area[:,:,None]
    g=dot(v,v);h=dot(v,a);j=dot(a,a)
    b=-dot(normal,p);m=-dot(normal,q);e=-dot(normal,d)
    twoH=(b*j+e*g-2*m*h)/area**2;K=(b*e-m*m)/area**2
    measure=area*model['area_weights']
    vals=np.array([np.sum(measure),.5*np.sum(twoH*measure)])
    cf=np.sqrt(np.maximum(0,(twoH/2)**2-K))
    world=np.sqrt(dot(x,x))
    support=dot(x[:,:,:2],normal[:,:,:2])-.298721*dot(normal[:,:,:2],normal[:,:,:2])
    geom=[float(np.max(abs(twoH/2)+cf)),float(np.max(world)),float(np.min(v[:,:,2])),float(np.min(support))]
    if 'reference_tensor' in model:
        aa,ab,bb=model['reference_tensor']
        det=aa*bb-ab*ab;tr=(bb*g+aa*j-2*ab*h)/det
        delta=tr*tr-4*area**2/det
        disc=np.sqrt(np.maximum(delta,0))
        geom.extend([float(np.min((tr-disc)/2)),float(np.max((tr+disc)/2))])
    if not gradient:return vals,None,geom
    F=dot(model['donors'][:,0],normal[None,:,:,:])
    return vals,np.stack([np.sum(F*z[None,:,:],axis=(1,2)) for z in (measure*twoH,measure*K)]),geom



def true_normal_controls(J,model):
    dot=lambda x,y:np.sum(x*y,axis=-1)
    x,v,a,p,q,d,vvv,vva,vaa,aaa=J
    C=np.cross(a,v);length=np.sqrt(dot(C,C));N=C/length[:,:,None]
    Cv=np.cross(q,v)+np.cross(a,p);Ca=np.cross(d,v)+np.cross(a,q)
    def first(D):return (D-N*dot(N,D)[:,:,None])/length[:,:,None]
    Nv=first(Cv);Na=first(Ca)
    def second(DD,I,H,Ni,Nh):
        return first(DD)-(dot(N,I)[:,:,None]*Nh+dot(N,H)[:,:,None]*Ni)/length[:,:,None]-N*dot(Ni,Nh)[:,:,None]
    Nvv=second(np.cross(vva,v)+2*np.cross(q,p)+np.cross(a,vvv),Cv,Cv,Nv,Nv)
    Nva=second(np.cross(vaa,v)+np.cross(d,p)+np.cross(a,vva),Cv,Ca,Nv,Na)
    Naa=second(np.cross(aaa,v)+2*np.cross(d,q)+np.cross(a,vaa),Ca,Ca,Na,Na)
    def bump(x,c,w):
        u=(x-c)/w;z=np.maximum(0,1-u*u)
        return z**4,-8*u*z**3/w,(-8*z**3+48*u*u*z**2)/w**2
    fields=[];meta=[]
    for vc,vw in ((.22,.18),(.54,.23),(.80,.14),(.50,.48),(.34,.32),(.68,.29)):
        u,du,ddu=bump(model['vcoords'][:,None],vc,vw)
        for ac,aw in ((np.pi/8,.295),(3*np.pi/8,.295),(np.pi/4,.73)):
            w,dw,ddw=bump(model['angles'][None,:],ac,aw)
            b,bu,ba,buu,bua,baa=[t[:,:,None] for t in (u*w,du*w,u*dw,ddu*w,du*dw,u*ddw)]
            fields.append(np.stack([b*N,bu*N+b*Nv,ba*N+b*Na,
                buu*N+2*bu*Nv+b*Nvv,bua*N+bu*Na+ba*Nv+b*Nva,baa*N+2*ba*Na+b*Naa]))
            meta.append([vc,vw,ac,aw])
    return np.stack(fields),meta


def weighted_metric_step(Y,model,response,residual):
    dot=lambda x,y:np.sum(x*y,axis=-1)
    dv,da=Y[1:3];V=model['donors'][:,1];W=model['donors'][:,2]
    aa,ab,bb=model['reference_tensor']
    ch=ab/np.sqrt(aa);cz=np.sqrt(bb-ch*ch)
    def whiten(a,b,c):
        a=a/aa;b=(b/np.sqrt(aa)-ch*a)/cz;c=(c-2*ch*cz*b-ch*ch*a)/(cz*cz)
        return np.stack([a,np.sqrt(2)*b,c],axis=-3)
    E=whiten(dot(dv,dv)-aa,dot(dv,da)-ab,dot(da,da)-bb)
    T=whiten(2*dot(dv,V),dot(dv,W)+dot(da,V),2*dot(da,W))
    size=np.sqrt(np.sum(E**2,axis=0))
    # Increased weights on the current genuine tensor contacts.
    level=max(np.quantile(size,.94),.00015)
    weight=np.sqrt(model['area_weights']*np.sqrt(aa*bb-ab*ab)*(1+np.minimum(25,(size/level)**4)))
    B=(T*weight).reshape(len(V),-1);d=(E*weight).ravel()
    P=B@B.T
    # Mixed independent broad supports occasionally correlate. Scale the ridge by their mean energy.
    P+=np.eye(len(P))*max(1e-11,2e-6*np.trace(P)/len(P))
    K=np.block([[P,response.T],[response,np.zeros((2,2))]])
    answer=np.linalg.solve(K,np.r_[-B@d,-residual])
    return answer[:len(P)]

def mixed_shape_controls(jets,model):
    normal,meta=true_normal_controls(jets,model)
    x,v,a,p,q,d,vvv,vva,vaa,aaa=jets
    def bump(t,c,h):
        u=(t-c)/h;z=np.maximum(0,1-u*u)
        return z**4,-8*u*z**3/h,(-8*z**3+48*u*u*z*z)/(h*h)
    result=[];labels=[]
    for k,(vc,vw,ac,aw) in enumerate(meta):
        f,fv,fvv=bump(model['vcoords'][:,None],vc,vw)
        g,ga,gaa=bump(model['angles'][None,:],ac,aw)
        F,Fv,Fa,Fvv,Fva,Faa=[s[:,:,None] for s in (f*g,fv*g,f*ga,fvv*g,fv*ga,f*gaa)]
        result.append(normal[k]);labels.append([vc,vw,ac,aw,'normal'])
        for role,(U,Uv,Ua,Uvv,Uva,Uaa) in [
                ('meridional',(v,p,q,vvv,vva,vaa)),
                ('angular',(a,q,d,vva,vaa,aaa))]:
            result.append(np.stack([F*U,Fv*U+F*Uv,Fa*U+F*Ua,Fvv*U+2*Fv*Uv+F*Uvv,
                       Fva*U+Fv*Ua+Fa*Uv+F*Uva,Faa*U+2*Fa*Ua+F*Uaa]))
            labels.append([vc,vw,ac,aw,role])
    return np.stack(result),labels


def mixed_diagonal_changes(jets,model):
    # Exact derivatives of the two finite quadratures, including their discrete boundary terms.
    dot=lambda x,y:np.sum(x*y,axis=-1)
    x,v,a,p,q,d=jets
    C=np.cross(a,v);density=np.sqrt(dot(C,C));N=C/density[:,:,None]
    g=dot(v,v);h=dot(v,a);j=dot(a,a);inverse=1/density**2
    iv=j*inverse;im=-h*inverse;ia=g*inverse
    l=-dot(N,p);m=-dot(N,q);n=-dot(N,d)
    tr=iv*l+2*im*m+ia*n
    at=iv*iv*l+2*iv*im*m+im*im*n
    bt=iv*im*l+(iv*ia+im*im)*m+im*ia*n
    ct=im*im*l+2*im*ia*m+ia*ia*n
    Dv=iv[:,:,None]*v+im[:,:,None]*a
    Da=im[:,:,None]*v+ia[:,:,None]*a
    Lap=iv[:,:,None]*p+2*im[:,:,None]*q+ia[:,:,None]*d
    coeffv=dot(Dv,Lap)[:,:,None]*N-2*(at[:,:,None]*v+bt[:,:,None]*a)+tr[:,:,None]*Dv
    coeffa=dot(Da,Lap)[:,:,None]*N-2*(bt[:,:,None]*v+ct[:,:,None]*a)+tr[:,:,None]*Da
    measure=density*model['area_weights']
    out=[]
    for U in model['donors']:
        av=np.sum((dot(Dv,U[1])+dot(Da,U[2]))*measure)
        mv=np.sum((dot(coeffv,U[1])+dot(coeffa,U[2])-iv*dot(N,U[3])
                   -2*im*dot(N,U[4])-ia*dot(N,U[5]))*measure)/2
        out.append([av,mv])
    return np.asarray(out).T


def joint_contact_step(jets,model,errors,jac,c,options):
    from scipy.optimize import linprog
    dot=lambda x,y:np.sum(x*y,axis=-1)
    aa,ab,bb=model['reference_tensor'];first=np.sqrt(aa);ch=ab/first;last=np.sqrt(bb-ch*ch)
    v=jets[1]/first[:,:,None];a=(jets[2]-ch[:,:,None]*v)/last[:,:,None]
    g=dot(v,v);h=dot(v,a);j=dot(a,a)
    alpha=.5*np.arctan2(2*h,g-j);sn=np.sin(alpha);cs=np.cos(alpha)
    donors=model['donors'];size=options['step_scale'];tol=options['objective_normalization']
    rows=[];rhs=[]
    def constraints(direction1,direction2,sign):
        direction=direction1[:,:,None]*v+direction2[:,:,None]*a
        violation=sign*(dot(direction,direction)-1)
        best=np.argpartition(violation.ravel(),-30)[-30:]
        locations=set(zip(*np.unravel_index(best,violation.shape)))
        for ib in np.array_split(np.arange(len(v)),6):
            for jb in np.array_split(np.arange(v.shape[1]),6):
                z=violation[np.ix_(ib,jb)];ii,jj=np.unravel_index(np.argmax(z),z.shape)
                locations.add((ib[ii],jb[jj]))
        ix,iy=np.array(sorted(locations)).T
        f=direction1[ix,iy]/first[ix,iy]-direction2[ix,iy]*ch[ix,iy]/(last[ix,iy]*first[ix,iy])
        t=direction2[ix,iy]/last[ix,iy]
        deriv=2*dot(direction[ix,iy],donors[:,1,ix,iy]*f[None,:,None]+donors[:,2,ix,iy]*t[None,:,None])
        rows.extend(sign*size*deriv.T/tol[0]);rhs.extend(-violation[ix,iy]/tol[0])
    constraints(cs,sn,1);constraints(-sn,cs,-1)
    fixed=options.get('constrained_moment_archive')
    if not fixed:
        for s in (-1,1):
            rows.extend(s*size*jac/np.asarray(tol[1:])[:,None]);rhs.extend(-s*errors/np.asarray(tol[1:]))
    rows=np.asarray(rows);n=len(c);m=len(rows)
    # The last variable penalizes a large change in one coefficient.
    lp=np.zeros((m+2*n,n+2));lp[:m,:n]=rows;lp[:m,n]=-1
    lp[m:m+n,:n]=np.eye(n);lp[m+n:,:n]=-np.eye(n);lp[m:,n+1]=-1
    maximum=options['maximum_world_coefficient'];limits=options['trust_units']
    bounds=[(max(-limits,(-maximum-x)/size),min(limits,(maximum-x)/size)) for x in c]+[(0,None),(0,None)]
    z=linprog(np.r_[np.zeros(n),1,.012],A_ub=lp,b_ub=np.r_[rhs,np.zeros(2*n)],
              A_eq=np.pad(jac*size/1e-5,((0,0),(0,2))) if fixed else None,
              b_eq=-errors/1e-5 if fixed else None,bounds=bounds,method='highs')
    if not z.success:return np.zeros(n)
    return size*z.x[:n]


def joint_movie(options,cfg,V,K,n,scale,report,weights,shared,parent=None):
    cfg.update(L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),k0=A(1),
       top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n),mesh=[A(str(q)) for q in cfg['knots']])
    Q=np.asarray(weights.tolist(),dtype=float)
    targets=np.array([2.286170309431882,2.286170309431882,1.5932973804618084])
    saved_times=[];coeffs=[];unit=np.array(options['objective_normalization'])
    for level,(ng,na) in enumerate(options['moment_quadratures']):
        model=sampled_area_model(cfg,V,K,n,scale,shared,options,ng,na)
        T=np.einsum('ij,jab->iab',Q,model['waists']);mu=float(cfg['fraction']);m=(len(V)-1)//2
        w=np.full(len(V),mu/(2*m));w[[0,-1]]*=.5;w[m]+=1-mu
        dv=model['data'][:,1];da=model['data'][:,2]
        model['reference_tensor']=[np.tensordot(w,np.sum(U*W,axis=-1),axes=(0,0))
                                   for U,W in ((dv,dv),(dv,da),(da,da))]
        del dv,da
        P=(Q@model['data'].reshape(len(V),-1)).reshape((len(Q),)+model['data'].shape[1:])
        del model['data']
        def at(t,h):return actual_calibration((1-h)*P[t]+h*P[t+1],(1-h)*T[t]+h*T[t+1],
                                     model['rv'],model['wa'],targets)[0]
        first=at(0,0);target=integral_rows(first[:6],model,False)[0];before=[];after=[]
        time=[];accepted=[];chosen=[];half=len(Q)-1;depth=options['moment_steps_per_chord']*(2 if level else 1)
        peak=lambda V,G:max(max(1-G[4],G[5]-1)/unit[0],*list(abs(V/target-1)/unit[1:]))
        original_controls=[];constrained=parent is not None
        if constrained:
            # Use the physical mean and area as equality constraints on the working grid.
            peak=lambda values,geometry:max(1-geometry[4],geometry[5]-1)/unit[0]
        checkdiff=None
        for i in range(half):
            for k in range(depth+int(i==half-1)):
                h=k/depth;stamp=i+h;J=at(i,h)
                model['donors'],model['meta']=mixed_shape_controls(J,model);F=J[:6]
                initial=np.zeros(len(model['donors']))
                if constrained:
                    initial[::3]=chord_interpolant(parent[0],parent[1],i,h)
                def project_moments(z):
                    Y=F+np.tensordot(z,model['donors'],axes=(0,0))
                    val,_,geom=integral_rows(Y,model,False)
                    if not constrained:return z,val,geom
                    normal=model['donors'][::3]
                    for attempt in range(4):
                        residual=val/target-1
                        if max(abs(residual))<=8e-12:break
                        rows=mixed_diagonal_changes(Y,dict(model,donors=normal))/target[:,None]
                        if stamp==half:
                            rows=rows.reshape(2,6,3)
                            rows=((rows+rows[:,:,[1,0,2]])/2).reshape(2,18)
                        correction=rows.T@np.linalg.solve(rows@rows.T,-residual)
                        z=z.copy()
                        z[::3]+=correction
                        Y=Y+np.tensordot(correction,normal,axes=(0,0))
                        val,_,geom=integral_rows(Y,model,False)
                    if max(abs(val/target-1))>1e-9:
                        raise ArithmeticError(('physical moment retraction',stamp,(val/target-1).tolist()))
                    return z,val,geom
                c=initial.copy()
                if constrained and not level:c,v,g=project_moments(c)
                else:v,_,g=integral_rows(F+np.tensordot(c,model['donors'],axes=(0,0)),model,False)
                before.append([*v,*g]);steps=0;original_controls.append(initial.tolist())
                if level:
                    c+=chord_interpolant(np.array(saved_times),np.array(coeffs),i,h) if constrained else np.array([np.interp(stamp,saved_times,z) for z in np.asarray(coeffs).T])
                else:
                    for it in range(options['physical_steps'] if stamp else 0):
                        Y=F+np.tensordot(c,model['donors'],axes=(0,0));jac=mixed_diagonal_changes(Y,model)
                        if checkdiff is None:
                            z=np.sin(np.arange(1,len(c)+1));z/=np.linalg.norm(z);U=np.tensordot(z,model['donors'],axes=(0,0))
                            ep=1e-6
                            vp=integral_rows(Y+ep*U,model,False)[0];vm=integral_rows(Y-ep*U,model,False)[0]
                            checkdiff=float(np.max(abs((vp-vm)/(2*ep)-jac@z)/target))
                        dc=joint_contact_step(Y,model,v/target-1,jac/target[:,None],c,options)
                        best=peak(v,g)
                        for frac in (1,.5,.25,.125,.0625):
                            z=c+frac*dc
                            if stamp==half:
                                z=z.reshape(6,3,3);z=((z+z[:,[1,0,2]]*np.array([1,1,-1]))/2).ravel()
                            z,nw,gg=project_moments(z)
                            if (.298721*gg[0]<1 and min(gg[2:4])>0 and peak(nw,gg)<best-1e-9
                                and (not constrained or gg[4]>=g[4]-1e-9 and gg[5]<=g[5]+1e-9)):
                                c=z;v=nw;g=gg;steps+=1;break
                        else:break
                changed=F+np.tensordot(c,model['donors'],axes=(0,0))
                v,_,g=integral_rows(changed,model,False)
                after.append([*v,*g]);time.append(stamp);chosen.append(c.tolist());accepted.append(steps)
        if not level:
            saved_times=time;coeffs=(np.array(chosen)-np.array(original_controls)).tolist()
        def prices(rows):
            a=np.asarray(rows)
            return dict(moment=np.max(abs(a[:,:2]/target-1),axis=0).tolist(),
                        focal=.298721*max(a[:,2]),support=min(a[:,5]),height=min(a[:,4]),
                        low=min(a[:,6]),high=max(a[:,7]),objective=max(peak(z[:2],z[2:]) for z in a))
        result=dict(level=level,material=[ng,na],clocks=len(time),steps=sum(accepted),
                    maximum_coefficient=float(np.max(np.abs(chosen))),finite_jacobian_error=checkdiff,
                    target=target.tolist(),before=prices(before),after=prices(after))
        (report/f'actual-joint-full-tensor-and-moment-correction-{level}.json').write_text(json.dumps(result,indent=2)+'\n')
        np.savez_compressed(report/f'joint-normal-and-tangent-physical-controls-{level}.npz',
                            chord=time,coefficients=chosen,original=before,changed=after)
        print('ACTUAL JOINT FULL GRAM AND TWO MOMENTS',json.dumps(result),flush=True)


def chord_interpolant(times,coefficients,index,h):
    """Interpolate one physical chord without drawing time derivatives across its ends."""
    take=(times>=index)&(times<=index+1)
    nodes=times[take]-index;co=coefficients[take]
    if len(nodes)<2 or nodes[0]!=0 or nodes[-1]!=1:
        raise ValueError('incomplete physical chord knots')
    answer=np.zeros(co.shape[1])
    for k,x in enumerate(nodes):
        w=1.
        for j,y in enumerate(nodes):
            if k!=j:w*=((h-y)/(x-y))
        answer+=w*co[k]
    return answer


def coupled_mirror_moments(options,cfg,V,K,n,scale,report,weights,shared):
    from scipy.optimize import linprog,root
    from math import pi
    cfg.update(L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),k0=A(1),
        top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n),mesh=[A(str(k)) for k in cfg['knots']])
    Q=np.asarray(weights.tolist(),dtype=float);half=len(Q)-1
    ng,na=options['coupled_quadrature'];model=sampled_area_model(cfg,V,K,n,scale,shared,options,ng,na)
    T=np.einsum('ij,jab->iab',Q,model['waists']);P=(Q@model['data'].reshape(len(V),-1)).reshape((len(Q),)+model['data'].shape[1:])
    del model['data'],model['donors']
    targets=np.array([2.286170309431882,2.286170309431882,1.5932973804618084]);per=4*targets
    E=4*(np.ones((3,3))-np.eye(3));stamps=np.linspace(0,half,half*options['clocks_per_chord']+1)
    def actual(stamp):
        i=min(half-1,int(stamp));b=stamp-i
        Ft,x=actual_calibration((1-b)*P[i]+b*P[i+1],(1-b)*T[i]+b*T[i+1],model['rv'],model['wa'],targets)
        # Rows below are in order x=0, y=0, z=0.
        curves=[Ft[1,:,-1],Ft[1,:,0],((1-b)*T[i]+b*T[i+1])*np.exp(x)]
        q=[4*model['rv'],4*model['rv'],4*model['wa']]
        return parallel_data(Ft[:6],model),[(U,w) for U,w in zip(curves,q)]
    def evaluate(W,data,z):
        D=np.exp(z);prod=np.prod(D);N=W['N'];J=W['J'];A=W['dA']
        length=np.array([np.sum(w*np.sqrt(np.sum((U*D)**2,axis=-1))) for U,w in data])
        L=np.sqrt(np.sum((N/D)**2,axis=-1))
        v=J[1]*D;a=J[2]*D;g=np.sum(v*v,axis=-1);h=np.sum(v*a,axis=-1);j=np.sum(a*a,axis=-1)
        l,m,n=W['b']
        # No absolute values or complex conjugates: the smooth positive real branch permits complex-step.
        return length,np.array([prod*np.sum(A*L),prod*np.sum(A*(j*l-2*h*m+g*n)/(g*j-h*h))/2])
    eye=np.eye(3);part=[];null=[];stretch=[];sv=[];vals=[]
    for stamp in stamps:
        W,data=actual(stamp);pp,am=evaluate(W,data,np.zeros(3));vals.append(am)
        deriv=[evaluate(W,data,1e-20j*e) for e in eye]
        JJ=np.column_stack([np.imag(z[0])/1e-20 for z in deriv])
        Jm=np.column_stack([np.imag(z[1])/1e-20 for z in deriv])
        G=-np.linalg.solve(JJ,E)
        H=np.stack([2*pp,np.full(3,2*pi)])+Jm@G
        U,s,Vh=np.linalg.svd(H,full_matrices=True)
        sv.append(s[-1]);part.append(np.linalg.lstsq(H,vals[0]-am,rcond=1e-12)[0]*1000)
        nv=Vh[-1]
        if null and np.dot(null[-1],nv)<0:nv=-nv
        null.append(nv);stretch.append(G)
    part=np.asarray(part);null=np.asarray(null);ng=len(stamps)
    # Variables are a common initial horizontal/vertical width, one free null coordinate per
    # active clock, and the loss in 2 min log D - max log D, in milliunits.
    rows=[];rhs=[];Vn=ng+3;C0=np.array([[1.,0.],[1.,0.],[0.,1.]])
    for k in range(ng):
        def line(a,base,b,slack=0.):
            r=np.zeros(Vn);r[:2]=base;r[2+k]=a;r[-1]=slack
            rows.append(r);rhs.append(b)
        for i in range(3):line(-null[k,i],-C0[i],part[k,i]-.015)
        G=stretch[k]
        for i in range(3):
            for j in range(3):
                a=G[j]-2*G[i]
                line(a@null[k],np.zeros(2),-a@part[k],-1.)
    Bnd=[(0,30),(0,30)]+[(-30,30)]*ng+[(0,50)]
    Bnd[2]=(0,0)
    eq=np.zeros((1,Vn));eq[0,2+ng-1]=null[-1,0]-null[-1,1]
    lp=linprog(np.r_[.35,.3,np.zeros(ng),1],A_ub=rows,b_ub=rhs,
               A_eq=eq,b_eq=[part[-1,1]-part[-1,0]],bounds=Bnd,method='highs')
    if not lp.success:
        out=dict(clocks=ng,grid=options['coupled_quadrature'],linear_program=False,message=lp.message,
                 min_projected_singular=min(sv),max_projected_singular=max(sv),
                 maximum_required_particular=float(np.max(abs(part))*.001))
        np.savez_compressed(report/'projected-five-quantity-response.npz',times=stamps,part=part,null=null,stretch=stretch,singular=sv)
        (report/'positive-mirror-and-diagonal-five-quantity-fit.json').write_text(json.dumps(out,indent=2)+'\n')
        print('FIVE COMMON INTEGRALS OF THE JOINT MIRROR AND DIAGONAL MOVIE',json.dumps(out),flush=True)
        return
    base=np.array([lp.x[0],lp.x[0],lp.x[1]])*.001;arcs=per+E@base
    area=vals[0][0]+2*per@base+8*(base[0]*base[1]+base[0]*base[2]+base[1]*base[2])
    mean=vals[0][1]+2*pi*sum(base);world=[];worst=0.
    for k,stamp in enumerate(stamps):
        W,data=actual(stamp)
        nv=null[k];v=np.eye(3)[np.argmin(abs(nv))].copy();v-=nv*np.dot(v,nv);v/=np.linalg.norm(v)
        B=np.stack([v,np.cross(nv,v)],axis=1)
        anch=base+.001*(part[k]+lp.x[2+k]*nv)
        def residual(z):
            width=anch+B@z[3:];pp,am=evaluate(W,data,z[:3])
            A=am[0]+2*pp@width+8*(width[0]*width[1]+width[0]*width[2]+width[1]*width[2])
            M=am[1]+2*pi*np.sum(width)
            return np.r_[pp+E@width-arcs,A-area,M-mean]
        start=np.r_[stretch[k]@(anch-base),0.,0.]
        def jac(z):return np.column_stack([np.imag(residual(z+1e-20j*d))/1e-20 for d in np.eye(5)])
        ans=root(residual,start,jac=jac,tol=1e-11)
        actual_err=np.max(abs(residual(ans.x)));worst=max(worst,actual_err)
        if actual_err>1e-8:raise ArithmeticError(('coupled physical root',stamp,actual_err))
        width=anch+B@ans.x[3:];z=ans.x[:3]
        world.append([*z,*width,2*min(z)-max(z)])
    table=np.asarray(world);out=dict(clocks=ng,grid=[options['coupled_quadrature']],initial_widths=base.tolist(),
        arc_targets=arcs.tolist(),moment_targets=[area,mean],min_projected_singular=min(sv),max_projected_singular=max(sv),
        minimum_width=table[:,3:6].min(axis=0).tolist(),maximum_width=table[:,3:6].max(axis=0).tolist(),
        largest_log_axis=float(np.max(abs(table[:,:3]))),minimum_reach_factor=float(np.exp(min(table[:,-1]))),
        reachable_radius=float(.29872095*np.exp(min(table[:,-1]))),maximum_five_residual=worst,
        center_widths=world[-1][3:6],initial_diameter_triangle_bound=2.987209+2*np.linalg.norm(base))
    print('FIVE COMMON INTEGRALS OF THE JOINT MIRROR AND DIAGONAL MOVIE',json.dumps(out),flush=True)
    np.savez_compressed(report/'five-joint-quantity-physical-scales-and-mirror-widths.npz',clock=stamps,fields=table,
                        base=base,unperturbed_moments=vals)
    (report/'positive-mirror-and-diagonal-five-quantity-fit.json').write_text(json.dumps(out,indent=2)+'\n')


def price_closed_five_integrals(options,report,raw,times,X,N,lengths,mark,axis):
    from scipy.optimize import minimize_scalar
    from math import pi
    B=np.full((4,4),4.);np.fill_diagonal(B,0.)
    B[0,:]=2*pi;B[:,0]=2*pi;B[0,0]=4*pi
    perimeters=np.asarray(lengths)
    if perimeters.ndim==1:perimeters=np.tile(perimeters,(len(times),1))
    if perimeters.shape!=(len(times),3):raise ValueError('wrong physical mirror periods')
    bound=np.column_stack((raw[:,1],perimeters))
    dual=np.linalg.solve(B,bound.T).T
    J=raw[:,0]-np.einsum('ij,ij->i',dual,bound)
    if min(J)<=0:raise ArithmeticError(('opposite quadratic signs',min(J),max(J)))
    scale=np.sqrt(J[0]/J)
    increments=np.linalg.solve(B,(bound[0]-scale[:,None]*bound).T).T
    smallest=np.maximum(0,-np.min(increments[:,1:],axis=0))
    # Force the common two long-mirror targets to be identical even on an uncalibrated parent.
    difference=(perimeters[0,0]-perimeters[0,1])/4
    smallest[1]=max(smallest[1],smallest[0]-difference)
    smallest[0]=smallest[1]+difference
    old_radius=options['single_root_moments'].get('old_radius',.29872095)
    X=X.reshape(-1,3);N=N.reshape(-1,3)
    trials=[]
    for guard in options['single_root_moments']['width_guards']:
        width=smallest+guard
        def diameter(z0):
            y=np.abs(X+z0*N)+width
            return 2*np.sqrt(np.einsum('ij,ij->i',y,y).max())
        def required(z0):
            return np.max((diameter(z0)/10+abs(z0+increments[:,0]))/scale)
        limit=options['single_root_moments']['offset_search']
        fit=minimize_scalar(required,bounds=(-limit,limit),method='bounded',
                            options={'xatol':1e-12,'maxiter':80})
        z0=min([fit.x,0.,-limit,limit],key=required)
        u=increments+np.r_[z0,width]
        r0=diameter(z0)/10
        four=scale[:,None]*bound+u@B
        area=scale**2*raw[:,0]+2*scale*np.einsum('ij,ij->i',bound,u)+np.einsum('ij,ij->i',u@B,u)
        intercepts=scale[:,None]*axis+u[:,0,None]+u[:,1:3]
        spot=np.argmin(scale*old_radius-abs(u[:,0]))
        result=dict(width_guard=guard,initial_normal_offset=z0,initial_widths=width.tolist(),
                    initial_diameter=10*r0,marked_margin=mark+width[0]-width[1]-.3*10*r0,
                    required_original_radius=required(z0),
                    required_original_inner=float(np.max((r0-u[:,0])/scale)),
                    required_original_outer=float(np.max((r0+u[:,0])/scale)),
                    smallest_transferred_radius=float(np.min(scale*old_radius-abs(u[:,0]))),
                    worst_transfer_time=float(times[spot]),reach_margin=float(np.min(scale*old_radius-abs(u[:,0]))-r0),
                    first_chord_intercept_change=(intercepts[4]-intercepts[0]).tolist(),
                    max_absolute_five_residual=float(max(np.max(abs(four-four[0])),np.max(abs(area-area[0])))),
                    targets=[*four[0].tolist(),area[0]],minimum_width=np.min(u[:,1:],axis=0).tolist(),
                    maximum_width=np.max(u[:,1:],axis=0).tolist(),
                    normal_offsets=[min(u[:,0]),max(u[:,0])])
        trials.append(result)
        np.savez_compressed(report/('single-root-physical-five-integrals-'+str(len(trials))+'.npz'),
                            times=times,invariants=J,scale=scale,u=u,raw_moments=raw,intercepts=intercepts)
    row=dict(all_clocks=len(times),physical_parent=options['single_root_moments'].get('parent','calibrated'),
             initial_perimeters=perimeters[0].tolist(),maximum_initial_low_high_meridian_gap=float(max(abs(perimeters[:,0]-perimeters[:,1]))),
             minimum_invariant=min(J),maximum_invariant=max(J),
             initial_invariant=J[0],scale_range=[min(scale),max(scale)],trials=trials)
    print('TRUE FIVE INTEGRALS FROM ONE POSITIVE SQUARE ROOT',json.dumps(row),flush=True)
    (report/'five-physical-integrals-and-the-diameter-required-by-the-real-positive-widths.json').write_text(json.dumps(row,indent=2)+'\n')


def mirror_expansion(options,root,cfg,V,K,n,scale,report,shared):
    from scipy.optimize import minimize,brentq
    from math import comb,pi
    src_data=json.loads((root/'actual-moment-covered-clocks-1.json').read_text())['full']
    AM=np.asarray(src_data['raw']);stamps=np.asarray(src_data['chord_time'])
    if AM.shape!=(237,2) or not np.array_equal(4*stamps,np.arange(237)):
        raise ValueError('wrong original independent moment clocks')
    axes=np.asarray(src_data['actual_scale_roots'])[0]
    cfg.update(L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),k0=A(1),
               top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n),mesh=[A(str(k)) for k in cfg['knots']])
    # Include the actual pole, waist, mirror vertices and every original spline span.
    nt=options['diameter_angle'];nr=options['diameter_radial']
    u=np.arange(nr+1)/nr
    B=np.array([comb(5,k)*u**k*(1-u)**(5-k) for k in range(6)]).T
    harmonics=trig_jets(np.asarray(V[0][:n],dtype=float),shared,cfg['top'],float(cfg['C']),options['fft_count'],nt)
    H=harmonics[0]
    C=np.array(src.bernstein(cfg,V[0][n:],K).tolist(),dtype=float).reshape(len(cfg['mesh'])-1,3,6,-1)
    field=np.einsum('jk,dimk->dimj',H.T,C,optimize=True)
    X0=np.einsum('vm,dimj->dvji',B,field,optimize=True)*float(scale)*np.exp(axes)
    X=np.abs(X0.reshape(-1,3));mark0=X0[0,0,0,0]-X0[0,0,-1,1]
    if not .89704<mark0<.89708:raise ValueError(('different true macro',mark0))
    vlength=4*2.286170309431882;wlength=4*1.5932973804618084
    lengths=np.array([vlength,vlength,wlength]);a=AM[:,0];m=AM[:,1]
    if options.get('single_root_moments'):
        mesh=np.asarray(cfg['mesh'],dtype=float);sp=np.diff(mesh)
        bu=np.array([comb(4,k)*u**k*(1-u)**(4-k) for k in range(5)]).T
        xu=np.einsum('vm,dimj->dvji',bu,5*np.diff(field,axis=2)/sp[:,None,None,None],optimize=True)
        aa=np.einsum('jk,dimk->dimj',harmonics[1].T,C,optimize=True)
        xa=np.einsum('vm,dimj->dvji',B,aa,optimize=True)
        diagonal=float(scale)*np.exp(axes)
        N=np.cross(xa*diagonal,xu*diagonal)
        norm=np.linalg.norm(N,axis=-1)
        if min(norm[:-1].ravel())<1e-10 or min(norm[-1,:-1].ravel())<1e-10:raise ArithmeticError('nonpolar singular sample')
        N[-1,-1,:,:]=[0,0,1];norm[-1,-1,:]=1;N/=norm[:,:,:,None]
        marks=[]
        for pose in V:
            hj=trig_jets(np.array(pose[:n],dtype=float),shared,cfg['top'],float(cfg['C']),options['fft_count'],nt)[0]
            mat=np.array(src.bernstein(cfg,pose[n:],K).tolist(),dtype=float)[:18:6]
            vals=mat@hj*float(scale)
            marks.append([vals[0,0],vals[1,-1]])
        mk=np.asarray(arc.cardinal_rows(cfg),dtype=float)@np.array(marks)
        oldaxes=np.column_stack([np.interp(stamps,np.arange(len(mk)),mk[:,i]) for i in range(2)])
        if options['single_root_moments'].get('parent')=='original':
            # Restore the uncalibrated parent, its true first derivatives and its moving mirror periods.
            X0/=np.exp(axes)
            N*=np.exp(axes)
            N/=np.linalg.norm(N,axis=-1)[:,:,:,None]
            mark0=oldaxes[0,0]-oldaxes[0,1]
            ng,na=options['single_root_moments']['quadrature']
            model=sampled_area_model(cfg,V,K,n,scale,shared,options,ng,na)
            weights=np.asarray(arc.cardinal_rows(cfg),dtype=float)
            data=model.pop('data')
            F=(weights@data.reshape(len(data),-1)).reshape((len(weights),)+data.shape[1:])
            del data
            T=np.einsum('ij,jab->iab',weights,model['waists'])
            quantities=[];arcs=[]
            for stamp in stamps:
                j=min(int(stamp),len(weights)-2);t=stamp-j
                pos=(1-t)*F[j]+t*F[j+1];waist=(1-t)*T[j]+t*T[j+1]
                quantities.append(integral_rows(pos,model,False)[0])
                sp=np.linalg.norm(pos[1],axis=-1)
                meridian=4*model['rv']@sp[:,[0,-1]]
                equator=4*np.dot(model['wa'],np.linalg.norm(waist,axis=-1))
                arcs.append([*meridian,equator])
            AM=np.array(quantities);lengths=np.array(arcs)
        else:
            oldaxes*=np.exp(np.array(src_data['actual_scale_roots'])[:,:2])
        if np.max(abs(oldaxes[0]-[X0[0,0,0,0],X0[0,0,-1,1]]))>1e-8:raise ArithmeticError('wrong true marked axes')
        return price_closed_five_integrals(options,report,AM,stamps,X0,N,lengths,mark0,oldaxes)
    radius=.29872095;old_radius=np.max(np.linalg.norm(X,axis=1))
    def wholeD(s):
        return 2*np.sqrt(np.max(np.sum((X+s)**2,axis=1)))
    def targets(s):
        return (a[0]+2*np.dot(lengths,s)+8*(s[0]*s[1]+s[0]*s[2]+s[1]*s[2]),
                m[0]+2*pi*np.sum(s))
    def cones(s):
        area,mean=targets(s);total=(mean-m)/(2*pi);ask=area-a
        return total,ask-2*wlength*total,2*vlength*total+2*total**2-ask
    # Optimize a small set of active material radii, verifying against all points after every solve.
    samples=set(np.argpartition(np.linalg.norm(X,axis=1),-24)[-24:].tolist())
    best=None;last=None
    for delta in ((0.,.03),(.003,.015),(.01,.0075),(.02,.003),(.03,.001)):
        moment_guard,macro_guard=delta
        hits=set(samples);trial=np.array([.45,.55,.55,2*old_radius*1000+2.0]) if last is None else last.copy()
        for _ in range(7):
            points=X[list(hits)]
            def inequalities(z):
                s=z[:3]*1e-3;D=z[3]*1e-3;mu,lo,hi=cones(s)
                return np.r_[1000*mu-moment_guard/8,1000*lo-moment_guard,1000*hi-moment_guard,
                             1000*(mark0+s[0]-s[1]-.3*D)-macro_guard,
                             z[3]-2000*np.sqrt(np.sum((points+s)**2,axis=1))]
            ans=minimize(lambda z:z[3],trial,method='SLSQP',
                bounds=[(0,6)]*3+[(2*old_radius*1000,2*old_radius*1000+15)],
                constraints=[dict(type='ineq',fun=inequalities)],options=dict(ftol=1e-11,maxiter=100))
            trial=ans.x.copy();s=trial[:3]*1e-3
            norm=np.linalg.norm(X+s,axis=1);worst=int(np.argmax(norm))
            if 2000*norm[worst]<trial[3]+1e-8 or worst in hits:break
            hits.add(worst)
        last=trial;D=wholeD(s);mu,lo,hi=cones(s)
        report_row=dict(initial_additions=s.tolist(),diameter=D,true_sampled_reach_margin=radius-D/10,
                     true_sampled_mark_margin=mark0+s[0]-s[1]-.3*D,
                     minimum_mean_allocation=float(min(mu)),minimum_area_slacks=[float(min(lo)),float(min(hi))],
                     guard=list(delta),final_constraint=float(min(inequalities(trial))),optimizer=str(ans.message))
        if best is None:best=[]
        best.append(report_row);samples.update(hits)
    # Lift the selected time-tagged allocation continuously at sampled clocks. Vary the ratio of x to y
    # towards one half at the central time so reflection/time exchange agrees.
    chosen=max(best,key=lambda z:min(z['true_sampled_reach_margin'],z['true_sampled_mark_margin'],
                                      *z['minimum_area_slacks']))
    s=np.asarray(chosen['initial_additions']);aim,mean=targets(s);total=(mean-m)/(2*pi)
    widths=[];errs=[]
    ratio=s[0]/(s[0]+s[1]) if s[0]+s[1]>1e-14 else .5
    for tm,S,area in zip(stamps,total,a):
        if S < -1e-9:raise ValueError('negative width'); 
        S=max(0,S);z=ratio+(.5-ratio)*tm/stamps[-1]
        f=lambda w: area+2*wlength*S+2*(vlength-wlength)*w+8*(w*(S-w)+z*(1-z)*w*w)-aim
        if f(0)>0:w=0.
        elif f(S)<0:w=S
        else:w=brentq(f,0,S,xtol=1e-15) if S>0 else 0.
        widths.append([z*w,(1-z)*w,S-w]);errs.append(f(w))
    out=dict(clocks=len(stamps),arc_perimeters=lengths.tolist(),old_diameter=2*old_radius,
             original_axis_difference=mark0,proposals=best,selected=chosen,moment_targets=[aim,mean],
             min_width=np.min(widths,axis=0).tolist(),max_width=np.max(widths,axis=0).tolist(),
             area_error_after_positive_lift=float(np.max(np.abs(errs))),
             initial_reconstructed_widths=widths[0],central_widths=widths[-1])
    np.savez_compressed(report/'actual-positive-mirror-widths-and-original-moments.npz',
                  times=stamps,widths=widths,raw=AM,initial_calibration=axes)
    print('ACTUAL THREE-MIRROR POSITIVE EXPANSION',json.dumps(out),flush=True)
    (report/'actual-positive-mirror-expansion-and-its-own-diameter.json').write_text(json.dumps(out,indent=2)+'\n')


def continue_normal_moments(options,root,cfg,V,K,n,scale,report,weights,shared):
    cfg.update(L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),k0=A(1),
       top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n),mesh=[A(str(q)) for q in cfg['knots']])
    Q=np.asarray(weights.tolist(),dtype=float);half=len(Q)-1
    targets=np.array([2.286170309431882,2.286170309431882,1.5932973804618084])
    with np.load(root/'calibrated-moment-physical-0.npz',allow_pickle=False) as saved:
        parent=saved['coefficients'].copy();parent_time=saved['chord_time'].copy()
    if parent.shape!=(2*half+1,18) or not np.array_equal(2*parent_time,np.arange(2*half+1)):
        raise ValueError('wrong true 18-field motion')
    fit_times=None;fit=None
    for level,(ng,na) in enumerate(options['moment_quadratures']):
        model=sampled_area_model(cfg,V,K,n,scale,shared,options,ng,na)
        T=np.einsum('ij,jab->iab',Q,model['waists']);mu=float(cfg['fraction']);m=(len(V)-1)//2
        w=np.full(len(V),mu/(2*m));w[[0,-1]]*=.5;w[m]+=1-mu
        dv=model['data'][:,1];da=model['data'][:,2]
        model['reference_tensor']=[np.tensordot(w,np.sum(U*W,axis=-1),axes=(0,0))
                                   for U,W in ((dv,dv),(dv,da),(da,da))]
        del dv,da
        P=(Q@model['data'].reshape(len(V),-1)).reshape((len(Q),)+model['data'].shape[1:])
        del model['data']
        def at(t,h):return actual_calibration((1-h)*P[t]+h*P[t+1],(1-h)*T[t]+h*T[t+1],
                                     model['rv'],model['wa'],targets)[0]
        target=integral_rows(at(0,0)[:6],model,False)[0]
        base=[];movie=[];roots=[];times=[];fixed=[];fresh=[];kinds=[];norms=[]
        grid=options['moment_steps_per_chord']*(2 if level else 1)
        for i in range(half):
            for k in range(grid+int(i==half-1)):
                h=k/grid;stamp=i+h;F=at(i,h)
                model['donors'],model['meta']=true_normal_controls(F,model)
                F=F[:6];c=chord_interpolant(parent_time,parent,i,h)
                def price(z):
                    Y=F+np.tensordot(z,model['donors'],axes=(0,0))
                    vals,_,g=integral_rows(Y,model,False)
                    return Y,vals/target-1,g
                Y,e,g=price(c);base.append([*e,*g]);anchor=c.copy()
                if level:
                    anchor=chord_interpolant(fit_times,fit,i,h);Y,e,g=price(anchor)
                fixed_coeff=anchor.copy();sv=0.
                for it in range(4):
                    jac=mixed_diagonal_changes(Y,model)/target[:,None]
                    if stamp==half:
                        mats=jac.reshape(2,6,3);jac=((mats+mats[:,:,[1,0,2]])/2).reshape(2,18)
                    sv=np.linalg.svd(jac,compute_uv=False)[-1]
                    if max(abs(e))<5e-12:break
                    step=jac.T@np.linalg.solve(jac@jac.T,-e)
                    anchor+=step
                    Y,e,g=price(anchor)
                if max(abs(e))>2e-10 or min(g[2:4])<=0:
                    raise ArithmeticError(('true moment correction',stamp,e.tolist(),g))
                if not level:fixed_coeff=anchor.copy()
                Y1,e1,g1=price(fixed_coeff)
                movie.append([*e1,*g1]);roots.append([*e,*g]);times.append(stamp)
                fixed.append(fixed_coeff.tolist());fresh.append(anchor.tolist());kinds.append(float(sv))
                norms.append(float(max(abs(c-anchor))))
        if not level:fit_times=np.array(times);fit=np.array(fixed)
        def price_table(rows):
            a=np.asarray(rows)
            return dict(moment_residual=np.max(abs(a[:,:2]),axis=0).tolist(),
                        focal=.298721*max(a[:,2]),support=min(a[:,5]),height=min(a[:,4]),
                        low=min(a[:,6]),high=max(a[:,7]))
        result=dict(level=level,grid=[ng,na],clocks=len(times),target=target.tolist(),
                    independent_source_interpolant=price_table(base),continuous_new_field=price_table(movie),
                    independently_solved_clocks=price_table(roots),minimum_root_singular=min(kinds),
                    maximum_change_of_saved_coefficient=max(norms))
        np.savez_compressed(report/f'continued-true-normal-moment-correction-{level}.npz',times=times,
                   frozen=fixed,independent=fresh,old=base,changed=movie,roots=roots)
        print('PHYSICAL CONTINUATION OF EIGHTEEN SAVED NORMAL FIELDS',json.dumps(result),flush=True)
        (report/f'continued-true-normal-moment-price-{level}.json').write_text(json.dumps(result,indent=2)+'\n')


def moment_fit(cfg0,cfg,V,K,n,scale,old,report,weights,shared):
    cfg.update(L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),k0=A(1),
               top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n),mesh=[A(str(q)) for q in cfg['knots']])
    Q=np.asarray(weights.tolist(),dtype=float)
    targets=np.array([2.286170309431882,2.286170309431882,1.5932973804618084])
    results=[]
    for iq,(ng,na) in enumerate(cfg0['moment_quadratures']):
        model=sampled_area_model(cfg,V,K,n,scale,shared,cfg0,ng,na)
        T=np.einsum('ij,jab->iab',Q,model['waists'])
        mu=float(cfg['fraction']);m=(len(V)-1)//2
        w=np.full(len(V),mu/(2*m));w[[0,-1]]*=.5;w[m]+=1-mu
        dv=model['data'][:,1];da=model['data'][:,2]
        model['reference_tensor']=[np.tensordot(w,np.sum(U*W,axis=-1),axes=(0,0))
                                   for U,W in ((dv,dv),(dv,da),(da,da))]
        del dv,da
        # Keep the physical nodal tables once; process a continuous chord at a time.
        P=(Q@model['data'].reshape(len(V),-1)).reshape((len(Q),)+model['data'].shape[1:])
        del model['data']
        def exact_at(t,b):
            return actual_calibration((1-b)*P[t]+b*P[t+1],(1-b)*T[t]+b*T[t+1],
                                      model['rv'],model['wa'],targets)
        first,_=exact_at(0,0);aim=integral_rows(first[:6],model,False)[0]
        poses=[];times=[];rates=[];raw=[];changed=[];peaks=[];scales=[]
        grid=cfg0['moment_steps_per_chord']*(2 if iq else 1)
        for t in range(len(Q)-1):
            for kclock in range(grid+int(t==len(Q)-2)):
                h=kclock/grid
                F,x=exact_at(t,h);stamp=t+h
                if cfg0.get('normal_moments'):
                    model['donors'],model['meta']=true_normal_controls(F,model)
                    F=F[:6]
                vals,J,geometry=integral_rows(F,model);raw.append(vals.tolist())
                if iq:
                    c=np.array([np.interp(stamp,np.asarray(results[0]['chord_time']),v)
                                for v in np.array(results[0]['coefficients']).T])
                else:
                    c=np.zeros(len(model['meta']))
                    for _ in range(7):
                        residual=(vals-aim)/aim
                        if np.max(abs(residual))<3e-11:break
                        jac=J/aim[:,None]
                        if cfg0.get('normal_moments'):
                            current=F+np.tensordot(c,model['donors'],axes=(0,0))
                            dc=weighted_metric_step(current,model,jac,residual)
                        else:dc=np.linalg.lstsq(jac,-residual,rcond=1e-12)[0]
                        oldsize=np.max(abs(residual));accepted=False
                        for f in (1,.5,.25,.125,.0625,.03125):
                            v=c+f*dc
                            if np.max(abs(v))>cfg0['maximum_world_coefficient']:continue
                            new=F+np.tensordot(v,model['donors'],axes=(0,0))
                            vv,_,test_geometry=integral_rows(new,model,False)
                            if (test_geometry[0]*.298721>=1 or test_geometry[2]<=0 or test_geometry[3]<=0 or
                                    np.max(abs((vv-aim)/aim))>=oldsize):
                                continue
                            if np.all(np.isfinite(vv)):
                                c=v;vals,J,geometry=integral_rows(new,model);accepted=True;break
                        if not accepted:break
                    if t==len(Q)-2 and kclock==grid:
                        # Preserve the material and spatial quarter exchange at the middle time.
                        if cfg0.get('normal_moments'):
                            cc=c.reshape(6,3);c=((cc+cc[:,[1,0,2]])/2).ravel()
                        else:
                            shaped=c.reshape(3,2,2);c=((shaped+shaped[:,::-1,:])/2).ravel()
                new=F+np.tensordot(c,model['donors'],axes=(0,0))
                vv,JJ,gg=integral_rows(new,model)
                rates.append(float(np.linalg.svd(JJ/aim[:,None],compute_uv=False)[-1]))
                times.append(stamp);poses.append(c.tolist());changed.append(vv.tolist());peaks.append(gg);scales.append(x.tolist())
        quant=dict(physical_grid=[ng,na],target=aim.tolist(),raw=raw,corrected=changed,
                   coefficients=poses,chord_time=times,minimum_Jacobian_singular=float(min(rates)),
                   geometry=peaks,actual_scale_roots=scales,donors=model['meta'])
        results.append(quant);np.savez_compressed(report/f'calibrated-moment-physical-{iq}.npz',
                    coefficients=np.array(poses),chord_time=times,actual_scale_roots=scales)
        summary=dict(level=iq,physical_grid=quant['physical_grid'],target=aim.tolist(),
            old_range=np.array([np.min(raw,axis=0),np.max(raw,axis=0)]).tolist(),
            new_range=np.array([np.min(changed,axis=0),np.max(changed,axis=0)]).tolist(),
            max_relative=np.max(abs((np.array(changed)-aim)/aim),axis=0).tolist(),
            minimum_Jacobian_singular=quant['minimum_Jacobian_singular'],
            maximum_displacement_coefficient=float(np.max(abs(np.array(poses)))),
            old_initial_maximum_radius=float(np.max(np.linalg.norm(first[0],axis=-1))),
            sampled_shape_bounds=[float(max(z[0] for z in peaks)),float(max(z[1] for z in peaks)),float(min(z[2] for z in peaks)),float(min(z[3] for z in peaks))],
            fixed_reference_spectrum=[float(min(z[4] for z in peaks)),float(max(z[5] for z in peaks))])
        print('CALIBRATED WHOLE 118-CHORD WORLD AREA AND TOTAL MEAN CURVATURE',json.dumps(summary),flush=True)
        (report/f'actual-moment-covered-clocks-{iq}.json').write_text(json.dumps(dict(summary=summary,full=quant))+'\n')


def parallel_data(J,model):
    dot=lambda a,b:np.sum(a*b,axis=-1)
    x,v,a,p,q,d=J;cross=np.cross(a,v);da=np.sqrt(dot(cross,cross));N=cross/da[:,:,None]
    g=dot(v,v);b=dot(v,a);h=dot(a,a);det=da**2
    l=-dot(N,p);m=-dot(N,q);n=-dot(N,d)
    S00=(h*l-b*m)/det;S01=(g*m-b*l)/det
    S10=(h*m-b*n)/det;S11=(g*n-b*m)/det
    Nv=S00[:,:,None]*v+S01[:,:,None]*a;Na=S10[:,:,None]*v+S11[:,:,None]*a
    wz0=(h*v[:,:,2]-b*a[:,:,2])/det;wz1=(g*a[:,:,2]-b*v[:,:,2])/det
    nzh=l*wz0**2+2*m*wz0*wz1+n*wz1**2
    return dict(J=J,N=N,Nv=Nv,Na=Na,b=(l,m,n),H2=S00+S11,K=(l*n-m**2)/det,
                nz_tangent=1-N[:,:,2]**2,nzh=nzh,dA=da*model['area_weights'])


def parallel_moments(world,c,P):
    s,logk=c;k=np.exp(logk);a=P/(P+2*np.pi*s);t=k*k-1
    q=world['nz_tangent'];h=world['H2'];K=world['K'];measure=world['dA']
    w=1+t*q
    area=a*a*np.sum(np.sqrt(w)*(1+s*h+s*s*K)*measure)
    mean=.5*a*k*np.sum((h-t*world['nzh']/w+s*K*(2-t*q/w))*measure)
    return np.array([area,mean])


def parallel_price(world,c,P,model):
    dot=lambda a,b:np.sum(a*b,axis=-1)
    s,logk=c;k=np.exp(logk);fac=P/(P+2*np.pi*s)
    A=fac*np.array([1,1,k]);N=world['N'];J=world['J'];Nv=world['Nv'];Na=world['Na']
    x=A*(J[0]+s*N);v=A*(J[1]+s*Nv);a=A*(J[2]+s*Na)
    wn=N/A;size=np.sqrt(dot(wn,wn));normal=wn/size[:,:,None]
    g=dot(v,v);h=dot(v,a);j=dot(a,a);det=g*j-h*h
    l0,m0,n0=world['b']
    l=(l0+s*dot(Nv,Nv))/size;m=(m0+s*dot(Nv,Na))/size;n=(n0+s*dot(Na,Na))/size
    H2=(j*l+g*n-2*h*m)/det;K=(l*n-m*m)/det
    abs_k=(abs(H2)+np.sqrt(np.maximum(0,H2**2-4*K)))/2
    w,z,b=model['reference_tensor'];reference=w*b-z*z
    trace=(b*g+w*j-2*z*h)/reference
    disc=np.sqrt(np.maximum(0,trace**2-4*det/reference))
    support=dot(x[:,:,:2],normal[:,:,:2])-.298721*dot(normal[:,:,:2],normal[:,:,:2])
    return [float(np.min((trace-disc)/2)),float(np.max((trace+disc)/2)),float(np.max(abs_k)),
        float(np.min(support)),float(np.min(v[:,:,2])),float(np.max(np.sqrt(dot(x,x)))),
        float(np.min(1+s*world['H2']+s*s*world['K']))]


def parallel_movie(cfg0,cfg,V,K,n,scale,report,weights,shared):
    from scipy.optimize import root
    cfg.update(L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),k0=A(1),
       top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n),mesh=[A(str(q)) for q in cfg['knots']])
    Q=np.asarray(weights.tolist(),dtype=float)
    targets=np.array([2.286170309431882,2.286170309431882,1.5932973804618084]);P=4*targets[2]
    roots=[];saved_times=[]
    for iq,(ng,na) in enumerate(cfg0['moment_quadratures']):
        model=sampled_area_model(cfg,V,K,n,scale,shared,cfg0,ng,na)
        del model['donors']
        T=np.einsum('ij,jab->iab',Q,model['waists'])
        mu=float(cfg['fraction']);m=(len(V)-1)//2
        w=np.full(len(V),mu/(2*m));w[[0,-1]]*=.5;w[m]+=1-mu
        dv=model['data'][:,1];da=model['data'][:,2]
        model['reference_tensor']=[np.tensordot(w,np.sum(U*W,axis=-1),axes=(0,0))
                                   for U,W in ((dv,dv),(dv,da),(da,da))]
        del dv,da
        field=(Q@model['data'].reshape(len(V),-1)).reshape((len(Q),)+model['data'].shape[1:])
        del model['data']
        def world(t,b):
            F,_=actual_calibration((1-b)*field[t]+b*field[t+1],(1-b)*T[t]+b*T[t+1],model['rv'],model['wa'],targets)
            return parallel_data(F,model)
        aim=parallel_moments(world(0,0),np.zeros(2),P);grid=cfg0['moment_steps_per_chord']*(2 if iq else 1)
        old=[];new=[];geom=[];jacs=[];exact=[];times=[];stored=[];fresh=[]
        for t in range(len(Q)-1):
            for ix in range(grid+int(t==len(Q)-2)):
                h=ix/grid;stamp=t+h;W=world(t,h)
                def residual(q):return (parallel_moments(W,q,P)-aim)/aim
                def jac(q):
                    return np.column_stack([np.imag(residual(q+1e-20j*e))/1e-20 for e in np.eye(2)])
                guess=exact[-1] if exact else np.zeros(2)
                ans=root(residual,guess,jac=jac,tol=1e-11)
                if np.max(abs(residual(ans.x)))>1e-10 or np.max(abs(ans.x))>.1:
                    raise ArithmeticError(('finite two-moment root',t,h,ans.x.tolist(),residual(ans.x).tolist()))
                exact.append(ans.x);jacs.append(float(np.linalg.svd(jac(ans.x),compute_uv=False)[-1]))
                c=ans.x if not iq else np.array([np.interp(stamp,saved_times,v) for v in np.array(roots).T])
                old.append(parallel_moments(W,np.zeros(2),P));new.append(parallel_moments(W,c,P))
                times.append(stamp);stored.append(c.tolist());geom.append(parallel_price(W,c,P,model));fresh.append(parallel_price(W,ans.x,P,model))
        if not iq:roots=stored;saved_times=times
        G=np.array(geom);D=np.array(fresh);R=np.array(exact);M=np.array(new)
        out=dict(level=iq,grid=[ng,na],clocks=len(times),target=aim.tolist(),
            minima=R.min(axis=0).tolist(),maxima=R.max(axis=0).tolist(),min_singular=min(jacs),
            original_range=np.array([np.min(old,axis=0),np.max(old,axis=0)]).tolist(),
            fixed_interpolant_relative=np.max(abs((M-aim)/aim),axis=0).tolist(),
            fixed_interpolant_spectrum=[float(G[:,0].min()),float(G[:,1].max())],
            signed_focal=float(.298721*max(G[:,2])),positive_flow=float(min(G[:,3])),
            min_vertical=float(min(G[:,4])),initial_radius=float(G[0,5]),min_parallel_area=float(min(G[:,6])),
            independent_root_spectrum=[float(D[:,0].min()),float(D[:,1].max())],independent_root_focal=float(.298721*max(D[:,2])))
        np.savez_compressed(report/f'actual-parallel-and-axial-movie-{iq}.npz',times=times,coefficients=stored,
                independent_roots=R,base_moments=np.array(old),physical_moments=M,geometry=G)
        (report/f'true-parallel-and-axial-moments-{iq}.json').write_text(json.dumps(out,indent=2)+'\n')
        print('ACTUAL EQUATOR-PRESERVING PARALLEL AND AXIAL TWO-MOMENT MOVIE',json.dumps(out),flush=True)

def enclose_expanded_initial(options,root,out,cfg,V,K,n,scale,old):
    from r940_integrate_the_area_and_total_mean_curvature_of_the_actual_calibrated_sphere_with_directed_gauss_remainders import split_bernstein
    spec=options['expanded_initial'];nt=options['quadrant'];dg=options['angular_order']
    cfg.update(L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),k0=A(1),
               top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n),mesh=[A(str(z)) for z in cfg['knots']])
    x0=old['endpoints'][0];diag=[A(x).exp()*scale for x in x0['log_scale']]
    widths=[A(str(x)) for x in spec['width']]
    if min(widths)<0 or dg%2!=1:raise ValueError('positive widths and odd Taylor remainder required')
    arcs=src.angles(A(0),V[0][:n],cfg['top'],2*nt,dg,cfg['C'])[1]
    coeff=src.bernstein(cfg,V[0][n:],K);size=sum(x*x for x in widths)
    target=A(str(spec['diameter']))/2;extra=A('0.0000005')
    leaves=0;remaining=[];lower=A(0);upper=A(0);depths=[0,0]
    def range_on(q,lo,hi):
        h=(hi-lo)/2;m=(lo+hi)/2
        return q(m)+A(0,1)*h*q.derivative()(lo.union(hi))
    def visit(P,lo,hi,rad,ang,j,k,vr):
        nonlocal leaves,lower,upper
        R2,*xyz=P;m=(lo+hi)/2
        # The half-time initial pose itself is fixed; sample the true center of the radial Bernstein interval.
        mark=[]
        for row in xyz:
            vals=[q(m) for q in row]
            while len(vals)>1:vals=[(x+y)/2 for x,y in zip(vals,vals[1:])]
            mark.append(vals[0])
        at=sum((abs(x)+d)**2 for x,d in zip(mark,widths))
        lower=max(lower,at.lower())
        bound=max(range_on(q,lo,hi).upper() for q in R2)+size
        for row,d in zip(xyz,widths):
            if d>0:bound+=2*d*max(abs(range_on(q,lo,hi)).upper() for q in row)
        ub=bound.upper()
        if ub<target**2 or not spec.get('strict',True) and ub<lower+extra:
            leaves+=1;upper=max(upper,ub);return
        if at>target**2 and spec.get('strict',True):
            if len(remaining)<10:remaining.append([j,k,vr,float(m),str(at.sqrt()*2),'directed point'])
            return
        if rad>=spec['radial_depth'] and ang>=spec['angular_depth']:
            if len(remaining)<10:remaining.append([j,k,vr,float(m),str(ub.sqrt()*2),'enclosure'])
            return
        if rad<spec['radial_depth'] and (rad<4 or ang>=spec['angular_depth'] or rad<=ang+3):
            parts=[split_bernstein(row) for row in P]
            v0,v1=vr;vm=(v0+v1)/2;depths[0]=max(depths[0],rad+1)
            visit([x[0] for x in parts],lo,hi,rad+1,ang,j,k,[v0,vm])
            visit([x[1] for x in parts],lo,hi,rad+1,ang,j,k,[vm,v1])
        else:
            depths[1]=max(depths[1],ang+1)
            visit(P,lo,m,rad,ang+1,j,k,vr);visit(P,m,hi,rad,ang+1,j,k,vr)
    for j,M in enumerate(arcs[:nt]):
        raw=(coeff*M).tolist()
        for k in range(len(cfg['mesh'])-1):
            xyz=[[Poly(y)*diag[i] for y in raw[18*k+6*i:18*k+6*i+6]] for i in range(3)]
            R2=src.dots(xyz,xyz)
            visit([R2,*xyz],A(-1),A(1),0,0,j,k,[0.,1.])
            if remaining:break
        if remaining:break
    complete=not remaining
    mk=A(x0['axis'][0])-A(x0['axis'][1])+widths[0]-widths[1]
    ret=dict(complete=complete,widths=list(map(str,widths)),positive_leaves=leaves,depths=depths,
             lower_diameter=str(2*lower.sqrt()),upper_diameter=str(2*upper.sqrt()) if complete else None,
             marked_lower=str(mk.lower()),requested=str(2*target),first_remaining=remaining)
    print('DIRECTED DIAMETER OF THE POSITIVE MIRROR EXPANSION',json.dumps(ret),flush=True)
    (out/'directed-initial-diameter-and-physical-mark-after-positive-mirror-insertion.json').write_text(json.dumps(ret,indent=2)+'\n')



def five_quantities_after_the_constrained_world(options,root,out,cfg,V,K,n,scale,old):
    """Recover the unchanged first pose and the accepted mixed fields at the independent clocks."""
    with np.load(root/'joint-normal-and-tangent-physical-controls-1.npz',allow_pickle=False) as f:
        times,controls,values=(f[k].copy() for k in ('chord','coefficients','changed'))
    if controls.shape!=(237,54) or not np.array_equal(times,np.arange(237)/4):
        raise ValueError('wrong independent 54-field movie')
    if np.any(controls[0]!=0) or values.shape!=(237,8):
        raise ValueError('unexpected first pose or physical two-jet price')
    B=np.full((4,4),4.);np.fill_diagonal(B,0.)
    B[0,:]=2*np.pi;B[:,0]=2*np.pi;B[0,0]=4*np.pi
    periods=4*np.array([2.286170309431882,2.286170309431882,1.5932973804618084])
    a=np.column_stack((values[:,1],np.tile(periods,(len(times),1))))
    dual=np.linalg.solve(B,a.T).T
    invariant=values[:,0]-np.einsum('ij,ij->i',a,dual)
    if min(invariant)<=0:raise ArithmeticError('the measured invariant changes sign')
    d=np.sqrt(invariant[0]/invariant)
    u=np.linalg.solve(B,(a[0]-d[:,None]*a).T).T
    u[:,1:]+=np.array([float(v) for v in options['expanded_initial']['width']])
    if np.min(u[:,1:])<=0:raise ArithmeticError('the actual widths exhaust the chosen slack')
    restore=d[:,None]*a+u@B
    area=d*d*values[:,0]+2*d*np.einsum('ij,ij->i',a,u)+np.einsum('ij,ij->i',u@B,u)
    radius=options['priced_world_radius']
    eig=abs(u[:,0])*values[:,2]
    if min(d-eig)<=0:raise ArithmeticError('parallel focal crossing')
    result=dict(clocks=len(times),parent_spectrum=[min(values[:,6]),max(values[:,7])],
        parent_normalized_focal=max(values[:,2])*radius,first_integrals=values[0,:2].tolist(),
        first_invariant=invariant[0],absolute_moment_errors=np.max(abs(values[:,:2]-values[0,:2]),axis=0).tolist(),
        largest_five_defect=max(max(abs(area-area[0])),np.max(abs(restore-restore[0]))),
        scale=[min(d),max(d)],parallel=[min(u[:,0]),max(u[:,0])],
        smallest_widths=u[:,1:].min(axis=0).tolist(),largest_widths=u[:,1:].max(axis=0).tolist(),
        conditional_transferred_radius=min(d*radius-abs(u[:,0])),assumed_original_reach=radius,
        octant_metric_before_insertions=[min(values[:,6]*(d-eig)**2),max(values[:,7]*(d+eig)**2)])
    np.savez_compressed(out/'five-integral-correction-of-the-constrained-world.npz',times=times,
                        scale=d,offsets_and_widths=u,physical_integrals=values[:,:2])
    (out/'five-integral-prices-of-the-constrained-world.json').write_text(json.dumps(result,indent=2)+'\n')
    print('FIVE QUANTITIES OF THE CHANGED CONSTRAINED WORLD',json.dumps(result),flush=True)
    enclose_expanded_initial(options,root,out,cfg,V,K,n,scale,old)

def initial_mirror_sections(options,cfg,V,K,n,scale,shared,old,out):
    cfg.update(L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),k0=A(1),
               top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n),mesh=[A(str(x)) for x in cfg['knots']])
    v=V[0];wa,ax,ay=arc.angle_data(v[:n],options['quadrant'],options['angular_order'],cfg['C'])
    coeff=src.bernstein(cfg,v[n:],K)
    diag=[A(o).exp()*scale for o in old['endpoints'][0]['log_scale']]
    areas=[]
    for side in range(2):
        phi=arc.boundary_vector(v[:n],shared,ax,ay,cfg['C'],cfg['top'],side)
        raw=(coeff*Matrix([[w] for w in phi])).tolist()
        value=A(0)
        for k in range(len(cfg['mesh'])-1):
            x=[row[0]*diag[side] for row in raw[18*k+6*side:18*k+6*side+6]]
            z=[row[0]*diag[2] for row in raw[18*k+12:18*k+18]]
            dz=[5*(b-a) for a,b in zip(z,z[1:])]
            product=src.times(x,dz)
            value+=4*sum(product)/len(product)
        areas.append(value)
    # y=0 contains the long x-axis intercept; x=0 contains the short y-axis intercept.
    gap=areas[0]-areas[1];b=A(options['initial_mirror_sections']['extra_width'])
    ret=dict(area_y_zero=str(areas[0]),area_x_zero=str(areas[1]),difference=str(gap),
             positive_volume_difference=str((2*b*abs(gap)).lower()),width=str(b))
    (out/'directed-initial-plane-section-areas-and-terminal-volume-difference.json').write_text(json.dumps(ret,indent=2)+'\n')
    print('DIRECTED MIRROR SECTION AND VOLUME GAP',json.dumps(ret),flush=True)


def main():
    cfg0=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=cfg0['precision']
    if cfg0.get('short_movie_area'):
        import r940_integrate_all_time_gram_energies_on_the_108_joint_cubic_sphere_spans as energies
        return energies.run_short_movie(cfg0,root,out)
    if cfg0.get('fixed_seventeen_area'):
        import subprocess
        return subprocess.run([sys.executable,'seventeen_pose_area.py','controls.json',str(out.resolve())],
                              cwd=root,check=True)
    if cfg0.get('joint_time_sections'):
        import r940_integrate_the_true_vertical_mirror_sections_of_the_eighteenth_degree_and_joint_time_spheres as sections
        return sections.run(cfg0,root,out)
    cfg=json.loads((root/'controls.json').read_text());spec=cfg['sources'][0]
    if hashlib.sha256((root/spec['input']).read_bytes()).hexdigest()!=spec['sha']:raise ValueError('changed original surface')
    raw=np.load(root/spec['input']);V,Ks,K,n=arc.controls(cfg,raw);src.waist_k=Ks;scale=src.exact(raw['x'][0]).exp()
    old=json.loads((root/'certified-118-interval-three-arc-correction.json').read_text())
    if cfg0.get('constrained_focal_boxes'):
        import r940_bound_the_actual_normal_and_two_tangential_fields_on_the_calibrated_quartic_time_sphere as geo
        return geo.run(cfg0,root,out,cfg,V,K,n,scale,Ks,old)
    if cfg0.get('priced_constrained_archive'):
        return five_quantities_after_the_constrained_world(cfg0,root,out,cfg,V,K,n,scale,old)
    if cfg0.get('initial_mirror_sections'):
        return initial_mirror_sections(cfg0,cfg,V,K,n,scale,Ks,old,out)
    if cfg0.get('directed_moments'):
        import r940_integrate_the_area_and_total_mean_curvature_of_the_actual_calibrated_sphere_with_directed_gauss_remainders as directed
        return directed.run(cfg0,root,out,cfg,V,K,n,scale,Ks,old)
    if cfg0.get('constrained_moment_archive'):
        with np.load(root/'continued-true-normal-moment-correction-1.npz',allow_pickle=False) as saved:
            parent=(saved['times'].copy(),saved['independent'].copy())
        if parent[1].shape!=(473,18) or not np.array_equal(8*parent[0],np.arange(473)):
            raise ValueError('incorrect physical two-moment parent')
        return joint_movie(cfg0,cfg,V,K,n,scale,out,Matrix(arc.cardinal_rows(cfg)),np.asarray(Ks,dtype=float),parent)
    if cfg0.get('expanded_initial'):
        return enclose_expanded_initial(cfg0,root,out,cfg,V,K,n,scale,old)
    if cfg0.get('coupled_quadrature'):
        return coupled_mirror_moments(cfg0,cfg,V,K,n,scale,out,Matrix(arc.cardinal_rows(cfg)),np.asarray(Ks,dtype=float))
    if cfg0.get('mirror_moment_archive'):
        return mirror_expansion(cfg0,root,cfg,V,K,n,scale,out,np.asarray(Ks,dtype=float))
    if cfg0.get('continued_moment_archive'):
        return continue_normal_moments(cfg0,root,cfg,V,K,n,scale,out,Matrix(arc.cardinal_rows(cfg)),np.asarray(Ks,dtype=float))
    if cfg0.get('joint_moments'):
        return joint_movie(cfg0,cfg,V,K,n,scale,out,Matrix(arc.cardinal_rows(cfg)),np.asarray(Ks,dtype=float))
    if cfg0.get('parallel_moments'):
        return parallel_movie(cfg0,cfg,V,K,n,scale,out,Matrix(arc.cardinal_rows(cfg)),np.asarray(Ks,dtype=float))
    if cfg0.get('physical_moments') or cfg0.get('normal_moments'):
        return moment_fit(cfg0,cfg,V,K,n,scale,old,out,Matrix(arc.cardinal_rows(cfg)),np.asarray(Ks,dtype=float))
    if cfg0.get('reference_clock'):
        return reference_clock_bounds(cfg0,root,out,cfg,V,K,n,scale)
    if cfg0.get('direct_core'):
        return direct_flat_core_constants(cfg0,root,out,cfg,V,K,n,scale,old)
    if cfg0.get('literal_cylinder'):
        return cylinder_certificate(cfg0,root,out,cfg,V,K,n,scale,old)
    bound=A(old['absolute_log_scale_bound']).upper();r=A(old['reach_lower']).lower()
    nt=cfg0['quadrant'];d=cfg0['angular_order'];parts=cfg0['radial_splits']
    if d%2!=1:raise ValueError('half-turn Taylor quadrature requires an odd last remainder order')
    cfg.update(L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),k0=A(1),top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n),
               mesh=[A(str(k)) for k in cfg['knots']],h=src.pi/(4*nt))
    weights=Matrix(arc.cardinal_rows(cfg))
    coeff=[Matrix(src.bernstein(cfg,v[n:],K).tolist()[:18])*scale for v in V]
    az=[src.angles(A(0),v[:n],cfg['top'],2*nt,d,cfg['C'])[1] for v in V]
    curves=[None]*(2**parts);height=[None]*(2**parts);count=0
    for j in range(nt):
        base=[(A0*E[j]).tolist() for A0,E in zip(coeff,az)]
        flat=Matrix([[p for line in tab for p in line] for tab in base])
        qs=(weights*flat).tolist();left=None
        for row in qs:
            right=jets_on_spans([row[i:i+d+1] for i in range(0,len(row),d+1)],cfg,parts)
            if left is not None:
                for k,((x,z),(y,w)) in enumerate(zip(left,right)):
                    g=curv(x,y);h=z.union(w)
                    curves[k]=g if curves[k] is None else curves[k].union(g)
                    height[k]=h if height[k] is None else height[k].union(h);count+=1
            left=right
    factor=(A(0,1)*(10*bound)).exp();zlo=(-bound).exp().lower();K0=None;rows=[]
    for k,(g,barrier) in enumerate(zip(curves,height)):
        g=g*factor;K0=g if K0 is None else K0.union(g);h=(barrier.lower()*zlo).lower()
        if not h>0:raise ValueError('no positive world-height barrier at the outside material latitude')
        lo,hi=K0.lower(),K0.upper();level=cfg['mesh'][1]*(k+1)/(2**parts)
        a=certified_width(lo,hi,h,r,A('.000001'),True);b=certified_width(lo,hi,h,r,A('.000001'),False)
        rows.append(dict(material_maximum=str(level),gauss_lower=str(lo),gauss_upper=str(hi),barrier=str(h),free_common_half_width=str(a),own_initial_half_width=str(b)))
    print('TRUE FULL-CIRCLE FOCUSED FERMI WIDTHS',json.dumps(rows),flush=True)
    (out/'true-gauss-curvature-height-and-one-ppm-common-waist-widths.json').write_text(json.dumps(dict(rows=rows,half_movie_cells=count,quadrant=nt,original_breaks=cfg['breakpoints']),indent=2)+'\n')
if __name__=='__main__':main()
