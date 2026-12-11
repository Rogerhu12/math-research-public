"""Move all three spatial coordinates by positive profiles and fit the genuine changed initial metric."""
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack
from scipy.spatial import cKDTree

import genuine_all_knot_world_after_a_continuously_certified_affine_change as affine
import directed_equal_area_post_affinities as areas
import reopen_the_true_two_world_quarter_and_certify_its_five_periods_and_tube as quarter
from selected_quarter_torus_for_positive_world_coordinate_profiles import ID,ZIP

fit=affine.fit
reg=affine.portable.saved.reg
DEN=2**23
CENTERS=np.arange(-8,9)
NA=len(CENTERS);WIDTH=.25
OUT='positive_coordinate_profiles_and_the_actual_released_initial_metric_of_the_two_world_torus.json'
PAR='dyadic_positive_physical_axis_profiles_of_the_jointly_selected_initial_and_later_tori.npz'


def weights(x):
    u=np.asarray(x)/WIDTH;i=np.floor(u).astype(int);z=u-i
    idx=i[...,None]+np.arange(-1,3)-CENTERS[0]
    w=np.stack(((1-z)**3,4-6*z*z+3*z**3,1+3*z+3*z*z-3*z**3,z**3),axis=-1)/6
    dw=np.stack((-3*(1-z)**2,-12*z+9*z*z,3+6*z-9*z*z,3*z*z),axis=-1)/(6*WIDTH)
    good=(idx>=0)&(idx<NA)
    return np.clip(idx,0,NA-1),w*good,dw*good


def evaluate(x,c):
    idx,w,dw=weights(x)
    return 1+np.sum(c[idx]*w,axis=-1),np.sum(c[idx]*dw,axis=-1)


GAUSS,WG=np.polynomial.legendre.leggauss(8)
GAUSS=(GAUSS+1)/2;WG/=2


def primitive(x,c):
    low=(CENTERS[0]-2)*WIDTH;high=(CENTERS[-1]+2)*WIDTH
    edge=np.arange(CENTERS[0]-2,CENTERS[-1]+3)*WIDTH
    part=np.sqrt(evaluate(edge[:-1,None]+WIDTH*GAUSS,c)[0])@WG*WIDTH
    pref=np.r_[0.,np.cumsum(part)]
    k=np.clip(np.floor((x-low)/WIDTH).astype(int),0,len(edge)-2)
    span=np.clip(x-edge[k],0,WIDTH)
    v=np.sqrt(evaluate(edge[k,None]+span[:,None]*GAUSS,c)[0])@WG
    return pref[k]+span*v+np.minimum(x-low,0)+np.maximum(x-high,0)-pref[np.argmin(abs(edge))]


def directed_primitive(x,ci):
    q=arb(float(x.mid()));delta=arb(int(np.max(abs(ci))))/DEN;den=arb(1)/4
    # The cardinal cubic's first and second derivatives use adjacent coefficient
    # differences against nonnegative quadratic and linear cardinal partitions.
    pad=np.pad(ci,(2,2))
    l=arb(int(abs(np.diff(pad)).max()))/(DEN*den)
    h=arb(int(abs(np.diff(pad,2)).max()))/(DEN*den**2)
    slope=(1-delta).sqrt()
    second=h/(2*slope)+l*l/(4*slope**3)
    n=128;sm=arb(0)
    for j in range(n):
        u=(q*(2*j+1)/(2*n))/den
        k=int(np.floor(float(u)))
        v=arb(1)
        for a in range(max(k-2,int(CENTERS[0])),min(k+2,int(CENTERS[-1]))+1):
            z=abs(u-a)
            if z<1:b=(4-6*z*z+3*z**3)/6
            elif z<2:b=(2-z)**3/6
            else:continue
            v+=arb(int(ci[a-CENTERS[0]]))*b/DEN
        sm+=v.sqrt()
    value=q*sm/n
    err=(second*abs(q)**3/(24*n*n)+(1+delta).sqrt()*abs(x-q)).upper()
    return value+arb(0,err)


def endpoints(model,proof,C):
    labels,X,_=areas.endpoints(model,proof);ep=areas.epcheck
    arrays=[]
    for k in (0,-1):
        arrays.append(np.array([[directed_primitive(z[i],C[k,i]) for i in range(3)] for z in X[k]],object))
    sl,su=map(arb,proof['relative_scales'])
    expansion=(1+arb(max(0,int(C[0].max())))/DEN).sqrt()
    D=(expansion*arb(proof['raw_diameter'])).upper()
    marks=[]
    for row,sign in zip(proof['signed'],(1,-1)):
        ix=[labels.index(int(v)) for v in row['labels']]
        A,B,T=ep.quadratic(arrays[0][ix].tolist(),arrays[1][ix].tolist(),dict(labels=list(range(len(ix))),weights=row['weights'],sign=sign))
        if T/B<sl:v=A+B*sl**2-2*T*sl
        elif T/B>su:v=A+B*su**2-2*T*su
        else:v=A-T*T/B
        marks.append((v.sqrt()/D).lower() if v>0 else arb(0))
    b=[arb(int(v))/int(model.g['maps']['denominator']) for v in model.g['maps']['centers'][-1]]
    q=proof['terminal_chord_labels'];Y=[ep.transformed(ep.at(model.K[-1],s,reg.DEN),b) for s in q]
    d=np.array([directed_primitive(Y[0][i],C[-1,i])-directed_primitive(Y[1][i],C[-1,i]) for i in range(3)],object)
    hm=(arb(proof['physical_s0'][0])*(sl*(d@d).sqrt()-D)/2).lower()
    return dict(valid=bool(min(marks)>arb(3)/10 and hm>0),signed=list(map(str,marks)),image=str(hm),
                initial_diameter_upper=str((expansion*arb(proof['initial_physical_diameter'])).upper()),
                initial_lipschitz_upper=str(expansion.upper()))


def fieldrow(x,v):
    out=np.zeros((3,NA))
    idx,w,_=weights(x)
    for a in range(3):np.add.at(out[a],idx[a],w[a]*v[a]**2)
    return out.ravel()


def full_weights(x,derivative=False):
    idx,w,dw=weights(np.asarray(x));w=dw if derivative else w
    out=np.zeros((3,NA))
    for a in range(3):np.add.at(out[a],idx[a],w[a])
    return out


def derivative_envelope_weights(x):
    knots=np.arange(CENTERS[0],CENTERS[-1]+2)
    z=abs(np.asarray(x)[...,None]/WIDTH-knots+.5)
    return np.where(z<.5,.75-z*z,.5*np.maximum(1.5-z,0.)**2)


def segment_weights(x,d):
    out=np.zeros((3,NA));mean=np.zeros((3,NA+1));first=mean.copy()
    for a in range(3):
        if d[a]==0:
            out[a]=full_weights(x)[a]
            mean[a]=derivative_envelope_weights(x[a]);first[a]=mean[a]/2
            continue
        k=np.arange(int(np.floor(min(x[a],x[a]+d[a])/WIDTH))+1,
                    int(np.ceil(max(x[a],x[a]+d[a])/WIDTH)))
        breaks=np.r_[0.,np.sort((k*WIDTH-x[a])/d[a]),1.]
        for lo,hi in zip(breaks[:-1],breaks[1:]):
            for v in (-1/np.sqrt(3),1/np.sqrt(3)):
                u=((1-v)*lo+(1+v)*hi)/2;z=x[a]+u*d[a];wt=(hi-lo)/2
                idx,w,_=weights(z);np.add.at(out[a],idx,wt*w)
                q=derivative_envelope_weights(z)
                mean[a]+=wt*q;first[a]+=wt*(1-u)*q
    return out,mean,first


def contact_supports(F,r):
    # The variables are the squared coordinate slopes minus one. Eta bounds
    # the adjacent coefficient differences under a positive quadratic spline basis.
    trust=.22;X=F[:,0];T=F[:,1:3]
    N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    B=np.einsum('nac,nc->na',F[:,[3,4,4,5]],N).reshape(-1,2,2)
    val,vec=np.linalg.eigh(W@B@W.swapaxes(1,2))
    for k in range(2):
        for i in np.argsort(abs(val[:,k]))[-8:]:
            n=N[i];e=vec[i,:,k]@W[i]@T[i];e=e/np.linalg.norm(e)
            v=full_weights(X[i]);vp=full_weights(X[i],True)
            ta=v*(e*e)[:,None];nb=v*(n*n)[:,None]
            for sigma in (-1,1):
                eta=(r*trust*abs(n)*e*e/(2*(1-trust)))[:,None]*derivative_envelope_weights(X[i])
                for tau in (-1,1):
                    row=sigma*r/2*vp*(n*e*e)[:,None]+nb/2-(1-tau*trust/2)*ta
                    yield row.ravel(),eta.ravel(),1-sigma*r*val[i,k]
    tree=cKDTree(X)
    for sgn in (-1,1):
        _,ix=tree.query(X+sgn*r*N,k=4)
        src=np.broadcast_to(np.arange(len(X))[:,None],ix.shape)
        ok=src!=ix;js=src[ok];qs=ix[ok];ch=X[qs]-X[js]
        D=np.einsum('ij,ij->i',ch,ch)
        if min(D)<=0:raise ArithmeticError('two different parent sites coincide')
        ratio=2*r*np.abs(np.einsum('ni,ni->n',N[js],ch))/D
        for h in np.argsort(ratio)[-12:]:
            x=X[js[h]];n=N[js[h]];d=ch[h];norm2=D[h]
            p=full_weights(x);bar,mean,first=segment_weights(x,d)
            ea=bar*(d*d/norm2)[:,None];nb=p*(n*n)[:,None]
            bend=(bar-p)*(n*d/norm2)[:,None]
            # Var(sqrt(p)) <= Var(p)/(4(1-trust)) and
            # Var(p) <= (2 trust)*|d| eta/4 on each coordinate segment.
            err=((1+trust/2)*trust*abs(d)**3/(8*(1-trust)*norm2))[:,None]*mean
            eta=(r*trust*abs(n)*d*d/((1-trust)*norm2))[:,None]*first+err
            for sigma in (-1,1):
                for tau in (-1,1):
                    row=sigma*r*bend+nb/2-(1-tau*trust/2)*ea
                    yield row.ravel(),eta.ravel(),1-sigma*2*r*(n@d)/norm2

def deform(F,c):
    U=F.copy()
    for i,a in enumerate(c):
        y=F[:,0,i];p,dp=evaluate(y,a);s=np.sqrt(p)
        U[:,0,i]=primitive(y,a);U[:,1:3,i]*=s[:,None]
        w=F[:,[1,1,2],i]*F[:,[1,2,2],i]
        U[:,3:6,i]=s[:,None]*F[:,3:6,i]+(dp/(2*s))[:,None]*w
    return U



def harmonic_profile_jacobian(T,x):
    H=affine.aff.Periods(T)
    atom=np.array([np.outer(a,a) for a in np.eye(3)])
    dG=np.einsum('...ik,akl,...jl->a...ij',T,atom,T)
    tr=np.einsum('...ij,a...ji->a...',H.inverse,dG)
    dC=.5*tr[...,None,None]*H.C-H.density[...,None,None]*(H.inverse@dG@H.inverse)
    dH=H.D.swapaxes(-1,-2)@dC@H.D
    half=.5*np.trace(np.linalg.inv(H.H)@dH,axis1=-2,axis2=-1)
    d=np.stack((dH[...,0,0]/H.H[0,0]-half,
               (dH[...,0,1]-H.H[0,1]*half)/np.sqrt(np.linalg.det(H.H))))
    J=np.zeros((2,3,NA));count=np.prod(T.shape[:2])
    for a in range(3):
        ix,w,_=weights(x[...,a])
        for k in range(2):
            np.add.at(J[k,a],ix.ravel(),(w*d[k,a,...,None]/count).ravel())
    return affine.parent.coordinates(H.H),J.reshape(2,-1)


def harmonic_profile_prices(frames,C,knots):
    values=[];worst=1.
    for t,T,x in frames:
        c=sum(w*C[k] for k,w in affine.interpolate(float(t),knots))
        p=np.stack([np.sqrt(evaluate(x[...,a],c[a])[0]) for a in range(3)],axis=-1)
        H=affine.aff.Periods(T*p[...,None,:]).H
        if not values:W=np.linalg.inv(np.linalg.cholesky(H))
        eig=np.linalg.eigvalsh(W@H@W.T)
        worst=max(worst,float(eig[1]),float(1/eig[0]))
        values.append(affine.parent.coordinates(H))
    return dict(coordinate_ranges=np.ptp(values,axis=0).tolist(),largest_initial_energy_ratio=worst)

def main(previous=None):
    ctx.prec=185;prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    read=lambda n:json.loads((prev/n).read_text())
    binding=read('bound_complete_physical_parent.json');qrec=read(quarter.OUT)
    if binding['run']!=ID or binding['sha256']!=ZIP or not qrec['finished']:raise ArithmeticError('incomplete quarter world')
    m,view=affine.portable.load(prev/quarter.PAR);rc=read(quarter.REPORT);ep=rc['endpoint']
    if fit.digest(m.K)!=qrec['world'] or qrec['world']!=rc['changed'] or not rc['finished']:raise ArithmeticError('wrong changed array')
    if previous is not None:previous.bind(prev,m,view,ep,qrec)
    install=(lambda t,F:F) if previous is None else previous.install
    metric_radius=ep['initial_physical_diameter'] if previous is None else previous.initial_upper
    ts=m.ts;q=view['price_material']
    knots=np.unique(np.r_[ts[[0,1,2,3,4,7,12,25,54,94,140,164,206,249,282,304,315,321,327,330,332]],view['actual_hotspots'][:5,0]])
    times=np.unique(np.r_[view['price_times'],(ts[:-1]+ts[1:])/2,ts,(np.arange(119)+.681)/119])
    Wref=np.linalg.inv(np.linalg.cholesky(view['held_reference_tensor']))
    sx=np.memmap('axis-raw-positions.bin',dtype=np.float64,mode='w+',shape=(len(times),len(q),3))
    tt=np.memmap('axis-registered-tangents.bin',dtype=np.float64,mode='w+',shape=(len(times),len(q),2,3))
    for j,t in enumerate(times):
        st=m.state(float(t));env,P,b,s=st;z,J,_=m.material(q,float(t),env)
        jets=reg.rational_jets(reg.Basis(z,*reg.SH,1).jets(P),b)
        jets=install(t,jets);sx[j]=jets[:,0];tt[j]=s*(J@jets[:,1:3])
    dim=len(knots)*3*NA;edim=3*(NA+1);total=dim+edim*len(knots)+3
    S=dict(world=qrec['world'],times=len(times),material=len(q),registered_target=view['reference_sha'],
           initial_g='the actual coordinate-changed first section',rows=[],selected=None,finished=False)
    if previous is not None:S['previous_physical_axis_layer']=previous.metadata
    controls=[];save=lambda:fit.report(out,OUT,S)
    def keep():
        save()
        if controls:np.savez_compressed(out/'all_physical_axis_profile_proposals.npz',source=qrec['world'],knots=knots,
                                     denominator=DEN,coefficients=np.asarray(controls))
    def coefficients(C,t):return sum(w*C[k] for k,w in affine.interpolate(float(t),knots))
    def metric(c,x,T):
        d=np.stack([evaluate(x[:,a],c[a])[0] for a in range(3)],axis=1)
        return (T*d[:,None,:])@T.swapaxes(1,2)
    def scan(C):
        g0=metric(C[0],sx[0],tt[0]);L0=np.linalg.inv(np.linalg.cholesky(g0))
        peaks=np.zeros((2,2));loc=np.zeros((2,2,3));active={}
        for j,t in enumerate(times):
            c=coefficients(C,t);G=metric(c,sx[j],tt[j]);segment=affine.interpolate(float(t),knots)[0][0]
            for k,L in enumerate((L0,Wref)):
                H=L@G@L.swapaxes(1,2)
                mean=.5*(H[:,0,0]+H[:,1,1])
                gap=np.hypot(.5*(H[:,0,0]-H[:,1,1]),.5*(H[:,0,1]+H[:,1,0]))
                for side,sg in enumerate((-1.,1.)):
                    cost=sg*(mean-1)+gap
                    i=int(np.argmax(cost));v=float(cost[i])
                    if v>peaks[k,side]:peaks[k,side]=v;loc[k,side]=[t,*q[i]]
                    key=(segment,k,side)
                    if key not in active or v>active[key][0]:
                        eigvec=np.linalg.eigh(H[i])[1][:,side]
                        w=eigvec@L[i];active[key]=(v,k,sg,j,i,w)
        return peaks,loc,list(active.values())
    zero=np.zeros((len(knots),3,NA));base,sites,init=scan(zero)
    S.update(baseline=base.tolist(),baseline_sites=sites.tolist());keep()
    def put(v,k,a):v[k*3*NA:(k+1)*3*NA]+=a
    rawsites=fit.unique_rows(np.vstack((m.g['BG'].x,fit.points((51,59),.703))))
    fg=reg.Basis(rawsites,*reg.SH,2);rad=float(arb(metric_radius).upper())/10
    contact={1.:[],1.006:[]}
    for t in np.unique(np.r_[ts[::11],knots,(knots[:-1]+knots[1:])/2]):
        env,P,b,s=m.state(float(t))
        F=install(t,reg.rational_jets(fg.jets(P),b))
        for bcap,bank in contact.items():
            for row,eta,rhs0 in contact_supports(F,rad*np.sqrt(bcap)/s):
                v=np.zeros(total)
                for l,w in affine.interpolate(float(t),knots):
                    put(v,l,w*row);v[dim+edim*l:dim+edim*(l+1)]+=w*eta
                bank.append((csr_matrix(v[None]),rhs0))
    S['contact_rows']={str(k):len(v) for k,v in contact.items()};keep()
    hshape=(27,31);hbase=reg.Basis(fit.points(hshape),*reg.SH,1)
    htimes=np.unique(np.r_[knots,ts[::13],ts[[0,164,315,327,332]]])
    hframes=[];hj=[];h0=[]
    for t in htimes:
        env,P,b,s=m.state(float(t))
        F=install(t,reg.rational_jets(hbase.jets(P),b)).reshape(*hshape,-1,3)
        T=F[...,1:3,:];x=F[...,0,:];v,J=harmonic_profile_jacobian(T,x)
        hframes.append((t,T,x));hj.append(J);h0.append(v)
    probe=np.zeros((3,NA))
    probe[0,4:11]=np.arange(7)/7;probe[2,8:14]=np.arange(6)/6
    dh=2**-15;t,T,x=hframes[-1];vs=[]
    for sign in (-1,1):
        p=np.stack([np.sqrt(evaluate(x[...,a],sign*dh*probe[a])[0]) for a in range(3)],axis=-1)
        vs.append(affine.parent.coordinates(affine.aff.Periods(T*p[...,None,:]).H))
    jac_error=float(np.max(abs((np.asarray(vs[1])-vs[0])/(2*dh)-hj[-1]@probe.ravel())))
    if jac_error>3.e-7:raise ArithmeticError(('spatial period derivative',jac_error))
    S.update(period_derivative_error=jac_error,baseline_periods=harmonic_profile_prices(hframes,zero,knots));keep()
    choices=[]
    for refweight,bcap in ((.12,1.),(3.,1.006)):
        rows=[a for a,b in contact[bcap]];rhs=[b for a,b in contact[bcap]];cuts=init
        def add(v,a):rows.append(csr_matrix(v[None]));rhs.append(float(a))
        bounds=[(-.22,bcap-1) if k==0 else (-.22,.22) for k in range(len(knots)) for _ in range(3*NA)]+[(0,.09/WIDTH)]*(edim*len(knots))+[(-.16,2)]*2+[(0,2.)]
        # A bound on adjacent differences limits physical bending without fixing any later diameter.
        for k in range(len(knots)):
            for a in range(3):
                for j in range(NA+1):
                    r=np.zeros(total)
                    if j>0:r[(k*3+a)*NA+j-1]=1.
                    if j<NA:r[(k*3+a)*NA+j]=-1.
                    for sign in (-1,1):
                        u=sign*r;u[dim+edim*k+(NA+1)*a+j]=-WIDTH;add(u,0.)
        for j,t in enumerate(htimes):
            for k in range(2):
                for sign in (-1,1):
                    row=np.zeros(total)
                    for l,w in affine.interpolate(float(t),knots):put(row,l,sign*w*hj[j][k])
                    put(row,0,-sign*hj[0][k]);row[-1]=-1.
                    add(row,-sign*(h0[j][k]-h0[0][k]))
        goal=[max(base[0])-.055,max(base[1])-.012]
        for stage in range(4):
            for val,k,sg,j,i,w in cuts:
                v=np.zeros(total);v[-3+k]=-1.;u=w@tt[j,i]
                d=fieldrow(sx[j,i],u)
                for l,c in affine.interpolate(float(times[j]),knots):put(v,l,sg*c*d)
                target=1+sg*goal[k]
                if k==0:
                    w0=w@tt[0,i];put(v,0,-sg*target*fieldrow(sx[0,i],w0))
                    initnorm=w0@w0
                else:initnorm=w@view['held_reference_tensor'][i]@w
                add(v,sg*(target*initnorm-u@u))
            obj=np.r_[np.zeros(dim),np.full(edim*len(knots),1.e-10),1.,refweight,.075]
            sol=linprog(obj,A_ub=vstack(rows),b_ub=rhs,bounds=bounds,method='highs')
            if not sol.success:
                S['rows'].append(dict(weight=refweight,stage=stage,lp=sol.message));keep();break
            co=np.rint(DEN*sol.x[:dim].reshape(len(knots),3,NA)).astype(np.int64)
            co[0]=np.minimum(co[0],0 if bcap==1. else (6*DEN)//1000)
            if np.max(abs(co))>=DEN:raise ArithmeticError('axis Jacobian')
            y,where,cuts=scan(co/DEN)
            rec=dict(weight=refweight,stage=stage,computed_lp=sol.x[-3:].tolist(),sides=y.tolist(),sites=where.tolist(),control=len(controls))
            controls.append(co);S['rows'].append(rec);keep()
            if previous is not None or np.any(y.max(axis=1)<base.max(axis=1)-1.e-6):
                choices.append((y.max(axis=1),len(S['rows'])-1,co))
    dates=np.unique(np.r_[view['geometry_times'],knots,(knots[:-1]+knots[1:])/2])
    # A parent may have been verified only on a finite grid. Every proposed changed movie gets a new independent test.
    def check(co,r):
        sig=endpoints(m,ep,co) if previous is None else previous.endpoints(co);r['macro']=sig;r['periods']=harmonic_profile_prices(hframes,co/DEN,knots);keep()
        if not sig['valid']:return False
        peak=np.zeros(3);n=0
        for t in dates:
            st=m.state(float(t));env,P,b,s=st;raw=install(t,reg.rational_jets(fg.jets(P),b))
            jet=s*deform(raw,coefficients(co/DEN,t))
            true_rad=float(arb(sig['initial_diameter_upper']))/10
            peak=np.maximum(peak,areas.contact_price(jet,true_rad));n+=1
            if max(peak)>=1.:break
        r.update(geometry=peak.tolist(),geometry_times=n,geometry_sites=len(rawsites));keep()
        return n==len(dates) and max(peak)<1.
    # Both static targets get their own winner. Improvement on either one
    # keeps a physical proposal eligible for contact and endpoint validation.
    best=base.max(axis=1);winners=[None,None];seen=set()
    rank=sorted(choices,key=lambda v:min(v[0]-base.max(axis=1)))
    gains=(1.,.25,.0625,.015625) if previous is None else (1.,.25,.0625,-.0625,.015625,-.015625)
    for gain in gains:
        for _,index,co in rank:
            z=np.rint(gain*co).astype(np.int64);stamp=z.tobytes()
            if stamp in seen:continue
            seen.add(stamp)
            if gain==1:
                r=S['rows'][index];i=index;vv=np.asarray(r['sides'])
            else:
                vv,loc,_=scan(z/DEN);r=dict(parent=index,gain=gain,sides=vv.tolist(),sites=loc.tolist(),control=len(controls))
                controls.append(z);S['rows'].append(r);i=len(S['rows'])-1;keep()
            peak=vv.max(axis=1);better=peak<best-1.e-7
            if not better.any() or not check(z,r):continue
            for k in np.flatnonzero(better):
                best[k]=peak[k];winners[k]=(i,z.copy())
            S['selected_induced']=None if winners[0] is None else winners[0][0]
            S['selected_frozen']=None if winners[1] is None else winners[1][0]
            S['selected']=S['selected_frozen'] if S['selected_frozen'] is not None else S['selected_induced']
            keep()
        if all(x is not None for x in winners):break
    hshape=(35,39);hg=reg.Basis(fit.points(hshape),*reg.SH,1);priced=set()
    for k,won in enumerate(winners):
        if won is None:continue
        i,z=won;r=S['rows'][i]
        if i not in priced:
            harm=[[],[]];areaspan=[[],[]]
            for t in ts:
                st=m.state(float(t));env,P,b,s=st;F=install(t,reg.rational_jets(hg.jets(P),b));c=coefficients(z/DEN,t)
                dp=np.stack([np.sqrt(evaluate(F[:,0,a],c[a])[0]) for a in range(3)],axis=1)
                for j,T in enumerate((s*F[:,1:3],s*F[:,1:3]*dp[:,None,:])):
                    H=affine.aff.Periods(T.reshape(*hshape,2,3))
                    harm[j].append(affine.parent.coordinates(H.H));areaspan[j].append(float(H.density.mean()))
            r['marked_ranges']=np.ptp(harm,axis=1).tolist();r['area_ranges']=[[min(v),max(v)] for v in areaspan]
            priced.add(i)
        dest=PAR if i==S['selected'] else 'alternate_dyadic_axis_profiles_for_the_other_static_target.npz'
        np.savez_compressed(out/dest,source=qrec['world'],knots=knots,coefficients=z,centers=CENTERS,
                            width=WIDTH,denominator=DEN,comparison=view['reference_sha'],registered_sides=r['sides'])
        keep()
    S['finished']=True;keep()
    print('three real spatial profiles fit to the free induced initial metric and independently checked against the fixed target',S,flush=True)


if __name__=='__main__':main()
