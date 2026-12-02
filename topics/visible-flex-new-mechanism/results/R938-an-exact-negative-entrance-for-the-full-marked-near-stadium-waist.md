# An exact finite static shoulder for the marked near-stadium and a material that starts with negative curvature

Fix the [actual near-stadium waist](R938-one-near-stadium-carrier-with-five-phase-marks-and-a-static-rotational-cap-equation.md), parametrized by true $2\pi$-periodic arclength $u$. Its curvature is the actual smooth $\pi$-periodic positive function $\kappa(u)$, with $\min\kappa=10^{-4}$ and $\max\kappa<2.78$. The two long open circular arcs have their prescribed constant curvature. No angular Fourier truncation or deformation of this waist is made.

For **every prescribed finite physical shoulder length $T>0$**, and all sufficiently small $c>0$, the single metric
\[
     g_c=dt^2+p(t)^2du^2,\qquad p(t)=1+ct^4,\qquad 0\le t\le T
\]
has a periodic $C^2$ isometric embedding matching the actual straight vertical waist cylinder in position, frame and second form at $t=0$. Its Gaussian curvature is strictly negative at every $t>0$. The developed shoulders approach the actual vertical generalized cylinder in $C^2$ on the entire fixed interval as $c\downarrow0$. In particular their principal curvatures have absolute value less than $3$ for all sufficiently small $c$. Corresponding two-dimensional portions of the long waist arcs extend as actual rigid circular sectors, with the same two physical axes. The metric is frozen once $c$ is chosen. This is a different material from the previously specified positively bending entrance.

The statement concerns the whole true oval and full nonlinear isometry on one shoulder. An outer closure giving an embedded entire surface with the required initial diameter and normal tube remains necessary. The estimates below do not transfer the independently known comparison carrier's reach to this new material.

## Eliminate the Gauss determinant before taking the degenerate inlet

Use the orthonormal frame ordered circumferentially and meridionally, and let $l,m,n$ be the signed entries of $II$. Put
\[
 q=\sqrt{p''/p},\qquad h=p',\qquad
 \tau=\int_0^t q(s)\,ds=\sqrt3\,\operatorname{arsinh}(\sqrt c\,t^2),
 \qquad L=pl,\quad U=m/q .
\]
For $t>0$, $K=-q^2$. Taking $n=pq^2(U^2-1)/L$ gives Gauss exactly. The two Codazzi equations $(pl)_t=m_u+p'n$, $(p^2m)_t=pn_u$ become
\[
 \begin{split}
 L_\tau&=U_u+B_c(\tau)(U^2-1)/L,\\
 U_\tau&=\partial_u[(U^2-1)/L]-A(\tau)U .
 \end{split}
\]
In fact $B_c=phq$ and $A=\partial_\tau\log(p^2q)$. In the variable $x=\tau/\sqrt3$,
\[
 p=\cosh^2x,\quad
 q=2\sqrt3\,c^{1/4}\sqrt{\sinh x}/\cosh x,\quad
 B_c=8\sqrt3\,\sqrt c\,\sinh^2x\cosh x,\quad
 A=(3\tanh x+\tfrac12\coth x)/\sqrt3 .
\]
Thus $A>0$, $A=(2\tau)^{-1}+O(\tau)$, and $\sup_{0<\tau\le1}\tau A<\infty$. On this interval $|B_c|\le C\tau^2$ uniformly for $0<c\le1$. The data at the singular inlet are $L(0,u)=\kappa(u)$ and $U(0,u)=0$.

## Uniform periodic existence at the inlet

Here is an energy proof avoiding an elliptic Cauchy assumption. Fix $m=4$, use periodic $H^j$ norms in $u$ and denote $z=(L,U)$. The coefficient matrix of $z_u$ on the right and its symmetrizer are
\[
 {\cal A}=\begin{pmatrix}0&1\\(1-U^2)/L^2&2U/L\end{pmatrix},
 \qquad S=\operatorname{diag}((1-U^2)/L^2,1).
\]
For $L>0$, $|U|<1$, $S$ is positive and $S{\cal A}$ is symmetric. Start at $\tau=d>0$ with $(\kappa,0)$. On intervals bounded away from zero, the ordinary local existence and continuation theorem for one-dimensional quasilinear symmetric hyperbolic systems gives a periodic $H^4$ solution. Its continuation on such an interval needs a finite $H^4$ norm and a positive distance from the boundary of the admissible state range. All bounds used to continue down to a common inlet interval are given next.

Use a bootstrap range $L\in[\min\kappa/2,2\max\kappa]$, $|U|\le1/2$. Here $s_-I\le S\le s_+I$ for fixed $s_\pm>0$. Let
\[
 E=\sum_{j=0}^4\int(\partial_u^j z)^TS(\partial_u^jz)\,du
\]
and take a fixed bootstrap ceiling $E_*>2(E(\kappa,0)+1)$. These bounds control $\|z\|_{H^4}$ by a constant $M$ independent of $d,c$. On this energy ball the spatial composition $(U^2-1)/L$ is bounded in $H^4$ by a constant depending only on $M$ and the lower bound for $L$; expand derivatives and use $H^1(S^1)\subset L^\infty$.

Use the second equation at fixed $u$ with its integrating factor $p^2q$. Since $A>0$, its kernel $\exp(-\int_s^\tau A)$ is at most one. The kernel has no $u$ dependence. Consequently
\[
  \|U(\tau)\|_{H^3}
   \le \int_d^\tau\|\partial_u[(U^2-1)/L]\|_{H^3}\,ds
   \le C_M(\tau-d).
\]
In particular $A U$ stays bounded in $H^3$ uniformly down to the singular end. The equations now bound $z_\tau$ in $H^3$, hence $S_\tau$ in $L^\infty$, by constants independent of $d,c$. Also $L-\kappa=O(\tau^2)$ in $H^2$ by the first equation, and $U=O(\tau)$ in $H^3$.

Differentiate $E$ using the displayed system. Periodicity and symmetry integrate the top spatial term into a derivative of $S{\cal A}$. The other spatial terms are $[\partial_u^j,{\cal A}]z_u$ and derivatives of $B_c (U^2-1)/L$. They have bounded $L^2$ norms for $j\le4$ on the bootstrap ball: in the commutator each product contains at most one fourth spatial derivative, multiplied by bounded lower derivatives; the same product rule applies to the smooth coefficients on the fixed state range. The $S_\tau$ term is already bounded. The entire singular contribution from the second equation is exactly
\[
           -2A(\tau)\sum_{j=0}^4\|\partial_u^j U\|_2^2\le0,
\]
since $S_{22}=1$ and $A$ is independent of $u$. Thus $E'\le C_*$ with $C_*$ independent of $c\in(0,1]$ and $0<d\le\tau\le1$ in the bootstrap range. Taking $\tau_0>0$ sufficiently small makes $C_*\tau_0<E_*-E(\kappa,0)$ and keeps the $L^\infty$ changes strictly inside both pointwise ranges by the above $H^2,H^3$ bounds. Continuation gives the common interval $[d,\tau_0]$ for $d<\tau_0$. All constants depend only on the fixed smooth waist and the stated ranges, even if its transition derivatives are large.

Extend each solution as $(\kappa,0)$ before $d$. The $L^\infty_\tau H^4$ and Lipschitz-in-$\tau$ $H^3$ bounds and compact spatial embedding give a subsequence converging in $C([0,\tau_0];H^3)$. On every interval bounded away from zero the integral equations pass to the limit; their right sides are continuous in $H^2$, so the equations hold there classically. The bounds $U=O(\tau)$ in $H^3$ and $L-\kappa=O(\tau^2)$ in $H^2$ persist. Taking differences of two solutions in this bounded class gives uniqueness: use the $L^2$ energy with one solution's $S$, bound $({\cal A}(z)-{\cal A}(\tilde z))\tilde z_u$ by a constant times the difference, and keep the same nonpositive $-2A\|U-\tilde U\|_2^2$. Integration from any $d>0$, then $d\downarrow0$, yields zero difference for equal continuous initial data. The even/odd symmetry of $L,U$ in $u$ and the half period also follow from the equations and the chosen data. This proof provides positive time for the actual full smooth data, without a lower bound on its width that would be uniform over arbitrary sharper waists.

## An actual finite physical collar and its rigid sectors

Choose $c>0$ with $\sqrt3\operatorname{arsinh}(\sqrt c\,T^2)<\tau_0$. The pullback of the just constructed solution gives the genuine $II$ on the entire physical interval. As $t\downarrow0$, $L\to\kappa$, $m=qU=O(ct^3)$ and $n=O(ct^2)$ for $0<c\le1$ on bounded physical time intervals with $\tau\le\tau_0$. Also $L-\kappa=O(ct^4)$ and $l-\kappa=O(ct^4)$. Codazzi holds weakly through the waist after attaching its actual cylinder: all second-form traces agree, and $p,p',p''$ match $1,0,0$. The coefficients of the Euclidean Gauss–Weingarten equations are locally Lipschitz, including in $t$ up to the seam. For instance $U_\tau,L_\tau$ are bounded in $H^2$ and $\tau_t=q=O(\sqrt c\,t)$, while $q(t)$ has a bounded one-sided derivative.

Flatness and zero torsion give a $C^2$ spatial development. On the annulus the Euclidean frame and position monodromy both equal the identity on the true waist, since its arclength curve and its full frame are periodic. The flat connection including its solder columns transports that monodromy by conjugation to each other circle. This produces one periodic position, rather than separate curves with undetermined end constants. Alternatively integrate the meridional frame and position from every waist label and use Codazzi and Gauss to propagate the angular equations. With fixed $T$, the meridional frame derivatives have size at most $C_Tc$, and the full first and second derivative equations converge uniformly to those of the original product cylinder as $c\downarrow0$. Hence the positions converge in $C^2$ after locking the waist frame. The product cylinder on this compact annulus is an embedding. Embeddings of a compact manifold with boundary are open in the $C^1$ topology (local coordinate injectivity on a common scale, followed by separation for the complementary compact set of pairs). This yields the claimed embedding and the principal curvature margin on the full collar. Reflection supplies the corresponding lower collar if desired. The objects here have open outer rims.

The two real characteristic speeds in $\tau$ are $(U\pm1)/L$ up to sign for the direction of propagation. In the chosen bootstrap range their magnitudes are at most $3/\min\kappa$. On a subarc at arclength distance $d_0>0$ from the endpoints of a true constant-$\kappa_*$ waist arc, the solution therefore agrees with the $u$-independent solution while $3\tau/\min\kappa<d_0$ and $\tau$ is small. One way to justify this at the singular inlet is to apply the ordinary symmetric hyperbolic domain-of-dependence estimate to the regularized problems starting at $d$, using the same bound on speeds. Their constant-data solutions converge to the unique constant-data inlet solution by the energy argument. On that sector $U=0$ and differentiating $L^2$ in physical arclength gives $(L^2)'=-2hh'$. Therefore
\[
        L=\sqrt{\kappa_*^2-(p')^2},\qquad m=0,\qquad
        n=-p q^2/L .
\]
Choose $c$ smaller if necessary for $|p'|<\kappa_*$ and the characteristic inequality on the entire chosen subarc times $[0,T]$. In the local waist circle's own vertical coordinate system the position has radial coordinate $p/\kappa_*$, polar angle $\kappa_*u+\text{constant}$, and vertical speed $\sqrt{1-(p'/\kappa_*)^2}$. It agrees with the entire true waist and its frame there. Longitude shifts with both labels inside the sector are therefore actual ambient rotations around its original vertical axis. The two disjoint near-stadium arcs have distinct axes. The localized marked patches already available on the belt can thus also be extended into a genuinely curved shoulder.

This solves a nonlinear finite-width piece on an explicitly different initial material. Closing the far rim with matching position, frame, metric and curvature, and meeting the actual whole-surface reach and diameter requirements after marking, remain separate problems. In particular none of the above is an elliptic Cauchy continuation across the first positive bend of the other fixed material.
