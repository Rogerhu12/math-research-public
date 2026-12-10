# R1672 — Prime auxiliary moduli for the full Robert derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-prime-auxiliary-moduli-for-the-full-robert-derivative-coordinates-and-simultaneous-study-primes.md)。以下保留全部证明正文。

# Prime auxiliary moduli for the full Robert derivative coordinates and simultaneous study primes

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathfrak f=(90)$. Keep a fixed split smoothing $\mathfrak l$ of norm $s$ and the original twisted reciprocal Robert system. In the [full auxiliary-ray construction](../notes/2026-12-10-a-single-auxiliary-ray-with-full-original-robert-derivative-coordinates-through-all-levels.md), the auxiliary ideal $\mathfrak m$ can be taken to be $(q)$ for almost every rational prime $q$. In fact the same prime $q$ serves many study primes simultaneously.

Fix $A,B>0$. Among the rational primes $Q<q\le2Q$ there are at most $O_{A,B}(Q(\log Q)^{-A})$ exceptions to the following assertion, for $Q$ sufficiently large. For **every** good inert study prime $7<p\le(\log Q)^B$ in the range of the full auxiliary-ray construction, and every $n\ge1$, the two coordinates of the actual class
$$
   \mathrm{res}_{K^{\rm ab}}
   \bigl(-\mathfrak D_n z_{(q),n}\bmod p^n\bigr)
$$
give a joint Kummer extension of degree $p^{2n}$. This holds for every primitive $\mathcal O_K/(q)$-generator of the auxiliary marking. The implicit constants may depend on $E$ and the fixed smoothing. With fixed $p$ this discards a density-zero exceptional set even inside any prescribed positive-density Chebotarev set of rational primes, including admissible inert primes with $q\equiv-1\bmod p^a$ for fixed $a$ whenever the specified Frobenius conditions are compatible.

## A short supersingular reduction prime

Choose an integer $M_0$ divisible by $90$, the smoothing norm and any fixed bad primes for the integral model of $\theta={}_{\mathfrak l}\theta_E$, and set $M_p=M_0p^2$. Choose $32/17<\kappa<2$. Hiroshi Mikawa's theorem in *On primes in arithmetic progressions*, Tsukuba Journal of Mathematics 25 (2001), 121–153, applied with residue $-1$, provides a rational prime
$$
       l\equiv-1\bmod M_p q,\qquad l\ll (M_p q)^\kappa                     \tag{1}
$$
except when the integer modulus $M_p q$ lies in a set of size $O_D(M_pQ(\log(M_pQ))^{-D})$ in the dyadic interval under consideration. Its implied constant for the residue $-1$ depends on $\kappa,D$, independently of $p$. This application only selects an auxiliary place of reduction. [Mikawa's theorem](https://doi.org/10.21099/tkbjm/1496164216) is also reproduced in É. Fouvry, *On binary cyclotomic polynomials*, Algebra & Number Theory 7 (2013), §2.6, Lemma 6.

On $\overline E/\mathbf F_l$, the square of Frobenius is $[-l]$ because $l$ is inert in $K$ and $a_l(E)=0$. Thus
$$
             E(\mathbf F_{l^2})=E[l+1].
$$
Every original $\mathfrak f p^2$-mark and every smoothing mark reduces over $\mathbf F_{l^2}$, as do the CM endomorphisms. Character coefficients used as exponents in the Kummer functions are integers. The full $q$-grid is rational over the same field. Put $C=(l+1)/q$. Multiplication by $C$ maps $E(\mathbf F_{l^2})$ onto $E[q]$ with precisely $C^2$ preimages of every point, also when $q^2\mid l+1$. The isogeny is separable since $l\nmid C$.

## The first actual coordinate on the whole grid

Use the rational function
$$
 V(Z)=\prod_{r\in(\mathcal O_K/\mathfrak f p^2)^\times}
       \theta(Z+rP)^{\,j(g_r)c_0(g_r)}
$$
from the full transfer at level one, with the same $P$, $j$ and $c_0$ as in that proof. The number of geometric points in the support of its divisor is at most $s|(\mathcal O_K/\mathfrak f p^2)^\times|\ll_{E,s}p^4$. At a point $T_0-rP$ for a suitable $r$ and nonzero $T_0\in E[\mathfrak l]$, the valuation is prime to $p$. These facts remain true in the indicated reduction: $l$ is prime to the orders of the labels, so distinct torsion points stay distinct and the chosen translated smoothing point belongs to just one factor. Multiplication by $C$ preserves the prime-to-$p$ order of each such divisor coefficient, by separability. No point on the $q$-grid meets any zero or pole, because its order has no common prime with that of the old and smoothing labels and $P$ is primitive.

Let $Y$ be the smooth projective normalization of the cyclic cover
$$
                         y^p=V([C]Z)
$$
over $\mathbf F_{l^2}$. The indicated valuation proves geometric connectedness. The cover is tame of degree $p$. Riemann–Hurwitz over the genus-one curve gives $2g(Y)\le 2+O_{E,s}(p^5 C^2)$, since the number of possible geometric branch points is $O_{E,s}(p^4 C^2)$. Also $\mu_p\subset\mathbf F_{l^2}$ by (1). For each $Z_0\in E[q]$ for which $V(Z_0)$ is a $p$-th power in $\mathbf F_{l^2}^\times$, there are exactly $pC^2$ rational points above its $C^2$ preimages. The Hasse–Weil bound yields
$$
 \#\{Z_0\in E[q]: V(Z_0)\in(\mathbf F_{l^2}^\times)^p\}
 \ \le\ \frac{l^2+1+2g(Y)l}{pC^2}
 \ \le\ \frac{q^2}{p}+O_{E,s}(p^4 l).                                      \tag{2}
$$
The second inequality uses $qC=l+1$. The division by the complete fiber size is essential here. No estimate on an individual torsion value in characteristic zero is needed.

By (1), the error in (2), divided by $q^2$, is $O_{E,s,\kappa,D}(p^{4+2\kappa}q^{\kappa-2})$, uniformly $o(1)$ for $p\le(\log Q)^B$. If $q$ splits in $K$, the two coordinate axes contain at most $2q$ non-generators of the $\mathcal O_K/(q)$-module; if $q$ is inert the origin is the only non-generator. Hence a primitive generator $Z_0$ with a non-power value exists in both cases. Lift it to the unique corresponding prime-to-$l$ torsion point in characteristic zero at the chosen place of the full marking field. The field $k_0(Z_0)$ of the lifted marks has residue field contained in $\mathbf F_{l^2}$: the unramified square Frobenius fixes all these prime-to-$l$ points. A $p$-th power there would reduce to a $p$-th power in $\mathbf F_{l^2}$, contradicting the choice.

Consequently the first integral coordinate is nonzero modulo $p$ for this actual prime conductor. The tame inertia argument, abelian-closure intersection computation, and all-level restriction of norm in the full auxiliary-ray construction apply unchanged. To check the assertion for every primitive marking, choose any unit $u\bmod q$. The CM action contains an automorphism fixing $E[\mathfrak f p^2]$ and $L=K(\mathfrak f p^2)$ and sending $Z_0$ to $uZ_0$. Indeed choose an element of $\mathcal O_K$ congruent to $1$ modulo $\mathfrak f p^2$ and to $u$ modulo $q$, and use the arithmetic Artin action of its ideal. Its finite CM factor at $\mathfrak f$ is one. This conjugacy preserves non-power status and both coordinate degrees after extension to $K^{\rm ab}$.

## Simultaneity and admissibility

For each $p$, the map $q\mapsto M_pq$ is injective. Summing Mikawa's exceptional-set bounds over all $p\le(\log Q)^B$ gives
$$
           O_{\kappa,D,E,s}\bigl(Q(\log Q)^{3B-D}\bigr).
$$
Choose $D>A+3B+1$. This proves the stated simultaneous estimate on a common rational auxiliary prime, including all levels of each indicated study prime. The degrees come from the original rings and the actual coefficient twist.

There is also a simultaneous congruence version. Fix $a\ge1$ and $c>0$, and let $d_Q$ be $3$ times the product of $p^a$ over the indicated inert primes $p\le c\log\log Q$. The elementary Chebyshev bound gives $d_Q\le(\log Q)^{O_{a,c}(1)}$. By the Siegel–Walfisz theorem the number of primes $Q<q\le2Q$ congruent to $-1\bmod d_Q$ is asymptotic to the usual dyadic logarithmic integral divided by $\varphi(d_Q)$, uniformly in this modulus. Choose $A$ larger than its fixed logarithmic exponent plus two. The exceptional set just proved is smaller than that main term. Thus one may require this one prime $q$ to be inert in $K$ and satisfy $p^a\mid q+1$ for all study primes in this growing window.

The field in the conclusion is the full ray field $K((q))$ before adjoining the anticyclotomic $p$-tower. Even at an admissible inert $q$, descending to the ring class field requires a norm over the rational residues in $(\mathcal O_K/(q))^\times$, and descending a second time to $K$ requires the remaining toric norm. Estimate (2) concerns the full two-dimensional grid before these norms. The auxiliary prime also varies with the study-prime window, so the proof supplies no assertion for the original conductor $1$.
