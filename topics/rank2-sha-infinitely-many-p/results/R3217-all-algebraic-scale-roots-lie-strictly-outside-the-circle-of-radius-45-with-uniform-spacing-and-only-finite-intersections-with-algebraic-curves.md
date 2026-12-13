# R3217 — All algebraic scale roots lie strictly outside the circle of radius 45, with uniform spacing and only finite intersections with algebraic curves

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-all-algebraic-scale-roots-lie-strictly-outside-the-circle-of-radius-45-with-uniform-spacing-and-only-finite-intersections-with-algebraic-curves.md)。以下保留全部证明正文。

# All algebraic scale roots lie strictly outside the circle of radius 45, with uniform spacing and only finite intersections with algebraic curves

Use the genuine scale polynomials $W_k(n)$ and the analytic branch $N(s)$ of the [ordinary zero-curve theorem](../notes/2026-12-13-the-actual-zero-curve-through-the-unmodified-ordinary-source-is-transcendental-and-meets-each-algebraic-curve-on-a-zero-density-set-of-integral-weights.md). Thus $G$ is the original conductor-$90$ source, $B=G/t$, $A:y^2=x^3+225$ with $t=-x/y$, and the marked generator $\pi$ has norm $p$. We work at every sufficiently large ordinary $p$ and **every** positive integer $k$ divisible by $p-1$. Let
$$
              \nu=\operatorname{ord}_{Q} B
                 \quad (Q\in A[2]\setminus\{O\}).
$$
This is fixed and independent of $Q$ by the six-unit action. It is at least three: $G$ vanishes at $Q$ and is even around $Q$, while $t$ has a simple pole there.

In either complex embedding $W_k$ has degree $k$ and $k$ simple roots. For each root $\alpha$,
$$
               k\log(|\alpha|/45)=\frac{\nu}{2}\log p+O(1),           \tag{1}
$$
with an absolute bound for the error depending only on the fixed curve and source. In particular **every conjugate** of every root has absolute value strictly greater than $45$. Consecutive arguments in circular order are spaced by $2\pi_{\mathbf R}/k+O(k^{-2})$, writing $\pi_{\mathbf R}$ for the real circular constant. These conclusions concern all roots, including those outside the disk of definition of the local implicit branch.

The zero-density conclusion of the earlier theorem improves to **finiteness**. For every nonzero $P\in\mathbf C_p[S,X]$ and any sufficiently deep progression of weights as in that theorem,
$$
               P(k,N(k))=0
$$
at only finitely many positive weights in the progression.

## Uniform separation of the poles and the two residues

Recall the complex lattice $\Omega\mathcal O_K$, $z_0=\Omega/(90\pi)$ and $w_0=\Omega/(2\pi)=45 z_0$. The labels $T_B,T_t$ in the earlier theorem satisfy
$$
           T_B=P_0-z_0,\qquad T_t=Q_0-w_0
$$
on the complex torus, where $P_0$ ranges over primitive old poles of $B$ and $Q_0$ over the three nonzero two-torsion points. These labels are nonzero and $c_{T_B}=c_{T_t}=-1/p$. The two residues in that theorem therefore have the form
$$
 \begin{split}
   L(n)&=\frac{6\,\operatorname{res}_{P_0}B}{p z_0}\,
                                     t(P_0+(n-1)z_0),\\
   R(n)&=\frac{6\,\operatorname{res}_{Q_0}t}{p w_0}\,
                                     B(Q_0+(1/n-1)w_0).
 \end{split}                                                          \tag{2}
$$
Residues use the invariant additive variable. In particular $L$ is holomorphic, nowhere zero and of size $\asymp p^{-1/2}$ throughout $|n|\le55$, since $t(P_0)$ is finite nonzero. On $|n|\ge35$, including infinity, $R$ is holomorphic and nowhere zero, of size $\asymp p^{-(1+\nu)/2}$. In fact the factor after division by $(1/n-1)^\nu w_0^\nu$ tends uniformly to a nonzero local coefficient at $Q_0$. On $35\le |n|\le55$ the logarithmic derivatives of $L$ and $R$ are uniformly bounded, and $-L/R$ has winding number zero along the core circle, by the inside and outside nonvanishing statements.

Set $J_k(n)=z_0^k W_k(n)$. On $40\le |n|\le50$ we have
$$
                  J_k(n)= L(n)+(n/45)^k R(n)+E_k(n),
                    \qquad |E_k|\ll p (4/5)^k.                        \tag{3}
$$
For the contour use $|z|=(5/4)|z_0|$, which encloses both groups of first poles and no second ones. Indeed $50(5/4)<45\sqrt3$ and $40(5/4)>45$. Each translated argument on the contour stays at least a constant times $p^{-1/2}$ from every pole by the same radial gaps. Since the functions have only simple poles, each has magnitude $O(\sqrt p)$ there, and $\sum_T|c_T|<2$. This proves (3), also at coincidences by continuation from generic $n$. The estimate holds on a slightly wider annulus, so it holds for the first derivative of $E_k$ on the displayed annulus by Cauchy's formula. The difference defining $E_k$ is holomorphic there.

On $|n|=50$, $(n/45)^kR(n)$ dominates the other terms since $k\ge p-1$. Its winding number is $k$ by (2). On $|n|=40$, $L$ dominates and has winding number zero. As $J_k$ is a polynomial of degree at most $k$, it has degree $k$ and all roots lie in this annulus. At a root
$$
              (n/45)^k=Q_k(n),\qquad Q_k(n)=-(L(n)+E_k(n))/R(n).
$$
The uniform sizes in (2) prove (1). To see the conjugate assertion, the algebraic coefficients of (3)'s original $W_k$ are defined over $K$ since the full connected kernel is summed and both rational functions are defined over $K$. Under the conjugate embedding $G$ changes by a scalar and the other kernel is used, with exactly the same estimates.

## Spacing

The function $Q_k$ has winding number zero on the annulus and a holomorphic logarithm $H_k$ there with uniformly bounded derivative. One may choose the imaginary part at $45$ between $-\pi_{\mathbf R}$ and $\pi_{\mathbf R}$, giving $H_k=(\nu/2)\log p+O(1)$ throughout the annulus by integration along bounded paths. For every $k$th root of unity $\epsilon$ consider
$$
                   n\longmapsto 45\epsilon\exp(H_k(n)/k).
$$
For $p$ sufficiently large this maps the closed disk of radius two around $45\epsilon$ into itself with derivative $O(1/k)$. It has a unique fixed point there. Distinct $\epsilon$ give distinct fixed points, since the value of $\epsilon$ is recovered from that point. This gives all $k$ roots, hence simplicity. For consecutive $\epsilon$, their points have distance $O(1/k)$ by subtracting the fixed point equations and absorbing the Lipschitz error. The difference in the logarithmic corrections $H_k(n)/k$ is therefore $O(k^{-2})$. This proves the stated spacing in circular order.

## Finiteness by the product with the conjugate branch

As in the earlier descent argument, an infinite subset on an algebraic curve would give infinitely many solutions on one complex algebraic Puiseux branch $n(k)$ near positive infinity. A constant branch contributes only finitely many solutions by nonconstancy and analytic uniqueness of the original $p$-adic germ. For a nonconstant branch, (1) forces $|n(\infty)|=45$. Let $n^*(k)$ be the algebraic germ obtained by conjugating its Puiseux coefficients, so that $n^*(k)=\overline{n(k)}$ for real positive $k$. Put
$$
        A_0(k)=n(k)n^*(k)/45^2,\qquad Q=-L/R,\qquad
        Z(k)=Q(n(k))\, Q^*(n^*(k)),
$$
where $Q^*(x)=\overline{Q(\bar x)}$. From (3), along the unbounded set of solutions,
$$
              k\log A_0(k)=\log Z(k)+O_p((4/5)^k).                    \tag{4}
$$
Use the logarithms real on the positive ray. Both sides before the error are convergent Puiseux germs with at most a finite principal part, because $A_0(\infty)=1$ and $Z(\infty)$ is finite and strictly positive. An exponentially small difference along any unbounded positive sequence forces identity. Moreover $Z(\infty)\asymp p^\nu>1$ for the sufficiently large primes under consideration. Thus $A_0$ cannot be constant.

Pass to the compact connected algebraic curve of the simultaneous algebraic germs $k,n,n^*$, using its smooth normalization. The function $A_0$ has a zero somewhere on this curve since it is nonconstant. On the complement of the finitely many zeros and poles of $n,n^*$ and the poles of $k$, the right side of
$$
                        \exp(k\log A_0)=Z
$$
is a single-valued meromorphic function, by (2). Continue the identity from the germ around a small loop about a zero of $A_0$, connected to a regular base point by a path. Isolated poles of the meromorphic functions on the punctured domain can be avoided even if they accumulate at the puncture. A zero of order $a>0$ changes the logarithm by $2\pi_{\mathbf R}i a$. Hence $\exp(2\pi_{\mathbf R}i a k)=1$ as a germ, impossible for the nonconstant coordinate $k$. This proves finiteness without a restriction on gaps between the weights.

The uniform archimedean localization controls every algebraic conjugate but does not yet bound the marked contact with $1$ at the study prime. That contact is the remaining arithmetic question.
