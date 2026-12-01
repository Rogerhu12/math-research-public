"""Continue the genuine q151 boundary amplitude while changing interior C2 metric controls.

Only exploratory controls change. Each accepted row identifies its own fixed
metric by exact rational Bernstein coefficients. All node and midpoint physical
equations are re-solved at that row before reporting the achieved amplitude.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import numpy as np
from scipy.linalg import solve_triangular
from scipy.optimize import linprog
from annulus_lobatto import Annulus,Q,R,W,SOURCES,fl,digest,physical,interpolated,assemble,condensed_step

def split_window(cells,lo,hi,maximum):
    """Add exact Bernstein breakpoints to the selected log-radius window."""
    out=[]
    def visit(l,u,c):
        if float(u)<=lo or float(l)>=hi or float(u-l)<=maximum:
            out.append((l,u,c));return
        z=c.copy();left=[z[0]];right=[z[-1]]
        for j in range(len(c)-1):
            z=[(a+b)/2 for a,b in zip(z,z[1:])]
            left.append(z[0]);right.append(z[-1])
        mid=(l+u)/2;visit(l,mid,left);visit(mid,u,list(reversed(right)))
    for l,u,c in cells:visit(l,u,c)
    return out

def control_shapes(cells,first,knots=False):
    basis=[]
    for i in range(first,len(cells)):
        for kind in (0,1):basis.append((i,kind))
    if knots:
        for i in range(first+1,len(cells)):
            for kind in (2,3,4):basis.append((i,kind))
    return basis

def local_controls(t,cells,basis):
    b=np.zeros((len(t),len(basis)));bp=np.zeros_like(b)
    for j,(i,odd) in enumerate(basis):
        if odd>=2:
            for idx,sgn in ((i-1,1),(i,-1)):
                l,u,_=cells[idx];width=float(u-l)
                mask=((t>=float(l))&(t<float(u)))
                z=(t[mask]-float(l))/width if sgn==1 else (float(u)-t[mask])/width
                if odd==2:
                    val=z**3*(10-15*z+6*z*z);der=30*z**2*(1-z)**2
                elif odd==3:
                    val=sgn*width*z**3*(-4+7*z-3*z*z)
                    der=sgn*width*z**2*(-12+28*z-15*z*z)
                else:
                    val=width**2*z**3*(1-z)**2/2
                    der=width**2*z**2*(1-z)*(3-5*z)/2
                b[mask,j]=val;bp[mask,j]=sgn*der/width
            continue
        l,u,_=cells[i];width=float(u-l)
        mask=(t>float(l))&(t<float(u));x=(t[mask]-float(l))/width
        left=x<=.5;z=np.where(left,2*x,2*(1-x));sign=np.where(left,1.,-1.)
        if odd:
            b[mask,j]=6*sign*z**3*(-4+7*z-3*z*z)
            bp[mask,j]=12*z**2*(-12+28*z-15*z*z)/width
        else:
            b[mask,j]=z**3*(10-15*z+6*z*z)
            bp[mask,j]=60*sign*z*z*(1-z)**2/width
    return b,bp

def geometry(cells,basis,controls):
    additions={}
    simple={}
    for beta,(i,odd) in zip(controls,basis):
        if beta==0:continue
        if odd>=2:
            for idx,sgn in ((i-1,1),(i,-1)):
                if idx not in simple:simple[idx]=[Q(0)]*6
                l,u,_=cells[idx];w=u-l
                v=Q(1) if odd==2 else Q(0);g=sgn*w if odd==3 else Q(0);h=w*w if odd==4 else Q(0)
                side=[Q(0),Q(0),Q(0),v-2*g/5+h/20,v-g/5,v]
                if sgn<0:side.reverse()
                for j in range(6):simple[idx][j]+=Q(float(beta))*side[j]
            continue
        if i not in additions:additions[i]=[[Q(0)]*6,[Q(0)]*6]
        v=Q(0) if odd else Q(1);g=Q(6) if odd else Q(0)
        left=[Q(0),Q(0),Q(0),v-2*g/5,v-g/5,v]
        right=[(-v if odd else v) for v in reversed(left)]
        for dest,side in zip(additions[i],(left,right)):
            for j in range(6):dest[j]+=Q(float(beta))*side[j]
    out=[]
    for i,(l,u,c) in enumerate(cells):
        if i in simple:c=[v+b for v,b in zip(c,simple[i])]
        if i not in additions:
            out.append((l,u,c));continue
        assert len(c)==6
        # de Casteljau splits the original metric exactly. The two new
        # quintic Hermite bumps have the same value and both jets at the join.
        z=c.copy();lo=[z[0]];hi=[z[-1]]
        for j in range(5):
            z=[(a+b)/2 for a,b in zip(z,z[1:])];lo.append(z[0]);hi.append(z[-1])
        mid=(l+u)/2
        out.append((l,mid,[v+b for v,b in zip(lo,additions[i][0])]))
        out.append((mid,u,[v+b for v,b in zip(reversed(hi),additions[i][1])]))
    return out

def forcing(model,t,y,v,cells,basis):
    """Negative metric derivative of (kinematics, projected undivided determinant)."""
    m=model.M
    T=model.co;ut=y[:,:m]@model.dt[1:];utt=y[:,:m]@model.dtt[1:];p=y[:,m:]@T
    vp=v[:,m:]@T;B=y[:,m:]@model.dt-ut;r,w,A=model.background(t)
    a=w/r;b,bp=local_controls(t,cells,basis)
    dA=(bp-(A-1)[:,None]*b)/a[:,None]
    dE=(2*w*r)[:,None]*b
    q=2*p+p*p+(1+p)*utt+w[:,None]**2*ut*ut
    e=utt*vp+A[:,None]*ut*ut-B*B
    return -np.concatenate((y[:,:m,None]*dA[:,None,:],(q@model.project.T)[:,:,None]*dA[:,None,:]+(e@model.project.T)[:,:,None]*dE[:,None,:]),axis=1)

def sensitivities(model,t,state,cells,basis):
    y,v=np.split(state,2,axis=1);n,k=y.shape;m=model.M;q=len(basis)+1;p=m+1
    h=np.diff(t);mid=(t[:-1]+t[1:])/2;ym,vm=interpolated(y,v,h,.5)
    Z=np.empty((n,k,k));stacked=np.empty((n,2*k,q));w=stacked[:,k:];w.fill(0.)
    for i in range(0,n,24):
        sl=slice(i,i+24);_,_,fy,fv=physical(model,t[sl],y[sl],v[sl],True)
        rhs=forcing(model,t[sl],y[sl],v[sl],cells,basis)
        res=np.linalg.solve(fv,np.concatenate((fy,rhs),axis=2))
        Z[sl]=res[:,:,:k];w[sl,:,1:]=res[:,:,k:]
    co=np.empty((n,k,m));pt=np.empty((n,k,q))
    trans=np.empty((n-1,m,m));src=np.empty((n-1,m,q))
    def frame(C,f):
        u,tr=np.linalg.qr(C.T,mode='complete')
        return u[:,p:],u[:,:p]@solve_triangular(tr[:p].T,f,lower=True,check_finite=False)
    jl,jr=model.bc_jac(y[0],y[-1]);co[0],pt[0]=frame(jl[m:],np.zeros((p,q)))
    for i in range(0,n-1,24):
        j=min(n-1,i+24);sl=slice(i,j);adj=slice(i+1,j+1)
        _,_,fy,fv=physical(model,mid[sl],ym[sl],vm[sl],True);hh=h[sl,None,None]
        cv=hh*fy/8-fv/4;dv=-hh*fy/8-fv/4;L=fy/2-1.5*fv/hh-cv@Z[sl];Rr=fy/2+1.5*fv/hh-dv@Z[adj]
        rhs=-(cv@w[sl]+dv@w[adj]);rhs[:,:,1:]+=forcing(model,mid[sl],ym[sl],vm[sl],cells,basis)
        for n0 in range(i,j):
            s=n0-i
            orth,tr=np.linalg.qr(L[s]@co[n0],mode='complete')
            z=orth.T@np.hstack((rhs[s]-L[s]@pt[n0],Rr[s]))
            co[n0+1],pt[n0+1]=frame(z[m:,q:],z[m:,:q])
            wnext=z[:m,q:]
            up=solve_triangular(tr[:m],np.hstack((z[:m,:q]-wnext@pt[n0+1],wnext@co[n0+1])),check_finite=False)
            src[n0]=up[:,:q];trans[n0]=up[:,q:]
    rb=np.zeros((m,q));rb[:,0]=model.H/(R*W)
    u=np.linalg.solve(jr[:m]@co[-1],rb-jr[:m]@pt[-1]);ys=stacked[:,:k]
    ys[-1]=pt[-1]+co[-1]@u
    for i in range(n-2,-1,-1):
        u=src[i]-trans[i]@u;ys[i]=pt[i]+co[i]@u
    del co,pt,src,trans
    for i in range(0,n,16):w[i:i+16]-=Z[i:i+16]@ys[i:i+16]
    return stacked

def curv(t,state,m,background,angles):
    y,v=np.split(state,2,axis=1);r,w,A=background;E=(1+w*w)[:,None];a=(w/r)[:,None];A=A[:,None]
    freq=2*np.arange(m+1)[:,None];theta=np.linspace(0,np.pi/2,angles)
    co=np.cos(freq*theta);dt=-freq*np.sin(freq*theta)
    p=y[:,m:]@co;ut=y[:,:m]@dt[1:];utt=y[:,:m]@(-freq[1:]**2*co[1:])
    B=y[:,m:]@dt-ut;vp=v[:,m:]@co
    S=1+p+E*utt;D=1-w[:,None]**2*((1+p)**2/E+ut**2)
    rr=a/E*(vp+A*(1+p)/E);rt=a*B/np.sqrt(E);tt=a*((1+p)/E+utt)
    K=(abs(rr+tt)+np.hypot(rr-tt,2*rt))/(2*np.sqrt(D))
    return K,S

def linearized_limits(model,t,x,sens,cells,basis):
    # Dense sampled constraints are followed by assessment of the corrected field on the entire grid.
    allK,allS=curv(t,x,model.M,model.background(t),65)
    extra=[]
    for i in range(0,len(t),8):
        extra.extend((i+np.argmax(np.max(allK[i:i+8],axis=1)),i+np.argmin(np.min(allS[i:i+8],axis=1))))
    ids=np.unique(np.r_[np.arange(0,len(t),4),len(t)-1,extra]);xx=t[ids];v=x[ids];dv=sens[ids];bg=model.background(xx)
    b,bp=local_controls(xx,cells,basis);r,w,A=bg;a=w/r
    K,S=curv(xx,v,model.M,bg,49);kcols=[];scols=[]
    for j in range(dv.shape[-1]):
        d=dv[:,:,j];e=1e-6/max(1,np.max(abs(d)))
        if j:
            dd=b[:,j-1];dp=bp[:,j-1];bgp=(r,w+e*r*dd,A+e*(dp-(A-1)*dd)/(a+e*dd))
        else:bgp=bg
        kp,sp=curv(xx,v+e*d,model.M,bgp,49)
        kcols.append(((kp-K)/e).ravel());scols.append(((sp-S)/e).ravel())
    kcols=np.array(kcols).T;scols=np.array(scols).T
    selected=np.zeros(K.shape,dtype=bool);selected[:,::8]=True
    rng=np.arange(len(K))[:,None]
    selected[rng,np.argpartition(-K,5,axis=1)[:,:6]]=True
    selected[rng,np.argpartition(S,5,axis=1)[:,:6]]=True
    use=selected.ravel()
    axis=[]
    for ends in (0,-1):
        ia=int(np.argmin(allS[:,ends]))
        if allS[ia,ends]<.20:
            probe=t[ia:ia+1];rb,wb,Ab=model.background(probe)
            qq,qp=local_controls(probe,cells,basis)
            axis.append((float(wb[0]/rb[0]*Ab[0]),qq[0]+qp[0]))
    return K.ravel()[use],S.ravel()[use],kcols[use],scols[use],axis

def choose_step(limits,cells,basis,ampcap,maxK,minS,trust,reduce=False,headroom=False,axis_compat=False):
    K,S,kcols,scols=[np.concatenate([l[j] for l in limits],axis=0) for j in range(4)]
    n=len(basis);kb=(maxK-K.ravel());step_floor=min(minS,float(np.min(S))+.014*trust);sb=S.ravel()-step_floor
    # Only active-region rows enter the working LP.
    maskk=K.ravel()>1.8;masks=S.ravel()<.9
    Qmat=np.vstack((kcols[maskk],-scols[masks],-scols[masks]))
    lim=np.r_[kb[maskk],sb[masks],np.full(np.count_nonzero(masks),.065)]
    extra_rows=[]
    if axis_compat:
        for data in limits:
            for cur,der in data[4]:
                if abs(cur)<.002:continue
                target=max(.0025,abs(cur)*(1-.66*trust))
                extra_rows.extend((np.r_[0.,der],np.r_[0.,-der]))
                lim=np.r_[lim,target-cur,target+cur]
        if extra_rows:Qmat=np.vstack((Qmat,extra_rows))
    rng=[]
    for i,kind in basis:
        width=float(cells[i][1]-cells[i][0])
        if kind<2:rng.append(min(.06,.035*width))
        elif kind==2:rng.append(min(.065,.07*min(width,float(cells[i-1][1]-cells[i-1][0]))))
        elif kind==3:rng.append(.12)
        else:rng.append(.32/max(.7,width))
    rng=np.asarray(rng)*trust
    # Signed controls split into their positive and negative parts to penalize total usage.
    Aineq=np.column_stack((Qmat[:,0],Qmat[:,1:]*rng,-Qmat[:,1:]*rng))
    Aineq=np.vstack((Aineq,np.r_[0.,np.ones(2*n)]));lim=np.r_[lim,8.]
    if reduce:
        peak=float(np.max(K)); kmask=K.ravel()>min(peak*.7,2.7)
        kpart=kcols[kmask,1:]*rng;spart=scols[masks,1:]*rng
        Aineq=np.vstack((np.column_stack((np.ones(len(kpart)),kpart,-kpart)),
                         np.column_stack((np.zeros(len(spart)),-spart,spart)),
                         np.r_[0.,np.ones(2*n)]))
        lower=min(float(np.min(S))+.007*trust,minS)
        lim=np.r_[peak-K.ravel()[kmask],S.ravel()[masks]-lower,7.]
        res=linprog(np.r_[-1.,np.full(2*n,8e-5)],A_ub=Aineq,b_ub=lim,
                    bounds=[(0,.18*trust)]+[(0,1)]*(2*n),method='highs')
        if not res.success or res.x[0]<2e-5:return None
        return np.r_[0.,rng*(res.x[1:n+1]-res.x[n+1:])]
    if headroom:
        gain=np.r_[np.full(np.count_nonzero(maskk),.07),np.full(np.count_nonzero(masks),.032),np.zeros(np.count_nonzero(masks)+len(extra_rows)+1)]
        Aineq=np.column_stack((Aineq,gain))
        res=linprog(np.r_[-1.,np.full(2*n,4e-5),-.005],A_ub=Aineq,b_ub=lim,
                    bounds=[(0,ampcap)]+[(0,1)]*(2*n+1),method='highs')
    else:
        res=linprog(np.r_[-1.,np.full(2*n,1e-5)],A_ub=Aineq,b_ub=lim,bounds=[(0,ampcap)]+[(0,1)]*(2*n),method='highs')
    if not res.success:return None
    return np.r_[res.x[0],rng*(res.x[1:n+1]-res.x[n+1:2*n+1])]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('field','original_history','port','out'):p.add_argument('--'+k.replace('_','-'),type=Path,required=True)
    p.add_argument('--axis-compat',action='store_true',help='Decrease |a+a-prime| at minimum-S reflection-axis locations, where it must vanish if S vanishes.')
    p.add_argument('--active-window',help='Restrict perturbations to metric cells in the given log-radius range.')
    p.add_argument('--selected-kinds',help='Comma-separated control types: 0/1 interior, 2/3/4 knot value/slope/second derivative.')
    p.add_argument('--split-window',help='Refine the exact quintic metric representation in lo,hi,maxwidth log radius before choosing its controls.')
    p.add_argument('--pair-field',type=Path,help='Require a second radial discretization to follow every corrected step at exactly the same metric and amplitude.')
    p.add_argument('--reduce-k',action='store_true',help='Keep the genuine full boundary amplitude fixed and descend maximum sampled curvature.')
    p.add_argument('--headroom',action='store_true',help='Reward simultaneous room in curvature and angular positivity bounds.')
    p.add_argument('--knot-controls',action='store_true')
    p.add_argument('--first',type=int,default=37);p.add_argument('--steps',type=int,default=16)
    p.add_argument('--max-k',type=float,default=3.24);p.add_argument('--min-s',type=float,default=.24)
    p.add_argument('--amplitude-step',type=float,default=.012)
    p.add_argument('--angles',type=int,default=264);p.add_argument('--tol',type=float,default=3e-9)
    ar=p.parse_args();ar.out.mkdir(parents=True,exist_ok=True);hf=json.loads(ar.original_history.read_text())
    assert tuple(hf['source_sha256'])==SOURCES;z=np.load(ar.field)
    row=next(r for r in json.loads((ar.field.parent/'history.json').read_text()) if r['accepted'] and r['field_sha256']==digest(ar.field))
    original=all(e['metric']==z['geometry'].item() for e in hf['history'])
    port=json.loads(ar.port.read_text());assert port['config_sha256']==fl.CONFIG
    if port['graph_sha256']!=fl.GRAPH:assert port['verified_prefix_graph_sha256']==fl.GRAPH and digest(ar.port.with_name('graph.json.gz'))==port['graph_sha256']
    t=z['x'];s=float(z['scale']);M=row['modes'];H=z['Hphysical']/s;D=np.array(port['D'][:M]);assert len(D)==M
    x=np.column_stack((z['y'].T,z['dy'].T));base=[(Q(l),Q(h),list(map(Q,c))) for l,h,c in hf['geometry']]
    if ar.split_window:
        base=split_window(base,*map(float,ar.split_window.split(',')))
    b=control_shapes(base,ar.first,ar.knot_controls)
    if ar.active_window:
        lo,hi=map(float,ar.active_window.split(','))
        b=[(i,k) for i,k in b if float(base[i][1])>lo and float(base[i][0])<hi]
    if ar.selected_kinds:
        kinds=set(map(int,ar.selected_kinds.split(',')));b=[(i,k) for i,k in b if k in kinds]
    ctrl=np.zeros(len(b));fl.RO=Q(1,10**5)
    if not original:
        prior=np.asarray(row['controls']);assert len(prior)<=len(ctrl)
        ctrl[:len(prior)]=prior
        frozen=[[str(l),str(h),list(map(str,c))] for l,h,c in geometry(base,b,ctrl)]
        assert hashlib.sha256(json.dumps(frozen,separators=(',',':')).encode()).hexdigest()==z['geometry'].item()
    def create(c):
        g=geometry(base,b,c);md=Annulus(fl.numerical(g),H,D,ar.angles);md.qr=True
        return g,md
    meshes=[(t,x)];paired_out=ar.out/'paired'
    if ar.pair_field:
        z2=np.load(ar.pair_field);rr=json.loads((ar.pair_field.parent/'history.json').read_text())
        assert any(v['accepted'] and v['field_sha256']==digest(ar.pair_field) for v in rr)
        assert z2['geometry'].item()==z['geometry'].item() and abs(float(z2['scale'])-s)<1e-13 and np.max(abs(z2['Hphysical']-z['Hphysical']))<1e-15
        assert len(z2['x'])!=len(t) and z2['y'].shape[0]==2*M+1
        meshes.append((z2['x'],np.column_stack((z2['y'].T,z2['dy'].T))))
        paired_out.mkdir(exist_ok=True)
    cap=ar.amplitude_step;rows=[[] for mesh in meshes]
    for it in range(ar.steps):
        cells,md=create(ctrl);md.scale=s
        sens=[sensitivities(md,tt,xx,base,b) for tt,xx in meshes]
        limits=[linearized_limits(md,tt,xx,sen,base,b) for (tt,xx),sen in zip(meshes,sens)]
        accepted=False
        for tr in (1.,.55,.3,.15,.075):
            inc=choose_step(limits,base,b,min(cap*tr,1-s),ar.max_k,ar.min_s,tr,ar.reduce_k,ar.headroom,ar.axis_compat)
            if inc is None or (not ar.reduce_k and inc[0]<1e-6):continue
            ct=ctrl+inc[1:];goal=s+inc[0];g,mn=create(ct);corrected=[]
            for (tt,xx),sen in zip(meshes,sens):
                pred=xx+sen@inc;norms=[]
                for ni in range(9):
                    f,dom=assemble(mn,tt,pred,goal);norms.append(float(np.max(abs(f))))
                    if norms[-1]<ar.tol and dom>0:break
                    nv=condensed_step(mn,tt,pred,goal);merit=f@f
                    for j in range(9):
                        tx=pred-nv*2.**(-j);fz,dz=assemble(mn,tt,tx,goal)
                        if dz>0 and fz@fz<merit:pred=tx;break
                    else:break
                if norms[-1]>=ar.tol:break
                K,S=curv(tt,pred,M,mn.background(tt),97)
                oldK,oldS=curv(tt,xx,M,md.background(tt),97)
                if ar.reduce_k:
                    if np.max(K)>=np.max(oldK)-1e-5:break
                elif np.max(K)>ar.max_k+.012:break
                if np.min(S)<min(ar.min_s,float(np.min(oldS)))-.055:break
                corrected.append((tt,pred,float(np.max(K)),float(np.min(S)),norms))
            if len(corrected)==len(meshes):accepted=True;break
        if not accepted:break
        ctrl=ct;s=goal;meshes=[(tt,pred) for tt,pred,kj,sj,norms in corrected]
        encoded=[[str(l),str(h),list(map(str,c))] for l,h,c in g];sha=hashlib.sha256(json.dumps(encoded,separators=(',',':')).encode()).hexdigest()
        for idx,(tt,pred,kj,sj,norms) in enumerate(corrected):
            dest=ar.out if not idx else paired_out
            path=dest/f'field-{it:03d}.npz';yv,vv=np.split(pred,2,axis=1)
            np.savez_compressed(path,x=tt,y=yv.T,dy=vv.T,geometry=sha,scale=s,Hphysical=s*H)
            new=dict(scale=s,accepted=True,modes=M,angles=ar.angles,radial_nodes=len(tt),field_sha256=digest(path),source_sha256=SOURCES,
                     port_sha256=digest(ar.port),controls=ctrl.tolist(),control_basis=b,minS=sj,sampled_local_principal=kj,iterations=norms)
            rows[idx].append(new);(dest/'history.json').write_text(json.dumps(rows[idx],indent=2)+'\n')
        (ar.out/f'geometry-{it:03d}.json').write_text(json.dumps(dict(source_sha256=SOURCES,geometry=encoded,history=[dict(accepted=True,metric=sha,scale=s)]),indent=2)+'\n')
        print(it,s,[(len(tt),round(kj,8),round(sj,8),norms[-1]) for tt,pred,kj,sj,norms in corrected],flush=True)
        if (ar.reduce_k and new['sampled_local_principal']<=ar.max_k) or (not ar.reduce_k and s>=1-1e-12):break

if __name__=='__main__':main()
