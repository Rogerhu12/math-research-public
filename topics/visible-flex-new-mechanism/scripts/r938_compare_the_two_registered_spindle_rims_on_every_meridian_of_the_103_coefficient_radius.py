"""Use the two retained spindle rims on all their registered meridians to test one exact radius.

The radial functions and hard-end poses are separate inputs. Changing the
interior mirror shapes does not change either end frame or its world position.
"""
from fractions import Fraction as F
from itertools import product
import numpy as np
from flint import arb
from scipy.spatial.transform import Rotation
import r938_check_the_signed_quarter_rotation_and_the_entire_joint_world_chord_of_the_new_spindle_profile as hard
import r938_measure_the_full_rotation_and_position_between_two_registered_rims_at_every_material_angle as gate

ar=hard.ar
P=hard.P
norm=hard.fr.norm
hull=hard.fr.bounds


def segments(ref):
    knots=list(map(F,ref['physical_knots']))
    C=[list(map(F,row)) for row in ref['curvature_carriers']]
    w=list(map(F,ref['weight']));a=list(map(F,ref['a']))
    p,v=F(ref['p0']),F(ref['v0'])
    runs=[];last_positive=False;island=-1
    for j,(l,r) in enumerate(zip(knots[:-1],knots[1:],strict=True)):
        factors=[row[j:j+2] for row in [w,*C,a]]
        knots_in=sorted({F(0),F(1),*[-x/(y-x) for x,y in factors if x*y<0]})
        for lo,hi in zip(knots_in[:-1],knots_in[1:],strict=True):
            fac=[[(1-t)*x+t*y for t in (lo,hi)] for x,y in factors]
            acc=P.product(P.product(fac[0],fac[1]),P.product(fac[2],fac[3]))
            step=(r-l)*(hi-lo)
            vel=P.integral(acc,v,step);rad=P.integral(vel,p,step)
            if min(rad)<=0 or min(acc)<0<max(acc):raise ValueError('Polynomial sign split lost its certificate')
            positive=min(acc)<0
            # A zero at the common endpoint can separate two positive components,
            # even when curvature has positive one-sided signs.
            if positive and (not last_positive or acc[0]==0):island+=1
            known=(1 if sum(fac[1])>0 else -1) if sum(fac[1])*sum(fac[2])>0 else 0
            if positive and not known:raise ValueError('Frozen mirror signs conflict on a positive open component')
            runs.append((l+(r-l)*lo,step,rad,acc,island if positive else -1,int(known) if positive else 0))
            p,v=rad[-1],vel[-1];last_positive=positive
    if (p,v)!=(F(ref['p1']),F(ref['v1'])):raise ValueError('Two rational radial moments changed')
    return runs


def radial_cells(runs,n):
    rows=[]
    for l,h,p,acc,j,k in runs:
        for r,a in zip(hard.data.divide(p,n),hard.data.divide(acc,n),strict=True):
            rows.append((ar(h/n),-hull(a)/hull(r),j,k))
    return rows


def reference(cells,B,chosen):
    # Interval Euler integration of the genuine primitives. Only range integrals
    # occur. Each all-cell state includes both ends and every intermediate time.
    z=ar(0);one=ar(1);angle=z;length=z;Y=z;Z=z;W=z
    history=[];peak=z
    for h,K,island,known in cells:
        peak=max(peak,abs(K).upper())
        sg=chosen.get(island,0)
        rate=sg*(B+K/B)/2 if sg else z
        radius=(B-K/B)/2 if sg else B
        if not radius>0:raise ValueError('Nonpositive frame allowance')
        a=angle+h*rate.union(z)
        y=a.cos();s=a.sin()
        yr=Y+h*y.union(z);zr=Z+h*s.union(z)
        weight=h*radius;history.append((weight,yr,zr))
        Y=Y+h*y;Z=Z+h*s;angle=angle+h*rate;W=W+weight;length=length+h
    if not peak<B*B:raise ValueError('The prescribed Gaussian curvature exceeds the polar bound')
    yy=sum(d*y for d,y,z in history)/W;zz=sum(d*z for d,y,z in history)/W
    variance=sum(d*(norm([y-yy,z-zz])**2) for d,y,z in history)/W
    if not variance>0:raise ValueError('Variance interval still contains zero')
    return dict(L=length,psi=angle,P=np.array([z,Y,Z],dtype=object),mean=np.array([z,yy,zz],dtype=object),V=variance,W=W,K_bound=peak)


def vector(row):
    return np.array([ar(F.from_float(float(x))) for x in row],dtype=object)


def boundary(Q,T,U):
    e=np.array(hard.unit(vector(U)),dtype=object)
    t=vector(T);t=np.array(hard.unit(t-e*(e@t)),dtype=object)
    return vector(Q),np.column_stack((e,t,hard.cross(e,t)))


def qproject(R,anchor):
    # q q^T is obtained linearly from the proper rotation, in vector/scalar order.
    # Projecting an arbitrary approximate, correctly signed quaternion produces
    # exactly its lift after normalization, with no inverse trigonometric branch.
    tr=sum(R[i,i] for i in range(3))
    Q=np.empty((4,4),dtype=object)
    for i in range(3):
        for j in range(3):
            Q[i,j]=(1+2*R[i,i]-tr)/4 if i==j else (R[i,j]+R[j,i])/4
    for i in range(3):
        k=(i+1)%3;l=(i+2)%3
        Q[i,3]=Q[3,i]=(R[l,k]-R[k,l])/4
    Q[3,3]=(1+tr)/4
    return np.array(hard.unit(Q@vector(anchor)),dtype=object)


def prepare(rims,u):
    result=[]
    for Q,Ts,Us in rims:
        B=[boundary(x,t,y) for x,t,y in zip(Q,Ts,Us,strict=True)]
        mids=np.array([[[float(v.mid()) for v in row] for row in g] for _,g in B])
        signq,wind=gate.continuous_lift(mids)
        lifts=[qproject(M,q) for (_,M),q in zip(B,signq,strict=True)]
        if any(not x@y>0 for x,y in zip(lifts[:-1],lifts[1:],strict=True)) or not wind*(lifts[-1]@lifts[0])>0:
            raise ValueError('A sampled lift edge lost its short-rotation sign')
        result.append((B,lifts,wind))
    return result


def compare_directed(ref,ports,labels,pv,B):
    endA,qa,w0=ports[0];endB,qb,w1=ports[1]
    if len(labels)<8 or len(labels)%4:raise ValueError('Registered endpoints must include both mirror labels')
    du=2*arb.pi()/len(labels)
    if any(not norm([ar(p)*B,ar(v)])*du<arb.pi() for p,v in pv):raise ValueError('Insufficient angular resolution to identify the lifts on admissible rims')
    angle=ref['psi'];ss,cc=angle.sin(),angle.cos();sh,ch=(angle/2).sin(),(angle/2).cos()
    R=np.array([[1,0,0],[0,cc,ss],[0,-ss,cc]],dtype=object)
    W=ref['W'];V=ref['V'];sV=V.sqrt();av=ref['mean'];P=ref['P']
    report={}
    def track(name,j,gap):
        v=gap.lower();old=report.get(name)
        if old is None or v>old[0]:report[name]=(v,int(j),gap.upper())
    for j,((x0,E0),(x1,E1),q0,q1) in enumerate(zip(endA,endB,qa,qb,strict=True)):
        G=E1@R;A=G-E0;D=x1-x0
        C=D-G@P+A@av;M=np.column_stack((A,[t/sV for t in C]))
        lo,hi=hard.operator(M)
        track('frame_and_chord',j,(lo-W).union(hi-W))
        track('chord_minus_length',j,norm(D)-ref['L'])
        # q1 * exp(-angle e_x/2) in scipy [x,y,z,w] order.
        x,y,z,w=q1;endq=[ch*x-sh*w,ch*y-sh*z,ch*z+sh*y,ch*w+sh*x]
        dot=hard.fr.dot(q0,endq)
        for k,val in [('plus',dot),('minus',-dot),('ordinary',abs(dot))]:
            lo=max(ar(-1),min(ar(1),val.lower()));hi=max(ar(-1),min(ar(1),val.upper()))
            track(k,j,2*(hi.acos().union(lo.acos()))-W)
    signs=['plus','minus']
    excluded=report['frame_and_chord'][0]>0 or report['chord_minus_length'][0]>0 or all(report[k][0]>0 for k in signs) or w0!=w1
    frame_slack=max(ar(0),report['frame_and_chord'][0])
    # With ||delta F||op <= epsF and individual position changes <= epsX,
    # the perturbation of the block is bounded by the operator norm of its two blocks.
    gain=(norm(P-av)+norm(av))/sV
    return dict(excluded_for_registered_data=bool(excluded),edge_windings=[int(w0),int(w1)],
        maxima_of_certified_point_excess={k:dict(label_index=j,interval=[str(lo),str(hi)]) for k,(lo,j,hi) in report.items()},
        frame_and_chord_error_transfer=dict(orientation_half_allowance=str((frame_slack/2/(4+gain**2).sqrt()).lower()),
            position_half_allowance=str((frame_slack*sV/4).lower())),
        clock={k:[str(z) for z in y] if isinstance(y,np.ndarray) else str(y) for k,y in ref.items()})


def asarrays(arcs):
    return [np.array(q,dtype=float) for q in (arcs[0,0],arcs[1,0],arcs[0,1])]


def main():
    import argparse,hashlib,json,time,traceback
    from pathlib import Path
    from flint import ctx
    parser=argparse.ArgumentParser()
    for k in ('parent','config','out'):parser.add_argument('--'+k,type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    clock=time.perf_counter_ns();doc=dict(status='started',stages=[],old_solves=0,new_shape_solves=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-clock
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        for pin in cfg['files']:
            path=args.parent/pin['name']
            with path.open('rb') as f:
                if path.stat().st_size!=pin['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=pin['sha256']:raise ValueError('A saved input identity changed')
        opt=cfg['operator'];ctx.prec=opt['precision']
        with np.load(args.parent/cfg['files'][0]['name'],allow_pickle=False) as a:
            u=a['material_u'].copy();left=asarrays(a['full_shoulder_nine'])
            select=np.flatnonzero(a['selected_p']==.55)
            if len(select)!=1:raise ValueError('Missing unique widened .55 rim')
            right=asarrays(a['all_nine_at_selected_radii'][select[0]])
            H0=F.from_float(float(a['height']))
        with np.load(args.parent/cfg['files'][1]['name'],allow_pickle=False) as a:
            ref=json.loads(str(a['rational_radius_definition']));H=P.fraction(a['height'])
            if list(a['exact_physical_knots'])!=ref['physical_knots']:raise ValueError('Different fixed physical knots')
        if len(ref['a'])!=103 or len(u)!=512 or np.max(abs(u-2*np.pi*np.arange(len(u))/len(u)))>2e-12:
            raise ValueError('The two retained rims do not have the prescribed original labels')
        shift=H-H0;right[0]=np.array(right[0],copy=True)
        # Add the exact difference of the two binary64 heights after converting points to Arb below.
        runs=segments(ref);pv=[(F(ref[k]),F(ref[v])) for k,v in [('p0','v0'),('p1','v1')]]
        B=5/ar(H);ports=prepare([left,right],u)
        for X,_ in ports[1][0]:X[2]=X[2]+ar(shift)
        lengths={};signs={}
        for l,h,p,acc,j,sign in runs:
            if j<0:continue
            lengths[j]=lengths.get(j,F(0))+h
            if j in signs and signs[j]!=sign:raise ValueError('Fixed positive-chamber sign discontinuity')
            signs[j]=sign
        ids=sorted(lengths,key=lambda j:-lengths[j])[:opt['largest_islands']]
        doc.update(height=str(H),height_offset=str(shift),radius_sha256=hashlib.sha256(json.dumps(ref,sort_keys=True).encode()).hexdigest(),
            positive_components=[dict(index=j,length=str(lengths[j]),fixed_mirror_sign=signs[j]) for j in lengths],
            branching_components=ids,measurement='Directed endpoint test on the retained numerical rim positions and normalized physical frames. Transfer to unarchived exact donors requires an end-error bound.')
        save()
        for n in opt['cells_per_span']:
            cells=radial_cells(runs,n);cache={};stage=dict(radial_cells=len(cells),per_split_span=n,tests=[])
            doc['stages'].append(stage);save()
            jobs=[('unconditional',{}),('fixed_turning_signs',signs)]
            jobs.extend(('unknown_signs_'+''.join('p' if s>0 else 'm' for s in sg),dict(zip(ids,sg,strict=True))) for sg in product((-1,1),repeat=len(ids)))
            for name,case in jobs:
                key=tuple(sorted(case.items()))
                if key not in cache:
                    R=reference(cells,B,case);cache[key]=compare_directed(R,ports,u,pv,B)
                stage['tests'].append(dict(family=name,active_signs=case,**cache[key]));save()
            stage['excluded_even_with_unrestricted_interior_mirror_turns']=all(z['excluded_for_registered_data'] for z in stage['tests'] if z['family'].startswith('unknown_signs_'))
            save()
        doc['status']='registered_endpoints_compared';save()
        print('HARD_SPINDLE_RIMS',json.dumps({k:doc[k] for k in ('status','positive_components','branching_components')}),flush=True)
    except Exception as err:
        doc.update(status='failed',error=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
