"""Attach a positive C² soft connector between the scaled native threefold microtail and the regular outer disk."""
import argparse
from fractions import Fraction as Q
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from regular_cap_darboux import digest,write

TEMPLATE_CONFIG="fcee905733016eff919ff6ca42bd3b345aefb2fd547435332ee8ef5b679ddd51"
TEMPLATE_PORT="4066bda18fd7e33a996cc7d722f75279ec272f208d45e3b8a03a7310a7ddb0b7"

def f(x):return Q.from_float(float(x))
R,W=f(.3),f(.04)

def bernstein(c,t):
    return sum(v*math.comb(len(c)-1,j)*t**j*(1-t)**(len(c)-1-j) for j,v in enumerate(c))

class Connector:
    def __init__(self,ro=f(.003),alpha=Q(1,10)):
        self.ro,self.alpha=ro,alpha
        self.h=alpha*ro/R
        self.vertical_factor=Q(4,5)
        oldW=self.vertical_factor*W
        cuts=[alpha,3*alpha/2,Q(13,20),Q(1)]
        a,b,c=(v-u for u,v in zip(cuts,cuts[1:]))
        s=(ro/R)**2
        ki=alpha*oldW/R;pi=-7*oldW/R;qi=56*oldW/(R*alpha)
        ko=W/R*(15-24*s+10*s**2);po=W/R*(15-72*s+50*s**2);qo=W/R*s*(-144+200*s)
        plateau=(ko-ki-(a*pi+c*po)/2-(a*a*qi-c*c*qo)/12)/((a+c)/2+b)
        specs=[(pi,qi,plateau,Q(0)),(plateau,Q(0),plateau,Q(0)),(plateau,Q(0),po,qo)]
        self.cells=[];k=ki
        for (start,end),(left,ld,right,rd) in zip(zip(cuts,cuts[1:]),specs):
            L=end-start;p=[left,left+L*ld/3,right-L*rd/3,right];coeff=[k]
            for v in p:coeff.append(coeff[-1]+L*v/4)
            if min(coeff)<=0 or max(map(abs,p))>=Q(5,2):raise ValueError("Invalid connector")
            self.cells.append((start,end,coeff,p));k=coeff[-1]
        assert k==ko and cuts[-1]==1 and ko<Q(5,2)
        # w(r_i)/r_i=W/R and |w'|<5/2 imply w/r<5/2 by integration.
        self.upper=max(max(map(abs,p)) for a,b,k,p in self.cells)
        self.lower=min(min(k) for a,b,k,p in self.cells)
        self.meridian=[]
        for x,y,k,p in self.cells:
            self.meridian.append((float(ro*x),float(ro*y),np.asarray(list(map(float,k))),np.asarray(list(map(float,p)))))

    def log_slope(self,r):
        if r>=float(self.ro):
            s=(r/float(R))**2
            return (15-72*s+50*s*s)/(15-24*s+10*s*s)
        for x,y,k,p in self.meridian:
            if r<=y:
                t=np.clip((r-x)/(y-x),0.,1.)
                return r*bernstein(p,t)/(float(self.ro)*bernstein(k,t))
        raise ArithmeticError("Missing meridian cell")

    def ray(self,m,D,stop):
        ri=float(self.ro*self.alpha)
        # H=1 and z=rH_r are material variables. Both remain regular across every zero of H.
        v=np.array([1.,float(R)*D]);logscale=0.
        cuts=[ri]+[y for x,y,k,p in self.meridian if y<stop]+[stop]
        for low,high in zip(cuts,cuts[1:]):
            chunks=max(1,math.ceil(math.log(high/low)/.32))
            for l,r in zip(np.linspace(math.log(low),math.log(high),chunks+1)[:-1],
                           np.linspace(math.log(low),math.log(high),chunks+1)[1:]):
                def rhs(t,y):
                    A=self.log_slope(math.exp(t))
                    return (y[1],(1-A)*y[1]+m*m*A*y[0])
                ans=solve_ivp(rhs,(l,r),v,method="DOP853",atol=3e-14,rtol=3e-13)
                assert ans.success;v=ans.y[:,-1];scale=max(abs(v));v/=scale;logscale+=math.log(scale)
        sign=float(np.sign(v[0]));log_gain=logscale+math.log(abs(v[0]))
        return sign,log_gain,float(v[1]/(v[0]*stop))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("template","disk","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--outer",type=float,default=.003);p.add_argument("--field",type=Path)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    port,=a.template.rglob("solver-port.json");cfg,=a.template.rglob("config.json")
    assert digest(port)==TEMPLATE_PORT and digest(cfg)==TEMPLATE_CONFIG
    old=json.loads(port.read_text());assert old["modes"]==list(range(3,73,3))
    actual=json.loads((a.disk/"return.json").read_text())
    assert actual["field_sha256"]=="dda92f5fe2e040a8b315e19b67edb8f1c06408f13eb6e89a1e15c0b2665df22e"
    interior=a.disk/"interior-port-jets.npz";assert digest(interior)==actual["interior_ports_sha256"]
    with np.load(interior) as z:radii=z["r"];interior_H=z["H"];orders=z["all_orders"]
    assert np.array_equal(orders[:25],np.arange(25)*3)
    connector=Connector(ro=f(a.outer));ro=float(connector.ro);ri=float(connector.ro*connector.alpha)
    at=np.flatnonzero(radii==ro)
    if len(at)==1:
        local=interior_H[at[0]]
    else:
        from threefold_regular_cap import ThreefoldGrid,radial
        if a.field is None or digest(a.field)!=actual["field_sha256"]:raise ValueError("Actual full field needed at this new fixed radius")
        with np.load(a.field) as data:b,H=data["b"].copy(),data["H"].copy()
        g=ThreefoldGrid(np.asarray([(ro/float(R))**2]),np.ones(1),36,30,768)
        local=radial(g,b,H)[0][0]
    rows=[]
    for i,(m,D) in enumerate(zip(old["modes"],old["linearSlope"])):
        sign,log_gain,Dnew=connector.ray(m,D,float(R))
        si,lg,Di=connector.ray(m,D,ro)
        h0=float(local[i+1]);hc=actual["accepted_H"][i]
        wi=float(connector.h*connector.vertical_factor*W);u1=hc*sign*math.exp(-log_gain)/(ri*wi)
        u2=h0*si*math.exp(-lg)/(ri*wi)
        rows.append(dict(m=m,old_stable_D=D,new_linear_cut_D=Dnew,micro_at_ro_D=Di,
                         log_abs_complete_height_gain=log_gain,log_abs_connector_height_gain=lg,
                         actual_cut_H=hc,actual_prior_H_at_ro=h0,linearized_U_from_cut=u1,
                         linearized_U_from_actual_interior_H=u2))
    ret=dict(source_old_G_config=TEMPLATE_CONFIG,source_old_G_port=TEMPLATE_PORT,actual_regular_field=actual["field_sha256"],
             r_outer=ro,r_inner=ri,h=float(connector.h),
             positive_lower_w_over_ro=str(connector.lower),absolute_derivative_upper=str(connector.upper),
             scaled_template_cut_w=float(connector.h*connector.vertical_factor*W),vertical_over_h_squared=float(connector.vertical_factor),cut_D=[q["new_linear_cut_D"] for q in rows],
             connector_curvature_upper=float(connector.upper) if float(connector.upper)>float(W/R) else float(W/R),
             resolved_connector_cells=[dict(radial_over_ro=[str(x),str(y)],value_control=[str(v) for v in k],slope_control=[str(v) for v in pp])
                                       for x,y,k,pp in connector.cells],
             m3=rows[0],rows=rows,
             scope="Fixed positive connector and native-template linear response transfer. The original regular field supplies actual comparison H. No nonlinear acceptance, complete scaled-template curvature bound or fixed open marker asserted.")
    write(a.out/"microtail-linear-design.json",ret)
    print(json.dumps({k:ret[k] for k in ["r_outer","r_inner","h","positive_lower_w_over_ro","absolute_derivative_upper","connector_curvature_upper","m3","cut_D"]}),flush=True)
if __name__=="__main__":main()
