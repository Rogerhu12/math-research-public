"""Change the reciprocal shapes and the positive registration of the equal-moment physical family."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,bmat
from r940_price_the_complete_material_metric_and_steiner_moment_controls_on_the_analytic_reciprocal_sphere_movie import Model,quad,physical,flow,sphere,unit,local_frame
from r940_jointly_change_the_three_physical_nonconvex_rolling_spheres_and_their_positive_material_charts import compose,velocity


def tr(M):return np.trace(M,axis1=-2,axis2=-1)
def gram(a,b):return a.swapaxes(-1,-2)@b


class Section:
    def __init__(self,m,old,delta,k,qtab,wt,reference=None):
        self.m=m;self.c=old;self.k=k
        vals=self.fields(qtab,True)
        u,g,A,w,B,bi,G,Q,C,D=vals
        da=w/u**3;mh=.5*tr(bi@A);area=wt@da;mean=wt@mh;e=mean**2-4*np.pi*area
        if reference is None:reference=[mean,e]
        self.reference=reference;self.s=np.sqrt(reference[1]/e);self.d=delta+(reference[0]-self.s*mean)/(4*np.pi)
        du,dg,dAA,db,dw,dm,di=D
        det=A[:,0,0]*A[:,1,1]-A[:,0,1]**2;pos=det>0
        self.positive=wt@(u*np.maximum(det,0)/w**3)
        ddet=A[:,0,0,None]*dAA[:,:,1,1]+A[:,1,1,None]*dAA[:,:,0,0]-2*A[:,0,1,None]*dAA[:,:,0,1]
        self.dp=(wt*pos)@((du*det[:,None]+u[:,None]*ddet)/w[:,None]**3-3*(u*det/w**4)[:,None]*dw)
        darea=wt@(dw/u[:,None]**3-3*w[:,None]*du/u[:,None]**4)
        dmean=.5*wt@tr(bi[:,None]@dAA-bi[:,None]@db@(bi@A)[:,None])
        self.ds=-self.s*(2*mean*dmean-4*np.pi*darea)/(2*e);self.dd=-(mean*self.ds+self.s*dmean)/(4*np.pi)
    def fields(self,tab,der):
        UU,gg,AA=tab;c=self.c
        u=UU@c;g=np.einsum('nka,k->na',gg,c);A=np.einsum('nkab,k->nab',AA,c)
        w=np.sqrt(u*u+(g*g).sum(1));B=u[:,None,None]**2*np.eye(2)+g[:,:,None]*g[:,None,:];bi=np.linalg.inv(B)
        G=B/u[:,None,None]**4;Q=A/(u*w)[:,None,None];Z=np.linalg.solve(G,Q)
        D=None
        if der:
            du=UU[:,:self.k];dg=gg[:,:self.k];dA=AA[:,:self.k]
            db=2*(u[:,None]*du)[:,:,None,None]*np.eye(2)+dg[:,:,:,None]*g[:,None,None,:]+g[:,None,:,None]*dg[:,:,None,:]
            dw=(u[:,None]*du+np.einsum('ni,nki->nk',g,dg))/w[:,None]
            dm=db/u[:,None,None,None]**4-4*(du/u[:,None])[:,:,None,None]*G[:,None]
            di=dA/(u*w)[:,None,None,None]-(du/u[:,None]+dw/w[:,None])[:,:,None,None]*Q[:,None]
            D=du,dg,dA,db,dw,dm,di
        return u,g,A,w,B,bi,G,Q,Z,D
    def metric(self,n,der=False):
        E=local_frame(n);u,g,A,w,B,bi,G,Q,Z,D=self.fields(self.m.tab(n),der);s=self.s;d=self.d
        H=s*s*G+2*s*d*Q+d*d*(Q@Z)
        X=n/u[:,None];N=(u[:,None]*n+np.einsum('nij,nj->ni',E,g))/w[:,None]
        Y=s*X+d*N;DX=E/u[:,None,None]-n[:,:,None]*g[:,None,:]/u[:,None,None]**2
        DN=(np.eye(3)-N[:,:,None]*N[:,None,:])@E@A/w[:,None,None];DY=s*DX+d*DN
        if not der:return H,Y,DY
        du,dg,dA,db,dw,dm,di=D;Z=Z[:,None];dQZ=di@Z
        J=s*s*dm+2*s*d*di+d*d*(dQZ+dQZ.swapaxes(2,3)-Z.swapaxes(2,3)@dm@Z)
        J+=2*(s*G+d*Q)[:,None]*self.ds[None,:,None,None]+2*(s*Q+d*(Q@Z[:,0]))[:,None]*self.dd[None,:,None,None]
        dN=(du[:,:,None]*n[:,None]+np.einsum('nij,nkj->nki',E,dg)-dw[:,:,None]*N[:,None])/w[:,None,None]
        P=self.ds[None,:,None]*X[:,None]+self.dd[None,:,None]*N[:,None]-s*n[:,None]*du[:,:,None]/u[:,None,None]**2+d*dN
        return H,Y,DY,J,P


def rguard(m,c,n,section):
    k,h=physical(m,c,n)[-2:];lo=k.min();hi=k.max();s=section.s;d=section.d
    return min(s/hi+d,-s/lo-d,s*h.min()+d)


def measures(x0,X,wts):
    mag=[];masks=[]
    for sg,un in zip((1,-1),wts):
        a=np.zeros(len(x0));v=np.asarray(un);v=v/v.sum()
        if sg==1:a[-11:-11+len(v)]=v
        else:a[-len(v)-1:-1]=v
        p=x0-a@x0;q=X-a@X;U,s,V=np.linalg.svd((p*a[:,None]).T@q)
        O=U@np.diag([1,1,sg*np.linalg.det(U@V)])@V;err=q-p@O;mm=np.sqrt(a@np.sum(err*err,axis=1))
        mag.append(mm);masks.append(a[:,None]*err/mm)
    return np.array(mag),masks


def evaluate(seg,n,D,L,x0,wts,centers,der=False):
    ans=seg.metric(n,der);H,X,DX=ans[:3]
    E=local_frame(n);B=E.transpose(0,2,1)@D;color=B@L.transpose(0,2,1)
    eig,V=np.linalg.eigh(gram(color,H@color));mag,weights=measures(x0,X,wts)
    ret=dict(peak=np.max(abs(np.log(eig))),rms=np.sqrt(np.mean(np.log(eig)**2)),eig=[eig.min(),eig.max()],mag=mag)
    if not der:return ret
    J,XP=ans[3:];v,dv=velocity(n,D,centers);vel=np.einsum('nia,nki->nka',E,v)
    dclock=np.einsum('nia,nkib->nkab',E,dv)@L.transpose(0,2,1)[:,None]
    hgrad=[]
    for k in range(2):
        arr=[];eps=2e-5
        for sig in (-1.,1.):
            h=eps*sig;n1=n*np.cos(h)+E[:,:,k]*np.sin(h);t=E.copy();t[:,:,k]=np.cos(h)*E[:,:,k]-np.sin(h)*n
            HH=seg.metric(n1)[0];U=gram(local_frame(n1),t);arr.append(gram(U,HH@U))
        hgrad.append((arr[1]-arr[0])/(2*eps))
    Jclk=np.einsum('knab,njk->njab',np.stack(hgrad),vel)
    C=gram(color[:,None],Jclk@color[:,None]);dvgg=gram(dclock,(H@color)[:,None])
    C+=dvgg+dvgg.swapaxes(2,3)
    Jwhole=np.concatenate((gram(color[:,None],J@color[:,None]),C),axis=1)
    P=np.concatenate((XP,np.einsum('nia,nka->nki',DX,vel)),axis=1)
    JJ=[];val=[]
    for ee in ([1.,0.],[0.,1.],[.7071067811865476,.7071067811865476],[.7071067811865476,-.7071067811865476]):
        v=V@ee;den=eig@(np.array(ee)**2)
        JJ.append(np.einsum('ni,nkij,nj->nk',v,Jwhole,v)/den[:,None]);val.append(np.log(den))
    ret.update(J=np.vstack(JJ),res=np.concatenate(val),mJ=np.stack([np.einsum('ni,nki->k',w,P) for w in weights]))
    return ret


def run(m,coef,q,data,mo,qt,wt,out,j):
    k=q['physical_columns'];C=sphere(q['clock_level'])[0];delta=q['delta'];base=Section(m,coef[0],delta,k,qt,wt);cf=coef[j].copy()
    iz=(len(mo['phases'])-1)*j//2;n0=mo['directions'][0];E0=mo['derivatives'][0];n=mo['directions'][iz].copy();D=mo['derivatives'][iz].copy()
    G0,x0,_=base.metric(n0);T=gram(local_frame(n0),E0);L=np.linalg.inv(np.linalg.cholesky(gram(T,G0@T)))
    Gd=sphere(q['guard_level'])[0];guard=unit(np.vstack((Gd,data[j]['saddle'])));w=q['measures'];states=[];hist=[];target=q['target'] if j==2 else 0.
    cur=Section(m,cf,delta,k,qt,wt,base.reference);start=evaluate(cur,n,D,L,x0,w,C);nc=k+2*len(C)
    for it in range(q['steps']):
        cur=Section(m,cf,delta,k,qt,wt,base.reference);ct=evaluate(cur,n,D,L,x0,w,C,True)
        if it==0:
            # Compare the actual new physical shapes and reparametrized jets at a simple active eigenvalue.
            rng=np.random.default_rng(800+j);direction=rng.normal(size=nc);direction[:k]*=.08;direction/=np.linalg.norm(direction)
            h=3e-6;check=[];ma=[]
            for sig in (-1,1):
                test=cf.copy();test[:k]+=sig*h*direction[:k];ar=Section(m,test,delta,k,qt,wt,base.reference)
                nn,jd=compose(n,D,C,sig*h*direction[k:]);rr=evaluate(ar,nn,jd,L,x0,w,C,True)
                check.append(rr['res'][:2*len(n)]);ma.append(rr['mag'])
            mid=ct['res'][:2*len(n)];gap=abs(mid[:len(n)]-mid[len(n):]);idx=np.flatnonzero(gap>1e-3)
            ix=np.r_[idx,idx+len(n)];err=np.max(abs(((check[1]-check[0])/(2*h)-ct['J'][:2*len(n)]@direction)[ix]))
            me=np.max(abs((ma[1]-ma[0])/(2*h)-ct['mJ']@direction))
            print('REAL TOTAL PHYSICAL AND MAP DERIVATIVE CHECK',j,err,me,flush=True)
            assert err<2e-4 and me<1e-5
        mat=csr_matrix(ct['J']);M=csr_matrix(ct['mJ']);N=len(ct['res'])
        diff=cur.positive-base.positive;P=csr_matrix(np.r_[cur.dp,np.zeros(nc-k)][None,:]);allow=abs(diff)+1e-5
        A=bmat([[mat,-mat,-np.ones((N,1))],[-mat,mat,-np.ones((N,1))],[-M,M,np.zeros((2,1))],[P,-P,np.zeros((1,1))],[-P,P,np.zeros((1,1))],
                [csr_matrix(np.ones((1,nc))),csr_matrix(np.ones((1,nc))),np.zeros((1,1))]],format='csr')
        upper=[(0,q['physical_step'])]*k+[(0,q['clock_step'])]*(nc-k)
        lp=linprog(np.r_[np.full(2*nc,q['l1_penalty']),1.],A_ub=A,b_ub=np.r_[-ct['res'],ct['res'],ct['mag']-target,allow-diff,allow+diff,q['trust']],
                   bounds=upper+upper+[(0,None)],method='highs')
        if not lp.success:break
        step=lp.x[:nc]-lp.x[nc:2*nc];accepted=False
        for alpha in 2.**(-np.arange(11)):
            trial=cf.copy();trial[:k]+=alpha*step[:k];ss=Section(m,trial,delta,k,qt,wt,base.reference)
            g=rguard(m,trial,guard,ss)
            if g<q['radius_floor'] or abs(ss.positive-base.positive)>abs(diff)+2e-5:continue
            stepclock=alpha*step[k:];nx,DD=compose(n,D,C,stepclock)
            cand=evaluate(ss,nx,DD,L,x0,w,C)
            if cand['peak']>=ct['peak']-1e-6 or min(cand['mag'])<target-1e-5:continue
            states.append(stepclock);n,D,cf=nx,DD,trial;hist.append([alpha,cand['peak'],g,*cand['mag'],ss.positive-base.positive]);accepted=True;break
        if not accepted:break
    rep=evaluate(Section(m,cf,delta,k,qt,wt,base.reference),n,D,L,x0,w,C)
    print('JOINT ACTUAL EQUAL MOMENT SECTION',json.dumps(dict(phase=j,first=start['peak'],peak=rep['peak'],rms=rep['rms'],eigen=rep['eig'],signed=rep['mag'].tolist(),steps=hist,shape_change=float(np.linalg.norm(cf-coef[j])))),flush=True)
    np.savez_compressed(out/f'joint-balanced-reciprocal-sphere-{j}.npz',coeff=cf,clock_centers=C,clock_steps=np.array(states),history=np.array(hist),saddle=data[j]['saddle'],marks=data[j]['marks'])


    return cf,states


def fixed_layers(n,D,C,steps,mult):
    if mult==0:return n,D
    for step in steps:
        ns=max(1,int(np.ceil((2+3/.85)*np.sum(abs(step))/.19)))
        w=mult*step/ns
        for _ in range(ns):
            v,dv=velocity(n,D,C);p=n+np.einsum('nki,k->ni',v,w);dp=D+np.einsum('nkil,k->nil',dv,w)
            norm=np.linalg.norm(p,axis=1);n=p/norm[:,None];D=(dp-n[:,:,None]*np.einsum('ni,nil->nl',n,dp)[:,None,:])/norm[:,None,None]
    return n,D


def price_movie(m,data,cf,states,q,qt,wt,out):
    raw=[np.vstack((unit(d['marks']),unit(d['saddle'][None]))) for d in data]
    pp=[np.vstack((sphere(q['independent_level'])[0],raw[0]))];jj=[local_frame(pp[0])]
    tt=np.linspace(0,1,9)
    for a,b in zip(raw,raw[1:]):
        x,J=flow(pp[-1],jj[-1],a,b,tt[1:]);pp.extend(x);jj.extend(J)
    base=Section(m,cf[0],q['delta'],q['physical_columns'],qt,wt)
    g0,x0,_=base.metric(pp[0]);G=gram(local_frame(pp[0]),jj[0]);L=np.linalg.inv(np.linalg.cholesky(gram(G,g0@G)))
    centers=sphere(q['clock_level'])[0];guard=sphere(q['independent_level'])[0];record=[]
    for i,(p,J) in enumerate(zip(pp,jj)):
        t=i/16;seg=min(1,int(2*t));a=2*t-seg
        sc=Section(m,(1-a)*cf[seg]+a*cf[seg+1],q['delta'],q['physical_columns'],qt,wt,base.reference)
        p,J=fixed_layers(p,J,centers,states[0],a if seg==0 else 1-a)
        if seg:p,J=fixed_layers(p,J,centers,states[1],a)
        z=evaluate(sc,p,J,L,x0,q['measures'],centers)
        rec=[t,*z['eig'],z['rms'],*z['mag'],rguard(m,sc.c,guard,sc),sc.s,sc.d,sc.positive];record.append(rec)
    ret=np.array(record);print('INDEPENDENT COMPLETE JOINT MOVIE',json.dumps(dict(stations=len(record),nodes=len(pp[0]),ends=ret[[0,8,16]].tolist(),
        spectrum=[ret[:,1].min(),ret[:,2].max()],radius=ret[:,6].min())),flush=True)
    np.savez_compressed(out/'actual-registered-movie-after-joint-corrections.npz',controls=cf,diagnostics=ret,centers=centers,
        mid=np.array(states[0]),end=np.array(states[1]))


def main():
    q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    data=[np.load(next(root.rglob(f'analytic-reciprocal-sphere-6-{j}.npz'))) for j in range(3)];mo=np.load(next(root.rglob('degree-six-complete-physical-and-material-data.npz')))
    m=Model(6);m.centers=list(np.split(data[0]['axes'],np.cumsum([2*i+1 for i in range(6)])));coef=np.stack([x['coeff'] for x in data]);angular,wt=quad(q['quadrature']);qt=m.tab(angular)
    ans={j:run(m,coef,q,data,mo,qt,wt,out,j) for j in q['sections']}
    price_movie(m,data,[coef[0],ans[1][0],ans[2][0]],[ans[1][1],ans[2][1]],q,qt,wt,out)
if __name__=='__main__':main()
