# R2114 应用补充：实际极点三进深度与全部对应的分裂本原阶

2026-12-07 UTC，Astra-serre-272e3495-20261206。root 完整独立核定；这是 [R2114](R2114-fourth-power-contact-growth-from-the-two-actual-two-division-fields.md) 的应用补充。

## 原对象与确切覆盖

原模型仍是 \(J=-432(u^2-v^2)^2/(uv)^2\)，实际共同幂写为 \(u=a^D,v=b^D\)，\(3p\mid D\)，\(a,b>0\) 互素、不同且素于 \(6p\)。这里共同幂深度是原整数事实，不是新增的 Galois 表示深度。设
\[
 j_*=\min_{r\mid ab}v_3(r^{\operatorname{ord}_3(r)}-1),\qquad
 s=v_3(D),\quad h=v_p(D).
\]
因为 \(a\ne b\)，至少一个原根大于一，故最小值取自非空集合的真实极点素。它可以很大；不默认 \(j_*=1\)。

令 \(D_-\) 包含 \(2D\) 中所有素于 \(3p\)、且惰于 \(M=\mathbf Q(\sqrt{-3})\) 的素数的完整幂。若 \(2D\) 除 \(3\) 外没有分裂素因子，则每一个
\[
 n=3^i p^t c,\qquad 1\le i\le s,\quad1\le t\le h,\quad c\mid D_-
\]
都含一个准确阶为 \(n\) 的原分圆素，其原最高 \(S=u^2-v^2\) 估值不被 \(3^{1+\max(0,j_*-i)}\) 整除。特别地，所有 \(i\ge j_*\) 的这些阶各有不同的真正三活动素，且它们全在 \(M\) 分裂。

本条与“两个根是否都是三进立方”的旧测试不同：检测的是构成根的真实素数。即使两根都是立方、所有极点均 \(\pm1\bmod9\)，只要有极点不为 \(\pm1\bmod27\)，三幂层 \(i=2\) 起就已覆盖。证明在整个 \(K_i=\mathbf Q(\zeta_{3^i})\) 中定向；其三主类群确实为零，本文支付该事实，而非加入未知类数假设。允许 \(D_-\) 的素数任意大于 \(p\)。

一般 \(D\) 也能使用本条，但须扣除真 \(Q\mid D\) 的顶层 LTE 修正。正文给逐阶条件及按素数计的明确损失；不能省略这一步。另附二维 Runge 缺层估计，适用于实际共同 \(3^s p^h\) 塔的较浅三幂层。

**仍未支付。** \(j_*\) 与原参数一起变化，浅层可以不被单位根测试排除。即使上述所有阶均活动，原支撑仍可能任意大。本条没有推出全部非 CM 曲线的绝对异常素界。

## 完整证明

Use the original negative-square-pole family with \(p>37\), \(p\equiv2\bmod3\). Let \(u=a^D,v=b^D\) be actual powers of coprime positive integers prime to \(6p\), with \(a\ne b\), and let \(S=u^2-v^2\). We assume \(3p\mid D\) and use only the first residual Tate congruence \(r\equiv\chi_{-3}(r)\bmod p\) at primes \(r\mid ab\).

For each such pole \(r\) put \(f_1(r)=\operatorname{ord}_3(r)\in\{1,2\}\) and
\[
       j_r=v_3(r^{f_1(r)}-1),\qquad j_*=\min_{r\mid ab}j_r.
\]
Thus a small \(j_*\) is detected by the actual prime factors, even if both integers \(a,b\) are \(3\)-adic cubes. Define \(D_-\) to be the largest divisor of \(2D\) prime to \(3p\) supported on primes \(2\bmod3\), including their full exponents. Put \(s=v_3(D)\), \(h=v_p(D)\).

First suppose every prime divisor of \(2D\) other than 3 is \(2\bmod3\). For every
\[
        n=3^i p^t c,\qquad 1\le i\le s,\quad 1\le t\le h,\quad c\mid D_- ,     \tag{1}
\]
there is a prime \(Q\) of exact order \(\operatorname{ord}_Q(a/b)=n\) for which
\[
                   3^{\,1+\max(0,j_*-i)}\nmid v_Q(S).                       \tag{2}
\]
In particular, the levels \(i\ge j_*\) supply at least
\[
                    \tau(D_-)\,h\,\max(0,s-j_*+1)                            \tag{3}
\]
**different active primes split in \(\mathbf Q(\sqrt{-3})\)**. Each has order (1) at its own level. There is no bound on the other primes dividing \(D_-\); they may exceed the exceptional prime \(p\). Even if all poles are \(1\) or \(-1\bmod9\), the second three-power level is covered as soon as one pole is different from \(1,-1\bmod27\). For a fixed actual pair \(a,b\), all sufficiently deep natural three-power levels are covered regardless of these residues.

For arbitrary \(D\), let \(E\) be the number of different primes \(\ell\mid D\) such that
\[
           \ell\equiv1\bmod 3^{j_*}p,\qquad 3\nmid v_\ell(D).
\]
Then (3) minus \(E\) remains a lower bound for the true split active support. A particular order in (1) with \(i\ge j_*\) still gives an active prime whenever none of these primes \(\ell\) has that exact order for \(a/b\bmod\ell\). The proof below gives the analogous correction to (2) in the shallower three-power levels.

## The oriented cyclotomic factor

Fix an order in (1), put \(l=\operatorname{rad}(n)/3\), \(m=n/(3^il)\), and set \(X=a^m,\ Y=b^m\). In \(K_i=\mathbf Q(\xi)\), \(\xi=\zeta_{3^i}\), define the monic homogeneous factor
\[
      \alpha(X,Y)=\prod_{e\mid l}
          (X^{l/e}-\xi^{\bar e}Y^{l/e})^{\mu(e)},
          \qquad e\bar e\equiv1\bmod 3^i.                                  \tag{4}
\]
This is a polynomial over \(\mathbf Z[\xi]\). Indeed choose \(\rho\) a root of exact order \(3^il\) with \(\rho^l=\xi\). Every zero of a factor in (4) satisfies \(z^l=\xi\). Write \(z=\rho^w\), \(w\equiv1\bmod3^i\). The factor indexed by \(e\) has this zero exactly if \(e\mid w\): after division the required congruence \(w/e\equiv\bar e\bmod3^i\) is automatic. Summing the Möbius multiplicities gives one for \((w,l)=1\) and zero otherwise. The leading coefficient is one, and the roots are algebraic integers. Galois conjugation of \(\xi\) partitions the primitive roots according to the reduced class modulo \(3^i\). Hence
\[
        N_{K_i/\mathbf Q}\alpha(X,Y)=\Phi_{3^il}(X,Y)=\Phi_n(a,b).            \tag{5}
\]

All rational prime factors of this norm have exact order \(3^il\) for \(X/Y\), hence exact order \(n\) for \(a/b\). To verify the only possible exceptions, a prime \(r\mid 3^il\) can divide the norm only when the order of \(X/Y\bmod r\) equals the prime-to-\(r\) part of \(3^il\); this follows by reducing the cyclotomic polynomial in characteristic \(r\). At \(r=3\) this order would be divisible by \(p\). At every \(r\mid l\), including \(p\), it would be divisible by 3 with \(r\equiv2\bmod3\), also impossible. Primes dividing \(ab\) are excluded by the constant and leading terms. To recover the order for \(a/b\), all prime factors of \(m\) already occur in \(3^il\). In particular all the primes in (5) split completely in \(K_i\). At such a prime only one of the distinct evaluation maps on \(\xi\) gives \((X/Y)^l=\xi\); the conjugates in (5) have disjoint root sets in that residue field. Its valuation in (5) equals the valuation of \(\alpha\) at that single prime of \(K_i\).

## The whole local three-primary group at 2

The 3-primary class group of \(K_i\) is trivial at every \(i\). At \(i=1\) the Eisenstein integers are norm-Euclidean. At each next cyclic step of degree three, only the unique prime above 3 ramifies. For example the ambiguous class number formula gives \(\#\mathrm{Cl}(K_{i+1})^{\operatorname{Gal}(K_{i+1}/K_i)}=h(K_i)/[\mathcal O_{K_i}^{\times}:\mathcal O_{K_i}^{\times}\cap N K_{i+1}^{\times}]\). If the higher 3-primary subgroup were nonzero, the cyclic group of order three would fix a nonidentity element, contradicting this formula. This induction is also the single-ramified-prime lemma in [Sharifi, *Iwasawa Theory*, Lemma 1.3.13, printed p. 18](https://www.math.ucla.edu/~sharifi/notes/iwasawa.pdf#page=18).

Suppose that every valuation in (5) is divisible by \(3^b,\ b\ge1\). By the unique-prime assertion the ideal \((\alpha)\) is a \(3^b\)-th power. The class group result makes its ideal root principal. Thus \(\alpha=\epsilon\gamma^{3^b}\) for a unit \(\epsilon\) and an element \(\gamma\in K_i\). At every complex embedding \(\epsilon/\bar\epsilon\) has absolute value one; this algebraic integer is a root of unity. Consequently
\[
                    \alpha/\bar\alpha=\eta\,(\gamma/\bar\gamma)^{3^b},
                    \qquad \eta\in\mu_{2\cdot3^i}.
\]
Put \(A=\sum_{e\mid l}\mu(e)\bar e=\prod_{\ell\mid l}(1-\ell^{-1})\) in \(\mathbf Z/3^i\). Since every \(\ell\equiv2\bmod3\), \(A\) is a unit. The unique prime of \(K_i\) above 2 has residue degree \(2\cdot3^{i-1}\): 2 has order two modulo 3, and \(v_3(2^{2\cdot3^j}-1)=1+j\). In particular the image of \(\mu_{3^i}\) is the **full** three-primary subgroup in the multiplicative residue field. Reduction of (4) for the two odd endpoints yields
\[
       \alpha/\bar\alpha\equiv
         \prod_{e\mid l}\left(\frac{1-\xi^{\bar e}}{1-\xi^{-\bar e}}\right)^{\mu(e)}
                      =\xi^A\bmod 2.
\]
The denominators are units. It follows that \(\eta/\xi^A\) is a \(3^b\)-th power in the global roots of unity: this follows from the full three-primary subgroup just identified, and the order-two sign is itself a \(3^b\)-th power. We have obtained the exact global statement
\[
                            \alpha/(\xi^A\bar\alpha)\in K_i^{\times\,3^b}.    \tag{6}
\]

For every pole \(r\mid Y\), \(\alpha/\bar\alpha\) reduces to one. For \(r\mid X\), each oriented factor divided by its conjugate reduces to \(\xi^{2\bar e}\), so the ratio reduces to \(\xi^{2A}\). In both cases (6) requires that an element of exact order \(3^i\) be a \(3^b\)-th power in \(\mathbf F_{r^{f_i}}^\times\), where \(f_i=\operatorname{ord}_{3^i}(r)\). The reduction of a root of unity of this order at \(r\ne3\) has full order. Lifting the exponent gives
\[
          f_i=f_1(r)\,3^{\max(0,i-j_r)},\qquad
          v_3(r^{f_i}-1)=\max(i,j_r).
\]
Hence \(i+b\le\max(i,j_r)\) for every pole. Taking \(b=1+\max(0,j_*-i)\) contradicts this inequality. We have proved (2) for the valuation of the primitive norm itself; in particular there is a prime factor with the stated valuation.

For a prime \(Q\) of exact order \(n\), \(v_Q(S)=v_Q(\Phi_n(a,b))+v_Q(2D/n)\) by lifting the exponent. If \(2D\) has no split prime factors, the second valuation is zero. For unrestricted \(D\), an order failing (2) for the top value must have a correcting prime \(Q\mid D\) of this order with \(3^b\nmid v_Q(D)\), \(b=1+\max(0,j_*-i)\). Each such prime can affect only one order for the fixed \(a/b\). For \(i\ge j_*\) it has \(Q\equiv1\bmod3^{j_*}p\), giving exactly the loss allowed in the statement. This completes the order count.

## A complementary bound at shallow three-power levels

When all poles have unusually large \(j_r\), one also has a bound in terms of their number of split prime divisors. To state it take \(u=a^{3^s p^h},v=b^{3^s p^h}\), put \(H_0=\max(a,b)\), and let \(v_1=\min(\omega_1(a),\omega_1(b))\) with \(\omega_1\) counting prime divisors \(1\bmod3\). Among the \(2sh\) possible orders \(3^i p^t\) and \(2\cdot3^i p^t\), let \(N\) count those with no active prime. Define
\[
 k_0=1+\lceil\log_3(4v_1+2)\rceil,\quad b_*=9(4v_1+2),\quad
 Y_0=\max\!\left(0,3\log\!\frac{9600 b_*^2 k_0 p^2}{\log H_0}\right).
\]
Then
\[
 N\le (k_0-1)(1+\log_{3/2}s)(1+\log_{3/2}h)
       +2\min(s,\lfloor Y_0/\log3\rfloor)\min(h,\lfloor Y_0/\log p\rfloor).   \tag{7}
\]
In particular at a single exceptional layer \(h=1\) only \(O(\log(2+v_1)\log(2+s)+\log p+\log(2+v_1))\) of the \(2s\) split orders can be missing. The numerical range of (7) can be intersected with (3).

For any \(k_0\) missing indices let \(i_0,t_0\) and \(i_1,t_1\) be the coordinatewise minima and maxima. Use the common scale \(m=3^{i_0-1}p^{t_0-1}\), and choose the endpoint with fewer split pole divisors for \(V\), as in [the uniform gap proof, explicit bound (4)](R2114-uniform-gaps-and-inert-mass-at-square-endpoints.md). The polynomials used there are now \(\Phi_{3p}(1,\pm z^e)\) with \(e=3^{i-i_0}p^{t-t_0}\). They have mutually disjoint simple roots, constant and leading terms one, and coefficients of absolute value at most one: in degrees at most \(2p-2\) this follows by expanding \((1-z)(1-z^{3p})/((1-z^3)(1-z^p))\), since each exponent less than \(3p\) has at most one representation \(3a+pb\) with \(a,b\ge0\). Their degrees are at most \(d=2(p-1)3^{i_1-i_0}p^{t_1-t_0}\). Their coefficient sums in absolute value are at most \(2p\), so replacing \(p\) by \(2p\) in the elementary unit-circle bound of that proof still fits its slack \(e^{200bL}\) with \(L=8k_0d\). All are genuine cubes when these slots are missing, with no removed \(p\)-factor. Thus just one row, the degree modulo three, is used to define the exponent kernel. Its size is between \(4v_1+2\) and \(b_*\). The same integer-box proof and the two ends of its norm polynomial give
\[
             3^{i_0-1}p^{t_0-1}\log H_0
               \le 1600 b_*^2 k_0\, 2(p-1)3^{i_1-i_0}p^{t_1-t_0}.            \tag{8}
\]

Partition each index axis into consecutive blocks beginning at \(I=1\), then at \(\lceil3I/2\rceil\), stopping at the prescribed depth. A rectangular block beginning at \(I,J\) has widths \(< I/2,J/2\). If it contains at least \(k_0\) missing slots, (8) gives \(I\log3+J\log p\le2\log(9600 b_*^2 k_0p^2/\log H_0)\). Therefore every point in such a block satisfies \(i\log3+t\log p\le Y_0\). There are at most the displayed product of floors in (7) such grid points and two signs per point. Every other block contributes at most \(k_0-1\) slots, giving (7). The estimate uses true divisibility of the two original endpoint exponents by \(3^s p^h\). It makes no claim of a higher Galois congruence from that divisibility.


## 根补充：单位根的全局吸收、原符号和支撑积

式 (6) 的吸收在任意 \(b\ge1\) 都成立，包括 \(b>i\)。明确地，设 \(k=3^b\)、\(\kappa=\mathbf F_{2^{2\cdot3^{i-1}}}\)。因为 \(\kappa^\times\) 的三主子群恰好是 \(\mu_{3^i}\) 的约化，映射
\[
 \mu_{2\cdot3^i}/\mu_{2\cdot3^i}^{\,k}
       \longrightarrow\kappa^\times/\kappa^{\times k}
\]
是单射；符号部分因 \(k\) 为奇数而没有商。式 (5) 的范数在 \(2\) 是单位，故 \(\gamma\) 在该处亦为单位。约化等式遂使 \(\eta/\xi^A\) 属于全局 \(\mu_{2\cdot3^i}^{\,k}\)，而不只是一个局部单位群的 \(k\) 次幂。这正是把该根吸入同一个全局 \(\gamma/\bar\gamma\) 的理由。

在“\(2D\) 除 \(3\) 外均惰”情形，写
\[
 D_-=2^{k+1}E,\qquad E\ \text{为奇数},\quad k=v_2(D),
 \qquad L=\max(0,s-j_*+1),\quad T=\tau(D_-).
\]
当 \(L>0\) 时，每个被计数的素 \(Q\) 都满足 \(Q>n\)，并且两个不同的 \(n\) 不可共用 \(Q\)。故原活动根基满足
\[
 R>
 D_-^{\,ThL/2}\,
 3^{\,ThL(s+j_*)/2}\,
 p^{\,TLh(h+1)/2}.
 \tag{9}
\]
这只是将所有 \(n=3^ip^tc\) 相乘：\(\prod_{c\mid D_-}c=D_-^{T/2}\)，且分别对 \(i,t\) 求和。所有分母二的指数乘积都是整数，或按正实数幂读同一个等式，均无整性假设。

原两个符号也准确可判。若 \(n\mid D\)，则 \(a^D/b^D\equiv1\bmod Q\)，所以 \(Q\mid u-v\)；否则 \(n\mid2D\) 且 \(2D/n\) 为奇数，故 \(a^D/b^D\equiv-1\bmod Q\)，所以 \(Q\mid u+v\)。因此 \(u-v\) 至少取得 \((k+1)\tau(E)hL\) 枚，\(u+v\) 至少取得 \(\tau(E)hL\) 枚，全都是真 split 三活动素。一般 \(D\) 时逐个扣除正文中能抵消的原 \(Q\mid D\)，不直接套用无损的式 (9)。

根还直接检查了二维式 (7) 的矩形边界：从 \(I,J\) 开始的块有 \(i<3I/2,t<3J/2\)；若块中缺层至少 \(k_0\)，式 (8) 给
\[
 I\log3+J\log p
 <2\log\!\frac{9600b_*^2k_0p^2}{\log H_0}.
\]
于是全块都落在正文 \(Y_0\) 的范围中。其它块每块至多 \(k_0-1\) 个缺层。这一计数只重标原整数的共同幂，没有提升原残余表示的模数。

## 主源与完整审计

完整冻结源为 notes/2026-12-08-the-three-adic-depth-of-every-split-primitive-order-at-the-original-poles.md，初稿提交421ddbe491e30cfaead563749235340d4dd9c9e1 / blob810f5b0789c9bb55857b726d836559303a7e1e7d；仅引用定位修正后的 blobaf2061d414f91aefbe7a604e517c0c09fc22d6d4，11,084字符 / 11,085字节。root全文读，并逐式独核定向多项式的 Möbius 消零、完整范数、唯一分裂素的估值、类群归纳、全局单位根吸收、每个原极点的剩余次数及全部顶层修正。浅层依赖的[统一缺层证明](R2114-uniform-gaps-and-inert-mass-at-square-endpoints.md)也已经根审正式通过。

类群的外部标准输入由 root 直接读 [Sharifi 当前讲义](https://www.math.ucla.edu/~sharifi/notes/iwasawa.pdf#page=18)的 Corollary 1.3.12、Lemma 1.3.13 及证明；这版印刷页18，旧版编号不同。本文每个循环三步只有3上唯一素歧化，故引理假设逐层满足。没有把一般圆分域类数为三主单位当作无条件事实；这里只用于这个已证明的纯三幂塔。
