"""True two physical waves, Galerkin-free two-primitive residual and physical seams on [0,a1]."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from math import comb
from flint import arb
import importlib.util, json, sys
repo,work=map(lambda x:Path(x).resolve(),sys.argv[1:3])
ctxfile=repo/'topics/visible-flex-exact-nearby/notes/astra-fa7bea82-waist-four-natural-directed-context.py'
assert sha256(ctxfile.read_bytes()).hexdigest()=='67e48508c9e6fc70c30a653077f45185936b48f66451bfb6110854d02b104b9e'
spec=importlib.util.spec_from_file_location('two_wave_physical_inputs',ctxfile)
ctx=importlib.util.module_from_spec(spec);spec.loader.exec_module(ctx)
_,_,_,_,_,np,c,tc,pos,h,base,dire,off,rows,read,plan,neg=ctx.load(repo,work)
assert len(neg)==3073
X=lambda x:c.exact(Q(x))
absup=lambda z:abs(z).upper()
def high(*v):return max(a.upper() for a in v)
def out(z):return float(np.nextafter(float(z.upper()),float('inf')))
def times(a,b,n):return [sum(comb(j,i)*a[i]*b[j-i] for i in range(j+1)) for j in range(n+1)]
def recip(a,low,n):
    b=[1/low]
    for j in range(1,n+1):b.append(sum(comb(j,i)*a[i]*b[j-i] for i in range(1,j+1))/low)
    return b
delta=X(h.DELTA)
weight=[X(1),X(Q(2400,13)),X(Q(5280000,169)),X(10560*Q(100,13)**3),X(190080*Q(100,13)**4)]
def family(native,lo,hi):
    def vals(key):return [read(native[key+(str(j) if j else '')]) for j in range(4)]
    be,ga,kap=map(vals,('beta','gamma','K'))
    galo=ga[0].lower();khi=kap[0].upper()
    B=list(map(absup,be));G=list(map(absup,ga));K=list(map(absup,kap))
    if lo>=h.CONTROL[0] and hi<=h.CONTROL[1]:
        a=read(native['a']).lower()
        A=1/a**2
        Ap=[A,2*B[0]*A,(2*B[1]+4*B[0]**2)*A,(2*B[2]+12*B[0]*B[1]+8*B[0]**3)*A]
        rec=recip(G,galo,3)
        T=[x/2 for x in times(times(B,times(rec,rec,3),3),Ap,3)]
        def E(z):
            a1,a2,a3=(z*w for w in weight[1:4])
            return [z.exp()*x for x in (1,a1,a2+a1**2,a3+3*a1*a2+a1**3)]
        L=[K[j]+delta*sum(comb(j,i)*T[i]*weight[j-i+1] for i in range(j+1)) for j in range(4)]
        khi+=(delta.exp()-1)*K[0]+delta*delta.exp()*T[0]*weight[1]
        K=times(E(delta),L,3);G=times(E(delta/2),G,3);galo*=(-delta/2).exp()
    else:assert hi<=h.CONTROL[0] or lo>=h.CONTROL[1]
    gap=-khi
    if lo>=Q('0.2333968743003'):gap=max(gap.lower(),(X('59.1035')*X(h.ROOT[0]-hi)).lower())
    assert gap>0 and galo>0
    qlo=gap.sqrt().lower()
    q=[K[0].sqrt(),K[1]/(2*qlo)]
    for j in (2,3):q.append((K[j]+sum(comb(j,i)*q[i]*q[j-i] for i in range(1,j)))/(2*qlo))
    return B,G,galo,q,qlo,be[0],kap[0],K,khi

def coeff(obj,tag,piece,lo,hi):
    a=Q(float(obj['radial_nodes'][piece]))
    assert a<=lo<=hi<=Q(float(obj['radial_nodes'][piece+1]))
    x=c.Box(c.box(lo-a).lo,c.box(hi-a).hi)
    v=[c.Box(row) for row in obj['piece_coefficients'][:,piece,:]]
    vals=[((v[0]*x+v[1])*x+v[2])*x+v[3],(3*v[0]*x+2*v[1])*x+v[2],6*v[0]*x+2*v[1]]
    if tag=='base':vals=[v*c.box(h.ALPHA) for v in vals]
    vals[0]=vals[0]+c.Box(off[tag]['lower'][piece],off[tag]['upper'][piece]);return vals
def arcbox(v):return arb(float(v.lo)).union(arb(float(v.hi)))
# Components hold supremum bounds for value, d_phi, d_r, d_phiphi, d_rphi, d_rr.
def plus(x,y):return tuple(a+b for a,b in zip(x,y,strict=True))
def prod(x,y):
    v,f,r,ff,rf,rr=x;w,g,s,gg,sg,ss=y
    return (v*w,f*w+v*g,r*w+v*s,ff*w+2*f*g+v*gg,rf*w+r*g+f*s+v*sg,rr*w+2*r*s+v*ss)
def timesc(x,c):return tuple(a*c for a in x)
def inv(x,lower):
    _,f,r,ff,rf,rr=x;a=1/lower
    return (a,a*a*f,a*a*r,a*a*(ff+2*a*f*f),a*a*(rf+2*a*f*r),a*a*(rr+2*a*r*r))
def radial(x):return (x[0],0,x[1],0,0,x[2])
def spatial(x):return (x[0][0],x[0][1],x[1][0],x[0][2],x[1][1],x[2][0])
one=radial([1,0,0]);zero=arb(0);single=arb(1)
freq=np.arange(4,385,4,dtype=float)
# Positive finite Fourier l1 sum. Each ensuing product is <2^53 for the angular weights alone.
def norms(v):
    weights=np.stack([freq**k for k in range(3)])
    return [arb(float(t)) for t in c.reduce_box(c.Box(v.abs_upper())*c.Box(weights),axis=1).hi]
def integrable(x):return x.upper()

def data(row,piece,lo,hi):
    native=rows[row]['intrinsic_whole_third_jets'];B,G,galo,q,qlo,be,Ksigned,K,khi=family(native,lo,hi)
    baseq=coeff(base,'base',piece,lo,hi);res=coeff(dire,'direction',piece,lo,hi)
    deltaB=c.arb_box(arb(0,delta));U=[];V=[];Vosc=[];m=[]
    for k,(v,w) in enumerate(zip(baseq,res,strict=True)):
        z=w*deltaB
        def padded(b,l):
            b0=c.Box(np.r_[b.lo,np.zeros(64)],np.r_[b.hi,np.zeros(64)])
            return b0+l
        u=padded(v[:32],z[:96]);vv=padded(v[33:],z[97:])
        mk=read(native['s'+(str(k) if k else '')])+arcbox(v[32]+z[96])
        uu=norms(u);vo=norms(vv)
        U.append(uu);Vosc.append(vo);V.append([absup(mk)+vo[0],*vo[1:]]);m.append(mk)
    eta=times(G,list(map(absup,m)),2);elo=galo*(-m[0].upper());assert elo>0
    qj=radial(q);u=spatial(U);v=spatial(V);y=plus(u,prod(qj,v));beJ=radial(B)
    speed=times(eta,q,2);dslo=2*elo*qlo
    # S minus its mean in Fourier l1, before applying the true I.
    U2=prod(u,u);V2=prod(v,v);SS=plus(U2,prod(radial(K),V2))
    osc=U[0][0]**2+K[0]*(2*absup(m[0])*Vosc[0][0]+Vosc[0][0]**2)
    dphi=B[0]*osc;dpp=B[0]*SS[1];dppp=B[0]*SS[3]
    drphi=B[1]*SS[0]+B[0]*SS[2]
    a=dphi/4+speed[0];ar=drphi/4+speed[1]
    qlog=prod(radial(q[1:]),inv(qj,qlo))
    cross=plus(prod(beJ,plus(one,prod(y,y))),timesc(qlog,X(Q(1,2))))
    # Reverse ordinary energy in U=(h1/q,h2), with exact anti-symmetric local cross terms.
    Bnorm=B[0]*(1+3*U[0][0]**2+3*K[0]*V[0][0]**2)
    qrev=q[1]/qlo
    if lo>=Q('0.2333968743003'):qrev=0 # NRO and R230, positive K' on entire root window
    growth=Bnorm+qrev+dphi/2+B[0]*(U[0][1]+q[0]*V[0][1])*(U[0][0]+q[0]*V[0][0])/2+G[0]*(U[0][1]+q[0]*V[0][1])/2
    return dict(B=B,G=G,y=y,dphi=dphi,dpp=dpp,dppp=dppp,drphi=drphi,a=a,ar=ar,
                speed=speed,dslo=dslo,eta=eta,cross=cross,q=q,qlo=qlo,growth=growth,L=2*B[0]*SS[0])
def S(g,df,ip):
    # g=(value,phi,phiphi); p inverse ip and its first two old-angle derivatives.
    v,f,ff=g;j,jf,jff=ip
    # S(g)=(g p)'/p^2 = g'/p+g p'/p^2; p'/p²=-(1/p)'.
    return (f*j+v*jf,ff*j+2*f*jf+v*jff)
def run():
    end=Q(8586863289519747,36028797018963968)
    last=Q(0);prev=None;dint=zero;logW=zero;energy=zero;body=zero;seams=zero;derp=zero;derpp=zero
    t=zero;tp=zero;count=0;jumps=0;stats={};qwaist=X('.92491264')
    for row,piece,lo,fullhi in reversed(neg):
        if lo>=end:break
        hi=min(end,fullhi);assert lo==last;last=hi;h0=X(hi-lo);count+=1
        v=data(row,piece,lo,hi);d=v['dphi'];dp=v['dpp'];ddp=v['dppp'];a=v['a'];ar=v['ar']
        dint=(dint+h0*d).upper();p=dint.exp().upper();plow=1/p
        growth1=(2*h0*d).exp()
        derp=(growth1*(derp+h0*dp*p)).upper()
        derpp=((3*h0*d).exp()*(derpp+h0*(3*dp*derp+ddp*p))).upper()
        pr=a*derp+d*p;prf=a*derpp+2*d*derp+dp*p
        pp=(p,derp,pr,derpp,prf,ar*derp+a*prf+v['drphi']*p+d*pr)
        ip=inv(pp,plow);sj=radial([2*x for x in v['speed']]);sd=prod(sj,pp)
        rec=inv(sd,v['dslo']*plow);cc=v['cross'];k=prod(cc,rec);y=v['y'];be=v['B'][0];yphi=(y[1],y[3],y[4],0,0,0)
        f=plus(prod(cc,k),prod(radial(v['B']),prod(yphi,prod(y,ip))))
        t=(t+h0*f[0]).upper();tp=((h0*d).exp()*(tp+h0*f[1])).upper()
        stamp=(t,tp,a*tp+f[0],0,0,0)
        Dk=(k[2]+a*k[1],k[4]+d*k[1]+a*k[3],k[5]+ar*k[1]+a*k[4],0,0,0)
        pphi=(derp,derpp,prf,0,0,0)
        ccF=prod(cc,stamp)
        b=prod(rec,plus(plus(ccF,prod(radial(v['B']),prod(yphi,prod(y,ip)))),plus(Dk,timesc(prod(sj,prod(k,prod(pphi,ip))),2))))
        # All direct coefficients now multiply X^2; the old I has exact L2 norm 1/4.
        local=b[2]+a*b[1]+2*sj[0]*b[0]*derp*ip[0]+cc[0]*b[0]
        ii=(ip[0],ip[1],ip[3])
        Sy=S((y[0],y[1],y[3]),None,ii)
        ipy=prod(y,ip);SI=(ipy[1]*ip[0]+ipy[0]*ip[1])
        # m=0: Pi S(y/p), -(Sy/p) + Pi(Sy/p) + I S(Sy).
        m0=SI+2*Sy[0]*ip[0]+(Sy[1]*ip[0]+Sy[0]*ip[1])/4
        # Separate action of Pi on the entire leading amplitude.
        rank0=ip[3]*ip[0]+ip[1]**2
        dsum=plus(stamp,k);gy=prod(y,dsum)
        m1=2*gy[0]*ip[0]+(gy[1]*ip[0]+gy[0]*ip[1])/4
        rank1=dsum[1]*ip[0]+dsum[0]*ip[1]
        ni=2*be*y[1]*(m0+m1+y[0]*b[0]/4)
        nr=v['G'][0]*y[1]*(rank0+rank1+b[0])
        logW=(logW+h0*v['L']).upper();W=(qwaist/v['qlo']).sqrt()*logW.exp()
        energy=(energy+h0*v['growth']).upper();prop=energy.exp()
        stateweight=W*p**X(Q(3,2));joint=(2*single).sqrt()*stateweight*prop
        body=(body+h0*joint*(local+ni+nr)).upper()
        if prev is not None and piece!=prev[0]:
            jumps+=1
            # A jump of b alone, retaining both original traces. The continuous part cancels.
            olddk=prev[1];newdk=Dk[0]
            seams=(seams+joint*(olddk+newdk)*rec[0]).upper()
        prev=(piece,Dk[0])
        if count==1:waist=b[0]
        for key,value in dict(p=p,p_phi=derp,k=k[0],t=t,b=b[0],prop=prop,W=W,dint=dint).items():stats[key]=high(stats.get(key,zero),value)
    assert last==end and prev[0]==2547 and count>3000 and jumps==2547
    print(json.dumps(dict(complete=True,cells=count,jumps=jumps,to=str(end),body=out(body),seams=out(seams),waist=out(waist),
        maxima={k:out(v) for k,v in stats.items()},norm='L2 pair U(0) per max label I^2F branch; waist b per branch')),flush=True)
run()
