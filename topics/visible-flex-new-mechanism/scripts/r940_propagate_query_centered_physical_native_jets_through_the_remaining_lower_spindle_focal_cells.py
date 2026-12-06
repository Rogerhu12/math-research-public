"""Use inverse native centers and all signed third derivatives at the actual height and angle of each unresolved support query."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
import numpy as np
from flint import arb
import r940_certify_the_remaining_lower_spindle_pencils_by_signed_two_ended_angular_transport_of_the_new_true_station_curvatures as parent
p,phys,I,one,transform=parent.p,parent.phys,parent.I,parent.one,parent.transform
signed=parent.signed
ratio,switch,stop,add=phys.ratio,phys.switch,phys.stop,phys.add
centered_stop_error=signed.signed_error

class DirectionalNative:
    def __init__(self,src):
        with np.load(src/'centered-third-order-native-physical-support-and-derivative-boxes.npz') as d:
            self.lower=d['lower'];self.upper=d['upper'];self.na=int(d['angles'])
            self.low0=d['center_lower'];self.high0=d['center_upper']
            self.low3=d['third_lower'];self.high3=d['third_upper'];self.refined=d['refined_height']
            self.z=[Q(int(i),int(j)) for i,j in d['height_fractions']]
        self.L=np.array([p.bound(v).l for v in self.z]);self.H=np.array([p.bound(v).h for v in self.z])
        self.mid=[p.bound((a+b)/2) for a,b in zip(self.z,self.z[1:])]
        ang=[2*arb.pi()*j/self.na for j in range(self.na)]
        self.c=p.join([p.arf(v.cos()) for v in ang]);self.s=p.join([p.arf(v.sin()) for v in ang])
        delta=arb.pi()/self.na;centers=[a+delta for a in ang]
        self.cm=p.join([p.arf(v.cos()) for v in centers]);self.sm=p.join([p.arf(v.sin()) for v in centers])
        self.half=float(p.arf(delta).h);self.arc_ratio=I(1.,float(p.arf(1/delta.cos()).h))
        self.queries=0;self.narrowed=0;self.disjoint=0
        DirectionalNative.last=self

    def direction(self,z,x,y,ids=None):
        ids=phys.midpoint_arc(x,y,self.c,self.s) if ids is None else ids
        yy=x.sq()+y.sq()
        if np.any(yy.l<=0):raise ArithmeticError("Undefined material support direction")
        norm=yy.sqrt()
        sn=(self.cm[ids]*y[...,None]-self.sm[ids]*x[...,None])/norm[...,None]
        dv=sn*self.arc_ratio
        phi=I(np.maximum(-self.half,dv.l),np.minimum(self.half,dv.h))
        valid_phi=phi.l<=phi.h
        self.disjoint+=int(np.count_nonzero(~valid_phi))
        # Some verified bracketing bins are extraneous; zero is used only on rows discarded below.
        phi=I(np.where(valid_phi,phi.l,0.),np.where(valid_phi,phi.h,0.))
        lo=max(0,min(len(self.z)-2,int(np.searchsorted(self.H[1:],z.l,side='left'))))
        hi=max(lo+1,min(len(self.z)-1,int(np.searchsorted(self.L[:-1],z.h,side='right'))))
        vals=[[] for _ in range(6)];upper=[[] for _ in range(6)]
        for i in range(lo,hi):
            zl=max(float(z.l),self.L[i]);zh=min(float(z.h),self.H[i+1])
            if zl>zh:continue
            dz=I(zl,zh)-self.mid[i]
            R=[I(a[i,ids],b[i,ids]) for a,b in zip(self.lower,self.upper)]
            if self.refined[i]:
                J=[I(a[i,ids],b[i,ids]) for a,b in zip(self.low3,self.high3)]
                grad=((R[1],R[3]),(R[2],R[4]),(J[0],J[1]),(R[4],R[5]-R[0]),(J[1],J[2]),(R[1]+J[2],R[3]+J[3]))
            for k,rr in enumerate(R):
                if self.refined[i]:
                    cc=I(self.low0[k,i,ids],self.high0[k,i,ids])
                    bound=cc+grad[k][0]*dz+grad[k][1]*phi
                    ll=np.maximum(rr.l,bound.l);hh=np.minimum(rr.h,bound.h)
                else:ll,hh=rr.l,rr.h
                ok=valid_phi&(ll<=hh)
                low=np.where(ok,ll,np.inf).min(axis=-1);high=np.where(ok,hh,-np.inf).max(axis=-1)
                vals[k].append(low);upper[k].append(high)
                if k==2:self.narrowed+=int(np.count_nonzero(ok&((ll>rr.l)|(hh<rr.h))))
        if not vals[0]:raise ArithmeticError("No true native height strip intersects the request")
        result=[I(np.min(v,axis=0),np.max(w,axis=0)) for v,w in zip(vals,upper)]
        if any(np.any(t.l>t.h) for t in result):raise ArithmeticError("A true donor query has no enclosing angular cell")
        self.queries+=int(np.size(ids))
        return result

    def axis(self,z,k):
        j=k*self.na//4;ids=np.array([[(j-1)%self.na,j]])
        xx=I(np.array([1.-float(k)]));yy=I(np.array([float(k)]))
        return [v[0] for v in self.direction(z,xx,yy,ids)]


def live_component(mer,table,tr,station):
    z,zs,zss=station
    ax,ay=[ratio(mer[k],table.axis(z,k),zs,zss) for k in (0,1)]
    c,s=tr[1];x=ax[0]*c;y=ay[0]*s
    zzx=ax[2]*c;zzy=ay[2]*s;zx=ax[1]*c;zy=ay[1]*s
    ux=-ax[0]*s;uy=ay[0]*c;zux=-ax[1]*s;zuy=ay[1]*c
    n=(x.sq()+y.sq()).sqrt();H=table.direction(z,x,y)
    f,pz,k,fa,b,rr=H
    gx=(f*x-fa*y)/n;gy=(f*y+fa*x)/n
    dx=(pz*x-b*y)/n;dy=(pz*y+b*x)/n
    cz=x*zy-y*zx;cu=ax[0]*ay[0];hess=rr/(n*n.sq())
    return [n*f,gx*zx+gy*zy+n*pz*zs,
            gx*zzx+gy*zzy+hess*cz.sq()+2*zs*(dx*zx+dy*zy)+n*(k*zs.sq()+pz*zss),
            gx*ux+gy*uy,gx*zux+gy*zuy+hess*cz*cu+zs*(dx*ux+dy*uy),hess*cu.sq()]

def lower_field_terms(z,frame,arcs,terms,weights,tr,extra,coeff,release,end,clock,table,l,u,lo):
    all_components=p.components(frame,arcs[:2],terms,tr)
    frozen=[all_components[0],*p.components(frame,arcs[2:],[],tr)]
    active=[];phases=[];deltas=[]
    for i,(F,(d,fade)) in enumerate(zip(frozen,clock)):
        if l>=lo+2*d+fade:
            A=F;tag=('frozen',i);delta=[I(0)]*6
        else:
            station=stop(l,u,lo,d)
            if u<=lo+d and u<=table.first:
                V=table.direction(z,*tr[1])
            else:V=live_component(frame,table,tr,station)
            if u<=lo+2*d:
                A=V;tag=('live',0 if u<=lo+d else i+1);delta=[v-f for v,f in zip(V,F)]
            else:
                E=centered_stop_error(table.signed[i],arcs[[0,2,3,4,5][i]],frame,tr,F,V)
                a,b,c=switch(z,lo+2*d,lo+2*d+fade)
                delta=add([I(0)]*6,E,(one-a,-b,-c));A=[f+e for f,e in zip(F,delta)];tag=('fade',i)
        active.append(A);phases.append(tag);deltas.append(delta)
    if l<end:
        s,sz,szz=switch(z,release,end);w=(one-s,-sz,-szz)
        diff=[]
        for i in range(1,len(active)):
            diff.append([I(0)]*6 if phases[i]==phases[0] else [x-y for x,y in zip(active[i],active[0])])
        V=[sum((c*y[k] for c,y in zip(coeff,diff)),I(0)) for k in range(6)]
        all_components[0]=add(active[0],V,w)
    else:all_components[0]=active[0]
    count=len(all_components)
    def mix(k,d):
        return p.lookup_sum([y[k] for y in all_components],[w[d] for w in weights[:count+1]])
    V=[mix(i,0) for i in range(6)];V[1]+=mix(0,1);V[2]+=2*mix(1,1)+mix(0,2);V[4]+=mix(3,1)
    for i,(d,a) in enumerate(((0,0),(1,0),(2,0),(0,1),(1,1),(0,2))):
        V[i]+=sum((w[d]*g[a] for w,g in zip(weights[count+1:],extra)),I(0))
    return V

def components(z,frame,arcs,terms,tr,clock,table,l,u,lo):
    all_components=p.components(frame,arcs[:2],terms,tr)
    frozen=[all_components[0],*p.components(frame,arcs[2:],[],tr)]
    active=[];phases=[];deltas=[]
    for i,(F,(d,fade)) in enumerate(zip(frozen,clock)):
        if l>=lo+2*d+fade:
            A=F;tag=('frozen',i);delta=[I(0)]*6
        else:
            station=stop(l,u,lo,d)
            if u<=lo+d and u<=table.first:
                V=table.direction(z,*tr[1])
            else:V=live_component(frame,table,tr,station)
            if u<=lo+2*d:
                A=V;tag=('live',0 if u<=lo+d else i+1);delta=[v-f for v,f in zip(V,F)]
            else:
                E=centered_stop_error(table.signed[i],arcs[[0,2,3,4,5][i]],frame,tr,F,V)
                a,b,c=switch(z,lo+2*d,lo+2*d+fade)
                delta=add([I(0)]*6,E,(one-a,-b,-c));A=[f+e for f,e in zip(F,delta)];tag=('fade',i)
        active.append(A);phases.append(tag);deltas.append(delta)
    return active,phases,all_components

def main(cfg,src,out):
    parent.LiveNative=DirectionalNative
    phys.lower_field_terms=lower_field_terms
    signed.live.components=components
    parent.main(cfg,src,out)
    table=DirectionalNative.last
    summary=json.loads((out/"summary.json").read_text());summary.update(native_direction_candidates=table.queries,discarded_angular_candidates=table.disjoint,sharpened_second_height_intervals=table.narrowed)
    (out/"summary.json").write_text(json.dumps(summary,allow_nan=False));print("REGISTERED_CENTERED_SOURCE_SUPPORT",json.dumps(summary),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
