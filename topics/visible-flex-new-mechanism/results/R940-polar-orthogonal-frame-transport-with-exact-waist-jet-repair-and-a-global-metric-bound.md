# A pole-initialized frame with exact seam correction and a whole-disk finite metric estimate

**Proved.** This gives a different physical search on the moving-oval sphere. The fields to fit are entries of a symmetric shape matrix and one common intrinsic function. A bound on the full Gauss and Codazzi residuals, without derivatives of these residuals, gives an explicit uniform metric bound after imposing a regular pole and **exact** material waist data. This is a sufficient construction. It does not assert small residuals, global injectivity or thickness for a particular shape matrix.

## Data and conventions

Use $0\le s\le L$ from waist to pole, $\phi$ of period $2\pi$, and the common metric
$$
 ds^2+J(s)^2\,d\phi^2,\qquad J(0)=C,\quad J'(0)=0,\quad
 J(L)=0,\quad J'(L)=-1 .
$$
Take $J>0$ before the pole, smooth with the even waist and odd pole extensions, or with sufficiently many matching jets to give a $C^2$ disk metric and its double. At time $t$ let $O(\phi)$ be the planar oval parametrized at constant speed $C$ with the prescribed phase shift. Write $Z$ for the upper unit vertical, $T_*=O'/C$ and $N_*=T_*\times Z$. Use orientation with $N_*$ exterior. The oval curvature is $c_0(\phi)>0$, so $T_*'=-Cc_0 N_*$.

Choose periodic fields $a,b,c$ for a proposed second form in the unit meridian and parallel directions, with sign convention $-N\cdot F_{ij}$. Require $b(0,\phi)=0$, $c(0,\phi)=c_0(\phi)$. At the pole impose $a(L,\phi)=k$ independent of $\phi$ and $b(L,\phi)=0$, with bounded $c$. Use smooth data on the parameter cylinder up to its ends. The values $c(L)=k$ and $a(0)=K_0/c_0$ are natural compatible choices.

Use column order $R=(V,T,N)$ with $N=T\times V$. Set
$$
 A=\begin{pmatrix}0&0&a\\0&0&b\\-a&-b&0\end{pmatrix},
 \qquad
 B=\begin{pmatrix}0&-J'&Jb\\J'&0&Jc\\-Jb&-Jc&0\end{pmatrix}.
$$
The curvature of this proposed connection is the skew matrix
$$
 \Omega=BA-AB+\partial_\phi A-\partial_s B,
$$
with the three upper entries, in positions $(12),(13),(23)$,
$$
 J''+J(ac-b^2),\qquad
 a_\phi-2J'b-J b_s,\qquad
 b_\phi+J'(a-c)-Jc_s .
$$
There is no division by $J$ in these expressions. Its operator norm is the Euclidean norm of the displayed triple. If $c>0$, one can use $a=(b^2-J''/J)/c$ to eliminate the first equation exactly, retaining the regular endpoint limit. Only two scalar fields per cap then remain in addition to $J$.

## Actual immersion from the pole

Integrate ordinary differential equations, independently on each meridian, with the boundary values
$$
 R_s=RA,\quad V(L,\phi)=-(\cos\phi,\sin\phi,0),\quad
 T(L,\phi)=(-\sin\phi,\cos\phi,0),\quad N(L,\phi)=Z,
 \qquad F_s=V,\quad F(L,\phi)=0 .
$$
Skew symmetry preserves orthogonality. The initial data and coefficients are periodic. For $r=L-s$,
$$
 F(L-r,\phi)=r(\cos\phi,\sin\phi,0)-\tfrac12 k r^2 Z+O_2(r^3).
$$
This follows by Taylor expansion with differentiated remainders, since $F_{ss}=-aN$. In the Cartesian polar disk it gives $C^2$ regularity and unit differential at its center.

Put $D=R_\phi-RB$, and $E=F_\phi-JT$. Directly $D(L)=0$ and $E(L)=0$, including the angular derivative of the polar frame. Differentiation gives
$$
 D_s=DA+R\Omega,\qquad E_s=D e_1 .
$$
In the second identity $e_1$ is the first coordinate vector. Both homogeneous transports of the first identity are orthogonal. For $q(s)=\sup_\phi\|\Omega(s,\phi)\|$ define
$$
 d(s)=\int_s^L q(v)\,dv,\qquad
 e(s)=\int_s^L (v-s)q(v)\,dv.
$$
Variation of constants and the triangle inequality give $\|D(s)\|\le d(s)$, $|E(s)|\le e(s)$. In particular $e(s)/J(s)$ tends to zero at the pole for bounded residuals. The estimate has no exponential factor.

## Attaching the literal moving oval

First apply one proper orthogonal transformation and translation so that $R(0,0)=(Z,T_*(0),N_*(0))$ and $F(0,0)=O(0)$. This is possible as the two frames have the same handedness. The target frame $R_*=(Z,T_*,N_*)$ solves $(R_*)_\phi=R_*B(0,\phi)$. Transport along the shorter angular arc from zero gives
$$
 \sup_\phi\|R(0,\phi)-R_*(\phi)\|\le M=\pi d(0).
$$
Define three vector discrepancies on the waist,
$$
 P_0=O-F(0),\qquad P_1=Z-V(0),\qquad
 P_2=a(0)(N(0)-N_*) .
$$
The following upper bounds $m_i$ on $|P_i|$ and $n_i$ on $|P_i'|$ suffice, where $A_0,A_1,H$ bound $|a(0)|,|a_\phi(0)|,c_0$ respectively.
$$
 \begin{array}{ll}
 n_0=CM+e(0),&m_0=\pi n_0,\\
 n_1=d(0),&m_1=M,\\
 n_2=A_1M+A_0(CHM+d(0)),&m_2=A_0 M .
 \end{array}
$$
For the first row use $F_\phi=JT+E$ and the aligned initial point. For the second use the zero first column of $B(0,\phi)$. For the third, $N_\phi(0)=C c_0 T(0)+D(0)e_3$ with $e_3$ the third frame coordinate vector.

Choose $0<\delta<L$. On $0\le x\le1$ take the three quintics
$$
 p_0=1-10x^3+15x^4-6x^5,\qquad
 p_1=x-6x^3+8x^4-3x^5,\qquad
 p_2=x^2(1-x)^3/2 .
$$
Extend by zero to the right. Put $\psi_i(s)=\delta^i p_i(s/\delta)$. Replace $F$ by
$$
 Y=F+\sum_{i=0}^2\psi_i(s)P_i(\phi).
$$
The three waist jets become $O,Z,-a(0)N_*$. Thus reflection of the image across the waist plane with reversal of signed $s$ gives a single $C^2$ map on the sphere. The collar ends with exact matching of the two-jet and leaves the pole unchanged.

## Finite relative error and the remaining geometric test

In the unit comparison directions the differential of $Y$ differs from $(V,T)$ by columns of norm at most
$$
 u(s)=\sum_i|\psi_i'(s)|m_i,\qquad
 v(s)=\frac{e(s)+\sum_i|\psi_i(s)|n_i}{J(s)}.
$$
Set $\eta=\sup_s \sqrt{u(s)^2+v(s)^2}$ using the zero polar limit. The metric spectral error on the **entire doubled sphere** is at most $2\eta+\eta^2$ by expanding the Gram matrix. If $\eta<1$ this gives an immersion. All arguments are uniform in any compact time interval with continuous dependence of the input fields and their relevant derivatives. The alignment at the reference longitude is a continuous explicit product of the two frames. Thus $Y$ depends continuously in $C^2$ and the estimate uses one fixed $J$.

At zero defect all three adjustments vanish and the physical shape matrix is exactly the proposed one by the frame equations. At finite defect the actual curvature involves derivatives of the transported frame and the correction. One must test actual embedding and reach on $Y$, for example using the [horizontal slice test](./R940-horizontal-support-and-one-extra-shape-bound-suffice-for-the-full-closed-normal-tube.md) when its hypotheses apply. The actual waist is unchanged, so its quarter-period opposite-pair bound continues to hold. Strict unmarked change still needs the geometric hypotheses of the [saddle mirror argument](./R940-the-saddle-sign-recovers-the-moving-oval-from-any-closed-mirrored-image-without-a-common-metric.md) or a different witness.
