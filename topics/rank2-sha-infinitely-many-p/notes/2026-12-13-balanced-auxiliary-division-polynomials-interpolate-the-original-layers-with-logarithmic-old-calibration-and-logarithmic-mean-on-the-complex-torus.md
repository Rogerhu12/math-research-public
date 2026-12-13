# Balanced auxiliary division polynomials interpolate the original layers with logarithmic old calibration and logarithmic mean on the complex torus

Write $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $\mathcal P$ be the simple primitive ninety-division poles of the original $G$. Fix a split prime generator $\lambda\equiv1\bmod90$ of norm $l$. Choose any finite collection $\alpha_i=\pi_i^{b_i}$ of marked ordinary prime powers prime to a fixed finite set, and positive integers $r_i$. Put
$$
        Z=\sum_i r_iE[\alpha_i],\qquad N=\sum_i r_iN\alpha_i,\qquad
                          R=\sum_i r_i .
$$
There is an explicit rational function $W$ with divisor
$$
                    \operatorname{div}W=2Z-D,\qquad \deg D=2N,          \tag{1}
$$
where $D$ consists of distinct points in the fixed auxiliary tower $E[2\lambda^\infty]$ with nontrivial two-primary component. On one fixed number field all the $W(P)$, $P\in\mathcal P$, are units outside a fixed finite set and
$$
 \max_{P\in\mathcal P}h(W(P))\ll R+\log(2N),\qquad
      \int_{E(\mathbf C)}|\log|W(z)||\,dz_{\rm Haar}
                          \ll R+\log(2N).                              \tag{2}
$$
The second estimate holds at every complex embedding of the fixed coefficient field, with probability Haar measure. As a consequence there is a function $H$ regular at every original pole, with only simple auxiliary poles of total degree $2N+O(1)$, which equals $G$ on $2Z$, is integral away from a fixed finite set, and satisfies
$$
                \int_{E(\mathbf C)}\log^+|H(z)|\,dz_{\rm Haar}
                                         \ll R+\log(2N).               \tag{3}
$$
For a single prime $\pi$ of norm at most $X$ and fixed $b,r$, the entire vector of calibrations $(W(P))_{P\in\mathcal P}$ takes only $O((\log(2X))^C)$ different values. These are exact equalities of algebraic numbers at the fixed old labels.

## One simple pole per auxiliary point

Take two different nonzero $V_1,V_2\in E[2]$. For each $V_a$ form the $(l-1)/2$ opposite pairs of $U=V_a+T$ with $0\ne T\in E[\lambda]$. The two sets together give $l-1$ pairs. Fix an ordering and a representative $U$ of each pair. Write $N=\sum_{j\ge0}d_j l^j$ in base $l$. At digit $j$ take the first $d_j$ pairs and form
$$
 D=\sum_{j,U}[\lambda^j]^*([U]+[-U]).
$$
All fibers are disjoint. The points in a fiber have the specified two-primary component $V_a$, since $\lambda\equiv1\bmod2$, and their $\lambda$-primary component has exact depth $j+1$. Within each digit the target pairs are different. The degree identity in (1) is now exact. The number of chosen pairs over all digits is $O_l(\log(2N))$.

Use the canonical CM division polynomial $\Psi_\alpha(z)=\sigma(\alpha z)/\sigma(z)^{N\alpha}$ for odd $\alpha$, in the original differential normalization. Its divisor is $E[\alpha]-N\alpha[O]$, and $\Psi_1=1$. These facts and the algebraic normalization are in the [connected division-polynomial identity](2026-12-13-the-connected-division-polynomial-gives-a-four-digit-weight-descent-for-the-original-derivative-with-a-phase-free-fixed-old-fermat-term.md). Define
$$
 W(X)=
 \frac{\prod_i\Psi_{\alpha_i}(X)^{2r_i}}
      {\prod_{j,U}\Psi_{\lambda^j}(X)^2
                           (x([\lambda^j]X)-x(U))}.                    \tag{4}
$$
The factor for $(j,U)$ has divisor $[\lambda^j]^*([U]+[-U])-2l^j[O]$. This proves (1) and shows that (4) has no other poles. All targets and coefficients are defined over a fixed old field enlarged by $E[2\lambda]$.

## The old heights and the complex mean

Write $s(z)=e^{-|z|^2/(2A)}\sigma(z)$, with $A$ the fixed area divided by $\pi_{\rm real}$. For points of a fixed torsion level the choice of lift changes $s(z)$ by a root of unity in a fixed finite group. At nonzero fixed torsion points its value is algebraic in the physical lattice normalization, by evaluating an odd integer division polynomial congruent to one on that torsion level. In absolute value $|s(z)|$ is a well-defined function on the torus and has only a first-order zero at $O$. Degree balance in (4) cancels exactly the power $|s(z)|^{2N}$ from both sides. Thus, almost everywhere,
$$
 |W(z)|=\frac{\prod_i |s(\alpha_i z)|^{2r_i}}
                {\prod_{j,U}|s(\lambda^j z)|^2
                                  |x(\lambda^j z)-x(U)|}.             \tag{5}
$$
For $P\in\mathcal P$, the same equality before absolute values holds up to an old root of unity when the numerator and denominator are evaluated with fixed lifts. This follows from the equality of the Gaussian factors and the lattice translation formula for $s$. Now $\alpha_i P$ always belongs to the finite old primitive set, $\lambda^jP=P$, and $x(P)\ne x(U)$. Formula (5) before absolute values therefore expresses $W(P)$ as a product from one fixed finite set of nonzero algebraic numbers, with total sum of absolute exponents $O(R+\log(2N))$. This proves the height assertion, fixed-unit support, and the polylogarithmic count of possible simultaneous old calibration vectors (use the same finite alphabet for all finitely many $P$). In particular for primes in $[X,2X]$ at least one old vector occurs for $\gg X/(\log X)^{C+1}$ ordinary markings when $b,r$ are fixed, by the prime ideal theorem and pigeonhole.

The absolute logarithm of $|s(z)|$ is integrable. For each of the finitely many $U$, the function $|s(z)|^2|x(z)-x(U)|$ extends to a positive finite value at $O$, has simple zeros at $\pm U$, and its absolute logarithm is integrable. Nonzero isogenies preserve Haar probability measure on pullback. Taking the integral of the absolute logarithm of (5) proves (2). The conjugate formulas have the same finite-alphabet and integral bounds. This is a mean on the compact torus and allows the necessary simple poles.

## Removing every original pole

Let $V_3$ be the third nonzero two-torsion point. In a fixed sufficiently high auxiliary layer the simple divisor $D_*=[\lambda^k]^*[V_3]$ has degree greater than $|\mathcal P|$. Genus-one Riemann--Roch gives fixed rational functions $C_P$ with poles at most $D_*$ and $C_P(P')=1_{P=P'}$ on the old set. Use a fixed field defining all this data and enlarge the finite set of excluded places once. Put
$$
              C=\sum_{P\in\mathcal P}W(P)^{-1}C_P,\qquad H=G(1-WC).
$$
At the original poles $WC=1$ and $G$ has only simple poles. The poles of $W$ and $C$ are disjoint by their two-primary components. The restriction to $2Z$ is the original one. The height bound for the finitely many coefficients $W(P)^{-1}$ and the fixed mean logarithmic bounds for $G,C_P$ imply (3).

For completeness the rational functions in (4) have no moving vertical divisor at good places. Outside the fixed set, the auxiliary division polynomials concern isogenies of invertible degree. Their leading coefficients are units and every nonzero division point has integral $x$-coordinate. The factor $x\circ[\lambda^j]-x(U)$ has nonconstant reduction and generic valuation zero. For $\alpha_i=\pi_i^{b_i}$ the same argument applies away from the connected prime, including at its conjugate by étaleness. At the connected prime use
$$
       \Psi_{\alpha_i}(x)=\alpha_i
               \prod_{T\in(E[\alpha_i]\setminus\{O\})/\{\pm1\}}
                                (x-x(T)).
$$
On the primitive shell of depth $k$ each $x(T)$ has valuation $-2/\varphi(p_i^k)$, and there are $\varphi(p_i^k)/2$ opposite pairs. Thus the Gauss valuation of the product contributes $-1$ per shell, canceling the valuation $b_i$ of the leading coefficient. This proves generic valuation zero at every such place. Together with the horizontal divisors and normality of the smooth model it proves integrality of the indicated sections over fixed localized integers. The [single auxiliary character interpolation](2026-12-13-one-fixed-nontrivial-auxiliary-character-interpolates-any-finite-family-of-complete-original-ordinary-layers-with-no-moving-prime-denominators.md) imposes a different symmetry by relative Riemann--Roch. The mean and old-height estimates here apply to the explicit representative (4) and its correction, without imposing that extra character.
