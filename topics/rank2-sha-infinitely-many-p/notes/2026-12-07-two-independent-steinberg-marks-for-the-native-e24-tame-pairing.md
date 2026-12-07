# Two independent Steinberg inputs with the original $E_{24}$ tame unit

Let $K=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$, $\delta=1+2\omega$, and $E':y^2=x^3-648$. Use the rational function $W=y^2/x^3$ and the signed divisor $m=\operatorname{div} U$ of [the original unit](2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md). Its six multiplicities on the $2592$ primitive $72$-marks are $(2,1,-1,-2,-1,1)$. Thus $m_{-T}=-m_T$, $U(O)=1$, $U(-P)=U(P)^{-1}$, and the full translations by either $E'[2]$ or $E'[\delta]$ sum to zero on $m$. Write $[f](P)=\prod_T f(P-T)^{m_T}$. The quotient map $W:E'\to\mathbf P^1$ has group $\mu_6$. Braces are additive Milnor symbols. All equations of symbols below also hold after the norm-residue map, at any finite coefficient depth.

## The same mark and the determinant

Take $z=2W/3$ and $g=(1-2z)/(1-z)$. With $R$ the orbit representative of [the rank-one fibre](2026-12-07-the-rank-one-steinberg-fibre-and-its-primitive-valuations-for-e24.md), one has
$$
 [z]=U,\qquad [1-2z]=U^3,\qquad [1-z]=U^3\prod_{\epsilon\in\mu_6}U(P-\epsilon R).
$$
The last numerator has its six simple zeros at $W(R)=3/2$. The pole sum contributes $3m$ since $\operatorname{div}_\infty W=3([E'[\delta]]-[O])$. For the middle identity the zeros over $W=3/4$ contribute zero by the $\delta$-trace. Evaluation at $O$, grouping opposite marks, fixes the scalars. Subtracting the two Steinberg relations for $z$ and $2z$, **before** summing the marks, gives
$$
 \sum_T m_T\{z(P-T),g(P-T)\}=-3\{2,U(P)\}.                       \tag{1}
$$
At a good inert $p>7$ and $P$ a primitive $p$-point, $-1$ in local CM inertia fixes the $p$-power roots of unity (its determinant is $1$) and negates this symbol. Its local Hilbert symbol is therefore zero. The same assertion holds on higher CM torsion levels with the order-two Teichmüller action. This includes all depths after adjoining the needed roots of unity. For integral level one can alternatively use local Tate duality on $H^2(L,\mu_{p^k}^{\otimes2})$.

## A second mark and an arbitrary radial zero

Fix $n=7$, an integer prime to $72$ with $[n]_*m=w(n)m$, $w(n)=\pm1$. The same proof works for any such $n$. Choose $Q\in E'[n]$, $a\in72\mathcal O_K$ nonzero, and $c\in\mathcal O_K$ with $c$ and all $c-\epsilon a$ nonzero. Put $X=[c]P-T+B$, $Y=[a]P+Q$, where $B$ ranges over **all** of $E'[n]$. Write $f=W-r$ with $r$ constant. For the identity normalized at $O$ choose $r$ so $f(Q)$, $f(B-T)$ are finite and nonzero. The choices $r=0,3/2$ work for the primitive seven-marks used below. The normalized rational-function identity is
$$
 Z_{a,c}(P):=\prod_{T,B}\left(1-\frac{f(X)}{f(Y)}\right)^{m_T}
 =\left(U([nc]P)^3\prod_{\epsilon\in\mu_6}U([n(c-\epsilon a)]P)\right)^{w(n)}. \tag{2}
$$
In particular the left side is independent of *both* $Q$ and $r$. Indeed $1-f(X)/f(Y)=(W(Y)-W(X))/f(Y)$, and $\sum_Tm_T=0$. The diagonal on $\mathbf P^1\times\mathbf P^1$ pulls back under $W\times W$ to the sum of the six graphs of $\epsilon$ with their intersection multiplicities. The polar divisors are the poles of $W(X)$ and $W(Y)$; every $Y$-only term has zero signed sum. In the graph terms $B\mapsto B-\epsilon Q$ permutes $E'[n]$, and $\sum_{T,B}m_T[T-B]=[n]^*[n]_*m$. The pole of $W(X)$ contributes $+3$ times the same divisor at $[c]P$ by the full $\delta$-trace. At $O$ each pair $(T,B),(-T,-B)$ gives inverse factors, since $W$ is even. There is no diagonal collision there because $nT\ne0$ and $nB=nQ=0$. This proves (2) with scalar one.

For any integer coefficients $d_Q$, put $V_r(P)=\prod_Q f(P+Q)^{d_Q}$. The Steinberg identity for $f(X)/f(Y)$ minus the one for $f(X)$ gives the exact global formula
$$
 \sum_{Q,T,B} d_Qm_T
 \left\{ f(X),\frac{1-f(X)/f(Y)}{1-f(X)}\right\}
 =\{V_r([a]P), Z_{a,c}(P)\}.                                      \tag{3}
$$
One can then extend linearly to the unramified $p$-coefficient ring, reducing the exponents at finite depth. There is no pairing of the two independently *averaged* slots on the left. Both $Q$ and $B$ are necessary in (3).

Let $P_m$ be a generator of $E'[p^m]$, $p\nmid 6n$, and $A_m=\mathcal O_K/p^m$. Take $a$ invertible modulo $p$, and vary $c$ through $A_m$. The exclusions on the characteristic-zero lifts of $a,c$ can always be arranged and do not change their action on $P_m$. All sufficiently large $p$ allow termwise specialization for $r=0,3/2$: a fixed finite divisor can meet a point with nonzero $p$-part only for finitely many $p$, and when $cP_m=0$ the fixed $B-T$ have primitive $72$-part. For $r=0$ the finite $1-f(X)=0$ fibre is $O$; for $r=3/2$ and $cP_m=0$ use the rational torsion-fibre test in the previous note or omit the auxiliary denominator $1-f(X)$ by using the single Steinberg relation for $f(X)/f(Y)$ in (3). In that version the left side is $\sum d_Qm_T\{f(X),1-f(X)/f(Y)\}$ and has the identical right side. A diagonal collision at torsion would imply simultaneously $c=\epsilon a\bmod p^m$ and $B-T=\epsilon Q$, the latter being impossible.

For fixed $a$ the results on the right of (3), as a function of $c$, are the additive convolution
$$
 w(n)\left(3+\sum_{\epsilon\in\mu_6}\tau_{\epsilon a}\right)K_a(c),
 \qquad K_a(c)=\{V_r([a]P_m),U([nc]P_m)\},\quad
 (\tau_bK)(c)=K(c-b).                                              \tag{4}
$$
The operator in parentheses is a unit of $\mathbf Z_p[A_m]$. Its augmentation is $9$ and the augmentation ideal modulo $p$ is nilpotent for the finite $p$-group $A_m$. Thus all $K_a(c)$ are recovered at **the same integral depth**. Varying the two parameters independently allows the two multiplicative Teichmüller idempotents to be imposed separately, including the complementary types $(p,1)$ whose product is the determinant. The specialization $nc=p^{m-1}$ retains the original first-layer unit $U([p^{m-1}]P_m)$ while the first argument stays in the full $m$-th division field. These statements include the zero residue of $c$ via $U(O)=1$.

## What can be detected away from $p$

Let $e_i=(p^2-1)^{-1}\sum_\alpha\widetilde\alpha^{-i}\sigma_\alpha$ on the first layer, $\sigma_\alpha S=[\alpha]S$. The [all-inert comparison, (3)](2026-12-07-the-complete-rational-e24-coupling-on-all-inert-primes.md) also identifies the projected *global* Kummer units. Indeed, cancel $p/\pi$ from the first local coordinate: the ratio between its two projected logarithms is a nonzero algebraic number, a product of Teichmüller roots and $(25+\langle5\rangle_{\rm T})/2592$ up to sign. This scalar is a $p$-adic unit for $p>7$. Every idempotent coefficient is algebraic as well. All of the underlying algebraic numbers are units at the chosen $p$-place: $U$ is regular and invertible in the $O$-tube. Choose a basis modulo torsion of the finitely generated multiplicative group of these numbers. The corresponding logarithms are independent over $\mathbf Q$, since any product of these local units with zero logarithm is a root of unity. Their logarithms are independent over $\overline{\mathbf Q}$ by [Brumer, On the units of algebraic number fields, Thm. 1](https://doi.org/10.1112/S0025579300003703). Hence the linear identity of logarithms is the same identity in the global multiplicative group tensored with algebraic coefficients. Passing back to the $p$-adic integral character lattice is valid since the displayed coefficients are integral and its torsion-free quotient embeds in its rationalization. The $p$-power roots of unity in the division field carry the determinant, killed by $e_1,e_p$. The corresponding conjugate statement follows by applying coefficient Frobenius to the equality. In particular the [finite Gras bound](../results/R1250-three-global-tame-digits-and-the-coupled-fifth-local-digit.md) implies for $i=1,p$ that $e_iU(S)$ is globally $p^3$-divisible whenever the whole usual primary group is infinite. This remains so under scalar extension. Consequently any nonzero $p^3$-Hilbert symbol in (4) of that native argument at a place containing $\mu_{p^3}$ is a sufficient test.

The affine freedom in (2) allows the independent first argument to be genuinely ramified outside $p$. Take $r=3/2$, $\lambda=3+\omega$ of norm $7$, and $Q_0$ a generator of $E'[\lambda]$. Fix the field containing $R$, $E'[72]$ and $E'[7]$. For all sufficiently large inert $p$, Streng's primitive-divisor theorem at the ideal $(\lambda p)$ supplies a good prime $\mathfrak l\nmid 6np$ with $\operatorname{Ann}_{\mathcal O_K}(\bar R)=(\lambda p)$, exactly as in [the valuation proof](2026-12-07-the-rank-one-steinberg-fibre-and-its-primitive-valuations-for-e24.md). Choose $Q_0,S$ by the decomposition $\bar R=\bar Q_0+\bar S$. Replacing either generator by a unit only reindexes the corresponding labels. With $\nu=v_{\mathfrak l} B_{(\lambda p)}$, heights and $\#\mathcal O_K\bar R=7p^2$ give $0<\nu=O(p^2/\log p)<p^2$. Reduction is étale on both marked groups. Put $d_t=u_\lambda(t)^{-1}$, where $u_\lambda:(\mathcal O_K/\lambda)^\times\to\mu_6$ is the inverse of reduction, and
$$
 V_{3/2}(P)=\prod_{t\ne0}\left(W(P+[t]Q_0)-3/2\right)^{d_t}.
$$
For $\alpha\in\mathbf F_{p^2}^\times$, the simple zero at $\epsilon R$ meets $[\alpha]S+[t]Q_0$ exactly when $\alpha=\epsilon$ and $t=\epsilon\bmod\lambda$. Its order is $\nu$, since $[\lambda p]$ is étale at $\mathfrak l$; poles are disjoint. Thus at the chosen place
$$
 v_{\mathfrak l}(e_pV_{3/2}(S))
 =\frac{\nu}{p^2-1}\sum_{\epsilon\in\mu_6}\epsilon^{-p}\epsilon^{-1}
 =\frac{6\nu}{p^2-1}.                                               \tag{5}
$$
Here the projection and weights are taken in the specified unramified coefficient ring. This is a ramified instance of the first slot of (4); its second slot is **still the unshifted original $U$**, by (2). Both first-layer slots can be used in a field with the requisite roots of unity. At this good prime its extension by $p$-power roots of unity is unramified; its residue degree can reduce the depth actually seen by a residue symbol and must be retained.

For clarity, in any such local field with residue size $N$, the prime-to-residue-characteristic $p^k$-Hilbert symbol of a first argument of valuation $v$ and a unit $u$ is $\bar u^{\pm v(N-1)/p^k}$ under the usual identification of roots of unity, extended bilinearly to the projected coefficients. In (5) this involves the **actual** residue of $e_1U(S)$. A positive valuation of the first argument does not establish nonvanishing of that residue symbol. For $r=0$ the two global-unit arguments may instead have zero local symbols away from $p$. Global reciprocity then imposes the sum of the local invariants at the places over $p$; at a unique such place the invariant is zero. Neither the separation of the two characters in (4) nor the primitive valuation in (5) proves the required horizontal nonvanishing.
