# R1665 — The first mixed vector as a Cassels–Tate dual

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-actual-first-mixed-vector-is-the-cassels-tate-dual-of-a-prescribed-local-row.md)。以下保留全部证明正文。

# The actual first mixed vector is the Cassels–Tate dual of a prescribed local row

**Proved.** Use the [exact first mixed coefficient](../notes/2026-12-10-the-exact-first-integral-mixed-coefficient-detected-from-a-single-trace-kernel.md) with the [single trace-kernel theorem](../notes/2026-12-10-the-full-finite-group-of-the-single-trace-kernel-at-order-two-and-the-vanishing-test-for-its-asymmetric-cubic.md). Write $H=H_i/F$, $F=\mathbf Q(\sqrt{-11})$, $w=\sigma_i-\sigma_i^{-1}$, $C=\Sha(H/F)[p^\infty]$, $e\ge2$ for its largest cyclotomic length, $b\le p-3$ for the even order of the true trace and $x=x_i$ for the residual class of its primitive point. Let $S_e$ be the image of the $w^e$-Selmer group in the residual $S^i$. Then
$$
             V_e=S_e/\mathbf F_p x\simeq w^{e-1}C
$$
has a perfect alternating form $B_e$. Its dimension is the number of elementary divisors of length **exactly** $e$.

At any eligible new prime $j$ of the exact coefficient theorem, write $L=L_j$ with $L(x)\ne0$, and let $Y_j$ be the finite second coordinate of the single-prime two-step lift on $\ker L\cap S^i$. There is a canonical identification $V_e\simeq S_e\cap\ker L$ by subtracting a multiple of $x$. Put
$$
      D=b+1-e,\quad
      P_j=(p/w_j)U_{ij},\qquad Q_j=P_j/w^D .
$$
The point $Q_j$ is integral by the exact coefficient lower bound. Its $w$-Kummer class descends to $\eta_j\in S_e\cap\ker L$, allowing zero. Then, for some nonzero scalar depending on local coordinates but not on $t$,
$$
       \boxed{\quad B_e(\bar\eta_j,\bar t)=c_j\,Y_j(t)
                      \quad(t\in S_e\cap\ker L).\quad}                \tag{1}
$$

In particular $\operatorname{ord}_w P_j=D$ **if and only if** the functional on the right is nonzero. With a fixed eligible row $L$ one can realize every line of $S_e\cap\ker L$ as the actual leading line on infinitely many $j$. One can make the coefficient zero as well.

## The form on the longest factors

The isomorphism on $p$-parts $\psi:H^\vee\to H$ induced by $w$ is skew-dual by the permutation pairing: the adjoint interchanges $\sigma_i$ and $\sigma_i^{-1}$. Hence
$$
                      B(P,Q)=\langle P,\psi^{-1}Q\rangle_{\rm CT}
$$
is symmetric and perfect on $C$, with $w$ adjoint to $-w$. This uses the duality between the trace kernel and the quotient by the diagonal and the usual antisymmetry with dual arguments. The residual Kummer sequence identifies $V_e$ with $w^{e-1}C$: the kernel from points is the line $x$ which lifts to all orders. Put
$$
                 B_e(w^{e-1}P,w^{e-1}Q)=B(w^{e-1}P,Q),
$$
identifying values killed by $p$ with $\mathbf F_p$. This is well-defined by adjointness, perfect by perfection of $B$, and alternating since $e-1$ is odd. Here $w^{e-1}C$ is killed by $p$ since $w$ kills it. No choice of elementary-divisor decomposition is needed.

## A lift one level longer than the test

Use the corrected descent of $Q_j$ at level $e+1$, with generator value
$$
           (1+\sigma_j^{-1})^{-1}\,pU_{ij}/w^{D+e+1}
            =(1+\sigma_j^{-1})^{-1}\,pU_{ij}/w^{b+2}.
$$
It is integral since $b+2\le p-1$. Multiplication by $w^{e+1}$ gives the coboundary of $Q_j$ and the correcting norm vanishes. This gives a global class $Z$ in $H^1(F,H[w^{e+1}])$, finite outside $j$ as in the exact coefficient calculation.

The projection $w^e Z$ is the residual class of $Q_j$, by restriction to the new field and injectivity of residual restriction. It is the class $\eta_j$ of the exact coefficient theorem when $Q_j$ is primitive, and is zero otherwise. In both cases it belongs to $S_e\cap\ker L$. At $j$ the full correction is transverse since $Q_j$ is locally $w^{e+1}$-divisible in the ramified field, using $D+e+1\le p-1$ on the split sum-zero reduction. Its singular value $s$ satisfies
$$
                      w^2s=0,\qquad ws\ne0
$$
in the sense that $ws$ is in the positive elliptic line. Indeed by [the strict descent calculation](../notes/2026-12-10-strict-decrease-in-the-order-on-many-mixed-conductors-from-a-higher-elementary-divisor-of-the-single-trace-kernel.md) the value is $-g_j\operatorname{Fr}_{\ell_j}\operatorname{red}_j(pR_i/w^{b+2})/2$ with the skew normalization, and $ws$ is a fixed nonzero multiple of the evaluation of $x$.

Take $t\in S_e\cap\ker L$ and a finite $e$-level lift $\widetilde t$ of the corresponding sign. Compute the Selmer pairing for
$$
 0\to H[w^e]\to H[w^{e+1}]\xrightarrow{w^e}H[w]\to0
$$
against the dual class corresponding to $\widetilde t$ by $\psi$. This is exactly $B_e(\bar\eta_j,\bar t)$ up to the fixed sign convention: the first image in $C$ is $\bar\eta_j$ and the second maps to a $w^{e-1}$-preimage of $\bar t$. The cohomological formula uses the differences of the global lift $Z$ and the local finite lifts, paired by the $w^e$ isogeny pairing; see A. Morgan and A. Smith, [*The Cassels–Tate pairing for finite Galois modules*](https://arxiv.org/abs/2103.08530), 2021 preprint, for the finite-module pairing and its compatibility with the abelian-variety pairing.

Away from $j$ take $Z$ itself as finite lift. At $j$ take zero because the residual class is locally zero. The representation there is constant through level $e+1\le p-1$ (the old field splits and $E[p]$ is constant). Thus the local difference has a unique class in the bottom $H[w^e]$, with singular value $s$. The finite test lift has Frobenius value $\bar w v$ with $\bar w=-w$ since $L(t)=0$; the top elliptic coordinate of $v$ in the opposite line is precisely $Y_j(t)$ up to a fixed nonzero scalar. This uses the second step only, where lifts of the given sign differ by a negative switched class and so are unique. Move $\bar w$ across the isogeny pairing. The residual pairing of $ws$ with the top of $v$ is a nonzero multiple of the elliptic Weil pairing by the perfect bottom-to-quotient pairing and absolute irreducibility. The two opposite lines pair perfectly. All normalization factors are independent of $t$. This proves (1) also when $Q_j$ is not primitive.

Finally the commutator prescription of [the absolute row construction](../notes/2026-12-10-prescribing-the-absolute-and-relative-first-bocksteins-on-the-mixed-heegner-conductors.md) allows any functional $Y_j$ on this kernel with $L$ fixed. Explicitly one input has old character value one and all residual evaluations zero; the other has arbitrary translations on a basis of the kernel. Their commutator changes just the prescribed second values after projection onto the opposite elliptic line. As in the flag proof the old unramified study place is harmless. Nondegeneracy of $B_e$ gives the desired line or zero. This controls the actual coefficient in its full longest-factor space, not only the minimal integer order.
