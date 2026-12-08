# R1 — Exact deep native residue blocks for the two actual norm lifts

**Proved intermediate result, not the infinite-study-prime assertion.** We examine the actual depth-two sources of 93e R32 and the norm-lift identity of 7ad39bf3, at native truncations beyond the shallow cyclic range. There is a precise obstruction to extending the earlier common-polynomial-unit argument, and an exact residue image formula. The result is about the original sources, not arbitrary replacement rows.

## 1. Setup and precise statement

Let $p\ge5$ be a good split study prime, $\mathcal O$ the completed unramified coefficient ring, $k=\mathcal O/p$, $b$ the same integral topological generator of $\mathbf Z_p^\times$, and $\iota:\widehat{\mathbf G}_m\to\widehat E$ the original integral isomorphism for $E:y^2=x^3-x$. Use the original $g_d=Y_{2,d}=\Delta_b^{-2}f_d$ for $d=137,219$. We use the integral inverse and the row-dependent norm identity already registered in 46fab499cfa58a69cb87482e519ea0d18d93b64f, and the norm-lift reconstruction in 7ad39bf3683ddebd0c526a290905ffa601e189c2. These arithmetic inputs are not independently reproved here. In particular the same original connected CM exponent $\pi\in p\mathbf Z_p^\times$ is used for both rows and $\kappa_d=(p/d)/\bar\pi\in\mathcal O^\times$. The notation $(p/d)$ is the quadratic Jacobi character of the original row.

For $n\ge1$, set $H=(p^n-1)/2$, $h=(p-1)/2$, $m=H/h=(p^n-1)/(p-1)$. Let $R$ be the tame-invariant part of the centered native jet $u\mathcal O[u]/u^{H+1}$, where $u=1/x$. Put $T=\Delta_b|_R$ and $S=[\pi]^*|_R$. Let $G_d$ be the projection of the actual $g_d$ into $R$. For $t\ge1$ use $B=R/T^tR$ and $Q=\mathcal O[T]G_{137}+\mathcal O[T]G_{219}$ **in** $B$.

Let $F_d(Z)=\int_{\mathbf Z_p^\times}(1+Z)^{\ell_b(x)}d\nu_{g_d}^\times(x)$ be exactly the unit Mellin series of 7ad39bf3, with $\ell_b(x)=\log_p(x^{p-1})/\log_p(b^{p-1})$. Write $L_s=\min(t,p^{n-1-s})$ for $0\le s<n$, and $L_1=0$ when $n=1$. Define $a_d=\min(L_0,\operatorname{ord}_Z\overline F_d)$, including order infinity for the zero series. Then
$
\boxed{\dim_k\operatorname{im}(Q\to B/pB)=L_0-\min(a_{137},a_{219})
+\mathbf1_{\bar\kappa_{137}\ne\bar\kappa_{219}}
\max(0,L_1-\max(a_{137},a_{219})).} \tag{1}
$
The ambient dimension is $\sum_s L_s$; the integral length is $t(m+v_p(m!))$. The image dimension in (1) is at most $2t$, independently of the number of shells. It is **not** asserted to equal the full integral length of $Q$, nor even $\dim Q/pQ$. The formula keeps the two actual sources and their own norm signs.

## 2. Native change of coordinate and decomposition

Let $w=-x/y$ be the elliptic parameter. Then $w^2=u/(1-u^2)$; this gives a formal invertible integral change between $w^2$ and $u$. Negation sends $w$ to $-w$. Since 2 is invertible, the even centered $w$-jets of degree at most $2H$ are exactly the native centered $u$-jets. Under $\iota$, all tame dilations act as $X\mapsto (1+X)^\omega-1$ for $\omega\in\mu_{p-1}$. Tame invariance includes negation, and taking its invariants commutes with reduction modulo $p$, by the averaging idempotent. Thus $R/pR$ is exactly the tame-invariant augmentation ideal of $k[X]/X^{p^n}$, not an artificially enlarged module.

In characteristic $p$ this ring is the group algebra of the additive cyclic group $\mathbf Z/p^n$: $g_a=(1+X)^a$ for $0\le a<p^n$ is its basis, $g_a g_b=g_{a+b}$, and $(1+X)^{p^n}=1$. The centered ideal has basis $g_a-1$, $a\ne0$. The action of any $c\in\mathbf Z_p$ is $g_a-1\mapsto g_{ca}-1$, with indices reduced modulo $p^n$; the identity for arbitrary $c$ follows by taking integral approximations or the characteristic $p$ binomial identity.

Nonzero residues have valuation $s=0,\ldots,n-1$. Their tame orbits are indexed by the cyclic principal-unit quotient of size $p^{n-1-s}$, since $b$ topologically generates. Put
$
e_{s,j}=(p-1)^{-1}\sum_{\omega\in\mu_{p-1}}
(g_{p^s\omega b^j}-1),\quad j\in\mathbf Z/p^{n-1-s}.
$
These are a basis of the invariants, and $T e_{s,j}=e_{s,j+1}-e_{s,j}$. Consequently, writing $e_s=e_{s,0}$,
$
R/pR=\bigoplus_{s=0}^{n-1} k[Z]/Z^{p^{n-1-s}}\,e_s,\qquad Z=T. \tag{2}
$
Indeed $1+Z$ is the cyclic shift on each orbit module, so its defining relation is $(1+Z)^{p^{n-1-s}}-1=Z^{p^{n-1-s}}$. Quotienting by $T^t$ gives the stated blocks of length $L_s$ in $B/pB$.

The characteristic-zero invariant logarithm coordinate diagonalizes $T$ on $R\otimes\operatorname{Frac}(\mathcal O)$, with eigenvalues $b^{k(p-1)}-1$, $1\le k\le m$; the coordinate change is used only over the fraction field. Since $b$ is a generator, $v_p(b^{p-1}-1)=1$. The elementary lifting-the-exponent identity for odd $p$ then gives $v_p(b^{k(p-1)}-1)=1+v_p(k)$. Hence $T$ is injective on $R$ and the length of $R/T^tR$ is the determinant valuation $t(m+v_p(m!))$. No cyclicity over $\mathcal O$ is used.

## 3. Exact norm-lift coordinates on every shell

Write $\pi=pv$ with $v\in\mathbf Z_p^\times$, $c=\ell_b(v)$. The connected map $S$ sends $e_{s,j}$ to $e_{s+1,j+c}$ for $s<n-1$, reducing the index in the target cycle; it sends the last shell to zero. This follows immediately from the group-algebra description of multiplication by $\pi$. In particular $S^n=0$ modulo $p$, and on the integral finite jet $1-\kappa S$ is invertible, via its convergent geometric inverse.

Let $e_0$ also denote the integral centered Amice transform of the normalized tame orbit of the unit 1, transported to the native jet. Its reduction is the first vector of (2). The norm lift of that orbit is $(1-\kappa S)^{-1}e_0$. Norm-lift equivariance and the unit-measure reconstruction of 7ad39bf3 give the **integral** formula on this entire jet:
$
G_d=F_d(T)(1-\kappa_d S)^{-1}e_0. \tag{3}
$
To justify the use of the formal series, $T$ is nilpotent modulo $p$ by (2) and so substitution converges in the finite integral lattice. For Dirac unit masses the tame projection of the lift is obtained by the action of $b^{\ell_b(x)}$ on $e_0$, followed by the norm lift; finite linear combinations of residue-coset masses approximate any integral measure on continuous tests. This gives (3) without the existence of a cyclic generator for $R$.

Modulo $p$, the geometric series stops after $n$ terms and $S^se_0=(1+T)^{sc}e_s$. Thus in the precise quotient $B/pB$, the two actual row classes are
$
\big(\bar\kappa_d^s(1+Z)^{sc}\bar F_d(Z)\bmod Z^{L_s}\big)_{0\le s<n}. \tag{4}
$
The factors $(1+Z)^{sc}$ can be removed by a *common* block-diagonal automorphism, independent of $d$. The row-dependent constants $\bar\kappa_d^s$ cannot be discarded.

## 4. Exact joint image length

Work after the common block-diagonal automorphism. Let $A=k[Z]/Z^{L_0}$ and $I_d=(\bar F_d)\subset A=(k[Z]/Z^{L_0})$. Thus $I_d=Z^{a_d}A$. The joint image in (4) consists precisely of vectors $(\bar\kappa_{137}^s f+\bar\kappa_{219}^s g\bmod Z^{L_s})_s$ with $f\in I_{137}$, $g\in I_{219}$. Projection onto shell zero has image $I_{137}+I_{219}$, of dimension $L_0-\min(a_{137},a_{219})$.

In its kernel $g=-f$ in $A$, with $f\in I_{137}\cap I_{219}=Z^{\max(a_{137},a_{219})}A$. If the two constants are equal all the other components vanish. If they differ and $n\ge2$, shell one is $(\bar\kappa_{137}-\bar\kappa_{219}) f\bmod Z^{L_1}$, with nonzero coefficient. Its vanishing implies all later shells vanish because $L_s\le L_1$. The kernel dimension is therefore $\max(0,L_1-\max(a_{137},a_{219}))$. For $n=1$ there are no additional shells. This proves (1), including the case of zero original series, and proves the bound $2t$.

For $t=2,n\ge3$ the two leading blocks have length two. When the signs differ, the dimension is exactly $(2-a_{137})+(2-a_{219})$; when they agree it is $2-\min(a_{137},a_{219})$. In the special case $n=2,t=2$, the second block has length one; its extra contribution is one if both constant moments are nonzero and the signs differ, zero otherwise. Further shells at fixed $t$ give no new residue-image dimensions once $p^{n-2}\ge t$. Among all good split primes without additional study restrictions, the two signs differ on half the primes: their ratio is the nontrivial quadratic Jacobi character modulo $137\cdot219=30003$, whose modulus is odd, and the congruence $p\equiv1\bmod4$ is independent by CRT. Dirichlet's theorem in arithmetic progressions in its prime-counting form gives the claimed relative density. This statement is about signs only; it does not assert any nonvanishing of the actual moments, or the same half density inside an arbitrary more restricted progression.

## 5. Consequences and the limit of this calculation

At $n\ge2$, (2) has $n$ nonzero Jordan blocks, so the native lattice cannot be generated by a single vector over $\mathcal O[T]$: its reduction modulo $(p,T)$ has dimension $n$. Even the single norm lift of the tame Dirac orbit has nonzero second shell (since $\kappa$ is a unit); it does not belong to the cyclic submodule generated by the unlifted orbit modulo $p$. Thus the argument of 7ad39bf3 stripping a norm factor as a unit polynomial in $T$ is valid in its stated shallow cyclic range, but cannot be transferred verbatim to all native jets. Equation (4) supplies the exact replacement at the residue level. A single row's lift still commutes with $T$ and is an invertible endomorphism; this does not make the two different endomorphisms the same, or imply that their joint spans are unchanged.

Multiplication by $T^t$ identifies the actual inverse-layer superlattice quotient, built from $T^{-j}G_d$ for $1\le j\le t$, with $Q$: $T^t T^{-j}G_d=T^{t-j}G_d$, and $T^tR$ is the base. Equation (1) computes exactly its image in the ambient first residue quotient. In particular it is a lower bound on its full length, not an upper bound for the full determinant denominator. It cannot be substituted into a product-formula upper budget. At $t=2$, simultaneous usual-primary infinity forces both actual $F_d$ to be divisible by $Z^2$ by the registered R32 comparison. Then the exact integral (3) makes $Q=0$, not just its residue image zero, at every cutoff. Thus increasing the number of valuation shells gives no additional independent first-residue obstruction to that simultaneous failure. To obtain the infinite-prime conclusion, one must prove nonvanishing for the original moment or another original class, not assume that the number of ambient residue blocks forces the actual two-source image to grow.

Sources: the complete R32 (46fab499cfa58a69cb87482e519ea0d18d93b64f); 7ad39bf3683ddebd0c526a290905ffa601e189c2 §§1–4 (norm lift and shallow exact ideal). R50 pooled bivariate results and earlier shell-rank comments are not being reproved; this statement concerns the original univariate native jet $u=1/x$ at the precise cutoffs above, both original norm factors, and the actual image in $R/(p,T^t)$. No new external conjecture, probability model, changed local condition or finite-prime certificate is used. Both original goals remain open.
