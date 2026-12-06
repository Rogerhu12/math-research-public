"""Resume genuine axial shape steps from their saved registered shapes and signed short-chord witnesses."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import r940_move_a_positive_physical_spindle_speed_on_the_measured_area_level_using_all_signed_curvature_and_ordered_chord_differentials as prior
import r940_transport_the_two_signed_normal_chord_tests_through_arbitrary_overlapping_compact_quadratics_by_integrated_directional_hessians as shortlaw

Speed,register,rooted,state=prior.Speed,prior.register,prior.rooted,prior.state
area,parent,all_pairs=prior.area,prior.parent,prior.all_pairs
merged_pairs,mesh_state=prior.merged_pairs,prior.mesh_state


class BetweenPoints:
    """Retain the actual between-sample surface jets at their physical heights."""
    def __init__(self,path,speed,c):
        from scipy.optimize import brentq
        with np.load(path) as arcs:
            self.W=arcs['W'];self.N=arcs['N'];self.II=arcs['II'];self.G=arcs['G'];self.coords=arcs['coordinate'];original=arcs['K']
        self.speed=speed
        radius=(speed.hi-speed.lo)*max(abs(c))+.16
        z=self.W[0,:,2]
        self.z0=np.array([brentq(lambda q:q+float(speed.read(np.array([q]))[2][0]@c)-a,
                                  a-radius,a+radius,xtol=1e-15,rtol=2e-15) for a in z])
        self.B,self.D,_=speed.read(self.z0)
        self.base_v=1+self.B@c;self.base_d=self.D@c
        self.tz=self.W[1:3,:,2].T
        self.tt=self.tz[:,:,None]*self.tz[:,None,:]
        kval,grad=self.state(c)
        if np.max(abs(original-kval))>2e-8:raise ArithmeticError('The source arc uses a different physical speed')
        delta=np.sin(np.arange(len(c))+.3);step=1e-6
        fd=(self.state(c+step*delta)[0]-self.state(c-step*delta)[0])/(2*step)
        separated=kval[:,1]-kval[:,0]>.004
        if np.any(separated) and np.max(abs((fd-grad@delta)[separated]))>5e-5:
            raise ArithmeticError('The real between-sample curvature derivative changed')

    def state(self,c):
        v=1+self.B@c;der=self.D@c
        ratio=v/self.base_v;mu=self.N[:,2]
        nu=np.sqrt(1+(1/(ratio*ratio)-1)*mu**2)
        logder=(der/v-self.base_d/self.base_v)/self.base_v
        G=self.G+(ratio*ratio-1)[:,None,None]*self.tt
        II=(self.II-(mu*logder)[:,None,None]*self.tt)/nu[:,None,None]
        L=np.linalg.inv(np.linalg.cholesky(G))
        k,direction=np.linalg.eigh(L@II@L.transpose(0,2,1));ray=L.transpose(0,2,1)@direction
        nz=mu/(ratio*nu);tv=self.tz*ratio[:,None]
        tz=(tv[:,None,:]@ray)[:,0,:]**2
        dq=self.B/v[:,None];dqz=(self.D-self.B*(der/v)[:,None])/(v*v)[:,None]
        gradient=(k*(nz*nz)[:,None]-2*k*tz)[:,:,None]*dq[:,None,:]-(nz[:,None]*tz)[:,:,None]*dqz[:,None,:]
        return k,gradient


def actual_short_rows(record,data,hard,speed,c):
    P,Q,N,sg,labels=shortlaw.witness_arrays(record)
    oldp=[];oldq=[]
    def original(loc):
        layout,index,lower=loc
        value=hard['X'][index,2] if layout==-1 else data[layout]['W'][0,index,2]
        return (-1 if lower else 1)*value
    witnesses=[w for g in record['near'] for w in g['signed'] if w is not None]
    witnesses.extend(g['witness'] for g in record['far'] if g['witness'] is not None)
    for w in witnesses:oldp.append(original(w['source']));oldq.append(original(w['target']))
    zp,zq=np.array(oldp),np.array(oldq)
    pz=zp+speed.read(zp)[2]@c;qz=zq+speed.read(zq)[2]@c
    if max(np.max(abs(pz-P[:,2])),np.max(abs(qz-Q[:,2])))>2e-11:
        raise ArithmeticError("The saved physical chord endpoints belong to another speed or material registration")
    return shortlaw.axial_columns(speed,c,zp,zq,P,Q,N,sg),labels


def make_model(data,states,contact,speed,c,cfg,r,stable,labels,arc):
    da=np.mean([s['area_der'] for s in states[-2:]],axis=0)
    if da[-1]<=.005:raise ArithmeticError('The true area root lost its measured conditioning')
    P=np.vstack((np.eye(speed.n),-da[:-1]/da[-1]))
    rows=[];rhs=[]
    def add(v,target,z):
        v=np.atleast_2d(v);rhs.extend(np.broadcast_to(target,len(v)));rows.extend(np.column_stack((v@P,np.broadcast_to(z,len(v)))))
    peaks=[np.max(abs(s['F']['K'])) for s in states]
    ck,cd=arc.state(c);arc_peak=abs(ck).max()
    worst=max(max(peaks),arc_peak);excess=max(worst-1/r,.0001)
    ii,dd=np.where(abs(ck)>max(1/r-.13,arc_peak-.36))
    add(np.sign(ck[ii,dd,None])*cd[ii,dd],worst-abs(ck[ii,dd]),excess)
    add(np.sign(ck[ii,dd,None])*cd[ii,dd],max(1/r,arc_peak)+.0002-abs(ck[ii,dd]),0.)
    for d,s,peak in zip(data,states,peaks):
        f=s['F'];v=s['v'];m=d['m'];nu=s['nu'];xi=d['xi']
        k=f['K'];gmax=abs(s['mu']).max()
        for q in range(2):
            kv=k[:,q];gv=s['mu'][:,q]
            ix=np.unique(np.r_[np.argsort(-abs(kv))[:400],np.flatnonzero(abs(kv)>worst-.035)])
            t=np.einsum('ni,ni->n',xi[ix],s['kr'][ix,:,q])**2
            L=(m[ix]**2*kv[ix]/(nu[ix]**2*v[ix]**3)+m[ix]*s['der'][ix]*t/(nu[ix]*v[ix]**2)-2*v[ix]*kv[ix]*t)[:,None]*d['V'][ix]-(m[ix]*t/(nu[ix]*v[ix]))[:,None]*d['Vp'][ix]
            sign=np.sign(kv[ix]);K=L*sign[:,None]
            add(K,worst-abs(kv[ix]),excess)
            add(K,max(peak+.00025,1/r)-abs(kv[ix]),0.)
            ix=np.argsort(-abs(gv))[:260];t=np.einsum('ni,ni->n',xi[ix],s['ur'][ix,:,q])**2
            add((np.sign(gv[ix])*2*v[ix]*t)[:,None]*d['V'][ix],gmax+.00045-abs(gv[ix]),0.)
    L,losses,_=contact;peak=max(float(v.max()) for v in losses)
    for A,loss in zip(L,losses):
        add(1.e5*A,1.e5*(max(peak,0.)+1.e-8-loss),1.e5*max(0.,peak))
    # Both signs and both end orders are already represented by the actual untouched union.
    margin=stable['k']-1/r
    for i,(sg,kg,dk) in enumerate(zip(stable['sign'],stable['k'],stable['derivative'])):
        add(dk,max(-margin[i],0.)+.00002,max(margin[i],0.)*cfg['short_progress'])
    projected=stable['derivative']@P
    diag=[dict(label=l,k=float(kg),length=float(d),vertical_fraction=float(abs(u[2])),
               normal_vertical=float(n[2]),area_tangent_row_l1=float(sum(abs(row))))
          for l,kg,d,u,n,row in zip(labels,stable['k'],stable['d'],stable['u'],stable['N'],projected)]
    integral=speed.read(np.array([100.]))[2][0]
    add(integral,.018-c@integral,0.);add(-integral,.018+c@integral,0.)
    eye=np.eye(len(c))
    add(eye,.14-c,0.);add(-eye,.14+c,0.)
    A=np.asarray(rows);b=np.asarray(rhs);n=speed.n
    target=linprog(np.r_[np.zeros(n),-1.],A_ub=A,b_ub=b,bounds=[(-cfg['trust'],cfg['trust'])]*n+[(0.,1.)],method='highs')
    if not target.success:return None,None,dict(status=target.message,short_rows=diag)
    direction=target.x[:-1];eta=target.x[-1]
    # Keep almost all achieved progress while minimizing the total size of the speed change.
    ext=np.column_stack((A[:,:-1],np.zeros((len(A),n))))
    improve=linprog(np.r_[np.zeros(n),np.ones(n)],A_ub=np.vstack((ext,np.c_[np.eye(n),-np.eye(n)],np.c_[-np.eye(n),-np.eye(n)])),
        b_ub=np.r_[b-A[:,-1]*.99*eta,np.zeros(2*n)],bounds=[(-cfg['trust'],cfg['trust'])]*n+[(0.,None)]*n,method='highs')
    if improve.success:direction=improve.x[:n];eta*=.99
    return direction,P@direction,dict(status=target.message,progress=float(eta),rows=len(A),columns=n,area_denominator=float(da[-1]),short_rows=diag)


def main(cfg,src,out):
    begin=time.perf_counter();records=[]
    def emit(tag,**v):
        row=dict(tag=tag,seconds=time.perf_counter()-begin,**v);records.append(row)
        (out/'summary.json').write_text(json.dumps(records,allow_nan=False))
        print('REGISTERED_SHORT_AREA_LEVEL',tag,json.dumps(row,allow_nan=False),flush=True)
    r=cfg['radius']
    for jj,case in cfg['anchors'].items():
        j=int(jj);hard=area.read(src,case['hard']);data=[];hot=[];fixed=[]
        for idx,(wn,mn) in enumerate(zip(case['world'],case['mesh'])):
            d=area.read(src,wn);d['mesh_data']=area.read(src,mn);ref=area.read(src,case['reference'][idx%2])
            fixed.append(dict(upper=ref['P1'],lower=ref['CR']));d['pl_ref']=area.pl(ref['X'],ref['F'])
            k=abs(d['K']);p=np.unravel_index(np.argmax(k),k.shape)[0];hot.append(float(d['W'][0,p,2]))
            data.append(d)
        cap,rad=parent.old.field.lower_cap_clearance((hard["X"],hard["N"]),1.49,.723,192,29)
        lo=.052;hi=min(1.34,float(cap[:,2].min()-rad-.005))
        speed=Speed(lo,hi,hot,case['root_band']);data=[register(d,speed) for d in data]
        if case.get('resume_controls'):
            with np.load(src/case['resume_controls']) as rec:
                co=rec['coeff']
                if not np.array_equal(speed.knots,rec['knots']) or not np.array_equal(speed.root_band,rec['root_band']):
                    raise ArithmeticError("Original physical speed space changed")
        else:co=np.r_[np.zeros(speed.n),case['retained_root']]
        arc=BetweenPoints(src/case['arc'],speed,co)
        old_spec=None
        def read(c):
            s=[state(d,c) for d in data]
            cs=merged_pairs(data,s,hard,speed,c,r,cfg['contact_count'])
            return s,cs
        def metrics(s,C):
            return dict(k=[float(abs(t['F']['K']).max()) for t in s],g=[float(abs(t['mu']).max()) for t in s],
                        area=[t['errors'].tolist() for t in s],ball=[float(v.max()) for v in C[1]],mean=[t['mean'] for t in s])
        states,contact=read(co);old=metrics(states,contact)
        emit('area_closed_start',index=j,control=co.tolist(),arc_peak=float(np.max(abs(arc.state(co)[0]))),**old)
        all_checks=[]
        def short_test(s,cloud):
            worlds=[dict(W=t['W'],N=t['F']['N'],x=d['x']) for t,d in zip(s,data)]
            return all_pairs.ordered_chords(worlds,cloud,r)
        if case.get('resume_chords'):
            first_short=json.loads((src/case['resume_chords']).read_text())[-1]
        else:
            first_short=short_test(states,contact[-1])
        all_checks.append(first_short)
        if abs(np.mean([s['errors'][0] for s in states[-2:]]))>5e-12:raise ArithmeticError("Stored initial speed left the measured area level")
        (out/f'all-two-endpoint-normal-chords-{j}.json').write_text(json.dumps(all_checks,allow_nan=False))
        for step in range(cfg['steps']):
            st,labels=actual_short_rows(all_checks[-1],data,hard,speed,co)
            direction,lin,summary=make_model(data,states,contact,speed,co,cfg,r,st,labels,arc)
            emit('local_model',index=j,stage=step,**summary)
            if direction is None or summary['progress']<1e-6:break
            accepted=False
            for alpha in cfg['amplitudes']:
                new=rooted(data,speed,co[:-1]+alpha*direction)
                if new is None:continue
                dz=float(speed.read(np.array([100.]))[2][0]@new)
                if speed.rule(new)<.60 or abs(dz)>.018+1e-14:continue
                predicted=shortlaw.axial_finite(st,new-co)
                if np.any(predicted>np.maximum(1/r,st['k'])+.0001):
                    emit('finite_short_witness_rejection',index=j,stage=step,alpha=alpha,
                         worst=float(np.max(predicted-np.maximum(1/r,st['k']))));continue
                nxt=[state(d,new) for d in data]
                ks=np.array([abs(s['F']['K']).max() for s in nxt]);gs=np.array([abs(s['mu']).max() for s in nxt])
                oldK=np.asarray(old['k']);oldG=np.asarray(old['g'])
                old_curve=float(np.max(abs(arc.state(co)[0])));new_curve=float(np.max(abs(arc.state(new)[0])))
                if max(new_curve,max(ks))>max(old_curve,max(oldK))+1e-8 or np.any(ks>np.maximum(oldK+.0005,1/r)) or np.any(gs>oldG+.0007):
                    emit('geometric_rejection',index=j,stage=step,alpha=alpha,k=ks.tolist(),g=gs.tolist());continue
                cc=merged_pairs(data,nxt,hard,speed,new,r,cfg['contact_count'])
                now=metrics(nxt,cc);ob=max(old['ball']);nb=max(now['ball'])
                if np.any(np.asarray(now['ball'])>np.maximum(0.,np.asarray(old['ball'])+2.e-8)):
                    emit('contact_rejection',index=j,stage=step,alpha=alpha,**now);continue
                if np.any(np.abs(np.array(now['area'])[-2:])>np.abs(np.array(old['area'])[-2:])+.000035):
                    emit('independent_area_rejection',index=j,stage=step,alpha=alpha,areas=now['area']);continue
                if old_spec is None:
                    xyz=[mesh_state(d,speed,co) for d in data];old_systems=parent.old.middle.systems(xyz,fixed,cfg['loads']);old_spec=np.array([max(m['ratios']) for m in old_systems]);old_pl=np.array([area.pl(m['X'],m['F'])/d['pl_ref']-1 for m,d in zip(old_systems,data)])
                xyz=[mesh_state(d,speed,new) for d in data];systems=parent.old.middle.systems(xyz,fixed,cfg['loads']);sp=np.array([max(m['ratios']) for m in systems])
                if np.any(sp>old_spec+.00015) or max(sp)>max(old_spec)+.00008:
                    emit('spectral_rejection',index=j,stage=step,alpha=alpha,spectrum=sp.tolist());continue
                pl=np.array([area.pl(m['X'],m['F'])/d['pl_ref']-1 for m,d in zip(systems,data)])
                if np.any(abs(pl[-2:])>abs(old_pl[-2:])+.000035):
                    emit('independent_closed_area_rejection',index=j,stage=step,alpha=alpha,pl=pl.tolist());continue
                actual_short=short_test(nxt,cc[-1]);base_short=all_checks[-1]
                def short_peak(test):return max([0.]+[s['reciprocal_radius'] for c in test['near'] for s in c['signed'] if s is not None])
                if (short_peak(actual_short)>max(1/r,short_peak(base_short)+.00003) or
                    not (new_curve<old_curve-1e-5 or short_peak(actual_short)<short_peak(base_short)-1e-5 or max(ks)<max(oldK)-1.e-5 or nb<ob-1.e-7)):
                    emit('short_chord_rejection',index=j,stage=step,alpha=alpha,old=short_peak(base_short),new=short_peak(actual_short));continue
                # The full far tree also checks orders crossing different original material grids.
                if any(g['max_or_negative_search_cutoff']>max(0.,a['max_or_negative_search_cutoff'])+2e-9 for g,a in zip(actual_short['far'],base_short['far'])):
                    emit('all_mixed_far_rejection',index=j,stage=step,alpha=alpha,
                         old=[a['max_or_negative_search_cutoff'] for a in base_short['far']],
                         new=[a['max_or_negative_search_cutoff'] for a in actual_short['far']]);continue
                all_checks.append(dict(stage=step,**actual_short));co,states,contact,old,old_spec=new,nxt,cc,now,sp
                old_pl=pl.copy();pl=pl.tolist()
                emit('accepted',index=j,stage=step,alpha=alpha,minimum_speed=float(speed.rule(co)),
                     signed_upper_translation=dz,root_residual=float(np.mean([nxt[-2]['errors'][0],nxt[-1]['errors'][0]])),
                     spectrum=sp.tolist(),pl_area=pl,short_peak=short_peak(actual_short),arc_peak=new_curve,**now)
                np.savez_compressed(out/f'short-arc-area-speed-controls-{j}-{step}.npz',coeff=co,knots=speed.knots,root_band=speed.root_band,time=case['time'])
                for k,(s,d,m) in enumerate(zip(nxt,data,systems)):
                    f=s['F'];np.savez_compressed(out/f'short-arc-area-final-world-{j}-{k}.npz',x=d['x'],u=d['u'],W=s['W'],G=f['G'],II=f['II'],N=f['N'],K=f['K'],reference_G=d['reference_G'])
                    np.savez_compressed(out/f'short-arc-area-final-mesh-{j}-{k}.npz',**m)
                accepted=True;break
            if not accepted:break
        (out/f'all-two-endpoint-normal-chords-{j}.json').write_text(json.dumps(all_checks,allow_nan=False))
    emit('complete')

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
