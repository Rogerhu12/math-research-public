# The norm-one free product distinguishes every retained profile at one true pole

Use the [two oriented functions](R2119-two-independent-oriented-functions-supported-only-at-non-cm-hyperelliptic-points.md) and write $U=U_5=\prod_{a\ne b}R_{a,b}$, $V=U+U^{-1}$. The product is over the six ordered pairs of distinct nonzero binary vectors. Keep the profiles of [the swapped-ratio theorem](R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity.md), parametrized up to integral binary equivalence. Suppose the actual exceptional source has a true pole at $q$ with $h_q=-v_q(j(E))$. Use a fixed geometric embedding and Tate basis for the source and a fixed orientation $u$ for all profiles. Then $q\ge2p-1$, $v_q(q)=1$, and $d=h_q/p$ is a positive integer.

**Theorem (proved).** The reduction of $U$ has exact order $p$ and
$$
                         v_q(U^p-1)=d .                           \tag{1}
$$
For two inequivalent profiles the corresponding rational values $V,V'$ satisfy
$$
                       v_q(V-V')\in\{0,d\}.                       \tag{2}
$$
In particular for every nonintegral exceptional source there are $p^{1/2+o(1)}$ distinct rational traces in $(-2,2)$ of nontorsion norm-one numbers in the one imaginary quadratic Cartan field $K$. Each of these numbers has nonzero valuation at a prime split in $K$.

## 1. The two odd norms

Use the [period lattice calculation](R2119-the-stable-graph-a-primitive-cross-ratio-and-the-common-sign-at-every-true-pole.md), with binary form $B$ of determinant $2p$ in its original adjugate coordinates. The odd vectors $v_1,v_2$ and the even $v_3=-v_1-v_2$ belong to the reduced superbase. Write $y_i$ for the second coordinates in those original coordinates. The coefficient $a_0$ of $y^2$ in $B$ satisfies $a_0 c\equiv1\bmod p$ with $u^2=c\bmod p$, independent of the profile. In particular $B(v_i)\equiv a_0 y_i^2\bmod p$.

In the source Tate basis $(\zeta_p,Q^{1/p})$ put $\gamma=u_{21}\ne0$ and choose the period logarithms $\tau,w,v$ of [the period formula, §1](R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre.md). Write $e(x)=\exp(2\pi i x)$ in the formal characteristic-zero Fourier identities, evaluated algebraically at the pole as in §§2–3 of the swapped-ratio theorem. In particular
$$
              e(\tau+2w)=\zeta_p^{2y_1/\gamma},\qquad
              e(v)=\zeta_p^{y_3/\gamma}.
$$
We can fix
$$
 T=e(\tau/2),\quad v_q(T)=d,\qquad
 e(\tau/2+w)=\zeta_p^{y_1/\gamma}.
$$
Indeed $e(\tau)$ is the period pairing of $e_0$ with itself, independent of the profile since $e_0=(0,1,-1)$ and its period is the same actual graph period in (4) and the preceding calculation of the period lattice note. The other square root differs by a sign. Choose $T$ consistently: the pairing with $e_1=(v_1,-1)$ is a $p$-th root of unity times $Q^{-1/p}$, by the same period of $e_0$. With $u_{11}=\alpha$ the period gives $T=Q^{1/p}\zeta_p^{\alpha/\gamma}$. Thus
$$
              x_s=e(\tau/2+w+sv),\qquad
            x_0=\zeta_p^{y_1/\gamma},\quad
            x_1=\zeta_p^{-y_2/\gamma}.                            \tag{3}
$$
The two $x_s$ are nontrivial and neither equal nor mutually inverse. Indeed $y_1\pm y_2$ are nonzero modulo $p$ since $B(v_1\pm v_2)$ is positive and less than $p$ for the retained large minima by the period formula. These facts hold also upon reduction at $q$.

## 2. The two paired short series

Let $t$ be the nonzero angular binary label. Among the six unswapped marks $(a,a,b)$, those with $a,b\ne t$ give two ratios congruent to 1 modulo valuation strictly greater than $d$ by the swapped-ratio theorem. There are two unswapped marks with $b=t$ and two with $a=t$. On angular two-torsion their upper vectors in the dot-product basis are respectively $(0,0,1)$ and $(1,1,0)$. In period coordinates each is moved by the swap, so has middle bit 1, with the swap changing the zeroth bit and preserving the third one. Their difference in the dot-product basis is $(1,1,1)$, which maps to $(1+n,0,1)$ by (3) of the period formula, since this is the base odd refinement on the angular subspace. Hence the two groups have different third bits $s=0,1$.

Within either unswapped group the lower bits of its two marks differ in the zeroth bit. Indeed translation between the two marks uses $(t,t,0)$ or $(0,0,t)$, and the zeroth bit pairs with the generator $(0,1,1)$ of the image of swap minus identity in the dual multiplicity space. That generator is unchanged by the swap-compatible basis change. The same holds in each swapped group since the two translations become $(t,0,t)$ or $(0,t,0)$.

For upper vector $(\rho,1,s)$ take $i=1/2,j=s/2$ in the theta summation with indices $(k,i,j)$, up to common negation. Opposite terms add. The first two choices of $k$ are $0,1$ for $\rho=0$, and $1/2,-1/2$ for $\rho=1$. Relative to the leading term the second contributes respectively
$$
         (-1)^{\beta_0} e((\tau+w+sv)/2),\qquad
         (-1)^{\beta_0} e(-(w+sv)/2).
$$
Both relative valuations are $d/2$. All further terms have relative valuation strictly greater than $d$: for the next $k$ the short quadratic cost $k^2+(k-i)^2$ increases by at least three from its minimum, and the nonleading $(i,j)$ cost at least $\min(n,l_1,l_2)$ in the long quadratic part by the same separate minima as in the swapped-ratio theorem. The gap exceeds two for the retained profiles. Thus multiplying the two series with opposite zeroth lower bits cancels the half-step, giving relative factors
$$
                     1-T x_s,\qquad 1-T x_s^{-1}
$$
respectively, modulo terms of valuation strictly greater than $d$.

The head with $\rho=1$ divided by that with $\rho=0$ has phase $e((\tau+2w+2sv)/8)$ up to fourth roots from lower bits, since the change is just $k=0$ to $1/2$. Upon taking sixteenth powers for both marks the quotient of the products of heads is $x_s^8$. Put $\sigma_s=1$ if the unswapped group has $\rho=1$, and $-1$ otherwise. With $X=x_0^{\sigma_0}$, $Y=x_1^{\sigma_1}$ we obtain
$$
 U=(XY)^8\big(1+16T(X-X^{-1}+Y-Y^{-1})\big)
                     \pmod{v_q>d}.                                \tag{4}
$$
Here notation modulo $v_q>d$ means equality up to an element of valuation greater than $d$. No sign choices for the individual characteristics survive the sixteenth powers.

## 3. Reconstruction

Write $Z=XY$. By §1, $Z$ is a nontrivial $p$-th root of unity, and
$$
                 X-X^{-1}+Y-Y^{-1}=(1-Z^{-1})(X+Y)
$$
is a unit, since a group of odd order in odd residue characteristic does not contain $-1$. Formula (1) follows from (4) since $q\nmid 16p$. For the trace,
$$
   V=Z^8+Z^{-8}+
       16T(Z^8-Z^{-8})(1-Z^{-1})(X+Y)\pmod{v_q>d}.               \tag{5}
$$
If two traces agree modulo the maximal ideal, their $Z^8$ agree up to inversion, and therefore so do their $Z$ since the reductions of the $p$-th roots are distinct and $8$ is prime to $p$. Invert both $X,Y$ together in one expression if necessary. This does not change (5). Now $Z$ is identical even before reduction. Agreement of the traces to valuation greater than $d$ forces the same sum $X+Y$ modulo the maximal ideal, hence the same unordered pair by the quadratic equation with product $Z$. Again the roots of unity lift uniquely.

This recovers the unordered pair $\{y_1^2,y_2^2\}$ modulo $p$, and hence the unordered pair of **integer** norms $\{B(v_1),B(v_2)\}$ since each lies between zero and $p$. The off-diagonal inner product is the negative square root of $B(v_1)B(v_2)-2p$ by the determinant and the obtuse superbase. These two vectors form a basis. Thus the binary forms are equivalent. Equation (5) now gives (2) for unequal profiles. The family size follows from the exact spectrum and the discarded $p^{o(1)}$ exceptions. Since $U\in K$ and conjugation inverts it, its reduction of order $p>37$ precludes torsion in this quadratic field. An everywhere integral unit of an imaginary quadratic field is torsion, and every nonsplit place has valuation zero by conjugation. This proves the remaining assertions.
