# Two tests over the prime field and a single orbit test for the split rational division chain

Use [the CM power equation](R2119-a-global-power-equation-and-a-small-polynomial-test-at-the-split-exceptional-prime-for-every-rational-division-step.md) for an actual sufficiently large exceptional prime $p\equiv1\bmod3$. In particular $k=(p-1)/6$ and $w=2^i\theta^j$ with $\theta^2=-3$. The following prime-field calculation tests *all* the steps with the **same** data. It does not require constructing the CM division field, or lifting individual roots in that field.

Take the Fermat quotients $Q_p(a)=(a^{p-1}-1)/p\bmod p$. Define
$$
 \begin{split}
      L_p(S)&=\sum_{m=1}^{k} c_m S^m,\qquad c_1=1/24,\\
      c_{m+1}&=-\frac{6m(6m+1)}{12(m+1)(3m+2)}c_m
                                               \quad(1\le m<k),\\
      b_{ij}&=iQ_p(2)+\tfrac{j-3}2 Q_p(3),\qquad
      a_{ij}=(2^{2i}3^{j-3})^k .
 \end{split}                                                       \tag{1}
$$
Use the ordinary odd division polynomial of $C_1:y^2=x^3+1$ normalized with leading coefficient $p$. Define $\Psi_p(S)$ by $\Psi_p(x^3)=\psi_p(x)$. In $\mathbf F_p[S]$ there is a polynomial $G_p$ of degree $k$, constant term one, given by
$$
                G_p(S)^p=\Psi_p(S)/\Psi_p(0)\pmod p .              \tag{2}
$$
Thus extracting the coefficients with indices divisible by $p$ suffices. Finally let $U_p$ be the rational map over $\mathbf F_p$ induced by multiplication by $p$ on the coordinate $S=x^3$. It is well defined since multiplication commutes with the six automorphisms, whose invariant subfield is precisely $\mathbf F_p(x^3)$. It can equivalently be evaluated by choosing either ordinate and any cube root in a finite field and using the group law.

**Necessary condition.** Form the set $\mathcal T_{ij}$ of common roots in $\mathbf F_p$ of
$$
                    6L_p(S)+b_{ij}=0,\qquad
                    a_{ij}^2G_p(S)^2=1.                            \tag{3}
$$
At least one of the ninety choices must have an orbit of length $t$ in this set, counting repeats. More precisely there is $s\in\mathbf F_p$ with
$$
        s,U_p(s),\ldots,U_p^{t-1}(s)\in\mathcal T_{ij},\quad
            U_p^t(s)\ne\infty,\quad
            -1728U_p^t(s)\text{ supersingular}.                    \tag{4}
$$
Consequently the maximum possible chain length under this test is computable by a finite directed graph for each prime. In particular if no cycle of any induced graph can reach an allowed final value in a further step, $t\le\max_{ij}|\mathcal T_{ij}|\le k$. If there is no edge from any $\mathcal T_{ij}$ to an allowed final value, the original point is $p$-primitive.

## 1. A differential identity without a period constant

Let $F_\pi$ be the polynomial of the power equation and put
$$
                  f(S)=\frac{F_\pi((S+28)/(4\theta^3))}
                                  {F_\pi(7/\theta^3)} .
$$
Write $\partial$ for the invariant derivation $\partial x=2y,\ \partial y=3x^2$. In characteristic zero there is an exact identity
$$
         \partial\left(\frac{\partial f(x^3)}{f(x^3)}\right)
                        =p x-\pi^2 x\circ[\pi].                   \tag{5}
$$
Here the tangent action is $\pi$. Indeed the divisor of $f(x^3)$ consists of simple zeros at the $p-1$ nonzero kernel points and a pole of order $p-1$ at zero. In the additive formal coordinate for $dx/(2y)$ the expansion of $x$ at zero has double term $z^{-2}$ and no simple term by inversion. At each pole of either side the two double terms agree and there are no simple terms, by translating the coordinate and composing with the isogeny. Thus the difference is constant. Pullback by $[\omega]$ multiplies each side by $\omega$ (the derivation applied twice to an invariant function has this weight), so that constant is zero.

At the generic point of the fiber over $\pi$, $x\circ[\pi]$ is integral since the special isogeny is nonconstant. By the reduction in the power equation write $f(S)=1+pW(S)$ with $W$ integral at $\pi$, of degree at most $k$ and zero constant term. Divide (5) by $p$ and reduce at $\pi$. This gives
$$
                             \partial^2 W(x^3)=x .
$$
For $d\ge1$ one has
$$
             \partial^2 x^d=2d(2d+1)x^{d+1}+4d(d-1)x^{d-2}
$$
with the last summand zero for $d=1$. The coefficient of $x$ specifies $c_1$ and the other equations give the recurrence (1). All denominators are units in the indicated range, and the last leading term vanishes since $6k+1=p$. Hence $W\bmod\pi=L_p$.

The constant term $V(0)$ of the polynomial in the power equation is a sixth root of unity times $(w/\theta^3)^k$. Thus
$$
          (V(0)^6-1)/p\equiv b_{ij}\pmod\pi,
$$
since $\theta^{p-1}=(-3)^{(p-1)/2}\equiv1\bmod p$ and its square is $3^{p-1}$. Expanding $V(S)^6=V(0)^6f(S)^6$ gives the first test in (3).

## 2. The conjugate polynomial and the endpoint

At the chosen prime $\pi$, the coefficient conjugate $\bar f$ after normalization has constant term one and degree $k$ with unit leading coefficient. Its $k$ roots are the reductions of the $x^3$-values on the nonzero kernel of $[\bar\pi]$, modulo the six automorphisms. Indeed conjugating changes $\theta$ to $-\theta$ in both occurrences of the normalized quotient coordinate. The kernel is étale here, and the orbits remain distinct with nonzero coordinates. The normalized norm polynomial therefore reduces to $\bar f$ since $f$ reduces to one.

For clarity about (2), in characteristic zero $\psi_p(x)$ is the polynomial with leading coefficient $p$ and simple roots the abscissas of the nonzero $p$-torsion up to sign. The order-three automorphism makes it a polynomial in $x^3$. In the good model at $\pi$ its constant term is a unit: the $k$ roots in the $S$-coordinate on the nonzero formal kernel have valuation $-1/k$ and the other roots are units, since they specialize to nonzero points of order $p$. The leading coefficient accounts for the formal roots. Upon dividing by the constant term, the formal factors $1-S/S_0$ reduce to one. Each nonzero geometric $p$-torsion point has exactly $p$ lifts among the $p$-torsion points, by the size of the formal kernel and the injective specialization of the étale complement. Passing to orbits preserves that multiplicity. Thus the remaining factors give precisely $\bar f^p$ in reduction. This proves (2), with $G_p=\bar f\bmod\pi$. Since the norm of $V(0)$ is $a_{ij}$ modulo $p$, the norm test of the power equation implies the second equation of (3).

On the actual chain all the coordinates are $p$-integral and reduce on the good curve $C_1$. The $x^3$-values reduce to the iterates in (4). The final invariant is the reduction of the original $J$. For large $p$ this is supersingular by potential good reduction and the nonsplit-normalizer condition: ordinary reduction after a bounded extension would give an inertia-stable connected line there with cyclotomic character and trivial étale quotient. The projective inertia would then have split eigenvalues with ratio of order greater than two, impossible in the normalizer. This proves (4). The finite graph consequences follow by repeating a vertex or counting distinct vertices. No uniform claim on the simultaneous roots of (3) is made here.
