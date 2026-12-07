# R2105 — 原立方 \(c_6\) 的唯一辅助谱、分裂素与必需的大分歧接触

## 1. 全部原分母和全部实际Cartan域

设 \(E/\mathbf Q\) 非CM，\(J=m/n\) 既约、\(n>0\)，且 \(c_6(E)\in\mathbf Q^{\times3}\)。此条件不依赖有理微分或二次扭。若 \(p>37\) 真异常，\(K\) 是这一原曲线、这一原素数的实际非分裂Cartan商，则同时有：

1. \(n>1\)，且 \(p\equiv2\pmod3\)。所以整个立方 \(c_6\) 分支在所有 \(p\equiv1\pmod3\) 已排。
2. \(5,7,11,13\) 都在 \(K\) 分裂，\(3\) 不惰。\(5\) 上方每个素理想的精确类阶至少为 \(6\)；因此类数不超过 \(5\) 的全部原商分支已排。
3. 同一 \(J\) 产生一条真正的 Bennett–Skinner Frey 曲线，其模 \(p\) 系统与唯一层 \(24\) 权二新形同构。这个辅助系统有自己的原曲线，未把它等同于 \(E[p]\)。
4. 必有 \(q\ge17,\ q\ne p\) 在 \(K\) 分歧，且它在下述同一立方接触坐标 \(b\) 中具有正奇赋值。每个这样的素数满足同一辅助迹比较。
5. 若原分子 \(m\) 还是带号立方，则 \(p\equiv11\pmod{12}\)，并且至少有一个上述真分歧素数
\[
              q\ge p^2/4;
 \qquad q\equiv2\pmod3\text{ 时更有 }q\ge p^2.               \tag{2105.1}
\]

这些结论没有限制分母或另一个分子的素支撑。类数、分歧素及接触支撑都仍可以增长，故它们没有完成一般非CM曲线的绝对异常界。

## 2. 完整短式族

所有非奇异、非CM的
\[
                  y^2=x^3+A_0x+2v_0^3,\qquad
                  A_0,v_0\in\mathbf Z,\quad
                  (A_0,2v_0^3)=1                         \tag{2105.2}
\]
及其全部有理二次扭，在每个 \(p>37\) 都满射；\(v_0\) 的支撑和指数没有限制。它超过R2103的常数 \(2\) 及指定支撑消费者：原 \(v_0\) 可以有任意大的、任意多的合适见证素数。

更一般，若某个原 \(p>37\) 异常，(2105.2)无需互素时必有同一个 \(q\ge17,\ q\ne p\) 满足
\[
 q\mid(A_0,v_0),\qquad v_q(A_0)>0\text{ 为奇数},\qquad
                         v_q(A_0)<2v_q(v_0).             \tag{2105.3}
\]
因此，只要所有公共 \(q\ge17\) 都不满足这组赋值条件，就对全部 \(p>37\) 满射。这里检验的是原短式的两个系数；没有把辅助好约化当成原曲线的好约化。

## 3. 同一原点的计算

取互素非零带号整数 \(a,b\)，令
\[
 \frac{J-1728}{J}=(b/a)^3,\quad
 X=a-b,\quad W=a+b,\quad Q=a^2+ab+b^2,\quad
 J=\frac{1728a^3}{XQ},\quad 3W^2=4Q-X^2 .
\]
真Tate定理给 \(n=B^p\)、\((B,6p)=1\) 以及每个 \(q\mid B\) 均为 \(\pm1\bmod p\)。设 \(i=v_2(XQ),j=v_3(XQ)\)。全部边界只允许 \(0\le i\le6,\ j=0,2,3\)。\(j=0\) 由BS原定理完整排除；\(n=1\) 精确给 \(J=864,192,1536\)，已由R2103固定 \(23\) 证书排完。

其余同一分解为
\[
 X=2^i3^{j-1}u^p,\quad Q=3v^p,\quad
 (u,v)=1,\quad(uv,6)=1,\quad |u|v=B>1.
\]
真正层下降仅留下 \(i=0,2,3\)，全部为层 \(24\)；\(i=0\) 时另须 \(v\equiv1\bmod4\)。\(j=2\) 时原 \(3\) 在 \(K\) 分歧，\(j=3\) 时分裂。若 \(m\) 立方，便只剩 \(j=3,\ i=0,3\)。在完全相同的Frey曲线上比较二处与三处辛性，得到立方分子的额外 \((3/p)=1\)。已直接核读的两个原始接口是 [Freitas–Kraus Theorem 7](https://arxiv.org/pdf/1607.01218#page=15)（重述Freitas的惯性阶24准则）和 [Theorem 13](https://arxiv.org/pdf/1607.01218#page=18)（真乘性处最小判别式赋值比）；两处的乘子属于同一个全局同构。

统一比较模型为
\[
 G:y^2=x(x^2+Wx-X^2/12),\quad
 A:y^2=(x-1)(x-2)(x+2),\quad
 H:y^2=x(x^2+x-1/12).
\]
\(G\) 在不同二行是BS原模型的一个 \(\pm2\) 扭，或先取真二同源商后再作该扭。因此在每个 \(q\nmid6pXQ\) 有 \(a_q(G)\equiv\pm a_q(A)\pmod p\)。若 \(q\mid ab\)，则 \(G\bmod q\) 是 \(H\) 的二次扭。root实际有限点数为：

| \(q\) | \(a_q(A)\) | \(a_q(H)\) |
|---:|---:|---:|
| 5 | \(-2\) | \(0\) |
| 7 | \(0\) | \(4\) |
| 11 | \(4\) | \(0\) |

故 \(ab\) 素于这三个素数。原曲线在三处均普通，迫实际 \(K\) 分裂；\(7\) 处同一原 \(J\equiv3\)、真迹 \(\pm1\) 的判别式 \(-27\) 迫 \(p\equiv2\bmod3\)。\(13\) 的唯一超奇异不变量 \(5\) 不符合原立方比，原任一Frobenius提升经保同一截面的完全分歧好化均普通，故 \(13\) 也分裂。这一步包含原 \(J\bmod13\) 为 \(0,1728\) 的情形。

### 3.1 类阶的独立精确证书

若 \(5\) 上的素理想有阶 \(e\le5\)，其生成元给
\[
 1\le |t|<2\sqrt{5^e},\quad5\nmid t,\quad
 d=\operatorname{sf}(4\cdot5^e-t^2),\quad K=\mathbf Q(\sqrt{-d}).
\]
root逐一实际计算平方自由核和三个二次符号，而不是只检查基本判别式形状。筛去 \(3\) 惰和 \(7,11\) 不裂者后得到：

| \(e\) | 仍可出现的 \(d\) | 再要求 \(13\) 分裂 |
|---:|---|---|
| 1 | 无 | 无 |
| 2 | \(6\) | 无 |
| 3 | 无 | 无 |
| 4 | \(6,41\) | 无 |
| 5 | \(12491,761,8531,5939,1361,131\) | \(8531,1361,131\) |

最后三个分别由实际分歧素 \(19\mid8531\)、\(1361\)、\(131\) 与下面的小接触规则冲突。若其中素数等于 \(p\)，原 \(K\) 在 \(p\) 未歧本身已给矛盾；无需在残特征调用好约化比较。

### 3.2 一个真分歧素的二次规模

在每个 \(q\mid ab,\ q\nmid6p\) 有 \(a_q(A)\equiv\pm a_q(H)\pmod p\)。两迹都为偶数，因为两条曲线都有有理二挠。因此当 \(q<p^2/4\) 时所选差的绝对值小于 \(2p\)，同余已是整数相等。\(A\) 有阶 \(8\) 的有理挠子群；\(H\) 的二同源商平移后为 \(y^2=x^3+8/27\)，是 \(j=0\) 曲线的有理二次扭。

这使每个小接触素数必属于 \(\{1,13,23\}\bmod24\)，所以 \((3/q)=1\)。当 \(q\equiv2\bmod3\) 时 \(a_q(H)=0\)，利用另一迹为偶数，可把这个结论的窗口延长到 \(q<p^2\)。这立即排上表三个剩余 \(d\)，不需要 \(m\) 立方。

只有在证明(2105.1)时才加入 \(m\) 立方：原完整二表迫 \(d\) 奇且 \(d\equiv1\bmod4\)，三处分裂迫 \(d\equiv2\bmod3\)，故 \((3/d)=-1\)。选一个真正整除 \(d\) 且 \((3/q)=-1\) 的素数，它必须是前述正奇接触，因而逃出相应窗口。这里迫大的是一个实际分歧素数。

## 4. 一般立方 \(c_6\) 的素数上密度

允许 \(m,n,K\) 随 \(p\) 变化，能在任意这种非CM曲线上出现的异常素数集合有自然上密度零。证明只需至多56个固定次数不超过二的非CM不变量：
\[
 D=2^i3^{j-1},\quad \nu=\pm1,\quad
 w^2=4\nu-D^2/3,\quad
 J_{D,\nu,w}=\frac{72(D+w)^3}{\nu D},\quad 0\le i\le6,\ j=2,3.
\]
由真极点 \(q\equiv\pm1\bmod p\)，同一原 \(J\) 在某个次数一素点处与相应固定 \(J_{D,\nu,w}\) 模 \(p^2\) 相等；原 \(p\) 的超奇异性因此转为这有限组固定非CM曲线的超奇异素数。除 \(D=3,\nu=1\) 的 \(192,1536\) 外，这些二次不变量均非实，故不可能是次数至多二的奇异模数。固定曲线的开像定理与有限Chebotarev给所需上密度零。

这没有排除这有限组曲线的单个大超奇异素数，也不被写成“有限个异常素数”或绝对阈值。

## 5. 冻结源与完整证明

唯一层24及全部接触稿固定于 `85e1c719518cf5c1a318f033d07d8e899360cc3d`，blob `ed377f5e72a406d75ee5d902e4fffac4fe96ef8d`；三处分解和密度稿固定于 `41b098a04e417dd2f8f6e913cf1cd56f9b0b140a`，blob `83b49b4a4ac0a136844d7a2e5bebd69506a73ee6`。root两稿全文、BS/FK原接口以及固定整数和有限域证书均已亲核；height、kummer对局部截面、层表及辛性独核。下面保留完整论证。R2103已有的整边界和常数2不另计新原则。

### The level-24 Frey curve at the primes of the original cubic-$c_6$ locus

Let $E/\mathbf Q$ be non-CM, $c_6(E)\in\mathbf Q^{\times3}$ and $p>37$ exceptional for $E$. Let $K$ be the original quadratic Cartan field and $J=m/n$ in lowest terms, $n>0$. Then:

* $p\equiv2\bmod3$. If $m$ is a signed cube then $p\equiv11\bmod12$.
* $5,7,11,13$ split in $K$ and $3$ does not remain inert. The ideal class of either prime of $K$ above $5$ has order at least $6$. In particular the entire locus with $h_K\le5$ has surjective mod-$p$ image for every $p>37$.
* $n>1$. There is an actual congruence with the unique weight-two eigenform of level $24$ for a Frey curve determined by the same $J$. Below we give the remaining $2,3$ valuations and the constraints from the symplectic type of that congruence.

All numerators and denominators are allowed. In the first bullet the condition on the prime by itself excludes every $c_6$-cube input with $p\equiv1\bmod3$.

#### Factorization and integral endpoints

Use the factorization of the [original cubic-$c_6$ point](../notes/2026-12-07-the-split-prime-at-three-and-supersingular-specializations-for-an-original-cube-c6.md). Write $(J-1728)/J=(b/a)^3$ with coprime nonzero integers $a,b$, and put
$$
 X=a-b,\qquad W=a+b,\qquad Q=a^2+ab+b^2,\qquad J=\frac{1728a^3}{XQ},\qquad 3W^2=4Q-X^2.
$$
The actual Tate theorem for $E$ makes $n=B^p$, $(B,6p)=1$, and every prime divisor of $B$ is congruent to $1$ or $-1\bmod p$. With $i=v_2(XQ)$ and $j=v_3(XQ)$ one has $0\le i\le6$, $j\in\{0,2,3\}$. The preceding proof by Bennett–Skinner Theorems 1.1 and 1.2 excludes $j=0$ when $B>1$. If $B=1$, then $Q=1$ or $3$. Indeed $Q$ is odd and $v_3(Q)=1$ when $3\mid X$, zero otherwise. The identity $4Q=(2a+b)^2+3b^2$ lists the nonzero coprime pairs, omitting $a=b$. They give exactly $J=864,192,1536$. For each use the rational model
$$
 y^2+xy=x^3-\frac{36x+1}{J-1728}.
$$
Its discriminant is $J^2/(J-1728)^3$. Each of $J,J-1728$ is supported on $2,3$, so for these representatives the projective representation is unramified outside $2,3,p$. The Cartan field is unramified also at $p$ by R15. The four imaginary quadratic possibilities $\mathbf Q(\sqrt{-d})$, $d=1,2,3,6$, are all inert at $23$. Direct point counts at $23$ give respectively $4,-8,6$ for $J=864,192,1536$. These can be checked as the negative sum over $x\bmod23$ of the quadratic symbol of $x^2+4(x^3-(36x+1)/(J-1728))$. None can be the trace of an element of the outer Cartan coset modulo $p$. Twisting preserves the projective representation. This disposes of the entire integral boundary.

For $j=2,3$ write
$$
 X=2^i3^{j-1}u^p,\quad Q=3v^p,\quad (u,v)=1,\quad(uv,6)=1,\quad |u|v=B>1.
$$
Here $u$ is signed and $v>0$. The original local argument in the preceding note gives $3$ ramified in $K$ for $j=2$ and split for $j=3$. If $m$ is a signed cube, inspection of the valuations of $m=\operatorname{sgn}(X)1728 a^3/(2^i3^j)$ gives $j=3$, $i=0,3,6$.

#### All possible residual systems at the same point

The row $i=1$ would give $v_2(J)=5$ since $a,b$ are then odd. We justify its exclusion directly for any exceptional $E$. If a potentially good $2$-adic elliptic curve has $v_2(J)>0$ prime to $3$, the identity $v_2(\Delta)=3v_2(c_4)-v_2(J)$ shows its good-reduction ramification index is divisible by $3$. Its projective inertia thus contains a three-cycle and embeds both in the projective supersingular automorphism group $A_4$ and in a dihedral group. Such a subgroup is $C_3$: $A_4$ has no subgroup $S_3$ and is not a subgroup of a dihedral group. The full finite inertia on a prime-to-two Tate module is therefore $C_3$ or $C_6$ (the preimage of a $C_3$ in the binary tetrahedral group is cyclic). The character projecting to its possible central order-two factor is invariant under the decomposition group. It extends to the decomposition group by the vanishing of $H^2(\widehat{\mathbf Z},\mathbf Z/2)$, and a quadratic twist removes it. Over the completed maximal unramified field the twist therefore acquires good reduction in ramification index $3$. In its good equation $v_2(a_1)>0$ by supersingularity. The identity
$$
 c_4=a_1^4+8a_1^2a_2+16a_2^2-24a_1a_3-48a_4
$$
shows $v_2(J)=4,8,$ or at least $12$ according as $v_2(a_1)=1/3,2/3,$ or at least $1$, with the valuation normalized by $v_2(2)=1$. This excludes $5$.

For $i=0$ use $3^{2j-3}(-u^2)^p+4v^p=W^2$. For $i\ge2$ use
$$
 v^p+2^{2i-2}3^{2j-3}(-u^2)^p=(W/2)^2 .
$$
In either equation the signed power variables and their coefficients satisfy the pairwise primitivity of Bennett–Skinner §2. In fact any common odd divisor of $W$ and $X$ or $Q$, other than $3$, would divide both $a,b$; $W$ is a unit at $3$, and the square variable $W$ or $W/2$ is odd in the respective rows. The condition $|u|v>1$ gives absolute irreducibility. Since $p\nmid6$, Corollary 3.1 and Lemmas 3.2–3.3 give weight two and trivial nebentypus, including the condition at $p$. The odd part of the lowered level is $3$.

| $i$ | even coefficient and its variable | case in §2 | possible residual levels |
|---|---|---|---|
| $0$ | $4$, $v$ | (iii) | $12$ for $v\equiv-1\bmod4$, $24$ for $v\equiv1\bmod4$ |
| $2$ | $4\,3^{2j-3}$, $-u^2$ | (iii) | $24$ since $-u^2\equiv3^{2j-3}\bmod4$ |
| $3$ | $16\,3^{2j-3}$, $-u^2$ | (iv) | $24$ |
| $4$ | $64\,3^{2j-3}$, $-u^2$ | (v) | $3$ |
| $5,6$ | $2^{2i-2}3^{2j-3}$, $-u^2$ | (v) | $6$ |

These entries use the additional factor $2$ from $\operatorname{rad}(AB)$ in the authors' level formula. Levels $3,6,12$ have zero cusp space. At level $24$ the dimension is one, and the optimal curve is
$$
 A:\ y^2=(x-1)(x-2)(x+2).
$$
For instance this is the rational isogeny class of $X_0(24)$, with [curve 24a1](https://www.lmfdb.org/EllipticCurve/Q/24a/). The formulas and level lowering are [Bennett–Skinner, §2, Lemmas 2.1, 3.2–3.3, Proposition 4.1](https://doi.org/10.4153/CJM-2004-002-2).

There is one convenient model for comparisons at all odd primes different from $3$:
$$
 G:\ y^2=x\left(x^2+Wx-X^2/12\right).
$$
If $i=2,3$, the authors' $E_2$ has $a_2=\pm W/2$, $a_4=-X^2/48$, so $G$ is its twist by $2$ or $-2$. If $i=0$, $E_2$ has $a_2=\pm W$, $a_4=v^p$; quotienting by $(0,0)$ gives $a_2=\mp2W$, $a_4=W^2-4v^p=-X^2/3$, a twist of $G$ by $2$ or $-2$. Thus at every $q\nmid6pXQ$ the trace of $G$ is congruent up to sign to $a_q(A)$ modulo $p$. The identification with $A[p]$ before these twists and this $2$-isogeny is that of the respective Bennett–Skinner Frey curve.

#### The three comparison primes and the original $7$-discriminant

Let $q=5,7,11$. They are all prime to $XQ$ since $q<p-1$. If $q\mid ab$, then $X^2\equiv W^2\bmod q$, with $W$ a unit. Hence $G$ has good reduction equal to a quadratic twist of
$$
 H:\ y^2=x(x^2+x-1/12).
$$
The two fixed curves have the following traces, obtained by the finite sum $-\sum_{x\in\mathbf F_q}(\frac{f(x)}q)$ for each displayed cubic $f$.

| $q$ | $5$ | $7$ | $11$ |
|---|---:|---:|---:|
| $a_q(A)$ | $-2$ | $0$ | $4$ |
| $a_q(H)$ | $0$ | $4$ | $0$ |

The squared traces differ modulo every $p>37$. Thus $(ab,5\cdot7\cdot11)=1$. At all three primes the original $J$ is different from $0$ and $1728$ modulo $q$, and its displayed rational model has good reduction. It is ordinary at all three primes. Indeed for $y^2=x^3+Ax+B$ in characteristic $q$, the Hasse invariant is the coefficient of $x^{q-1}$ in $(x^3+Ax+B)^{(q-1)/2}$. For $q=5,7,11$ these coefficients are respectively $2A,3B,20AB$. Its integral Frobenius trace is then nonzero and has absolute value at most $2\sqrt q<p$. The projective representation is unramified, and an outer Cartan element has trace zero. Hence all three primes split in $K$.

At $7$ the nonzero ratio $b/a$ has cube $-1$, since its cube differs from $1$. Therefore $J\equiv864\equiv3\bmod7$. Counting in the good model above gives $a_7=-1$ (quadratic twisting can change the sign). The Frobenius discriminant is $1-28=-27$. Its nonzero trace puts it in the nonsplit Cartan, and its discriminant is nonzero modulo $p$. A non-scalar element of this Cartan has irreducible characteristic polynomial. It follows that $(-3/p)=-1$, which is $p\equiv2\bmod3$. This uses the residual congruence only for the auxiliary curve and the nonsplit-Cartan condition only for the original curve.

At $13$ the same Hasse coefficient is $20A^3+15B^2$, giving exactly one supersingular invariant, $J\equiv5$. This invariant would give $(J-1728)/J\equiv9\bmod13$, whereas the nonzero cubes modulo $13$ are $1,5,8,12$. Thus the original $J$ is ordinary even when its reduction is $0$ or $1728$. To include these possible stacky reductions in the splitting conclusion, suppose $13$ does not split in $K$. If $K$ is inert, any degree-one lift of Frobenius is outer, and if $K$ is ramified one can multiply a Frobenius lift by inertia to make it outer. Choose such a lift $g$. Modulo the kernel of inertia on a prime-to-$13$ Tate module, inertia is finite by potential good reduction. The closure generated by $g$ maps isomorphically to the residual $\widehat{\mathbf Z}$: its powers give the continuous section taking $1$ to $g$. Its preimage is an open subgroup giving a finite totally ramified extension on which the curve has good reduction by the Néron–Ogg–Shafarevich criterion. The chosen $g$ is a degree-one Frobenius of that good model over $\mathbf F_{13}$. Its ordinary trace is nonzero of absolute value at most $2\sqrt{13}$, a contradiction. This establishes splitting at $13$.

#### A verified class-group consequence

Write $K=\mathbf Q(\sqrt{-d})$ with $d>0$ squarefree. If a prime $\mathfrak l\mid5$ has order $e\le5$ in the ideal class group, let $\mathfrak l^e=(\alpha)$. Its conjugate is a different prime power, so $\alpha\notin\mathbf Q$ and $5\nmid t=\operatorname{Tr}(\alpha)$. Then $1\le|t|<2\sqrt{5^e}$ and
$$
 d=\operatorname{sf}(4\cdot 5^e-t^2).
$$
The following finite integer certificate includes square divisors of the raw trace discriminant. Each entry is the set of distinct $d$ remaining after the conditions at $3,7,11$, before testing $13$.

| $e$ | positive $|t|$ bounded above by | $d$ after $3$ noninert, $7,11$ split |
|---:|---:|---|
| 1 | 4 | none |
| 2 | 9 | $6$ |
| 3 | 22 | none |
| 4 | 49 | $6,41$ |
| 5 | 111 | $12491,761,8531,5939,1361,131$ |

One verification takes each nonmultiple $t$ of $5$ in the displayed interval, divides $4\cdot 5^e-t^2$ by all its square factors, discards $d\equiv1\bmod3$, and retains $-d\bmod7$ in $\{1,2,4\}$ and $-d\bmod11$ in $\{1,3,4,5,9\}$. Neither $-6$ nor $-41$ is a square modulo $13$. For $e=5$ the test at $13$ leaves precisely $d=8531,1361,131$, obtained from $|t|=63,84,102$. Their elimination uses the contact comparison below.

#### Symplectic signs at $2$ and $3$ in the same Frey curve

For the surviving rows the model $E_2$ used above has minimal discriminant valuations
$$
 (v_2(\Delta),v_3(\Delta))=
 \begin{cases}
 (4,2j-3)&i=0,\\
 (4,4j-6)&i=2,\\
 (8,4j-6)&i=3 .
 \end{cases}
$$
Indeed the discriminant in Bennett–Skinner Lemma 2.1(a) is $B_0^2 A_0(xy^2)^p$ in their case $E_2$, where $A_0,B_0$ are the coefficients in the appropriate primitive equation. Both valuations are less than $12$ and the integral model is minimal at these places. At $3$ the reduction is multiplicative. For $A=24a1$ the corresponding valuations are $(8,2)$ with multiplicative reduction at $3$.

The $2$-adic inertial field of $A[p]$ has group $\mathrm{SL}_2(\mathbf F_3)$ for all these $p$. Indeed $v_2(\Delta(A))=8$ forces divisibility of the good-reduction ramification index by $3$. A subgroup of the binary tetrahedral group with three-part has order $3,6$ or $24$: an order-$12$ subgroup would have index two, although the abelianization is $C_3$. If the order were $3$, inertia would be tame and the conductor exponent would be $2$. If it were $6$, its central quadratic character extends locally as above. After removing it, the representation would be tame. The Swan conductor of the original representation would consequently be twice that of the scalar quadratic character, an even integer; its conductor exponent would again be even, since the order-three inertia has no invariant line. Both possibilities contradict $v_2(N(A))=3$. The global isomorphism $E_2[p]\simeq A[p]$ gives the same local inertial field. By [Freitas, Theorem 4 and Lemma 1](https://ems.press/content/serial-article-files/43415#page=2), the unique symplectic sign of this isomorphism at $2$ is $(2/p)$ for $i=0,2$ and $+1$ for $i=3$. The criterion uses equality of the valuations modulo $3$ when $(2/p)=-1$. The multiplicative criterion of [Freitas–Kraus, Theorem 13](https://doi.org/10.1090/memo/1361) gives the sign $(v_3(\Delta(E_2))/2\,/p)$ at $3$, where the numerator denotes the indicated element of $\mathbf F_p^\times$. Both discriminant valuations are nonzero modulo $p$. The multipliers at the two places belong to one global isomorphism, so these signs agree. Consequently $j=3$, $i=0,3$ requires $(3/p)=+1$; $j=2$, $i=2$ requires $(2/p)=+1$; and $j=3$, $i=2$ requires $(6/p)=+1$. When $m$ is a signed cube the only surviving rows are $j=3$, $i=0,3$, hence $(3/p)=+1$ and $(-3/p)=-1$ simultaneously. This is exactly $p\equiv11\bmod12$.

#### A mandatory ramified prime in the original cubic contact

There is a prime $q\ge17$, $q\ne p$, ramified in $K$ at which $v_q(b)>0$ is odd. Indeed an imaginary quadratic field supported on $2,3$ is one of $\mathbf Q(\sqrt{-1}),\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt{-3}),\mathbf Q(\sqrt{-6})$. The first has inert $3$, the second and third have inert $5$, and the fourth has inert $13$. All are excluded above. Also $K$ is unramified at $p$ and split at $5,7,11,13$.

For any odd ramified $q\ge5$, potential multiplicative reduction would have projectively unipotent inertia, which vanishes in the prime-to-$p$ normalizer. Thus $q\nmid XQ$ and the reduction is potentially good. The projective inertia is cyclic in this residue characteristic; containing a reflection, it is generated by that involution. On the good special fiber this requires $j=1728$ and an automorphism of order $4$ before quotienting by the center. Its action on $E[2]$ is a transposition: on $y^2=x^3+cx$ it fixes the point with $x=0$ and exchanges the other two. Thus the actual two-division sign field, the square class of $J-1728$, is ramified at $q$. Since $J-1728=1728b^3/(XQ)$, $v_q(b)$ is positive and odd. The reduction of $G$ there is the quadratic twist of $H$ calculated above; in particular $a_q(A)^2\equiv a_q(H)^2\bmod p$ at every such $q$.

Take now any integral short model $y^2=x^3+A_0x+2v_0^3$ with nonzero discriminant and non-CM invariant. Here $c_6=(-12v_0)^3$, and the reduced ratio $b/a$ above is $-3v_0^2/A_0$. At the ramified prime just proved, this gives
$$
 q\mid\gcd(A_0,v_0),\qquad v_q(A_0)\text{ is odd},\qquad 0<v_q(A_0)<2v_q(v_0).
$$
Consequently every such short curve with $\gcd(A_0,2v_0^3)=1$ has full mod-$p$ image for every $p>37$, with arbitrary support of $v_0$. The same conclusion holds when no common prime $q\ge17$ and $q\ne p$ meets the two valuation conditions. The constant term $2$ was already covered without a coprimality hypothesis by the separate primitive-divisor argument; here the constant term $2v_0^3$ may vary.

#### A quadratic-size ramified contact for every surviving cube numerator

At every $q\mid ab$ with $q\nmid 6p$ the same specialization gives $a_q(A)\equiv\pm a_q(H)\bmod p$. Both good traces are even since both curves have a rational point of order two. Thus $2p$ divides the chosen signed difference. If $q<p^2/4$, the Hasse bounds give equality up to sign over the integers. The order-eight rational torsion subgroup of $A=24a1$ injects at odd primes of good reduction. The quotient of $H$ by $(0,0)$ has equation $y^2=x(x^2-2x+4/3)$, which becomes $y^2=x^3+8/27$ after translation. This is a quadratic twist of $E_0:y^2=x^3+1$. If $q\equiv2\bmod3$, the trace of $H$ is zero, so $8\mid q+1$ and $q\equiv23\bmod24$. If $q\equiv1\bmod3$, the Frobenius on $E_0$ is an Eisenstein integer $\pi$ of norm $q$. The trace comparison gives $8\mid q+1\pm\operatorname{Tr}\pi=N(\pi\pm1)$ for some sign. Since $2$ is inert in the Eisenstein field, this forces $4\mid\pi\pm1$, hence $q\equiv1\bmod4$. Thus every such small contact prime belongs to $\{1,13,23\}\bmod24$ and in particular $(3/q)=+1$. For $q\equiv2\bmod3$ the same conclusion $q\equiv23\bmod24$ already holds for $q<p^2$, since one of the two traces is zero and the other is even. This completes the class-group calculation: $8531=19\cdot449$, and $19$ is ramified, congruent to $7\bmod12$, and smaller than $p^2/4$. For $d=1361$ or $131$ the respective prime itself ramifies, is $17$ or $11\bmod24$, and is smaller than $p^2$ for every prime $p>37$. In each case the ramified prime must divide $b$, contradicting the small-contact rule.

Now assume $m$ is a cube. The remaining rows have $j=3$, $i=0$ or $3$. If $i=3$, then $a,b$ are odd and $v_2(J)=3$. If $i=0$, survival at level $24$ gives $v\equiv1\bmod4$, so $Q=3v^p\equiv3\bmod4$ and exactly one of $a,b$ has $2$-adic valuation one. When $a$ is even we have $v_2(J)=9$. When $b$ is even we have $v_2(J)=6$ and $v_2(J-1728)=9$. In this last case write the actual local cube root of $J$ as $s=4u_2$. Then $v_2(u_2^3-27)=3$, so $u_2\equiv3\bmod8$. In all three cases R2102 gives the actual ramified local field $K_2=\mathbf Q_2(\sqrt{-3(s^2+12s+144)})$. For $v_2(s)=1,2,3$ the quadratic polynomial in this formula has respectively valuation $2,4,4$: write $s=2w,4w,8w$ with $w$ odd and cancel the indicated power of $2$. Therefore in $K=\mathbf Q(\sqrt{-d})$ the squarefree $d$ is odd. Ramification at $2$ gives $d\equiv1\bmod4$, while splitting at $3$ gives $d\equiv2\bmod3$. In particular $d\equiv5\bmod12$ and $(3/d)=-1$.

Choose a prime $q\mid d$ with $(3/q)=-1$. It is an actual ramified prime of $K$, different from $2,3,p$, and by the preceding section $v_q(b)$ is positive and odd. The small-contact rule just proved forces $q\ge p^2/4$. If $q\equiv2\bmod3$, then $q\ge p^2$. This lower bound concerns an individual ramified prime in the actual cubic contact. In particular it excludes the entire cube-numerator locus when every such contact prime is below $p^2/4$.


### The factorization of a cubic $c_6$ at three and a fixed supersingular specialization

Let $E/\mathbf Q$ be non-CM, with reduced $J=j(E)=m/n$, $n>0$. Suppose that $c_6(E)\in\mathbf Q^{\times3}$. This property is independent of the rational differential and of quadratic twisting. If a prime $p>37$ is exceptional, denote its actual quadratic nonsplit-Cartan field by $K$.

1. The prime $3$ cannot be inert in $K$. If $m$ is a signed integral cube, $3$ must split in $K$. In particular, this gives surjectivity for every $p>37$ on the cubic-$c_6$ locus with inert $3$, and also for cube numerator and ramified $3$. These assertions include every denominator. For the fixed Gaussian congruence of R19 this excludes a cube $W$ in all three rows, including the row with right-hand side $8Z^p$.
2. Among rational primes, the set of $p$ exceptional for **some** non-CM $E/\mathbf Q$ on the cubic-$c_6$ locus has natural upper density zero. Both $K$ and the reduced numerator and denominator may vary with $p$. A finite set of non-CM elliptic curves over fields of degree at most two, described below, suffices for this assertion. This density statement leaves individual supersingular primes in that finite set of curves to be considered.
3. In the surviving cube-numerator case there is a separate residual weight-two eigensystem of exact level $24$. The auxiliary curve is given explicitly below. This statement concerns its own residual representation.

#### The two coprime factors

The ratio $(J-1728)/J=c_6^2/c_4^3$ is a rational cube precisely when $c_6$ is a rational cube. Write the ratio as $(b/a)^3$, for nonzero coprime signed integers $a,b$, with $a^3\ne b^3$. Put
$$
 X=a-b,\qquad Q=a^2+ab+b^2,\qquad W=a+b,\qquad
 J=\frac{1728a^3}{XQ},\qquad 4Q-X^2=3W^2.
$$
Here $Q$ is positive and odd, $(a,XQ)=1$, and $(X,Q)=(X,3)$. If $3\mid X$ then $a,b$ are $3$-units and $v_3(Q)=1$, as seen by substituting $a=b+X$. By the actual Tate denominator theorem R2, $n=B^p$ with $(B,6p)=1$, and every prime $q\mid B$ satisfies $q\equiv\pm1\bmod p$. In particular
$$
 i=v_2(|XQ|)\in[0,6],\qquad j=v_3(|XQ|)\in\{0,2,3\},\qquad
 |XQ|=2^i3^j n.
$$
If $m$ is a cube then $i\in\{0,3,6\}$ and $j\in\{0,3\}$, by taking the two small valuations of $m=\operatorname{sgn}(X)\,1728a^3/(2^i3^j)$.

#### Exclusion at $j=0$ and the actual Cartan field

For $j=0$, write $X=2^i u^p,\ Q=v^p$ with signed $u$, positive $v$, $(uv,6)=1$, and $|u|v=B$. If $n>1$, the following primitive equations all have $|uv|>1$:
$$
\begin{array}{c|c}
 i=0 & (-u^2)^p+4 v^p=3W^2\\
 i=1 & v^p+(-u^2)^p=3(W/2)^2\\
 i\ge2 & v^p+2^{2i-2}(-u^2)^p=3(W/2)^2 .
\end{array}
$$
For even $X$, $a,b$ are odd and $W$ is even. Common odd primes of $W$ with $X$ divide $2a$ and $2b$; those of $W$ with $Q$ divide $a^2$ and $b^2$. The variables in the two power slots are odd $3$-units. $W=0$ would give $a=-b=\pm1$, $n=1$. These checks give precisely the coprimality and nontriviality on which Bennett–Skinner Theorems 1.1 ($C=3$) and 1.2 ($(C,\alpha_0)=(3,2)$) apply. Hence no such nonintegral solution exists. For $n=1$ in this row, $Q=1$ forces $a=-b=\pm1$ among nonzero inputs, as follows from $4Q=(2a+b)^2+3b^2$. It gives $J=864$. Its complete exclusion for $p>37$ is the fixed trace certificate at $23$ in R2100: all four possible Cartan fields supported on $2,3$ are inert there, whereas the good model of this $J$ has $|a_{23}|=4$. In the cube-numerator case the entire integral boundary can also be checked without this certificate: both $J$ and $J-1728$ would be signed integral cubes and their difference is $12^3$, contrary to Fermat's theorem of exponent three.

Suppose $j=3$. Then $v_3(J)=0$. The model
$$
 y^2+xy=x^3-\frac{36x+1}{J-1728}
$$
has $j$-invariant $J$ and good reduction over $\mathbf Q_3$, since its discriminant is $J^2/(J-1728)^3$. Its reduction is ordinary (the only supersingular invariant in characteristic three is zero). Every curve of this $J$ is a quadratic twist of this model, so has the same projective representation. A Frobenius of the good model has nonzero integral trace of absolute value at most $3$, which stays nonzero modulo $p$. Inertia is projectively trivial and all elements of the non-Cartan coset have trace zero. Thus $3$ splits in $K$.

Suppose $j=2$. Now $v_3(J)=v_3(J-1728)=1$. For a local integral model $v_3(\Delta)=3v_3(c_4)-1$ is prime to three. Over an extension giving good reduction of ramification index $e$ one has $12\mid e\,v_3(\Delta)$; in particular the faithful finite inertia action on a good special fiber has order divisible by three. Indeed one may take the extension cut out by inertia on a prime-to-three Tate module over the maximal unramified extension, by the Néron–Ogg–Shafarevich criterion. Its quotient by the central automorphisms $\{\pm1\}$ still has order divisible by three. This projective action is detected on $E[p]$ since the geometric automorphism group in characteristic three has order at most $12$ and only $\pm1$ can act as projective scalars. For the latter assertion a finite geometric automorphism has determinant one, and a scalar modulo $p$ is then $\pm1$; reduction is faithful on this finite prime-to-$p$ group. On $E[2]$ the sign field is the square class of $J-1728$ (use $J-1728=c_6^2/\Delta$ and the discriminant of the 2-division cubic). This field is ramified at $3$ and hence gives an odd inertia permutation. The projective automorphism group for the supersingular curve in characteristic three is $S_3$, acting faithfully on the three nonzero $2$-torsion points; the kernel on the degree-two quotient is $\{\pm1\}$. Thus projective inertia here contains both a three-cycle and a transposition; it is noncyclic. If $K$ were unramified at $3$, the same group would lie in the cyclic projective Cartan on $E[p]$. Consequently $3$ ramifies in $K$. This proves assertion 1, without assuming a residue class for $p$. R19 gives $c_6=12^3W$ or $24^3 W$ and $K=\mathbf Q(i)$ for its remaining prime exponents. Its separate coefficient eight presents no primitivity issue in the factorization above.

#### The residual conductor when the reduced numerator is a cube

In this case only $j=3$ remains. Write
$$
 X=2^i9u^p,\qquad Q=3v^p,\qquad (u,v)=1,\quad (uv,6)=1,\quad |u|v=B>1.
$$
If $i>0$ then
$$
 v^p+27\cdot2^{2i-2}(-u^2)^p=(W/2)^2 .
$$
The variables and coefficients are pairwise coprime in the strong sense of Bennett–Skinner §2: $W/2$ is an odd $3$-unit ($i\ge3$), and its other prime divisors are excluded from $uv$ by the preceding gcd checks. If $i=6$, the even coefficient has valuation $10$ and their case (v), Lemmas 2.1, 3.2–3.3, gives weight two level $6$. This space is zero. For $i=3$, case (iv) gives the exact level $24$. Choose the sign of $W/2$ as prescribed in §2 and take their displayed curve $E_2$.

If $i=0$, the primitive relation is
$$
 27(-u^2)^p+4v^p=W^2 .
$$
Here $W$ is an odd $3$-unit. Use case (iii), with even coefficient $4$ and its variable $v$. The possible levels are $12$ (if $v\equiv-1\bmod4$) and $24$ (if $v\equiv1\bmod4$). The first weight-two cusp space vanishes. In the latter case $v_2(ab)=1$: $Q=3v^p\equiv3\bmod4$, and exactly one of $a,b$ is even. Thus only $i=3$ and $i=0$ with $v_2(ab)=1$ survive, both with the true auxiliary system of level $24$. The level and weight include the characteristic-$p$ condition of Bennett–Skinner Lemma 3.3. No identification of that system with the original $E[p]$ is used.

#### The rational primes supporting the entire cubic-$c_6$ locus

This part permits arbitrary $m$ and all $K$. The first section leaves only $j=2,3$. Set $D=2^i3^{j-1}$ and write $X=D u^p,\ Q=3v^p$ as above. All prime divisors of $uv$ are true poles of the original $J$; in particular $u,v\equiv\pm1\bmod p$. Raising to the $p$-th power preserves the sign and gives congruences modulo $p^2$. Replacing $(a,b)$ by $(-a,-b)$ when necessary gives
$$
 X\equiv D\bmod p^2,\qquad Q\equiv3\nu\bmod p^2,\qquad
 W^2\equiv 4\nu-D^2/3\bmod p^2,\qquad \nu\in\{\pm1\}.
$$
Take the following fixed algebraic numbers, with both choices of $w$:
$$
 w^2=4\nu-D^2/3,\qquad J_{D,\nu,w}=\frac{72(D+w)^3}{\nu D},\qquad
 0\le i\le6,\quad j=2,3.
$$
For all primes outside the finite set of divisors of the numerators of the nonzero radicands and $6D$, a solution of the congruence defines a degree-one place of $\mathbf Q(w)$ and a root in $\mathbf Z_p$ congruent to $W\bmod p^2$ by Hensel's lemma. The formula for $J$ then gives $J\equiv J_{D,\nu,w}\bmod p^2$ there. At an exceptional prime, the reduction of the original invariant at $p$ is supersingular by the original local nonsplit-Cartan theorem (R15). Therefore the reduction of the fixed invariant at this place is supersingular.

All the displayed invariants are non-CM. For $D=3,\nu=1$ they are $192,1536$, outside the list of rational singular moduli (alternatively $J=192$ and $1536$ have ordinary good reductions at suitable inert primes for each possible rational CM field). Otherwise $w$ is purely imaginary and nonzero. The imaginary part of $(D+w)^3$ is nonzero since $3D^2+w^2=8D^2/3+4\nu\ne0$. A singular modulus of degree two is real: its ring class group has order two, so inversion fixes each ideal class and complex conjugation fixes each value. This also excludes rational CM in the nonreal cases.

For each invariant take an elliptic curve over $\mathbf Q(w)$ with that invariant. Ignore its finitely many bad primes. By Serre's open-image theorem, for all sufficiently large auxiliary primes $\ell$ its mod-$\ell$ image is $\mathrm{GL}_2(\mathbf F_\ell)$. Of the matrices in this group an $O(1/\ell)$ proportion have trace zero, since the numerator is at most $\ell^3$ and the denominator is $(\ell^2-1)(\ell^2-\ell)$. Every supersingular degree-one prime of norm $p>3$ has integral trace zero. Chebotarev and then $\ell\to\infty$ give upper natural density zero among prime ideals; the number of rational primes so obtained is at most the number of such degree-one ideals. The union over the fixed finite list proves assertion 2. In fact, for its sole role in this density bound, an integral $J$ can equally be handled by the elementary finiteness $|a^3-b^3|\mid1728$ and $(a-b)Q=a^3-b^3$, followed by Serre's theorem on the non-CM members.

Bennett–Skinner, *Ternary Diophantine equations via Galois representations and modular forms*, Canadian J. Math. 56 (2004), Theorems 1.1–1.2 and Lemmas 2.1, 3.2–3.3, [published paper](https://doi.org/10.4153/CJM-2004-002-2). Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, Inv. Math. 15 (1972), [original paper](https://doi.org/10.1007/BF01405086).
