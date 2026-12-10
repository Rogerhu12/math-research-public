"""Transport the one saved changed initial sphere onto the distinctly attained nonuniform-waist cap worlds."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.optimize import minimize
from r940_advance_the_attained_nonuniform_macro_waist_with_its_true_support_bias_and_local_world_hessians import Parent,Segment,mesh,price,inverse_frame,NewGuard,scan,report
from r940_release_one_actual_initial_metric_on_the_repaired_whole_forward_cap_movie_with_integral_rolling_chord_guards import Movie,rot,spatial
from r940_minimize_the_actual_finite_full_metric_peak_in_quaternion_orientation_with_true_focal_and_chord_contacts import ID,QUATS,rotation,matrices,rows,quadratic,cheap_dual

def unit(q):
    q=np.asarray(q,float);return q/np.linalg.norm(q)
def mix(q,p,a):
    if q@p<0:p=-p
    return unit((1-a)*q+a*p)
class Model:
    def __init__(self,root,aux):
        self.I=Parent(root,aux);self.W=Movie(root,aux);self.S=self.W.S
        self.packet=report(aux,'selected-complete-biased-nonuniform-macro-cap-and-contacts.json')
        self.I.rate=self.packet['macro_rate'];self.I.mix=self.packet['mix'];self.I.shapes=self.packet['shapes']
        self.start=self.I.old.end;self.breakpoint=self.I.end;self.end=self.packet['attained_time'];self.c=np.array(self.packet['coeff'])
        v=list(aux.rglob('selected-sharp-diameter-one-initial-and-whole-movie.npz'))
        if len(v)!=1:raise ValueError('missing selected changed initial movie')
        c=np.load(v[0]);self.kinds=c['kinds'];self.fields=c['fields'];self.D=float(c['D0_upper']);self.r=self.D/10
        self.zero=self.fields.sum(axis=0);self.final=sum((f@rot(self.start,self.start,k).T for k,f in zip(self.kinds,self.fields)))
        if abs(float(c['end'])-self.start)>1e-14:raise ValueError('time boundary mismatch')
        self.hot=self.I.hot+sum((a['extrema'] for a in self.packet['geometry']),[])
    def group(self,y,u):return Group(self,y,u)
    def coord(self,t):
        return self.start+self.I.old.macro_rate*(t-self.start) if t<=self.breakpoint else self.I.q+self.I.rate*(t-self.breakpoint)

class Group:
    def __init__(self,M,y,u):
        self.M=M;self.y=y;self.u=u;self.old=M.I.old_fields(y,u);self.seg=Segment(M.I,y,u,M.packet['outer'],M.packet['carry'])
        self.base=self.old.left;P=M.S.patch(y,u);phi,ep=spatial(P.sites,M.S,5)
        self.n=M.zero.shape[0];self.phi=phi[:,:,:self.n];self.ep=ep[:,:self.n];self.V=self.phi@M.final;self.left=self.base+self.phi@M.zero
    def source(self,t):
        if t<=self.M.breakpoint:return self.old.value(t-self.M.start,self.M.I.velocity)
        return self.seg.value(t-self.M.breakpoint,self.M.c)
    def pole(self,t):
        return self.old.pole(t-self.M.start) if t<=self.M.breakpoint else self.seg.pole(t-self.M.breakpoint)
    def field(self,t,c,q):
        if t==0:return self.left
        if t<self.M.start:
            C=sum((v@rot(t,self.M.start,k).T for k,v in zip(self.M.kinds,self.M.fields)))
            return self.M.W.evaluate(t,self.y,self.u)+self.phi@C
        return self.source(t)+c*self.V@rotation(q).T

class Pairs:
    def __init__(self,M,n,m,shift,seeds):
        self.M=M;self.y,self.u=mesh(M.I.old,n,m,shift,seeds)
        self.parts=[M.group(self.y[k:k+110],self.u[k:k+110]) for k in range(0,len(self.y),110)]
        self.X0=np.concatenate([p.left for p in self.parts]);self.V=np.concatenate([p.V for p in self.parts]);self.L=inverse_frame(self.X0[:,1:3])
        p=self.parts[0];ep=p.seg.P.parent.source.patch.ep;self.pole0=inverse_frame(M.W.poles(0.,ep)+p.ep@M.zero)
        self.P=p.ep@M.final;self.cache={}
    def Y(self,t):
        f=round(t,14)
        if f not in self.cache:self.cache[f]=np.concatenate([p.source(t) for p in self.parts])
        return self.cache[f]
    def evaluate(self,t,c,q,balls=False):
        R=rotation(q);X=self.Y(t)+c*self.V@R.T;row,e,f=price(np.stack((self.X0,X)),self.M.r,balls)
        T=self.pole0@(self.parts[0].pole(t)+c*self.P@R.T);row['peak']=max(row['peak'],float(abs(np.linalg.eigvalsh(T@T.T)-1).max()))
        return X,row,e,f[-1]

class Guard(NewGuard):
    def __init__(self,M,a,b,c,d,v,w):
        self.M=M;self.S=M.S;self.reg=self;self.a=a;self.b=b;self.c0=c;self.c1=d;self.q0=v;self.q1=w
    def evaluate(self,t,y,u):
        p=np.clip((t-self.a)/(self.b-self.a),0,1)
        return self.M.group(y,u).field(t,(1-p)*self.c0+p*self.c1,mix(self.q0,self.q1,p))
    def value(self,t,y,u,patched):return self.evaluate(t,y,u)

def focal_quadrics(Y,V,r,q):
    X=Y+V@rotation(q).T;T=X[:,1:3];N=np.cross(T[:,0],T[:,1]);size=np.linalg.norm(N,axis=1);N/=size[:,None]
    L=inverse_frame(T);h=X[:,3:]@N[:,:,None];h=h[:,:,0];B=np.stack((h[:,0],h[:,1],h[:,1],h[:,2]),1).reshape(-1,2,2)
    k,z=np.linalg.eigh(L@B@L.swapaxes(-1,-2));ix,ix2=np.unravel_index(np.argsort(abs(k).ravel())[-24:],k.shape)
    v=np.einsum('nij,nj->ni',L[ix].swapaxes(1,2),z[ix,:,ix2])
    u=np.einsum('ni,nia->na',v,Y[ix,1:3]);du=np.einsum('ni,nia->na',v,V[ix,1:3])
    v2=np.c_[v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2]
    h=np.einsum('ni,nia->na',v2,Y[ix,3:]);dh=np.einsum('ni,nia->na',v2,V[ix,3:])
    a0=.985*size[ix];b0=.985*np.sum((u+du@rotation(q).T)**2,axis=1);scale=size[ix]*b0/.985;out=[]
    for quat in QUATS:
        rr=rotation(quat);t=Y[ix,1:3]+V[ix,1:3]@rr.T;n=np.cross(t[:,0],t[:,1])
        a=(n*N[ix]).sum(axis=1);b=((u+du@rr.T)**2).sum(axis=1)
        c=r*np.sum(n*(h+dh@rr.T),axis=1);low=a0*b+b0*a-a0*b0
        out.append(np.r_[(a-a0)/size[ix],(b-b0)/(b0/.985),(low-c)/scale,(low+c)/scale])
    return matrices(out)

def orient(B,t,c,q0):
    Y=B.Y(t);V=c*B.V;E=B.L@Y[:,1:3];D=B.L@V[:,1:3];q=q0.copy();G=rows(E,D,q,32);C=focal_quadrics(Y,V,B.M.r,q);choices=[q.copy()]
    for j in range(4):
        def cons(s):return np.r_[s[4]-quadratic(G,s[:4]),quadratic(C,s[:4])+s[5],q0@s[:4]-.85]
        def jac(s):
            return np.r_[np.c_[-2*(G@s[:4]),np.ones(len(G)),np.zeros(len(G))],
                np.c_[2*(C@s[:4]),np.zeros(len(C)),np.ones(len(C))],np.array([np.r_[q0,0.,0.]])]
        sol=minimize(lambda x:x[4]+4*x[5],np.r_[q,max(quadratic(G,q)),max(0.,-min(quadratic(C,q)))],jac=lambda x:np.r_[np.zeros(4),1.,4.],
             constraints=[dict(type='eq',fun=lambda x:x[:4]@x[:4]-1,jac=lambda x:np.r_[2*x[:4],0.,0.]),dict(type='ineq',fun=cons,jac=jac)],
             bounds=[(-1.,1.)]*4+[(0.,1.),(0.,1.)],method='SLSQP',options=dict(maxiter=65,ftol=5e-12))
        q=unit(sol.x[:4])
        if q@q0<0:q=-q
        choices.append(q.copy());G=np.concatenate((G,rows(E,D,q,12)),axis=0);C=np.concatenate((C,focal_quadrics(Y,V,B.M.r,q)))
    return choices,float(cheap_dual(G,q))
def local_peak(M,g,seed,lo,hi):
    _,t,y,u=seed;best=-1.;t=float(np.clip(t,lo,hi))
    for k in range(5):
        s=.52**k;a=np.unique(np.clip(np.r_[y+s*.01*np.arange(-1,2),np.floor(512*y)/512,np.ceil(512*y)/512],0,1-4e-7));b=(u+s*.055*np.arange(-1,2))%(2*np.pi)
        a,b=np.meshgrid(a,b,indexing='ij');P=M.group(a.ravel(),b.ravel())
        for tt in np.unique(np.clip(t+s*.4*(hi-lo)*np.arange(-1,2),lo,hi)):
            f=(tt-g.a)/(g.b-g.a);X=P.field(tt,(1-f)*g.c0+f*g.c1,mix(g.q0,g.q1,f))
            _,_,kappa=price(np.stack((P.left,X)),M.r);i=int(kappa[-1].argmax())
            if kappa[-1,i]>best:best,t,y,u=float(kappa[-1,i]),float(tt),float(a.ravel()[i]),float(b.ravel()[i])
    return [best,t,y,u]
def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Model(root,aux)
    old=report(aux,'sharp-initial-diameter-shared-cap-physical-ray-results.json')
    idx=old['selected'];marks=M.hot[:]
    for j in old['inspected']:
        if j['j']==idx[1] and abs(j['alpha']-idx[2])<1e-13:marks.extend(j['extrema'])
    marked=sorted(marks,reverse=True);W=Pairs(M,25,43,.37,marked[:16]);H=Pairs(M,49,71,.617,marked[:22])
    start=M.start;c0=1.;q0=ID.copy();history=[];reject=[];phase=start;global_g=idx[0];ordinary_initial=None
    # This continuation changes the physical initial metric. Check its own two surfaces at the inherited join before advancing.
    _,line,_,_=H.evaluate(start,c0,q0,True)
    if max(line['focal'])>=1:print('FRESH JOINT PHYSICAL METRIC JOIN FOCAL CONTACT',line,flush=True)
    ticks=np.unique(np.r_[np.linspace(start,M.breakpoint,7),np.linspace(M.breakpoint,M.end,5)])
    for target in ticks[1:]:
        trials=[]
        for c in np.unique(np.clip(np.r_[c0+np.array([-.45,-.22,0.,.22]),.35,.75,1.],0.,1.25)):
            qq,lower=orient(W,float(target),c,q0)
            for q in qq:
                def rank(f):
                    a=(1-f)*c0+f*c;z=mix(q0,q,f);_,row,_,_=W.evaluate(phase+f*(target-phase),a,z)
                    return row['peak']+7*max(0.,max(row['focal'])-.9985)
                trials.append((max(rank(f) for f in (.31,.69,1.)),float(c),q,lower))
        trials.sort(key=lambda x:x[0]);best=None;already=[]
        for loss,c,q,lower in trials:
            if any(abs(c-a)<1e-10 and abs(z@q)>1-1e-10 for a,z in already):continue
            already.append((c,q))
            guard=Guard(M,phase,target,c0,c,q0,q);rows1=[];last=phase;maxg=global_g;hot=[]
            for a in np.linspace(0,1,11):
                t=(1-a)*phase+a*target;scale=(1-a)*c0+a*c;Q=mix(q0,q,a)
                X,row,e,k=H.evaluate(t,scale,Q,True);i=int(k.argmax());seed=[float(k[i]),float(t),float(H.y[i]),float(H.u[i])]
                hit=local_peak(M,guard,seed,max(phase,t-(target-phase)/10),t);hot.append(hit)
                f=max(max(row['focal']),hit[0]);ordr=max(s[0] for s in row['held_ordinary_and_opposite']);opp=min(s[1] for s in row['held_ordinary_and_opposite'])
                if ordr>=1.000003:
                    if ordinary_initial is None:ordinary_initial=scan(guard,0.,H.X0,H.y,H.u,guard.seam(0.),True)
                    now=scan(guard,t,X,H.y,H.u,guard.seam(t),True);ordr=max(ordinary_initial['stable'],now['stable'])*M.r/(M.S.world.D/10)
                rows1.append(dict(time=float(t),q=M.coord(t),g=float(row['peak']),focus=f,ordinary=ordr,opposite=opp,support=min(row['support']),hot=hit))
                if f>=1 or ordr>=1.000003 or opp<.999997 or min(row['support'])<=M.r:break
                last=float(t);maxg=max(maxg,row['peak'])
            rec=dict(start=phase,goal=float(target),c0=c0,q0=q0.tolist(),c=c,rotation=q.tolist(),dual=lower,attained=last,peak=maxg,rows=rows1)
            reject.append(rec);ratio=(last-phase)/(target-phase)
            if last>phase+1e-12 and (best is None or (last,-maxg)>(best[0],-best[1])):
                best=(last,maxg,(1-ratio)*c0+ratio*c,mix(q0,q,ratio),rec)
            if last>=target-1e-13 or len(already)>=5:break
        if best:
            phase,global_g,c0,q0,rec=best;history.append(rec)
        payload=dict(new_initial_D=M.D,old_end=M.start,physical_end=phase,axis_coordinate=M.coord(phase),peak=global_g,original_checked_front=idx,
            steps=history,trials=reject,terminal_scale=c0,terminal_rotation=q0.tolist())
        (out/'one-recovered-initial-sphere-through-the-two-actual-macro-support-segments.json').write_text(json.dumps(payload))
        print('TRUE COMMON CHANGED INITIAL METRIC MACRO FRONT',float(target),phase,M.coord(phase),global_g,c0,q0.tolist(),
              reject[-1]['rows'][-1],flush=True)
        if phase<target-1e-13:break
    print('SINGLE CHANGED INITIAL METRIC ATTAINED MACRO',phase,M.coord(phase),global_g,len(history),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
