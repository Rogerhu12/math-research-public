"""Accumulate the two true reflection-axis exit positions only. The shrinking finite-difference cones exclude every unrelated spatial node."""
import hashlib,json,sys,math
from pathlib import Path
import numpy as np
from flint import arb
from r940_initialize_the_genuine_beta_cauchy_vectors_in_their_certified_asymptotic_coordinate import initialize,Q,U
def L2(x):return np.sqrt(np.sum(x*x,axis=-1))
def run(N,cfg):
    AA,BB,XX,init=initialize(N,cfg);width=init['width'];h0=2*width/N;h=h0*(1+2e-13)+2*init['length_error']/N+1e-16;dh=h-h0
    W10,W20=init['W1'],init['W2']
    def error(t,eA,eO,eX):
        # Every true derivative bound is uniform on [0,t+h]. P=Y_U/d,Q=Y_V/d.
        T=t+h;true_t=Q(str(T+1e-12));E=U(true_t.exp());ym=U(true_t.sinh());bm=U(true_t.cosh())
        W1=W10*E;W2=E*(W20+2*W10*W10*(E-1));L1=2*W1+1;L2A=4*W2+4*W1+2*L1
        F1A=2*L1;F2A=2*L1*L1+2*L2A
        O1=E*(W10+2*W10*(bm-1));O2=E*(W20+T*((2*W2+2*W1**2)*ym+4*W1*O1))
        L1O=2*O1+bm;F1O=L1O+2*L1*ym;L2O=4*O2+2*(O1+2*W1*ym)+F1O
        F2O=L2O+(2*L2A+2*L1**2)*ym+4*L1*L1O
        def Fa(e):return (2+e)*e
        def Fo(e,f):return (1+e)**2*f+(2+e)*e*ym
        ea=eA+h*Fa(eA)/2+h*h*F1A/8+1e-13+2*dh
        eo=eO+h*Fo(eA,eO)/2+h*h*F1O/8+1e-13+2*dh
        E1=eA+h*Fa(ea)+h**3*F2A/24+1e-13+2*dh
        O=eO+h*Fo(ea,eo)+h**3*F2O/24+1e-13+2*dh
        XX=eX+2*h*ea+h**3*2*L2A/24+1e-13+3*dh
        return E1*(1+1e-13),O*(1+1e-13),XX*(1+1e-13),W1,O1,bm
    ans=[];D=.5;targ=math.sinh(.21);delta=1/8192
    for index,cap in [(0,.23),(1,.505)]:
        steps=int(np.ceil(cap/h0));ix=(index*(N//4)+np.arange(-2*steps-4,2*steps+5))%N
        A=AA[ix].copy();B=BB[ix].copy();X=XX[ix].copy();Y=np.zeros(len(ix));P=A[:,2].copy();O=-P.copy()
        ea=init['A0'];eo=ea;ex=init['X0'];bm=1.;W1=W10;O1=W10;ebox=[]
        for j in range(steps+1):
            m=len(A)//2;t=j*h0
            # The center of an exact mirror always has this same Chebyshev abscissa. The height derivative there is d J |A-B|.
            # The mirror gives Y_t=J sin(f) at the target and the enclosed shape h<=4.45 gives sin(f)>0.4. The 0.1 floor is also a valid local lower bound.
            # At the possible level the whole time-cell is covered, including uncertainty in the numerical Y value.
            ey=eo+bm*h/2+1e-11
            if abs(Y[m]-targ)<=ey:
                stepdist=min(h/2+1e-12,(abs(Y[m]-targ)+eo+1e-10)/max(.1,.5*(P[m]-O[m])-eo-(2*O1+bm)*h))
                # The nearest eligible node centered on the actual time level has distance <=h/2, or the indicated derivative estimate if smaller.
                ax=A[m];bx=B[m];cr=-np.cross(ax,bx);nm=L2(cr);n=cr/nm;ec=(2+ea)*ea+1e-12
                en=2*ec/(nm-ec)+stepdist+1e-11;ep=ex+2*stepdist+2e-11
                # Along both axes V=(-Nz,Nh) in its own meridian and the terminal frame rotates by alpha=int |K|/k.
                q=(2*W1+1)*stepdist+ea+1e-11;sa=L2(ax-bx);ca=L2(ax+bx)
                ha=2*(ca-2*q)/(sa+2*q)-1e-9;hb=2*(ca+2*q)/(sa-2*q)+1e-9
                al=max(0,ha-.008073)*delta/5-1e-12;ah=(hb+.008073)*delta/5+1e-12
                # On a mirror dN/dt is bounded by 1: N_t=X_x times the constant negative-curvature factor up to orientation, with |X_x|<=2.
                # Regardless of the narrow-level source, both estimates are valid enclosed balls at this native node.
                bl=float(arb(float(n[2]-en)).asin().lower())-ah-2e-12;bh=float(arb(float(n[2]+en)).asin().upper())-al+2e-12
                cs=math.cos((bl+bh)/2);sn=math.sin((bl+bh)/2);nw=(bh-bl)/2+2e-12
                tangent=np.zeros(3);tangent[index]=-n[2];tangent[2]=n[index];xp=X[m]+delta*tangent;xe=ep+delta*(en+ah)+2e-11
                E=xp.copy();E[index]-=.296*cs;E[2]-=.296*sn;ee=xe+.296*nw+2e-12
                # h'_beta = X dot the unit tangent; preserve the centre rather than separately bounding two large terms.
                der=-xp[index]*sn+xp[2]*cs;de=xe+(L2(xp)+xe)*nw+2e-11
                ebox.append([bl,bh,der-de,der+de,E[index]-ee,E[index]+ee,E[2]-ee,E[2]+ee,nw,xe])
            if j==steps:break
            cr=np.cross(A,B);ab=np.einsum('ij,ij->i',A,B)
            ah=A[2:]-h0/2*cr[2:];bh=B[:-2]+h0/2*cr[:-2];ch=np.cross(ah,bh);abm=np.einsum('ij,ij->i',ah,bh)
            yh=Y[1:-1]+h0*.25*(P[1:-1]-O[1:-1]);ph=P[2:]-h0*.5*ab[2:]*Y[2:];oh=O[:-2]+h0*.5*ab[:-2]*Y[:-2]
            Y=Y[2:-2]+h0*.5*(ph[1:-1]-oh[1:-1]);P=P[4:]-h0*abm[2:]*yh[2:];O=O[:-4]+h0*abm[:-2]*yh[:-2]
            X=X[2:-2]+h0*(ah[1:-1]-bh[1:-1]);A=A[4:]-h0*ch[2:];B=B[:-4]+h0*ch[:-2]
            ea,eo,ex,W1,O1,bm=error(j*h,ea,eo,ex)
        assert Y[len(Y)//2]-eo-bm*h/2>targ and ebox
        ebox=np.array(ebox);m=lambda j:float(ebox[:,j].min());M=lambda j:float(ebox[:,j].max())
        ans.append(dict(axis=index,beta=[m(0),M(1)],der=[m(2),M(3)],rolling_horizontal=[m(4),M(5)],rolling_vertical=[m(6),M(7)],normal_error=M(8),position_error=M(9),nodes=len(ebox),last_error=[ea,eo,ex]))
    return ans
if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True);a=run(cfg['resolution'],cfg);print(json.dumps(a),flush=True);(out/'two-enclosed-reflection-meridian-positions-and-derivatives.json').write_text(json.dumps(a))
