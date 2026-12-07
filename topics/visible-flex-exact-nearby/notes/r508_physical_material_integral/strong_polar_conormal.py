"""Strong material equation and all conormal jumps of a compact polar trial."""
import argparse,json,hashlib
from fractions import Fraction
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,root_table,dot_matrix
from r508_material_taylor import Taylor,poly
from r508_material_field import centered
from verified_material_wave_panels import basis,ScalarAngular
from verified_finite_cap_trial import power_table,jet,metric,scalar_at,weighted_square,real_rms,safe_sqrt
from material_positive_poisson import hi,lo
from paired_cap_wave_endpoints import trace_rows

def top(x):
    return Ball(hi(Ball(x.mag())))
def positive(x):return Ball(float(np.nextafter(x,np.inf)))
def sup(x,degree):
    # Bernstein's inequality on each fixed radial time between angular nodes.
    return top(x.rng())/Ball(1-3.142*degree/4096-1e-14)
def norm(x):return safe_sqrt(Ball(2.51)*real_rms(x,4096))

class Height:
    def __init__(self,path,cs,orders):
        d=np.load(path);self.val=d['u'][:,:,:,[list(d['orders']).index(j) for j in orders]]
        self.grid=d['grid'];self.deg=self.val.shape[1]-1
        if self.deg>12 or self.val.shape[2]>97 or not np.array_equal(self.val[1:,0],self.val[:-1,-1]) or np.any(self.val[-1,-1]):raise ValueError('height continuity or degree')
        self.matrix=basis(self.val.shape[2]-1,4096,cs,3);self.last=-1
    def at(self,j,l,r,root,sg):
        if self.last!=j:
            self.wave=[]
            for data in self.val[j].transpose(2,0,1):
                h=dot_matrix(Ball(power_table(self.deg)),Ball(data))
                self.wave.append([dot_matrix(h,M) for M in self.matrix])
            self.last=j
        width=Ball(self.grid[j+1])-Ball(self.grid[j]);y=2*(sg*centered(l,r,root)-Ball(self.grid[j]))/width-1
        out=[]
        for fields in self.wave:
            co=[[v.at(i) for i in range(self.deg+1)] for v in fields]
            h,ht=jet(co[0],y,width);ha,hta=jet(co[1],y,width)
            haa=poly(co[2],y)
            htt=poly([co[0][i]*(i*(i-1))*4/(width*width) for i in range(2,self.deg+1)],y)
            out.append((h,ht,ha,htt,hta,haa))
        return out

class Size:
    # Upper magnitudes of a, a_t, a_theta and all three parameter derivatives.
    def __init__(self,v,t=0.,a=0.,d=0.,dt=0.,da=0.):
        self.v,self.t,self.a,self.d,self.dt,self.da=[x if isinstance(x,Ball) else Ball(x) for x in (v,t,a,d,dt,da)]
    def __mul__(x,y):
        return Size(x.v*y.v,x.t*y.v+x.v*y.t,x.a*y.v+x.v*y.a,x.d*y.v+x.v*y.d,
            x.dt*y.v+x.d*y.t+x.t*y.d+x.v*y.dt,x.da*y.v+x.d*y.a+x.a*y.d+x.v*y.da)
    def __add__(x,y):return Size(*[getattr(x,k)+getattr(y,k) for k in ('v','t','a','d','dt','da')])
    def reciprocal_power(x,inv,p,f):
        # f bounds x^(-p), inv bounds 1/x throughout the entire parameter segment.
        g=f*p*inv;h=g*(p+1)*inv
        return Size(f,g*x.t,g*x.a,g*x.d,g*x.dt+h*x.t*x.d,g*x.da+h*x.a*x.d)

def coeff(u,k,w,W,S,C,M,p,a,ca,ma,ct,mt):
    J=w*w;bb=Ball(.38822).recip()
    wm=top(w.rng());ui=top(u.rng());km=top(k.rng());ji=top(J.rng().recip())
    b=Ball(7.526);ms=Ball(1.143);ss=Ball(8.153);P=sup(p,96)+2.048e-11*wm;A=sup(a,97)+2.437e-12*wm
    dp=2.048e-11*wm;da=2.437e-12*wm;dS=Ball(1.00601e-9)
    db=(21*da+ui*dp)*ji;dm=(21*dp+ui*da)*ji;dq=wm*wm*dS+ui*dp
    dbt=(441*dp+km*dp+ui*dq)*ji+2*ui*db
    dmt=(21*dq+km*da+21*ui*dp)*ji+2*ui*dm
    B=Size(b,sup(ct,99)+dbt,sup(ca,99)+21*db,db,dbt,21*db)
    Y=Size(ms,sup(mt,99)+dmt,sup(ma,99)+21*dm,dm,dmt,21*dm)
    dW=2*Ball(2.849424e-12)+2*ji*(P*dp+A*da)
    dWt=2*(dp*ss+P*dS+da*ms+A*dm);dWa=2*(dp*ms+P*dm+da*b+A*db)
    Z=Size(4.425,2*(P*ss+A*ms),2*(P*ms+A*b),dW,dWt,dWa)
    wi=Ball(.63156).recip();wi12=wi.sqrt();wi32=wi*wi12
    ai=Z.reciprocal_power(wi,1.5,wi32)
    bInv=B.reciprocal_power(bb,1.,bb)
    AX=B*ai;BX=Y*ai
    EX=Y*Y*bInv*ai+Size(km*ji)*bInv*Z.reciprocal_power(wi,.5,wi12)
    # E_t is unneeded. The pure metric factor k/J has zero angle and parameter derivatives.
    df=b*dS+ss*db+2*ms*dm+km*ji*dW
    dV=3*wm*wm*wi*wi32*df+(2*km*1.5+3*wm*wm*2.013e-8*2.5*wi)*wi32*wi*dW
    V=(2*km+3*wm*wm*2.013e-8*wi)*wi32
    return ([AX.d,2*BX.d,EX.d,AX.dt+BX.da,BX.dt+EX.da,dV],
            [AX.v,BX.v,EX.v,AX.t+BX.a,BX.t+EX.a,V])

def cell(AF,T,i,j,row,l,r,root,sg,projected=None,coefficients=None):
    u,k,w=metric(row,l,r);J=w*w
    v,a,aa,aaa,p,pa,paa,q=scalar_at(AF,i,l,r,sg==1)
    x=centered(l,r,Ball(AF.Z.times[i]))/(Ball(AF.Z.times[i+1])-Ball(AF.Z.times[i]))
    qa=poly([AF.base(i)[1].at(z+2) for z in range(6)],x)
    C=aa+u*p-J;M=pa-u*a;B=q-u*p-J;Ca=aaa+u*pa;Ma=paa-u*aa
    Ct=paa-k*p+u*q-2*u*J;Mt=qa+k*a-u*pa
    TT=2*J*v-p*p-a*a;Ta=2*(J*a-p*pa-a*aa);Tt=2*(J*(p+2*u*v)-p*q-a*pa)
    F=B*C-M*M-k*TT
    if lo(w.rng())<=.27:raise ValueError('angular quadrature radius')
    cr=(-C).rng();tr=TT.rng();wr=(TT/J).rng();jr=J.rng()
    pp=(jr*wr*wr.sqrt()).recip();weight=AF.weight*pp*pp/((cr*cr*tr)*(cr*cr*tr))
    coeff_input=(u,k,w,TT/J,B/J,C/J,M/J,p,a,Ca/J,Ma/J,(Ct-2*u*C)/J,(Mt-2*u*M)/J)
    if projected is None:extra,absolute=coeff(*coeff_input)
    else:
        from projected_polar_coefficients import coefficient_fees
        evaluate=coefficients if coefficients is not None else coefficient_fees
        extra,absolute,_=evaluate(*coeff_input,projected,l,r)
    ans=[]
    for h,ht,ha,htt,hta,haa in T.at(j,l,r,root,sg):
        Z=-C*ht+sg*M*ha;Za=-Ca*ht-C*hta+sg*(Ma*ha+M*haa)
        Zt=-sg*Ct*ht-C*htt+Mt*ha+sg*M*hta
        G=-sg*M*Z-k*TT*ha
        Ga=-sg*(Ma*Z+M*Za)-k*(Ta*ha+TT*haa)
        H=C*C*((Zt+sg*u*Z)*TT-1.5*sg*Tt*Z)+C*TT*Ga-(Ca*TT+1.5*C*Ta)*G+J*C*C*(2*k*TT+3*F)*h
        err=safe_sqrt(weighted_square(H,weight,4096,1e-25))
        fields=[htt,hta,haa,ht,ha,h]
        for dx,g in zip(extra,fields):err+=dx*norm(g)
        ans.append(err)
    return ans,absolute

def trace_fees(AF,T,root,sg,row,receipt,projected=None,bounds=None):
    l,r=(lo(root),hi(root)) if bounds is None else bounds
    i=AF.Z.times.searchsorted(l,'right')-1
    if r>AF.Z.times[i+1]:raise ValueError('scalar split at the turning point')
    u,k,w=metric(row,l,r);J=w*w
    v,a,aa,_,p,pa,_,_=scalar_at(AF,i,l,r,sg==1)
    C=aa+u*p-J;M=pa-u*a;TT=2*J*v-p*p-a*a
    C,M=C.rng(),M.rng();J=J.rng()
    W=(TT.rng()/J);pp=(J*W*W.sqrt()).recip()
    Z=trace_rows(receipt,root);co=basis(268,4096,root_table(4096),1)[0]
    exact=[];heightTail=[]
    for col,j in enumerate(T.orders):
        idx=list(receipt['orders']).index(j)
        incident=Z[idx]
        cf=Ball(T.val[0,0,:,col]);d=T.deg*(Ball(T.val[0,1,:,col])-cf)/(Ball(T.grid[1])-Ball(T.grid[0]))
        ht=dot_matrix(d,T.matrix[0]);ha=dot_matrix(cf,T.matrix[1])
        center=dot_matrix(incident.at(1),co)
        delta=-C*ht+sg*M*ha-sg*center
        calc=safe_sqrt(weighted_square(Taylor.const(delta),AF.weight*pp*pp,4096,1e-25))
        nht=safe_sqrt((ht*ht).sum()*2.51/4096);nha=safe_sqrt((ha*ha).sum()*2.51/4096)
        if projected is None:calc+=4.503e-9*nht+2.385e-9*nha
        else:
            ids=[b for b in range(len(projected['bounds'])) if projected['cuts'][b]<=r and l<=projected['cuts'][b+1]]
            m=max(projected['bounds'][b][4] for b in ids)*2.2400000000001
            c=max(projected['bounds'][b][5] for b in ids)*2.2400000000001
            # R556 shell vanishes at both turns.  The raw momentum polynomial is
            # converted to natural momentum by the actual 1/(w² W^(3/2)).
            dJ=Ball(3.35e-10);du=Ball(1.88e-9);jinv=top(J.recip())
            dC=(Ball(c)+1.0061e-9)*(1+dJ)+dJ*8.526+jinv*du*(sup(p,96)+4.23e-7)
            dM=(Ball(m)+1.0061e-9)*(1+dJ)+dJ*1.143+jinv*du*(sup(a,97)+2.30e-8)
            wi=Ball(.630).recip();wi32=wi*wi.sqrt()
            # |delta W| < 2e-6 at either turning circle (w>.99, |p|/w<1.511).
            calc=(1.000005*calc+wi32*((dC+dJ*7.526)*nht+(dM+dJ*1.143)*nha))
        exact.append(calc)
        y=incident.at(0)-Ball(np.pad(cf.c,(0,269-len(cf.c))))
        n=np.arange(269);mag=Ball(y.mag())
        v0=mag.sum();v1=(mag*n).sum();v2=(mag*(n*n)).sum()
        heightTail.append((v0,7.53*v1,57*v2+24*v1))
    return exact,heightTail

def run(args):
    side=args.side;sg=2*side-1;N=4096;cs=root_table(N)
    Z=Scalar(args.data/'meta.json',args.data/'jets.bin');AF=ScalarAngular(Z,N,cs);T=Height(args.trial,cs,args.orders);T.orders=args.orders
    rows=sorted([json.loads(v) for v in args.clock.read_text().splitlines()],key=lambda v:v['l'])
    if any(a['r']!=b['l'] for a,b in zip(rows,rows[1:])):raise ValueError('metric gap')
    left=np.array([v['l'] for v in rows])
    projected=json.loads(args.projected.read_text()) if args.projected else None
    rootfee=([2.501e-11,4.501e-10][side] if projected else 3e-15)
    center=[4.671418214845624,6.230920331077978][side];root=Ball(center,rootfee)
    starts=center+sg*T.grid;knots=np.r_[np.nextafter(starts-(rootfee+5e-15),-np.inf),np.nextafter(starts+(rootfee+5e-15),np.inf)]
    a0,a1=min(knots),max(knots)
    if left[0]>a0 or rows[-1]['r']<a1:raise ValueError('metric domain')
    points=np.unique(np.r_[knots,Z.times[(Z.times>a0)&(Z.times<a1)],left[(left>a0)&(left<a1)]])
    sums=[Ball(0.) for _ in args.orders];abs_head=np.zeros(6);peak=np.zeros(len(sums));peak_cell=np.zeros(len(sums),int)
    for n,(l,r) in enumerate(zip(points[:-1],points[1:])):
        ik=Z.times.searchsorted(l,'right')-1;jk=left.searchsorted(l,'right')-1
        if r>Z.times[ik+1] or r>rows[jk]['r']:raise ValueError('split required')
        bs=[(Fraction.from_float(float(z))-Fraction.from_float(center))*sg for z in (l,r)]
        fee=Fraction.from_float(rootfee);mn=float(np.nextafter(float(min(bs)-fee),-np.inf));mx=float(np.nextafter(float(max(bs)+fee),np.inf))
        if mx<0 or mn>T.grid[-1]:continue
        j0=max(0,T.grid.searchsorted(mn,'left')-1);j1=min(len(T.grid)-2,T.grid.searchsorted(mx,'right')-1)
        obs=None
        for j in range(j0,j1+1):
            vals,aa=cell(AF,T,ik,j,rows[jk],l,r,root,sg,projected)
            vals=np.array([hi(b) for b in vals]);obs=vals if obs is None else np.maximum(obs,vals)
            if mn<=.00101:abs_head=np.maximum(abs_head,[hi(x) for x in aa])
        if obs is None:continue
        for j,x in enumerate(obs):sums[j]+=Ball(x)*(Ball(r)-Ball(l))
        mask=obs>peak;peak_cell[mask]=n;peak=np.maximum(peak,obs)
        if (n+1)%400==0:print('strong cells',side,n+1,'/',len(points)-1,flush=True)
    print(json.dumps(dict(side=side,throughAllVolumeCells=len(points)-1,volume=[hi(x) for x in sums])),flush=True)
    target=np.load(args.incident)
    a,b=lo(root),hi(root)
    cuts=np.unique(np.r_[a,b,left[(left>a)&(left<b)],Z.times[(Z.times>a)&(Z.times<b)]])
    edge=[Ball(0.) for _ in sums];tail=[[Ball(0.) for _ in range(3)] for _ in sums]
    for l,r in zip(cuts,cuts[1:]):
        jr=left.searchsorted(l,'right')-1
        if jr<0 or r>rows[jr]['r']:raise ValueError('uncovered turning piece')
        one,ht=trace_fees(AF,T,Ball.endpoints(l,r),sg,rows[jr],target,projected,bounds=(l,r))
        for col in range(len(sums)):
            edge[col]=Ball(max(hi(edge[col]),hi(one[col])))
            tail[col]=[Ball(max(hi(x),hi(y))) for x,y in zip(tail[col],ht[col])]
    Jsum=[Ball(0.) for _ in args.orders]
    for j in range(1,len(T.grid)):
        dl=Ball(T.grid[j])-Ball(T.grid[j-1])
        before=(Ball(T.val[j-1,-1])-Ball(T.val[j-1,-2]))*T.deg/dl
        if j+1<len(T.grid):
            dr=Ball(T.grid[j+1])-Ball(T.grid[j])
            after=(Ball(T.val[j,1])-Ball(T.val[j,0]))*T.deg/dr
            before=before-after
        for h in range(len(Jsum)):
            b=Ball(before.c[:,h],before.r[:,h]);jtheta=safe_sqrt(2.51*((b*b).sum()+b.at(0)*b.at(0))/2)
            Jsum[h]+=(15.3 if projected else 15.1)*jtheta
    result=[]
    for j in range(len(sums)):
        e,ea,eaa=tail[j];A,B,E,F,G,V=map(Ball,abs_head)
        # The square cutoff is C1 at its interior zero; its support is exactly .001.
        length=Ball(.001);extra=2*A*e/length+4*B*ea+E*length*eaa+2*F*e+G*length*ea+V*length*e
        extra0=2*A*e/length+B*ea
        result.append(dict(order=args.orders[j],initialMomentumError=hi(edge[j]),tailMomentum=hi(extra0),
            strongIntegral=hi(sums[j]),fluxJumps=hi(Jsum[j]),tailSource=hi(extra),peak=float(peak[j]),peakCell=int(peak_cell[j])))
    return dict(side=side,orders=args.orders,totalCells=len(points)-1,angularNodes=N,rows=result,
        firstCoefficients=abs_head.tolist(),trialSHA=hashlib.sha256(args.trial.read_bytes()).hexdigest(),
        incidentSHA=hashlib.sha256(args.incident.read_bytes()).hexdigest(),metricSHA=hashlib.sha256(args.clock.read_bytes()).hexdigest())

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('data',type=Path);p.add_argument('clock',type=Path);p.add_argument('trial',type=Path)
    p.add_argument('incident',type=Path);p.add_argument('out',type=Path);p.add_argument('--projected',type=Path);p.add_argument('--side',required=True,type=int);p.add_argument('--orders',nargs='+',type=int,default=[10,13])
    args=p.parse_args();v=run(args);args.out.write_text(json.dumps(v)+'\n');print(json.dumps(v),flush=True)
