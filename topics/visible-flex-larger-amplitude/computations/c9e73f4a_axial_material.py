"""Directed material chart and exact additive Cartesian packet source for a saved axial step."""
import argparse,hashlib,json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy.interpolate import CubicSpline
from c9e73f4a_axial_columns import WIDE,FROZEN,Axes,AxialCarrier,Bank,BANDS
from c9e73f4a_material_chart_bound import Native,asq,padded
from c9e73f4a_material_interval import iv,I,pair,power,prodjets,sumjets,ExactPieces,NotAKnot
from c9e73f4a_mobile_embedding import Spline
def physical(parent,p,out):
    C=np.full((3,len(BANDS),2),'0',dtype=object)
    for j,(a,b) in enumerate(asq(p).reshape(-1,2)):
        C[0,j]=[str((a+b)/2),str((a-b)/2)]
    np.savez_compressed(out,parent=parent,bands=np.array(BANDS),modes=2,scale=1,coefficients=C.astype(str))
class LocalSpline(NotAKnot):
    """Close each second-derivative correction by directed tridiagonal elimination."""
    def __init__(self,t,y):
        self.edges=q=list(map(Q,t));self.n=n=len(q);self.y=iv(y)
        h=np.diff(np.array(q,object));Y=asq(y);app=CubicSpline(t,y,axis=0);P=asq(app(t[1:-1],2))
        slopes=(Y[1:]-Y[:-1])/h[:,None,None]
        # Form each residual exactly from the binary64 source and proposed node.
        # Only the subsequent elimination uses outward-rounded intervals.
        V=[];U=[];m=n-2
        for i in range(m):
            a=h[i]/(h[i]+h[i+1]);b=Q(2);c=1-a
            if i==0:a=Q(0);b=2+h[0]/h[1];c=1-h[0]/h[1]
            if i==m-1:a=1-h[-1]/h[-2];b=2+h[-1]/h[-2];c=Q(0)
            e=6*(slopes[i+1]-slopes[i])/(h[i]+h[i+1])-b*P[i]
            if i:e-=a*P[i-1]
            if i+1<m:e-=c*P[i+1]
            d=iv(b) if i==0 else iv(b)-iv(a)*U[-1]
            if np.min(d.lo)<=0:raise ArithmeticError('unresolved spline pivot')
            V.append((iv(e) if i==0 else iv(e)-iv(a)*V[-1])*d.inv())
            U.append(iv(c)*d.inv())
        for i in reversed(range(m-1)):V[i]=V[i]-U[i]*V[i+1]
        self.error=max(float(max(np.max(abs(v.lo)),np.max(abs(v.hi)))) for v in V)
        M=[iv(z)+v for z,v in zip(P,V)]
        M=[M[0]+iv(h[0]/h[1])*(M[0]-M[1]),*M,M[-1]+iv(h[-1]/h[-2])*(M[-1]-M[-2])]
        self.M=I(np.stack([v.lo for v in M]),np.stack([v.hi for v in M]))
        self.piece_error=[0.]*3;self.active_piece_error=[0.]*3
        for j in range(n-1):
            H=iv(h[j]);p=self.coeffs(j)
            e=[p[k]-I(app.c[3-k,j])*power(H,k) for k in range(4)]
            for a in range(3):
                d=I(0.)
                for k in range(a,4):
                    d=d+I(np.maximum(abs(e[k].lo),abs(e[k].hi)))*(1,k,k*(k-1))[a]
                high=float((d*power(H.inv(),a)).hi.max());self.piece_error[a]=max(self.piece_error[a],high)
                if q[j+1]>Q(.125) and q[j]<Q(.92):self.active_piece_error[a]=max(self.active_piece_error[a],high)
class AxialNative(Native):
    def __init__(self,z,d,N):
        super().__init__(z,N);g,ch,c=self.float_model
        cc=np.asarray(d['coordinates'])
        if (cc.shape!=c.shape or not np.array_equal(c[ch.nv+ch.nq:],cc[ch.nv+ch.nq:]) or
            d['physical'].shape!=(2*len(BANDS),)):raise ValueError('different material basis or reference')
        self.float_model=(g,ch,cc);n=len(ch.k)
        self.corr=[]
        for p,v,k in ((ch.V.base.base,cc[:ch.nv],n),(ch.Q.base.base,cc[ch.nv:ch.nv+ch.nq],n-1)):
            C=asq(p.c)@asq(v).reshape(p.c.shape[1],k)
            self.corr.append(ExactPieces.from_spline(Spline(p.t,C)))
        for j,h in enumerate(self.corr):
            v,vt=h.get(Q(0),Q(0));self.trace[j]=padded(vt if j==0 else v,len(self.k),j)+self.terminal[0][1 if j==0 else 0][j]
        ax=Axes();ax.coeff[:]=d['physical'];self.ax=ax
        self.bands=[];self.new_c=LocalSpline(d['carrier_t'],d['carrier'])
        for j,(l,r) in enumerate(BANDS):
            a,b=map(Q,ax.coeff[2*j:2*j+2]);self.bands.append((Q(l),Q(r),iv(np.array([(a+b)/2,(a-b)/2],object))))
        self.cuts=sorted(set(self.cuts+self.new_c.edges+[x for a,b,_ in self.bands for x in (a,b)]))
        self.floating=AxialCarrier.__new__(AxialCarrier);self.floating.s=CubicSpline(d['carrier_t'],d['carrier'],axis=0);self.floating.k=2*np.arange(21)
    def fields(self,l,r):
        base=super().fields(l,r)
        if not any(l<b and r>a for a,b,_ in self.bands):return base
        h=(I(0.),I(0.),I(0.))
        for a,b,C in self.bands:
            if r<=a or l>=b:continue
            if not a<=l<=r<=b:raise ArithmeticError('unsplit additive mode')
            x=(2*pair(l,r)-iv(a+b))*iv(1/(b-a));q=1-x.square()
            p=q*q*q;pt=-12*x*q*q*iv(1/(b-a))
            h=sumjets(h,self.trig.eval(C*p,C*pt,np.array([0,2]),False))
        A,D=self.new_c.get(l,r);out=[]
        for j in (0,1):
            v=self.trig.eval(A[j],D[j],2*np.arange(21),bool(j))
            out+=list(sumjets(base[3*j:3*j+3],prodjets(h,v)))
        return tuple(out)
    def point_probe(self):
        g,ch,c=self.float_model;ii=np.unique(np.linspace(0,self.N-1,12).astype(int));u=(ii+.37)*np.pi/(2*self.N);gap=0.;n=0
        for t in (.00000007,.000000309,.000000741,.000237,.0116,.0431,.08671,.09620454545454546,.1567,.2535,.5111,.8547,.9512,.9987):
            true=Bank(g,ch,np.array([t]),u,self.ax,self.floating).fields(c)
            for j,(v,f) in enumerate(zip(self.fields(Q(t),Q(t)),true)):
                f=f-u if j==3 else f
                a=np.broadcast_to(v.lo,(self.N,))[ii];b=np.broadcast_to(v.hi,(self.N,))[ii];gap=max(gap,np.max(np.maximum(a-f,f-b)))
            n+=len(ii)
        if gap>5e-12:raise ArithmeticError(('true transported charts disagree',gap))
        return dict(native_stations=n,fields_compared=6,maximum_roundoff_excess=gap)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('source','warm','collar','state','anchor','frozen','guide','harmonic','carrier','metadata','addition','cartesian'):p.add_argument(k,type=Path)
    z=p.parse_args();z.state_sha=WIDE
    with np.load(z.addition,allow_pickle=False) as d:
        if str(d['source'])!=WIDE or str(d['fixed'])!=FROZEN:raise ValueError('different additions')
        physical(WIDE,d['physical'],z.cartesian);P=AxialNative(z,d,256)
    print(json.dumps(dict(parent=WIDE,frozen=FROZEN,axial_sha256=hashlib.sha256(z.addition.read_bytes()).hexdigest(),
        cartesian_sha256=hashlib.sha256(z.cartesian.read_bytes()).hexdigest(),companion_node_second_correction_bound=P.new_c.error,companion_used_piece_jet_errors=P.new_c.active_piece_error,
        companion_piece_jet_errors=P.new_c.piece_error,**P.prove())),flush=True)
if __name__=='__main__':main()
