# R2252 — Integral prescription of the two first tame blocks with disjoint conductors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-integral-prescription-of-the-two-first-tame-blocks-with-disjoint-conductors.md)。以下保留全部证明正文。

# Integral prescription of the two first tame blocks with disjoint conductors

Keep $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, $p$ sufficiently large split in $F$ and $\mathbf Q(\sqrt{-3})$, and
$$
            k=\mathbf F_p,\qquad S=\operatorname{Sel}_p(E/\mathbf Q),
                        \qquad d=\dim_k S,\qquad a=\binom d2.
$$
We give a lifting and support refinement of the [simultaneous quadratic prescription](../notes/2026-12-12-arbitrary-simultaneous-quadratic-blocks-and-two-actual-tame-generators-for-the-whole-divisible-group.md). In particular one can prescribe the *integral* tangent of the projected first nonzero moment, even if its reduction is zero. Only the residual one-direction mixed variation is used to choose the primes.

## Assertion

For each depth $B\ge1$ one can first choose a finite product of deep acyclic prime coordinates as in [the mutual splitting construction](../notes/2026-12-12-one-actual-tame-heegner-orbit-for-all-original-marks-and-conductor-independent-complete-trace-operators.md). Use the actual alternating graph of [the integral point theorem](../notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md) at wild augmentation. Choose the constant basis, for example putting all constant elementary pairs in order and then adapting the free part to the old point lattice. Lift the entries to formal series in the odd group parameters $(\sigma_i-\sigma_i^{-1})/2$, with the positive block even, the last column odd, and the same constant matrix. Such lifts exist by the invertible formal change of parameters and parity projection. Write $V=\mathbf Z_p^d$ for the positive parameter lattice.

After these choices one may specify any two rows $\lambda_1,\lambda_2\in V^\vee$ independent modulo $p$, and **any** three alternating forms $Q_{11},Q_{12},Q_{22}\in\bigwedge^2 V^\vee$. There is a quotient with group $C_{p^B}^2$ whose two defining rows on the prime product have disjoint supports. In the formal substitution to this quotient one can arrange, over $\mathbf Z_p$, that the linear mixed column and the quadratic positive block are
$$
 \begin{split}
  \lambda(u,v)&=u\lambda_1+v\lambda_2,\\
  Q(u,v)&=u^2 Q_{11}+uv Q_{12}+v^2Q_{22}
                                  +\lambda(u,v)\wedge v b
 \end{split}                                                        \tag{1}
$$
for some $b\in V^\vee$. The term involving $b$ has no effect on the positive Pfaffians formed using that column and block, even after adding any constant alternating form. Integral equality refers to compatible choices of lifts of the two defining rows, hence of the substituted formal series. It implies the corresponding congruences at all relevant finite depths. No claim is made that the higher coefficients of a finite group ring presentation are canonical.

For each $1\le n\le B$ write $D_n$ for the quotient field at depth $n$ in both directions. If $C/F$ is a cyclic quotient of $D_n/F$ of degree $p^n$ with both coefficients units, then $D_n/C$ is cyclic of degree $p^n$, everywhere unramified and split completely at all primes over the conductors, the bad primes and $p$.

## A smooth value on a large space

Let $A$ be a vector space of dimension $a$ over $k$. Suppose a quadratic polynomial $q:U\to A$ on a finite-dimensional vector space has the property that the polar form of every nonzero scalar combination has rank at least $M$, with $M>2a+4$. Every target has a preimage where the differential is onto. Indeed by the differenced character estimate in the simultaneous prescription, the proportion attaining the target is at least $p^{-a}-p^{-M/2}$. For each nonzero $\xi\in A^\vee$ the equation $d(\xi q)=0$ is an affine linear system with rank at least $M$. The union of its solution sets thus has proportion less than $p^{a-M}$, strictly smaller than the preceding lower bound. This works with arbitrary translations and linear terms. Restricting to a subspace of codimension $c$ costs at most $2c$ in each polar rank, by deleting the corresponding rows and columns.

## Finite choice of two supports

In residual coordinates denote the linear map of the last column by $\ell$, the positive quadratic map by $q$ and its polarization by $P$. The target for $q$ is $A=\bigwedge^2 S^\vee$ in a chosen basis. We use the following intrinsic properties established in the [quadratic variation theorem](../notes/2026-12-10-the-alternating-quadratic-obstruction-on-every-split-hyperplane-and-its-full-normal-variation.md), the [fresh-direction argument](../notes/2026-12-10-a-rational-normal-curve-of-actual-split-kummer-directions-in-one-bicyclic-field.md) and the mutual splitting construction cited above.

* Each fresh support can span all first rows. On the subspace of zero first row every scalar quadratic polarization can simultaneously be given arbitrarily large rank, by finitely many primes. The argument uses a preliminary independent zero-row space, then for each nonzero vector and each nonzero scalar functional supplies a fresh vector pairing nontrivially with it.
* For a fixed direction $x$ of nonzero row, fresh zero-row directions $y$ span all the values of
$$
                       P(x,y)|_{\ker\ell(x)} .
$$
This is the mixed variation with the fresh first row zero. The intrinsic restriction is unchanged upon passing to a larger support. In particular a change of quadratic representative by a wedge with the row changes the mixed form only by a wedge with $\ell(x)$ here.

Choose the first support with surjective rows and with all ranks on its zero-row space greater than $2a+4$. For **every** residual vector $x$ on this finite support with nonzero row include in a second, disjoint support a finite list witnessing the second property. Enlarge the second support so its first rows span, and the ranks on its zero-row space are greater than $4a+4$. All enlargements can retain mutual splitting at the initial depth. There are only finitely many tests, and each uses a fresh prime subject to finitely many splitting conditions. This order of choices ensures the properties hold in the graph of the combined product, irrespective of the later choice of constant basis. For zero-row restrictions and the mixed restrictions used here, a basis change acts by invertible linear identifications.

## Integral solution

Take the formal series on the product, and use the same letters $\ell,q,P$ for their integral coefficients in degrees one and two and the polarization. Their domains are now the free $\mathbf Z_p$-modules of exponent rows, with one summand for each support. Formal substitution of a group generator by an exponent row has the asserted linear map and no quadratic term in odd parameters. More explicitly $(1+t)^c$ for $c\in\mathbf Z_p$ has integral coefficients, and inversion of the corresponding group element reverses its odd parameter. Thus evaluating the linear and quadratic polynomials on these rows gives the actual first two blocks in the substituted lift.

First solve on the first support
$$
                    \ell(x)=\lambda_1,\qquad q(x)=Q_{11}.            \tag{2}
$$
Modulo $p$ fix the row and use the smooth value assertion on its affine fiber. This gives a solution where the differential of the combined map is surjective, since the quadratic differential already surjects on the kernel of the row. Lift one digit at a time: the change at the next digit is given by that differential on the added correction, which always solves the required equations. Completeness gives $x$ satisfying (2).

With this $x$ fixed, solve on the other support with the extra vector $b$ the equations
$$
 \ell(y)=\lambda_2,\qquad P(x,y)-\lambda_1\wedge b=Q_{12},
           \qquad q(y)-\lambda_2\wedge b=Q_{22}.                    \tag{3}
$$
The first two equations are linear and jointly surjective modulo $p$. Indeed the mixed restriction on the zero-row space gives all forms on $\ker\bar\lambda_1$, and the kernel of the restriction on alternating forms consists precisely of wedges with $\bar\lambda_1$. Choose a residual solution of those equations. Holding $b$ fixed there, one may still vary $y$ by the kernel of the **whole** mixed map on the second zero-row space. Its codimension in that space is at most $a$. Each polar rank on it remains greater than $2a+4$. The smooth value assertion for the last equation gives a simultaneous solution where its differential surjects even on these permitted variations. Thus the combined differential of (3) is onto and the same digit lifting gives $y,b$ integrally.

The two exponent rows are independent modulo $p$ by their first rows. Project the prime product by their reductions modulo $p^B$. Substituting $ux+vy$ at the linear level now proves (1). A wedge with the last column vanishes in every positive Pfaffian containing that column by alternation, equivalently by elementary simultaneous row and column operations.

Finally each conductor prime has its decomposition subgroup in a single axis by disjointness and mutual splitting. Either axis injects under any row with two unit entries modulo $p^n$. The decomposition subgroup in the relative extension is consequently trivial at those primes. The old bad primes and $p$ already split in the product. This proves the asserted unramified property, including when a nonzero exponent row entry is divisible by $p$.

The construction gives freedom of the first two blocks at a **fixed finite** conductor product for each chosen maximum depth. It supplies no infinite tame $\mathbf Z_p$-extension on fixed finite support and imposes no condition yet at infinitely many different study primes.