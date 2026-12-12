# Excluding every dihedral residue in characteristic two by the tame cubic good reduction field

**Theorem (proved).** Let $p\equiv3\bmod4$, and use the weight-two trivial-character binary sign family at $4p^2$ of [the quadratic conductor theorem](R2119-a-quadratic-conductor-obstruction-in-characteristic-two-at-every-inert-level-three-modulo-four.md). For any odd order $m>5$ of the principal character at $p$, every irreducible residual representation in characteristic two has projective image conjugate to $\mathrm{PSL}_2(\mathbf F_{2^j})$ for some $m\mid 2^j\pm1$.

Consequently in the actual setting of that theorem, for fixed $0<\varepsilon<1/4$ and all sufficiently large $p$, the set $U$ of odd conductor primes away from $p$ satisfies at least one of the following.

1. Some $q\in U$ satisfies $q^{2a}=1\bmod p$ for an $a\mid (p-1)/2$, $a\le A_*=\exp((\log\log p)^2)$.
2. Some $q\in U$ belongs to a Chebotarev set of relative density at most $\exp(-p^\varepsilon)$ under every nonempty Frobenius condition in any finite solvable Galois extension of $\mathbf Q$.
3. At least $p^{1-2\varepsilon}$ different $q\in U$ each fail the test of that theorem for an irreducible line.

The sets in 1 and 2 depend only on $p,\varepsilon$. The first has density at most $2A_*^2/(p-1)$. If $U$ consists of true poles the first alternative can be automatic; the conclusion does not rule out that case.

## 1. Potential good reduction and the last wild group

Use the modular abelian variety of the newform. At two its prime-to-two Tate representations have finite tame inertia of order three by the depth-zero cuspidal local type, with no monodromy. This holds on every coefficient conjugate, since the pair of cubic inertia eigencharacters is preserved. Over
$$
                      F=\mathbf Q_2(\zeta_3,\sqrt[3]{2})
$$
inertia acts trivially on an odd Tate module, so the abelian variety has good reduction by Néron–Ogg–Shafarevich. Its two-torsion is therefore the generic fibre of a finite flat group scheme killed by two over $\mathcal O_F$. The residual representation under consideration is a constituent of the scalar extension of this two-torsion. Indeed one may take the lattice from the Tate module up to isogeny, or replace it by a lattice stable under the maximal coefficient order and use invariance of the semisimplified reduction. With the latter lattice the filtration of each local coefficient factor modulo two by powers of its uniformizer gives the assertion, and the good reduction criterion is invariant under this isogeny.

By [Fontaine, *Il n'y a pas de variété abélienne sur Z*, Invent. Math. 81 (1985), Théorème A, p. 515](https://www.imo.universite-paris-saclay.fr/~fontaine/varabZ.pdf), in Serre upper numbering the groups $G_F^{u-1}$ act trivially on the points for $u>e_F(1+1/(2-1))=6$. In particular $G_F^6$ acts trivially. The tame index of $F/\mathbf Q_2$ is three, so on positive upper groups $G_F^6=G_{\mathbf Q_2}^2$, by the tame Herbrand function. Thus the latter group acts trivially on the residual representation and all quotient groups of its image.

## 2. Classification at an arbitrary odd order

The determinant reduces to one. The principal inertia at $p$ is tame with ratio of order $m$, since the principal pair has odd order and retains that order on reduction. By [Dickson's classification in the form used in the inversion proof](R2119-simultaneous-residual-inversion-at-almost-all-primes-outside-a-sparse-set-of-levels.md), the irreducible alternatives outside the large groups reduce to dihedral: fixed-point groups give an invariant line and the exceptional groups have no element of order $m>5$.

For a dihedral image the quotient by rotations gives a nontrivial quadratic field $L$. It is unramified outside two: at $p$ the inertia is in the rotation subgroup, and at all other odd primes the representation is unramified. The possibilities are $\mathbf Q(i),\mathbf Q(\sqrt{2}),\mathbf Q(\sqrt{-2})$. Both discriminants of absolute value eight give quadratic characters of local conductor exponent three, nontrivial on $G_{\mathbf Q_2}^2$ by the conductor formula. This contradicts §1. The remaining field has $p$ inert. A Frobenius lift would invert the rotation inertia at $p$, whereas it acts by the $p$th power which fixes this inertia since $m\mid p-1$. This is impossible. In characteristic two $\mathrm{PGL}_2=\mathrm{PSL}_2$, giving the claimed image. An odd semisimple order in this group divides $2^j-1$ or $2^j+1$.

In the reducible case both characters are unramified at two since the target has odd order and $\mathbf Z_2^\times$ is pro-two. Class field theory gives $\lambda,\lambda^{-1}$ modulo $p$ of order $m$. For the label $s$ the kernel in $\mathbf F_p^\times$ has order $2a$, $a=(s,(p-1)/2)$. Trace zero forces $\lambda(q)=1$, and the split trace condition implies $\lambda(q)=z^{\pm1}$ with $z^{p+1}=1$, also forcing one since $(m,p+1)=1$. Thus reducible failure requires alternative 1. The density bound follows by summing the sizes of the root sets.

## 3. Counting the remaining failures

For clarity we give the changes to [the concentration argument](R2119-a-nearly-linear-number-of-distinct-singular-primes-or-one-exponential-tail-prime.md). Put $Q=2^j$, $h=\min\{b>0:2^b\equiv\pm1\bmod m\}$, so $h\mid j$. Use the enlarged projective bad event with invariant zero or $(z+z^{-1})^2$, $z^{p+1}=1$. If it lies in $\mathbf F_Q$ the order of $z$ divides one of $Q\pm1$, since the square map is injective and the two roots of the quadratic are interchanged or fixed. Write $Q=km+\delta$, $\delta=\pm1$. Then
$$
             (p+1,Q+\delta')\mid 2k-2a(\delta+\delta'),
                                  \qquad \delta'=\pm1 .
$$
Vanishing on the right would give $Q=p$, impossible. Counting projective matrices as in the inversion proof shows that the bad proportion is
$$
                     \ll\min(A_*^2/p,\ p\,2^{-h}).
$$

Group the principal labels by the orbits of their inertia ratios under squaring and inversion. A group has at most $2h$ labels since squaring is bijective on the odd-order characters. Independence across groups conditional on any solvable extension follows from [the diagonal argument, §2](R2119-an-all-level-concentration-bound-for-weighted-singular-principal-series.md): the simple groups are now the whole factors, their Sylow two-subgroups have the same unique fixed point description, and all field elements are squares. A diagonal identification therefore forces the same ratio orbit. No independence within an orbit is needed.

Divide the number of failing labelled irreducible lines by $C_0 p$ to give weight at most one per principal label, using the invariant model dimension. Call the sum $D(q)$. For $y=p^{3\varepsilon/2}$ and $\lambda=\log y/(64\log p)$ the exponential moment on any such solvable condition has logarithm
$$
   \ll \lambda A_*^2\max_{h\ge1}\min(1,p^2 2^{-h})e^{2h\lambda}
                         \ll \lambda A_*^2 y^{1/4}=o(\lambda y).
$$
Indeed an orbit contribution $Y\le2h$ satisfies $e^{\lambda Y}-1\le\lambda Y e^{2h\lambda}$, the total number of labels is at most $p$, and the maximum occurs near $2\log_2 p$. Hence $D(q)\ge y$ defines the required exceptional set by Chebotarev and exponential Markov. In the absence of 1 and 2 each prime accounts for at most $C_0 p y$ lines, all irreducible. Dividing (2) of the quadratic conductor theorem by this bound gives 3.
