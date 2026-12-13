# R3048 — Pairwise products of original CM trace conjugates span the entire residue field and one Galois difference realizes the original additive frame

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-pairwise-products-of-original-cm-trace-conjugates-span-the-entire-residue-field-and-one-galois-difference-realizes-the-original-additive-frame.md)。以下保留全部证明正文。

# Pairwise products of original CM trace conjugates span the entire residue field and one Galois difference realizes the original additive frame

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$ and $G$ be [the fixed elliptic function](../notes/2026-12-11-one-fixed-rational-function-and-four-fixed-differences-on-the-entire-division-algebra.md). For $2/3<\beta<0.6759$ take the short split conductors $q\asymp X$ with $p=P^+(q-1)>X^\beta$ on the simultaneous one-sided family. Put $m=(q-1)/p$. Choose either split line $E[\lambda]$ with a generator $P$ and $H_m\subset\mathbf F_q^\times$ of order $m$. At a study place write $k$ for the residue field of $K$, $L/k$ for its degree-$p$ extension, and set
$$
             a=\overline{\sum_{h\in H_m}G([h]P)}.
$$
Here and below the bar on a scalar value denotes its reduction. Using the rotation quotient with six units changes this marking by the fixed factor six. The remaining normalization of the one-sided actual orbit is an old-character unit divided by $\lambda$, with an angular translate, as in the fixed elliptic function formula. These changes preserve the angular valuation $u$ used below.

After the power-saving conductor exclusions in [the study Frobenius theorem](../notes/2026-12-13-no-short-relation-among-the-two-moving-study-prime-frobenius-labels-and-fixed-split-labels-at-large-angular-conductors.md), the residue Frobenius acts as an angular generator on this degree-$p$ quotient, at ordinary and inert study primes. Thus $a\in L$. Fix this generator $\sigma$ and write $\Delta=\sigma-1$. The [strict quarter bound](../notes/2026-12-12-a-strict-quarter-bound-with-a-square-root-gap-for-the-actual-one-sided-period-and-the-original-selmer-dimension.md) says that the order of the actual group-ring row at a primitive angular root, measured in $\zeta_p-1$, is
$$
      2\le u\le (p-1)/4-\sqrt p/2+O_\beta(p^{1/6}).
$$
The lower bound uses the two rational points and the determinant comparison there. Put $D=p-1-u$.

**Theorem.** The $k$-linear span $V$ of the $p$ actual conjugates $\sigma^i a$ has dimension $D+1$. The $k$-linear span of their pairwise products is all of $L$. For every nonzero $b\in L$, in particular for any nonzero actual CM or Artin marking in this same residue field, the matrix of genuine triple traces has
$$
    \operatorname{rank}_k
        \big(\operatorname{Tr}_{L/k}(b\,\sigma^i a\,\sigma^j a)\big)_{i,j}
             \ \ge p-2u
             \ \ge p/2+\sqrt p-O_\beta(p^{1/6}).                       \tag{1}
$$
The product detection also works for arbitrary nonzero split label vectors, including ones supported on only one coordinate; the precise support-sensitive rank bound is given below.

There is an integral group-ring operator $U\in\mathcal O_K[C_p]$ of augmentation prime to the chosen study place such that the actual lifted one-sided marking $\widetilde a=\sum_{h\in H_m}G([h]P)$ satisfies
$$
          W=D\,\frac{U\widetilde a}{(\sigma-1)U\widetilde a},
                      \qquad \sigma\bar W-\bar W=1.                    \tag{2}
$$
The numerator and the single Galois difference in the denominator are units at the study place and all its angular conjugates. For a trace-zero $b\in L$, $\operatorname{Tr}_{L/k}(b\bar W)$ is exactly its additive-frame reading. In particular this realizes the original first moment whenever [the single Artin trace comparison](../notes/2026-12-13-one-integral-additive-trace-of-a-single-old-cm-artin-value-detects-the-entire-usual-primary-at-arbitrary-angular-depth.md) is in the connected degree-$p$ residue field with the aligned generator. Changing that generator rescales the first moment by a known nonzero angular scalar. In (2) use of one nonunit group-ring difference is necessary if both entries are to be obtained from this same source and their quotient is to have nonzero constant first difference.

## The exact one-source span and the pointwise product

Choose $z\in L$ with $\sigma z=z+1$. This is possible by additive Hilbert 90 since $\operatorname{Tr}(1)=0$. Its $p$ distinct conjugates show that $L=k[z]$ with basis of degrees $0$ through $p-1$. Polynomials of degrees at most $j<p$ in $z$ form the single cyclic difference kernel $\ker \Delta^{j+1}$, since $\Delta$ lowers positive degree by one with nonzero leading multiplier.

In the cyclic group ring over the residue field, the coefficient vector of $\widetilde a$ and its translates has first augmentation order $u$: this is precisely the first nonzero binomial degree of the integral one-sided marking, as $u<p-1$ and the coefficient field before evaluating the angle is unramified. After extension to an algebraic closure, the span of the cyclic shifts thus has dimension $p-u$, by the presentation $k'[T]/T^p$ with $T=\sigma-1$. Reversal or a change of angular generator acts by a change of parameter with invertible linear term. On the other hand, splitting $L\otimes_k k'$ identifies $a$ with the vector of all its conjugates over $k$. Frobenius runs through every angular label, so these two cyclic shift ranks are equal. Rank is preserved by scalar extension. Therefore
$$
       V=\ker\Delta^{D+1}
         =\{P(z):\deg P\le D,\ P\in k[Z]\}.
$$
In particular $a$ has degree exactly $D$ in $z$.

Since $2D\ge p-1$, each monomial $z^j$ in the full basis is a product of two monomials of degrees at most $D$. Expanding these in actual conjugates gives the product assertion. The form $(x,y)\mapsto\operatorname{Tr}(bxy)$ on $L$ is nonsingular for $b\ne0$, since multiplication by $b$ is invertible and the finite field extension is separable. Restricting each of its arguments to a subspace of codimension $u$ costs at most $2u$ in rank. Passing from a basis of $V$ to its redundant list of all conjugates preserves that rank. This proves (1).

For the version with split labels, work over an algebraic closure of $k$ and pair by summing coordinates. Let $b_i$ be any mark on the same cyclic index set with $h>0$ nonzero coordinates, without any assertion that a different class field is connected at the study place. The restricted span consists of the evaluations of all degree-at-most-$D$ polynomials at $z+i$ on those $h$ indices. Its dimension is $d_h=\min(h,D+1)$ by the Vandermonde determinant. The diagonal pairing with weights $b_i$ is nonsingular on all $h$ coordinates. Thus the matrix with entries $\sum_s b_s\,a_{s+i}a_{s+j}$ has rank at least $2d_h-h$. In particular it has rank $h$ when $h\le D+1$ and rank at least $p-2u$ when $h>D+1$. For full-support tags one may take, for example, the individual one-sided Fourier evaluations on any sequence of noncentral pairs from [the all-entry unit theorem](../notes/2026-12-13-every-noncentral-entry-of-the-genuine-one-sided-fourier-table-is-a-study-prime-unit-on-the-short-conductor-family.md). This count concerns actual labeled values and requires no identification of two inequivalent local Frobenius actions.

## An additive frame from one genuine difference

The triangular basis $\binom{z}{j}$ is defined for $0\le j<p$ and satisfies $\Delta\binom{z}{j}=\binom{z}{j-1}$. Both $a$ and $\binom zD$ generate the same cyclic $k[C_p]$ module $V$. Consequently some $U_0\in k[C_p]$ sends $a$ to $\binom zD$ and has nonzero augmentation: an element of the augmentation ideal would lower the degree of $a$. Lift the coefficients to $\mathcal O_K$ to obtain $U$ as in (2), using the actual cyclic Galois action on the one-sided trace. This is an integral change of the original row that is invertible in the local group ring. The denominator in (2) reduces to $\binom z{D-1}$. At all conjugates both binomials are units because $z+i\notin\mathbf F_p$. Their quotient gives the exact formula
$$
           \bar W=D\,\binom zD/\binom z{D-1}=z-D+1.
$$
Hence (2) gives a single actual pointwise quotient with the additive-frame difference law. If $\operatorname{Tr} b=0$, changing the additive frame by a $k$-constant leaves its trace against $b$ unchanged.

In contrast, if both group-ring operators on $\widetilde a$ have unit augmentation, their reductions are polynomials $P(z),Q(z)$ of exact degree $D$. A quotient with nonzero constant first difference would have the form $s z+c$ with $s\in k^\times$ and $c\in k$. The polynomial $(s z+c)Q(z)$ has degree $D+1\le p-1$ and cannot equal $P(z)$ in the degree-$p$ field. This proves the necessity claim. More generally, the first nonvanishing order $e$ of any nonzero label vector $b=(b_i)$ is detected simultaneously on all products of divided differences of prescribed total degree. Put $v_j=\Delta^{D-j}a$ for $0\le j\le D$. Then on label $i$, $v_j$ is a polynomial of exact degree $j$ in $i$ with nonzero leading coefficient. If $e$ is the least $n$ for which $\sum_i b_i i^n\ne0$, the sum of $b_i(v_j)_i(v_l)_i$ vanishes for $j+l<e$ and is nonzero for every $j+l=e$ with $0\le j,l\le D$. There is such a split for every $e\le p-1$.

## A uniform bound before taking the prime-to-$p$ trace

The unaveraged residue $\overline{G(P_0)}$ at **each** nonzero point $P_0\in E[\lambda]$ has at least $c\,p/\sqrt q$ linearly independent conjugates under the order-$p$ subgroup of local Frobenius, for a fixed $c>0$. Independence is over the invariant field of that subgroup in the residue field of the full $\lambda$-torsion (over $k$). This estimate applies to the genuine individual values prior to their prime-to-$p$ trace, even if all the order-$m$ scalars do not belong to the local decomposition group.

Indeed let $J\subset\mathbf F_q^\times$ denote the unique subgroup of order $p$. Its scalars are available through residue Frobenius. Set $d=\lfloor c p/\sqrt q\rfloor$ and take a norm interval $Y\le \mathrm N\gamma<2Y$ in the Eisenstein lattice with $Y=C d m$, for a large fixed $C$. There are $\gg Y$ elements modulo the six units in this annulus, by elementary lattice counting. Distinct chosen associates are inconsequential for the values of $G$. Pick one actual representative of each associate class, and assign its nonzero reduction modulo $\lambda$ to a coset of $J$. All reductions are nonzero for large $q$ since $2Y<q$. One coset contains $d$ chosen elements $\gamma_i$. None divides another since a nonunit proper divisor would multiply the norm by at least two. For each $i$, $G([\gamma_i]X)$ has a pole at the primitive $(f\gamma_i)$-torsion point $\Omega/(f\gamma_i)$, and the others do not: to meet an old pole would require $\gamma_i\mid\gamma_j$. This is valid after reducing at $p$, because the old torsion and these endomorphisms are prime to $p$ ($2Y\ll c\sqrt q<p$), so the exact annihilator is preserved. The rational functions are therefore linearly independent in characteristic $p$ over an algebraic closure. Any nonzero linear combination has pole degree at most $2dY\deg G$, strictly less than $p$ for $c$ sufficiently small since $m<q/p$.

Choose $P_*$ on the same line with $[\gamma_1]P_*=P_0$. The $[\gamma_i]P_*$ are conjugates of $P_0$ under $J$. A linear relation among the corresponding values with coefficients fixed by $J$ would give the same zero for this rational function at the $p$ different points in the $J$-orbit of $P_*$. Its pole degree forbids that. This proves the unaveraged bound. The exact dimension for the projected marking, the two-source product span, and the integral frame (2) give finite tests for every nonzero label vector; they do not establish survival of its particular first moment for infinitely many study primes.
