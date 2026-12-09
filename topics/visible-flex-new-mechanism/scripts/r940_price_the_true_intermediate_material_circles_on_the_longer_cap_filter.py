"""Price the material circles inside the installed physical filter, with its own terminal line."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx
import r940_refine_the_two_true_cut_lines_from_the_first_eight_physical_layers_and_a_wronskian as core
A=core.A
c=F('1.285'); R=F('1.49')
def ramp(t):
    if t==0:return arb(0)
    if t==1:return arb(1)
    z=A(t)
    return 1/(1+(1/z-1/(1-z)).exp())
def main():
    cfg,out=map(Path,sys.argv[1:]);cfg=json.loads(cfg.read_text());out.mkdir(exist_ok=True)
    ctx.prec=cfg['bits'];N=cfg['order'];ctx.cap=N+2
    knots=core.grid(cfg['panels']);flat=core.flatten_nodes(knots,N)
    wf=flat[-1];entry=F('.10');z=c+F('.001')+entry
    rows=[];bins=[];legs=[]
    for n in range(1,514):
        h=F('.02')/n**2;H=A('.00002')*(1-arb(n).sqrt()).exp();L=H*(A(h)/A(z))**2
        rows.append((z,h,H,L));z+=3*h
    def add(r,h,w0,w1,kind,si):
        legs.append((r,h,w0,w1,kind,si))
        panels=1024 if si<2 else (8 if kind=='constant' else 64)
        a=A('.03');d=A('.0024');wc=a/(1-a*a).sqrt();last=wc if kind=='flatten' else w0
        for k in range(panels):
            t=F(k+1,panels)
            if kind=='flatten':
                nu=a-d*A(F(k,panels)).union(A(t));S=ramp(F(k,panels)).union(ramp(t))
                nb=last-d/panels*(1-S)/((1-nu*nu)*(1-nu*nu).sqrt())
            elif kind=='constant': nb=w0
            elif kind=='reciprocal':
                S=ramp(t);nb=1/((1-S)/w0+S/w1)
            else: nb=w0*((w1/w0).log()*ramp(t)).exp()
            bins.append((r+h*F(k,panels),r+h*t,arb(last.union(nb).upper())**2))
            last=nb
    wc=flat[0]
    add(c,F('.001'),wc,wf,'flatten',0)
    add(c+F('.001'),entry,wf,rows[0][3],'blend',1)
    for i in range(8):
        r,h,H,L=rows[i];L1=rows[i+1][3];kind='reciprocal' if i<4 else 'blend'
        add(r,h,L,L,'constant',i+2);add(r+h,h/2,L,H,kind,i+2)
        add(r+3*h/2,h,H,H,'constant',i+2);add(r+5*h/2,h/2,H,L1,kind,i+2)
    for i in range(8,512):
        r,h,H,L=rows[i];bins.append((r,r+3*h,H*H))
    bins.append((rows[512][0],R,A('1e-52')))
    addresses={}
    for j in (2,3):
        m=j*j; coeff=arb(m*(m-1)).sqrt();aa,bb=cfg['ninth'][str(j)]
        ratio=A(aa).union(A(bb));right=arb(1)
        for si in range(9,-1,-1):
            if si<2: Q= wf if si==0 else (wf*rows[0][3]).sqrt()
            else:
                rs,hs,H,L=rows[si-2];Q=coeff*H*A(hs)/A(rs)**2
            stage=core.ident()
            x=ratio/Q;mid=x.mid()
            for r,h,w0,w1,kind,idx in reversed(legs):
                if idx!=si:continue
                sec={}
                M=core.one_leg((A(r),A(h),w0,w1,kind),j,Q,knots,flat,N,sec)
                for k,matrix in sec.items():
                    rad=r+h*F(k,8)
                    part=core.product(matrix,stage)
                    addresses.setdefault(rad,{})[j]=right*(part[0]+part[1]*x)
                stage=core.product(M,stage)
            den=stage[0]+stage[1]*x
            if not(abs(den).lower()>0):
                raise ArithmeticError(f"nonzero whole stage {si}, mode {j}: {den}")
            ratio=Q*((stage[2]+stage[3]*mid)/(stage[0]+stage[1]*mid)+core.symmetric(core.arabs(x-mid)/abs(den).lower()**2))
            right*=den
        for rad,vs in addresses.items():vs[j]/=right
    outrows=[];best={}
    for rad,amps in sorted(addresses.items()):
        q=A(rad);mass=arb(0)
        for a,b,wsq in bins:
            if b<=rad:continue
            z=A(b);weight=(A(b-rad)*(z+q)).sqrt()/z
            mass+=A(b-max(rad,a))*wsq*weight
        d=(A(R-rad)*A(R+rad)).sqrt()
        row={'radius':float(rad),'height_over_cut':{str(j):[str(amps[j].lower()),str(amps[j].upper())] for j in (2,3)},'I_upper':str(mass.upper())}
        for label,C in [('exact',arb(1)),('fixed',1+A('1e-6')),('both',(1+A('1e-6'))/(1-A('1e-6')))]:
            B=((C-1)*d*d+C*d*mass).sqrt().upper()
            row[label+'_B']=str(B)
            for j in (2,3):
                low=abs(amps[j]).lower()
                if low>0:
                    upper=arb(B)/low
                    k=label+str(j)
                    if k not in best or upper.upper()<best[k][1].upper():best[k]=(rad,upper)
        outrows.append(row)
        if rad in [rows[i][0] for i in range(8)]:
            print('ACTUAL_LAYER_ENTRANCE',json.dumps(row),flush=True)
    report={'all_sections':outrows,'best_single_mode':{k:[float(r),str(v.upper())] for k,(r,v) in best.items()}}
    print('TRUE_INTERMEDIATE_CIRCLE_SINGLE_MODE_BUDGETS', json.dumps(report['best_single_mode']),flush=True)
    (out/'weighted-true-motion-and-height-on-the-actual-first-eight-layers.json').write_text(json.dumps(report)+'\n')
if __name__=='__main__': main()
