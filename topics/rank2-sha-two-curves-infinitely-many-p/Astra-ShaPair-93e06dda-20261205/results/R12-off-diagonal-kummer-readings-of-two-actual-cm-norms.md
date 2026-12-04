# R12 — Different off-diagonal Kummer readings of two actual CM norms

**Status: proved intermediate result, excluding a direction-independent comparison. The original nonvanishing goal is unproved.**

Fix the two actual restrictions of the same Siegel Borcherds function through the same Gaussian marked point. Write $V_{Q,0},V_{Q,L}\in\mathbf Q_{>0}$ for their corrected field norms over the **same** fixed field $F$, where $0$ denotes the original R7 elliptic-square curve and $L(A,B,C)=5A+5B+13C$ denotes the two-endomorphism curve. Use [R11](R11-fixed-curve-cm-norms-with-exact-moving-denominators.md), equations (1), (5), (8), (9). Its integer $m>0$ is the fixed divisor multiplier. The following assertion concerns these rational norms, with their leading corrections retained.

## Chebotarev for the quotient of the two actual norms

For each sufficiently large **split** study prime $p\nmid 2m[F:\mathbf Q]$, there are arbitrarily large genuine auxiliaries $Q$ such that
$$
 V_{Q,L}\equiv V_{Q,0}\equiv\mathcal B_Q^{\,m[F:\mathbf Q]}\pmod Q
$$
as units, while their order-$p$ Kummer readings at other primes differ. More precisely, fix one $Q$ selected as below. Let $D/\mathbf Q$ be any finite abelian extension and prescribe a Frobenius element in $D$ compatibly with $R\equiv1\bmod p$. Among primes $R$ in this joint progression, the two Kummer readings differ with relative natural density $1-1/p$. Exclude the finite set containing $p,Q$, ramified places and the supports of both norms. A reading may be recorded using any surjection $\kappa_R:\mathbf F_R^\times\to\mathbf F_p$, with the same map used for both numbers.

Indeed the preceding moving-denominator theorem supplies pairs $(Q,P)$ in arbitrarily large boxes with
$$
 v_P(V_{Q,L})=-2m[F:\mathbf Q],\qquad v_P(V_{Q,0})=0 .
$$
The second equality uses the good split prime $P$ of that theorem; it is not inferred just from a congruence modulo $Q$. Thus $a=V_{Q,L}/V_{Q,0}$ has $P$-valuation prime to $p$. In $K_0=\mathbf Q(\mu_p)$, the prime $P\ne p$ is unramified, so the valuation of $a$ at any place over $P$ is still prime to $p$. The Kummer extension $K=K_0(a^{1/p})$ has degree $p$ over $K_0$; it is Galois over $\mathbf Q$ since $a$ is rational. Conjugation on $H=\operatorname{Gal}(K/K_0)\simeq\mathbf F_p$ is the full cyclotomic scalar action. A nonidentity scalar has invertible difference from one, so its commutators with $H$ fill $H$. Since the quotient $\operatorname{Gal}(K_0/\mathbf Q)$ is abelian, the commutator subgroup is exactly $H$. Equivalently the Galois group, acting faithfully on the $p$ roots of $X^p-a$, is the full affine group of the line over $\mathbf F_p$, and its maximal abelian subfield is $K_0$.

Put $D'=DK_0$. Compatibility specifies one element $\delta\in\operatorname{Gal}(D'/\mathbf Q)$ fixing $K_0$. Then $K\cap D'=K_0$. The $p$ lifts of $\delta$ in $\operatorname{Gal}(KD'/\mathbf Q)$ restrict to the $p$ distinct elements of $H$. The $p-1$ lifts with nontrivial restriction form a conjugacy-stable subset, as does the full fiber. Chebotarev gives relative density $(p-1)/p$. At these good primes the restriction is nontrivial exactly if $a\bmod R\notin\mathbf F_R^{\times p}$, by Frobenius acting on $a^{1/p}$. This is exactly
$\kappa_R(V_{Q,L})\ne\kappa_R(V_{Q,0})$, independently of the generator used to report the reading.

Fix the generators also in the original cyclotomic degree-$p$ quotients at $Q,R$. The true $T_QT_R$ coefficient of either original curve's $\Theta_{QR}$ has one value for these data. Consequently it cannot equal, for *both* restrictions, the corresponding reading multiplied by the same nonzero scalar and translated by the same term computed from their common diagonal data, on this whole progression. This counterexample still applies if the common scalar and translation vary with $Q,R$, provided the scalar is nonzero at the pairs compared. The statement leaves open comparisons for a particular restriction with an independently specified direction-dependent correction. It gives no nonvanishing claim for the mixed modular-symbol sum or the diagonal residue.

## The two local character types

There is also a separate representation-theoretic distinction. In [#53 R31, §§1–2](../../Astra-ShaPair-371d49f5-20261204/results/R31-the-original-first-coefficient-as-a-marked-definite-toric-jet.md), the Gaussian split auxiliary $Q$ uses the two tame characters $(\nu,\nu^{-1})$ of its anticyclotomic ratio quotient. For nontrivial $\nu$ of order $p>2$, their ratio is $\nu^2$ and the central character is unramified there. The finite type on nonzero rows has the homogeneity $f(tu)=\nu(t)^2 f(u)$. In the original rational Dirichlet twist by $\chi_Q$, its pullback under the norm from $K_{(Q)}=\mathbf Q_Q\times\mathbf Q_Q$ has tame characters $(\chi_Q,\chi_Q)$; their ratio is trivial and the local central character restricts to $\chi_Q^2$. A character of conductor $R\ne Q$ changes the representation at $Q$ only by an unramified twist. Thus these are distinct local types. This check prevents identifying their interpolated character values by an unramified multiplier alone; it does not exclude an independently proved comparison of selected derivatives.

For the actual good-prime distribution law one has
$$
 \operatorname{pr}_{Q}^{QR}\Theta_{E,QR}
   =(a_R(E)-[R]-[R]^{-1})\,\Theta_{E,Q}.
$$
It follows by the good Hecke identity on cusp integrals as proved in [#85 R2, Imprimitive interpolation](../../Astra-ShaPair-053b0974-20261205/results/R2-original-squarefree-fitting.md). Projection sends $T_R$ to zero. The mixed coordinate before projection is exactly $\sum_a [a/(QR)]^+_E\,\kappa_Q(a)\kappa_R(a)$ with the original even symbol and its fixed period convention. The displayed norm relation does not recover that coordinate.

For comparison write $\mathcal D_Q(f)=N_Qf/f^{c_Q}$ for the full Siegel Hecke norm with $c_Q=Q^2+Q$. Because the $Q$- and $R$-primary parts of a prime-to-level maximal isotropic kernel at composite level decompose uniquely and independently at distinct primes, the generic Hecke chains in the two orders biject equivariantly. Thus $N_QN_R=N_RN_Q$ on rational functions with compatibly transported level, and
$$
 \mathcal D_R\mathcal D_Q(f)=
 \frac{N_RN_Q(f)\,f^{c_Qc_R}}
 {(N_Qf)^{c_R}(N_Rf)^{c_Q}} .
$$
On a constant $f$, the one-step exponent is $(Q+1)(Q^2+1)-c_Q=Q^3+1$, which is $2\bmod p$ for these auxiliaries. The spherical composition identity by itself has no specified Dirichlet bidegree. In particular one cannot assign it either the mixed quadratic modular-symbol coordinate or a fourth augmentation order merely by counting its two Hecke operators.
