# A single rational elliptic divisibility ratio and a strict drop in the order of the observed point

Use $E':y^2=x^3-648$, $K=\mathbf Q(\omega)$, and $U$ from [the native tame pairing](2026-12-07-one-ramified-steinberg-input-over-the-single-p-place-of-e24.md). Let $p>3$ be sufficiently large and inert, $N=p^m$, $1\le k\le m$, $M=p^2-1$, $L_m=K(E'[N])$, $C_m=K(\mu_N)$. Choose a primitive point $P_m$, $S=p^{m-1}P_m$ and $\zeta=e_N(P_m,\omega P_m)$. Put $G=E'[2]+E'[\sqrt{-3}]$ and take the single rational point and function
$$
 B=(22,100),\qquad W=y^2/x^3,\qquad h=(9-8W)(1-W)/W .
$$
The point is nontorsion by Nagell–Lutz, since $5\mid100$ and the curve discriminant is prime to $5$. The orders $n_T$ of $h$ on $G$ are $6,-2,-3,1$ according as $T$ is $O$, nonzero of order $2$, nonzero in $E'[\sqrt{-3}]$, or a sum of the latter two types. The exact norms by $2$ and $\sqrt{-3}$ are both $1$, as shown in [(1) of the cyclotomic calculation](2026-12-07-cyclotomic-norm-fibres-in-the-complete-e24-residue-pairing.md). For the good inert $p$, the $[p]$-norm of $h$ equals $h$. Indeed its divisor is unchanged after pushforward, since $[p]$ permutes each type. The quotient constant has fourth and third powers $1$ by commuting the norms.

## A shallow input over the original single $p$-place

For the first factor of the pairing take $V(P)=h(P-B)/h(B)$. Its logarithmic derivative at $O$ is a nonzero rational number. In fact $W(B)=1250/1331$, $dh/dW=8-9/W^2$ and $DW(B)\ne0$ for the Néron derivative $D$. Modulo a fixed finite set of primes its linear coefficient is a unit. Hence $e_p V(P_1)$ meets the shallow first graded unit in the external Frobenius component, exactly as in the cited native pairing. At every higher level the norm of $h(P_m-B)$ down to $L_1$ is $h(S-[p^{m-1}]B)$ by the full $[p]$-norm just proved. The point $[p^{m-1}]B$ reduces to $\pm B$ because $\#E'(\mathbf F_p)=p+1$. Thus the same first graded term is nonzero at every level. The constant $h(B)$ is killed by the nontrivial projector.

In particular, the order-$p^k$ pairing of $e_p h(P_m-B)$ with $e_1 U(S)$ detects a nonzero deep/Bloch–Kato residue line if the second entry has already been divided by $p^{k-1}$. Any nonzero full pairing with $k\le3$ suffices for finiteness of the usual $\Sha(E_{24}/\mathbf Q)[p^\infty]$, by the global $p^3$ necessary condition and [the all-inert result](2026-12-07-the-complete-rational-e24-coupling-on-all-inert-primes.md).

## One rational denominator and its orientation

The following are actual field norms:
$$
 H=N_{L_m/C_m}h(P_m-B)\in C_m^\times,\qquad
 N_{C_m/K}H=d_m=\frac{h([p^m]B)}{h([p^{m-1}]B)}\in\mathbf Q^\times.       \tag{1}
$$
The second norm runs through all primitive $N$-points, the difference between the full kernels at $m$ and $m-1$. Complex conjugation fixes $H$. Indeed it preserves the Weil fibre $e_N(Q,\omega Q)=\zeta$, since it conjugates both $\omega$ and the value of the pairing, inverting that value twice. Both $h$ and $B$ are rational.

For each prime $\lambda$ of $K$ outside $6p$, the divisor of $h$ has disjoint integral sections on a good model after an unramified extension. Its vertical coefficient is zero, as is also immediate from its formula. Write $\bar B=B_p+B'$ in the finite group of the reduction, with the two terms of $p$-power and prime-to-$p$ order. Then $v_\lambda(d_m)\ne0$ if and only if
$$
          \operatorname{Ann}_{\mathcal O_K}(B_p)=(p^m),\qquad B'\in G.      \tag{2}
$$
If the $p$-part has order at most $p^{m-1}$ and $B'\in G$, both the numerator and the denominator meet the same type of section. The multiplier $p$ is étale at $\lambda$ with unit linear term, so their valuations cancel exactly. Outside these cases neither point meets the divisor unless (2) holds. In (2), $v_\lambda(d_m)=n_{B'}\nu_\lambda$ with $\nu_\lambda>0$ the local intersection multiplicity of $[N]B$ with the lift of $[N]B'$. This also equals the primitive CM division-sequence multiplicity for $B$ at the ideal $(N)\operatorname{Ann}B'$, since the additional low isogeny is étale at $\lambda$. This is one point, at the four ideals $(N),(2N),(\sqrt{-3}N),(2\sqrt{-3}N)$.

The points $B_p,\omega B_p$ are a basis of $E'[N]$ defined over $k_\lambda$, so $\lambda$ splits completely in $L_m$. Over $\lambda$, the divisor of $H$ is supported at the unique prime $\mathfrak q$ of $C_m$ specified by
$$
              \zeta\bmod\mathfrak q=e_N(B_p,\omega B_p).
$$
At that prime $v_{\mathfrak q}(H)=v_\lambda(d_m)$. To verify this, the defining norm for $H$ is its single Weil orbit. Only the reduction $Q=B_p$ in that orbit can give $Q-B$ on a section of $G$. The same argument shows that no prime outside $6p$ lies in the support of $H$ unless (2) holds. This argument also fixes the orientation without choosing unrelated finite-field generators.

## Reciprocity with only lower-order observation primes

Fix a positive $D_0$ divisible by $6$ such that $[D_0]B$ is sufficiently deep in the local formal groups at $2,3$ for $U$ to take values in the principal units there. Such an integer exists by continuity and $U(O)=1$. For each $\gamma\in\mathbf F_{p^2}^\times$ choose $b_\gamma\in D_0(p+1)\mathcal O_K$ congruent to $\gamma$ modulo $p$, and set
$$
 u_\gamma=U([b_\gamma p^{m-1}]B)\in K^\times,\qquad
 v_\gamma=u_\gamma/\bar u_\gamma .
$$
At every $\lambda$ in (2), $u_\gamma$ reduces to the actual second entry $U([\gamma p^{m-1}]B_p)$ since $b_\gamma$ annihilates $G$. At $p$, $[p+1]B$ belongs to the formal group over $\mathbf Q_p$, so the argument of $U$ lies in the part of formal parameter valuation at least $m$. The power series for $U$ at $O$ has integral coefficients for sufficiently large $p$. It starts with $1+O(z^3)$: $D\log U(O)=0$ by the native rank-two central value and $U(-P)=U(P)^{-1}$ in the odd parameter $z=-x/y$. Thus $u_\gamma\in1+p^{3m}\mathcal O_{K,p}$, a $p^k$th power for $k\le m$. At $2,3$ it is a local $p^k$th power by the choice of $D_0$.

Write $\rho_{\mathfrak q}(a)$ for the discrete logarithm to $\zeta^{N/p^k}\bmod\mathfrak q$ of $\bar a^{(\#k_{\mathfrak q}-1)/p^k}$, for any unit at $\mathfrak q\nmid p$. Up to a single Hilbert-symbol sign convention, the full native pairing in $L_{m,p}$ equals
$$
 \begin{aligned}
 \frac{1}{M}\sum_\gamma \widetilde\gamma^{-1}
    \sum_{\mathfrak q\nmid6p,\ v_{\mathfrak q}(H)\ne0}
       v_{\mathfrak q}(H)\,\rho_{\mathfrak q}(u_\gamma)
 =\frac1{2M}\sum_\gamma\widetilde\gamma^{-1}
    \sum_{\mathfrak q\nmid6p,\ v_{\mathfrak q}(v_\gamma)\ne0}
       v_{\mathfrak q}(v_\gamma)\,\rho_{\mathfrak q}(H)
               \pmod {p^k}.                                             \tag{3}
 \end{aligned}
$$
For the first equality with the native pairing, apply the local Hilbert product formula to $e_p h(P_m-B)$ and $e_1U(S)$. At $2,3$ the original $U(S)$ has trivial $p$-Kummer class by the [single-place proof](2026-12-07-one-ramified-steinberg-input-over-the-single-p-place-of-e24.md). At the other primes away from $p$, $U(S)$ is an integral unit and the preceding calculation gives the valuations of the first factor. As in the [six-sequence formula](2026-12-07-six-fixed-elliptic-divisibility-sequences-for-the-whole-e24-residue-sum.md), moving a Teichmüller rotation $\eta$ from the first slot to the second contributes $\eta^{p+1}$ from the value basis and $\eta^{-p}$ from the projector. Relabelling $\gamma=\eta^{-1}$ gives exactly the displayed coefficient. All the primes of $L_m$ above each $\lambda$ are counted in this procedure: only the single embedding with first point reducing to $B_p$ contributes before moving the rotation.

For the equality in (3), apply global reciprocity in $C_m$ to $\{H,u_\gamma\}$. Their divisors have disjoint supports away from $6p$. Indeed at the support of $H$ the point in the argument of $U$ has order $p$, whereas at a prime in the divisor of $u_\gamma$ that argument reduces to a primitive $72$-point. The contributions above $6p$ vanish by the local power result. The tame Hilbert formula therefore interchanges the two lists of primes, preserving all multiplicities. Because $H$ is fixed by complex conjugation, replacing $u_\gamma$ by $\bar u_\gamma$ negates the total exponent: the primes are permuted and the fixed discrete-log basis is inverted. This yields the factor $1/2$ with $v_\gamma$.

Every prime on the last line lies above a **rational prime splitting in $K$**, because the divisor of a relative norm-one element of $K$ is zero at a conjugation-fixed prime. At every one its reduction of $B$ has $p$-primary annihilator dividing $(p^{m-1})$: the argument of $U$ reduces to a primitive $72$-point, either for $u_\gamma$ or after conjugation, and $p\nmid b_\gamma$. This proves a strict drop from (2) to the order of the observed point on the last line, with the same full modulus $p^k$. The second entry $H$ there still belongs to $C_m$. The drop in the order of the point alone gives no nonzero value of that complete sum.
