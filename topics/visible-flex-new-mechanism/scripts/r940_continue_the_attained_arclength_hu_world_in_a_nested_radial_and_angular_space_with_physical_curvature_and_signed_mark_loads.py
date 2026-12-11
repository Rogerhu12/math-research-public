"""Nested physical refinement of the attained compensated circumference-coordinate cap."""
import json, math, sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog

def module(p,n):
    import importlib.util
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def lift(c):
    coeff=c[:-3].reshape(20,9);tab={}
    knots=np.r_[np.zeros(6),np.linspace(0,1,11)[1:-1],np.ones(6)]
    new=np.linspace(0,1,21)[1:-1:2]
    labels=lambda K:[(k,t) for k in range(K+1) for t in (0,1,2) if k or t!=1]
    for idx,row in zip(labels(6),coeff):
        s=BSpline(knots,np.r_[np.zeros(3),row,np.zeros(3)],5)
        for x in new:s=s.insert_knot(x)
        tab[idx]=s.c[3:-3]
    return np.r_[np.concatenate([tab.get(k,np.zeros(19)) for k in labels(8)]),c[-3:]]

def geometry(F,rad,r,n,c,allrows=False):
    f=F.Fields(rad,[r],np.arange(n)*2*np.pi/n,25,8)
    Z,B=f.world(c,True);X,R,T,RR,RT,TT=Z
    tang=np.stack((R,T),axis=1);sec=np.stack((RR,RT,TT),axis=1)
    N=np.cross(R,T);N/=np.linalg.norm(N,axis=1)[:,None]
    g=tang@tang.swapaxes(1,2);inv=np.linalg.inv(np.linalg.cholesky(g))
    ii=np.einsum('nki,ni->nk',sec,N)[:,[0,1,1,2]].reshape(n,2,2)
    eig,V=np.linalg.eigh(inv@ii@inv.swapaxes(1,2));V=inv.swapaxes(1,2)@V
    rows=[]
    for j,sg in ((0,-1),(1,1)):
        k=eig[:,j];v=V[:,:,j];ids=np.arange(n) if allrows else np.argsort(-sg*k)[:5];u=v[ids]
        vv=np.c_[u[:,0]**2,2*u.prod(axis=1),u[:,1]**2]
        accel=np.einsum('ni,nik->nk',vv,sec[ids])
        ga=np.linalg.solve(g[ids],(tang[ids]@accel[:,:,None]))[:,:,0]
        d2=np.einsum('ni,inck->nck',vv,B[3:,ids])-np.einsum('ni,inck->nck',ga,B[1:3,ids])
        wt=np.einsum('ni,nic->nc',u,tang[ids]);dt=np.einsum('ni,inck->nck',u,B[1:3,ids])
        dk=np.einsum('nc,nck->nk',N[ids],d2)-2*k[ids,None]*np.einsum('nc,nck->nk',wt,dt)
        rows.extend(zip(.29*sg*k[ids],.29*sg*dk))
    return rows

def mark_at(F,K,rad,r,v,c,phi,der=False):
    # Complete period-one inverse of the actual circumference map on this material ring.
    u=np.arange(161)*2*np.pi/161
    f=F.Fields(rad,[r],u,25,8);data=f.world(c,der);Z,B=data if der else (data,None)
    T=Z[2];s=np.linalg.norm(T,axis=1);ell=s.mean();a=K.primitive(s)
    l0=np.r_[a/ell,2*np.pi];u0=np.r_[u,2*np.pi]
    if np.min(np.diff(l0))<=0:raise ArithmeticError('nonpositive circumference chart')
    target=(v+phi)%(2*np.pi)
    # The periodic primitive is represented spectrally; refine the inverse off the collocation grid.
    modes=np.fft.fftfreq(len(u),1/len(u));q=np.zeros(len(u),complex)
    q[1:]=np.fft.fft(s)[1:]/len(u)/(1j*modes[1:])
    x=np.interp(target,l0,u0)
    for _ in range(3):
        ee=np.exp(1j*x[:,None]*modes);av=ell*x+np.real((ee-1)@q)
        sv=np.real(ee@(np.fft.fft(s)/len(u)))
        x-=(av-ell*target)/sv
    ff=F.Fields(rad,[r],x,25,8);res=ff.world(c,der);Z,Bx=res if der else (res,None)
    # Outward reflection relative to the actual center of the new closed side.
    col,ss=np.cos(phi),np.sin(phi)
    M=np.array([[col,ss,0],[-ss,col,0],[0,0,-1.]])
    pos=Z[0]@M.T;pos[:,2]+=.315
    if not der:return pos
    ds=np.einsum('ni,nij->nj',T,B[2])/s[:,None];dell=ds.mean(axis=0)
    coeff=np.fft.fft(ds,axis=0)/len(u);coeff[0]=0;coeff[1:]/=(1j*modes[1:,None])
    ee=np.exp(1j*x[:,None]*modes);da=x[:,None]*dell+np.real((ee-1)@coeff)
    vel=(target[:,None]*dell-da)/np.linalg.norm(Z[2],axis=1)[:,None]
    J=Bx[0]+Z[2,:,:,None]*vel[:,None,:]
    return pos,np.einsum('ij,njk->nik',M,J)

def signed(F,K,M,rad,c,p,q,der,fixed_weights=None):
    angles=np.arange(16)*2*np.pi/16
    radii=(.025,.10,.21,.33,.46,.54,.66,.78,.86,.97,1.04)
    fixed=np.c_[1.06*np.cos(angles),1.06*np.sin(angles),np.full_like(angles,.315)]
    fixed=np.vstack((fixed,-fixed))
    def frame(ph,ps):
        pp=[];BB=[]
        for r in radii:
            for v,sg in ((ph,1),(ps,-1)):
                a=mark_at(F,K,rad,r,angles,c,v,der)
                z,B=a if der else (a,None)
                pp.append(sg*z)
                if der:BB.append(sg*B)
        pp.append(fixed)
        if der:BB.append(np.zeros((len(fixed),3,len(c))))
        return np.vstack(pp),np.vstack(BB) if der else None
    X,BX=frame(0.,0.);Y,BY=frame(p,p-q)
    if fixed_weights is not None:
        sign,w=fixed_weights;x=X-w@X;y=Y-w@Y;U,sv,V=np.linalg.svd((w[:,None]*x).T@y)
        rot=(U*np.array([1.,1.,sign*np.linalg.det(U@V)]))@V
        return np.sqrt(w@np.sum((x@rot-y)**2,axis=1))
    rows=M.optimize_signed_marks(X,Y,steps=12)
    vals={k:s['rms_lower'] for k,s in rows.items()}
    if not der:return vals
    D=1 if vals[1]<=vals[-1] else -1;w=rows[D]['weights']
    x=X-w@X;y=Y-w@Y;U,s,V=np.linalg.svd((w[:,None]*x).T@y)
    R=(U*np.array([1.,1.,D*np.linalg.det(U@V)]))@V
    residual=x@R-y
    gp=(np.einsum('ni,nij->nj',residual@R.T,BX)-np.einsum('ni,nij->nj',residual,BY)).T@w/max(vals[D],1e-13)
    return vals,gp,(D,w)

def main(paths):
    f,p,pc,lobe,driver,clk,paired,pa,ar,out=paths
    F,P,C,B,D,K,M=[module(path,n) for path,n in zip((f,p,pc,lobe,driver,clk,paired),'FPCBDKM')]
    rad=D.reference(F,P,C,B,ar)
    js=next(pa.rglob('complete-arclength-cap-movie.json'))
    old=json.loads(js.read_text());nf=len(old['accepted'])
    if nf<1:raise ValueError('the actually attained corrected circumference field is required')
    c0=np.load(js.parent/('complete-arclength-cap-%02d.npz'%nf))['coefficient']
    c=lift(c0);out.mkdir(parents=True,exist_ok=True)
    recs=json.loads(next(pa.rglob('outward-complete-phases.json')).read_text())
    row=next(x for x in reversed(recs) if x['scale_power_of_two']==0)
    from fractions import Fraction
    p,q=[4*math.atan(float(Fraction(k))) for k in row['phase_parameters']]
    checks=[]
    for r in (.075,.274,.537,.681,.835,1.01):
        ph=np.arange(43)*2*np.pi/43
        z=F.Fields(rad,[r],ph,15,6).world(c0,False)
        y=F.Fields(rad,[r],ph,25,8).world(c,False)
        checks.append(float(np.max(abs(y-z)/(1+abs(z)))))
    if max(checks)>3e-11:raise ArithmeticError(('nested full six-jet transfer failed',checks))
    class Space:
        @staticmethod
        def Fields(rad,rings,angles,n,k):return F.Fields(rad,rings,angles,25,8)
    radii=np.unique(np.r_[.005,.035,.04,rad.breaks,np.linspace(rad.a,rad.b,54),rad.g[0][0]+.00047,rad.g[1][0]-.00052])
    fine=np.unique(np.r_[.002,.018,.04,.044,rad.breaks,np.linspace(rad.a,rad.b,93),rad.g[0][0]+.00029,rad.g[1][0]-.00061,1.055])
    def scan(z,rr,n):
        rows=[K.one_ring(Space,rad,float(r),n,z,False) for r in rr]
        return {k:f([v[k] for v in rows]) for k,f in [('error',max),('focal',max),('projection',min),('bottom_height',min),('maximum_projected_radius',max)]}|{'at_error':float(rr[np.argmax([v['error'] for v in rows])]),'at_focal':float(rr[np.argmax([v['focal'] for v in rows])])}
    par=scan(c,fine,119);vv,markgrad,fixed_weights=signed(F,K,M,rad,c,p,q,True);base=min(vv.values());records=[]
    vec=np.cos(.719*np.arange(len(c)));vec[-3:]=0;vec/=np.linalg.norm(vec)
    hh=2e-6;rr=.746
    gp=geometry(F,rad,rr,43,c,True)
    gdir=sum(2*v*(d@vec) for v,d in gp)/len(gp)
    eng=lambda cc:sum(v*v for v,d in geometry(F,rad,rr,43,cc,True))/len(gp)
    gd=(eng(c+hh*vec)-eng(c-hh*vec))/(2*hh)
    witness=lambda cc:signed(F,K,M,rad,cc,p,q,False,fixed_weights)
    wd=(witness(c+hh*vec)-witness(c-hh*vec))/(2*hh)
    errs=[abs(gd-gdir)/(1+abs(gd)),abs(wd-markgrad@vec)/(1+abs(wd))]
    print('REAL NESTED SHAPE AND REGISTERED MARK DERIVATIVES',errs,flush=True)
    if max(errs)>1e-5:raise ArithmeticError(('physical curvature or registered mark direction',errs))
    print('NESTED COMPLETE TWO-LOBE SIX-JET',max(checks),par,vv,flush=True)
    def save():
        fn='nested-finite-circumference-cap-%02d.npz'%len(records)
        np.savez_compressed(out/fn,coefficient=c)
        (out/'nested-full-circumference-worlds.json').write_text(json.dumps(dict(records=records,full_mesh=par,
            actual_source=js.name,mark_phases=[p,q],signed_marks=vv,initial_mark=base,six_jet_transfer=checks),indent=2))
    save()
    for st in range(8):
        G=[];H=[]
        rr=np.unique(np.r_[radii,par['at_focal'],par['at_error']])
        for r in rr:
            _,rows=K.one_ring(Space,rad,float(r),75,c,True);G.extend(rows);H.extend(geometry(F,rad,float(r),75,c))
        prices=np.array([v for v,_ in G]);off=np.array([v for v,_ in H])
        em=np.stack([v for _,v in G]);fm=np.stack([v for _,v in H])
        vals,mg,_=signed(F,K,M,rad,c,p,q,True);accepted=False
        for trust in (.002,.0004,.00008):
            # The physical active principal directions are present before the solve.
            # One real positive/negative rigid witness pair from the same cap orientation stays active.
            A=np.vstack([np.c_[em,-np.ones(len(G))],np.c_[fm,np.zeros(len(H))],np.r_[-mg,0.]])
            b=np.r_[-prices,max(.994,par['focal']-.0001)-off,min(vals.values())-.998*base]
            delta=linprog(np.r_[np.zeros(len(c)),1.],A_ub=A,b_ub=b,
                bounds=[(-trust,trust)]*(len(c)-3)+[(0,0)]*3+[(0,None)],method='highs')
            if not delta.success:continue
            for power in range(8):
                gain=2.**-power;trial=c+gain*delta.x[:-1]
                rough=scan(trial,radii,75)
                if rough['error']>=par['error'] or rough['focal']>par['focal']+.0001 or rough['projection']<.03:continue
                check=scan(trial,fine,119)
                if (check['error']>=par['error']-1e-7 or check['focal']>max(.9998,par['focal']) or
                        check['projection']<.03 or check['bottom_height']<.29 or check['maximum_projected_radius']>1.06000000001):
                    radii=np.unique(np.r_[radii,check['at_focal'],check['at_error']]);continue
                marks=signed(F,K,M,rad,trial,p,q,False)
                if min(marks.values())<.998*base:continue
                c=trial;par=check;vv=marks
                records.append(dict(step=st,gain=gain,trust=trust,signed=marks,independent=check));save()
                print('ATTAINED NESTED PHYSICAL CIRCUMFERENCE FIELD',len(records),check,marks,flush=True);accepted=True;break
            if accepted:break
        if not accepted:break

if __name__=='__main__':
    main(list(map(Path,sys.argv[1:])))
