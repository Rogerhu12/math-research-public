"""Locate every compact initial material support relative to all actual diametral endpoints."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from actual_whole_ruled_torus_step import PhysicalParent
from actual_independent_disk_amplitudes_and_global_periods import dictionary
from actual_integrable_bent_cylinder_torus_step import context_at,digest,report,SCALE
from endpoint_conformal_proof import DEN
from forward_bounds import I,Spline,stack,isum,mob
from true_diameter_cage import refine_axis


def tick_array(a):
    b=np.rint(a).astype(np.int64)
    if not np.array_equal(a,b) or np.max(abs(b))>=2**52:raise ArithmeticError('nonintegral initial chart coefficient')
    return b


def spatial_layers(B):
    g=context_at(B.g,B.ts,0.,B.layers)
    mask=np.asarray(g['locks'].q);radius=float(g['locks'].radius)
    layers=[]
    def append(control,den,anchored):
        if den<=0 or den>=2**53:raise ArithmeticError('material divisor')
        T=tick_array(control)
        for ax in (0,1):
            L=Spline(I(T[:,:,ax:ax+1])/den)
            val=L.at(I(mask))[:,0] if anchored else None
            layers.append((ax,L,val))
    for nodes,coef in g['extra']:
        if nodes[0]!=0:raise ArithmeticError('origin of anchored shear')
        append(coef[0],g['chart_den'],True)
    if g['chart']['nodes'][0]!=0 or g['c']['time'][0]!=0 or g['f']['shift_time'][0]!=0:
        raise ArithmeticError('origin of initial legacy coordinates')
    for c in g['chart']['layers']:append(c[0],g['chart']['denominator'],False)
    append(g['c']['chart'][g['ix']][0],int(g['c']['chart_denominator']),False)
    return layers,mask,radius,np.asarray(g['f']['registered_shift'][0])


def anchored_weight(z,a,r):
    # Circular distance to a fixed point is 1-Lipschitz on each coordinate circle.
    mid=(z.l+z.h)*.5;d=I(mid)-I(a);d=d-np.rint(mid-a)
    error=(z-I(mid)).mag()
    if np.max(abs(mid))>2**38:raise ArithmeticError('large lifted material interval')
    lower=[];upper=[]
    for step in (-1,0,1):
        v=d+step;ab=np.minimum(abs(v.l),abs(v.h));ab[(v.l<=0)&(v.h>=0)]=0
        lower.append(ab);upper.append(v.mag())
    ab=np.minimum.reduce(lower);abhi=np.minimum.reduce(upper)
    lo=np.maximum(0,(I(ab)-I(error)).l);hi=np.minimum(.5,(I(abhi)+I(error)).h)
    if np.any(lo>hi):raise ArithmeticError('wrapped distance')
    length=isum(I(lo[:,j],hi[:,j]).sq() for j in (0,1));v=I(1)-length/I(r).sq()
    a=I(np.maximum(0,v.l),np.maximum(0,v.h));return a*a*a


def image(z,prepared,world,b):
    layers,anchors,radius,beta=prepared
    for ax,L,A in layers:
        d=L.at(z)[:,0]
        if A is not None:
            for j,a in enumerate(anchors):d=d-anchored_weight(z,a,radius)*A[j]
        v=[z[:,0],z[:,1]];v[ax]=v[ax]+d;z=stack(v)
    return mob(world.at(z+I(beta)),b)


def enclosed_integer(z):
    Q=2**23
    lo=np.floor(z.l*Q).astype(np.int64);hi=np.ceil(z.h*Q).astype(np.int64)
    if max(abs(lo).max(),abs(hi).max())>=2**28:raise ArithmeticError('actual box too wide for integer proof')
    return lo,hi


def sup_raw(qlo,qhi,cage):
    a,b=cage;out=[]
    for lo,hi in zip(qlo,qhi):
        d=np.maximum(abs(lo-b),abs(hi-a))
        out.append(int(np.max(np.sum(d*d,axis=1))))
    return np.asarray(out,np.int64)


def envelope(patch,prep,world,b,cage,cut):
    center=I(patch.center);radius=I(patch.ell);seed=center-radius
    x=np.array([[0,0]],dtype=np.int64);counts=[];leaves=0;worst=0;res=0
    for level in range(10):
        n=2**level
        v=2*x+1-n;sel=np.maximum(0,abs(v)-1)
        x=x[(sel*sel).sum(1)<=n*n]
        future=[];closed=0
        for z in np.array_split(x,max(1,int(np.ceil(len(x)/48)))):
            lo=seed+radius*(I(z)*2/n);hi=seed+radius*(I(z+1)*2/n)
            try:pos=image(I(lo.l,hi.h),prep,world,b);qlo,qhi=enclosed_integer(pos)
            except ArithmeticError:
                # A wide material enclosure can include an artificial pole. Only an actual refined enclosure is used.
                future.append(z);continue
            d2=sup_raw(qlo,qhi,cage);ok=d2<=cut
            if np.any(ok):worst=max(worst,int(d2[ok].max()));closed+=int(ok.sum())
            future.append(z[~ok])
        leaves+=closed;x=np.vstack(future) if future else np.empty((0,2),dtype=np.int64)
        counts.append([level,closed,len(x)])
        if not len(x):break
        if level==9 or len(x)>1500:res=len(x);break
        x=np.vstack([2*x+[a,b] for a in (0,1) for b in (0,1)])
    return dict(all_covered=not res,open=int(res),counts=counts,leaves=leaves,
        accepted_squared_upper_at_grid_2_23=int(worst))


def displacement(row):
    c=[abs(arb(int(x)))/SCALE for x in row]
    return (arb(3)/64*((c[0]+c[1]+c[4]+c[5])*21/100+(c[2]+c[3])*441/20000+
        (c[6]+c[8])*105/1000+c[7]*105/2000)).upper()


def main():
    ctx.prec=192;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    B=PhysicalParent(p)
    if B.index!=5:raise ArithmeticError('requires accepted sixteenth world')
    y=json.loads((p/'focused_true_initial_area_curvature_and_diameter_payments_of_the_full_torus_step.json').read_text())
    if y['ancestors']!=2050039 or y['diameter_counts'][0][4]!=0:raise ArithmeticError('wrong complete diameter certificate')
    floor=arb(y['true_initial_raw_diameter_lower']).lower()
    cap=arb(y['upper']).upper()
    s0=arb(B.proof['physical_s0'][0]).lower()
    if not s0>0:raise ArithmeticError('physical gauge')
    f=np.load(p/'compact_bent_cylinder_world_and_its_one_per_gain_time_independent_material_tensor.npz')
    ticks=f['coefficients'];lib=dictionary(ticks)
    bound=max(displacement(c) for patch in lib for c in patch)
    current=max(displacement(c) for c in ticks[5])
    prep=spatial_layers(B);K=B.K[0]
    P=I(K)/DEN;world=Spline(P);m=B.g['maps'];center=tick_array(m['centers'][0]);den=int(m['denominator']);b=I(center)/den
    bn=sum((arb(int(x))/den)**2 for x in center).sqrt()
    R=(arb(3).sqrt()*arb(int(abs(K).max()))/DEN).upper()
    if not bn*R<1 or not cap**2*bn**2*(1+bn*R)**2<1:raise ArithmeticError('pole or diameter separate-convexity condition')
    Q=refine_axis(refine_axis(P,0),1)
    cage=enclosed_integer(mob(I(Q.l.reshape(-1,3),Q.h.reshape(-1,3)),b))
    done={};unfinished=set(range(5));reports=[]
    for budget in [bound,current]:
        lim=(floor-2*budget/s0).lower()
        # A binary64 value only proposes the integer. The next Arb comparison certifies it.
        n=int(float(lim*2**23))-1
        if n<=0 or not arb(n)/2**23<lim:raise ArithmeticError('initial positive directed integer')
        cut=n*n
        if cut<=0 or not arb(cut)/2**46<=lim**2:raise ArithmeticError('diameter threshold rounding')
        data={}
        for j in sorted(unfinished):
            got=envelope(B.patches[j],prep,world,b,cage,cut);data[str(j)]=got
            if got['all_covered']:done[j]=got
        unfinished-=done.keys()
        reports.append(dict(material_displacement_upper=str(budget),raw_chord_cap=str(lim),patches=data,unpaid=sorted(unfinished)))
        print('compact initial supports against every diameter partner',reports[-1],flush=True)
        if not unfinished:break
    rec=dict(original_run=48468981660,diameter_source=48470990561,base=digest(B.K),immutable_target=B.oldref.sha,
        chord_lower=str(floor),physical_scale_lower=str(s0),largest_discrete_displacement=str(bound),
        accepted_displacement=str(current),initial_layers=len(prep[0]),cage_size=len(cage[0]),proofs=reports,
        same_initial_diameter_for_selected=not unfinished,
        same_initial_diameter_for_all_independent_library_choices=not reports[0]['unpaid'])
    report(o,'compact_material_disks_and_the_complete_initial_torus_diameter_under_independent_physical_gains.json',rec)
    print('directed equality of the original and new actual initial diameters',rec,flush=True)

if __name__=='__main__':main()
