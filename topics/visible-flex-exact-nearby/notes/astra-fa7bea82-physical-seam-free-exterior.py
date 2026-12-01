"""All exterior cells: the continuous physical first/second normalizer and the true residual price."""
from pathlib import Path
from hashlib import sha256
import sys
src=Path(sys.argv.pop(1))
payload=src.read_bytes()
assert sha256(payload).hexdigest()=='2a5fa7d0d560587287d3ac52575f4fc419eb5ddfe58184b18adc0b4a55ade20d'
baseprog=payload.decode()
assert baseprog.endswith('run()\n')
setup,oldrun=baseprog[:-6].split('def run():\n',1)
setup=setup.replace("return dict(B=B,G=G,y=y,", "return dict(B=B,G=G,y=y,u=u,v=v,m=m,galo=galo,SS=SS,")
exec(compile(setup,str(src),'exec'))
def phi_jet(z):return (z[1],z[3],z[4],0,0,0)
def r_jet(z):return (z[2],z[4],z[5],0,0,0)
def fieldwise(v):
    u,w=v['u'],v['v']; q=v['q'];qj=radial(q); g=v['G'];eta=v['eta']
    d=v['dphi'];dJ=(d/4,d,v['drphi']/4,0,0,0);bJ=radial(v['B'])
    Fu=plus(plus(prod(dJ,phi_jet(u)),prod(radial(eta),prod(prod(qj,qj),phi_jet(w)))),prod(bJ,prod(plus(one,v['SS']),u)))
    Fv=plus(plus(prod(dJ,phi_jet(w)),prod(radial(eta),phi_jet(u))),prod(bJ,prod(plus(one,v['SS']),w)))
    fy=plus(Fu,plus(prod(radial(q[1:]),w),prod(qj,Fv)))
    y=v['y'];qlog=prod(radial(q[1:]),inv(qj,v['qlo']))
    cr=plus(plus(prod(radial(v['B'][1:]),plus(one,prod(y,y))),timesc(prod(bJ,prod(y,fy)),2)),timesc(r_jet(qlog),X(Q(1,2))))
    ml=-v['m'][0].upper();assert ml>0
    mJ=radial([absup(z) for z in v['m']])
    ratio=plus(plus(prod(radial(g[1:]),inv(radial(g),v['galo'])),prod(radial([Fv[0],Fv[2],0]),inv(mJ,ml))),qlog)
    return cr,ratio,ml
def weak_growth(v):
    B=v['B'][0];g=v['G'][0];u=v['u'];w=v['v'];q=v['q'][0]
    # Sum of the two absolute row and column contributions to ||L_phi||.
    lp=B*(8*(u[0]*u[1]+q**2*w[0]*w[1])+4*q*(u[1]*w[0]+u[0]*w[1]))
    x=u[0]+q*w[0];xp=u[1]+q*w[1]
    # Standard NRO reverse rate already contains Bnorm + qrev + dphi/2.
    return v['growth']+v['dphi']+2*v['dpp']+2*lp+2*B*xp*(5*x/4+xp/4)+g*xp
def errcoef(v,rec,ip,p,ml,dim,grad):
    # Per unit genuine residual L2 pair; mean R_v <=1, and it is identically zero on the high band.
    q=v['q'][0];b=v['B'][0];y=v['y'];cc=v['cross']
    mean=1 if dim==193 else 0
    v0=2*b*y[0]*dim**X(Q(1,2))*(1+q)+cc[0]*mean/ml
    vf=2*b*(y[1]*dim**X(Q(1,2))+y[0]*grad)*(1+q)+cc[1]*mean/ml
    e=rec[0]*v0;ef=rec[1]*v0+rec[0]*vf
    se=ef*ip[0]+e*ip[1]
    return e*ip[0]+5*se/4
def line1(v):return fieldwise(v)
# Reuse exactly the directed transport for p,t,k. Replace the second correction and its receiving operator.
part=oldrun[:oldrun.index('        Dk=')]
part=part.replace('t=zero;tp=zero;count=0;', 't=zero;tp=zero;count=0;weak=zero;waistfix=zero;low2=zero;high2=zero;')
part+="""
        cr,ratio,ml=line1(v)
        aa=(a,d,ar,0,0,0)
        # Dhat k=rec*[chat_r-c(ratiohat+p_r/p)] - a k_phi.
        Dk=plus(prod(rec,plus(cr,prod(cc,plus(ratio,prod(r_jet(pp),ip))))),prod(aa,phi_jet(k)))
"""
part+=oldrun[oldrun.index('        pphi='):oldrun.index('        if prev is not None')]
part+="""
        if count==1:waist=b[0]
        # The added homogeneous diagonal wave has its genuine angular average.
        fix=cc[0]+2*be*y[1]*y[0]/4+v['G'][0]*y[1]
        waistfix=(waistfix+h0*joint*waist*fix).upper()
        weak=(weak+h0*weak_growth(v)).upper()
        wjoint=(2*single).sqrt()*stateweight*weak.exp()
        gl=X(2*16*sum(j*j for j in range(1,97))).sqrt()
        gh=X(2*16*sum(j*j for j in range(97,289))).sqrt()
        low2=(low2+h0*(wjoint*errcoef(v,rec,ip,p,ml,193,gl))**2).upper()
        high2=(high2+h0*(wjoint*errcoef(v,rec,ip,p,ml,384,gh))**2).upper()
        if prev is not None and piece!=prev:jumps+=1
        prev=piece
        for key,value in dict(p=p,prop=prop,weak=weak.exp(),fix=waistfix).items():stats[key]=high(stats.get(key,zero),value)
    assert last==end and prev==2547 and jumps==2547
    raw=X('4.848889e-8')*low2.sqrt()+X('1.17560e-19')*high2.sqrt()
    print(json.dumps(dict(complete=True,cells=count,seams_with_zero_jump=jumps,to=str(end),ordinary_weak_substitution=out(raw),
        low_unit=out(low2.sqrt()),high_unit=out(high2.sqrt()),ordinary_strong_second=out(body),
        extra_diagonal_waist_fix=out(waistfix),waist_jump=0,weak_propagator=out(stats['weak']),scale='max label ||I²F||')),flush=True)
"""
exec(compile('def run_new():\n'+part+'\nrun_new()\n',str(Path(__file__)),'exec'))
