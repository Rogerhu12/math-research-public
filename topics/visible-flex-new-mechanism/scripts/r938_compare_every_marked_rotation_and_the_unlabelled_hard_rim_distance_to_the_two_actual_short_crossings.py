"""Compare all possible radial references to the observed physical crossing chain without fixing either angular phase."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,acb,ctx
import r938_test_both_true_conormals_at_every_registered_early_wide_rim_mark_with_a_penalized_annular_distance as ends
a=ends.a;norm=ends.norm

def packed(v,scale):
    r=np.array([[round(float(w.mid())*scale) for w in x] for x in v],dtype=np.int64)
    for row,q in zip(v,r):
        for w,k in zip(row,q):
            if not abs(w-a(Q(int(k),scale)))<a(Q(1,scale)):
                raise ValueError('The integer enclosure does not contain a real registered point')
    if abs(r).max()>4*scale:raise ValueError('Outside safe int64 dot-product range')
    return r

def compare_cloud(low,cap,shift,pose,n):
    lower,u2,_=low
    up=[ends.cap_box(2*arb.pi()*j/n,cap,shift,pose)[0] for j in range(n)]
    q=2**26;k=packed([v[0] for v in lower],q);p=packed(up,q)
    dx=p[None,:,:]-k[:,None,:];dist=np.einsum('ijk,ijk->ij',dx,dx)
    if dist.min()<0:raise ArithmeticError('Overflow in squared physical chord')
    tol=2*arb(3).sqrt()/q;delta=arb.pi()/n
    lo=max(v[2].upper() for v in lower)*delta+u2*delta**2/2
    high=a(float(cap[0]))*a(float(cap[2])).sin()*delta
    def lower_bound(v,loss):
        return max(arb(0),(arb(int(v)).sqrt()/q-tol-loss).lower())
    rows=[]
    for s,table,loss in ((0,dist,high),(1,dist.T,lo)):
        j=int(np.argmax(np.min(table,axis=1)));m=int(np.argmin(table[j]))
        rows.append(dict(source='upper' if s else 'lower',index=j,cell=m,
            lower=str(lower_bound(table[j,m],loss))))
    phases=[]
    i=np.arange(n)
    for sign in (1,-1):
        best=None;witnesses=[]
        for b in range(n):
            ii=(sign*i+b)%n;ar=dist[i,ii];j=int(np.argmax(ar))
            value=lower_bound(ar[j],high);witnesses.append(j)
            if best is None or value<best[0]:best=value,b,j
        phases.append(dict(orientation=sign,lower=str(best[0]),weakest_phase=best[1],
                           mark=best[2],witness_indices=witnesses))
    def diam(q0):
        e=q0[:,None]-q0[None,:];d=np.einsum('ijk,ijk->ij',e,e)
        return lower_bound(d.max(),arb(0))
    return dict(angles=n,unmarked=rows,all_phases=phases,
                component_diameter_lower=[str(diam(k)),str(diam(p))],rounding_error=str(tol.upper()),
                upper_angular_displacement=str(high.upper()),lower_angular_displacement=str(lo.upper()))

def start_point(c,u):
    angle=a(float(u));s=[acb(0)]*3
    for k0,w in enumerate(c):
        v=k0*angle
        power=acb(v.cos(),v.sin())
        for j,k in enumerate(w):
            s[j]=s[j]+power*acb(a(float(k.real)),a(float(k.imag)))
    return [v.real for v in s]

def obstruction(cloud,x,r,eps):
    A=(1-eps).sqrt();B=(1+eps).sqrt()
    d=[norm([b-a0 for a0,b in zip(p,q)]).upper() for p,q in zip(x,x[1:])]
    def upper(delta):
        ss=arb(0)
        for i,v in enumerate(d):
            # Endpoint coordinates are taken on the two exact represented rims.
            v+=delta*((i>0)+(i<len(d)-1))
            if not v<2*r:return None
            ss+=2*r*(v/(2*r)).asin()
        return ss.upper()
    F=max(arb(z['lower']).lower() for z in cloud['unmarked'])
    M=min(arb(z['lower']).lower() for z in cloud['all_phases'])
    R939=min(3*arb(3).sqrt()*r,min(arb(t).lower() for t in cloud['component_diameter_lower'])/
                               (a(Q(1,2))+2/(3*arb(3).sqrt())))
    U=upper(arb(0))
    if U is None:raise ArithmeticError('A stored chain is too long for the reach hypothesis')
    out=dict(chain_upper=str(U),edge_upper=[str(v) for v in d],reach_lower=str(r),
             separating_latitude_length_lower=str(R939.lower()),arbitrary_radial_Pmin_lower=str((R939/(2*arb.pi()*B)).lower()),
             bounds=[])
    for tag,far in (('arbitrary angular labels',F),('all rotations and both orientations',M)):
        def margin(delta):
            v=upper(delta)
            if v is None:return None
            return (far-v*B/A).lower()
        first=margin(arb(0));lower=Q(0);h=Q(1,5)
        if first>0:
            for j in range(39):
                m=(lower+h)/2;res=margin(a(m))
                if res is not None and res>0:lower=m
                else:h=m
        relative=max(arb(0),((far**2-U**2)/(far**2+U**2)).lower())
        out['bounds'].append(dict(scope=tag,distance_lower=str(far),excess=str(first),strict=bool(first>0),
            relative_metric_error_lower=str(relative),interior_anchor_tolerance=str(lower)))
    return out

def main():
    ap=argparse.ArgumentParser()
    for v in ('config','input','out'):ap.add_argument('--'+v,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['any_radial'];start=time.perf_counter_ns()
    out=args.out;out.mkdir(exist_ok=True);ctx.prec=148
    def read(g,k):
        pin=cfg[g][k];path=args.input/g/pin['name'];raw=path.read_bytes()
        if len(raw)!=pin['bytes'] or hashlib.sha256(raw).hexdigest()!=pin['sha256']:raise ValueError('Input identity changed')
        if path.suffix=='.json':return json.loads(raw)
        with np.load(path,allow_pickle=False) as ar:return {q:ar[q] for q in ar.files}
    doc=dict(status='reading the true hard boundaries and both saved short chains',bodies=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    save()
    try:
        src=read('native','samples');prior=read('separation_return','summary');ring=cfg['shifted']['ring']
        M=o['labels'];lower=ends.lower_rims(src,ring,M)
        left,_=ends.gate.base.build.trace_table(src,1,ring,1/512)
        coeff=left.coefficients(np.array([1/512]))[0][0]
        for i,b in enumerate(prior['bodies']):
            pre=str(i)+'_';p=read('pose_return',pre+'state');g=read('separation_return',pre+'world')
            cap=p['cap'].tolist();pose=g['pose'];shift=p['shift'];phase=read('pose_return',pre+'envelope'+str(o['pose_indices'][i]))['phase']
            beta=2*arb.pi()*int(phase[0])/int(phase[1]);beta=beta.union(a(float(g['beta'])))
            ref=b['held'][1]['chain'];idx=np.array(ref['indices']);W=g['W'];P=W[0,idx[:,0],idx[:,1]]
            if not np.array_equal(P,np.array(ref['points'])):raise ValueError('Chain provenance differs')
            X=[[a(float(z)) for z in t] for t in P]
            old0=X[0];old1=X[-1]
            X[0]=start_point(coeff,g['v'][idx[0,1]])
            X[-1]=ends.cap_box(a(float(g['v'][idx[-1,1]]))+beta,cap,shift,pose)[0]
            r=((a(float(cap[1]))+a(float(pose[3])))/5).lower()
            if float(shift[2])!=0:raise ValueError('Pole reflection height changed')
            def displacement(a,b):
                return norm([u-v for u,v in zip(a,b)]).upper()
            labelled=[str(displacement(old0,X[0])),str(displacement(old1,X[-1]))]
            # This chain only needs one point on each correct component. Its actual ends need no assumed phase.
            choose=lambda target,candidates:min(candidates,key=lambda q:float(displacement(target,q)))
            X[0]=choose(old0,[X[0]]+[row[0] for row in lower[0]])
            X[-1]=choose(old1,[X[-1]]+[ends.cap_box(2*arb.pi()*j/M,cap,shift,pose)[0] for j in range(M)])
            doc['pending']=dict(body=i,labelled_endpoint_errors=labelled,
                edge_lengths=[str(displacement(q,w)) for q,w in zip(X,X[1:])]);save()
            cloud=compare_cloud(lower,cap,shift,pose,M);doc['pending']['cloud']=cloud;save()
            z=obstruction(cloud,X,r,a(Q(1,10**6)))
            del doc['pending']
            doc['bodies'].append(dict(cap=cap,pose=pose.tolist(),hard_cloud=cloud,chain=z,source_indices=idx.tolist(),labelled_endpoint_errors=labelled,
                endpoint_adjustment=[str(norm([u-v for u,v in zip(p0,p1)]).upper()) for p0,p1 in ((old0,X[0]),(old1,X[-1]))]));save()
        doc.update(status='complete',old_physical_solves=0,scope='The exact represented hard rims and the specified interior positional anchors are tested against every rotational reference. The unmarked Hausdorff bound allows arbitrary rim angle labels. Strictness and tolerances are listed separately for each direction of comparison.');save()
    except BaseException as e:
        doc.update(status='partial',issue=repr(e));save();raise
if __name__=='__main__':main()
