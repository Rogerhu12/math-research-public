"""Ordered normal-ball cuts on moving and retained material samples, including the lower reflection."""
import numpy as np
from scipy.spatial import cKDTree
from scipy import sparse


def fixed_points(groups,fields,model,disk,opt):
    rows=[];tags=[];labels=set()
    for g,F in zip(groups,fields,strict=True):
        for sel in (g.t<=model.a,g.t>=model.b):
            indices=np.flatnonzero(sel)
            if not len(indices):continue
            choose=indices[np.unique(np.linspace(0,len(indices)-1,min(len(indices),opt['fixed_rings_each']),dtype=int))]
            angles=np.unique(np.arange(min(len(g.u),opt['fixed_angles']))*len(g.u)//min(len(g.u),opt['fixed_angles']))
            for i in choose:
                if abs(g.t[i]-opt['pole_time'])<=2e-13:continue   # single regular Cartesian pole below
                for j in angles:
                    key=(float(g.t[i]),float(g.th[i,j]%(2*np.pi)))
                    if key in labels:continue
                    labels.add(key);rows.append(F[:3,i,j]);tags.append(key)
    rows.append([[0.,0.,disk.height],[1.,0.,0.],[0.,1.,0.]])
    tags.append((opt['pole_time'],0.))
    return np.asarray(rows).transpose(1,0,2),np.asarray(tags)


class Pairs:
    def __init__(self,J,t,u,fixed,tags,r,opt):
        self.n=len(t);self.f=fixed;self.r=r;self.opt=opt
        self.X,self.T,self.U=np.concatenate((J[:3],fixed),axis=1)
        self.labels=np.vstack((np.column_stack((t,u)),tags))
        A=np.stack((self.T,self.U),axis=-1)
        self.N=np.cross(self.U,self.T);areas=np.linalg.norm(self.N,axis=-1,keepdims=True)
        if np.min(areas)<=1e-12:raise ValueError('A nonpolar working or retained tangent frame is singular')
        self.minimum_area=float(np.min(areas));self.N/=areas
        self.pinv=np.linalg.solve(A.swapaxes(-1,-2)@A,A.swapaxes(-1,-2))
        self.mirror=np.array([1.,1.,-1.])

    def separate(self,J,rtest):
        X,T,U=np.concatenate((J[:3],self.f),axis=1)
        dX=X-self.X;dT=T-self.T;dU=U-self.U
        NN=np.cross(U,T);NN/=np.linalg.norm(NN,axis=-1,keepdims=True)
        nr=len(X);pooled=[];seen=0;small=0;zero=0;omitted_same_parameter=0
        worst_local=[0.,None];globalval=[0.,None];fixedval=[0.,None]
        cap=self.opt['pair_cut_count'];floor=self.opt['pair_distance_floor']
        for reflected,M in enumerate((np.ones(3),self.mirror)):
            Y=X*M;tree=cKDTree(Y)
            for k in range(0,nr,72):
                js=tree.query_ball_point(X[k:k+72],2*self.r*(1+2.e-12))
                i=np.repeat(np.arange(k,k+len(js)),[len(item) for item in js])
                if not len(i):continue
                j=np.concatenate(js).astype(int)
                same=(self.labels[i,0]==self.labels[j,0])&(abs(np.angle(np.exp(1j*(self.labels[i,1]-self.labels[j,1]))))<2e-12)
                take=~same if not reflected else np.ones_like(same)
                omitted_same_parameter+=int(sum(~take));i=i[take];j=j[take]
                # The opposite offset about a distant point cannot contain the source if |D|>2r.
                D=Y[j]-X[i];D0=self.X[j]*M-self.X[i];h2=np.sum(D*D,axis=1);h02=np.sum(D0*D0,axis=1)
                if not len(i):continue
                take=(h2>1e-22)&(h02>1e-22);zero+=int(sum(~take))
                i,j,D,D0,h2,h02=(v[take] for v in (i,j,D,D0,h2,h02))
                if not len(i):continue
                true=2*self.r*abs(np.einsum('ij,ij->i',D,NN[i]))/h2
                def remember(rec,ids):
                    if len(ids):
                        h=ids[np.argmax(true[ids])]
                        if true[h]>rec[0]:
                            rec[:]=[float(true[h]),dict(x=self.labels[i[h]].tolist(),y=self.labels[j[h]].tolist(),
                                reflected=bool(reflected),chord=float(np.sqrt(h2[h])),source_free=bool(i[h]<self.n),
                                target_free=bool(j[h]<self.n))]
                short=np.minimum(h02,h2)<floor**2
                remember(worst_local,np.flatnonzero(short));remember(globalval,np.flatnonzero(~short))
                remember(fixedval,np.flatnonzero((i>=self.n)&(j>=self.n)&~short))
                small+=int(sum(short))
                keep=~short&((i<self.n)|(j<self.n));i,j,D0,h02=(v[keep] for v in (i,j,D0,h02))
                if not len(i):continue
                dd=dX[j]*M-dX[i]
                xi=np.einsum('ijk,ik->ij',self.pinv[i],D0)
                base=np.sum(self.N[i]*D0,axis=1)[:,None]*self.N[i]
                E=base+dd-xi[:,0,None]*dT[i]-xi[:,1,None]*dU[i]
                norm=np.linalg.norm(E,axis=1)
                val=(2*rtest*norm-2*np.einsum('ij,ij->i',D0,dd))/h02-1
                ids=np.argsort(-val)[:cap]
                pooled.extend((float(val[h]),int(i[h]),int(j[h]),M,xi[h],E[h]/max(norm[h],1e-90),
                        D0[h],float(h02[h])) for h in ids)
                pooled.sort(key=lambda o:-o[0]);del pooled[cap:];seen+=len(i)
        info=dict(raw_reach_radius=self.r,physical_pairs_above_floor=globalval,physical_pairs_below_floor=worst_local,
            retained_to_retained_above_floor=fixedval,spatial_pairs_evaluated=seen,short_pairs_outside_cone=small,
            unresolved_zero_chords=zero,same_time_and_angular_label_within_2e_12_omitted=omitted_same_parameter,
            minimum_old_frame_area=self.minimum_area,minimum_retained_material_t=float(self.labels[self.n:,0].min()),
            minimum_retained_z=float(self.X[self.n:,2].min()),mirrored_zero_chords_require_material_identification=True,
            retained_points=len(self.f[0]),working_upper_points=self.n,floor=floor,relaxed_radius_in_cone=rtest,
            max_work_cone_above_floor=pooled[0][0] if pooled else None)
        return pooled,info

    def cut(self,model,x,J):
        rtest=min(self.r,1/model.K)
        items,info=self.separate(J,rtest)
        if not items:return info
        i=np.array([h[1] for h in items]);j=np.array([h[2] for h in items]);M=np.array([h[3] for h in items])
        xi=np.array([h[4] for h in items]);e=np.array([h[5] for h in items])
        D=np.array([h[6] for h in items]);d=np.array([h[7] for h in items])[:,None]
        t=2*rtest*e/d;p=t-2*D/d
        gi=np.zeros((len(i),6,3));gj=gi.copy()
        gi[:,0]=-p;gi[:,1]=-xi[:,0,None]*t;gi[:,2]=-xi[:,1,None]*t;gj[:,0]=p*M
        def subset(g,idx):
            ids=np.flatnonzero(idx<self.n)
            if not len(ids):return sparse.csr_matrix((len(i),model.n))
            row=model.world(g[ids],idx[ids]).tocoo()
            return sparse.csr_matrix((row.data,(ids[row.row],row.col)),shape=(len(i),model.n))
        model.add(3,subset(gi,i)+subset(gj,j),np.asarray([h[0] for h in items]),x)
        return info
