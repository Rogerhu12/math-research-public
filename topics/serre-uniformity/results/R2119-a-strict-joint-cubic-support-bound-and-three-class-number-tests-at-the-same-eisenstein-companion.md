# The joint cubic support at the same Eisenstein comparison, and three one-sided tests using the actual three-division modules

Let $E/\mathbf Q$ be non-CM, $J=j(E)$, $[\Delta_E]=[-3]$, and $M=\mathbf Q(\sqrt{-3})$. Let $N>1$ be a product of powers of distinct actual nonsplit-normalizer primes $p>37$, each at an attained depth and with rotation field $M$. Suppose that the **same** curve $A/\mathbf Q$ of invariant zero satisfies $E[N]\simeq A[N]$ as Galois modules. For an individual $p^h$ such an $A$ exists by [the three fixed Frobenius traces theorem](R2119-three-fixed-frobenius-traces-with-arbitrary-eisenstein-cubic-support.md). For a composite $N$ this is an explicit common-comparator assumption. Define the squarefree integers
$$
 U=\prod_{\substack{q\ge5,\ v_qJ>0\\3\nmid v_qJ}}q,\qquad
 T=\prod_{\substack{q\ge5,\ v_qJ<0\\3\nmid v_qJ}}q.
$$
All constants below are effective. There are absolute $c_0,c>0$ such that
$$
                         UT\ \ge\ c_0 N^{2+c}.                       \tag{1}
$$
This includes the case $E[2N]\simeq A[2N]$, any denominator and any positive cubic support. If $T=1$, it gives the same estimate on the **positive** support alone. At a coefficient prime $p\mid U$ it gives $(U/p)T\ge c_0N^{2+c}/p$. A coefficient prime is potentially good and never divides $T$.

The previous [four-cycle argument](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md) gives $N^2\ll UT\log^5(3UT)$ under this discriminant hypothesis, using the negative-sign four-cycles. Here a **positive-sign** double transposition also forces an unequal integral trace because the given invariant-zero curve carries a rational three-isogeny. Detecting both with a different degree-three representation yields the strict gain in (1). The [two-torsion comparison theorem](R2119-a-strict-fourth-power-positive-support-bound-or-the-same-eisenstein-companion-at-twice-the-original-level.md) already gives $U\gg N^{4+c'}$ outside a common $E[2N]\simeq A[2N]$. We give additional conclusions inside this common branch, directly on the three-lines of these very two curves.

Write $A:y^2=x^3+d_A$, $\Delta_E=-3s^2$, and $z=c_6/(72s)$. In the common branch there is $\delta\in\{1,-1\}$ with
$$
         J=1728(1-z^2),\qquad [d_A]=[J(z+\delta)]
                                      \quad\text{in }\mathbf Q^\times/\mathbf Q^{\times3}.
                                                                    \tag{2}
$$
Set $\alpha=\kappa_J$, $\beta=\kappa_{4d_A}$, where $\kappa_x$ is the cubic character of $M(\sqrt[3]x)/M$, with a fixed root-of-unity convention for all $x$. If $J$ is a cube, $N$ is absolutely bounded by R2040. The exceptional cubic coincidences in the next test are exactly
$$
 \beta=1\ \Longleftrightarrow\ [d_A]=[2],\qquad
 \beta=\alpha\ \Longleftrightarrow\ [z+\delta]=[2],\qquad
 \beta=\alpha^{-1}\ \Longleftrightarrow\ [z-\delta]=[4].
                                                                    \tag{3}
$$
The first case forces $U=1$ and the latter two force $T=1$. These coincidences do not affect (1).

In the other cases let the four lines of characters be indexed by
$$
          0=\alpha,\qquad b=\beta,\qquad +=\alpha\beta,\qquad -=\alpha/\beta
$$
(an index here denotes a pair of inverse nontrivial characters). They are distinct. Their rational conductor supports away from $6$ are
$$
                u_0=UT,\quad u_b=U,\quad u_+=TU_+,\quad u_-=TU_-,
            \qquad U_+U_-=U,\quad (U_+,U_-)=1.                     \tag{4}
$$
For each of $j=b,+,-$ define
$$
        H_b=20+UT^2,\qquad H_+=20+UTU_-,\qquad H_-=20+UTU_+ .
$$
Delete every rational prime dividing $6UT$ in all series. For each index $i$ put $l_i=L_M^*(1,i)$. Then for **each** of the three choices $j$ and every fixed $0<\eta<1$ there exist constants $c_\eta,C_\eta>0$ such that
$$
       l_j\le(2-\eta)l_0 \quad\Longrightarrow\quad
                  H_j\ \ge\ C_\eta N^{4+c_\eta}.                  \tag{5}
$$
The three implications hold for the same original $N,A,E$. For example, if $UT^2$ is below the bound for $j=b$, the actual pure cubic field $\mathbf Q(\sqrt[3]{4d_A})$ has deleted residue more than $2-\eta$ times that of $\mathbf Q(\sqrt[3]{J})$. If both $T=1$ and $U_-=1$, the tests with $j=b,+$ have scale $20+U$. There is no hypothesis concerning a central value, a factorization of $p+1$, the number of pole primes, or the sizes of their individual valuations. The comparison of residues in (5) is a genuine condition. We do not use the reverse three-line discrepancy to infer unequal integral traces.

## 1. A degree-three detector with a fixed lower bound on its positive Euler mass

We first prove (1). For noncube $J$ the projective three-division field of $E$ has full group $S_4$ on its four lines. Its sign is $\chi=\chi_M$ and its three partitions have splitting field $M(\sqrt[3]{J})$. These are the residual image and cubic resolvent in [R2040, §§1–2](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md). Let $r$ be its permutation representation on three partitions and $\sigma$ its four-line standard representation. The traces, in the order identity, transposition, double transposition, three-cycle, four-cycle, are respectively
$$
                 (3,1,3,0,1),\qquad(3,1,-1,0,-1).
$$
At an unramified prime evaluate this table also on all powers of Frobenius. It follows by taking the logarithm of each local Euler factor and exponentiating that the rational coefficients of $A_0^*(s)=L^*(s,r)$ are nonnegative, those of $B_0^*(s)=L^*(s,\sigma)$ are bounded in absolute value by them, and the factors coincide at every identity, transposition, or three-cycle. Here $A_0^*=\zeta^* L_M^*(\alpha)$, with a single simple pole since $\alpha$ is nontrivial. The star always deletes $6UT$.

For $q\ge5$ the discriminant sign assumption eliminates any positive odd valuation of $J-1728$. R2040 §1 then shows that the only nontrivial projective three-division inertia away from six is a three-cycle at primes dividing $UT$. Its fixed subspace in each of $r,\sigma$ has dimension one. At $2,3$ all local Galois extensions involved have bounded degree and hence bounded different exponents. The two Artin conductors are $\ll (UT)^2$. The standard $\sigma$ is the induction of a nontrivial character of the order-eight partition stabilizer over its cubic fixed field, as in R2040. Its Hecke $L$-function is entire. The argument does not apply this single-pole calculation on the $D_8$ branch. There $J$ is a cube, $UT=1$, and R2040 gives an absolute bound on the entire $N$.

For clarity set $H_0=20+UT$, $X=H_0^{1+e}$, $0<e<1/20$. Take one nonnegative smooth function $w$ supported in $(1/2,1)$ of positive integral. The smoothed sums of the two series are respectively
$$
      \widehat w(1)\rho X+O_e(XH_0^{-c_e}),\qquad O_e(XH_0^{-c_e}),
           \qquad \rho=\operatorname{Res}_{s=1} A_0^*(s).
$$
Indeed shift to $\Re s=-1/\log H_0$ in the primitive degree-three functional equations, as in R2040 §2. The conductor cost is $O(H_0)$, the opposite absolutely convergent line costs $O(\log^3 H_0)$, and Stirling's polynomial bound is absorbed by the rapidly decreasing Mellin transform. The full finite deletion on that line costs $H_0^{o(1)}$, since each removed factor is bounded by $(1+q^{1/\log H_0})^3$, and $\omega(6UT)=O(\log H_0/\log\log H_0)$. Thus the error is $\ll_e H_0^{1+e/2}$. Any bounded initial range of $H_0$ can alternatively use R2040.

At every undeleted $g$ and every power one has $\operatorname{tr}r(g)\ge(1-\chi(g))/2$. Let $s_x=1+1/\log x$, $z_0=X^\lambda$, $y=X^{1-\lambda}$, $0<\lambda<1/4$. The positive Euler logarithm therefore dominates **differences** across $[s_X,s_{z_0}]$ of half the logarithm of $\zeta^*/L^*(\chi)$. Since $\chi$ is the one fixed quadratic character of conductor three, the ratios for this last quotient give
$$
       A_0^*(s_{z_0})\le 2\sqrt\lambda\,A_0^*(s_X),
       \qquad A_0^*(s_X)\le C\rho\log X,\qquad
       \rho\gg(\log H_0)^{-C}.                                    \tag{6}
$$
The second and third assertions use the uniform near-one logarithmic derivative for a **nonreal** cubic Hecke character over $M$ from [the strict fourth-power theorem, §3](R2119-strict-fourth-power-growth-of-the-positive-cubic-support-or-first-dyadic-pole-layer.md). At $1+1/\log H_0$ its absolute Euler product bounds its inverse by $O(\log^2 H_0)$. The derivative is $O(\log H_0)$ on the interval to one. The removed factors have logarithmic derivative $O((\log\log H_0)^2)$ and product or inverse at one bounded by a power of $\log H_0$. In the first inequality the threshold on $H_0$ may depend effectively on $\lambda$; the displayed leading constants are independent of $e,\lambda$.

Suppose every undeleted prime at most $y$ has its Frobenius in one of the three classes where the full factors agree. A difference in the sums through $X$ is supported on an integer divisible by a detected prime $q>y>\sqrt X$ to the first power. Its cofactor $v$ is at most $z_0$. Chebyshev's bound, the bounded local coefficient at $q$, and $\log(X/v)\ge(1-\lambda)\log X$ bound the sum of the absolute differences by
$$
  C {X\over\log X}\sum_{v\le z_0}{a_0(v)\over v}
       \le C'{X\over\log X}A_0^*(s_{z_0})
       \le C''\sqrt{\lambda}\,\rho X ,
$$
where $a_0(v)$ are the coefficients of $A_0^*$. Fix $\lambda$ to make this smaller than half the main term and then fix $e$ small enough that $\theta=(1+e)(1-\lambda)<1$. Thus there is an undeleted prime, at most $H_0^\theta$, whose Frobenius on the four true lines of $E[3]$ is a four-cycle or double transposition.

## 2. The same curve at the split detector and the negative-sign detector

At a four-cycle $q$ is inert in $M$. A lift on $E[3]$ has nonzero trace since a trace-zero matrix has scalar square. A potentially multiplicative curve at this $q$ would have trace $\pm(q+1)=0\bmod3$, so $E$ is potentially good. Preserve an arithmetic Frobenius lift $w$ in a totally ramified good extension: after quotienting by the kernel of the finite inertial action, $w$ defines a section of the residual $\widehat{\mathbf Z}$, whose fixed-field construction gives such an extension exactly as in R2040 §3. Here and below this works for a joint finite inertia kernel of $E,A$ when both are potentially good. The true integral trace $a_E$ on the prime-field good special fiber is nonzero. It excludes a coefficient prime $q\mid N$ since that prime is potentially supersingular, with trace zero over $\mathbf F_q$ for $q>37$. Then the outside-normalizer trace is zero modulo all of $N$ simultaneously, so $N^2\le4q$.

At a double transposition $q$ splits in $M$, so $q\nmid N$. The projective involution on $E[3]$ has trace zero. Indeed for a nonscalar matrix whose square is scalar this follows from Cayley–Hamilton. On $A$, the rational kernel $x=0$ gives a rational $3$-isogeny, so the two diagonal characters on $A[3]$ at the lift have product $q=1\bmod3$ and values in $\mathbf F_3^\times$. Their sum is nonzero modulo three. If $E$ is potentially good, use the same totally ramified good extension for both curves. Their integral traces are unequal and congruent modulo $N$, giving $N^2\le16q$. At any potentially multiplicative split prime the Tate line is primitive at every $p^h\mid N$. A Cartan element over an unramified quadratic order preserving that line is scalar modulo $p^h$. On the given $A$ the ordinary Frobenius $\pi=(t+v\sqrt{-3})/2\in\mathcal O_M$ has norm $q$. Scalarity at all these factors implies $N\mid v\ne0$, and $4q=t^2+3v^2\ge3N^2$. Equivalently in the double transposition case such a Tate lift is already impossible because $\pm(q+1)\ne0\bmod3$. This proves $N^2\le16H_0^\theta$ in all cases, and (1) follows.

## 3. Four explicit cubic fields

It remains to prove (3)–(5). In this section assume the full isomorphism $E[2N]\simeq A[2N]$. The two-division comparison theorem gives $[d_A]=[c_6+72\delta s]$. From $J=c_4^3/(-3s^2)$ one gets $[J]=[72s]$; the discriminant identity gives $J=1728(1-z^2)$. This proves (2). The three-partition resolvent for $E[3]$ gives $\alpha$ up to inversion, while the three roots other than the distinguished kernel on $A[3]$ satisfy $x^3=-4d_A$ (division polynomial $3x(x^3+4d_A)$). Consequently their cubic action over $M$ gives $\beta$ up to inversion. Rational cube classes inject over $M$, by the degree-two norm. Evaluating $[4d_A]=[4J(z+\delta)]$ gives all the equivalences in (3), using $[J]=[(z+\delta)(z-\delta)]$. The character $\alpha$ ramifies at primes above every $q\mid UT$ and no other $q\ge5$ by local Kummer theory. The ramification of $\beta$ away from six is exactly that of the common two-division character $\kappa_{d_A}$, hence all primes above $U$, by the two-division theorem. At a prime of $U$ both cubic inertia characters are nontrivial. Exactly one of their product and ratio cancels on inertia. At a split prime its conjugate makes the same cancellation since both characters are anticyclotomic. At a prime above $T$ there is no cancellation in either combination. This proves (4), shows both special cases of (3) have the asserted supports, and exhibits the four distinct lines outside those cases. All remaining conductor factors over $2,3$ are bounded: each character takes values in $\mu_3$ over the fixed local fields.

At any undeleted split rational prime $q$, consider a lift such that $\alpha(\mathfrak q)=1$ and $\beta(\mathfrak q)\ne1$, for either $\mathfrak q\mid q$. This condition is independent of the orientation and is equivalent to $\alpha(\mathfrak q)=1,\ j(\mathfrak q)\ne1$ for each of our three indices $j$. We claim
$$
                           N^2\le 16q.                               \tag{7}
$$
For a potentially multiplicative $E$ use the split Tate argument above. Otherwise choose a common totally ramified good extension with the given Frobenius lift. The ordinary $j=0$ fiber of $A$ has full CM order $\mathcal O_M$ and its action on $A[3]$ is multiplication by $\pi=(t+v\sqrt{-3})/2$ on a free rank-one $\mathcal O_M/3$-module. Its projective action on the three nonkernel lines is a three-cycle, so it is nonscalar, forcing $3\nmid v$. In particular $v_3(4q-t^2)=v_3(3v^2)=1$. The action on $E[3]$ has permutation in the kernel $V_4$ of the three-partition representation. If its integral trace equalled $t$, its reduction modulo three would be nonzero because $q$ splits and $A$ has a rational three-isogeny. The only remaining $V_4$ case is the projective identity. But for any matrix scalar modulo three, its discriminant $(a-d)^2+4bc$ is divisible by nine integrally over $\mathbf Z_3$. This contradicts $v_3(4q-t^2)=1$. The traces cannot be equal, and comparison modulo $N$ proves (7). In reverse at a split prime of $\alpha\ne1,\beta=1$ the ordinary endomorphism order of the $E$-fiber need not be maximal at three, so we do not infer (7) from those labels.

## 4. A one-sided inequality on all coefficients, and the residues it forces

For each nontrivial cubic line $i$ let $t_i(n)$ be the coefficients of its degree-two rational induction $L_M^*(s,i)$. Define $A_i=\zeta_M^*L_M^*(i)$ with nonnegative coefficients $a_i(n)$ and residue $\rho_i=(\operatorname{Res}\zeta_M^*)l_i$. For a pair $0,j$ let $k,l$ be the remaining two lines. Write $B_{0j}=L_M^*(k)L_M^*(l)$ with coefficients $b_{0j}(n)$. The self- and mixed Rankin factor identities at every undeleted prime are exactly those in the two-division comparison theorem:
$$
 a_i(n)=\sum_{d^2v=n}t_i(v)^2,\qquad
 b_{0j}(n)=\sum_{d^2v=n}t_0(v)t_j(v),\qquad
                   |b_{0j}(n)|\le(a_0(n)+a_j(n))/2.                 \tag{8}
$$
Here $(n,6UT)=1$; coefficients vanish otherwise. Indeed the two induced representations have common determinant $\chi_M$ and their tensor has the two remaining inductions as summands. The usual local degree-two Cauchy identity includes the coefficient of $\zeta(2s)$, giving exactly the sums over squares in (8).

Suppose an integer $n$ has no prime factor that meets the detector of §3. At inert primes both induced local factors agree. At split primes either both are identity, both are nontrivial cubic rotations, or the $0$ representation is nontrivial and the $j$ representation the identity. In that last case $t_0(q^a)$ cycles $1,-1,0$ for $a=0,1,2\bmod3$, while $t_j(q^a)=a+1$. Hence for any $v\mid n$, either both local products have the same zero factor, or $t_j(v)\ne0$ and $r_v=t_0(v)/t_j(v)\in[-1/2,1]$. The negative endpoint also works for products: each negative individual ratio has modulus at most $1/2$ and all others modulus at most one. The quadratic $4r_v^2-2-2r_v=2(2r_v+1)(r_v-1)$ is nonpositive on this entire interval. Thus
$$
          D(n):=4a_0(n)-2a_j(n)-2b_{0j}(n)\ \le0
                        \quad\text{in the absence of a detector in }n.             \tag{9}
$$
For arbitrary $n$, $|D(n)|\le5(a_0(n)+a_j(n))$ by (8). This sign on **every** integer before the first detector is what pays for one-sided detection.

For the selected $j$ one has $H_j=20+\max(u_0,u_j,u_k u_l)$ by (4). Take $X=H_j^{1/2+e}$ with $e>0$ small. All four finite-order Hecke characters are nontrivial and nonreal over the one fixed $M$, including when one rational support is empty. The fixed-$M$ Burgess and hyperbola estimates [R2086, first proof](R2086-fourth-power-conductor-scales-from-the-original-cubic-and-four-cycle-detectors.md) used in the two-division comparison theorem give
$$
 \sum_{n\le X}a_i(n)=\rho_iX+O_e(XH_j^{-c_e})\ (i=0,j),\qquad
                 \sum_{n\le X}b_{0j}(n)=O_e(XH_j^{-c_e}).           \tag{10}
$$
To check the scale, in a sum with a nontrivial character $i$ its threshold is $\sqrt{u_i}\,H_j^{e/8}$, since the norm conductor is $\ll u_i^2$. The support of all deleted factors is $\ll H_j$, including factors of another character. The two mixed thresholds have product $\le H_j^{1/2+e/4}$, strictly below $X$. For the self sums the ideal count in $\mathcal O_M$ provides the independent short factor and the uniform $L$-tail at one in R2086. These are the separate main and mixed estimates; neither uses equality of the two residues. Each $A_i$ has nonnegative logarithmic coefficients dominating one half those of $\zeta_M^*$: at a split prime its logarithmic coefficient on the $j'$-th power is $2+2\Re i(\mathfrak q)^{j'}\ge1$ and the inert factors satisfy the same comparison. Therefore for every fixed $0<\lambda<1/4$ the analogues of (6) hold for $A_i$ and $\rho_i$ at this new $X$.

Under the premise $l_j\le(2-\eta)l_0$, (10) gives $\sum_{n\le X}D(n)\ge c(\eta)(\rho_0+\rho_j)X$, for sufficiently large $H_j$. If all detector primes exceed $X^{1-\lambda}$, (9), the absolute bound following it, and the same prime/cofactor counting as in §1 give instead $\sum_{n\le X}D(n)\le C\sqrt\lambda(\rho_0+\rho_j)X$. Choose $\lambda$ first in terms of $\eta$ and then $e$ so small that $(1/2+e)(1-\lambda)<1/2$. This proves the existence of the actual prime in (7) below $H_j^\theta$ for this $\theta<1/2$, and yields (5). For bounded $H_j$ the unconditional bound (1) absorbs the remaining cases.

Finally, if $F_i=\mathbf Q(\sqrt[3]{d_i})$ denotes the actual pure cubic field for the indicated rational radical, then $\zeta_{F_i}=\zeta L_M(i)$ by the three-point permutation representation. All four nontrivial fields have signature $(1,1)$ and only $\{\pm1\}$ as roots of unity. In particular every hypothesis in (5) is given by the finite-place corrected class number and regulator ratio
$$
 \frac{l_j}{l_0}
   =\frac{h(F_j)\operatorname{Reg}(F_j)/\sqrt{|\operatorname{disc}F_j|}}
          {h(F_0)\operatorname{Reg}(F_0)/\sqrt{|\operatorname{disc}F_0|}}
       \prod_{q\mid6UT}\frac{L_{M,q}(1,\alpha)}{L_{M,q}(1,j)} .
$$
This exact formula retains the asymmetric factors at the nontriple poles. The assertions do not give an unconditional strict fourth-power bound on $U$ throughout the common two-division branch. The strict unconditional bound (1) and the three tests (5) concern the same comparison at the entire original modulus.
