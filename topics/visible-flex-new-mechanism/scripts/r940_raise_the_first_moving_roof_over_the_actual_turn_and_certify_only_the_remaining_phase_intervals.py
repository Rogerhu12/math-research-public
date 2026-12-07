"""Retain every certified phase and test the new homothetic canopy only on the true previous residual."""
import json,sys,time
from pathlib import Path
import r940_enclose_the_whole_rolling_roof_opening_and_the_strong_convex_support_condition_on_every_physical_shoulder_and_phase as old
g=old.g;Q=old.Q;I=old.I;F=old.F;r=old.r;ph=old.ph;DT=old.DT;interp=old.interp;coords=old.coords;width=old.width;ctx=old.ctx

def dilate(k,x):
    if k!=0:return F(1)
    u=(1-x)/DT
    return 1+F(1,4)*min(F(1),16*u,16*(1-u))

def certify(k,a,b,N):
    lam=I(a,b);h=lam*g.P;c=(1-g.sq(h)).sqrt();sx,sy,sz,zc=[interp(k,a,b,j) for j in range(4)]
    ix,iy,iz=[1/g.sq(v) for v in (sx,sy,sz)];m=g.core.band.box(min(v.lower() for v in (ix,iy,iz)),min(v.upper() for v in (ix,iy,iz)))
    A1,B,d,z,parts,turns,eta=g.pose(a,b);stats=[None,None];fails=[];negative=[];nt=0
    def check(X,Z,tx,tz,w,tag,il,inner=None):
        nonlocal nt;nt+=1
        rx,rz=(X-Q(r)*tz,Z+Q(r)*tx-zc) if inner is None else inner
        e=Q(min(dilate(k,a),dilate(k,b)))**2-ix*g.sq(rx)-iz*g.sq(rz)-iy*g.sq(w)
        f=ix*rx*tz-iz*rz*tx+Q(1+r)*m
        for ii,el in enumerate((e,f)):
            if stats[ii] is None or stats[ii]>el.lower():stats[ii]=el.lower()
            if not el>0:
                rec=(tag,il,ii,str(el))
                if len(fails)<8:fails.append(rec)
                if el<0 and len(negative)<4:negative.append(rec)
    # The native cut is a true chart, and reflection gives the other half with the same tests.
    for sg,lim in ((-1,g.END),(1,g.CUT)):
        mesh=sorted(set(F(n,N)*lim for n in range(N+1))|{g.E,g.E+F(1,50)})
        for j,(lo,hi) in enumerate(zip(mesh,mesh[1:])):
            x,zz,p=coords(lo,hi,sg,a,b);v=lam*p;u=(1-g.sq(v)).sqrt()
            X=c*x+h*zz-eta;Z=-h*x+c*zz;tx=c*u+h*v;tz=-h*u+c*v
            lv=sorted([g.END+sg*lo,g.END+sg*hi]);w=I(width(lv[0]),width(lv[1]))
            check(X,Z,tx,tz,w,'native'+str(sg),j)
    bx,bz=g.coords(g.CUT,a,b);zb=-h*bx+c*bz
    for j in range(8):check(I(-g.L/2+g.L*F(j,16),-g.L/2+g.L*F(j+1,16)),zb,Q(1),Q(0),Q(1),'bridge',j)
    X=d;Z=z
    for j,((sa,sb),(le,dx,dz)) in enumerate(zip(parts,turns)):
        sign=(-1,1,-1)[j];startX=X;startZ=Z
        for a0,b0,count,kind in [(F(0),g.e,4,'a'),(g.e,1-g.e,N,'c'),(1-g.e,F(1),4,'b')]:
            Cx=X;Cz=Z;th0=sa+(sb-sa)*g.S(a0)
            for n in range(count):
                v0=a0+(b0-a0)*F(n,count);v1=a0+(b0-a0)*F(n+1,count)
                th=sa+(sb-sa)*g.hull(g.S(v0),g.S(v1));tx=th.cos();tz=th.sin()
                if kind=='c':
                    xx=Cx+sign*Q(g.R)*(tz-th0.sin());zz=Cz+sign*Q(g.R)*(th0.cos()-tx)
                else:
                    seg=le*Q(v1-v0);xx=X+seg*I(0,1)*tx;zz=Z+seg*I(0,1)*tz;X+=seg*tx;Z+=seg*tz
                inner=(Cx-sign*Q(g.R)*th0.sin()+(sign*Q(g.R)-Q(r))*tz,Cz+sign*Q(g.R)*th0.cos()+(Q(r)-sign*Q(g.R))*tx-zc) if kind=='c' else None
                check(xx,zz,tx,tz,Q(F(23,50)),'turn'+str(j)+kind,n,inner)
            if kind=='c':
                th1=sa+(sb-sa)*g.S(b0);X=Cx+sign*Q(g.R)*(th1.sin()-th0.sin());Z=Cz+sign*Q(g.R)*(th0.cos()-th1.cos())
        X=startX+dx;Z=startZ+dz
        if j<2:
            dist=(A1,B)[j];tx=sb.cos();tz=sb.sin()
            for n in range(max(N//4,2)):
                z0=max(N//4,2);t=I(F(n,z0),F(n+1,z0))
                check(X+dist*t*tx,Z+dist*t*tz,tx,tz,Q(F(23,50)),'straight'+str(j),n)
            X+=dist*tx;Z+=dist*tz
    return not fails,nt,stats,fails,negative
def main(src,out):
    ctx.prec=144;start=time.perf_counter()
    base=json.loads((src/'full-rational-phase-partition.json').read_text())
    pending=[]
    for rec in base['negative']+base['undecided']:
        k,a,b=int(rec[0]),F(rec[1]),F(rec[2]);pending.append((k,a,b,0))
    assert not base['queue']
    inherited=sum((F(b)-F(a) for a,b in base['accepted']),F());original=sum((b-a for k,a,b,d in pending),F())
    assert inherited+original==F(49,50)
    accepted=[];negative=[];undecided=[];trials=0;cellcount=0;mn=[None,None]
    while pending and time.perf_counter()-start<350:
        k,a,b,deep=pending.pop();N=[140,260,440,720,1120][min(4,deep)]
        ok,nn,vs,bad,neg=certify(k,a,b,N);trials+=1;cellcount+=nn
        if ok:
            accepted.append([k,str(a),str(b)])
            for j,h in enumerate(vs):
                if mn[j] is None or h<mn[j]:mn[j]=h
        elif neg:
            negative.append([k,str(a),str(b),neg])
        elif deep>=5:
            undecided.append([k,str(a),str(b),bad])
        else:
            c=(a+b)/2;pending.extend([(k,a,c,deep+1),(k,c,b,deep+1)])
    gained=sum((F(b)-F(a) for k,a,b in accepted),F())
    assert inherited+gained+sum((F(b)-F(a) for k,a,b,_ in negative+undecided),F())+sum((b-a for k,a,b,d in pending),F())==F(49,50)
    summary=dict(inherited=str(inherited),new_length=str(gained),entire=str(F(49,50)),total_certified=str(inherited+gained),new_accepted_groups=len(accepted),negative_groups=len(negative),unresolved_groups=len(undecided),queued=len(pending),new_phase_trials=trials,new_spatial_cells=cellcount,new_minima=[str(v) for v in mn],old_registered_phase_groups_recomputed=0,negative_examples=negative[:2],unresolved_examples=undecided[:2],scientific_seconds=time.perf_counter()-start)
    (out/'raised-roof-partition.json').write_text(json.dumps(dict(accepted=accepted,negative=negative,unresolved=undecided,queue=[(k,str(a),str(b),d) for k,a,b,d in pending]))+'\n')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n');print('RAISED_FULL_ROLLING_DOMAIN',json.dumps(summary),flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))
