"""Restore the two terminal data of the archived bounded clock on the unchanged physical meridians."""
import hashlib
import json
import sys
import time
import traceback
from pathlib import Path

import numpy as np
from scipy.optimize import root
import r938_recover_the_moving_meridians_and_common_curvature_with_a_bracket_on_every_true_arclength_spline as recovery

model=recovery.problem
curves=model.curves
model.JointClock.rate=recovery.monotone_rate


def product(ms):
    while len(ms)>1:
        n=2*(len(ms)//2)
        v=ms[1:n:2]@ms[:n:2]
        ms=np.concatenate((v,ms[-1:])) if n<len(ms) else v
    return ms[0]


class FixedClock:
    def __init__(self,obj,V,n):
        self.o=obj;self.V=V
        self.edge=obj.edges(V,n);dx=np.diff(self.edge);mid=(self.edge[1:]+self.edge[:-1])/2
        gauss=dx/(2*np.sqrt(3.))
        self.dt=np.repeat(obj.L*dx/2,2)
        self.x=np.column_stack((mid-gauss,mid+gauss)).ravel()
        self.c=np.concatenate([self.common(x) for x in np.array_split(self.x,max(1,len(self.x)//4000+1))])
        self.wbase=obj.wbas(self.x)@obj.wd(V)
        self.B=None
    def common(self,x):
        a=self.o.rate(0,self.V,x,False)[0];b=self.o.rate(1,self.V,x,False)[0]
        return model.lower_rate(a,b,x)[0]
    def set_windows(self,windows):
        self.windows=np.asarray(windows)
        self.B=self.bumps(self.x)
    def bumps(self,x):
        arr=[]
        for a,b in self.windows:
            t=np.clip((x-a)/(b-a),0.,1.)
            arr.append(64*t**3*(1-t)**3)
        return np.stack(arr,axis=-1)
    def end(self,z):
        # Symmetric commutator-free fourth order Gauss propagator.
        w=self.wbase+self.wbase*(1-self.wbase)*(self.B@z)
        k=(self.c*w).reshape(-1,2)
        lo=.5-np.sqrt(3.)/3;hi=1-lo
        eff=np.column_stack((hi*k[:,0]+lo*k[:,1],lo*k[:,0]+hi*k[:,1])).ravel()
        arg=self.dt*np.sqrt(abs(eff));pos=eff>=0
        co=np.cos(arg);sn=self.dt*np.sinc(arg/np.pi)
        nz=~pos
        if np.any(nz):
            co[nz]=np.cosh(arg[nz]);sn[nz]=self.dt[nz]*np.sinh(arg[nz])/arg[nz]
        M=np.stack((co,sn,-eff*sn,co),axis=-1).reshape(-1,2,2)
        return product(M)[:,1]-[self.o.work.P*self.V[1],-self.o.work.v]
    def derivative(self):
        z=np.zeros(len(self.windows));J=[]
        for j in range(len(z)):
            d=z.copy();d[j]=1e-5;J.append((self.end(d)-self.end(-d))/(2*d[j]))
        return np.stack(J,axis=1)


def orbit(X,Y):
    a=X[...,:2];b=Y[...,:2]
    det=a[...,0]*b[...,1]-a[...,1]*b[...,0]
    return np.sqrt(np.maximum(0,np.sum(a*a+b*b,axis=-1)-2*abs(det)+(abs(X[...,2])-abs(Y[...,2]))**2))


def hard_read(state,s_values,oversample):
    Q=state['state'];rho=state['rho'];L=len(rho);n=L*oversample;theta=2*np.pi*(np.arange(n)+.237)/n
    p=float(state['p0']);v=float(state['v'])
    beta=Q[:,1]/(Q[:,0]*p)
    # These are the actual finite Traces conventions, including the undoubled native Nyquist value.
    f=np.column_stack((Q[:,2:11],beta,rho))
    C=np.fft.rfft(f,axis=0)/L
    if L%2==0:C[-1]/=2
    k=np.arange(len(C))[:,None];shift=np.exp(2j*np.pi*k*.237/n)
    def at(c,j):
        a=np.zeros((n//2+1,c.shape[1]),complex);a[:len(c)]=c*shift*(1j*k)**j
        return np.fft.irfft(a,axis=0,n=n)*n
    Z=[at(C,j) for j in (0,1,2)]
    cp=C[:,-1:].copy();cp[1:]/=(1j*k[1:])
    cp[0]=-2*sum(cp[1:,0]).real
    u0=theta+at(cp,0)[:,0]
    V=[Z[0][:,3:6]-Z[0][:,9,None]*Z[0][:,6:9],
       Z[1][:,3:6]-Z[1][:,9,None]*Z[0][:,6:9]-Z[0][:,9,None]*Z[1][:,6:9],
       Z[2][:,3:6]-Z[2][:,9,None]*Z[0][:,6:9]-2*Z[1][:,9,None]*Z[1][:,6:9]-Z[0][:,9,None]*Z[2][:,6:9]]
    rows=[]
    for s in s_values:
        P=p+v*s;a=p/P;diff=(1-a)*(1+a);b=Z[0][:,9];z=diff/(np.sqrt(1+diff*b*b)+a)
        span=P*z/v
        u=u0+np.arctan2(-b*z,a+z)/v
        X=Z[0][:,:3]+span[:,None]*V[0];Xt=Z[1][:,:3]+span[:,None]*V[1]
        Xtt=Z[2][:,:3]+span[:,None]*V[2]
        N=np.cross(Xt,V[0]);area=np.linalg.norm(N,axis=1);N/=area[:,None]
        A=np.sum(V[0]**2,axis=1);B=np.sum(V[0]*Xt,axis=1);D=np.sum(Xt**2,axis=1)
        b12=np.sum(N*V[1],axis=1);b22=np.sum(N*Xtt,axis=1)
        tr=(A*b22-2*B*b12)/area**2;det=-b12*b12/area**2
        curvature=(np.sqrt(np.maximum(0,tr*tr-4*det))+abs(tr))/2
        if np.min(np.diff(np.r_[u,u[0]+2*np.pi]))<=0:raise ValueError('The actual ruled collar lost its material orientation')
        target=(u+np.pi/2-u[0])%(2*np.pi)+u[0]
        Y=np.column_stack([np.interp(target,np.r_[u,u[0]+2*np.pi],np.r_[v,v[0]]) for v in X.T])
        mark=orbit(X,Y);j=np.argmax(curvature);g=np.argmax(mark)
        rows.append(dict(s=s,n=n,maximum_curvature=curvature[j],theta=theta[j],u=u[j],position=X[j],physical_jets=[V[0][j],Xt[j],V[1][j],Xtt[j]],normal=N[j],
                     paired_mark_lower=mark[g],mark_original_u=u[g],mark_X=X[g],mark_Y=Y[g],
                     minimum_area=float(min(area)),min_height=float(min(X[:,2])),max_radius=float(max(np.linalg.norm(X,axis=1)))))
    return rows


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    op=cfg['operator'];start=time.perf_counter_ns();doc=dict(status='entered',root_levels=[],held=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp'
        p.write_text(json.dumps(curves.plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def read(key):
        f=cfg['input_objects'][key];p=tmp/f['name'];raw=p.read_bytes()
        assert len(raw)==f['bytes'] and hashlib.sha256(raw).hexdigest()==f['sha256']
        if p.suffix=='.json':return json.loads(raw)
        with np.load(p,allow_pickle=False) as z:return {k:z[k].copy() for k in z.files}
    def arch(name,**kw):
        p=out/name;np.savez_compressed(p,**kw);return dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
    def emit(k,v):print(k,json.dumps(curves.plain(v),allow_nan=False),flush=True)
    try:
        old=read('joint');last=read('parent_summary');f=read('physical_0');defs=read('definition');state=read('state');native=read('native')
        if last['worlds'][0]['definition']!=cfg['input_objects']['joint']:raise ValueError('The saved joint definition changed')
        doc['unrepeated_parent_counts']=[dict(iterations=len(z['iterations']),recorded_directions=sum('direction' in j for j in z['iterations']),
                 saved_accepted=[j.get('accepted') for j in z['iterations']]) for z in last['worlds']]
        doc['hard_collar']=[hard_read(state,op['hard_collar'],n) for n in (2,3)]
        emit('REGISTERED_SHOULDER_SCALE_AND_MARK',doc['hard_collar']);save()
        r=curves.joint.sp.NativeRuling.restore(state)
        def hard(n):
            u=np.unique(np.r_[np.arange(n)*2*np.pi/n,0.,np.pi/2]);step=max(1,len(native['X'])//n)
            X=[native['X'][::step]];N=[native['N'][::step]]
            for s in op['hard_collar']:
                W=r.rectangle(s,u)[0];a=np.cross(W[0,1],W[1,0]);a/=np.linalg.norm(a,axis=1)[:,None]
                X.append(W[0,0]);N.append(a)
            return np.vstack(X),np.vstack(N)
        sh=curves.Integrals(old['breaks'],defs['angles'])
        work=curves.Physical(sh,defs,hard(op['work_angles']),op,np.linspace(0.,1.,op['working_stations']))
        obj=model.JointClock(work,f,op);V=old['parameters']
        if abs(obj.L-float(old['normalized_length']))>2e-12:raise ValueError('Normalized length changed')
        F=FixedClock(obj,V,op['selection_cells']);windows=op['root_windows'];F.set_windows(windows)
        target=F.end(np.zeros(len(windows)));J=F.derivative();best=None
        for i in range(len(windows)):
            for j in range(i+1,len(windows)):
                if windows[i][1]>windows[j][0]:continue
                A=J[:,[i,j]]
                if abs(np.linalg.det(A))<=1e-12:continue
                guess=np.linalg.solve(A,-target)
                val=max(abs(guess))+.00001/np.linalg.svd(A,compute_uv=False)[-1]
                if best is None or val<best[0]:best=(val,i,j,guess)
        if best is None:raise ArithmeticError('The curvature multiplier did not have two distinct endpoint modes')
        _,i,j,z=best;ww=[windows[i],windows[j]]
        doc['selected_windows']=ww;doc['initial_high_order_end']=target;doc['selected_J']=J[:,[i,j]];save()
        for n in op['restoration_cells']:
            F=FixedClock(obj,V,n);F.set_windows(ww)
            rr=root(F.end,z,tol=2e-11);z=rr.x
            ev=dict(cells=n,end=F.end(z),amplitude=z.copy(),success=bool(np.max(abs(F.end(z)))<2e-10 and max(abs(z))<1),message=str(rr.message))
            doc['root_levels'].append(ev);save()
            if not ev['success']:raise ValueError('The finite clock recovery did not stay in the multiplier interval')
        final=z.copy();basis=F
        # Four boundary candidates for an independent continuous two-coordinate existence test.
        J0=basis.derivative();slope=-((J0[1,0]+work.v/(work.P*V[1])*J0[0,0])/(J0[1,1]+work.v/(work.P*V[1])*J0[0,1]))
        h=op['parameter_bracket'];d=abs(slope*h)*op['vertical_width']+1e-5
        corners=[]
        for side in (-1,1):
            for sgn in (-1,1):
                q=final+np.array([side*h,side*h*slope+sgn*d])
                e=basis.end(q)
                corners.append(dict(parameters=q,radius=e[0],log_slope_numerator=e[1]+work.v/(work.P*V[1])*e[0]))
        doc['corners']=corners
        real_rate=obj.rate_and_clock
        def revised(V0,x,jac):
            if jac:raise ValueError('The subsequent read requires only the selected actual clock')
            k,rn,w,_=real_rate(V0,x,False);m=model.lower_rate(rn[:,0],rn[:,1],x)[0]
            w=w+w*(1-w)*(basis.bumps(x)@final)
            return w*m,rn,w,None
        obj.rate_and_clock=revised
        doc['definition']=arch('registered-joint-polar-clock-restored-in-two-interior-curvature-windows.npz',
            **old,windows=ww,amplitudes=final,verification_parameters=np.array([c['parameters'] for c in corners]))
        for ind,(m,phase,order,hc) in enumerate(op['held']):
            wcloud=hard(hc)
            rep,field=obj.measure(V,m,phase,order,wcloud);pos=field['pos']
            mark=np.linalg.norm(pos[:,0]-pos[:,1],axis=1);at=int(np.argmax(mark))
            rep.update(axis_mark_lower=mark[at],axis_mark_rho=field['rho'][at],axis_mark_by_rotated_positions=pos[at])
            rep['field']=arch('same-real-meridians-and-restored-bounded-clock-grid-'+str(ind)+'.npz',**field)
            doc['held'].append(rep);save()
        doc['status']='complete';save()
        emit('REGISTERED_TWO_PARAMETER_CLOCK_RESTORATION',dict(roots=doc['root_levels'],end=target,selected_J=doc['selected_J'],
             windows=ww,corners=corners,scope='Independent finite fourth-order roots and monotone bracketing data',definition=doc['definition'],
             held=doc['held'],previous=doc['unrepeated_parent_counts']))
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:emit('REGISTERED_TWO_PARAMETER_CLOCK_FINAL',dict(status=doc['status'],inner_ns=doc['inner_ns'],error=doc.get('error')))
if __name__=='__main__':main()
