"""Signed physical cut and cap observations of the completed selected Newton trial."""
import base64
import gzip
import hashlib
import json
import math
import os
import re
import subprocess
from fractions import Fraction as F
from pathlib import Path

import fourfold_codazzi_selected_newton_strong_direction as donor

WF='.github/workflows/visible-exact-selected-newton-physical-observations.yml'
TOP=donor.TOP
CONTRACT=TOP/'notes/2026-11-30-selected-newton-physical-observations-contract.md'
RUN=46375549267
JOB=141702094901
EVENT='3b5d7971df688ae1bfdab0e301eea186e3b335ae'
CM=3309
COUNT=4656
D=96
N=12
STOP=128
ORDER=64
need=donor.need
canonical=donor.prim.canonical
sha=donor.tent.sha


def receive():
    import numpy as np
    prim=donor.prim
    run=prim.get('/actions/runs/'+str(RUN))
    job=prim.get('/actions/jobs/'+str(JOB))
    need((run['head_sha'],run['run_attempt'],run['path'],run['conclusion'])==(EVENT,1,donor.WF,'success') and
         (job['run_id'],job['name'],job['conclusion'])==(RUN,'strong-direction','success'),'successful first complete chosen direction')
    n=0;h=hashlib.sha256();alllog=hashlib.sha256();size=0;end=None;cut=None;nodes=None;result=None;digest=None
    regex=re.compile(rb'^(?:\xef\xbb\xbf)?(?:[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:.]+Z[ ]+)?(SELECTED_NEWTON_(?:FORCED_(?:ANCHOR|NODES|RESULT|SHA256))) (.*)$')
    with prim.api('/actions/jobs/'+str(JOB)+'/logs') as stream:
        for line in stream:
            alllog.update(line);size+=len(line)
            match=regex.match(line.rstrip(b'\r\n'))
            if not match:continue
            label,payload=match.groups()
            if label.endswith(b'_SHA256'):
                need(digest is None,'unique complete source output hash')
                digest=payload.decode()
                continue
            data=json.loads(payload)
            if label.endswith(b'_ANCHOR'):
                a,b=data['first'],data['stop'];need(a==n and b==min(a+6,COUNT),'all original directed anchor records')
                z=base64.b64decode(data['base64'],validate=True);raw=gzip.decompress(z)
                need(sha(z)==data['gzip_sha256'] and sha(raw)==data['sha256'] and data['bytes']==len(raw),'each full anchor')
                nb=(b-a)*3*25*4*8
                need(len(raw)==nb+(25*4*8 if b==COUNT else 0),'exact state, two slopes and terminal layout')
                h.update(raw)
                if a<=CM<b:
                    cut=np.frombuffer(raw[:nb],dtype='<f8').reshape(b-a,75,4)[CM-a,:25,:].copy()
                if b==COUNT:end=np.frombuffer(raw[nb:],dtype='<f8').reshape(25,4).copy()
                n=b
            elif label.endswith(b'_NODES'):
                need(nodes is None and n==COUNT,'unique true anchor enclosure')
                nodes=data
            else:
                need(result is None and nodes is not None,'unique complete physical full-space residual')
                result=data
    need(n==COUNT and cut is not None and end is not None and result and result['complete'] and
         result['event']==EVENT and result['common_trial_anchor_sha256']==nodes['trial_archive_sha256']==h.hexdigest()
         and sha(canonical(result))==digest and result['true_residual_quarter_modes_at_most']==480,'whole original trial and true defect')
    return cut,end,result,dict(source_run=RUN,source_job=JOB,source_event=EVENT,
        original_log_bytes=size,original_log_sha256=alllog.hexdigest(),
        complete_newton_source_result_sha256=digest,complete_newton_anchor_sha256=h.hexdigest())


def ball(x):
    x=F(x)
    return arb(fmpq(x.numerator,x.denominator))


def lo(x):
    return F.from_float(math.nextafter(float(x.lower()),-math.inf))


def hi(x):
    return F.from_float(math.nextafter(float(x.upper()),math.inf))


def true_point(context,r):
    helper,base,dr,offs,rows,read,_=context
    knots=[F.from_float(float(x)) for x in base['radial_nodes']]
    piece=next(i for i,(a,b) in enumerate(zip(knots,knots[1:])) if a<r<=b)
    row=next(z for z in rows if F(z['interval'][0])<r<=F(z['interval'][1]))
    l=max(F(row['interval'][0]),knots[piece],r-F(1,1<<120))
    need(l<r,'left true interface trace')
    p=donor.poly
    def point(f,j):
        if j>f.d:return ball(0)
        ix=f.d+j;c=F(sum(f.rows[ix]),p.ONE);e=F(f.e[ix],p.ONE)
        return ball(c-e).union(ball(c+e))
    (unused,v),_=p.cubic(base,offs['base'],piece,l,r,F(helper.ALPHA),F(1))
    (unused,b),_=p.cubic(dr,offs['direction'],piece,l,r,F(1),p.DELTA)
    s=p.scalar(row,'s',l,r,read)
    return [(point(v,j)+(point(s,0) if j==0 else 0),point(b,j)) for j in range(D+1)]


def trigonometric(positive):
    return arb_poly([-z for z in positive[:0:-1]]+positive)


def calc(v,p,jmax):
    m=v[0];z=p[0]
    need(lo(abs(m))>3.,'original moving nonzero mean')
    ang=[ball(0)]+[-v[j]/(j*m) for j in range(1,D+1)]
    dip=[ball(0)]+[-((p[j] if j<=N else 0)-z*v[j]/m)/j for j in range(1,D+1)]
    A=trigonometric(ang);B=trigonometric(dip)
    a0=2*sum(abs(t) for t in ang);b0=2*sum(abs(t) for t in dip)
    vals=[ball(0)]*(jmax+1);refs=[ball(0)]*(jmax+1)
    # The first four true cosine rows also receive every unresolved true mode.
    head=[[ball(0)]*(N+1) for j in range(5)]
    tail=[ball(0)]*5
    powlist=[arb_poly([1])]
    for degree in range(1,ORDER+1):powlist.append((powlist[-1]*A)*(ball(1)/degree))
    def coefficient(poly,k):return poly[k] if 0<=k<len(poly) else ball(0)
    # The scalar phase powers are independent of the observed output mode.
    for d,U in enumerate(powlist):
        x=d*D
        V=U*B;Z=U*A
        for j in range(1,jmax+1):
            f=coefficient(U,x+j);scale=j**d
            vals[j]+=scale*(-z*f+j*coefficient(V,x+D+j))
            refs[j]+=scale*f
            if j<=4:
                head[j][0]+=scale*(-f-j*coefficient(Z,x+D+j))
                for n in range(1,N+1):
                    head[j][n]+=scale*F(j,n).numerator*(coefficient(U,x+j+n)-coefficient(U,x+j-n))/F(j,n).denominator
                # l1 tail of the two shifted rows dominates their l2 norm.
                # Sum of all |U_k| on |k|>N-j bounds both sides combined:
                # positive j+n and negative j-n ranges are disjoint.
                mass=sum(abs(coefficient(U,x+k)) for k in range(-x,x+1) if abs(k)>N-j)
                tail[j]+=scale*mass
    for j in range(1,jmax+1):
        err=(j*a0)**(ORDER+1)*(j*a0).exp()/math.factorial(ORDER+1)
        def pm(q):return (-q).union(q)
        vals[j]=(vals[j]+pm(err*(abs(z)+j*b0)))/(m*m)
        refs[j]=(refs[j]+pm(err))/m
        if j<=4:
            head[j][0]=(head[j][0]+pm(err*(1+j*a0)))/(m*m)
            for n in range(1,N+1):head[j][n]=(head[j][n]+pm(err*2*j/n))/(m*m)
            tail[j]=(tail[j]+err)*j/((N+1)*m*m)
    # Shift the integration contour in the LOWER half plane for positive Fourier j.
    # The actual phase is real on the real line; imaginary a is bounded using sinh.
    tails=[];ref_tails=[];seconds=[]
    for rho in map(F,('1/32','1/16','1/8','1/4','1/2','1')):
        r=ball(rho)
        loss=2*sum(abs(ang[n])*(r*n).sinh() for n in range(1,D+1))
        if lo(r-loss)<=0:continue
        t=(loss-r).exp();p1=jmax+1;g=t**p1/(1-t);g1=g*(p1+t/(1-t))
        H=2*sum(abs(dip[n])*(r*n).exp() for n in range(1,D+1))
        tails.append(hi(2*(abs(z)*g+H*g1)/(m*m)))
        ref_tails.append(hi(2*g/abs(m)))
        newm=abs(m+z);need(lo(newm)>3.,'actual finite Newton trial mean')
        dp=r-loss-H/newm
        if lo(dp)>0:
            q=(-dp).exp();G=q/(1-q);G1=G/(1-q);G2=G1*(1+q)/(1-q)
            seconds.append(hi(2*(abs(z)**2*G/(m*m*newm)+H*abs(z*(2*m+z))*G1/(m*m*newm**2)+H**2*G2/(2*newm**3))))
    need(tails and ref_tails and seconds,'strict true contour tail modulus')
    return vals,refs,head,tail,min(tails),min(ref_tails),min(seconds),(-z/(m*m))

def bounds(x):
    return [str(lo(x)),str(hi(x))]


def payload(context,r,mat,result):
    from flint import arb
    pr=true_point(context,r)
    C=[[ball(F.from_float(float(t))) for t in row] for row in mat[N:]]
    iscut=(r==F(9,10))
    D0=F(result['true_full_raw_defect'])
    E=F(result['whole_infinite_charged_error'])
    ye=F(result['whole_terminal_even_raw_error'])
    ycap=donor.Y
    spans=8
    acc=[]
    for a in range(spans):
        l=ycap*F(2*a-spans,spans);u=ycap*F(2*a+2-spans,spans)
        y=ball(l).union(ball(u))
        v=[b+d*y for b,d in pr]
        p=[((row[3]*y+row[2])*y+row[1])*y+row[0] for row in C]
        vals,refs,head,tail,sigt,rt,sec,meanc=calc(v,p,STOP)
        abslo=lambda z:max(F(0),lo(abs(z)))
        lo1=2*sum(abslo(t) for t in vals[1:])
        up1=2*sum(hi(abs(t)) for t in vals[1:])+sigt
        if iscut:
            # W.1 is relative to the actual fixed nonconstant physical cut reference.
            original=F(13,200)*donor.prim.ACTUAL
            updated=[max(F(0),lo1-sec-original),up1+sec+original]
            allraw=200000*(24100000*E+D0)
            err=list(map(F,result['true_cut_per_quarter_raw_error']))
            cost=F('.11')
        else:
            updated=[max(F(0),2*sum(abslo(a+b) for a,b in zip(refs[1:],vals[1:]))-sec),
                     2*sum(hi(abs(a+b)) for a,b in zip(refs[1:],vals[1:]))+rt+sigt+sec]
            from flint import arb
            yp=(2*sum(t*t for t in [abs(t) for t in p[1:]])).sqrt()
            # Use a positive upper if wide input balls contain signed zero.
            if not yp.is_finite():yp=ball(2*sum(hi(abs(t)) for t in p[1:]))
            ze=F('.00023')*ye+hi(abs(p[0]))+F('.00023')*hi(yp)+F('1.04e-17')
            allraw=ye+ze
            err=[ze]+[ye]*N
            cost=F('.03')
        true=[];elo=F(0)
        for j in range(1,5):
            fee=sum(err[n]*hi(abs(head[j][n])) for n in range(N+1))+allraw*hi(abs(tail[j]))
            # The direct complete raw comparison gives another valid bound on this Fourier row.
            fee=min(fee,cost*allraw)
            l0,h0=lo(vals[j])-fee,hi(vals[j])+fee
            true.append([str(l0),str(h0)])
            elo+=2*max(F(0),l0,-h0)
        acc.append(dict(common_y=[str(l),str(u)],trial_physical_direction_A0=[str(lo1),str(up1)],
            actual_trial_after_unit_step_physical_A0=list(map(str,updated)),whole_A0_second_order_remainder=str(sec),
            trial_signed_four=[bounds(vv) for vv in vals[1:5]],true_tangent_signed_four=true,
            true_tangent_A0_lower=str(elo),trial_independent_physical_mean_direction=bounds(meanc),
            true_independent_physical_mean_direction=[str(lo(meanc)-err[0]*hi(1/(v[0]*v[0]))),str(hi(meanc)+err[0]*hi(1/(v[0]*v[0])))],
            terminal_or_cut_raw_correction=str(allraw),complete_nonlinear_surface=False))
    def hull(key):
        return [str(min(F(z[key][0]) for z in acc)),str(max(F(z[key][1]) for z in acc))]
    return dict(radius=str(r),slabs=acc,trial_physical_direction_A0=hull('trial_physical_direction_A0'),
        trial_after_unit_step_physical_A0=hull('actual_trial_after_unit_step_physical_A0'),
        true_tangent_A0_lower=str(min(F(z['true_tangent_A0_lower']) for z in acc)),
        true_signed_four=[[str(min(F(z['true_tangent_signed_four'][j][0]) for z in acc)),
                          str(max(F(z['true_tangent_signed_four'][j][1]) for z in acc))] for j in range(4)])


def main():
    tree=Path(os.environ['GITHUB_WORKSPACE']).resolve();old=tree/'finite-original'
    ev=os.environ['GITHUB_SHA']
    need(os.environ['GITHUB_RUN_ATTEMPT']=='1' and os.environ['GITHUB_REPOSITORY']==donor.prim.REPO,'first full new observation')
    subjects=[str(TOP/'scripts'/Path(__file__).name),WF,str(CONTRACT),'README.md',str(TOP/'README.md'),
              str(TOP/'scripts'/Path(donor.__file__).name),str(donor.RELAY),str(donor.PARAM)]
    for mod in (donor.native,donor.nominal,donor.prim,donor.poly,donor.tent,donor.tent.audit,donor.tent.original,donor.tent.charged):
        subjects.append(str(TOP/'scripts'/Path(mod.__file__).name))
    def check():
        subprocess.run(['git','pull','--rebase','origin','main'],check=True)
        subprocess.run(['git','diff','--quiet',ev,'HEAD','--',*subjects],check=True)
        head=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
        print('SELECTED_OBS_RULE_HEAD',head,flush=True)
        return head
    import threading,time
    stop=threading.Event();lock=threading.Lock()
    safe_check=check
    def check_locked():
        with lock:return safe_check()
    def watch():
        while not stop.wait(1790):
            try:check_locked()
            except BaseException:os._exit(92)
    check_locked();threading.Thread(target=watch,daemon=True).start()
    # Receive the complete signed fixed binary trial. Do not call its solve or verification targets.
    context=donor.get_native(tree,old)
    global arb,arb_poly,fmpq
    from flint import arb,arb_poly,fmpq
    c,e,res,identity=receive()
    out=[]
    for r,mat in [(F(9,10),c),(F(25,8),e)]:
        data=payload(context,r,mat,res)
        for slab in data.pop('slabs'):
            donor.emit('SELECTED_PHYSICAL_DIRECTION_SLAB',dict(radius=str(r),**slab))
        out.append(data)
    identity.update(complete=True,event=ev,physically_observed_radii=out,actual_selected_data_preserved=True,
                    old_science_calls=0,trial_solve_calls=0,latest_rule_checked_head=check_locked(),
                    source_sha256=sha(Path(__file__).read_bytes()))
    digest=donor.emit('SELECTED_PHYSICAL_DIRECTION_RESULT',identity)
    print('SELECTED_PHYSICAL_DIRECTION_SHA256',digest,flush=True)
    stop.set()


if __name__=='__main__':
    main()
