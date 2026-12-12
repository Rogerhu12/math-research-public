# R2648 — Two simple anticyclotomic factors and the exact quadratic-jet criterion for the original Katz function

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-simple-anticyclotomic-factors-and-the-exact-quadratic-jet-criterion-for-the-original-katz-function.md)。以下保留全部证明正文。

# Two simple anticyclotomic factors and the exact quadratic-jet criterion for the original Katz function

Let $E:y^2=x^3+225$, let $K=\mathbf Q(\sqrt{-3})$, and let $p$ be a sufficiently large good ordinary prime. Write $D_\infty$ and $C_\infty$ for the anticyclotomic and cyclotomic $\mathbf Z_p$-extensions of $K$. Take the actual one-CM-slot Katz function $\mathcal L$ of Agboola–Howard, with the finite CM character and Tate conventions in their introduction already incorporated. Its augmentation specializes at the original curve. Write $X,Y$ for parameters in the cyclotomic and anticyclotomic directions, respectively, and let $\mathcal L_0(Y)=\mathcal L(0,Y)$. All orders, elementary divisors and jets below are at the characteristic-zero augmentation. In particular the second derivative below is taken with respect to the anticyclotomic variable. Set
$$
r=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty].
$$
Then
$$
\begin{aligned}
\Sha(E/\mathbf Q)[p^\infty]\ \text{is finite}
&\quad\Longleftrightarrow\quad [Y^2]\mathcal L_0(Y)\ne0\\
&\quad\Longleftrightarrow\quad
\mathcal L\bmod (X,Y)^3\ne0.
\end{aligned} \tag{1}
$$
In all cases the completed ordinary anticyclotomic dual Selmer module at the augmentation has two length-one elementary divisors. More precisely, for $R=\mathbf Q_p[[Y]]$ its decomposition includes
$$
                       X^*_{\rm ac,aug}\ \simeq\
                    (R/YR)^2\oplus N,\qquad
                  \dim_{\mathbf Q_p}N/YN=r.
\tag{2}
$$
The two indicated factors can be selected even when there are further length-one factors. In particular $\operatorname{ord}_Y\mathcal L_0=2+\operatorname{length}_R N$. These assertions use the anticyclotomic height on the two known rational points from [R2644](../notes/2026-12-12-a-nonzero-anticyclotomic-height-of-two-independent-rational-cm-points-in-every-large-ordinary-characteristic.md).

## The quadratic term of the original series

Choose the split CM summands $V$ and $V^*(1)$ of the rational Tate module over $K$. For either summand, Shapiro's lemma identifies the usual Selmer space with the usual rational Selmer space for $E$ over $\mathbf Q$. Indeed $\operatorname{Ind}_{G_K}^{G_{\mathbf Q}} V\simeq V_pE$; induction respects the local finite conditions, including the two split places above $p$. Equivalently one restricts to $K$, pairs each vector with its complex conjugate and projects onto a single CM slot. Consequently the dimensions of the two opposite Selmer spaces are both
$$
              d=\operatorname{rank}E(\mathbf Q)+r=2+r .
$$
This uses the ordinary Kummer exact sequence and cofiniteness of the usual $p$-primary group.

Perrin-Riou's *Arithmétique des courbes elliptiques et théorie d'Iwasawa*, chapter V, Theorem 17, equation (19), determines the first possible degree of the **two-variable characteristic series**. It is at least $d$. Its term in degree $d$ equals a nonzero scalar times the determinant of the universal linear height pairing on the two whole compact Selmer groups, after rationalization. Perrin-Riou's exponent contains both the CM rank of $E(K)$ and the rank of the Tate module of the CM component of $\Sha(E/K)$. Her arithmetic multiplier uses the finite quotient of the relevant $\Sha$ by its divisible subgroup and the ordinary Euler factors. This statement thus also applies when $r>0$. The good ordinary Euler factors at the augmentation are nonzero: a Frobenius eigenvalue has complex absolute value $\sqrt p$, so the possible eigenvalue $1$, or its dual counterpart after the standard twist, does not occur. Perrin-Riou uses both the characteristic series and its translated version; we read (19) at the augmentation of the characteristic series. Rubin's two-variable main conjecture, with the conventions of the Agboola–Howard introduction, identifies this with the germ of the indicated Katz branch up to a unit and an allowed change of coordinates. One can work in logarithmic tangent parameters throughout. Extending the coefficient field for Katz's periods preserves the vanishing tests.

Let $P,Q$ be independent rational points. With their projections to the first CM slot on the left and their complex conjugate projections on the right, the cyclotomic height block $C$ is symmetric and the anticyclotomic height block $A$ is skew-symmetric. To see this, interchange the two arguments of the symmetric height, then conjugate to restore the original slots. The cyclotomic idèle character is fixed by conjugation and the anticyclotomic character is negated. This is also the identity between a one-sided matrix and the transpose matrix for the conjugate direction in Perrin-Riou's discussion following Theorem 17. By R2644 we have
$$
                   A=\begin{pmatrix}0&a\\-a&0\end{pmatrix},
                   \qquad a\ne0.
$$
If $r=0$, these two blocks comprise the entire pairings. Choosing $X,Y$ compatibly with the two normalized height characters, and writing $u$ for a nonzero scalar, Theorem 17 gives
$$
             \mathcal L(X,Y)\equiv
                u\left(\det(C)X^2+a^2Y^2\right)
                       \pmod{(X,Y)^3}.                       \tag{3}
$$
Indeed the mixed coefficient in $\det(XC+YA)$ cancels. No nondegeneracy of $C$ is needed. If $r>0$, the same theorem bounds the order by $\operatorname{ord}_{(X,Y)}\mathcal L\ge 2+r>2$, so the whole quadratic term vanishes. This proves (1). When $r=0$ there are at most two projective tangent directions over an algebraic closure in which the first nonzero homogeneous term vanishes. The anticyclotomic direction is never among them. The original curve has sign $+1$, so Greenberg and Agboola–Howard, Theorem 2.4.17(1), give $\mathcal L_0\ne0$ at every such $p$, even if its order exceeds two.

## Why the two simple elementary divisors survive for any usual corank

Take the ordinary Selmer complex of one CM Tate summand over the anticyclotomic tower, rationalized and completed at the augmentation. The compact summand in degree one and the discrete dual summand in degree two are paired by Poitou–Tate duality. In the notation of Agboola–Howard choose the orientation giving $X^*(D_\infty)$ in degree two. Inversion of the group-ring variable in the alternate convention preserves elementary-divisor lengths. The degree-two extended dual Selmer group agrees in this completion with the usual dual Selmer group. Indeed the comparison outside $p$ adds no rational invariants at the augmentation, and at $p$ the ordinary quotient has Frobenius eigenvalue different from $1$. Equivalently the correction terms for the extended local conditions localize to zero there. For the unramified rank-one quotient at a $p$-adic place its finite-level invariant torsion is killed by $\alpha-1$ on the totally ramified tail; a finite initial unramified layer makes at most the replacement $\alpha\mapsto\alpha^{p^m}$, still different from $1$. For bad places one can make potential good reduction after a finite extension and use the good Frobenius weight to exclude augmentation invariants. These are also the rational local hypotheses in Nekovář's comparison. The sign-$+1$ theorem cited above gives torsion of the degree-two group and identifies its characteristic ideal with $(\mathcal L_0)$ after extension of constants.

For precision about heights, the specialized ordinary complex has $H^1=H^1_f(K,V)$, $H^2=H^1_f(K,V^*(1))^\vee$ and zero $H^0,H^3$. There are no nonzero invariants of either summand at a finite place, since local torsion on $E$ over the local number field is finite. The nonzero ordinary quotient at each $p$-place is unramified with Frobenius the unit root, which has complex absolute value $\sqrt p$. The two ordinary subspaces are orthogonal complements for the Weil pairing. These facts verify 11.3.1.1–11.3.1.5 of Nekovář's *Selmer complexes*. His Theorem 11.3.9 identifies the Bockstein paired by duality with the negative of the norm height. In *On $p$-adic height pairings*, §11, his comparison in good ordinary reduction identifies the norm height on points with the canonical Mazur–Tate ordinary height. The assertions are rational. No equality of integral normalizations is used.

Derived specialization of the perfect ordinary complex gives the indicated specialized cohomology. Over the completed local ring $R$ a minimal free representative is therefore
$$
                   R^d\xrightarrow{\,M(Y)\,}R^d
$$
in degrees one and two: modulo the maximal ideal the differential is zero, and the free ranks are the specialized cohomology dimensions. In particular $M(0)=0$. The Bockstein for $R/Y^2\to R/Y$ is $M(Y)/Y\bmod Y$, by lifting a constant vector and dividing its differential by $Y$. Paired with degree two duality, its restriction to the point rows and columns is $A$ up to a common nonzero normalization. Thus this derivative has rank at least two. The sign-$+1$ torsion assertion makes the determinant nonzero. In Smith form the matrix has $d$ entries $Y^{m_i}$ up to units, all $m_i\ge1$. The rank of the first derivative is precisely the number with $m_i=1$. Removing two such entries proves (2) and its length formula. The comparison of Bockstein and canonical heights is independent of the two-variable determinant theorem used to prove (1).

The same matrix argument applies on a one-parameter line in an arbitrary direction $(x:y)$ for which $\det(xC+yA)\ne0$. The two point rows give a derivative of rank at least two even if $r>0$. If a specialization has a generically free summand, Smith reduction still gives two elementary divisors of length one; the length formula for the *whole* specialized module requires torsion. The indicated nonzero point minor excludes at most two directions.

Thus the known points account for exactly two units of order that can always be removed in the anticyclotomic germ. The remaining order is the length of an actual localized arithmetic module. Showing that this module vanishes at infinitely many distinct $p$, or equivalently that the original Katz series has a nonzero quadratic jet for infinitely many $p$, remains the global step.

## Relation to the earlier E225 results

The [earlier mixed-height and Hamilton note](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md) establishes the ordinary first-moment equivalence on the domain of its Hamilton comparison. The [earlier ordinary-height rank theorem](../notes/2026-12-10-the-ordinary-height-rank-counts-the-simple-growing-pairs-in-the-full-higher-weight-groups.md) proves for this same E225 that the number of length-one elementary divisors is the full anticyclotomic height rank and is at least two, irrespective of the usual corank. It also identifies the residual compact Selmer directions with the rational Tate module of the primary group. Formula (2) agrees with that stronger counting result. Here (3) records the entire original two-variable quadratic term, the argument uses the full two-variable Theorem 17, and the comparison in §11.3 of Nekovář gives an alternative proof of the one-variable elementary-divisor statement.

## Sources

* B. Perrin-Riou, *Arithmétique des courbes elliptiques et théorie d'Iwasawa*, Mémoires de la SMF, série 2, no. 17 (1984), ch. III and ch. V, especially Theorem 17, (18)–(19), and the ensuing rank-two discriminant calculation. [Original memoir](https://www.numdam.org/article/MSMF_1984_2_17__1_0.pdf).
* A. Agboola and B. Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves*, Ann. Inst. Fourier 56 (2006), introduction and Theorem 2.4.17(1), for the two-variable main conjecture normalization and the actual sign-$+1$ anticyclotomic branch. [Published paper](https://aif.centre-mersenne.org/item/10.5802/aif.2206.pdf).
* J. Nekovář, *Selmer complexes*, Astérisque 310 (2006), §§8, 11.1–11.3, especially Theorem 11.3.9, for derived control and the ordinary height comparison. [Monograph](https://www.numdam.org/item/AST_2006__310__R1_0.pdf).
* J. Nekovář, *On $p$-adic height pairings*, §11, for the norm and Mazur–Tate height comparison at good ordinary reduction. [Author's text](https://webusers.imj-prg.fr/~jan.nekovar/pu/height.pdf).
