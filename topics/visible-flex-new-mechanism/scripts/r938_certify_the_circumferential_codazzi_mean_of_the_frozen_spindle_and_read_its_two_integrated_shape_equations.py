"""Directed two-ended Codazzi variation and integral shape-equation diagnostics on saved complete spindle charts."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import arb,ctx
from scipy.integrate import cumulative_trapezoid
import r938_select_a_new_meridian_speed_while_preserving_the_exact_analytic_spindle_and_shoulder_metric_jets as sel

ar=sel.ar


def limit_variation(M,parts,radial_knobs,H):
    del radial_knobs
    end=M.edges[-1];width=end*F(M.operator['endpoint_fraction'])
    split=sorted(set(M.edges+[width,end-width]));row=[];j=0
    for l,r in zip(split[:-1],split[1:],strict=True):
        while j+1<len(M.edges)-1 and l>=M.edges[j+1]:j+=1
        h=M.edges[j+1]-M.edges[j];C=[i*c for i,c in enumerate(M.coeff[j])][1:]
        cell=(r-l)/parts
        for k in range(parts):
            a=l+k*cell;b=a+cell;t=ar(a).union(ar(b));x=(t-ar(M.edges[j]))/ar(h)
            v=ar(0)
            for c in C[::-1]:v=x*v+ar(c)
            v/=ar(h)
            for side,(edge,sg) in enumerate(((F(0),1),(end,-1))):
                if (a if sg==1 else end-b)>=width:continue
                d=t-ar(edge);lo=min((a-edge)*sg,(b-edge)*sg)/width;hi=max((a-edge)*sg,(b-edge)*sg)/width
                if lo<0 or hi>1:raise ValueError('A true collar breakpoint is missing')
                I=ar(lo).union(ar(hi));weight=1-ar(sel.smooth(lo)[0]).union(ar(sel.smooth(hi)[0]))
                weight_t=-sel.smooth(I)[1]*sg/ar(width)
                z,y,w=M.delta[side];v+=weight*(y+w*d)+weight_t*(z+y*d+w*d**2/2)
            row.append((a,b,ar(cell)*abs(v).upper(),ar(cell)*max(ar(0),v.upper())))
    B=ar(5)/ar(H);R=ar(F('2.56'))/arb.pi()
    PL=ar(M.coeff[0][0])+M.delta[0][0]
    left=1-B*(PL-R)
    # d/b is smallest at |z|=sin(r_b), and k_phi>=1/(S h).
    S=ar(F('.35'));h=ar(F('.94'));a=ar(F('.6'))
    right=S*a*(h/S)*((1-a**2)/(1-h**2*a**2)).sqrt()
    total=sum((w for _,_,w,_ in row),ar(0));pos=sum((w for _,_,_,w in row),ar(0))
    both=(B*total-left-right)/2
    prefix=ar(0)
    # Sum remaining positive upper bounds directly, avoiding a subtraction of correlated intervals.
    rs=ar(0);rear=[]
    for a,b,w,_ in reversed(row):rs+=w;rear.append(rs)
    rear.reverse();pointwise=[]
    for (a,b,w,_),back in zip(row,rear,strict=True):
        prefix+=w;pointwise.append(min((-left+B*prefix).upper(),(-right+B*back).upper()))
    worst=max(pointwise)
    return dict(subcells=len(row),total_variation_upper=str(total.upper()),total_positive_variation_upper=str(pos.upper()),
        shoulder_circumferential_moment_lower=str(left.lower()),spindle_circumferential_moment_lower=str(right.lower()),
        necessary_curvature_bound=str(B),two_end_global_Z_upper=str(both.upper()),
        strongest_uniform_Z_upper=str(worst),all_positive_components_forced_negative=bool(worst<0),
        radial_fraction_of_cells_proved_negative=float(sum(float(b-a) for (a,b,_,_),q in zip(row,pointwise,strict=True) if q<0)/float(end)),
        blocks=[dict(start=str(row[j][0]),end=str(row[min(j+parts,len(row))-1][1]),
                  mean_upper=str(max(pointwise[j:j+parts]))) for j in range(0,len(row),parts)])


def field(path,M,knobs,modes,samples):
    with np.load(path,allow_pickle=False) as f:
        t=f['material_t'];u=f['material_u'];W=f['material_six']
    if t.ndim!=2 or u.shape!=t.shape or W.shape!=(6,*t.shape,3):raise ValueError('Missing complete tensor chart')
    if np.max(abs(t[0]))>1e-11 or np.max(abs(t[-1]-M.L))>1e-10:raise ValueError('Two material rims differ')
    # The paid chart can include both a fixed mirror and a nearby shifted regular sample.
    # Only columns that are strict in material radius can be interpolated this way.
    if np.min(np.diff(t,axis=0)) < -1e-12:raise ValueError('This published mesh needs a general triangle-plane intersection')
    u=np.unwrap(u,axis=0)
    P,v,acc=M.values(t);lam,prime=M.speed(t,knobs)
    normal=np.cross(W[2],W[1]);normal/=np.linalg.norm(normal,axis=-1)[...,None]
    dot=lambda A:np.sum(normal*A,axis=-1)
    Z=dot(W[5])/P
    V=P*dot(W[4])/lam
    n=dot(W[3])/lam**2
    metric=np.stack((Z,V,n),axis=-1);mesh=np.linspace(0,M.L,samples)
    mesh=np.unique(np.r_[mesh,M.t,M.L*M.shape,M.width,M.L-M.width])
    nr=len(mesh);nc=t.shape[1];interp=np.empty((nr,nc,4))
    for j in range(nc):
        ix=np.argsort(t[:,j],kind='stable');x,keep=np.unique(t[ix,j],return_index=True);ix=ix[keep]
        interp[:,j,0]=np.interp(mesh,x,u[ix,j])
        for k in range(3):interp[:,j,k+1]=np.interp(mesh,x,metric[ix,j,k])
    p,v,_=M.values(mesh);lam,_=M.speed(mesh,knobs)
    coeff=np.empty((nr,len(modes),3),complex);max_gap=0.;min_gap=2*np.pi
    for i in range(nr):
        alpha=np.mod(interp[i,:,0],2*np.pi);order=np.argsort(alpha)
        alpha=alpha[order];arc=np.diff(np.r_[alpha,alpha[0]+2*np.pi])
        max_gap=max(max_gap,arc.max());min_gap=min(min_gap,arc.min())
        weights=(arc+np.roll(arc,1))/(4*np.pi)
        coeff[i]=np.exp(-1j*np.outer(modes,alpha))@(weights[:,None]*interp[i,order,1:])
    Z,V,n=coeff.transpose(2,0,1);m=V/p[:,None]**2;ik=1j*np.array(modes)[None,:]
    right1=ik*lam[:,None]*m+v[:,None]*n;right2=ik*(lam*p)[:,None]*n
    C1=Z-Z[0]-cumulative_trapezoid(right1,mesh,axis=0,initial=0)
    C2=V-V[0]-cumulative_trapezoid(right2,mesh,axis=0,initial=0)
    def read(q):
        j=np.argmax(abs(q),axis=0);k=np.arange(len(j))
        return dict(maximum=np.abs(q[j,k]).tolist(),radial_site=mesh[j].tolist(),
            final_real=q[-1].real.tolist(),final_imaginary=q[-1].imag.tolist())
    return dict(shape=list(t.shape),radial_stations=nr,modes=modes,min_angle_gap=float(min_gap),
        max_angle_gap=float(max_gap),mean_range=[float(Z[:,0].real.min()),float(Z[:,0].real.max())],
        end_means=[float(Z[0,0].real),float(Z[-1,0].real)],
        first_codazzi=read(C1),second_codazzi=read(C2))


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());ctx.prec=192;out=a.out
    out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns();doc=dict(status='load',old_shape_solves=0,old_geodesic_tests=0,charts=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start;tmp=out/'read.tmp';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    try:
        files=[]
        for pin in cfg['files']:
            f=a.parent/pin.get('as_name',pin['name'])
            with f.open('rb') as fd:
                if f.stat().st_size!=pin['bytes'] or hashlib.file_digest(fd,'sha256').hexdigest()!=pin['sha256']:raise ValueError('Stored object mismatch')
            files.append(f)
        exact=json.loads(files[0].read_bytes());paid=json.loads(files[1].read_bytes());R=exact['original_radius'];C=exact['metric']
        left=list(map(arb,paid['true_initial_metric_jets']));right=ar(F(R['v1']))+arb(paid['endpoint_corrections'][1][1])
        M=sel.Material(R,left,right,dict(clock_knots=C['clock_knots'],endpoint_fraction=C['collar_fraction']))
        M.delta=[[arb(w) for w in x] for x in paid['endpoint_corrections']];M.center=np.array([[float(w.mid()) for w in x] for x in M.delta])
        op=cfg['operator'];knobs=paid['selected']['knobs'];H=F(exact['H'])
        doc.update(metric=cfg['files'][0]['sha256'],certificate=limit_variation(M,op['panels'],knobs,H));save()
        for f in files[2:]:
            result=[]
            try:
                for n in op['diagnostic_stations']:result.append(field(f,M,knobs,op['angular_modes'],n))
                doc['charts'].append(dict(file=f.name,diagnostics=result))
            except ValueError as err:
                doc['charts'].append(dict(file=f.name,diagnostics=result,mesh_error=str(err)))
            save()
        doc.update(status='two_end_circumferential_bound_and_finite_codazzi_diagnostics',scope='The variation, hard-end moment inequalities and sign conclusion use directed bounds on the fixed mathematical metric. Fourier moments of the finite saved positions use interpolation and quadrature on their original material labels.');save()
    except Exception as ex:
        doc.update(status='failed',error=str(ex),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
