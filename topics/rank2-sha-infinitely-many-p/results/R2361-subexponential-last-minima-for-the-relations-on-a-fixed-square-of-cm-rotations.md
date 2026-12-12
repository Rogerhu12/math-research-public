# R2361 — Subexponential last minima for the relations on a fixed square of CM rotations

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-subexponential-last-minima-for-the-relations-on-a-fixed-square-of-cm-rotations.md)。以下保留全部证明正文。

# Subexponential last minima for the relations on a fixed square of CM rotations

## The relation lattice

Let $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$. Take two distinct rational split primes and a generator of a prime above each. Let $g,h$ be the two ratios of a generator to its conjugate. In particular they have disjoint finite supports, complex absolute value one and are multiplicatively independent modulo roots of unity.

**Theorem.** For every $\epsilon>0$ there exists a fixed $D_0$ such that for every fixed $D\ge D_0$ and every sufficiently large integer $n$, the full kernel over $K$ of the row
$$
                  (1-g^{in}h^{jn})_{0\le i,j\le D,\ i+j>0}             \tag{1}
$$
is spanned by vectors in $\mathcal O^{(D+1)^2-1}$ of Euclidean length at most $\exp(\epsilon n)$. The same holds for the row of all $g^{in}h^{jn}$ including $(i,j)=(0,0)$.

Thus every nonempty integral fiber of (1) has covering radius $O_D(\exp(\epsilon n))$ inside its complex affine space. Indeed the independent short vectors together with their multiples by a primitive cube root of unity are a real basis, and one can use its parallelepiped even if the lattice they generate has large index. This last-minimum assertion is for a square chosen after the tolerance. It differs from just finding one small relation by counting. The rows in (1) act on the additive coefficients of the [original CM rotation problem](../notes/2026-12-12-generating-the-second-jet-lattice-by-small-prime-rotations-with-subexponential-loss.md).

Write $x_n=(g^n,h^n)$ in $X=\mathbf P^1\times\mathbf P^1$. For a point $z=(z_1,z_2)$ write $H(z)=h_{\rm abs}(z_1)+h_{\rm abs}(z_2)$ with absolute logarithmic heights, so $H(x_n)=cn$ for a fixed $c>0$. Use sup norms for projective heights of coordinates and Plücker vectors with the usual product formula weights. A change to Euclidean norm at infinity costs $O_D(1)$ for any of the fixed spaces below. Put $V_d=H^0(X,\mathcal O(d,d))$, with the monomial basis in the two pairs of variables. We first prove the assertion for the kernel of evaluation at $x_n$ on $V_d$.

## Two consequences of the subspace theorem

First, there cannot be a sequence of nonzero forms $F_n$ over $K$ of bounded bidegree and projective height $o(n)$ vanishing at $x_n$ for an unbounded subsequence. Here and below a sequence may be restricted to any infinite subsequence. For a proof choose a relation with a minimal number of terms along such a sequence and fix its support. Normalize one coefficient to one, so all coefficients have height $o(n)$. Two terms are impossible by independence and heights. For more terms write the terms as $z_i=c_i u_i^n$, $u_i$ distinct monomials in $g,h$. Let $S$ contain the archimedean places and all their finite supports. Choose a place of $S$ where the monomials have different sizes, discard a term of smallest exponential size there, and take the other terms as a vector. At this place replace the coordinate form of a largest term by the sum of all the retained coordinates. Use the coordinate forms at the other places of $S$. The product over $S$ of the absolute values of the forms, with local weights, is at most $\exp(-c' n+o(n))$ for some $c'>0$: before replacement it was $\exp(o(n))$ by the $S$-unit property and the coefficient heights. The product of the vector sup norms outside $S$ has logarithm $o(n)$ in absolute value as well. The vector has logarithmic projective height $O(n)$ tending to infinity by the ratios of its coordinates. These inequalities give the strict exponent in the number-field subspace theorem, hence a fixed linear relation on the retained terms along an infinite subsequence. This contradicts minimality. In particular for every fixed degree bound $L$ there is a positive lower bound $\delta_L n$ for the height of every such vanishing form once $n$ is sufficiently large.

Second, suppose $y_n\in X(\bar K)$ has bounded degree over $K$ and $H(y_n)=o(n)$. At a place $v$ of a common field use the maximum $\Delta_v(x_n,y_n)$ of the two chord distances, with each chord distance given by the absolute determinant of homogeneous coordinates divided by the two sup norms. We claim
$$
              \sum_v w_v\log^+\!\big(1/\Delta_v(x_n,y_n)\big)=o(n).    \tag{2}
$$
Here $w_v$ are the normalized local weights. The input is [Grieve and Wang, Theorem 1.2](https://arxiv.org/pdf/1902.09109), the gcd theorem with moving targets. To see the application, use one of four charts, independently inverting the two coordinates so that $x_n$ is integral at the place. At a place with $\Delta_v<1/4$ the coordinates of $y_n$ on this chart are finite of absolute values at most 2 and their differences from those of $x_n$ have absolute values at most $2\Delta_v$ (constant one at finite places when $\Delta_v<1$). For each coordinate use its monic minimal polynomial over $K$ in the corresponding variable. These have bounded degrees and coefficient heights $o(n)$ by the elementary height bound using the conjugate roots. Summed over the places of this chart the proximity on the left of (2) is bounded by the logarithmic gcd of these two polynomials at the two chart coordinates of $x_n$, plus $o(n)+O(1)$. Indeed subtract the value at the root in each polynomial and bound the difference quotient by the local maximum of 1 and the coefficients, times a bounded archimedean constant. At nonarchimedean places use this for the entire range $\Delta_v<1$.

The polynomials are coprime. If both constant terms vanish the two coordinates of $y_n$ in this chart are zero, and the proximity is zero since at every place at least one coordinate of $x_n$ is a unit. Otherwise the cited theorem gives the desired $o(n)$: pass to a subsequence with fixed degrees and a putative positive proportional lower bound. Its exceptional translated-subgroup alternative is impossible since a fixed nontrivial monomial in the two coordinates of $x_n$ has height a positive multiple of $n$, even with either coordinate inverted. The small-gcd alternative on an infinite subsequence contradicts the lower bound. This proves (2), including for points on the boundary. The use of a product of two projective lines and the disjoint supports both matter here.

## Short equations cut out a finite scheme

Fix $\eta>0$, to be taken less than $\epsilon$. For each $d,n$ let $U_{d,n}$ be the $K$-span of the integral equations of bidegree $(d,d)$ at $x_n$ of coefficient sup norm at most $\exp(\eta n)$. Multiplication by any single monomial preserves the size bound.

We show that for some fixed $d_0$, these spaces in degrees $d\ge d_0$ contain the corresponding parts of the ideal of a finite scheme $T_n$ through $x_n$, of length bounded independently of $n$. The scheme may depend on $n$ but will be the same for all those degrees.

We use the following counting bound. In any $k\ge2$ chosen monomials of $V_d$ there is a nonzero integral equation at $x_n$ of logarithmic sup norm at most
$$
                              \frac{cdn}{k-1}+O_d(1).                  \tag{3}
$$
Represent the two coordinates by primitive integral pairs with complex sup norms $\exp(h_{\rm abs}(x_{n,i}))$, possible since $\mathcal O$ is a PID with one complex place. Count coefficient boxes of radius $R$ in $\mathcal O^k$ against values in the disk of radius $k R\exp(cdn)$ in $\mathcal O$ and take a difference. This proves (3).

Choose a large fixed $L$ with $4c/L<\eta/4$. By (3) in the full square of some sufficiently large fixed degree $d_1$, there is a nonzero equation of logarithmic size less than $\min(\eta/4,\delta_L/2)n$. Take a primitive irreducible factor $F$ over $K$ vanishing at the point. Its height increases over that bound by at most $O_{d_1}(1)$ by Gauss norms and the archimedean factor bound from Mahler measure (dehomogenize, removing coordinate factors). It therefore has bidegree $(a,b)$ with $\max(a,b)> L$ and $\max(a,b)\le d_1$. There is a second equation not divisible by $F$ of logarithmic size less than $\eta n/2$. Indeed in degree $d_2=2d_1$ omit all monomials divisible by the leading monomial of $F$ in a fixed term order. There remain
$$
               (d_2+1)^2-(d_2-a+1)(d_2-b+1)\ge L(d_2+1)
$$
monomials. Use (3) on these and the leading term test for divisibility. Factor or retain this second form. The two forms have no common geometric curve, since every shared geometric factor of the $K$-irreducible $F$ would bring along its conjugates.

The intersection $T_n$ is thus a complete intersection of bounded length. For all sufficiently large fixed degrees, uniformly in $n$, their monomial multiples span the vanishing space of $T_n$ in $V_d$. This follows from the two-equation Koszul resolution on $X$, since twisting by $(d,d)$ makes the higher cohomology of all its line bundles vanish once $d\ge d_1+d_2$. These multiples belong to $U_{d,n}$. Increase $d_0$ to exceed the uniform length bound as well.

## Stabilization and a height deficit

Suppose there are unbounded fixed degrees $d$ for which $U_{d,n}$ is smaller than the full evaluation kernel for arbitrarily large $n$. Fullness at one degree $d\ge1$ implies fullness at every larger one by monomial multiplication. Indeed over the field the ideal of a point in equal bidegrees is generated in bidegree $(1,1)$, as is immediate by putting the point at the origin of a chart. Choose $n$ along a sequence such that for every fixed $d\ge d_0$ the failure holds eventually. By a diagonal subsequence the codimensions stabilize for each fixed $d$. They are bounded by the length of $T_n$. They are nonincreasing in $d\ge d_0$: choose a decomposable $(1,1)$ form $l$ nonvanishing on $T_n$ and identify the quotients by the vanishing ideal of $T_n$ with the finite algebra $\mathcal A_n=H^0(T_n,\mathcal O)$ by dividing by $l^d$. Multiplying by $l$ includes the images of $U_{d,n}$ into the next ones. Thus the limiting codimensions are all equal to some $b_0\ge2$ from a fixed degree $d_3$ onward.

For $d=d_3,d_3+1$ the two images coincide for large $n$. The common subspace in $\mathcal A_n$ is an ideal, since it is stable under multiplication by all sections of bidegree $(1,1)$ divided by $l$, which generate this algebra in the affine chart. For each fixed $d\ge d_3$ we therefore have, eventually on the sequence,
$$
                         U_{d,n}=I(Z_n)_{d,d}
$$
for the **same** subscheme $Z_n\subset T_n$ of length $b_0$ containing $x_n$, defined using degree $d_3$. The choice of $l$ can be made over $K$ separately at each $n$, then kept throughout.

Let $W_{d,n}=U_{d,n}^{\perp}$ be the space of functionals annihilating the short equations. We have
$$
                  h_{\rm Pl}(W_{d,n})\le dcn-\eta n+O_d(1).           \tag{4}
$$
For clarity, the saturated $\mathcal O$-lattice in the full evaluation kernel has real covolume $\exp(2dcn+O_d(1))$ in its complex span. Indeed for a primitive integral row the kernel covolume is a dimension constant times the squared Euclidean length of the row, by projection onto its complex normal and surjectivity onto $\mathcal O$. The primitive evaluation row has sup norm $\exp(dcn)$. More generally the squared Euclidean length of a primitive Plücker vector gives this same covolume formula up to a dimension constant by taking any integral basis of a saturated submodule over the PID. By Minkowski's second theorem the product of the successive independent lengths over $K$ is at most $\exp(dcn+O_d(1))$: the real successive minima occur in equal pairs since the lattice is invariant under the cube root of unity, and the real span of each such ball of lattice vectors is complex. $K$-rank of its integral vectors equals complex rank. The first $\dim U_{d,n}$ shortest independent vectors in the sup norm span $U_{d,n}$ and the next has size greater than $\exp(\eta n)$. All nonzero integral sizes are at least one. Taking the wedge of those first vectors and using equality of the complementary Plücker heights proves (4).

## A finite scheme cannot supply this deficit

For a finite scheme $Z$ on $X$ of length $b$, with support points $y$ of geometric lengths $\mu_y$, the evaluation space $W=I(Z)_{d,d}^{\perp}$ satisfies
$$
                h_{\rm Pl}(W)\ge (d-b+1)\sum_y \mu_y H(y)-O_{d,b}(1)
                       \qquad(d\ge b).                              \tag{5}
$$
To verify this, take $b$ monomials of bidegree $(b-1,b-1)$ forming a basis on the scheme. They exist by dehomogenizing in a chart containing it: products of at most $b-1$ affine coordinates span the finite algebra since a plateau in the degree filtration is stable under all generators. Multiply the monomials by a variable form $L$ of bidegree $(d-b+1,d-b+1)$. In any fixed trivializations the determinant of their restrictions is the initial nonzero determinant times $\prod_y L(y)^{\mu_y}$, with fixed changes of trivialization absorbed into a common scalar. As a polynomial in the coefficients of $L$, this determinant has coefficients which are fixed integral combinations of Plücker coordinates. Its projective height is at most $h_{\rm Pl}(W)+O_{d,b}(1)$. On the other hand its height is at least the sum of the linear-factor heights with multiplicities minus $O_{d,b}(1)$ by multiplicativity of finite Gauss norms and the archimedean product bound (or compactness of the product of unit coefficient spheres). Each such height is exactly $(d-b+1)H(y)$. This proves (5), without a reducedness assumption.

Apply (5) to $Z_n$. For arbitrarily large **fixed** $d$, (4) implies that the multiplicity at $x_n$ is one eventually, and that all the other geometric points have heights $o(n)$. More explicitly the limsup of the sum of their heights with multiplicities divided by $n$ is at most $(b_0-1)c/(d-b_0+1)$ for each such $d$. Their degrees are bounded by $b_0$.

Now fix just one $d\ge\max(d_3,b_0)$ and write $Z'_n$ for the residual scheme after removing the simple point $x_n$. Let $v$ be the evaluation row of $x_n$ and $w'$ a Plücker vector for the space supported on $Z'_n$. At every place of a splitting field we have
$$
 \|v\wedge w'\|_v\ \ge\
       C_v^{-1}\|v\|_v\|w'\|_v
           \prod_{y\in Z'_n}\min(1,\Delta_v(x_n,y))^{\mu_y},           \tag{6}
$$
with $C_v=1$ at finite places and bounded in terms of $d,b_0$ at infinity. Indeed for each support point choose the coordinate with larger chord distance and take the linear form in that coordinate vanishing at the point, normalized locally to have coefficient norm one. Raise it to the local length to annihilate the whole component. Multiply these forms and fill both remaining degrees by powers of coordinates maximal at $x_n$. The resulting form kills $w'$ by contraction, has bounded coefficients and reads the indicated product times $\|v\|_v$ in absolute value on $v$ (before the truncation by one). Contract $v\wedge w'$ with this form. The result is that scalar times $w'$, proving (6).

The product formula and (2) give
$$
            h_{\rm Pl}(W_{d,n})\ge dcn+h_{\rm Pl}(\langle w'\rangle)-o(n)
                                  \ge dcn-o(n).
$$
This contradicts (4). Thus all sufficiently large fixed squares have the asserted spanning property at all sufficiently large powers. Taking $\eta<\epsilon$ absorbs the conversion to Euclidean norms.

## Passing to differences

It remains to impose the second zero $o=(1,1)$. For $D\ge2$ the forms vanishing at both $x_n$ and $o$ in $V_D$ are spanned by the products of forms in $V_{D-1}$ vanishing at $x_n$ with forms in $V_1$ vanishing at $o$. To check this put the two points at $(0,0)$ and $(\infty,\infty)$ by independent changes of the two projective coordinates. This is possible since both coordinates differ. Every monomial except the two opposite corners can be factored as asserted: choose a positive exponent to remain in the first factor and a missing exponent to remain in the second, or directly subtract one of $(0,0),(1,0),(0,1)$ from its pair of affine exponents to give a nonzero pair in the smaller square. Undo the changes of coordinates. The spanning assertion over the field allows us to use the short integral first factors already proved and the fixed factors $X-1,Y-1,XY-1$ in the original affine coordinates. The latter increase the size by at most a constant. Dropping the constant coefficient, which is forced by vanishing at $o$, now gives precisely the kernel of (1). This finishes the proof.
