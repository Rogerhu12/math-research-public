# R1993 — The entire original angular class on the affine curve of coefficient 144 and the sharp elliptic denominator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-entire-original-angular-class-on-the-affine-curve-of-coefficient-144-and-the-sharp-elliptic-denominator.md)。以下保留全部证明正文。

# The entire original angular class on the affine curve of coefficient 144 and the sharp elliptic denominator

The target curve is still \(E_{225}/\mathbf Q\), of rank two. We give an all-precision trace to the **fixed affine curve**
\[
                  E\setminus\{O\},\qquad E:y^2=x^3+144,
                   \qquad \omega=dx/(2y).
\]
In particular the only deleted point after this trace is the origin. At precision \(p^t\) the traced functions and differentials needed below are polynomials on this model of degree \(O(t)\), uniformly in the sufficiently large inert prime \(p\). There is an exact scalar test by two such series, the second a unit. We also give the exact denominator of the required one-dimensional functional for every pole bound on this curve. The input to the trace keeps the entire original angular logarithm. The degree bound concerns the output, and does not count the points over which trace is taken.

## The normalized physical input

Use [the coefficient-144 carrier](../notes/2026-12-10-the-rank-zero-coefficient-144-form-in-the-physical-moment-and-its-rational-winding-symbol.md), with the very same \(C=s_{225}\) and with \(R_*=a_{22500}/a_{22500}(0)\) in place of the unit frame \(B\) of [the full angular primitive](../notes/2026-12-11-the-full-angular-primitive-from-the-three-exact-backtracking-multiplicities-at-every-inert-prime.md). Use the corresponding table \(w_c^*\) with clearing integer \(D_*\), the logarithm \(l(Q)\), and the complete expansions
\[
 D_c^*=\sum_{p\nmid\alpha\beta}w_c^*(Q)l(Q)q^{NQ},\qquad
 \beta_*=-\frac{48D_*(p+1)\log_p(g_p)}{p\delta}F'(0).
\]
By (1) of the carrier calculation its quotient derivative is \(F'(0)\) itself. Let \(f\) be the normalized primitive form of \(E\) of conductor 243, \(f^0=f^{[30]}\) the fixed depletion at \(2,3,5\), and \(f_c^*\) its subseries on \(n\equiv c^2\bmod180\). In particular \(U f_c^*=-pV f_{c/p}^*\). From (2) there and the full primitive construction,
\[
                UD_c^*/p=\theta Z_c^*-\beta_* V f_{c/p}^*.         \tag{1}
\]

Here are details of the change of test in (1). The centered moment and limit are precisely those of the cited carrier, with the factor \(2\log_p(g_p)\) restored. The inert spherical identity used in the primitive proof is on the **whole** evaluation functional by the first supplement to [R1570](R1570-the-fixed-tame-weight-two-hecke-component-of-the-original-first-derivative.md). Thus it applies to each transported \(C\otimes R_*-R_*\otimes C\). The backtracking counts and the quotient \(H_R(Q)\) there are independent of the tensor. The ordinary theta proof uses only periodic old weights after this replacement. This gives the same primitive with the new limit \(\beta_*\mathbf f^*\). The polynomial approximation, trace bound and primitive estimate in [the uniform proof](../notes/2026-12-11-uniform-overconvergence-and-the-unprojected-supersingular-class-of-the-entire-original-angular-differential.md) likewise apply, since the old weight remains fixed in the harmonic sums. In particular \(Z_c^*\) is integral on the ordinary locus. Its reduction has at most simple supersingular poles. For this last assertion the double-pole argument for \(UD_c^*/p\bmod p\) uses the identical harmonic construction with \(w_c^*\). At a positive multiple of \(p\) both coordinates are units or neither is, so the norm division is unchanged. The Cartier pole bound for the harmonic numerator divided by \(A^{p+1}\) is independent of those old coefficients. The other term \(V f_{c/p}^*\bmod p\) has at most double poles by its \(p\)-power numerator over \(A^2\).

On the fixed fine tame curve \(X=X_1(N)\), enlarge \(N\) if necessary using only \(2,3,5\) so it is a multiple of 24300. Use the same operators as for the winding symbol,
\[
          A_0(\mathbf b)=\tfrac18\sum_{c\in(\mathbf Z/180)^\times} b_c,
             \qquad \mathcal E=\tfrac14(1+T_7/5)(1+T_{13}/2).
\]
Write \(Y=4\mathcal E A_0(U\mathbf D^*/p)\) and \(W=Vf^0\), viewing weight two as a differential. Then
\[
                            Y=dZ-\beta_* W .                       \tag{2}
\]
Indeed the average ignores the permutation \(c\mapsto c/p\), and (3) in the carrier proof gives \(4\mathcal E A_0(\mathbf f^*)=f^0\). On this average one may commute the prime-to-\(p\) Hecke operators with \(V\), by commuting the canonical quotient with the isogenies of degree 7 and 13 and retaining the tame marking. The function \(Z\) uses the corresponding pullbacks and traces on functions, so differentiation gives the same correspondence on differentials. In weight two the usual \(T_l\) on differentials is the sum of pullbacks over the cyclic \(l\)-quotients with their transported points, as follows also at the Tate cusp. Such tame correspondences preserve the supersingular divisor on reduction, are étale away from cusps on the fine level, and preserve the Hasse valuations near the supersingular points. In particular all the integrality and pole estimates just recalled are retained. At the cusps \(Z\) is regular, \(W\) is cuspidal by canonical pullback, and (2) gives regularity of \(Y\).

## A fixed map and a single deleted point

Choose a rational modular parametrization \(\pi_0:X_0(243)\to E\) with \(\pi_0^*\omega=c_0 f(q)dq/q,\ c_0\in\mathbf Q^\times\), using an isogeny if necessary. This is the usual [modular parametrization and differential normalization](https://www.imo.universite-paris-saclay.fr/~kestutis.cesnavicius/Manin-degree.pdf). Let \(\pi_d\) be its composite with the map \(z\mapsto dz\) to level 243 for \(d=1,4,25,100\), from \(X_0(N)\) and hence from \(X\). Form the sum in the group law of \(E\)
\[
          \pi=10\pi_1+5\pi_4+2\pi_{25}+\pi_{100},
          \qquad \Pi=[p+1]\circ\pi .
\]
Since \(a_2=a_5=0\), the depletion is \((1+2V_4)(1+5V_{25})f\); at three the coefficients on multiples already vanish. Pullback multiplies by \(d\) in the \(d\)-th degeneracy. Thus
\[
                     \pi^*\omega=10c_0 f^0(q)dq/q .                \tag{3}
\]
In particular \(\pi\) is nonconstant. Outside fixed exceptions it gives a finite morphism of smooth proper models, separable on the special fiber. This follows by spreading out and excluding the primes dividing its degree. The added multiplication map is finite étale at \(p\).

Every geometric supersingular point on \(X_0(N)\) is rational over \(\mathbf F_{p^2}\). Indeed the supersingular elliptic curve admits a model over that field with Frobenius \([-p]\), which preserves each cyclic tame subgroup. Equivalently the relative \(p^2\)-Frobenius on a supersingular elliptic curve has kernel \(E'[p]\), by connectedness and degree on the smooth curve, and differs from \([p]\) by an isomorphism, giving the same moduli assertion. By rationality and factorization of \(\pi\) its supersingular values lie in \(E(\mathbf F_{p^2})\). The trace at \(p\) of the target curve \(E\) is zero by CM, so its own \(p^2\)-Frobenius is \([-p]\). Consequently **all** the deleted points map to \(O\) after \(\Pi\), regardless of their fine markings.

On the tube of \(E\setminus\{O\}\) in the special fiber put
\[
                   \mathcal Y=\Pi_*Y,\quad
                   \mathcal W=\Pi_*W,\quad
                   \mathcal Z=\Pi_*Z .
\]
The full inverse image of this tube lies in the ordinary region on \(X\). Here traces on differentials are the usual field traces in the differential of a separating parameter. They commute with \(d\), also on the formal complement. We get
\[
                       \mathcal Y=d\mathcal Z-\beta_*\mathcal W.   \tag{4}
\]

We explain integrality including at ramified fibers. For the finite morphisms of smooth models above, trace on relative differentials is regular on the target for a regular source differential. It suffices to check codimension one by regularity of the target. On the generic fiber this is the trace of differentials of smooth curves in characteristic zero. In completed parameters \(u=z^r\) after extension and a unit change, the trace of \(z^i dz=z^{i-r+1}du/r\), \(i\ge0\), has no negative surviving exponent. At the generic point of the special fiber the morphism is étale by separability. This proves the integral assertion. It agrees with ordinary trace on the étale part, hence also commutes with differentiation everywhere. These sheaf maps apply modulo every power of \(p\) and after formal completion; reduction agrees with characteristic-\(p\) trace by the dense étale locus. The same assertions on functions follow from finite flat trace. Flatness here follows from finiteness between smooth relative curves of equal dimension with finite fibers.

At precision \(p^t\), each of \(Y,W,Z\) has poles bounded by \(k\mathcal S\) with \(k=36(t+3)\), for \(\mathcal S\) the simple lift of the supersingular divisor by \(E_{p-1}\), as in [the linear window](../notes/2026-12-11-a-linear-precision-window-for-the-full-native-angular-derivative-and-the-contracted-harmonic-input.md). For \(Z\) one can also use the Laurent estimate after the tame correspondence, or pull the integral sections back over the correspondence near the supersingular points. In the latter argument a lifted pole parameter may change by a unit and a multiple of \(p\); one can start with the smaller bound \(18(t+2)\) from the Laurent estimate. The extra \(t-1\) powers suffice by the argument below. The same applies to the differentials with the bound \(12(t+2)\) before the change of lift.

If \(u\) is an integral parameter at \(O\), then at a supersingular section with parameter \(z\) we have \(\Pi^*u=zB+pC\) with \(B,C\) integral in the completed ring. Thus \((\Pi^*u)^{k+t-1}\) is divisible by \(z^k\bmod p^t\). Multiplication and integral trace show that each traced object has poles only at \(O\), of order at most \(k+t-1\) at this precision. This does not assume that the chosen characteristic-zero lifts all map to \(O\). The same proof with \(t=1\) and the sharp reduction bounds gives
\[
        \mathcal Z\bmod p\ \text{constant},\qquad
         \mathcal Y,\mathcal W\bmod p\in
                       \langle\omega,x\omega\rangle .              \tag{5}
\]
Indeed a function with only a possible simple pole at the origin of an elliptic curve is constant. In particular the *entire traced differential* satisfies \(\overline{\mathcal Y}=-\bar\beta_*\overline{\mathcal W}\).

## A fixed rational functional with exact denominator

For an integral differential on this affine tube having the linear pole bounds just proved, use its unique expansion
\[
        \xi=\left(\sum_{n\ge0}a_n x^n+
                      y\sum_{n\ge0} b_n x^n\right)\omega .
\]
Indeed modulo every \(p^t\) the affine coordinate ring is free on \(1,y\) over the polynomial ring in \(x\); the respective pole orders of the monomials are \(2n,2n+3\), with no repetitions. The invariant differential is a local generator everywhere. The previous bounds give linear growth of coefficient valuations up to a fixed additive constant. The two analogous statements hold for functions.

Define the rational numbers and linear map
\[
       r_m=(-144)^m\prod_{i=0}^{m-1}\frac{6i+4}{6i+7},
                \quad r_0=1,\qquad
                    \mathcal B(\xi)=\sum_{m\ge0}r_m a_{3m+1}.      \tag{6}
\]
On polynomials the map takes \(x\omega\) to one, kills \(\omega\), and kills exact differentials. In fact \(d(x^n)\) has only the \(y\)-terms in the displayed frame. The remaining derivatives satisfy
\[
 d(x^j y)=\big((2j+3)x^{j+2}+288j x^{j-1}\big)\omega
                     \qquad(j\ge0),
\]
omitting the second term for \(j=0\). Only \(j=3i+2\) requires cancellation, and then it is exactly the recurrence in (6).

For every inert prime \(p>3\) and every bound \(B\ge2\), the least nonnegative integer \(h\) for which \(p^h\mathcal B\) is integral on the lattice of differentials with pole order \(\le B\) at \(O\) and regular elsewhere is
\[
                         h=\lfloor\log_{p^2}(B-1)\rfloor .         \tag{7}
\]
To verify this, count the multiples of \(P=p^j\), \(j\ge1\), in the numerator and denominator of (6). In each block of \(P\) consecutive indices the counts agree. When \(j\) is odd, \(P\equiv5\bmod6\); the first solutions for \(6i+4\) and \(6i+7\) occur respectively at \(i=(2P-4)/6\) and \(i=(5P-7)/6\). Thus the contribution to \(v_p(r_m)\) is nonnegative. For even \(j\) the first solutions are \((4P-4)/6\) and \((P-7)/6\); the cost is at most one, and only if \(P\le6m+1\). As \(x^{3m+1}\omega\) has pole order \(6m+2\), this proves the upper bound. For \(m=(p^{2h}-1)/6\) equality holds. For every \(j\le2h\), the remainder of \(m\) modulo \(P\) is \((P-1)/6\) for \(j\) even and \((5P-1)/6\) for \(j\) odd. Thus exactly one extra denominator occurs at each even \(j\), and both first indices are included at each odd \(j\). Larger \(j\) contribute nothing. This proves sharpness, including \(h=0\).

Consequently (6) converges on the traced differentials in (4), and \(\mathcal B(d\mathcal Z)=0\) by passage from polynomials. Indeed the valuations grow linearly while the denominator loss is logarithmic. Moreover for either \(\xi=\mathcal Y,\mathcal W\) and \(m\ge1\), every term \(r_m a_{3m+1}\) is divisible by \(p\) for all sufficiently large \(p\). For \(6m+1<p^2\) use (5) and (7). Otherwise the bound \(B_t=36(t+3)+t-1\) at precision \(t\) implies \(v_p(a_{3m+1})\ge t\) whenever \(6m+2>B_t\), and one may choose \(t>1+\lfloor\log_{p^2}(6m+1)\rfloor\) with this property for \(6m+1\ge p^2\) and large \(p\).

## A nonzero reference and the original criterion

The \(x\omega\) coefficient of \(\overline{\mathcal W}\) is a unit in the sense that it is nonzero. Indeed the Cartier operator \(\mathcal C\) sends \(\bar W\) to \(\overline{f^0(q)dq/q}\) on \(X\) by expansion, using rational coefficients and the rational model of the correspondence, with the conjugate marking if necessary. More explicitly \(f^0(q)dq/q=(10c_0)^{-1}\pi^*\omega\) descends to \(X_0(N)\), where its width-one cusp is rational, and \(W\) is the canonical \(V\) applied there and pulled back. Hence the Cartier calculation can be made on that curve first. Cartier commutes with the separable trace on the special fiber. This can be verified on the étale locus after splitting the cover, where trace is a sum and Cartier is natural under étale pullback. It follows that
\[
      \mathcal C\overline{\mathcal W}
          =\frac{\deg\pi}{10c_0}\,(p+1)\bar\omega\ne0.              \tag{8}
\]
Here \(\pi_*\pi^*=\deg\pi\), and \([p+1]_*\omega=(p+1)\omega\) by pullback and degree. The Cartier image of \(\bar\omega\) is zero by supersingularity. This proves the coefficient assertion by (5). Equivalently one can evaluate \(\mathcal C(x\bar\omega)\) from \(x(x^3+144)^{(p-1)/2}\); its coefficient of \(x^{p-1}\) is \(\binom{(p-1)/2}{(p-2)/3}144^{(p+1)/6}\), nonzero modulo \(p\).

We conclude from (4)–(8) that
\[
             \boxed{\displaystyle
                  \mathcal B(\mathcal W)\in\mathcal O^\times,
                    \qquad
               \beta_*=-\frac{\mathcal B(\mathcal Y)}
                                {\mathcal B(\mathcal W)} .}        \tag{9}
\]
Thus for the original \(E_{225}\), the whole usual \(p\)-primary group is finite precisely when \(\mathcal B(\mathcal Y)\ne0\). At the first digit it suffices to evaluate the \(x\omega\) coefficient in (5); for example this is the difference of the two values of \(\overline{\mathcal Y}/\bar\omega\) at any affine geometric points with \(x=1\) and \(x=0\), in that order. This uses traced sections, so even a ramified fiber requires no division by a zero differential in an individual branch. Neither nonzero values of separate branches nor the sharp denominator in (7) alone establish that this sum, or the full numerator of (9), is nonzero for infinitely many study primes.

## Direct evaluation without any varying reference column

There is also a direct trace before applying \(U\). Put
\[
       D=4\mathcal E A_0(\mathbf D^*)\,dq/q,\qquad
       \mathcal D=\Pi_*(D/p),\qquad
                          c_\pi=\deg(\pi)/(10c_0).
\]
With the terms \(a_n\) of a differential as in (6), define
\[
  s_m=(-144)^m\prod_{i=0}^{m-1}\frac{6i+2}{6i+5},\qquad
                    \mathcal A(\xi)=\sum_{m\ge0}s_m a_{3m}.
\]
Then
\[
               \boxed{\displaystyle
             \beta_*=\frac{p}{(p+1)c_\pi}\mathcal A(\mathcal D).}  \tag{10}
\]
Indeed \(\mathcal A\) sends \(\omega\) to one and \(x\omega\) to zero and kills derivatives by the same calculation, now with \(j=3i+1\). Before taking \(U\) the full primitive gives \(D=dP+\beta_* f^0(q)dq/q\). The trace of the last differential is \((p+1)c_\pi\beta_*\omega\) by (3). The functions and differentials before trace are overconvergent. More explicitly \(D/p\) is ordinary integral and has valuation at least \(-1\) on \(X(1/(10(p+1)))\) by the polynomial approximation of the uniform proof. Its pole bounds modulo \(p^t\) are \(O(p(t+1))\), also after trace by the parameter argument above. For \(P\) the same type of bound follows by dividing negative coefficients by their indices, using \(v_p(j)\le1+j/(p(p-1))\) for large \(p\); it suffices here to scale by a constant for integrality. Thus all traced expansions have the required exponential decay for each \(p\).

In fact on the lattice with pole order at most \(B\ge 2\) the exact denominator exponent for \(\mathcal A\) is
\[
                        \#\{j\ge1:j\text{ odd},\ p^j+1\le B\}.     \tag{11}
\]
For \(P=p^j\) and odd \(j\), the first numerator and denominator indices for \(s_m\) are \((4P-2)/6\) and \((P-5)/6\), so the loss can occur only for \(6m\ge P+1\). For even \(j\) the first indices are \((2P-2)/6\) and \((5P-5)/6\) and there is no loss. To attain \(h>0\) as counted in (11), use \(m=(p^{2h-1}+1)/6\). For \(j\le 2h-1\) its remainder modulo \(P\) is \((P+1)/6\) for odd \(j\), \((5P+1)/6\) for even \(j\). Each odd level then costs one and each even level costs zero. Higher levels give zero. This also establishes convergence and passage through differentiation in (10).

## The top coefficient at the first digit

The numerator in (10) has a particularly short replacement for its first digit. In the special fiber use the *actual* harmonic forms \(h_a,g_b\) and Hasse invariant \(A\) of [the weight-\(p+3\) pairing](../notes/2026-12-10-a-weight-p-plus-three-supersingular-pairing-for-the-original-inert-logarithm.md), and set
\[
      \Omega_c^*=\frac{\sum_{a,b} w_c^*(a,b)
          ((\theta^{p-2}h_a)g_b+g_a\theta^{p-2}h_b)}{A^{p+1}},
          \qquad
          \mathcal T=\Pi_*\,4\mathcal E A_0(\boldsymbol\Omega^*).
\]
This is a regular differential away from \(O\), with pole there of order at most \(p+1\). In its polynomial representation let \(a\) be the coefficient of \(x^{(p+1)/2}\omega\). Then
\[
     \boxed{\displaystyle
       a^{1/p^2}\binom{(p-1)/2}{(p-2)/3}\,144^{(p+1)/6}
                         =-(p+1)\bar c_\pi\bar\beta_* .}           \tag{12}
\]
To see this, the second Cartier image of \(\Omega_c^*\) is the reduction of \(-\beta_* f_{c/p}^*\) in differential convention. The expansion at every index divisible by \(p^2\) is that of \(D_c^*/p\) by the unit calculation already used for (1). The second coefficient root fixes its entries over \(\mathbf F_{p^2}\), and applying \(U\) to (1) gives the stated image. As usual the marking can be transported from the coefficient-conjugate cusp, or one can take the full average and correspondence before comparing the rational \(f^0\) on \(X_0(N)\). More explicitly, the equality at the cusp gives
\(\mathcal C^2\Omega_c^*=\mathcal C^2(\overline{D_c^*/p})\)
because the two differentials are compared at the very same marking and all the retained coefficients agree. In comparing to \(f_{c/p}^*\) after coefficient roots, the weight-two CM expansion is taken at the transported marking. The transport is common to all \(c\) and commutes with \(\mathcal E\). It disappears on \(f^0\), which comes from the rational cusp of \(X_0(N)\). Traces, tame pullbacks, and the rational scalars of the correspondence commute with Cartier. Thus \(\mathcal C^2\mathcal T\) is the right side of (12) times \(\bar\omega\).

On the affine curve, the \(y\)-terms have zero Cartier image by the degree bound. In applying Cartier to the remaining terms use \(x^n(x^3+144)^{(p-1)/2}\). Its degree is at most \(2p-1\), with equality only for \(n=(p+1)/2\). Hence the coefficient of \(x\bar\omega\) in the first Cartier image is exactly \(a^{1/p}\). Its holomorphic term dies on one more application and (8)'s explicit Cartier calculation gives (12).

In particular the first-digit test is precisely **attainment of pole order \(p+1\) at a single fixed origin** for this traced harmonic differential. Formula (10) tests the higher digits with the fixed rational weights \(s_m\), even if this top term is zero. Both traces still use the full marked numerator, whose nonvanishing for infinitely many primes is the remaining arithmetic issue.
