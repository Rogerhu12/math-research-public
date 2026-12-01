"""Bound true fixed-initial strain after several Cartesian deformations of R434.

All triples use one common physical orthonormal frame at the material point.
V and U are in the same, non-normalized material coordinates at both times.
The imported 53d whole bound is used only for the original R434 native family.
"""
from fractions import Fraction

R434_NATIVE = Fraction(5799817, 100000000000)


def relative_spectrum(a, v, u, S):
    """Symmetric two-by-two spectral radius with the actual frozen Gram.

    det g = |v cross u|^2 avoids subtraction in the Schur-complement pivot.
    The Rayleigh matrix is expressed in an orthonormal basis of the two
    material directions for the frozen actual tangent map.
    """
    e = S.norm2(v)
    area2 = S.norm2(S.cross(v, u))
    if (e.l <= 0).any() or (area2.l <= 0).any():
        raise ArithmeticError('refine the initial tangent box')
    ratio = S.dot(v, u) / e
    a0, b0, c0 = a
    a1 = a0 / e
    b1 = (b0 - ratio * a0) / area2.sqrt()
    c1 = (c0 - 2 * ratio * b0 + ratio.square() * a0) * e / area2
    return ((a1 + c1).square().sqrt() +
            ((a1 - c1).square() + 4 * b1.square()).sqrt()) / 2


def additive_gram(native, delta, S):
    """Return (J+D)^T(J+D)-J^TJ without subtracting large squares."""
    v, u = native
    a, b = delta
    return (2*S.dot(v, a) + S.norm2(a),
            S.dot(v, b) + S.dot(u, a) + S.dot(a, b),
            2*S.dot(u, b) + S.norm2(b))


def corrected_bound(native_h, native_0, delta_h, delta_0, S, rat, native_difference=None, native_tangent_change=None):
    """Bound the whole corrected endpoint relative to the actual corrected initial.

    If (1-eps)B <= G_N(t) <= (1+eps)B, then
    |G_N(h)-G_N(0)| <= 2 eps/(1-eps) G_N(0) as quadratic forms.
    Also G_N(0) <= (1+||C0||_{G0}) G0 with C0=G0-G_N(0).
    The additive differences are kept correlated before whitening by G0.
    """
    wh = additive_gram(native_h, delta_h, S)
    w0 = additive_gram(native_0, delta_0, S)
    v, u = [[a+b for a,b in zip(raw,d)] for raw,d in zip(native_0,delta_0)]
    defect = tuple(a-b for a,b in zip(wh,w0))
    remainder = relative_spectrum(defect,v,u,S)
    initial_perturbation = relative_spectrum(w0,v,u,S)
    native_gain = rat(2*R434_NATIVE/(1-R434_NATIVE))
    global_upper = remainder + native_gain*(1+initial_perturbation)
    if native_difference is None:
        return global_upper.h
    import numpy as np
    correlated = tuple(x+y for x,y in zip(defect,native_difference))
    local_upper = relative_spectrum(correlated,v,u,S)
    upper = np.minimum(local_upper.h,global_upper.h)
    if native_tangent_change is not None:
        # A second exact expansion retains cancellation of the shared
        # stationary native and of the original zero-time control field.
        dd = tuple(tuple(x-y for x,y in zip(a,b)) for a,b in zip(delta_h,delta_0))
        nh0 = tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(native_h,delta_0))
        d_n, d_u = native_tangent_change
        c_v,c_u = delta_0
        cross = (2*S.dot(d_n,c_v),S.dot(d_n,c_u)+S.dot(d_u,c_v),2*S.dot(d_u,c_u))
        rel = tuple(x+y+z for x,y,z in zip(additive_gram(nh0,dd,S),cross,native_difference))
        upper = np.minimum(upper,relative_spectrum(rel,v,u,S).h)
    return upper

def jets_add(a,b):
    return tuple(tuple(x+y for x,y in zip(i,j)) for i,j in zip(a,b))


def jets_subtract(a,b):
    return tuple(tuple(x-y for x,y in zip(i,j)) for i,j in zip(a,b))


def jets_scale(f,a):
    return tuple(tuple(f*x for x in i) for i in a)


def stationary(dh, d0, n0_minus_nh, weight, weight_v):
    """Retain the actual time-zero position locally with a prescribed scalar.

    dh,d0 are displacements from the rotating R434 native field at h,0.
    n0_minus_nh consists of the three physical jets of N0-Nh; its axisymmetric
    term and all stationary marks cancel before interval evaluation.
    Spatial derivative of lambda contributes weight_v*(P0-Ph) only to V.
    """
    gap = jets_add(n0_minus_nh,jets_subtract(d0,dh))
    out = list(jets_add(dh,jets_scale(weight,gap)))
    out[1] = tuple(t+weight_v*p for t,p in zip(out[1],gap[0]))
    return tuple(out)


def legendre_controls(controls, kind):
    """Convert ordinary, zero-initial and tau*P_l modes with rational arithmetic."""
    import numpy as np
    src=np.vectorize(lambda val:Fraction(float(val)),otypes=[object])(controls)
    if kind=='ordinary':
        return src
    if kind=='anchored':
        out=src.copy()
        out[0]=out[0]-sum((-1)**i*a for i,a in enumerate(src))
        return out
    if kind!='tau-legendre':
        raise ValueError('unknown registered temporal family')
    n=len(src);out=np.full((n+1,*src.shape[1:]),Fraction(0),dtype=object)
    for i,a in enumerate(src):
        out[i]+=Fraction(1,2)*a
        out[i+1]+=Fraction(i+1,2*(2*i+1))*a
        if i:out[i-1]+=Fraction(i,2*(2*i+1))*a
    if np.any(sum((-1)**i*a for i,a in enumerate(out))!=0):
        raise ArithmeticError('corrected initial field must vanish exactly')
    return out

def material_chart(j):
    """Original chart, intercept and slope in local certificate coordinate v."""
    Q=Fraction
    return [(0,Q(1),Q(-1)),(1,Q(5,6),Q(-5,6)),(2,Q(0),Q(1)),
            (3,Q(1),Q(-1)),(4,Q(1,6),Q(5,6)),(5,Q(0),Q(1)),
            (1,Q(1),Q(-1,6)),(4,Q(0),Q(1,6))][j]


class MeridionalBoxes:
    def __init__(self, native, spaces, n_half, n_time, N):
        self.native=native
        self.N=N
        self.n=n_half
        self.nt=n_time
        self.spaces=spaces
        self.controls={key:([p.temporal(i,n_time) for i in range(n_time)],
                              p.temporal(0,0)) for key,p in spaces.items()}
        self.padding={key:self.knot_padding(p) for key,p in spaces.items()}
        self.tables={}
        for half in (0,1):
            self.tables['native',half]=native.angular(n_half,half,False)
            for key,space in spaces.items():
                self.tables[key,half]=N.T.angle_table(n_half,space.ks,half,0)

    def knot_padding(self,space):
        """Include both uniform rational knots and the stored binary fractions."""
        import numpy as np
        n=space.n;K=len(space.ks)
        knots=np.arange(-5,n+6,dtype=float)/n
        d=max(abs(Fraction(float(x))-Fraction(i,n)) for i,x in zip(range(-5,n+6),knots))
        if 4*n*d>=Fraction(1,10):raise ArithmeticError('distinct knot intervals required')
        modes=(0,*range(1,K+1),*range(1,K+1))
        c=np.max(np.abs(space.exact),axis=1)
        sizes=[sum(c[l,k].max() for l in range(len(c)) for k in range(len(modes))),
               sum(m*c[l,k].max() for l in range(len(c)) for k,m in enumerate(modes))]
        # Match the containing knot spans by linear transport (displacement
        # <=d). At most five de Boor steps have interpolation weights differing
        # by <=4*d/(1/n-2*d)<5*n*d; convex interpolation cannot amplify the
        # inherited error. The return transport costs at most 2*n*d*C.
        # For a derivative the exact control is 5*(c[i+1]-c[i]) /
        # (k[i+6]-k[i+1]); its departure from n*(c[i+1]-c[i]) is
        # <= n^2*d*C. Apply the preceding four-step argument to controls
        # of size <=2*n*C. Factor two covers each Cartesian-to-cylindrical row.
        return [self.N.rat(104*n*d*sizes[0]),self.N.rat(200*n*n*d*sizes[0]),
                self.N.rat(104*n*d*sizes[1])]

    def coordinates(self,j,sub):
        N=self.N
        az,_,cn,sn=self.tables['native',0]
        _,_,q,qp=self.native.raw(j,sub,az,cn,sn)
        return q,N.expand(qp)

    def native_uncentred(self,j,sub,half):
        import numpy as np
        N=self.N; S=N.S; I=N.I;rat=N.rat; Q=Fraction
        az,_,cn,sn=self.tables['native',half]
        upper=j in (0,1,2,6);flat=j in (1,4,6,7)
        active=j in (0,1,4,5)
        v=S.rows([S.box(a,b) for a,b in sub])
        if active:
            p=N.M.parts(self.native.root,sub,upper,flat,sub[0][1]<=S.d)
        elif flat:
            p=[1+rat(Q(1,50))*v,rat(Q(1,50)),I(0),rat(S.c*S.fz)*(1 if upper else -1),I(0),I(0)]+[I(0)]*6
        else:
            p=list(S.physical(v,I(0),I(0),False,sub[0][1]<=S.d))
            if not upper:
                for k in (3,4,5):p[k]=-p[k]
        r,rv,_,z,zv,_,b,bv,_,c,cv,_=p;ep=rat(S.eps)
        axis=((r,I(0),z),(rv,I(0),zv),(I(0),r,I(0)))
        angular=((-3*ep*b*cn,ep*b*sn,ep*c*cn),(-3*ep*bv*cn,ep*bv*sn,ep*cv*cn),
                 (8*ep*b*sn,I(0),-3*ep*c*sn))
        if active:
            tensor=N.T.jets(self.native.c.params(sub,p,upper,flat),az)
            angular=jets_add(angular,tensor[:3])
            # Angular-independent carrier cancels at a common v. Both rows
            # are in the world frame rotated to the same material longitude.
            native_residual=N.M.sheet(p,cn,sn,tensor,None,False)[0]
        else:
            native_residual=(I(0),I(0),I(0))
        native=jets_add(axis,angular)
        if j in (6,7):
            # Static H markers are physical vertical graphs. Their material
            # value/derivatives occur on the same disk at every phase.
            # Using the whole slope upper bounds derivatives even on boxes
            # straddling the Holder centers and their support edges.
            # |db| <= (2e-7/.003)*(4/3+6) for every k=1,...,4.
            slope=rat(Q(2,10**7)*Q(22,3)/Q(3,1000))
            native=list(native)
            for k,size in enumerate((rat(Q(1,10**7)),slope*rv,slope*r)):
                x,y,w=native[k];native[k]=(x,y,w+I(-size.h,size.h))
            native=tuple(native)
        return native,angular,native_residual

    def series(self,key,coordinate,which,half):
        N=self.N
        q,qp=coordinate
        times,initial=self.controls[key]
        c=initial if which is None else times[which]
        p=self.spaces[key]
        radial=[p.radial(one,c) for one in q]
        value,der,_=[N.T.stack(a) for a in zip(*radial)]
        cs,sn,angular=self.tables[key,half]
        def cylindrical(v):
            x,y,z=v
            return (x*cs+y*sn,-x*sn+y*cs,z)
        raw=tuple(cylindrical(N.T.series(c,angular[b])) for c,b in
                  ((value,0),(der*qp,0),(value,1)))
        p,r,u=self.padding[key]
        r=r*N.sign_abs(qp)
        # qp was expanded for multiplication of the Fourier control tensor.
        r=N.I(r.l[...,0],r.h[...,0])
        return tuple(tuple(t+N.I(-s.h,s.h) for t in jet) for jet,s in zip(raw,(p,r,u)))

    def full_angle(self,halves,nr):
        import numpy as np
        N=self.N;n=self.n
        def join(a,b):
            av=np.broadcast_to(a.l,(nr,n));bv=np.broadcast_to(b.l,(nr,n))
            ah=np.broadcast_to(a.h,(nr,n));bh=np.broadcast_to(b.h,(nr,n))
            return N.I(np.concatenate((av,bv),axis=1),np.concatenate((ah,bh),axis=1))
        def tree(a,b):
            return join(a,b) if hasattr(a,'l') else tuple(tree(x,y) for x,y in zip(a,b))
        return tree(*halves)

    def shifted(self,p,idx):
        import numpy as np
        N=self.N;n2=2*self.n
        if n2%(6*self.nt):
            raise ValueError('2*n_half must be a multiple of 6*n_time')
        step=n2//(6*self.nt)
        # H is the physical binary endpoint close to pi/3. One extra bin on
        # either side covers this tiny difference uniformly even at a seam.
        if n2>2**30:raise ValueError('too many angles for single-bin endpoint padding')
        start=idx*step-1;stop=(idx+1)*step+1
        def run(a):
            if not hasattr(a,'l'):return tuple(run(t) for t in a)
            low=np.minimum.reduce([np.roll(a.l,-z,axis=1) for z in range(start,stop+1)])
            high=np.maximum.reduce([np.roll(a.h,-z,axis=1) for z in range(start,stop+1)])
            return N.I(low,high)
        return run(p)

    def batch(self,j,sub,law):
        import numpy as np
        N=self.N
        coord=self.coordinates(j,sub)
        n0,osc0,rem0=self.full_angle([self.native_uncentred(j,sub,k) for k in range(2)],len(sub))
        f0=self.full_angle([self.series('discovery',coord,None,k) for k in range(2)],len(sub))
        # At h=0 all fixed refinement layers vanish literally. The surviving
        # discovery control is already part of the frozen initial metric.
        maxima={key:np.zeros(len(sub)) for key in law.outputs}
        for it in range(self.nt):
            native0,osc_at0,rem_at0,delta0=self.shifted((n0,osc0,rem0,f0),it)
            ndiff=jets_subtract(osc_at0,osc0)
            rd=tuple(x-y for x,y in zip(rem0,rem_at0))
            q={key:self.full_angle([self.series(key,coord,it,k) for k in range(2)],len(sub))
               for key in self.spaces}
            fields=law.position_layers(j,sub,q,delta0,ndiff)
            for key,dh in fields.items():
                value=corrected_bound(n0[1:],native0[1:],dh[1:],delta0[1:],N.S,N.rat,rd,jets_scale(-1,ndiff)[1:])
                if not np.all(np.isfinite(value)):
                    raise ArithmeticError('nonfinite true spectrum')
                maxima[key]=np.maximum(maxima[key],np.max(value,axis=1))
        return maxima


def fixed_interval_cover(model,law,nr,maxdepth,requested):
    """Split at analytic meridian and shoulder knots; account for all angular/time bins per row."""
    from fractions import Fraction as Q
    from collections import defaultdict
    import numpy as np
    import json
    S=model.N.S
    if nr<8 or maxdepth<0 or requested<=0:raise ValueError('invalid cover parameters')
    physical_knots=[S.d*k/16 for k in range(1,17)]
    pending={}
    for j in range(8):
        cuts=sorted(set([Q(i,nr) for i in range(nr+1)]+physical_knots+list(law.cuts(j))))
        if j in (0,5):
            cuts=sorted(set(cuts)|{a for a,b,pc,pm in model.native.root.pieces})
        if cuts[0]!=0 or cuts[-1]!=1:raise ValueError('cut outside the canonical chart')
        pending[j]=list(zip(cuts,cuts[1:]))
    mass=Q();paid={key:Q() for key in law.outputs}
    for level in range(maxdepth+1):
        todo=defaultdict(list);badmass=Q();unresolved={key:Q() for key in law.outputs}
        npaid=0;nrows=0;worst=None
        for j,rows in pending.items():
            groups=defaultdict(list)
            cuts=sorted(physical_knots+list(law.cuts(j)))
            for a,b in rows:
                groups[tuple(b<=z for z in cuts)].append((a,b))
            for group in groups.values():
                for k in range(0,len(group),4):
                    sub=group[k:k+4]
                    vals=model.batch(j,sub,law)
                    for i,(a,b) in enumerate(sub):
                        nrows+=1
                        up={key:Q(float(u[i])) for key,u in vals.items()}
                        cell=max(up.values())
                        if worst is None or cell>worst[0]:worst=(cell,j,a,b)
                        if cell<=requested:
                            npaid+=1;mass+=b-a
                            for key in law.outputs:paid[key]=max(paid[key],up[key])
                        else:
                            badmass+=b-a;m=(a+b)/2
                            todo[j].extend(((a,m),(m,b)))
                            for key in law.outputs:unresolved[key]=max(unresolved[key],up[key])
        if mass+badmass!=8:raise ArithmeticError('missing material rows')
        # Even an unresolved row carries its finite certified bound on the
        # current partition. 'unresolved' refers to the requested target.
        result=dict(level=level,radial_rows_this_pass=nrows,paid_new=npaid,paid_mass=str(mass),
                    unresolved_mass=str(badmass),whole_upper={
                        k:str(max(paid[k],unresolved[k])) for k in law.outputs},
                    worst=None if worst is None else [str(v) for v in worst])
        print(json.dumps(result),flush=True)
        if not todo:return result
        pending=todo
    return result


class Law:
    def __init__(self, a,b,enriched,source_a,source_b):
        self.a,self.b,self.enriched=a,b,enriched
        self.outputs=(a.physical,b.physical,enriched.physical)
        self.source_a=source_a
        self.source_b=source_b

    def cuts(self,j):
        return (Fraction(1,2),)

    def weight(self,j,sub,width,N):
        I=N.I;rat=N.rat
        if j in (1,4,6,7):return I(1),I(0)
        v=N.S.rows([N.S.box(a,b) for a,b in sub])
        # For original C493 coordinates, the four curved charts all have
        # their fixed shoulder at v=0 and the opposite end at v=1.
        y=1-v/rat(width)
        import numpy as np
        y=I(np.clip(y.l,0.,1.),np.clip(y.h,0.,1.))
        # Monotonicity of the quintic bounds the value by its two endpoints.
        def value(s):return s.square()*s*(10-15*s+6*s.square())
        w=I(value(I(y.l)).l,value(I(y.h)).h)
        d=-30*(y*(1-y)).square()/rat(width)
        return w,d

    def position_layers(self,j,sub,q,d0,gap):
        N=self.N
        h=q['discovery'];z=q['anchored'];en=q['enriched']
        def member(steps):
            result=h
            for method,alpha,width in steps:
                aa=N.rat(alpha)
                if method=='zero-time-Legendre':
                    result=jets_add(result,jets_scale(aa,z))
                elif method=='stationary-shoulders':
                    w,d=self.weight(j,sub,width,N)
                    result=stationary(result,d0,gap,aa*w,aa*d)
                else:raise ValueError('unrecognized physical composition')
            return result
        a,b=member(self.source_a),member(self.source_b)
        return dict(zip(self.outputs,(a,b,jets_add(b,jets_scale(N.rat(self.enriched.alpha),en)))))

def steps(f):
    if f.method not in ('zero-time-Legendre','stationary-shoulders'):
        raise ValueError('wrong registered physical layer')
    row=[(f.method,f.alpha,f.width)]
    wrapped=f.parent.parent
    if hasattr(wrapped,'method'):return steps(wrapped)+row
    return row


def main():
    import argparse,json,sys
    from importlib import import_module as module
    from pathlib import Path
    import numpy as np
    p=argparse.ArgumentParser()
    for k in ('factory','root','exterior','reference'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--angle-half',type=int,default=96);p.add_argument('--time',type=int,default=8)
    p.add_argument('--radial',type=int,default=24);p.add_argument('--arc',type=int,default=2048)
    p.add_argument('--depth',type=int,default=0);p.add_argument('--goal',type=Fraction,default=Fraction(1,200))
    p.add_argument('--fixture',action='store_true')
    a=p.parse_args()
    Y=module('3f95_r262_c493_period_endpoint_boxes');N=Y.N
    X=module('3f95_r262_frozen_physical_composition');Z=module('3f95_r262_enriched_fixed_waist_basis')
    root=a.root;ca=root/'fields/field-0.npz'
    src=Y.EndpointShape(a.factory,ca,a.exterior,a.reference,a.arc)
    if src.initial!='2340801b43ca697fed059cdf1247e59e1eb596681376b4a208643ea56f1756b1':raise ValueError('incorrect frozen initial metric')
    H=Fraction(float(src.float_family.space.time_endpoint))
    if len(src.float_family.controls.shape)!=4 or max(abs(Fraction(float(t))/3-H) for t in
            (N.S.D.PI.l,N.S.D.PI.h))>Fraction(1,2**49):
        raise ValueError('unexpected discovery time allocation')
    def reopen(sub):
        path=root/sub/'physical-layer.json'
        return X.chain(path,src.float_family,(a.factory,ca))
    aa=reopen('composed-zero-time-Legendre-stationary-shoulders')
    bb=reopen('composed-stationary-shoulders-zero-time-Legendre')
    new=root/'enriched-96-12-6.npz'
    meta=json.loads((root/'enriched-selected/enriched-definition.json').read_bytes())
    ee=Z.Family(bb,new,Fraction(*meta['exact_scale']))
    if (meta['physical']!=ee.physical or meta['initial_metric']!=src.initial or
        N.D.rank.file_sha(new)!=meta['direction_archive'] or
        N.D.rank.file_sha(root/'composed-stationary-shoulders-zero-time-Legendre/physical-layer.json')!=meta['parent_definition_sha']):
        raise ValueError('incorrect full enriched physical identity')
    if aa.parent.parent.method!='zero-time-Legendre' or bb.method!='zero-time-Legendre' or not np.array_equal(aa.parent.parent.controls,bb.controls):
        raise ValueError('expected the common literal zero-initial direction at the two different levels')
    law=Law(aa,bb,ee,steps(aa),steps(bb));law.N=N
    spaces={'discovery':src.correct,'anchored':N.PeriodicSpace(legendre_controls(bb.controls,'anchored')),
            'enriched':N.PeriodicSpace(legendre_controls(ee.control,'tau-legendre'))}
    model=MeridionalBoxes(src,spaces,a.angle_half,a.time,N)
    print(json.dumps(dict(initial=src.initial,physical=law.outputs,meridian_arc_panels=a.arc,
        radial=a.radial,angular_total=2*a.angle_half,time_count=a.time,depth=a.depth)),flush=True)
    if a.fixture:
        comparisons=0;miss=0.
        for j,v in enumerate([Fraction(3,10),Fraction(3,7),Fraction(57,87),Fraction(5,13),
                              Fraction(9,10),Fraction(39,40),Fraction(2,5),Fraction(3,5)]):
            xj,x0,dx=material_chart(j);x=float(x0+dx*v)
            sub=[(v,v)];coord=model.coordinates(j,sub);vals=model.batch(j,sub,law)
            raw,osc,_=model.full_angle([model.native_uncentred(j,sub,k) for k in range(2)],1)
            ref=model.full_angle([model.series('discovery',coord,None,k) for k in range(2)],1)
            for tau,ph in ((.007,.013),(.417,.789),(.934,4.85)):
                h=tau*ee.space.time_endpoint;u=ph+h;it=int(tau*a.time);iu=int(ph*2*a.angle_half/(2*np.pi))
                shifted,ref0=model.shifted((osc,ref),it)
                q={key:model.full_angle([model.series(key,coord,it,k) for k in (0,1)],1) for key in spaces}
                fields=law.position_layers(j,sub,q,ref0,jets_subtract(shifted,osc))
                for f in (aa,bb,ee):
                    actual=f.six(xj,[x],[u],h);init=f.six(xj,[x],[u],0.)
                    true=Z.rows(init,actual)[0][0,0]
                    if not 0<=true<=vals[f.physical][0]:raise ArithmeticError(('actual fixed spectral point',j,true,vals[f.physical][0]))
                    for k,box in enumerate(jets_add(raw,fields[f.physical])):
                        xx,yy,zz=actual[k,0,0,:]*(float(dx) if k==1 else 1.)
                        value=(xx*np.cos(u)+yy*np.sin(u),-xx*np.sin(u)+yy*np.cos(u),zz)
                        for v0,z in zip(value,box):
                            miss=max(miss,float(z.l[0,iu])-v0,v0-float(z.h[0,iu]));comparisons+=1
        if miss>1e-11:raise ArithmeticError(('Cartesian material-jet mismatch',miss))
        print(json.dumps(dict(checked_all_eight_charts=True,position_and_tangent_components=comparisons,
            max_distance_to_directed_box=miss)),flush=True)
        return
    fixed_interval_cover(model,law,a.radial,a.depth,a.goal)


if __name__=='__main__':main()

