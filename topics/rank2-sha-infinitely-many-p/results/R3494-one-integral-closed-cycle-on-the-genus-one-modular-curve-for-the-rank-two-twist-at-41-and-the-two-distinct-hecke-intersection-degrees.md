# R3494 — One integral closed cycle on the genus-one modular curve for the rank-two twist at 41 and the two distinct Hecke intersection degrees

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-integral-closed-cycle-on-the-genus-one-modular-curve-for-the-rank-two-twist-at-41-and-the-two-distinct-hecke-intersection-degrees.md)。以下保留全部证明正文。

# One integral closed cycle on the genus-one modular curve for the rank-two twist at 41 and the two distinct Hecke intersection degrees

Use $X=X_0(32)$ as an elliptic curve, with origin the infinite cusp. Its unique normalized weight-two form $k$ is the form of $E_1:y^2=x^3-x$. The optimal model of $X$ is $y^2=x^3+4x$; the two models are $2$-isogenous. The cusp $0$ on the optimal model is $T=(2,4)$ of order four. See Ye Tian, [Congruent numbers and Heegner points](https://archive.ymsc.tsinghua.edu.cn/pacm_download/232/8762-35_Ye_Tian_Congruent_Numbers_and_Heegner_Points.pdf), Proposition 2.2 and its proof. Let $\chi=(\,\cdot\,/41)$ and let $f=k\otimes\chi$ be the form of $E_{41}:y^2=x^3-1681x$. The primitive twist has exactly the coefficients $\chi(n)a_n(k)$, including the vanished coefficients at the additive prime 41.

We first place the original $H_q(f)$ in the **whole absolute homology of $X$**, with an integral closed chain at each individual numerator. We then calculate a second, independent intersection on the actual $q$-Hecke correspondence of this same curve. Its two diagonal restrictions have different divisibility on the marked division branch. The argument identifies which intersection still involves the unknown native cycle.

## The fixed oriented chain

For a rational $r$ let $\gamma(r)$ be the projection to $X(\mathbf C)$ of the oriented geodesic from $\infty$ to $r$. Use its singular chain or its relative homology class, with the same orientation throughout. In particular, two different paths with the same endpoints can have different homology. Set
$$
 S(Y)=\sum_{v=0}^{39}(-1)^vY^v,\qquad S(Y)^3=\sum_{m=0}^{117}b_mY^m .
$$
The integer $7$ generates $(\mathbf Z/41)^\times$: its eighth and twentieth powers are $-4$ and $-1$ modulo 41, respectively. Thus $\chi(7)=-1$. At every fortieth root of unity other than $-1$, $S$ vanishes, and $S(-1)=40$.

Fix a good prime $q\nmid 2\cdot7\cdot41$ and an odd $M=p^a\mid q-1$ with $p\nmid40\cdot41$. Put $j:\mathbf F_q^\times\to\mathbf Z/M$ onto. For $y\in\mathbf F_q^\times$ choose $u\equiv1\bmod41$, $u\equiv y\bmod q$, and put
$$
 Z_y=\sum_{m=0}^{117}b_m\,\gamma\big(7^m u/(41q)\big),\qquad
 Z(q,j)=\sum_{y\in\mathbf F_q^\times}\binom{j(y)}2 Z_y
                         \pmod {M}.                                     \tag{1}
$$
Rational arguments differing by an integer determine the same projected oriented path: the corresponding translation fixes the starting cusp and is in $\Gamma_0(32)$. Every path of $Z_y$ starts at $\infty$ and ends at $0$ on $X$, since its reduced denominator is coprime to $32$. For example, for reduced $a/c$ of odd denominator, solve $Ac-32ba=1$ to write $a/c$ as the image of the cusp $0$ under $\Gamma_0(32)$. Since $\sum b_m=S(1)^3=0$, each individual $Z_y$ is an **integral absolute $1$-cycle**. This boundary computation does not identify its constituent paths with one another. There is no auxiliary arc in (1). Equivalently one may subtract the *same* fixed arc from $\infty$ to $0$ from each constituent; all its contributions cancel over the integers.

Let $u_+$ be the primitive generator of $H_1(X(\mathbf C),\mathbf Z)^+$ with positive real period. Then away from fixed normalization primes there is a fixed rational $v\ne0$ such that
$$
        [Z(q,j)] =40^2\chi(q)\,v H_q(f;j)\,u_+
                      \quad\hbox{in }H_1(X(\mathbf C),\mathbf Z/M).
 \tag{2}
$$
Thus all abelian deck monodromy on this fixed source at level $M$ vanishes when the right side vanishes. The cover $[M]:X\to X$ already detects the full class. Translation of every path by any one point of $X(\mathbf C)$ leaves its absolute class unchanged, by homotopy of translations. The translated constituents run from that point to its translate by $T$.

Here is the homology check. Temporarily allow the old residue $x$ to vary in $(\mathbf Z/41)^\times$ and work with the relative homology-valued table $\gamma(u/(41q))$. Multiplying the numerator of the path by $7^m$ acts on this **whole array** by multiplication by $[7]^{-m}$ on its two conductor coordinates. This identity is simply reindexing actual paths. It does not assert that $z\mapsto7z$ is an endomorphism of the fixed modular curve. On an old character row with evaluation $\eta(7)$ in this convention, the modifier in the new coordinate is $S(\eta(7)[7]^{-1})^3$. For every $\eta\ne\chi$ its augmentation vanishes to order at least three. One may make the old character projections after adjoining the fortieth roots of unity to $\mathbf Z_p$; this is faithfully flat and $40$ is a unit. Under $[y]\mapsto(1+X)^{j(y)}\bmod(M,X^3)$ all these rows disappear. Hence the two old labels $+1,-1$ give the same second coefficient because the sole surviving $\chi$ is even. Complex conjugation sends $\gamma(r)$ to $\gamma(-r)$ and $j(-1)=0$. Consequently (1) belongs to the $+$ absolute homology modulo $M$ even though it was formed using just the old label $1$ and the original oriented chains. The $+$ summand is generated by $u_+$ over $\mathbf Z/M$ since $p$ is odd and $X$ has genus one.

Normalize the real modular integral of $k$ by the real period of $u_+$. For the surviving old projection the primitive Gauss calculation on paths gives
$$
       \sum_{x\bmod41} \chi(x) F_k(u/(41q))
        =\chi(q)v F_f(41^{-1}y/q).
 \tag{3}
$$
In (3) the numerator on the right is taken modulo $q$, while on the left $u$ obeys the two CRT conditions for each $x$. To see the formula, write $u=41w+iq$. Summing over $i$ with weight $\chi(i)$ multiplies the $n$-th Fourier coefficient by $\sqrt{41}\chi(n)$, and $\chi(u)=\chi(q)\chi(i)$. Taking the real part preserves the identity. The nonzero rational $v$ includes the period ratio; equivalently (3) at all rational cusps and one nonzero rational $f$-symbol show rationality by the modular-symbol period theorem. A fixed clearing factor may be used throughout.

The augmentation and first coefficient of $\Theta_q(f)$ vanish modulo $M$. Indeed $L(f,1)=0$ since the algebraic rank is at least two and the analytic rank-zero theorem applies. The root number of the congruent-number curve for $41\equiv1\bmod8$ is $+1$, giving the first-coefficient vanishing by Fricke as in the [two physical rows at five](../notes/2026-12-14-two-individual-residues-at-five-on-a-fixed-rank-zero-twist-and-one-physical-row-for-the-entire-original-second-coefficient.md). Thus the surviving modifier and $[41]$ act on the second coefficient by $40^3$. Inverting the old character transform for one physical residue contributes $1/40$. Integration on the positive homology line detects its coefficient on $u_+$, proving (2).

For the rank lower bound one can use $P=(841,24360)$ and $Q=(1681/9,67240/27)$ on the indicated curve. These coordinates also occur in the [explicit two-descent verification for 53792e1](https://gist.github.com/MoistGavin/72649f5513f3e64f2f6b20aff07e73c3). Here is a short independence check. In the full two-descent with coordinates $x,x-41,x+41$, their square classes are $(1,2,2)$ and $(1,82,82)$. Their second coordinates are independent modulo squares. The first coordinates of the three nonzero two-torsion classes are $-1,41,-41$, by the usual extension of the Kummer map at a root. Therefore the two point classes are independent also modulo two-torsion, proving rank at least two. No numerical test of a tame symbol is used.

## The actual Hecke divisor and the twisted anti-diagonal

Let $\mathscr H_q$ be the $q$-Hecke correspondence on $X^2$ with its ordinary cycle multiplicities, and $L_q=\mathcal O(\mathscr H_q)$. Write $a_q=a_q(k)$. Relative to the product of the principal polarizations on $X^2$, the homomorphism to the dual induced by $L_q$ is
$$
               \begin{pmatrix}q+1&-a_q\\-a_q&q+1\end{pmatrix}.
 \tag{4}
$$
Indeed the degrees on the two fibers are both $q+1$, the degrees of the two degeneracy maps at this good prime. For a graph or a general correspondence the off-diagonal entries of its divisor homomorphism are minus its push-pull on the Jacobian and its Rosati adjoint. This follows by restricting its line bundle to translated fibers: the change of the point-divisor under the correspondence has the opposite sign to the identification $P\mapsto t_P^*\mathcal O(0)\otimes\mathcal O(0)^{-1}$. The diagonal graph gives entries $-1$, fixing the convention. The actual correspondence acts by $[a_q]$ since the elliptic Jacobian of $X$ has just the one newform. Formula (4) follows, including the integral off-diagonal. For $\iota_\pm(z)=(z,\pm z)$ the actual intersection degrees are respectively
$$
   \deg \iota_+^* L_q=2(q+1-a_q),\qquad
   \deg \iota_-^* L_q=2(q+1+a_q).
 \tag{5}
$$
Their difference cannot be removed by translating either graph. In particular translation of the entire correspondence and applying the Hecke branches at a translated point are distinct operations on the marked paths.

Take a rational $q$ split in $\mathbf Q(\sqrt{41})$ and with identity Frobenius on $X[M]$. The rational $2$-isogeny and the split quadratic twist identify the $M$-division condition with that of $E_{41}$. Then $M^2\mid\#X(\mathbf F_q)=q+1-a_q$, whereas $2(q+1+a_q)=8\bmod M$. Over $\mathbf Q(\sqrt{41})$, conjugation takes the images of the two rational $E_{41}$-points in the untwisted curve to their negatives. Composing with the rational isogeny gives points of $X$ with this same anti-invariance. The anti-diagonal in (5) is therefore the graph of the sign on these two embeddings.

For any pair of marked vectors $V,W\in X[M]$, use the theta group of $(\iota_\pm^*L_q)^{\otimes M}$. Its commutator on $X[M]$ is the Weil pairing $e_M(V,W)$ raised to $\deg\iota_\pm^*L_q$, with simultaneous inversion if the opposite commutator convention is used. Indeed on an elliptic curve a degree-$d$ line bundle differs from $\mathcal O(d[0])$ by an element of $\operatorname{Pic}^0$; its polarization is $[d]$ and the theta commutator of its $M$-th tensor power restricts to $e_M^d$. On an actual unit wedge the anti-diagonal commutator is primitive of order $M$, whereas its diagonal counterpart is $1$. This is an independent geometric intersection computation on the full Hecke divisor.

For completeness, such point markings occur at every depth for all sufficiently large split $p$ for $\mathbf Q(i)$. Work over $K=\mathbf Q(i)$ with $E_{41}$ and transport by the twist on the split auxiliary primes. The two rational points above are independent over $\mathbf Z[i]$, by conjugating a putative relation and separating the real and imaginary parts. Finite generation of $E_{41}(K)$ and finite saturation of their span give independent reductions at each prime of $K$ over every sufficiently large split $p$. Ordinary inertia at these two primes generates the two full split Cartan axes on $E_{41}[M]$, using the determinant and connected-étale splitting. For either residual CM line the Kummer coordinates of the two points restrict independently to $K(E_{41}[M])$. Indeed the restriction kernel in $H^1$ is zero because the Cartan has a central scalar acting on this line by $2$. A residual relation would then violate independence in the corresponding CM-isogeny Kummer quotient of $E_{41}(K)$. Equivalently one can project the usual $p$-Kummer map by the two idempotents of $\mathbf Z[i]/p$. The two row projections of the translation image are therefore full modulo $p$. Cartan stability and its distinct line characters separate the two rows, and reduction followed by Nakayama gives the full four-coordinate translation image modulo $M$. The fixed quadratic extension $K(\sqrt{41})$ is unramified over $p$ and so is disjoint over $K$ from the division field: the two $p$ inertia groups already generate the Cartan. The additional point-division group is a $p$-group and preserves this disjointness. Chebotarev now gives split rational auxiliary primes with the claimed unit wedge and split twist marking. A prime-to-$p$ isogeny scales a primitive Weil exponent by a unit.

The integral intersection in (5) counts the full correspondence on the indicated graph. An intersection in which the first loop is instead the particular cycle (1) is linear in that loop, and (2) supplies its original $H_q$ factor. The nonzero anti-diagonal degree in (5) alone does not transfer its unit to this weighted loop. Completing the original infinitude assertion still requires a nonzero intersection with that specific cycle for infinitely many study primes, or another independent arithmetic bound.
