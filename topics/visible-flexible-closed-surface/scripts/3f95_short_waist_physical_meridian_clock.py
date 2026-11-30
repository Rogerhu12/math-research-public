"""Meridional arclength and shear corrections of the true single-wall position at a frozen metric."""
import argparse,json,importlib.util,hashlib
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.linalg import lstsq


def module(n):
    s=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


L=module('3f95_short_waist_low_band_positions');N=L.N
def propose(g,c):
    nu=len(g.u);sp=g.S;R=sp.core
    q=[];speed=[];basis=[]
    for (j,t),(rr,_) in zip(g.block,g.B[0].factors):
        if j==5:x=sp.arc.length(j,t)-sp.arc.edges[5]+R
        if j==0:x=sp.arc.length(j,t)+sp.L/2
        if j==4:x=sp.m.flat*t-(sp.m.ri-1)
        if j==1:x=sp.L-R+sp.m.flat*t
        q.extend(x/sp.L);speed.extend(sp.arc.speed(j,t)/sp.L);basis.append(rr.toarray())
    order=np.argsort(q);x=np.array(q)[order];xw=np.r_[0,x,1];basis=np.concatenate(basis)[order]
    if np.min(np.diff(xw))<=0:raise ArithmeticError('clock material rows missing or duplicated')
    v,u=[(a+b@c).reshape(-1,nu,3)[order] for a,b in zip(g.init[1:3],g.B[1:3])]
    l=g.l.reshape(-1,nu)[order];m=g.m.reshape(-1,nu)[order]
    t_speed=1/(l[:,0]*np.array(speed)[order]);tau=cumulative_trapezoid(np.r_[t_speed[0],t_speed,t_speed[-1]],xw,initial=0)
    tt=tau/tau[-1];end=tt**3*(10-15*tt+6*tt*tt)
    e=np.sum(v*v,axis=2)*l**2-1
    f=np.sum(v*u,axis=2)*l
    h=np.sum(u*u,axis=2)*m**2-1
    def primitive(a):
        pad=np.pad(a,((1,1),(0,0)))
        b=cumulative_trapezoid(pad,tau,axis=0,initial=0)
        return (b-end[:,None]*b[-1])[1:-1],b[-1]
    def du(a,inv=False):
        k=np.fft.rfftfreq(nu)*nu
        op=1j*k
        if inv:op[1:]=1/op[1:]
        op[0]=0
        if nu%2==0:op[-1]=0
        return np.fft.irfft(np.fft.rfft(a,axis=1)*op,axis=1,n=nu)
    def fit(z):
        # True physical position, not strain. Use the full sine/cosine columns at this grid offset.
        roots=N.A.J.fs(g.u,sp.ks,0)
        zz=np.einsum('tuc,uv->tvc',z,roots,optimize=True)*(2/nu);zz[:,0,:]*=.5
        vel=lstsq(basis,zz.reshape(len(x),-1),cond=1e-11)[0].reshape(-1,3)
        return N.D.Active(sp).sym(vel)
    # zeta is in true target meridional arclength; dX/dtau=l*V.
    dz,total=primitive(-e/2);vt=v*l[:,:,None]
    eta0,twist=primitive(-f*m**2);etaz,ztotal=primitive(-du(dz)*m**2)
    gg=1/m**2;dg=np.gradient(gg,tau[1:-1],axis=0,edge_order=2)
    etag=du(-h/2,True);etagz=du(-dg/gg*dz/2,True)
    vec=lambda z:z[:,:,None]
    return [fit(vec(dz)*vt),fit(vec(eta0)*u),fit(vec(etaz)*u),fit(vec(etag)*u),fit(vec(etagz)*u)], dict(
      true_length_linear_defect_max=float(np.max(abs(total))),fractional_length_defect=float(np.max(abs(total))/tau[-1]),
      max_transport=float(np.max(abs(dz))),angular_cycle_mismatch=float(np.max(abs(twist))),shear_transport_mismatch=float(np.max(abs(ztotal))))
def main():
    p=argparse.ArgumentParser()
    for k in ('warm','ref','out'):p.add_argument(k,type=Path)
    p.add_argument('--rad',type=int,default=92);p.add_argument('--angles',type=int,default=186);p.add_argument('--steps',type=int,default=8)
    o=p.parse_args();f=np.load(o.warm);sp=int(f['spans']);S=N.Eq.space(N.A,N.A.O.Outer(),sp,f['ks'],int(f['equator_multiplicity']) if 'equator_multiplicity' in f else 1)
    ref=N.Eq.load(o.ref,S);c=N.Eq.load(o.warm,S);o.out.mkdir(parents=True,exist_ok=True)
    gs=[L.J2.replace(N.A.Grid(S,o.rad+d,o.angles+a,w)) for d,a,w in [(0,0,.318),(7,12,.715),(13,30,.008),(5,24,0.)]]
    for g in gs:N.D.install(g,ref)
    oldc=c.copy();hist=[];initial=[g.evaluate(c) for g in gs]
    for step in range(o.steps):
        obs=[g.evaluate(c,True) for g in gs];old=[z[0]['peak'] for z in obs]
        D,diag=propose(gs[0],c);win=None
        for ratios in [(z,w,x) for z in (1.,.5,0.,-.3) for w in (0.,.5,1.,-.3) for x in (0.,.5,1.,-.3)]:
            a,b,d=ratios
            move=a*D[0]+b*(D[1]+a*D[2])+d*(D[3]+a*D[4])
            if not np.any(move):continue
            paths=[L.curve(g,v,move) for g,v in zip(gs,obs)]
            cand=[]
            for h0 in (1.5,1.,.7,.45,.25,.12,.05,.02):
                q=[L.peak(pp,h0) for pp in paths];pk=max(q)
                if (win is None or pk<win[0]) and all(q0<q1 for q0,q1 in zip(q,old)):cand.append((pk,h0,q))
            for pk,h0,q in sorted(cand):
                y=c+h0*move;rows=[g.evaluate(y) for g in gs]
                if max(abs(r['peak']-v) for r,v in zip(rows,q))>2e-12:raise ArithmeticError('physical line')
                if max(r['K'] for r in rows)>2.697:continue
                im=gs[1].compare(y)
                if im['held_sample']>.19 and im['D_sample']<3.698:
                    win=pk,y,dict(rows=rows,images=im,scale=h0,ratios=ratios,meridians=diag);break
        if not win:print('no true clock step',step,diag,old,flush=True);break
        pk,c,row=win;hist.append(row);print('true clock',step+1,pk,row['ratios'],row['scale'],diag,flush=True)
        np.savez(o.out/'field.npz',c=c,spans=sp,ks=S.ks,eps=S.m.eps,roots=S.m.bs,equator_multiplicity=S.equator_mult)
    np.savez(o.out/'field.npz',c=c,spans=sp,ks=S.ks,eps=S.m.eps,roots=S.m.bs,equator_multiplicity=S.equator_mult)
    out=dict(field=L.sha(c),reference=L.sha(np.load(o.ref)['c']),parent=L.sha(oldc),accepted=len(hist),start=initial,history=hist,final=[g.evaluate(c) for g in gs])
    (o.out/'actual.json').write_text(json.dumps(out,default=float));print('final',json.dumps({k:v for k,v in out.items() if k!='history'},default=float),flush=True)


if __name__=='__main__':main()
