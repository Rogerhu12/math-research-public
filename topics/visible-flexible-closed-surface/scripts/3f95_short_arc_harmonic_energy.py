"""Dirichlet-energy lower bounds from the two physical boundary curves.

In the true isothermal rectangle each component of the Euclidean harmonic
extension minimizes energy with prescribed end traces. Free angular sides
give Neumann cosine modes. On the whole cylinder the boundary is periodic.
Only a finite positive-semidefinite modal sum is used. Sampling the actual
coefficients locates a witness; a strict numerical obstruction needs directed
coefficient, conformal height and area enclosures.
"""
import numpy as np
from scipy.fft import dct


def moments(a,n):
    k=min(n,(len(a)-1)//3)
    coef=dct(a,type=1,axis=0)[:k+1]/(2*(len(a)-1))
    coef[1:]*=np.sqrt(2.)
    return coef


def periodic(a,n):
    # For k >= 1 use (sqrt(2)*real, -sqrt(2)*imag) normalized modes.
    f=np.fft.rfft(a,axis=0)[:n+1]/len(a)
    return f[0].real,np.sqrt(2.)*f[1:]


def gram(summed,diff,which,weights):
    bare=which if which is not None else 0
    return ((summed*weights[0][:,None]).T@summed+
            (diff*weights[1][:,None]).T@diff+bare)


def mode_energy(a0,b0,a,b,w,H):
    diff0=b0-a0
    m=np.outer(diff0,diff0)/H
    if not len(w):return m
    q=np.tanh(w*H/2)
    v=(w*q/2,w/(2*q))
    return gram(a+b,a-b,m,v)


def observe(m,I,W,trace_limit):
    ev=np.linalg.eigvalsh((m+m.T)/2)
    directional=float(ev[-1]/(I*W))
    total=float(ev.sum()/(I*trace_limit))
    return max(directional,total),directional,total


def probe(trace,ports,d,mesh,rule,angular_count=6144,max_modes=36):
    if angular_count<1536 or angular_count%1536!=0 or not 4<=max_modes<=128:
        raise ValueError("The full angular count must be a multiple of 1536 and the mode count in [4,128]")
    h=np.diff(mesh);L=d[3]
    def integrals(item):
        g,weights=item;E,G=g[:,:,0],g[:,:,1]
        return L*float(h@(np.sqrt(E/G)@weights)),L*float(h@(np.sqrt(E*G)@weights))
    (H4,I4),(H,I)=map(integrals,rule)
    N=angular_count
    u=2*np.pi*np.arange(N)/N
    A=[];B=[]
    for i in range(0,N,64):
        q=u[i:i+64]
        A.extend(trace(ports.left(q),q)[0])
        B.extend(trace(ports.right(*d[:3],q),q)[0])
    A=np.asarray(A);B=np.asarray(B)
    def periodic_report(a,b,base):
        a0,f=periodic(a,max_modes);b0,g=periodic(b,max_modes)
        freq=np.arange(1,len(f)+1,dtype=float)
        out=[]
        for tau in (1/8,1/4,.5,.75,1.,4/3,2.,4.,8.):
            for shear in (-1.,-.4,0.,.4,1.):
                # u'=u-shear*x/tau; the right trace equals B(u'+shear*H/tau).
                g2=g*np.exp(1j*freq*shear*H/tau)[:,None]
                m=mode_energy(a0,b0,f.real,g2.real,freq,H/tau)
                m+=mode_energy(np.zeros(3),np.zeros(3),f.imag,g2.imag,freq,H/tau)
                W=np.array([[tau,shear],[shear,(1+shear*shear)/tau]])
                z,sd,st=observe(m,I,np.linalg.eigvalsh(W)[-1],np.trace(W))
                out.append(dict(ratio=z,directional=sd,total=st,tau=tau,shear=shear,
                                angular_width=2*np.pi,angle=0.,modes=len(freq),type=base))
        return max(out,key=lambda q:q["ratio"])
    def all_sectors(a,b,num):
        maximum=None
        origin_step=num//96  # 32 origins throughout a complete threefold period.
        for intervals in sorted(set([num//k for k in (384,192,96,48,24,12,8,6,4,3,2,1)])):
            if intervals<4:continue
            width=2*np.pi*intervals/num
            for i in range(0,num//3,origin_step):
                ids=(i+np.arange(intervals+1))%num
                left=moments(a[ids],max_modes);right=moments(b[ids],max_modes)
                k=np.arange(1,len(left),dtype=float)*np.pi/width
                for tau in (1/8,1/4,.5,.75,1.,4/3,2.,4.,8.):
                    m=mode_energy(left[0],right[0],left[1:],right[1:],k,H/tau)
                    z,sd,st=observe(m,I,max(tau,1/tau),tau+1/tau)
                    if maximum is None or z>maximum["ratio"]:
                        maximum=dict(ratio=z,directional=sd,total=st,tau=tau,shear=0.,angular_width=width,
                                     angle=float(2*np.pi*i/num),modes=len(k),type="free_side_sector")
        return maximum
    coarse=[periodic_report(A[::2],B[::2],"periodic"),all_sectors(A[::2],B[::2],N//2)]
    fine=[periodic_report(A,B,"periodic"),all_sectors(A,B,N)]
    top=max(fine,key=lambda q:q["ratio"])
    return dict(angles=N,coarse_angles=N//2,mode_cap=max_modes,conformal_height=H,area_per_angle=I,
       quadrature_changes=[abs(H-H4),abs(I-I4)],full_period=fine[0],free_sides=fine[1],
       coarse_full_period=coarse[0],coarse_free_sides=coarse[1],worst=top,
       necessary_relative=max(0.,top["ratio"]-1.),
       scope="Sampled physical Fourier coefficients, continuous harmonic minimization for those coefficients, directed witness outstanding if positive.")


def self_test():
    # Constant cylinder, unit radius/metric: z=x, Pxy=(cos u,sin u).
    H=.7;u=np.linspace(0,2*np.pi,2048,endpoint=False)
    a=np.stack((np.cos(u),np.sin(u),np.zeros(len(u))),axis=1)
    b=a.copy();b[:,2]=H
    p0,p=periodic(a,16);q0,q=periodic(b,16)
    k=np.arange(1,17,dtype=float)
    m=mode_energy(p0,q0,p.real,q.real,k,H)+mode_energy(np.zeros(3),np.zeros(3),p.imag,q.imag,k,H)
    exact=np.diag((np.tanh(H/2),np.tanh(H/2),H))
    if np.max(abs(m-exact))>3e-14:raise ArithmeticError("Unit-cylinder harmonic modes disagree")
    return dict(cylinder=max(abs(m-exact).ravel()))


if __name__=="__main__":
    print(self_test())
