"""Move selected Gauss sheets of the returned torus and keep its actual initial metric fixed."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx
from actual_integrated_conormal_change import Parent,support
from joint_first_and_later_torus_odd_supports import points,unique_rows,DEN,curve,spectrum,Periods,distances,period_record,report
from distinct_projected_gauss_sheets import features,make_catalogue,target_and_focus_rows,immutable_normal_metric,reconstruction_audit


class Body:
    def __init__(self,p):
        self.A=Parent(p,expected=48532695219);self.ts=self.A.ts
        self.g=json.loads((p/'preserved_diameter_and_the_measured_physical_curvatures_of_the_saved_two_endpoint_odd_support_worlds.json').read_text())
        z=np.load(p/'selected_regular_odd_world_from_the_saved_two_endpoint_quarter_family.npz')
        self.z=z;self.h=float(z['gain']);self.i=self.g['selected']
        if self.g['parent']['run']!=48527411227 or self.h!=self.g['gains'][self.i] or self.A.h>=0:
            raise ArithmeticError('wrong regular odd-support parent')
        self.base=self.g['support'][str(self.i)];self.D=arb(self.g['diameter_upper']).upper()
        self.oldL=arb(self.base['support_hessian']).upper();self.r=float(np.nextafter(float((self.D/10).upper()),np.inf))
    def eval(self,t,q):
        x,T,n,N=self.A.query(t,q)
        if self.h:
            b,d=support(n,N,self.z['modes'])
            c=self.h*curve(self.z['ticks'],t,self.z['clock'])
            x=x+np.einsum('pma,m->pa',b,c);T=T+d@c
        return x,T,n,N
    def ref(self,q):
        T=self.eval(0.,q)[1];return T@T.swapaxes(-1,-2)


def designs(Y,rows):
    x,T,n,N=Y
    pairs=[features(x,T,n,N,*c) for c in rows]
    shifts=np.stack([b for b,_ in pairs],axis=-1)
    jets=np.stack([j for _,j in pairs],axis=-1)
    return shifts,jets


def point_cost(Y,V,D,c,H,r,feet=None):
    x,T,n,N=Y;x=x+V@c;T=T+D@c
    errors=spectrum(T,H)[0];L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
    norm=np.linalg.eigvalsh((L@N)@(L@N).swapaxes(-1,-2))[:,1]
    if feet is None:return errors,r*np.sqrt(norm)
    xy=np.ascontiguousarray(x);ed=np.empty((len(x),2));ids=np.empty((len(x),2),np.int32)
    feet(len(x),xy,np.ascontiguousarray(n),ed,ids)
    d=x[ids]-x[:,None];l2=np.sum(d*d,axis=-1)
    foot=2*np.sum(d*n[:,None],axis=2)/np.maximum(l2,1e-24)
    return errors,np.column_stack((r*np.sqrt(norm),-r*foot[:,0],r*foot[:,1]))


def period_rows(T,D,grid,H0):
    n=len(T);P=Periods(T.reshape(*grid,2,3));L=np.linalg.inv(np.linalg.cholesky(H0))
    eig,Q=np.linalg.eigh(L@P.H@L.T);dirs=(L.T@Q).T
    forms=np.einsum('pij,kj->pki',P.D.reshape(n,2,2),dirs)
    inv=P.inverse.reshape(n,2,2);rho=P.density.ravel();field=np.einsum('pij,pkj->pki',inv,forms)
    energy=np.sum(forms*field,axis=-1)
    A=(.5*energy[:,:,None,None]*inv[:,None]-field[:,:,:,None]*field[:,:,None,:])@T[:,None]
    J=np.einsum('pkia,piam->km',(2*rho/n)[:,None,None,None]*A,D)/eig[:,None]
    return np.r_[-np.log(eig),np.log(eig)],np.vstack((-J,J))


def time_weight(t,l,c,r):
    if not l<t<=r:return 0.
    a=(t-l)/(c-l) if t<=c else (r-t)/(r-c)
    return a*a*(3-2*a)


def fit(B,window,rows,q,gq,hq,grid,H,Hg,H0):
    m=len(rows);c=np.zeros(m);history=[]
    l,center,r=window
    times=np.unique(np.r_[center,(l+center)*.5,(r+center)*.5,l+.75*(center-l),center+.25*(r-center)])
    cache=[]
    for t in times:
        w=time_weight(t,l,center,r)
        if not w:continue
        y=B.eval(t,q);gy=B.eval(t,gq);hy=B.eval(t,hq)
        V,D=designs(y,rows);_,F=designs(gy,rows);_,J=designs(hy,rows)
        cache.append((y,V*w,D*w,gy,F*w,hy,J*w))
    bound=np.array([(1-z[2])/4 for z in rows])
    gap=min(z[4]-z[3] for z in rows)
    room=min(.90*gap,.90*float((arb(B.g['diameter_lower']).lower()/10-B.oldL).lower()))
    if room<=0:return np.zeros(m,np.int64),history
    for _ in range(5):
        blocks=[];rhs=[];old=0.
        for y,V,D,gy,F,hy,J in cache:
            T=y[1]+D@c;GT=gy[1]+F@c
            val,load=target_and_focus_rows(T,y[3],H,D,B.r,48)
            vf,lf=target_and_focus_rows(GT,gy[3],Hg,F,B.r,52)
            hr,Rh=period_rows(hy[1]+J@c,J,grid,H0)
            for w,M,kind in ((val[0],load[0],0),(val[1],load[1],0),(vf[2],lf[2],1),(hr,Rh,2)):
                b=np.zeros((len(w),2*m+2));b[:,:m]=M
                if kind==0:b[:,m]=-1;old=max(old,float(max(w)))
                if kind==2:b[:,m+1]=-1
                blocks.append(b);rhs.append(-w if kind!=1 else np.maximum(0.,w+1e-8)-w)
        I=np.eye(m);bl=np.zeros((m,2))
        blocks.extend((np.column_stack((I,bl,-I)),np.column_stack((-I,bl,-I)),np.r_[np.zeros(m+2),bound][None]))
        rhs.extend((-c,c,[room]))
        lp=linprog(np.r_[np.zeros(m),1.,.08,np.full(m,.0002)],A_ub=np.vstack(blocks),b_ub=np.concatenate(rhs),
            bounds=[(-.8,.8)]*m+[(0.,None),(0.,None)]+[(0.,2.)]*m,method='highs')
        if not lp.success:break
        best=(old,0.,c)
        for gain in (1.,.5,.25,.125,.0625):
            v=np.rint(DEN*(c+gain*lp.x[:m]))/DEN
            if bound@abs(v)>room:continue
            cost=max(float(spectrum(y[1]+D@v,H)[0].max()) for y,_,D,_,_,_,_ in cache)
            if cost<best[0]-1e-9:best=(cost,gain,v)
        history.append([old,best[0],best[1],room])
        if not best[1]:break
        c=best[2]
    return np.rint(DEN*c).astype(np.int64),history


def field(B,t,q,groups):
    y=B.eval(t,q);x,T,n,N=y
    dx=np.zeros_like(x);dt=np.zeros_like(T);fail=[]
    for j,(window,rows,ticks,_) in enumerate(groups):
        w=time_weight(t,*window)
        if not w:continue
        for k,(row,c) in enumerate(zip(rows,ticks)):
            if not c:continue
            try:a,b=features(*y,*row)
            except ValueError as exc:
                fail.append([j,k,float(t),str(exc)]);continue
            dx+=w*(c/DEN)*a;dt+=w*(c/DEN)*b
    return y,dx,dt,fail


def held_price(B,groups,q,gq,hot):
    gains=[0.,1.,.5,.25,.125,.0625]
    end=arb(0);capacity=[]
    for w,rows,ticks,_ in groups:
        grad=sum((arb(abs(int(c)))/DEN*(1-arb(float(row[2])))/4 for row,c in zip(rows,ticks)),arb(0))
        loss=sum((arb(abs(int(c)))/DEN*(1-arb(float(row[2])))/4*(1+(1-arb(float(row[2])))/5)
                  for row,c in zip(rows,ticks)),arb(0))
        end+=arb(float(time_weight(1.,*w)))*loss
        capacity.append(str(grad.upper()))
    signs=[[str((arb(v).lower()-g*end.upper()/B.D).lower()) for v in B.base['signed']] for g in gains]
    image=[str((arb(B.base['image']).lower()-g*end.upper()).lower()) for g in gains]
    ids=[0]+[i for i in range(1,len(gains)) if min(map(arb,signs[i]))>arb(3)/10 and arb(image[i])>0]
    xy=unique_rows(np.vstack((q,B.A.B.qh,points((53,61),.795),hot[:,1:])))
    ht=np.unique(np.r_[B.ts,(np.arange(83)+.629)/83,hot[:,0],[v[0][1] for v in groups]])
    H=B.ref(xy);peak=np.zeros((len(ids),2));loc=np.zeros((len(ids),2,3));fail=[]
    for t in ht:
        y,_,d,bad=field(B,t,xy,groups)
        if bad:
            fail+=bad
            continue
        T=y[1]
        for j,i in enumerate(ids):
            v=spectrum(T+gains[i]*d,H)[0];ii=v.argmax(axis=0)
            for k in (0,1):
                if v[ii[k],k]>peak[j,k]:
                    peak[j,k]=v[ii[k],k];loc[j,k]=[t,*xy[ii[k]]]
    if fail:return dict(selected=0,transition_hits=fail[:24],partial_spectrum=peak.tolist(),signed=signs,image=image)
    keep=[0]+[j for j in range(1,len(ids)) if peak[j].max()<peak[0].max()-1e-8]
    hg=(43,49);hh=points(hg);ph=np.unique(np.r_[B.ts[::2],ht[::6]]);HH=[]
    for t in ph:
        y,_,d,bad=field(B,t,hh,groups)
        if bad:return dict(selected=0,transition_hits=bad,peak=peak.tolist())
        HH.append([Periods((y[1]+gains[ids[j]]*d).reshape(*hg,2,3)).H for j in keep])
    HH=np.asarray(HH);harm={}
    for k,j in enumerate(keep):
        mats=HH[:,k];harm[ids[j]]=[float(distances(mats,mats[0]).max()),*period_record(mats,ph,B.ts)]
    survivors=[j for j in keep[1:] if harm[ids[j]][0]<=harm[0][0]+2e-7]
    gx=unique_rows(np.vstack((gq,points((63,69),.323),hot[:,1:])))
    gt=np.unique(np.r_[ht,.0004380943670345601]);cost={ids[j]:np.zeros(3) for j in survivors};rejected={}
    for t in gt:
        if len(rejected)==len(survivors):break
        y,dx,dt,bad=field(B,t,gx,groups)
        if bad:return dict(selected=0,transition_hits=bad,peak=peak.tolist(),periods=harm)
        for j in survivors:
            i=ids[j]
            if i in rejected:continue
            x=y[0]+gains[i]*dx;T=y[1]+gains[i]*dt;n,N=y[2:]
            L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)));V=L@N
            focal=B.r*np.sqrt(np.linalg.eigvalsh(V@V.swapaxes(-1,-2))[:,-1])
            x=np.ascontiguousarray(x);nn=np.ascontiguousarray(n);ed=np.empty((len(x),2));nbr=np.empty((len(x),2),np.int32)
            B.A.B.g['fun'](len(x),x,nn,ed,nbr)
            d=x[nbr]-x[:,None];l2=np.sum(d*d,axis=-1)
            foot=2*B.r*np.sum(d*n[:,None],axis=-1)/np.maximum(l2,1e-24)
            val=np.array([focal.max(),(-foot[:,0]).max(),foot[:,1].max()])
            if not np.all(np.isfinite(val)):raise ArithmeticError('new sheet geometry has nonfinite prices')
            cost[i]=np.maximum(cost[i],val)
            if val.max()>=1:rejected[i]=float(t)
    good=[j for j in survivors if ids[j] not in rejected]
    pick=ids[min(good,key=lambda j:peak[j].max())] if good else 0
    return dict(selected=pick,selected_gain=gains[pick],gains=gains,held_ids=ids,held=peak.tolist(),locations=loc.tolist(),held_grid=[len(ht),len(xy)],
                periods=harm,geometry={str(i):v.tolist() for i,v in cost.items()},failed=rejected,geometry_grid=[len(gt),len(gx)],
                signed=signs,image=image,terminal_displacement=str(end.upper()),support_radii=capacity,
                scope='finite projection clearance and physical geometry; continuous sheet clearance outstanding')


def main():
    ctx.prec=176;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);B=Body(p)
    old=np.asarray(B.g['locations']).reshape(-1,3)
    q=unique_rows(np.vstack((points((43,47),.381),B.A.B.qh[::9],old[:,1:])))
    gq=unique_rows(np.vstack((points((47,53),.651),B.A.B.g['BG'].x[::3],[[.22961830252913165,.5311241889233471]])))
    hg=(31,35);hq=points(hg);H=B.ref(q);Hg=B.ref(gq);H0=Periods(B.eval(0.,hq)[1].reshape(*hg,2,3)).H
    times=np.unique(np.r_[B.ts[::7],B.ts[[140,164,328,-1]],old[:,0]])
    work=[];floors=[];checks=[]
    for t in times:
        y=B.eval(t,q);err=spectrum(y[1],H)[0];work.append(float(err.max()))
        floors.append(float(immutable_normal_metric(y[1],y[3],H,B.r).max()))
        if t==1.:checks=reconstruction_audit(y[1][::11],y[3][::11],H[::11],B.r)
    centres=[]
    for i in np.argsort(work)[::-1]:
        t=float(times[i])
        if t>.08 and all(abs(t-s)>.10 for s in centres):centres.append(t)
        if len(centres)==5:break
    centres.sort();borders=[max(.02,centres[0]-.14)]+[(x+y)/2 for x,y in zip(centres,centres[1:])]+[1.]
    groups=[]
    for i,c in enumerate(centres):
        window=(borders[i],c,borders[i+1]);y=B.eval(c,q);err=spectrum(y[1],H)[0].max(axis=1)
        hits=[]
        for j in np.argsort(err)[::-1]:
            if all(abs(y[2][j]@y[2][k])<.994 or np.linalg.norm(y[0][j]-y[0][k])>.15 for k in hits):hits.append(j)
            if len(hits)==30:break
        pool=[]
        for t in np.unique(np.r_[np.linspace(window[0],window[2],7),c]):
            yy=B.eval(t,gq);pool.append((yy[0],yy[2]))
        rows=make_catalogue(*y,H,hits,pool,.955)
        # Test both neighboring normal strata and remove only failing identities.
        allowed=[]
        grid=np.unique(np.r_[B.ts[(B.ts>=window[0])&(B.ts<=window[2])],np.linspace(window[0],window[2],13),c])
        for row in rows:
            try:
                for x,n in pool:
                    a,e,b,lo,hi,side=row;m=x@e-(n@e)*np.sum(x*n,axis=1)
                    if np.any((abs(n@a)>b-.002)&(m>lo)&(m<hi)):raise ValueError()
                allowed.append(row)
            except ValueError:continue
        for t in grid:
            if not allowed:break
            for qq in (q,gq,hq):
                x,_,n,_=B.eval(t,qq);remain=[]
                for row in allowed:
                    a,e,b,lo,hi,side=row;m=x@e-(n@e)*np.sum(x*n,axis=1)
                    if not np.any((abs(n@a)>b-.001)&(m>lo)&(m<hi)):remain.append(row)
                allowed=remain
        if allowed:control,trace=fit(B,window,allowed,q,gq,hq,hg,H,Hg,H0)
        else:control=np.array([],np.int64);trace=[]
        groups.append((window,allowed,control,trace))
    result=dict(parent=B.A.B.bound,original_selected=B.i,original_gain=B.h,fixed_initial=True,
        work_clock=times.tolist(),old_work=work,normal_metric_floor=floors,exact_square_root_check=checks,groups=[])
    for k,(win,rows,c,trace) in enumerate(groups):
        result['groups'].append(dict(window=win,axes=[[x.tolist(),y.tolist(),b,lo,hi,side] for x,y,b,lo,hi,side in rows],
                                    ticks=c.tolist(),denominator=DEN,trace=trace))
    result['independent']=held_price(B,groups,q,gq,old)
    report(o,'measured_independent_gauss_sheet_windows_world_controls_and_immutable_normal_metric.json',result)
    print('independent Gauss sheets and their normal-metric floors',B.i,max(floors),max(work),[(w,len(a),sum(c!=0),h) for w,a,c,h in groups],checks,result['independent'],flush=True)


if __name__=='__main__':main()
