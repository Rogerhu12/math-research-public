"""Change full spherical worlds, material maps and an explicit global SPD tensor on the same material sphere."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from scipy.spatial.transform import Rotation
import r940_enclose_the_joint_time_and_angle_jacobian_of_the_spherical_movie_with_its_two_certified_marked_ends as prev

movie=prev.movie;core=movie.core;joint=core.joint;free=core.free


def sym(U,value):
    return (U*value[:,None,:])@U.transpose(0,2,1)


class TargetGrid(core.Grid):
    def prepare(self,coeffs,seed_worlds,degree):
        self.A0=self.A.copy();self.B0=self.B.copy()
        rows=[]
        for co,world in zip(coeffs,seed_worlds):
            logs,_,_,pack=self.evaluate(co,world)
            rows.append(sym(pack[4],logs))
        rows.append(np.broadcast_to(np.eye(2),rows[0].shape))
        self.matrices=np.stack(rows,axis=1)
        self.features=core.smooth.basis(self.n,degree)[0]

    def set_metric(self,weights):
        q=self.features@weights.T
        Q=np.einsum("ni,nijk->njk",q,self.matrices)
        val,U=np.linalg.eigh(Q)
        S=sym(U,np.exp(-val/2))
        self.A=self.A0*S[:,0,0,None]+self.B0*S[:,1,0,None]
        self.B=self.A0*S[:,0,1,None]+self.B0*S[:,1,1,None]
        self.spec_frame=S
        self.metric_eigen=val
        self.metric_axes=U

    def target_derivative(self,V):
        val,U=self.metric_eigen,self.metric_axes
        tangent=U.transpose(0,2,1)@self.spec_frame@V
        rotated=U[:,None].transpose(0,1,3,2)@self.matrices@U[:,None]
        a=(val[:,1]+val[:,0])/2;b=(val[:,1]-val[:,0])/2
        ratio=np.ones_like(b);good=b>1e-8;ratio[good]=np.sinh(b[good])/b[good]
        divided=np.exp(a)*ratio
        F=np.exp(val)[:,:,None]*np.eye(2)[None]
        F[:,0,1]=F[:,1,0]=divided
        d=-np.einsum('nai,nsab,nab,nbi->nis',tangent,rotated,F,tangent,optimize=True)
        return (d[:,:,:,None]*self.features[:,None,None,:]).reshape(len(V),2,-1)


def main():
    c=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda n:np.load(next(root.rglob(n)))
    raw=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    power_parent=c.get('relative_center_parent')
    repaired=None
    if c.get('balanced_weight',0)>0:
        import r940_apply_actual_balanced_frame_loads_to_the_parallel_spherical_movie_with_a_common_full_tensor as balanced
        repaired=get('continuous-contact-candidates-and-real-parallel-repair-of-the-full-tensor-sphere.npz')
    if power_parent:
        import r940_solve_the_covariant_relative_power_center_and_its_actual_material_metric_loads_on_the_sphere as center
        parent_result=get(c.get('relative_center_member','physical-and-registered-sphere-with-independent-odd-and-even-interior-time-modes.npz'))
        physical0=parent_result['seed'].copy()
        physical=parent_result['physical'].copy()
        field=parent_result['field'];axes=parent_result['axes']
        assert repaired is not None and len(physical)==5
        assert np.array_equal(repaired['axes'],axes) and np.array_equal(repaired['field'],field)
        assert float(repaired['offset'])==float(parent_result['offset'])
        marks=dict(directions=repaired['marked'],weights=repaired['weights'])
    else:
        st=get('both-physical-ends-interior-and-the-complete-material-path.npz')
        data=get('all-time-smooth-material-volume-map-with-the-two-strict-endpoints.npz')
        marks=get('literal-physical-movie-and-its-registered-ends.npz')
        if repaired is not None:parent_result=get('global-spherical-tensor-and-real-joint-physical-movie.npz')
        physical0=np.stack([st[k] for k in ('initial','terminal','middle')])
        physical=parent_result['physical'].copy() if repaired is not None else physical0.copy()
        field=data['field'];axes=st['axes']
        assert np.array_equal(marks['angular'],field[1]) and np.array_equal(axes,data['axes'])
    L=int(np.sqrt(field.shape[1]))-1
    def clock(t):
        return (1-t)*field[0]+t*field[1]+t*(1-t)*np.einsum('j,jab->ab',np.cos(np.arange(len(field)-2)*np.arccos(2*t-1)),field[2:])
    m=joint.Model(6);m.centers=list(np.split(axes,np.cumsum([2*k+1 for k in range(6)])))
    pts,ws=joint.quad(c['quad']);mt=m.tab(pts);tab=free.first.last.RawGeometry(axes,pts).B
    ref=tab@raw['coeff'][0];don=raw['donor']
    _,_,A,M,_=free.geo.moments(ref,np.zeros_like(ref),tab@don,ws,0.,0.,True)
    def section(coeff,shift=True):
        off=float(bal["offset"])+(float(repaired["offset"]) if shift and repaired is not None else 0.)
        return free.prev.Section(m,coeff,off,mt,ws,don,[M,M*M-4*np.pi*A])
    shape_count=len(c['shape_columns']);map_count=shape_count-1
    def blend(t):
        if shape_count==3:return np.array([1-t,t,4*t*(1-t)])
        return balanced.physical_time_weights(t,shape_count)
    contact_times=[]
    if repaired is not None:
        for sgn in (0,1,2):
            a=repaired['contacts'][repaired['contacts'][:,0]==sgn]
            contact_times.extend(a[np.argsort(a[:,-1])[:2],1])
    times=np.unique(np.r_[c['times'],contact_times]);at=np.linspace(0.,1.,c['audit_times'])
    ref_times=np.array(c['tensor_sections']);rc=[clock(t) for t in ref_times];rs=[section(np.array([1-t,t,4*t*(1-t)])@physical0,False) for t in ref_times]
    target=np.zeros((len(ref_times)+1,(c['degree']+1)**2));target[-2,0]=.5
    if repaired is not None:target=parent_result["target"].copy()
    nm=(c['angle_degree']+1)**2;angles=parent_result["material"].copy() if repaired is not None else np.zeros((2,nm,3))
    if power_parent and angles.shape[1]!=nm:
        assert nm<=len(field[0]) and angles.shape[1]<nm
        expanded=np.zeros((len(angles),nm,3))
        expanded[:,:angles.shape[1]]=angles
        angles=expanded
    if shape_count==5 and not power_parent:
        saved=get("further-actual-shapes-and-material-maps-from-balanced-frame-loads.npz")
        assert np.array_equal(saved["seed"],physical0) and float(saved["offset"])==float(repaired["offset"])
        physical=np.zeros((shape_count,physical.shape[1]));physical[:3]=saved['physical']
        angles=np.zeros((map_count,nm,3));angles[:2]=saved['material']
        target=saved['target'].copy()
    ns=np.array(c['shape_columns']);total=np.cumsum([0,*ns,*([3*nm]*map_count),target.size]);N=int(total[-1])
    sl=[slice(int(i),int(j)) for i,j in zip(total[:-1],total[1:])]
    I=np.eye(49)[1:1+max(ns)];dh=2e-6
    def grid(level,rot):
        n=joint.sphere(level)[0]@Rotation.from_rotvec(rot).as_matrix();g=TargetGrid(n,section(physical0[0],False),L)
        g.prepare(rc,rs,c['degree']);return g
    train=grid(c['work'],[.026,.055,.079]);test=grid(c['audit'],[-.051,.093,.017])
    nmark=core.normalize(marks['directions']);weight=marks['weights']
    if repaired is not None:nmark,weight=repaired['marked'],repaired['weights']
    mark=core.Grid(nmark,section(physical0[0],False),L)
    D=movie.Diameter(m,joint.sphere(3)[0])
    # Physically preserve the signed macro budget on the same literal rays used by the directed witness.
    def coeff(t,ang):
        z=clock(t);z[:nm]+=np.einsum('i,iaj->aj',blend(t)[1:],ang);return z
    def endpoint_motion(P,ang):
        w0=section(P[0]);w1=section(P[1]);mark.x=core.physical(w0,nmark)[1]
        u=core.normalize(mark.H@coeff(1.,ang));y=core.physical(w1,u)[1]
        return np.array([core.smooth_motion(mark.x,y,q,k)[0] for q,k in zip(weight,(1,-1))]),y
    guards=[core.ContactBank(axes) for _ in times]
    if repaired is not None:
        for g,t in zip(guards,times):
            g.points.extend([np.asarray(row[2:5]) for row in repaired['contacts'] if abs(row[1]-t)<.018])
    extra_raw=free.first.last.RawGeometry(axes,joint.sphere(5)[0]@Rotation.from_rotvec([.031,-.026,.145]).as_matrix())
    def evaluate(P,ang,density,exchange=False):
        for g in (train,test):g.set_metric(density)
        ss=[section(blend(t)@P) for t in times]
        if exchange:D.exchange(ss[0])
        diameter=max(D.values(ss[0]));r=.1*diameter+c['radius_slack'];focal=[];e=[];di=[]
        for i,(t,sc) in enumerate(zip(times,ss)):
            if exchange:guards[i].separate(sc,r)
            focal.append(np.min(guards[i].budget(sc)))
            price=train.evaluate(coeff(t,ang),sc);e.append(abs(price[0]).max());di.append(price[1].min())
        ev=[];fv=[];dv=[]
        for t in at:
            sc=section(blend(t)@P);co=coeff(t,ang)
            price=test.evaluate(co,sc);ev.append(abs(price[0]).max());dv.append(price[1].min());fv.append(np.min(extra_raw.budget(sc)))
        motion,_=endpoint_motion(P,ang)
        scores=[max(es)+c['wg']*max(0.,r-min(fs))+c['wm']*max(0.,.3*diameter+c['macro_slack']-min(motion))+50*max(0.,.001-min(js)) for es,fs,js in [(e,focal,di),(ev,fv,dv)]]
        return scores,e,ev,focal,fv,di,dv,motion,diameter,ss
    def center_audit(P,ang,tgt,tag):
        # One full field is defined by the work clocks. All independent clocks
        # are compared to that same field within each material fiber.
        test.set_metric(tgt)
        inputs=np.stack([center.matrix_eigenvalues(test,coeff(t,ang),section(blend(t)@P)) for t in times],axis=1)
        check=np.stack([center.matrix_eigenvalues(test,coeff(t,ang),section(blend(t)@P)) for t in at],axis=1)
        degree=c['center_power'];delta=c['center_delta'];orders=tuple(q for q in (2,8,32,64,128) if q<=degree)
        assert orders[-1]==degree
        centers=[];bounds=[];audits=[]
        for first in range(0,len(inputs),128):
            ix=slice(first,first+128)
            cg,tau,lb,price,_,ratio=center.solve(inputs[ix],orders,delta)
            centers.append(cg);bounds.append(np.stack((tau,lb,price,ratio),axis=1))
            audits.append(center.fixed_prices(check[ix],cg))
        centers=np.concatenate(centers);bounds=np.concatenate(bounds);audits=np.concatenate(audits)
        print('ONE IMPLICIT SMOOTH TENSOR AT EVERY INDEPENDENT MATERIAL SITE',tag,bounds[:,:3].max(axis=0),
              'supporting-ratio min',bounds[:,3].min(),'cross-clock worst',audits.max(),'per-time',audits.max(axis=0).tolist(),flush=True)
        # The saved coordinates of each tensor are in the registered material
        # frames (test.A,test.B); the mathematical definition is covariant.
        np.savez_compressed(out/('actual-implicit-fiber-tensor-'+tag+'.npz'),material=test.n,centers=centers,
                           bounds=bounds,cross_clock=audits,times=times,independent=at,A=test.A,B=test.B)

    hist=[];tries=[];states=[]
    for step in range(c['steps']+1):
        s,e,ev,fo,fa,di,dv,amp,diam,sec=evaluate(physical,angles,target,True)
        dual=0.
        if repaired is not None:
            clocks=[coeff(t,angles) for t in times]
            current_rows=balanced.select(train,clocks,sec,c['balanced_count'])
            load=balanced.BalancedFrameLoads(train,current_rows)
            actual=load.evaluate(clocks,sec)
            assert max(abs(actual-load.x))<2e-9
            dual=float(actual.max())
            print('ACTIVE TRUE FOUR-TIME LOWER LOG PRICES',step,dual,[(row[0],times[row[1]].tolist(),row[3]) for row in sorted(current_rows,key=lambda q:-q[-1])[:3]],flush=True)
            np.savez_compressed(out/('actual-balanced-world-directions-'+str(step)+'.npz'),points=train.n[load.station],ids=np.array([q[1] for q in current_rows]),weights=np.array([q[2] for q in current_rows]),times=times,prices=actual)
        if power_parent:
            pc=center.PhysicalPowerLoads(train,clocks,sec,c['center_count'],c['center_power'],c['center_delta'])
            pcvalue=pc.evaluate(clocks,sec)
            assert np.max(abs(pcvalue-pc.value))<2e-8
            pcmax=float(pcvalue.max())
            print('ACTIVE RELATIVE METRIC FIBERS',step,pc.all_statistics,pc.station[-5:].tolist(),flush=True)
            if step==0:
                print('MINIMIZED TENSOR ENVELOPE DIFFERENCE CHECK',center.assert_derivative(pc.input,pc.center,c['center_power'],c['center_delta']),flush=True)
                center_audit(physical,angles,target,'initial')
        row=[step,*([dual] if repaired is not None else []),*s,max(e),max(ev),min(fo),min(fa),min(di),min(dv),*amp,diam];hist.append(row)
        states.append(np.r_[physical.ravel(),angles.ravel(),target.ravel()])
        print('TRUE COMPLETE POSITIVE TENSOR AND PHYSICAL MOVIE',row,'all independent times',ev,flush=True)
        state_name='further-actual-shapes-and-material-maps-from-balanced-frame-loads.npz' if repaired is not None else 'global-spherical-tensor-and-real-joint-physical-movie.npz'
        if shape_count==5:state_name='physical-and-registered-sphere-with-independent-odd-and-even-interior-time-modes.npz'
        if power_parent:state_name='new-physical-sphere-and-material-map-from-relative-power-tensor-loads.npz'
        if c.get('relative_center_member'):state_name='actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz'
        np.savez_compressed(out/state_name,physical=physical,material=angles,target=target,seed=physical0,field=field,tensor_times=ref_times,
                         times=times,audit_times=at,accepted=states,history=hist,tries=tries,axes=axes,work=e,independent=ev,macro=amp,diameter=diam,offset=0. if repaired is None else repaired["offset"])
        if step==c['steps']:break
        rows=[];rhs=[];nd=N+1
        def add(S,B,grp):
            a=np.pad(S,((0,0),(0,3+int(repaired is not None)+int(bool(power_parent)))))
            if grp is not None:a[:,nd+grp]=-1
            rows.append(a);rhs.extend(B)
        pm=[[(section(sc.c-dh*q),section(sc.c+dh*q),dh) for q in I] for sc in sec]
        if repaired is not None:
            price,derivative=load.evaluate(clocks,sec,pm,nm,sl,ns,N,times)
            add(derivative,-price,3)
            if step==0:
                rng=np.random.default_rng(919);direction=rng.normal(size=N);direction/=np.linalg.norm(direction);eps=2e-6;fd=[]
                for delta in (-eps,eps):
                    pp,aa,tt=perturb(physical,angles,target,delta*direction,sl,ns,nm)
                    fd.append(load.evaluate([coeff(t,aa) for t in times],[section(blend(t)@pp) for t in times]))
                error=np.max(abs((fd[1]-fd[0])/(2*eps)-derivative[:,:N]@direction))
                print('TRUE JOINT PHYSICAL AND MATERIAL FRAME DIFFERENTIAL ERROR',error,flush=True)
                assert error<.002
        if power_parent:
            price,derivative=pc.evaluate(clocks,sec,pm,nm,sl,ns,N,times)
            add(derivative,-price,4)
            if step==0:
                FD=[]
                for t0 in (-eps,eps):
                    pp,aa,_=perturb(physical,angles,target,t0*direction,sl,ns,nm)
                    FD.append(pc.evaluate([coeff(t,aa) for t in times],[section(blend(t)@pp) for t in times]))
                err=np.max(abs((FD[1]-FD[0])/(2*eps)-derivative[:,:N]@direction))
                print('NEW ENVELOPE LOAD WITH THE TRUE PHYSICAL AND ANGULAR DESIGN',err,flush=True)
                assert err<.002
        dp=(np.stack([D.values(sp)-D.values(sm) for sm,sp,z in pm[0][:ns[0]]],axis=1)/(2*dh))
        DD=np.zeros((len(dp),nd));DD[:,sl[0]]=dp;DD[:,N]=-1
        add(DD,diam-D.values(sec[0]),None)
        for i,(t,sc) in enumerate(zip(times,sec)):
            co=coeff(t,angles);curve=blend(t);v=train.evaluate(co,sc)
            # Tangent columns at this section are multiplied by their physical time functions.
            dummy=[np.ones(len(train.n))]*2
            deriv,_,_=train.design(co,sc,pm[i],dummy,with_map=t>0)
            SS=np.zeros((*v[0].shape,nd))
            for j,wt in enumerate(curve):SS[:,:,sl[j]]=wt*deriv[:,:,:ns[j]]
            if t>0:
                for j,wt in enumerate(curve[1:]):SS[:,:,sl[shape_count+j]]=wt*deriv[:,:,len(I):len(I)+3*nm]
            SS[:,:,sl[-1]]=train.target_derivative(v[3][4])
            keep=min(len(train.n),c['active'])
            for sign in (-1,1):
                for eig in range(2):
                    ix=np.argsort(sign*v[0][:,eig])[-keep:]
                    add(sign*SS[ix,eig],-sign*v[0][ix,eig],0)
            if step==0 and i in (0,len(times)//2,len(times)-1):
                rng=np.random.default_rng(451+i);dq=rng.normal(size=N);dq/=np.linalg.norm(dq);h=1.8e-6;tests=[]
                for d in [-h,h]:
                    P,ang,ww=perturb(physical,angles,target,d*dq,sl,ns,nm)
                    train.set_metric(ww);tests.append(train.evaluate(coeff(t,ang),section(blend(t)@P))[0])
                train.set_metric(target);different=np.abs(v[0][:,1]-v[0][:,0])>1e-5
                err=np.max(abs((tests[1]-tests[0])/(2*h)-SS[:,:,:N]@dq)[different])
                print('TRUE PHYSICAL ANGULAR AND TENSOR FRECHET DERIVATIVE',t,err,flush=True);assert err<.003
            need=.1*diam+c['radius_slack'];G=guards[i];ff=G.fields(G.small.B,sc,need);GG=np.zeros((*ff.shape,nd))
            dg=np.stack([(G.fields(G.small.B,y,need)-G.fields(G.small.B,x,need))/(2*z) for x,y,z in pm[i]],axis=2)
            for j,wt in enumerate(curve):GG[:,:,sl[j]]=wt*dg[:,:,:ns[j]]
            GG[:,:,N]=.1*(G.fields(G.small.B,sc,need+.001)-ff)/.001
            add(-GG.reshape(-1,nd),ff.ravel(),1)
        amp,yy=endpoint_motion(physical,angles);dx=np.stack([(core.physical(y,nmark)[1]-core.physical(x,nmark)[1])/(2*z) for x,y,z in pm[0][:ns[0]]],axis=2)
        _,mder,_=mark.design(coeff(1.,angles),sec[-1],pm[-1],weight)
        for j,(k,wt) in enumerate(zip((1,-1),weight)):
            gx=core.smooth_motion(yy,mark.x,wt,k)[1];gm=np.zeros(nd)
            gm[sl[0]]=np.einsum('ni,nik->k',gx,dx);gm[sl[1]]=mder[j,:ns[1]];gm[sl[shape_count]]=mder[j,len(I):len(I)+3*nm];gm[N]=-.3
            add(-gm[None],np.array([amp[j]-.3*diam-c['macro_slack']]),2)
        bounds=[(-c['physical_step'],c['physical_step'])]*int(ns.sum())+[(-c['angle_step'],c['angle_step'])]*(3*nm*map_count)+[(-c['tensor_step'],c['tensor_step'])]*target.size+[(None,None)]+[(0,None)]*(3+int(repaired is not None)+int(bool(power_parent)))
        sol=linprog(np.r_[np.zeros(nd),1.,c['wg'],c['wm'],[c['balanced_weight']] if repaired is not None else [],[c['center_weight']] if power_parent else []],A_ub=csr_matrix(np.vstack(rows)),b_ub=rhs,bounds=bounds,method='highs')
        if not sol.success:print('PHYSICAL TENSOR PROGRAM',sol.message,flush=True);break
        accept=False
        for scale in .5**np.arange(10):
            args=perturb(physical,angles,target,scale*sol.x[:N],sl,ns,nm);trial=evaluate(*args)
            tries.append([step,scale,*trial[0],max(trial[2]),*trial[7],trial[8]])
            accept_cost=trial[0][0]<s[0]-7e-6 and trial[0][1]<s[1]+.012
            if repaired is not None:
                fixed_frames=load.evaluate([coeff(t,args[1]) for t in times],trial[-1]).max()
                rows_new=balanced.select(train,[coeff(t,args[1]) for t in times],trial[-1],c['balanced_count'])
                current_price=max(fixed_frames,max(q[-1] for q in rows_new))
                accept_cost=trial[0][0]+c['balanced_weight']*current_price<s[0]+c['balanced_weight']*dual-7e-6 and trial[0][1]<s[1]+.003
            if power_parent:
                # For the same active sites, the trial's minimized fiber price is at
                # most its value for the current fixed comparison tensor.
                wp=c['center_weight'];wb=c['balanced_weight']
                fc=pc.evaluate([coeff(t,args[1]) for t in times],trial[-1]).max()
                ref_cost=s[0]+wb*dual+wp*pcmax
                accept_cost=trial[0][0]+wb*current_price+wp*fc<ref_cost-7e-6 and trial[0][1]<s[1]+.003
            if accept_cost and min(trial[6])>.0004:
                physical,angles,target=args;accept=True;break
        if not accept:break
    if power_parent:center_audit(physical,angles,target,'final')


def perturb(P,angles,target,z,sl,ns,nm):
    P=P.copy();angles=angles.copy()
    for j in range(len(ns)):P[j,1:ns[j]+1]+=z[sl[j]]
    for j in range(len(angles)):angles[j]+=z[sl[len(ns)+j]].reshape(nm,3)
    return P,angles,target+z[sl[-1]].reshape(target.shape)


if __name__=='__main__':main()
