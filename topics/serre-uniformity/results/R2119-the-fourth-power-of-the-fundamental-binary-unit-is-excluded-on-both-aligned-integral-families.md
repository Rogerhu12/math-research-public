# The fourth power of the fundamental binary unit is excluded on both aligned integral families

Use the setting of [the binary unit theorem](R2119-at-most-four-as-the-exponent-of-an-integral-binary-unit-at-large-height.md). Thus the integral invariant $J$ has binary parameter $t=\lambda(1-\lambda)$ generating a cubic field $F$ of signature $(1,1)$ with a unique place above two. Let $\epsilon>1$ denote the positive fundamental unit of $F$.

**Theorem.** For each fixed nonzero rational square class $d$ and each fixed nonzero rational cube class $e$, there are only finitely many integral invariants with
$$
             t=\epsilon^4,\qquad
       J-1728\in d\mathbf Q^{\times2}
                     \quad\text{or}\quad J\in e\mathbf Q^{\times3}.
$$
In particular at an actual sufficiently large exceptional prime on either of [the two aligned families](R2119-excess-central-orders-at-all-original-points-outside-two-aligned-quadratic-families.md), under the same integral binary field hypotheses, the exponent is one of $1,2,3$. The first family has $J$ a rational cube and the second has $J-1728$ of class $-3$. The two restrictions are applied separately. No common marking of the two families is required.

## 1. A rational conic parameter

Suppose $t=\epsilon^4$. Put $a=\operatorname{Tr}(\epsilon^{-1})$, $b=\operatorname{Tr}(\epsilon)$. By the fourth row calculation of the binary unit theorem, with an integer $z$ we have
$$
  (a+1)^2+2=2z^2,\quad b=a^2+(a-1)z,\quad
  A=a^2-2b=-a^2-2(a-1)z,\quad J=-64(A-3)(A+1)^3.
$$
For $z=-1$ these formulas give just one value of $J$. Otherwise put $x=(a+1)/(z+1)$. Then
$$
                  a=\frac{4x}{2-x^2}-1,\qquad
                  z=\frac{2+x^2}{2-x^2}.
$$
Substituting gives
$$
 \begin{aligned}
   A-3&=\frac{-8x^3(x+2)}{(x^2-2)^2},\\
   (A+2)^2+2
      &=\frac{(x^2+4x+6)^2}{(x^2-2)^4}\,
                        (11x^4+8x^3-12x^2-16x+12).                \tag{1}
 \end{aligned}
$$
The key integrality condition on both covers below is the **same** rational function $a(x)\in\mathbf Z$, even though the conic parameter itself need not be integral.

## 2. Two fixed genus-one covers

The identity $J-1728=-64(A-2)^2((A+2)^2+2)$ shows that the fixed nonzero square class gives a rational point above $x$ on
$$
                     -dY^2=11x^4+8x^3-12x^2-16x+12 .
$$
The quartic has discriminant $2^{23}$. The smooth projective model has genus one by the degree-two cover with four simple branch points.

In the fixed nonzero cubic class case $-64$ and $-8$ are cubes and $x\ne0$. Thus the first identity of (1) gives a rational point above $x$ on
$$
                             eY^3=(x+2)(x^2-2).
$$
The three simple zeros give total ramification of index three, and the pole at infinity has order three and is geometrically unramified. This curve too has genus one.

On each fixed smooth projective curve the function $a(x)$ is nonconstant. By Siegel's integral point theorem only finitely many rational points have integral value of this function. To see the precise form needed, delete its poles. The remaining affine curve is finite over the line with coordinate $a$. Choose finitely many generators of its coordinate ring integral over $\mathbf Q[a]$ and clear the fixed denominators of their monic equations outside a finite set of primes. At a rational point with integral $a$ all these coordinates are integral outside that same set, giving the usual affine form of Siegel's theorem. This proves finiteness of $J$ in each case.

For the exceptional-prime application use the large-height conclusion of the binary unit theorem and Serre's open image theorem on the remaining finite set of non-CM invariants. Quadratic twists have the same projective image. The resulting threshold is ineffective.
