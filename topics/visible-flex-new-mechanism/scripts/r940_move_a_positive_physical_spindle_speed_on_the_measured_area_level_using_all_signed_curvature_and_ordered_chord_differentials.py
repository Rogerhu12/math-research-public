"""Use the actual vertical speed and its derivative to lower focal and ordered-ball peaks on a fixed numerical area level."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import brentq,linprog
import r940_solve_a_positive_vertical_speed_for_the_closed_area_of_each_actual_spindle_and_check_its_full_material_and_rolling_ball_responses as axial
import r939_repair_overlapping_clusters_of_both_signed_normal_curvatures_on_the_actual_middle_spindles_and_their_eight_registered_layouts as geom
import r940_bound_all_sampled_normal_chords_of_the_complete_spindle_in_one_cloud_including_both_ends_of_every_short_pair as all_pairs
parent=axial.parent
area=parent.area


class Speed:
    def __init__(self,lo,hi,hot,root_band):
        grid=list(np.linspace(lo,hi,21))
        for x in sorted(hot):
            for v in (x-.008,x,x+.008):
                if lo+.004<v<hi-.004 and min(abs(v-y) for y in grid)>.0018:grid.append(v)
        knot=np.sort(grid)
        self.lo=lo;self.hi=hi;self.root_band=root_band
        self.grid=knot;self.knots=np.r_[[lo]*5,knot,[hi]*5]
        n=len(self.knots)-6
        self.s=BSpline(self.knots,np.eye(n)[:,3:-3],5,extrapolate=False)
        self.a=self.s.antiderivative();self.n=n-6

    def read(self,z):
        y=np.asarray(z);q=abs(y)
        B,Bp,F=axial.profile(y,*self.root_band)
        x=np.clip(q,self.lo,self.hi)
        v=self.s(x);dv=self.s(x,1)*np.sign(y)[:,None]
        p=(self.a(x)-self.a(self.lo))*np.sign(y)[:,None]
        return np.column_stack((v,B)),np.column_stack((dv,Bp)),np.column_stack((p,F))

    def rule(self,c):
        return 1+min(0.,min(c[:-1]))+min(0.,c[-1])


def register(d,speed):
    base,_=axial.registration(d)
    s,m=base["N"],d["orientation"]
    d['N0']=s*m;d['m']=d['N0'][:,2];d['xi']=d['W'][1:3,:,2].T
    d['base_II']=base['II']*m
    d['V'],d['Vp'],d['D']=speed.read(base['X'][:,2])
    return d


def rooted(data,speed,coef):
    c=np.r_[coef,0.]
    def residual(value):
        c[-1]=value
        reports=[]
        for d in data[-2:]:
            v=1+d['V']@c
            m=d['m'];w=d['horizontal_normal2']
            D=np.sqrt(m*m+v*v*w)
            reports.append((d['rules'][0]@(d['density']*D-d['ref_density']))/d['ref_area'][0])
        return float(np.mean(reports))
    ends=(-.22,.22)
    if speed.rule(np.r_[coef,ends[0]])<.60 or residual(ends[0])*residual(ends[1])>0:
        return None
    c[-1]=brentq(residual,*ends,xtol=2e-15,rtol=1e-14)
    return c


def move(W,V,Vp,D,c):
    s=1+V@c;sp=Vp@c
    out=W.copy();out[0,:,2]+=D@c;out[1:3,:,2]*=s
    for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
        out[k,:,2]=s*W[k,:,2]+sp*W[i,:,2]*W[j,:,2]
    return out


def state(d,c):
    W=move(d['W'],d['V'],d['Vp'],d['D'],c)
    f,kr,ur,mu,dens=parent.physical(W,d['N0'],d['reference_G'])
    v=1+d['V']@c;der=d['Vp']@c;m=d['m'];q=d['horizontal_normal2']
    fact=np.sqrt(m*m+q*v*v);nu=fact/v
    errors=(d['rules']@(dens-d['ref_density']))/d['ref_area']
    area_der=(d['rules'][0]*d['density']*v*q/fact)@d['V']/d['ref_area'][0]
    if max(abs(dens-d['density']*fact))>2e-12:raise ArithmeticError('Frozen height and transformed two-jet areas disagree')
    xi=d['xi'];Ginv=np.linalg.inv(d['G']);xiv=(Ginv@xi[:,:,None])[:,:,0]
    h=np.einsum('ni,nij,nj->n',xiv,d['base_II'],xiv)
    tr=np.einsum('nij,nji->n',Ginv,d['base_II'])
    nodes,ww=np.polynomial.legendre.leggauss(12);integ=np.zeros(len(v))
    for s,a in zip(nodes,ww):
        step=1+(v-1)*(1+s)/2;integ+=a*step**2/(m*m+q*step**2)*(v-1)/2
    analytic=.5*d['rules']@(d['density']*(q*tr-h)*integ)
    direct=.5*d['rules']@(dens*f['K'].sum(axis=1)-d['density']*tr)
    return dict(F=f,W=W,kr=kr,ur=ur,mu=mu,ds=dens,v=v,der=der,nu=nu,
                errors=errors,area_der=area_der,mean=[analytic.tolist(),direct.tolist()])


def merged_pairs(data,states,hard,speed,c,r,count):
    frames=[s['F'] for s in states]
    merged={k:np.concatenate([f[k] for f in frames]) for k in frames[0] if k in ('X','N')}
    P=hard['X'].copy();B,Bp,D=speed.read(P[:,2])
    if np.any(B!=0) or np.any(Bp!=0):raise ArithmeticError('The hard cap or waist enters the physical speed variation')
    P[:,2]+=D@c
    x,n,rows=parent.old.pairs(merged,(P,hard['N']),r,count)
    base_z=np.r_[np.concatenate([d['W'][0,:,2] for d in data]),hard['X'][:,2]]
    normal=np.concatenate([d['N0'] for d in data]+[hard['N']])
    Ncur=np.concatenate([f['N'] for f in frames]+[hard['N']])
    if np.max(abs(Ncur-n))>2e-12:raise ArithmeticError('A reflected endpoint has a different signed orientation')
    load=[];read=[]
    for loss,i,j,sg,ray in rows:
        nn=len(x);ip=i%nn;jp=j%nn;le=np.where(i<nn,1.,-1.);ri=np.where(j<nn,1.,-1.)
        V,_,D=speed.read(base_z[ip]);_,_,D2=speed.read(base_z[jp])
        m=normal[ip,2];v=1+V@c;nu=np.sqrt(np.sum(normal[ip,:2]**2,axis=1)+(m/v)**2)
        Ndot=(m*m/(nu**2*v**3))[:,None]*Ncur[ip];Ndot[:,2]-=m/(nu*v*v);Ndot[:,2]*=le
        rowsD=-ray[:,2,None]*(le[:,None]*D-ri[:,None]*D2)-sg*r*np.einsum('ij,ij->i',ray,Ndot)[:,None]*V
        load.append(rowsD);read.append(loss)
    return load,read,dict(X=P,N=hard['N'])


def mesh_state(d,speed,c):
    m=d['mesh_data'];X=m['X'].copy();N=m['N'].copy()
    V,_,D=speed.read(X[:,2]);X[:,2]+=D@c;N[:,2]/=1+V@c;N/=np.linalg.norm(N,axis=1)[:,None]
    return X,N,m['F']


def make_model(data,states,contact,speed,c,cfg,r):
    da=np.mean([s['area_der'] for s in states[-2:]],axis=0)
    if da[-1]<=.005:raise ArithmeticError('The true area root lost its measured conditioning')
    P=np.vstack((np.eye(speed.n),-da[:-1]/da[-1]))
    rows=[];rhs=[]
    def add(v,target,z):
        v=np.atleast_2d(v);rhs.extend(np.broadcast_to(target,len(v)));rows.extend(np.column_stack((v@P,np.broadcast_to(z,len(v)))))
    peaks=[np.max(abs(s['F']['K'])) for s in states]
    worst=max(peaks);excess=max(worst-1/r,.0001)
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
    integral=speed.read(np.array([100.]))[2][0]
    add(integral,.018-c@integral,0.);add(-integral,.018+c@integral,0.)
    eye=np.eye(len(c))
    add(eye,.14-c,0.);add(-eye,.14+c,0.)
    A=np.asarray(rows);b=np.asarray(rhs);n=speed.n
    target=linprog(np.r_[np.zeros(n),-1.],A_ub=A,b_ub=b,bounds=[(-cfg['trust'],cfg['trust'])]*n+[(0.,1.)],method='highs')
    if not target.success:return None,None,dict(status=target.message)
    direction=target.x[:-1];eta=target.x[-1]
    # Keep almost all achieved progress while minimizing the total size of the speed change.
    ext=np.column_stack((A[:,:-1],np.zeros((len(A),n))))
    improve=linprog(np.r_[np.zeros(n),np.ones(n)],A_ub=np.vstack((ext,np.c_[np.eye(n),-np.eye(n)],np.c_[-np.eye(n),-np.eye(n)])),
        b_ub=np.r_[b-A[:,-1]*.99*eta,np.zeros(2*n)],bounds=[(-cfg['trust'],cfg['trust'])]*n+[(0.,None)]*n,method='highs')
    if improve.success:direction=improve.x[:n];eta*=.99
    return direction,P@direction,dict(status=target.message,progress=float(eta),rows=len(A),columns=n,area_denominator=float(da[-1]))


def main(cfg,src,out):
    begin=time.perf_counter();records=[]
    def emit(tag,**v):
        row=dict(tag=tag,seconds=time.perf_counter()-begin,**v);records.append(row)
        (out/'summary.json').write_text(json.dumps(records,allow_nan=False))
        print('REGISTERED_AREA_ELIMINATED_FOCAL',tag,json.dumps(row,allow_nan=False),flush=True)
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
        co=rooted(data,speed,np.zeros(speed.n))
        if co is None or abs(co[-1]-case['retained_root'])>2e-10:raise ArithmeticError('The actual retained two-quadrature area root changed')
        old_spec=None
        def read(c):
            s=[state(d,c) for d in data]
            cs=merged_pairs(data,s,hard,speed,c,r,cfg['contact_count'])
            return s,cs
        def metrics(s,C):
            return dict(k=[float(abs(t['F']['K']).max()) for t in s],g=[float(abs(t['mu']).max()) for t in s],
                        area=[t['errors'].tolist() for t in s],ball=[float(v.max()) for v in C[1]],mean=[t['mean'] for t in s])
        states,contact=read(co);old=metrics(states,contact)
        emit('area_closed_start',index=j,control=co.tolist(),**old)
        all_checks=[]
        def short_test(s,cloud):
            worlds=[dict(W=t['W'],N=t['F']['N'],x=d['x']) for t,d in zip(s,data)]
            return all_pairs.ordered_chords(worlds,cloud,r)
        first_short=short_test(states,contact[-1]);all_checks.append(dict(stage='base',**first_short))
        (out/f'all-two-endpoint-normal-chords-{j}.json').write_text(json.dumps(all_checks,allow_nan=False))
        for step in range(cfg['steps']):
            direction,lin,summary=make_model(data,states,contact,speed,co,cfg,r)
            emit('local_model',index=j,stage=step,**summary)
            if direction is None or summary['progress']<1e-6:break
            accepted=False
            for alpha in cfg['amplitudes']:
                new=rooted(data,speed,co[:-1]+alpha*direction)
                if new is None:continue
                dz=float(speed.read(np.array([100.]))[2][0]@new)
                if speed.rule(new)<.60 or abs(dz)>.018+1e-14:continue
                nxt=[state(d,new) for d in data]
                ks=np.array([abs(s['F']['K']).max() for s in nxt]);gs=np.array([abs(s['mu']).max() for s in nxt])
                oldK=np.asarray(old['k']);oldG=np.asarray(old['g'])
                if max(ks)>max(oldK)+1e-9 or np.any(ks>np.maximum(oldK+.0005,1/r)) or np.any(gs>oldG+.0007):
                    emit('geometric_rejection',index=j,stage=step,alpha=alpha,k=ks.tolist(),g=gs.tolist());continue
                cc=merged_pairs(data,nxt,hard,speed,new,r,cfg['contact_count'])
                now=metrics(nxt,cc);ob=max(old['ball']);nb=max(now['ball'])
                if np.any(np.asarray(now['ball'])>np.maximum(0.,np.asarray(old['ball'])+2.e-8)) or not (max(ks)<max(oldK)-1.e-5 or nb<ob-1.e-7 or max(gs)<max(oldG)-1.e-4):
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
                if short_peak(actual_short)>max(1/r,short_peak(base_short)+.0007):
                    emit('short_chord_rejection',index=j,stage=step,alpha=alpha,old=short_peak(base_short),new=short_peak(actual_short));continue
                all_checks.append(dict(stage=step,**actual_short));co,states,contact,old,old_spec=new,nxt,cc,now,sp
                old_pl=pl.copy();pl=pl.tolist()
                emit('accepted',index=j,stage=step,alpha=alpha,minimum_speed=float(speed.rule(co)),
                     signed_upper_translation=dz,root_residual=float(np.mean([nxt[-2]['errors'][0],nxt[-1]['errors'][0]])),
                     spectrum=sp.tolist(),pl_area=pl,short_peak=short_peak(actual_short),**now)
                np.savez_compressed(out/f'area-level-speed-controls-{j}-{step}.npz',coeff=co,knots=speed.knots,root_band=speed.root_band,time=case['time'])
                for k,(s,d,m) in enumerate(zip(nxt,data,systems)):
                    f=s['F'];np.savez_compressed(out/f'area-level-final-world-{j}-{k}.npz',x=d['x'],u=d['u'],W=s['W'],G=f['G'],II=f['II'],N=f['N'],K=f['K'],reference_G=d['reference_G'])
                    np.savez_compressed(out/f'area-level-final-mesh-{j}-{k}.npz',**m)
                accepted=True;break
            if not accepted:break
        (out/f'all-two-endpoint-normal-chords-{j}.json').write_text(json.dumps(all_checks,allow_nan=False))
    emit('complete')

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
