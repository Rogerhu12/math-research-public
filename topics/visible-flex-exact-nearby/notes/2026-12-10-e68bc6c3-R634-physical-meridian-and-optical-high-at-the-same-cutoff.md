# The physical meridian and the optical high space at the same cutoff

At the R607 rotation lock the 355 true physical meridian height columns, together with all the optical orders from 355 onwards, are exact coordinates for the original trace space. This holds independently at both true turns. Each coordinate map has forward norm less than 15 in the R615 slow-coordinate norm. The three original scalar slots extend these maps by the identity. In particular the complete weak inverse in the original coordinates costs at most 225 times the inverse in these mixed coordinates, once the latter is verified. No quantitative lower bound on a 355 by 355 change of basis enters this conversion.

The earlier [R615 coordinate replacement](../results/R615-complete-trace-coordinates-and-the-inhomogeneous-material-comparison.md) gives a quantitative lower singular bound for the 355 columns with the first 16384 optical coordinates available. Here the retained optical head has the **same** orders as the physical head. This removes an intermediate frequency space from the formulation of a sufficient inverse test. It does not reduce the already proved elimination count.

## Reflections of the actual feet

Put $X=3\theta$, of period $2\pi$, with reflection $j(X)=-X$. The field is even in $X$, including the signed held field. In the characteristic velocities the common drift $-M/C$ is odd since $M$ is the mixed Hessian and $C$ the even angular coefficient. The square-root separation is even. The metric and the two true turn times are independent of $X$. Uniqueness along each actual material foot therefore gives $j f_+=f_- j, j f_-=f_+j$ between the respective root charts. This is reflection of the **pair** of feet.

At the [actual irrational lock](../results/R609-analytic-characteristic-labels-at-the-explicit-physical-rotation-lock.md), write $H_Nf_\pm=H_S\pm\pi\alpha$. The physical northern return $f_+ f_-^{-1}$ becomes translation by $2\pi\alpha$. Reflection conjugates this return to its inverse. Consequently, if $J_N=H_Nj H_N^{-1}$, the circle function $J_N(Z)+Z$ is invariant under translation by $2\pi\alpha$. Irrationality and continuity make it constant. Fix the origin at $c_N=H_N(0)$; then $J_N(c_N+z)=c_N-z$. The southern reversal follows from either foot identity, or the southern return, with $c_S=H_S(0)$. At either end $X(c_e+z)=H_e^{-1}(c_e+z)$ increases from 0 to $\pi$ for $0\le z\le\pi$, with the lifts fixed at 0. Thus the full physical reflection-even height space has its usual cosine basis about the corresponding optical center. A translation of that center is unitary on each frequency pair.

The R615 columns are $V_e f=d(D)b$ where
$$
 b(Z)=m_e(Z)f(X(Z)),\qquad
 m_e=(\psi'_e)^{1/6}\sqrt{q_e\beta/(wW)},\qquad \psi_e=\Phi_e\circ X,\quad \Phi'_e=Q_e/q_e .
$$
The curvature angle may be centered at $\Phi_e(0)$. Its density, $W$, and all the real factors in $m_e$ are positive and reflection-even at the turn. In particular $m_e$ is even about $c_e$. The Fourier multiplier $d(j)$ is positive including the mean and is equal for opposite signs. This proof never introduces an independent odd physical solution or omits a temporal foot.

## A positive finite pairing

Let $P_K$ be the head of the centered cosine basis and $E_K$ the material cosine orders $0,\ldots,K$. For each integer $K\ge0$, $P_K V_e:E_K\to P_K\ell^2$ has zero kernel. To see this, a nonzero real member of $E_K$ is $f(X)=p(\cos X)$ with $p$ a real polynomial of degree at most $K$. Its pullback by the increasing half-circle map has at most $K$ points of sign change $z_i\in(0,\pi)$. The real optical test
$$
 v(c_e+z)=\pm\prod_i(\cos z-\cos z_i)
$$
is in $P_K\ell^2$. Choose the sign so that $vb\ge0$. The product is strictly positive on an interval, and the parity gives $\langle v,b\rangle>0$. If $P_K V_e f=0$, commutation of $P_K$ with $d(D)$ and positivity of all the retained $d(j)$ give $P_Kb=0$, a contradiction. Empty products cover nonzero constants. The complexification follows by applying the real result to real and imaginary parts. Equality of dimensions gives surjectivity.

For $Q_K=I-P_K$, define
$$
 T_e(s,h)=V_e s+h,\qquad (s,h)\in E_K\oplus Q_K\ell^2 .
$$
The inverse is exact: take $s=(P_K V_e)^{-1}P_K y$, $h=Q_K(y-V_e s)$. Each finite added column is analytic, as in R615; this change and its inverse preserve the original maximal shooting domain. The norm of $T_e$ only requires its forward columns. R615 gives
$$
 \|b\|_2^2=\int \frac{\beta(-C)}{W^{3/2}}(\psi'_e)^{-2/3}|f(X)|^2\,\frac{dX}{2\pi}.
$$
Here $Q=w(-C)/\sqrt W$. At both original R607 turns, [R609 §3](../results/R609-analytic-characteristic-labels-at-the-explicit-physical-rotation-lock.md) gives $-C<7.62, W>.64$ using its full original boxes and the displayed coefficient differences. [R616](2026-12-08-e68bc6c3-R616-real-curvature-and-subcollar-prices.md) gives $\psi'_e>.8$, and R615 gives $\beta<3, d(j)<2$. Thus
$$
 \|T_e\|^2\le 1+\|V_e\|^2 <1+4\frac{3(7.62)(1.25)}{.512}<225 .
$$
This is also a bound after extending $T_e$ by the scalar identity. A nearly parallel choice of coordinate summands can make the inverse coordinate map expensive. Its norm does not occur in the following inverse recovery.

## What the physical and optical blocks must still prove

Apply this change **before** eliminating any physical directions. Let $A$ be the complete normalized R615 Wronskian form with its three control and observation slots. All cut, cap, mean, gauge and phase data remain in $A$; any external left conversion used by a raw-frequency comparison must retain its original normalization. With $K=354$, define $\mathcal B=T_N^* A T_S$ using the extended maps. Its high block is the original compression $Q_K A Q_K$. Its low block is on 355 material heights and three scalar variables, with the true full propagation. If the high block $H$ has an inverse, the remaining low equation is precisely
$$
 \mathcal B_{ll}-\mathcal B_{lh} H^{-1}\mathcal B_{hl}
$$
on 358 variables. Here the high and low refer to different angular coordinates. The two direct endpoint overlaps must be retained. Let $t_e$ turn an optical slow height back into its physical height by applying $d(D)^{-1}$, dividing by $m_e$, and using $Z=H_e(X)$. Denote the physical low-height read, padded with the three scalar slots, by $\Pi_e$. On high data the three padded entries are zero. Put
$
 O_e=\Pi_e t_e Q_K .
$
This is a finite-row operator on smooth data. In particular its adjoint on the material-height slots is the high projection of $d(D)^{-1}\{X'(Z)m_e(Z)^{-1}u(X(Z))\}$, with the normalized measures $dX/(2\pi)$ and $dZ/(2\pi)$. Its finite test columns are analytic before the polynomial weight and hence square summable.

Take legitimate lower test and trial fields $\bar Y,\bar X$ with actual launch matrices $C_Y^*,C_X$ as in the [complete meridian residual identity (8)](2026-12-10-e68bc6c3-R634-the-actual-material-trace-correction-in-the-finite-weak-row.md). Use its original residuals $r_Y,r_X$ and open evolution $G_S^0$. Let $X_>,Y_>$ denote the true forward and reverse fields launched with high optical heights and zero scalar slots. Green's identity, using the zero launch of the difference between each lower trial and its true shot, gives
$
 C_Y\mathcal B_{lh}=O_S+r_Y^*X_>,\qquad
 \mathcal B_{hl}C_X=O_N^*+Y_>^*r_X .
$
Indeed the reference endpoint load in each residual acts on the physical low projection of the optical high launch. That term vanishes for an orthogonal **physical** high launch and can be nonzero here. Thus the exact combined 358-square matrix is
$
 C_Y S_l C_X=\bar Y^*\mathcal L\bar X-r_Y^*G_S^0r_X
 -(O_S+r_Y^*X_>)H^{-1}(O_N^*+Y_>^*r_X).
$
All three parameter and observation rows use their original units. The formula can first be tested on smooth high data and applied in the graph domain when the displayed arms and high inverse have the needed bounds. A certified inverse for this *single* product proves invertibility of all three square factors by finite-dimensional rank, and gives $S_l^{-1}=C_X(C_Y S_l C_X)^{-1}C_Y$. No separate positive lower bound for the least singular values of $C_X$ and $C_Y$ is necessary for this implication. The currently certified 357 nodal comparison measures different loads. If this complete high and low problem is inverted, then
$$
 A^{-1}=T_S\mathcal B^{-1}T_N^*,\qquad \|A^{-1}\|<225\|\mathcal B^{-1}\|
$$
in the ambient weak trace norm. No inverse for an odd physical mode is used. The actual high inverse, the three-control low Schur with its cross returns, and the uniform strong-neighborhood argument remain open. The independent [six-direction exterior](../results/R634-six-physical-waves-inside-the-complete-exterior.md) continues to leave 33296 until one of the full tests is met.
