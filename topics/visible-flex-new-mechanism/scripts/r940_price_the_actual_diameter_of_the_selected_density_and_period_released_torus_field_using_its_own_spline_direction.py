"""Compute an intrinsic-budget-independent diameter bound for an actual new physical torus endpoint."""
from pathlib import Path
import json
import numpy as np
from forward_bounds import I,Map,Spline,isum,matbound,exp_small,normlast,radius,mob,linear,integer_diameter


def mnorm(x):
    return float(matbound(x))


class ReturnedEndpoint:
    def __init__(self,frames,raw,prior,index,node):
        j=0 if node==0 else -1
        ref=dict(prior)
        mapping={'c':'core','chart':'chart','shift':'shift','b':'first_mobius','normal_field':'normal_field',
                 'linear':'right_matrix','outer':'outer','return_coeff':'parent_return'}
        for a,b in mapping.items():
            ref[a]=frames[b][j].reshape(prior[a].shape)
        normal=ref['normal_field'].reshape(-1,3)
        ref['normal_weights']=np.ones(len(normal));ref['unmultiplied_normal']=normal
        ref['post_linear']=np.eye(3)+np.einsum('i,ijk->jk',ref['return_coeff'][:5],ref['ret_basis'])
        self.F=Map(ref);self.ret=I(ref['ret_b'])
        self.S=Spline(I(float(frames['steps'][index]))*I(raw['xyz'][j]))
        a=frames['physical_returns'][index,j]
        self.L=isum(I(a[k])*I(ref['ret_basis'][k]) for k in range(5));self.scale=exp_small(a[5])
        self.M=I(np.eye(3))+self.L
        H=self.F.hessian
        q=self.F
        hy=[];dy=[]
        for i in range(2):
            ds=isum(I(q.qfirst[i,k])*self.S.D[k] for k in range(2))
            hs=isum(I(q.qfirst[i,k])*q.qfirst[i,l]*self.S.H[k][l] for k in range(2) for l in range(2))
            hs+=isum(I(q.qsecond[i,k])*self.S.D[k] for k in range(2))
            hy.append(I(H[i])+hs)
            # A periodic first derivative has zero mean along its own unit circle.
            # Comparing with every circle point gives the factor integral dist = 1/4.
            dy.append(I(H[i])*.25+ds)
        z=np.stack(np.meshgrid(np.arange(32)/32,np.arange(32)/32,indexing='ij'),axis=-1).reshape(-1,2)
        R=(I(radius(self.F.at(z)))+isum(I(v) for v in H)/(8*32**2)+self.S.radius)
        b=I(radius(ref['ret_b']));T=I(mnorm(self.L));C=I(1)-b*R
        if C.l<=0:raise ArithmeticError('first pole enclosure')
        Z=R/C;Cf=I(1)-b*(1+T)*Z
        if Cf.l<=0:raise ArithmeticError('second pole enclosure')
        # M_b is an isometric similarity of inversion about its pole.
        # Its first three derivative norms on positive pole clearance c are
        # bounded by c^-2, 14|b|c^-3 and 84|b|²c^-4.
        J=I(1)/C.sq();B2=I(14)*b/(C*C.sq())
        Jf=I(1)/Cf.sq();D2=I(14)*b/(Cf*Cf.sq());D3=I(84)*b.sq()/Cf.sq().sq()
        dg=D2*T*Z*(1+T)+Jf*T
        d2g=D3*T*Z*(1+T).sq()+D2*(2*T+T.sq())
        first_norm=1+dg*J;second_norm=d2g*J.sq()+dg*B2
        self.hess=[float((self.scale*(first_norm*h+second_norm*d.sq())).h) for h,d in zip(hy,dy)]

    def at(self,z):
        x=I(z);q=x+self.F.disp.at(x)+self.F.shift
        p=self.F.at(x)+self.S.at(q);u=mob(p,-self.ret)
        return self.scale*mob(linear(u,self.M.T if hasattr(self.M,'T') else I(self.M.l.T,self.M.h.T)),self.ret)


def sqrt_upper(x):return np.nextafter(np.sqrt(np.nextafter(np.asarray(x,float),np.inf)),np.inf)
def sqrt_lower(x):return np.nextafter(np.sqrt(np.maximum(0,np.nextafter(np.asarray(x,float),-np.inf))),-np.inf)


def maximum_chord(a,b):
    best=np.zeros(len(a),dtype=np.int64)
    for i in range(4):
        for j in range(4):
            delta=a[:,i]-b[:,j]
            best=np.maximum(best,np.sum(delta*delta,axis=1))
    return best


class Patches:
    def __init__(self,F,Q=2**24):
        self.F,self.Q=F,Q
        self.err=2.**-20
        self.cache={}
        self.levels=[]
        self.best=0

    def corners(self,keys,n):
        keys=np.asarray(keys,dtype=np.int64).reshape(-1,2)
        off=np.array([[0,0],[1,0],[0,1],[1,1]])
        xyz=(keys[:,None,:]+off[None,:,:])%n
        # A fixed fine integer lattice provides one exact key for a spatial node across all levels.
        if 2**16%n:raise ValueError('unsupported dyadic material resolution')
        world=xyz*(2**16//n)
        ids=world[:,:,0]*(2**16)+world[:,:,1]
        missing=np.array([i for i in np.unique(ids) if int(i) not in self.cache],dtype=np.int64)
        for j in range(0,len(missing),1200):
            a=missing[j:j+1200];z=np.column_stack((a//(2**16),a%(2**16)))/2**16
            Y=self.F.at(z);P=np.rint((Y.l+Y.h)*(.5*self.Q)).astype(np.int64)
            if np.max(abs(P))>=2**28 or radius(Y-I(P)/self.Q)>self.err:
                raise ArithmeticError('fixed point-cloud rounding budget')
            self.cache.update((int(i),v.copy()) for i,v in zip(a,P))
        return np.asarray([self.cache[int(i)] for i in ids.ravel()]).reshape(len(keys),4,3)

    def broad(self,n):
        keys=np.indices((n,n)).reshape(2,-1).T
        P=self.corners(keys,n);self.best=integer_diameter(P[:,0])[0]
        lo,hi=P.min(axis=1),P.max(axis=1)
        H=float(isum(I(v) for v in self.F.hess).h)
        err=float((I(self.err)+I(H)/(8*n*n)).h)
        cutoff=float((I(sqrt_lower(self.best))/self.Q+2.**-15).l)
        rows=[]
        for i in range(len(keys)):
            d=np.maximum(abs(lo[i]-hi[i:]),abs(hi[i]-lo[i:]))
            squared=np.sum(d*d,axis=1)
            mx=np.nextafter(sqrt_upper(squared)/self.Q+np.nextafter(2*err,np.inf),np.inf)
            j=i+np.flatnonzero(mx>cutoff)
            if len(j):rows.append(np.column_stack([np.repeat(i,len(j)),j]))
        ids=np.vstack(rows) if rows else np.empty((0,2),int)
        return keys[ids]

    def evaluate(self):
        n=64;pairs=self.broad(n)
        off=np.array([[0,0],[1,0],[0,1],[1,1]],dtype=np.int64)
        while len(pairs):
            H=float(isum(I(x) for x in self.F.hess).h)
            err=float((I(self.err)+I(H)/(8*n*n)).h);nextset=[];max_upper=0.
            for j in range(0,len(pairs),3500):
                a=pairs[j:j+3500]
                Pa=self.corners(a[:,0],n);Pb=self.corners(a[:,1],n)
                sq=maximum_chord(Pa,Pb)
                self.best=max(self.best,int(sq.max()))
                cutoff=float((I(sqrt_lower(self.best))/self.Q+2.**-15).l)
                ub=np.nextafter(sqrt_upper(sq)/self.Q+np.nextafter(2*err,np.inf),np.inf)
                max_upper=max(max_upper,float(ub.max()))
                aa=a[ub>cutoff]
                if len(aa):nextset.append(aa)
            cand=np.concatenate(nextset) if nextset else np.empty((0,2,2),int)
            self.levels.append([n,int(len(pairs)),int(len(cand)),len(self.cache)])
            threshold=float((I(sqrt_upper(self.best))/self.Q+2.**-15).h)
            if not len(cand):return threshold
            if n>=8192:return max(threshold,max_upper)
            child=2*cand[:,:,None,:]+off
            ida=np.repeat(child[:,0],4,axis=1);idb=np.tile(child[:,1],(1,4,1))
            pairs=np.stack([ida,idb],axis=2).reshape(-1,2,2);n*=2
        return float((I(sqrt_upper(self.best))/self.Q+2.**-15).h)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    diag=json.loads((p/'dense-interpolated-torus-contact-witnesses.json').read_text())
    frames=np.load(p/'complete-physical-forward-parameter-frames-at-all-newly-validated-torus-times.npz')
    members=('new-common-density-and-returned-physical-torus-direction.npz',
             'common-period-and-area-released-time-local-shape-direction.npz',
             'actual-local-cartesian-shape-direction-and-entire-spatial-comparison-target.npz')
    member=next(n for n in members if (p/n).exists());raw=np.load(p/member)
    base=[dict(np.load(p/f'forward-coordinates-and-all-composed-physical-endpoint-fields-{i}.npz')) for i in (0,1)]
    j=diag['index'];start=ReturnedEndpoint(frames,raw,base[0],j,0)
    finish=ReturnedEndpoint(frames,raw,base[1],j,1)
    engine=Patches(start);upper=engine.evaluate()
    lower=float((I(sqrt_lower(engine.best))/engine.Q-2*engine.err).l)
    end=finish.at(base[1]['witness_raw_points']);chord=float(normlast(end[0]-end[1]).l)
    motion=float(((I(chord)-upper)/2).l)
    peak=max(v['curvature'] for v in diag['rows']+diag['refined'])
    result=dict(actual_direction_member=member,step=diag['step'],directed_initial_diameter=[lower,upper],terminal_support_lower=chord,
        directed_unmarked_motion_lower=motion,pure_second_derivative_bounds=start.hess,
        true_integer_vertex_square=engine.best,scale=engine.Q,error=engine.err,patch_pair_levels=engine.levels,
        previous_radius=diag['r'],measured_scaled_focus_after_true_diameter_upper=peak*upper/(10*diag['r']))
    (out/'adaptive-true-endpoint-diameter-of-the-returned-explicit-torus.json').write_text(json.dumps(result,indent=2)+'\n')
    print('new complete physical diameter, returned shape and focus budget',result,flush=True)

if __name__=='__main__':main()
