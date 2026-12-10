"""Finite positive vertical changes on a saved physical movie, with the same actual initial metric."""
from pathlib import Path
import json
import sys
import numpy as np
import clarabel
from scipy import sparse
from scipy.interpolate import BSpline
from r940_release_one_actual_initial_metric_on_the_repaired_whole_forward_cap_movie_with_integral_rolling_chord_guards import Movie
from r940_locate_the_actual_registered_spherical_ball_feet_and_integrate_their_second_order_normal_chord_without_position_subtraction import Patched,scan
from r940_correct_the_actual_extended_cap_in_both_finite_tangent_gram_cones_with_local_focal_loads_and_its_whole_area_response import price,inverse_frame

class Profile:
    def __init__(self,times):
        self.t=np.array(times)
        self.knots=np.r_[[.030]*4,[.034,.040,.049,.063,.084,.111,.15,.205,.27,.35,.46,.60,.79,1.,1.2],[1.45]*4]
        n=len(self.knots)-4
        coeff=np.eye(n)[:,3:-2];coeff[-2:,-1]=1
        self.B=BSpline(self.knots,coeff,3);self.Bd=self.B.derivative()
        self.n=coeff.shape[1];self.anti=self.B.antiderivative()
    def basis(self,z):
        q=np.clip(abs(z),self.knots[3],self.knots[-4])
        return self.B(q),self.Bd(q)*np.sign(z)[...,None]
    def integral_basis(self,z):
        z=np.abs(z);q=np.clip(z,self.knots[3],self.knots[-4])
        return self.anti(q)-self.anti(self.knots[3])+np.maximum(z-self.knots[-4],0)[...,None]*self.B(self.knots[-4])
    def time(self,t):
        j=int(np.clip(np.searchsorted(self.t,t,side='right')-1,0,len(self.t)-2))
        a=np.clip((t-self.t[j])/(self.t[j+1]-self.t[j]),0.,1.)
        w=np.zeros(len(self.t));w[j]=1-a;w[j+1]=a
        return w[1:]
    def position(self,X,c,order=8):
        z=X[:,0,2];w,g=self.basis(z);v=1+w@c;dv=g@c
        if np.min(v)<=0:raise ValueError('nonpositive vertical derivative squared')
        h=np.sqrt(v);result=X.copy();acc=np.zeros_like(z);zz=abs(z)
        gq,gw=np.polynomial.legendre.leggauss(order)
        cuts=np.unique(np.r_[0.,self.knots,max(zz.max(),self.knots[-1])])
        for lo,hi in zip(cuts[:-1],cuts[1:]):
            ids=np.flatnonzero(zz>lo)
            edge=np.minimum(zz[ids],hi);mid=(edge+lo)/2;half=(edge-lo)/2
            xx=mid[:,None]+half[:,None]*gq
            B,_=self.basis(xx);acc[ids]+=half*(np.sqrt(1+B@c)@gw)
        result[:,0,2]=np.sign(z)*acc
        a,b=X[:,1,2],X[:,2,2]
        result[:,1:,2]*=h[:,None]
        result[:,3:,2]+=(dv/(2*h))[:,None]*np.column_stack((a*a,a*b,b*b))
        return result

class Guard(Patched):
    def __init__(self,M,basis,C):
        self.M=M;self.reg=self;self.S=M.S;self.P=basis;self.C=C
    def evaluate(self,t,y,u):
        return self.P.position(self.M.evaluate(t,y,u),self.P.time(t)@self.C,12)
    def value(self,t,y,u,patched):return self.evaluate(t,y,u)

def pk(A):return np.stack(((A[...,0,0]+A[...,1,1])/2,(A[...,0,0]-A[...,1,1])/2,A[...,0,1]),axis=-1)
def err(A):return abs(np.linalg.eigvalsh(A)-1).max(axis=-1)
def outer(v):return v[...,None]*v[...,None,:]

class Slice:
    def __init__(self,X,L):
        self.X=X;T=X[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        if np.median(np.einsum('ni,ni->n',N,X[:,0]))<0:N*=-1
        H=np.einsum('nij,nj->ni',X[:,3:],N)
        II=np.stack((H[:,0],H[:,1],H[:,1],H[:,2]),axis=-1).reshape(-1,2,2)
        E=L@T;self.A=E@E.swapaxes(-1,-2);self.P=outer(E[:,:,2]);self.B=L@II@L.swapaxes(-1,-2)
        self.nz=N[:,2];self.z=X[:,0,2];self.b=(X[:,0,:2]*N[:,:2]).sum(axis=1)
    def evaluate(self,prof,c,r):
        w,g=prof.basis(self.z);v=1+w@c;d=g@c
        G=self.A+(v-1)[:,None,None]*self.P;L=inverse_frame_from_gram(G)
        s=np.sqrt((1-self.nz**2)*v*v+self.nz**2*v)
        B=(v[:,None,None]*self.B+(.5*d*self.nz)[:,None,None]*self.P)/s[:,None,None]
        return err(G),r*abs(np.linalg.eigvalsh(L@B@L.swapaxes(-1,-2))).max(axis=1)
def inverse_frame_from_gram(G):return np.linalg.inv(np.linalg.cholesky(G))

class Table:
    def __init__(self,M,P,n,m,times,shift):
        self.M=M;self.prof=P;self.ts=np.asarray(times);self.r=M.working_radius
        y,u=np.meshgrid(np.unique(np.r_[0.,(np.arange(n)+shift)/n,np.arange(4,512,17)/512,.029998956703125,.3559217059375,1-4e-7]),
            np.unique(np.r_[(np.arange(m)+shift*.39)*2*np.pi/m,4.377176546121357,1.7989391243709782,4.747598626718759]),indexing='ij')
        self.y=y.ravel();self.u=u.ravel();data=[[] for t in self.ts]
        for j in range(0,len(self.y),110):
            y=self.y[j:j+110];u=self.u[j:j+110]
            for a,t in enumerate(self.ts):data[a].append(M.evaluate(float(t),y,u))
        data=[np.concatenate(d) for d in data];self.left=data[0]
        L=inverse_frame(self.left[:,1:3]);self.rows=[Slice(x,L) for x in data]
        S=M.Z.sample(np.array([.5]),np.zeros(1));ep=S.parent.source.patch.ep
        L0=inverse_frame(M.poles(0.,ep));self.poles=[]
        for t in self.ts:
            E=L0@M.poles(t,ep);self.poles.append((E@E.T,outer(E[:,2])))
    def values(self,C):
        ee=[];ff=[];poles=[]
        for t,o,(A,B) in zip(self.ts,self.rows,self.poles):
            c=self.prof.time(t)@C;g,f=o.evaluate(self.prof,c,self.r)
            ee.append(g);ff.append(f);poles.append(max(err(A+x*B) for x in np.r_[c,0.]))
        return np.asarray(ee),np.asarray(ff),np.asarray(poles)

def propose(P,C,worksets,radius):
    n=C.size;blocks=[];rhs=[];cones=[]
    def put(M,b,cone):
        blocks.append(sparse.csc_matrix(M));rhs.extend(np.ravel(b));cones.append(cone)
    def cone(m,ds,dt,extra):
        col=pk(ds)[:,:,None]*dt[:,None,:]
        A=np.zeros((3,n+2));A[:,:n]=-col.sum(axis=0);A[:,n:]=-extra
        put(A,pk(m),clarabel.SecondOrderConeT(3))
    zero=np.zeros((3,2));mg=zero.copy();mg[0,0]=1;kg=zero.copy();kg[0,1]=1
    for table,indices in worksets:
        for j,(t,inds) in enumerate(zip(table.ts,indices)):
            if t==0:continue
            inds=np.asarray(sorted(inds),dtype=int)
            o=table.rows[j];wt=P.time(t);c=wt@C
            w,d=P.basis(o.z[inds]);cur=1+w@c;der=d@c
            vv=wt[None,:,None]*w[:,None,:];vd=wt[None,:,None]*d[:,None,:]
            A,B,z,nz=o.A[inds],o.B[inds],o.P[inds],o.nz[inds]
            integrated=P.integral_basis(o.z[inds])
            gl=max(.42,1+min(0.,c.min())-radius);gu=min(1.6,1+max(0.,c.max())+radius)
            hs=1/(np.sqrt(gl)+np.sqrt(gu));intercept=np.sqrt(gl)-hs*gl
            for i in range(len(inds)):
                H=A[i]+(cur[i]-1)*z[i];R=H-np.eye(2)
                vals=vv[i].ravel();dv=vd[i].ravel()
                for sign in (-1,1):
                    cone(sign*R,(sign*z[i])[None],vals[None],mg)
                v=cur[i];a=nz[i]**2;lo=max(.42,v-radius);hi=min(1.6,v+radius)
                s=lambda x:np.sqrt((1-a)*x*x+a*x)
                slope=(s(hi)-s(lo))/(hi-lo);ell=s(lo)+slope*(v-lo)
                for sign in (-1,1):
                    rr=sign*table.r
                    m=ell*(A[i]-z[i])+v*s(v)*z[i]+rr*(v*B[i]+.5*der[i]*nz[i]*z[i])
                    ds=(2*(1-a)*v+a)/(2*s(v))
                    D=slope*(A[i]-z[i])+(s(v)+v*ds)*z[i]+rr*B[i]
                    cone(m,np.stack((D,.5*rr*nz[i]*z[i])),np.stack((vals,dv)),kg)
                height=o.z[inds[i]];horizontal=o.b[inds[i]]
                zn=np.sign(height)*nz[i];L=abs(height)
                bi,bs=(intercept,hs) if horizontal>=0 else (.5,.5)
                zi,zs=(intercept,hs) if zn>=0 else (.5,.5)
                den=np.sqrt((1-a)*v+a);rate=(1-a)/(2*den)
                Iz=L+integrated[i]@c
                sup=horizontal*(bi+bs*v)+zn*(zi*L+zs*Iz)-table.r*den
                dSup=(horizontal*bs-table.r*rate)*vals+zn*zs*(wt[:,None]*integrated[i]).ravel()
                put(np.r_[-dSup,0.,0.][None],[sup],clarabel.NonnegativeConeT(1))
            A,Z=table.poles[j]
            for k in range(P.n):
                vals=np.zeros_like(C);vals[:,k]=wt
                for sign in (-1,1):cone(sign*(A+c[k]*Z-np.eye(2)),(sign*Z)[None],vals.reshape(1,-1),mg)
    for sign in (-1,1):
        tail=sparse.csr_matrix((n,2))
        A=sparse.hstack((sign*sparse.eye(n),tail))
        b=np.minimum(radius, .6-C.ravel() if sign==1 else .58+C.ravel())
        put(A,b,clarabel.NonnegativeConeT(n))
    extra=np.zeros((2,n+2));extra[:,n:]=-np.eye(2);put(extra,[0.,0.],clarabel.NonnegativeConeT(2))
    penalty=sparse.diags(np.r_[np.full(n,.001),0.,0.],format='csc')
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=100
    sol=clarabel.DefaultSolver(penalty,np.r_[np.zeros(n),1.,6.],sparse.vstack(blocks,format='csc'),np.asarray(rhs),cones,settings).solve()
    if str(sol.status) not in ('Solved','AlmostSolved'):return None
    return np.asarray(sol.x[:n]).reshape(C.shape)

def active(E,F,n):
    return [set(np.argsort(e)[-n:])|set(np.argsort(f)[-n:]) for e,f in zip(E,F)]

def stats(result):
    E,F,p=result
    return max(float(E.max()),float(p.max())),float(F.max())
def merit(pair):
    g,f=pair
    return g+5*max(0.,f-.998)
def input_controls(M):
    return np.unique(np.r_[0.,.034,.064,.07942,.101,.132,.15,.1575,.16125,.16275,M.end])
def trace_lower(T):
    best=(-1.,)
    for t,o in zip(T.ts,T.rows):
        norm=o.P.trace(axis1=1,axis2=2);good=norm>1e-15
        val=np.zeros(len(norm))
        val[good]=abs(o.A[good].trace(axis1=1,axis2=2)-(o.A[good]*o.P[good]).sum(axis=(1,2))/norm[good]-1)
        i=int(val.argmax())
        if val[i]>best[0]:best=(float(val[i]),float(t),float(T.y[i]),float(T.u[i]))
    return best
def independent(M,P,T,C,takeballs):
    rows=[];guard=Guard(M,P,C);checked=0.;initball=None;highest=0.
    for j,(t,orig) in enumerate(zip(T.ts,T.rows)):
        c=P.time(t)@C
        Y=P.position(orig.X,c,10)
        small=orig.X[::max(1,len(orig.X)//36)]
        check=P.position(small,c,16)
        checked=max(checked,float(abs(Y[::max(1,len(orig.X)//36),0]-check[:,0]).max()))
        row,e,k=price(np.stack((T.left,Y)),T.r,takeballs)
        g,f=orig.evaluate(P,c,T.r)
        highest=max(highest,float(abs(e-g).max()),float(abs(k[-1]-f).max()))
        A,Z=T.poles[j];row['peak']=max(row['peak'],max(err(A+x*Z) for x in np.r_[c,0.]))
        h=int(f.argmax());row['focal_site']=[float(T.y[h]),float(T.u[h])]
        if takeballs:
            raw=max(x[0] for x in row['held_ordinary_and_opposite'])
            if raw>=1.000003:
                if initball is None:initball=scan(guard,0.,T.left,T.y,T.u,guard.seam(0.),True)
                fixed=scan(guard,float(t),Y,T.y,T.u,guard.seam(t),True)
                row['corrected_ordinary']=max(fixed['stable'],initball['stable'])*T.r/(M.S.world.D/10)
            else:row['corrected_ordinary']=raw
        rows.append(row)
    if highest>4e-8 or checked>8e-10:raise ArithmeticError(('independent world versus finite pencils or height integral',highest,checked))
    return rows,checked,highest

def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Movie(root,aux);M.working_radius=.206213
    from r940_release_one_actual_initial_metric_on_the_repaired_whole_forward_cap_movie_with_integral_rolling_chord_guards import report
    if report(aux,'directed-initial-diameter-and-two-measured-focal-thresholds.json')['physical_initial_upper']>=10*M.working_radius:raise ArithmeticError('initial diameter gate')
    P=Profile(input_controls(M))
    C=np.zeros((len(P.t)-1,P.n));W=Table(M,P,19,31,P.t,.257)
    ht=np.unique(np.r_[P.t,(P.t[1:]+P.t[:-1])/2,.15975,.160194809375])
    H=Table(M,P,25,37,ht,.649)
    priceW=W.values(C);priceH=H.values(C)
    wids=active(*priceW[:2],7);hids=active(*priceH[:2],3)
    def rank(a,b):
        x,y=stats(a);u,v=stats(b)
        return max(x,u),max(y,v)
    parent=rank(priceW,priceH);cur=parent;hist=[];series=[C.copy()];trust=.075
    print('VERTICAL TRUE COMPLETE-PENCIL PARENT',parent,'FIXED TRANSVERSE RATIOS',trace_lower(W),trace_lower(H),flush=True)
    for i in range(15):
        dx=propose(P,C,[(W,wids),(H,hids)],trust)
        if dx is None:trust*=.55;continue
        options=[];allhits=[]
        for power in range(6):
            k=2.**-power;trial=C+k*dx
            if trial.min()<-.580000001 or trial.max()>.600000001:continue
            a=W.values(trial);b=H.values(trial);v=rank(a,b)
            for ids,meas in ((wids,a),(hids,b)):
                for q,indices in enumerate(active(*meas[:2],2)):ids[q].update(indices)
            if v[1]>max(parent[1],.99995)+5e-9 or merit(v)>=merit(cur)-2e-8:continue
            options.append((merit(v),power,trial,v))
        if not options:
            trust*=.55
            if trust<.00045:break
            continue
        _,power,C,cur=min(options,key=lambda x:x[0]);hist.append([i,power,*cur]);series.append(C.copy())
        np.savez_compressed(out/('actual-vertical-step-%02d.npz'%len(hist)),coeff=C,times=P.t,knots=P.knots)
        print('NEW ACTUAL VERTICAL MOVIE',hist[-1],flush=True);trust=min(.09,1.18*trust)
    ts=np.unique(np.r_[np.linspace(0,M.end,25),ht,ht[1:]*.73+ht[:-1]*.27,.15375,.1617,.1631,M.end])
    fine=Table(M,P,43,61,ts,.413)
    candidates=[]
    for j,c in enumerate(series):
        E,F,poles=fine.values(c);spectral,focus=stats((E,F,poles))
        candidates.append((j,spectral,focus,float(c.min()),float(c.max())))
    order=sorted(range(1,len(series)),key=lambda j:merit(candidates[j][1:3]))
    inspections=[];best=None
    for j in [0]+order[:4]:
        c=series[j];rows,diff,check=independent(M,P,fine,c,True)
        geom=(max(max(q['focal']) for q in rows),min(min(q['support']) for q in rows),
              max(q['corrected_ordinary'] for q in rows),min(v[1] for q in rows for v in q['held_ordinary_and_opposite']))
        g=max(q['peak'] for q in rows)
        inspections.append(dict(candidate=j,geometry=geom,peak=g,rows=rows,integral_error=diff,finite_identity_error=check))
        if j and geom[0]<1 and geom[1]>0 and geom[2]<1.000003 and geom[3]>.999997 and (best is None or g<best[1]):
            best=(j,g)
            np.savez_compressed(out/'selected-positive-vertical-complete-cap.npz',coeff=c,times=P.t,knots=P.knots,end=M.end)
        print('COMPLETE PHYSICAL VERTICAL AUDIT',j,geom,g,diff,check,flush=True)
    result=dict(end=M.end,work_parent=parent,work_history=hist,measured_transverse_floor=trace_lower(fine),
                fine_states=candidates,fine_times=ts.tolist(),selections=inspections,selected=best)
    (out/'complete-vertical-finite-pencils-and-independent-geometry.json').write_text(json.dumps(result))
    print('SELECTED ACTUAL FULL VERTICAL CAP',best,result['measured_transverse_floor'],len(ts),len(fine.y),flush=True)

if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
