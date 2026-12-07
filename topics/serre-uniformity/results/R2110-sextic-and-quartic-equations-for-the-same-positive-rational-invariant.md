# R2110：同一正有理不变量的本原六次与四次方程

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（台北）。本条从同一原非 CM \(E/\mathbf Q\) 的真实异常素数 \(p>37\) 出发，令 \(0<J=m/n<1728\)、\(m'=1728n-m\)、\((m,n)=1\)，保留原二挠符号域 \(k\) 和原 Cartan 二次商域 \(K\)。它给出两个严格本原的 Diophantine 消费者、原 \(K\) 的准确二处分类及可变六次系数的必要增长；不对不变量 \(1728-J\) 假设任何异常性。

## 结论与完整适用条件

由原 Tate 条件 \(n=B^p\)，\((B,6p)=1\)。若 \([k]=[-3n]\)，且对正平方自由 \(d\) 有 \(m/(27d)\in\mathbf Q^6\)，则同一原输入给
\[
 m=1728dy^6,\quad m'=1728x^2,\quad x^2+dy^6=B^p,
 \quad (x,dy)=(x,B)=(dy,B)=1,\quad x,y>0,\ B>1.
\]
实际 \(K\) 只能是 \(I=\mathbf Q(i)\) 或 \(M=\mathbf Q(\sqrt{-3})\)。\(d,y\) 都奇时 \(4\mid x\) 且 \(K=I\)；其余幸存行 \(K=M\)，偶 \(d\) 必 \(2\mid y\)，奇 \(d\) 则必 \(4\mid y\)。若 \(d>1\)，原 \(p\equiv2\bmod3\)。Gaussian 行还必须 \(3\nmid d\) 且每个 \(q\ge5\mid d\) 均为 \(1,11\bmod12\)，包含 \(q=p\) 的情形。

若改假设 \(m'/108\in\mathbf Q^4\)，并令 \(d=\operatorname{sf}(m/108)>0\)，则得到
\[
 m'=1728v^4,\quad m=1728du^2,\quad v^4+du^2=B^p,
 \quad (v,du)=(v,B)=(du,B)=1,\quad v,u>0,\ B>1.
\]
仍为同一原 \(J\)、同一原 \(K\in\{I,M\}\)。正文给二处全表，特别 \(v_2(J)=6\) 或允许的 \(9\) 行为 \(I\)，其他允许行为 \(M\)。这两个原归约都允许原短式系数有不可消去的公因子。

正文两张表给全部固定阈值。六次 \(d=1,2,3\) 与四次 \(d=1,2,3\) 均排全部 \(p>37\)；六次 \(d=5,6\) 的界分别是 \(p>499,563\)，\(d=7\) 在 \(p\ge337,\ p\equiv5\bmod12\) 排除，\(d=11,13,15,19\) 分别为 \(p\ge557,3491,743,1031\)。四次 \(d=5,6,7\) 分别为 \(p>499,563,349\)。两条渐近行必须保留各自原辅助虚二次类数条件，界依赖 \(d\)。

在六次行，若 \(d\) 偶且原分母为平方，则任固定 \(\epsilon>0\) 下
\[
                         d\gg_\epsilon p^{1-\epsilon}
\]
（充分大 \(p\)，常数来自 R2093，未声称有效）。分母可以有非平凡立方类。若另在 \(K=M\)、\(B\) 为立方的一行，旧 R2040 给有效
\[
                         p^2\ll d\log^5(3d).
\]
这些界覆盖每个固定偶 \(d\) 的平方分母行，但未排 \(d\) 与 \(p\) 一起增大的原输入。

## 根审与文献接口

冻结全文为 [原六次及四次稿](../notes/2026-12-07-primitive-sextic-and-quartic-equations-at-the-same-positive-rational-invariant.md)，commit `59bb8a4e35c6d79a01f9c741fed79fbc312cd79d`、blob `aeb8a58643903a67c5b33763d3d0f10f0cf29f23`。root 全文直接读取，逐项核原 \(m,m',n\) 的整性、互素、二表、原短式同 \(J\)、及裸环导子界。下文保留完整证明；仅更正 Th3.23 的刊本定位。

根审直接读 [Pacetti–Villagra Torcomian 最终作者版](https://arxiv.org/pdf/2007.11486) Th5.2、§7.0.1、Th7.1–7.3、Th8.1–8.2；Th5.2 的 \(N_5=499,N_6=563,N_7=349\) 逐项对照。[GMP 小系数论文](https://arxiv.org/pdf/2109.07291) §3.2 的真正六次证明已读，不沿用其 Th3.3 展示行中的 \(y^5\) 排版错误；其中非 CM 形式在 \(p>37\) 已排完，原 \(B>1\)、\((B,6)=1\) 给真实乘性处，使更新后的 Th5.2 排 CM 形式。故 \(499\) 的改进有准确接口，并非从印错的五次定理推六次。其 Th3.4–3.8 的附加条件逐一检查：\(d=11\) 的 \(3\mid xy\) 来自 \(3\nmid B\)；\(d=15\) 的 \(2\mid xy\) 来自 \(B\) 奇。

[GMP 2025 年最终刊本](https://ems.press/content/serial-article-files/51080)正文 Th3.23（p.1917）与 Th3.24（p.1920）亦直接读取。六次渐近行使用正文明确的 \((h(\mathbf Q(\sqrt{-d})),6)=1\)，不按引言较弱表述删去因子二。四次行仍为 \(3\nmid h\)。BEN Th1 和 Koutsianas 最终 v4 Th1 原页已核；六次 \(d=1\) 也已在 R2101 的负平方 \(c_4\) 加立方分子中覆盖，不重复计新增。

变化偶 \(d\) 时，\(p\mid d\) 直接给 \(d\ge p\)；否则模型在 \(p\) 好，\(\theta_p=1\)。原 \(K=k=M\) 且二处项目含三惯性，R2093 的准确二处条件成立。极点处二挠未歧来自**偶深度**，而非擅删所有分母；\(q\mid d,\ q\ge5\) 的三角色温歧仅付 \(q\) 一次，二三两处有绝对裸导子指数，故 \(f_2\ll d\)。R2040 另一行分别核到其 \(A\mid d\)、\(B_{\rm contact}=1\) 后才调用全 \(K=M\) 的 \(AB\) 界；没有偷用只在 \(p\equiv5\bmod12\) 可免付 \(B_{\rm contact}\) 的加强式。

## Two primitive generalized Fermat equations for a positive rational invariant

Assume $E/\mathbf Q$ is non-CM, $p>37$ is exceptional, $0<J=j(E)=m/n<1728$ with $n>0$ and $\gcd(m,n)=1$. Put $m'=1728n-m$, let $k$ be the sign field of the original two-torsion, and let $K$ be the imaginary quadratic quotient of the original $p$-Cartan normalizer. All fields in the hypotheses refer to this same $E$. Write $[a]$ for the rational square class of $a\ne0$. R2 gives $n=B^p$ for a positive integer $B$ prime to $6p$. Also $[k]=[-m'n]$, where a quadratic field is represented by its defining square class.

### 1. The sextic equation and the exact original quotient at two

Suppose $[k]=[-3n]$, and for a positive squarefree integer $d$, suppose $m/(27d)$ is a rational sixth power. Then there are positive integers $x,y,B$ satisfying
$$
m=1728d y^6,\qquad m'=1728x^2,\qquad x^2+d y^6=B^p.
\tag{1}
$$
Here $x,dy,B$ are pairwise coprime, $B>1$, and $(B,6p)=1$. The two possibilities for the actual field $K$ are as follows.

* If $d$ and $y$ are odd, then $4\mid x$, $K=\mathbf Q(i)$ and $p\equiv3\bmod4$.
* In every other surviving case $K=\mathbf Q(\sqrt{-3})$. For even $d$, $2\mid y$. For odd $d$ in this second case, $4\mid y$.

Also $d>1$ forces $p\equiv2\bmod3$. This last condition follows from the actual numerator cube theorem R15 and $[m]$ modulo cubes in (1).

Indeed $m'=3v^2$ and $m=27d w^6$ with $v,w$ integral: all prime valuations of $27d$ are less than six. Substituting gives $3\mid v$ and $64n=(v/3)^2+dw^6$. The odd ramification of $K$ is contained in that of the two-torsion sign by R1318. Each $q\mid n$ is potentially multiplicative and unramified in $K$ by R2, and $p$ is unramified in $K$ by R15. Thus $K$ is one of the four imaginary quadratic fields of square class $-1,-2,-3,-6$. None splits at 2. If $w$ were odd, $v_2(J)$ would be zero when $d$ is odd, which forces 2 to split by R20, or one when $d$ is even, excluded by R2102. Hence $w=2y$ and $8\mid v/3$, giving (1). If a prime divides both $x$ and $dy$, then it divides $B$ and $m$, a contradiction. Likewise primes dividing $B$ divide neither $x$ nor $dy$. Both summands are positive.

For even $d$, $v_2(J)=7+6v_2(y)$. Valuation 7 is excluded; each remaining possibility is at least 13 and is not divisible by three. The dyadic table R2102 makes $K_2$ unramified in this row. The only unramified completion among the four fields is that of $\mathbf Q(\sqrt{-3})$. For odd $d$ and $2\mid y$, valuation 12 forces 2 to split and is impossible. The surviving valuations $6+6v_2(y)\ge18$ are in the unramified row. For $d,y$ odd we have $2\mid x$, $v_2(J)=6$. Set $u=\sqrt[3]{J}/4$ in $\mathbf Q_2$. The cube map on the odd classes modulo 8 is the identity. Thus $u\equiv 3d/(x^2+d)\bmod8$, equal to $3$ if $4\mid x$ and to $7$ otherwise. R2102 gives the local class $[-3(u^2+3u+9)]$. The two residues are respectively $7,3\bmod8$. Of the four global fields only $\mathbf Q(i)$ has either local class, namely $7$. As $p$ is inert in $K$, the claimed congruence follows.

The identity $[c_4(E)]=[(J-1728)/J]=[-d]$ follows from $J=c_4^3/\Delta$ and $J-1728=c_6^2/\Delta$. The hypotheses in this section concern the numerator as well as this square class. They allow arbitrary prime support in $x,y$ and in the original denominator.

For the sextic Gaussian row there is a restriction on every prime factor of $d$. For $q\ge5$ dividing $d$ with $q\ne p$, the valuation $v_q(J)=1+6v_q(y)$ gives projective inertia of order three. Indeed the original displayed short model $Y^2=X^3+3dy^2 X+2dx$ has $q$-adic discriminant valuation two, so good reduction needs a multiple-of-three extension, and at residue characteristic at least five inertia is tame. Frobenius raises the rotation to its $q$-th power. Thus $\chi_K(q)=(-3/q)$. If $p\mid d$, then in the Gaussian row $p\equiv11\bmod12$, which has the same equality. Finally $3\mid d$ is impossible in the Gaussian row. The short model has $v_3(\Delta)=5$, hence the degree of a good-reduction extension is divisible by three. The sign field of its two-torsion is ramified at three. Thus the image of inertia on $E[2]$ contains a transposition and its projective order is divisible by three: finite geometric inertia acts faithfully modulo its scalar signs on $E[2]$ in characteristic three (the supersingular automorphisms modulo signs permute the three nonzero two-torsion points faithfully). This image is noncyclic and cannot lie in the cyclic Cartan that would contain inertia if $K=\mathbf Q(i)$. It follows that the Gaussian possibility requires $3\nmid d$ and every prime $q\ge5$ of $d$ to be $1$ or $11\bmod12$.

### 2. A fourth-power condition on the same curve

Suppose instead that $m'/108$ is a rational fourth power. Put $d=\operatorname{sf}(m/108)>0$, the squarefree integer representing this square class. Then
$$
m'=1728v^4,\qquad m=1728d u^2,\qquad v^4+d u^2=B^p,
\tag{2}
$$
with positive integers $v,u,B$, $B>1$, $(B,6p)=1$, and $v,du,B$ pairwise coprime. In particular the four-field list before the dyadic analysis in §1 still applies.

All prime valuations of 108 are smaller than four, so $m'=108w^4$ for an integer $w$. Now $m/108=16n-w^4$ is an integer and equals $dt^2$. Also $[k]=[-3n]$. If $w$ were odd then $d,t$ would both be odd, so $v_2(J)=2$, which is excluded by R2102. Hence $w=2v$ and $16\mid dt^2$ forces $4\mid t$ since $d$ is squarefree. Substitution with $t=4u$ gives (2). The coprimality follows directly from $(m,n)=1$, as in (1). This construction uses the original $p$-exception to force $n=B^p$ and $v_2(J)\ne2$. It requires no Galois-image assertion about an elliptic curve with invariant $1728-J$.

In fact the original quotient for (2) also belongs to $\{\mathbf Q(i),\mathbf Q(\sqrt{-3})\}$. Write $e=v_2(d)\in\{0,1\}$ and $\ell=v_2(u)$, so $b=v_2(J)=6+e+2\ell$. The possible ramified rows with $b\ge6$ are 6 and 9. For $b=6$, both $d,u$ are odd, $v$ is even, and $\sqrt[3]{J}/4\equiv3du^2/n\equiv3\bmod8$. This forces $K_2$ to have class $7$, so $K=\mathbf Q(i)$. For $b=9$ one has $e=\ell=1$. Put $\sqrt[3]{J}=8h$. The R2102 formula gives the class of $-3(4h^2+6h+9)$, equal to $7$ for $h\equiv1\bmod4$ and $3$ for $h\equiv3\bmod4$. Only the first can occur; it gives $K=\mathbf Q(i)$ and $d/2\equiv3\bmod4$, since $v$ is odd and $h\equiv 3(d/2)(u/2)^2/n\bmod4$. Valuations $7,10,11$ are excluded, $12$ would require 2 to split, and all remaining possible valuations give unramified $K_2$. Thus they require $K=\mathbf Q(\sqrt{-3})$. In particular $p\equiv1\bmod3$ in (2) forces the Gaussian row; then R15 gives $du^2=z^3$ for an integer $z>0$, and $Y^2=X^3+3zX+2v^2$ represents the same original $J$ up to quadratic twist.

### 3. Exclusions valid for the original invariant

The following entries give sufficient conditions for excluding (1), throughout with $p>37$.

| $d$ | Additional condition sufficient for exclusion |
|---|---|
| $1,2,3$ | every $p>37$ |
| $5$ | $p>499$ |
| $6$ | $p>563$ |
| $7$ | $p\ge337$ and $p\equiv5\bmod12$ |
| $11$ | $p\ge557$ |
| $13$ | $p\ge3491$ |
| $15$ | $p\ge743$ |
| $19$ | $p\ge1031$ |
| prime $d\equiv19\bmod24$ and $(h(\mathbf Q(\sqrt{-d})),6)=1$ | $p$ sufficiently large for that $d$ |

For $d=1$ use Bennett–Chen, *Multi-Frey $\mathbf Q$-curves and the Diophantine equation $a^2+b^6=c^n$*, Algebra Number Theory 6 (2012), Theorem 1. For $d=2$ and $6$ use [Pacetti–Villagra Torcomian, final author version, Theorems 8.1–8.2, pp. 33–34](https://arxiv.org/pdf/2007.11486#page=33). Their thresholds are $p>5$ and $p>563$ respectively. For $d=3$ the only nontrivial primitive solutions with exponent at least three are $(\pm47,\pm2,\pm7,4)$ by [Koutsianas, Theorem 1, p. 1, final v4](https://arxiv.org/abs/1805.07127).

For the other explicit rows use [Golfieri Madriaga–Pacetti–Villagra Torcomian, §§3.2, 3.4, 3.6–3.11, pp. 9–14](https://arxiv.org/pdf/2109.07291#page=9). For $d=11$, both $x,y$ units at 3 would give $3\mid B$, since $11\equiv-1\bmod3$. Thus their condition $3\mid xy$ is automatic. For $d=15$, $B$ odd forces $2\mid xy$, which is one of the alternatives of Theorem 3.7. Theorem 3.4 for 7 allows $p\equiv5,7\bmod12$; R15 leaves only the first. Theorems 3.6 and 3.8 give the rows for 13 and 19.

For 5, the equation treated in that paper is (1) of its introduction with exponent six, and the proof in §3.2 eliminates all the non-CM systems of its sixth-power Frey curve for $p>37$. The displayed statement Theorem 3.3 in that preprint prints $y^5$; here the input is the sixth-power calculation in the proof. To remove the CM systems, use [Pacetti–Villagra Torcomian, Theorem 5.2, p. 28](https://arxiv.org/pdf/2007.11486#page=28) with their final value $N_5=499$. A prime $q\mid B$ exists and satisfies $q\nmid6dxy$. In $\mathbf Q(\sqrt{-d})$ the factors $x\pm y^3\sqrt{-d}$ have product $B^p$ and have disjoint support over $q$. At a prime of the factor $x+y^3\sqrt{-d}$ the Frey model of that paper has $a_1=6y\sqrt{-d}$ a unit and $a_3=-4d(x+y^3\sqrt{-d})$ in the maximal ideal, with $a_2=a_4=a_6=0$. Its discriminant vanishes and $c_4=a_1^4-24a_1a_3$ is a unit. This is genuine multiplicative reduction at a prime of residue characteristic greater than three, as required in Theorem 5.2. A CM newform has projectively dihedral or abelian residual image there, incompatible with the resulting large projective image for $p>499$. The same multiplicative place is available for every $d$ in (1). The last row of the table uses the final statement [Golfieri Madriaga–Pacetti–Villagra Torcomian, Rev. Mat. Iberoam. 41 (2025), Theorem 3.24, p. 1920](https://ems.press/content/serial-article-files/51080#page=24). Its class number belongs to the auxiliary field $\mathbf Q(\sqrt{-d})$.

For (2) the corresponding fixed-coefficient exclusions are:

| $d$ | Additional condition sufficient for exclusion |
|---|---|
| $1,2,3$ | every $p>37$ |
| $5,6,7$ | respectively $p>499,\ p>563,\ p>349$ |
| prime $d\equiv3\bmod8$ with $3\nmid h(\mathbf Q(\sqrt{-d}))$ | $p$ sufficiently large for that $d$ |

For $d=1,2$ use [Bennett–Ellenberg–Ng, Theorem 1, p. 1](https://www.cs.uleth.ca/~nathanng/RESEARCH/BeElNgdraftFINAL.pdf): the possible exponent 5 for $d=2$ does not occur here. For $d=3$ use [Pacetti–Villagra Torcomian, §7.0.1, p. 30](https://arxiv.org/pdf/2007.11486#page=30), which deduces nonexistence for $p>17$ from the Dieulefait–Jiménez Urroz calculation and Koutsianas, Proposition 5.4. For $5,6,7$ use Theorems 7.1–7.3 of the same paper, pp. 31–33. The asymptotic row follows from [Golfieri Madriaga–Pacetti–Villagra Torcomian, Theorem 3.23, p. 1917, with proof through p. 1920](https://ems.press/content/serial-article-files/51080#page=21).

The two asymptotic bounds depend on the chosen squarefree coefficient. The two exact primitive reductions and the local field classification were proved without bounding $d$. The $d=1$ sextic row also follows from the earlier negative-square $c_4$ result with cube numerator. Neither reduction requires a chosen integral Weierstrass model with coprime short coefficients.

### 4. A uniform lower bound on the variable sextic coefficient when the denominator is a square

In (1), suppose that $d$ is even and $n$ a square. For every fixed $\epsilon>0$, and all sufficiently large original $p$,
$$
                         d\gg_\epsilon p^{1-\epsilon}.
\tag{3}
$$
This applies also when the denominator is a square with nontrivial cube class. In particular all fixed even squarefree coefficients on this whole square-denominator row give bounded $p$, including coefficients outside the explicit table of §3.

To prove this, write $B=C^2$. By §1 and the square-class formula, $k=K=M=\mathbf Q(\sqrt{-3})$. Since $d$ is even, $v_2(J)=7+6v_2(y)\ge13$ has nonzero residue modulo three, so the original projective inertia at two contains a group of order three (R2102). The true cubic extension $H_2/M$, $H_2=\mathbf Q(E[2])$, is nontrivial: otherwise the mod-two image would fix a nonzero vector, yielding a rational two-isogeny, contrary to Lemos, Theorem 1.1. Write $\theta$ for either faithful cubic character and $f_2$ for its prime-to-$p$ ring class conductor. Then $f_2\ll d$, with an absolute constant. Indeed the integral short equation in §1 has discriminant $-1728d^2 B^p$. At all $q\ge5$ outside $dB$ its two-torsion is unramified. At $q\mid B$, its $c_4=-144dy^2$ is a unit, while its discriminant valuation is even. On the Tate curve the two-division field is obtained by taking the square root of a Tate parameter of even valuation. This is unramified over the maximal unramified extension at odd $q$, and a quadratic twisting character acts trivially on $E[2]$. At $q\ge5$ dividing $d$ any ramification of the cubic character is tame and is accounted for by one factor $q$ in the ring conductor. At two, a cubic character of $M_2^\times$ kills the principal units. At three the subgroup $1+9\mathcal O_{M,3}$ is in the cubes: logarithm on that subgroup has absolute valuation at least two, and division by three stays in the exponential domain. These give uniform bounds for the remaining two local ring depths. The character kills the rational local scalars by transfer for a dihedral cubic character.

If $p\mid d$, (3) follows from $d\ge p$. Otherwise this same integral model is good at $p$ and $\theta$ is unramified there. The uniformizer is rational as $p$ is inert in $M$, so $\theta_p=1$. At two either $\theta_2$ is unramified or both the dyadic cubic comparison and the projective rotation have a nontrivial cubic inertia part. All hypotheses of [R2093, original theorem](R2093-two-physical-fourier-inversions-for-the-original-unramified-two-division-character.md) now hold. Its $\sqrt3 f_2>p^{1-\epsilon}$ proves (3). No bound on the order or number of primes of $C$, $x$, or $y$ has entered.

There is also a direct older estimate on the different row where $K=M$ and $B$ is a cube, with no restriction on $2\mid d$. For $d>1$ the original invariant is not a cube. In R2040 the product of primes $q\ge5$ where $3\nmid v_qJ$ now divides $d$; all poles have depth divisible by three, and all other positive valuations outside $d$ are multiples of six. There are no positive odd contacts for $J-1728$ at $q\ge5$ because $m'=1728x^2$. Consequently R2040 gives $p^2\ll d\log^5(3d)$. This last consequence uses precisely its original $K=M$ hypothesis.

