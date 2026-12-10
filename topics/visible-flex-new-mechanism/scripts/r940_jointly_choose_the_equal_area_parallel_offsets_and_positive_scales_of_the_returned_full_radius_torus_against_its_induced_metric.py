"""Fit a continuous time profile on the returned physical torus, retaining its actual initial metric and material map."""
import inspect,json
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from flint import arb,ctx
from actual_second_contact_full_envelope import foot
from parallel_envelope import power_pairs
from affine_conformal_rows import Periods
from joint_period_physical_torus_step import points,unique_rows,distances,report
from complete_area_parallel_windows import integrals,Slice,harmonic_rows,spectrum,pieces,sampled_area_mean_loads,constrained_radius_rows
from finite_cylindrical_world_cones import spectrum as genuine_spectrum
from physical_conormal_world import focal
from selected_whole_parent import ID,ZIP

NAME='a_complete_ambient_quartic_radius_update_on_the_actual_chosen_disjoint_envelope.json'
BANK='the_complete_periodic_ambient_scalar_quartic_coefficients.npz'
DEN=2**42


class Current:
    def __init__(self,p):
        import complete_periodic_scalar_radius as parent
        self.parent=parent
        bound=json.loads((p/'bound_complete_physical_parent.json').read_text())
        rec=json.loads((p/NAME).read_text())
        if bound['run']!=ID or bound['sha256']!=ZIP or rec['source']!=parent.ID:
            raise ArithmeticError('wrong whole radius parent')
        env={**parent.__dict__,'ID':ID,'ZIP':ZIP}
        exec(compile(inspect.getsource(parent.Actual),'disjoint-radius-and-material-archive','exec'),env)
        self.a=env['Actual'](p);self.ref=self.a.ref;self.r=self.a.r;self.D=self.a.D
        self.ts=self.a.ts;self.qh=self.a.qh;self.g=self.a.g;self.world=self.a.old.base.world
        self.Dlo=arb('2.58503851148').lower();self.hot=np.empty((0,3));self.phase_one=False
        self.sig=[arb(x).lower() for x in rec['signed']];self.img=arb(rec['image']).lower()
        with np.load(p/BANK) as z:
            self.clock=z['clock'].copy();self.bank=z['ticks'].astype(float);self.bank[-1,:13**3]*=z['terminal_factors']
            self.gain=float(z['chosen'])
        if self.gain!=rec['gains'][rec['selected']] or self.ref.sha!=rec['target']:raise ArithmeticError('radius choice or metric mismatch')

    def frame(self,t,q,registered=False):
        from ambient_quartic_jets import sample
        from true_radius_material_rows import move
        u=self.parent.field(self.clock,self.bank,t);J=None
        if registered and self.gain:
            q,J=move(q,t,self.gain*u[13**3:],self.a.marks)
        S=self.a.frame(t,q);d=sample(S.X,u[:13**3]) if self.gain else [0.,0.,0.]
        F,T,n,N,pos=S.center.evaluate(*(v+self.gain*e for v,e in zip(S.ambient,d)),r=0.)
        if J is not None:T=J@T;N=J@N
        if pos.min()<=0:raise ArithmeticError('actual starting envelope has left the positive branch')
        return F,T,n,N,S


def interpolate(t,clock,arrays):
    j=np.clip(np.searchsorted(clock,t,side='right')-1,0,len(clock)-2)
    u=(t-clock[j])/(clock[j+1]-clock[j]);return ((1-u)*arrays[:,j]+u*arrays[:,j+1])/DEN


def actual_foot(S,F,n,r,s):
    zz=foot(s*F,n,r)
    # The normalized endpoint powers are invariant under simultaneous similarity of centers and surfaces.
    ps=max(1-a[-1].min() for a in power_pairs(S,F,n,r/s,cKDTree(S.X)))
    return [*zz,ps]


def optimize(A,clock):
    shape=(39,43);hq=points(shape);href=A.ref.period(shape)
    q=unique_rows(np.vstack((points((37,41),.413),A.qh[::11],A.g['BG'].x[::8],A.hot[:,1:])))
    target=A.ref.at(q);stats=[];fund=[];choices=[]
    for t in clock:
        F,T,n,N,st=A.frame(t,hq);ints=integrals(T,N)
        h,h1=harmonic_rows(T,N,shape,href)
        if not stats:A0=ints[0]
        alpha,beta=ints[0]/A0,-2*ints[1]/A0
        if abs(beta)<.02:raise ArithmeticError(('small signed total mean curvature',t,beta))
        area=(1-alpha)/beta;reg=A.frame(t,q,True);sl=Slice(*reg[:4],reg[4].X,target,A.r)
        du,ub,lb=sl.best_upper(alpha,beta,-.019,.019)
        breaks=sl.window_breaks(alpha,beta,-.019,.019)
        dd=np.unique(np.r_[np.linspace(-.019,.019,43),area,0.,du,breaks])
        if t==0.:dd=np.array([0.])
        if A.phase_one and (t==1. or t in A.ts[[0,140,328]]):dd=np.array([0.])
        prices=[]
        for d in dd:
            sc=1/np.sqrt(alpha+beta*d);price=sl.price(d,sc)
            if t==1.:
                l=min(map(float,A.sig))*sc-abs(sc-1.)/np.sqrt(2.)-(sc*abs(d)/float(A.Dlo) if d and A.Dlo is not None else 0.)
                e=float(A.img)*sc-abs(sc-1.)*float(A.D)-sc*abs(d)
                if l<=.3 or e<=0:price=price+1.e6
            prices.append(np.r_[d,sc,price,np.max(abs(h+d*h1))])
        choices.append(np.array(prices));stats.append(ints);fund.append([alpha,beta,area,h[0],h[1],*h1,du,ub,lb,*sl.side])
    # Pick two physically different equal-area profiles. The second charges the period responses
    # at full weight as well as the entire fixed material spectrum.
    raw=np.transpose(fund)[2];D=[];hcap=float(np.max(np.abs(np.asarray(fund)[:,3:5])))
    for penalty in (0.,1.5):
        seq=[]
        for t,z in zip(clock,choices):
            price=z[:,2:4].max(1)+penalty*np.maximum(0,z[:,-1]-hcap+.003)+30*np.maximum(0,z[:,4:8].max(1)-.9997)
            seq.append(z[np.argmin(price),0])
        D.append(np.array(seq))
    ar=np.asarray(fund)
    offsets=[np.zeros_like(raw),raw,D[0],D[1],(raw+D[0])*.5,(raw+D[1])*.5];bank=[]
    for i,d in enumerate(offsets):
        scale=np.ones_like(raw) if not i else 1/np.sqrt(ar[:,0]+ar[:,1]*d)
        scale[0]=1.;d=d.copy();d[0]=0.
        if i==1:scale[:]=1.
        bank.append(np.rint(DEN*np.column_stack((d,scale))).astype(np.int64))
    # Under a true signed parallel, M is unchanged on a torus; similarity multiplies M by s.
    # This extra measured candidate simultaneously fixes A and M in the exact integral formula.
    M=np.asarray(stats)[:,1];sim=M[0]/M;double=(np.asarray(stats)[:,0]-A0/sim**2)/(2*M)
    if np.all((sim>.85)&(sim<1.16)) and np.max(abs(double))<.045:
        sim[0]=1.;double[0]=0.;bank.append(np.rint(DEN*np.column_stack((double,sim))).astype(np.int64))
    if A.phase_one:
        tied=np.isin(clock,np.r_[A.ts[[0,140,328]],1.])
        for b in bank:
            b[tied,0]=0
            b[0]=[0,DEN]
        # Scale alone preserves every marked two-dimensional Dirichlet response exactly.
        # Use both a directed neighborhood of the missed witness and a complete-time shoulder.
        bad=A.hot[2,0]
        for amp in (.0055,.009,.014,.022):
            taper=np.minimum(1.,clock/max(A.ts[1],1e-10))
            for profile in (np.maximum(0.,1-((clock-bad)/.045)**2)**2,np.ones(len(clock))):
                b=np.rint(DEN*np.column_stack((np.zeros(len(clock)),1+amp*taper*profile))).astype(np.int64);bank.append(b)
    return np.stack(bank),np.asarray(stats),np.array(fund),A0


def check(A):
    from scipy.linalg import eigh
    shape=(25,29);q=points(shape);target=A.ref.at(q);href=A.ref.period(shape);rows=[]
    h=2**-15
    for t in (.173,.5,.903):
        F,T,n,N,S=A.frame(t,q,True);data=integrals(T,N)
        logd,hj=harmonic_rows(T,N,shape,href);P=Periods(T.reshape(*shape,2,3));_,v=eigh(P.H,href)
        Hr=[];areas=[];changed=[];d=.0039;sc=.998
        E=np.array([[.16,.04,-.07],[.04,-.11,.03],[-.07,.03,-.05]])
        dT=T@E.T;en=n@E;rad=(en*n).sum(1)
        er=2*np.einsum('pa,pia->pi',en,N)
        dN=-N@E+er[:,:,None]*n[:,None,:]+rad[:,None,None]*N
        aa,mm=sampled_area_mean_loads(T,N,dT[:,:,:,None],dN[:,:,:,None])
        shape_j=np.einsum('pi,pi->p',F@E.T,n)
        exact=constrained_radius_rows(T,N,d,sc)
        weak=[float(z@shape_j) for z in exact]
        for a in (-h,h):
            u=T+a*N;ph=Periods(u.reshape(*shape,2,3))
            Hr.append(np.log(np.diag(v.T@ph.H@v)));areas.append(ph.density.mean())
            B=np.eye(3)+a*E;ni=np.linalg.inv(B)
            raw=n@ni;rn=np.linalg.norm(raw,axis=1);nu=raw/rn[:,None];NN=N@ni
            NN=(NN-np.einsum('pia,pa->pi',NN,nu)[:,:,None]*nu[:,None,:])/rn[:,None,None]
            changed.append(integrals(T@B.T,NN)[:2])
        model=Slice(F,T,n,N,S.X,target,A.r).price(d,sc)
        Tnew=sc*(T+d*N);e=genuine_spectrum(Tnew,target)[0].max(0);k=focal(Tnew,N,limit=1)[0]
        test=np.r_[e,A.r*np.sqrt(k[0])]
        actual=integrals(T+d*N,N)[0]
        errs=[np.max(abs((Hr[1]-Hr[0])/(2*h)-hj)),abs((areas[1]-areas[0])/(2*h)+2*data[1]),
              abs(actual-(data[0]-2*d*data[1]+d*d*data[2])),np.max(abs(model[:3]-test)),
              np.max(abs((changed[1]-changed[0])/(2*h)-[aa.sum(),mm.sum()]))]
        if max(errs)>4e-6:raise ArithmeticError(('physical parallel and true metric/window derivative',t,errs))
        da,dm=aa.sum(),mm.sum();log_s=-dm/data[1]
        strong=[(da-2*d*dm)/(2*data[1]),(da-2*d*dm+2*(data[0]-2*d*data[1])*log_s)/(2*data[1]),sc*log_s]
        rows.append(dict(t=t,centered_errors=list(map(float,errs)),integrated_shape_and_site_quadrature_difference=(np.array(weak)-strong).tolist()))
    return rows


def assess(A,clock,bank,times,q,ids,kind):
    H=A.ref.at(q);out=np.zeros((len(ids),6));where=np.zeros((len(ids),3,3))
    shape=kind if isinstance(kind,tuple) else None;inv=[]
    if shape:href=A.ref.period(shape)
    L=np.linalg.inv(np.linalg.cholesky(H))
    for t in times:
        F,T,n,N,S=A.frame(t,q,kind=='metric');steps=interpolate(t,clock,bank);state=[];hcache={}
        G,twice,_=pieces(T,N);op=np.linalg.solve(G,-twice/2)
        mean=np.trace(op,axis1=1,axis2=2)/2;half=np.sqrt(np.maximum(0.,mean*mean-np.linalg.det(op)))
        curv=np.stack((mean-half,mean+half),axis=1)
        if shape:raw=integrals(T,N)
        else:g0,g1,g2=pieces(L@T,L@N)
        for i,k in enumerate(ids):
            d,s=steps[k];den=1-d*curv
            if den.min()<=0:
                if shape:state.append([1e12,1e12,1e12,0.,1e12])
                else:out[i,:]=np.maximum(out[i],1e12)
                continue
            if shape:
                if d not in hcache:
                    P=Periods((T+d*N).reshape(*shape,2,3));hcache[d]=distances(P.H[None],href)[0]
                test_area=s*s*(raw[0]-2*d*raw[1]+d*d*raw[2])
                state.append([hcache[d],test_area,s*(raw[1]-d*raw[2]),raw[2],raw[3]])
            else:
                g=s*s*(g0+d*g1+d*d*g2)
                tr=(g[:,0,0]+g[:,1,1])/2;rad=np.hypot((g[:,0,0]-g[:,1,1])/2,g[:,0,1])
                E=np.stack((1-tr+rad,tr+rad-1),axis=1);fc=(A.r/s)*np.max(abs(curv)/den,axis=1)
                pe=E.argmax(0);ii=np.argmax(fc)
                val=np.r_[E[pe,np.arange(2)],fc[ii]];j=np.r_[pe,ii]
                for f in range(3):
                    if val[f]>out[i,f]:out[i,f]=val[f];where[i,f]=[t,*q[j[f]]]
                if kind=='feet':out[i,3:]=np.maximum(out[i,3:],actual_foot(S,F+d*n,n,A.r,s))
        if shape:inv.append(state)
    if shape:
        a=np.array(inv)
        return np.stack((a[:,:,0].max(0),np.abs(np.log(a[:,:,1]/a[0,0,1])).max(0),np.abs(a[:,:,4]-a[0,0,4]).max(0),a[:,:,2].min(0),a[:,:,2].max(0),np.abs(a[:,:,3]).max(0)),axis=1)
    return out,where


def main(factory=Current):
    ctx.prec=192;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);A=factory(p)
    clock=np.unique(np.r_[A.ts[::4],A.clock,A.hot[:,0],A.ts[[0,1,2,23,140,164,192,193,194,195,230,292,328,-1]]])
    derivative_audit=check(A);bank,jac,integrals_at,area0=optimize(A,clock)
    ids=list(range(len(bank)));t=np.unique(np.r_[clock,(np.arange(47)+.613)/47])
    q=unique_rows(np.vstack((points((47,51),.489),A.qh[::7],A.hot[:,1:])));work,where=assess(A,clock,bank,t,q,ids,'metric')
    tt=np.unique(np.r_[A.ts,clock,(np.arange(91)+.677)/91]);g=(53,59)
    inv=assess(A,clock,bank,np.unique(np.r_[clock,A.ts[::3],t]),points(g),ids,g)
    qh=unique_rows(np.vstack((A.qh,A.hot[:,1:],points((53,61),.617),where.reshape(-1,3)[:,1:])))
    held,hw=assess(A,clock,bank,tt,qh,ids,'metric')
    qg=unique_rows(np.vstack((points((41,47),.543),A.g['BG'].x[::4],A.hot[:,1:],hw.reshape(-1,3)[:,1:])))
    feasible=[i for i in ids if not i or (held[i,2]<1 and (A.phase_one or (held[i,:2].max()<held[0,:2].max())))]
    geom,_=assess(A,clock,bank,tt,qg,feasible,'feet')
    sig=[];image=[]
    for row in bank:
        off=arb(abs(int(row[-1,0])))/DEN
        s=arb(int(row[-1,1]))/DEN;delta=abs(s-arb(1))
        if A.Dlo is None and int(row[-1,0])!=0:raise ArithmeticError('terminal offset must vanish for this marked input')
        relative_loss=arb(0) if A.Dlo is None else s*off/A.Dlo
        sig.append([str((s*v-delta/arb(2).sqrt()-relative_loss).lower()) for v in A.sig])
        image.append(str((s*A.img-delta*A.D-s*off).lower()))
    valid=[i for j,i in enumerate(feasible) if i and geom[j,2:].max()<1 and min(map(arb,sig[i]))>arb('.3') and arb(image[i])>0]
    # Retain all measured invariant changes even if the lowest tensor price has flat periods.
    select=min(valid,key=lambda i:(held[i,:2].max(),inv[i,0])) if valid else 0
    info=dict(saved_radius_trials=getattr(A,'pickup',None),source_witness=A.hot.tolist(),phase_one=A.phase_one,parent=ID,world=A.world,target=A.ref.sha,candidates=ids,selected=select,
              phase_count=len(clock),signed=sig,image=image,initial_D=str(A.D),area0=area0,
              working=work.tolist(),independent=held.tolist(),invariants=inv.tolist(),
              geometric_candidates=feasible,geometry=geom.tolist(),grid=[len(tt),len(qh),len(qg)],
              true_differential_audit=derivative_audit,quadrature_signed_K=float(abs(jac[:,2]).max()),least_mean_curvature=float(abs(jac[:,1]).min()))
    report(o,'the_actual_area_normalized_parallel_and_similarity_profiles_of_the_full_radius_torus.json',info)
    np.savez_compressed(o/'the_equal_area_parallel_time_profiles_and_their_actual_selected_controls.npz',clock=clock,ticks=bank,
                        denominator=DEN,selected=select,integrals=jac,profile_data=integrals_at)
    print('joint true parallel and scale at fixed induced metric',info,flush=True)


if __name__=='__main__':main()
