# The fifth binary coefficient when the trace at three may be a nonunit

Use [the common slope setting](R2119-a-common-slope-for-the-ramification-orbit-and-the-second-quadratic-cm-lift.md) and assume $h$ is a unit at $\lambda$. Keep $m,A,c_5$ for the order-three annulus and put $g=\Theta(1+\Pi)+\Theta(1+\Pi)^{-1}$ as in [the first coefficient theorem](R2119-the-first-and-fifth-binary-coefficients-from-the-trace-at-three.md). Here $h$ denotes half the fine slope at the canonical Frobenius marking. We use $u$ for the global diagonal parameter satisfying
$$
                (\rho_{11}/\Theta-1)/2=[\Pi]+u[-1]\pmod2
                                      \quad\text{on }G_K .
$$
The common slope theorem implies full induction depth under the unit hypothesis, so this parameter exists.

**Theorem.** Without any assumption on $a_3(f)$ one has
$$
                    \boxed{ c_5^2=mA+h^2\pmod2 .}
$$
In particular if $g$ is a nonunit, $m$ is a nonunit and $c_5$ is a unit. In this case $A$ is a unit too and $c_5\equiv A\bmod\lambda$.

## 1. A local criterion from the prime twists

Use the normalized $p$-inertia basis with toric vector $z=e_1+e_2$. Let $S$ be a sufficiently large finite extension of coefficient rings, with $S_b=S/\{v_2\ge b\}$. On $S_{1/2}$ the representation is induced from $\Theta^{-1}$ on $G_K$, using projection to $e_2$. Locally over $K_2=\mathbf Q_2(\Pi)$ the action is trivial.

Suppose $Z$ is a global class with these coefficients, unramified outside $2,p$, zero at $p$, whose local $e_2$-projection on $G_{K_2}$ is $b[-1]$. Then $b=0$. Indeed choose any good prime $\ell\equiv3\bmod8$ with unit trace from [the prime twists theorem](R2119-a-positive-density-family-of-real-quadratic-twists-from-one-binary-slope.md). Use its rational Kummer class $X_\ell$ on the same coefficients, since the twisting sign is invisible there. The $e_1$-projection over $K$ has character inverse to the $e_2$-projection of $Z$. Their cup product has zero local invariant away from two. Both classes are unramified outside $2,p,\ell$, the first input $Z$ vanishes at $p$, and at $\ell$ the cohomology is zero by invertibility of Frobenius minus one for both unramified and tame contributions. Here $\ell$ splits in $K$ and its trace is a unit. All infinite places of $K$ are complex.

By Brauer reciprocity the dyadic Hilbert symbol vanishes as well. Since $[-1]$ comes from $\mathbf Q_2$, this pairs $b[-1]$ with the corestriction of the $e_1$-projection of $X_\ell$. The latter is precisely the period projection by local Shapiro, as the period map adds the two coordinates. By the prime twists theorem it is a unit multiple of $[2\ell]$. The additive Hilbert symbol $(-1,2\ell)_2$ is one since $\ell\equiv3\bmod8$. This proves the criterion.

## 2. A single positive twist comparison

As in the first coefficient calculation write $\beta=\Pi^m w$ for the half-period at the point with parameter $2\Pi$. Its coordinates are $c z+m e_2$ modulo two. Equations (7)–(8) of [the five coefficient calculation](R2119-five-coefficients-on-the-binary-annulus-from-a-global-dyadic-pairing.md) give
$$
                       [w]=A[-1]+m[5],\qquad
                       c=m(1+u)+A .                                 \tag{1}
$$
Those equations use only the period and the half-period and are independent of the trace at three. Also
$$
                                c(c+m)=h^2                          \tag{2}
$$
because the point is a reflection marking on the discriminant $-8$ orbit. Its two inertia coordinates are obtained from $(h,h)$ by inverse ray characters in the common slope calculation.

Take the point of [the two real twists calculation](R2119-two-real-quadratic-cm-twists-and-a-local-plane-test-on-the-untwisted-factor.md), §1, traced to $\mathbf Q(\sqrt2)$. Only its rational Kummer class $X_2$ on the positive twist is needed, with no assumption that $\beta$ vanishes in the quotient. Its sum with the conjugate is zero on the completed component because the product of lifts is $\beta^{-6}$, a period. Using the same notation $L=-140-99\sqrt2$, $\epsilon=1+\sqrt2$ and $\xi_2$ as there, the uncorrected lift is
$$
               T=(L/4)^m w^{-3}\xi_2
                 =(\sqrt2)^{-3m}(-\epsilon^6)^m w^{-3}\xi_2.
$$
Here $L/\sqrt2=-99-70\sqrt2=-\epsilon^6$. The norm-one unit $\xi_2$ has twisted toric Kummer representative $K_1[-2]+(A+c_5)[-1]$ by the coordinate calculation of the double twist argument. That unit computation precedes projection and does not use the vanishing of $\beta$.

For clarity, compute the local $e_2$-projection over $K_2$ using the half-period $\beta^{-3}$. The toric part of the twisted square-root formula in [the positive twist calculation](R2119-the-positive-two-twist-at-large-induction-depth.md) has contributions as follows.

* For $\sqrt2$ with half-period $\Pi$ it gives $[\Pi]+[-1]$ over $K_2$ by that calculation.
* The factor $-\epsilon^6$ of norm one gives $[-1]$ there. Indeed $-1$ has Hilbert 90 representative $\sqrt2$ of norm $-2$, a square over $K_2$. Also $\epsilon^2=(2+\sqrt2)/(2-\sqrt2)$ has representative of norm $2$, restricting to $[-1]$.
* The rational factor $w^{-3}$ with itself as half-period gives $[w]$. The unit $\xi_2$ contributes $(A+c_5)[-1]$ after restriction.

This leaves the actual half-period correction on the coset changing $\sqrt2$. Its $e_2$-coordinate contributes $(c+m)[2]=(c+m)[-1]$ by (1). The choices of roots in the list multiply to the prescribed $\beta^{-3}$ for the half-period. Adding everything gives
$$
              (X_2)_2=m([\Pi]+[5])+(m+c+c_5)[-1].
$$

Now let $y$ be the induced class of the positive twist calculation at $\eta=2$. Its local $e_2$-projection is $[\Pi]+[5]+\sqrt u[-1]$ on $S_{1/2}$. Both $y$ and $X_2$ are unramified outside $2,p$ and zero at $p$, by the construction and the lack of local inertia invariants at $p$ on this twist. Apply §1 to $X_2-my$. This yields
$$
                            c_5=m+c+m\sqrt u
                                      \quad\text{in }S_{1/2}.
$$
Squaring into $S_1$ and applying (1) gives $c_5^2=c^2+mc+mA$. This proves the theorem by (2). If $g$ is a nonunit then $m$ is a nonunit by $m^2=g h^2$ modulo two. Now (2) makes $c$ a unit, so (1) and the formula just proved give the residue assertion.
