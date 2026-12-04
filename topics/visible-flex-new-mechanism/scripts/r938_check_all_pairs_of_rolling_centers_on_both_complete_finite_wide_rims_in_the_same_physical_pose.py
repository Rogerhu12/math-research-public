"""Outward support comparisons for the exact stored Fourier circles; both orders, including their diagonals."""
import numpy as np
from fractions import Fraction as F
from flint import arb
import r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants as w
import r938_enclose_the_area_and_radial_occupancy_of_a_complete_wide_world_before_any_material_relabeling as cap


def mul(a,b):return w.times(a,b)
def add(a,b):return w.add(a,b)
def sub(a,b):return w.sub(a,b)
def neg(a):return [-a[1],-a[0]]
def inv(a):
    if np.any(a[0]<=0):raise ArithmeticError('Positive interval divisor not separated')
    return [w.down(1/a[1]),w.up(1/a[0])]
def vadd(a,b):return [add(x,y) for x,y in zip(a,b,strict=True)]
def vsub(a,b):return [sub(x,y) for x,y in zip(a,b,strict=True)]
def scale(a,d):return [mul(x,d) for x in a]
def dot(a,b):return add(add(mul(a[0],b[0]),mul(a[1],b[1])),mul(a[2],b[2]))
def sqnorm(a):return add(add(w.square(a[0]),w.square(a[1])),w.square(a[2]))
def maximum(a):return np.maximum(abs(a[0]),abs(a[1]))


class FourierRim:
    def __init__(self,Y,side,n,tab,pts):
        A=Y.nodes[0 if side==0 else -1];ii=np.arange(1,2*n,2)
        def data(order,der,mid):
            block=A[order][None,None]
            if mid:
                z=cap.point_values(block,der,0.,pts,ii)
                return [[q[0][0,0],q[1][0,0]] for q in z]
            z=tab.hull(block,der,0.)
            return [[q[0][0],q[1][0]] for q in z]
        def frame(mid):
            X=data(0,0,mid);T=data(1,0,mid);U=data(0,1,mid)
            C=cap.cross(U,T);h=cap.norm_box(C);N=scale(C,inv(h))
            if mid:return X,N
            D=data(0,2,False);M=data(1,1,False);A2=data(2,0,False)
            Ct=vadd(cap.cross(D,T),cap.cross(U,M));ht=dot(N,Ct)
            Nu=scale(vsub(Ct,scale(N,ht)),inv(h))
            C2=vadd(vadd(cap.cross(data(0,3,False),T),scale(cap.cross(D,M),[2.,2.])),cap.cross(U,data(1,2,False)))
            h2=add(dot(N,C2),mul(h,sqnorm(Nu)))
            Nuu=scale(vsub(vsub(C2,scale(N,h2)),scale(Nu,mul([2.,2.],ht))),inv(h))
            G=sqnorm(U);q=mul(dot(T,U),inv(G));perp=vsub(T,scale(U,q));a=cap.norm_box(perp);b=cap.norm_box(U)
            ell=neg(mul(dot(N,D),inv(G)))
            mixed=neg(mul(dot(N,vsub(M,scale(D,q))),inv(mul(a,b))))
            rad=neg(mul(dot(N,vadd(vsub(A2,scale(M,mul([2.,2.],q))),scale(D,w.square(q)))),inv(w.square(a))))
            self.shape=(rad,mixed,ell)
            self.Nu=Nu;self.Nuu=Nuu;self.U=U;self.D=D
            return X,N
        self.X,self.N=frame(False);self.Xmid,self.Nmid=frame(True)
    def radius(self,r):
        self.C=vsub(self.X,scale(self.N,r));self.Cmid=vsub(self.Xmid,scale(self.Nmid,r))
        self.Cu=vsub(self.U,scale(self.Nu,r));self.Cuu=vsub(self.D,scale(self.Nuu,r))


def select(v,sl,axis):
    return [[a[sl,None] if axis==0 else a[None,sl] for a in q] for q in v]


def test(Y,n,rq,near_angle):
    n=int(n);rq=F(rq);radius=float(rq);r=[w.down(radius),w.up(radius)]
    step=float((arb.pi()/n).upper());step=w.up(step)
    tab=w.TrigTable(n,len(Y.modes));pts=w.TrigTable(2*n,len(Y.modes))
    rims=[FourierRim(Y,i,n,tab,pts) for i in range(2)]
    for q in rims:q.radius(r)
    nb=int(np.ceil(near_angle*n/(2*np.pi)))+1
    if nb>=n//2-1:raise ValueError('Local comparison must stay inside a semicircle')
    rows=[];A=np.arange(n)
    for side,Q in enumerate(rims):
        for target,V in enumerate(rims):
            local=np.inf;far=np.inf;bad=None
            c,N=select(V.C,slice(None),1),select(V.N,slice(None),1)
            cm=select(V.Cmid,slice(None),1);cv=select(V.Cu,slice(None),1)
            for i in range(0,n,32):
                s=slice(i,min(n,i+32));I=A[s]
                ni,ci=select(Q.N,s,0),select(Q.C,s,0)
                n0,c0=select(Q.Nmid,s,0),select(Q.Cmid,s,0)
                ugrad=dot(select(Q.Nu,s,0),vsub(ci,c));vgrad=dot(vsub(N,ni),cv)
                point=dot(n0,vsub(c0,cm));pad=w.up(step*w.up(maximum(ugrad)+maximum(vgrad)))
                lo=np.maximum(w.down(point[0]-pad),dot(ni,vsub(ci,c))[0])
                gap=abs(I[:,None]-A[None,:]);same=(np.minimum(gap,n-gap)<=nb) if side==target else np.zeros(lo.shape,dtype=bool)
                if same.any():
                    dd=neg(dot(ni,select(V.Cuu,slice(None),1)))[0];local=min(local,float(dd[same].min()))
                far=min(far,float(lo[~same].min()))
                entry=np.unravel_index(np.argmin(point[1]),point[1].shape)
                if point[1][entry]<0 and (bad is None or float(point[1][entry])<bad[0]):
                    bad=[float(point[1][entry]),int(2*I[entry[0]]+1),int(2*A[entry[1]]+1),2*n]
            rows.append(dict(source=side,target=target,near_second_derivative_lower=(local if side==target else None),
                far_margin_lower=far,actual_negative_midpoint_upper=bad,
                all_directed_supports_proved=bool(far>0 and (side!=target or local>0))))
    shapes=[];gauss=[];B=inv(r)
    for i,Q in enumerate(rims):
        nh2=add(w.square(Q.N[0]),w.square(Q.N[1]))
        theta=sub(mul(Q.N[0],Q.Nu[1]),mul(Q.N[1],Q.Nu[0]))
        mark=add(mul(Q.N[0],tab.circle[0]),mul(Q.N[1],tab.circle[1]))
        gt=mul(theta,inv(nh2)) if float(nh2[0].min())>0 else None
        gauss.append(dict(side=i,minimum_horizontal_squared=float(nh2[0].min()),
            horizontal_mark_projection_lower=float(mark[0].min()),positive_degree_one=bool(mark[0].min()>0),
            azimuth_derivative_lower=(float(gt[0].min()) if gt is not None else None),
            z_lower=float(Q.N[2][0].min()),z_upper=float(Q.N[2][1].max())))
        a,m,l=Q.shape;gap=sub(mul(l,sub(B,l)),w.square(m))
        det=sub(mul(a,l),w.square(m));high=sub(mul(sub(B,a),sub(B,l)),w.square(m))
        shapes.append(dict(side=i,ell_lower=float(l[0].min()),ell_upper=float(l[1].max()),
            adjustable_entrance_gap_lower=float(gap[0].min()),original_det_lower=float(det[0].min()),
            original_upper_det_lower=float(high[0].min()),upper_ell_margin=float(sub(B,l)[0].min())))
    return dict(radius=str(rq),full_cells=n,near_cells=nb,ordered=rows,curvature=shapes,gauss=gauss,
        uniform_height_gap_lower=float(w.down(gauss[1]['z_lower']-gauss[0]['z_upper'])),
        all_circle_supports_proved=bool(all(x['all_directed_supports_proved'] for x in rows)),
        actual_incompatible_centers=bool(any(x['actual_negative_midpoint_upper'] is not None for x in rows)))
