"""Change real meridian and parallel lengths by their normal shape derivatives, then register arclength."""
import argparse,importlib.util,json
from pathlib import Path
import numpy as np
from scipy.integrate import trapezoid
from scipy.linalg import lstsq


def mod(n):
    sp=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m


C=mod('3f95_short_waist_physical_meridian_clock');L=C.L;N=L.N


def fields(g,c):
    S=g.S;nu=len(g.u);qx=[];speed=[];br=[]
    for (j,t),(r,_) in zip(g.block,g.B[0].factors):
        if j==5:x=S.arc.length(j,t)-S.arc.edges[5]+S.core
        if j==0:x=S.arc.length(j,t)+S.L/2
        if j==1:x=S.L-S.core+S.m.flat*t
        if j==4:x=S.m.flat*t-(S.m.ri-1)
        qx.extend(x/S.L);speed.extend(S.arc.speed(j,t)/S.L);br.append(r.toarray())
    ix=np.argsort(qx);q=np.array(qx)[ix];ds=np.array(speed)[ix];br=np.concatenate(br)[ix]
    p,v,u,a,b,d=[(z+B@c).reshape(-1,nu,3)[ix] for z,B in zip(g.init,g.B)]
    l=g.l.reshape(-1,nu)[ix];m=g.m.reshape(-1,nu)[ix]
    n=np.cross(v,u);n/=np.linalg.norm(n,axis=2)[:,:,None]
    V=np.linalg.norm(v,axis=2);U=np.linalg.norm(u,axis=2)
    ks=np.sum(n*a,axis=2)/V**2;ku=np.sum(n*d,axis=2)/U**2
    mer=(V-1/l)/ds[:,None]
    span=np.r_[0,q,1.];integ=lambda z:trapezoid(np.pad(z,((1,1),(0,0)),mode='edge'),span,axis=0)
    dl=integ(mer);dpar=np.mean(U-1/m,axis=1)
    # Vanishing of the first three Taylor coefficients is also enforced by the final spline basis.
    h=np.minimum(1,np.minimum((q/.10)**3,((1-q)/.1)**3))[:,None]
    def project(z):
        fourier=N.A.J.fs(g.u,S.ks,0)
        y=np.einsum('tuc,uv->tvc',z,fourier,optimize=True)*2/nu;y[:,0,:]*=.5
        return N.D.Active(S).sym(lstsq(br,y.reshape(len(q),-1),cond=1e-11)[0].reshape(-1,3))
    vals=[]
    for ellipse in (1.,.04):
        k=ks*ks/(ks*ks+ellipse)
        normal_s=(h*ks/(ks*ks+ellipse))*dl[None,:]/integ(h*k*V/ds[:,None])[None,:]
        normal_u=h*ku*dpar[:,None]/np.maximum(np.mean(ku**2*U,axis=1)[:,None],1e-12)
        vals.extend([project(normal_s[:,:,None]*n),project(normal_u[:,:,None]*n)])
    return vals,dict(meridian=float(np.max(abs(dl))),parallel=float(2*np.pi*np.max(abs(dpar))))
def main():
    p=argparse.ArgumentParser()
    for name in ('warm','reference','out'):p.add_argument(name,type=Path)
    p.add_argument('--steps',type=int,default=10);o=p.parse_args();raw=np.load(o.warm);S=N.Eq.space(N.A,N.A.O.Outer(),int(raw['spans']),raw['ks'],int(raw['equator_multiplicity']))
    c=N.Eq.load(o.warm,S);reference=N.Eq.load(o.reference,S)
    gs=[L.J2.replace(N.A.Grid(S,k,m,a)) for k,m,a in [(107,222,.31),(114,234,.73),(128,252,.038),(117,246,0.)]]
    for g in gs:N.D.install(g,reference)
    initial=[g.evaluate(c) for g in gs];o.out.mkdir(parents=True,exist_ok=True);history=[];parent=L.sha(c)
    for k in range(o.steps):
        ob=[g.evaluate(c,True) for g in gs];old=[r[0]['peak'] for r in ob];win=None
        normal,di=fields(gs[0],c)
        for ix in (0,2):
            for tangent in (0.,.6,1.5,-.6):
                motion=normal[ix]+tangent*normal[ix+1]
                for fr in (.4,1.):
                    clocks,after=C.propose(gs[0],c+fr*motion)
                    for a,b,h in [(0,0,0),(1,0,0),(1,1,0),(1,0,1),(.5,.5,.5),(.4,-.3,.9),(.75,.3,.65)]:
                        dx=fr*motion+a*clocks[0]+b*(clocks[1]+a*clocks[2])+h*(clocks[3]+a*clocks[4])
                        lines=[L.curve(g,z,dx) for g,z in zip(gs,ob)]
                        cand=[]
                        for amount in (1.,.72,.5,.3,.15,.075,.035,.015):
                            ps=[L.peak(y,amount) for y in lines];mx=max(ps)
                            if all(y<x for x,y in zip(old,ps)) and (win is None or mx<win[0]):cand.append((mx,amount))
                        for mx,amount in sorted(cand):
                            z=c+amount*dx;rows=[g.evaluate(z) for g in gs]
                            if abs(mx-max(r['peak'] for r in rows))>2e-12:raise ArithmeticError('true position line')
                            if max(r['K'] for r in rows)>=2.698:continue
                            im=gs[1].compare(z)
                            if im['D_sample']<3.698 and im['held_sample']>.19:
                                win=mx,z,dict(rows=rows,images=im,frame=[ix,tangent,fr,a,b,h,amount],pre=di,clock_at_trial=after);break
        if win is None:print('no step',di,flush=True);break
        mx,c,row=win;history.append(row);print('true normal and registration',k+1,mx,row['frame'],di,flush=True)
        np.savez(o.out/'field.npz',c=c,spans=S.spans,ks=S.ks,eps=S.m.eps,roots=S.m.bs,equator_multiplicity=S.equator_mult)
    np.savez(o.out/'field.npz',c=c,spans=S.spans,ks=S.ks,eps=S.m.eps,roots=S.m.bs,equator_multiplicity=S.equator_mult)
    out=dict(parent=parent,field=L.sha(c),reference=L.sha(np.load(o.reference)['c']),start=initial,final=[g.evaluate(c) for g in gs],accepted=len(history),history=history)
    (o.out/'actual.json').write_text(json.dumps(out,default=float));print('final',json.dumps({k:v for k,v in out.items() if k!='history'},default=float),flush=True)


if __name__=='__main__':main()
