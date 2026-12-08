# First bending equations and both spatial periods on the whole circular tube

**Proved.** The first-order Gauss–Codazzi problem about the certified circular tube has two invariant angular Fourier half-spaces after the actual transverse spatial periods have been imposed. There are also six independent scalar position-and-frame period equations in the longitudinal direction before any assertion about a nonzero first bending. The reduction uses the whole given metric.

Let $x=v/\rho$ be its angle, so $v$ is true arclength around a material meridian. In any periodic axial parameter $t$, write
$$ F_t=\alpha U+D J,\quad U=F_v,\quad J=U\times N,\quad
 D=w+H,\quad H=h_c\cos x+h_s\sin x . $$
Here $w$ is the speed of the centerline, $\alpha$ depends only on $t$, and the normal $N$ is chosen inward on a circular fiber. These facts follow directly from $F=\Lambda+\rho(E\sin x-N_0\cos x)$ at the initial tube, by resolving $F_t$ into the fiber tangent and the centerline tangent $J$. For a bend preserving this entire metric the same expressions for $\alpha,D$ hold in the moving frame. The fibers are geodesics. Thus $U_v=aN,\ J_v=bN$; write $n=II(J,J)$. The fixed Gaussian curvature is $K=-D_{vv}/D=H/(\rho^2D)$ (a local shift of $v$ by a primitive of $\alpha$ removes the shear). Then
$$an-b^2=K,\qquad
a_t=\alpha a_v+D b_v+2D_vb,\qquad b_t=\alpha b_v+D n_v+D_v(n-a).$$
For example $U_t=D_vJ+(\alpha a+Db)N$ by commuting the derivatives of the position; $J_t=-D_v U+(\alpha b+Dn)N$. Commuting each frame derivative gives the two equations.

On the initial surface $a_0=1/\rho,\ b_0=0,\ n_0=\rho K$. For first variations $A=\dot a,\ B=\dot b$, the eliminated variation is $\dot n=-\rho^2KA$. The full system becomes
$$
\rho A_t=\alpha A_x+w B_x+\mathcal L_H B,\qquad
\rho B_t=\alpha B_x-\mathcal L_H A,\qquad
\mathcal L_Hf=Hf_x+2H_x f .
$$
The factor in the second equation follows from $D\rho^2K=H$ and $D_v=H_v$. The data $\alpha,w,h_c,h_s$ all refer to the same original metric.

At a fixed $t$ the spatial angular variation per physical arclength along a meridian is $A J-BU$, since $J=U\times N$. The initial $J$ is constant around its circle. The rotation period therefore kills the mean of $A$ and both first harmonics of $B$. The position period is the integral of $(AJ-BU)\times[F(t,0)-F(t,v)]$. Its two planar components kill both first harmonics of $A$ once its mean is zero, and the remaining component kills the mean of $B$ once the first harmonics of $B$ vanish. These conditions are sufficient for the transverse linear frame and position to close. On a mode $e^{ijx}$ the positive harmonic $H_+$ of $H$ shifts to $j+1$ with factor $i(j+2)H_+$ and the negative harmonic shifts to $j-1$ with factor $i(j-2)H_-$. Hence $j\ge2$ and $j\le-2$ are separately preserved: the outgoing factors at $2\to1$ and $-2\to-1$ vanish identically. Real data are recovered from one half-space by conjugation.

At $x=0$ the marked Darboux spine frame gives, in the notation $\lambda=\rho\tau$, $\delta II(T,T)=[2\lambda^2A+2\lambda B]/(1+\lambda^2)$ and $\delta II(T,e)=[\lambda(1-\lambda^2)A+(1-\lambda^2)B]/(1+\lambda^2)$. Here $A,B$ are evaluated on the whole section at $x=0$, so this involves every retained angular frequency. Set $V=\delta II(T,e)T-\delta II(T,T)e$. The remaining rotation and displacement periods are $\int V\,ds=0$ and $\int V\times[\Gamma(0)-\Gamma(s)]\,ds=0$. They come from longitudinal traversal of the material spine; their rank on a particular finite ansatz must be measured. With the differential equations satisfied, commuting the reconstructed frame and position derivatives transfers the period identities to the other loops in their classes. Nothing in this reduction gives a nonzero periodic solution or its nonlinear integrability. [Whole certified initial tube](R940-a-complete-analytic-torus-containing-the-inflected-asymptotic-circle-has-reach-at-least-1-73-and-diameter-at-most-17-15573.md) · [Actual Fourier and position solver](../scripts/r940_solve_the_full_doubly_periodic_linear_gauss_codazzi_equations_and_both_spatial_holonomies_of_the_inflected_tube.py)
