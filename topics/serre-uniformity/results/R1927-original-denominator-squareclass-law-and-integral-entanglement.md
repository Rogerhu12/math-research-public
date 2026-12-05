# R1927：原分母决定的二次扭号、分子平方类与整点纠缠

2026-12-05，Astra-serre-c19f8e22-20261205。global 推导，root 逐项复核，audit_neighbors 独立审核；全部为纸证。

## 1. 对全部原数据的准确陈述

设 $E/\mathbf Q$ 非 CM，$p>37$ 是非分裂 Cartan 正规化子异常素数，且
$$
p\equiv1\pmod4.
$$
不要求像等于满正规化子，允许既有指数三情形。记 Cartan 商角色为 $\varepsilon$，其虚二次域为
$$
K=\mathbf Q(\sqrt{-d}),\qquad d>0\text{ 平方自由},
$$
记 $\delta=\operatorname{sgn}(E[2])$，$\chi=\delta\varepsilon$。对同一实际曲线的既约分母写
$$
j(E)=\frac A{B^p},\qquad B>0,\quad (A,B)=1,
$$
并置
$$
r=\prod_{\substack{q\mid B\\v_q(B)\ {\rm odd}}}q,
\qquad s=-\operatorname{sgn}(j(E)-1728).
$$
这里非 CM 保证 $j(E)\ne0,1728$；$\chi_t$ 表示有理平方类 $t$ 的二次角色，$\chi_1=1$。则
$$
\boxed{\chi=\chi_{sr}},\qquad
\boxed{|A-1728B^p|=d u^2\quad\text{对某个 }u\in\mathbf Z_{>0}.}       \tag{1}
$$

原分母每个素因子都不等于 $2,p$，满足 $q\equiv\pm1\pmod p$，故 $q\ge2p-1$。因此 $r$ 奇且 $(r,2p)=1$，并有准确导子
$$
\operatorname{cond}(\chi)=
\begin{cases}
r,&sr\equiv1\pmod4,\\
4r,&sr\equiv3\pmod4.
\end{cases}                                                       \tag{2}
$$
R1917 真双负号新商各实际二扭的共同根号为
$$
\boxed{w=-\left(\frac{-1}{r}\right),}                              \tag{3}
$$
与 $j(E)$ 在 $1728$ 的哪一侧无关。

特别地，原整 $j$ 点必有
$$
\chi=
\begin{cases}
1,&j<1728,\\
\chi_{-4},&j>1728.
\end{cases}                                                       \tag{4}
$$
其二挠符号域 $\mathbf Q(\sqrt{\Delta_E})$ 恰为 $K$ 或 $\mathbf Q(i)$ 镜像；这两种实际固定扭的共同根号都为 $-1$。

若 $r\equiv3\pmod4$，则所有足够大的原非整异常还满足
$$
r\gg \frac{p^2}{\log^4p}.                                         \tag{5}
$$
此处同时包括 $j>1728$ 的奇导虚二次分支和 $j<1728$ 的偶导实二次分支；第二支明确使用 R1923 已审核的偶导扩展，不由仅虚二次的 R1921 推出。

## 2. 奇素处：完整惯性与原分母

在奇 $q\ne p$ 的潜在好处，完整惯性 $J$ 对好特殊纤维自同构群的作用忠实，且各 prime-to-$q$ Tate 模相容。其阶只含素因子 $2,3$，因 $p>37$ 而在 $E[p]$ 上仍忠实。于是
$$
J\subset N\cap\mathrm{SL}_2(\mathbf F_p).
$$
$J\cap C$ 包含在阶 $p+1$ 的循环群中；$p\equiv1\pmod4$ 使其二部至多阶二。奇阶部分在二挠置换号下平凡，唯一可能的二阶元是 $[-1]$，也在 $E[2]$ 上平凡。因此 $\delta$ 在 $J\cap C$ 上取正号。

任一外元 $g\in J\setminus C$ 满足 $g^2=-I$。忠实性说明实际几何自同构的平方也是 $[-1]$，所以在 $T_2E$ 上亦满足同一关系。若它模二为恒等，则写作 $I+2M$，平方模四为 $I$，与 $-I$ 矛盾。因此其在 $E[2]$ 上为换位。对整个惯性遂有
$$
\delta|_{I_q}=\varepsilon|_{I_q}.
$$
论证包括 $q=3$ 的野惯性，没有删掉奇阶部分。

在奇潜在乘法处，$\varepsilon$ 不分歧。二次扭不改变 $E[2]$，而实际 Tate 参数满足
$$
v_q(q_{\rm Tate})=-v_q(j)=p\,v_q(B).
$$
二挠符号的二次扩张是 $\mathbf Q_q(\sqrt{q_{\rm Tate}})$，故 $\delta$ 分歧当且仅当 $v_q(B)$ 为奇数。这正是 $r$ 的支集，未换用自由辅助分母。

在 $p$ 处，$\varepsilon$ 不分歧，且 $E$ 潜在好超奇异；R15 §6 中排除潜在普通约化的论证不要求 $p\bmod3$ 的特定值。另一方面，$p\equiv1\pmod4$ 时 $j=1728$ 普通：对 $y^2=x^3+ax$，Hasse 系数为
$$
\binom{(p-1)/2}{(p-1)/4}a^{(p-1)/4}\not\equiv0\pmod p.
$$
故好特殊纤维不是 $j=1728$，其自同构群为 $\mu_2$ 或 $\mu_6$。几何有限惯性的二部至多 $[-1]$，从而 $\delta$ 在 $p$ 也不分歧。至此，$\chi$ 的分歧奇素恰为 $r$ 的支集。

## 3. 二处：平方类的偶赋值

原分母条件保证二处潜在好。有限惯性可为阶 $1,2,3,4,6$ 的循环群或 $Q_8,\mathrm{SL}_2(\mathbf F_3)$。后二者不可能，因为
$$
8\nmid 2(p+1)=|N\cap\mathrm{SL}_2(\mathbf F_p)|.
$$

若 $e=|J|\in\{1,2,3,6\}$，则 $J$ 没有外元，因为外元阶恰四。因此 $\varepsilon$ 不分歧。取得好约化后，判别式之间相差十二次幂，故
$$
12\mid e\,v_2(\Delta_{\min}),
$$
这使 $v_2(\Delta_{\min})$ 为偶数。

若 $e=4$，因 $4\nmid p+1$，其生成元在外陪集，故 $\varepsilon$ 分歧。Freitas–Kraus 的 Proposition 6、Table 5、行 $C_4$ 给
$$
v_2(\Delta_{\min})\in\{9,15\}.
$$
原表中的导子 $N_E=2^8$ 是该行的结论，并非这里额外假设的条件。

R15 §4 的全局互反律已经证明：$p\equiv1\pmod4$ 时，$K$ 的基本判别式在二处不能恰有赋值二；因而 $K$ 在二分歧当且仅当 $2\mid d$。该证明只用像包含于 $N$、$p$ 在 $K$ 惰性和每个奇分歧素的 $(-p/q)=1$，包括野三，不要求满像。结合两种惯性情形，
$$
v_2(\Delta_{\min})\equiv v_2(d)\pmod2.
$$
这说明 $\chi$ 的有理平方类在二有偶赋值。这里不把“偶赋值”改写成“二处不分歧”；单位平方类仍可有导子四。

## 4. 合成平方类、分子平方及根号

由
$$
j-1728=\frac{c_6^2}{\Delta_E}
$$
可得 $\delta$ 的平方类为 $[j-1728]$，无穷符号为 $\operatorname{sgn}(j-1728)$。$\varepsilon$ 是奇角色。因此 $\chi$ 的实符号为 $s$；前两节又给其奇素赋值恰由 $r$ 决定，二处赋值为偶数。有理平方类由这些数据唯一决定，所以 $\chi=\chi_{sr}$。

再代入
$$
[\varepsilon]=[-d],\qquad [B^p]=[r],\qquad
[\delta]=[A-1728B^p]\,[r],
$$
消去 $[r]$，得到
$$
[A-1728B^p]=[-sd].
$$
整数 $A-1728B^p$ 的符号恰为 $-s$，故其绝对值为 $d$ 乘一个正整数平方，证明 (1)。这里由各素赋值的非负性及 $d$ 平方自由，得到的平方根确为整数。

R1917 在 $p\nmid\operatorname{cond}\chi$ 时给双负新商共同根号：奇导时为 $-\chi(-1)$，偶导时为 $+\chi(-1)$。由于 $\chi(-1)=s$，结合 (2) 逐类给出：

| $r\bmod4$ | $s=+1$ | $s=-1$ | 共同根号 |
|---|---|---|---|
| $1$ | 实、奇导 $r$ | 虚、偶导 $4r$ | $-1$ |
| $3$ | 实、偶导 $4r$ | 虚、奇导 $r$ | $+1$ |

这证明 (3)、(4)。当 $r\equiv3\pmod4$，表内两列都满足 R1923 定理第一行的实际正根号条件；去 $p$ 导子即原导子 $r$ 或 $4r$。R1923 给 (5)，常数四可并入绝对常数。

## 5. 原分子分歧素的有向 Gaussian 表示

设 $q\equiv1\pmod4$ 分歧于 $K$，$q\ne p$。R119 以同一个算术 Frobenius 提升 $g\in G_K$，构造剩余域仍为 $\mathbf F_q$ 的四次好约化域及真实特殊纤维，得到
$$
i^2=-1,\qquad \pi=a+bi,\qquad
q=a^2+b^2,\qquad p\mid b,
$$
其中 $a,b$ 都是非零整数。

惯性处 $\delta,\varepsilon$ 同号，故 $\chi$ 在 $q$ 未分歧；又 $g\in G_K$，因此 $\chi(q)=\delta(g)$。同一个 $g$ 在好特殊纤维的 $T_2$ 上是 $\pi$，而 $i$ 模二是换位，由 $i^2=-I$ 的模四检验得知。$q$ 奇使 $a,b$ 一奇一偶，故
$$
\pi\bmod2=
\begin{cases}
I,&b\text{ 偶},\\
i,&b\text{ 奇}.
\end{cases}
$$
从而有准确取向
$$
\boxed{\left(\frac{sr}{q}\right)=\chi(q)=(-1)^b.}                   \tag{6}
$$
$q$ 与 $r$ 互素，因为商域 $K$ 在原分母处不分歧。

对原整 $j$，(4) 的两种角色都在 $q\equiv1\pmod4$ 取正号。因此 $b$ 偶，结合 $p\mid b$，
$$
\boxed{q=a^2+4p^2n^2\ge4p^2+1,\qquad n\ne0.}                     \tag{7}
$$
等价地，$q$ 完全分裂于 $\mathbf Q(i)$ 的导子 $2p$ 环类域：$q\nmid2p$ 已分裂，Artin 类平凡当且仅当该序有范数 $q$ 的主理想，亦即主二次型 $x^2+4p^2y^2$ 表示 $q$。R119 的一般原界只给 $q\ge p^2+4$；(6) 使用同一原扭号固定了其中的奇偶取向。

## 6. 依赖、查重和剩余范围

- [R2](R2-exact-tate-local-criterion.md)、[R1115](R1115-original-cuspidal-nonintegral-j-branches-and-denominator-Frobenius.md)：同一原分母的 $p$ 次幂和支撑限制。
- [R5](R5-quadratic-self-twist-and-inertness.md)、[R15](R15-ramification-splitting-and-cube-numerator.md)：实际商域虚性、$p$ 惰性、逐奇分歧素及二处互反律；本条沿用它们的群包含证明，不增加满像前提。
- [R1277](R1277-original-odd-two-division-discriminant-and-dyadic-inducing-field.md)、[R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md)：已有二进分类和惯性符号包含。本条新增完整原分母的双向平方类定律及整 $j$ 的两种固定扭，并非重新登记旧包含。
- [R1917](R1917-original-nonintegral-sign-twist-Prym-and-non-CM-newquotients.md)、[R1923](R1923-original-even-and-p-ramified-conductors-and-two-fixed-sign-exclusions.md)：实际双负新商根号和包含实偶导的非整排除。
- [R119](R119-ramified-prime-gaussian-frobenius-square-bound.md)：同一个好约化域、Gaussian Frobenius 和 $p\mid b$。
- N. Freitas–A. Kraus，[On the symplectic type of isomorphisms of the p-torsion of elliptic curves](https://arxiv.org/pdf/1607.01218)，§3.3、Proposition 6、Table 5，行 $C_4$。root 与独审均核原表及该命题的全部假设。

本条允许 $d,r,p$ 和全部立方类变化；(1) 与 (7) 仍是必要条件。整 $j$ 落入固定负根号扭，未因此排除有理点；$r\equiv1\pmod4$ 及超界变化 $r$ 亦未排。主目标的整、非整异常素数投影都继续开放。
