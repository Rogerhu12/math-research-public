# R3229 — A single real quadratic unit detects both usual primary sets by all the ramification of one cyclic extension

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-single-real-quadratic-unit-detects-both-usual-primary-sets-by-all-the-ramification-of-one-cyclic-extension.md)。以下保留全部证明正文。

# A single real quadratic unit detects both usual primary sets by all the ramification of one cyclic extension

Use the fixed degree-ninety section $C=s_{225}$ on $E_1$ and the [two-type torus factorial theorem](../notes/2026-12-12-the-norm-one-torus-factorial-all-inert-reference-factors-and-the-exact-gaussian-types-in-every-weight-progression.md). Choose its finite exclusions once, also removing primes below eleven. For each retained prime set
$$
 e_p=p-\chi_{-3}(p),\qquad t_p=v_p(F_p'(0))\in\mathbf Z_{\ge0}\cup\{\infty\}.
$$
By the true angular comparison, $t_p<\infty$ if and only if the **whole usual** $\Sha(E_{225}/\mathbf Q)[p^\infty]$ is finite.

For $j$ sufficiently large put
$$
 k=j!,\qquad a_p=v_p(k),\qquad
 m=m_j=\prod_{\substack{p<j\\ p\ {\rm retained}}}p^{2a_p+1}.
$$
From a single derivative $C^{(k)}(0)$ we construct an explicit real quadratic field $K_j$ of discriminant $D_j$, a positive norm-one unit $\epsilon_j>1$ in it, and an extension
$$
 B_j=K_j(\mu_m),\qquad L_j=B_j(\epsilon_j^{1/m}).
$$
The construction uses none of the $t_p$. The extension $L_j/B_j$ is cyclic of order $m$, and at **every** finite place its decomposition and inertia satisfy
$$
 \begin{array}{ll}
 |D_v|=|I_v|=p^{(1+a_p-t_p)_+} & (v\mid p,\ p\mid m),\\
 |I_v|=1 & (v\nmid m).
 \end{array}                                                        \tag{1}
$$
The exponent is zero at $t_p=\infty$. In particular its largest everywhere unramified subextension over $B_j$ has degree
$$
     m/W_j,\qquad W_j=\prod_{p\mid m}p^{(1+a_p-t_p)_+}.                  \tag{2}
$$
All places above $m$ split completely in that subextension. The number of rational primes ramified in $L_j/B_j$ increases to the number of retained primes with finite whole usual primary, allowing infinity. Only wild ramification occurs. The generators $\epsilon_j^{1/m}$ are algebraic units with absolute logarithmic height at most $m^{-1/2+o(1)}$.

## One positive integer before taking any reduced denominators

Take the fixed positive clearing integer $D$ of the torus factorial theorem, and put
$$
 A=\frac{|D C^{(k)}(0)|}{I_0(k)},\quad
 I_0(k)=\prod_{\substack{p\ {\rm retained\ inert}\\p+1\mid k}}
     p^{v_p(k!)-v_p((p\lfloor k/(p+1)\rfloor)!)} ,
 \qquad A'=A/2^{v_2(A)} .
$$
Then $A$ is a positive integer by the inert coefficient bound there and the [fixed prime nineteen nonvanishing argument](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md). For every $p\mid m$, $e_p\le j$ and $e_p\mid k$. Applying the exact denominator formula of that theorem to $A/L(k)^2$, with $v_p(L(k))=1+a_p$, gives
$$
 w_p=v_p(A')\ge 1+a_p,\qquad
               (2+2a_p-w_p)_+=(1+a_p-t_p)_+.                         \tag{3}
$$
Only an a priori factorial from the inert reference has been divided out. In particular no reduction using the unknown primes of finite primary is involved.

## Preventing global powers

Let $l$ be the least prime exceeding $2A'm$. Let $s$ be the least positive solution of
$$
                s\equiv1\bmod 2m,\qquad A's\equiv2+l\bmod l^2.
$$
Set $T=A's$, $K_j=\mathbf Q(\sqrt{T^2-4})$, $\epsilon_j=(T+\sqrt{T^2-4})/2$. We have $l\parallel T^2-4$, $T$ odd, $T>2$ and $T<l^3$ (indeed $s\le2ml^2$). The field is real quadratic with odd discriminant $D_j\ge l$, coprime to $m$ by (3). These prescriptions keep $v_p(T)=w_p$ for all $p\mid m$.

For any $p\mid m$, $\epsilon_j$ has no $p$-th root in $K_j$. Such a root $\eta$ would be a unit of norm one with $1<\eta<T^{1/p}$. But $\eta-\eta^{-1}$ is a nonzero integer multiple of $\sqrt{D_j}$, contradicting $T^{1/p}< l^{3/p}<\sqrt{D_j}$. There is no such root in $B_j$ either. If there were, the positive real root would belong to $B_j$, and the field it generates over $K_j$ would be real and normal since $B_j/K_j$ is abelian. Its conjugates would all be real, forcing the unique real root to belong to $K_j$. The cyclic translation group on the $m$-th roots must therefore have order $m$, since otherwise some $p$-th root would already lie in $B_j$.

By Bertrand's postulate $l\le 4A'm$. The entire section has finite order-two type, so Cauchy's bound at radius $\sqrt k$ gives $\log A\le\frac12 k\log k+O(k)$. Also $\log m=2\log(j!)+O(j)$ by summing $v_p(j!)\log p$, removing the fixed exclusions and possibly $j$ itself, and using Chebyshev's bound for the extra single powers. Hence $\log T\ll k\log k$ and $h_{\rm abs}(\epsilon_j^{1/m})=(\log\epsilon_j)/(2m)\le m^{-1/2+o(1)}$.

## Local calculation and the unramified layer

Outside $m$ the polynomial $X^m-\epsilon_j$ is étale on the integral ring since the constant is a unit. At $p\mid m$ the quadratic field is unramified or split. On either embedding into an unramified extension $U/\mathbf Q_p$ of degree at most two, let $\iota$ be the root of $X^2+1$ having the same residue as $\epsilon_j$. It exists by Hensel's lemma since $T\equiv0\bmod p$. The factorization $\epsilon_j T=(\epsilon_j-\iota)(\epsilon_j+\iota)$ gives
$$
                   v_p(\epsilon_j/\iota-1)=w_p .
$$
As $m$ is odd, $\iota$ is an $m$-th power in $\mu_4$. Thus we can use the principal unit $Z=\epsilon_j/\iota$.

Write $\ell=2a_p+1$, $h=\min(\ell,w_p-1)$, $c=\ell-h$. The [local radical calculation](../notes/2026-12-13-the-wild-inertia-and-absolute-discriminant-of-small-radicals-of-the-native-ordinary-moments.md) works over $U$. Indeed the prime-to-$p$ root of $Z$ is already in $U$ and $Z=u^{p^h}$ with $u$ principal. When $c>0$, $v_p(u-1)=1$, so $X^p-u$ shifted by one is Eisenstein. Its root field cannot be normal over $U$ since $[U(\mu_p):U]=p-1$. The field $U(\mu_m)$ and its compositum with every unramified extension are abelian over $U$. Consequently adjoining a $p^c$-th root of $u$ to $U(\mu_m)$ has degree $p^c$ and is totally ramified, since otherwise its unique degree-$p$ layer would be unramified. For $c=0$ the local extension is trivial. This proves (1) by (3).

The subgroups in (1) have pairwise coprime orders for distinct rational primes. In a cyclic group each of those orders specifies one subgroup even with multiple places above the same prime. Their product is the subgroup cutting out the maximal unramified intermediate field, proving (2) and the splitting assertion. For each fixed retained $p$ its inertia is eventually nontrivial precisely for $t_p<\infty$, and the exponent is nondecreasing after $p$ enters. Thus unboundedness of the number of distinct ramified primes is equivalent to the fixed-curve goal. This unboundedness is not proved here.
