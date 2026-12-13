# R2965 — An exact linking test for extra localized torsion and a bound from the conjugates of a single prime generator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-an-exact-linking-test-for-extra-localized-torsion-and-a-bound-from-the-conjugates-of-a-single-prime-generator.md)。以下保留全部证明正文。

# An exact linking test for extra localized torsion and a bound from the conjugates of a single prime generator

Use the [two-branch theorem](../notes/2026-12-13-the-entire-localized-weight-one-torsion-at-one-auxiliary-prime-has-two-equal-branches-with-a-perfect-cross-pairing.md) and the [normalized sections](../notes/2026-12-13-a-non-dihedral-torsion-companion-with-prescribed-inert-coefficients-and-the-original-half-length-in-one-fixed-mixed-kernel.md) at $q$. Thus $q$ splits completely in $H=\mathbf Q(\sqrt{-3},\sqrt[3]3)$, $b=v_p(q-1)>0$, $C=R_0 x\oplus R_0 u$ is the entire localized integral torsion group, $IC=zC$ and $R_0/zR_0=O/p^b$. Let $\delta D,\delta Y\in C$ be the connecting classes of the two actual weight-one sections at precision $b$, using the non-Eisenstein identification of the cuspidal and holomorphic cohomology. Write $[\ ,\ ]$ for the perfect alternating linking pairing. Set
$$
             d=\nu_b\big(p^b[\delta D,\delta Y]\big).
$$
Here $p^b$ means the identification of $p^{-b}O/O$ with $O/p^b$, and $\nu_b$ is truncated valuation.

Then
$$
                IC/I^2 C=(O/p^d)^2,\qquad
       C=(O/p^b)^2\quad\Longleftrightarrow\quad d=0.                    \tag{1}
$$
In the minimal case **every** localized weight-one cusp section at every depth is a sum of the two old forms and the inclusions or reductions of $D,Y$. There are no Hecke-kernel constraints in this conclusion.

Here is an arithmetic upper bound for $d$. Fix a mark $Q$ above $q$ in $H$ and the inertia log $\ell_Q$ modulo $p^b$ with a chosen generator having log one. Use local reciprocity conventions throughout. Write $G=\operatorname{Gal}(H/\mathbf Q)$, $h_H$ for the class number and $(\pi_Q)=Q^{h_H}$. In the adjoint of the standard Artin representation take a primitive sign vector $S$ and a primitive standard vector $V$ in the unit kernel of the companion formula. They are traceless invertible matrices over $O/p^b$ and anticommute. After at most an unramified quadratic extension choose $t$ with $t^2=-S^2/V^2$, the ratio of the scalar squares, and set $N=S+tV$. Thus $N^2=0$. Define
$$
       B_Q=-h_H^{-1}\sum_{\substack{h\in G\\ h\ne1}}
                    \ell_Q(h^{-1}\pi_Q)\ hN ,
       \qquad c_Q=\operatorname{tr}(B_Q N),                             \tag{2}
$$
where $hN$ is the conjugation action. Then
$$
                              d\le \nu_b(c_Q).                           \tag{3}
$$
The scalar is independent of the generator up to the harmless choices of scaling; either choice of the square root gives the same trace. In particular a unit in (2) suffices for the minimal case. If $B_Q N$ is nonzero modulo $p$, then $R_0$ is a cyclic $O$-module, say $O/p^L$, and
$$
                         d=\min(b,L-b).                                 \tag{4}
$$
In this case $\nu_b(c_Q)<b$ implies $L\le b+\nu_b(c_Q)$. All these tests refer to the modular torsion. They are distinct from a test of the order of the original Tate–Shafarevich group.

## Linking on the first two layers

By (4) of the two-branch theorem and the normalized Hecke readings, $D,Y$ pair on $C/IC$ with $x,u$ by the identity matrix. More explicitly the pairing with $hP_1$ is $a_1(hD)$ or $a_1(hY)$; the first-order eigenform rule kills $I^2$. By the definition of linking this gives a dual basis (up to an overall convention sign) of the annihilator of $zC$ under linking. That annihilator is $C[z]$ by self-adjointness. It is free of rank two over $O/p^b$. Its internal pairing has radical $C[z]\cap zC$, of length $2d$ by the alternating matrix. Multiplication by $z$ on the finite module $zC$ has kernel this intersection and cokernel $zC/z^2C$, so the latter has length $2d$. Each of its two equal components is a cyclic quotient of $R_0/zR_0$, proving (1) by Nakayama. In the minimal case the two normalized sections span the whole torsion dual at depth $b$, hence also at smaller and larger depths with the indicated reduction or inclusion. The old sections give the other two free coordinates by the old coefficient pairing.

## The actual branch at Frobenius

Use one factor $O\oplus R_0 e$ in the two-branch theorem, $e^2=ze$. In its representation write
$$
                   \rho(\tau)=1+eN',\qquad \rho(\Phi)=1+eB'
$$
for the chosen tame generator and an arithmetic Frobenius at $Q$, with matrices over $R_0$. This is possible because the old representation is trivial locally there. We have $\operatorname{tr}N'=0$ by the inertia trace. We explain why we can and do take $N'\bmod z$ equal to $N$ up to a unit.

In the two-branch proof use the actual expression of the inertia difference as $xN_1+uN_2$ and define $h$ by solving the even projection of its half-trace square for $u^2=x^2 h$. Modulo the augmentation and $p^b$, $N_1,N_2$ are the inertia matrices of the pure first-order directions since $I/I^2=(O/p^b)^2$. They are respectively generators of the sign line and the standard unit kernel by the normalized two first-order eigenforms. The even projection gives
$$
                       h(0)=-\operatorname{tr}(N_1(0)^2)/
                                     \operatorname{tr}(N_2(0)^2)
                                      \pmod {p^b}.
$$
Indeed the contribution of the odd mixed coefficient after extracting $u$ is multiplied by $x$. Thus, with this choice of branch coordinates, the inertia matrix modulo $z$ is the first vector plus or minus $\sqrt{h(0)}$ times the second. It is an isotropic vector as claimed. This choice matters: cancelling a possible zero divisor from $z(N')^2=0$ would not justify the assertion.

Modulo $z$, the first-order representation on $G_H$ is additive. Evaluating its global reciprocity sum on $\pi_Q$ computes $B'\bmod z$ up to a multiple of $N'\bmod z$. Indeed at the marked place we have the Frobenius term $h_H$ times that matrix plus an inertia contribution on the marked line, while every other place over $q$ contributes the corresponding term of (2) in the same scale. No places away from $q$ contribute since over $H$ the first-order map is unramified there and the generator has valuation zero. A simultaneous reciprocal convention can change the overall sign of the log formula, without changing the tests. The marked inertia ambiguity vanishes on multiplication by $N$ since $N^2=0$. Changing $\pi_Q$ by a unit contributes only this ambiguity by the global unit relation. Also the two irreducible directions are orthogonal for the matrix trace under every conjugation, so the trace in (2) is unchanged by $t\mapsto-t$. Conjugation by the diagonal sign matrix fixes the sign direction and negates the standard one, and commutes with the adjoint action, so nonvanishing of $B_QN$ is likewise independent of this sign.

Finally use the high-weight special-or-old local relation established in [the full old multiplicity proof](../notes/2026-12-13-one-fixed-good-hecke-kernel-on-the-whole-localized-artin-space-and-its-exact-integral-defect-over-the-two-old-copies.md), before imposing any good kernel. In the full algebra the image of inertia minus one has entries in $I$, on which $U_q$ acts by $1/\sqrt q$. Hence at the chosen branch
$$
                         z B' N'=(q^{\pm1/2}-1)N'.                      \tag{5}
$$
This is equality of the coefficients of $e$, requiring no cancellation of $z$. Taking traces gives $z\operatorname{tr}(B'N')=0$. The annihilator of $z$ maps modulo $z$ into the annihilator of $zR_0/z^2R_0\simeq O/p^d$, so the trace reduction is divisible by $p^d$. By reciprocity it is a unit times $c_Q$. This proves (3).

If $B_QN$ is nonzero modulo $p$, then $B'N'$ has a unit entry. Equation (5) implies $z\in p^bR_0$. Conversely $p^b\in zR_0$ since $R_0/zR_0=O/p^b$. Thus $R_0/pR_0$ is generated by one over the residue field, and Nakayama gives $R_0=O/p^L$ as an algebra. Now $zR_0=p^bR_0$ gives (4). A unit in (2) forces the minimal modular length, but no distribution assertion on this conjugate-prime expression or nonvanishing of the specified horizontal CM reading follows just from the local identity.
