# R3622 — The integral Galois norm of the first CM orbit bounds the marked inverse Rubin valuation by one quarter of the totient asymptotically

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-integral-galois-norm-of-the-first-cm-orbit-bounds-the-marked-inverse-rubin-valuation-by-one-quarter-of-the-totient.md)。以下保留全部证明正文。

# The integral Galois norm of the first CM orbit bounds the marked inverse Rubin valuation by one quarter of the totient asymptotically

Fix $n=19$ or $37$, $K=\mathbf Q(\sqrt{-3})$ and an inert prime $\ell$. Put $L=\ell+1$, $J=\{1\le k<L:(k,L)=1,\ k\equiv1\bmod3\}$ and $d=|J|=\varphi(L)/2$. For every sufficiently large inert $\ell$ where the original marked inverse Rubin value is nonzero one has
$$
 \operatorname{corank}_{\mathbf Z_\ell}\operatorname{Sel}_{\ell^\infty}(F_n/\mathbf Q)
 \ \le\ \operatorname{ord}_0\mathcal R_{n,\ell}
 \ \le\ v_\ell(\mathcal R_{n,\ell}(\rho^{-1}))
 \ \le\ \frac14\varphi(\ell+1)
       +O\!\left(\frac{\varphi(\ell+1)\log\log\ell}{\log\ell}\right).            \tag{1}
$$
The [first-orbit nonvanishing theorem](../notes/2026-12-14-the-inverse-weight-of-the-true-rubin-measure-at-the-first-cm-isogeny-orbit-is-nonzero-for-density-one-inert-primes.md) gives a common relative density-one set for the two fixed curves. The estimate comes from an algebraic norm with uniformly bounded old denominators, the forced fractional valuations of *all* its factors at the same local place, and an archimedean mean square. It bounds the selected place, even though different angular conjugates can have different integral excess valuations there.

## Global normalization and the entire orbit over the CM field

Let $E_0$ be the original conductor-$27$ CM curve and choose a fixed algebraic invariant differential $\omega_0$, with complex period lattice $\Omega_0\mathcal O_K$. For $\alpha=\xi=\nu_n$ or $\eta=\nu_n^{-1}$ use the character $\Psi_{\alpha,\ell}^{(k)}$ and the old Euler deletions $N=3\cdot19\cdot37$ of the first-orbit theorem. Define
$$
              B_{\alpha,k}=\frac{\ell}{\Omega_0}
                                   L_{N\ell}(\Psi_{\alpha,\ell}^{(k)},1).
$$
A fixed common algebraic factor in the convention for the old weight-one Eisenstein series may equivalently be included. We specify the lattice convention. For each line $t$ of $\mathcal O_K/\ell$ let $L_t\subset\mathcal O_K$ be its inverse-image lattice, and $Y_{\alpha,t}$ the value of the old form on the quotient with differential normalized to pull back to $\omega_0$. Take the old test $\bar c_\alpha$ in this lattice marking. In the analytic uniformization the normalized quotient lattice is $(\Omega_0/\ell)L_t$, so
$$
 Y_{\alpha,t}=\frac{\ell}{6\Omega_0}
                  \left.\sum_{0\ne\lambda\in L_t}
             \frac{\bar c_\alpha(\lambda)}{\lambda|\lambda|^{2s}}\right|_{s=0},
 \qquad B_{\alpha,k}=\sum_t\theta_\ell(t)^kY_{\alpha,t}.                       \tag{2}
$$
The factors $|\Omega_0/\ell|^{-2s}$ in a scaled lattice evaluation become one at zero. The factor $1/6$ counts the original lattice's six ideal generators in the Fourier sum. The $\ell$-divisible lattice vectors cancel at every nontrivial angle in (2).

These old forms and their finite labeling are algebraic. One direct verification is to sort the weight-one lattice sum into old residue classes. For a nonzero old torsion point $P$, the regularized weight-one Eisenstein value $E_1^*(P)$ in the specified differential is rational over the field of $P$ and the elliptic model. The zeta addition formula shows that $E_1^*(P+Q)-E_1^*(P)-E_1^*(Q)$ is the half-slope in the Weierstrass coordinates with the usual consistent sign. For a point of order $m>2$ sum this identity up to $(m-1)P=-P$; the resulting $mE_1^*(P)$ is a sum of rational chord and tangent slopes. The order-two value is zero by oddness. This also shows that changing old labels just permutes these summands. Their fixed weights belong to $K$. The old group $\mathcal O_K/N$ acts through its scalar character on the old test. More precisely the action used below is by its units. A fixed rational scalar from identifying $L_t/NL_t$ with $\mathcal O_K/N$ via inclusion instead of the outgoing isogeny is common to every line and gives at most a sign.

For any $\sigma\in G_K$ its actions on $E_0[N]$ and $E_0[\ell]$ are scalar over the respective CM orders. The normalized quotient, differential, and transported old frame are functorial for this action. Therefore $\sigma Y_{\alpha,t}=\epsilon_\sigma Y_{\alpha,h_\sigma t}$ for a sixth root $\epsilon_\sigma$ independent of $t$ and a residual torus element $h_\sigma$. If $\sigma$ acts on $\mu_L$ by $a$, then $a\in J$, and substitution in (2) gives
$$
     \sigma B_{\alpha,k}
          =\epsilon_\sigma\,\theta_\ell(h_\sigma)^{-ak}B_{\alpha,ak}.
$$
Every $a\in J$ occurs, since the intersection of $K$ with $\mathbf Q(\mu_L)$ is $K$. Thus if $B_{\alpha,1}\ne0$, the whole collection is nonzero. In particular, for $U_\alpha=\prod_{k\in J}B_{\alpha,k}$ one has
$$
                              U_\alpha^{6L}\in K .                              \tag{3}
$$
This use of the scalar old eigencharacter permits the complete group $J$. Fixing every individual old labeled value, as in the nonvanishing theorem, already sufficed for its smaller subgroup argument.

The uniform integrality of the actual three toric rows is also used in the [first-orbit definite square-root comparison, (5)](../notes/2026-12-14-the-true-first-inert-fermat-orbit-on-the-fixed-definite-algebra-its-real-square-root-and-two-or-four-old-points-per-color.md). We give the normalization for the global norm here. There is a positive integer $D$ independent of $\ell,t,\alpha$ such that $DY_{\alpha,t}$ is integral at every finite place. Here is the uniformity at the possible bad places. The two old Eisenstein rows are holomorphic sections of the invariant differential line on the characteristic-zero compactified curve of fixed full level. After multiplying by a fixed integer, they extend as sections on an integral proper compactification with the extended Hodge line; this follows by localization of a coherent sheaf on the fixed projective model (equivalently, the only vertical denominators of each of the finitely many sections are fixed). The fixed level can be enlarged once to a fine level. One can use the normal integral full-level compactification and its map to the stack of generalized elliptic curves. Evaluating such a section in an integral generator of invariant differentials on an elliptic curve of potential good reduction is integral: extend the point by properness after a finite extension with good reduction and a level frame. The underlying generalized curve is smooth there by potential good reduction and the integrality of its $j$-invariant. All the quotient curves are CM and have this property.

At a finite place choose such good models for the source and target after extending scalars. A minimal target generator $\omega_t$ pulls back to $c_t\omega_0$. Outside the fixed primes where the source frame requires scaling, $c_t$ is integral, since the isogeny extends between the good models. At the fixed primes the denominator caused by $\omega_0$ is bounded independently of the target by the same extension property, first taking one fixed good model of the source. The normalized differential is $\omega_t/c_t$, so a weight-one value in it is $c_t$ times the value in the integral generator. This proves the assertion about $D$, including at $\ell$, and after further enlarging $D$ accounts for the fixed factors in (2). In particular $D^d U_\alpha$ is an algebraic integer.

## Fractional valuations at one fixed place

Work over the unramified closure of $K_\ell$, where the old torsion and all the $L$-th roots of unity are fixed. The first CM division field acts on the quotient lines with full tame inertia of order $L$. The kernel of the action on lines consists of the scalar subgroup of order $\ell-1$, which also acts trivially on each $Y_{\alpha,t}$ by functoriality with the fixed old frame. Hence the eigenline containing $B_{\alpha,k}$ lies in the totally tamely ramified cyclic extension of degree $L$. One can use the completion of any sufficiently large finite unramified extension of $K_\ell$ throughout.

The reference $B_{\eta,1}$ has valuation $1/L$. To see that the global normalization in (2) gives precisely this valuation, each normalized local quotient differential contributes $c_t$ above, with $v_\ell(c_t)=1/L$. For example, each nonzero point of its order-$\ell$ kernel has formal parameter valuation $1/(\ell^2-1)$, by the supersingular CM division polynomial. The linear coefficient of the isogeny has the sum of the valuations of these $\ell-1$ kernel parameters: in Weierstrass preparation all the kernel zeros are simple in characteristic zero and reduction of the isogeny starts with degree $\ell$. Thus $v_\ell(c_t)=1/L$. Crystalline Frobenius sends the two horizontal lines into each other, giving $c_t$ a common multiple of $b_1(y_t)$ in the common integral target gauge of the [first-orbit calculation, (3)–(4)](../notes/2026-12-14-the-inverse-weight-of-the-true-rubin-measure-at-the-first-cm-isogeny-orbit-is-nonzero-for-density-one-inert-primes.md); since $v_\ell b_1(y_t)=1/L$ that multiple is a unit. The old factors there are units and $L$ is a unit. Its noncancelling reference average therefore gives the stated valuation. The same comparison gives
$$
    v_\ell B_{\xi,1}=1/L+v_\ell(\mathcal R_{n,\ell}(\rho^{-1})).
$$
For inertia $\sigma$ in (3), $a=1,\epsilon_\sigma=1$. Thus all nonzero $B_{\alpha,k}/B_{\eta,1}^k$ are inertia invariant. Their valuations are integers. From integrality and $1\le k<L$ we obtain on the nonvanishing orbit
$$
             v_\ell B_{\xi,k}=k/L+t_k,\quad t_k\in\mathbf Z_{\ge0},\qquad
             t_1=v_\ell(\mathcal R_{n,\ell}(\rho^{-1})).                        \tag{4}
$$
This comparison calibrates the inertia sign by the **actual reference of valuation $1/L$**. It makes no conjugacy assertion about the $t_k$.

Put $H=(D^dU_\xi)^{6L}$. This is a nonzero algebraic integer in $K$. At the inert prime, $v_\ell N_{K/\mathbf Q}H=2v_\ell H$; in the complex embedding $|N_{K/\mathbf Q}H|=|H|^2$. Consequently
$$
       \sum_{k\in J} (k/L+t_k)
                 \le d+\frac{1}{\log\ell}
                     \sum_{k\in J}\log\left|
                     \frac{D}{\Omega_0}L_{N\ell}(\Psi_{\xi,\ell}^{(k)},1)
                                     \right|.                                   \tag{5}
$$
This is an inequality at the specified place with the actual archimedean factors. All finite places other than $\ell$ have been discarded on the permissible side by integrality.

## Bounding the entire archimedean product

For every $k\in J$ both primitive old conductors are fixed, with the same central sign $+$ in all the cases under consideration. Indeed the true nonzero angular reference gives this for its first member, (3) gives it for all its conjugates, and the root number comparison of the first-orbit calculation gives the same sign for the target. All undeleted central values have its common exponential sum, formula (5) there, with decay $\exp(-c_n N\mathfrak a/\ell)$. The passive split Euler deletion in (5) above multiplies these values by a factor bounded by a fixed constant at every complex embedding.

In that exponential sum remove the varying angular factor $\theta_\ell^k$, and group the remaining absolutely convergent series into its $L$ line sums $A_t$, including the factor two from the functional equation. For the shortest length $\lambda_t$ in the inverse-image lattice one has
$$
 |A_t|\ll 1/\lambda_t+1/\sqrt\ell,\qquad
 \#\{t:\lambda_t\le R\}\ll R^2 .
$$
The proof uses the bounded partial sums of the rational-ray character $\chi_{-3}(m)1_{(m,n\ell)=1}$ on each primitive ray and the covolume $\asymp\ell$ lattice estimate of the first-orbit theorem; it also works for lines containing the fixed axial vectors. All shortest lengths are $\ll\sqrt\ell$. Dyadic summation gives $\sum_t |A_t|^2\ll\log(2\ell)$. By ordinary Parseval for the $L$ characters of the line torus and restriction to $J$,
$$
       \frac1d\sum_{k\in J}|L_{N\ell}(\Psi_{\xi,\ell}^{(k)},1)|^2
                       \ll \frac{L\log(2\ell)}{d}.                               \tag{6}
$$
The other Fourier outputs in Parseval are simply outputs of this one finite vector; no sign or conductor assertions about them are needed. Jensen's inequality bounds the sum of logarithms in (5) by $O(d\log\log\ell)$ since $L/\varphi(L)\ll\log\log L$. One could also use an archimedean positive first-moment bound when available; (6) suffices without any such input.

Finally $\sum_{k\in J}k/L=d/2+O(\tau(L))$. For instance the count of these reduced residues in $[1,sL]$ equals $sd+O(\tau(L))$ uniformly for $0\le s\le1$, by inclusion-exclusion over the divisors prime to $3$ with the congruence $k=1\bmod3$. Integrating in $s$ proves the assertion. Inserting these estimates into (5) actually bounds the total
$$
             \sum_{k\in J}t_k
                  \le d/2+O(d\log\log\ell/\log\ell).                             \tag{7}
$$
Equations (4) and (7) give (1). At least $(1/2-o(1))d$ members of every such orbit have precisely the least possible fractional valuation. In particular (5) accounts for both the rigorously nonvanishing marked member and many marked-place local units after the forced fractional powers are removed. The index $1$ corresponds to the original Selmer problem and is not interchangeable with those primitive members. The [signed definite comparison](../notes/2026-12-14-the-original-inert-rubin-quadratic-coefficient-from-one-unstabilized-definite-first-moment-with-an-exact-half-slope.md) shows that a bound $t_1\le3$ suffices for usual finiteness. In the definite comparison the actual real square root satisfies $2v_\ell U_{n,1}=t_1$. Consequently (1) bounds its valuation by $(1/8+o(1))\varphi(\ell+1)$. Taking the square root also halves the desired threshold and does not remove the growth with the tame degree.
