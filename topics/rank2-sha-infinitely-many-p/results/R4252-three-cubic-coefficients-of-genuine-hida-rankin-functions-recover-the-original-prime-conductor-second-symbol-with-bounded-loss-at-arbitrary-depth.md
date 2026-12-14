# R4252 — Three cubic coefficients of genuine Hida–Rankin functions recover the original prime-conductor second symbol with bounded loss at arbitrary depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-three-cubic-coefficients-of-genuine-hida-rankin-functions-recover-the-original-prime-conductor-second-symbol-with-bounded-loss-at-arbitrary-depth.md)。以下保留全部证明正文。

# Three cubic coefficients of genuine Hida–Rankin functions recover the original prime-conductor second symbol with bounded loss at arbitrary depth

Let $f$ be the normalized form of $E:y^2=x^3+225$. Fix an imaginary quadratic character $d$ such that $h=f\otimes d$ has analytic rank one and its discriminant is coprime to the level of $f$. As in the [transverse cochain construction](../notes/2026-12-14-a-transverse-principal-part-of-the-genuine-beilinson-flach-class-has-the-original-strict-heegner-bockstein-as-its-boundary.md) the old bad primes may all be split in the quadratic field $M$ of $d$. Fix a sufficiently large good ordinary prime $p$ split in $M$ and write $\alpha$ for the ordinary root of $f$. It is also the ordinary root of $h$. Let $q$ be good, away from the conductor of $d$, inert in the original CM field and in $M$, with $n=p^a\mid q-1$. Set $\Delta=\mathbf F_q^\times/(\mathbf F_q^\times)^n$ and choose a generator $1+T$.

Use $1+X$ for the fixed cyclotomic generator on the even trivial tame branch at $p$. For every nontrivial character $\delta$ of $\Delta$, there is a genuine weight-one Eisenstein eigenform
$$
                   g_\delta=\mathrm{Eis}_1(\delta,\delta d).
$$
It is the Dirichlet twist by $\delta$ of $\mathrm{Eis}_1(1,d)$, including its two primitive characters at $q$. It is the classical weight-one specialization of the quadratically induced cuspidal theta family twisted by $\delta$. The two $p$-roots coincide at $\delta(p)$, and we use the ordinary stabilization obtained in this family. Denote by $L_p(f,g_\delta,1+s)$ Hida's Rankin function with the fixed first form distinguished, in the normalization of Kings–Loeffler–Zerbes, Theorems 2.7.4 and 7.7.2. The complex norm appearing in that formula is the Petersson norm at the level of $f$, independent of the conductor and character of $g_\delta$. [Kings, Loeffler and Zerbes, Rankin–Eisenstein classes and explicit reciprocity laws](https://www.intlpress.com/site/pub/files/_fulltext/journals/cjm/2017/0005/0001/CJM-2017-0005-0001-a001.pdf).

After fixed period normalization and multiplication by an explicit Gauss and group-like factor given below, the entire collection of these functions determines the actual quadratic symbol $H_q(f)$ modulo $p^{a-e_p}$, where $e_p$ is bounded independently of $q$ and $a$. Only the three coefficients of $X^3,X^2T,XT^2$ in the resulting integral group-ring reading are required, together with the individual degree-one readings of the known rank-one companion. The formula works when its linear $T$ coefficient is zero. The complex local unit at the nontrivial characters is also realized by the [single integral tame Rankin orbit](../notes/2026-12-14-one-integral-tame-rankin-eisenstein-orbit-has-a-unit-zeta-integral-at-every-nontrivial-character-of-the-original-conductor.md). Here we prove the global analytic comparison from Hida interpolation.

## Simultaneous interpolation and the group-ring normalization

For $v=f,h$ write $\lambda_v(r)$ for its normalized modular symbol on the path between a cusp $r$ and infinity, choosing the positive real period, orientation and even projection consistently. We use the convention in which the Fourier sum against an even primitive character $\chi$ of conductor $m$ is
$$
            \sum_{u\bmod m}\chi(u)\lambda_v(u/m)
                 =\tau(\chi)L(v,\chi^{-1},1)/\Omega_v^+ .
$$
An overall nonzero rational normalization of either modular symbol just changes the fixed scale below. The positive branch suffices since all the characters in the argument have odd order. Form bounded simultaneous measures $M_{v,q}\in\mathcal O[\Delta][[X]]$ by using the ordinary-stabilized paths
$$
 \alpha^{-m}\left(\lambda_v(a/(p^m q))-
                            \alpha^{-1}\lambda_v(a/(p^{m-1}q))\right),
       \qquad (a,pq)=1,\quad m\ge1.                                  \tag{1}
$$
The labels are $a$ modulo $q$ in $\Delta$ and the principal-unit part of $a$ at $p$. The $U_p$ distribution of the stabilized symbol gives compatibility as $m$ increases. This also follows from the $p$-Hecke relation and $\alpha^2-a_p\alpha+p=0$. Multiplication by fixed modular-symbol denominators gives integrality; these are units at all the retained $p$. Write $M_v(X)$ for the standard measure without $q$.

Let $\xi$ be a finite-order character on the chosen cyclotomic branch of exact conductor $p^m>1$. For nontrivial $\delta$, all of $\delta,\delta^{-1}$ have conductor $q$. Pairing (1) against $(\xi,\delta^{-1})$ kills the lower-level term and yields
$$
 M_{v,q}(\xi,\delta^{-1})=
  \alpha^{-m}\tau(\delta^{-1}\xi)\,
                          L(v,\delta\xi^{-1},1)/\Omega_v^+.              \tag{2}
$$
The finite Gauss convention is $\tau(\chi)=\sum\chi(a)\exp(2\pi ia/\operatorname{cond}\chi)$. From Chinese remaindering,
$$
         \tau(\delta^{-1}\xi)
         =\delta(p)^{-m}\xi(q)\tau_q(\delta^{-1})\tau_p(\xi).            \tag{3}
$$

The Hida interpolation formula at weights $(2,1)$ and the integer $1$ gives
$$
  L_p(f,g_\delta,1+\xi)=
     C_{p,d}\,\tau_q(\delta^{-1})^{-2}\xi(q)^{-2}
                   M_{f,q}(\xi,\delta^{-1})M_{h,q}(\xi,\delta^{-1}),    \tag{4}
$$
where $C_{p,d}\ne0$ is independent of $\xi,\delta,q,a$. Indeed the two complex factors at the center are exactly $L(f,\delta\xi^{-1},1)$ and $L(h,\delta\xi^{-1},1)$. At $q$ both inducing characters are ramified, so the primitive convolutions and the imprimitive Dirichlet-series convention in Section 2.7 of the cited paper both give local factor one. At the primes of $d$ the unramified inducing character gives the Euler factor of $f\otimes\delta$, with the ramified one absent. At the bad primes of $f$ the local factors of this potentially good additive curve are one, and all characters of $p$-power conductor occurring in the test are unramified there. Equivalently the coefficient formula of the Eisenstein series and the local Hecke recursions give the same product prime by prime. The $p$-factor in the numerator of Hida interpolation is
$$
                   \tau_p(\xi)^2(\alpha^2\delta(p)^2)^{-m}.
$$
Equations (2) and (3) now give (4). Its fixed factor in these conventions is the fixed archimedean and Petersson factor in Theorem 2.7.4 times $\Omega_f^+\Omega_h^+$ divided by $\mathcal E(f)\mathcal E^*(f)$. Both Euler factors are nonzero for good ordinary $f$; the possible equalities would contradict the complex absolute values of the Hecke roots or their distinct ordinary slopes. The ratio of period products to the Petersson norm, including the universal archimedean constants, is algebraic. One can also see this from the fixed twist period relation between $\Omega_h^+$ and $\Omega_f^-$, and the modular parametrization relating $\Omega_f^+\Omega_f^-$ to the Petersson norm with its fixed power of $\pi$. All formulas use fixed complex and $p$-adic embeddings and compatible roots of unity.

For fixed $\delta$, (4) holds on the whole cyclotomic branch: the two bounded measures, after a fixed scalar, agree on all sufficiently deep finite characters. The difference can only have finite character support and a bounded measure with such support is zero. Indeed over a finite splitting extension its finite-layer inverse Fourier expression would give a fixed locally constant density against normalized Haar measure. A nonzero such density yields unbounded measures of small balls. Equivalently one can use Weierstrass preparation for a nonzero bounded integral series in $X$. The group-like whose evaluations are $\xi(q)$ is the point measure of the principal-unit part of $q$.

## Recovering the integral coefficients

For each $\delta\ne1$, multiply the left side of (4) by $C_{p,d}^{-1}\tau_q(\delta^{-1})^2[q]^2_{\rm cyc}$, and put the result in angular coordinate $\delta^{-1}$. These are evaluations of one integral lift
$$
                               M_{f,q}M_{h,q}.                           \tag{5}
$$
The tame Gauss factor comes from the unit with augmentation $-1$ constructed in the integral orbit calculation. No choice of a primitive period of a varying elliptic twist is needed. The group-ring product in (5) proves that the input at the nontrivial characters has an integral interpolant. It is unnecessary to prescribe its trivial character. To compute a representative with coefficient at the identity equal to zero, subtract that coefficient from all coefficients. The resulting coefficient at $\gamma^j$, for $\gamma=1+T$, is
$$
       \frac1n\sum_{\nu\ne1}\big(\nu(\gamma)^{-j}-1\big)\,
                                  (M_{f,q}M_{h,q})(X,\nu).              \tag{6}
$$
It is integral since it is a difference of coefficients of (5). All representatives give the same answer modulo $(n,(X,T)^4)$: their difference is a power series times $N_\Delta$. With $p>3$, each of $n,\binom n2,\binom n3,\binom n4$ is a multiple of $n$ in $\mathbf Z_p$, so the norm vanishes there. Likewise $(1+T)^n-1$ imposes no further relation through this degree after reduction modulo $n$.

We record the unary restrictions to control all normalizations in the cubic division. The $q$-Hecke formula at modulus $p^m$, with its unique term divisible by $q$ removed, gives
$$
 M_{v,q}(X,0)=(a_q(v)-[q]_{\rm cyc}-[q]_{\rm cyc}^{-1})M_v(X).
                                                                         \tag{7}
$$
At the other restriction, summing the $p-1$ allowed $p$ labels at level $pq$ in (1) gives
$$
 M_{v,q}(0,T)=(1-[p]_\Delta/\alpha)(1-[p]_\Delta^{-1}/\alpha)
                                                            \theta_{v,q}.
                                                                         \tag{8}
$$
Indeed the first path sum over lifts of $b\bmod q$ is $a_p\lambda_v(b/q)-\lambda_v(pb/q)-\lambda_v(p^{-1}b/q)$. The second is $(p-1)\lambda_v(b/q)$. Using $a_p=\alpha+p/\alpha$ gives (8). In this formula $\theta_{v,q}$ is the actual even modular-symbol element at conductor $q$. Choose the integral period normalization of $f$ used in the [original integer](../notes/2026-12-13-one-integer-at-each-split-prime-reads-all-usual-primary-lengths-to-the-full-first-invariant-factor-of-the-reduction.md), absorbing its fixed rational scale in $C_{p,d}$. Then $H=[T^2]\theta_{f,q}\bmod n$ is exactly its binomial reading $\sum_j\binom j2 F(g^j/q)\bmod n$, with $g$ mapping to $1+T$.

The original rank-two cyclotomic series $M_f(X)$ vanishes at least twice at zero by ordinary CM main-conjecture divisibility and the two independent points. The constant of $\theta_{f,q}$ is zero and its linear coefficient vanishes modulo $n$. For the latter one can also use the functional equation of the sign-positive even Mazur–Tate element and its zero constant; inversion acts by minus one on $I/I^2$. The rank-one cyclotomic derivative $M'_h(0)$ is nonzero. In the good ordinary analytic rank-one CM case this follows from the $p$-adic Gross–Zagier formula and Bertrand's nonvanishing of the canonical height of a nontorsion point. One may choose an additional imaginary quadratic field splitting $p$ and the old bad places with nonzero rank-zero companion center, take the usual cyclotomic factorization over that field and its nontorsion Heegner point. All ordinary Euler factors there are nonzero. See also the discussion of the CM cyclotomic derivative and the two height formulas in [Bertolini, Darmon and Prasanna, $p$-adic Rankin $L$-series and rational points on CM elliptic curves](https://dept.math.lsa.umich.edu/~kartikp/research/bdp2.pdf) and [Bertolini, Darmon and Venerucci, Section 1.3](https://www.esaga.uni-due.de/f/massimo.bertolini/publications/BDV-Final.pdf).

In the tangent polynomial ring modulo $n$, write the degree-two part of the original factor and the degree-one part of the companion as
$$
          A_0X^2+B_0XT+C_0T^2,\qquad D_0X+E_0T .
$$
Their lower parts vanish, by (7), (8), and the two zero complex centers. Both $a_q(f)$ and $a_q(h)$ are zero, so
$$
          D_0=-2M'_h(0)\ne0,\qquad C_0=(1-\alpha^{-1})^2 H\pmod n.
$$
The first equality gives an actual $p$-adic number before reduction. The Euler constant in the second is a unit for all sufficiently large ordinary primes of the original curve. Indeed anomalous ordinary primes in this range would have $a_p=1$ by Hasse; the rational point $(0,15)$ of order three rules this out since it injects on reduction and $\#E(\mathbf F_p)=p$ would be prime to three.

Let $c_{30},c_{21},c_{12}$ be the three corresponding cubic coefficients recovered from (6). Multiplication of the two tangent polynomials gives $c_{30}=A_0D_0$, $c_{21}=A_0E_0+B_0D_0$, $c_{12}=B_0E_0+C_0D_0$. Hence
$$
 D_0^3(1-\alpha^{-1})^2 H\equiv
          D_0^2c_{12}-D_0E_0c_{21}+E_0^2c_{30}\pmod{p^a}.              \tag{9}
$$
No division by $E_0$ occurs. With normalized inputs this costs at most $3v_p(D_0)$ digits, independent of the auxiliary prime and depth. The source periods, the Hida normalization constant and any fixed integral clearings are the same at all conductors for fixed $p,d$. The [complete determinant law for $H_q$](../notes/2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md) then applies with its fixed convention for the quadratic reading. Formula (9) recovers the original reading from genuine Hida–Rankin functions. To prove new primary finiteness by this formula still requires a nonzero value of its indicated combination, or an independent geometric bound forcing one.
