# The common rotation field supplies half the Mordell rows at one cusp

**Status.** Proved for the stated original cube class and actual common rotation field. The conclusions are necessary same-place and height conditions; the remaining common-zero question and absolute uniformity are open.

Keep the original non-CM $E/\mathbf Q$, $J=j(E)$, finite nonempty set $S$ of actual exceptional primes $\ell>37$, $\ell\equiv5\bmod12$, $P=\prod_{\ell\in S}\ell$, and the global cube class from [the composite rank-zero target](R2119-one-rank-zero-mordell-target-on-a-product-of-original-cubic-cartan-levels.md). Write
$$
 s_3=4\prod_{\ell\in S}\ell^{\alpha_\ell},\quad
 s_6=2\prod_{\ell\in S}\ell^{3-\alpha_\ell},\quad
 s_3\equiv\pm1\bmod9,\qquad
 [s_3J^e]_3=1,\quad e\equiv-P\bmod3,\quad e=\pm1 .
$$
The two integers obey $s_3s_6=(2P)^3$, hence $s_6$ is a cube locally at $3$ and $[s_6J^{-e}]_3=1$. These are two distinct physical widths $3P,6P$.

[R1927, equation (1)](R1927-original-denominator-squareclass-law-and-integral-entanglement.md) gives the same imaginary rotation field at every member of $S$. Write $d_K$ for its signed square class $K=\mathbf Q(\sqrt{d_K})$, $d_2=[J-1728]_2$ and $\chi=d_2d_K$. More explicitly $\chi=[-\operatorname{sgn}(J-1728)R_{\rm odd}]_2$, where $R_{\rm odd}$ is the product of those true poles with odd pole order. The odd primes in $P$ do not change this parity. For an actual pole $q$ put $u_q=-v_q(J)/P$, and put $Y=\operatorname{den}(J)^{1/P}$.

For a subset $Z\subseteq S$ use the ordinary Cartan row $G_\ell=E_1-E_2$ at $\ell\in Z$ and the determinant row $B_\ell$ at $\ell\notin Z$. Set $D_Z=\prod_{\ell\notin Z}\ell$. Then at width $3P$ every even-cardinality $Z$ gives a genuinely rank-zero target. At width $6P$ every odd-cardinality $Z$ gives a genuinely rank-zero target if every prime dividing $R_{\rm odd}$ is $5\bmod12$. This condition allows $R_{\rm odd}=1$, in particular all integral $J$ and nonintegral $J$ with all pole orders even. No restriction on the size of the common $K$ is used here.

## 1. Actual twists and ranks

Use the squarefree quadratic twist $A_{s_d}^{(D_Z)}$ as the rational modular starting curve. The construction in the composite theorem applies prime by prime at width $dP$. At $\ell\in Z$ the untwisted local type has a $C_\ell$-invariant line with sign $-1$ on the other normalizer coset; at $\ell\notin Z$ the determinant-twisted type has sign $+1$ because $\ell\equiv1\bmod4$. Thus the character on the physical tensor of the Cartan-invariant lines is $\chi_K^{|Z|}$ at the large-prime markings. This uses the actual common field, including the relations in the Galois image. At width $6P$, $v_2(s_6)=1$ introduces the original sign $d_2$ from the level-two type. The index-one cubic character at $3$ has exponent $e,-e$ respectively, and the two global cube classes above are trivial. Hence the exact rational outputs, respectively, are
$$
               A_1^{(D_Z d_K^{|Z|})},\qquad
               A_1^{(D_Z d_K^{|Z|+1}\chi)}.                    \tag{1}
$$
Each factor prime to the given marking prime twists there only by an unramified character. At $2$ the quadratic starting twist has odd discriminant, so it preserves the two stated finite types at $2$. These facts justify using the same source and integrality argument as in the composite theorem. The previous complete two-isogeny descent for $A_1^{(D)}$ applies to either sign of squarefree $D$ supported on primes $5\bmod12$, including the empty support. Its $-3$ twist is rationally three-isogenous and the rank over $\mathbf Q(\sqrt{-3})$ is also zero. Applying it to (1) proves the assertions for the even respectively odd subsets. The cubic or quadratic characters were not chosen freely after looking at a pole.

## 2. A same-place restriction inside the individual norm bounds

Fix an actual pole $q$, its Tate framing, and one coefficient embedding for all terms at this pole. At each $\ell\in S$, let $a_{\ell,d}$ be the index-one Chinese-remainder frequency at width $dP$. On the common full $6P$ marking one has $a_{\ell,3}=2a_{\ell,6}$: the lift of the unit upper translation at $\ell$ is a multiple of $dP/\ell$ and its coefficient relative to $\zeta_\ell$ is $(dP/\ell)^{-1}\bmod\ell$. A common affine change to the standard torus at $\ell$ scales both frequencies together. Thus the two sign pairs are distinct. Set
$$
 b_{\ell,d}=v_q(B_\ell(a_{\ell,d})),\qquad
 g_{\ell,d}=v_q(G_\ell(a_{\ell,d})).
$$
The first-row factor $\sqrt{-3}$ and the optional factor $\zeta_\ell-\zeta_\ell^{-1}$ making $G_\ell$ real are units here. The local tensor and reflected Schur divisibility in the composite proof now give
$$
 u_q\ \le\ \sum_{\ell\notin Z}b_{\ell,d}+
                 \sum_{\ell\in Z}g_{\ell,d}                    \tag{2}
$$
for each of the actual rank-zero choices in (1). The lower index after the leading term is $1+d$, $q>d+1$, and $u_q\ge1$, so the termwise integration bound at width $6P$ retains the same right valuation $u_q$.

Let $m_{\ell,d}=\min(b_{\ell,d},g_{\ell,d})$. Minimizing (2) over a specified parity gives $\sum_\ell m_{\ell,d}+\delta_d$. If minimizing choices with the specified parity exist, $\delta_d=0$. Otherwise all minima are strict and $\delta_d=\min_\ell|b_{\ell,d}-g_{\ell,d}|$: one must and can change one choice at smallest cost. In particular at width $3P$ either some $\ell$ has an actual same-place common zero, or every $\ell$ has precisely one zero row and its unique choice of a unit row has odd $|Z|$. At width $6P$ under its stated support condition the latter parity is even. If no constituent has a common zero at either frequency, at least one constituent switches its unit row between the two frequencies, and hence has a rational prime factor $q$ in both separate row norms. Valuations of distinct local coefficients were never interchanged in obtaining (2).

For each $\ell$ use the [two-row ideal norm and separate norms](R2119-an-external-prime-product-bound-for-the-two-fixed-cubic-cartan-rows.md) $J_\ell,M_B(\ell),M_G(\ell)$ with their own-prime parts removed. Put
$$
                 K_\ell={M_B(\ell)M_G(\ell)\over J_\ell^2}.
$$
This is an integer. At any $q$ under consideration its valuation is the sum of the absolute differences of the two row valuations over the real primes above $q$: subtract twice the local minimum from their sum. The valuation of $J_\ell$ is the sum of the local minima. Let $w=1$ always, and one may take $w=2$ when the support condition on $R_{\rm odd}$ holds. Then
$$
           \boxed{\quad Y^w\ \mid\
             \left(\prod_{\ell\in S}J_\ell\right)
                         \gcd_{\ell\in S} K_\ell .\quad}          \tag{3}
$$
Indeed for $w=1$ use just the even rows at width $3P$. For $w=2$ add the two minimized inequalities. As $q\equiv\pm1\bmod\ell$ the real field splits completely and the two different frequency sign pairs visit distinct real primes for the same $\ell$. Hence for either choice of $w$ the sum of the used local minima at $\ell$ is at most $v_q(J_\ell)$, while $\sum_d\delta_d\le\sum_d|b_{\ell,d}-g_{\ell,d}|\le v_q(K_\ell)$ for **each** $\ell$. This proves (3) after multiplying over all true poles. In the singleton case with $w=2$, the stronger direct statement $Y\mid\gcd(M_B(p),M_G(p))$ follows from (2): the two certified rows are specifically $B_p(2a)$ and $G_p(a)$. This does not turn that norm gcd into a same-place gcd at one frequency.

For the original pole the sign $q\bmod\ell$ is the *same* at all $\ell\in S$: in the split-Tate twist the semisimplified eigenvalue ratio is $q$, the scalar ratio $+1$ is the Cartan branch, and the split involution of ratio $-1$ is necessarily outer since a nonscalar split matrix is not in a nonsplit Cartan. This uses the common rotation field. Thus $q\equiv\pm1\bmod P$ and $q\ge2P-1$. Whenever $2P-1>\min_{\ell\in S}\max(M_B(\ell),M_G(\ell))$, one constituent has both rows units at every true pole and frequency. Its free choice of parity makes all $\delta_d$ zero. In this range (3) improves to $Y^w\mid\prod J_\ell$ without any separate discriminant condition.

## 3. Every row in the odd-discriminant rotation-field case

Suppose $d_K=[-3D_0]_2$ for a positive squarefree $D_0$ all of whose prime factors are $5\bmod12$. Then **all** subsets $Z$ at width $3P$ give rank-zero targets, and all at width $6P$ do as well under the support condition on $R_{\rm odd}$. For the remaining choices in (1), twisting again by $-3$ gives the rank-equivalent signed product of primes $5\bmod12$. Repeated prime factors in products of square classes are deleted.

The dyadic condition of the actual curve restricts this field further. Since $v_2(s_3)=2$ and (1) of the composite theorem fixes the cube class, $3\nmid v_2J$. The original curve has potentially good reduction at $2$. Its inertia has order divisible by three because $v_2(\Delta_{\min})=3v_2(c_4)-v_2J$ is nonzero modulo three and the good-reduction scaling makes the valuation a multiple of twelve. At the selected $\ell\equiv1\bmod4$, the finite inertia has determinant one and lies in $N_{\rm ns}(\ell)\cap\mathrm{SL}_2(\mathbf F_\ell)$, of order $2(\ell+1)$. Wild quaternionic inertia is impossible since $8\nmid 2(\ell+1)$, and the order-three or order-six inertia lies inside the Cartan. Frobenius at $2$ inverts its tame cubic quotient, and hence is outside the Cartan. Thus $2$ is inert in $K$, as also recorded by the original dyadic table. For $K=\mathbf Q(\sqrt{-3D_0})$ this requires $D_0\equiv1\bmod8$. A rotation field of square class $-2D_0$ would be ramified at $2$ and gives no case here. Also $(D_0,P)=1$, because each selected coefficient prime is unramified in its actual rotation field. The pure $D_0=1$ case was already absolutely bounded by [R2040](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md). [R2086](R2086-fourth-power-conductor-scales-from-the-original-cubic-and-four-cycle-detectors.md) already gives $D_0\gg_\epsilon P^{3-\epsilon}$ here; thus any fixed $D_0$, or $D_0\le P^{3-\delta}$ for a fixed $\delta>0$, contributes no new large-level coverage. The present assertion imposes no upper bound on $D_0$.

With all subsets available at each of $w$ widths the minima in (2) have no parity restriction. Consequently
$$
                  Y^w\mid\prod_{\ell\in S}J_\ell .               \tag{5}
$$
At each of those widths every true pole requires a genuine common zero of the two rows at the same frequency and one and the same place for some $\ell\in S$. The constituent may change with the width or the pole. For a singleton $p$ with both widths covered, (5) reads $Y^2\mid J_p$ and the previously proved two-width height estimate applies to the actual determinant-character targets with leading constant $1/24$ for $h(J)/(p^2\log p)$. This includes integral $J$ without an additional sign condition. No assertion that $J_p=1$ for every $p$ follows; the remaining local common zeros and the cases with unrestricted original data are still open.

The rank-zero facts for the singleton targets themselves were already supplied by the full two-isogeny descent in the four-target theorem. What is used jointly here is the same-place parity system, its two true frequencies, and its consequent common-ideal divisibility. In particular an arbitrarily large isolated first-layer prime is not excluded merely by the existence of those zero-rank targets.
