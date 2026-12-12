# R2685 — A single rational scale for the entire physical cross correlation and its exact opposite content

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-single-rational-scale-for-the-entire-physical-cross-correlation-and-its-exact-opposite-content.md)。以下保留全部证明正文。

# A single rational scale for the entire physical cross correlation and its exact opposite content

Keep the degree-$90$ physical sections $C=s_{225}$ and $V=a_{5625}/a_{5625}(0)$, the integral clearing factor $J_0$, and the actual integral group ring $B_n=B_{p,n}$ of [the unsquared sigma calculation, (1)](../notes/2026-12-12-a-denominator-free-rational-integer-from-the-unsquared-theta-sections-recovers-the-full-first-derivative-valuation.md). Work over $K=\mathbf Q(\sqrt{-3})$ with the ordinary split primes $p=\pi\bar\pi$, marking the place $(\pi)$. Use $A=E_{225},R=E_{5625}$ and the ordinary root $\alpha$ of $D=E_9$, so $(\alpha)=(\bar\pi)$. Let $T_n$ be the centered cubic orbit of [the global coefficient-nine square](../notes/2026-12-12-one-bounded-coefficient-nine-table-is-a-rationally-calibrated-square-root-of-the-actual-mixed-robert-spectrum.md), with the same angular orientation. Write $\mathcal V$ for coefficient inflation (group-ring transfer) from the preceding cyclic quotient. At depth zero take $T_0=B_0=0$.

There is a **fixed** $d\in\mathbf Q_{>0}$ and one sign $\epsilon_p$ for each sufficiently large split $p$ such that for every $n\ge1$ there is a global equality
$$
          B_n=\epsilon_p d\,\alpha^n H_n,\qquad
          H_n=\alpha T_n-\mathcal V T_{n-1}\ \in\mathcal O_K[C_{p^n}].
                                                                    \tag{1}
$$
Thus, even before deleting any imprimitive Fourier components,
$$
       B_n+\mathcal V B_{n-1}+\cdots+\mathcal V^{n-1}B_1
                       =\epsilon_p d\,\alpha^{n+1} T_n.              \tag{2}
$$
The opposite content (minimum $(\alpha)$-valuation among the coefficients) of $B_n$ is at least $n$, and equals $n$ for $n\ge3$. Its marked content is zero for $n\ge2$. In particular the complex absolute values of its individual coefficients are $\ll(p-1)p^{(n+1)/2}$.

For the actual linear moment $m_n=\sum_{j=0}^{p^n-1}j[g^j]B_n$, put $t=v_\pi U_C'(0)$. There is an additional entire power in the opposite direction:
$$
     \alpha^{2n}\mid m_n,\qquad
     M_n=m_n/\alpha^{2n}\in\mathcal O_K,\qquad
     M_n\equiv J_0^2\alpha^2 U_V(0) U_C'(0)\pmod{\pi^n}.            \tag{3}
$$
In particular $M_{n+1}-M_n\in(\pi^n)$ and
$\min(n,v_p N_{K/\mathbf Q}(M_n))\ge\min(n,t)$.
The full precision is at $(\pi)$ itself: $\min(n,v_\pi M_n)=\min(n,t)$. There is no assertion that taking the norm must preserve equality.

## Removing the possible finite Frobenius phase

First allow the two connected Euler scalars $e_C,e_V$ of [the cylinder calculation, (1)–(2)](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) to be unspecified roots of unity. Put
$$
        \beta=\bar\pi^2/(e_C e_V),\qquad Z=U_C U_V^*.
$$
By the unsquared sigma calculation, $B_n=J_0^2\beta^{n+1}Z|_n$. Here star inverts the variable only. In fact $\beta\in K$: project $B_3$ down one step and compare with $B_2$, nonzero by the cubed-conductor theorem. Both arrays have coefficients in $K$. As $\beta$ is a root of unity times $\bar\pi^2$, $\beta\bar\beta=p^2$. By the coefficient-nine square the stabilized measure $\mathscr T$ is a scalar unit times $Z$. Consequently for $h=n+1$
$$
 B_n=c_p(\beta/\alpha)^h (T_n-\alpha^{-1}\mathcal V T_{n-1})       \tag{4}
$$
with $c_p$ independent of $n$ and a unit at the marking. Comparing nonzero coefficients at $n=2$ shows $c_p\in K^\times$.

We determine this scalar's reality and the precise Euler product by going to the **other** place. Write dagger for simultaneous coefficient conjugation and inversion. For every primitive character $\eta$ of order $p^n$ one has
$$
                  B_n(\eta)=(p/\bar\beta)^h B_n^\dagger(\eta).       \tag{5}
$$
Here is a direct calculation. At $(\bar\pi)$ the points $[a]Q$ used in $B_n$ are connected. Take a common multiplicative formal marking there, sending $Q$ to a primitive $\zeta_{p^h}$. For either section $S=C,V$, its values are the additive Fourier evaluations $\int\zeta_{p^h}^{a x}\,d\mu'_S(x)$ for the corresponding physical measure in this marking. This is the definition of the Amice transform in the connected sigma frame. In the sum with primitive weight $\eta(a)$, summing over $a$ gives zero off the units $x$ and the Gauss factor times $\eta^{-1}(x)$ on the units. The second section has the inverse weight. Their Gauss factors multiply to $p^h$ because $\eta(-1)=1$. Their remaining product is the opposite unit cross correlation evaluated at $\eta^{-1}$. Its conversion to the finite algebraic array uses the cylinder formula at the other place, with scalar $J_0^2\bar\beta^h$. Indeed the sections are rational in the same reduced frame, and conjugating the original cylinder identity exchanges the lines and the two Euler products. One may transport the original marking by conjugation, or dilate both unit coordinates simultaneously, which leaves the cross correlation unchanged. Its algebraic array is precisely $\bar B_n$ by equivariance and independence of the chosen common generator. The $J_0^2$ cancels. This proves (5) as an algebraic identity.

At a primitive character, (4) omits the transfer. Since $T_n^\dagger=T_n$, substituting (4) in (5) gives
$$
                   (c_p/\bar c_p)(\beta/\alpha^2)^h=1
$$
on every nonzero orbit. Apply this at $h=3,4$, both nonzero by [the native norm theorem](../notes/2026-12-12-a-nonzero-conductor-p-cubed-central-norm-with-exact-study-valuation-four-times-the-original-ordinary-weierstrass-degree.md). Thus $\beta=\alpha^2$ and $c_p\in\mathbf Q^\times$. This already proves (1) with a rational scalar at each $p$.

## Absolute scale at every split prime

We give the local normalization since an unremoved factor $1-p^{-1}$ here would change the assertion. In the physical rows, let
$$
            F_S(\eta)=\sum_{x\in(\mathbf Z/p^h)^\times}
                     \eta(x) S_{\bar\pi}([x]Q).
$$
For each row, the product $|F_S(\eta)F_S(\eta^{-1})|^2$ is a fixed positive constant times
$$
         p^{2h}L_K(\bar\psi_E\eta,1)L_K(\bar\psi_E\eta^{-1},1),
                      \qquad (S,E)=(C,A),(V,R).                    \tag{6}
$$
Using the pair removes the choice of direct or inverse torus labeling.

In detail, use [Yang, (2.17), Theorem 2.15 and the local integral in the proof of Theorem 2.15′](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf#page=24) with the two [fixed scalar-five rows](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md). The physical identification with the translated unit vectors is [the split Weyl calculation, §1](../notes/2026-12-11-a-single-split-ray-logarithm-with-its-exact-sign-at-every-auxiliary-depth.md) with displacement denominator $p^h$. Indeed use lifts $(\pi/\bar\pi)^h b\Omega$ with $b$ integral and a unit at $(\bar\pi)$, clearing the fixed old conditions in the rational Weyl lift. The exponent in the opposite coordinate has valuation at least $h$, so the alternating phase is trivial. Their squared lengths in lattice-generator units are integers, giving exactly the sigma values by the cylinder calculation (5). The vacuum translation at $p$ is $\mathbf1_{\mathbf Z_p}(y+x/p^h)$ up to a common unit rescaling of $x$. The latter has no absolute effect. The old vectors and their archimedean scales have not changed. The norm-one torus has representatives integral at all finite places by class number one, so for these unit eigenvectors the global projected value is evaluation at one times the fixed volume. The new angular character is trivial locally at every old nonsplit place.

Normalize local unit volume to one and the vacuum to squared norm one. For an unramified split vacuum, if $z$ denotes the unitary local parameter including the torus character, the raw local inner product integral is
$$
       \sum_{j\in\mathbf Z} p^{-|j|/2} z^j
            =\frac{1-p^{-1}}{(1-z/\sqrt p)(1-z^{-1}/\sqrt p)} .
$$
Indeed the support intersection of the vacuum with its dilation has precisely that normalized matrix coefficient without $z^j$. Thus the unramified normalization is the two local $L$-factors times $1-p^{-1}$. For the primitive translate sum, the support has valuation $-h$, its squared norm is $\varphi(p^h)$, and only the unit shell contributes, with inverse character canceled. This is also the repeated split local computation in [the ordinary point calculation](../notes/2026-12-11-the-repeated-prime-shell-at-its-own-study-prime-and-the-integral-ordinary-point-quotient.md). The local ramified $L$-factors are one. The normalized extra factor at $p$ is exactly $\varphi(p^h)/(1-p^{-1})=p^h$ for each squared absolute value. This proves (6).

Now $B_n(\eta)=J_0^2 F_C(\eta)F_V(\eta^{-1})$. Multiply the squared absolute values at $\eta,\eta^{-1}$ and compare (6) with the two Waldspurger identities for $T_n$ in the coefficient-nine square. The ratio of the products for $B_n$ and $T_n$ is a fixed positive constant times $p^{2h}$. On the other hand (4) gives $|c_p|^4p^{2h}$. Taking $h=3$ makes all factors nonzero. Hence $|c_p|=d$ is fixed, and rationality proved above supplies (1). Summing the inflated identities telescopes to (2). The complex coefficient bound follows from the fixed-fiber bound on $T_n$ and $|\alpha|=\sqrt p$.

## Exact content and an integral linear reading

The operator $H_n$ has projection $\alpha H_{n-1}$ by stabilization. At the marked place $H_n=\alpha^{n+2}\mathscr T|_n$. The residual degree of $\mathscr T$ is $\lambda_p$ by its unit scalar comparison with $Z$. By [the cubed-conductor bound](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md), $\lambda_p<p^2$ for all large $p$. Thus $H_n$ has some marked unit coefficient for $n\ge2$, since the residual projection truncates at degree $p^n$. Also $T_i$ has some marked unit coefficient for every $i\ge2$: its primitive value has valuation $\lambda_p/\varphi(p^i)<1$ by the sharper bound $\lambda_p\le(1/2+o(1))\varphi(p^2)$ and ordinary stabilization. As $T_i^\dagger=T_i$ this holds at the opposite place too. Reducing $H_n$ modulo $(\alpha)$ leaves $-\mathcal V T_{n-1}$, nonzero for $n\ge3$. Formula (1) gives the content assertions.

Write $z_i=\sum_j j[g^j]T_i$. At the opposite place the unit root is $\bar\alpha$. The same adjacency proof with this unit root produces a bounded integral stabilization there. Its linear coefficient $u$ gives
$$
           z_i\equiv\frac{\bar\alpha^{i+2}}{\bar\alpha-\alpha}\,u
                                 \pmod{\alpha^i}
$$
by the same induction as in the coefficient-nine square, independently of the value of $u$. Thus $z_n-\bar\alpha z_{n-1}\equiv0\bmod\alpha^{n-1}$. The actual integer-representative linear moment of $\mathcal V T_{n-1}$ equals $p z_{n-1}$ exactly, because the extra common summand multiplies the zero mass. By (1),
$$
               m_n=\epsilon_p d\,\alpha^{n+1}(z_n-\bar\alpha z_{n-1}).
$$
This proves the first two assertions of (3), since $d$ is a $p$-unit and $m_n$ is already a global integer in $K$. Finally $B_n=J_0^2\alpha^{2n+2} Z|_n$ at the marking. Taking its first coefficient modulo $\pi^n$ gives the remaining assertion. Thus after the complete forced opposite division, $M_n$ is an integral approximation at the marked prime with $|M_n|\ll(p-1)p^{(3n+1)/2}$. The condition $M_n\notin(\pi^n)$ at some depth is equivalent to finiteness of the entire usual primary by the unsquared sigma calculation. It still needs to hold for infinitely many distinct primes.
