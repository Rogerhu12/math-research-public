# R2609 — The exact minimum and the law of the first nonzero single inert trace on the original curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-minimum-and-the-law-of-the-first-nonzero-single-inert-trace-on-the-original-curve.md)。以下保留全部证明正文。

# The exact minimum and the law of the first nonzero single inert trace on the original curve

Take $A:y^2=x^3+225$, $B:y^2=x^3+2025$, $C:y^2=x^3+25$, $K=\mathbf Q(\sqrt{-3})$. For a sufficiently large prime $p$ put
$$
       S_p=\operatorname{Sel}_p(A/\mathbf Q),\qquad s_p=2k=\dim S_p.
$$
Use the actual single inert trace $T_A$ on $A$ from the marked $C$ parametrization and its $X=\sigma-1$ content $\nu_A$, with infinity for torsion, as in [the real norm kernel formula](../notes/2026-12-12-the-exact-index-of-the-original-inert-trace-and-the-whole-primary-of-the-real-norm-kernel.md). Thus the full orbit of order $q+1$ is traced onto the order-$p$ quotient without dividing by the kernel size. We vary the rational prime $q\equiv-1\bmod120p$. The dimension is even by the parity and Cassels–Tate argument of [the optimal split theorem](../notes/2026-12-12-a-rank-zero-converse-produces-single-prime-toric-periods-of-exact-selmer-order-without-a-prior-successful-direction.md).

**Theorem.** At every such $q$ outside fixed exceptions, $\nu_A\ge k-1$. The exact relative natural density of equality is
$$
        (1-p^{-1})(1-p^{-2k})\prod_{i=1}^{k-1}(1-p^{-2i-1}).       \tag{1}
$$
On the equality set the trace is nontorsion, and for the real norm kernel $V$ of the degree-$p$ field,
$$
              \Sha(V/\mathbf Q)[p^\infty]\simeq
                       (\mathbf Z/p)^{s_p-2}.
$$
The original strict hyperplane and the rational line of the primitive trace are a uniformly distributed incident pair
$$
                \ell_q\ \subset\ H_q\ \subset\ S_p,
                   \qquad \dim\ell_q=1,\quad\dim H_q=s_p-1.       \tag{2}
$$
For any finite set of sufficiently large study primes, using a common $q\equiv-1\bmod120\prod p^{b_p}$ with any prescribed $b_p\ge1$, the minimum events are independent with the displayed probabilities. Conditional on all the minima, the flags (2) are independent as well.

If $k<p$, all positive binomial derivatives of the original single orbit below degree $k$ vanish modulo $p$, and the degree-$k$ derivative is nonzero precisely on the equality set. There it represents the line in (2), after taking the rational sign and descending. In particular, even when the single first derivative vanishes everywhere, one degree of the **same one-prime point system** supplies every line of the original residual Selmer group in this range.

## Which primes give the minimum

Write $L$ for the residual finite row of $A$ at $q$ and $b_Q$ for the reduction of $Q=(-9,36)$ on $B$. At a nonzero row put $H_q=\ker L$. Let $\mathcal B_q$ be the first alternating obstruction on $H_q$ of [the strict-hyperplane calculation](../notes/2026-12-10-prescribing-the-entire-first-bockstein-on-the-strict-selmer-hyperplane-of-the-actual-cm-quotient.md). We claim equality in the lower bound is equivalent to
$$
                b_Q\ne0,\qquad L\ne0,\qquad
                   \dim\operatorname{rad}\mathcal B_q=1 .         \tag{3}
$$

Indeed for a nontorsion trace the [two-index formula](../notes/2026-12-12-the-difference-of-two-actual-trace-indices-is-the-real-norm-kernel-length-without-a-companion-row-condition.md) gives
$$
              2\nu_A=j_C+t,\qquad t\ge s_p-2\epsilon_q ,
$$
where $\epsilon_q$ is the rank of $L$, $j_C$ counts both reference contents and $t$ is the full primary length on $V$. We used the equality of the two original contents by the fixed old reflection. The reference term is zero precisely for $b_Q\ne0$. In fact the derivative of the exchanged trace has transported singular value $b_Q$. If this vanishes the derivative is in the original residual group of $C$, which is zero. If it is nonzero it is nonzero in both CM components. The [single derivative calculation](../notes/2026-12-11-exchanging-the-cm-source-and-target-and-comparing-the-two-cyclic-point-indices.md), Sections 3 and 5, identifies these statements with the unit test on the reference trace.

When $L\ne0$ the transverse residual size on $A$ is $s_p-1$. In the one-slot matrix $M$ of the real norm kernel formula the kernel of the linear coefficient modulo $X$ (that is, the matrix $M/X$ reduced modulo $X$) is exactly the liftable space for coefficients modulo $X^2$. This is the radical of $\mathcal B_q$ after scalar extension. To check the identification with the strict-hyperplane calculation, over $K$ its quotient permutation lattice is the primitive cyclotomic lattice. Multiplication by $X$ identifies this with the norm kernel lattice. The compact local condition at $q$ reduces to the inertia line in both steps: the quotient model is the differential $X$ and the transverse vector has second coordinate $(-q-1)/X$ up to a unit, zero modulo $X^2$ for $p\ge5$. Equivalently the lattice local complex is the truncation through degree one since its subcomplex has all local $H^0,H^1$ and no higher cohomology. This gives the finite uniformizer Kummer conditions by the sequence for multiplication by $X^i$ on the compact lattice and its finite local condition. At the other places the usual conditions correspond by the same lattice isomorphism over $K$. The rational uniformizer $[\sqrt{-3}](\sigma-\sigma^{-1})$ is an associate of $X$, and taking the rational classes and projecting to a CM slot gives the comparison by quadratic descent. Thus the lifting images agree, regardless of the chosen pairing coordinate.

The odd alternating matrix has at least one free factor. Radical dimension one means exactly one free factor and all its $s_p-2$ other lengths equal to one. The real norm kernel formula for $b_Q\ne0$ then gives a nontorsion trace and $2\nu_A=s_p-2$. Conversely equality requires $b_Q,L$ nonzero and precisely those lengths. This proves (3) and the bound. Since all torsion factors are killed by $X$, they are killed by $p$, giving the group assertion.

On this locus divide the trace by $X^{k-1}$ in the saturated norm kernel and reduce in the primitive compact module modulo $X$. The line obtained is the radical itself: the rank-one kernel is saturated and its reduction is a nonzero liftable class. This defines $\ell_q$ also for $k\ge p$. If $k<p$, applying the $k$-th binomial derivative before taking the order-$p$ quotient gives modulo $p$ the action
$$
                  (-1)^k\sigma^k X^{p-1-k}T_A .
$$
It detects exactly the minimum, by the lower bound just proved and the norm-zero lattice calculation in the exchanged-source proof. On the minimum it is a unit times $X^{p-2}$ of the divided point, hence represents the indicated class by restriction via the permutation embedding. Multiplication by $\sqrt{-3}$ exchanges the rational signs if necessary. This also proves the lower derivative vanishings.

## Counting the actual obstructions

We give details because existence of a prescribed strict form does not alone give its distribution. Use the cochains of the strict-hyperplane calculation, with
$$
  V_p=A[p],\qquad b(v,w)=e_p([\sqrt{-3}]v,w),\qquad
                  d f_{x,z}=b(x\cup z)\quad(x,z\in S_p)
$$
in $\mu_p\otimes\varepsilon_K$. Choose a common finite set $\Sigma$ containing all cochain ramification, bad and study primes. Form a finite base Galois field $B_0$, abelian over $K$, containing the fixed old and congruence data, all the needed roots of unity, and all the residual division fields of $A,B$. For the old data it suffices to use the fixed cyclotomic and cubic fields. Adjoin the $p$-th roots of generators of all prime ideals of $K$ over $\Sigma$, with conjugates, for each $p$, obtaining $B_1$.

The evaluations on the kernel of this field are jointly onto
$$
           \prod_p\big(\operatorname{Hom}(S_p,V_p)\oplus B[p]\big),
$$
using the cocycle of $Q$ in the last slot. For one $p$ the two simple modules are nonisomorphic and absolutely irreducible, and the scalar $-1$ on both is available over $K$ with trivial determinant modulo $p$. Thus restriction to $B_0$ preserves independence by the scalar argument, and the Kummer radicals do not shrink it since this scalar acts trivially on the radical group at $p$. The other radical groups are of coprime order. Joint surjectivity follows by coprimality, as in [the split counting argument](../notes/2026-12-12-the-joint-prime-distribution-of-the-actual-minimal-toric-orders-on-one-auxiliary-conductor.md). The common scalar at one $p$ follows by principal ideals with generator one at the old conductor and $-1$ at $p$.

Fix a Frobenius in this base field in the specified progression. Its actions on the residual modules are reflections with eigenvalues $1,-1$ because $q$ is inert and $q=-1\bmod p$. Hence the finite positive projections of the evaluations give uniform independent rows $L$ and $b_Q$, simultaneously at the listed primes. For $L\ne0$ conjugate each fiber of all the evaluations to put the negative coordinates of the cocycles equal to zero, using the surjection and invertibility of one minus the reflection on the negative lines. This is a bijection of the corresponding fixed-evaluation fibers, preserving the base data. In particular the strict cocycles now vanish literally on the Frobenius.

In these normalized fibers the obstruction on $H_q$ is a fixed offset plus the unramified primitive array $f_{x,z}(\operatorname{Fr}_q)$ on that hyperplane times a fixed nonzero scalar. Indeed the local term at $q$ is the tame pairing with this array by the strict-hyperplane calculation. Choose the angular logarithm by the residue power symbol in $\mathbf F_{q^2}$, trivial on rational units. With this normalization local reciprocity fixes the scalar up to a common sign: equivalently restrict to $K_q$ and divide the local invariant by two. The square of the reflection evaluates the unramified cocycle in the trivial coefficient $\mu_p\otimes\varepsilon_K$ at twice its Frobenius value. At places over $\Sigma$ the old local character data are fixed by $B_1$: the power symbol of an ideal generator uses the square of the chosen Frobenius in the radical field. As in the split counting argument changing a local representative by $da$ changes the bottom lift by $-a[\sqrt{-3}]x$ and the reciprocity term by the coboundary $d(a\cup f_{x,z})$. Thus the offset is fixed without imposing extra splitting. All remaining local terms vanish by unramifiedness.

For two elements $g_1,g_2$ fixing $B_1$, left multiplication by their commutator preserves the fixed evaluations and adds
$$
         -b(x(g_1),z(g_2))+b(x(g_2),z(g_1))
$$
to the primitive array. The joint surjection and perfection of $b$ let us add each elementary alternating matrix independently on each strict hyperplane by such bijections. Thus the obstruction is uniform alternating on that hyperplane, independently at different $p$. These computations count elements in one common finite Galois quotient. The rows up to scale, ranks and radical lines are conjugacy invariant, so Chebotarev gives the stated relative densities.

An alternating form on a space of dimension $2k-1$ has one-dimensional radical with probability $\prod_{i=1}^{k-1}(1-p^{-2i-1})$. Indeed choose the radical line in $(p^{2k-1}-1)/(p-1)$ ways and count the nonsingular alternating forms on the quotient by the symplectic group formula. The radical is uniform among lines, and the kernel of a uniform nonzero row is a uniform hyperplane. Multiplying by the two nonzero-row probabilities proves (1) and (2). No uniformity of the Chebotarev error as $p$ varies is claimed. The main remaining issue is to force $k=1$ or otherwise exclude an extra divisible primary for infinitely many distinct $p$.
