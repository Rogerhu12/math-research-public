# R2738 — Two independent integral elliptic-unit moments and their exact tame residues on one fixed curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-independent-integral-elliptic-unit-moments-and-their-exact-tame-residues-on-one-fixed-curve.md)。以下保留全部证明正文。

# Two independent integral elliptic-unit moments and their exact tame residues on one fixed curve

On the same rank-three Eroshkin curve as R2730 and R2734, a point $S$ of order six and its double give two integral classes for each odd symmetric power in the range of R2734. Both classes have coefficient $\operatorname{Sym}^rT_pE(1)$. We compute their actual local Kummer residues over the rational local fields. At two fixed split multiplicative places the resulting two rows are independent over $\mathbb Q$ and over $\mathbb F_p$ for all sufficiently large $p$. The computation distinguishes descent to a local field from restriction to its torsion extension, where a tame residue can disappear. We also determine the intersection of the entire single-flex radical extension of R2730 with the extension cut out by the whole usual mod-$p$ Selmer group.

## Moments at a split multiplicative place

For a rational point $A$ of order $l\in\{3,6\}$ choose $g_A$ with divisor $l[A]-l[-A]$ and $g_A(O)=1$. The divisor is principal by the elliptic-curve group law, and normalization at $O$ ensures descent to $\mathbb Q$. We have $g_{-A}=g_A^{-1}$ and $g_A(-X)=g_A(X)^{-1}$. For $p>3$, $p\equiv\epsilon_p=\pm1\bmod6$. The norm identity $[p]_*g_A=g_A^{\epsilon_p}$ follows by divisors and cancellation at $O$, as for R2734.

Write $N=p^m$ and $V_m=E[N]$. For odd $1\le r<p-2$, taking the degree-$r$ moment of the units $g_A(v)$, $v\in V_m$, gives the global class $x_{m,A,r}\in H^1(\mathbb Q,\operatorname{Sym}^rV_m(1))$ of R2734. Concretely, for each Galois orbit of $v$ take the Kummer class of $g_A(v)$ over $\mathbb Q(v)$, tensor with $v^{\otimes r}$ and corestrict to $\mathbb Q$. Sum over the orbits. Use symmetric-power duality with $r!$ invertible and evaluation against $h$ by $h(v)$. This construction agrees with the R2734 descent by restriction to $\mathbb Q(V_m)$ and injectivity of restriction, since $-I$ acts by $-1$. In particular it computes localizations before passage to any torsion field. Normalize by $\epsilon_p^m$ to obtain the integral class $x_{A,r}$.

Now fix a split multiplicative prime $q\ne p$. Let $Q$ be the Tate period, $n=v_q(Q)>0$, and $\alpha\in[0,1)$ the component of $A$ in the circle, normalized to have circumference one. Write $\lambda:V_m\to\mathbb Z/N$ for the canonical étale quotient in this Tate uniformization. Then $\lambda^r$ is locally invariant. The orbit formula, the local restriction-corestriction formula, and the compatibility of Kummer with norms show that contraction of $\operatorname{loc}_q(x_{m,A,r})$ with $\lambda^r$ is represented in $\mathbb Q_q^\times/\mathbb Q_q^{\times N}$ by the actual invariant product
$$
 \prod_{b=0}^{N-1}
     \left(\prod_{a=0}^{N-1}g_A(\zeta_N^aQ^{b/N})\right)^{b^r}.
$$
Fixing a lift of every residue $b$ causes no ambiguity modulo $N$th powers. The expression groups the points Galois-equivariantly according to the fixed value of $\lambda$, and the inner product lies in $\mathbb Q_q^\times$.

Suppose first that $0<\alpha<1/2$ and write $s=l\alpha\in\mathbb Z$. A Tate lift $t$ of $A$ satisfies $t^l=Q^s$. Up to the unique normalization at $1$, the theta expression for $g_A(z)$ is
$$
 z^{-2s}\bigl(\theta(z/t)/\theta(zt)\bigr)^l .
$$
The calculation of R2734 yields an outer slope $l-2s$ and inner slope $-2s$ on the interval $(\alpha,1-\alpha)$ for $v_q(g_A(z))/n$ as a function of $u=v_q(z)/n$. The three constant terms are respectively $0,s,2s-l$. Since $N$ is prime to $l$, there is no breakpoint on a component $b/N$. The $N$ inner factors consequently all have equal valuations. Thus the displayed local product has valuation
$$
 n\left((l-2s)\sum_{b=0}^{N-1} b^{r+1}
      -l\sum_{\alpha N<b<(1-\alpha)N} b^{r+1}\right)\pmod N .
$$
The complete sum vanishes, since $0<r+1<p-1$. Put $j=r+2$, an odd integer with $3\le j<p$. The lower endpoint and one after the upper endpoint for the remaining sum are congruent modulo $N$ to $1-\{\alpha N\}$ and $\{\alpha N\}$ respectively, as rational $p$-integers. The Bernoulli difference formula gives the partial sum $2B_j(\{\alpha N\})/j$ modulo $N$; its coefficients are $p$-integral in this degree (for the possible endpoint $j=p-1$ the degree is even and does not occur here). Since $N\equiv\epsilon_p^m\bmod l$, the odd reflection identity gives $B_j(\{\alpha N\})=\epsilon_p^m B_j(\alpha)$. After normalization and inverse limit we obtain the identity in $\mathbb Z_p$
$$
 v_q\bigl(\langle\lambda^r,\operatorname{loc}_q(x_{A,r})\rangle\bigr)
     =-\frac{2ln}{j} B_j(\alpha).
$$
For $1/2<\alpha<1$ it follows by replacing $A$ with $-A$. Only these nonzero, non-half components are needed below. In this formula the valuation is the valuation homomorphism on the Kummer group $H^1(\mathbb Q_q,\mathbb Z_p(1))$.

## Two different boundary rows

The original polynomial model in Dujella, Peral and Tadić, §5.1, is a rescaling of
$$
 y^2=x^3+(1+6c-3c^2)x^2-16c^3x,\qquad
 c=-12t(t-2)(t+1)/(t^2+2)^2.
$$
Indeed scaling the coordinates by $u^2,u^3$ with $u=(t^2+2)^2$ gives their two coefficients. At $t=-11$ this yields $c=5720/5043$ in lowest terms. The rational two-torsion point is $(0,0)$, and the rational point of order three has $x=4c^2$: substitution gives a zero of the three-division polynomial, and the following identity gives its rational ordinates. Explicitly
$$
 (4c^2)^3+(1+6c-3c^2)(4c^2)^2-16c^3(4c^2)
    =16c^4(c+1)^2 .
$$
The rational torsion subgroup for the specialization is $\mathbb Z/6$, so these points are $3S$ and $\pm2S$ for a generator $S$.

At $q_0=11$, $c$ has positive valuation, the reduced equation is $y^2=x^2(x+1)$, and the node is split. Both $2S$ and $3S$ reduce to the node $(0,0)$ on this integral minimal multiplicative model, with $c_4$ a unit, so the component of $S$ has order six.

For a second place take any prime divisor $q_1$ of $10763=5720+5043$. It is prime to $2\cdot3\cdot11\cdot5043$. Here $c\equiv-1$ and the special equation is $y^2=x(x-4)^2$ with split node $(4,0)$. Again $c_4$ is a unit, since the double root is distinct from the simple root at $0$. The point $2S$ reduces to the node, and $3S=(0,0)$ reduces to a smooth point. Thus the component of $S$ has exact order three.

Write $R_i(A)$ for the integral residue computed above, and $n_i$ for the Tate index at $q_i$. In both rows $R_i(2S)$ is a nonzero rational multiple of $n_i B_j(1/3)/j$. This Bernoulli value is nonzero by the sine series and $L(j,\chi_{-3})>0$. The ratios, independent of orientation, are
$$
 \frac{R_0(S)}{R_0(2S)}
   =2\,\frac{B_j(1/6)}{B_j(1/3)}
   =2(1+2^{1-j}),\qquad
 \frac{R_1(S)}{R_1(2S)}=-2 .
$$
The first identity uses $B_j(1/6)+B_j(2/3)=2^{1-j}B_j(1/3)$; the second uses odd reflection. Their difference is $2^{2-j}(2^j+1)$. Consequently the two classes have independent absolute tame residues at these fixed rational places for every fixed odd $r$ and all sufficiently large $p$. Uniformly this holds for all even $d=r+1\le(\log p)/(8\log\log p)$ by the numerator bound in R2734, since $2^{d+1}+1<p$ there for large $p$ and the $n_i$ are fixed. In particular no nonzero rational linear combination of the two classes has zero residues at both places.

Their joint image over $K_\infty=\mathbb Q(E[p^\infty])$ is
$$
 \bigoplus_{r}\bigl(\operatorname{Sym}^rT_pE(1)\bigr)^2
$$
for the indicated range of odd $r$. Indeed independence of the two residual classes persists after restriction by $-I$. The residual representation $\operatorname{Sym}^rV(1)$ is absolutely irreducible, so failure of surjectivity to its double would give a scalar relation between the two residual maps. Distinct $r$ have distinct central characters, and applying the scalar idempotents and then Nakayama proves the assertion as in R2734. Each extension is unramified outside $p$ over $K_\infty$: at a place of potential good reduction the units stay units after fixed base change, and at a potential Tate place all valuations depend only on the component when the varying $p$-power component avoids the components of $\pm A$. If those components coincide at zero, the only nontrivial $p$-power points on the identity component are prime-to-residue-characteristic roots of unity distinct on reduction from the prime-to-$p$ roots lifting $\pm A$, also when the latter reduce to $1$. At a coincident half component the varying $p$-power components miss that component. Summation of $h(v)$ along a connected fiber gives zero modulo $p^m$ for $r<p-1$, as in R2734. This relative unramified assertion is compatible with the computed nonzero absolute residues.

## A disjointness statement for the usual representation

Let $K=\mathbb Q(E[p])$ and use the single flex $A=2S$ of R2730. Let $L_U=K(\sqrt[p]{g_A(v)}:v\in V)$ and let $L_{\mathrm{Sel}}$ be the compositum over $K$ of the extensions cut out by the restrictions of every class of the usual $\operatorname{Sel}_p(E/\mathbb Q)$. Then for every sufficiently large $p$,
$$
 L_U\cap L_{\mathrm{Sel}}=K.
$$
Indeed $\mathrm{Gal}(L_{\mathrm{Sel}}/K)$ is semisimple and isotypic of type $V$: it embeds $G$-equivariantly in a finite direct sum of $V$ by the defining homomorphisms. Any nontrivial common quotient would yield a simple quotient $V$. On the Selmer side the resulting map is a scalar linear combination of the original restricted classes, by semisimplicity and $\operatorname{End}_G(V)=\mathbb F_p$. On the radical side it corresponds to an embedding $V^*(1)\simeq V\to U_1$, with $U_1$ as in R2730. If $U_1=M_1$, $\operatorname{Hom}_G(V,M_1)=0$. If $U_1=V$, its unique line of descended classes is nonfinite at $p$ by the ramification comparison in R2730. Both alternatives contradict a nonzero usual Selmer class.

The integral moments thus have two independent rational tame residues for each indicated weight. Each residue records a failure of the absolute unramified condition at its place. The disjointness result also rules out recovering a usual class by choosing a different quotient of the full single-flex radical field.

## References

- A. Dujella, J. C. Peral and P. Tadić, *Elliptic curves with torsion group $\mathbb Z/6\mathbb Z$*, §§2 and 5. <https://arxiv.org/abs/1503.03667>
- G. Kings, *Eisenstein classes, elliptic Soulé elements and the $\ell$-adic elliptic polylogarithm*, especially the use of elliptic-unit moments and Bernoulli residues. <https://arxiv.org/abs/1304.7161>
- The source notes R2730 and R2734 establish the one-flex representation dichotomy, the ramification comparison, and the first integral moment construction.
