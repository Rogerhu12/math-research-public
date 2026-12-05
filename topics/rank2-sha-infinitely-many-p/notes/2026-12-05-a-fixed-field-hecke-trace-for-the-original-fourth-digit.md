# A fixed-field Hecke trace for the complete original fourth digit

Retain $E:y^2=x^3+17$, $K=\mathbb Q(\omega)$ and the split prime $\mathfrak p=(\pi)$ of R1138–R1144. Put $e=p-1$ and $t=-x/y$ at $O$. All valuations below have $v_{\mathfrak p}(p)=1$. Choose $T\in E[\pi]$ via $1+\eta(T)=\zeta_p$ and write $[a]=\omega_p(a)$ when brackets denote Teichmüller lifts in a scalar expression. For a high-contact generator
$$
 V=\prod_{j\in\mathcal A}(F\circ[j])^{c_j}
$$
of R1144, write $s$ for its contact lower bound, $m_0$ for its maximum pole multiplicity, $c_p=\sum_{j\in\mathcal A}c_j\omega_p(j)$, and set $d_F=2+\omega$ for $F=U_0$, $d_F=1$ for $F=U$. Then $\mathscr L_p(V)=c_p\mathscr L_p(U)/d_F$ and $c_p$ is a unit at every allowed prime of R1144. Set $N=\lfloor(3e+1)/s\rfloor$, $D_N=\operatorname{lcm}(1,\ldots,N)$ and $C_N(X)=\sum_{k=1}^N(-1)^{k+1}(X-1)^k/k$.

For $a\in\mathbb F_p^\times$, let $0<A_a<p^4$ be the integer representative of $\omega_p(a)$ modulo $p^4$. For $P\in E[\pi]\setminus\{O\}$ put
$$
 h=-y/x=1/t,\qquad
 \Gamma(P)=\sum_{a\ne0}A_a h([a]P),\qquad
 B_p=\sum_{P\in E[\pi]\setminus\{O\}}C_N(V(P))\Gamma(P).
 \tag{1}
$$
The integer endomorphisms inside $\Gamma$ use representatives from $1$ through $p-1$. The scalar $B_p$ is in $K$. At the selected prime it satisfies
$$
 B_p\equiv\Gamma(T)\mathscr L_p(V)\pmod{p^4},\qquad
 v_{\mathfrak p}(\Gamma(T))=-1/e.
 \tag{2}
$$
Consequently $v_{\mathfrak p}B_p<4$ is exactly the original sufficient inequality. With a fixed positive integer $d$ depending only on $E,h$, the product $dD_N B_p$ is in $\mathcal O_K$. Its maximum logarithmic archimedean size has the same bound as in R1144,
$$
 (m_0N/2)\log p+O_V(p)
$$
for fixed $V$. The explicit growing-contact choice of R1144 gives $o(p\log p)$.

Indeed $t(T)$ has valuation $1/e$ by the integral trivialization, and $h([a]T)t(T)$ reduces to $a^{-1}$ in the residue field. Thus the reduction of $\Gamma(T)t(T)$ is $e$. Reindexing $a\mapsto ab$ at each $b\ne0$ gives
$$
 v_{\mathfrak p}\big(\Gamma([b]T)-\omega_p(b)^{-1}\Gamma(T)\big)\ge4-1/e.
$$
The formal divisibility of $V-1$ gives $v_{\mathfrak p} C_N(V([b]T))\ge s/e$ since $N<p$. The product error therefore exceeds four. R1144 gives the weighted logarithmic truncation with error of valuation at least $4+1/e$, and multiplication by $\Gamma(T)$ gives (2). The full summand in (1) is algebraic and the set of nonzero kernel points is stable under $\operatorname{Gal}(\overline K/K)$, proving the descent to $K$.

The polar divisor of $h$ consists of $O$ and the two points with $x=0$, all multiplicities one. Away from a fixed set of primes containing $2,3,17$ the model is good. At residue characteristic different from $p$, nonzero $p$-torsion specializes to nonzero $p$-torsion and avoids the old polar set. This also applies at the conjugate prime over $p$ because $E[\pi]$ is étale there. At the fixed exceptional places take a fixed finite extension of potential good reduction. The same separated-support argument holds for all sufficiently large $p$, and the vertical valuation of the fixed function $h$ is bounded below by a constant independent of $p$. One fixed rational integer $d$ therefore clears the possible denominators of all $h([a]T)$ away from $\mathfrak p$. Every $V(P)$ in (1) is a global unit by R1144. At $\mathfrak p$ the contact of $C_N(V(P))$ compensates the pole of $\Gamma(P)$. These facts give the asserted integrality. In each complex embedding any $h([a]P)$ has magnitude $O_E(\sqrt p)$ by flat-torus distance to its fixed simple poles. Thus $\Gamma(P)=O_E(p^{11/2})$ uniformly. This polynomial factor and the number of terms add $O(\log p)$ to R1144's archimedean estimate.

## A finite algebraic calibration for the numerical digit

Use R1138's normalized isogeny pairing $e_\pi(P,Q)$ on $E[\pi]\times E[\bar\pi]$, with $e_\pi(T,Q_1)=\zeta_p$. For $Q\ne O$ in the second kernel write $\ell_1(Q)=-pE_1^*(Q)$ in the algebraic torsion realization of R1140. The finite-Weil-pairing comparison gives $\ell_1([a]Q_1)\equiv a\bar\pi b\pmod{p}$ for the formal period $b$. In particular these are units. Put
$$
 A_p^\circ=\frac1e\sum_{\substack{0\ne Q\in E[\bar\pi]\\0\ne P\in E[\pi]}}
        e_\pi(P,Q)\Gamma(P)\left(\frac{\bar\pi}{\ell_1(Q)}\right)^p .
 \tag{3}
$$
This scalar is in $K$ by Galois covariance of the pairing and its two full kernels. If $\tau=\sum_{a\ne0}\omega_p(a)^{-1}\zeta_p^a$, the inner sum with $Q=[u]Q_1$ differs from $\omega_p(u)\tau\Gamma(T)$ by a quantity of valuation at least $4-1/e$. Multiplication by the indicated unit preserves this bound. Raising $\ell_1([u]Q_1)/\bar\pi\equiv ub\bmod p$ to the $p$th power gives
$$
 (\bar\pi/\ell_1([u]Q_1))^p\equiv\omega_p(u)^{-1}b^{-p}\pmod{p^2}.
$$
Here $u^p\equiv\omega_p(u)\bmod p^2$ for $u\in\mathbb Z_p^\times$. Since $v_{\mathfrak p}(\tau)=1/e$, $\tau\Gamma(T)$ is a unit and
$$
 A_p^\circ\equiv\tau\Gamma(T)b^{-p}\pmod {p^2},\qquad A_p^\circ\in\mathcal O_{K,\mathfrak p}^\times.
$$
For $\kappa=D_\varpi^{p-2}S(O)$, R1142 gives
$$
 \kappa\equiv\frac{d_F e^2}{M c_p(1-\pi^p/p)A_p^\circ}\,B_p\pmod{p^4}.
 \tag{4}
$$
The use of two-digit calibration is valid because the rank-two cancellation gives $B_p\in p^2\mathcal O_{K,\mathfrak p}$. The right-hand scalar is an explicit unit in $K_\mathfrak p=\mathbb Q_p$. Its unique ordinary representative $j_p$ with $0<j_p<p^2$ modulo $p^2$ gives the same numerical four digits in $j_p B_p$. Computing this calibration requires only the two prime-order kernels, the known constants and the local two-digit residues. The multiplier increases the logarithmic archimedean estimate by at most $2\log p$.

## One unweighted trace function for a whole window

Fix an integer $m$ and use the split primes $m<p<2m$, with one chosen $\mathfrak p$ over each of them. Choose a common generator $V$ and contact bound $s$ as above, and a common $N_*=\lfloor(6m+1)/s\rfloor$. For $s\ge7$ and large $m$ this is below every $p$ in the window. The tame-line truncation still applies since $N_*\ge\lfloor(3e+1)/s\rfloor$. For $i=1,\ldots,m$ choose the nonnegative representatives $c_i$ modulo $\prod_{m<p<2m}p^4$ of the value $2\omega_p(i)\bmod p^4$ when $i\le(p-1)/2$, and zero modulo $p^4$ otherwise. One may use only the allowed split primes in this product. The functions
$$
 \Gamma_m(Z)=\sum_{i=1}^m c_i h([i]Z),\qquad
 G_m(Z)=C_{N_*}(V(Z))\Gamma_m(Z)
$$
are fixed throughout the window and $G_m$ is regular, and zero, at $O$. Oddness of $h$ and of $\omega_p$ combines the two residues $\pm i$, so the preceding full projection and calibration proofs apply to $\Gamma_m$ at every selected prime. Hence
$$
 B_{m,\mathfrak p}=(\operatorname{Tr}_{E[\pi]}G_m)(O)
$$
is an unweighted isogeny trace of the same function for the whole window. The coefficient representatives satisfy $\log(1+c_i)=O(m)$ by the Chebyshev bound for the product of primes up to $2m$. This adds $O(m)$ to the archimedean estimate. The polar degree of $\Gamma_m$ is at most $3\sum_{i\le m}i^2=O(m^3)$. Taking $r=\lfloor(\log\log m)^{1/4}\rfloor$ in R1144 again gives the bound $o(m\log m)$ at every complex embedding. Individual bounds of this size and comparison modulo $p^4$ alone do not imply nonvanishing, or an upper bound of three on the valuation, for infinitely many of these fixed-window traces.

## Sources

- [R1138, The original fourth digit as a self-dual étale torsion sum](../results/R1138-the-original-fourth-digit-as-a-self-dual-etale-torsion-sum.md), for the normalized isogeny pairing.
- [R1140, The entire original fourth digit on prime-order torsion](../results/R1140-the-entire-original-fourth-digit-on-prime-order-torsion.md), for the algebraic $\ell_1$.
- [R1142, The original fourth digit is a ramified elliptic-unit logarithm](../results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md), for the complete original logarithmic projection and the rank-two cancellation.
- [R1144, The original elliptic-unit line has high-contact generators with simple poles](../results/R1144-the-original-elliptic-unit-line-has-high-contact-generators-with-simple-poles.md), for the divisor, global-unit, truncation and growing-contact estimates.
- [The finite Weil pairing determines the period factor in the original fourth digit](2026-12-05-the-finite-weil-pairing-and-the-original-log-lattice.md), for the comparison of $\ell_1$ with the formal period.
