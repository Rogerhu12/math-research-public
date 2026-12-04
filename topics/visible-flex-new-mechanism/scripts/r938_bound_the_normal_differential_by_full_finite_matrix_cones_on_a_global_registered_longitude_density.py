"""Finite separation for a registered density field. All four rows of the matrix cone move together."""
import numpy as np
from scipy.optimize import linprog


class Mesh:
    def __init__(self,G,y,angles):
        self.G=G;self.y=np.asarray(y);self.theta=np.asarray(angles)
        self.B,self.Bt,self.I=G.h.data(self.theta);bb,dd,hh=G.profiles(self.y)
        self.rad=[a@G.map for a in (hh,hh,bb,dd)]
        self.ang=[self.B,self.Bt,self.B,self.I]
        _,self.P,self.t,self.K,self.c,self.cp,self.ph=G.radial(self.y);self.ty=self.K*self.P**2
        self.base=np.stack((self.t[:,None]+(G.start+hh@G.fixed)@self.B.T,
            (G.start+hh@G.fixed)@self.Bt.T,1+(bb@G.fixed)@self.B.T,
            self.cp[:,None]+(dd@G.fixed)@self.I.T),axis=-1)

    def values(self,x):
        return self.base+np.stack([r@x@a.T for r,a in zip(self.rad,self.ang)],axis=-1)

    def rows(self,iy,it,coeff):
        return sum(np.einsum('i,ij,ik->ijk',coeff[:,k],self.rad[k][iy],self.ang[k][it])
                   for k in range(4)).reshape(len(iy),-1)

    def normal(self,vals):
        z,q,j,v=vals.transpose(2,0,1);b=np.sqrt(np.maximum(1-z*z,1e-16))
        u0=b/np.maximum(j,1e-12);u1=q/(b*np.maximum(j,1e-12))
        y0=-v*u0;y1=self.ty[:,None]*j/b-v*u1
        uu=u0*u0+u1*u1;yy=y0*y0+y1*y1;mix=u0*y0+u1*y1
        op=np.sqrt(np.maximum(0,.5*(uu+yy+np.hypot(uu-yy,2*mix))))/self.P[:,None]
        return op,(u0,u1,y0,y1)

    def describe(self,x):
        vals=self.values(x);op,D=self.normal(vals);z,q,j,v=vals.transpose(2,0,1)
        # The registered longitude is needed to compare world and material-angle maxima.
        cmat=self.G.fixed+self.G.map@x;b=self.G.B(self.y)
        reg=self.c[:,None]+self.theta[None,:]+(b@cmat)@self.I.T
        loc=[]
        for a,b in [(0,self.y[-1]),(0,.011),(.011,.0218),(.0218,.037),(.037,.09),(.09,self.y[-1])]:
            ids=np.flatnonzero((self.y>=a)&(self.y<=b))
            if not len(ids):continue
            s,h=np.unravel_index(np.argmax(op[ids]),op[ids].shape);s=ids[s]
            loc.append(dict(y=float(self.y[s]),theta=float(self.theta[h]),u=float(reg[s,h]%(2*np.pi)),op=float(op[s,h]),
                P=float(self.P[s]),t_y=float(self.ty[s]),j=float(j[s,h]),z=float(z[s,h]),z_theta=float(q[s,h]),u_y_at_theta=float(v[s,h]),
                columns=[[float(D[0][s,h]),float(D[2][s,h])],[float(D[1][s,h]),float(D[3][s,h])]],
                vertical_area_term=float(self.ty[s]*j[s,h]/np.sqrt(max(1-z[s,h]**2,1e-16)))))
        return dict(maximum=float(np.max(op)),density_min=float(np.min(j)),height_range=[float(z.min()),float(z.max())],peaks=loc)


def grid_angles(H,n,shift):
    x=H.x;center=(x[1:]+x[:-1])/2
    # Resolve narrow donor features in addition to a uniformly shifted full circle.
    diff=np.sum(abs(H.f(x[1:])-H.f(x[:-1])),axis=1)
    length=np.diff(x);cost=np.cumsum(length/(2*np.pi)+diff/max(np.sum(diff),1e-12))
    ids=np.searchsorted(cost,(np.arange(n)+.5)*cost[-1]/n)
    return np.unique(np.r_[2*np.pi*(np.arange(n)+shift)/n,center[ids],0.,np.pi/2,np.pi,3*np.pi/2])


class Bounds:
    def __init__(self,G,y,floor,cap):
        self.G=G;self.zpoints=np.asarray(y);self.h=G.profiles(self.zpoints)[2];self.t=G.raw_clock(self.zpoints)[0]
        self.table=G.h.bb.reshape(-1,len(G.h.scale));self.floor=floor;self.cap=cap;self.seen=set()
        self.rows=[];self.rhs=[]

    def scan(self,x,limit=4):
        G=self.G;C=G.fixed+G.map@x;j=1+C@self.table.T
        H=G.start+self.h@C;z=self.t[:,None]+H@self.table.T
        low=float(j.min());high=float(np.max(abs(z)));added=0
        for mode,values,target in [('j',-j,-self.floor),('z',z,self.cap),('m',-z,self.cap)]:
            for i in np.flatnonzero(np.max(values,axis=1)>target+3e-9):
                m=values[i];ids=np.argpartition(-m,min(limit,len(m))-1)[:limit]
                for k in ids:
                    if m[k]<=target+3e-9 or (mode,int(i),int(k)) in self.seen:continue
                    self.seen.add((mode,int(i),int(k)));a=self.table[k]
                    if mode=='j':
                        self.rows.append(-np.outer(G.map[i],a).ravel());self.rhs.append(1+G.fixed[i]@a-self.floor)
                    else:
                        s=1 if mode=='z' else -1;self.rows.append(s*np.outer(self.h[i]@G.map,a).ravel())
                        self.rhs.append(self.cap-s*(self.t[i]+(G.start+self.h[i]@G.fixed)@a))
                    added+=1
        return low,high,added


def program(rows,rhs,soft,bounds,trust,options):
    n=len(trust[0]);ng=n+2
    blocks=[np.c_[np.asarray(rows),-np.asarray(soft),np.zeros(len(rows))]];v=[np.asarray(rhs)]
    if bounds.rows:
        blocks.append(np.c_[np.asarray(bounds.rows),np.zeros((len(bounds.rows),2))]);v.append(np.array(bounds.rhs))
    blocks.extend((np.c_[np.eye(n),np.zeros(n),-np.ones(n)],np.c_[-np.eye(n),np.zeros(n),-np.ones(n)]));v.extend((np.zeros(n),np.zeros(n)))
    c=np.zeros(ng);c[-2:]=[1.,options['control_penalty']]
    return linprog(c,A_ub=np.vstack(blocks),b_ub=np.concatenate(v),bounds=list(zip(*trust))+[(0,None),(0,None)],
        method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})


def initial(G,W,guard,o,save):
    iy,it=np.indices(W.base.shape[:2]);iy=iy.ravel();it=it.ravel();bs=W.base[iy,it]
    rows=[];rhs=[];soft=[]
    for coeff,target,relax in [([1,0,0,0],o['height_cap'],0),([-1,0,0,0],o['height_cap'],0),
                               ([0,0,-1,0],-o['density_floor'],0),
                               ([0,0,1,0],3.8,1),([0,1,-1,0],0.,1),([0,-1,-1,0],0.,1),
                               ([0,0,-1,1],0.,1),([0,0,-1,-1],0.,1)]:
        w=np.tile(coeff,(len(iy),1));a=W.rows(iy,it,w);rows.extend(a);rhs.extend(target-np.sum(w*bs,axis=1));soft.extend([relax]*len(a))
    n=G.control.size;bound=o['coefficient_bound'];trust=(np.full(n,-bound),np.full(n,bound))
    guard.scan(G.control);report=[]
    for i in range(o['initial_cuts']):
        res=program(rows,rhs,soft,guard,trust,o)
        rec=dict(index=i,lp_status=int(res.status),message=res.message);report.append(rec)
        if not res.success:save(report);return None
        x=res.x[:n].reshape(G.control.shape);lo,hi,added=guard.scan(x)
        rec.update(objective=float(res.fun),slack=float(res.x[-2]),bernstein_minimum_density=lo,
                   turn_bernstein_maximum_absolute_height=hi,additional_cuts=added)
        save(report)
        if lo>=o['density_floor']-1e-8 and hi<=o['height_cap']+1e-8:return x
        if not added:return None
    return None


def lmi(vals,origin,P,ty,B):
    z,q,j,v=vals.transpose(2,0,1);z0,q0,j0,v0=origin.transpose(2,0,1)
    bp=B*P[:,None];b2=bp**2
    K=np.zeros((*z.shape,4,4))
    K[:,:,0,0]=2*j0*j-j0*j0-(1+z0*z0-2*z0*z)/b2
    K[:,:,0,1]=K[:,:,1,0]=j0*v+j*v0-j0*v0
    K[:,:,1,1]=1+2*v0*v-v0*v0
    K[:,:,0,2]=K[:,:,2,0]=q/bp
    K[:,:,1,2]=K[:,:,2,1]=ty[:,None]*j/bp
    K[:,:,2,2]=K[:,:,3,3]=1;K[:,:,2,3]=K[:,:,3,2]=z
    return K


def ray_gradient(vals0,mesh,ids,vec,B):
    i,j=ids;z,q,j0,v0=vals0[i,j].T
    a,b,c,d=vec.T;pc=B*mesh.P[i];r=j0*a+v0*b
    return np.stack((2*z*(a/pc)**2+2*c*d,2*c*a/pc,
                     2*r*a+2*c*mesh.ty[i]*b/pc,2*r*b),axis=-1)


def dispersed(excess,k,nb):
    ids=set()
    for jj in np.array_split(np.arange(excess.shape[0]),min(nb,excess.shape[0])):
        for ii in np.array_split(np.arange(excess.shape[1]),min(nb,excess.shape[1])):
            e=excess[np.ix_(jj,ii)]
            if np.max(e)>1e-10:
                a,b=np.unravel_index(np.argmax(e),e.shape);ids.add((int(jj[a]),int(ii[b])))
    flat=excess.ravel()
    for l in np.argpartition(-flat,min(k,len(flat))-1)[:k]:
        if flat[l]>1e-10:ids.add(tuple(map(int,np.unravel_index(l,excess.shape))))
    return tuple(np.array(c,dtype=int) for c in zip(*sorted(ids))) if ids else (np.array([],int),np.array([],int))


def cone_step(G,M,H,guard,x,B,o,save):
    origin=M.values(x);baseH=H.describe(x);current=x.copy();rows=[];rhs=[];soft=[];log=[];best=None
    trust=(np.maximum(-o['coefficient_bound'],x.ravel()-o['trust']),np.minimum(o['coefficient_bound'],x.ravel()+o['trust']))
    for k in range(o['cone_cuts']+1):
        vals=M.values(current);K=lmi(vals,origin,M.P,M.ty,B);values,vec=np.linalg.eigh(K)
        excess=-values[:,:,0];lo,hi,extra=guard.scan(current);sv=float(excess.max());op=M.normal(vals)[0];vmax=float(op.max())
        rec=dict(exchange=k,maximum_matrix_defect=sv,maximum_normal=vmax,chart_lower=lo,chart_upper=hi,new_chart_rows=extra);log.append(rec)
        if k and lo>=o['density_floor']-1e-8 and hi<=o['height_cap']+1e-8:
            hold=H.describe(current);rec['independent_work_normal']=hold['maximum']
            metric=max(vmax,hold['maximum'])
            if metric<max(float(M.normal(origin)[0].max()),baseH['maximum'])-1e-7 and (best is None or metric<best[0]):
                best=(metric,current.copy(),hold)
        save(log)
        if k>=o['cone_cuts'] or sv<=1e-7 and not extra:break
        iy,it=dispersed(excess,o['worst_rows'],o['buckets'])
        if len(iy):
            vv=vec[iy,it,:,0]
            w=ray_gradient(origin,M,(iy,it),vv,B);A=M.rows(iy,it,w)
            rows.extend(-A);rhs.extend(-excess[iy,it]-A@current.ravel());soft.extend(np.ones(len(iy)))
        if not rows:break
        # A small current-centered secondary L-infinity term prevents large unrelated coefficient moves.
        res=program(rows,rhs,soft,guard,trust,o)
        if not res.success:
            rec['lp_failure']=res.message;save(log);break
        rec['lp_slack']=float(res.x[-2]);new=res.x[:G.control.size].reshape(x.shape)
        rec['displacement']=float(np.max(abs(new-current)));save(log)
        if rec['displacement']<1e-9 and not extra:break
        current=new
    return best,log
