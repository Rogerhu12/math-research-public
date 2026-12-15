# R3846 — Two fixed algebraic polynomials on one CM elliptic curve give the two original inert Fermat digits

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-fixed-algebraic-polynomials-on-one-cm-elliptic-curve-give-the-two-original-inert-fermat-digits.md)。以下保留全部证明正文。

# Two fixed algebraic polynomials on one CM elliptic curve give the two original inert Fermat digits

*Proved intermediate result. Both tests use one fixed CM line bundle, with a common coefficient formula at the marked inert primes.*

Let $q=19,37$, $K=\mathbf Q(\sqrt{-3})$, and $\omega=(-1+\sqrt{-3})/2$. Use the genuine negative CM tests, their ordered cubic characters $\nu_q$ and their pullback differential frames from the [divided classical CM test](../notes/2026-12-14-one-divided-classical-cm-theta-value-on-fixed-elliptic-curves-tests-the-original-fermat-digit-at-every-large-inert-prime.md). There are a fixed number field $F$, a positive integer $d$ divisible by $3$, an equianharmonic lattice $\Lambda$ with $g_3(\Lambda)\in F^\times$, and two nonzero polynomials $Q_{19},Q_{37}\in F[X]$ with $Q_q(0)=0$ and degree at most $d/3$. Write
$$
 x(u)=\wp_\Lambda(u),\qquad X=x^{-3},\qquad H=\sigma_\Lambda(u)^2 x(u),
 \quad H(0)=1 .
$$
For every sufficiently large inert $p$ there are fixed $\eta_q\in\mathfrak o_K$ prime to $p$, independent of $p$, for which
$$
 (p+1)!\,[u^{p+1}]\,H(u)^d Q_q(X(u))=\eta_q^{p+1}J_{q,p}.              \tag{1}
$$
Here $J_{q,p}$ is the original algebraic value before division by $p$. The displayed coefficient is integral at the prescribed prime over $p$. Its nonzero reduction is equivalent to $v_p(R_q(\rho^{-1}))=2$, which implies finiteness of the entire usual $p$-primary Tate–Shafarevich group. All analytic coordinates and polynomials in (1) are fixed before choosing $p$. Both signs and the full old CM torus sum occur before the conversion to an algebraic polynomial.

There is a single explicit coefficient functional on these two polynomials. Put $g=g_3(\Lambda)/4$, $m=(p+1)/6$, and define
$$
 A(z)=\sum_{j\ge0}\frac{\binom{2j}j(g/4)^j}{6j+1}z^j,\qquad
 C(z)=\sum_{j\ge0}\frac{\binom{2j}j(g/4)^j}{6j+5}z^j,\qquad
 L'(z)=\frac{g_3}{6}\frac{C(z)}{\sqrt{1-gz}},\quad L(0)=0.
$$
In the residue field of $F$ at the marked prime the exact formula is
$$
 m[u^{p+1}]H^d Q_q(X)
   =[z^{m-1}]\;\frac{(e^{dL(z)}Q_q(z))'}{A(z)} .                         \tag{2}
$$
The first possible nonintegral term in $C$ is at $z^{m-1}$. It does not enter (2). In particular the apparent exponential in (2) only requires integrally defined coefficients through the degree used. We prove below that the whole characteristic-zero germ on the right has infinitely many linearly independent analytic continuations. A Frobenius interpretation for the subsequence of reductions in (2) would require an additional argument.

The local parameter $v=x^{-1/2}$, the $(6j+1)$ logarithm denominators, and the $(6j+5)$ carry boundary are prior results of the [Weierstrass–zeta Cartier computation](R615-original-weierstrass-zeta-cartier-and-p-multiple-congruence.md). The [full unary-theta Cartier and first Bockstein calculation](R1552-the-full-cartier-image-and-the-native-inert-bockstein.md) also has fixed inert coefficient series with infinitely many independent branches. What is used here is a different input: both original divided Fermat tests, including the finite old torus measures, are sections of one actual CM theta bundle, and are represented together by $H^dQ_{19},H^dQ_{37}$. Formula (2) is the coefficient of those sections. The last calculation identifies their particular monodromy. Neither earlier Cartier identity is being re-proved.

## A common genuine line bundle for all the old summands

Fix the complex embedding, the initial framed curve $E_0=\mathbf C/\Lambda_0$ with $\Lambda_0=\Omega_0\mathfrak o_K$ and differential $du$, and the fixed negative compact test. Use the [common-degree representatives](../notes/2026-12-14-the-fixed-cm-theta-quotient-has-the-full-inert-valuations-of-the-rational-fermat-period-and-transports-its-first-digit-across-positive-weights.md). At $q$ there is one midpoint lattice change of elementary divisors $(1,q)$, up to the center, followed by compact changes of old marking. At $3$ the surviving lattice is $\mathfrak o_{K_3}$, and the remaining old tests and torus cosets are compact. Consequently all terms for the given $q$ have a common degree $d_q=q b_q^2$ after clearing denominators by a single rational scalar. We may take positive integral $b_q$ by clearing once more. If this changes the common central representative of the divided test, take that representative in its definition throughout. In the old weight-one functional its fixed scalar is absorbed into the common normalization. Equivalently one may keep the original representative, allow $b_q\in\mathbf Q^\times$, and clear denominators only in the choices of $M,\eta_q$ below. This retains exactly that representative's $J_{q,p}$ in (1).

Write $\Lambda_i=\Omega_i(\mathbf Z+\tau_i\mathbf Z)$ for the lattice of the $i$-th fixed framed quotient, in a basis giving the chosen $\Gamma_1(3q^2)$ marking. A fixed diamond factor, if used in changing conventions for the marking, is absorbed in its coefficient. Its pullback differential is $du$, so $\Omega_i/\Omega_0,\tau_i\in K$, and its covolume is $A_i=\operatorname{area}(\Lambda_0)/d_q$. In fact a marked isogeny with pullback differential $du$ is given on universal covers by the identity. For a quasi-isogeny this same covolume formula follows by clearing a central denominator. Write $c_i$ for the coefficients including the reciprocal common degree, as in the divided test.

For $a=n_1+n_2\omega$ set $\varphi(a)=\nu_q((a))$ if $(a,q)=1$ and $0$ otherwise, including $a=0$. This is periodic modulo $q\mathfrak o_K$ and invariant under $\mu_6$. Set
$$
 B=\begin{pmatrix}2&-1\\-1&2\end{pmatrix},\quad
 S_i=\tau_i B,\quad v_+=(1,\omega)^t,\quad v_-=(1,\bar\omega)^t,
$$
and form the two entire functions
$$
 F_{i,\pm}(u)=\frac{2\pi i}{6\Omega_i}
  \sum_{n\in\mathbf Z^2}\varphi(n_1+n_2\omega)
  \exp\!\left(\pi i n^t S_i n+2\pi i n^tv_\pm u/\Omega_i\right).
$$
The positive definite imaginary part gives normal convergence, also after each differentiation on compact sets. For $s>0$ divisible by six its $s$-th derivative at zero is exactly $g_{\pm,s}(E_i,\alpha_i,\eta_i)$: $n^tBn=2Na$, the six generators of an ideal have the same contribution and the weight $s+1$ conversion from the $Q$-expansion frame to $du$ is $(2\pi i/\Omega_i)^{s+1}$. The coordinate $\eta_i$ here denotes the old marking. The two zeroth derivatives agree. Invariance under $u\mapsto\zeta u$, $\zeta\in\mu_6$, follows by reindexing the lattice. Hence $\mathcal F_q=\sum_i c_i(F_{i,+}-F_{i,-})$ vanishes to order at least six at zero, and $\mathcal F_q^{(p+1)}(0)=J_{q,p}$. The nonvanishing theorem for the [full inert valuations](../notes/2026-12-14-the-fixed-cm-theta-quotient-has-the-full-inert-valuations-of-the-rational-fermat-period-and-transports-its-first-digit-across-positive-weights.md) gives $\mathcal F_q\ne0$ for both $q$.

Choose $M$ divisible by $6$ and sufficiently divisible that for every $\lambda\in\Lambda=M\Lambda_0$ and for each of the two directions at each point,
$$
 \gamma=v_\pm\lambda/\Omega_i=m_i+S_i n_i,\qquad m_i,n_i\in (2q\mathbf Z)^2 .
$$
This is possible since $\mathbf Q^2+\tau_iB\mathbf Q^2=K^2$ and the fixed source lattice has two generators. Enlarge $M$ to clear the denominators in the degrees. The two identities
$$
 v_\pm^t(\Im S_i)^{-1}v_\pm=0,\qquad
 \bar v_\pm^t(\Im S_i)^{-1}v_\pm=1/\Im\tau_i
$$
follow from $1+\omega+\omega^2=0$ and $B^{-1}=\frac13\begin{pmatrix}2&1\\1&2\end{pmatrix}$. Reindexing the sum by $n_i$ preserves its coefficient $\varphi$. With $z=v_\pm u/\Omega_i$, the multiplier is
$\exp(-\pi i n_i^t S_i n_i-2\pi i n_i^tz)$. The factor $\exp(\pi i n_i^tm_i)=1$, and $2i n_i=(\Im S_i)^{-1}(\gamma-\bar\gamma)$. The isotropic identity above removes every holomorphic quadratic shear. The resulting common multiplier is exactly
$$
 \mathcal F_q(u+\lambda)
 =\exp\!\left(\frac{\pi}{A_i}\bar\lambda(u+\lambda/2)\right)\mathcal F_q(u).
                                                                         \tag{3}
$$
In particular, using the genuine common degree in this step preserves the original Taylor coefficients at every $s$.

Take generators $\pi_j$ of either prime above $j=19,37$. For integral $b_q$ take $\eta_{19}=b_{37}\pi_{37}$ and $\eta_{37}=b_{19}\pi_{19}$; a common rational integer clears both if the original $b_q$ are rational. The products $d_q N\eta_q$ are equal. Put $D=M^2d_qN\eta_q$, $d=D/2$. Then $6\mid D$ and the functions $F_q(u)=\mathcal F_q(\eta_q u)$ both have multiplier (3) with $\pi/A_i$ replaced by $\pi D/\operatorname{area}(\Lambda)$. This step rescales the exact $(p+1)$-st derivative by $\eta_q^{p+1}$. Its contribution is a unit at all sufficiently large $p$.

The normalized Weierstrass sigma of $\Lambda$ has quasi-period $\pi\bar\lambda/\operatorname{area}(\Lambda)$ and semicharacter in $\{\pm1\}$. Indeed the Legendre relation fixes the coefficient of $\bar\lambda$, and scaling by $\omega$ kills the possible $\lambda$ term. Raising sigma to $D$ kills the sign. Thus $F_q/\sigma_\Lambda^D$ is elliptic, with poles only at the origin and of order at most $D-6$. Under $\mu_6$ it is invariant since $\sigma_\Lambda(\zeta u)=\zeta\sigma_\Lambda(u)$. On $y^2=4x^3-g_3$ the affine coordinate ring away from the origin has invariants $\mathbf C[x^3]$ under $\mu_6$: the sign involution removes the $y$ part and $\mu_3$ fixes exactly the powers $x^{3j}$. Hence $F_q=\sigma_\Lambda^D P_q(x^3)$ with $\deg P_q\le D/6-1$. Equivalently $F_q=H^dQ_q(X)$ as asserted, where the degree bound is $D/6$ and the constant coefficient is zero.

These polynomials descend to a single fixed number field. Enlarge the field of the old markings to contain the fixed scalars and the invariants of the algebraic model with differential scaled by $M$. Its period lattice is $\Lambda$, so $g_3(\Lambda)$ belongs to this field. The Laurent expansions of $x,\sigma_\Lambda$ are in it by the Weierstrass equation, $\zeta'=-x$ and $\sigma'/\sigma=\zeta$, with $\sigma(u)=u+O(u^5)$ and the standard odd expansion for $\zeta$. Each derivative $F_q^{(6j)}(0)$ is a fixed algebraic modular value on the old marked curves, with the scalar $\eta_q^{6j}$. The zeroth derivative vanishes. The finitely many coefficients of $Q_q$ are obtained successively from these derivatives since $H(0)=1$ and $X=u^6+O(u^{12})$. This proves the field assertion and (1). Since $v_p((p+1)!)=1$, the digit criterion follows from the divided classical CM test. The two polynomials may even be taken linearly independent. If a chosen $F_{19}$ is proportional to $F_{37}$, replace $\pi_{37}$ by $\bar\pi_{37}$ in $\eta_{19}$. The two resulting $F_{19}$ cannot be proportional: their $s$-th derivatives differ by $(\pi_{37}/\bar\pi_{37})^s$, which assumes infinitely many values for the nonzero derivatives with $s=p+1$. This uses the characteristic-zero nonvanishing above and the distinct prime ideals of the two generators. The digit is unchanged by this choice.

The classical sigma quasi-period, semicharacter and differential identities used here can also be read in [DLMF §§23.2–23.3](https://dlmf.nist.gov/23.2).

## A common coefficient with its first denominator and monodromy

At the origin let $v=x^{-1/2}=u+O(u^7)$, so that $z=v^6=X$. The Weierstrass equation gives $du/dv=(1-gv^6)^{-1/2}$, hence $u=vA(z)$. The logarithmic derivative $Z=H'/H=2\zeta+y/x$ satisfies $Z'=g_3/x^2$ and $Z(0)=0$, since $y'=6x^2$. Integrating in the $v$-coordinate gives $Z=g_3v^5 C(z)$, and then $\log H=L(z)$ by the displayed formula for $L'$. Lagrange inversion in $u=vA(v^6)$ gives over $F$
$$
 m[u^{6m}]H^dQ(X)=[z^{m-1}](e^{dL}Q)'A^{-6m}.                         \tag{4}
$$
For $p=6m-1$ every $6j+1$ with $0\le j\le m-1$ is below $p$. In $(e^{dL}Q)'$ the needed coefficient uses $e^{dL}$ through degree $m-1$ because $Q(0)=0$. In particular it only uses the terms $j\le m-2$ of $C$, with $6j+5<p$, and the integers up to $m-1$ from the integration and exponential are units. Now $A^p\equiv1\bmod (p,z^m)$ as $A(0)=1$ and $m<p$. Substitution of $6m=p+1$ in (4) proves (2), including integrality at the potential first denominator.

For clarity, let $T_Q(z)=(e^{dL}Q)'/A$, for either of the two nonzero polynomials. In characteristic zero this particular entire sequence of coefficients cannot be those of a germ algebraic over $F(z)$, or even of a solution of a linear differential equation of finite order with coefficients in $\mathbf C(z)$. To see this, view $z=x^{-3}$ on the uniformizing plane and use the finite cover on which $v=x^{-1/2}$ is single-valued. Then $T_Q=v(du/dz)F_q'(u)/u$. The factor $v\,du/dz$ is algebraic. Choose a nonzero period $\lambda\in\Lambda$ and, if needed, take its double so that branches of that factor return. Translation by $\lambda$ is continuation along a loop in the $z$-plane avoiding all branch values; one can start at a generic point and avoid any specified finite extra set. Put $a=\pi D\bar\lambda/\operatorname{area}(\Lambda)$. From (3), after removal of the common algebraic factor and separate nonzero constants, the continuations along $n$ turns of the loop are
$$
      \frac{\exp(na u)}{u+n\lambda}\big(F_q'(u)+na F_q(u)\big).
$$
A finite linear dependence, divided meromorphically by $F_q$, has residues at $u=j\lambda$ for every sufficiently large positive integer $j$. The logarithmic derivative $F_q'/F_q$ has there a simple pole with nonzero residue, since $F_q$ vanishes at zero and obeys (3). These residues imply
$$
 \sum_n b_n\frac{\exp(na j\lambda)}{(j+n)\lambda}=0
$$
for every such $j$. Since $a\lambda>0$ is real, the largest index with $b_n\ne0$ dominates as $j\to+\infty$, a contradiction. A linear differential equation of finite order has a finite-dimensional space of continued solutions at an ordinary base point. This proves the claim.

Thus the fixed polynomial ratio $F_{19}/F_{37}=Q_{19}(X)/Q_{37}(X)$ is an algebraic function on the fixed CM curve, while their native coefficient functional uses the common sigma factor. The monodromy calculation concerns the full characteristic-zero germ. It does not exclude an independent Cartier or Frobenius congruence holding just at the indices in (2). No such congruence or infinite set of primes giving a nonzero digit is proved here.
