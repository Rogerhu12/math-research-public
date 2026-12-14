"""Use actual registered time slices and pay signed curvature variations on the same true surface."""
import json
from pathlib import Path
from scipy import sparse
from scipy.optimize import linprog
import numpy as np
from r940_continue_a_whole_material_sphere_from_its_physical_middle_and_its_exchanged_ends_in_world_cardinal_fields import Sphere,dot

RADIUS=.298648
UNIT=1.e-6

def geometric_data(Y):
    X,U,V,A,B,C=Y
    E,F,G=dot(U,U),dot(U,V),dot(V,V)
    N=np.cross(V.T,U.T).T
    N/=np.sqrt(dot(N,N))
    e=np.sqrt(E)
    b=F/e
    d=np.sqrt(G-b*b)
    l,m,n=-dot(N,A),-dot(N,B),-dot(N,C)
    x=l/(e*e)
    y=(m/e-b*x)/d
    z=(n-b*b*x-2*b*d*y)/(d*d)
    angle=.5*np.arctan2(2*y,x-z)
    def branch(a):
        w=np.sin(a)/d;u=(np.cos(a)-b*w)/e
        k=l*u*u+2*m*u*w+n*w*w
        return k,u,w
    return N,E,F,G,[branch(angle),branch(angle+np.pi/2)]

def curvature_rows(S,Y,train):
    N,E,F,G,branches=geometric_data(Y)
    nr=len(E);out=[];rhs=[]
    for k,u,w in branches:
        # The covariant Hessian is taken for the actual current metric.
        # Keep each material test vector fixed under position variation.
        ids=np.flatnonzero(train&(abs(k)*RADIUS>.965))
        if not len(ids):continue
        s=np.sign(k[ids])
        u=u[ids];w=w[ids]
        Np=N[:,ids]
        U,V,A,B,C=Y[1:]
        tangent=U[:,ids]*u+V[:,ids]*w
        acceleration=A[:,ids]*(u*u)+2*B[:,ids]*(u*w)+C[:,ids]*(w*w)
        d0=dot(acceleration,U[:,ids]);d1=dot(acceleration,V[:,ids]);det=E[ids]*G[ids]-F[ids]**2
        gv=(G[ids]*d0-F[ids]*d1)/det
        gp=(E[ids]*d1-F[ids]*d0)/det
        parts=[]
        def row(D,a):return D.multiply(np.asarray(a)[:,None])
        for c,base in enumerate(S.B):
            vv,va,rv,rp,ap=[j[ids] for j in base[1:]]
            T=row(vv,u)+row(va,w)
            H=row(rv,u*u)+row(rp,2*u*w)+row(ap,w*w)-row(vv,gv)-row(va,gp)
            # II = -N.d2Y. Differentiate sign(k)*R*II-G <= 0.
            parts.append(row(T,-2*tangent[c])+row(H,-RADIUS*s*Np[c]))
        out.append(sparse.hstack(parts,format='csr'))
        rhs.append(1.e6*(1.-RADIUS*abs(k[ids])))
    if not rhs:return sparse.csr_matrix((0,S.offsets[-1])),np.zeros(0)
    return sparse.vstack(out,format='csr'),np.concatenate(rhs)

def measured(S,Y,train):
    m=S.metric(Y);a,b,c=m
    price=1.e6*(.5*abs(a+c)+np.hypot(.5*(a-c),b/np.sqrt(2.)))
    st=S.stats(Y)
    n,_,_,_,_=geometric_data(Y)
    L=np.array([1.,1.,.0491648])[:,None]
    st['flow_margin']=float(np.min(np.sum(n*L*(Y[0]-RADIUS*n),axis=0)))
    st['training']=float(price[train].max())
    st['validation']=float(price[~train].max())
    return st

def direction_rows(S,Y,train,working):
    M=S.metric(Y);x,y,z=M
    angle=.5*np.arctan2(np.sqrt(2.)*y,x-z)
    J=S.operator(Y);n=len(x)
    J1,J2,J3=[J[j*n:(j+1)*n] for j in range(3)]
    rows=[];rhs=[]
    for sign,direction in ((1,angle),(-1,angle+np.pi/2)):
        a,b=np.cos(direction),np.sin(direction)
        value=sign*1.e6*(a*a*x+np.sqrt(2.)*a*b*y+b*b*z)
        pool=np.flatnonzero(train)
        selected=pool[np.argsort(value[pool])[-min(len(pool),460):]]
        ids=np.union1d(selected,working)
        # The full angular tangent circle is used again after every true update.
        scale=lambda A,q:A[ids].multiply(q[ids,None])
        rows.append((scale(J1,sign*a*a)+scale(J2,sign*np.sqrt(2.)*a*b)+scale(J3,sign*b*b)).tocsr())
        rhs.append(-value[ids])
    return sparse.vstack(rows,format='csr'),np.concatenate(rhs)

def mirror_length_rows(S,Y):
    # These rows fix the first variation of the numerical arc integrals.
    # The last meridian interval is omitted from this sampled position solve.
    def weights(nodes):
        result=np.zeros_like(nodes)
        h=np.diff(nodes)/2
        result[:-1]+=h;result[1:]+=h
        return result
    curves=[(np.arange(S.na),2,S.phi),
            (np.arange(0,S.nr*S.na,S.na),1,S.r),
            (np.arange(S.na-1,S.nr*S.na,S.na),1,S.r)]
    rows=[];length=[]
    for ids,index,nodes in curves:
        tangent=Y[index][:,ids]
        speed=np.linalg.norm(tangent,axis=0)
        w=weights(nodes)
        unit=tangent/speed
        length.append(w@speed)
        rows.append(sparse.hstack([sparse.csr_matrix((w*unit[c])[None,:])@base[index][ids]
                                   for c,base in enumerate(S.B)],format='csr'))
    return sparse.vstack(rows,format='csr'),np.array(length)

def polish(S,Y0,train,limit_initial_radius=False,prev=None):
    cols=S.offsets[-1];c=np.zeros(cols) if prev is None else prev.copy()
    Y=Y0+S.apply(c);st=measured(S,Y,train);history=[st]
    working=np.flatnonzero(train)[::11]
    _,initial_lengths=mirror_length_rows(S,Y0)
    for iteration,budget in enumerate((8.,8.,6.,6.,4.,4.,3.,3.,2.,2.,1.,.5)):
        arcs,lengths=mirror_length_rows(S,Y)
        C=sparse.vstack((S.C,arcs),format='csr')
        Aeq=sparse.hstack((C,sparse.csr_matrix((C.shape[0],1))),format='csr')
        equality_rhs=np.r_[np.zeros(S.C.shape[0]),(initial_lengths-lengths)/UNIT]
        D,right=direction_rows(S,Y,train,working)
        Q,b=curvature_rows(S,Y,train)
        upper=sparse.hstack((D,-np.ones((D.shape[0],1))),format='csr')
        focal=sparse.hstack((Q,sparse.csr_matrix((len(b),1))),format='csr')
        G=sparse.vstack((upper,focal),format='csr')
        target=np.r_[np.zeros(cols),1.]
        # An initially violated trained focal row is required to improve.
        b=np.maximum(b,-np.maximum(0.,-b)*.25)
        res=linprog(target,A_ub=G,b_ub=np.r_[right,b],A_eq=Aeq,b_eq=equality_rhs,
                    bounds=[(-budget,budget)]*cols+[(0.,None)],method='highs',
                    options={'time_limit':110.})
        if res.x is None:continue
        dc=res.x[:-1]*UNIT;change=S.apply(dc)
        old=st
        for a in (1.,.66,.33,.125,.05,.015):
            T=Y+a*change;trial=measured(S,T,train)
            if (trial['training']<old['training']-.0002 and
                trial['focus']<=max(1.,old['focus']+1.e-8) and
                (not limit_initial_radius or trial['radius']<=max(1.49324,old['radius']+1.e-8)) and
                trial['flow_margin']>=min(0.,old['flow_margin']-1.e-9)):
                Y=T;c+=a*dc;st=trial;history.append(st);break
        M=S.metric(Y);x,y,z=M
        val=.5*abs(x+z)+np.hypot(.5*(x-z),y/np.sqrt(2))
        pool=np.flatnonzero(train)
        working=np.union1d(working,pool[np.argsort(val[pool])[-120:]])
    _,final_lengths=mirror_length_rows(S,Y)
    history[-1]['sampled_arc_changes']=(final_lengths-initial_lengths).tolist()
    return c,history

def main():
    data=np.load('actual-calibrated-time-slices.npz',allow_pickle=False)
    r,p,times=data['radius'],data['angle'],data['time'];raw=data['registered']
    m=raw[-1]
    exchange=raw[0][:,[1,0,2],:,::-1]*np.array([1,1,-1,1,-1,1])[:,None,None,None]
    s=Sphere(np.stack((raw[0],m,exchange)),r,p,.16)
    rad,ang=np.indices((len(r),len(p)));train=((rad+2*ang)%5!=2).ravel()
    train[[0,len(p)-1]]=True
    # Held clocks never enter the coefficient solve. The reference at 71 stays fixed.
    knots=np.array([0,2,4,6,8,10,12,14,15])
    co={15:np.zeros(s.offsets[-1])};report={}
    for i in knots[:-1]:
        Y=raw[i].reshape(6,3,-1)
        co[i],history=polish(s,Y,train,limit_initial_radius=(i==0))
        report[str(i)]={'t':float(times[i]),'start':history[0],'end':history[-1],'accepted':len(history)-1}
        print('TRUE_TIME_SURFACE',json.dumps(report[str(i)]),flush=True)
    stack=np.stack([co[i] for i in knots])
    for i in range(len(times)):
        if i in knots:continue
        j=np.searchsorted(knots,i)-1
        a=(times[i]-times[knots[j]])/(times[knots[j+1]]-times[knots[j]])
        c=(1-a)*stack[j]+a*stack[j+1];Y=raw[i].reshape(6,3,-1)
        report[str(i)]={'t':float(times[i]),'baseline':measured(s,Y,train),'interpolated':measured(s,Y+s.apply(c),train)}
        print('HELD_CLOCK_AND_HELD_SPACE',json.dumps(report[str(i)]),flush=True)
    Path('whole-time-surface-updates.json').write_text(json.dumps(report,indent=2))
    np.savez_compressed('whole-time-surface-controls.npz',time=times[knots],coefficients=stack,
                        world_step=.16,source_radius=r,source_angle=p)

if __name__=='__main__':
    main()
