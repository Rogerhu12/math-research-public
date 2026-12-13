# R3195 — A single tame sum of integral values of one fixed cusp form on strictly descending CM isogenies suffices at conductor $p$ cubed

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-single-tame-sum-of-integral-values-of-one-fixed-cusp-form-on-strictly-descending-cm-isogenies-suffices-at-conductor-p-cubed.md)。以下保留全部证明正文。

# A single tame sum of integral values of one fixed cusp form on strictly descending CM isogenies suffices at conductor $p$ cubed

Let $F_B$ be the fixed old weight-one cuspidal Artin row at the original marked CM source $P$ for $A=E_{225}$. Choose its algebraic invariant differential $\omega_0$. On the ordinary strong ray, let $p=\pi\bar\pi$ with $\pi$ connected and both generators fixing the old levels. The [projective algebraic formula](../notes/2026-12-13-one-projective-number-from-two-fixed-algebraic-weight-one-forms-has-the-exact-original-primary-degree-as-its-ramification-order.md) can be read without the last $p$-average and without a varying reference denominator.

For $b\ge2$ and any $x\in\Gamma_{b-1}$ there are $p-1$ strictly descending cyclic CM isogenies $\rho_{t x}:P\to P_{t x}$ of degree $p^b$, indexed by $t\in\mu_{p-1}$. Use the differential $\omega_{t x}$ with $\rho_{t x}^*\omega_{t x}=\omega_0$. There is a fixed positive integer $d$, independent of $p,b,x$, such that
$$
           I_{p,b}(x)=d\sum_{t\in\mu_{p-1}}F_B(P_{t x},\omega_{t x})
$$
is an algebraic integer. For every sufficiently large prime on the ray and $m=\lambda_p<e_{b-1}$,
$$
              p^{b-1}v_p I_{p,b}(x)=m+\left\lceil m/(p-1)\right\rceil,
                           \qquad e_j=\varphi(p^j).                     \tag{1}
$$
For $m\ge e_{b-1}$ the valuation is at least one. In particular $b=3$ always satisfies the strict inequality by the original endpoint sieve. Every archimedean conjugate of $I_{p,b}(x)$ has absolute value at most $C(p-1)p^{b/2}$ for a fixed $C$.

## The smaller strata in the unprojected classical sum

Let $H_{F,b}(x)$ be the raw tame sum of finite translations of $F=F_B$ at $P$ in the projective algebraic formula. First use the integral Igusa differential. The conversion from $\omega_0$ is one common unit. Denote the original tame-trivial ordinary measure by $\mathcal M_F(T)$ as there, and put $V$ for the operator $Q\mapsto Q^p$ and $U$ for the Fourier operator $a_n\mapsto a_{pn}$ in the old width. The old-width multiplier in the translations ensures the additive phase at index $n$ is $\zeta_{p^b}^{nv}$.

For a nontrivial wild $\chi$ of conductor $p^a$ with $2\le a\le b$, write $k=b-a$. The unit sum at modulus $p^b$ with this character vanishes unless $n=p^k n'$ with $p\nmid n'$. There it equals $p^k\chi(n')G_{\chi,0}$ with the primitive Gauss sum of depth $a$. The two unramified roots of $F$ at $p$ are $1,1$ on the strong ray, so $a_{p^k n'}(F)=(k+1)a_{n'}(F)$. The remaining modular evaluation is the $V^k$ pullback of the primitive $\chi$ twist at the source. The canonical quotient fixes the old marked curve and changes the Igusa frame by $\bar\pi^{-1}$. Its action at weight one is $c=1/\bar\pi$; the twist's additional finite diamond is $\chi^2$, which gives a group translation in the wild label. Thus the Fourier coefficient at the depth-$b$ sum is
$$
        p^k(k+1)c^k\,\chi(u_k)G_{\chi,0}
                                      \mathcal M_F(\chi(\gamma)-1)
$$
with $u_k=\langle\bar\pi\rangle^{-2k}$ or its inverse in the opposite diamond convention. The canonical action in weight one and its old level normalization are those of [the actual fixed old Artin measure](../notes/2026-12-13-the-original-ordinary-wild-derivative-is-the-weight-derivative-of-the-same-fixed-old-artin-cm-form-that-reads-the-tame-spectrum.md).

For the trivial wild character the sum over units of $\zeta_{p^b}^{nv}$ instead gives the difference of the unrestricted sums at $p^b$ and $p^{b-1}$. Its coefficient is therefore the value of
$$
                  p^b V^bU^bF-p^{b-1}V^{b-1}U^{b-1}F
$$
at $P$. For every $k\ge0$, $U^kF=(k+1)F-kVF$ by the same good spherical Hecke relation. Since $V^iF(P)=c^iF(P)$ and the original empty Artin period satisfies $F(P)=0$, the trivial Fourier coefficient vanishes exactly.

By Fourier inversion the contribution of the whole nontrivial shell $a$ to $H_{F,b}(x)$ is precisely
$$
                 (k+1)c^k B_{F,a}(x u_k).
$$
Indeed $p^k$ cancels the ratio of the Fourier inversion denominators at $b$ and $a$. Here $B_{F,a}$ is the actual primitive component computed in the projective formula. In particular every shell is integral. For $m<e_{b-1}$ the final shell has valuation $s/p^{b-1}<1$, where $s=m+\lceil m/(p-1)\rceil>0$. If $m<e_{a-1}$ a smaller shell has valuation at least $s/p^{a-1}$, strictly larger; if $m\ge e_{a-1}$ it has valuation at least one. The final shell alone therefore determines the valuation. If $m\ge e_{b-1}$ every term has valuation at least one. These assertions are unaffected by the change back to the algebraic source differential.

## A fixed denominator and the complex bound

In the old complex period coordinates with basis $e_1,e_2$ aligned with the two split CM directions at the requisite finite precision, the translation of width multiplier $M$ is represented by the degree-$p^{2b}$ cyclic isogeny with kernel generated by
$$
                   e_2/p^b+M v e_1/p^{2b},\qquad v\in(\mathbf Z/p^b)^\times.
$$
Here $e_1$ is the connected slope at the chosen prime. One can align the basis modulo $p^{2b}$ and retain the old level by lifting the local determinant-one matrices. This kernel contains the horizontal group $\langle e_1/p^b\rangle$. Identifying its quotient with the same old curve via $[\pi^b]$, the remaining map is $\rho_v$ of degree $p^b$. Its kernel has primitive projection on both CM factors: the displayed generator after applying $[\pi^b]$ has exact order $p^b$ in each. Hence every earlier step of $\rho_v$ is strictly descending. The original isogeny is $\rho_v\circ[\pi^b]$ with the horizontal old level fixed. For the determinant-one translation, the pullback of the chosen target differential through this composite is $p^b\omega_0$. Its pullback through $\rho_v$ alone is therefore $\bar\pi^b\omega_0$. By weight one, the ordinary tame sum with the differentials $\rho_v^*\omega_v=\omega_0$ is $\bar\pi^b H_{F,b}(x)$ in the algebraic source frame. This scalar is a unit at the chosen study place.

After a fixed field extension the finitely many conjugate source curves have everywhere good reduction, as they are CM with integral $j$. Outside $p$, the isogenies $\rho_v$ have degree invertible on the base, so give isomorphisms on invariant differentials of their good models. At places above $p$ their kernels are étale after adjoining the finite markings: for either connected CM direction the projection of the cyclic kernel to the étale component is an isomorphism on geometric $p^b$-groups, and gives the graph of a morphism from the constant étale subgroup to the other factor. Over an integral extension containing the torsion, that morphism extends by the integral torsion sections. The split CM idempotents give this product decomposition over the good ordinary base. Thus the quotient isogeny again identifies the integral invariant differential lattices. The finitely many old places where $\omega_0$ is not a generator have bounded effect independent of the isogeny. A fixed denominator clears the coefficients of the old modular form on an integral compactified old modular curve: extend its section of the weight-one bundle from the generic fiber, clearing the finitely many vertical denominators. One can work with fine old level or its proper stack and generalized elliptic curves. The good target curve with transported old marking evaluates this section integrally with the preceding differentials. This proves the assertion about $d$ and the global algebraic integer.

Finally, with the complex differential normalized by pullback, the period lattice of $(P_v,\omega_v)$ is a superlattice of that of $(P,\omega_0)$ of index $p^b$. Its area is the source area divided by $p^b$. For each conjugate of the old cusp form its weight-one Petersson norm evaluated pointwise is bounded on the fixed modular curve, including the cusps by cuspidality. Hence its absolute evaluation in this differential is bounded by a fixed constant times the inverse square root of the area. There are only finitely many source areas and old conjugate forms. Summing the $p-1$ terms proves the complex estimate. This gives integral representatives on one fixed old cusp form; these estimates alone still allow $m>1$.
