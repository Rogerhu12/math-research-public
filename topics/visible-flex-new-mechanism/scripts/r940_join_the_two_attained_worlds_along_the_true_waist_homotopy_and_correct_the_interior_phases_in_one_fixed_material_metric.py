"""Six spatial traces of a cap movie joining the two stored physical endpoints."""
import json
import sys
from pathlib import Path
import numpy as np
import clarabel
from scipy.optimize import minimize_scalar
from scipy import sparse
from r940_measure_the_actual_two_second_forms_and_move_a_whole_cartesian_material_disk_on_the_selected_cap_pair import Chart,FinalPair,Points,TAU
from r940_cover_the_entire_registered_material_disk_with_two_independent_physical_spline_fields_against_both_finite_gram_pencils import cardinal,disk_jets,Lattice,price
from r940_solve_two_finite_gram_pencils_for_independent_local_world_fields_on_the_actual_polar_relabelled_cap_pair import curvature,deriv

def chart_hessian(chart,y,z):
    x,dx,dxx=cardinal(chart.m*z[:,0,None]-chart.shape[:,0])
    b,db,dbb=cardinal(chart.m*z[:,1,None]-chart.shape[:,1])
    t=np.clip(y/.24,0,1);h=t**3*(10-15*t+6*t*t)
    hp=30*(t*(1-t))**2/.24;hpp=60*t*(1-t)*(1-2*t)/.24**2
    H=np.stack((np.stack((dxx*b,dx*db),axis=1),np.stack((dx*db,x*dbb),axis=1)),axis=1)
    g=chart.m*np.stack((dx*b,x*db),axis=1)
    dh=-2*hp[:,None]*z
    raw=x*b-chart.B0
    ddh=4*hpp[:,None,None]*z[:,:,None]*z[:,None,:]-2*hp[:,None,None]*np.eye(2)
    return (h*chart.m**2)[:,None,None,None]*H+dh[:,:,None,None]*g[:,None]+dh[:,None,:,None]*g[:,:,None]+ddh[:,:,:,None]*raw[:,None,None]

def normalized(X,T,H,J,A):
    P=J@T
    Q=np.einsum('nai,nijk,nbj->nabk',J,H,J,optimize=True)
    return np.concatenate((X[:,None],P,np.stack((Q[:,0,0],Q[:,0,1],Q[:,1,1]),axis=1)+A@T),axis=1)

def ends(pair,chart,C,y,u):
    if np.max(y)>.999:y=y.astype(np.longdouble);u=u.astype(np.longdouble)
    d=pair.d;s=slice(None);p=Points(d.p,y,u);z,P,Q,xx,xy,yy=disk_jets(p,d,s)
    J=np.asarray(np.stack((P,Q),axis=1),float);A=np.asarray(np.stack((xx,xy,yy),axis=1),float)
    X,T,H=pair.jets(y,u,positions=True)
    left=normalized(X[0],T[0],H[0],J,A)
    if not C.any():return left,normalized(X[1],T[1],H[1],J,A)
    z,B,g=chart.basis(y,u);v=B@C;K=np.asarray(np.eye(2)+g@C,float)
    dd=np.asarray(chart_hessian(chart,y,z)@C,float)
    Y=y-2*np.einsum('ni,ni->n',z,v)-np.einsum('ni,ni->n',v,v)
    U=u+np.arctan2(z[:,0]*v[:,1]-z[:,1]*v[:,0],np.einsum('ni,ni->n',z,z+v))
    if Y.min() < -2.e-14 or Y.max()>=1:raise ValueError('chart escaped')
    X,T,H=pair.jets(np.maximum(0,Y),U,positions=True)
    D=K@T[1]
    HH=np.einsum('nai,nijk,nbj->nabk',K,H[1],K,optimize=True)+np.einsum('nabj,njk->nabk',dd,T[1])
    return left,normalized(X[1],D,HH,J,A)

def lift_waist(p,y,w,delta):
    a,r,ry,ap=w;c0=(1-y)*(1+y+y*y);c=c0**3
    cp=-9*y*y*c0*c0;cpp=-18*y*c0*c0+54*y**4*c0
    F,U,UU=delta
    return np.stack((c[:,None]*F,(cp/a)[:,None]*F,(c/r)[:,None]*U,(cpp/a**2-cp*ap/a**3)[:,None]*F,
       (cp/(a*r)-c*ry/(a*r*r))[:,None]*U,(c/r**2)[:,None]*UU+(cp*ry/(a*a*r))[:,None]*F),axis=1)

class Movie:
    def __init__(self,world,chart,C,ys,us,times,m):
        yy,uu=np.meshgrid(ys,us,indexing='ij');self.y=yy.ravel();self.u=uu.ravel();self.shape=yy.shape;self.s=np.asarray(times)
        p=world.d.p;pt=Points(p,self.y,self.u);self.w=pt.w;self.P=Lattice(self,world.d,m);self.r=world.D/10
        left=[];right=[]
        for j in range(0,len(self.y),180):
            a,b=ends(world,chart,C,self.y[j:j+180],self.u[j:j+180]);left.append(a);right.append(b)
        self.left=np.concatenate(left);self.right=np.concatenate(right);self.base=[]
        self.waist=p.waist;self.p=p;self.us=us;self.ref=self.waist.jets(us,.15)[:3]
        a,b=world.corner();self.pole0=a;self.pole1=(np.eye(2)+chart.d0@C)@b
        x,dx,_=cardinal(-self.P.centers[:,0]);y,dy,_=cardinal(-self.P.centers[:,1]);self.pole_basis=m*np.stack((dx*y,x*dy))
        self.poleL=np.linalg.inv(np.linalg.cholesky(a@a.T))
        self.base=[self.at(float(t)) for t in self.s]
    def at(self,s,ids=None):
        if ids is None:
            if s==0:return self.left
            if s==1:return self.right
            us=self.us;ref=self.ref;rep=self.shape[0];ids=slice(None)
        else:
            if s==0:return self.left[ids]
            if s==1:return self.right[ids]
            us=self.u[ids];ref=self.waist.jets(us,.15)[:3];rep=1
        mid=self.waist.jets(us,.15*s)[:3]
        delta=[np.tile((x-s*v)*self.p.scale,(rep,1)) for x,v in zip(mid,ref)]
        w=[v[ids] for v in self.w]
        return (1-s)*self.left[ids]+s*self.right[ids]+lift_waist(self.p,self.y[ids],w,delta)
    def exchange_times(self,C):
        middle=.5*(self.s[1:]+self.s[:-1]);add=(self.P.a@C).reshape(-1,6,3)
        roots=[]
        for s in middle:
            i=int(np.searchsorted(self.s,s))
            X=self.at(float(s))+4*s*(1-s)*add
            _,e,curv=price(np.stack((self.left,X)),self.r,False)
            sites=[(int(e.argmax()),'gram'),(int(curv[1].argmax()),'focal')]
            for k,kind in sites:
                ids=np.array([k])
                def value(t):
                    Z=self.at(float(t),ids)+4*t*(1-t)*add[ids]
                    _,v,f=price(np.stack((self.left[ids],Z)),self.r,False)
                    return float((v if kind=='gram' else f[1])[0])
                r=minimize_scalar(lambda t:-value(t),bounds=(self.s[i-1],self.s[i]),method='bounded',options={'maxiter':28,'xatol':2e-5})
                best=max([(float(s),value(s)),(float(r.x),-float(r.fun))],key=lambda z:z[1])
                edge=max(value(self.s[i-1]),value(self.s[i]))
                roots.append((best[1]-edge,best[0],best[1],kind,float(self.y[k]),float(self.u[k])))
        new=[q for q in sorted(roots,reverse=True) if q[0]>2e-7][:3]
        if new:
            old=dict(zip(self.s,self.base));self.s=np.unique(np.r_[self.s,[q[1] for q in new]])
            self.base=[old[t] if t in old else self.at(float(t)) for t in self.s]
        return new
    def scan(self,C,balls):
        add=(self.P.a@C).reshape(len(self.y),6,3);rows=[];errors=[];foc=[]
        for s,X in zip(self.s,self.base):
            q=X+4*s*(1-s)*add;v,e,f=price(np.stack((self.left,q)),self.r,balls)
            i=int(np.argmax(e));v.update(s=float(s),where=[float(self.y[i]),float(self.u[i])])
            T=self.poleL@((1-s)*self.pole0+s*self.pole1+4*s*(1-s)*self.pole_basis@C)
            pe=float(abs(np.linalg.eigvalsh(T@T.T)-1).max());v['pole_peak']=pe
            if pe>v['peak']:v['peak']=pe;v['where']=[1.,0.]
            rows.append(v);errors.append(e);foc.append(f[1])
        return rows,np.asarray(errors),np.asarray(foc)

def selection(movie,score,count):
    q=score.reshape(movie.shape);ids=set(np.argsort(score)[-12:])
    for rows in np.array_split(np.arange(q.shape[0]),count):
        for cols in np.array_split(np.arange(q.shape[1]),count):
            a,b=np.unravel_index(q[np.ix_(rows,cols)].argmax(),(len(rows),len(cols)))
            ids.add(int(rows[a]*q.shape[1]+cols[b]))
    return np.array(sorted(ids))

def proposal(movie,C,E,F,trust):
    n=C.size;forms=[];rhs=[];cones=[];sr=np.sqrt(2.)
    add=(movie.P.a@C).reshape(-1,6,3)
    for j,s in enumerate(movie.s):
        if not 0<s<1:continue
        h=4*s*(1-s);X=movie.base[j]+h*add;ids=selection(movie,E[j],4);m=len(ids)
        G0=movie.left[ids,1:3]@movie.left[ids,1:3].swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(G0))
        w=h*(L@movie.P[ids,1:3]);T=L@X[ids,1:3]
        Tp=movie.poleL@((1-s)*movie.pole0+s*movie.pole1+h*movie.pole_basis@C)
        T=np.concatenate((T,Tp[None]));w=np.concatenate((w,(h*movie.poleL@movie.pole_basis)[None]))
        m+=1;G=T@T.swapaxes(1,2);D=deriv(T,w)
        for lo in (True,False):
            k=2 if lo else 5;sign=1 if lo else -1
            mat=np.zeros((m,k*(k+1)//2,n+1));vec=np.zeros(mat.shape[:2]);index=0
            for b in range(k):
                for a in range(b+1):
                    if b<2:
                        factor=1. if a==b else sr
                        vec[:,index]=sign*factor*(G[:,a,b]-float(a==b));mat[:,index,:-1]=sign*factor*D[:,a+b];mat[:,index,-1]=float(a==b)
                    elif a<2:mat[:,index,b-2:n:3]=sr*w[:,a]
                    elif a==b:vec[:,index]=1
                    index+=1
            forms.append(sparse.csc_matrix(-mat.reshape(-1,n+1)));rhs.append(vec.ravel());cones.extend(clarabel.PSDTriangleConeT(k) for _ in range(m))
        feet=selection(movie,F[j],4);rows,b=curvature(X[feet],h*movie.P[feet],movie.r)
        if len(b):
            forms.append(sparse.hstack((rows,sparse.csc_matrix((len(b),1))),format='csc'));rhs.append(b);cones.append(clarabel.NonnegativeConeT(len(b)))
    for sign in (1,-1):
        forms.append(sparse.hstack((sign*sparse.eye(n),sparse.csc_matrix((n,1))),format='csc'));rhs.append(np.full(n,trust));cones.append(clarabel.NonnegativeConeT(n))
    cfg=clarabel.DefaultSettings();cfg.verbose=False;cfg.chordal_decomposition_enable=False
    ans=clarabel.DefaultSolver(sparse.diags(np.r_[np.full(n,.32),0.],format='csc'),np.r_[np.zeros(n),1.],sparse.vstack(forms,format='csc'),np.concatenate(rhs),cones,cfg).solve()
    if str(ans.status) not in ('Solved','AlmostSolved'):return None
    return np.asarray(ans.x[:-1]).reshape(C.shape)

def guard(rows):
    return max(max(row['focal']) for row in rows),min(min(row['support']) for row in rows),max(x[0] for row in rows for x in row['held_ordinary_and_opposite']),min(x[1] for row in rows for x in row['held_ordinary_and_opposite'])
def main(root,out):
    out.mkdir(exist_ok=True);f,=root.rglob('actual-distributed-global-two-cap-fields.npz');world=FinalPair(root,f);chart=Chart()
    cf,=root.rglob('actual-chart-and-curvature-rank.json');previous=json.loads(cf.read_text());C=np.zeros((chart.n,2))
    if previous['best'] is not None:
        nf,=root.rglob('actual-regular-complete-material-disk-on-the-selected-cap-worlds.npz');C=np.load(nf)['chart']
    x,yy=ends(world,chart,C,np.array([.857421875]),np.array([2.5272697158951227]))
    ev=price(np.stack((x,yy)),world.D/10,False)[0]['peak']
    if abs(ev-.025750648684313454)>3e-7:raise ValueError(('registered endpoint identity',ev))
    times=np.linspace(0.,1.,9);w=Movie(world,chart,C,np.unique(np.r_[0.,(np.arange(63)+.47)/63,np.arange(35,512,8)/512,1-4e-7]),TAU*(np.arange(79)+.319)/79,times,3)
    U=np.zeros((len(w.P.centers),3));rows,E,F=w.scan(U,True);print('TRUE BASE MOVIE',json.dumps(rows),flush=True);history=[];saved=[];trust=.0008
    cross=[]
    for j in range(6):
        if j in (0,3):
            additions=w.exchange_times(U);cross.extend(additions)
            if additions:rows,E,F=w.scan(U,True)
            print('CONTINUOUS ONE DIMENSIONAL EXTREMA',additions,flush=True)
        d=proposal(w,U,E,F,trust);accepted=False;original=max(x['peak'] for x in rows[1:-1]);before=guard(rows)
        if d is not None:
            for k in range(8):
                v=U+2.**-k*d;rr,ee,ff=w.scan(v,False);value=max(x['peak'] for x in rr[1:-1])
                if value>=original-1e-7 or max(max(q['focal']) for q in rr)>max(.992,before[0]+1e-9):continue
                rr,ee,ff=w.scan(v,True);g=guard(rr)
                if g[1]<min(.26,before[1])-1e-9 or g[2]>max(1.00001,before[2]+1e-9) or g[3]<min(.99999,before[3])-1e-9:continue
                U=v;rows,E,F=rr,ee,ff;saved.append(U.copy());accepted=True;history.append((j,k,value,g));print('SPACE TIME STEP',history[-1],flush=True);break
        trust=np.clip(trust*(1.16 if accepted else .45),.000018,.0016)
    yy=np.unique(np.r_[0.,(np.arange(123)+.713)/123,np.arange(512)[::4]/512,1-1.8e-7])
    full=Movie(world,chart,C,yy,TAU*(np.arange(131)+.719)/131,np.unique(np.r_[np.linspace(0,1,17),w.s]),3)
    zero=np.zeros_like(U);parent,_,_=full.scan(zero,True);b=guard(parent);v=max(q['peak'] for q in parent[1:-1]);best=None;held=[]
    for i,k in enumerate(saved):
        rr,_,_=full.scan(k,True);g=guard(rr);e=max(q['peak'] for q in rr[1:-1]);held.append([i,e,g])
        if (e<v and g[0]<=max(.995,b[0])+1e-8 and g[1]>=min(.26,b[1])-1e-8 and g[2]<=max(1.00001,b[2])+1e-8 and g[3]>=min(.99999,b[3])-1e-8):
            best=i;v=e;np.savez_compressed(out/'selected-fixed-initial-metric-time-bubble.npz',coeff=k,centers=full.P.centers,m=3,tstop=.15,chart=C,D0=world.D)
    data=dict(history=history,time_exchange=cross,held=held,best=best,independent_baseline=parent,selected_interior=v)
    (out/'actual-short-cap-movie.json').write_text(json.dumps(data));print('INDEPENDENT TRUE MOVIE',json.dumps(data),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
