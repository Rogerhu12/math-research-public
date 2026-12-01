"""Separate six-dimensional Cartesian metric steps with whole inner-hull depth, area and material chord."""
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from r938_actual_terminal_affine_motion_and_spherical_support_cuts_on_the_cubic_helix import terminal_table_maps
from r938_joint_cartesian_facet_depth_and_chord_fixed_endpoint_area_of_the_cubic_helix import ramp

BP=np.asarray([np.diag([i==j for i in range(3)]).astype(float) for j in range(3)]+[
    np.outer(np.eye(3)[i],np.eye(3)[j])+np.outer(np.eye(3)[j],np.eye(3)[i]) for i,j in ((0,1),(0,2),(1,2))])

def scalar(a):
    return np.einsum('...i,kij,...j->...k',a,BP,a,optimize=True)

def sym_rows(E):
    return np.einsum('...ij,kij->...k',E,BP,optimize=True)

def taper_matrix(table,K,anchor,arcs):
    v=np.einsum('...k,k->...',terminal_table_maps(table,arcs),K.ravel())
    v[:,6]-=ramp(len(table),arcs)[:,None]*(anchor@K)
    return v

def proper_to(a,b):
    u=a/np.linalg.norm(a);v=b/np.linalg.norm(b)
    h=np.cross(u,v);c=float(u@v)
    if c<-.999:raise ArithmeticError('positive square root lost its acute chord alignment')
    K=np.array([[0.,-h[2],h[1]],[h[2],0.,-h[0]],[-h[1],h[0],0.]])
    return np.eye(3)+K+K@K/(1+c)

def longest(rows,key,n):
    if len(rows)<=n:return np.arange(len(rows))
    return np.argpartition(key,-n)[-n:]

class EndData:
    def __init__(self,shell,q,rule,rows):
        M=shell.mesh;self.Y=shell.end+shell.B@q
        self.white=M.W@self.Y[:,1:3]
        self.T=self.Y[:,1:3]
        cross=np.cross(self.T[:,0],self.T[:,1])
        self.norm=cross/np.linalg.norm(cross,axis=1)[:,None]
        h=np.einsum('ni,nki->nk',self.norm,self.Y[:,3:6],optimize=True)
        self.II=h[:,[0,1,1,2]].reshape(-1,2,2)
        self.Q=self.T[rule.ids];self.w=rule.w;self.target=rule.area
        self.ids={tuple(v):i for i,v in enumerate(M.labels)}
        self.ball=[]
        for r in rows:
            if r['geometric_time']!=1.:continue
            pair=r['balls'][1:3]
            if any(tuple(k) not in self.ids for k in pair):continue
            i,j=[self.ids[tuple(k)] for k in pair]
            for u,v in ((i,j),(j,i)):
                d=self.Y[v,0]-self.Y[u,0];l=np.linalg.norm(d)
                # The inherited complete geometry read re-evaluates all near-label
                # contacts with its original moment rule. A fresh direct
                # subtraction is used in this proposer only for well-scaled d.
                if l>1.e-6:self.ball.append((self.norm[u],d))

    def area(self,P):
        G=self.Q@P@self.Q.swapaxes(1,2)
        j=np.sqrt(np.maximum(0,np.linalg.det(G)));w=self.w*j
        if np.min(j)<=0:raise ArithmeticError('rank loss in area supporting plane')
        grad=.5*np.einsum('n,nij->ij',w,self.Q.swapaxes(1,2)@np.linalg.inv(G)@self.Q,optimize=True)
        return float(sum(w)/self.target),sym_rows(grad)/self.target

def solve_metric(shells,table,rules,facets,rows,pair,peaks,tau,arcs,trust,area_gain):
    chain_report,_=facets.read(table[-1])
    chain=facets.chain
    if not chain:return None,dict(reason='no nonzero-degree inner chain for this shape')
    state=[EndData(s,table[-1],r,rows) for s,r in zip(shells,rules,strict=True)]
    a,b=[state[0].Y[state[0].ids[tuple(x)],0] for x in pair]
    chord=b-a;l2=float(chord@chord)
    if l2<1.e-12:return None,dict(reason='short marked diameter chord')
    # Physical lattice units cancel the unnormalized exact triangle normal.
    x=np.asarray(chain['midpoints'],dtype=float)/2**chain['lattice_power'];source=x[chain['source_index']]
    ids=np.asarray(chain['oriented_faces'],dtype=int)
    N=np.cross(x[ids[:,1]]-x[ids[:,0]],x[ids[:,2]]-x[ids[:,0]])
    a0=np.einsum('ni,ni->n',N,x[ids[:,0]]-source)
    if np.any(a0<=0):return None,dict(reason='nonpositive floating proposal for a verified lattice triangle')
    N=N/a0[:,None]
    error=float(Fraction(chain['source_error'])+Fraction(chain['partner_error']))
    M=np.sqrt(1.+3*trust)
    area0=np.asarray([s.area(np.eye(3))[0] for s in state])
    goal=np.minimum(1.,area0+area_gain)
    # Unknowns are (P-I)_sym[6], radius in physical units and the
    # common positive-area shortfall. Complete global Gram at the endpoint
    # and both signs of the shape operator/ball give the other constraints.
    A=[];rhs=[];P=np.eye(3);r=float(Fraction(chain_report['terminal_depth_lower']))
    init_r=r;ep=0.;best=None;trace=[]
    def add(v,z):
        A.append(np.asarray(v,dtype=float));rhs.append(float(z))
    for S in state:
        for n,d in S.ball:
            k=tau*abs(float(n@d));g=float(peaks[2])+.004
            # U(I+E,n)<=1+n^T E n /2. Both oriented normal-ball signs.
            add(np.r_[k*scalar(n)-g*scalar(d),0.,0.],g*(d@d)-2*k)
    ident=np.eye(3)
    for it in range(16):
        evals,evec=np.linalg.eigh(P);physical_ok=evals[0]>=1.-3*trust-1.e-8
        if not physical_ok:raise ArithmeticError('bounded matrix trust unexpectedly failed positivity')
        # 4x4 Schur complement, with n/a in physical units.
        D=np.zeros((len(N),4,4));D[:,:3,:3]=P;D[:,3,3]=1.
        D[:,:3,3]=D[:,3,:3]=(r+M*error)*N
        val,V=np.linalg.eigh(D);hi=float(-val[:,0].min())
        for j in longest(N,-val[:,0],24):
            v=V[j,:3,0];w=V[j,3,0];cross=2*w*float(v@N[j])
            add(np.r_[-scalar(v),-cross,0.],float(v@v+w*w+M*error*cross))
        active_area=[]
        for k,S in enumerate(state):
            ratio,grad=S.area(P);active_area.append(ratio)
            e=P-ident
            now=np.array([e[0,0],e[1,1],e[2,2],e[0,1],e[0,2],e[1,2]])
            add(np.r_[-grad,0.,-1.],ratio-goal[k]-grad@now)
            hg=S.white@P@S.white.swapaxes(1,2)
            gval,gv=np.linalg.eigh(hg)
            upper=peaks[0]+1.+.003;lower=max(.01,1.-peaks[3]-.004)
            for side,ref,ix in ((1,upper,1),(-1,lower,0)):
                err=side*(gval[:,ix]-ref);hi=max(hi,float(err.max()))
                for j in longest(S.white,err,6):
                    z=gv[j,:,ix]@S.white[j];add(np.r_[side*scalar(z),0.,0.],side*(ref-z@z))
            U=1.+.5*np.einsum('ni,ij,nj->n',S.norm,P-ident,S.norm)
            metric=S.T@P@S.T.swapaxes(1,2);bound=peaks[1]+.005
            for side in (-1,1):
                Vmat=bound*metric-side*tau*U[:,None,None]*S.II
                kv,kvec=np.linalg.eigh(Vmat);err=-kv[:,0];hi=max(hi,float(err.max()))
                for j in longest(S.T,err,6):
                    z=kvec[j,:,0];t=z@S.T[j];k0=side*tau*float(z@S.II[j]@z)
                    add(np.r_[.5*k0*scalar(S.norm[j])-bound*scalar(t),0.,0.],bound*(t@t)-k0)
        feasible=hi<2.e-7 and min(np.asarray(active_area)-goal+ep)>-2.e-7
        if feasible:
            score=r-1.4*ep
            if best is None or score>best[0]:best=(score,P.copy(),r,ep,list(active_area))
        trace.append(dict(radius=r,common_area_slack=ep,area_ratios=active_area,worst_separated_residual=hi,
                          finite_proposal_feasible=bool(feasible)))
        objective=np.r_[np.zeros(6),-1.,1.4]
        fit=linprog(objective,A_ub=np.asarray(A),b_ub=rhs,A_eq=[np.r_[scalar(chord)/l2,0.,0.]],b_eq=[0.],
                    bounds=[(-trust,trust)]*6+[(max(0.,init_r-.006),init_r+.030),(0.,.04)],method='highs')
        if not fit.success:break
        P2=ident+np.einsum('k,kij->ij',fit.x[:6],BP)
        if it and max(abs(P2-P).max(),abs(fit.x[6]-r),abs(fit.x[7]-ep))<1.e-10:break
        P=P2;r=float(fit.x[6]);ep=float(fit.x[7])
    meta=dict(iterations=trace,starting_area=area0.tolist(),target_area_lower=goal.tolist(),
              directed_certificate=False,tangent_short_ball_selection='actual endpoint material partners; full trial retested')
    if best is None:return None,meta
    _,P,r,slack,ratios=best
    w,V=np.linalg.eigh(P);A0=(V*np.sqrt(w))@V.T
    rotation=proper_to(chord@A0,chord);K=A0@rotation.T-np.eye(3)
    meta.update(P=P.tolist(),applied_matrix=(K+np.eye(3)).tolist(),anchor=a.tolist(),
                candidate_depth=r,area_slack=slack,area_ratios=ratios,
                marked_chord_length_residual=float(np.linalg.norm(chord@(K+np.eye(3)))-np.sqrt(l2)))
    return taper_matrix(table,K,a,arcs),meta
