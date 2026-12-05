"""Directed obstruction from true hard circles and an unordered finite cover of compact spatial points."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import arb,fmpq,ctx
from scipy.spatial.distance import cdist
import r938_bound_all_upward_mirror_lengths_from_both_heading_extrema_and_construct_their_three_physical_dwell_segments as extrema
import r938_move_the_intrinsic_pole_before_immersing_the_complete_nonround_spherical_cap_and_transport_its_true_two_jets as cap


def a(x):
    f=x if isinstance(x,F) else F(str(x))
    return arb(fmpq(f.numerator,f.denominator))


def waist(j,n):
    h=arb.pi()*2;R=a('.31');b=a('.21');K=1/R;aa=(1-b)*h/(4*(K-b));alpha=b*(h/4-aa)
    x0=R+(1/b-R)*alpha.sin();by=1/b-(1/b-R)*alpha.cos()
    block,k=divmod(j,n//4)
    if block in (1,3):k=n//4-k
    u=h*k/n
    if u<aa:
        x=x0+R*((u*K).cos()-1);y=R*(u*K).sin()
    elif u>aa:
        th=aa*K+(u-aa)*b
        x=x0+R*((aa*K).cos()-1)+(th.cos()-(aa*K).cos())/b
        y=R*(aa*K).sin()+(th.sin()-(aa*K).sin())/b
    else:raise ArithmeticError('A waist proposal is centered on a curvature switch')
    if block in (1,2):x=-x
    if block in (2,3):y=-y
    return [x,y,a('.01')],x0,by


def rim(j,n):
    u=2*arb.pi()*j/n;h=a('.93');eta=a('.13');angle=a('.71');S=a('1.02')
    se,ce=eta.sin(),eta.cos();s,c=angle.sin(),angle.cos()
    x=s*u.cos();y=ce*s*u.sin()+se*c;z=ce*c-se*s*u.sin()
    b=(1-y*y).sqrt();w=(x/z).atan()/h
    sn=h*se;cs=(1-sn*sn).sqrt()
    X=S*h*b*w.sin()
    Y=S*(cap.ends.gate.ell_integral(y,h)-cap.ends.gate.ell_integral(se,h))
    Z=S*h*(b*w.cos()-ce)
    return [X,cs*Y-sn*Z,a('1.30')+sn*Y+cs*Z]


def mirror(sign,waist_short,waist_err):
    # The signed horizontal coordinate increases away from the vertical axis.
    alpha=a('.71');eta=a('.13');h=a('.93');S=a('1.02');p=eta+sign*alpha
    x=sign*cap.ends.gate.ell_integral(p.sin(),h)*S
    sn=h*eta.sin();cn=(1-sn*sn).sqrt();dd=(1-(h*p.sin())**2).sqrt()
    radial=-(cn*dd+sn*h*p.sin());vertical=-sign*(sn*dd-cn*h*p.sin())
    if not vertical>0:raise ValueError('The mirror terminal tangent ceases to rise')
    theta=(radial/vertical).atan()
    Q=rim(1 if sign>0 else 3,4)
    return (waist_short+(-waist_err).union(waist_err),a('.01'),a(0)),(sign*Q[1],Q[2],theta)


def shortest(layers,interval,r,extra):
    n=len(layers);cost=[np.zeros(len(layers[0]))];back=[None]
    for i in range(1,n):
        best=np.full(len(layers[i]),np.inf);pr=np.zeros((len(best),2),dtype=int)
        for j in range(i):
            d=interval[j,i]+extra[i]+extra[j]
            arc=np.where(d<2*r,2*r*np.arcsin(np.minimum(.999999999999999,d/(2*r))),np.inf)
            x=cost[j][:,None]+arc;v=np.argmin(x,axis=0);w=x[v,np.arange(len(v))]
            use=w<best;best[use]=w[use];pr[use,0]=j;pr[use,1]=v[use]
        cost.append(best);back.append(pr)
    j=n-1;i=int(np.argmin(cost[-1]));value=float(cost[j][i]);path=[]
    if not np.isfinite(value):return None
    while j:
        path.append((j,i));j,i=map(int,back[j][i])
    path.append((j,i));return list(reversed(path))


def checked(path,keys,src,end,d,final,r,waist_err):
    xyz=[];width=[];node_list=[]
    for j,i in path:
        if j==0:xyz.append(src[i]);width.append(waist_err);node_list.append(dict(waist_angle=i))
        elif j==len(keys)-1:xyz.append(end[i]);width.append(a(0));node_list.append(dict(polar_angle=i))
        else:
            nums=keys[j][i];xyz.append([a(F(int(x),10**8)) for x in nums]);width.append(d)
            node_list.append(dict(work_center_e8=[int(x) for x in nums]))
    total=a(0);edge_max=a(0)
    for i in range(len(xyz)-1):
        D=sum((x-y)**2 for x,y in zip(xyz[i],xyz[i+1])).sqrt()+width[i]+width[i+1]
        if not D<2*r:return None
        total+=2*r*(D/(2*r)).asin();edge_max=max(edge_max,D.upper())
    ep=(final**2-total**2)/(final**2+total**2)
    strict=bool(total*((1+a(F(1,10**6)))/(1-a(F(1,10**6)))).sqrt()<final)
    return dict(tube_neighborhood=str(d),arc_sum=str(total),largest_edge_upper=str(edge_max),epsilon_lower=str(ep.lower()),
                strict_one_ppm=strict,intermediate_points=len(path)-2,path=node_list)


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['waist_polar_distance'];ctx.prec=160
    start=time.perf_counter_ns();args.out.mkdir(exist_ok=True);doc=dict(status='enclosing both original hard rims',chains=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    try:
        item=cfg['schur_return']['compact'];p=args.input/'schur_return'/item['name'];raw=p.read_bytes()
        assert len(raw)==item['bytes'] and hashlib.sha256(raw).hexdigest()==item['sha256']
        with np.load(p,allow_pickle=False) as z:W=z['W'];s=z['s'][:,0]
        n=o['hard_angles'];first=[];last=[]
        for j in range(n):
            pt,A0,B0=waist(j,n);first.append(pt);last.append(rim(j,n))
        R=a('.31');B=a('.21');waist_err=(1/R-B)*a('.15')**2*a(F(73,449))/2;r=a('.274')
        assert waist_err<a('.0056') and 2*(A0-waist_err)>10*r
        final=a('1.87')-a('1.40')*(a('1.02')*a('.71'))**2/2-a('.01')
        doc.update(source_run=cfg['schur_return']['run'],waist_uniform_distance=str(waist_err),initial_diameter_lower=str((2*(A0-waist_err)).lower()),
                   necessary_reach=str(r),expanded_entire_circles_lower=str(final),hard_angles=n);write()
        low=lambda x:float(x.mid())
        to_array=lambda f:np.array([[low(x) for x in v] for v in f])
        sel=np.unique([int(np.argmin(abs(s-t*s[-1]))) for t in np.linspace(.005,.995,o['interior_bands'])])
        cloud=[];keys=[None]
        for j in sel:
            ints=np.rint(W[0,j]*1e8).astype(np.int64);keys.append(ints);cloud.append(ints/1e8)
        keys.append(None);arrays=[to_array(first),*cloud,to_array(last)]
        dist={(j,i):cdist(arrays[j],arrays[i]) for i in range(1,len(arrays)) for j in range(i)}
        for dd in o['distances']:
            d=a(dd);v=float(dd);pad=[.0056]+[v]*len(cloud)+[0.]
            path=shortest(arrays,dist,.274,pad)
            proof=None if path is None else checked(path,keys,first,last,d,final,r,waist_err)
            doc['chains'].append(dict(delta=dd,certificate=proof));write()
        cells=extrema.Cells(o['angle_cells']);results=[]
        for sign in (1,-1):
            X,Y=mirror(sign,B0,waist_err);env=cells.envelope(X,Y,r)
            rows=extrema.one_candidate(tuple(map(low,X)),tuple(map(low,Y)),.274,161);example=None
            length=o['target_mirror_length'];select=rows[(rows[:,5]<length)&(rows[:,6]>length)]
            best=None
            for z in select[::max(1,len(select)//320)]:
                probe=extrema.build(tuple(map(low,X)),tuple(map(low,Y)),z,.274,length)
                ray=np.asarray(probe['points'])
                score=max(0.,np.max(np.linalg.norm(ray,axis=1))-1.48)+max(0.,.28-ray[:,0].min())
                if best is None or score<best:best=score;example=probe
            results.append(dict(sign=sign,start=[str(x) for x in X],end=[str(x) for x in Y],
                          height_monotone_curve_length_enclosure=env,finite_candidate=example,
                          candidate_count=len(select),candidate_node_guard=best))
        doc['compact_mirror_classes']=results;doc['status']='complete';write()
    except BaseException as e:
        doc.update(status='partial',issue=repr(e));write();raise

if __name__=='__main__':main()
