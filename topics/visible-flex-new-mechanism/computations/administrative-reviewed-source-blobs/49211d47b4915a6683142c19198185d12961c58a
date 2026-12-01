"""A single closed physical path through actual common affine and conformal spatial maps."""
import numpy as np
from scipy.spatial.distance import pdist
from r935_global_ambient_conformal_motion_and_ordered_normal_ratio_transform import (
    transform as ambient,geometry,extrema,directed_ratios,INNER,MAX_W)
from r935_two_ambient_shells_with_common_metric_and_all_ordered_spatial_contacts import World,edges
from r935_linear_anisotropy_cones_and_true_euclidean_conformal_scalar_windows import (
    symmetric,root,anisotropy,aperture,window_realizations,evaluations)


def identity():
    return np.r_[np.ones(3),np.zeros(14)]


def node_value(c,t,knots):
    j=np.clip(np.searchsorted(knots,t,side='right')-1,0,len(knots)-2)
    h=(t-knots[j])/(knots[j+1]-knots[j]);a=h**3*(10-15*h+6*h*h)
    return (1-a)*c[j]+a*c[j+1]


def apply(Y,c):
    L=symmetric(c[:6]);radius=np.exp(c[10])
    if np.min(np.linalg.eigvalsh(L))<=0:raise ValueError('nonpositive physical symmetric linear map')
    q=np.zeros((3,10));q[0,:3]=c[6:9];q[0,3]=c[9];q[0,4:]=c[11:]
    return radius*ambient((Y@L.T)/radius,q,1.,0)


class Moving(World):
    def __init__(self,old,state,prior,grid,cfg):
        super().__init__(old,state,grid,cfg)
        self.prior=np.asarray(prior['controls']);self.knots=np.asarray(cfg['knots']);self.old={}
    def source(self,t,i):
        if (t,i) not in self.old:
            self.old[t,i]=ambient(super().source(t,i),self.prior,t,i)
        return self.old[t,i]
    def at(self,t,i,q):
        return apply(self.source(t,i),node_value(q[i],t,self.knots))


def candidate_windows(grids,controls,leg,j,opt):
    t=opt['knots'][j];blocks=[g.source(t,leg) for g in grids]
    Y=np.concatenate(blocks);L=np.concatenate([g.sides[leg].L for g in grids])
    T=L@Y[:,1:3];P,report=anisotropy(T,opt)
    A,B=[s.Y[:,0] for s in grids[0].endpoint(controls)];da=pdist(A);db=pdist(B);D=da.max()
    partner=edges(np.argmax(abs(db-da)),len(A));initial=np.linalg.norm(A[partner[0]]-A[partner[1]])
    # Contact partners must be distinct material labels. Each offset grid has its
    # own source/target collection, even if the two grids share the same polar labels.
    def source_rows(pre):
        rows=[]
        for g,y in zip(grids,blocks):
            X,N,G,k=geometry(y@pre.T,g.sides[leg].L)
            lo,hi=extrema(X,N);ii=np.arange(len(X))
            bl=directed_ratios(X,N,ii,lo);bh=directed_ratios(X,N,ii,hi)
            rows.append((X,N,G,np.column_stack((np.minimum(k[:,0],bl),np.maximum(k[:,1],bh)))))
        return rows
    def measures(rows,w,logscale):
        ret=[]
        for X,N,G,K in rows:
            ww=w@w;dil=np.exp(-logscale)
            u=dil*(1+2*X@w+ww*np.sum(X*X,axis=1))
            nu=2*dil*(N@w+ww*np.sum(X*N,axis=1))
            ret.append([np.max(abs(G/u[:,None]**2-1)),.1*D*np.max(abs(u[:,None]*K+nu[:,None]))])
        return np.max(ret,axis=0)
    out=[];attempts=[]
    base=measures(source_rows(np.eye(3)),np.zeros(3),0.)
    for blend in opt['linear_blends']:
        M=(1-blend)*np.eye(3)+blend*P;pre=root(M)
        raws=[y@pre.T for y in blocks]
        cut=max(1.,1.015*max(np.linalg.norm(r[:,0],axis=1).max() for r in raws)/INNER)
        data=source_rows(pre)
        levels=measures(data,np.zeros(3),0.)
        lin=np.r_[[pre[0,0],pre[1,1],pre[2,2],pre[0,1],pre[0,2],pre[1,2]],np.zeros(4),np.log(cut),np.zeros(6)]
        out.append((lin,dict(blend=blend,kind='actual anisotropy map, conformal factor one',
                             sampled=levels.tolist())))
        # Relaxed finite design levels can still produce a true improvement to
        # the whole trajectory. All physical ratios are recomputed independently.
        for es,ks in opt['windows']:
            eta=max(.001,float(max(base[0],levels[0])*(1+es)))
            gain=max(.97,float(max(base[1],levels[1])*(1+ks)))
            cons=[aperture(v,.1*D,eta,gain,cut) for v in data]
            mat=np.vstack([v[0] for v in cons]);rhs=np.concatenate([v[1] for v in cons])
            tests=[(mat,rhs,'physical')]
            if leg==1 and t==1:
                x=raws[0][partner,0,:];d=np.linalg.norm(x[0]-x[1]);u=evaluations(x)
                old_gap=abs(np.linalg.norm(B[partner[0]]-B[partner[1]])-initial)
                target=max(old_gap*1.02,opt['chord_target']*D)
                # Either a full macro goal or a useful intermediate true chord can be requested.
                for displacement in (target,.6*D):
                    if np.linalg.norm(B[partner[0]]-B[partner[1]])>=initial:
                        C=d/(initial+displacement)
                        tests.append((np.vstack((mat,u[0]+u[1])),np.r_[rhs,2*C],'expanding true chord'))
                    elif initial>displacement:
                        C=d/(initial-displacement)
                        # These two stronger halfspaces imply the full hyperbolic strip.
                        tests.append((np.vstack((mat,-u)),np.r_[rhs,-C,-C],'contracting true chord'))
            for mat0,rhs0,name in tests:
                values,diag=window_realizations(mat0,rhs0,cut,opt)
                attempts.append(dict(blend=blend,eta=eta,gain=gain,kind=name,search=diag))
                for v in values:
                    w=np.asarray(v['w'])*cut
                    if np.linalg.norm(w)>=MAX_W:raise ValueError('window outside the reversible cutoff parameter range')
                    raw=w/np.sqrt(1-w@w/MAX_W**2)
                    ctrl=np.r_[[pre[0,0],pre[1,1],pre[2,2],pre[0,1],pre[0,2],pre[1,2]],raw,v['log_scale'],np.log(cut),np.zeros(6)]
                    out.append((ctrl,dict(blend=blend,eta=eta,gain=gain,kind=name,window_violation=v['realization_error'],
                        sampled=measures(data,np.asarray(v['w']),v['log_scale']).tolist())))
            if len(out)>=opt['pool']:break
    def rank(pair):
        e,k=pair[1]['sampled']
        return e+opt['local_curvature_weight']*max(0,k-1)
    os=sorted(out,key=rank)
    tops=[os[0],min(out,key=lambda p:p[1]['sampled'][0]),min(out,key=lambda p:p[1]['sampled'][1])]
    constrained=[p for p in os if 'chord' in p[1]['kind']]
    if constrained:tops.append(constrained[0])
    return list({tuple(x): (x,h) for x,h in tops}.values()),dict(anisotropy=report,attempts=attempts)
