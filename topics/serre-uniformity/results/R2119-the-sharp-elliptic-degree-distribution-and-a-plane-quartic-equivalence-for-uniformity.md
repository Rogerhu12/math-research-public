# The sharp elliptic-degree distribution and a plane-quartic equivalence for uniformity

Let $C/\mathbf Q$ be a smooth geometrically connected genus-three curve. Denote by $r(C)$ the least degree of a nonconstant map over $\overline{\mathbf Q}$ to any elliptic curve when such maps exist. Suppose $J_C=\operatorname{Jac} C$ is geometrically isogenous to $E^3$ for some non-CM $E/\mathbf Q$. Define $m(C,E)$ to be the exponent of the kernel of the evaluation isogeny
$$
          E\otimes_{\mathbf Z}\operatorname{Hom}_{\overline{\mathbf Q}}(E,J_C)
                    \longrightarrow J_C .                            \tag{1}
$$
Concretely choose a basis of the free rank-three Hom group and sum its three maps on $E^3$. A basis change preserves the exponent. Set $m=1$ for zero kernel.

**Theorem (proved).** The following assertions are equivalent.

1. Serre uniformity for all non-CM $E/\mathbf Q$.
2. An absolute upper bound on $r(C)$ for all the pairs $(C,E)$ above.
3. There are absolute constants $0\le b<\sqrt{8/3}$ and $B$ such that
$$
                        r(C)\le b\sqrt{m(C,E)}+B                   \tag{2}
$$
   just for smooth rationally defined plane quartics with exactly one rational bitangent, trivial geometric automorphism group and the indicated geometric isogeny. One can further require $m(C,E)$ prime, the kernel in (1) of order $m(C,E)^2$, and $J_C$ rationally isogenous to $F^2\times F^\varepsilon$ for a quadratic twist $F$ of $E$ and a nontrivial quadratic character $\varepsilon$.

There is an asymptotic formula on the *whole* [actual spectrum](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md) of any exceptional $p>37$. For every member, $m(C,E)=p$ and the kernel in (1) has order $p^2$. Uniformly along any sequence of such pairs with $p\to\infty$, for every continuous $g$ on $[0,\sqrt{8/3}]$,
$$
 \frac{1}{\#\mathcal C_p}\sum_{C\in\mathcal C_p}g\left(\frac{r(C)}{\sqrt p}\right)
 \ \longrightarrow\
 \frac3\pi\int_{\mathcal F} g\left(\frac{\sqrt2}{y}\right)
                                     \frac{dx\,dy}{y^2},           \tag{3}
$$
where $\mathcal C_p$ counts the curves once up to geometric isomorphism and
$\mathcal F=\{x+iy:y>0,\ |x|\le1/2,\ x^2+y^2\ge1\}$. In particular
$$
          \max_{C\in\mathcal C_p}r(C)
                  =\big(\sqrt{8/3}+o(1)\big)\sqrt p .             \tag{4}
$$
Equations (3)–(4) are implications for actual exceptional pairs. They do not assert existence for arbitrarily large primes.

## 1. The full evaluation lattice on the actual spectrum

Use [the bitangent theorem](R2119-one-rational-bitangent-and-the-full-bitangent-field-on-every-actual-quartic.md) and work geometrically, so the separate Torelli twist is immaterial. Removing the graph at two first identifies the threefold with a quotient of $E^3$ by a group $H\subset E^3[p]$ of order $p^2$. In coordinates before the quotient at two the $p$-part consists of $(0,v,uv)$, where $u$ has no eigenline. It meets every copy $(aP,bP,cP)$, for $(a,b,c)\in\mathbf F_p^3$ nonzero and $P\in E[p]$, only at zero. The change $(P,Q)\mapsto(P+Q,P-Q)$ on the last two geometric factors is invertible on the multiplicity space modulo $p$. Hence the assertion remains true after taking the quotient at two.

Write $f:E^3\to J_C$ for this geometric quotient after the polarized identification. The three columns of $f$ are a full Hom basis. Indeed, $[p]$ on the source factors through $f$, giving $g_0:J_C\to E^3$ with $g_0f=[p]$ and $fg_0=[p]$. For any $h:E\to J_C$ the column $g_0h$ is integral and sends $E[p]$ into $H$. By the preceding intersection property it is divisible by $p$ as an integral column. Thus $h=f(g_0h/p)$ since Hom is torsion free. Independence follows by composing with $g_0$. This proves the kernel assertions.

## 2. Sampling the correct genus of CM points

A reduced form $rX^2+2sXY+tY^2$ of determinant $2p$ gives the point
$$
                         \tau=\frac{-s+i\sqrt{2p}}r\in\mathcal F .
$$
The exact spectrum identifies its minimum $r$ with $r(C)$. In particular $r(C)/\sqrt p=\sqrt2/\operatorname{Im}\tau$. Reduced boundary identifications give the same value, and it extends continuously by zero at the cusp. Equivalently the reduced imaginary part is the maximum of the imaginary parts in the modular orbit. The largest possible value of the normalized minimum is $\sqrt{8/3}$.

There is a genus restriction in this sampling. Proper classes in the negative genus correspond to one coset of the square subgroup of the ideal class group of discriminant $-8p$, of index two. We use [Harcos–Michel, *The subconvexity problem for Rankin–Selberg L-functions. II*, Theorem 6 and §6.4](https://users.renyi.hu/~gharcos/rankinselberg.pdf), at modular level one. The discriminant is fundamental, the Heegner conditions at level one are empty, and the index is bounded while the class number tends to infinity by Siegel. The orbit of this subgroup starting at any point of our coset is therefore equidistributed with respect to probability hyperbolic measure. This applies to the continuous function $g(\sqrt2/\operatorname{Im}\tau)$ in reduced coordinates. Passing to improper classes identifies pairs under inversion, preserving the minimum. There is at most one singleton in the coset, negligible in the normalized average. This proves (3). For instance the limiting fraction with $r(C)\le u\sqrt p$ is $3u/(\pi\sqrt2)$ for $0<u\le\sqrt2$, by integrating the strip above $\sqrt2/u$. Every neighborhood of the upper endpoint has positive measure, proving (4). The result is unchanged if one deletes the at most two small-minimum classes of the exact spectrum.

## 3. The implication from uniformity with no given field of isogeny

Assume statement 1. For an arbitrary pair in statement 2, the action on the geometric Hom lattice of (1) has finite image in $\mathrm{GL}_3(\mathbf Z)$, since a basis is defined over a finite extension. Its order is bounded by $D=|\mathrm{GL}_3(\mathbf F_3)|$ by the torsion-freeness of the principal congruence kernel at three. For the latter, a nonidentity matrix $I+3^aX$ with $a\ge1$ and $X$ nonzero modulo three cannot have prime order: a power by a prime other than three preserves the first depth, and cubing increases it by exactly one. Thus all columns are defined over one field $F_0$ of degree at most $D$.

There is an absolute integer $M$ such that the unital algebra generated by the image of $G_{F_0}$ on each $T_\ell E$ contains $M^2 M_2(\mathbf Z_\ell)$. Here are the bounded-degree details of the [elliptic-square argument](R2119-a-single-rational-abelian-surface-and-the-global-uniformity-question.md). At $\ell>D$ above the assumed uniformity constant the residual image over $\mathbf Q$ is full. The subgroup over $F_0$ has index at most $D$. Each elementary unipotent cyclic group of order $\ell$ meets it in index at most $D$, so is contained in it. These unipotents generate the full residual matrix algebra, and Nakayama gives the integral assertion. At the finitely many smaller primes use the fixed-prime uniform open image theorem of Arai as in the cited proof. Over $\mathbf Q$ both elementary unipotent directions occur with bounded $\ell$-adic depth, uniformly in the non-CM rational curve. Raising to $D!$ puts these elements in the image over $F_0$ by the coset action, with another bounded depth loss. Subtracting the identity and multiplying matrix units gives the claim for some common $M$.

Write $H'$ for the kernel of (1). It contains no nonzero multiplicity line on $E[\ell]$ for any $\ell$: if a nonzero column modulo $\ell$ sends $E[\ell]$ into $H'$, the corresponding integral combination of basis maps kills $E[\ell]$ and factors through $[\ell]$, contradicting the basis condition. Its $\ell$-primary part is stable under the above algebra, acting on the elliptic coordinate simultaneously in all three slots. If $M^2 H'[\ell^\infty]\ne0$, this latter group is stable under all matrix units. It then contains a nonzero element killed by $\ell$, and applying the matrix units to a nonzero row produces a whole multiplicity line. This contradiction proves $m(C,E)\mid M^2$.

Finally pull back the principal polarization to $E^3$ along (1). Its positive definite ternary integral matrix $P$ has $\det P=|H'|\le M^{12}$ by the degree formula. Minkowski's theorem gives a nonzero vector of norm $O((\det P)^{1/3})$, where norm means its quadratic value. The corresponding elliptic image has restriction degree at most this value, since one divides by the degree of the parametrization. The elliptic restriction criterion in the exact spectrum gives statement 2.

## 4. Converse

Statement 2 implies 3 with $b=0$. If uniformity fails, take actual exceptional pairs with $p$ tending to infinity, using the nonsplit normalizer reduction as in the single-surface theorem. Select a maximizing curve in (4) from each pair. Its minimum exceeds four for large $p$. By the bitangent theorem it is a plane quartic with one rational bitangent and trivial geometric automorphism group. The twist and kernel statements give even the extra restrictions of 3. Dividing (2) by $\sqrt p$ contradicts (4). This completes both implications. Proving the needed bound on these quartics remains open.
