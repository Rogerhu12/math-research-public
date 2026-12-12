"""Move the actual torus through positive spatial linear maps while transmitting a proved whole rolling tube."""
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from handed_physical_world_with_harmonic_loads import restore, RUN, HASH
import attained_two_direction_solver as core
import combined_positive_material_clock as clock
import attained_both_positive_material_layers as chart
from harmonic_rows import PeriodicForms
from bound_actual_positive_clock_and_physical_world import CHART_RUN,CHART_DATA,CHART_MEM
from continuous_parent_tube_before_reach_preserving_affine_changes import TUBE_RUN,TUBE_ZIP,TUBE_DATA

DEN=1<<25
OUT='continuous_affine_changes_of_the_globally_thick_registered_knot_graph_world.json'
PAR='rational_triangular_end_maps_and_all_affine_control_grams_along_the_registered_torus.npz'


def coeff(v):
    x,y,z=v
    return np.array([x*x,y*y,z*z,2*x*y,2*x*z,2*y*z])


def matrix(c):
    a,b,d,e,f,g=c
    return np.array([[a,e,f],[e,b,g],[f,g,d]])


def at(t,nodes):
    i=max(0,min(np.searchsorted(nodes,t,side='right')-1,len(nodes)-2))
    return i,(t-nodes[i])/(nodes[i+1]-nodes[i])


def extrema(W,P):
    G=(W@P)@W.swapaxes(1,2)
    return np.linalg.eigh(G)


def physics(K,tk,den,c,nodes,q,t):
    return clock.physical(K,tk,den,q,t,c,nodes)[:,1:3]


def load_inputs(p):
    K,tk,den,ep,_,_,meta=restore(p)
    tube=json.loads((p/TUBE_DATA).read_text())
    if tube['source']!=RUN or tube['zip']!=HASH or not tube['finished'] or not tube['all_continuous'] or tube['strict_failures'] or len(tube['certified_slabs'])!=len(tk)-1 or Fraction(*tube['radius_upper'])!=Fraction(*ep['D_rational'])/10:
        raise ValueError('the rolling certificate does not identify this physical family and radius')
    D=json.loads((p/CHART_DATA).read_text())
    if not D['finished'] or D['reference']!=meta['reference'] or not D['patches']:
        raise ArithmeticError('wrong returned material disks')
    patches=D['patches']
    base=json.loads((p/'released_terminal_material_labels_on_the_certified_two_end_physical_torus.json').read_text())
    nodes=np.asarray(base['nodes'])
    with np.load(p/CHART_MEM,allow_pickle=False) as z:
        if int(z['denominator'])!=chart.DEN or not np.array_equal(z['nodes'],nodes):raise ValueError('wrong shear lattice')
        layers=z['layers'].copy()
    guards=base['guards']
    if any(np.any(s[0]) or min(chart.diagonal_bound(s))<=0 for s in layers) or not all(clock.valid(a,guards) for a in patches):
        raise ArithmeticError('invalid positive registration')
    return K,tk,den,ep,clock.Clock(list(layers),patches),nodes,guards,dict(physical=tube['source'],selected=tube['selected'],slabs=len(tube['certified_slabs']),radius=tube['radius_upper'])


class Rows:
    def __init__(self,n):
        self.n=n;self.row=[];self.col=[];self.val=[];self.rhs=[]
    def add(self,cols,values,rhs):
        j=len(self.rhs);self.rhs.append(rhs)
        for col,val in zip(cols,values):
            if val!=0:self.row.append(j);self.col.append(col);self.val.append(val)
    def sparse(self):
        return coo_matrix((self.val,(self.row,self.col)),shape=(len(self.rhs),self.n)).tocsr()


def fit(W,times,nodes,free,trust):
    k=len(nodes);ib=7*k;ie=ib+1;n=ie+1;rows=Rows(n)
    obj=np.zeros(n);obj[ie]=1
    bounds=[(-1.,1.8)]*(6*k)+[(.4,1.8)]*k+[(.53,1.02),(0.,1.5)]
    for j in ([0] if free else [0,k-1]):
        for l in range(6):
            if l<3:
                for d in (-1,1):rows.add([6*j+l,ib],[d,-d],0.)
            else:bounds[6*j+l]=(0.,0.)
    # At the terminal section regularize around the unchanged admissible endpoint.
    if free:
        for l in range(6):
            for d in (-1,1):
                rows.add([6*(k-1)+l,ib],[d,-d if l<3 else 0],trust)
    for j in range(k):
        rows.add([ib,6*k+j],[1,-1],0.)
        if j:
            for l in range(6):
                for sg in (-1,1):rows.add([6*j+l,6*(j-1)+l],[sg,-sg],max(.018,3*(nodes[j]-nodes[j-1])))
    x=np.r_[np.tile([.85,.85,.85,0,0,0],k),np.repeat(.85,k),.85,.8]
    record=[]
    for iteration in range(18):
        b=x[ib];e=x[ie];maxerr=0.;coneerr=0.
        for j in range(k):
            P=matrix(x[6*j:6*j+6]);v,U=np.linalg.eigh(P)
            # Both cone rows are exact directions of the current iterate.
            for side,l in ((-1,0),(1,2)):
                a=coeff(U[:,l]);u=6*k+j
                if side<0:rows.add([*range(6*j,6*j+6),u],[*(-a),1],0.)
                else:rows.add([*range(6*j,6*j+6),u,ib],[*a,-2,1],0.)
            coneerr=max(coneerr,x[6*k+j]-v[0],v[-1]-2*x[6*k+j]+b)
        for Z,t in zip(W,times):
            j,h=at(t,nodes);v,U=extrema(Z,matrix((1-h)*x[6*j:6*j+6]+h*x[6*j+6:6*j+12]))
            for sg,l in ((-1,0),(1,1)):
                score=sg*(v[:,l]-1);maxerr=max(maxerr,float(score.max()))
                num=min(4,len(score));ids=np.argpartition(score,-num)[-num:]
                for i in ids:
                    a=sg*coeff(U[i,:,l]@Z[i])
                    rows.add([*range(6*j,6*j+12),ie],[*((1-h)*a),*(h*a),-1],sg)
        record.append([iteration,float(b),float(e),maxerr,coneerr,len(rows.rhs)])
        if iteration and maxerr-e<2e-5 and coneerr<1.e-6:break
        ans=linprog(obj,A_ub=rows.sparse(),b_ub=rows.rhs,bounds=bounds,method='highs')
        if not ans.success:raise ArithmeticError(('physical positive-matrix minimax',ans.message))
        x=ans.x
    return [matrix(x[6*j:6*j+6])/x[ib] for j in range(k)],float(x[ib]),record


def psd(m):
    M=np.asarray(m,dtype=object)
    a,b,c=[int(M[i,i]) for i in range(3)]
    d,e,f=int(M[0,1]),int(M[0,2]),int(M[1,2])
    return min(a,b,c,a*b-d*d,a*c-e*e,b*c-f*f,a*b*c+2*d*e*f-a*f*f-b*e*e-c*d*d)>=0


def actual(P,amount,force_identity=False):
    eye=np.eye(3);unit=DEN**2
    if force_identity or amount==0:return (DEN*eye).astype(np.int64),unit,0.
    Z=(1-amount)*eye+amount*np.asarray(P)
    if np.max(abs(Z-eye))<1e-10:return (DEN*eye).astype(np.int64),unit,0.
    d=np.linalg.eigvalsh(Z);delta=max(0.,1.+2e-6-2*d[0]+d[-1],1.+1e-6-d[0])
    for j in range(5):
        A=np.rint(DEN*np.linalg.cholesky(Z+(delta+j*2e-6)*eye)).astype(np.int64)
        G=A.astype(object)@A.astype(object).T
        dd=np.linalg.eigvalsh(np.asarray(G,float)/unit)
        h=int(round(unit*(dd[0]+.5*(1.+dd[-1]))/2));I=np.eye(3,dtype=int).astype(object)
        if np.all(np.diag(A)>0) and h>=unit and psd(G-h*I) and psd((2*h-unit)*I-G):
            return A,h,delta+j*2e-6
    raise ArithmeticError('could not certify actual dyadic triangular map')


def registered_ends(K,den,ep,clock_data,guards,A):
    cap=Fraction(*ep['D_rational']);o=clock.old;o.cert.DEN=den
    lip=o.world_lip(K[-1],den);M=np.array([[Fraction(int(v),DEN) for v in row] for row in A],dtype=object)
    bound=max(max(sum(abs(v) for v in row) for row in M),max(sum(abs(v) for v in row) for row in M.T))
    signed=[]
    for item in guards:
        q=item['q'];pq,err=clock.endpoint(q,clock_data,chart.DEN)
        X=[o.cert.exact_point(K[0],x) for x in q]
        Y=np.asarray([o.cert.exact_point(K[-1],x) for x in pq],dtype=object)@M
        w=np.asarray(item['weights'],np.int64)
        d=max(Fraction(0),o.macros.rigorous(X,Y,w,item['sign'])-bound*lip*max(err,default=Fraction(0)))
        y=d/cap;signed.append([int(item['sign']),y.numerator,y.denominator])
    # Every attained terminal singular value is >=1. The parent's physical endpoint chord cannot shrink.
    valid=all(10*n>3*d for _,n,d in signed)
    return dict(valid=valid,D_upper=[cap.numerator,cap.denominator],signed=signed,image=ep['image'],terminal_operator_norm_upper=float(bound))


def make_states(t,weights,proposals):
    case=[]
    for P,b,free in proposals:
        for amp in weights:
            out=[actual(x,amp,j==0 or j==len(t)-1 and not free) for j,x in enumerate(P)]
            A=np.stack([x[0] for x in out]);U=np.array([x[1] for x in out],np.int64);key=A.tobytes()
            if not any(key==q[0].tobytes() for q in case):
                case.append((A,U,[float(amp),bool(free),b,max(x[2] for x in out)]))
    return case


def values(m,M,b):return [1.-b*m,b*M-1.]


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    K,tk,den,ep,clock_data,tn,guards,tube=load_inputs(p)
    nodes=np.unique(np.r_[np.linspace(0,1,35),tk[::24],tk[315],tn[[0,-1]]])
    times=np.unique(np.r_[nodes,tk[::4],(tk[1:]+tk[:-1])[::7]/2,(np.arange(43)+.541)/43])
    q=np.vstack([core.parent.points((41,47),.381),core.parent.points((31,37),.697),
                 *(np.asarray(v['q']) for v in guards),np.array([z['q'] for z in clock_data.patches])])
    initial=physics(K,tk,den,clock_data,tn,q,0.)
    W=np.linalg.inv(np.linalg.cholesky(initial@initial.swapaxes(1,2)))
    training=[W@physics(K,tk,den,clock_data,tn,q,t) for t in times]
    proposals=[([np.eye(3) for _ in nodes],1.,False)];hist=[]
    for free,trust in ((False,0.),(True,.034),(True,.095)):
        P,b,h=fit(training,times,nodes,free,trust)
        proposals.append((P,b,free));hist.append(h)
    del training
    cases=make_states(nodes,[1.,.5,.25],proposals)
    forms=np.stack([c[0].astype(float)@c[0].astype(float).transpose(0,2,1)/DEN**2 for c in cases])
    endpoints=[registered_ends(K,den,ep,clock_data,guards,c[0][-1]) for c in cases]
    np.savez_compressed(out/PAR,world=RUN,chart=CHART_RUN,denominator=DEN,nodes=nodes,
                        triangular=np.stack([c[0] for c in cases]),positive_transfer=np.stack([c[1] for c in cases]))
    theta=2*np.pi*(np.arange(19)+.375)/19;circ=np.stack((np.cos(theta),np.sin(theta)),axis=-1)
    Q=np.unique(np.vstack([q,core.parent.points((67,71),.523),core.parent.points((61,67),.817),
             *((np.asarray(z['q'])+z['radius']*k*circ)%1. for z in clock_data.patches for k in (.4,.73,.91))]),axis=0)
    T=np.unique(np.r_[times,tk,(tk[1:]+tk[:-1])/2,(np.arange(113)+.795)/113,(np.arange(109)+.327)/109])
    initial=physics(K,tk,den,clock_data,tn,Q,0.)
    W=np.linalg.inv(np.linalg.cholesky(initial@initial.swapaxes(1,2)))
    lo=np.full(len(cases),np.inf);hi=np.zeros(len(cases))
    S=dict(world=RUN,source_sha=HASH,geometry_source=TUBE_RUN,geometry_sha=TUBE_ZIP,chart=CHART_RUN,
           conditioned_geometry=tube,training_grid=[len(times),len(q)],independent_grid=[len(T),len(Q)],
           fitting=hist,cases=[c[2] for c in cases],endpoints=endpoints,finished=False)
    def save():(out/OUT).write_text(json.dumps(S))
    for i,t in enumerate(T):
        j,h=at(t,nodes);z=W@physics(K,tk,den,clock_data,tn,Q,t)
        for n,c in enumerate(cases):
            H=(1-h)*forms[n,j]+h*forms[n,j+1]
            G=(z@H)@z.swapaxes(1,2);tr=G[:,0,0]+G[:,1,1];gap=np.hypot(G[:,0,0]-G[:,1,1],2*G[:,0,1])
            lo[n]=min(lo[n],float(.5*(tr-gap).min()));hi[n]=max(hi[n],float(.5*(tr+gap).max()))
        if (i+1)%140==0:S.update(priced=i+1,lo=lo.tolist(),hi=hi.tolist());save()
    # Compare every actual shape and its parent against the *same* saved scalar times the true initial tensor.
    b=np.rint((2/(lo+hi))*(1<<30)).astype(np.int64)
    balance=b/(1<<30);prices=[values(a,h,z) for a,h,z in zip(lo,hi,balance)]
    parent_same=[values(lo[0],hi[0],z) for z in balance]
    good=[j for j in range(1,len(cases)) if endpoints[j]['valid'] and max(prices[j])+1e-7<min(max(parent_same[j]),max(prices[0]))]
    selected=min(good,key=lambda j:max(prices[j]),default=None)
    use=list(dict.fromkeys([0]+([selected] if selected is not None else [])))
    shape=(35,41);qa=core.parent.points(shape,.175);laws={j:[] for j in use}
    for t in np.unique(np.r_[nodes,tk[::19],(np.arange(37)+.251)/37]):
        z=physics(K,tk,den,clock_data,tn,qa,t);j,w=at(t,nodes)
        for n in use:
            P=(1-w)*forms[n,j]+w*forms[n,j+1];Tg=z@np.linalg.cholesky(P)
            h=PeriodicForms(Tg.reshape(*shape,2,3))
            laws[n].append([float(t),float(h.area),*h.H.ravel().tolist()])
    S.update(finished=True,selected=selected,lo=lo.tolist(),hi=hi.tolist(),b_numerator=b.tolist(),
             b_denominator=1<<30,same_target_parent=parent_same,complete_prices=prices,
             original_initial_prices=[values(a,h,1.) for a,h in zip(lo,hi)],marked_H_and_area=laws)
    save()
    print('reach preserving affine changes of actual knot graph world',S['independent_grid'],selected,
          [(i,lo[i],hi[i],balance[i],parent_same[i],prices[i],[(sg,n/d) for sg,n,d in endpoints[i]['signed']]) for i in use],flush=True)


if __name__=='__main__':main()
