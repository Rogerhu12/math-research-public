"""Real material radial-pressure recovery from the complete angular observations."""
import bisect
import hashlib
import json
from pathlib import Path

import numpy as np

from material_terminal_critical_radial_flux import Bank, spectral_bounds

N=1062
UP=1.0000001
W0=4.46
LAMBDA=7/2048
STEP_ETA=1.85154e-12
STEP_XI=1.349704e-8
STEP_KAPPA=1.826561e-12
REF_ETA=8.450e-13
REF_XI=1.715475e-7
TURN_S=4.671418214869
TURN_N=6.230920331054
SUPPORT=(6.215780,6.229946)
ETA_SUPPORT=(4.6473,6.757)
CUTOFF=(4.29,7.11)


def intersects(a,b,interval):
    return a<interval[1] and b>interval[0]


def load_json(path):
    return json.loads(path.read_text())


def single(root,name):
    files=list(root.rglob(name))
    if len(files)!=1:raise ValueError(('expected one physical input',name,len(files)))
    return files[0]


def original_multipliers(bank,a,b):
    lo=max(0,bisect.bisect_right(bank.starts,a)-1)
    hi=bisect.bisect_left(bank.starts,b)
    if lo>=hi or bank.rows[lo][0][0]>a or bank.rows[hi-1][0][1]<b:
        raise ValueError(('incomplete cubic coefficient cover',a,b))
    k=bisect.bisect_right(bank.starts,(a+b)/2)-1
    med=bank.data(k)[0,:3].copy()
    out=np.zeros((3,4))
    for i in range(lo,hi):
        t=bank.data(i)
        for j in range(3):
            # Only degrees <=708 act on either finite trigonometric parity.
            z=spectral_bounds(t[:,j],med[j],2)
            z[0]+=(8.63*bank.rows[i][0][j+2]+2e-14)*UP
            out[j]=np.maximum(out[j],z)
    return out*UP


def middle_baseline(row):
    w,iw,u,J,D,S,XJ,K=row[[7,8,9,11,12,13,14,15]]
    factor=W0**1.5
    return dict(w=w,iw=iw,u=u,J=J,Amin=1/row[0],Amax=D,E=S,D=XJ,K=K,
                X=min(8.206,XJ*factor),C=min(12.251,D*factor),M=min(1.475,S*factor),
                Wmin=J**(-2/3))


def polar_baseline(south,a,b,end,outer):
    zmax=b if south else end-a
    zmin=a if south else end-b
    side='south' if south else 'north'
    candidates=[r for r in outer if r['side']==side and r['length']+1e-9>=zmax]
    if not candidates:raise ValueError(('uncovered polar clock',side,a,b))
    r=candidates[0]
    cut=.01831563 if south else .00973327
    w=min(r['wUpper']*UP,cut*1.000004*np.exp(1.002*zmax)*UP)
    iw=min(r['inverseWUpper']*UP,UP/(cut*np.exp(.97*max(0,zmin-1e-9))))
    cmin,cmax,Wmin,K=(.5507,2.88,.6444,.999) if south else (.4724,1.398,1.1246,2.51)
    ratio,mratio=r['ellipticCoefficients'][:2]
    X=cmax*(1+ratio);M=.5*cmax*mratio;J=Wmin**(-1.5)
    return dict(w=w,iw=iw,u=1.002,J=J,Amin=cmin/W0**1.5,Amax=cmax*J,E=M*J,
                D=X*J,K=K,X=X,C=cmax,M=M,Wmin=Wmin)


def baseline(rows,groups,outer,a,b,end):
    inputs=[]
    if a<groups[0]:
        inputs.append(polar_baseline(True,a,min(b,groups[0]),end,outer))
    if b>groups[-1]:
        inputs.append(polar_baseline(False,max(a,groups[-1]),b,end,outer))
    for row in rows[(groups[:-1]<b)&(groups[1:]>a)]:
        inputs.append(middle_baseline(row))
    if not inputs:raise ValueError(('no real reference bounds',a,b))
    return {k:(min(x[k] for x in inputs)/UP if k in ('Amin','Wmin') else
               max(x[k] for x in inputs)*UP) for k in inputs[0]}


def physical_limits(B,a,b):
    shell=intersects(a,b,SUPPORT);active=intersects(a,b,ETA_SUPPORT)
    g=1.236 if b>ETA_SUPPORT[0] else 0.
    ds=2.00001*(REF_ETA*g+REF_XI*LAMBDA**2*shell)
    du=24.2*REF_ETA*active+REF_XI*LAMBDA*shell
    w=B['w']*(1+ds)*UP;iw=B['iw']*(1+ds)*UP
    W=max(.612,B['Wmin']-2.001e-6)/UP
    J=W**-1.5*UP
    dJ=1.501*W**-2.5*2.001e-6
    dA=(J*1.001e-5+B['C']*dJ)*UP
    dE=(J*1.801e-5+B['M']*dJ)*UP
    dD=(J*.010301+B['X']*dJ)*UP
    amin=max(.0123,B['Amin']-dA)/UP
    K=(B['K']+ds*B['K']+(1+ds)*(2502*REF_ETA*active+REF_XI*iw**2*shell))*UP
    u=(B['u']+du)*UP
    return dict(w=w,iw=iw,u=u,W=W,J=J,dA=dA,dE=dE,dD=dD,amin=amin,
                K=K,Amax=B['Amax']+dA,E=B['E']+dE,D0=B['D']+dD,
                shell=shell,active=active,g=g,ds=ds,du=du)


def eight_from_riesz(U0,U1,ss,st,tt,H,b,w,iw,u):
    # H contains the three certified angular slots on the actual translate.
    n=3*np.arange(1,355)
    R=np.sqrt(355+np.cosh(2*n*b).sum())*UP
    return np.array([H[0],R*iw*U0,iw*H[1],R*ss,R*st,
                     min(R*tt,iw**2*(H[2]+u*R*U0)),R*iw**2*U0,iw**2*H[1]])*UP



def measured_force(tape,a,b):
    # Use the actual F-F_b negative tape wherever present, with its real
    # original residual. The two R614 positive bounds cover up to the roots.
    left,right,upper=tape
    ts=sorted(set([a,b]+[q for q in (left[0],right[-1],TURN_S,TURN_N) if a<q<b]))
    integral=0.;peak=0.;uncovered=0.
    for c,d in zip(ts,ts[1:]):
        choices=[]
        if d<=TURN_S:choices.append((.000278768*(d-c),.000278768))
        if c>=TURN_N:choices.append((.000159048*(d-c),.000159048))
        if left[0]<=c and d<=right[-1]:
            j=max(0,bisect.bisect_right(left,c)-1);k=bisect.bisect_left(left,d)
            delta=np.maximum(0.,np.minimum(d,right[j:k])-np.maximum(c,left[j:k]))
            if len(delta)==0 or abs(delta.sum()-(d-c))>1e-12:
                raise ValueError(('negative density clock',a,b,c,d))
            u=upper[j:k]+1.885e-9
            choices.append(((delta@u)*UP,float(u[delta>0].max())*UP))
        if not choices:
            # R608's global real determinant expansion: |C_b|<12.251,
            # |X_b|<8.206, |M_b|<1.475, |K_b|<10 and |delta K|<1e-7.
            choices.append((.127*(d-c),.127));uncovered+=d-c
        integral+=min(v[0] for v in choices)
        peak=max(peak,min(v[1] for v in choices))
    return integral*UP,peak*UP,uncovered


def add_shell(H,left,right,G):
    if not G['shell']:return H,left,right
    # Degree at most nine in physical angle. Keep this explicit finite
    # input on both the solution and the forcing side of the equation.
    d=STEP_XI*LAMBDA**2
    H=H.copy();left=left.copy();right=right.copy()
    for k,b in enumerate((0.,.0009,.00225,.005)):
        inc=d*np.array([2.32,.789,3.132])*np.exp(9*b)*UP
        H[k]+=inc;left[k]+=inc;right[k]+=inc
    return H*UP,left*UP,right*UP


def flux_recover(B,G,C,measured,h,H,lprice,rprice,split=None,carried=None,return_terms=False):
    n=N
    w,iw,u,K,J,W=[G[k] for k in ('w','iw','u','K','J','W')]
    amin=G['amin'];inv=UP/amin;E=G['E']*UP
    intF,pkF,_=measured
    chi=int(G['chi'])
    xcorr=chi*J*pkF/.242
    D=(G['D0']+xcorr)*UP
    V=w*w*J*(2*K+3*pkF/W)*UP
    da=(C[0,0]+G['dA'])*UP;de=(C[1,0]+G['dE'])*UP
    dd=(C[2,0]+G['dD']+xcorr)*UP
    g=STEP_ETA*G['g']+STEP_XI*LAMBDA**2*G['shell']
    gp=STEP_ETA*24.2*G['active']+STEP_XI*LAMBDA*G['shell']
    gpp=STEP_ETA*2502*w*w*G['active']+STEP_XI*G['shell']
    # The total scalar includes the held shell. All remaining direct metric
    # terms coincide with the pure radial column in the R608 identity.
    fp=gp/np.sqrt(W)*UP
    gpWide=gp/np.sqrt(.612)*UP
    X=B['X']+.010301;M=B['M']+.00001801;Cabs=B['C']+.00001001
    pure=gp*J*w*(1.54*Cabs+.72*M)+2*g*w*w*J*(X+Cabs+2*K*2.23)
    metric_force=(g*(1+6*2.23/W)+chi*(2*g*(1+1/.242)+gp*iw*1.54/.242))*UP
    fscale=w*w*J*(1+metric_force)*UP
    # Reanchoring does not change the physical frozen column at the base.
    # R562 and the R596 frozen-profile consumer give |b_b| <= 2 w_b^2 J_b.
    frozen=STEP_KAPPA*min(66.,2*B['w']**2*B['J']*UP)
    fixed=(pure+frozen)*UP
    intV=(fscale*intF+h*fixed)*UP;pkV=(fscale*pkF+fixed)*UP
    ft=(gpp/np.sqrt(W)+.5*gp*J*2*w*(1.54*X+.72*M))*UP
    H0,H1,H2=H[0];H3=n*H2
    e0,e1,e2=C[1,1:];d0,d1,d2=C[2,1:]
    invratio=max(amin/G['Amax'],1-2*da*inv)/UP
    absorb=.5*h*n*de*inv*UP
    if split is not None:
        ss_direct,rem_f,qtime,cap_l2=split
        # Integral over every subinterval: integrate the finite known q_tt
        # against A=-CJ once, retaining the endpoint terms at both ends.
        wt=2*w*(1.54*X+.72*M)*UP
        mt=1.475/(.0219184/3)+.0000181/.005
        ct=mt+u*(X+Cabs)+K*w*1.54
        At=J*ct+1.5*G['Amax']*wt/W
        signed=2*G['Amax']*qtime+h*((At+u*G['Amax'])*qtime+w*w*J*rem_f+fixed)
        intV=min(intV,UP*(signed+w*w*J*metric_force*intF))
    if invratio<=0:raise ValueError('incomplete positive radial matrix')
    r0=min(n*D*H1,d0*H2+d1*H1+n*dd*H1)+V*H0
    g0=(fp+E*H1+e0*H1+e1*H0)*UP
    main=((lprice[0]+rprice[0])/h+inv*(2*g0+intV+.5*h*r0))*UP
    energy=(1.07889e-8+np.sqrt(h)*STEP_XI*2.4*LAMBDA*G['shell'])*UP
    U0=(main+inv*n*de*np.sqrt(h/3)*energy)/invratio*UP
    if invratio>absorb:U0=min(U0,main/(invratio-absorb)*UP)
    a1=(C[0,2]+2*n*da)*UP
    g10=(min(n*fp,200*gpWide)+E*H2+(e1+2*n*de)*H1
         +e0*H2+2*e1*H1+e2*H0)*UP
    g1=g10+a1*U0
    r1=min(n*n*D*H1,d0*H3+2*d1*H2+d2*H1+n*n*dd*H1)
    r10=(r1+n*V*H0)*UP
    r1=r10+n*n*de*U0
    U1=((lprice[1]+rprice[1])/h+inv*(2*g1+n*intV+.5*h*r1))/invratio*UP
    if return_terms:
        return dict(U0=U0,U1=U1,de=de,H0=H0,g0=g0,g10=g10,a1=a1,
                    r0=r0,r10=r10,iv=intV,A=G['Amax'],amin=amin,h=h)
    if carried is not None:
        U0=min(U0,carried[0]);U1=min(U1,carried[1])
    st=iw*iw*(U1+u*H1)*UP;tt=iw*iw*(H2+u*U0)*UP
    other=2*E*st+G['D0']*tt+J*(2*K+3*pkF/W)*(1.54*iw*U0+.72*iw*H1+H0)
    other+=iw*iw*ft+n*xcorr*iw*iw*H1
    ss=inv*(other+iw*iw*pkV)*UP
    return np.array([U0,U1,ss,st,tt]),np.array([invratio,absorb]),np.array([other,pure,metric_force,frozen])


def held_jets(b,G,amplitude=STEP_XI):
    if not G['shell']:return np.zeros(8)
    w=G['w'];iw=G['iw'];u=G['u']
    shape=np.array([2.32,.789,3.132])*np.exp(9*b)*amplitude*UP
    d=shape*LAMBDA**2;dt=shape*LAMBDA
    return UP*np.array([d[0],iw*dt[0],iw*d[1],iw**2*(shape[0]+u*dt[0]),
                        iw**2*(dt[1]+u*d[1]),iw**2*(d[2]+u*dt[0]),iw**2*dt[0],iw**2*d[1]])


def split_narrow_hessian(B,G,q):
    # q is the six-slot bound of the *finite scalar* q=t-s+xi*d*A3,
    # normalized in g_b on the real angular circle. The caller adds the true
    # nonfinite polar tail on the two cut platforms. The irregular
    # narrow Hessian enters the direct term; all other jets are tiny.
    v,p,a,ss,st,tt=q
    ds,du,iw,u,K,J,W=[G[k] for k in ('ds','du','iw','u','K','J','W')]
    gscale=1+ds
    # w_b^2/w_A^2 -1 and u_A-u_b; all w^{-1} bounds here apply to both.
    iw=max(iw,B['iw'])*UP
    dx=ds*(B['X']+1)+gscale*du*iw*1.54
    qc=gscale*tt+gscale*du*iw*p
    qm=gscale*st+gscale*du*iw*a
    dc=ds*(B['C']+1)+gscale*du*iw*1.54+qc
    dm=ds*B['M']+gscale*du*iw*.72+qm
    # Positive form in the definition W=2v-|grad_g v|^2.
    dw=2*v+ds*(1.54**2+.72**2)+gscale*((2*1.54+p)*p+(2*.72+a)*a)
    dk=ds*B['K']+gscale*(2502*REF_ETA*G['active']+REF_XI*iw**2*G['shell'])
    C=B['C']+dc
    # F_A = C_A H_A,ss(q) + remainder. The inverse of P(A multiplication)
    # times P(J_A C_A H_A,ss(q)) equals minus the finite angular polynomial.
    f_rem=(1.885e-9+C*dx+B['X']*dc+(2*B['M']+dm)*dm+
           K*dw+dk*W0)*UP
    hss=(gscale*ss+gscale*du*iw*p)*UP
    return hss,f_rem,B['w']*p*UP


def inventory(root,notes,bank):
    a=single(root,'candidate-slot-comparison.npz')
    b=single(root,'jet-allowance.json')
    if hashlib.sha256(a.read_bytes()).hexdigest()!='6aaa234a831c20fa327dfacb99c3ddb9dc194c4b10890e8b663fbf1d56f7c2f6':raise ValueError('different R608 field')
    if hashlib.sha256(b.read_bytes()).hexdigest()!='753a7cefa312b5a658b050c5b5f5a9b31d29e5200eee9b96499c19e598f647fd':raise ValueError('different directional geometry')
    with np.load(a,allow_pickle=False) as f:nodes=f['nodes'];ratio=f['ratio']
    budget=np.array(load_json(b))
    if ratio.shape!=(4119,6) or budget.shape!=(582,10) or np.min(ratio)<0:raise ValueError('physical field coverage')
    mid=load_json(notes/'2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json')
    outer=load_json(notes/'2026-12-07-e68bc6c3-R539-outer-polar-coefficient-receipt.json')['rows']
    groups=np.array(mid['groups']);rows=np.array(mid['upper'])
    caps=load_json(single(root,'extended-cuts.json'))
    if caps['weight']!=1.04 or caps['width']!=2.**-16:raise ValueError('different polar corrections')
    tape=single(root,'negative-gauss-time-budgets.npz')
    if hashlib.sha256(tape.read_bytes()).hexdigest()!='2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a':
        raise ValueError('different actual negative Gauss density')
    with np.load(tape,allow_pickle=False) as f:
        if f['width_X'][0]!=0:raise ValueError('physical real strip absent')
        force=(f['left'],f['right'],f['upper'][0])
        if not np.array_equal(force[0][1:],force[1][:-1]):raise ValueError('gap in Gauss density')
    items=[]
    for i,(l,r) in enumerate(zip(nodes[:-1],nodes[1:])):
        bb=baseline(rows,groups,outer,l,r,nodes[-1])
        g=physical_limits(bb,l,r)
        g['chi']=intersects(l,r,CUTOFF)
        candidates=budget[(budget[:,0]<r)&(budget[:,1]>l)]
        breaks=np.unique(np.clip(np.r_[l,r,candidates[:,0],candidates[:,1]],l,r))
        jet=np.zeros(6)
        for c,d in zip(breaks[:-1],breaks[1:]):
            rr=candidates[(candidates[:,0]<=c)&(candidates[:,1]>=d)]
            if not len(rr):raise ValueError(('uncovered candidate field',i,c,d))
            jet=np.maximum(jet,rr[:,2:8].min(axis=0)*ratio[i]*UP+1e-140)
        measured=measured_force(force,l,r)
        # The cap correction is confined to the original two short platforms.
        cap=l<nodes[0]+2.**-16 or r>nodes[-1]-2.**-16
        # The R608 ratio is t-s+L only. Add the actual baseline held field
        # once before taking a real finite Hessian cancellation.
        basegeom=dict(g);basegeom['iw']=max(g['iw'],bb['iw']);basegeom['u']=max(g['u'],bb['u'])
        with_shell=jet+held_jets(0.,basegeom,REF_XI)[:6]
        direct,rf,qt=split_narrow_hessian(bb,g,with_shell)
        tail=0.
        if cap:
            side=int(r>nodes[-1]-2.**-16)
            strip=caps['fields'][side]['strip']
            m=(1+g['ds'])*(strip[3]+g['du']*basegeom['iw']*strip[1])*UP
            fall=np.exp(-355*.015)*UP
            direct+=2*m*fall/(1-np.exp(-.015))*UP
            tail=np.sqrt(2)*m*fall*UP
        split=[direct*UP,rf,qt,tail]
        items.append({'B':bb,'G':g,'F':measured,'C':original_multipliers(bank,l,r).tolist(),
                      'split':split,'jets':jet.tolist()})
    return nodes,items


def transport_pressure(nodes,items,angles,l2,ends,caps):
    """Carry the signed pressure in both directions with a reset at every face."""
    n=N
    terms=[];edge_norm=np.zeros((4119,2));old=np.zeros((4119,2))
    for i,t in enumerate(items):
        h=nodes[i+1]-nodes[i]
        H,le,ri=add_shell(np.minimum(angles[i],l2[i]),ends[i],ends[i+1],t['G'])
        b=flux_recover(t['B'],t['G'],np.array(t['C']),t['F'],h,H,le[0],ri[0],t['split'],return_terms=True)
        terms.append(b);old[i]=[b['U0'],b['U1']]
        edge_norm[i]=[le[0,0],ri[0,0]]
    for k,direction in enumerate((1,-1)):
        i=0 if k==0 else 4118
        b=terms[i]
        # Upper cut normalizers, from the actual R597 w,rho,|d| intervals.
        De=(.000712,.000128)[k]
        u=De*caps[k]['slope']*UP;v=De*caps[k]['angularSlope']*UP
        r=(b['A']*u+b['g0'])*UP
        z=(b['A']*v+b['a1']*u+b['g10'])*UP
        for i in range(i,4119 if direction==1 else -1,direction):
            b=terms[i];h=b['h'];de=b['de'];amin=b['amin']
            R0=r+h*b['r0']+b['iv']
            # First use an already valid in-cell bound, then absorb the
            # pressure's angular commutator whenever its denominator is positive.
            old_u,old_v=old[i]
            u=min(old_u,(R0+b['g0']+h*n*de*old_u)*UP/amin)
            denom=amin-h*n*de*UP
            if denom>0:u=min(u,(R0+b['g0'])*UP/denom)
            rr=(R0+h*n*de*u)*UP
            zz=(z+h*(b['r10']+n*n*de*u)+n*b['iv'])*UP
            v=min(old_v,(zz+b['g10']+b['a1']*u)*UP/amin)
            old[i]=[u,v]
            # The angular pressure itself is continuous before the change of
            # frozen reference. Never propagate a ratio of radial ellipticities.
            r=min(rr,(b['A']*u+b['g0'])*UP)
            z=min(zz,(b['A']*v+b['g10']+b['a1']*u)*UP)
            j=i+direction
            if 0<=j<4119:
                e=1 if direction==1 else 0
                same=min(edge_norm[i,e],edge_norm[j,1-e])
                change=n*(de+terms[j]['de'])*same*UP
                r=(r+change)*UP;z=(z+n*change)*UP
    return old


def evaluate(nodes,items,angle,angle_l2,ends,out,cap_data=None):
    if angle.shape!=(4119,4,3) or angle_l2.shape!=angle.shape or ends.shape!=(4120,4,3):
        raise ValueError('incomplete angular or endpoint norms')
    if np.any(ends<0) or np.any(~np.isfinite(ends)):raise ValueError('unpriced endpoint')
    fields=np.zeros((4119,4,8));total=fields.copy()
    diagnostics=[]
    carried=transport_pressure(nodes,items,angle,angle_l2,ends,cap_data) if cap_data is not None else None
    for i,t in enumerate(items):
        b,g=t['B'],t['G'];co=np.array(t['C'])
        h=nodes[i+1]-nodes[i]
        H,le,ri=add_shell(np.minimum(angle[i],angle_l2[i]),ends[i],ends[i+1],g)
        sup,_,_=add_shell(angle[i],ends[i],ends[i+1],g)
        rad,test,extra=flux_recover(b,g,co,t['F'],h,H,le[0],ri[0],t['split'],
                                    carried=None if carried is None else carried[i])
        U0,U1,ss,st,tt=rad
        other,fixed,amp,aux=extra
        hsrest=None
        if t['split'] is not None:
            direct,rr,qtime,tail=t['split']
            w,iw,J=g['w'],g['iw'],g['J']
            # Only the unit Gauss source cancels; the F-dependent parameter
            # columns are all still charged at the full known peak.
            pk=t['F'][1]
            budget=UP*(J*rr+(fixed+aux)*iw**2+J*amp*pk+g['Amax']*tail)
            hsrest=UP*(other+budget)/g['amin']
        for j,width in enumerate((0.,.0009,.00225,.005)):
            slots=eight_from_riesz(U0,U1,ss,st,tt,sup[j],width,g['w'],g['iw'],g['u'])
            if hsrest is not None:
                n=3*np.arange(1,355);kernel=UP*np.sqrt(355+np.cosh(2*n*width).sum())
                slots[3]=min(slots[3],UP*(np.exp(N*width)*direct+kernel*hsrest))
            total[i,j]=slots
            fields[i,j]=UP*(slots+held_jets(width,g))
        diagnostics.append([*rad,*test,t['F'][0],t['F'][1],t['F'][2]])
    if not np.isfinite(fields).all():raise ValueError('nonfinite continuous physical budget')
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/'physical-radial-recovery.npz',nodes=nodes,scalars=fields,
                        totalWithHeldShell=total,flux=np.array(diagnostics))
    cap_prices=[]
    j=np.arange(355);n=3*j;m=np.where(j,.5,1.);rho=1.01**j
    for side,(i,k) in enumerate(((0,0),(4118,4119))):
        den=((.0183156,.0097332)[side]**2)*(.99798,.63428)[side]*2.09
        H=ends[k];u0,u1=diagnostics[i][:2]
        a=[]
        for strip,l in enumerate((0.,.0009,.00225,.005)):
            fac=np.sum(rho[1:]**2*(1+1.003/n[1:])**2/(m[1:]*np.cosh(2*n[1:]*l)))
            a.append(np.sqrt(fac)*H[strip,2])
        slopes=[]
        for lam in [0.]+[2.**(-i) for i in range(49)]:
            slopes.append(np.sqrt((u0*u0+lam*u1*u1)*np.sum(rho**2/(m*(1+lam*n*n)))))
        cap_prices.append((UP*np.array([min(a)/den,H[0,0]/2.09**2,min(slopes)/den,
                                        STEP_ETA*1.236*side])).tolist())
    stats={'whole':fields.max(axis=0).tolist(),'argmax':fields.argmax(axis=0).tolist(),'cutNormSlots':cap_prices}
    (out/'radial-recovery-maximum.json').write_text(json.dumps(stats)+'\n')
    print('PHYSICAL_RADIAL_RECOVERY',json.dumps(stats),flush=True)


def unconditioned_traces(nodes):
    # The free-end scalar H1 trace followed by Parseval. The endpoint kernels
    # give the maximum on each radial cell, since the diagonal kernel is convex.
    energy=1.07889e-8
    n=3*np.arange(355);m=np.where(n,.5,1.);k=np.sqrt(1+n*n)
    H=nodes[-1]-nodes[0]
    t=(nodes-nodes[0])[:,None]
    kernel=UP*(1+np.exp(-2*t*k))*(1+np.exp(-2*(H-t)*k))/(2*k*(-np.expm1(-2*H*k)))
    ends=[];norm=[]
    for b in (0.,.0009,.00225,.005):
        cp=np.cosh(n*b);wc=np.cosh(2*n*b)
        ends.append(np.stack([UP*energy*np.sqrt((kernel*((cp*n**d)**2/m)).sum(axis=1)) for d in range(3)],axis=1))
        norm.append(np.stack([UP*energy*np.sqrt((kernel*(wc*n**(2*d))).max(axis=1)) for d in range(3)],axis=1))
    ends=np.stack(ends,axis=1);norm=np.stack(norm,axis=1)
    cell=np.maximum(ends[:-1],ends[1:]);l2=np.maximum(norm[:-1],norm[1:])
    # Both constants are strictly inside the actual negative interval.
    ncell=(nodes[:-1]>=4.67142)&(nodes[1:]<=6.23092)
    nnode=(nodes>=4.67142)&(nodes<=6.23092)
    published=np.array([[1.301199e-8,3.725766e-6,.002802368],
                        [1.350675e-8,4.654342e-6,.003723260],
                        [1.881020e-8,1.204289e-5,.01087149],
                        [1.644090e-7,.000156840,.15336342]])*UP
    cell[ncell]=np.minimum(cell[ncell],published)
    l2[ncell]=np.minimum(l2[ncell],published)
    ends[nnode]=np.minimum(ends[nnode],published)
    return cell,l2,ends


def main():
    import argparse,gzip
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['coefficients','complete'])
    for s in ('root','notes','out'):p.add_argument(s,type=Path)
    o=p.parse_args();o.out.mkdir(exist_ok=True,parents=True)
    if o.mode=='coefficients':
        br=single(o.root,'ritz-clock.json').parent
        bank=Bank([br/f'material-eight-shard-{i}-47927124421/rows.bin' for i in range(24)],
                  br/'ritz-clock.json',br/'directional-head.json')
        nodes,items=inventory(o.root,o.notes,bank)
        record=json.dumps({'nodes':nodes.tolist(),'rows':items},default=lambda x:x.item(),
                          separators=(',',':'),allow_nan=False).encode()
        packed=gzip.compress(record,compresslevel=6,mtime=0)
        (o.out/'full-material-coefficient-budgets.json.gz').write_bytes(packed)
        print('PHYSICAL_MATERIAL_BOUNDS',len(items),hashlib.sha256(packed).hexdigest(),flush=True)
        cell,norm,ends=unconditioned_traces(nodes)
    else:
        record=json.loads(gzip.decompress(single(o.root,'full-material-coefficient-budgets.json.gz').read_bytes()))
        nodes=np.array(record['nodes']);items=record['rows']
        clock=np.load(single(o.root,'material-nodes.npy'),allow_pickle=False)
        if not np.array_equal(nodes,clock):raise ValueError('different observation mesh')
        cell=np.load(single(o.root,'continuous-prices.npy'),allow_pickle=False)
        norm=np.load(single(o.root,'continuous-angular-l2.npy'),allow_pickle=False)
        ends=np.load(single(o.root,'certified-node-prices.npy'),allow_pickle=False)
        a,l,e=unconditioned_traces(nodes)
        cell=np.minimum(cell,a);norm=np.minimum(norm,l);ends=np.minimum(ends,e)
    evaluate(nodes,items,cell,norm,ends,o.out)

if __name__=='__main__':main()
