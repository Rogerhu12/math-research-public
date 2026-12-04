"""Compute and test spatial steps with two implicit mirror amplitudes and free intervening sections."""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r938_bend_the_actual_horizontal_wide_sections_to_raise_short_registered_distances_under_physical_curvature_and_ball_constraints as W

def tangent_frame(f):
    N,D,area,k,rays=W.geometry(f)
    metric=D.transpose(0,2,1)@D
    C=np.linalg.inv(np.linalg.cholesky(metric))
    raw=f[3:][[0,1,1,2]].reshape(2,2,-1,3)
    H=raw.transpose(2,0,1,3)
    gram=np.linalg.inv(metric)
    gamma=np.einsum('nam,nmb,nijb->nija',gram,D.transpose(0,2,1),H)
    return C,gamma

def trust(f,d,limits):
    C,ga=tangent_frame(f)
    t=d[1:3].transpose(1,0,2)
    H=d[3:][[0,1,1,2]].reshape(2,2,-1,3).transpose(2,0,1,3)-np.einsum('nija,nab->nijb',ga,t)
    t=C@t;H=np.einsum('nai,nijc,nbj->nabc',C,H,C)
    slopes=[np.linalg.norm(d[0],axis=-1).max(),np.linalg.norm(t,axis=-1).max(),np.linalg.norm(H,axis=-1).max()]
    return slopes,float(min(1.,min(np.asarray(limits)/np.maximum(1.e-12,slopes))))

def contact(f,cols,fixed,r,cap):
    N,D,ar,k,ray=W.geometry(f)
    X=np.vstack((f[0],fixed[0]));normals=np.vstack((N,fixed[1]));nbase=len(X)
    reflect=np.array([1.,1.,-1.])
    X=np.vstack((X,X*reflect));normals=np.vstack((normals,normals*reflect));tree=cKDTree(X)
    if cols is not None:
        dn=np.cross(cols[:,2],f[1])+np.cross(f[2],cols[:,1])
        dn-=np.einsum('kni,ni->kn',dn,N)[:,:,None]*N;dn/=ar[None,:,None]
        def piece(a,j):
            ii=j%nbase
            if ii>=len(f[0]):return np.zeros((len(cols),3))
            return a[:,ii]*(reflect if j>=nbase else 1.)
    rows=[];report=[]
    for s in (-1.,1.):
        centers=X+s*r*normals;dist,idx=tree.query(centers,k=2)
        # A source coincides with its own tangent sphere boundary; the second
        # nearest candidate makes the row available at exact contacts, too.
        good=np.where(idx[:,0]==np.arange(len(X)),1,0)
        ii=np.arange(len(X));jj=idx[ii,good];dist=dist[ii,good]
        q=1-dist/r;rank=np.argsort(-q)
        i=rank[0]
        report.append(dict(sign=s,penetration=float(max(0.,r-dist[i])),source=int(i),target=int(jj[i]),chord=float(np.linalg.norm(X[i]-X[jj[i]]))))
        if cols is None:continue
        taken=0;seen=set()
        for i in rank:
            j=jj[i]
            key=(i%nbase,j%nbase,i//nbase==j//nbase)
            if key in seen or (i%nbase>=len(f[0]) and j%nbase>=len(f[0])):continue
            if dist[i]<1e-11:continue
            direction=(X[j]-centers[i])/dist[i]
            g=(piece(cols[:,0],i)+s*r*piece(dn,i)-piece(cols[:,0],j))@direction/r
            if np.linalg.norm(g)<1e-10:continue
            rows.append((float(q[i]),g));seen.add(key);taken+=1
            if taken>=cap:break
    return report,rows

class Grid:
    def __init__(self,world,x,phi,fixed,graph_data,opt):
        self.x=x;self.phi=phi;self.fixed=fixed;self.net=graph_data;self.o=opt
    def read(self,world,differential=False):
        f,R=world.evaluate(self.x,self.phi);f=f.reshape(6,-1,3)
        if np.min(R)<=.025:raise ValueError('Nonpositive physical chart radius')
        o=self.o;r=o['design_reach']
        cols=world.columns(self.x,self.phi) if differential else None
        if differential:k,dk,_=W.curvature_rows(f,cols)
        else:_,_,_,k,_=W.geometry(f)
        cp,acts=contact(f,cols,self.fixed,r,o['contact_rows_per_side'])
        sx,ph,left,right,need=self.net;points=world.evaluate(sx,ph)[0][0].reshape(-1,3)
        pts=np.vstack((left,points,right));nv=world.family.size
        if differential:
            dc=world.columns(sx,ph,True);dc=np.pad(dc,((0,0),(len(left),len(right)),(0,0)))
            g=W.graph_at(pts,dc,need,len(left),0,o,0);rr,net=g.read_at(np.zeros(nv),True)
        else:
            g=W.graph_at(pts,np.zeros((0,len(pts),3)),need,len(left),0,o,0);rr,net=g.read_at(np.empty(0),False)
        if not rr['worst']:raise ValueError('No registered path between the hard rims')
        nrm=np.linalg.norm(f[0],axis=1)
        peak=float(abs(k).max());penetr=max(row['penetration'] for row in cp)
        ratio=rr['worst'][0]['ratio'];size=float(nrm.max());wp=o['penetration_weight'];ww=o['spatial_size_weight'];wk=o['path_deficit_weight']
        terms=[r*peak,1+wp*penetr/r,1+wk*max(0.,1.-ratio),1+ww*max(0.,size/(5*r)-1)]
        report=dict(curvature=peak,balls=cp,radius=size,minimum_radial=float(R.min()),path=rr['worst'][0],
                    objective=float(max(terms)+.12*sum(terms)),terms=terms,mirror_length=float(world.target),
                    implicit_slopes=world.slope,mirror_amplitudes=world.ra.tolist())
        if not differential:return report
        rows=[[],[],[],[]]
        for j in range(2):
            for s in (-1.,1.):
                values=s*r*k[:,j];chosen=np.argsort(-values)[:o['curvature_rows_per_sign']]
                for q in chosen:rows[0].append((values[q],s*r*dk[:,j,q]))
        rows[1]=[(1+wp*q,wp*a) for q,a in acts]
        rows[2]=[(1+wk*(1-one-grad[0]),-wk*grad[1:]) for grad,one,_,_ in net]
        for i in np.argsort(-nrm)[:96]:
            rows[3].append((1+ww*(nrm[i]/(5*r)-1),ww*(cols[:,0,i]@f[0,i])/(5*r*nrm[i])))
        return report,(f,cols,rows)

def solve(v,data,spec,o):
    f,cols,groups=data;n=len(v);A=[];b=[]
    # Four family maxima and their maximum. The realized merit uses precisely
    # the same positive weights and floors as these finite supporting rows.
    for j,rows in enumerate(groups):
        for val,grad in rows:
            row=np.zeros(n+5);row[:n]=grad;row[n+j]=-1.;A.append(row);b.append(-val)
        row=np.zeros(n+5);row[n+j]=1;row[-1]=-1;A.append(row);b.append(0.)
    caps=np.r_[np.full(n-2,spec[0]),spec[1],spec[2]]
    minima=np.r_[np.full(n-2,-.35),-.045,0.]
    maxima=np.r_[np.full(n-2,.35),.09,1.]
    bounds=list(zip(np.maximum(-caps,minima-v),np.minimum(caps,maxima-v)))
    bounds += [(0.,None)]+[(1.,None)]*3+[(0.,None)]
    lp=linprog(np.r_[np.zeros(n),np.full(4,.12),1.],A_ub=np.array(A),b_ub=b,bounds=bounds,method='highs')
    report=dict(success=bool(lp.success),message=str(lp.message),rows=[len(rows) for rows in groups],variables=n)
    if not lp.success:return None,report
    step=lp.x[:n];slopes,scale=trust(f,np.tensordot(step,cols,axes=1),o['true_jet_limits'])
    report.update(linear_objective=float(lp.fun),predicted_family=lp.x[n:n+4].tolist(),jet_max=slopes,scale=scale)
    return step*scale,report
