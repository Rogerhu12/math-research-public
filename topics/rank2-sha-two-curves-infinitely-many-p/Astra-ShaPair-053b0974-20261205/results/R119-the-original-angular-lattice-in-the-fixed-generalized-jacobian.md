# The Hamilton angular lattice inside the original two-point generalized Jacobian

Let $K=\mathbf Q(i)$, $E:y^2=x^3-137^2x$, and let $T=[i]R$ for the fixed nontorsion rational point $R=(-38025/289,2151240/4913)$ of the Miller comparison. Write $J_T=\operatorname{Pic}^0(E,[T]+[-T])$ over $K$, with torus orientation $[\operatorname{div}f]\mapsto f(T)/f(-T)$. For a large good $Q\equiv1\bmod 8$, take $\lambda=(\pi)$ with $i\mapsto i_Q$ in the residue field. Let $W$ generate $E[\pi]$, let $G=\mathbf F_Q^\times/\mu_4$ and $n=|G|$. Choose the place at $\lambda$, so that $E[\pi]$ is connected in the special fibre. Put $M=K(x(W)^2)$. Inertia acts on $E[\pi]$ through all of $\mathbf F_Q^\times$: the ordinary CM formal group has height one, with $[\pi]$ an integral power series of linear coefficient $\pi$ and first unit coefficient in degree $Q$. Its nonzero roots have uniformizer valuation $1/(Q-1)$, so a primitive point generates a totally ramified extension of degree at least $Q-1$, and at most $Q-1$ by the globally defined Gaussian action. The function $x^2$ is the $\mu_4$-quotient, so $M/K$ is cyclic of degree $n$, totally ramified at $\lambda$.

For each integral augmentation word $w=(w_c)_{c\in G}$ define

$$

 A_\pi(w)=\prod_{c\in G}\big(x(2T)^2-x([c]W)^2\big)^{-w_c}\in M^\times . \tag{1}

$$

The choice of representatives of $c$ has no effect. In the original $J_T$ one has exactly

$$

 \iota(A_\pi(w))=
 \left[\sum_{c\in G}w_c\sum_{\epsilon\in\mu_4}[\,T+[\epsilon c]W\,]\right]. \tag{2}

$$

Indeed each quartet sums to $4T$ under the elliptic group law and no point in it equals either mark. The rational function $\prod_c(x(X-T)^2-x([c]W)^2)^{w_c}$ has the indicated divisor. At $T$ its leading terms cancel with value 1, and at $-T$ its value is the reciprocal of (1). Therefore (2) is an identity of points before reduction. At $\lambda$, all the displayed support points approach the excluded mark. Reduce the torus unit in (1). With $z=-x/y$, $z(cW)/z(W)$ reduces to $c$, and the Laurent expansion of $x^2$ starts with $z^{-4}$. Thus

$$

             \overline{A_\pi(w)}=\prod_{c\in G}c^{4w_c}\quad\text{in }\mathbf F_Q^\times . \tag{3}

$$

The norm to $K$ is 1 by the augmentation-zero condition. Taking $w_c=\operatorname{Im}H_Q(c)=2\operatorname{Im}\Phi(v_c)$ in the original one-value $137\times1$ table gives precisely $B_{\mathrm{Im},Q}^4$. Changing $W$ produces a Galois conjugate and leaves (3) unchanged. The same statements apply to the real angular coordinate.

**Valuations on a full split orbit.** Let $\mathfrak B_\alpha$ denote the square-root denominator ideal of $x([\alpha]2T)$ over $K$, and $\mathfrak D_\lambda$ its part primitive for the Gaussian ideal $\lambda$. Use the normalized ideal size $\|\mathfrak a\|=N_{K/\mathbf Q}(\mathfrak a)^{1/2}$. For all sufficiently large split $Q$, and each prime $\mathfrak r$ of $\mathfrak D_\lambda$, the prime $\mathfrak r$ splits completely in $M$. At its $n$ places the valuations of $A_\pi(w)$, normalized to have integer value group, form the complete word

$$

             -v_{\mathfrak r}(\mathfrak D_\lambda)(w_{dc})_{c\in G} \tag{4}

$$

up to translation and the common choice of indexing inverse. Consequently (1) embeds the entire integral augmentation lattice in $J_T(M)$. Moreover, for the absolute logarithmic height,

$$

 h(A_\pi(w))\ \ge\
 \frac{\sum_{c\in G}|w_c|}{2n}
 \left((Q-1)\widehat h(2T)+O_\epsilon(Q^\epsilon)\right). \tag{5}

$$

The constant in the error is independent of $w$.

To prove this, use the primitive-divisor theorem and the primitive-part estimate of M. Streng, *Divisibility sequences for elliptic curves with complex multiplication*, Algebra Number Theory **2** (2008), 183–208, in particular (3.24) and (4.4). The hypotheses hold over $K$ with its maximal CM order and the nontorsion point $2T$. The theorem gives $\log\|\mathfrak D_\lambda\|=(Q-1)\widehat h(2T)+O_\epsilon(Q^\epsilon)$. A given prime of $K$ is primitive for at most one ideal, by the definition of primitivity, so all fixed exceptions disappear for large $Q$. At a remaining good $\mathfrak r$ primitivity says that the nonzero reduction of $2T$ is killed by $\pi$, hence generates $E[\pi]$ if the residue characteristic differs from $Q$. Neither prime of $K$ over $Q$ can occur: a nonzero point of order $Q$ would force $Q\mid\#E(\mathbf F_Q)$, whereas this order is divisible by 4 and lies strictly between zero and $2Q$ for large $Q$. Frobenius at $\mathfrak r$ acts by a scalar on the étale rank-one $\mathcal O_K/\lambda$-module. It fixes the nonzero reduction of $2T$, so it is the identity. Hence $\mathfrak r$ even splits completely in $K(W)$.

At a fixed place above $\mathfrak r$, exactly one quartet has $[\epsilon c]W\equiv 2T$. The quotient $x^2:E\to\mathbf P^1$ is étale there since the point has odd prime order $Q>2$ and trivial $\mu_4$-stabilizer. Its difference from $x(2T)^2$ has valuation equal to that of the formal parameter of $2T-[\epsilon c]W$. The map $[\pi]$ is étale at $\mathfrak r$ and carries this difference to $[\pi]2T$. By the formal definition of the denominator ideal its valuation is $v_{\mathfrak r}(\mathfrak B_\pi)=v_{\mathfrak r}(\mathfrak D_\lambda)$. All other factors have valuation zero. Moving the place through its Galois orbit proves (4). At each such split prime just the negative valuations contribute to the finite part of the height, and their total is $v_{\mathfrak r}(\mathfrak D_\lambda)\sum|w_c|/2$. Normalizing by $[M:\mathbf Q]=2n$ and summing proves (5), as well as injectivity from one primitive prime. [Streng's paper](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-p.pdf)

Here the primitive divisors come from Gaussian multiples of the fixed point $2T$, an ordinary CM elliptic divisibility sequence. The earlier marked Miller constructions do not enter the primitive-divisor theorem. Formula (4) gives the multiplicity at the other prime $\mathfrak r$, with no assertion that it is prime to a prescribed study prime $p$. The original R112 comparison at the connected place $\lambda$ still asks whether (3) agrees with the reduction of $[N_Q]u$, where $u$ involves the independent point $P$ and the fixed torus correction. The same connected tangent calculation works with any fixed nontorsion $T$ away from finitely many primes. It gives no equality with this specified Miller value.