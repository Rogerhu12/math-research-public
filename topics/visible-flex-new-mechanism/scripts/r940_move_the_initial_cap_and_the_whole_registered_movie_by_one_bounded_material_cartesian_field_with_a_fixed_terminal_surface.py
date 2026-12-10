"""Change the actual initial first form and the whole movie with one bounded displacement in common material coordinates."""
from pathlib import Path
import json,sys
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from r940_move_the_registered_cartesian_macro_cap_with_paired_three_dimensional_chord_windows_and_local_curvature_jets import (
    Field,InitialMetric,read_state,POLE,TIMES,at,tensor,Points,TAU,Grid)
from r940_register_the_new_convex_hull_initial_metric_to_the_actual_complete_macro_cap_by_two_positive_time_dependent_disk_shears import basis,shear
from r940_release_the_initial_and_terminal_caps_with_a_common_rotated_finite_material_displacement_on_the_actual_86_step_world import price
from r940_move_the_actual_initial_cap_inside_its_original_convex_hull_and_corotate_the_same_integrable_displacement_through_the_entire_movie import raw
RNEW=.207013
RAD=.004
N=19
K=32
M=(N-3)*K
def rot(t):
    v=np.pi*float(t);return np.array([[np.cos(v),-np.sin(v),0.],[np.sin(v),np.cos(v),0.],[0.,0.,1.]])
def weights(x):
    s=np.abs(x);a=np.maximum(2-s,0.);sg=np.sign(x)
    return (np.where(s<1.,(4-6*s*s+3*s**3)/6,a**3/6),
            np.where(s<1.,(-2*s+1.5*s*s)*sg,-.5*a*a*sg),
            np.where(s<1.,-2+3*s,a))
def stencil(y,v,J,H,w):
    width=.982-.006;x=(y-.006)*N/width;z=v*K
    ix=np.floor(x).astype(int)[:,None]+np.arange(-1,3);iz=np.floor(z).astype(int)[:,None]+np.arange(-1,3)
    good=(ix>=2)&(ix<=N-2);bx=weights(x[:,None]-ix);bz=weights(z[:,None]-iz)
    ids=((np.clip(ix,2,N-2)[:,:,None]-2)*K+(iz%K)[:,None,:]).reshape(-1,16)
    def entry(i,j):return ((bx[i]*good*(N/width)**i)[:,:,None]*(bz[j]*K**j)[:,None,:]).reshape(-1,16)
    p=entry(0,0);g=np.stack((entry(1,0),entry(0,1)),axis=1)
    g1=np.einsum('nji,njk->nik',J,g)
    X,Y=J[:,0],J[:,1]
    hh=[]
    for i,j,k in ((0,0,0),(0,1,1),(1,1,2)):
        h=(X[:,i]*X[:,j])[:,None]*entry(2,0)+(X[:,i]*Y[:,j]+X[:,j]*Y[:,i])[:,None]*entry(1,1)+(Y[:,i]*Y[:,j])[:,None]*entry(0,2)
        hh.append(h+H[:,0,k,None]*g[:,0]+H[:,1,k,None]*g[:,1])
    a,r,ry,ap=(q[:,None] for q in w);py=g1[:,0];pu=g1[:,1]/TAU
    S=np.stack((p,py/a,pu/r,hh[0]/a**2-py*ap/a**3,
                hh[1]/(TAU*a*r)-pu*ry/(a*r**2),hh[2]/(TAU*r)**2+py*ry/(a**2*r)),axis=1)
    return ids,S
def map2(y,v,c):
    Y,V,J,A,B=shear(y,v,c);a,b=c;Q=basis(y,v,True);Y2=np.stack([D@a for D in Q[3:]],axis=1)
    L=J[:,0,:];d=np.array([0.,1.]);by=B[1]@b;byy=B[3]@b;byv=B[4]@b;bvv=B[5]@b
    V2=np.stack([by*Y2[:,k]+byy*L[:,i]*L[:,j]+byv*(L[:,i]*d[j]+L[:,j]*d[i])+bvv*d[i]*d[j] for k,(i,j) in enumerate(((0,0),(0,1),(1,1)))],axis=1)
    return Y,V,J,np.stack((Y2,V2),axis=1)
class Samples:
    def __init__(self,F,localcoef,t,y,v,parent=None):
        self.t=float(t);self.s=(1-self.t)**2;self.O=rot(t);self.y=y;self.v=v
        if parent is None:
            P,B=F.point(t,y,v);self.z=P+B@at(t,localcoef)
        else:self.z=parent
        Y,V,J,H=map2(y,v,at(t,F.mc));w=Points(F.W.p,y,TAU*v).w
        self.ids,self.b=stencil(Y,V,J,H,w)
        zz,_,mw=F.W.world(Y,TAU*V);raw0=raw(mw,zz)
        mat=raw0[:,1:3]*np.array([1.,TAU])[None,:,None];aa=basis(Y,V)
        den=aa[0]@F.O.rows;pd=np.stack([aa[i]@F.O.rows for i in (1,2)],axis=1)
        mat=(1-den[:,None,None])*mat+np.stack([aa[i]@F.O.q for i in (1,2)],axis=1)-pd[:,:,None]*raw0[:,0,None,:]
        self.init=(J.swapaxes(-1,-2)@mat)/np.stack((w[0],TAU*w[1]),axis=1)[:,:,None]
    def eval(self,c):
        w=np.einsum('nik,nkj->nij',self.b,c[self.ids]);z=self.z+self.s*(w@self.O.T);t0=self.init+w[:,1:3]
        G,L,n,k,V=tensor(z);h=t0@t0.swapaxes(-1,-2);iv=np.linalg.inv(np.linalg.cholesky(h))
        eig,Q=np.linalg.eigh(iv@G@iv.swapaxes(-1,-2));Ev=iv.swapaxes(-1,-2)@Q
        return z,t0,n,k,V,eig,Ev,G
    def price(self,c):
        z,t0,n,k,V,e,Q,G=self.eval(c);ge=abs(e-1).max(axis=1);fe=RNEW*abs(k).max(axis=1)
        i=ge.argmax();j=fe.argmax()
        return dict(t=self.t,gram=float(ge[i]),gram_site=[self.y[i],self.v[i]],focus=float(fe[j]),focal_site=[self.y[j],self.v[j]],
                    upper_center=float(np.min(z[:,0,2]-RNEW*abs(n[:,2]))))
    def rows(self,c):
        z,t0,n,k,V,e,Ev,G=self.eval(c);z1=z[:,1:3];Ginv=np.linalg.inv(G)
        er=abs(e-1).max(axis=1);fe=RNEW*abs(k).max(axis=1)
        if len(e)>200:
            ids=np.unique(np.r_[np.argsort(er)[-75:],np.argsort(fe)[-65:],np.arange(0,len(e),max(1,len(e)//100))])
        else:ids=np.arange(len(e))
        b=self.b[ids];idc=self.ids[ids];Ds=[];rhs=[];which=[]
        def add(a,r,g):
            var=(3*idc[:,:,None]+np.arange(3)[None,None,:]).reshape(len(ids),-1)
            mat=sparse.coo_matrix((a.ravel(),(np.repeat(np.arange(len(ids)),48),var.ravel())),shape=(len(ids),3*M)).tocsr()
            for sg in (-1.,1.):Ds.append(sg*mat);rhs.extend(-sg*r);which.extend([g]*len(ids))
        for i in (0,1):
            v=Ev[ids,:,i];p=np.einsum('ni,nik->nk',v,b[:,1:3]);T=(v[:,None,:]@z1[ids])[:,0];U=(v[:,None,:]@t0[ids])[:,0]
            a=2*p[:,:,None]*(self.s*(T@self.O)-e[ids,i,None]*U)[:,None,:]
            add(a,e[ids,i]-1.,0)
            v=V[ids,:,i];s=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1)
            h=np.einsum('ni,nik->nk',s,z[ids,3:]);beta=(Ginv[ids]@z1[ids]@h[:,:,None])[:,:,0]
            p=np.einsum('ni,nik->nk',v,b[:,1:3]);q=np.einsum('ni,nik->nk',s,b[:,3:])-np.einsum('ni,nik->nk',beta,b[:,1:3])
            w=(v[:,None,:]@z1[ids])[:,0]
            a=RNEW*self.s*(q[:,:,None]*(n[ids]@self.O)[:,None,:]-2*k[ids,i,None,None]*p[:,:,None]*(w@self.O)[:,None,:])
            add(a,RNEW*k[ids,i],1)
        return sparse.vstack(Ds,format='csr'),np.array(rhs),np.array(which)

def proposals(views,c,trust,kscale=1.):
    As=[];rhs=[];cls=[]
    for s in views:
        A,b,w=s.rows(c);As.append(A);rhs.extend(b);cls.extend(w)
    n=len(rhs);W=sparse.coo_matrix((-np.ones(n),(np.arange(n),np.asarray(cls))),shape=(n,2)).tocsc()
    A=sparse.hstack((sparse.vstack(As,format='csc'),W),format='csc')
    c0=c.ravel();limit=.00229999;lo=np.maximum(-trust,-limit-c0);hi=np.minimum(trust,limit-c0)
    bounds=[*zip(lo,hi),(0,None),(.995,None)]
    opt=linprog(np.r_[np.zeros(3*M),1.,kscale],A_ub=A,b_ub=np.array(rhs),bounds=bounds,method='highs')
    return opt.x[:-2].reshape(M,3) if opt.success else np.zeros_like(c)
def verify(P):
    rng=np.random.default_rng(9237160);c=np.zeros((M,3));v=rng.normal(size=c.shape);v/=np.max(abs(v))
    J,b,_=P.rows(c);h=1e-7
    def values(x):
        z,t0,n,k,V,e,Ev,G=P.eval(x)
        return np.concatenate([sign*a for i in (0,1) for a in (e[:,i]-1,RNEW*k[:,i]) for sign in (-1,1)])
    a=values(h*v);z=values(-h*v);pd=J@v.ravel();fd=(a-z)/(2*h)
    err=float(np.max(abs(fd-pd)/(1+abs(fd))));res=float(np.max(abs(values(c)+b)))
    if err>2e-5 or res>1e-8:raise ArithmeticError(('registered common field generalized spectral/focal response',err,res))
    return err,res
class Bank:
    def __init__(self,F,cc,n,m,shift):
        self.F=F;self.cc=cc;self.grid=Grid(F,n,m,shift);self.memo={};self.spots={}
    def model(self,t):
        t=float(t)
        if t not in self.memo:
            z,_=self.grid.sample(t,self.cc)
            self.memo[t]=Samples(self.F,self.cc,t,self.grid.y,self.grid.v,z)
        return self.memo[t]
    def point(self,t,xy):
        xy=np.array(xy,dtype=float);key=(float(t),xy.tobytes())
        if key not in self.spots:
            if len(self.spots)>360:self.spots.clear()
            self.spots[key]=Samples(self.F,self.cc,float(t),xy[:,0],xy[:,1])
        return self.spots[key]
    def spot(self,c,kept):
        rr=[]
        for t,S in kept.items():
            if S:
                v=self.point(t,sorted(S)).price(c)
                rr.append([t,v['gram'],v['focus'],*v['focal_site']])
        return rr
    def measure(self,c,times,kept,feet,search):
        rows=[];z0=self.model(0.).eval(c)[0]
        for t in times:
            q=self.model(t);a=q.price(c)
            if feet:
                z=q.eval(c)[0];v=price(np.stack((z0,z)),RNEW,True)[0]['held_ordinary_and_opposite']
                a.update(ordinary=max(x[0] for x in v),opposite=min(x[1] for x in v))
            parent=self.grid.ref
            old=at(float(t),self.F.parent)
            a['gram']=float(max(a['gram'],np.max(abs(parent.pole(old)-1))))
            a['focus']=float(max(a['focus'],RNEW*abs(tensor((parent.pole0+POLE@old)[None])[3]).max()))
            rows.append(a)
            if search:
                bag=kept.setdefault(float(t),set());bag.add(tuple(a['focal_site']));bag.add(tuple(a['gram_site']))
        dirs=np.array([[0.,0.],[1,0],[-1,0],[0,1],[0,-1],[1,1],[-1,1],[1,-1],[-1,-1]])
        for a in sorted(rows,key=lambda x:-x['focus'])[:search]:
            t=a['t'];x=np.array(a['focal_site'])
            for j in range(3):
                xx=x[None]+dirs*np.array([.0039,.0036])*(.52**j);xx[:,0]=np.clip(xx[:,0],.0001,.9999992);xx[:,1]%=1
                z=self.point(t,xx).eval(c);x=xx[abs(z[3]).max(axis=1).argmax()]
            kept[t].add(tuple(x))
        r=self.spot(c,kept)
        g=max([x['gram'] for x in rows]+[x[1] for x in r]);k=max([x['focus'] for x in rows]+[x[2] for x in r])
        o=max(x.get('ordinary',1.) for x in rows);b=min(x.get('opposite',1.) for x in rows);low=min(x['upper_center'] for x in rows)
        return dict(gram=g,focus=k,contact=max(0.,o-1.,1-b,-low),rows=rows,spots=r)
def select_parent(F,data,kept):
    candidates=[('polar parent',np.zeros_like(np.asarray(data['coeff'])))]
    candidates.extend(('local step '+str(j+1),np.array(x['coeff'])) for j,x in enumerate(data['steps']))
    if data['steps']:
        candidates.extend(('scaled terminal '+str(f),f*np.array(data['coeff'])) for f in (.125,.25,.5,.75))
    worst=np.zeros((len(candidates),2))
    for t,S in kept.items():
        xy=np.array(sorted(S));base,B,iv=F.held(t,xy)
        for j,(_,c) in enumerate(candidates):
            z=base+B@at(t,c);G,_,_,k,_=tensor(z)
            worst[j,0]=max(worst[j,0],np.max(abs(np.linalg.eigvalsh(iv@G@iv.swapaxes(-1,-2))-1)))
            worst[j,1]=max(worst[j,1],RNEW*np.max(abs(k)))
    ids=np.unique(np.r_[0,np.argsort(worst[:,0]+4*np.maximum(0.,worst[:,1]-.993))[:3]])
    sub=Grid(F,36,131,.354);ts=np.unique(np.r_[np.linspace(0.,1.,15),TIMES,F.args[2]['time']]);records=[]
    for j in ids:
        label,c=candidates[j];r=worst[j].copy();contact=0.;z0,_=sub.sample(0.,c)
        for t in ts:
            z,iv=sub.sample(float(t),c);G,_,n,k,_=tensor(z)
            r[0]=max(r[0],np.max(abs(np.linalg.eigvalsh(iv@G@iv.swapaxes(-1,-2))-1)))
            r[1]=max(r[1],RNEW*np.max(abs(k)))
            vals=price(np.stack((z0,z)),RNEW,True)[0]['held_ordinary_and_opposite']
            contact=max(contact,max(x[0] for x in vals)-1.,1-min(x[1] for x in vals),-np.min(z[:,0,2]-RNEW*abs(n[:,2])))
        score=r[0]+4*max(0.,r[1]-.993)+2*contact;records.append([float(score),int(j),label,*r,contact])
    records.sort();j=records[0][1]
    return candidates[j][1],dict(all_known=[[a,*w] for (a,c),w in zip(candidates,worst)],common_full=records,chosen=candidates[j][0])
def path_marks(F,c,data):
    from r940_move_the_registered_cartesian_macro_cap_with_paired_three_dimensional_chord_windows_and_local_curvature_jets import Paths
    P=Paths(F,np.load(data));ans=[]
    for t in TIMES:
        Z,B=P.get(float(t));p=Z+B@at(float(t),c);dd=np.linalg.norm(p[P.i]-p[P.j],axis=1)
        for ratio,k in ((dd/P.L,'upper'),(dd/P.lower,'lower')):
            j=int(ratio.argmax() if k=='upper' else ratio.argmin());i1,i2=P.i[j],P.j[j]
            ans.append(dict(t=float(t),side=k,ratio=float(ratio[j]),length=float(P.L[j]),initial_lower=float(P.lower[j]),chord=float(dd[j]),
                       label1=[P.y[i1],P.v[i1]],label2=[P.y[i2],P.v[i2]],vertices=[int(i1)+1,int(i2)+1]))
    return ans
def merit(rr):
    return rr['gram']+2.5*max(0.,rr['focus']-.993)+1.5*rr['contact']
def main(root,aux,out):
    W,rim,table,phi=read_state(root,aux)
    def read(n):return json.loads(next(aux.rglob(n)).read_text())
    org=read('convex-hull-physical-initial-cap-and-corotated-full-movie-on-its-own-new-tensor.json')
    maps=read('positive-relative-two-shear-disk-maps-for-the-actual-released-initial-metric.json')
    before=read('compact_waist_cap_world_jets_with_material_path_radius_and_physical_contacts.json')
    if 'independent' not in before:raise ValueError('missing full space-time price of the actual last local world')
    ac=np.asarray(org['coeff']);rule=org['rule'];mc=np.array(maps['coeff'])
    if maps['chosen']=='original':ac=0.*ac;rule=([0.,0.,1.],0.)
    parent=np.array(before['parent_polar']);cc=np.array(before['coeff']);C=np.array(before['centers']);target=InitialMetric(W,ac)
    if np.any(parent[0]) or np.any(cc[0]) or np.any(mc[0]):raise ValueError('the actual initial source has a nonzero unaccounted layer')
    F=Field(W,rim,table,phi,ac,rule,mc,target,parent,C)
    # This initial budget changes the tube requirement as well as the spectrum.
    kept={}
    for t,y,v in before['kept']:kept.setdefault(t,set()).add((y,v))
    earlier=read('boundary_energy_and_full_metric_steps_of_the_cartesian_polar_macro_cap.json')
    for record in earlier['independent_geometry']:
        kept.setdefault(record['t'],set()).add(tuple(record['gram_site']))
    cc,selection=select_parent(F,before,kept)
    print('REPRICE EVERY SAVED LOCAL PARENT ON THE SAME INDEPENDENT BAD COORDINATES',selection,flush=True)
    marks=path_marks(F,cc,next(aux.rglob('genuine-initial-material-paths-common-planar-waist-skeleton-and-integer-vector-flows.npz')))
    print('ACTUAL FIXED-MATERIAL SPATIAL CHORD ENDPOINTS AND PATH BUDGETS',marks[-2:],flush=True)
    # These literal open-collar worlds are unaffected by every new control. Price them once on the new radius.
    hy,ha=np.meshgrid(np.array([0.,.00075,.0015,.003,.0045,.006]),np.arange(89)*TAU/89,indexing='ij')
    collar=[]
    for t in np.linspace(0.,1.,5):
        sv=Samples(F,cc,float(t),hy.ravel(),ha.ravel()/TAU);pr=sv.price(np.zeros((M,3)))
        collar.append(pr)
    print('LITERAL PRESERVED WAIST COLLAR IN THE ACTUAL COMMON INITIAL METRIC',max(collar,key=lambda a:a['gram']),flush=True)
    B=Bank(F,cc,26,83,.391);H=Bank(F,cc,39,127,.417)
    testxy=np.c_[np.linspace(.043,.873,39),(np.arange(39)*.3763+.024)%1.]
    probe=B.point(.675,testxy);base=probe.eval(np.zeros((M,3)));simple=(np.diff(base[3],axis=1)[:,0]>1e-4)&(np.diff(base[5],axis=1)[:,0]>1e-4)
    if np.count_nonzero(simple)<6:raise ValueError('insufficient simple physical principal pairs for the differential')
    validation=verify(B.point(.675,testxy[simple]))
    c=np.zeros((M,3));ts=np.unique(np.r_[np.linspace(0.,1.,17),TIMES,table['time']])
    start=H.measure(c,ts,kept,True,4);r=start;score=merit(r);trust=.00095
    out.mkdir(exist_ok=True);q=out/'actual_shared_bounded_initial_material_field_with_a_fixed_terminal_physical_cap.json'
    info=dict(n=N,k=K,R=RNEW,cap=.0023,selected_local_coefficients=cc.tolist(),parent_selection=selection,original_path_marks=marks,coeff=c.tolist(),validation=validation,waist_collar=collar,
              time_factor='(1-t)^2',rotation='about z through pi*t',initial=start,steps=[],trials=[])
    def save():q.write_text(json.dumps(info))
    save();print('SOURCE WITH THE LARGER REQUIRED ROLLING RADIUS AND THE ACTUAL MATERIAL-FIELD DIFFERENTIAL',validation,score,r['gram'],r['focus'],r['contact'],flush=True)
    for it in range(11):
        ref=H if it%3==2 else B;times=np.unique(np.r_[TIMES,np.linspace(.125,.875,4)])
        views=[ref.model(t) for t in times]
        views.extend(ref.point(t,sorted(S)) for t,S in kept.items() if S)
        d=proposals(views,c,trust,.85 if it%2 else 1.7);short=[]
        for a in (1.,.5,.25,.125):
            cand=c+a*d;v=[B.model(t).price(cand) for t in TIMES]
            short.append((max(x['gram'] for x in v)+2.5*max(0.,max(x['focus'] for x in v)-.993),a))
        ok=False
        for _,a in sorted(short)[:3]:
            cand=c+a*d;new=H.measure(cand,ts,kept,True,3);oldsites=H.spot(c,kept)
            old=dict(r,gram=max([r['gram']]+[x[1] for x in oldsites]),focus=max([r['focus']]+[x[2] for x in oldsites]))
            value=merit(new);info['trials'].append([it,a,value,new['gram'],new['focus'],new['contact']])
            if value>=merit(old)-1e-6 or new['focus']>old['focus']+.0002 or new['gram']>start['gram']+.0005:continue
            if np.max(abs(cand))>.002299999:raise ArithmeticError('initial diameter position budget')
            c=cand;r=new;score=value;info['coeff']=c.tolist();info['steps'].append(dict(iteration=it,alpha=a,coeff=c.tolist(),metrics=new))
            save();print('ACCEPTED A CHANGED INDUCED INITIAL METRIC AND THE TRANSPORTED SPATIAL DISPLACEMENT ACROSS THE REAL MOVIE',it,a,score,r['gram'],r['focus'],r['contact'],flush=True);ok=True;break
        trust=min(.0017,trust*1.16) if ok else trust*.48
        if not ok:save()
        if trust<.000035:break
    del B,H;phi.cache.clear();F.any_cache.clear();F.jet_cache.clear();F.O.fixed.clear()
    final=Bank(F,cc,56,179,.373);times=np.unique(np.r_[np.linspace(0.,1.,29),TIMES,table['time']])
    rr=final.measure(c,times,kept,True,len(times));info.update(independent=rr,kept=[[t,*a] for t,S in kept.items() for a in sorted(S)])
    info['largest_control']=float(np.max(np.linalg.norm(c,axis=1)));save()
    print('INDEPENDENT INDUCED INITIAL METRIC, CHANGED TRUE SPHERE AND UNCHANGED TERMINAL CAP',len(info['steps']),merit(rr),rr['gram'],rr['focus'],rr['contact'],info['largest_control'],rr['rows'][-1],flush=True)
if __name__=='__main__':main(*(Path(x) for x in sys.argv[1:4]))
