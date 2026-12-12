# Ordered poles with a wild ternary character and both inert dyadic types

**Theorem (proved).** Suppose the Cartan field of the original non-CM exceptional pair is $K=\mathbf Q(\sqrt{-3})$, $p>37$. Use $\eta,\psi,d$ of [the ternary direction theorem](R2119-the-ternary-direction-of-the-first-coefficient-and-a-nearly-linear-mixed-conductor.md), in particular $d\ge(p+1)/6$. Let $\delta$ be the binary permutation sign. Use one of the following characters on $G_K$:

1. $\theta=\beta\eta\psi$, with the binary $S_3$ field having quadratic subfield $K$ and $\beta$ either cubic direction. Require $\theta$ unramified at two.
2. $\theta=\delta|_{G_K}\eta\psi$, allowing a different binary sign field. Require $\theta$ tame nontrivial cubic on units at two.

Suppose $\theta$ is **ramified at three**. Write $c$ for its primitive ring conductor away from $6p$. Then
$$
                       c\gg\frac{p}{\log^2 p\,\log\log(9p)}.          \tag{1}
$$
More precisely (2) of the ternary direction theorem holds with this $c$. There is no condition on the denominator or the behavior of the low characters at $p$.

## 1. The two ternary lattices

As in the ternary direction theorem, transfer gives the ring class condition. At $p$ the low factors have exponent dividing six, and the original inertia index is at most three. Thus the angular order on units is at least $d/18$, and for large $p$ the conductor exponent there is one. All values have order prime to $p$. At three every rational quadratic sign restricted to $K$ is unramified, since the tame quadratic inertia is killed. The rotation on inertia over $K$ has order dividing three: wild inertia has image of order at most three in the cyclic rotation group by the geometric inertia bound, and the tame quotient on units modulo rational units has no prime-to-three part in this ramified quadratic field. Including the low cubic factors keeps exponent dividing three. By [R66 §3](R66-cubic-conductor-nonvanishing-and-tate-primes.md) the ring exponent at three is therefore $a=1$ or $2$.

Take the definite algebra ramified at two and infinity with Hurwitz order, as in [the two dyadic markings](R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order.md). At two use maximal level in row 1 and the residue marking with a matching $\mathbf F_4^\times$ character in row 2. At $p$ take scalar reduction. At three, now split in the quaternion algebra, take scalar reduction and retain the full group $G_3=\mathrm{PGL}_2(\mathbf F_3)$. Set
$$
                          c'=3^{a-1}c.
$$
With $\varpi^2=-3$ use the local lattice with basis $(1,3^{a-1}\varpi)$. Its multiplier order has conductor $3^{a-1}$. For $x,y\in\mathbf Z_3$, multiplication by $x+3^{a-1}y\varpi$ has matrix
$$
                   \begin{pmatrix}x&-3^{2a-1}y\\y&x\end{pmatrix}.
$$
Consequently the order units map onto the lower unipotent group of order three modulo scalars, with kernel exactly the units of ring exponent $a$. The restriction of $\theta$ induces a **nontrivial** character here by minimality. The finite cuspidal partition representation $\sigma$ contains this character once: a three-cycle on three letters gives its two nontrivial eigenvalues after removing the constant line.

## 2. Independent vector-valued rational functions

Take $n>1$ prime to six, $n<p$, and optimal lattices for base conductor $c'n$ as in the [period recursion](R2119-many-nonzero-periods-in-every-regular-principal-series-at-the-ramified-prime.md), using the fixed lattice above at three. The marked class sums now have conductor $3^a cpn$ in row 1 and $2\cdot3^a cpn$ in row 2. They use the character inflated from $n=1$. At the primes dividing $n$ the descending, horizontal and ascending neighbours are unchanged, hence all these sums belong to the away Hecke span of the first one. Base orders for $n>1$ have no extra units. Over each base class the marked fibre is the product of $T$ at $p$, the displayed unipotent at three and, in row 2 only, $\mathbf F_4^\times$ at two. This follows by quotienting the three local stabilizers and using the common global units $\{\pm1\}$.

Fix $\alpha$ of order $p-1$ and write $v$ for the matching angular vector in $V_\alpha$, $w$ for the matching unipotent eigenvector of $\sigma$. The marked class set is the quotient on the left by $H=R^\times/\{\pm1\}$ of the product of the retained finite groups, by class number one. Its Fourier map for the indicated types sends the marked class sum to a nonzero scalar times $W_n(w\otimes v)^*$, with
$$
             W_n=\sum_i e_i P_H
                           \big(\sigma(g_{i,3})w\otimes\pi_\alpha(g_{i,p})v\big).
$$
Here $i$ runs over base classes, the phases include the two-coordinate character in row 2, and $P_H$ averages the tensor action with that same residue character in row 2. This is the fibre projection in [the dyadic proof, §2](R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order.md) with an additional rank-one unipotent projector. The two-place maximal level in row 1 corresponds under Jacquet–Langlands to a Steinberg twist, while row 2 gives the finite binary sign. The three-place finite cuspidal type forces exact conductor exponent two, with the partition representation as full principal-congruence invariants.

Put $h'=\#\operatorname{Pic}(\mathcal O_{c'})\le3h_c$ by the order class number formula, and $B=(p+1)/\operatorname{ord}(\theta|_{\mathcal O_{K,p}^\times})\le108$. Use all $n>1$ prime to six up to
$$
                 Y=\left\lfloor\min\left\{
                   \sqrt{\frac p{100(1+B)h'}},\frac p{2c'\sqrt3}
                                      \right\}\right\rfloor .
$$
Apply [ordered pole separation](R2119-independent-ordered-poles-after-reducing-the-marked-angular-vectors-at-p.md) with base conductor $c'$ to $12W_n$. The new factor in each summand is a vector $\sigma(g)w$, which can be taken as a permutation of $(1,\zeta_3,\zeta_3^2)$ in the sum-zero model. Its reduction is nonzero. The highest pole in the $p$-variable is unique among all summands by the same optimal embedding calculation $3(c')^2mn<p^2$. Clearing denominators yields a polynomial of degree $<p+1$ in each vector coordinate, since the count of terms is at most $12\zeta(2)h'Y^2$. Thus any vanishing linear combination is identically zero coordinatewise. At the highest pole of a chosen term one can use any nonzero coordinate of its residue vector to kill the coefficient of the corresponding level. This proves independence in characteristic zero.

Under $h_c,c\le c_0 p$ for sufficiently small $c_0$, the number of indices is $\gg Y$. The fixed residue line, ternary unipotent line and $p$ angular line each have multiplicity one per system. Hence by the Hecke span, multiplicity one and Waldspurger as in [the ternary period argument, §2](R2119-marked-periods-at-the-ramified-ternary-quotient-with-a-large-p-angle.md), we have
$$
                      t\gg\min\{\sqrt{p/h_c},p/c\}
$$
systems with nonzero central value. The same proof applies at every simultaneous conjugate of the chosen characters. The systems are non-CM in row 1 by monodromy at two. In row 2 a ramified quadratic self-twist at two is impossible by the tame binary sign type, and ramification at $p$ is impossible by $\operatorname{ord}\alpha>4$. Thus the only possible CM field would be $K$, impossible by the distinct individually Frobenius-fixed inertia characters at the inert $p$. Apply Nekovář's Theorem A at the joint embedding as in §3 of the ternary period argument.

## 3. Matching the actual point

Use $X_0(18p^2)$ in row 1 with a single binary line, and $X_0(36p^2)$ in row 2 with a signed ordered binary pair. In each case keep the ordered ternary and $p$ pairs on the same middle curve. In row 1 the binary label in the single cyclic shift is the cubic weight of the line (here the binary quotient is not taken). In row 2 put the binary sign outside the cyclic label, multiplying the summands by it. The shift has length $\operatorname{lcm}(3,d)\mid p+1$. Its primitive coordinates have point characters $\theta^{-j}$, since the shift exponents are odd if $d$ is even and the sign remains fixed under every scalar automorphism. When $d$ is odd, interpret the sign factor as fixed, using the lift of $j$ to an odd unit modulo twice the shift length for the exponent on $\theta$. In either case the same local tests hold.

Use the [relative cubic operator construction](R2119-relative-cubic-orientations-with-large-rotation-and-one-cyclic-shift.md) with the additional ternary projector. In row 1 include two-old systems among the bad coordinates, depleting at two for Sturm at $36p^2$. In row 2 the cuspidal binary sign excludes the old copies. Twisting off one $p$-inducing character still bounds the number per type by $O(p)$. Thus exactly the same box and conjugacy proof gives a surviving joint system for each primitive pair of exponents. The reflection primes for torsion can be taken congruent to $-1\bmod36$ and $1\bmod p^2$ so the cusp degrees divide two and they are inert in $K$. Even at a prime ramified in the separate fields, the Galois automorphism lifting arithmetic Frobenius lies outside $G_K$ and its square acts trivially on every ingredient, by the projective dihedral law and the sign. Hence its square acts trivially on the reductions. This gives the torsion annihilators by prime-to-residue-characteristic injection just as for unramified primes.

The common parameter is $x=q_E^{1/(6p)}$ in both rows. The binary first coefficient is the difference for the single line (base marking by $W_2$), or the sign projection for the pair (base marking with multiplicative composite kernel). These are the unit calculations of [binary integrality](R2119-integrality-from-all-split-pair-types-on-the-ramified-binary-cubic-branch.md) and [the sign shift proof](R2119-rational-shift-operators-for-coupled-hecke-and-high-order-rotation-characters.md). The ternary direction is prescribed by the unipotent at this cusp. Section 1 of the ternary direction theorem gives both finite detection and the complex lower bound for precisely that residue of the exponent. The two logarithms of §4 there now prove (2) of that theorem and hence (1) here.
