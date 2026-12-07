# R2090 — 原二挠号判别式的四次尺度与全部合格 Cartan 深度

2026-12-07（台北），Astra-serre-272e3495-20261206。
冻结 82c1bbec840bc9d2e69d811be998b52cb159cb75，
blob df8e1641e1de29dfc8d46dbb873df3f00f2d6907，全文根审。

## 原命题

设 \(k\) 是原非 CM \(E/\mathbf Q\) 的二挠置换号域，
且 \(k\ne\mathbf Q,\mathbf Q(i)\)。置 \(D=|\operatorname{disc}k|\)、
\(T=k(i)\)。对原异常素数 \(\ell>37\) 的任意有限集合，
用 \(K_\ell\) 表示真正 Cartan 二次商域，
\(\ell^{b_\ell}\) 表示该原表示的最高整非裂正规化层。
全部结论保留 \(J=j(E)\) 的任意有理分母。

对任一 \(K\not\subset T\)，同商最高层积满足
\[
 \boxed{\Pi_K^2\ll_\epsilon D^{1/2+\epsilon},
        \qquad D\gg_\epsilon\Pi_K^{4-\epsilon}.} \tag{2090.1}
\]
令 \(L=T\prod_\ell K_\ell,\ G=\operatorname{Gal}(L/T)\)，
对 \(s\in G\) 定义
\(P_s=\prod_{\chi_{K_\ell}(s)=-1}\ell^{b_\ell}\)，则
\[
 \boxed{P_s^2\ll_\epsilon D^{1/2+\epsilon}\quad\text{一致于 }s.} \tag{2090.2}
\]
所有 \(K_\ell\not\subset T\) 的最高层总积 \(P_{\rm elig}\) 因而满足
\[
                     \boxed{P_{\rm elig}^2\ll_\epsilon D^{1+\epsilon}.} \tag{2090.3}
\]
两个合格号可同时取负，故其乘积仍享有 (2090.2) 的较强尺度。
三个以上号未必能同时负；例如第三个等于前两个的乘积时即不能。
(2090.3) 使用群平均，不暗设所有号独立。
所有常数均因 Siegel 留数下界而**未有效化**。

若 \(J=m/n\) 既约、\(n>0\)，令
\(B=\prod_{q\ge5,\ v_q(J-1728)>0\text{ odd}}q\)，则
\[
           \prod_{\substack{q\ge5\\q\mid D}}q
                =B\,\operatorname{sf}(n)_{\ge5}. \tag{2090.4}
\]
二三处因子有绝对界。平方分母时，(2090.1) 是
\(B\gg_\epsilon\Pi_K^{4-\epsilon}\)，没有三活动积的大小前提。
对 \(K=M=\mathbf Q(\sqrt{-3})\)，非退化的例外正是
\(k=M\) 或 \(k=\mathbf Q(\sqrt3)\)。
一般 \(K\subset k(i)\) 不在此定理内；
\(k=\mathbf Q,\mathbf Q(i)\) 的全支已由 R2065 处理。

## 共同留数和 Tate 污染为何可以同时支付

R1318 的真实惯性论证给
\(\operatorname{ram}_{\rm odd}K_\ell\subset\operatorname{ram}k\)。
root 已全文重读其原证明，含三处和最高层。
因此 \(L/\mathbf Q\) 是只在 \(2D\) 上分歧的初等二次扩张，
其角色数至多 \(2^{\omega(D)+O(1)}\)。

取 \(\zeta_T^{(6D)}\) 的非负系数 \(a(n)\)。
每个 \(G\) 角色的扭和有四个 Dirichlet 因子，
在每个 \(q\mid D,\ q\ge5\) 的导子总指数恰为二；
四个本原导子之积 \(\ll D^2\)。
四卷积 Burgess 论证在
\(Y\ge D^{1/2+\alpha}\) 给
\[
 \sum_{n\le Y}a(n)\psi(n)
 ={\bf1}_{\psi|_G=1}\mathcal RY+O(YD^{-\beta}),
 \qquad \mathcal R\gg_\gamma D^{-\gamma}.
\]
本条复用了 R2086 已核的四卷积技术，但检测的是原二挠号的分裂素，
而非三挠四循环；没有把两个真实号混换。
Fourier 反演产生每个指定 \(s\) 的正权质量
\(\gg\mathcal R X/|G|\)，\(X=D^{1/2+2\alpha}\)。

\(T\) 分裂的原潜好素 \(q\) 在二挠上为偶置换且 \(q\equiv1\pmod4\)。
三循环给奇迹；恒等给 \(a_q\equiv q+1\equiv2\pmod4\)。
因此 \(a_q\ne0\)，并可同时承载所有相应最高层。
潜乘分支却只给 \(\ell^{b_\ell}\mid q+1\)，不能无故剔除。

先取一个支持整数 \(n\le X\)，得 \(P_s\le X^{1+o(1)}\)，
因此其除数数可付 \(D^{o(1)}\)。
令 \(W(n)=\prod_{q\mid n,\ q\ {\rm split\ in}\ T}\gcd(P_s,q+1)\)。
大的 \(q>D^u\) 至多有界多个；若它们造成大的 \(W\)，某个
\(d\mid P_s,\ d>D^{c\eta u}\) 必整除 \(q+1\)。
进程倒数和给绝对固定幂节省，可以胜过 Siegel 损失。

小的 \(q\) 则按乘积贪切为 \(t\le D^{2u}\) 的块。
此时 \(X/t\) 仍在相同 Burgess 主项区，且
\[
 \sum_{\substack{n\le X\\t\mid n}}a(n)
 \ll4^{\omega(t)}\mathcal R X/t.
\]
这里**同一个** \(\mathcal R\) 保留下来，不能先把它丢成一个不可控常数。
取 \(\vartheta=M/\log\log D\)，对坏块用
\(\gcd(P_s,q+1)^\vartheta\) 的 Euler 乘积：
正项只有 \((\log\log D)^{C_M}\)，负项为
\(-cM\eta u\log D/\log\log D\)。
令固定 \(M\) 足够大，坏块总质量便小于
\(\mathcal R X/|G|\)；其留数直接相消。
于是某个支持 \(n\) 满足 \(W(n)\le X^\eta\)，剩余潜好部分受 Hasse 控制，
得 \(P_s\le X^{1/2+\eta+o(1)}\)。
对 \(s\) 平均 \(\log P_s\) 是 \(\frac12\log P_{\rm elig}\)，完成 (2090.3)。

本条只给变化 \(D\) 的必要下界；
尚无全原输入的 \(D\) 绝对上界，故不宣称已排孤立大异常素数。

## 完整冻结证明

### The fourth-power two-division discriminant and products of actual Cartan depths

Let $E/\mathbf Q$ be non-CM with rational $J=j(E)$. Write $k$ for the sign field of the permutation on the three nonzero points of $E[2]$, and assume it is a quadratic field different from $\mathbf Q(i)$. Set $D=|\operatorname{disc} k|$, $T=k(i)$, $\delta=\chi_k$, and $c=\chi_{-4}$. For each exceptional $\ell>37$, let $K_\ell$ be the actual quadratic nonsplit-normalizer quotient and $\ell^{b_\ell}$ its highest integral nonsplit-normalizer level. Use any finite collection of these primes. Products throughout use the actual levels of this single curve.

* For any actual $K\not\subset T$, the same-field product satisfies $\Pi_K^2\ll_\epsilon D^{1/2+\epsilon}$. In particular $D\gg_\epsilon\Pi_K^{4-\epsilon}$ for all rational $J$.
* More generally, let $L=T\prod_\ell K_\ell$ and $G=\operatorname{Gal}(L/T)$. For each $s\in G$, write $P_s=\prod_{\chi_{K_\ell}(s)=-1}\ell^{b_\ell}$. Uniformly in $s$ and the number of primes, $P_s^2\ll_\epsilon D^{1/2+\epsilon}$. This includes any two eligible sign fields, since two nonzero linear functionals on $G$ attain $(-1,-1)$ simultaneously, even if they coincide.
* For the product $P_{\rm elig}$ over all $\ell$ with $K_\ell\not\subset T$, one has $P_{\rm elig}^2\ll_\epsilon D^{1+\epsilon}$. Neither this bound nor the stronger compatible-sign bound involves the cubic support of $J$, its full denominator, or the discriminants of the projective three-division field. The constants in these assertions are ineffective.

For $J=m/n$ in lowest terms with $n>0$, the product of the prime factors $q\ge5$ of $D$ is exactly
$$ B\,\operatorname{sf}(n)_{\ge5},\qquad
 B=\prod_{q\ge5,\ v_q(J-1728)>0\text{ odd}}q. $$
Indeed $k=\mathbf Q(\sqrt{J-1728})$ and $(m-1728n,n)=1$. Here $\operatorname{sf}$ records odd valuations. The factors at $2,3$ in $D$ are bounded. For square denominators the same-field estimate therefore implies $B\gg_\epsilon \Pi_K^{4-\epsilon}$, with arbitrary cubic support. For $K=\mathbf Q(\sqrt{-3})$ this applies except when the nondegenerate $k$ is $\mathbf Q(\sqrt{-3})$ or $\mathbf Q(\sqrt3)$. If $\ell\mid D$, the away-from-$\ell$ radical satisfies $ B\operatorname{sf}(n)_{\ge5}/\ell\gg_\epsilon\ell^{3-\epsilon}$; if $\ell\nmid D$ there is no such loss.

## 1. Trace at a split prime

[R1318, §1](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) proves that every odd prime ramified in any $K_\ell$ ramifies in $k$, including residue characteristic three. The exceptional prime $\ell$ is itself unramified and inert in its own $K_\ell$. Thus $L/\mathbf Q$ is an elementary abelian $2$-extension ramified only above $2D$. Put $S=\{q:q\mid 6D\}$, and delete these rational primes throughout. The number of characters of $\operatorname{Gal}(L/\mathbf Q)$ is at most $2^{\omega(D)+O(1)}$, by writing each quadratic field as a square class with this prescribed support.

Let $q\notin S$ split in $T$, and choose an arithmetic Frobenius lift. Its permutation on $E[2]$ is even and $q\equiv1\bmod4$. At a potentially good $q$ preserve the same lift while passing to a finite totally ramified good-reduction extension, as in R1318, §2: modulo the kernel of inertia on an auxiliary prime-to-$q$ Tate module, the closed procyclic group generated by this lift maps isomorphically to the residue Galois group; its preimage gives the required extension. The resulting curve over $\mathbf F_q$ has an integer trace $a_q$. A three-cycle makes it odd. For the identity permutation full rational two-torsion gives $4\mid q+1-a_q$, hence $a_q\equiv2\bmod4$. In either case $a_q\ne0$ and $|a_q|\le2\sqrt q$. Such a $q$ cannot itself be exceptional for this curve, since a potentially supersingular curve with good reduction over the prime residue field has trace zero there for $q>3$ (R15, §6). For each actual $\ell$ with $\chi_{K_\ell}(q)=-1$, its highest integral outside-normalizer coset has trace zero, so $\ell^{b_\ell}\mid a_q$. The same $a_q$ works simultaneously. At a potentially multiplicative $q$, Tate semisimplification instead gives a common sign times $q+1$, so all these $\ell^{b_\ell}$ divide $q+1$. Such $q$ is again distinct from every exceptional prime by potential supersingularity there.

## 2. Uniform Burgess estimate in the compositum

Write $a(n)$ for the nonnegative coefficients of
$$
 \zeta_T^{(S)}(z)
 =L^{(S)}(z,1)L^{(S)}(z,c)L^{(S)}(z,\delta)L^{(S)}(z,c\delta).
$$
These count integral ideals of norm $n$ away from $S$. At a split prime they have $a(q^e)=\binom{e+3}3$; at any other undeleted prime $a(q^e)=0$ for odd $e$, since the residue degree in $T$ is two. In particular $a(n)>0$ implies that the rational Artin symbol of $n$ in $L/\mathbf Q$ belongs to $G$. Also $a(n)\le d_4(n)$.

Each character of $G$ extends to a quadratic character $\psi$ of $\operatorname{Gal}(L/\mathbf Q)$. Different extensions give the same values on these supported integers. The twisted coefficients have four Dirichlet factors with primitive characters
$$ \psi,\quad \psi c,\quad\psi\delta,\quad\psi c\delta. $$
Only the trivial restriction to $G$ has a principal factor. At odd $q\ge5$ ramified in $\delta$, multiplying by $\delta$ interchanges the two inertia characters and $c$ is unramified. The four conductors thus have local product $q^2$, regardless of $\psi$. At every other such prime all four are unramified by R1318. The bounded conductors at $2,3$ give total conductor product $O(D^2)$ and each individual conductor $O(D)$. This is where retaining the actual common two-division discriminant matters.

Here are the uniform sharp sums used below. Fix $\alpha>0$ small; for $D^{1/2+\alpha}\le Y\le D^2$, there is $\beta=\beta(\alpha)>0$ such that
$$
 \sum_{n\le Y}a(n)\psi(n)
 ={\bf1}_{\psi|_G=1}\,\mathcal R Y + O_\alpha(YD^{-\beta}),\qquad
 \mathcal R=\mathop{\rm Res}_{z=1}\zeta_T^{(S)}(z)\gg_\gamma D^{-\gamma}
 \quad(\gamma>0).                                                     \tag{1}
$$
For a nonprincipal factor of conductor $Q_i$ truncate its variable at $U_i=Q_i^{1/4}D^{\alpha/12}$. The cubefree Burgess estimate, with the fixed $2$-part separated into progressions, gives the partial sum beyond this scale a power saving in $D$. In detail, after deleting $S$ its partial sums up to $t$ are $O_{r,\xi}(\tau(\prod_{q\in S}q)Q_i^{(r+1)/(4r^2)+\xi}t^{1-1/r})$. Take fixed $r>24/\alpha$ and then small $\xi$ to save $D^{-\beta'}t$ for $t\ge U_i$, and $D^{-\beta'}$ on the $1/n$ tail by partial summation. Bounded conductor uses periodic cancellation. The divisor sum from deleting $S$ is applied at the actual lengths $t/d$, without a lower threshold on those lengths. The product of all four cutoffs is $O(D^{1/2+\alpha/3})$. Partition tuples by their first long nonprincipal coordinate. Its two endpoint sums cost $O(YD^{-\beta'}\log^3(2Y))$ after the other coordinates are summed. With all four factors nonprincipal the all-short box has volume $O(D^{1/2+\alpha/3})$. With a principal variable, count it with main coefficient $\prod_{q\in S}(1-1/q)$ and error $O(2^{|S|})$ per short triple, then restore the three harmonic tails. This proves (1); its lower bound uses Siegel for the two varying real quadratic characters and the positive fixed $L(1,c)$, with the deleted Euler factors costing $D^{o(1)}$. [Burgess original estimate](https://doi.org/10.1112/plms/s3-13.1.524). [Previous four-convolution proof with a different three-division detector](R2086-fourth-power-conductor-scales-from-the-original-cubic-and-four-cycle-detectors.md).

Put $X=D^{1/2+2\alpha}$. Finite Fourier inversion now gives, uniformly in every $s\in G$,
$$
 \sum_{n\le X:\,{\rm Fr}(n)=s} a(n)
 =\mathcal R X/|G|+O_\alpha(X D^{-\beta})
 \ge \mathcal R X/(2|G|)                                                \tag{2}
$$
for sufficiently large $D$. The absolute sum of the Fourier weights is one. Here $|G|\le \exp(C\log D/\log\log D)$ and $\mathcal R\gg_\gamma D^{-\gamma}$ for every fixed $\gamma>0$.

## 3. One supported integer and its Tate divisors

For any $n$ counted positively in (2) and every $\ell\mid P_s$, some $q\mid n$ satisfies $\chi_{K_\ell}(q)=-1$ with $v_q n$ odd. Such $q$ splits in $T$ by §2. Assign $\ell^{b_\ell}$ to one such $q$. The product assigned to $q$ divides the same $a_q$ or $q+1$ of §1. It follows first that $P_s\le\prod_{q\mid n}(q+1)\le X^{1+o(1)}$ (for good traces use $2\sqrt q\le q+1$). For a second use of (2) set
$$ W(n)=\prod_{\substack{q\mid n,\ q\ {\rm split\ in}\ T}}
                 \gcd(P_s,q+1), $$
over distinct primes. This dominates the entire assigned potentially multiplicative product. We prove that for any fixed $\eta>0$ a positively counted $n$ in (2) can be chosen with $W(n)\le X^\eta$. Including good primes in this upper bound is harmless.

Let $u=\alpha/4$. There are at most $O(1/u)$ prime divisors $q>D^u$ of $n$. If they contribute over $X^{\eta/2}$ to $W(n)$, then at least one such $q$ has a divisor $d\mid(P_s,q+1)$ exceeding $D^{c_1\eta u}$ with an absolute $c_1>0$. The reciprocal sum over all these $q$ is at most $D^{-c_1\eta u+o(1)}$ by summing $\ll\log(2X)/d$ on each progression $q\equiv-1\bmod d$ over $d\mid P_s$. The total $a(n)$-weight of all multiples of these split primes is $\ll X\log^3(2X)D^{-c_1\eta u+o(1)}$, using $a(n)\le d_4(n)$. This is $o(\mathcal R X/|G|)$ by (1).

Otherwise a bad $n$ has small split primes $q\le D^u$ contributing over $X^{\eta/2}$. Group these distinct primes greedily into blocks, closing each block when its product first exceeds $D^u$; each block then has product $\le D^{2u}$, and all but the last have product $>D^u$. Since $n\le X$, some squarefree block product $t\le D^{2u}$ has
$$ \prod_{q\mid t}\gcd(P_s,q+1)>D^{c_2\eta u} $$
for an absolute $c_2>0$. For every such $t$, all prime divisors split in $T$, so $a(tm)\le4^{\omega(t)}a(m)$, including when $m$ itself contains factors of $t$. Since $X/t\ge D^{1/2+\alpha}$, the **untwisted** estimate (1) yields
$$ \sum_{n\le X,\ t\mid n}a(n)\ll 4^{\omega(t)}\mathcal R X/t.         \tag{3}$$
Thus the same possibly small Siegel residue stays in the comparison at these many small primes.

For completeness set $\vartheta=M/\log\log(10D)$, with $M$ fixed for now. The total of $4^{\omega(t)}/t$ over the bad blocks is at most
$$
 \exp\left[-c_2\eta u\,\vartheta\log D+
     \sum_{q\le X}\frac{4\gcd(P_s,q+1)^\vartheta}{q}\right].
$$
The prime sum is $O_M((\log\log(10D))^{C_M})$. Indeed expand $\gcd(P_s,q+1)^\vartheta\le \sum_{d\mid(P_s,q+1)}d^\vartheta$. The reciprocal Brun–Titchmarsh bound on $q\equiv-1\bmod d$ is $\ll\log\log(10X)/\varphi(d)$, paying the terms below $2d$ directly. For $d=1$ this is the ordinary prime harmonic bound. The Euler factors of $\sum_{d\mid P_s}d^\vartheta/\varphi(d)$ at $\ell\le(\log D)^2$ are $1+O_M(1/\ell)$ for sufficiently large $D$ since $\ell^\vartheta\le e^{2M}$ and $\vartheta<1/2$; bounded small primes can be absorbed in an $M$-dependent constant. For larger $\ell$, the product stays bounded because $\log P_s=O(\log D)$ and $\ell^{-1+\vartheta}\ll(\log D)^{-2+o(1)}$. This is the divisor estimate used for the all-field Tate sieve in [R2045](R2045-all-original-cartan-depths-and-the-simultaneous-tate-prime-sieve.md); here (3) is additionally required because the class-field residue can be ineffective.

Choose $M$ large depending on $\eta,u,C$, where $C$ bounds $\log |G|$ in (2). The total weight removed using (3) is $o(\mathcal R X/|G|)$. Together with the large-prime case this proves the asserted choice of $n$. The potentially good assigned powers for this $n$ have product at most $\prod_{q\mid n}2\sqrt q\le X^{1/2+o(1)}$, uniformly since $2^{\omega(n)}=X^{o(1)}$ for $n\le X$. Consequently $P_s\le X^{1/2+\eta+o(1)}$. Letting $\alpha,\eta$ be sufficiently small in terms of the requested exponent proves $P_s^2\ll_\epsilon D^{1/2+\epsilon}$.

Each eligible sign is a nontrivial functional on $G$ and equals $-1$ on exactly half its elements. Hence $\max_s\log P_s\ge \frac12\log P_{\rm elig}$. This proves the last assertion. For bounded $D$ only finitely many eligible fields $K$ occur by their ramification support. For each pair $(k,K)$ choose one prime $q>3$ split in $T$ and inert in $K$, which exists by the quadratic progression theorem. The good and Tate alternatives of §1 both give $\Pi_K\le q+1$. The product over the finitely many possibilities supplies the constant in this bounded range, including all depths.

## 4. Coverage

The old (AS.1) gives a fully effective single-prime $D\gg p^2/\log^4 p$. The proof above allows the ineffective constant in Siegel's theorem and gives the fourth-power scale for every actual eligible sign. The only excluded nondegenerate $K$ are the imaginary quadratic subfields of $k(i)$: for imaginary $k$ these are $k$ and $\mathbf Q(i)$; for real $k$ these are its imaginary mirror and $\mathbf Q(i)$. The degenerate signs $k=\mathbf Q,\mathbf Q(i)$ were already excluded for all sufficiently large original primes by [R2065](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md). No fixed upper bound on $D$ is known for arbitrary original curves; these estimates leave the isolated large-discriminant prime open.
