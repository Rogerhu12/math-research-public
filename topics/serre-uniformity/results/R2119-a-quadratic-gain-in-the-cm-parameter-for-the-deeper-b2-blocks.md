# A quadratic gain in the CM parameter for the deeper B2 blocks

Assume [the coarse block hypotheses](R2119-coarse-ordered-blocks-and-two-explicit-descent-classes-when-nine-divides-p-plus-one.md). In particular $9\mid p+1$, $J$ is integral, $Y=u/24$, $d=1-Y^2$, $t=v_3d$, and $\xi_i=d^2p^{-i}$. Use the same three large blocks $B_j$, their sums $S_j$, and the rational thirds $Q_i$ on $E_i$. Write $T=-x/y$ after identifying with $A:y^2=x^3+1$, and put $vT(O)=+\infty$.

**Theorem.** For $t\ge1$,
$$
            v_3 T(S_j),\ v_3 T(Q_i)\ \ge\ 1+2t/3 .                \tag{1}
$$
In particular each $Q_i$ is a triple in $E_i(\mathbf Q_3)$, even at $t=1$. More generally it is divisible there by $3^{\lceil2t/3\rceil}$. Every finite $Z_i=y(Q_i)/\xi_i$ satisfies $v_3 Z_i\le-3-2t$.

There is also a tame assertion independent of $t$. At every prime $q\nmid6p$ with $t_q=v_qd>0$ not divisible by three,
$$
                    v_q T(S_j),\ v_q T(Q_i)\ \ge\ 2t_q/3.         \tag{2}
$$
Thus the denominator of each finite $Z_i$ is divisible by the product of $q^{2t_q}$ at these primes, with the further factor $3^{3+2t}$ when $t\ge1$. In particular for either nonzero actual point one has
$$
 h(Z_i)\ge
   2\sum_{\substack{q\nmid6p\\3\nmid t_q}}t_q\log q
                +\mathbf 1_{t\ge1}(3+2t)\log3.
$$

## 1. An integral family near the three-adic CM center

Assume $t\ge1$. Take the ordered Legendre parameter $z=\lambda+1$ and
$$
   B(z)=z^2-3z+3,\qquad D(z)=1-B(z),\qquad
   \delta=(z-z_0)/(z-\bar z_0)
$$
where $z_0$ is the nearer root of $B$. The two root distances have valuations $1/2+t/3,1/2$ by [the CM comparison](R2119-a-cm-comparison-removing-the-shallow-third-at-three-in-the-second-aligned-family.md). Thus $v_3\delta=t/3$ and exactly
$$
 z=(z_0-\bar z_0\delta)/(1-\delta),\quad
 B(z)=-3\delta/(1-\delta)^2,\quad
 D(z)=(1-\delta^3)/(1-\delta)^3 .
$$
Put $g^3=1-\delta^3$. In the marked source choose the cube root of $D$ to be $g/(1-\delta)$, absorbing any common root of unity in the target formula. Change coordinates on $A$ for all neighbors by
$$
           x'=x/g^2,\quad y'=y/(1-\delta^3),\qquad
           (y')^2=(x')^3+(1-\delta^3)^{-2}.                       \tag{3}
$$
This change has unit scaling at every specialization of positive depth.

By (5) of [the marked target calculation](R2119-both-individual-b2-torsion-corrections-from-the-prime-and-the-local-binary-orientation.md), for the transported parameter $Z_H(z)$ and the integral unit series $W_H(z)$ one has
$$
              x'_H=-\zeta\,8\sqrt[3]2\,
                      \frac{B(Z_H(z))}{3(1-\delta)^2W_H(z)^2} .
$$
Here $\zeta$ is common to all kernels. This gives integral series in $\delta$: substitution of $z$ is valid coefficientwise in the complete valuation ring because its constant term has positive valuation, and the whole series $Z_H(z)$ is divisible by $\theta=\sqrt{-3}$ since $z$ is and $Z_H(0)$ is divisible by three. Thus $3$ divides $B(Z_H(z))$ coefficientwise. The ordinate at zero is a unit with the prescribed reduction as in the CM comparison, so the square equation gives the integral series for $y'_H$ by Hensel. This does not require evaluating the formal binomial series for $g$ at $t=1$. The specialization in (3) is obtained by taking the actual cube root at the point and the common choice of $\zeta$; the ordinate with that reduction is unique.

## 2. The sum on a three-element orbit

The special automorphism of order three preserves each coarse block by §3 of the coarse block proof. Choose its generator and the cyclic binary relabeling so that the relabeling sends $\delta$ to $\omega\delta$. This is possible since it fixes both CM parameters and is an order-three Möbius transformation. In the family after the relabeling the kernels are identified by a three-cycle $H\mapsto\gamma H\mapsto\gamma^2H$ on each orbit: the permutation specializes to that of the order-three CM automorphism, and the $p$-kernels are étale on this disc. There are no fixed lines since $p=-1\bmod3$.

The contribution of one orbit on (3) is
$$
        R'(\delta)+[\omega]R'(\omega\delta)
                                +[\omega^2]R'(\omega^2\delta) .   \tag{4}
$$
For the sign, the chosen source cube root is
$r=\sqrt[3]4 B(z)/(3D(z)^{2/3})=-\sqrt[3]4\,\delta/g^2$. Under $\delta\mapsto\omega\delta$ it changes by $\omega$ at fixed $g$. The binary relabeling is even and preserves the signed ordinate. The transported necklace change is the inverse rotation by the determinant $p=-1\bmod3$. Thus the branch at $\omega\delta$ is $[\omega^{-1}]$ times the corresponding relabeled branch at $\delta$. This proves (4), first generically on the marked correspondence and then for the integral series. The scaling in (3) is the same at all three arguments.

At $\delta=0$ the sum is $O$. Its parameter $T'=-x'/y'$ is an integral series by the smooth group law. Under $\delta\mapsto\omega\delta$ the sum is multiplied by $[\omega^2]$. Thus only powers congruent to two modulo three occur in $T'$.

In addition **every coefficient is divisible by three**. To see this, reduce the entire smooth family modulo the ideal $(3)$ of the coefficient ring. The element $\epsilon=\omega-1$ is square-zero there, and $\omega^2=1-\epsilon$. Relative to the first summand the other two are first-order variations with opposite increments in the fixed fiber of (3), because the parameter substitution and the abscissa multiplier both change by opposite multiples of $\epsilon$. The group law therefore gives the sum $[3]R'(\delta)$ modulo three, by cancellation in the tangent module of the square-zero thickening. In characteristic three the right-hand constant $(1-\delta^3)^{-2}$ equals $(1-\delta)^{-6}$; translating $x'$ by $(1-\delta)^{-2}$ identifies the cubic with the cuspidal equation $y^2=x^3$. Its smooth group is additive, killed by three, over this ring as well. Hence the sum is zero modulo three. This proves the coefficient assertion even over the nonreduced coefficient ring.

At the actual point each orbit has depth at least $1+2t/3$, as does its block, and undoing the unit change preserves depth. Now
$$
 S_0=Q_++Q_-,\qquad S_1-S_2=[\omega^2-\omega](Q_+-Q_-).
$$
Use formality of $Q_i$ from the coarse theorem and the isometric formal logarithm to deduce $v_3 T(Q_i)\ge1/2+2t/3$. But each nonzero actual parameter belongs to $\sqrt[3]{\xi_i}\,\mathbf Q_3$ by rationality, so its valuation is in $2t/3+\mathbf Z$. Rounding gives (1). Divide its logarithm by $3^a$ for $a=\lceil2t/3\rceil$; the result still has positive valuation. The inverse integral logarithm gives a point of the formal group. It descends to the original rational twist since the formal subgroup is preserved by the twisting automorphisms and division there is unique. This proves local divisibility.

## 3. Tame contacts

Fix a defect prime in (2). Here the Legendre CM roots are distinct modulo $q$ and we use $z_0$ for the nearer one. The ordered coordinate satisfies $v_q B(z)=t_q/3$, $D(z)$ is a unit, and the same $\delta$ has $v_q\delta=t_q/3$. These statements follow from the Legendre invariant formula and the fact that the binary parameters at zero are distinct from the cusps. One can equivalently work in the good ordered disc after adjoining the markings. Its tame projective inertia is generated by a nontrivial order-three automorphism at the center, preserving each coarse block as in the tame argument of the coarse theorem.

Here there is no need for (3). The cube root $g$ is an integral analytic branch in $\delta^3$ by Hensel, and the ordered markings at levels two, three and $p$ extend étale on the good Legendre family since $q\nmid6p$. Over a strictly henselian coefficient ring this gives integral branches for the targets on $A$. More explicitly the transported map to the smooth projective $A$ extends by the invariant coordinates away from six, including the point at infinity when needed; each choice of kernel lifts uniquely. The same relabeling argument gives (4) on $A$ since the source cube root is a constant times $\delta$ times a unit in $\delta^3$, and the transported rotation is inverted. The orbit sum is zero at the center and its integral formal parameter again has only degrees two modulo three. This gives (2) for the sums. Both $Q_i$ already reduce to $O$ by the coarse theorem. Their linear combinations $3Q_i=W_i$ have the stated depth, and three is a unit, proving (2) for the points themselves.

Finally at every formal point of positive depth the ordinate on $A$ has valuation $-3v(T)$ when finite. The normalized rational $Z_i$ is exactly this ordinate. The denominator and height statements follow.
