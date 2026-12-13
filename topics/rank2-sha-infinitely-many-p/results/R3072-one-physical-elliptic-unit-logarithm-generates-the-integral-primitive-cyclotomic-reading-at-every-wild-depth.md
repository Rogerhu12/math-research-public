# R3072 — One physical elliptic-unit logarithm generates the integral primitive cyclotomic reading at every wild depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-physical-elliptic-unit-logarithm-generates-the-integral-primitive-cyclotomic-reading-at-every-wild-depth.md)。以下保留全部证明正文。

# One physical elliptic-unit logarithm generates the integral primitive cyclotomic reading at every wild depth

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $p>5$ sufficiently large and split, and fix the ordinary place $\mathfrak p$. Use the two normalized elliptic-unit functions $F_1,F_2$, the old marking $t$, $f=90$, and $A=\log_p F_1+\omega\log_p F_2$ of [the original corank computation](../notes/2026-12-13-one-study-prime-elliptic-unit-logarithm-at-inverse-weight-bounds-the-original-usual-corank-and-gives-the-augmentation-of-every-angular-table.md). Let $I$ be the completed maximal unramified integer ring at $p$, with residue field $k$, and choose the integral ordinary formal isomorphism $\iota$ over $I$ with differential period $\Omega_p\in I^\times$. Set $\gamma=1+p$ and $T_n=\iota(\zeta_{p^n}-1)$ with compatible roots, $n\ge2$. The point belongs to the global algebraic connected division group. Write $O_n=I[\zeta_{p^n}]$, $D=\mu_{p-1}$, $\theta(a)=a$ on $D$, and $\sigma(\zeta)=\zeta^\gamma$. Let $e_\theta$ be the normalized tame projector, evaluating the argument at $[a]T$ with weight $a^{-1}$. Put $\pi=\psi(\mathfrak p)$, the CM generator with $t(\pi)=1$, and form the single reading
$$
   H_n=e_\theta\big(A(T_n)-p^{-1}A(\pi T_n)\big),\qquad
   \alpha_n=\sum_{a\in D}a^{-1}\zeta_{p^n}^{a}.
$$
The exponents are taken modulo $p^n$. The same data can be obtained from the logarithm of the **one global unit**
$$
                    F_1(T_n)^p/F_1(\pi T_n)
$$
by the tame projection and division by $p$ and a fixed nonzero coordinate scalar. Indeed the two old character summands of the first coordinate have $\mu_6$-weights $t$ and $\bar t$; $e_\theta$ selects a fixed unit multiple of the $t$ summand, as in the [Stickelberger calculation](../notes/2026-12-13-the-stickelberger-index-of-the-second-layer-testing-unit-and-the-exact-cyclotomic-class-number-quotient-in-its-other-tame-characters.md). Both factors are global units by the old disjoint-section argument.

Let $C_p(X)\in I[[X]]$ be the original ordinary measure with $[\gamma]=1+X$. Set $P_n(X)=\Phi_{p^{n-1}}(\gamma(1+X))$, of degree $h_n=(p-1)p^{n-2}$ and with unit leading coefficient. There is an isomorphism of integral $I[[X]]$-modules
$$
 I[[X]]/(P_n)\ \xrightarrow{\ \sim\ }\ e_\theta\ker(\operatorname{Tr}_{O_n/O_{n-1}}),
 \qquad B\longmapsto B(\gamma^{-1}\sigma-1)\alpha_n.                 \tag{1}
$$
Here $X$ acts on the target by $\gamma^{-1}\sigma-1$. The image of $C_p$ under (1) is exactly $(p-1)H_n/(f^2\Omega_p)$. Thus the single physical reading determines the full primitive specialization integrally, including its residue modulo $p$, where it gives all $h_n$ coefficients of $C_p\bmod(p,X^{h_n})$.

There is an exact valuation refinement. Put $\lambda=\operatorname{ord}_X(C_p\bmod p)$ and $e_n=(p-1)p^{n-1}$, normalizing $\operatorname{ord}_{\mathfrak P_n}(\zeta_{p^n}-1)=1$. For $\lambda<h_n$ write $\lambda=(p-1)s+r$ with $0\le r<p-1$. Then
$$
 \operatorname{ord}_{\mathfrak P_n} H_n
    =1+(p-1)\left(ps+r+\boldsymbol1_{r\ge2}\right).                    \tag{2}
$$
For $\lambda\ge h_n$ the order is at least $e_n$. Replacing the chosen generator by another acts through the scalar Galois group and preserves these orders. The tame eigenuniformizer $w_n=e_\theta z_0(T_n)$, $z_0=-x/y$, has first-order coefficient a unit. Dividing $H_n$ by $w_n$ and using the valuation of the tame fixed field gives precisely $ps+r+\boldsymbol1_{r\ge2}$ when $\lambda<h_n$. For $n=2$ and $2\le\lambda\le p-2$ this gives the previous physical threshold $1+(p-1)(\lambda+1)$.

## The primitive integral transform

By divisor norm and normalization at the origin,
$$
                  \sum_{R\in E[\mathfrak p]} A(T+R)=A(\pi T).
$$
For the additive measure $\mu$ of $G(\iota(u))$, the fixed primitive of the logarithmic differential gives
$$
 A(\iota(u))=f^2\Omega_p\int_{\mathbf Z_p}\frac{(1+u)^x-1}{x}\,d\mu(x).
$$
At zero in the variable $x$ the quotient means $\log(1+u)$. Averaging its translates under $\mu_p$ kills the exponential for $x\in\mathbf Z_p^\times$ and leaves it intact for $x\in p\mathbf Z_p$. Subtraction of that average leaves the integral over the units of $(1+u)^x/x$. The logarithm contribution at $x=0$ cancels. For a unit $x=\theta(x)\langle x\rangle$, reindex the summation over $a\in D$ by $a\theta(x)$. The multiplier is then $\theta(x)/x=\langle x\rangle^{-1}$. As $C_p$ is the pushforward of the restricted measure by $x\mapsto\langle x\rangle$, this proves
$$
              \frac{(p-1)H_n}{f^2\Omega_p}
                 = C_p(\gamma^{-1}\sigma-1)\alpha_n.                    \tag{3}
$$
The operator on the right is topologically nilpotent modulo $p$ since $\sigma$ has $p$-power order. The relative trace of each primitive root $\zeta_{p^n}^{a}$ vanishes, so the target of (3) is the claimed trace-zero lattice and $P_n$ kills it. Multiplication by a unit makes $P_n$ distinguished.

## The integral lattice and its full valuation filtration

Consider first the universal additive labels in characteristic $p$,
$$
 R=k[t]/(t^{p^n}),\qquad b_x=(1+t)^x,\quad x\in\mathbf Z/p^n.
$$
These form the usual cyclic group algebra basis. The span $V$ of primitive $b_x$ is freely permuted by $D\times\langle\sigma\rangle$. Its possible lowest powers of $t$ are exactly the $0\le m<p^n$ for which $m\not\equiv p-1\bmod p$. In fact the first digit $1\le x_0<p$ gives the basis $(1+t)^{x_0}$ of $(1+t)k[t]_{\le p-2}$ and the remaining digits give all $k[t^p]$ modulo $t^{p^n}$. Before multiplication by the unit $1+t$, the allowed monomials have distinct degrees exactly as stated.

In the tame character $\theta^j$, $0\le j<p-1$, this list has the additional and sufficient condition $m\equiv j\bmod(p-1)$. The action of $a$ on a leading term $t^m$ is $a^m$ on the associated graded. Projecting a vector with an allowed initial term to its matching character preserves that term. In each tame character the primitive labels form the regular cyclic $k[\langle\sigma\rangle]$-module, generated by $\sum_a a^{-j}b_a$. Every valuation filtration subspace is stable under $\sigma$, hence is one of the ideals $(\sigma-1)^d$ of this regular module. Since each allowable order accounts for one dimension, the initial order of $(\sigma-1)^d\sum_a a^{-j}b_a$ is the $(d+1)$st order on the list.

Reduction of $O_n$ modulo $p$ sends $R$ onto $k[t]/(t^{e_n})$, $b_1\mapsto\zeta_{p^n}$. In the character $j=1$ the allowed orders below $e_n$ are $1+(p-1)b$ for $0\le b<p^{n-1}$ with $b\not\equiv2\bmod p$. There are exactly $h_n$ of these. The $(d+1)$st such order is $1+(p-1)(ps+r+\boldsymbol1_{r\ge2})$ if $d=(p-1)s+r$. Consequently the reductions of $(\gamma^{-1}\sigma-1)^d\alpha_n$ for $0\le d<h_n$ have distinct initial terms and are independent in $O_n/p$. Over the fraction field the trace-zero $\theta$-space has dimension $p^{n-1}-p^{n-2}=h_n$, by the normal basis theorem at the two finite Galois levels and trace surjectivity. Its integral lattice is saturated in $O_n$, being the intersection of the trace kernel and a tame idempotent summand. Reduction and Nakayama now prove the integral isomorphism (1). Finally, a series of residual order $d<h_n$ has image with the same leading term as a nonzero multiple of $(\sigma-1)^d\alpha_n$ because the higher powers have strictly larger order. This proves (2).

The calculation gives $\lambda$ at a high enough finite depth for each ordinary $p$ of finite $\lambda$. A bound on the order of $C_p$ at the original characteristic-zero point for infinitely many different $p$ would still be needed to deduce the global finiteness assertion.
