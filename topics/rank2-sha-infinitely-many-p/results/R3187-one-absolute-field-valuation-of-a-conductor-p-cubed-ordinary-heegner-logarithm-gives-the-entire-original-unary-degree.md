# R3187 — One absolute field valuation of a conductor $p$-cubed ordinary Heegner logarithm gives the entire original unary degree

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-absolute-field-valuation-of-a-conductor-p-cubed-ordinary-heegner-logarithm-gives-the-entire-original-unary-degree.md)。以下保留全部证明正文。

# One absolute field valuation of a conductor $p$-cubed ordinary Heegner logarithm gives the entire original unary degree

Retain the original $A=E_{225}$, a sufficiently large strong-ray split prime $p$, and the [single wild label on the fixed ordinary modular quotient](../notes/2026-12-13-the-tame-normalized-trace-of-every-individual-deep-ordinary-heegner-logarithm-and-its-exact-linear-growth-rate.md). For $a\ge2$, $x\in\Gamma_{a-1}$, use its genuine logarithm sum $D_a(x)\in L_a=L(\mu_{p^a})$, with unramified coefficient base $L$. Define
$$
 Z_a(x)=D_a(x)-\frac1p\operatorname{Tr}_{L_a/L_{a-1}}D_a(x),
 \qquad e_a=\varphi(p^a).
$$
Put $m=\lambda_p$, the degree of the original unary angular series. If $m<e_{a-1}$ then
$$
              e_a\,v_p(Z_a(x))=pm+[1-m]_{p-1},                        \tag{1}
$$
where $[j]_{p-1}$ is the least nonnegative residue. If $m\ge e_{a-1}$ one has $v_p(Z_a(x))\ge1$. In particular for **every** $x\in\Gamma_2$ one has unconditionally on this ray
$$
                    \lambda_p=\left\lfloor
                           \frac{\varphi(p^3)}p\,v_p(Z_3(x))
                                      \right\rfloor .                  \tag{2}
$$
Indeed the [endpoint sieve on the second wild orbit](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md) gives $\lambda_p<e_2$ for all sufficiently large retained primes. The ordinary Katz degree is twice the right hand side of (2). The favorable unit-derivative case gives the exact valuation $1/(p(p-1))$.

## The integral primitive field component

Write $F(T)=J_B(\gamma^{-1}(1+T)-1,T)$ for $\gamma=1+p$, and $\sigma(\zeta)=\zeta^\gamma$ on $L_a$. For $w\in1+p\mathbf Z_p$ write
$$
                   S_a(w)=\sum_{t\in\mu_{p-1}}\omega(t)^{-1}
                                                   \zeta_{p^a}^{tw}.
$$
Using the [integral whole-shell formula](../notes/2026-12-13-one-absolute-valuation-on-any-wild-label-recovers-the-original-unary-degree-up-to-the-first-cyclotomic-threshold.md), one has
$$
             Z_a(x)=c_a F(\sigma-1)S_a(xu_a),                         \tag{3}
$$
with $c_a$ a scalar unit and $u_a\in1+p\mathbf Z_p$ as in that formula. In fact normalized field trace kills the entire primitive shell and fixes each lower shell, while the outer $p^{a-1}$ of the integral shell cancels the Fourier inversion denominator. Writing the integral of $\zeta^{t x u_a y}$ for $y=\gamma^k$ as the action of $\sigma^k$ gives (3). The power series action is well defined on this integral lattice since $\sigma-1$ is topologically nilpotent. The first unit coefficient of $F$ is exactly its coefficient at $m$.

All primitive additive roots $\zeta_{p^a}^{tw}$ are killed by $\Phi_{p^{a-1}}(\sigma)$: their sum under the final subgroup of order $p$ is zero. Thus $(\sigma-1)^{e_{a-1}}S_a(w)$ lies in $p\mathcal O_{L_a}$, since modulo $p$ the displayed cyclotomic polynomial is $(\sigma-1)^{e_{a-1}}$. All subsequent powers also give integral multiples of $p$. This already handles $m\ge e_{a-1}$.

## Explicit tame projection of every residual wild difference

For $0\le j<e_{a-1}$ we prove
$$
          e_a\,v_p\big((\sigma-1)^j S_a(w)\big)
                               =pj+[1-j]_{p-1} .                       \tag{4}
$$
Let $\Pi=\zeta_{p^a}-1$. Modulo $p$ the integral powers $1,\Pi,\ldots,\Pi^{e_a-1}$ are a basis over the residue field, by the cyclotomic Eisenstein polynomial. For any nonnegative integer lift $v$ of a residue modulo $p^a$, $\zeta_{p^a}^v=(1+\Pi)^v$. For $k<e_a$ its coefficient at $\Pi^k$ reduces to $\binom{v}{k}\bmod p$. By Lucas's identity this is the product of $\binom{v_\ell}{k_\ell}$ over the base-$p$ digits, as follows by expanding $(1+X)^v=\prod_\ell(1+X^{p^\ell})^{v_\ell}$ in characteristic $p$.

Write $j=\sum_i p^i j_i$. In characteristic $p$, $(\sigma-1)^j=\prod_i(\sigma^{p^i}-1)^{j_i}$. Its coefficient at $\Pi^k$ before the tame sum is therefore the iterated finite difference of orders $j_i$ in variables $s_i$, applied at zero to
$$
 \binom{v(\mathbf s)}{k},\qquad
 v(\mathbf s)=tw\gamma^{\sum_i p^i s_i}\bmod p^a .
$$
For every $i$, the digits of $v$ up through position $i$ are independent of $s_i$ and higher variables. Its digit at position $i+1$ is $t s_i$ plus a function of the lower variables modulo $p$. This follows from $\gamma^{p^i}=1+p^{i+1}u$ with $u=1\bmod p$ and from $w=1\bmod p$; it holds also for $i=0$. The units $t$ in this digit calculation denote their residues in $\mathbf F_p^\times$.

For $k<pj$, compare the digits of $\lfloor k/p\rfloor$ with those of $j$ from the top. At every equal digit the top remaining difference in $s_i$ of $\binom{t s_i+d}{j_i}$ is the constant $t^{j_i}$, independent of lower digits. Lower-position factors do not involve $s_i$. At the first smaller digit the difference is zero. This proves vanishing for all such $k$. For $k=pj+s$ with $0\le s<p$, the same calculation gives the remaining coefficient
$$
                 \sum_{t\in\mathbf F_p^\times}
                           t^{\sum_i j_i-1}\binom{t}{s}.                \tag{5}
$$
At $j=0$ it uses $t^{-1}$ in the finite multiplicative group. Modulo $p-1$, $\sum_i j_i\equiv j$. The first nonzero (5) occurs at $s=[1-j]_{p-1}$: all earlier monomial sums vanish, and at this degree the leading monomial contributes $-1/s!$. Because $pj+[1-j]_{p-1}<e_a$ throughout the stated range, this proves the physical field valuation (4), without a choice of an abstract lattice valuation.

The exponents on the right of (4) strictly increase with $j$: an increment of $p$ is larger than the maximum possible downward change of the least residue. They all give valuations below one. In (3), terms of $F$ of degree smaller than $m$ have coefficients in $p\mathcal O_L$. All terms of degree at least $e_{a-1}$ belong to $p\mathcal O_{L_a}$. In the remaining range the term of degree $m$ has strictly smaller valuation than any later one. This proves (1) and (2). The formula uses the actual single-label modular logarithm and its ordinary field trace; establishing that the value in (2) is one at infinitely many different primes is still open.
