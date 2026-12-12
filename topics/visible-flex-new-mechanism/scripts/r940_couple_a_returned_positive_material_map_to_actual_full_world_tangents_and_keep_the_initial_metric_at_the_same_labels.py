"""Full registered strain sensitivities and nonlinear prices for a fixed returned positive material clock."""
from fractions import Fraction
import numpy as np
from scipy.sparse import csr_matrix,vstack
import attained_two_direction_solver as core
import attained_both_positive_material_layers as chart
import certified_changed_label_positions as exact_marks
import combined_positive_material_clock as combined
from stable_quintic_world_linearisations import LinearizedChords,full_cuts


def moved_basis(q,t,layers,nodes):
    z=combined.material(q,t,layers,nodes)
    B=core.parent.geom.Basis(z[:,0]%1,*core.SH,1)
    du,dv=B.b[1:3]
    B.b[1:3]=[(du.multiply(z[:,k,:1])+dv.multiply(z[:,k,1:2])).tocsr() for k in (1,2)]
    # Geometry and signatures identify original material labels even after evaluating moved spatial stencils.
    B.x=q
    return B


def actual_packet(K,tk,t,B,den):
    j,w=core.repair.at(t,tk)
    return B.jets(((1-w)*K[j]+w*K[j+1])/den)


def endpoint_rows(K,den,ep,guards,layers,nodes):
    qcap=float(Fraction(*ep['D_rational']));result=[]
    for item in guards:
        q=np.array(item['q']);end_q,_=combined.endpoint(q,layers,chart.DEN)
        initial=core.parent.geom.Basis(q,*core.SH,0)
        terminal=core.parent.geom.Basis(np.asarray(end_q),*core.SH,0)
        x=initial.jets(K[0].astype(float)/den)[:,0];y=terminal.jets(K[-1].astype(float)/den)[:,0]
        w=np.asarray(item['weights'],dtype=float);w/=w.sum()
        R,e,s=core.macros.poses(x,y,w,item['sign'])
        later=csr_matrix((terminal.b[0].T@(-2*w[:,None]*e)).T.reshape(1,-1))
        start=csr_matrix((initial.b[0].T@(2*w[:,None]*(e@R))).T.reshape(1,-1))
        sq=float(w@s)
        result.append((later,start,sq-max(.30004*qcap,min(.303*qcap,np.sqrt(sq)*.999))**2))
    return result


def collect(K,tk,den,q,C,A,shape,r,eps,layers,nodes,guards,ep):
    if any(np.any(c[0]) or min(chart.diagonal_bound(c))<=0 for c in layers):raise ValueError('unverified material nodes')
    B0=core.parent.geom.Basis(q,*core.SH,1)
    initial=B0.jets(K[0].astype(float)/den)[:,1:3];wh=np.linalg.inv(np.linalg.cholesky(initial@initial.swapaxes(1,2)))
    v0,L0=core.law_matrix(A.jets(K[0].astype(float)/den)[:,1:3],A,shape)
    scale=np.r_[1/max(.1,v0[0]),1/max(.1,v0[1]),1/np.sqrt(v0[1]*v0[3]),1/max(.1,v0[3]),1.]
    work=[];ties=[[] for _ in tk];origin=[];rights=[];offset=0;cache={};fd=None
    def add(t,M,R,b):
        nonlocal offset
        j,w=core.repair.at(t,tk);ix=np.arange(offset,offset+len(b),dtype=np.int32);offset+=len(b)
        i=len(work);work.append((ix,M));origin.append(R);rights.append(b)
        if w<1:ties[j].append((i,1-w))
        if w>0:ties[j+1].append((i,w))
    times=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,nodes,(nodes[:-1]+nodes[1:])/2])
    stable=LinearizedChords(C.x)
    for slot,t in enumerate(times):
        B=moved_basis(q,t,layers,nodes);X=actual_packet(K,tk,t,B,den)
        Y=core.repair.packet(K,t,tk,C,cache)
        j,w=core.repair.at(t,tk);coeff=((1-w)*K[j]+w*K[j+1])/den
        M,b,kinds=full_cuts(Y,C,X,B,wh,r,eps,stable,coeff);ix=np.flatnonzero(np.array(kinds)=='spectrum')
        if len(ix)!=20 or np.any(np.diff(ix)!=1):raise ArithmeticError('unexpected full directional rows')
        i,j=ix[0],ix[-1]+1
        R=vstack([csr_matrix((i,core.N)),core.metric_reference(X[:,1:3],initial,wh,B0,eps),
                  csr_matrix((len(b)-j,core.N))],format='csr')
        if slot==len(times)//2:
            Q=core.parent.points(core.SH)
            a=.003*np.stack([np.sin(2*np.pi*(Q[:,0]+(k+1)*Q[:,1])+.43*k) for k in range(3)],axis=1).reshape(*core.SH,3)
            a0=.002*np.stack([np.cos(2*np.pi*((k+1)*Q[:,0]+Q[:,1])-.31*k) for k in range(3)],axis=1).reshape(*core.SH,3)
            T=X[:,1:3];U=B.jets(a)[:,1:3];U0=B0.jets(a0)[:,1:3]
            Z=wh@T;ev,V=np.linalg.eigh(Z@Z.swapaxes(1,2));num=[]
            for k,sg in ((0,-1.),(1,1.)):
                ii=core.repair.top(sg*(ev[:,k]-1),10);v=np.einsum('ni,nij->nj',V[ii,:,k],wh[ii])
                def f(h):
                    u=np.einsum('ni,nij->nj',v,T[ii]+h*U[ii]);z=np.einsum('ni,nij->nj',v,initial[ii]+h*U0[ii])
                    return sg*((u*u).sum(1)-(1+sg*eps)*(z*z).sum(1))
                h=2**-14;num.extend((f(h)-f(-h))/(2*h))
            fd=float(np.max(np.abs(M[ix]@core.flat(a)+R[ix]@core.flat(a0)-num)))
            if fd>2e-7:raise ArithmeticError(('registered world and moving initial tangent',fd))
        if slot%24==0 or slot==len(times)-1:
            T=core.repair.packet(K,t,tk,A,cache)[:,1:3];val,L=core.law_matrix(T,A,shape)
            e=(val-v0)*scale;new=L.multiply(scale[:,None]);old=L0.multiply(scale[:,None])
            bound=np.maximum(.0005,.98*abs(e))
            M=vstack([M,new,-new],format='csr');R=vstack([R,-old,old],format='csr');b=np.r_[b,bound-e,bound+e]
        add(t,M,R,b)
    for M,R,v in endpoint_rows(K,den,ep,guards,layers,nodes):add(tk[-1],M,R,np.array([v]))
    return work,ties,vstack(origin,format='csr'),np.concatenate(rights),fd


def price_many(K,tk,den,fields,field_den,keys,endpoints,layers,nodes,material,geometry,mt,gt):
    # Reuse the same nonlinear chart and physical field jets across all rational gains.
    # The registered trajectories generally cease to be affine in time. All reported
    # spectral prices here are on the declared material and time samples.
    B0=core.parent.geom.Basis(material,*core.SH,1)
    T0=B0.jets(K[0].astype(float)/den)[:,1:3]
    wh=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    dT0=[B0.jets(x[0].astype(float)/field_den)[:,1:3] for x in fields]
    wh_new=[]
    for i,n in keys:
        T=T0 if i<0 else T0+(n/256)*dT0[i]
        try:wh_new.append(np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2))))
        except np.linalg.LinAlgError:wh_new.append(None)
    G=core.parent.geom.Basis(geometry,*core.SH,2);stable=LinearizedChords(geometry);mt=set(mt);gt=set(gt)
    peaks=np.zeros((len(keys),2,2));ratios=np.zeros((len(keys),3));witnesses=[None]*len(keys)
    active={i for i,e in enumerate(endpoints) if e['valid'] and wh_new[i] is not None}
    if 0 not in active:raise ArithmeticError('incoming registered and physical initial frames are required')
    for t in sorted(mt|gt):
        if t in mt:
            B=moved_basis(material,t,layers,nodes)
            T=actual_packet(K,tk,t,B,den)[:,1:3]
            DT=[actual_packet(c,tk,t,B,field_den)[:,1:3] for c in fields]
        if t in gt:
            Y=actual_packet(K,tk,t,G,den);DY=[actual_packet(c,tk,t,G,field_den) for c in fields]
            a,w=core.repair.at(t,tk);c=((1-w)*K[a]+w*K[a+1])/den
            dc=[((1-w)*f[a]+w*f[a+1])/field_den for f in fields]
        for k in tuple(active):
            i,n=keys[k];s=n/256
            if t in mt:
                z=T if i<0 else T+s*DT[i]
                for h,W in enumerate((wh,wh_new[k])):
                    a=W@z;e=np.linalg.eigvalsh(a@a.swapaxes(1,2))
                    peaks[k,h]=np.maximum(peaks[k,h],[1-e[:,0].min(),e[:,1].max()-1])
            if t in gt:
                z=Y if i<0 else Y+s*DY[i]
                r=np.nextafter(float(Fraction(*endpoints[k]['D_rational'])/10),np.inf)
                try:score,info,_,_=stable.price(z,c if i<0 else c+s*dc[i],r)
                except (np.linalg.LinAlgError,ValueError) as e:
                    if k==0 or (isinstance(e,ValueError) and 'coincident' not in str(e)):raise
                    active.remove(k);witnesses[k]=dict(time=float(t),invalid=str(e));continue
                side=int(score.argmax())
                if score[side]>max(ratios[k]):
                    kind,point,detail=info[side]
                    witness=dict(kind=kind,time=float(t),q=geometry[point].tolist(),price=float(score[side]))
                    if kind=='focal':witness['direction']=np.asarray(detail).tolist()
                    else:witness.update(other=geometry[detail[0]].tolist(),sign=int(detail[1]))
                    witnesses[k]=witness
                ratios[k]=np.maximum(ratios[k],score)
                if k and score.max()>=1:active.remove(k)
    return peaks,ratios,witnesses,sorted(active)

def choose_gains(K,tk,field,den,q,g,ep,guards,layers,nodes,trial_gains):
    # The selection uses the new chart at each real clock and its re-evaluated terminal footprints.
    q=np.asarray(q);r=float(Fraction(*ep['D_rational'])/10)
    B=core.parent.geom.Basis(q,*core.SH,1);C=core.parent.geom.Basis(g,*core.SH,2)
    T0=B.jets(K[0].astype(float)/den)[:,1:3];V0=B.jets(field[0].astype(float)/den)[:,1:3]
    W0=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    spread=np.linalg.norm(np.ptp(field[0].astype(float)/den,axis=(0,1)))
    markdata=[]
    for item in guards:
        x=np.array(item['q']);y,_=combined.endpoint(x,layers,chart.DEN)
        a=core.parent.geom.Basis(x,*core.SH,0)
        b=core.parent.geom.Basis(np.array(y),*core.SH,0)
        w=np.array(item['weights'],dtype=float);w/=w.sum()
        markdata.append((w,item['sign'],*[op.jets(c.astype(float)/den)[:,0] for op,c in
                                       ((a,K[0]),(b,K[-1]),(a,field[0]),(b,field[-1]))]))
    pairs=core.parent.geom.Basis(np.array(ep['terminal_pair']),*core.SH,0)
    d0=np.diff(pairs.jets(K[-1].astype(float)/den)[:,0],axis=0)[0]
    dd=np.diff(pairs.jets(field[-1].astype(float)/den)[:,0],axis=0)[0]
    rows=[];focal=[];ends=[]
    stable=LinearizedChords(g)
    for t in np.unique(np.r_[tk[::4],tk[-1],((tk[:-1]+tk[1:])/2)[::4],nodes]):
        bt=moved_basis(q,t,layers,nodes);x=actual_packet(K,tk,t,bt,den)[:,1:3];dx=actual_packet(field,tk,t,bt,den)[:,1:3]
        z=W0@x;e=np.linalg.eigvalsh(z@z.swapaxes(1,2))
        ii=np.r_[core.repair.top(1-e[:,0],9),core.repair.top(e[:,1]-1,9)]
        rows.append(np.stack((x[ii],dx[ii],T0[ii],V0[ii])))
        Y=actual_packet(K,tk,t,C,den);V=actual_packet(field,tk,t,C,den)
        _,_,normal,k,directions=core.repair.focal_state(Y);i=np.r_[core.repair.top(-k[:,0],6),core.repair.top(k[:,1],6)]
        focal.append(np.stack((Y[i],V[i])))
        j,w=core.repair.at(t,tk);c=((1-w)*K[j]+w*K[j+1])/den;dc=((1-w)*field[j]+w*field[j+1])/den
        for sign in (-1,1):
            buf=stable.fixed_line(Y,V,c,dc,sign,r,6);ends.append((np.full(len(buf[1]),sign),*buf[1:]))
    T,U,E0,U0=np.concatenate(rows,axis=1);Y,V=np.concatenate(focal,axis=1)
    Q=np.linalg.inv(np.linalg.cholesky(E0@E0.swapaxes(1,2)))
    sg,G,dG,d,dv,sec,dsec=[np.concatenate([a[i] for a in ends]) for i in range(7)];table=[]
    for n in trial_gains:
        h=n/256.;X=T+h*U;E=E0+h*U0;radius=r+h*spread/10
        Z=G+h*dG;N=np.cross(Z[:,0],Z[:,1]);length=np.linalg.norm(N,axis=1);ch=d+h*dv;length_chord=sec+h*dsec
        if min(length)<=1e-14 or np.min((length_chord*length_chord).sum(1))<=1e-28:continue
        si=[]
        try:
            for W in (Q,np.linalg.inv(np.linalg.cholesky(E@E.swapaxes(1,2)))):
                u=W@X;e=np.linalg.eigvalsh(u@u.swapaxes(1,2));si.append(float(max(1-min(e[:,0]),max(e[:,1])-1)))
            charge=radius*np.max(abs(core.repair.focal_state(Y+h*V)[3]))
        except np.linalg.LinAlgError:continue
        N/=length[:,None]
        charge=max(charge,float(np.max(2*radius*sg*(N*ch).sum(1)/(length_chord*length_chord).sum(1))))
        signed=min(np.sqrt(max(0.,w@core.macros.poses(x+h*u,y+h*v,w,sign)[2]))/(10*radius)
                   for w,sign,x,y,u,v in markdata)
        table.append(dict(n=int(n),metric=si,geometry=charge,signed=signed,image=(np.linalg.norm(d0+h*dd)-10*radius)/2))
    ok=[v for v in table if v['n'] and v['geometry']<1 and v['signed']>.3 and v['image']>0]
    best={16,64,256}
    for k in (0,1):
        if ok:best.add(min(ok,key=lambda z:z['metric'][k])['n'])
    if ok:best.add(min(ok,key=lambda z:z['geometry'])['n'])
    return sorted(best),table


def exact_endpoint(K,den,ep,guards,layers,nodes,chart_den):
    from math import isqrt
    cert=core.parent.cert;cert.DEN=den
    cap=cert.diameter(K[0]);lo,q=cert.diameter_lower(K[0])
    signs=combined.endpoint_prices(K,den,layers,chart_den,guards,cap)
    X=[cert.exact_point(K[-1],v) for v in ep['terminal_pair']];sq=sum((x-y)**2 for x,y in zip(*X))
    unit=10**12;ch=Fraction(isqrt(sq.numerator*unit**2//sq.denominator),unit)
    image=(ch-cap)/2
    return dict(valid=bool(image>0 and all(Fraction(*v['ratio'])>Fraction(3,10) for v in signs)),
                D_rational=[cap.numerator,cap.denominator],D_lower_rational=[lo.numerator,lo.denominator],D_lower_witness=q,
                D=str(cert.aq(cap)),signed=[str(cert.aq(Fraction(*v['ratio'])).lower()) for v in signs],
                absolute_signed=[v['absolute'] for v in signs],terminal_pair=ep['terminal_pair'],image=str(cert.aq(image).lower()))
