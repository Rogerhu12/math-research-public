"""Vary the actual trace-upgraded spatial bridge by normal speed and curve curvature.

The two independent geometric equations do not require a material relabelling.
Each candidate's optional angular chart is a single C2 radial spline/Fourier
function with a positive angular Jacobian and with both end two-jets clamped.
"""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import coo_matrix, diags, vstack
from scipy.sparse.linalg import lsmr

import r938_fit_a_complete_wide_sphere_with_the_full_positive_disk_clamped_at_its_physical_rim as hard
import r938_the_velocity_and_curvature_of_a_complete_physical_latitude_in_equal_arclength as geom

old=hard.previous
dot=geom.dot
ORD=hard.ORDERS


class Radial:
    def __init__(self,knots):
        data=np.asarray(knots,dtype=float)
        if np.any(np.diff(data)<=0):raise ValueError('Repeated or decreasing physical knot')
        self.left,self.right=data[0],data[-1]
        full=np.r_[[self.left]*3,data,[self.right]*3]
        nk=len(full)-4
        # Removing three controls on each side gives zero value and two derivatives.
        self.spline=BSpline(full,np.eye(nk)[:,3:-3],3,extrapolate=False)
        self.n=nk-6

    def at(self,t):
        t=np.asarray(t);keep=(t>self.left)&(t<self.right)
        out=np.zeros((3,len(t),self.n))
        for i in range(3):out[i,keep]=self.spline(t[keep],nu=i)
        return out


def angle_modes(u,cfg):
    r=np.stack((np.cos(u),np.sin(u),0*u),axis=-1)
    l=np.stack((-np.sin(u),np.cos(u),0*u),axis=-1)
    z=np.zeros_like(r);z[:,2]=1.
    even=[];odd=[]
    for k in cfg['spatial_frequencies']:
        co=np.cos(k*u);si=np.sin(k*u)
        even.append((co,-k*si,-k*k*co))
        if k:odd.append((si,k*co,-k*k*si))
    q=np.cos(2*u);q1=-2*np.sin(2*u);q2=-4*q
    for phase,scale in cfg['angular_peaks']:
        d=(q-np.cos(2*phase))/scale
        g=np.exp(-d*d/2);gq=-d*g/scale;gu=gq*q1
        guu=(d*d-1)*g*q1**2/scale**2+gq*q2
        even.append((g,gu,guu))
        odd.append((g*np.sin(2*u),gu*np.sin(2*u)+2*g*np.cos(2*u),
                    (guu-4*g)*np.sin(2*u)+4*gu*np.cos(2*u)))
    ans=[]
    for vec,scales in (((r,l,-r),even),((l,-r,-l),odd),((z,0*z,0*z),even)):
        for a,b,c in scales:
            ans.append([vec[0]*a[:,None],vec[1]*a[:,None]+vec[0]*b[:,None],
                        vec[2]*a[:,None]+2*vec[1]*b[:,None]+vec[0]*c[:,None]])
    return np.asarray(ans).transpose(1,0,2,3)


class Shape:
    """One ball automorphism per material point, composed after prior accepted steps."""
    def __init__(self,cfg):
        self.knots=Radial(cfg['spatial_knots'])
        self.L=float(Fraction(cfg['D_upper_exact'])/2)
        if Fraction.from_float(self.L)!=Fraction(cfg['D_upper_exact'])/2:raise ValueError('Inexact inherited ball')
        self.bound=cfg['coefficient_limit']
        self.nm=angle_modes(np.array([0.]),cfg).shape[1];self.nr=self.knots.n
        if self.bound*self.nm>=.75:raise ValueError('Missing global ball displacement reserve')
        self.cfg=cfg


class Grid:
    def __init__(self,t,u,jets,b):
        self.t,self.u,self.jets,self.b=t,u,jets,b
        self.radial=b.knots.at(t);self.mode=angle_modes(u,b.cfg)
        self.p=np.linalg.norm(jets[2],axis=-1).mean(axis=1)
        self.x=[x/b.L for x in jets];self.sxx=hard.multiply(self.x,self.x,True)
    def moved(self,c):
        # This is the same rational map on every evaluation lattice.
        return hard.Position.jets(self,c)


class Chart:
    def __init__(self,cfg):
        self.b=Radial(cfg['clock_knots']);self.k=np.array(cfg['clock_frequencies'])
        self.penalty=cfg['clock_smooth'];self.rate=cfg['clock_rate_weight']
    def fit(self,groups):
        # Each physical time contributes once; the densest available full circle
        # supplies its Fourier moments. The resulting chart is then fixed for all grids.
        records={}
        for t,u,jets in groups:
            use=(t>self.b.left)&(t<self.b.right)
            if not use.any():continue
            j=[a[use] for a in jets];q=geom.geometry(j);h=q['h'];w=q['w'];p=h.mean(1)
            cs=np.cos(u[:,None]*self.k);sn=np.sin(u[:,None]*self.k)
            pos=2*(h@cs)/(len(u)*p[:,None]*self.k)
            vel=2*(w@sn)/(len(u)*p[:,None])
            for ti,a,b in zip(t[use],pos,vel,strict=True):
                if ti not in records or len(u)>records[ti][0]:records[ti]=(len(u),a,b)
        ts=np.array(sorted(records));a=np.array([records[t][1] for t in ts]);v=np.array([records[t][2] for t in ts])
        b0,b1,b2=self.b.at(ts)
        d=np.sqrt(np.maximum(1e-10,np.gradient(ts)))[:,None]
        # Evaluate the global derivative bound from convex B-spline coefficients.
        A=np.vstack((d*b0,self.rate*d*b1,self.penalty*d*b2,1e-7*np.eye(self.b.n)))
        rhs=np.vstack((d*a,self.rate*d*v,np.zeros((len(ts)+self.b.n,len(self.k)))))
        coeff=np.linalg.lstsq(A,rhs,rcond=1e-12)[0]
        raw=float(np.max(abs(coeff)@self.k));coeff*=min(1.,.85/max(raw,1e-15))
        return coeff,dict(stations=len(ts),raw_derivative_bound=raw,cert_formula_bound=float(np.max(abs(coeff)@self.k)))
    def angles(self,t,u,c):
        B=self.b.at(t);phase=u[:,None]*self.k
        cs=np.cos(phase);si=np.sin(phase)
        tr=[si,(self.k*cs),(-self.k**2*si)]
        out=[(B[i]@c)@tr[j].T for i,j in ORD]
        out[0]+=u;out[2]+=1.
        return out


def assemble(held,ids,b):
    work=[]
    for j,ix in enumerate(ids):
        if not len(ix):continue
        t,u,J=held[j]
        candidates=[v for v in range(1,15) if len(u)%v==0 and len(u)//v>=b.cfg['working_angles']]
        step=max(candidates or [1]);sel=slice(None,None,step)
        work.append(Grid(t[ix],u[sel],[a[ix,sel] for a in J],b))
    return work


def work_indices(held,b):
    cfg=b.cfg;available={}
    for j,(t,u,_) in enumerate(held):
        for i,ti in enumerate(t):
            if b.knots.left<ti<b.knots.right and (ti not in available or len(u)>available[ti][0]):
                available[ti]=(len(u),j,i)
    all_t=np.array(sorted(available))
    want=np.r_[np.linspace(b.knots.left,b.knots.right,cfg['working_stations']),cfg['focus_stations'],
               cfg['spatial_knots'],(np.array(cfg['spatial_knots'][1:])+np.array(cfg['spatial_knots'][:-1]))/2]
    keep=np.unique([all_t[np.argmin(abs(all_t-t))] for t in want])
    rows=[[] for _ in held]
    for ti in keep:
        _,j,i=available[ti];rows[j].append(i)
    return [np.array(sorted(row),dtype=int) for row in rows]


def sector(g):
    """Coordinates, both generalized principal rays, and active signed flow."""
    J=g.jets;X,T,U,TT,TU,UU=J
    q=geom.geometry(J);G=np.empty(T.shape[:-1]+(2,2))
    G[...,0,0]=dot(T,T);G[...,0,1]=G[...,1,0]=dot(T,U);G[...,1,1]=dot(U,U)
    N=np.cross(U,T);area=np.linalg.norm(N,axis=-1)
    if area.min()<=1e-10:raise ValueError('Irregular working chart')
    N/=area[...,None]
    B=np.empty_like(G);B[...,0,0]=dot(N,TT);B[...,0,1]=B[...,1,0]=dot(N,TU);B[...,1,1]=dot(N,UU)
    W=np.linalg.inv(np.linalg.cholesky(G));kap,v=np.linalg.eigh(W@B@W.swapaxes(-2,-1))
    rays=W.swapaxes(-2,-1)@v
    ray=[(rays[...,0,i],rays[...,1,i]) for i in range(2)]
    flow=dot((X-hard.R*N)*hard.AXIS,N)
    S,b=q['S'],q['b'];k=np.linalg.norm(q['C'],axis=-1);sbar=np.mean(S,axis=1,keepdims=True)
    dbar=np.sqrt(sbar);p=q['h'].mean(1,keepdims=True)
    # S,b must each be constant on a complete latitude. The b residual is
    # expressed in the same units as the angular circulation of w/sqrt(S).
    speed=(S-sbar)/sbar;pair=(b-b.mean(1,keepdims=True))*p/dbar
    radk=np.maximum(0.,hard.R*np.abs(kap)-1.)
    focus=np.exp(-((g.t-1.475055)/.075)**2)[:,None]
    raw=[speed,pair,radk[...,0],radk[...,1],np.maximum(0.,(.035-flow)/.16)]
    # Physical peak near the rim has high mixed curvature; spread the spin
    # over the circle as well as paying the order-two inequality itself.
    # Pairwise curvature spread residual is active strictly before its design bound.
    im=k.argmax(1);il=k.argmin(1);rr=np.arange(len(k))
    spread=np.maximum(0.,(k[rr,im]**2-k[rr,il]**2)*(hard.R**2)-.96)
    scales=[1.4, .32+1.8*focus, 2.7,2.7,1.]
    weights=np.stack([np.broadcast_to(a,S.shape)*(1+np.minimum(4.,abs(x)*3.)) for a,x in zip(scales,raw,strict=True)])
    norm=1/np.sqrt(len(S)*S.shape[1]);weights*=norm
    val=np.r_[(weights*np.stack(raw)).ravel(),(1.35*np.sqrt(1+focus[:,0])*spread/np.sqrt(len(k))).ravel()]
    return dict(j=J,q=q,kap=kap,ray=ray,N=N,area=area,flow=flow,k=k,im=im,il=il,spread=spread,
                sbar=sbar,p=p,dbar=dbar,w=weights,sw=1.35*np.sqrt(1+focus[:,0])/np.sqrt(len(k)),val=val)


def column(s,sel,dJ):
    # Every input row in this radial support retains the entire chosen circle.
    J=[x[sel] for x in s['j']];X,T,U,TT,TU,UU=J
    q={k:x[sel] for k,x in s['q'].items()}
    dX,dT,dU,dTT,dTU,dUU=dJ
    S,b=q['S'],q['b'];ds,db=geom.differential(q,dJ)
    k=s['k'][sel];sbar=s['sbar'][sel];p=s['p'][sel];dbar=s['dbar'][sel]
    dsbar=ds.mean(1,keepdims=True);dh=dot(q['e'],dU);dp=dh.mean(1,keepdims=True)
    r1=(ds-S*dsbar/sbar)/sbar
    r2=(db-db.mean(1,keepdims=True))*p/dbar+(b-b.mean(1,keepdims=True))*(dp/dbar-p*dsbar/(2*dbar**3))
    N=s['N'][sel];cr=np.cross(dU,T)+np.cross(U,dT)
    dN=(cr-N*dot(N,cr)[...,None])/s['area'][sel][...,None]
    vals=[r1,r2]
    for i,(aa,bb) in enumerate(s['ray']):
        a=aa[sel][...,None];b1=bb[sel][...,None];v=a*T+b1*U;dv=a*dT+b1*dU
        zac=a*a*TT+2*a*b1*TU+b1*b1*UU;dz=a*a*dTT+2*a*b1*dTU+b1*b1*dUU
        kap=s['kap'][sel,:,i];dk=dot(dN,zac)+dot(N,dz)-2*kap*dot(v,dv)
        vals.append(np.where(abs(kap)*hard.R>1,hard.R*np.sign(kap)*dk,0.))
    df=dot(dX*hard.AXIS,N)+dot((X-2*hard.R*N)*hard.AXIS,dN)
    vals.append(np.where(s['flow'][sel]<.035,-df/.16,0.))
    e=q['e'];h=q['h'];acc=q['acc'];C=q['C']
    de=(dU-e*dh[...,None])/h[...,None]
    # 2*C·delta C is valid even at an inflection.
    dk2=2*(dot(C,dUU)-acc*dot(C,de))/h**2-4*k*k*dh/h
    rr=np.arange(len(k));dfloor=(dk2[rr,s['im'][sel]]-dk2[rr,s['il'][sel]])*hard.R**2
    return s['w'][:,sel]*np.stack(vals),s['sw'][sel]*np.where(s['spread'][sel]>0,dfloor,0.)


def assemble_system(work):
    res=[];r0=0
    rows=[];cols=[];values=[]
    for g in work:
        s=sector(g);nt,nu=g.t.size,g.u.size;res.append(s['val'])
        for i in range(g.b.nr):
            sel=np.flatnonzero(np.any(g.radial[:,:,i]!=0,axis=0))
            if not len(sel):continue
            shape5=(5,nt,nu)
            rid=(r0+np.arange(5*nt*nu).reshape(shape5)[:,sel]).ravel()
            ii=np.r_[rid,r0+5*nt*nu+sel]
            x=[a[sel] for a in g.x];scale=hard.constant([a[sel] for a in g.sxx],1.)
            for m in range(g.b.nm):
                A=[g.radial[it,sel,i,None,None]*g.mode[ju,m,None,:,:] for it,ju in ORD]
                xa=hard.multiply(x,A,True)
                dJ=[g.b.L*(a-2*b) for a,b in zip(hard.multiply(scale,A),hard.multiply(x,xa),strict=True)]
                z,zz=column(s,sel,dJ);y=np.r_[z.ravel(),zz];keep=np.flatnonzero(abs(y)>1e-15)
                if len(keep):
                    rows.append(ii[keep]);cols.append(np.full(len(keep),i*g.b.nm+m,dtype=np.int32));values.append(y[keep])
        r0+=len(s['val'])
    n=work[0].b.nr*work[0].b.nm
    M=coo_matrix((np.concatenate(values),(np.concatenate(rows),np.concatenate(cols))),shape=(r0,n)).tocsr()
    return M,np.concatenate(res)


def check_linear_action(work,M):
    n=M.shape[1];ids=np.arange(n);v=np.cos((ids+.4)*.711)*np.sin((ids+1.)*.109)/np.sqrt(n)
    expected=M@v
    def frozen(g,anchor,step):
        w=Grid(g.t,g.u,g.moved(step*v),g.b)
        q=sector(w);S=q['q']['S'];b=q['q']['b'];k=q['k'];r=np.arange(len(k))
        vals=[(S-q['sbar'])/q['sbar'],(b-b.mean(1,keepdims=True))*q['p']/q['dbar'],
              np.maximum(0.,hard.R*abs(q['kap'][...,0])-1),np.maximum(0.,hard.R*abs(q['kap'][...,1])-1),
              np.maximum(0.,(.035-q['flow'])/.16)]
        spread=np.maximum(0.,(k[r,anchor['im']]**2-k[r,anchor['il']]**2)*hard.R**2-.96)
        return np.r_[(anchor['w']*np.stack(vals)).ravel(),anchor['sw']*spread]
    anchors=[sector(g) for g in work];stats=[]
    for h in (1e-6,3e-7):
        obs=np.concatenate([(frozen(g,a,h)-frozen(g,a,-h))/(2*h) for g,a in zip(work,anchors,strict=True)])
        delta=obs-expected;i=int(np.argmax(abs(delta)))
        stats.append(dict(h=h,relative_l2=float(np.linalg.norm(delta)/max(1e-20,np.linalg.norm(expected))),
                          max_absolute=float(abs(delta[i])),index=i,observed=float(obs[i]),predicted=float(expected[i])))
    return stats


def evaluate(groups,clock,c,protected,pole,save_as=None):
    common=[protected['common'],None];phase=[protected['phase'],None]
    k=[max(protected['k'],float(max(abs(pole)))),None];flow=[.23*(1.41-hard.R),None]
    D=[protected['D_lower'],None];groups_by_time={};maxS=[0.,None];maxB=[0.,None]
    maxRing=[0.,None];min_jac=10.;files=[];circ=[]
    for index,(t,u,J) in enumerate(groups):
        angles=clock.angles(t,u,c);q=geom.geometry(J)
        material=geom.material_jets(J,angles);p=q['h'].mean(1)
        true=hard.tensors(material,p,False);min_jac=min(min_jac,float(angles[2].min()))
        for field,record,func in [('k',k,np.argmax),('flow',flow,np.argmin),('Dminus',D,np.argmax)]:
            field_values=true[field];i,j=np.unravel_index(func(field_values),field_values.shape);v=float(field_values[i,j])
            if (v<record[0] if field=='flow' else v>record[0]):record[:]=[v,[index,float(t[i]),float(u[j]),float(angles[0][i,j])]]
        curve=np.linalg.norm(q['C'],axis=-1)
        for i,ti in enumerate(t):
            row=groups_by_time.setdefault(float(ti),[])
            row.append((true['e'][i],true['f'][i]*p[i],true['g'][i]*p[i]**2,angles[0][i],
                        q['S'][i],q['b'][i],curve[i]))
        if save_as is not None:
            docs=dict(t=t,source_u=u,material_theta=angles[0],p=p,chart_jets=np.stack(angles),
                      **dict(zip(hard.FIELDS,material,strict=True)))
            docs['source_jets']=np.stack(J);docs['pole_shape']=pole
            files.append(old.record(save_as/f'physical-latitude-map-{index}.npz',**docs))
    for ti,row in sorted(groups_by_time.items()):
        E,F,G,u,S,b,curve=[np.concatenate(x) for x in zip(*row,strict=True)]
        p=float(np.sqrt(G.mean()));a,g=F/p,G/p**2
        miss,H0,H1=old.common_ring(E,a,g);pv,ii,jj=old.ordered(E,a,g)
        if miss>common[0]:common[:]=[float(miss),ti]
        if pv>phase[0]:phase[:]=[float(pv),[ti,float(u[ii]),float(u[jj])]]
        delta=float(np.ptp(np.sqrt(S)));br=float(np.ptp(b));ks=float(np.sqrt(max(0.,curve.max()**2-curve.min()**2)))
        if delta>maxS[0]:maxS[:]=[delta,ti]
        if br>maxB[0]:maxB[:]=[br,ti]
        if ks>maxRing[0]:maxRing[:]=[ks,ti]
        if save_as is not None:
            bc=geom.interval_cost(b,curve)
            circ.append([ti,delta,br,ks,bc['attained_pair'],bc['lower_bisection'],bc['upper_bisection'],
                         float(H0),float(H1*p*p),float(miss),float(pv)])
    witness=old.record(save_as/'whole-velocity-and-curvature-stations.npz',rows=circ,
             columns=['t','normal_speed_range','curvature_pairing_range','second_order_fixed_ring_lower',
                      'attained_velocity_pair_lower','finite_velocity_bisection_lower','finite_velocity_bisection_upper',
                      'shared_Htt','shared_Htheta_theta','common_relative','all_ordered_phase']) if save_as is not None else None
    focal=max(0.,float(k[0])*hard.R-1);rank=max(2*common[0],phase[0],focal,max(0.,(.025-flow[0])/.16))
    return dict(common=common,phase=phase,k=k,flow=flow,D_sample_lower=D,design_focal_excess=focal,
                rank=rank,station_count=len(groups_by_time),min_sampled_angular_jacobian=min_jac,
                angular_jacobian_global_lower=1.-float(np.max(abs(c)@clock.k)),normal_speed_range=maxS,
                curvature_pairing_range=maxB,fixed_latitude_order_two_lower=maxRing,files=files,witness=witness)


def compact(read):
    return {k:v for k,v in read.items() if k not in ('files','witness')}


def fix_chart(groups,chart,base,protected,pole):
    new,info=chart.fit(groups); candidates=[('previous',base),('joint_moments',new),('halfway',(base+new)/2)]
    # Position and its principal curvatures are common to all three clocks.
    # Choose the clock on its actual angular error, independently of focal rank.
    outputs=[]
    for name,cc in candidates:
        v=evaluate(groups,chart,cc,protected,pole)
        outputs.append((max(2*v['common'][0],v['phase'][0]),name,cc,v))
    _,name,chosen,actual=min(outputs,key=lambda x:x[0])
    return chosen,actual,dict(raw=info,winner=name,trials=[dict(name=x[1],common=x[3]['common'],phase=x[3]['phase']) for x in outputs])


def run(cfg,root,out,doc,save):
    pin=cfg['parent']
    js=json.loads(old.checked(root,pin['summary']).read_bytes())
    row=next(c for c in js['cases'] if c['name']=='43-with-refined-disk')
    if row['exported_maps']!=pin['maps'] or row['witness_file']!=pin['witness'] or js['new_twojet_lifts']!=1:
        raise ValueError('Missing identical full-disk trace upgrade')
    with np.load(old.checked(root,pin['witness']),allow_pickle=False) as w:
        ti=w['twojet_rows'][np.argmax(w['twojet_rows'][:,3]),0]
        if abs(ti-cfg['fixed_curvature_peak'])>1e-14:raise ValueError('Wrong actual fixed-ring peak')
    groups=[];pole=None
    for ref in pin['maps']:
        with np.load(old.checked(root,ref),allow_pickle=False) as z:
            t=z['t'];u=z['u'];jets=[z[k] for k in hard.FIELDS]
            if not np.allclose(u,u[0]+np.arange(len(u))*2*np.pi/len(u),rtol=0,atol=3e-13):
                raise ValueError('Input is not one entire material period')
            if pole is not None and not np.array_equal(pole,z['pole_shape']):raise ValueError('Polar chart differs between inputs')
            pole=z['pole_shape'];groups.append((t,u,jets))
    b=Shape(cfg);clock=Chart(cfg);protected=cfg['physical_prefix'];cc=np.zeros((clock.b.n,len(clock.k)))
    orig=evaluate(groups,clock,cc,protected,pole)
    for k0,k1 in [('common','common'),('phase','phase'),('k','k')]:
        compare=row[k1][0] if k1!='k' else row['geometry']['k'][0]
        if abs(orig[k0][0]-compare)>1e-7:raise ValueError('Physical full parent mismatch '+k1)
    doc['parent_reproduced']=compact(orig);doc['parameters']=b.nr*b.nm
    cc,best,detail=fix_chart(groups,clock,cc,protected,pole)
    doc['initial_chart']=detail;doc['initial_material_map']=compact(best);save()
    chosen=[];ids=work_indices(groups,b);doc['working_rows']=[len(x) for x in ids]
    for stage in range(cfg['new_stages']):
        work=assemble(groups,ids,b);M,f=assemble_system(work)
        cn=np.sqrt(np.asarray(M.multiply(M).sum(axis=0)).ravel())
        scale=1/np.maximum(cn,np.median(cn[cn>0])*.15)
        A=M@diags(scale);mu=cfg['damping'][stage]
        H=(A.T@A).toarray();H.flat[::len(scale)+1]+=mu**2
        rhs=-(A.T@f);factor='dense_cholesky'
        from scipy.linalg import cho_factor,cho_solve
        try: z=cho_solve(cho_factor(H,lower=True,check_finite=False),rhs,check_finite=False)
        except np.linalg.LinAlgError:
            factor='damped_LSMR';sol=lsmr(A,-f,damp=mu,atol=1e-10,btol=1e-10,maxiter=len(scale));z=sol[0]
        grad=A.T@(A@z+f)+mu*mu*z;c=scale*z
        damp_scale=min(1.,b.bound/(np.max(abs(c))+1e-40))
        c*=damp_scale
        plan=old.record(out/f'latitude-step-{stage}.npz',coefficients=c,anchor_clock=cc,scale=scale,raw_solution=z,
                         model_residual=f,quadratic_gradient_norm=np.linalg.norm(grad),radial_knots=cfg['spatial_knots'])
        ev=dict(stage=stage,solver=factor,matrix=list(M.shape),nonzero=M.nnz,gradient_norm=float(np.linalg.norm(grad)),
                damping=mu,scale_to_uniform_box=damp_scale,linear_residual_before=float(np.linalg.norm(f)),
                linear_residual_after=float(np.linalg.norm(M@c+f)),plan=plan,trials=[],accepted=None)
        doc['stages'].append(ev);save()
        if stage==0:
            ev['physical_central_differences']=check_linear_action(work,M);save()
        gains=[];full=[Grid(t,u,J,b) for t,u,J in groups]
        for j,frac in enumerate(cfg['fractions']):
            proposal=c*frac;newgroups=[(q.t,q.u,q.moved(proposal)) for q in full]
            nclock,measure,clockinfo=fix_chart(newgroups,clock,cc,protected,pole)
            state=old.record(out/f'stage-{stage}-trial-{j}.npz',coefficients=proposal,
                             material_clock=nclock,preceding_accepted=np.asarray(chosen).reshape(-1,b.nr*b.nm))
            # Both full latitude shape and the actual isometry error must improve or
            # stay close. A worse focal bound cannot be hidden by a relabelling.
            gate=(measure['k'][0]<=best['k'][0]+2e-8 and measure['rank']<best['rank']-1e-6
                  and max(2*measure['common'][0],measure['phase'][0])<=max(2*best['common'][0],best['phase'][0])+cfg['metric_exchange']
                  and measure['flow'][0]>.025)
            ev['trials'].append(dict(fraction=frac,state=state,geometry=compact(measure),clock=clockinfo,gate=bool(gate)))
            if gate:gains.append((measure['rank'],j,proposal.copy(),nclock.copy(),measure))
            save()
        if not gains:break
        _,j,c,cc,best=min(gains,key=lambda x:x[0]);chosen.append(c)
        groups=[(q.t,q.u,q.moved(c)) for q in full]
        ev['accepted']=j;doc['accepted_steps']=len(chosen);save()
    doc['state']=old.record(out/'frozen-normal-speed-bridge.npz',stages=np.asarray(chosen).reshape(-1,b.nr*b.nm),
                   angular_coefficients=cc,spatial_knots=cfg['spatial_knots'],clock_knots=cfg['clock_knots'],
                   hard_cut=b.knots.left,hard_rim=b.knots.right,D_upper_exact=cfg['D_upper_exact'])
    doc['final']=evaluate(groups,clock,cc,protected,pole,save_as=out)
    doc['scope']='The same composed spatial position and the same finite clamped angular chart are used on all five returned layouts. Continuous D uses the inherited centered ball. All whole metric, curve, focal and flow reads here are finite samples, independent from the physical waist/retained-prefix and original exact polar theorems.'
    save()


def main():
    parser=argparse.ArgumentParser()
    for k in ('config','input','out'):parser.add_argument('--'+k,type=Path,required=True)
    a=parser.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_fits=0,old_PDE=0,old_disk_ODE=0,stages=[],accepted_steps=0)
    def save():
        doc['contained_ns']=time.perf_counter_ns()-start;tmp=out/'summary.tmp'
        tmp.write_text(json.dumps(doc,default=old.serial,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    try:run(cfg,a.input,out,doc,save);doc['status']='complete';save()
    except Exception as ex:
        doc.update(status='partial',error=repr(ex),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
