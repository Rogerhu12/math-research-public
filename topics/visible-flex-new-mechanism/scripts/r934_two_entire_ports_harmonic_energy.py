"""Two actual marked rims give a directed all-Fourier Dirichlet test for one R934 material."""
import argparse
import hashlib
import json
import os
from fractions import Fraction as Q
from pathlib import Path
from time import monotonic
from r894_certified_mass_energy_on_registered_tangent_boxes import I,PI,hull,interval,wave
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import T,END,one,zero
from r934_fixed_registered_orbit_metric_and_boundary_scattering import (
    breaks,target,physical,pack,unpack,norm2,exact_angular_rule)


def write(path,doc):
    data=json.dumps(doc,sort_keys=True,separators=(',',':'),allow_nan=False).encode()+b'\n'
    tmp=path.with_suffix('.tmp')
    tmp.write_bytes(data);os.replace(tmp,path)
    return hashlib.sha256(data).hexdigest()


def enclosure(x,y):
    a=max(x.lo,y.lo);b=min(x.hi,y.hi)
    if a>b:raise ArithmeticError('disjoint direct and midpoint Fourier bounds')
    return I(a,b)


def maxabs(x):
    return max(abs(x.lo),abs(x.hi))


def trace_cell(f,side,lo,hi,nmax):
    t=Q(0) if side==0 else END;patch='bridge' if side==0 else 'return';mid=(lo+hi)/2
    Y=physical(f,patch,t,t,lo,hi);M=physical(f,patch,t,t,mid,mid)[0]
    X=Y[0];V=Y[2];A=Y[5];h=hi-lo;out=[]
    for n in range(nmax+1):
        c,s=wave(lo,hi,n) if n else (one,zero)
        cm,sm=wave(mid,mid,n) if n else (one,zero)
        row=[]
        functions=[(c,-n*s,cm)]
        if n:functions.append((s,n*c,sm))
        for w,w1,wm in functions:
            values=[]
            for x,v,a,m in zip(X,V,A,M,strict=True):
                # Midpoint quadrature remainder, with second derivatives in true radians.
                acc=a*w+2*v*w1-n*n*x*w
                err=PI.hi**2*h**3*maxabs(acc)/6
                values.append(enclosure(h*x*w,h*m*wm+hull(-err,err)))
            row.append(values)
        out.append(row)
    return out


def integrate_traces(f,n,panels):
    whole=[]
    for side in (0,1):
        sums=[[[zero]*3 for _ in range(1 if i==0 else 2)] for i in range(n+1)]
        for j in range(panels):
            row=trace_cell(f,side,Q(j,panels),Q(j+1,panels),n)
            for i in range(n+1):
                for k in range(len(sums[i])):
                    sums[i][k]=[x+y for x,y in zip(sums[i][k],row[i][k],strict=True)]
        whole.append(sums)
    return whole


def radial_density(f,lo,hi):
    patch='bridge' if hi<=T else 'return'
    e,b,c,m=target(f,patch,lo,hi);D=c.sqrt()
    return [(hi-lo)*m/D,(hi-lo)*b/(2*PI*c),(hi-lo)*m*D]


def exp_positive(q):
    if q<0:raise ValueError('negative hyperbolic exponent')
    n=0
    while q>Q(1,2):q/=2;n+=1
    term=one;acc=one
    for j in range(1,23):
        term=term*q/j;acc+=term
    next_term=term*q/23
    # Ratio of all subsequent positive series terms is no greater than q/24.
    acc=I(acc.lo,(acc+next_term/(1-q/24)).hi)
    for _ in range(n):acc=acc.sq()
    return acc


def tanh_coth_lower(x):
    # x equals nH; tanh(x/2) increases and coth(x/2) decreases in x.
    lo=exp_positive(min(Q(32),x.lo))
    tl=((lo-one)/(lo+one)).lo
    ch=Q(1)
    if x.hi<32:
        hi=exp_positive(x.hi)
        if hi.lo>1:ch=max(Q(1),((hi+one)/(hi-one)).lo)
    return max(Q(0),tl),ch


def energies(traces,Z,turn,area,a,b,eta):
    a,b,eta=Q(a),Q(b),Q(eta)
    if a<=0 or not 0<=eta<1 or Z.lo<=0:raise ValueError('invalid conformal strip')
    H=Z/a;phase=b*H/(2*PI)-turn
    K=(1+eta)*(a+(1+b*b)/a)*area
    A,B=traces
    means=[v-u for v,u in zip(B[0][0],A[0][0],strict=True)]
    lower=(norm2(means)/H).lo;terms=[str(lower)];prefix=[str(lower)]
    for n in range(1,len(A)):
        cs,sn=wave(phase.lo,phase.hi,n);rc,rs=B[n]
        V=[[x*cs+y*sn for x,y in zip(rc,rs,strict=True)],
           [y*cs-x*sn for x,y in zip(rc,rs,strict=True)]]
        t,c=tanh_coth_lower(n*H)
        d=zero
        for U,W in zip(A[n],V,strict=True):
            summed=[u+w for u,w in zip(U,W,strict=True)]
            diff=[w-u for u,w in zip(U,W,strict=True)]
            # These are the unscaled cosine/sine integrals. Their squared coefficients
            # in the orthonormal real basis carry a factor of two.
            d+=n*(t*norm2(summed)+c*norm2(diff))
        lower+=d.lo;terms.append(str(d.lo));prefix.append(str(lower))
    return dict(a=str(a),b=str(b),height=pack(H),phase_turn=pack(phase),target_energy=pack(K),
          mode_lower=terms,prefix_lower=prefix,full_energy_slack_upper=str(K.hi-lower),
          strict_exclusion=lower>K.hi,relative_error=str(eta))


def run(config,outdir):
    outdir.mkdir(exist_ok=True,parents=True)
    if config.get('source')!='R934-rational-reference-v1':raise ValueError('unknown physical port identity')
    f=dict(config['frozen'])
    if f.pop('port_rule')!='R932_value_of_the_three_zero_controls':raise ValueError('unknown hard ports')
    f['port']=[str(Q(x)) for x in (.0125,.0025,.0025*.625)]
    exact_angular_rule(f)
    out=dict(source=f,started=True,complete=False,strict_exclusions=[],levels=[])
    write(outdir/'summary.json',out)
    cache={};begin=monotonic()
    for level in config['levels']:
        if monotonic()-begin>config['seconds']:break
        n=level['frequency'];p=level['boundary_panels']
        tr=integrate_traces(f,n,p)
        trace_doc=[[[[pack(v) for v in xyz] for xyz in z] for z in port] for port in tr]
        trace_sha=write(outdir/f'traces-{p}.json',trace_doc)
        cells=[];failed=[]
        def integrate(lo,hi,depth):
            key=(lo,hi)
            if key not in cache:
                try:cache[key]=radial_density(f,lo,hi)
                except ArithmeticError as e:cache[key]=str(e)
            v=cache[key]
            if isinstance(v,str):
                if depth>=config['extra_depth']:
                    failed.append([str(lo),str(hi),v]);return
                m=(lo+hi)/2;integrate(lo,m,depth+1);integrate(m,hi,depth+1);return
            cells.append([str(lo),str(hi),*[pack(r) for r in v]])
        us=breaks();count=level['radial_subdivision']
        for u,v in zip(us[:-1],us[1:],strict=True):
            for j in range(count):integrate(u+(v-u)*j/count,u+(v-u)*(j+1)/count,0)
        row=dict(level=level,trace_sha256=trace_sha,resolved_cells=len(cells),unresolved=failed)
        row['radial_cells_sha256']=write(outdir/f'radial-{count}.json',dict(cells=cells,unresolved=failed))
        if not failed:
            if sum((Q(s[1])-Q(s[0]) for s in cells),Q(0))!=END:raise ValueError('incomplete radial cells')
            Z,tw,area=[sum((unpack(s[i]) for s in cells),zero) for i in (2,3,4)]
            row.update(conformal_height=pack(Z),original_phase_turn=pack(tw),normalized_area=pack(area))
            row['tests']=[energies(tr,Z,tw,area,a,b,config['eta']) for a,b in config['weights']]
            out['strict_exclusions'].extend([dict(level=level,a=v['a'],b=v['b'],debit=v['full_energy_slack_upper'])
                                             for v in row['tests'] if v['strict_exclusion']])
        out['levels'].append(row);write(outdir/'summary.json',out)
    out['complete']=len(out['levels'])==len(config['levels'])
    out['strict_exclusion_of_this_fixed_material']=bool(out['strict_exclusions'])
    out['full_embedding_or_reach_established']=False
    digest=write(outdir/'summary.json',out)
    print(json.dumps(dict(complete=out['complete'],sha256=digest,strict_exclusions=out['strict_exclusions'],
                          resolved=[not bool(x['unresolved']) for x in out['levels']]),separators=(',',':')),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('config',type=Path);parser.add_argument('output',type=Path)
    args=parser.parse_args()
    run(json.loads(args.config.read_bytes()),args.output)
