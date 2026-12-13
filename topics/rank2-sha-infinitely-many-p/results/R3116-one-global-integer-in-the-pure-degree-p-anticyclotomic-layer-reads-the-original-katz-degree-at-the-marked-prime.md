# R3116 — One global integer in the pure degree-p anticyclotomic layer reads the original Katz degree at the marked prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-global-integer-in-the-pure-degree-p-anticyclotomic-layer-reads-the-original-katz-degree-at-the-marked-prime.md)。以下保留全部证明正文。

# One global integer in the pure degree-p anticyclotomic layer reads the original Katz degree at the marked prime

Keep the ordinary strong-ray setting of [the norm-coherent original units](../notes/2026-12-13-one-norm-coherent-global-elliptic-unit-on-the-first-tame-and-anticyclotomic-tower-reads-the-full-original-katz-lambda.md). In particular $A=E_{225}$, $K=\mathbf Q(\sqrt{-3})$, $D_j/K$ is the degree-$p^j$ anticyclotomic layer, $M_m=K(A[\mathfrak p])D_{m-1}$, and $V_m=\epsilon_m^p/\epsilon_{m-1}$ is a global norm-one unit. Write $\lambda=\lambda(\mathcal K_A^-)$, an even integer at least two. We give an *algebraic integer in $D_1$* whose ideal valuation recovers $\min(\lambda,p-1)$. Its norm gives the same truncated valuation in the fixed quadratic field $K$.

For every $m\ge2$ the global Fermat quotient
$$
                         W_m=(V_m-1)/p
$$
is integral everywhere, at **both** primes over the rational study prime included. Take $T_1$ a generator of the first connected division line, with $z_0=-x/y$. Fix a nonzero positive integer $c_0$ clearing the vertical denominators of $-y/x$ on a potentially good model at the finitely many old primes. It is independent of $p$. Put $D=(\mathbf Z/p)^\times$, and let $\sigma_a$ act on $T_1$ by $a$, trivially on $D_1$. Define
$$
 b_0=\frac{c_0}{z_0(T_1)},\qquad
 b=\sum_{a\in D}\widetilde a\,\sigma_a b_0,\qquad
 Z_p=\operatorname{Tr}_{M_2/D_1}(bW_2).                                \tag{1}
$$
The $\widetilde a$ are any ordinary integer representatives of $a$ modulo $p$. Let $\mathfrak P_D$ be the unique prime over $\mathfrak p$ in $D_1$, normalized to have order one. Then $Z_p\in\mathcal O_{D_1}$ and
$$
 \min(\operatorname{ord}_{\mathfrak P_D} Z_p,p-1)
   =\min(\lambda,p-1)
   =\min\left(v_{\mathfrak p}\big(N_{D_1/K}Z_p\big),p-1\right).          \tag{2}
$$
The convention is $v(0)=+\infty$. In particular exact order two is equivalent to $\lambda=2$ and implies finiteness of the whole usual $\Sha(A/\mathbf Q)[p^\infty]$. Failure of this test puts $Z_p$ in $\mathfrak P_D^4$. Formula (1) requires ordinary field norms and traces, integer weights and values of fixed rational functions at algebraic points.

## Integrality at both study places

Write $P_c,P_o$ for the two wild groups of $K(A[p^m])/K$, with generators $\sigma_c,\sigma_o$ corresponding to $1+p$. The simultaneous wild group and the opposite tame group fix $M_m$. Thus the order-$p$ top subgroups of $P_c$ and $P_o$ induce the same subgroup in $M_m$, with inverse generators. At either study place one may lift this *same* top norm to the top subgroup on its local connected line. It acts by all translations by its order-$p$ connected kernel, fixing the étale coordinate.

At that place the formal logarithmic derivative of the translated function $F_1(Z+R)$ in the invariant differential is an integral series over the unramified integers for an étale point $R$ of $p$-power order. Indeed its value is a unit and its old finite divisor is disjoint on the special fiber. Let $\mu_R$ be the integral additive measure with the resulting derivative as its Amice transform in the ordinary multiplicative coordinate; the Igusa differential supplies a fixed unit factor. Integrate once and subtract the average over the connected order-$p$ kernel. The constant disappears. Evaluating at the connected generator of order $p^m$ leaves, up to a unit,
$$
              \int_{\mathbf Z_p^\times}\zeta_{p^m}^x x^{-1}\,d\mu_R(x).
$$
This is integral, *before every tame projection*. This is [the primitive integration identity](../notes/2026-12-13-one-physical-elliptic-unit-logarithm-generates-the-integral-primitive-cyclotomic-reading-at-every-wild-depth.md) applied to one fixed $F_1$ and its translated derivative. Summing the Galois conjugates in the norm defining $\epsilon_m$ commutes with the top norm. Consequently $p^{-1}\log_p V_m$ is locally integral at every place above $p$.

We justify passing from logarithms to units. At the marked place the completion of $M_m$ is totally ramified cyclic of degree $e=(p-1)p^{m-1}$ and contains no $\mu_p$. Its unique tame subfield is the connected first division field. The connected residual character is cyclotomic times the inverse of the unramified étale character, whose Frobenius is $a_p(A)\not\equiv1\bmod p$ for retained $p$. Indeed the rational 3-torsion prevents $\#A(\mathbf F_p)=p$ at a large prime. On inertia the cyclotomic and connected characters agree and are surjective. Equality of their kernel fields would hence force equality of the characters, contradicting this Frobenius discrepancy. At the opposite places the inertia order in $M_m$ is $p^{m-1}$ since the opposite tame group was killed. Such a completion likewise cannot contain $\mu_p$. At either place the relative top degree $p$ is totally ramified, so norm coherence gives $V_m\equiv1$ modulo the maximal ideal.

For a finite extension $L/\mathbf Q_p$ containing no $\mu_p$, a principal unit $v$ with $\log v\in p\mathcal O_L$ belongs to $1+p\mathcal O_L$: take $\exp(\log v)$, defined on $p\mathcal O_L$ for odd $p$. The quotient is in the kernel of the logarithm on principal units, hence is a $p$-power root of unity and equals one. Apply this argument at both sets of places. It proves $W_m\in\mathcal O_{M_m}$; integrality away from $p$ holds directly. The exponential expansion also gives the congruence
$$
                W_m\equiv p^{-1}\log_p V_m \pmod {p\mathcal O_L}.        \tag{3}
$$

## A trace pairing that removes the entire first tame division field

Write $e_\theta$ for the connected fundamental tame projector over $\mathbf Z_p$. At the marked prime of $M_1$ the function $z_0(T_1)$ is a uniformizer and $z_0(aT_1)/z_0(T_1)$ reduces to $a$. Hence $b_0$ has order $-1$, and
$$
 b_*=\sum_{a\in D}\theta(a)\sigma_a b_0=(p-1)e_{\theta^{-1}}b_0
$$
has the same order: all summands have the same leading coefficient. Furthermore $b-b_*\in p\mathfrak P_1^{-1}$ locally. All finite primes other than this marked prime are integral for $b_0$. To see this away from the bad places, $-y/x$ has poles only at $O$ and the two nonzero points of a 3-torsion subgroup, and the reduction of $T_1$ has exact order $p$ at good primes away from $\mathfrak p$, including the opposite ordinary prime. At the old primes pass to a fixed field of good reduction. The section of order $p$ stays disjoint from the poles there as well. Only the finitely many vertical components of this fixed rational function require clearing by $c_0$.

In $M_2$ let $\mathfrak P$ be its unique marked prime, $e=p(p-1)$, and $H_2=p^{-1}e_\theta\log_p V_2$. By (3), and since $b_*$ is a tame eigenvector of weight $\theta^{-1}$,
$$
               Z_p\equiv (p-1)b_* H_2 \pmod{\mathfrak P^{e-p}} .         \tag{4}
$$
Indeed tracing the error in $b$ costs at most the pole of order $p$; tracing the $(p)$ error in $W_2$ costs the same. The exact trace with $b_*$ selects precisely the $\theta$-component of the other factor. The local order of $b_*$ in $M_2$ is $-p$.

For $2\le\lambda<p-1$, the primitive norm-unit calculation gives $\operatorname{ord}_{\mathfrak P}H_2=1+(p-1)(\lambda+1)=p+(p-1)\lambda$. Hence the order of the main term in (4) is $(p-1)\lambda$, strictly below $e-p$ since the largest admissible even $\lambda$ here is at most $p-3$. The tame degree $[M_2:D_1]=p-1$ divides this order to give $\operatorname{ord}_{\mathfrak P_D}Z_p=\lambda$. If $\lambda\ge p-1$, the previous calculation gives $\operatorname{ord}_{\mathfrak P}H_2\ge e$. Thus $\operatorname{ord}_{\mathfrak P_D}Z_p\ge\lceil (e-p)/(p-1)\rceil=p-1$. This also proves global integrality at the remaining marked prime. Finally $D_1/K$ is totally ramified above $\mathfrak p$ with residue degree one. The ideal norm therefore preserves this normalized valuation, proving (2). There is no estimate here forcing the exact second-power case at infinitely many varying primes.
