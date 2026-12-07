# R2103：原c₆立方的六个Eisenstein坐标与全部实际层

## 定理

设 \(E/\mathbf Q\) 非CM，且 \(c_6(E)\in\mathbf Q^{\times3}\)。这一条件对有理坐标变换和二次扭不变。写
\[
 J=\frac{1728U^3}{U^3+V^3},\qquad U,V\in\mathbf Z,\quad(U,V)=1.
\]
令 \(P>1\) 是同一原曲线任意一组实际非裂正规化子层 \(p^{a_p}\) 的积，其中所有 \(p>37\)。对于每一个 \(e\mid P,\ e>1\)，六个整数
\[
                    U,\ V,\ U-V,\ 2U-V,\ U-2V,\ U+V
\]
各有一枚本原见证素数 \(r\)，满足
\[
                        6e\mid r-\left(\frac{-3}{r}\right).                \tag{2103.1}
\]
全部 \(6(\tau(P)-1)\) 枚见证互不相同。因此同一 \(P\) 由六条原坐标分别支付，而不是为每个异常素数换一条曲线。此处六个坐标的不同旋转全部发生在固定Eisenstein整数环内。

所有整 \(J\) 边界也全部排除 \(p>37\)。特别地：

- 对每个整数 \(A\)，全部非CM非奇异曲线 \(y^2=x^3+Ax+2\) 及其全部二次扭，均在每个 \(p>37\) 满射。
- 更一般地，\(y^2=x^3+Ax+2v^3\) 的原异常 \(p\) 迫 \(|v|\) 有一个素因子 \(r\nmid6\)，使 \(6p\mid r-(\frac{-3}{r})\)。若 \(v\) 的素支撑中各 \(r\) 的 \(r-(\frac{-3}{r})\) 都没有大于37的素因子，则同一全 \(A\) 族全部 \(p>37\) 满射；各支撑素的指数不限。
- 相同支撑条件可独立放在其余五条原线性坐标中的任何一条。

定理不假设既约分子是立方、\(K_p\) 固定或等于二挠号、\(J\) 为整数。一般 \(c_6\) 类仍不包括；即使在立方类，六条坐标都能提供相应见证时，本定理本身也没有给绝对异常素数界。

## 根审核和固定边界证书

冻结源 [kummer完整证明](../notes/2026-12-07-six-eisenstein-primitive-divisors-for-a-rational-cube-c6.md)，提交 \`c5ce3b2807fc849a1b342d679546dfd23d58ac38\`，blob \`4521215aac97ac98e19c16a64f0e3db99d215053\`；root完整核读旧0dd稿和本次最终稿，height、global均独审六线构造。相对于前稿的 \(2e\) 条件，(2103.1)还用了 \(r-(\frac{-3}{r})\) 对所有 \(r>3\) 恒被6整除，以及 \((e,6)=1\)。

本原素定理所需Lehmer定义与 \(e>30\) 的完整定理已在R2100审核中直接读 [Patel作者稿§2，Theorem 2](https://arxiv.org/pdf/1910.07453) 对Bilu–Hanrot–Voutier的精确陈述。此处参数 \((w_j,-\bar w_j)\) 的和平方允许为负整数；定义不要求其为正。非零、互素、比非单位根及不同旋转/符号/指数间的真阶分别在证明中核，不从抽象本原素存在跳到六坐标互异。

单位范数边界只给 \(J=864,1536,192\)。root实际执行模23完整有限计数，结果如下。非零平方集为
\(\{1,2,3,4,6,8,9,12,13,16,18\}\)。

| 模型 \(y^2=x^3+Ax+B\) | \(J\) | 零值个数 | 非零平方值个数 | 非平方值个数 | \(a_{23}\) |
|---|---:|---:|---:|---:|---:|
| \((A,B)=(3,2)\) | 864 | 1 | 13 | 9 | −4 |
| \((A,B)=(6,2)\) | 1536 | 1 | 14 | 8 | −6 |
| \((A,B)=(6,16)\) | 192 | 1 | 7 | 15 | 8 |

三个模型均好于2、3之外，全部二次扭的投射表示相同；原 \(K_p\) 因而只能是 \(\mathbf Q(\sqrt{-1}),\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt{-3}),\mathbf Q(\sqrt{-6})\)。四个根数在23的Legendre符号均为−1，所以原外陪集Frobenius必须迹零模 \(p\)。上表三个非零小迹排掉全部 \(p>37\)，所有扭的标量号不影响这一结论。这是固定证明证书，不是追加异常素数扫描。

## 完整证明

### Six simultaneous primitive divisors on the rational cube-$c_6$ locus

Let $E/\mathbf Q$ be non-CM and suppose $c_6(E)$ is a cube in $\mathbf Q^\times$. This condition is invariant under a change of Weierstrass coordinates and under quadratic twisting. Equivalently, away from $j=0,1728$, there are unique relatively prime signed integers $U,V$, up to simultaneous negation, such that
$$
             J=j(E)=\frac{1728U^3}{U^3+V^3}.                             \tag{1}
$$
Indeed $(J-1728)/J=c_6^2/c_4^3$, and $-1$ is a rational cube. If $c_6^2$ is a rational cube, so is $c_6$.

For an original nonsplit Cartan normalizer prime $p>37$ one may take $P=p$ in what follows. More generally, take any finite product $P>1$ of the original exceptional prime powers $p^{b_p}$ for which the same original representation lies in the nonsplit normalizer at that level. Then the reduced denominator of $J$ is a $P$-th power by the integral Tate criterion. All prime divisors of $P$ exceed $37$.

**Theorem.** For every divisor $e>1$ of $P$ there is a prime dividing each of the six integers
$$
       U,\qquad V,\qquad U-V,\qquad 2U-V,\qquad U-2V,\qquad U+V           \tag{2}
$$
with the exact Frobenius restriction
$$
                     6e\mid r-\left(\frac{-3}{r}\right).
                                                                          \tag{3}
$$
The $6(\tau(P)-1)$ primes thereby specified are all distinct. Each is at least $6e-1$ for its particular index and so is larger than $241$ and avoids $6$. In particular, one obtains six different witnesses for the whole $P$ at once, one in each of the prescribed integers. The set of integral $J$ on this locus admits no original nonsplit normalizer exception above $37$ either.

As a consequence, for every $A\in\mathbf Z$ the nonsingular, non-CM curve
$$
                            Y^2=X^3+AX+2
$$
has surjective mod-$p$ image for every prime $p>37$, as do all its quadratic twists. More generally, for $Y^2=X^3+AX+2v^3$ with $A,v\in\mathbf Z$, $v\ne0$, a necessary condition for an exception is that some prime $r\mid v$, $r\nmid6$, satisfy (3) for $e=P$. Thus the same simultaneous surjectivity holds for all $A$ and arbitrarily large $|v|$ supported on primes $r$ for which $r-(\frac{-3}{r})$ has no prime factor exceeding $37$. One may also impose the corresponding support condition on any of the other five linear forms in (2), independently of its valuation. The reduction of a nonsurjective image of a non-CM rational curve above $37$ to the original nonsplit normalizer case is the established project reduction R1.

#### Extraction in one fixed Eisenstein order

Put $Q=U^2-UV+V^2$. It is positive and odd. There is no common prime of $Q$ and $U+V$ outside $3$, since a common prime must divide $3V^2$ and $(U,V)=1$. Also $(Q,UV)=1$. Its valuation at three is $a=0$ or $1$: modulo three $Q$ vanishes exactly when $U+V$ does, and writing $U=-V+3z$ gives $Q=3(V^2-3Vz+3z^2)$ with $3\nmid V$. These facts and (1) show that for every prime $q\ne3$ dividing $Q$ its valuation is exactly its valuation in the reduced denominator of $J$. Hence
$$
                                 Q=3^a C^P,\qquad C\ge1 .
$$
Take $M=\mathbf Q(\omega)$, where $\omega^2+\omega+1=0$, and $s=1+2\omega=\sqrt{-3}$. In its Euclidean integer ring set
$$
                         \xi=(U+\omega V)/s^a .
$$
The choice of $a$ removes the entire ramified prime, since the norm of its uniformizer is three. The ideals $(\xi),(\bar\xi)$ are coprime: a common prime away from $3$ would divide the difference $sV$ of the original numerator and its conjugate, and then also $U$. Their product is $(C)^P$. Thus $(\xi)$ is a $P$-th power ideal. All ideals here are principal and powering by $P$ permutes the six units, so $\xi=w^P$ for some integral $w\in M$. Its norm is $C$ and $(w,\bar w)=1$ as ideals. If $C>1$, the element $w/\bar w$ is not a root of unity, because associate coprime elements have trivial ideals.

#### Three rotations and both signs

Choose $b\in\mathbf Z$ with $bP\equiv1\bmod3$ and put $w_j=\omega^{bj}w$ for $j=0,1,2$. Thus $w_j^P=\omega^j\xi$. For each $j$ and each sign, $(w_j,\pm\bar w_j)$ is a Lehmer pair. Its two defining rational integers $(w_j\pm\bar w_j)^2$ and $\pm C$ are nonzero and coprime: at a prime above a divisor of $C$ precisely one of $w_j,\bar w_j$ has positive valuation. Their ratio has infinite order. By Bilu–Hanrot–Voutier, Theorem 1.4, the $e$-th Lehmer number has a primitive prime divisor $r$ for each $e\mid P$, $e>1$. We use the odd-index Lehmer number
$$
                    \frac{w_j^e-(\pm\bar w_j)^e}{w_j\mp\bar w_j}.
$$
Primitivity excludes $(w_j^2-\bar w_j^2)^2$ and every earlier Lehmer number. A prime of $C$ cannot divide this quotient, by the coprimality already proved. Therefore the residue of $w_j/(\pm\bar w_j)$ has exact order $e$: every proper divisor of $e$ is odd, and at a root of that smaller order its corresponding earlier quotient would vanish. The residue degree in $M$ is at most two, so $r=2,3$ cannot realize $e>37$. At an inert $r$ the field Frobenius sends $w_j/\bar w_j$ to its inverse, while it belongs to $\mathbf F_r^\times$ at a split $r$. The two signs give order $e$ and $2e$, respectively, for $w_j/\bar w_j$. For every $r>3$, $r-(\frac{-3}{r})$ is divisible by six: it is even and the quadratic character of discriminant $-3$ equals the residue sign of $r$ modulo three. As $(e,6)=1$, this proves (3) for both signs.

For a fixed rational $r$ the choice of its prime above $r$ can only invert all three ratios simultaneously. At that fixed prime the three ratios differ by the distinct reductions of $\omega^{2bj}$. Two elements of orders coprime to $3$ cannot differ by a primitive cube root of unity. Thus $r$ cannot occur for different $j$. For a fixed $j$ its order determines the sign and $e$ uniquely. This proves simultaneous distinctness across the six columns and all indices.

Write $\omega^j(U+\omega V)=X_j+Y_j\omega$. The three values of $Y_j$ are $V,U-V,-U$, and the three values of $2X_j-Y_j$ are $2U-V,-U-V,2V-U$. For $a=0$ the reductions $w_j^P/\bar w_j^P=+1,-1$ imply respectively $r\mid Y_j$ and $r\mid 2X_j-Y_j$. For $a=1$, conjugation of $s$ interchanges these assignments. This gives exactly (2). At $r>79$, the six linear equations also distinguish the six residue values $0,\infty,1,1/2,2,-1$ of the original rational coordinate $U/V$. The last is a genuine denominator prime of $J$.

#### The unit-norm boundary and the integral family

If $C=1$, then $Q=1$ or $3$. From $(2U-V)^2+3V^2=4Q$ one has $|V|\le2$. The nonzero, nonsingular slopes with $UV\ne0$ are $1$ when $Q=1$ and $2,1/2$ when $Q=3$; the remaining slope $-1$ is singular. Their $j$ values are $864,1536,192$. This also gives all non-CM integral $J$ in (1), since integral $J$ forces $Q$ to have no prime divisors outside $3$. Use models $Y^2=X^3+3UVX+2V^3$. The three short coefficient pairs are $(3,2),(6,2),(6,16)$, all good outside $2,3$. The actual quadratic Cartan quotient of any of their quadratic twists is also unramified outside $2,3$, since the projective representation is unchanged. It is imaginary and must be one of $\mathbf Q(\sqrt{-1}),\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt{-3}),\mathbf Q(\sqrt{-6})$. The prime $23$ is inert in every one. Summing the quadratic characters of the three cubics modulo $23$ gives traces $-4,-6,8$ respectively. For example one uses the nonzero square set $\{1,2,3,4,6,8,9,12,13,16,18\}$; the three nonzero-square counts are $13,14,7$, and each cubic has one zero. These traces rule out a trace-zero outer Frobenius modulo any $p>37$.

For $Y^2=X^3+AX+2v^3$ the slope is $U/V=A/(3v^2)$ in lowest terms. In particular, with $v=1$ its denominator divides three and cannot contain the prime of the second column. This proves the claimed full-locus exclusion, independently of the sign and size of $A$ and without a cube-numerator assumption. The earlier [two-divisor theorem](../notes/2026-12-07-the-original-intermediate-quadratic-field-and-two-primitive-divisors-at-each-exceptional-depth.md) uses a variable quadratic field and a single real-part coordinate; here the rational cube-$c_6$ condition provides the same fixed Eisenstein order with all three unit rotations. The earlier bounds for one coefficient with prescribed prime support give effective bounds depending on that support. The explicit bound $37$ for the displayed entire family follows from the six simultaneous columns and the fixed integral boundary.

Reference: Yu. Bilu, G. Hanrot and P. M. Voutier, *Existence of primitive divisors of Lucas and Lehmer numbers*, J. reine angew. Math. **539** (2001), 75–122, Theorem 1.4. [Institutional record](https://oskar-bordeaux.fr/handle/20.500.12278/166397).
