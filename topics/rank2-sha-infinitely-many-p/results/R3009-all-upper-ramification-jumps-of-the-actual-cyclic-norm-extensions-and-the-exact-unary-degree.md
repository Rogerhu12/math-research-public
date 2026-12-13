# R3009 — All upper ramification jumps of the actual cyclic norm extensions and the exact unary degree

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-all-upper-ramification-jumps-of-the-actual-cyclic-norm-extensions-and-the-exact-unary-degree.md)。以下保留全部证明正文。

# All upper ramification jumps of the actual cyclic norm extensions and the exact unary degree

Use $Q_{D,b}=f_D(P_b)$ in $L_b=\mathbf Q_p(P_b)$, $D=A,C$, and the [cyclic extensions](../notes/2026-12-13-a-single-local-norm-of-the-base-cm-generator-detects-the-entire-usual-primary-in-cyclic-extensions-of-full-degree.md)
$$
 M_{D,b}=L_b([\pi^b]^{-1}Q_{D,b}).
$$
Write $e_b=(p-1)p^{b-1}$, $\lambda_A=\lambda_p$ for the original **unary** degree, $\lambda_C=1$ for the degree of the differenced reference, and
$$
       w(r)=r+\left\lceil r/(p-1)\right\rceil,\qquad
                           j_D=1+(p-1)w(\lambda_D).
$$
For all $b\ge3$ and all sufficiently large primes on the same strong ray, the entire list of upper jumps of $M_{D,b}/L_b$ is
$$
                p^b-j_D+i e_b,\qquad 0\le i<b.                         \tag{1}
$$
This also holds at $b=2$ for $C$, and for $A$ if the first pure wild orbit has nonzero central value. The extensions in (1) are totally ramified of degree $p^b$. Writing $d_D$ for the valuation of the relative discriminant in $L_b$, one has in the common range
$$
                      d_C-d_A=(p^b-1)(j_A-j_C).                        \tag{2}
$$
Thus equality of their discriminant exponents at even one common level is equivalent to $\lambda_p=1$, which forces finiteness of the entire usual primary. The jumps measure the degree, whereas the specified base norm in the cyclic extension measures the first coefficient with all its digits.

## From the genuine reduction to the nondivisible depth

For a reduced map $F$, take the logarithmic derivative $B_F$ and its measure as in the [complete characteristic-p module](../notes/2026-12-13-the-complete-module-of-tame-equivariant-formal-maps-over-the-prime-field-and-the-integral-ordinary-quotient.md). The derivative here is the ratio of the pulled back invariant differential to the input invariant differential. Its order is thus the order of the ordinary formal derivative of $F$ in $t$, since both changes of frame are units. For $\bar f_D$ the total mass is zero and its unit part, pushed to the quotient by tame multiplication, has order $\lambda_D$ in the group variable. For $C$ this is $T\overline U_C$ by (5) there. For $A$ it is $\overline U_A$ by (2) there. By Cartier, its nonunit part has transform of order at least $p$ times the order of the full transform: the masses at $pD'$ are the $p$th powers of those at $D'$. The full transform has positive order since the total mass is zero, and is nonzero by the unit part. Hence its initial order is exactly that of the unit part.

Here is a proof of the required order rule over $k=\overline{\mathbf F}_p$. Write $X=1+Z$, take the tame-average transform $B_0=(p-1)^{-1}\sum_{\epsilon}X^\epsilon$, and let $\delta B=B(X^\gamma-1)-B(Z)$ in the $Z$ coordinate. All tame-invariant measures on the units correspond by pushforward to $k[[T]]$, with $T$ acting by $\delta$ and $1$ represented by $B_0$. The transforms $\delta^r B_0$ are nonzero since their pushforwards are $T^r$. Their initial orders strictly increase since $\delta$ kills constants and strictly raises positive orders. Therefore every nonzero unit transform with projected initial degree $r$ has the order of $\delta^rB_0$.

The possible such orders are exactly
$$
                      l\ge0,\qquad p-1\mid l,\quad p\nmid l+1.
$$
The first condition on divisibility follows from tame invariance. For the second, the transform is $X\,dH/dZ$ for some $H$: integrate the measure on units after dividing its weights by $x\in\mathbf Z_p^\times$ and take the Amice transform. Thus a first exponent $l$ with $p\mid l+1$ is impossible. Conversely take $X\,d(Z^{l+1})/dZ$. It is supported on units since logarithmic differentiation multiplies each mass by its argument modulo $p$. Tame averaging preserves the nonzero first term at the allowed exponents. Hence every allowed exponent occurs. Their increasing enumeration beginning with $l=0$ at index zero is $(p-1)w(r)$. It follows that the first nonzero term of $\overline f_D$ whose exponent is prime to $p$ has degree exactly $j_D$.

Throughout the range in the statement, $j_D<e_b$. For $b\ge3$ this uses the [endpoint estimate](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md) $\lambda_p\le(1/2+o(1))p(p-1)$; for $b=2$ in the nonvanishing case use [the first orbit bound](../notes/2026-12-12-packing-short-eisenstein-rotations-and-a-lossless-quarter-power-bound-for-the-first-wild-layer.md) $\lambda_p<p-1$. The reference has $j_C=2p-1$.

Use integer valuation on $L_b$. The parameter of $P_b$ is a uniformizer by the height-one division series. Modulo $p$ the ring of integers is $\mathbf F_p[t]/t^{e_b}$ in this parameter, by total ramification and the Eisenstein polynomial. The action of $[\pi]$ is $t\mapsto t^p$ on the special fibre. We can consequently subtract $[\pi]W$ for $W\in\mathcal F(\mathfrak m_{L_b})$ from $Q_{D,b}$ to attain valuation $j_D$, and cannot attain anything larger. Indeed all terms before $j_D$ are powers of $t^p$ modulo $p$, and the residue field is perfect. When two inputs agree through degree $j_D-1$, formal subtraction has the same leading discrepancy as ordinary subtraction. This proves the exact assertion independent of every choice of lift.

## The first break and its successors

Use the adjusted point of valuation $j=j_D$. Its $[\pi]$-preimage $R$ has valuation $j/p$ in base units. In fact $[\pi](x)$ has linear coefficient $\pi$, first unit term in degree $p$, and all terms of degrees from two to $p-1$ divisible by $\pi$. For positive valuations below $e_b/(p-1)$ it multiplies the valuation by $p$; at or above that threshold the image has valuation at least $p e_b/(p-1)>j$. As $p\nmid j$, the first division field is totally ramified of degree $p$. This is also the first division field of the original point by the adjustment. The full division field is cyclic of degree $p^b$: its translation subgroup inside the cyclic $\mathcal F[\pi^b]$ maps onto $\mathcal F[\pi]$ by $[\pi^{b-1}]$ and is therefore the whole group. The unique degree-$p$ subextension being ramified forces total ramification.

In integer units of the first division field, the parameter of $R$ has valuation $j$ and any nonidentity automorphism changes it by an ordinary difference of valuation $p e_b/(p-1)=p^b$, the valuation of a nonzero $[\pi]$-torsion point there. The formal addition correction multiplies the difference by a unit. Use as uniformizer the parameter of $R$ to the power $a$ times the base uniformizer to the power $c$, with $aj+cp=1$. Since $a$ is prime to $p$, the valuation of the multiplicative difference from one is $p^b-j$, the first break. Here upper and lower numbers agree.

For a faithful character $\chi$ of the full extension in local reciprocity, $\chi^{p^{b-1}}$ therefore has last nontrivial unit depth $h=p^b-j>e_b/(p-1)$. For any character $\rho$ whose $p$th power has last depth $h$ above this threshold, its own last depth is $h+e_b$: raising to $p$ maps $1+\mathfrak m^h$ onto $1+\mathfrak m^{h+e_b}$ and similarly at $h+1$, by the local logarithm. Applying this successively proves (1) by the ramification theorem of local class field theory. There are $\varphi(p^{i+1})$ characters with conductor exponent $1+p^b-j_D+i e_b$ for each $i$. Summing by the conductor-discriminant formula gives (2). For the reciprocity filtration and abelian conductors see [Milne, Class Field Theory](https://www.jmilne.org/math/CourseNotes/CFTc.pdf).

This gives the full break sequence for these cyclic fields in the stated range. Higher valuation of a nonzero original derivative is not excluded by unequal discriminants, and equality at infinitely many study primes remains to be established.
