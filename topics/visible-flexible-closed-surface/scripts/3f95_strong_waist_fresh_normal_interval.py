"""Intervals for a literal fresh or registered normal R395 spacetime parent.

Each fresh shoulder receives its own R419 Gram and five Cartesian derivative
bounds. The two-band archive, every inner reflection, the four physical normal
germs and the optional world-Cartesian spacetime correction are then bound to
this exact material and physical identity.
"""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


def module(n):
    spec=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


C=module('3f95_strong_waist_spacetime_parent_choice')
digest=C.digest


def field_shape(shoulder,out):
    C.check_shoulder(shoulder)
    R=module('3f95_r262_waist_rolled_shape')
    P=R.proof
    n,m=8192,20
    table=R.angular.angular(n)
    gram=P.check(shoulder,table,P.samples(m),n,m)
    sha=digest(shoulder)
    if gram['field']!=sha:raise ValueError('incorrect shape input')
    R.FRACTIONAL_GRAM_LIMITS={sha:Q(gram['bound_upper'])}
    shape=R.bound(shoulder,table,R.stations(m),n,m)
    result=dict(field=sha,gram=gram,shape=shape,
                sources={x.__name__:digest(x.__file__) for x in (R,P,P.angular)},
                consumer=digest(__file__))
    out.write_text(json.dumps(result,sort_keys=True)+'\n')
    print(json.dumps(dict(stage='actual-shoulder-whole',shoulder=sha,report=digest(out),
        gram=gram['bound_upper'],five=shape['arrays_upper'],curvature=shape['principal_curvature_upper'])),flush=True)


class Base:
    def __init__(self,kind,seed,band,shape_file,n,*,expected_parent,expected_shape,arc=65536,angular_grid=6144):
        if kind not in ('fresh-normal','registered-normal') or n%12 or angular_grid%6:
            raise ValueError('explicit normal parent and compatible angular grids required')
        self.seed,self.band,self.kind=map(str,(seed,band,kind))
        self.space_factory=C.make_space(kind)
        self.space=self.space_factory(seed,band,12,2,1)
        self.physical=self.space.parent.physical_id
        if self.physical!=expected_parent or digest(shape_file)!=expected_shape:raise ValueError('physical input mismatch')
        report=json.loads(Path(shape_file).read_text())
        sha=digest(seed);self.seed_sha=sha;self.band_sha=digest(band)
        if report.get('consumer')!=digest(__file__) or not all(report[k]['field']==sha for k in ('gram','shape')) or report.get('field')!=sha:
            raise ValueError('shoulder report mismatch')
        p=module('3f95_r262_waist_rolled_shape')
        if report['sources']!={x.__name__:digest(x.__file__) for x in (p,p.proof,p.angular)}:raise ValueError('different mathematical receipt')
        self.derivatives=[Q(float(x)) for x in report['shape']['arrays_upper']]
        if len(self.derivatives)!=5 or min(self.derivatives)<0:raise ValueError('invalid directed five-jet bounds')
        A=self.A=module('3f95_strong_waist_rolled_spacetime_base')
        self.D=module('3f95_strong_waist_rolled_material_inverse_bounds')
        self.D.E=A.E;self.D.I=A.I;self.D.rat=A.rat
        self.developed=self.D.Developed(angular_grid)
        Z=module('3f95_strong_waist_rolled_normal_marker_bounds').budget()
        if not (Z['mark_height_upper']<5.666e-9 and Z['mark_gradient_upper']<.000116
                and Z['mark_hessian_upper']<.1353 and Z['normal_hessian_upper']<9200):
            raise ValueError('different normal surface or mark estimates')
        with np.load(band,allow_pickle=False) as f:
            if str(f['radial'])!='clamped-two-bands' or int(f['equator_multiplicity'])!=3:
                raise ValueError('different spline definition')
            c=f['c']
            if str(f['physics'])!=sha or not np.isfinite(c).all():raise ValueError('different shoulder or invalid bands')
            coeff=hashlib.sha256(c.tobytes()).hexdigest()
        if coeff!=self.space.identity()['parent_coefficients']:raise ValueError('different literal band coefficients')
        # A holds a private dependency graph for this object. read_edges
        # performs its directed Fourier calculation again on these actual bytes.
        A.E.expected=sha;A.EXPECTED=self.band_sha;A.FIELD=coeff
        self.old=A.RolledBase(seed,band,n,arc)
        self.old.shoulder=self.shoulder
        self.n=n;self.root=self.old.root
        ids=np.arange(n)
        self.theta=A.I((A.E.PI*A.I(2*ids-1)/n).l,(A.E.PI*A.I(2*ids+1)/n).h)

    def shoulder(self,r,ids,j):
        A=self.A
        d1,d2,d3,d4,d5=self.derivatives
        # At the exact inlet, the D3 horizontal difference has zero mean.
        # Its angle derivative is bounded by d2; integrating along the shorter
        # circular arc and averaging gives (pi/2)*d2. The analytic centered
        # inlet height obeys |gamma_z| < .005324 from alpha=1/64.
        xy=Q(11,7)*d2+Q(48,1000)*d1
        height=Q(5324,10**6)+Q(48,1000)*d1
        def envelope(q):return A.I(np.zeros(len(ids)))+A.pm(q)
        V=[1+envelope(d1),envelope(d1),envelope(d1)]
        U=[envelope(d2),r+envelope(d2),envelope(d2)]
        P=[r+envelope(xy),envelope(xy),A.rat(A.S.c*A.S.fz)+envelope(height)]
        return A.reflect(A.chart_scale([P,V,U,[envelope(d3)]*3,
                    [(x+envelope(d4))/r for x in U],[-r*x+envelope(d5) for x in V]],A.rat(Q(3,25))),j>=3)

    def edge_delta(self,r,ids):
        A=self.A
        tab=self.old.edges[0]
        h=A.U.hermite((r-A.rat(A.U.r0))*A.rat(1/(A.U.inside-A.U.r0)),A.U.inside-A.U.r0)
        return [[sum((h[i][m]*tab[m][d][k][ids] for m in range(3)),A.I(0)) for k in range(3)] for i,d in A.U.ords]

    def jets(self,j,a,b,ids=None,marks=True):
        A=self.A;I=A.I
        a,b=Q(a),Q(b)
        if ids is None:ids=np.arange(self.n)
        ids=np.asarray(ids,dtype=int);theta=self.theta[ids]
        if not 0<=a<b<=1 or any(a<q<b for q in A.BREAKS):raise ValueError(('subdivide at known chart breaks',a,b))
        if j not in range(6) or np.any(ids<0) or np.any(ids>=self.n):raise ValueError('invalid chart or angle')
        if j in (1,4) and b<=Q(1,6):
            r=1+A.rat(Q(3,25))*A.S.box(a,b)
            z=I(np.zeros(len(ids)));plane=[[r,z,A.rat(A.S.c*A.S.fz)],[1+z,z,z],[z,r,z],[z,z,z],[z,1+z,z],[-r,z,z]]
            actual=A.add(plane,self.developed.jets(r,theta))
            if marks and a<Q(13,120) and b>Q(7,120):
                e=A.rat(Q(5666,10**12));g=A.rat(Q(117,10**6));H=A.rat(Q(136,1000))
                # Product rule in the flat material plane and its exact polar map.
                for row,margin in zip(actual,(e,g,r*g,H,r*H+g,r.square()*H+r*g)):
                    for k in range(3):row[k]=row[k]+I(-margin.h,margin.h)
            return A.reflect(A.chart_scale(actual,A.rat(Q(3,25))),j>=3)
        base=self.old.jets(j,a,b,ids,marks=False)
        if j not in (2,3):return base
        _,nat=A.U.radial_root([(a,b)],'inner',self.root,b<=A.S.d);R,rv,rr=nat[:3]
        band=self.old.bands[1]
        phi=(self.old.phi[0][ids],self.old.phi[1][ids],[v[:,ids] for v in self.old.phi[2]])
        for slope,weight in ((Q(1,5),Q(25,3)),(Q(1,2),Q(-8)),(Q(2),Q(2,3))):
            k=A.rat(slope);rf=1+k*(1-R);end=A.rat(Q(51,50))
            if rf.l.item()>end.h:continue
            r=I(max(rf.l.item(),1),min(rf.h.item(),end.h))
            if r.l.item()>r.h.item():raise ArithmeticError('invalid reflected collar range')
            dev=self.developed.jets(r,theta)
            edge=self.edge_delta(r,ids)
            diff=A.reflect([[x-y for x,y in zip(p,q)] for p,q in zip(dev,edge)],j==3)
            q=(end-r)/band.arc.length;dq=-I(1)/band.arc.length
            if j==3:q=1-q;dq=-dq
            co,d,dd=band.cell(q)
            old_band=A.T.jets((co[None,:,:],d[None,:,:]*dq,dd[None,:,:]*dq.square()),phi)
            delta=[[x-y for x,y in zip(p,q)] for p,q in zip(diff,old_band)]
            if rf.h.item()>end.l:
                delta=[[I(np.minimum(v.l,0),np.maximum(v.h,0)) for v in row] for row in delta]
            d=-k*rv;dd=-k*rr
            p,v,u,acc,mix,sec=delta
            pulled=[p,A.U.scales(d,v),u,A.U.add(A.U.scales(d.square(),acc),A.U.scales(dd,v)),A.U.scales(d,mix),sec]
            base=A.add(base,[A.U.scales(A.rat(weight),w) for w in pulled])
        return base

    def with_block(self,*args,**kwargs):
        return self.A.RolledBase.with_block(self,*args,**kwargs)

    def correction(self,path,expected):
        with np.load(path,allow_pickle=False) as z:
            n,m,d=[int(z[k]) for k in ('spans','modes','time_degree')]
        space=self.space_factory(self.seed,self.band,n,m,d)
        if space.parent.physical_id!=self.physical:raise ValueError('different spacetime parent')
        c=C.R.load_field(path,space,observe=True)
        if hashlib.sha256(np.asarray(c,dtype='<f8').tobytes()).hexdigest()!=expected:raise ValueError('wrong correction digest')
        return c,n,m,d


def fixture(o):
    base=Base(o.kind,o.seed,o.band,o.shape,96,expected_parent=o.parent_id,expected_shape=o.shape_sha,
              arc=4096,angular_grid=3072)
    ids=np.array([0,1,7,19,32,60,95]);A=base.A;count=0;err=-np.inf
    # Deliberately include marked points, transitions, the reflected jets on
    # both returns and the actual M108 shoulder interior.
    for j in range(6):
        for a0 in ('.004','.039','.081','.111','.19','.31','.69','.915'):
            a=Q(a0);b=a+Q(1,30000);v=float((a+b)/2);rev=j in (0,1,3)
            jets=base.jets(j,a,b,ids)
            for h,off in ((0.,.19),(.37,-.3),(np.pi/3,.41)):
                u=(ids+off)*2*np.pi/base.n+h
                real=base.space.parent.six(j,[1-v if rev else v],u,h)
                for row,x,(i,_) in zip(jets,real,A.U.ords):
                    X,Y,Z=x[0].T*((-1)**i if rev else 1)
                    for box,value in zip(row,(X*np.cos(u)+Y*np.sin(u),-X*np.sin(u)+Y*np.cos(u),Z)):
                        err=max(err,float(np.max(np.maximum(box.l-value,value-box.h))));count+=len(ids)
    if err>3e-12:raise ArithmeticError(('fresh six-jet escaping directed interval',err))
    print(json.dumps(dict(stage='fresh-six-chart-interval-fixture',physical=base.physical,count=count,escape=err)),flush=True)


def main():
    p=argparse.ArgumentParser();sp=p.add_subparsers(dest='action',required=True)
    q=sp.add_parser('shape');q.add_argument('seed',type=Path);q.add_argument('out',type=Path)
    q=sp.add_parser('fixture');q.add_argument('kind',choices=('fresh-normal','registered-normal'))
    for k in ('seed','band','shape'):q.add_argument(k,type=Path)
    q.add_argument('--parent-id',required=True);q.add_argument('--shape-sha',required=True)
    o=p.parse_args()
    if o.action=='shape':field_shape(o.seed,o.out)
    else:fixture(o)


if __name__=='__main__':main()
