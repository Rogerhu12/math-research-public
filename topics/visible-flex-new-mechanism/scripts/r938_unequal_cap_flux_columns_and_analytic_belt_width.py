#!/usr/bin/env python3
"""Couple the actual measured regular modes of unequal caps through a spatial belt.

Evaluate the additional unit incoming flux columns at k=4 and k=6. The
physical half-width is determined by the two-hemisphere cubic compatibility.
No old (h,beta) scan is repeated. A numerical pair is accepted only after
each first eigenmode is independently relocated on its own true metric and
the two forced integrals are integrated again with the actual matched data.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

import r938_two_separated_negative_turns_and_a_new_small_polar_disk as new
jet=new.jet; flat=jet.flat
A0=.1175


def intervals(label,pr,P,v):
    if label=='two':
        d=P[:,0]; pc,w=new.base(P,v)
        for i,wi in enumerate(w):
            edges=new.subdivisions(P,i)
            for l,r in zip(edges[:-1],edges[1:]):
                def angle(x,l=l,r=r,i=i,wi=wi):
                    b,n=new.slope(P,v,i,l+x*(r-l))
                    return b,np.divide(n,wi,out=0*n,where=wi!=0)
                yield wi*(r-l),angle
    else:
        pc=float(pr.p(pr.outer)); T,h,sh=flat.lengths(pc,P,v,1.)
        for name,wi in (('positive',T),('shelf',sh),('negative',h)):
            ed=(0*T,P[:,3],1-P[:,4],1+0*T) if name=='positive' else (0*T,1+0*T)
            for l,r in zip(ed[:-1],ed[1:]):
                def angle(x,l=l,r=r,name=name):
                    return flat.segment(l+x*(r-l),P,v,T,h,1.,name)
                yield wi*(r-l),angle
        edges=np.unique(np.r_[flat.D,pr.outer,pr.edges[(pr.edges>flat.D)&(pr.edges<pr.outer)]])[::-1]
        for hi,lo in zip(edges[:-1],edges[1:]):
            def angle(x,hi=hi,lo=lo):
                b,n=pr.angle(float(hi-(hi-lo)*x)); return b+0*v,n+0*v
            yield hi-lo+0*v,angle


def rhs(p,b,n,y):
    old=jet.deriv(p,b,n,y[:10]); sy=np.sin(b); pd=-np.cos(b); a,f=y[:2]
    l=a/(p*sy); m=f/(2*p*p); nr=n*p/sy
    af,ff,iF,ag,fg=y[10:]; l4=af/(p*sy); m4=ff/(4*p*p)
    # Cross response of cubic forcing to the independent homogeneous flux column.
    ef=(m*m4+nr*l*l4)*p/sy
    return np.concatenate((old,np.stack((sy*ff/p**2,16*p*n*af/sy**2,
            (4*p*a+sy*pd*f)*ef,sy*fg/p**2,36*p*n*ag/sy**2))))


def init(v,a4=None,f4=None):
    y=np.zeros((15,len(v))); y[[0,4,6,11,14]]=1.
    if a4 is not None: y[2]=a4; y[3]=f4
    return y


def reduce(y,d):
    a,f,b,g,c,j,aa,kk,ip,ih,af,ff,iF,ag,fg=y
    R4a=4*c+j; R4f=4*af+ff; R4p=4*b+g
    p=new.spherical_integrals(a,b,d); drA=new.spherical_integrals(a,b+c,d)-p
    drF=new.spherical_integrals(a,b+af,d)-p
    z=R4f/R4a; c4=-R4p/R4a
    return dict(R2=2*a+f,R4a=R4a,R4f=R4f,R4forced=R4p,R6a=6*aa+kk,R6f=6*ag+fg,
        Z=z,waist4=c4,I0=ip+p+c4*(ih+drA),J=iF+drF-z*(ih+drA),
        input_integral=ip+p,sphere_A2=a,sphere_A4_part=b)


def batch(label,pr,P,v,steps):
    p=1+0*v; y=init(v)
    for wi,angle in intervals(label,pr,P,v):
        dt=wi/steps
        for j in range(steps):
            x=j/steps; b,n=angle(x); k1=rhs(p,b,n,y); q1=-np.cos(b)
            b,n=angle(x+.5/steps); q2=-np.cos(b)
            k2=rhs(p+dt*q1/2,b,n,y+dt*k1/2); k3=rhs(p+dt*q2/2,b,n,y+dt*k2/2)
            b,n=angle(x+1/steps); q4=-np.cos(b); k4=rhs(p+dt*q2,b,n,y+dt*k3)
            p+=dt*(q1+4*q2+q4)/6; y+=dt*(k1+2*k2+2*k3+k4)/6
    d=P[:,0] if label=='two' else 0*v+flat.D
    return reduce(y,d)


def exact(label,pr,q,v,tol,a4=None,f4=None):
    P=q[None]; vv=np.array([v]); y=np.r_[1.,init(vv,a4,f4).ravel()]
    for w,ang in intervals(label,pr,P,vv):
        wi=w[0]
        if wi==0: continue
        def field(t,y):
            b,n=ang(t); b=b[0]; n=n[0]
            return wi*np.r_[-np.cos(b),rhs(y[0],b,n,y[1:])]
        iv=solve_ivp(field,(0.,1.),y,method='DOP853',rtol=tol,atol=tol*.01,max_step=1/9)
        if not iv.success: raise ValueError(iv.message)
        y=iv.y[:,-1]
    d=q[0] if label=='two' else flat.D
    return {k:float(z[0]) for k,z in reduce(y[1:,None],np.array([d])).items()}


def width(i,j):
    S=i['I0']+j['I0']; a=-.5*(i['Z']+j['Z']+(i['J']-j['J'])*(i['waist4']-j['waist4'])/S)
    den=2*a+i['Z']+j['Z']; f=(i['waist4']-j['waist4'])/den
    c=i['waist4']-(a+i['Z'])*f
    D6=i['R6a']*(-a*j['R6a']-j['R6f'])-j['R6a']*(a*i['R6a']+i['R6f'])
    d4=-i['R4a']*j['R4a']*den
    return dict(half_width=a,coefficient4=c,flux4=f,flux3=i['I0']+i['J']*f,
                determinant4=d4,determinant6=D6,width_denominator=den,
                summed_cubic_width_derivative=-2*(i['J']-j['J'])*(i['waist4']-j['waist4'])/den**2)



def third(label,pr,q,v,tol,a4,f4,a32=0.,f32=0.,a36=0.,f36=0.,keep=False):
    P=q[None]; vv=np.array([v]); y=np.r_[1.,init(vv,a4,f4).ravel(),a32,f32,a36,f36]
    path=[]; stamp=0.
    for wi,ang in intervals(label,pr,P,vv):
        w=wi[0]
        if w==0: continue
        def field(t,y):
            b,n=ang(t); b=b[0]; n=n[0]; p=y[0]; z=y[1:16]; sy=np.sin(b); pd=-np.cos(b)
            first=jet.shape(p,pd,sy,n,z[:10])
            _,E2,_,l,m,nn,l0,n0,l4,m4,n4,*_=first
            E6=(-m*m4-l*n4/2-nn*l4/2)*p/sy
            a,f,c,j=y[16:]; extra=[sy*f/p**2+sy*pd*E2,4*p*(n*a/sy**2-E2),
                                    sy*j/p**2+sy*pd*E6,36*p*(n*c/sy**2-E6)]
            return w*np.r_[pd,rhs(p,b,n,z),extra]
        sol=solve_ivp(field,(0.,1.),y,method='DOP853',rtol=tol,atol=tol*.01,max_step=1/9,dense_output=keep)
        if not sol.success: raise ValueError(sol.message)
        if keep: path.append((stamp,w,ang,sol.sol))
        stamp+=w; y=sol.y[:,-1]
    d=q[0] if label=='two' else flat.D
    a,b=y[1],y[3]; R=np.tan(d/2)
    c0=(a*b/8-a**3/32)/R**6; c1=-a**3/(48*R**6)
    coeff=np.polynomial.polynomial.polymul(np.polynomial.polynomial.polymul([1,1],[3,1]),[c0,c1])
    robin=8*R**4*sum(ck*R**(2*i)/(6+2*i) for i,ck in enumerate(coeff))
    A,F,C,J=y[16:]; res=dict(R32_true=float(F+2*A-robin),R36_true=float(J+6*C),A36=float(C),
                               A32=float(A),F32=float(F),regular_disk_Robin=float(robin))
    return (res,path,y,d) if keep else res

def geom(label,pr,q,v):
    if label=='two':
        g=new.geometry(q[None],np.array([v]),4096)
        return float(g['D_upper'][0]),float(g['curvature_upper'][0])
    p=float(pr.p(pr.outer)); g=flat.envelope(p,q[None],np.array([v]),4096)
    return float(2*g[2][0]),max(1/p,float(g[3][0]))


def read_np(summary,key,directory):
    item=summary[key]; p=Path(directory)/item['name']
    if hashlib.sha256(p.read_bytes()).hexdigest()!=item['sha256']: raise ValueError('previous NPZ checksum differs')
    return np.load(p)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--old-summary',required=True); ap.add_argument('--old-states',required=True)
    ap.add_argument('--two-summary',required=True); ap.add_argument('--two-states',required=True)
    ap.add_argument('--expected-two-sha',required=True); ap.add_argument('--refine',default=3,type=int)
    ap.add_argument('--output',default='r938_unequal_caps_and_physical_width.json')
    ap.add_argument('--state-dir',default='r938_unequal_caps_and_physical_width_states')
    args=ap.parse_args(); start=time.perf_counter_ns(); dest=Path(args.state_dir); dest.mkdir(exist_ok=True,parents=True)
    hashes=[]; sets=[]; out=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),families=[],refined=[])
    for label,path,sha,npzdir in (('one',args.old_summary,'f5b517373315aca3492570ce355b0806bff5cac50be2b9e38936b316ca41f950',args.old_states),
                                  ('two',args.two_summary,args.expected_two_sha,args.two_states)):
        bb=Path(path).read_bytes(); h=hashlib.sha256(bb).hexdigest()
        if h!=sha: raise ValueError('wrong input summary')
        hashes.append(h); rec=json.loads(bb); arr=read_np(rec,'coarse_archive' if label=='one' else 'state',npzdir)
        P=arr['parameters']; v=arr['beta']; d=arr['diameter_upper' if label=='one' else 'D_upper']; cur=arr['curvature_upper']
        sets.append((label,P,v,d,cur))
    flat.old.he.geometry('short-wide'); pr=flat.old.he.IntegratedProfile(720); inner=flat.old.fixed_inner(pr,2)[0]
    labels=[]; rows=[]; vals={}; allv=[]; D=[]; C=[]
    for label,P,v,d,cur in sets:
        pieces=[]
        for ix in np.array_split(np.arange(len(v)),max(1,len(v)//400+1)):
            if len(ix): pieces.append(batch(label,pr,P[ix],v[ix],42))
        A={k:np.concatenate([r[k] for r in pieces]) for k in pieces[0]}
        for k,ar in A.items(): vals.setdefault(k,[]).extend(ar)
        labels.extend([label]*len(P)); rows.extend(P); allv.extend(v); D.extend(d); C.extend(cur)
        out['families'].append(dict(label=label,count=len(P),Z_range=[float(A['Z'].min()),float(A['Z'].max())],
                   J_range=[float(A['J'].min()),float(A['J'].max())]))
    v=np.array(allv); D=np.array(D); C=np.array(C); vals={k:np.array(z) for k,z in vals.items()}
    A=dest/'true_extra_inlet_columns.npz'; np.savez_compressed(A,label=labels,beta=v,D=D,curvature=C,**vals)
    out.update(input_sha256=hashes,columns=dict(name=A.name,sha256=hashlib.sha256(A.read_bytes()).hexdigest()))
    flat.save(args.output,out); positive=0; thick=0; selection=[]; largest=None
    for i in range(len(v)-1):
        a={k:x[i] for k,x in vals.items()}; b={k:x[i+1:] for k,x in vals.items()}
        with np.errstate(invalid='ignore',divide='ignore',over='ignore'):
            ww=width(a,b); lens=ww['half_width']
            valid=np.isfinite(lens)&(lens>0)&np.isfinite(ww['flux4'])&(abs(ww['determinant4'])>1e-9)&(abs(ww['determinant6'])>1e-9)
            dia=np.maximum(D[i],D[i+1:])+2*np.maximum(0,lens-A0); kap=np.maximum(C[i],C[i+1:])
            good=valid&(dia*kap<10)&(.718175/dia>.3)
        positive+=int(sum(valid)); thick+=int(sum(good))
        if len(lens) and np.any(np.isfinite(lens)):
            j=np.nanargmax(np.where(np.isfinite(lens),lens,-np.inf))
            el=(float(lens[j]),i,i+1+j)
            if largest is None or el[0]>largest[0]: largest=el
        local=[]
        for j in np.flatnonzero(valid):
            # Prioritize a well-conditioned admissible pair, then a physically closest alternative.
            q=(not good[j],max(0.,dia[j]*kap[j]/10-1)+max(0.,.3-.718175/dia[j]),
               max(0.,.02-lens[j]),abs(ww['flux4'][j])/(1+abs(ww['coefficient4'][j])),i,i+1+j)
            local.append(q)
        if local:
            selection.extend(sorted(local)[:max(1,args.refine)])
            selection=sorted(selection)[:max(1,args.refine)]
    selection.sort(); out.update(tested_pairs=len(v)*(len(v)-1)//2,positive_finite_widths=positive,
        passing_initial_pairs=thick,maximum_algebraic_width=None if largest is None else [largest[0],int(largest[1]),int(largest[2])])
    flat.save(args.output,out); print(json.dumps(dict(pairs=out['tested_pairs'],positive=positive,thick=thick,largest=out['maximum_algebraic_width'])),flush=True)
    if not selection and largest is not None: selection=[(True,0,0,0,largest[1],largest[2])]
    fixed={}
    def get(i,tol):
        key=(i,tol)
        if key in fixed: return fixed[key]
        q=rows[i]; cent=v[i]; tag=labels[i]
        if tag=='two': f=lambda x:new.exact(q,x,tol,False)
        else: f=lambda x:flat.adaptive(pr,inner,q,x,tol)[0]
        for delta in (.001,.004,.012,.035):
            lo=max(.008,cent-delta); hi=min(q[1]-.002 if tag=='two' else .549,cent+delta)
            if f(lo)*f(hi)<=0: break
        else: raise ValueError('cannot rebracket actual first pole')
        vv=brentq(f,lo,hi,xtol=1e-13); columns=exact(tag,pr,q,vv,tol)
        fixed[key]=(vv,columns); return vv,columns
    for _,_,_,_,i,j in selection[:args.refine]:
        rec=dict(indices=[int(i),int(j)],labels=[labels[i],labels[j]],rows=[rows[i].tolist(),rows[j].tolist()])
        out['refined'].append(rec)
        try:
            steps=[]
            for tol in (2e-8,2e-10,6e-12):
                vi,ai=get(i,tol); vj,aj=get(j,tol); w=width(ai,aj)
                steps.append(dict(tol=tol,beta=[float(vi),float(vj)],caps=[ai,aj],width_solution=w))
            rec['fixed_refinements']=steps
            h=w['half_width']; c=w['coefficient4']; f=w['flux4']
            gi=geom(labels[i],pr,rows[i],vi); gj=geom(labels[j],pr,rows[j],vj)
            dia=max(gi[0],gj[0])+2*max(0,h-A0); kap=max(gi[1],gj[1])
            rec['initial_geometry']=dict(individual=[list(gi),list(gj)],D_upper=dia,curvature_upper=kap,
                scaled_curvature=.1*dia*kap,macro_lower=.718175/dia,physical_width=h>0)
            ii=exact(labels[i],pr,rows[i],vi,9e-12,c+h*f,f)
            jj=exact(labels[j],pr,rows[j],vj,9e-12,c-h*f,-f)
            rec['direct_full_forced_check']=dict(true_four_Robin=[ii['R4forced'],jj['R4forced']],
                true_integrals=[ii['input_integral'],jj['input_integral']],
                true_cubic_sum=ii['input_integral']+jj['input_integral'],
                centre_flux3_error=ii['input_integral']-w['flux3'])
            p6=third(labels[i],pr,rows[i],vi,8e-12,c+h*f,f)
            m6=third(labels[j],pr,rows[j],vj,8e-12,c-h*f,-f)
            mat=np.array([[ai['R6a'],h*ai['R6a']+ai['R6f']],[aj['R6a'],-h*aj['R6a']-aj['R6f']]])
            c6,f6=np.linalg.solve(mat,-np.array([p6['R36_true'],m6['R36_true']]))
            f3=w['flux3']
            rec['matched_third_fields']=dict(waist6=float(c6),flux6=float(f6),waist2=0.,flux2=f3,
                plus=third(labels[i],pr,rows[i],vi,6e-12,c+h*f,f,h*f3,f3,c6+h*f6,f6),
                minus=third(labels[j],pr,rows[j],vj,6e-12,c-h*f,-f,-h*f3,-f3,c6-h*f6,-f6))
            rec['status']='independent real cap transfers and direct matched-forcing check'
        except (ValueError,ZeroDivisionError) as exc: rec['status']=str(exc)
        out['elapsed_ns']=time.perf_counter_ns()-start; flat.save(args.output,out)
        print(json.dumps(dict(status=rec['status'],geometry=rec.get('initial_geometry'),cubic=rec.get('direct_full_forced_check'))),flush=True)
    out['elapsed_ns']=time.perf_counter_ns()-start; flat.save(args.output,out)


if __name__=='__main__':
    main()
