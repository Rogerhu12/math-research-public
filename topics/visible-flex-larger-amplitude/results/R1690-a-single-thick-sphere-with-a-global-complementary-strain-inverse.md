# R1690. A single thick two-mode sphere with a polynomial inverse in every complementary angular sector

**Status: proved.** There is a rotational sphere arbitrarily close to the protected smooth-core, constant-polar-tail mother of [R1678](R1678-a-thick-high-mode-sphere-and-a-macroscopic-four-frequency-motion.md), with the order-two kernel and an arbitrarily high order-$m$ kernel, $m=2\bmod4$. Both may be taken even in the meridian. On this *single fixed sphere*, all other separated meridional operators, in both meridional parities, have a polynomial inverse. A rational choice of the optical length improves its high-frequency norm to $O(\log j/j)$ and gives a global Cartesian inverse with $1+\delta$ Sobolev derivatives of loss for any $\delta>0$. In fact one can impose every exponent $P>4$ simultaneously, with a positive constant depending on the chosen sphere and $P$. The four real angular range conditions give the entire obstruction to the linearized three Cartesian Gram equations. On their complement every smooth symmetric tensor on the entire sphere has a smooth globally defined Cartesian preimage, with a fixed finite derivative loss. The ambient rigid freedoms are fixed by the particular inverse below.

The macroscopic movie and four residual angular orders of R1678 can be retained on this smooth-tail reference. Choose the original geometric image gap before changing its polar tail, as detailed below. This result gives a linear inverse at the rotational reference. A nonlinear inverse along all the nonrotational states of a finite exact branch is still needed.

## The positive well and its exteriors

Keep $B=.5704$, $L=.2415$ and $r=1/G$, $u=G'/G$, $z'=Lr^2$ in the meridional variable $x$. Thus $G''+QG=0$ and $Q=P'/2-P^2$ initially, where $P$ is the literal degree-eleven polynomial in $\tanh x$ specified in [R1600](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md). In this paragraph only, denote $y=\sinh^2 x$. The original profile is
$$
 P=B\,y^{3/2}(1+y)^{-11/2}A(y),\qquad
 A(y)=1.4375+2.184y+3.012y^2+2.26y^3+y^4 .
$$
The sign of $Q$ for $x>0$ equals that of
$$
 (1+y)^5\{(3-8y)A+2y(1+y)A'\}-2By^2 A^2 .
$$
The coefficients in braces, in increasing order, are $(4.3125,-.58,7.98,8.292,6.48)$. Substitution gives positive coefficients of powers zero through nine and coefficient $-2B$ of degree ten. These are finite rational operations on the displayed terminating decimals. The signs at zero and infinity and Descartes' rule show that there is one positive zero, counted with multiplicity. Thus $Q$ is positive on one open interval $(0,b)$, has a quadratic zero with positive leading coefficient at the waist, and a simple zero at $b$. Beyond $b$ it is negative and approaches $-B^2$. The eventual constant tail below makes the polar charts smooth.

First use the eigenvalue-locking step of R1678 on an interval strictly inside the well and choose its actual nonzero small second amplitude. At this stage the two material films being compared already have a strictly positive unlabelled Hausdorff gap modulo Euclidean motions at the specified times. The full physical margins $D_0<3.28$, $\operatorname{reach}>.1D_0$ and $.664>.2D_0$ are strict. Reserve closer-to-waist, unaltered analytic subintervals for the corrections to follow. Both selected radial functions are even and have waist value one. The high order $m=2\bmod4$ may exceed any prescribed bound.

Now cut $P$ smoothly to $B$ on $[X,X+1]$ and thereafter, for sufficiently large $X$. The difference of the potentials tends to zero in every fixed uniform derivative norm and is supported beyond $X$. Their exterior tails still have $Q<0$. Restore both previous eigenvalues exactly by two arbitrarily small independent compact potential controls on a reserved unaltered interval, using the eigenvalue derivative independence below. This argument allows arbitrary small bounded-potential parameters in the ordinary implicit function theorem with the two scalar unknown controls. The order-two mode remains the positive ground state. The restored radial functions are normalized at the waist. All subsequent parameters may be arbitrarily small.

For clarity, this limiting operation preserves the physical spatial topology, including the poles. Outside a fixed large meridian the original and cutoff potential have $Q+B^2=O(e^{-2x})$ with the same bounds on two differentiated remainders. For each of the fixed frequencies $j=2,m$, the decaying solution normalized at infinity is $e^{-jBx}(1+O_j(e^{-2x}))$, with the same bound on the first two derivatives of its parenthetical factor. This follows by the Volterra equation for that factor, integrating the bounded kernel $(1-e^{-2jB(y-x)})/(2jB)$ against $j^2(Q(y)+B^2)$ on $[x,\infty)$. The normalized waist and the matching coefficient at a fixed interior point depend continuously under the changes above. For $G$, variation of constants in $e^{Bx},e^{-Bx}$ gives $G=c e^{Bx}+d e^{-Bx}+O(e^{(B-2)x})$ with differentiated remainders uniform and continuously varying leading coefficients. The convergence of the second exterior coefficient uses $2B<2$. Thus in the common polar coordinate $t=e^{-Bx}$ the Cartesian maps and their first two spatial derivatives converge: for $r=1/G$ its remainder after the two displayed fundamental modes is $O(t^{1+2/B})$, and the $h_j$ remainders are $O_j(t^{j+2/B})$, with differentiated orders. Integrating $z'=Lr^2$ gives the same claim for the axial height. The limiting estimates follow on compact subintervals by ODE continuity and on small polar disks by these uniform higher orders. The volume/mean-mode algebra and the two waist marks are unchanged by the normalized modal equations. A small enough perturbation preserves the positive image gap and the strict geometric margins by continuity and two-sided tubular stability. Thus the new smooth poles need no geometric singular mark of their own. The later spectral selection does not send the chosen physical amplitudes to zero.

For $j\ge1$ denote by $L_j=-\partial_x^2-j^2Q$ on $(0,\infty)$ the Neumann or Dirichlet self-adjoint operator at zero. Its essential spectrum begins at $j^2B^2$. A second meridional parity at the same $j$ cannot have eigenvalue zero when the first does, by uniqueness of the decaying solution at infinity.

## A common parameter transverse to all the high spectra

Let $J$ lie strictly inside the unaltered analytic well, connected to the waist through the original core. Use even extensions of smooth functions supported on a fixed compact subinterval of $J$ with nonempty interior. The derivative of a simple eigenvalue at zero in direction $\chi$ is $-j^2\int h_j^2\chi/\int h_j^2$. The two selected densities are independent there. On the space annihilating both, the functional $\int\chi/\sqrt Q$ is nonzero by the divergence of $1/\sqrt Q$ toward the waist and analytic continuation. Any additional accidental zero also has a nonzero eigenvalue derivative functional on this space. Indeed the finite Vandermonde argument of R1678, using the coefficients of $x^{4n}$ for Neumann data and $x^{4n+2}$ for Dirichlet data, gives independence of any such finite list of densities. Every comparison here is on the unaltered interval.

Choose one $\chi$ satisfying the two linear equalities, with nonzero action derivative, and transverse to every additional accidental zero at the chosen reference. This last countable choice follows from Baire on the closed linear subspace of smooth functions supported on the fixed compact interval, with its usual complete smooth topology. Each forbidden kernel is a closed proper hyperplane. Use two further fixed test functions spanning the selected eigenvalue derivatives. The ordinary two-variable implicit function theorem gives
$$
 Q_s=Q+s\chi+d_1(s)\chi_1+d_2(s)\chi_2,\qquad
 d_i(0)=d'_i(0)=0 ,
$$
keeping the two original eigenvalues exactly zero. The controls are real analytic in real $s$: the bounded-potential operator perturbations are analytic, and the isolated simple eigenvalues have analytic local Riesz projections. Choose a compact nonempty parameter interval $I$ about zero where all support and well margins hold and $\int (\partial_sQ_s)/\sqrt{Q_s}$ is bounded away from zero with fixed sign.

For each unselected fixed $j$ and parity, the zero-energy characteristic function is real analytic on $I$. For example propagate its fixed regular initial data to the common constant tail and take the Wronskian with its decaying exponential. It is nonzero at $s=0$ or its derivative there is nonzero by the preceding choice. In the latter case nonzero eigenvalue derivative gives a simple zero of the characteristic function because a one-dimensional separated bound state is simple. Consequently an exceptional exact zero at any unselected frequency occurs only on a null subset of $I$.

## Uniform size and speed of a high near-zero eigenvalue

Use constants independent of $j$, $s\in I$, the eigenvalue index, and the parity. Take a real normalized eigenfunction $v$ with eigenvalue $|E|\le1$. All controls are supported inside a single fixed compact interval strictly inside the well on which $Q_s$ is uniformly positive. On that interval choose a fixed interior point and a local oscillation scale $a>0$. The elementary Liouville change $\theta=\int\sqrt{Q_s}$, $w=Q_s^{1/4}v$, gives $w_{\theta\theta}+j^2w=V_{s,E}w$ with uniformly bounded real $V_{s,E}$. Take $a^2=w(\theta_0)^2+j^{-2}w'(\theta_0)^2$. The sine integral formula and Gronwall give
$$
 w=a\cos(j\theta+\phi)+O(a/j),\qquad
 w'/j=-a\sin(j\theta+\phi)+O(a/j)
$$
uniformly there, after an unimportant change of phase. Thus
$$
 \int (\partial_sQ_s)v^2 dx
   ={a^2\over2}\int { \partial_sQ_s \over\sqrt{Q_s}}dx+O(a^2/j).
$$
The oscillatory integral has this uniform error by one integration in $\theta$ on the compact interior support. No asymptotic phase assertion at a turning point is used.

There is a polynomial lower bound on $a$ for the normalized state. In the entire positive part put $W=v'^2+(1+j^2Q_s)v^2$. The equation gives
$$
 |W'| \le \left(2+{j^2|Q'_s|\over 1+j^2Q_s}\right)W .
$$
From the fixed interior point to any point of the closed well at most one of the two end neighborhoods must be crossed. In either end neighborhood $Q_s$ is the original monotone profile, and the integral of the fractional term is at most $\log(1+Cj^2)$. On the remaining compact middle $Q_s$ is bounded below and its derivative is bounded, uniformly. The fixed interior point has $W\le Cj^2a^2$. It follows that $W\le Cj^4a^2$ on the entire closed well including both ends. From its outer end to the first point $x_1$ at which $Q_s=-2/j^2$, the equation has bounded coefficients on a uniformly bounded short interval. The same upper bound applies to $v^2+v'^2$ there. Beyond $x_1$, for sufficiently large $j$ we have $-j^2Q_s-E\ge1$ by the simple outer turning point, strict negativity away from that point, and the fixed constant far tail. The decaying solution has one sign in this interval, since a further zero would contradict the positive Dirichlet energy identity there. Comparison with $|v(x_1)|\exp[-(x-x_1)]$ bounds its absolute value. Integrating on all three pieces gives $1=\|v\|_2^2\le Cj^4a^2$.

In particular, every eigenvalue in $[-1,1]$ at a sufficiently large $j$ has derivative of the same sign with respect to $s$, and
$$
 |E'(s)|=j^2\left|\int(\partial_sQ_s)v^2\right|\ \ge c j^{-2}.
$$
Both parities obey the same bound. There are at most $Cj$ indices that can enter this window: Neumann cut at the beginning of the constant tail and bound the potential below by $-Cj^2$ on the remaining finite interval. For each index the preimage of a smaller window $[-\delta,\delta]$ has length at most $C\delta j^2$. Indeed its derivative has fixed nonzero sign whenever it lies in the full window, so it cannot cross the smaller interval twice. The variational eigenvalue continued at the fixed essential threshold is continuous, and the window is strictly below that threshold.

For any $P>4$ the sum over $j$ of the lengths of the exceptional sets for $\delta=j^{-P}$ is bounded by $C\sum j^{3-P}<\infty$. For almost every $s$, only finitely many frequencies violate that bound. Remove the null set of additional exact zeros and absorb these finitely many distances into a positive reference-dependent constant. Intersect the full-measure sets obtained for $P=4+1/n$, $n=1,2,\ldots$. On the resulting single physical input, for each $P>4$,
$$
 \operatorname{dist}(0,\sigma(L_j))\ge c_{s,P}(1+j)^{-P}
$$
in every unselected sector. At the two selected sectors this holds for the restriction perpendicular to the exact bound state after reducing $c_{s,P}$ if needed. Arbitrarily small neighborhoods of the original two-mode choice contain such an $s$.

## All three material rows, including arbitrary data at both poles

Prescribe a smooth real symmetric two-tensor $T$ as the desired first derivative of the induced metric. Before separation remove its data near the two poles by a bounded linear construction. A small real polar disk is a smooth graph $X=(y_1,y_2,f(y))$ with strictly definite Hessian, uniformly on a slightly larger disk. Indeed on the constant tail $G=c/t+d t$, $r=t/(c+d t^2)$, and integration of $z'=Lr^2$ gives $|z-z_{\rm pole}|=(L/(2B))r^2+O(r^4)$ with smooth rotational coefficients. Put $U=V_{\rm horizontal}+V_3\nabla f$ in these planar coordinates. The linear metric equations become
$$
 \operatorname{sym} DU=T/2+V_3D^2 f .
$$
With $\operatorname{inc}S=\partial_{22}S_{11}+\partial_{11}S_{22}-2\partial_{12}S_{12}$, solve
$$
 \operatorname{cof}(D^2 f):D^2V_3=-\operatorname{inc}(T/2)
$$
with zero Dirichlet boundary values on the larger disk. The operator is uniformly elliptic after a choice of sign, with smooth coefficients and no zeroth-order term. The formula follows by differentiating the Hessian twice in $\operatorname{inc}(V_3D^2 f)$, where the terms involving derivatives of $D^2f$ cancel. The right hand side of the symmetric-gradient equation then has zero incompatibility. To see sufficiency, write $\partial_1U_2=S_{12}+\omega$, $\partial_2U_1=S_{12}-\omega$, and $\partial_iU_i=S_{ii}$. The equations $\partial_1\omega=\partial_1S_{12}-\partial_2 S_{11}$ and $\partial_2\omega=\partial_1 S_{22}-\partial_2 S_{12}$ are compatible by $\operatorname{inc}S=0$. Fix the additive constant and integrate the two gradients on the simply connected disk. This recovers $U$, hence $V$, linearly. Fix the two remaining translations. Cut these fields off separately inside the two graph disks. The residual tensor is now supported on a fixed compact meridional cylinder. Elliptic estimates for the disk and the elementary integrations just given bound any prescribed order by the corresponding input Sobolev norm up to a fixed finite loss. Equivalently one may use Korn's inequality for the compatible planar symmetric-gradient inverse with its three rigid freedoms removed. All cap choices are fixed once for this reference.

Write one nonzero angular coefficient of the residual in the real moving cylindrical frame as
$$
 V=e^{ijq}(rh\,e_r+v\,e_q+d\,e_z),\qquad
 (T_{xx},T_{xq},T_{qq})=e^{ijq}(e,f,\ell).
$$
The transverse and mixed rows give, respectively,
$$
 v={\ell/(2r)-rh\over ij},\qquad
 Ld=u h-h'/j^2+{(\ell/r^2)'\over 2j^2}-{if\over jr^2}.
$$
The longitudinal row is the one entire forced equation
$$
 L_j h={j^2e\over 2r^2}-{(\ell/r^2)''\over2}+ij(f/r^2)'=F_j .
$$
Here the forcing $F_j$ has genuine compact support. For example the longitudinal derivation uses $r'=-ur$, $z'=Lr^2$ and $u'+u^2=-Q$, with cancellation of the $u h'$ term. Extend $Q$ evenly on the full line and split $F_j$ into its two meridional parities. In an unselected sector apply the self-adjoint inverse on $L^2$. In a selected sector the necessary and sufficient condition is $\int h_j^{\rm null} F_j\,dx=0$ in the selected parity. When this holds choose the orthogonal inverse there. Necessity follows by integration by parts with the decaying null mode. For any prospective smooth Cartesian solution on the homogeneous polar tails with $j\ge2$, regularity excludes the growing solution $e^{jB|x|}$ for $h$ because $rh$ then diverges at the pole. Conversely the decaying solution gives a smooth polar field. In $t=e^{-B|x|}$ it is a constant times $t^j$. The functions $r e_r,r e_q$ are smooth linear Cartesian coordinate functions divided by $c+d t^2$, and $u$ is a smooth function of $t^2$ on each end. The phase factor times $t^j$ in either of the complex angular signs is a homogeneous harmonic polynomial in that polar chart. Thus the reconstructed field extends over both actual poles.

For $j=1$ a decaying zero state on the full line is impossible. The general zero solution is $G(C_1+C_2\int_0^xG^{-2})$. The two limits of the integral are distinct, and $G$ grows at both ends. The particular decaying inverse in the preceding formula gives a regular field. Nondecaying order-one rigid fields do not affect the range. At $j=0$ put the radial component $a=\ell/(2r)$, integrate $(v/r)'=f/r^2$, and integrate $2z'd'=e-2r'a'$. The right sides after division are compactly supported. On the ends one obtains bounded multiples of $r e_q$ and vertical translations, smooth at each pole. The constants of integration may be fixed at $x=0$. Taking conjugate angular modes gives real physical solutions for real input.

This gives four real range functionals, the real and imaginary parts of the selected even-parity pairings at $j=2,m$, computed after the polar subtraction. They are independent: a compactly supported longitudinal source of the corresponding angular cosine or sine, with radial factor $r^2\xi h_j^{\rm null}$ and nonnegative even compact $\xi$ meeting the state's nonzero set, pairs nontrivially only in its own row. The functionals do not depend on the cap subtraction as obstructions, since the difference of two subtractions is the strain of a smooth field. They need not be removed on other inputs by a frequency truncation.

Here is a fixed derivative-loss estimate, to make the meaning of the full smooth inverse precise. Choose $P=5$. On the full meridional line use the norm
$$
 \|w\|_{a,j}=\sum_{b=0}^a(1+j)^{a-b}\|\partial_x^b w\|_2 .
$$
The spectral gap gives $\|h\|_2\le C(1+j)^5\|F_j\|_2$. The energy identity gives $\|h'\|_2\le C(1+j)^6\|F_j\|_2$. Induction by $h''=-j^2Qh-F_j$ and bounded derivatives of $Q$ yields $\|h\|_{a,j}\le C_a(1+j)^5\|F_j\|_{a,j}$. On the compact cylinder $\|F_j\|_{a,j}\le C_a\|T_j\|_{a+2,j}$. The reconstruction formulas use at most one more derivative. Summing squares in angular frequency gives interior Sobolev bounds with a fixed loss of at most eight derivatives on the compactly supported tensor. On a fixed constant tail beginning at $X_0$ the homogeneous field coefficient is bounded in $C^a$, in actual Cartesian polar coordinates, by $C_a(1+j)^a|h(X_0)|$, with $\lvert h(X_0)\rvert\le C(1+j)^6\|F_j\|_2$ by the one-dimensional trace bound. Cauchy-Schwarz with the summable weights $(1+j)^{-2}$ then controls the full spatial $C^a$ sum on the cap by a fixed loss. On the compact cylinder one may use two extra derivatives for Sobolev embedding. Finally the cut-off cap construction costs at most two more derivatives on the original tensor by the Dirichlet estimate, the planar symmetric-gradient estimate and differentiating the fixed cutoff. In particular a nonoptimized global estimate for every nonnegative integer $a$ is
$$
 \|V\|_{C^a(S^2)}\le C_a\|T\|_{H^{a+12}(S^2)}
$$
on the four-condition range. Ordinary compact smooth atlas norms on this particular physical sphere are understood. The constants are not numerical uniform bounds as $m$ or the mother varies.

## Fixing the optical length improves the inverse to $O(\log j/j)$

A different choice on the same small control manifold gives a stronger simultaneous estimate. Choose the optical length $S=\int_0^b\sqrt Q\,dx$ equal to $\pi p_0/q_0$ with odd denominator $q_0$. These rationals are dense, and the two-eigenvalue-preserving curve above has nonzero optical derivative. Reserve another disjoint open test interval nearer the waist than all previous changes. Hold the two eigenvalues and $S$ fixed from now on by three controls there. The three derivatives are independent by the two analytic densities and the divergent $1/\sqrt Q$. The optical functional is real analytic in these parameters since all changes are strictly inside the positive well. For each additional accidental zero its density is independent of all three: first remove the divergent term, then use the same finite Vandermonde calculation. One may therefore repeat the Baire choice of a fourth direction in the common tangent, and the analytic one-parameter corrections with three constraints. Avoid the countable zero sets. This yields an actual nearby reference with the prescribed rational $S$ and only its two selected angular sectors at zero. In particular this argument does not infer that any previously selected full-measure subset of optical lengths must contain a rational.

We verify that on this reference, for all sufficiently large $j$ in *both* parities,
$$
 \operatorname{dist}(0,\sigma(L_j))\ge {c j\over \log(2+j)} .
$$
Write $Q(x)=a x^2+O(x^4)$ at the waist with $a>0$, and $Q(x)=-d(x-b)+O((x-b)^2)$ at the outer turn with $d>0$. Suppose a decaying state has $|E|\le\varepsilon j/\log(2+j)$ for a small fixed $\varepsilon$. The following elementary turning-phase comparison is uniform in this window as $j$ tends to infinity. Angles of a nonzero real two-vector are understood modulo $\pi$.

At the waist use $v_0=j^{1/2}a^{1/4}x$. On any fixed compact interval of $v_0$, after normalizing the allowed initial value or first derivative, the equation converges to $Y''+v_0^2Y=0$. Indeed $E/j$ tends to zero and the Taylor error tends to zero uniformly there. The two regular solutions are constant multiples of $\sqrt{v_0}J_{-1/4}(v_0^2/2)$ and $\sqrt{v_0}J_{1/4}(v_0^2/2)$ for Neumann and Dirichlet data, respectively. At a large fixed $v_0=M$ they have WKB cosine phase $M^2/2-\alpha$, where $\alpha=\pi/8$ for Neumann and $3\pi/8$ for Dirichlet, with angular error $O(M^{-2})$ for the position and scaled derivative pair. Here and below choose the large fixed cutoff first, then let $j$ grow. At $x_0=M j^{-1/2}a^{-1/4}$, $j\int_0^{x_0}\sqrt Q=M^2/2+o(1)$.

At the outer turn use $v_1=j^{2/3}d^{1/3}(x-b)$. Normalize the solution and its $v_1$ derivative at $v_1=0$ to Euclidean norm one. On each compact $v_1$ interval any subsequential limit solves $Y''-v_1Y=0$. The energy shift is $O(j^{-1/3}/\log j)$ in this equation. For each fixed $v_1>0$ the exterior from that point onward has $-j^2Q-E>0$ when $j$ is sufficiently large. The decaying solution can be taken positive and decreasing throughout this exterior, by the positive Dirichlet energy identity and convexity of a positive decaying solution. Its normalized limiting solution is therefore nonnegative and nonincreasing on the whole positive $v_1$ half-line, and is nonzero by the normalization. This selects a positive multiple of $\operatorname{Ai}(v_1)$. Uniqueness of the normalized limit justifies the uniform convergence in the energy window on each fixed compact rescaled interval. At $v_1=-M$, the interior Airy solution has phase
$$
 \sin\!\left(j\int_x^b\sqrt Q+\pi/4\right)
  =\cos\!\left(j\int_0^x\sqrt Q-jS+\pi/4\right)
$$
in the increasing $x$ orientation, with angular error $O(M^{-3/2})+o(1)$. In this statement the argument of the cosine represents the phase modulo $\pi$, with its derivative in the increasing $x$ direction; $j\int_x^b\sqrt Q=(2/3)M^{3/2}+o(1)$ at this cut. The Bessel and Airy phases and their differentiated expansions are the standard real-argument formulas. [NIST DLMF, Bessel expansions and derivatives](https://dlmf.nist.gov/10.17), [NIST DLMF, Airy expansions and derivatives](https://dlmf.nist.gov/9.7).

For the transfer between the two cuts put $\theta=\int_0^x\sqrt Q$ and $w=Q^{1/4}v$. Variation of constants for $(w,w_\theta/j)$ differs from free rotation by norm at most $\exp(D)-1$ relative to its initial norm, where
$$
 D\le {C\over j}\int_{x_0}^{b-M j^{-2/3}d^{-1/3}}
 \left({|Q''|\over Q^{3/2}}+{|Q'|^2\over Q^{5/2}}
                  +{|E|\over\sqrt Q}\right)dx
 \le C(M^{-2}+M^{-3/2}+\varepsilon)+o(1).
$$
The waist contribution of the first two terms is $O(x_0^{-2})$ before division by $j$, and the outer contribution is $O((b-x_1)^{-3/2})$. The energy integral is $O(|E|\log j)$. The changes from $v,v'$ to this pair at the cuts add only the usual derivative of $Q^{1/4}$, of phase size $O(M^{-2})$ and $O(M^{-3/2})$ respectively. For a true eigenstate the two phases must agree after this transfer. It follows that
$$
 \operatorname{dist}\!\left(jS-\pi/4-\alpha,\pi\mathbb Z\right)
 \le C(M^{-2}+M^{-3/2}+\varepsilon)+o(1).
$$
For odd $q_0$, both $\operatorname{dist}(j p_0/q_0-3/8,\mathbb Z)$ and $\operatorname{dist}(j p_0/q_0-5/8,\mathbb Z)$ are at least $1/(8q_0)$: after multiplication by $8q_0$ the nonzero residue is odd. Choose $M$ large and then $\varepsilon>0$ small, depending on the reference and denominator. The displayed inequalities contradict each other for all sufficiently large $j$. The remaining finitely many unselected sectors have already been separated from zero. This proves the bound. Spectra of the other sign and the positive essential threshold cause no further restriction.

The corresponding full Cartesian inverse is close to losing just one derivative. For precision, in addition to the earlier global estimate one can take any integer $a\ge1$ and any $\delta>0$ and obtain
$$
 \|V\|_{H^a(S^2)}\le C_{a,\delta}\|T\|_{H^{a+1+\delta}(S^2)}
$$
on the same four-condition range of this rational-optical-length mother. On compact meridional sources put $k=h-\ell/(2r^2)$. Then
$$
 L_j k={j^2(e+Q\ell)\over2r^2}+ij(f/r^2)' .
$$
The right hand side $A$ satisfies $\|A\|_{a,j}\le C_a(1+j)\|T_j\|_{a+1,j}$. The improved spectral bound followed by the energy identity gives $\|k\|_2\le C\log(2+j)(1+j)^{-1}\|A\|_2$ and $\|k'\|_2\le C\log(2+j)\|A\|_2$. Differentiating $k''=-j^2Qk-A$ inductively gives the corresponding $\|\cdot\|_{a,j}$ estimates for $k,k'$, with the same respective factors on $\|A\|_{a,j}$. In the formula for $Ld$ the two differentiated $\ell$ terms cancel on inserting $h=k+\ell/(2r^2)$, leaving $uh-k'/j^2-if/(jr^2)$. Therefore all three Cartesian components on the compact cylinder cost at most $C_a\log(2+j)\|T_j\|_{a+1,j}$. On summing squares the logarithm is absorbed by $\delta$ derivatives, using compact meridional extension and the ordinary Fourier characterization of Sobolev norms.

One may start the pole estimate one unit of $x$ farther into the constant tail than the support obtained by cap subtraction. Across that fixed empty strip the decaying solution gains the factor $e^{-Bj}$, which absorbs any polynomial dependence of the polar chart estimates on $j$ at fixed $a$. On the strip itself ordinary compact-cylinder estimates hold. In the cap subtraction there is no derivative loss: the scalar Dirichlet estimate bounds $V_3$ in $H^{a+1+\delta}$ by $T$ in the same space (the scalar forcing loses two derivatives and the elliptic inverse gains two). The compatible planar strain inverse, with the rigid freedoms fixed, bounds the horizontal part at the same order. Finally the cutoff strain equals the cutoff times $T$ plus a tensor involving just $V$ and the *fixed* derivative of the cutoff. It thus preserves this input norm as well. The modes zero and one and the complementary finite modes satisfy the weaker stated estimate by their elementary inverses above.

## An exact nonlinear return chart on the Diophantine choice

The almost-everywhere choice in the first half has an additional use for nearby nonrotational states. It can require, simultaneously with the first polynomial reference spectral gap, that $|\sin(j S)|\ge c_\delta(1+j)^{-1-\delta}$ for every $\delta>0$. Indeed $S'(s)$ is bounded away from zero and the total length on a bounded optical interval of $\{S:|\sin(jS)|<j^{-1-\delta}\}$ is $O(j^{-1-\delta})$. Use summability, remove exact zeros, and take a countable intersection as before. This and the odd-denominator construction are different choices of reference. At a rational optical length the return-chart difference operator below has additional zero Fourier multipliers.

For the Diophantine reference there is a nonlinear angular return statement on the entire negative-curvature half-band $0\le x\le b$. Introduce one radial control $Q_\kappa=Q+\kappa\chi$ supported strictly inside this well, with $\int\chi/\sqrt Q>0$. Let $X_\kappa$ and $g_\kappa$ be the resulting true rotational surface and its metric. At $\kappa=0$ it is the selected reference. For a sufficiently small smooth perturbation $\psi$, even in the meridian and under $q\mapsto-q$, put $\varphi=|X_\kappa|^2/2+\psi$ and use $g_\kappa$ throughout. The reference has strictly positive support as proved in R1680, so $p=\sqrt{2\varphi-|d\varphi|^2}>0$ persists. Write $A=g_\kappa-\nabla^2\varphi$, $K=K_{g_\kappa}$ in the material coordinates. On this compact band $A_{qq}>0$, because at the reference $A=-p\,{\rm II}$ and the outward angular curvature component is $-Lr^3/\sqrt{g_{xx}}$. In the principal cofactor of the scalar radial equation replace the lower angular coefficient $A_{xx}$ by
$$
 A^\#_{xx}={A_{xq}^2+Kp^2\det g_\kappa\over A_{qq}}.
$$
The difference is the full scalar equation residual times a smooth bounded factor, since the exact equation is $\det A=Kp^2\det g_\kappa$. The corrected characteristic speeds are
$$
 v_\pm={-A_{xq}\pm p\sqrt{-K\det g_\kappa}\over A_{qq}}.
$$
At $\psi=0$ these are $\pm\sqrt{Q_\kappa}$ by the two explicit rotational curvature coefficients. Their integral ODEs $dq/dx=v_\pm$ from the waist to $b$ define orientation-preserving smooth circle maps $f_\pm$. At the quadratic waist one may use the smooth one-sided factor $x\sqrt{-K/x^2}$. At the outer simple turn use $x=b-y^2$ locally. The speeds times the corresponding differential are then smooth in the new one-sided coordinates. Smooth dependence of the flows and their angular derivatives follows from these compact-interval ODEs. The meridian reflection and the angular reflection give the stated smooth one-sided problem and $f_-=\iota f_+\iota$ with $\iota(q)=-q$.

There is a small scalar $\kappa(\psi)$ and there are normalized orientation-preserving smooth angular charts $h_0,h_b$ at the waist and the outer turn such that
$$
   f_\pm h_0=h_b R_{\pm S},\qquad h_0(0)=0,\qquad
   \iota h_0\iota=h_0,\quad \iota h_b\iota=h_b .
$$
Here $R_\alpha$ is addition of $\alpha$ on the angular circle. This is an exact return statement for the corrected principal part. To prove it, put $P=f_-^{-1}f_+$. At $\psi=0$ it is rotation by $2S(\kappa)$, with positive derivative of its angle in $\kappa$. The standard local translated-rotation theorem can be seen directly with the tame inverse theorem. Near the identity consider $(h,c)\mapsto R_c h R_{2S}h^{-1}$, with $h(0)=0$. At any input, write $\delta h=h'v$. Composing the differential with $h$ gives
$$
 \delta c+(h'\circ R_{2S})(v\circ R_{2S}-v).
$$
Division by the positive factor and taking the mean determines $\delta c$ uniquely. On the remaining zero-mean function the Fourier divisors $e^{2ijS}-1$ have the preceding polynomial lower bound. The constant of $v$ fixes $v(0)=0$. Multiplication, smooth circle composition and inversion, and this fixed Fourier multiplier give a smooth tame inverse of the differential on a neighborhood. The Nash–Moser local inverse theorem now gives $h(P),c(P)$. For the pure rotations of the radial family $c(P)=2S(\kappa)-2S$, so its derivative in $\kappa$ is nonzero. Solving this single real equation sets $c(P)=0$ at $\kappa(\psi)$. Equivalently the smooth parameter-dependent scalar inversion follows by using the map $(\psi,\kappa)\mapsto(\psi,c(P_{\psi,\kappa}))$. This proves $P h_0=h_0 R_{2S}$ with the normalized $h_0$. The reversibility $\iota P\iota=P^{-1}$ gives another normalized conjugacy $\iota h_0\iota$. Uniqueness follows because a circle map commuting with an irrational rotation is a rotation, fixed here by the normalization. Finally put $h_b=f_+h_0R_{-S}=f_-h_0R_S$ and use the same reflection. The tame inverse theorem and the standard smooth circle group calculus used here are given by Hamilton. [R. S. Hamilton, 1982](https://doi.org/10.1090/S0273-0979-1982-15004-2).

The optical control, the odd chart, and a residual-proportional correction are part of the strategy in Hu's annular equation. The present calculation uses this thick sphere's quadratic waist, its single simple outer turn, and its whole physical half-band. It pays the return equation for the indicated neighboring trials. The full corrected height inverse and nonlinear solution at a fixed macroscopic amplitude are separate requirements. In a joint family a scalar chosen independently for each phase need not give one common material metric. [B. Hu, sections 8–9, 2026](https://hexagonmath.org/2611.00534v1).

## Remaining nonlinear requirement

This reference permits a single all-frequency linear solve on arbitrary smooth sources satisfying the four scalar conditions. The estimates concern the actual tensor equation at the rotational surface. The four conditions and the full high-frequency estimate must still be dealt with for nonlinear perturbations, including the nonrotational intermediate references of a macroscopic path. Reference invertibility alone gives no bound on those variable-coefficient inverses.
