"""Whole-sphere regular-pole second-order solve and resonant third-order test."""
from pathlib import Path
import argparse,json
import numpy as np
from scipy.interpolate import CubicSpline
import r940_compute_the_second_and_third_order_whole_cap_obstruction_at_the_mixed_curvature_sphere_mode as ode
import r940_fit_both_complete_unequal_positive_caps_to_the_actual_edges_of_the_finite_developable_cylinder as geom
import r940_match_the_cylinder_shape_and_the_two_complete_positive_caps_together_from_the_actual_analytic_linear_field as joint

def regular(m,x,base,fg,sign,r,reverse):
    def fun(s,y):
        al,P,_=base(s)
        f,g=fg(s)
        return [sign*m*y[0]/P+f+sign*r*g]
    if reverse:return ode.solve(fun,x[-1],x[0],[0.])
    return ode.solve(fun,x[0],x[-1],[0.])

def outer(m,x,base,fg,sign,r,start,reverse):
    def fun(s,y):
        _,P,_=base(s);f,g=fg(s)
        return [sign*m*y[0]/P+f+sign*r*g]
    if reverse:return ode.solve(fun,x[-1],x[0],[start])(x)[0]
    return ode.solve(fun,x[0],x[-1],[start])(x)[0]

class Main:
    def __init__(self,n,lo):
        self.ref=geom.Reference();r=self.ref;R=r.R;P=r.p
        self.n=n;self.lo=lo;half=np.pi/2
        A,B=r.pieces;self.t=np.arange(32)*2*np.pi/32
        self.s=[np.linspace(lo,half,n+1),np.linspace(0,A.L,n+1),np.linspace(0,r.ell,n//2+1),
                np.linspace(0,R*B.L,n+1),np.linspace(0,R*(half-lo),n+1)]
        def north(s):return A.angle(s)[0],A.solve(s)[0],A.angle(s)[1]
        def cylinder(s):
            v=np.asarray(s)
            return np.full_like(v,half,dtype=float),np.full_like(v,P,dtype=float),np.zeros_like(v,dtype=float)
        def south(s):
            v=B.L-s/R
            return np.pi-B.angle(v)[0],R*B.solve(v)[0],B.angle(v)[1]/R
        def sc(s):
            x=half-s/R
            return np.pi-x,R*np.sin(x),np.ones_like(x)/R
        self.base=[ode.sphere_base,north,cylinder,south,sc]
        self.first=[];self.der=[]
        for i,x in enumerate(self.s):
            if i==2:
                u=np.full_like(x,r.U);w=r.W+2*r.U*x/P**2
                v=ode.positions(x,self.t,cylinder,2,u,w,np.zeros_like(x))
                self.first.append(v);self.der.append(ode.derivatives(x,v))
            else:
                side=int(i>=3);cap=geom.Cap(r,side,2,2)
                sigma=[lambda s:s,lambda s:s+half,None,lambda s:R*(half+B.L)-s,lambda s:R*half-s][i](x)
                v=joint.tangent(cap,sigma,self.t);self.first.append(v[0]);self.der.append((v[1]*(1-2*side),v[2]))
    def fromnorth(self,m,info,start,dense=False):
        ys=[];y=start
        for x,b,(fg,h) in zip(self.s[1:4],self.base[1:4],info[1:4]):
            f=ode.forced_belt(m,x[-1],b,fg,y)
            ys.append(f(x));y=f(x[-1])
        return ys if dense else y
    def mode(self,m,second=None,solve=True):
        n=self.n;t=self.t;r=self.ref;R=r.R
        info=[ode.force(x,t,b,m,d,None if second is None else second[i]) for i,(x,b,d) in enumerate(zip(self.s,self.base,self.der))]
        s0,s4=self.s[0],self.s[4]
        if m:
            fN=regular(m,s0,self.base[0],info[0][0],-1,1,False)
            fS=regular(m,s4,self.base[4],info[4][0],1,R,True)
            DN=fN(s0[-1])[0];DS=fS(s4[0])[0]
            start=np.array([DN/2,-DN/2])
            zero=[(lambda s:np.array([0.,0.]),h) for f,h in info]
            homo=self.fromnorth(m,zero,np.array([1.,1.]))
            denom=homo[0]+R*homo[1]
            forced=self.fromnorth(m,info,start)
            price=forced[0]+R*forced[1]-DS
            if not solve:return dict(mode=m,projection=float(price),homogeneous=float(denom),
                north_polar_D=float(DN),south_polar_S=float(DS),forced_far=forced.tolist())
            start-=price/denom
        else:
            start=np.zeros(2);price=0.;denom=1.
        mid=self.fromnorth(m,info,start,True);end=mid[-1][:,-1]
        if m:
            d=fN(s0)[0];z=outer(m,s0,self.base[0],info[0][0],1,1,start.sum(),True)
            sN=[(z+d)/2,(z-d)/2]
            z=fS(s4)[0];d=outer(m,s4,self.base[4],info[4][0],-1,R,end[0]-R*end[1],False)
            sS=[(z+d)/2,(z-d)/(2*R)]
        else:
            sN=[outer(0,s0,self.base[0],info[0][0],1,1,start[0],True),np.zeros_like(s0)]
            sS=[outer(0,s4,self.base[4],info[4][0],1,R,end[0],False),np.zeros_like(s4)]
        states=[sN]+mid+[sS]
        W=[ode.positions(x,t,b,m,*q,h) for x,b,q,(f,h) in zip(self.s,self.base,states,info)]
        if m:
            # Material gap in the undetermined homogeneous coefficient, in
            # addition to the full spatial seam checks in calculation().
            closure=float(abs(end[0]+R*end[1]-DS))
        else:closure=0.
        return W,dict(mode=m,denom=float(denom),casimir=float(price),closure=closure)
def calculation(n,lo,out):
    solver=Main(n,lo);m0,m4=solver.mode(0),solver.mode(4)
    W=[a+b for a,b in zip(m0[0],m4[0])]
    dW=[ode.derivatives(x,y) for x,y in zip(solver.s,W)]
    cubic=solver.mode(2,dW,False)
    g=[]
    for x,b,d,dd in zip(solver.s,solver.base,solver.der,dW):
        g.append(ode.strain_error(x,solver.t,b,d,dd))
    row=dict(n=n,lo=lo,quadratic_modes=[m0[1],m4[1]],resonance=cubic,
         max_quadratic_gram_rows=g,
         join_position=[float(np.abs(W[i][-1]-W[i+1][0]).max()) for i in range(4)],
         join_meridional=[float(np.abs(dW[i][0][-1]-dW[i+1][0][0]).max()) for i in range(4)])
    print('UNEQUAL_FULL_SPHERE_PROJECTION',json.dumps(row),flush=True)
    fields=dict(angular=solver.t,summary=json.dumps(row))
    for i in range(5):
       fields.update({f's{i}':solver.s[i],f'linear{i}':solver.first[i],f'quadratic{i}':W[i]})
    np.savez_compressed(out/f'whole-unequal-cap-n{n}.npz',**fields)
    return row
def main(out):
    out.mkdir(parents=True,exist_ok=True);rows=[]
    for n,lo in [(256,.004),(512,.002),(1024,.001),(1536,.0006)]:
        rows.append(calculation(n,lo,out));(out/'four-refinements.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);main(p.parse_args().out)
