# A fixed finite set of geometric translates gives logarithmic-height integral four-layer inputs for the original critical value at every large ordinary prime

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $G$ be the [original conductor-ninety function](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md). There is a finite set of fixed torsion points $V_i$ on $A$, and a fixed number field $F$ containing them, with the following property. For every sufficiently large split ordinary $p=\pi\bar\pi$, at either marked ordinary place and any chosen place of $F$ above it, at least one $i$ satisfies
$$
                         \partial^{p-1}G(V_i)\in\mathcal O_{F,p}^\times.       \tag{1}
$$
Here and below the local notation means the chosen place. One may require the points to have order a power of any fixed prime $\ell$ prime to $90$.

Use this $i$ at *every* depth. Take a primitive connected $T_b\in A[\pi^b]$, and the group $\Delta=\mu_{p-1}\subset\mathbf Z_p^\times$ on that line. Form two actual sums, both from the same $G$,
$$
 X_b=\sum_{a\in\Delta}\big(G(V_i+[a]T_b)-G(V_i)\big),\qquad
 Z_b=\sum_{a\in\Delta}G([a]T_b).                                      \tag{2}
$$
The field $F_b=F K(T_b)^\Delta$ has degree $p^{b-1}$ over $F$, and $X_b$ generates it. At the chosen place $X_b$ is a uniformizer of the totally ramified extension of the completion of $F$. For a fixed integer $D$ every $D X_b,D Z_b$ is an algebraic integer at *all* finite places. Uniformly for all $p,b$ one has
$$
               h(X_b),\ h(Z_b),\ h([X_b:Z_b])\ll_A 1+\log p,           \tag{3}
$$
with the fixed choice of shifts understood. In particular the degree of the layer places no cost in these individual input heights.

Choose $b_1=1$ and any three distinct $b_2,b_3,b_4\ge2$. Interpolate $(0,0)$ and all $F$-conjugates of the four pairs $(X_{b_j},Z_{b_j})$ by the unique polynomial $P\in F[X]$ of degree at most $\sum_j p^{b_j-1}$. It is integral at the chosen place and satisfies
$$
            P'(0)\equiv
                \frac{\partial^{p-1}G(O)}{\partial^{p-1}G(V_i)}
                    \pmod{\pi^4}.                                      \tag{4}
$$
Thus $v_\pi(P'(0))<4$ implies finiteness of the whole usual $p$-primary of $A/\mathbf Q$ by the [original critical-value comparison](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md). In contrast with the [pure global uniformizer construction](2026-12-13-a-global-uniformizer-supported-only-at-the-study-prime-and-an-external-denominator-free-four-layer-test-for-the-original-critical-value.md), the $X_b$ may have other prime divisors. Formula (4) uses only their undivided coordinates, and (3) holds even at shallow depth.

## Finite separation of all old Frobenius actions

Fix $\ell$ as above. Take a Galois orbit of $\ell$-power torsion points of order so large that $G$ is finite and nonzero everywhere on it. Write $V_0$ for one point. The possible characteristic-zero ratios $G(\sigma V_0)/G(V_0)$ form a finite set, as $\sigma$ ranges through the compact Galois group of the entire $\ell$-power torsion over $K$.

For any fixed $c\ne1$ in this finite set no such $\sigma$ can satisfy $G(\sigma V)=cG(V)$ at *every* $\ell$-power torsion point of sufficiently large order. Indeed the graph of $\sigma$ on the torsion subgroup has Zariski closure an abelian subvariety of $A^2$. It is connected because the subgroup is divisible, and both projections are surjective. All but finitely many points on the graph would satisfy the assumed rational-function relation. Its Zariski closure would thus have dimension one, since $G$ is nonconstant. On that elliptic subvariety the two projections are isogenies. In complex logarithm coordinates their ratio is a nonzero scalar $\alpha$. At the origin the proposed relation becomes $G(\alpha z)=cG(z)$. Both the sixth and twelfth Taylor coefficients of $G$ are nonzero, by the [absolutely convergent CM Euler products](2026-12-13-the-sixth-derivative-of-the-original-conductor-ninety-function-on-untranslated-primitive-torsion-is-a-normal-basis-for-every-unit-invariant-angular-row.md). Consequently $\alpha^6=c=\alpha^{12}$ and $c=1$, a contradiction.

Each equality at a single torsion point defines a closed subset of this compact group. Applying compactness for the finitely many $c\ne1$ supplies finitely many points $V_i$, including $V_0$, with the following property: if all the values $G(\sigma V_i)/G(V_i)$ coincide, they equal one. Take $F/K$ finite Galois containing their full orbits. Ratios from these finite orbits which are distinct in characteristic zero stay distinct modulo every sufficiently large prime, and all the ratios are then units.

For split ordinary $p$, the [original Hasse identity](2026-12-13-one-weight-p-derivative-and-a-period-free-linear-window-recover-the-entire-untranslated-angular-table-on-the-original-curve.md) gives
$$
       \partial^{p-1}G(V_i)\equiv a_p(A)G(V_i)-G(\sigma V_i)\pmod\pi
$$
with $\sigma$ the arithmetic Frobenius at the chosen unramified place. If all these residues vanished, the finite separation would give $a_p(A)\equiv1\bmod p$. Hasse's bound would then give $a_p(A)=1$ for large $p$. But $3\mid \#A(\mathbf F_p)$ by the rational three-torsion point and $3\nmid p$. This proves (1).

## A local parameter with small global evaluations

Write $R_i(Z)=G(V_i+Z)-G(V_i)$. With $t=-x/y$ the local parameter on the original curve, set $\tau=(p-1)^{-1}\sum_{a\in\Delta}a^{-1}t([a]Z)$ as in the pure uniformizer construction. The invariant ring consists of integral series in $\tau^{p-1}$. Both sums in (2) are evaluations of elements of this ring, each vanishing at the origin. The coefficient of the first possible power $t^{p-1}$ for the two sums is, respectively,
$$
       \frac{p-1}{(p-1)!}\partial^{p-1}G(V_i),\qquad
       \frac{p-1}{(p-1)!}\partial^{p-1}G(O).
$$
This follows in the elliptic logarithm coordinate, whose linear term in $t$ is one. By (1) the first coefficient is a unit. Hence the first formal sum $X$ is itself an integral parameter of the invariant ring, and the second sum can be written $H(X)$ with $H(0)=0$, $H$ integral, and $H'(0)$ exactly the quotient in (4).

Since $v_\pi(t(T_b))=1/\varphi(p^b)$, this gives $v_\pi(X_b)=1/p^{b-1}$. The wild field is totally ramified at $\pi$, so is disjoint from the fixed $F$ unramified there; the valuation proves generation over $F$ as claimed. Each minimal polynomial $M_b$ of $X_b$ over $F$ is Eisenstein at the chosen place. Divide the integral $H$ by $X\prod_j M_{b_j}$ in the complete local power-series ring. The Weierstrass remainder interpolates exactly the stated global data, and its derivative at zero differs from $H'(0)$ by a multiple of $\prod_j M_{b_j}(0)$. This proves (4) without taking the ratios $Z_b/X_b$ at the finite global inputs. In particular $Z_1=0$ by the old CM distribution at the origin.

For finite-place integrality, all the functions involved have a fixed divisor of torsion poles. At places of residue characteristic different from $p$, a primitive label retains $p$-power order and misses those poles for $p$ large. On a fixed good-reduction extension at each old place the vertical denominators are bounded. At the marked ordinary place the formal series are integral, and at the opposite study place the primitive label retains order and is again disjoint from the poles. The same argument works at every conjugate place regardless of whether the chosen $i$ satisfies (1) there. It gives the common $D$ in (3).

At each complex embedding the actual torsion summands have bounded average absolute value, uniformly over the primitive division orbit and its depth. Each pole is simple and has fixed torsion order, so its distance from a primitive point of the rotated lattice grid is $\gg p^{-b/2}$; a disk of radius $r$ contains $O(1+p^br^2)$ such points. Integrating the pole bound gives the asserted average. Since $F$ is fixed and disjoint from the one-sided wild field, the averaging over all embeddings in the absolute height may equally be performed on the full division compositum. Even if a fixed tame subfield intersects $F$, it has bounded degree and using the whole grid bounds the conditional average by that same factor. Jensen's inequality for $\log(1+x)$ gives the archimedean height bound $\log p+O(1)$ for each sum in (2). Their projective height obeys (3) as well, either by its local definition or the height inequalities. The argument bounds the global data from which (4) reads the original critical value; the cost of the interpolation and the required strict valuation at infinitely many primes remain open.