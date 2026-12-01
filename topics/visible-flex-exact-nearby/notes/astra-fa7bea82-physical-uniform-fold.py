"""Full real selected angular Langer geometry, including the physical moving root and old angle."""
from pathlib import Path
from hashlib import sha256
import sys
p=Path(sys.argv.pop(1));src=p.read_bytes()
assert sha256(src).hexdigest()=='2a5fa7d0d560587287d3ac52575f4fc419eb5ddfe58184b18adc0b4a55ade20d'
s=src.decode().split('def run():\n')[0]
cut=s.index('    gap=-khi');more=s.index('def coeff(',cut)
s=s[:cut]+"    return B,G,galo,K,khi\n\n"+s[more:]
exec(compile(s[:s.index('def data(')],str(p),'exec'))
from math import comb
def geometry(row,piece,lo,hi):
    n=rows[row]['intrinsic_whole_third_jets'];B,G,glo,K,khi=family(n,lo,hi)
    aq=coeff(base,'base',piece,lo,hi);z=coeff(dire,'direction',piece,lo,hi);deltaB=c.arb_box(arb(0,delta))
    uz=z[0]*deltaB;vz=z[1]*deltaB
    def padded(b,l):
        return c.Box(np.r_[b.lo,np.zeros(64)],np.r_[b.hi,np.zeros(64)])+l
    u=padded(aq[0][:32],uz[:96]);v=padded(aq[0][33:],uz[97:])
    m=read(n['s'])+arcbox(aq[0][32]+uz[96]);mr=read(n['s1'])+arcbox(aq[1][32]+vz[96])
    mu=absup(m);elo=glo*(-m.upper());eta=G[0]*mu;er=G[0]*absup(mr)+G[1]*mu;assert elo>0
    fs=c.Box(np.stack([freq**k for k in range(5)]))
    def raw(w):return [arb(float(t)) for t in c.reduce_box(c.Box(w.abs_upper())*fs,axis=1).hi]
    U=raw(u);V=raw(v);osc=U[0]**2+K[0]*(2*mu*V[0]+V[0]**2);V[0]+=mu
    SS=[x+K[0]*y for x,y in zip(times(U,U,4),times(V,V,4))]
    dd=[B[0]*osc/4,B[0]*osc]+[B[0]*SS[k] for k in range(1,5)]
    return K,khi,elo,eta,er,dd,2*B[0]*SS[0]

def run():
    prev=h.ROOT[1];integ=[arb(0)]*6;P=[arb(1)]+[arb(0)]*4
    K1=K2=K3=Gup=J=logE=derA=arb(0);Glo=None;stats={};q0=arb(0)
    for i,(row,piece,lo,hi) in enumerate(neg):
        assert hi==prev;prev=lo
        K,khi,elo,eta,er,d,L=geometry(row,piece,lo,hi)
        ds=X(hi-lo);rhomax=X(h.ROOT[1]-lo);rmin=max(Q(0),h.ROOT[0]-hi)
        K1=high(K1,K[1]);K2=high(K2,K[2]);K3=high(K3,K[3])
        klo=X('59.1035') if lo>=Q('0.2333968743003') else -khi/rhomax
        kmax=K1 if not rmin else min(K1,(K[0]/X(rmin)).upper())
        if -khi>0:klo=max(klo.lower(),(-khi/rhomax).lower())
        assert klo>0 and kmax>=klo
        kr=K2/2 if not rmin else min((K2/2).upper(),((kmax+K[1])/X(rmin)).upper())
        krr=K3/3
        alo=elo*klo.sqrt();au=eta*kmax.sqrt();ar=er*kmax.sqrt()+eta*kr/(2*klo.sqrt())
        Glo=alo.lower() if Glo is None else min(Glo,alo.lower());Gup=high(Gup,au)
        b=au*rhomax.sqrt();J=(J+ds*b).upper();logE=(logE+ds*L).upper()
        for j in range(1,6):integ[j]=(integ[j]+ds*d[j]).upper()
        P[0]=integ[1].exp().upper()
        for j in range(1,5):
            rem=sum(comb(j+1,l)*d[l]*P[j+1-l] for l in range(2,j+2))
            P[j]=(((j+1)*ds*d[1]).exp()*(P[j]+ds*rem)).upper()
        W=[P[0]]
        for m in range(1,5):
            W.append(((m*integ[1]).exp()*(P[m]+sum(comb(m,l)*integ[l]*W[m-l+1] for l in range(2,m+1)))).upper())
        m0=Glo/P[0];M0=Gup*P[0];ratio=[1]+[v*P[0] for v in W[1:]]
        L1,L2,L3=ratio[1:4]
        umax=M0**X(Q(2,3));umin=m0**X(Q(2,3));Tu=rhomax*umax
        tu=[1,2*L1/3,2*L2/3+2*L1**2/9,2*L3/3+2*L1*L2/3+8*L1**3/27]
        # a_hat=eta sqrt(-K/rho) X_phi, differentiated on the single common d characteristic.
        dra=ar*P[0]+au*(d[1]*P[0]+b*J*W[2]);derA=high(derA,dra)
        croot=X(Q(2,5))*derA/m0
        dlog=(croot+kr/klo)/4+L
        Tder=au*P[0]/(m0**X(Q(1,3)))
        Tderphi=au*(P[1]+P[0]*L1/3)/(m0**X(Q(1,3)))+d[1]*Tu*tu[1]
        # R316 true k_*<60.897 and eta_*>1.253528; absolute full physical G.
        G=(X('60.897')/X('1.253528'))**X(Q(1,6))*(umax/klo)**X(Q(1,4))*logE.exp()
        Gphi=[G,G*L1/6,G*(L2/6+5*L1**2/36)]
        om=[J*W[j] for j in (1,2,3)]
        Xj=P[:3];amp=times(Gphi,[a+b for a,b in zip(times(Xj,Xj,2),times(om,om,2))],2)
        bamp=[2*t for t in times(Gphi,times(Xj,tu[1:4],2),2)]
        dx=d[1]*P[0]+b*J*W[2];dom=d[1]*om[0]+b*P[1]
        da=dlog*amp[0]+G*(2*P[0]*dx+2*om[0]*dom)
        db=dlog*bamp[0]*Tu+2*G*(dx*Tu*tu[1]+P[0]*Tderphi)
        vals=dict(P=P[0],Pphi=P[1],Pphiphi=P[2],P3=P[3],P4=P[4],Wkinv=1/m0,Wk=M0,omega_phi_over_omega=L1,
                  omega_phiphi_over_omega=L2,omega_third_over_omega=L3,T_over_rho_upper=umax,rho_over_T_upper=1/umin,
                  Tphi_over_T=tu[1],Tphiphi_over_T=tu[2],Tthird_over_T=tu[3],signed_fold_first_ratio_error=croot,
                  DlogG=dlog,DT=Tder,D_Tphi=Tderphi,G=G,omega=J*P[0],T=Tu,
                  a0=amp[0],a0_phi=amp[1],a0_phiphi=amp[2],b0_over_T=bamp[0],b0_phi_over_T=bamp[1],
                  b0_phiphi_over_T=bamp[2],D_a0=da,D_b0=db,integral_dphi=integ[1])
        for name,x in vals.items():stats[name]=high(stats.get(name,zero),x)
    assert prev==0 and i+1==3073
    print(json.dumps(dict(complete=True,cells=i+1,true_root=[str(v) for v in h.ROOT],whole={k:out(v) for k,v in stats.items()})),flush=True)
run()
