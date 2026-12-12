# A single Gaussian prime test when the binary sign has independent ramification

Keep the notation $P,J,d,k,I,M,T,V,O$ of [the two-trace theorem](R2119-strict-quadratic-growth-of-the-binary-discriminant-times-the-ternary-radical.md), including the noncube hypothesis. Let $B$ be the compositum of just the selected actual quotient fields. Define
$$
               O_3=\prod_{q\ge5,\ v_qJ<0,\ v_qJ\equiv3\bmod6} q .
$$

**Theorem (proved).** Suppose $kI\cap BI=I$, which holds in particular whenever $O>1$. For some absolute $0<\eta<1/10$ we have
$$
                    d\,T^{1-2\eta}\gg_\epsilon P^{4-\epsilon}.        \tag{1}
$$
Without any intersection hypothesis, for **each** fixed $\delta>0$ there is a $b(\delta)>0$ with
$$
                         VT\,O_3^\delta\gg_\delta P^{2+b(\delta)}.     \tag{2}
$$
In particular $VT$ itself has strict quadratic growth if no pole has width $3\bmod6$. In general any sequence with $VT=P^{2+o(1)}$ and $P\to\infty$ satisfies
$$
                       O_3\ \ge\ P^{4\eta-o(1)} V^{1-2\eta}.
                                                                        \tag{3}
$$
Thus odd widths outside the ternary conductor must contribute a growing product even when almost all the cost of $VT$ lies at ternary primes.

## The intersection and the one trace

Every actual quotient field is unramified at every pole by [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). At an odd-width pole $q\ge5$, the binary sign is ramified, whereas $BI$ is unramified. This proves the sufficient condition on the intersection.

Assume the intersection hypothesis. Write $L=BkI$, let $c$ be complex conjugation and use the negative subproduct $D_-(g)$ of the two-trace theorem. Every $g_B\in\operatorname{Gal}(BI/\mathbf Q)$ negative on $I$ extends to an element $g$ on $L$ agreeing with $c$ on $kI$, by the intersection equality.
By [the four-character witness](R2119-a-four-character-burgess-witness-for-the-actual-binary-field-with-all-poles-removed.md) applied to $cg$ we have
$$
           P=D_-(g)D_-(cg)\ll_{\epsilon'} D_-(g_B)d^{1/4+\epsilon'}.   \tag{4}
$$
Only the restriction to $B$ affects the negative product.

Choose $X=C T$ with $C$ a sufficiently large absolute constant. Use [the interior prime mass theorem](R2119-positive-reciprocal-mass-of-simultaneous-primes-in-a-strictly-shorter-interior-interval.md) for the cubic character of $M(\sqrt[3]J)/M$ and the quadratic character of $I$ pulled back by the norm to $M$. Both are nontrivial. For a fixed $0<\eta<1/10$, the primes split in $M$, negative on $I$ and nontrivial on the cubic character in $X^\eta<q<X^{1/2-\eta}$ have reciprocal mass at least $\eta$. We enlarge $C$ to ensure $q>3$. If $X>P^6$, (1) already holds. Otherwise we remove every pole at reciprocal cost
$$
            \ll 2^{\omega(P)}(P^{-1/2}+P^{-1}\log(2X))=o(1)
$$
as $P$ grows, by the congruences $P\mid q^2-1$. Bounded $P$ is immediate.

Choose a remaining prime. The good-model trace argument of [the strict fourth-power comparison, §2](R2119-strict-fourth-power-for-every-nontrivial-sign-over-the-eisenstein-field.md) gives an actual lift on $BI$ negative on $I$ with
$$
                D_-(g_B)\le |a_q|\le 2\sqrt q\ll T^{1/4-\eta/2}.
$$
Indeed the three-cycle on the three-torsion lines excludes both trace zero and the coefficient-prime case. We impose no exclusion at the other ramified primes. Only the signs on $BI$ come from this lift. The extension on $kI$ in (4) need not be the sign of the chosen lift. Combining with (4) proves (1) by taking $d\le P^4$ without loss and $16\epsilon'\le\epsilon$.

## Restricting the pole factor

If $O=1$, [the two-trace theorem](R2119-strict-quadratic-growth-of-the-binary-discriminant-times-the-ternary-radical.md) gives (2) directly with some absolute gain $b_0$. Otherwise $O\le TO_3$, so (1) gives
$$
            (VT)^{2-2\eta} O_3\gg_\epsilon P^{4-\epsilon}V^{1-2\eta}.
$$
This proves (3), as $O=1$ is excluded there for large $P$. Multiply by $(VT)^{2\eta}$ and use [the octahedral product bound](R2119-an-octahedral-positive-series-charges-all-actual-quotients-at-once-for-every-noncube.md), $VT\gg_\epsilon P^{2-\epsilon}$. Taking square roots and decreasing $\epsilon$ yields $VT O_3^{1/2}\gg P^{2+\eta}$. For $0<\delta<1/2$ take the geometric mean with weights $2\delta,1-2\delta$ of this last inequality and the octahedral bound with $\epsilon=\delta\eta$. This proves (2) with $b(\delta)=\min(b_0,\eta,\delta\eta)$ for every $\delta>0$.
