# A first-layer residue interpolant for the original critical value with uniformly spaced poles and polynomial complex growth

Take $A:y^2=x^3+225$, $U=(0,15)$, $t=-x/y$, $K_0=1/t$, and the original conductor-ninety rational function $G$. Choose $p=\pi\bar\pi$ ordinary, $\pi$ connected and $[\pi]U=U$. Take the global function $H(Z)=\sum_{j=1}^{p-1}G([k_j]Z)$ of the [first-layer four-digit test](2026-12-13-the-entire-original-ordinary-four-digit-test-from-three-fixed-order-jets-on-the-first-layer-with-exponential-house-and-a-fixed-global-denominator.md), where $k_j$ are positive representatives at most $p^4$ of the Teichmüller lifts modulo $p^4$. Put $A_\pi(Z)=t([\pi]Z)$, and use $dW$ for the invariant differential in the residue variable. Define the rational function
$$
 C_\pi(Z)=\sum_{T\in A[\pi]}\operatorname{Res}_{W=T}
  H(W)\frac{A_\pi(Z)^4}{A_\pi(W)^4}K_0(Z-W)\,dW.                    \tag{1}
$$
Its only possible poles lie on $[\pi]^{-1}(A[2]\setminus\{O\})$, with order at most four; the three pole fibers are uniform translates of the first kernel. On the marked formal disk,
$$
                C_\pi-H\in A_\pi^4\,\mathcal O_\pi[[t]].               \tag{2}
$$
In particular $C_\pi$ is integral on that disk. It has the same actual critical digit through $\pi^4$ as the first-layer interpolant. More explicitly, with $m=(p-1)/6$ and $X=d/(x^3-8\cdot225)$, $d=12\sqrt{-3}\cdot225$,
$$
              d^m[X^m]C_\pi\equiv(p-1)\partial^{p-1}G(O)/(p-1)!
                          \pmod{\pi^4}.                                \tag{3}
$$

The global meromorphic function itself has polynomial archimedean growth off its actual moving poles. For any fixed $\delta>0$, on the part of the complex torus whose image by $[\pi]$ is at distance at least $\delta$ from $A[2]\setminus\{O\}$, one has $|C_\pi|\le p^{C_A}O_{A,\delta}(1)$, with a fixed exponent. Consequently the value at any fixed old torsion point of order prime to $2p$ has height $O_A(\log p)$ (constants may depend on that point). Formula (3) concerns the indicated Taylor coefficient; a bounded meromorphic value away from the poles is a different functional.

## The rational expression and the local error

In the flat coordinate $v=W-T$ near a kernel point, $t([\pi]W)=\pi v+O(v^7)$, by the six-unit symmetry and the normalization of $t$. Consequently (1) is exactly
$$
 C_\pi(Z)=\frac{t([\pi]Z)^4}{\pi^4}
       \sum_{T\in A[\pi]}\sum_{r+s=3}
        \frac{(-1)^s}{r!s!}\,\partial^rH(T)\,\partial^s K_0(Z-T).       \tag{4}
$$
The summands with $r=0$ vanish by the exact distribution of $G$ at $O$, and the terms at $T=O$ vanish by the order-six zero. Thus the inputs have orders at most three and involve only the actual first-layer labels. The only poles of $K_0$ are the simple poles at $O,U,-U$. At their translates by $T$ the factor $t([\pi]Z)^4$ has a zero of order four, canceling all of them. The remaining possible poles are exactly as stated. Galois permutes the terms, and under a six-unit the weights of the terms in (4) cancel, since $r+s=3$. Thus $C_\pi$ belongs to $K(X)$.

For a formal proof of integrality and the error, write $s=t(Z),w=t(W)$. The group law gives
$$
       K_0(Z-W)dW=\frac{\xi(s,w)}{s-w}\,dw,\qquad
       \xi\in\mathcal O_\pi[[s,w]],\quad \xi(s,s)=1.
$$
Indeed the linear term of $t(Z-W)$ at $W=Z$ in the flat coordinate is $-(W-Z)$, and its formal quotient by $s-w$ is an integral unit. Factor $A_\pi(w)=M(w)e(w)$ into its monic distinguished degree-$p$ kernel polynomial and a formal unit by Weierstrass preparation. Divide $H(w)\xi(s,w)/e(w)^4$ by $M(w)^4$ in the variable $w$, obtaining an integral remainder $R(s,w)$ of $w$-degree below $4p$. The discarded multiple contributes no residue at the kernel points for generic $s$. The residue theorem for the rational function $R(s,w)/(M(w)^4(s-w))$ gives the sum of its kernel residues as $R(s,s)/M(s)^4$, since its remaining pole is at $w=s$ and there is no residue at infinity. Multiplying by $A_\pi(s)^4$ shows that (1) is $e(s)^4R(s,s)$ as a formal function. Evaluation of the division identity at $w=s$ proves (2). The operations are valid on the open marked disk: the bounded series converge at each primitive kernel point and its derivatives, and the identities can first be read for $s$ off those points.

In degrees through $p-1$ the elliptic logarithm is an integral change of coordinate. There $A_\pi=t(\pi z)$ has every coefficient divisible by $\pi$. Thus (2) gives equality modulo $\pi^4$ in all these degrees. The lower coefficients of $H$ before degree $p-1$ vanish modulo $p^4$ by the Teichmüller lift, and the leading term of $X$ is $d z^6$. This gives (3) with the same normalization as the cited first-layer test.

## Complex estimate with the actual pole fibers

A primitive $T$ on the rotated $\pi^{-1}$-lattice grid lies at distance $\gg_A p^{-1/2}$ from each fixed old pole of $\partial^r G$; the same statement holds for $[j]T$ when $1\le j<p$. Together with $k_j\le p^4$ this bounds each $\partial^rH(T)$ in (4) polynomially in $p$ for $r\le3$. On the stated region, $t([\pi]Z)$ is bounded. If $Z$ lies within $c_A/\sqrt p$ of $T+W_0$ with $W_0\in\{O,U,-U\}$, then $t([\pi]Z)$ is $O_A(\sqrt p\,\operatorname{dist}(Z,T+W_0))$, since $[\pi]W_0=W_0$. This cancels the possible pole of order $s+1\le4$ in the corresponding factor of (4) with at most polynomial cost. Outside those small disks each such factor is already $O_A(p^{(s+1)/2})$. Summing proves the claimed bound.

For a fixed old odd-order point with nonzero order, its $[\pi]$-images form a finite set disjoint from the pole set when $p$ is prime to that old order. At the marked place (2) implies that the rational function has nonnegative vertical valuation on the good model: its poles reduce outside the origin, and its complete expansion at the origin is integral. Its horizontal poles likewise avoid that old section for $p$ large. At good places away from the study characteristic one may use (4), where the first-layer inputs have fixed vertical denominators. At a fixed old bad place pass to potential good reduction; all the moving inputs with nonzero study torsion retain a prime-to-old component, disjoint from the old poles. The factor $t([\pi]Z)$ at the chosen fixed section ranges in a finite set of old values. Possible intersections with old poles in a summand at $T=O$ need no treatment because its coefficient vanishes. This bounds the finite height contribution independently of $p$. At $O$ the value is zero. The argument establishes the analytic and arithmetic comparison of the distributed-pole interpolant, and leaves the strict valuation needed in (3) for infinitely many primes open.