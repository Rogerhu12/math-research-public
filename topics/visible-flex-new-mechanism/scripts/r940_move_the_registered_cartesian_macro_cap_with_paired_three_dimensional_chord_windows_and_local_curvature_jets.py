"""Fit real world displacements to the fixed material metric, retaining compact second jets at focal points."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import linprog
from r940_evaluate_arbitrary_true_material_points_and_retain_between_grid_curvature_extrema_of_the_complete_physical_polar_cap import Oracle
from r940_release_the_whole_polar_patch_and_both_spatial_jets_through_the_registered_analytic_cap_movie_in_regular_cartesian_coordinates import (
    Physical,InitialMetric,read_state,TIMES,at,POLE,tensor,R,TAU,Points)
from r940_freeze_one_quintic_fourier_position_over_the_complete_attained_cap_movie_and_change_its_actual_spatial_control_net import (
    local_basis,normalized,time_row)
from r940_register_the_new_convex_hull_initial_metric_to_the_actual_complete_macro_cap_by_two_positive_time_dependent_disk_shears import (
    basis,shear)
from r940_release_the_initial_and_terminal_caps_with_a_common_rotated_finite_material_displacement_on_the_actual_86_step_world import price

def mag(x):return np.linalg.norm(x,axis=-1)
def dual(v,w):return np.einsum('ni,ni->n',v,w)
def inverse(y,v,c):
    # The two monotone scalar inverses are on their lifted coordinates, with both waist and pole open rings fixed.
    a,b=c;cap=np.sum(abs(b))+1e-8
    lo=v-cap;hi=v+cap
    for j in range(46):
        z=(lo+hi)/2;pos=z+basis(y,z)[0]@b
        lo,hi=np.where(pos<=v,z,lo),np.where(pos>=v,z,hi)
    u=(lo+hi)/2;lo=np.zeros_like(y);hi=lo+1
    for j in range(46):
        z=(lo+hi)/2;pos=z+basis(z,u)[0]@a
        lo,hi=np.where(pos<=y,z,lo),np.where(pos>=y,z,hi)
    x=(lo+hi)/2;x=np.where(y==0.,0.,x)
    Y,V,*_=shear(x,u,c)
    if max(np.max(abs(Y-y)),np.max(abs(V-v)))>5e-11:raise ValueError('inverse of the actual positive material map')
    return x,u

def select(sites,gram):
    C=[]
    order=sorted(sites,key=lambda q:-q[-1]);other=sorted(gram,key=lambda q:-q[-1]);both=[]
    for k in range(max(len(order),len(other))):
        if k<len(order):both.append(order[k])
        if k<len(other):both.append(other[k])
    for t,y,v,k in both:
        if not(.0064<y<.998):continue
        sy=min(.105,.94*(y-.006),.88*(1-y));su=.32
        if sy<1e-5:continue
        if any(((y-a)/min(sy,c))**2+4*np.sin(np.pi*v-b/2.)**2/min(su,d)**2<.55 for a,b,c,d in C):continue
        C.append([y,TAU*v,sy,su])
        if len(C)>=23:break
    if not C:raise ValueError('no freely movable focal site')
    return np.array(C)

def local(w,y,u,C):
    # Each column is a literal C3 compact scalar in the material annulus. The two-jet is taken from that same function.
    return normalized(w,local_basis(y,u,C))

class Field:
    def __init__(self,W,rim,table,phi,ac,rule,mc,target,c,centers):
        self.W=W;self.mc=mc;self.parent=c;self.centers=centers;self.target=target
        self.args=(W,rim,table,phi,ac,rule,target,mc)
        self.O=Oracle(W,rim,table,phi,ac,rule);self.any_cache={};self.jet_cache={}
    def point(self,t,y,v):
        key=(float(t),y.tobytes(),v.tobytes())
        if key in self.jet_cache:return self.jet_cache[key]
        A,B=self.O.points(t,y,v);z=A+B@at(t,self.parent)
        w=Points(self.W.p,y,TAU*v).w;L=local(w,y,TAU*v,self.centers)
        if len(self.jet_cache)>450:self.jet_cache.clear()
        self.jet_cache[key]=(z,L);return z,L
    def held(self,t,xy):
        xy=np.asarray(xy,float);key=(float(t),xy.tobytes())
        if key in self.any_cache:return self.any_cache[key]
        y,v=xy.T;z,L=self.point(t,y,v);Y,V,J,*_=shear(y,v,at(t,self.mc))
        g=self.target.actual(Y,V)[0];g=J.swapaxes(-1,-2)@g@J
        w=Points(self.W.p,y,TAU*v).w;scale=np.stack((w[0],TAU*w[1]),axis=1)
        inv=np.linalg.inv(np.linalg.cholesky(g/(scale[:,None,:]*scale[:,:,None])))
        result=(z,L,inv)
        if len(self.any_cache)>350:self.any_cache.clear()
        self.any_cache[key]=result
        return result
class Grid:
    def __init__(self,field,n,m,shift):
        y=np.unique(np.r_[0.,.006,.032,.134,.244,.41,.527,.72,.874,.94,.973,.982,.995,.9999996,(np.arange(n)+shift)/n])
        self.ref=Physical(*field.args,y,m);self.y=self.ref.y;self.v=self.ref.v
        self.B=local(self.ref.p.w,self.y,TAU*self.v,field.centers);self.field=field;self.n=m
    def sample(self,t,c):
        p=self.ref;p.load(t);base=p.Z[t]+p.B@at(t,self.field.parent)
        return base+self.B@at(t,c),p.T[t]
    def price(self,t,c,feet):
        z,inv=self.sample(t,c);G,li,n,k,V=tensor(z);a=inv@G@inv.swapaxes(-1,-2)
        e=np.linalg.eigvalsh(a);er=abs(e-1).max(axis=1);fc=R*abs(k).max(axis=1)
        pair=self.ref.pole(at(t,self.field.parent));p0n=R*abs(tensor((self.ref.pole0+POLE@at(t,self.field.parent))[None])[3]).max()
        i=er.argmax();j=fc.argmax()
        row=dict(t=float(t),gram=float(max(er[i],np.max(abs(pair-1)))),focus=float(max(fc[j],p0n)),
                 low=float(np.min(z[:,0,2]-R*abs(n[:,2]))),focal_site=[float(self.y[j]),float(self.v[j])])
        if feet:
            a=price(np.stack((self.ref.initial,z)),R,True)[0]['held_ordinary_and_opposite']
            row.update(ordinary=max(x[0] for x in a),opposite=min(x[1] for x in a))
        return row
class Paths:
    def __init__(self,F,data):
        z=data['coord'][1:];self.y=np.clip(1-(z*z).sum(axis=1),0.,1.);self.y[self.y<1e-12]=0.
        self.v=np.arctan2(z[:,1],z[:,0])/TAU;sel=np.all(data['edges']>0,axis=1)
        self.i,self.j=(data['edges'][sel]-1).T;self.L=data['L'][sel];self.memo={};self.F=F
        Z,_=self.get(0.);d=mag(Z[self.i]-Z[self.j]);self.lower=2*R*np.sin(np.minimum(np.pi/2,d/(2*R)))
        if min(self.lower)<1e-10:raise ValueError('distinct marked graph vertices coincide in the initial shape')
    def get(self,t):
        if t not in self.memo:
            y,v=inverse(self.y,self.v,at(t,self.F.mc));z,B=self.F.point(t,y,v);self.memo[t]=(z[:,0],B[:,0])
        return self.memo[t]
    def values(self,t,c,axes):
        z,B=self.get(t);Z=z+B@at(t,c);i,j=self.i,self.j
        d=Z[i]-Z[j];n=mag(d)
        up=n/self.L;lo=n/self.lower;q=np.r_[up-1,1-lo]
        vals=dict(upper=float(up.max()),lower=float(lo.min()),error=float(max(0,np.max(q))))
        if not axes:return vals
        ids=np.unique(np.r_[np.argsort(up)[-30:],np.argsort(lo)[:30]])
        D=(B[i[ids]]-B[j[ids]])[:,:,None]*(d[ids]/n[ids,None])[:,None,:]
        return vals,np.concatenate((D/self.L[ids,None,None],-D/self.lower[ids,None,None])),np.r_[up[ids]-1,1-lo[ids]]
def supports(z,B,inv):
    G,li,n,k,V=tensor(z);T=z[:,1:3];Z=inv@G@inv.swapaxes(-1,-2)
    e,Q=np.linalg.eigh(Z);E=inv.swapaxes(-1,-2)@Q
    A=[];rs=[];cls=[]
    def add(j,x,r):
        for sign in (-1.,1.):A.extend(sign*x);rs.extend(-sign*r);cls.extend([j]*len(r))
    for i in (0,1):
        v=E[:,:,i];x=np.einsum('ni,nij->nj',v,B[:,1:3]);w=np.einsum('ni,nik->nk',v,T)
        add(0,2*x[:,:,None]*w[:,None,:],e[:,i]-1)
        v=V[:,:,i];s=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1)
        x=np.einsum('ni,nij->nj',v,B[:,1:3]);w=np.einsum('ni,nik->nk',v,T);hh=np.einsum('ni,nik->nk',s,z[:,3:])
        beta=np.linalg.solve(G,(T@hh[:,:,None]))[:,:,0]
        b=np.einsum('ni,nij->nj',s,B[:,3:])-np.einsum('ni,nij->nj',beta,B[:,1:3])
        add(1,R*(b[:,:,None]*n[:,None,:]-2*k[:,i,None,None]*x[:,:,None]*w[:,None,:]),R*k[:,i])
    return np.array(A),np.array(rs),np.array(cls)
def validate(F):
    xy=np.c_[F.centers[:,0]+.08*F.centers[:,2],(F.centers[:,1]+.14*F.centers[:,3])/TAU]
    t=float(TIMES[4]);z,B,iv=F.held(t,xy);J,b,cl=supports(z,B,iv)
    dd=np.random.default_rng(419378).normal(size=(B.shape[-1],3));dd/=mag(dd.ravel())
    def values(h):
        G,L,n,k,v=tensor(z+h*(B@dd));e=np.linalg.eigvalsh(iv@G@iv.swapaxes(-1,-2))
        return np.concatenate([sign*a for i in (0,1) for a in (e[:,i]-1,R*k[:,i]) for sign in (-1,1)])
    h=2e-8;fd=(values(h)-values(-h))/(2*h);pred=np.einsum('nij,ij->n',J,dd)
    err=float(np.max(abs(fd-pred)/(1+abs(fd))));gap=float(np.max(abs(values(0.)+b)))
    if err>2.e-4 or gap>2.e-8:raise ArithmeticError(('local position/coframe/Hessian rows in physical units',err,gap))
    return err,gap
def directions(F,g,c,P,kept,trust):
    nc=c.shape[1];out=np.zeros_like(c)
    for j,t in enumerate(TIMES[1:],start=1):
        t=float(t);z,inv=g.sample(t,c);G,_,_,k,_=tensor(z);e=np.linalg.eigvalsh(inv@G@inv.swapaxes(-1,-2))
        err=np.max(abs(e-1),axis=1);fc=R*abs(k).max(axis=1)
        ids=np.unique(np.r_[np.argsort(err)[-50:],np.argsort(fc)[-65:],np.arange(0,len(z),max(1,len(z)//75))])
        A,b,cls=supports(z[ids],g.B[ids],inv[ids]);lists=[(A,b,cls)]
        for tj,S in kept.items():
            jj,l=time_row(tj,TIMES);w=(1-l if j==jj else l if j==jj+1 else 0.)
            if w<1e-8:continue
            q=np.array(sorted(S));z0,B,ii=F.held(tj,q);az,bb,cc=supports(z0+B@at(tj,c),B,ii)
            lists.append((w*az,bb,cc))
        _,az,rr=P.values(t,c,True);lists.append((az,-rr,np.full(len(rr),2)))
        A=np.concatenate([a for a,b,cl in lists]);b=np.concatenate([b for a,b,cl in lists]);cl=np.concatenate([v for a,b,v in lists])
        D=np.zeros((len(b),3));D[np.arange(len(b)),cl]=-1
        lp=linprog(np.r_[np.zeros(3*nc),1.,4.,.6],A_ub=np.c_[A.reshape(len(b),-1),D],b_ub=b,
                   bounds=[(-trust,trust)]*(3*nc)+[(0,None),(.992,None),(0,None)],method='highs')
        if lp.success:out[j]=lp.x[:-3].reshape(nc,3)
    return out

def capture(g,F,P,c,times,kept,refine,feet):
    rows=[g.price(float(t),c,feet) for t in times]
    for q in rows:kept.setdefault(q['t'],set()).add(tuple(q['focal_site']))
    order=sorted(rows,key=lambda q:-q['focus'])[:refine]
    for row in order:
        t=row['t'];z=np.array(row['focal_site'],float)[None]
        dirs=np.array([[0,0],[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]])
        for j in range(4):
            cand=z+dirs*np.array([.0049,.0038])*.51**j
            cand[:,0]=np.clip(cand[:,0],.0001,.9999994);cand[:,1]%=1
            q,B=F.point(t,cand[:,0],cand[:,1]);k=abs(tensor(q+B@at(t,c))[3]).max(axis=1)
            z=cand[[k.argmax()]]
        kept[t].add(tuple(z[0]))
    points=[]
    for t,xy in kept.items():
        xy=np.array(sorted(xy));q,B=F.point(t,xy[:,0],xy[:,1]);fk=R*abs(tensor(q+B@at(t,c))[3]).max(axis=1);j=fk.argmax()
        points.append([t,*xy[j],fk[j]])
    e=max(r['gram'] for r in rows);f=max(max(r['focus'] for r in rows),max(q[-1] for q in points))
    mp=2*max(0.,-min(q['low'] for q in rows),max(q.get('ordinary',1.) for q in rows)-1.,1-min(q.get('opposite',1.) for q in rows))
    pv=[P.values(float(t),c,False) for t in TIMES]
    d=max(o['error'] for o in pv);return e+4*max(0.,f-.993)+mp+.6*d,dict(gram=e,focus=f,contacts=mp,paths=pv,rows=rows,sites=points)
def main(root,aux,out):
    W,rim,table,phi=read_state(root,aux)
    def read(n):return json.loads(next(aux.rglob(n)).read_text())
    old=read('convex-hull-physical-initial-cap-and-corotated-full-movie-on-its-own-new-tensor.json')
    chart=read('positive-relative-two-shear-disk-maps-for-the-actual-released-initial-metric.json')
    state=read('boundary_energy_and_full_metric_steps_of_the_cartesian_polar_macro_cap.json')
    if 'independent_geometry' not in state:raise ValueError('the actual independent parent curvature scan is required')
    ac=np.asarray(old['coeff']);mc=np.asarray(chart['coeff']);rule=old['rule'];parent=np.array(state['coeff'])
    if chart['chosen']=='original':ac=ac*0.;rule=([0.,0.,1.],0.)
    rows=state['independent_geometry'];gram=[[q['t'],*q['gram_site'],q['gram']] for q in rows]
    centers=select(state['final_arbitrary_points'],gram);target=InitialMetric(W,ac)
    F=Field(W,rim,table,phi,ac,rule,mc,target,parent,centers)
    validation=validate(F);print('ACTUAL COMPACT JET TENSOR AND TWO PRINCIPAL CURVATURE DIFFERENTIAL',validation,flush=True)
    P=Paths(F,np.load(next(aux.rglob('genuine-initial-material-paths-common-planar-waist-skeleton-and-integer-vector-flows.npz'))))
    kept={}
    for t,y,v in state['kept_native_focal']:kept.setdefault(t,set()).add((y,v))
    n=6*len(centers);c=np.zeros((len(TIMES),n,3));H=Grid(F,47,157,.517);B=Grid(F,31,103,.407)
    ts=np.unique(np.r_[np.linspace(0.,1.,19),TIMES,table['time']])
    score,rec=capture(H,F,P,c,ts,kept,4,True)
    out.mkdir(exist_ok=True);dst=out/'compact_waist_cap_world_jets_with_material_path_radius_and_physical_contacts.json'
    u=dict(validation=validation,time=TIMES.tolist(),centers=centers.tolist(),parent_polar=parent.tolist(),coeff=c.tolist(),steps=[],initial=rec,rejected=[])
    def save():dst.write_text(json.dumps(u))
    save();g0=rec['gram'];trust=.0018
    print('ACTUAL CURVATURE AND METRIC SITES, INVERTED MARKS AND SPATIAL CHORD PAIR WINDOW',len(centers),len(P.L),score,g0,rec['focus'],rec['paths'][-1],flush=True)
    for it in range(12):
        d=directions(F,B if it%3!=2 else H,c,P,kept,trust);pending=[]
        for a in (1,.5,.25,.125,.0625):
            cand=c+a*d
            r=[B.price(float(t),cand,False) for t in TIMES]
            cost=max(x['gram'] for x in r)+4*max(0.,max(x['focus'] for x in r)-.993)
            pending.append((cost,a))
        accept=False
        for _,a in sorted(pending)[:3]:
            cand=c+a*d;val,row=capture(H,F,P,cand,ts,kept,3,True)
            # A new candidate may reveal a bad curvature station of its parent. Compare both on the enlarged set.
            oldfocus=rec['focus']
            for t,S in kept.items():
                xy=np.array(sorted(S));z,L=F.point(t,xy[:,0],xy[:,1]);oldfocus=max(oldfocus,float(R*abs(tensor(z+L@at(t,c))[3]).max()))
            base=score+4*(max(0.,oldfocus-.993)-max(0.,rec['focus']-.993))
            if val>=base-1e-6 or row['focus']>max(1.,oldfocus)+.00006 or row['gram']>g0+.003:
                u['rejected'].append([it,a,val,row['gram'],row['focus'],max(row['sites'],key=lambda s:s[-1])]);continue
            c=cand;rec=row;score=val;u['coeff']=c.tolist()
            u['steps'].append(dict(it=it,alpha=a,score=val,coeff=c.tolist(),metrics=row))
            save();print('ACCEPTED ONE ACTUAL LOCAL WORLD ON THE WHOLE REGISTERED MACRO MOVIE',it,a,score,rec['gram'],rec['focus'],rec['paths'][-1],flush=True);accept=True;break
        trust=min(.004,trust*1.18) if accept else .41*trust
        if not accept:save()
        if trust<.000045:break
    del B,H;phi.cache.clear();G=Grid(F,70,227,.349);ind=np.unique(np.r_[np.linspace(0.,1.,31),TIMES,table['time']])
    score,rec=capture(G,F,P,c,ind,kept,len(ind),True);u.update(independent=rec,kept=[[t,*q] for t,S in kept.items() for q in sorted(S)]);save()
    print('INDEPENDENT COMPLETE LOCAL CAP WORLD, CONTACTS AND REGISTERED THREE-DIMENSIONAL PATHS',len(u['steps']),score,rec['gram'],rec['focus'],rec['contacts'],rec['paths'][-1],max(rec['sites'],key=lambda q:q[-1]),flush=True)
if __name__=='__main__':main(*(Path(v) for v in sys.argv[1:4]))
