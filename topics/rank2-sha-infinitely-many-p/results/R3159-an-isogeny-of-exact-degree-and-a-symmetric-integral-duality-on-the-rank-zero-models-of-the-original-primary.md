# R3159 — An isogeny of exact degree and a symmetric integral duality on the rank-zero models of the original primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-an-isogeny-of-exact-degree-and-a-symmetric-integral-duality-on-the-rank-zero-models-of-the-original-primary.md)。以下保留全部证明正文。

# An isogeny of exact degree and a symmetric integral duality on the rank-zero models of the original primary

Use the rational rank-zero variety $B=B_{a,m}$, the deck operator $U$ over $K=\mathbf Q(\sqrt{-3})$, and the lattice $R=\mathbf Z[U]/(f)$ from [the rational isogeny realization](../notes/2026-12-13-one-rational-isogeny-on-a-rank-zero-abelian-variety-realizes-every-original-finite-selmer-group-inside-usual-sha.md). Put $\eta=\zeta_3\in\mathcal O_K$. There is a rational self-isogeny
$$
      \Delta_0=\eta(1-U)+\bar\eta(1-U^{-1}),\qquad
      \deg\Delta_0=p^{2m},\qquad B[\Delta_0]\simeq A[p^m] .              \tag{1}
$$
There is also an integral symmetric isomorphism $B\simeq B^\vee$ over $\mathbf Q$. On the full finite usual Sha it gives a perfect alternating pairing at every odd prime. At the study prime the pairing makes the cyclic operator on the selected CM slot self-adjoint. Consequently $X/p^mX$ for the original anticyclotomic Selmer dual carries a perfect alternating group pairing with self-adjoint $\tau$ at every $m$. Both $X/pX$ over $\mathbf F_p$ and $X\otimes\mathbf Q_p$ have paired identical cyclic elementary divisors as modules for $\tau$.

## Two integral units from the old cubic multiplication

Write $q=p^a$, $N=p^{a+m}$, so $f(U)=\sum_{i=0}^{p^m-1}U^{iq}$. Because $p\equiv1\bmod3$, $f(\eta)=f(\bar\eta)=1$. Thus $U-\eta$ and $U-\bar\eta$ are units in $\mathcal O_K[U]/(f)$. Both the inversion of $U$ and the squaring of $U$ are automorphisms of $R$; for squaring use $2$ prime to $N$ and preservation of all the exact-order orbits defining $f$. Complex conjugation exchanges the two summands of $\Delta_0$. Moreover
$$
       \Delta_0=(1-U)(\eta-\bar\eta U^{-1}),
$$
whose second factor is a unit by the evaluation of $f$. It follows that the geometric kernel is exactly that of $1-U$ at all primes. The integral lattice cokernel of $1-U$ is $\mathbf Z/p^m$, with a single nontrivial elementary divisor. On the elliptic tensor this gives order $p^{2m}$. The explicit Galois-equivariant kernel isomorphism in the rational isogeny realization therefore proves (1) integrally. Its usual isogeny Selmer group is exactly the original $p^m$-Selmer group.

To construct the duality, use the principal product polarization on $P=\operatorname{Res}_{L_{a+m}/\mathbf Q}A$. The dual of the quotient by the lower diagonal subvariety is the kernel of the corresponding trace. On the geometric multiplicity lattice this kernel is the ideal $(U^q-1)$ in $\mathbf Z[U]/(U^N-1)$; the kernel is connected because trace on the permutation lattice surjects. Choose $s$ with $2s\equiv q\bmod N$ and put
$$
           L=U^s-U^{-s},\qquad V=\eta U-\bar\eta U^{-1}.
$$
Multiplication by $L$ identifies the quotient lattice $R$ integrally with the trace-kernel lattice: it is $U^{-s}(U^q-1)$, whose annihilator in the full group ring is $(f)$. The element $V$ acts as a unit on $R\otimes\mathcal O_K$ since it is an invertible monomial times $U^2-\bar\eta/\eta$. Therefore
$$
                            \nu=LV:B\longrightarrow B^\vee              \tag{2}
$$
is an isomorphism over the splitting field. The two factors are both negated under conjugation of the CM field together with $U\mapsto U^{-1}$. The map thus descends to $\mathbf Q$. In the product polarization the adjoints of $L$ and $V$ are also their negatives; they commute. The endomorphism of $P$ inducing (2) is self-adjoint, which makes the induced map to the dual quotient symmetric. This construction asserts symmetry of the integral isomorphism. No positivity of its archimedean signatures is required.

## The finite groups with the cyclic action

Apply the Cassels–Tate pairing between $B$ and $B^\vee$, using (2) on the second entry. Its pairing on the finite usual group is perfect. Symmetry of $\nu$ gives skew-symmetry of the induced pairing, hence alternation on its odd-primary part. One may also apply the Poincaré bundle to $2\nu$; multiplication by two is invertible on that part. The adjoint involution on $\mathcal O_K[R]$ is complex conjugation together with $U\mapsto U^{-1}$. Since $\nu$ commutes with that ring, every element fixed by this involution is self-adjoint for the pairing whenever acting on the rational motive. All such fixed elements descend over $\mathbf Q$. At the split prime the invariant order tensored with $\mathbf Z_p$ maps isomorphically to $R\otimes\mathbf Z_p$ under projection to one CM component: for any $r(U)$ its pair of components is $(r(U),r(U^{-1}))$. In particular the action of $U$ on the selected CM component is represented by an integral $p$-adic rational self-adjoint endomorphism. This also applies after taking Pontryagin duals; the inverse of $U$ is self-adjoint along with $U$.

For each $m$, choose the lower level $a$ in the integral range of the previous theorem. Its full usual primary is dual to $X/p^mX$ with the cyclic action. Transporting the pairing gives the asserted perfect balanced pairing on this finite module. One can extract a unimodular pairing on the free lattice $X_0=X/X[p^\infty]$ without assuming coherence of the pairings from different varieties. If $p^b$ kills the torsion subgroup of $X$, use a pairing from thickness $m>k+b$, valued in $\mathbf Z/p^m$ after identifying the standard $p^m$-torsion of $\mathbf Q_p/\mathbf Z_p$ with that ring. Reducing its values modulo $p^k$ kills all pairings against elements of $X[p^\infty]$. It gives an alternating balanced pairing on $X_0/p^k$. Its reduction modulo $p$ is nonsingular: any primitive vector of the free quotient lifts to an element of order $p^m$ at thickness $m$, whose pairing has an entry of order $p^m$ by perfectness. Thus the pairing modulo $p^k$ is unimodular. At each $k$ the possible pairings form a nonempty finite set; by compactness there is a compatible choice at all $k$. This gives a unimodular alternating pairing on $X_0$ with self-adjoint $\tau$.

Finally a vector space over a field of odd characteristic or characteristic zero with perfect alternating form and self-adjoint operator $u$ has paired identical cyclic factors over the polynomial ring. Indeed different irreducible primary pieces are orthogonal by Bézout. In one such piece choose a cyclic vector $v$ of maximal annihilator length $g^t$ and write $D=k[U]/(g^t)$. A cyclic submodule is isotropic by self-adjointness and alternation. Perfectness induces a surjection of the ambient piece onto the linear dual of $Dv$, which is free rank one over $D$ by the top-coefficient pairing. Lift one generator to $w$. Then $Dw$ is a second isotropic free rank-one summand pairing perfectly with $Dv$. Their sum splits off its orthogonal complement; induction proves the claim. Apply this first to the actual $X/pX$ and then to $X_0\otimes\mathbf Q_p$. The characteristic square of the original Katz spectrum is thereby refined at the level of the rational cyclic factors and of the residual Jordan blocks. The number of paired factors at the original augmentation is still an arithmetic quantity.
