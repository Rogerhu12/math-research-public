"""Transfer the retained true-point enclosures through the actual height splines, angular fields and cap-neighborhood maps."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
import time
import numpy as np
from flint import arb,ctx
import r940_evaluate_each_actual_polar_sample_in_the_guarded_spindle_product_and_enclose_its_true_sixteen_cartesian_witnesses as caps

old,ex=caps.old,caps.ex
pre=old.pre
hull=pre.hull
dot,add,sub,scale=old.flow.dot,old.flow.add,old.flow.sub,old.flow.scale


def vec(v):return [ex(a.item() if isinstance(a,np.generic) else a) for a in v]


def endpoints(x):
    l,u=pre.output_box([x]);return Q(l[0]),Q(u[0])


def cap_min_z(pose,alpha):
    # An analytic integral enclosure on the entire hard disk, including all points used by its sampled cutoff.
    # For any signed eta, E(eta)=eta-h^2 int sin^2/(1+sqrt(1-h^2 sin^2)). Bound only this last reciprocal.
    pi=arb.pi();ss=pose.S*pose.h;b=pose.beta;a=pose.axis
    cross=b[0]*a[1]-b[1]*a[0];v=hull(ex(1)/2,1/(1+(1-pose.h**2*alpha.sin()**2).sqrt()))
    def coord(theta,u):
        eta=(theta.sin()*u.cos()).asin();p=(theta.tan()*u.sin()).atan()/pose.h
        E=eta-pose.h**2*(eta/2-(2*eta).sin()/4)*v
        return pose.pole[2]+pose.S*E*a[2]+ss*eta.cos()*p.sin()*cross+ss*(eta.cos()*p.cos()-1)*b[2]
    lower=None
    for i in range(16):
        theta=hull(alpha*i/16,alpha*(i+1)/16)
        for j in range(96):
            u=hull(pi*j/48,pi*(j+1)/48)
            l=endpoints(coord(theta,u))[0];lower=l if lower is None else min(lower,l)
    # The rim itself is sampled at integral multiples of 2pi/192. Its minimum is an upper bound.
    upper=min(endpoints(coord(alpha,pi*j/24))[1] for j in range(48))
    return hull(ex(lower),ex(upper))


def gate_between(x,low,width):return caps.step((x-ex(low))/ex(width))


def cover():
    return ex(1.49)*ex(.723)/58+ex(1.49)*ex(.723).sin()*hull(ex(np.pi),arb.pi())/192


def spline(z,grid,control):
    # De Boor on each intersected true span; a zero continuation supplies both exterior intervals.
    k=list(map(lambda q:Q(float(q)),grid));lo,hi=endpoints(z)
    if hi<k[0] or lo>k[-1]:return ex(0)
    values=[ex(0)]*3+[ex(v) for v in control]+[ex(0)]*3
    knots=[k[0]]*5+k+[k[-1]]*5
    if len(values)+6!=len(knots):raise ArithmeticError('Different B5 normalization')
    pieces=[ex(0)] if lo<k[0] or hi>k[-1] else []
    for i in range(5,len(values)):
        l,u=max(lo,knots[i]),min(hi,knots[i+1])
        if l>u or knots[i]>=knots[i+1]:continue
        zz=hull(ex(l),ex(u));v=list(values[i-5:i+1])
        for m in range(1,6):
            for j in range(5,m-1,-1):
                n=i-5+j;theta=(zz-ex(knots[n]))/ex(knots[n+6-m]-knots[n])
                v[j]=v[j-1]+theta*(v[j]-v[j-1])
        pieces.append(v[5])
    if not pieces:raise ArithmeticError('Empty B5 chamber')
    out=pieces[0]
    for v in pieces[1:]:out=hull(out,v)
    return out


def height_group(X,stage,j,minz):
    g=gate_between(minz-cover(),stage.grid[-1],stage.pad)
    for C in stage.groups:
        co=C[j]
        if not np.any(co):continue
        if not X[2]>0:raise ArithmeticError('Unexpected change of hemisphere')
        a,b,c=[spline(X[2],stage.grid,v) for v in np.split(co,3)]
        X=[X[0]*(1+g*a),X[1]*(1+g*b),X[2]+g*c]
    return X


def angular_group(X,stage,j,minz):
    for idx,U,coeff,e in stage.records:
        if idx!=j:continue
        if not X[2]>0:raise ArithmeticError('Unexpected change of hemisphere')
        gate=gate_between(minz-cover(),U.grid[-1],.012)
        h=[spline(X[2],U.grid,v) for v in coeff.reshape(U.radial,-1).T]
        if all(a==0 for a in h):continue
        rr=(X[0]**2+X[1]**2).sqrt()
        if rr<=ex(U.radius[0]):continue
        if rr.contains(0):raise ArithmeticError('Unresolved angular axis')
        # The reference radius thresholds are exact stored reals. Enclose the exact difference as well.
        chi=caps.step((rr-ex(U.radius[0]))/hull(ex(U.radius[1])-ex(U.radius[0]),ex(float(U.radius[1]-U.radius[0]))))
        B,C=[ex(1)],[ex(0)];cos,sin=X[0]/rr,X[1]/rr
        for _ in range(max(map(abs,U.freq))):B.append(B[-1]*cos-C[-1]*sin);C.append(C[-1]*cos+B[-2]*sin)
        value=sum((a*(B[n] if n>=0 else C[-n]) for a,n in zip(h,U.freq,strict=True)),ex(0))
        X=add(X,scale(gate*chi*value,vec(e)))
    return X


def scalar_group(X,records,j,minz,extra_guard=False):
    for idx,fields,owner,coeff,groups in records:
        if idx!=j:continue
        raw=X;delta=vec([0,0,0])
        for f,c in zip(fields,coeff,strict=True):
            if not c:continue
            r=ex(f.r);d=sub(raw,vec(f.C));s=dot(d,d)
            if s>=r*r:continue
            u=old.prior.pos(1-s/(r*r));v=dot(vec(f.v),d)
            if f.mode not in (0,1,2):raise ArithmeticError('Unknown compact field')
            w=[r*r,r*v,v*v/2][f.mode]
            if extra_guard:g=hull(ex(0),ex(1))
            elif minz-ex(f.C[2])-cover()-r>=ex(.01)+ex(.016):g=ex(1)
            else:g=hull(ex(0),ex(1))
            delta=add(delta,scale(ex(c)*g*w*u**5,vec(f.e)))
        X=add(raw,delta)
    return X


def jet_groups(X,stage,j,minz):
    for idx,groups in stage.records:
        if idx!=j:continue
        for group in groups:
            delta=vec([0,0,0])
            for C,r,n,L,B in group:
                d=sub(X,vec(C));R=ex(r);sq=dot(d,d)
                if sq>=R*R:continue
                q=old.prior.pos(1-sq/(R*R))**5
                Bv=[dot(vec(row),d) for row in B];Lv=[dot(vec(row),d) for row in L]
                v=add(Lv,scale(dot(d,Bv)/2,vec(n)))
                g=ex(1) if minz-ex(C[2])-cover()-R>=ex(.006)+ex(.014) else hull(ex(0),ex(1))
                delta=add(delta,scale(q*g,v))
            X=add(X,delta)
    return X


def main(cfg,src,out):
    tic=time.perf_counter();ctx.prec=176
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=old.pre.original.movie.Movie(pc,src)
    saved=json.loads((src/'directed-spindle-witness-positions-after-the-actual-discrete-polar-product.json').read_text());results=[]
    for R in saved:
        j=R['index'];t=M.ts[j];_,chain,_=old.pre.original.map_nodes(M,j)
        if not R['matching'] or t<=chain[17].op['first_positive_time'] or any(w[0]<t<w[2] for w,fs,c in chain[16].layers):
            raise ArithmeticError('A supposedly dormant early-only stage is active')
        pose=old.flow.translated_pose(chain,t);minz=cap_min_z(pose,ex(chain[18].support.p.raw.right.alpha))
        with np.load(src/f'actual-upstream-source-charts-and-physical-jets-of-excluded-point-sets-{j}.npz') as z:
            nodes={l:z[f'level_{l}_X'] for l in range(10,18)}
        points=[];stages={}
        for pt in R['points_by_original_material_seed']:
            k=pt['id'];b=pt['boxes'][-1]
            X=[hull(ex(float.fromhex(l)),ex(float.fromhex(u))) for l,u in zip(b['lower'],b['upper'],strict=True)]
            outbox=[]
            for level in range(17,9,-1):
                node=chain[level]
                if level==15:X=height_group(X,node,j,minz)
                if level==14:X=angular_group(X,node,j,minz)
                if level in (12,13):X=scalar_group(X,node.records,j,minz)
                if level==11:X=jet_groups(X,node,j,minz)
                if level==10:X=scalar_group(X,node.stages,j,minz,True)
                b=pre.record(X,nodes[level][k]);b['level']=level;outbox.append(b)
                stages[level]=max(stages.get(level,0),b['error_upper_display'])
            points.append(dict(id=k,boxes=outbox))
        row=dict(index=j,levels=list(range(17,9,-1)),points_by_original_material_seed=points,max_errors=stages,
                 entire_cap_lower_height=str(endpoints(minz)[0]),sample_cap_minimum_upper=str(endpoints(minz)[1]))
        results.append(row)
        (out/'directed-original-spindle-positions-after-eight-height-angular-and-focal-ancestors.json').write_text(json.dumps(results))
        print('REGISTERED_NEXT_EIGHT_SPINDLE_POSITIONS',json.dumps({k:v for k,v in row.items() if k!='points_by_original_material_seed'}),flush=True)
    (out/'directed-original-spindle-positions-after-eight-height-angular-and-focal-ancestors.json').write_text(json.dumps(results))
    (out/'summary.json').write_text(json.dumps(dict(seconds=time.perf_counter()-tic,rows=[{k:v for k,v in r.items() if k!='points_by_original_material_seed'} for r in results])))


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
