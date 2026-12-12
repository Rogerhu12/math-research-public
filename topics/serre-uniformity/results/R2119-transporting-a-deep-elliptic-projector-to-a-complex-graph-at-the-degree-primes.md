# Transport of a deep elliptic projector at the two primes of the graph degree

Use a graph with binary minimum $r\ge40$ as in the [common valuation theorem](R2119-a-linear-common-mass-bound-for-free-marks-with-different-repeated-and-singleton-labels.md). Work over a finite extension of $\mathbf Q_q$ at $q=2$ or $p$ with good models for the elliptic source and the quotient. Allow further extensions. Write $\pi:E^3\to A$ for the graph isogeny after identifying the twisted elliptic source, $n=2p$ and $\pi^\dagger\pi=G=\operatorname{diag}(M,n)$ in source coordinates. Here $\dagger$ uses the product principal polarization on $E^3$ and the given principal polarization on $A$. Write $\mathcal R_N$ for the valuation ring modulo the ideal $v_q\ge N$, with $v_q(q)=1$.

**Theorem (proved).** Suppose the principally polarized $A$ over $\mathcal R_N$ has a polarized elliptic direct factor for an integer
$$
                         N>200(1+\log_q(2p)).
$$
Then its symmetric idempotent induces a projection on the original characteristic-zero $A[2]$ as specified in §1. Under the graph labeling its image plane occurs for an elliptic direct factor of a complex principally polarized graph with the very same binary matrix and transported operator and two-frame. In particular two free marks differing in both row and column cannot both be odd on this plane.

This is a statement about a truncated projection. The complex elliptic source obtained in the proof need not be isomorphic to the given elliptic curve. In fact it must be CM in this range by the [horizontal product theorem](R2119-uniform-theta-contact-and-the-horizontal-hyperelliptic-divisor.md).

## 1. Reading truncated homomorphisms

For good abelian schemes over the valuation ring, a homomorphism between their reductions over $\mathcal R_N$ induces maps on the original geometric torsion of order $q^L$ whenever $L\ge1$ and $N>2L+2$. Indeed take a geometric torsion section in the source, evaluate modulo $q^N$, and lift its image to an arbitrary integral point by smoothness after extending the field. The multiple by $q^L$ is in the formal neighborhood of zero with parameters of valuation $\ge N$. There is a unique correction in parameters of valuation at least $N-L$ making this multiple zero. In formal coordinates the multiplication series has linear term $q^L I$ and higher terms integral of degree at least two. Moving these higher terms to the right and dividing by $q^L$ is a strict contraction on this ball. Distinct lifts yield the same corrected torsion point by uniqueness.

Thus the output is characterized by agreeing to valuation at least $N-L$ with the truncated image. This proves additivity, compatibility with sums and composition and compatibility with restriction to smaller torsion (for restriction, the point obtained at the smaller exponent also meets the larger exponent's precision requirement). For every other prime $\ell\ne q$ use the usual finite étale identification on all $\ell$-power torsion. The maps preserve the adjoint operation: the identity for Weil pairings is defined over the truncated ring, and its two characteristic-zero evaluations agree to precision $N-L$. Distinct $q^L$-th roots of unity have difference of valuation at most $1/(q-1)$, so these evaluations agree exactly. The same argument applies to duals and to the chosen polarizations. In particular, if the action on an ordered two-frame is prescribed by actual equalities of sections in the truncated ring, this is the action read on the original two-torsion, including at two.

## 2. A commutative matrix of bounded norm

Let $e_A$ be the lifted projector and let $B$ be the special-fibre matrix of $\pi^\dagger e_A\pi$, with entries in the geometric elliptic endomorphism ring. All these maps are defined over $\mathcal R_N$. Identities among sums and compositions of their entries on the special fibre lift over this ring by rigidity for homomorphisms of abelian schemes on nilpotent thickenings. The matrix
$$
                              e=G^{-1}B
$$
is a rational self-adjoint idempotent of rank one in isogeny coordinates. In a reduced binary basis each diagonal entry of $B$ is a degree between zero and $2p$, since $G-B$ is positive semidefinite. Each entry has norm $\le4p^2$, by factoring the row through the special elliptic factor. The differential commutator argument in §4 of the common valuation theorem applies without a restriction on the graph degree: any two noncommuting entries would give $q^N\le64p^4$. Thus they commute.

They are all in an imaginary quadratic field $C$ in the special endomorphism algebra unless all are rational scalars, in which case use $C=\mathbf Q$. In the former case the involution on entries is quadratic conjugation. In either case $e$ has matrix rank one over $C$: the isogeny identifies its image with an elliptic factor, and row and column elimination over the field identifies its image up to isogeny with the corresponding power of the elliptic source.

## 3. Correcting the action at $q$

For $\ell\ne q$ take the exact action of $C$ on the rational elliptic Tate module by specialization. At $q$ we construct an exact representation of $C\otimes\mathbf Q_q$ on the rational Tate space of the original curve whose action on **each entry of $B$** agrees modulo $q^4$ with the reading in §1. Use $L=\lfloor N/3\rfloor$. If $C=\mathbf Q$ there is nothing to correct.

Otherwise select a nonscalar entry $x$ in the reduced basis. Put $u_x=\operatorname{Tr}(x)$, $d_x=\operatorname{Nrd}(x)$ and $\Delta=u_x^2-4d_x<0$. Then $0<|\Delta|\le16p^2$. Let $a=v_q(\Delta)$. Lift the action of $x$ from §1 arbitrarily to an integral two-by-two matrix $X$. Its trace equals $u_x$ modulo $q^L$, since taking the elliptic adjoint amounts to the matrix adjugate by the Weil pairing, and $x+x^*=[u_x]$ lifts. Also $X^2-u_x X+d_x I=0\bmod q^L$. Therefore
$$
 Z=2X-\operatorname{tr}(X)I,\qquad Z^2=cI,\qquad
                        c\equiv\Delta\bmod q^L.
$$
The quotient $\Delta/c$ has a square root $s$ congruent to one modulo $q^{L-a-1}$ by Hensel's lemma, also at two since $L-a>2$. The exact matrix
$$
                       X'=(u_x I+s Z)/2
$$
has trace $u_x$, discriminant $\Delta$, and differs from $X$ by a matrix divisible by $q^{L-a-2}$. Sending $x$ to $X'$ gives the required two-dimensional faithful algebra representation, also in the split case since the two eigenvalues are distinct.

For each other entry $y$ one has $\Delta y=b_0+b_1x$ with $b_i\in\mathbf Z$, by solving the two equations for $\operatorname{Tr}(y),\operatorname{Tr}(xy)$ in the trace basis $1,x$. The identity holds on truncated homomorphisms and thus modulo $q^L$ in §1. Hence the exact representation agrees with the earlier action of $y$ modulo $q^{L-2a-2}$, which is at least the claimed precision. Integral changes back to the original binary basis preserve these congruences.

## 4. A complex lattice retaining the projection

If $C$ is quadratic, use the rational space $C$ with a complex embedding. At each finite prime identify the rational elliptic Tate space just used with $C\otimes\mathbf Q_\ell$ as a free rank-one module. This follows from faithfulness and dimension, including for a split algebra. At $\ell\ne q$ the usual action is faithful after tensoring: the integral action modulo $\ell^j$ has kernel precisely the endomorphisms divisible by $\ell^j$ by factorization through multiplication, and the intersection order with $C$ is saturated. Pull back the integral Tate lattices under these identifications. At almost all primes they can be made the standard maximal order lattice, since they are stable under the full ring of integers there and rank-one fractional ideals over each local maximal order are principal. If $C=\mathbf Q$, use $\mathbf Q^2$ with scalar action, arbitrary lattice identifications and a complex structure on the real plane.

These local lattices are the completions of a single rank-two lattice, by intersection with the rational space and the Chinese remainder theorem after clearing denominators. Quotient the complex line by this lattice to obtain an elliptic curve $E'$. The Tate modules of $E'$ are thus identified with the original ones, and the entries of $B$ act as actual complex endomorphisms since they preserve the lattice everywhere. On the two-torsion transport the ordered frame and on $p$-torsion transport the operator $u$ by these identifications. The graph defines the same principally polarized construction on $(E')^3$: the source polarization $G$ is unchanged and the kernel is maximal isotropic since the same common elliptic basis change on the three inputs scales the pairings by a common unit at each prime.

To check integrality on the quotient $A'$, denote by $P_\ell$ the map on Tate lattices given by the original $\pi$. The source identification induces identifications of the two quotient lattices compatible with $P_\ell$: the enlarged lattices in the rational source space are obtained by adjoining precisely the fractions from the transported graph kernel. The denominators of $P_\ell^{-1}$ and $G^{-1}$ divide $n$, by the complementary isogeny and the binary determinant. At $\ell\ne q$ the matrix $P_\ell G^{-1} B P_\ell^{-1}$ is the exact integral action of the special projector. At $q$ it agrees with the action of $e_A$ on the original torsion at least modulo $q^2$. Indeed the reading of $\pi^\dagger e_A\pi$ is the corresponding product modulo $q^L$ with the actual maps of the graph, and $\pi^\dagger=G\pi^{-1}$ rationally. The correction of $B$ maintains four powers, and the two inverse matrices together cost at most two. This proves integrality also at $q$ and gives the required action at two.

Consequently the rational symmetric idempotent on $A'$ is integral, by preservation of the complex homology lattice at every prime. Its image and complement give a polarized product with elliptic first factor. The induced two-torsion identification preserves the symplectic pairing since the possible common scaling is odd. It agrees with the graph labels: on the intermediate cube the identification commutes with the integral two-gluing matrix, and the final odd isogeny identifies the binary spaces. Thus the image plane is the prescribed one. A mark odd on that plane and even overall vanishes on this product. The characteristic-zero product and free-label calculation of [the ordinary theorem, §§1–2](R2119-unequal-swapped-theta-valuations-on-ordinary-products.md) applies to this complex graph, as in the horizontal product theorem. All its vanishing free marks share a row or share a column. This proves the last assertion.
