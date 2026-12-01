"""Solve all physical q151 height modes on a fixed log-periodic polar annulus.

The native deep endpoint supplied here is its zero-height derivative. Output
states always identify that boundary approximation and report its full height.
"""
import argparse
from fractions import Fraction as Q
import json
import math
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_bvp

Q20 = Path(__file__).resolve().parents[2] / 'resume_605683e0/q20'
sys.path.insert(0, str(Q20))
import twofold_micro_floquet as fl
from regular_cap_darboux import R, W, digest
from regular_flat_inputs import values
from regular_tensor_cap import polynomials
from threefold_micro_annulus import Annulus as PhysicalAnnulus

SOURCES = ('8a22e8937614ee28c619a33ca5a3c5afa95e1cb581bdb6c92a9a315a01decc07',
           '0f843b2eff12fefc130f98cb6086d5b57ae8ae403507a7413e7007e49b2cbf77',
           '96e791d463e1a2a6647ceccb3ffe1ea1f1303bfdcb2e1ae09f806cc14654958e')

def cells_for(a):
    cells=[]
    def append(d,left,right):
        d=Q(str(d)); x=cells[-1][1] if cells else Q(0)
        l,dl,ddl=left; h,dh,ddh=right
        cells.append((x,x+d,[l,l+d*dl/5,l+2*d*dl/5+d*d*ddl/20,
                               h-2*d*dh/5+d*d*ddh/20,h-d*dh/5,h]))
    def c(v):return (v,Q(0),Q(0))
    hi=Q(str(a.high));lo=hi/Q(str(a.ratio));alpha=fl.AA
    append(1.6,(alpha,-alpha,alpha),c(hi))
    for _ in range(a.cycles):
        append(a.top,c(hi),c(hi));append(a.fall,c(hi),c(lo))
        append(a.bottom,c(lo),c(lo));append(a.rise,c(lo),c(hi))
    last=c(hi)
    terminals=json.loads(a.exit_cells) if a.exit_cells else [[None,a.connector]]
    for i,piece in enumerate(terminals):
        value,width=piece[:2]
        edge=fl.regular(Q(a.outer)) if i==len(terminals)-1 else c(Q(str(value)))
        if len(piece)==2:
            append(width,last,edge)
        elif len(piece)==4 and i<len(terminals)-1 and last[1:]==(0,0):
            # Interpolate the ordinary quintic drop with a piecewise-polynomial
            # near-uniform rate. All three pieces have common two-jets.
            blend,e=map(lambda v:Q(str(v)),piece[2:]);d=Q(str(width))
            if not (0<=blend<=1 and 0<e<Q(1,2)):raise ValueError('Invalid rounded transition')
            delta=edge[0]-last[0];base=last[0];rate=1/(1-e)
            prev=Q(0);jet=last
            for z in [e,1-e,Q(1)]:
                v=10*z**3-15*z**4+6*z**5;vp=30*z*z*(1-z)**2;vpp=60*z*(1-z)*(1-2*z)
                alt=rate*(z-e/2) if z<1 else Q(1);altp=rate if z<1 else Q(0)
                target=(base+delta*((1-blend)*v+blend*alt),
                        delta*((1-blend)*vp+blend*altp)/d,delta*(1-blend)*vpp/d**2)
                append(d*(z-prev),jet,target);prev=z;jet=target
        else:raise ValueError('Expected [a,width] or an interior [a,width,blend,rounding]')
        last=edge
    if getattr(a,'exit_jets',None):
        jets=json.loads(a.exit_jets)
        if len(jets)!=len(terminals) or any(len(row)!=2 for row in jets) or any(jets[-1]):raise ValueError('Exterior metric must retain its own two-jet')
        index=1+4*a.cycles;previous=(Q(0),Q(0))
        for piece,current in zip(terminals,jets,strict=True):
            current=tuple(Q(str(z)) for z in current);count=3 if len(piece)==4 else 1
            if any(previous+current):
                x0=cells[index][0];span=cells[index+count-1][1]-x0
                # The unique quintic with zero values and the requested first
                # and second derivative increments at both ends, restricted
                # exactly to the existing smaller Bernstein cells.
                import math
                raw=[Q(0),span*previous[0]/5,2*span*previous[0]/5+span**2*previous[1]/20,-2*span*current[0]/5+span**2*current[1]/20,-span*current[0]/5,Q(0)]
                der=[5*(b-a)/span for a,b in zip(raw,raw[1:])];der2=[4*(b-a)/span for a,b in zip(der,der[1:])]
                def at(x):
                    z=(x-x0)/span
                    return [sum(v*math.comb(len(arr)-1,j)*z**j*(1-z)**(len(arr)-1-j) for j,v in enumerate(arr)) for arr in (raw,der,der2)]
                for j in range(index,index+count):
                    l,r,coef=cells[j];v,d,dd=at(l);b,e,ee=at(r);delta=r-l
                    change=[v,v+delta*d/5,v+2*delta*d/5+delta**2*dd/20,b-2*delta*e/5+delta**2*ee/20,b-delta*e/5,b]
                    cells[j]=(l,r,[old+extra for old,extra in zip(coef,change,strict=True)])
                    if min(cells[j][2])<=0:raise ValueError('No positive Bernstein enclosure on the perturbed metric')
            index+=count;previous=current
    return cells

class Annulus(PhysicalAnnulus):
    def __init__(self,mesh,H,D,n):
        self.ri,self.L,self.at,self.breaks=mesh
        self.M=M=len(H);self.H=H;self.n=n
        self.ms=2*np.arange(M+1);ang=2*np.pi*np.arange(n)/n
        self.co=np.cos(self.ms[:,None]*ang);self.si=np.sin(self.ms[:,None]*ang)
        self.dt=-self.ms[:,None]*self.si;self.dtt=-self.ms[:,None]**2*self.co
        self.project=self.co*np.r_[1,np.full(M,2)][:,None]/n
        self.U0=np.zeros(M);self.P0=np.zeros(M+1);self.J0=np.zeros((M+1,M));self.J0[1:]=np.diag(R*D)
        self.wi=self.ri*float(fl.AA);self.native=None;self.cache={};self.scale=1.
    def background(self,t):
        key=t.tobytes()
        if key not in self.cache:
            r=self.ri*np.exp(t); a,da=np.array([self.at(v) for v in t]).T
            if len(self.cache)>128:self.cache.clear()
            self.cache[key]=(r,r*a,1+da/a)
        return self.cache[key]
    def point(self,t,y):
        try:return super().point(t,y)
        except ValueError as e:raise FloatingPointError(str(e)) from e
    def audit(self,sol):
        values=super().audit(sol)
        # The shared threefold auditor's final slope conversion uses its own
        # dimensional W. The actual twofold rim has this metric's physical W.
        values['outer_slope']=(W*sol.y[self.M:,-1]).tolist()
        return values
    def bc(self,lo,hi):
        return np.r_[hi[:self.M]-self.scale*self.H/(R*W),lo[self.M:]-(self.P0+self.J0@(lo[:self.M]-self.U0))]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('tensor','field','basis','port','out'):p.add_argument('--'+k,type=Path,required=True)
    for name,default in [('high',1.5),('ratio',17),('top',.9),('bottom',.18),('fall',1.0),('rise',2.7),('connector',7.)]:
        p.add_argument('--'+name,type=float,default=default)
    p.add_argument('--exit-cells',help='JSON array of [terminal a, log-width]. The last terminal is the original regular two-jet.')
    p.add_argument('--exit-jets',help='Optional increments in [a prime, a double prime] at each exit control endpoint. Exterior stays fixed.')
    p.add_argument('--guard',type=Path,help='Original positive-domain Newton source from commit 46fe93d4b')
    p.add_argument('--outer',default='0.00001');p.add_argument('--cycles',type=int,default=10)
    p.add_argument('--modes',type=int,default=24);p.add_argument('--angles',type=int,default=256)
    p.add_argument('--tol',type=float,default=1e-6);p.add_argument('--scales',default='.0625,.125,.25,.4,.55,.7,.85,1')
    p.add_argument('--mesh',type=float,default=.09);p.add_argument('--max-nodes',type=int,default=5000)
    p.add_argument('--deep-boundary',type=Path,help='Verified complete finite nonlinear physical endpoint and derivative')
    p.add_argument('--restart',type=Path);args=p.parse_args();args.out.mkdir(exist_ok=True,parents=True)
    if args.guard:
        import importlib.util
        if digest(args.guard)!='6cb269210e609e1f49c20004be0ce3f9f68e43e47ab57eaf16bb9e56fa3be654':
            raise ValueError('The supplied guarded Newton differs from the tested source')
        spec=importlib.util.spec_from_file_location('q151_domain',args.guard);guard=importlib.util.module_from_spec(spec);spec.loader.exec_module(guard);guard.install()
    if not 1<=args.modes<=48:raise ValueError('Use a supported original even Fourier projection')
    for src,sha in zip((args.tensor,args.field,args.basis),SOURCES,strict=True):
        if digest(src)!=sha:raise ValueError('Expected the frozen q151 M20 Cartesian coefficients')
    poly,definition=polynomials(args.tensor,args.field,args.basis)
    assert definition['exact_common_cartesian_twojet']
    M=args.modes; modes=2*np.arange(1,M+1)
    H=np.array([float(values(poly[2,m],Q(1))[0]) for m in modes]); port=json.loads(args.port.read_text())
    assert port['config_sha256']==fl.CONFIG and len(port['D'])>=M
    if port['graph_sha256']!=fl.GRAPH:
        assert port['verified_prefix_graph_sha256']==fl.GRAPH and digest(args.port.with_name('graph.json.gz'))==port['graph_sha256']
    D=np.array(port['D'][:M]);cells=cells_for(args)
    # The imported radial routine takes its outer junction radius from this constant.
    fl.RO=Q(args.outer);radial=fl.numerical(cells)
    shape=[(str(x),str(y),list(map(str,c))) for x,y,c in cells];shape_key=__import__('hashlib').sha256(json.dumps(shape).encode()).hexdigest()
    model=Annulus(radial,H,D,args.angles);checker=Annulus(radial,H,D,max(2*args.angles,512))
    boundary=None
    if args.deep_boundary:
        nr=json.loads(args.deep_boundary.with_name('return.json').read_text())
        if not nr['verified'] or nr['boundary_sha256']!=digest(args.deep_boundary):raise ValueError('Unverified nonlinear deep endpoint')
        with np.load(args.deep_boundary) as z:
            if z['geometry'].item()!=shape_key:raise ValueError('The finite deep DN belongs to another metric')
            U,P,J,second=(z[key].copy() for key in ('U','P','J','physical_second'))
            if U.shape!=(M,) or P.shape!=(M+1,) or J.shape!=(M+1,M) or not all(np.isfinite(v).all() for v in (U,P,J,second)):
                raise ValueError('Incorrect complete scaled nonlinear response')
            for item in (model,checker):item.U0=U;item.P0=P;item.J0=J
            boundary=dict(field=z['source_field'].item(),packet=digest(args.deep_boundary),second=second)
    t=np.unique(np.r_[0.,np.linspace(0,model.L,math.ceil(model.L/args.mesh)+1),model.breaks]);V=np.zeros((2*M+1,len(t)))
    start=0.;previous=None
    if args.restart:
        with np.load(args.restart) as src:
            if src['geometry'].item()!=shape_key:raise ValueError('Cannot prolong from another metric')
            old=src['y'];m=(old.shape[0]-1)//2;start=float(src['scale']);t=src['x'].copy()
            if m>M:raise ValueError('Prolong only toward more Fourier modes')
            V=np.zeros((2*M+1,len(t)));V[:m]=old[:m];V[M:M+m+1]=old[m:];
    history=[]
    # Dense collocation and independent angular oversampling use the same metric.
    for i,scale in enumerate(map(float,args.scales.split(','))):
        model.scale=checker.scale=scale
        seed=V.copy()
        if previous is not None and start!=previous[0]:
            old_scale,old_t,old_y=previous
            seed += (scale-start)/(start-old_scale)*(V-np.array([np.interp(t,old_t,y) for y in old_y]))
        elif start>0:seed*=scale/start
        row=dict(scale=scale,modes=M,angles=model.n,physical_H2=float(H[0]*scale),metric=shape_key,
                 inner_boundary='zero-height derivative of original physical 1152-span response',root_tolerance=args.tol)
        try:
            sol=solve_bvp(model.rhs,model.bc,t,seed,fun_jac=model.jac,bc_jac=model.bc_jac,
                          tol=args.tol,bc_tol=min(1e-10,args.tol/100),max_nodes=args.max_nodes)
            report=checker.audit(sol);row.update(success=bool(sol.success),rms=float(max(sol.rms_residuals)),nodes=len(sol.x),audit=report,
                inner_normalized_U2=float(sol.y[0,0]),status=sol.message)
            if boundary:
                Y=sol.y[:,:1];at=np.array([0.]);A=model.background(at)[2][0]
                second=(model.wi/model.ri)*(model.rhs(at,Y)[M:,0]+A*Y[M:,0])
                row.update(inner_boundary='verified nonlinear 1152-span response plus its full tangent',
                           inner_response_reference=boundary['field'],inner_response_sha256=boundary['packet'],
                           inner_delta_U=float(np.max(abs(Y[:M,0]-model.U0))),
                           inner_delta_slope=float(model.wi*np.max(abs(Y[M:,0]-model.P0))),
                           inner_delta_second=float(np.max(abs(second-boundary['second']))))
            row['accepted']=bool(sol.success and row['rms']<=args.tol and report['bc']<=min(1e-10,args.tol/100) and min(report['min_D'],report['min_angular_denominator'])>0)
            path=args.out/f'field-{i:03d}.npz';np.savez_compressed(path,x=sol.x,y=sol.y,c=sol.sol.c,scale=scale,geometry=shape_key,Hphysical=scale*H)
            row['field_sha256']=digest(path)
            if row['accepted']:
                previous=(start,t,V); t=sol.x;V=sol.y;start=scale
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:row.update(accepted=False,error=repr(e))
        history.append(row);(args.out/'history.json').write_text(json.dumps(dict(geometry=shape,source_sha256=SOURCES,history=history),indent=2,allow_nan=False)+'\n')
        print({k:v for k,v in row.items() if k!='audit'}, {k:v for k,v in row.get('audit',{}).items() if k not in ('inner_H','inner_slope','outer_slope')},flush=True)
        if not row['accepted']:break

if __name__=='__main__':main()
