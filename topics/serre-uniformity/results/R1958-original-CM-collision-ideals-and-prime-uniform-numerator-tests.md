# R1958：原 CM 碰撞理想与不依赖素数的分子支撑判据

日期：2026-12-06。会话：Astra-serre-272e3495-20261206。

## 1. 结论及原对象

设 \(E/\mathbf Q\) 非 CM，\(j(E)=a/b\)，其中 \(a,b\in\mathbf Z\)、\(b>0\)、\((a,b)=1\)。设 \(p>37\) 是原曲线的异常素数。由 [R1](R1-exact-remaining-image.md)，原 \(\rho_{E,p}\) 的像包含于非裂 Cartan 的正规化子 \(N_{\rm ns}(p)\)。

取虚二次域 \(M\)、其中一个在 \(p\) 极大的整序 \(\mathcal O\)，其首一环类多项式为 \(H\in\mathbf Z[X]\)，次数 \(h\)。假设 \(p\) 在 \(M\) 分裂，定义原整数
\[
 A=A_{M,\mathcal O}(E)=b^hH(a/b).
 \tag{1.1}
\]
则
\[
 A\ne0,\qquad (A,b)=1,\qquad p\nmid A.
 \tag{1.2}
\]

**原碰撞理想定理。** 若 \(\alpha\in M^\times\)，而每个在 \(M\) 分裂、且在 \((\alpha)\) 与 \((\bar\alpha)\) 中有不等赋值的有理素数，都整除 \(A\)，则 \(\alpha/\bar\alpha\) 在 \(p\) 是单位，且
\[
 \boxed{\quad
  (\alpha/\bar\alpha)^{w_M}\equiv1\pmod{p\mathcal O_{M,p}},
  \qquad w_M=\#\mathcal O_M^\times\in\{2,4,6\}.
 \quad}
 \tag{1.3}
\]
这里 \(\mathcal O_M\) 是最大整环。结论保留原 \(E[p]\)，没有假定原全局表示与某条 CM 曲线同构，也没有对 \(a,b\) 的高度、支撑或分母加界。

特别地有以下直接判据。

1. 若 \(p\equiv1\pmod3\)，并存在 \(n>0\)，使 \((3n^2+1)(3n^2+4)\) 的每个在 \(\mathbf Q(\sqrt{-3})\) 分裂的素因子都整除 \(a\)，则 \(p\mid n\)。若另有 \(\operatorname{rad}(n)\mid a\)，则不存在这样的异常 \(p\)。因此
   \[
   \operatorname{rad}\bigl(n(3n^2+1)(3n^2+4)\bigr)\mid a
   \tag{1.4}
   \]
   是排除原曲线所有 \(p>37,\ p\equiv1\pmod3\) 异常素数的充分条件。更弱的条件是有两个互素的正整数 \(n\) 同时满足上述分裂素支撑条件。

2. 若 \(p\equiv1\pmod4\)，把 \(a\) 换成 \(a-1728b\)，把两个范数换成 \(n^2+1,n^2+4\)，结论相同。因此
   \[
   \operatorname{rad}\bigl(n(n^2+1)(n^2+4)\bigr)\mid a-1728b
   \tag{1.5}
   \]
   排除该同余类的所有异常 \(p>37\)。

3. 若
   \[
   \operatorname{rad}\bigl(n(7n^2+1)\bigr)\mid a+3375b,
   \tag{1.6}
   \]
   则原曲线没有任何 \(p>37\) 在 \(\mathbf Q(\sqrt{-7})\) 分裂的异常素数。这里只需一个范数。

这些是对实际有理 \(j\) 的原分子判据；分母可任意，只要求已约分。它们并未证明每个原异常点都满足某条支撑条件，因而不等于主问题的绝对上界。

## 2. 原素数处与 CM 碰撞的整性

先回顾 [R15 §6](R15-ramification-splitting-and-cube-numerator.md) 的原局部论证。\(N_{\rm ns}(p)\) 的阶素于 \(p\)。在 \(p>37\) 时，潜乘法约化的 Tate 模经至多二次扩张具有分裂的惯性特征根，其投射比的阶至少 \((p-1)/2>2\)。非裂正规化子中，具有两个 \(\mathbf F_p\) 特征根的元素只能是标量或外余类中的投射二阶元素，故不可能。

若原曲线潜普通，在使它好约化的扩张上，惯性半单化为普通的两个特征；潜好约化的惯性缺陷在此 \(p\) 至多六，投射比的阶至少 \((p-1)/6>2\)，同样矛盾。因此原 \(E\) 在 \(p\) 潜超奇异，尤其 \(p\nmid b\)。

每个 \(H\) 的根是代数整数，具有 \(M\) 的 CM。因 \(p\) 在 \(M\) 分裂，其潜好约化普通；这也可由 CM 在可除群上的两条 \(p\)-进分量看出。原超奇异 \(j\) 不可能与这些普通 \(j\) 在几何剩余域相等，故 \(H(a/b)\) 在 \(p\) 非零，得到 \(p\nmid A\)。\(A\ne0\) 来自原曲线非 CM。首一性给
\[
 A\equiv a^h\pmod{\ell}
 \quad\text{对每个 }\ell\mid b,
\]
故 \((A,b)=1\)。

现在令 \(q\mid A\) 在 \(M\) 分裂。由上述结论 \(q\ne p\)、\(q\nmid b\)。在某个几何 \(q\)-进约化中，\(j(E)\) 与一个 CM 根相等。原曲线因 \(j\) 整而潜好；它的几何好约化 \(\widetilde E\) 普通，且
\[
 \operatorname{End}^0(\widetilde E)=M.
 \tag{2.1}
\]
此外
\[
 \operatorname{End}(\widetilde E)\otimes\mathbf Z_p
       =\mathcal O_M\otimes\mathbf Z_p.
 \tag{2.2}
\]
确实，比较 CM 曲线的整序在 \(p\) 极大。\(q\ne p\) 时好约化的 \(p\)-挠有限平展，若某个特化自同态在剩余 \(E[p]\) 上为零，它在泛纤维也杀死 \(E[p]\)，因而通过 \([p]\) 分解。这证明特化的自同态格在 \(p\) 饱和。其像已包含在 \(p\) 极大的 CM 整序，故有 (2.2)。本处不要求比较整序的导子素于 \(q\)。

## 3. 必须保持剩余域为 \(\mathbf F_q\)

以下补足碰撞定理中容易损失的关键一步：好模型的剩余域可以保持**恰为** \(\mathbf F_q\)，而非先取固定有界次数的非平凡剩余扩张。这把范数比的指数降为真实单位数 \(w_M\)。

记 \(G=G_{\mathbf Q_q}\)、惯性群 \(I\)。在任一辅助 \(\ell\ne q\) 的 Tate 模上，潜好曲线的惯性像有限。令 \(I_0\) 为此惯性作用的核；它在 \(G\) 中正规，且 \(I/I_0\) 有限。任选算术 Frobenius 提升 \(g\in G/I_0\)。由一个元素定义的连续同态
\[
 \widehat{\mathbf Z}\longrightarrow G/I_0,\qquad 1\longmapsto g
\]
与剩余商投影复合为恒等，故它是一个闭截面。其像与 \(I/I_0\) 交为一，且在 \(G/I_0\) 中有限指数。逆像对应一个有限**全分歧**扩张 \(L/\mathbf Q_q\)，在 \(L\) 上惯性作用平凡。Néron–Ogg–Shafarevich 判据给原 \(E_L\) 好约化，剩余域仍为 \(\mathbf F_q\)，且所选 \(g\) 就是该模型的 Frobenius。

这与 [R1940 §2](R1940-original-dyadic-Frobenius-and-empty-ramified-negative-branch.md) 的原二处论证相同，这里对任意 \(q\) 使用。没有把一个较高次的 Frobenius 幂冒充次数一 Frobenius。

因此存在
\[
 \pi_q\in\operatorname{End}(\widetilde E)\subset\mathcal O_M,
 \qquad \pi_q\bar\pi_q=q,
 \tag{3.1}
\]
它在原 \(E[p]\) 上的作用就是原表示的某个元素。由于 \(q\) 分裂，\((\pi_q)\) 是 \(q\) 上的一条素理想，另一条是其共轭。特别地，这两条理想都为主理想。

由 (2.2)，\(\pi_q\) 在原 \(E[p]\) 上的特征根恰是
\[
 \pi_q\bmod\mathfrak p,\quad \pi_q\bmod\bar{\mathfrak p}
 \quad\text{在 }\mathcal O_M/p\simeq\mathbf F_p\times\mathbf F_p.
\]
非裂 Cartan 本身具有两个 \(\mathbf F_p\) 特征根的元素必为标量。正规化子的外余类元素则迹为零，平方为标量。因此
\[
 \boxed{\quad
 \pi_q/\bar\pi_q\equiv1\ \text{或 }-1\pmod{p\mathcal O_{M,p}}.
 \quad}
 \tag{3.2}
\]
该推论不依赖 Frobenius 提升的选择：对每个所选提升都可作上述全分歧好模型，并且得到对应的 (3.2)。

## 4. 从真实素理想到范数一元素

令 \(\gamma=\alpha/\bar\alpha\)。在不分裂的素数上共轭固定唯一素理想，所以 \(\gamma\) 的赋值为零。对每个分裂 \(q\)，两条素理想上的赋值互为相反数。假设中所有非零的这种赋值都在 \(q\mid A\) 上。

每个这样的 \(q\) 已在第 3 节得到真实主生成元 \(\pi_q\)。选择其方向后，有有限多个整数 \(e_q\)，使
\[
 \gamma\prod_q(\pi_q/\bar\pi_q)^{-e_q}
\]
在所有有限素理想上赋值为零。它因此是 \(\mathcal O_M^\times\) 中的单位，而不是某个未经控制的 \(S\)-单位。因为 \(p\nmid A\)，\(\gamma\) 在 \(p\) 也为单位。使用 (3.2)，并用偶整数 \(w_M\) 同时杀死全局单位和局部符号，立即得到 (1.3)。

注意 \(\alpha\) 本身在 \(p\) 可有共同的共轭赋值；只要求比值是单位。一般情形不能未经说明把 \(\alpha\) 本身视为 \(p\)-单位。

## 5. Eisenstein 两范数及齐次版本

取 \(M=\mathbf Q(\sqrt{-3})\)、\(H(X)=X\)，故 \(A=a\)、\(w_M=6\)。设 \(n>0\) 满足第 1 节的分裂素支撑假设。置
\[
 x=n\sqrt{-3},\qquad
 r_c=\frac{x-c}{x+c},\qquad c=1,2.
\]
\(\alpha_c=x-c\) 的范数为 \(3n^2+c^2\)，所以其一切不平衡的分裂素理想都在假设支撑中。(1.3) 给 \(r_c^6=1\bmod p\)。这两个范数在 \(p\) 都是单位：若 \(p\) 整除其中之一，因 \(p\) 在 \(M\) 分裂，支撑假设就迫 \(p\mid a\)，与 (1.2) 矛盾。

在任一分裂分量中，\(r_c\ne1\)，因为 \(2c\ne0\bmod p\)。若 \(r_c=-1\)，则 \(x=0\)。否则六次单位根满足 \(r_c+r_c^{-1}=1\) 或 \(-1\)，而
\[
 r_c+r_c^{-1}=\frac{2(x^2+c^2)}{x^2-c^2}.
\]
于是
\[
 x^2\in\{-c^2/3,-3c^2\}.
 \tag{5.1}
\]
对于 \(c=1\) 和 \(c=2\)，非零选项分别为
\[
 \{-1/3,-3\},\qquad \{-4/3,-12\}.
\]
四种差的分子只含素数 \(3,5,7\)；因 \(p>37\)，两组不相交。因此唯一可能是 \(x=0\bmod p\)，即 \(p\mid n\)。

若 \(\operatorname{rad}(n)\mid a\)，就与 \(p\nmid a\) 矛盾。若有两个互素的正整数 \(n_1,n_2\) 满足范数支撑假设，则 \(p\mid(n_1,n_2)=1\)，同样矛盾。这证明 (1.4) 及其较弱版本。

**齐次版本。** 设 \(u,v\) 是互素非零整数，两个整数
\[
 3u^2+v^2,\qquad3u^2+4v^2
\]
的所有分裂素因子都整除 \(a\)。则
\[
 p\mid uv.
 \tag{5.2}
\]
若 \(p\mid v\) 已得结论；否则在上述证明中取 \(x=(u/v)\sqrt{-3}\)，即得 \(p\mid u\)。于是 \(\operatorname{rad}(uv)\mid a\)，或两组这样的 \((u,v)\) 有互素乘积，都足以排除该同余类全部异常素数。这没有对原 \(j\) 的分母施加额外条件。

**支撑确实可以移动。** 对任意有限集合 \(S\) 的分裂素数 \(q\ge7\)，多项式
\[
 n(3n^2+1)(3n^2+4)
\]
在每个 \(\mathbf F_q\) 至多有五个根。中国剩余定理可选正整数 \(n\)，使该多项式不被任何 \(q\in S\) 整除。因此本判据不限于原曲线在某个固定小素数的碰撞。这里的 CRT 只用于展示判据的范围，不声称每个原分子都具有所需支撑。

## 6. Gaussian 与单位数二的版本

取 \(M=\mathbf Q(i)\)、\(H(X)=X-1728\)。于是 \(A=a-1728b\)，并在 \(p\equiv1\pmod4\) 时使用 (1.3)。若两个范数 \(n^2+c^2\)、\(c=1,2\) 的分裂素支撑都在 \(A\)，令 \(x=ni\)，则
\[
 \left(\frac{x-c}{x+c}\right)^4=1\bmod p.
\]
比值等于 \(-1\) 时 \(n=0\)；比值为两个原始四次根时 \(x^2=-c^2\)，即 \(n=\pm c\)。\(c=1,2\) 的非零选项在 \(p>37\) 不相交，故 \(p\mid n\)。加上 \(\operatorname{rad}(n)\mid A\) 或两个互素参数，便得到 (1.5)。

更一般地，取 \(M=\mathbf Q(\sqrt{-d})\) 且 \(w_M=2\)。若 \(c^2+dn^2\) 的分裂素支撑在 (1.1) 的 \(A\) 中，且 \(p\) 分裂，则令 \(x=n\sqrt{-d}\)：
\[
 (x-c)^2=(x+c)^2\bmod p.
\]
因为范数在 \(p\) 为单位，等式合法；它给 \(4xc=0\)，故 \(p\mid nc\)。在 \(c=1\) 时只需一个范数即可迫 \(p\mid n\)。

\(\mathbf Q(\sqrt{-7})\) 的最大序环类多项式为 \(X+3375\)。取 \(c=1\)，即得到 (1.6)。这也是为什么此处不需要 Eisenstein 或 Gaussian 的第二个范数：真实单位数是二。

## 7. 去重、量词与仍未支付的输入

本结论使用的是原 \(E\) 与 CM 曲线在各 \(q\) 的**实际几何碰撞**；它不要求两者的全局 \(p\)-挠表示同构，故不同于 [R11](R11-integral-j-fixed-cm-congruence.md) 的固定 CM 全局同余条件。第 3 节不引入剩余扩张，所用指数恰为 \(2,4,6\)，不是先取 Frobenius 幂后产生的大指数。

较早候选 \(t=12+9n^2,\ p\equiv1\pmod{12}\) 已受 [R2](R2-exact-tate-local-criterion.md)、R1927 与 R1940 的原二处条件排除；不把对这个空支的固定 CM 结式重新计作覆盖。本条新判据作用于任意实际有理 \(j\)，没有立方、整性或符号限制。

尚缺的是：对每个原异常点，证明存在一个在其 \(p\) 分裂的 \(M\)，并找到满足本条支撑条件、且不会被 \(p\) 整除的参数。没有证明这种存在性。有限个预先指定的虚二次域也不自动覆盖所有 \(p\)：复共轭在其合成域上使每个虚二次子域均非平凡，Chebotarev 允许同时惰性的素数。需继续寻找依赖原对象、但具有独立一致控制的输入。

## 8. 来源

- 原异常像、原 \(p\) 处约化及全分歧好模型分别接 R1、R15、R1940；本条已重写所需局部证明和全部理想运算。
- J.-P. Serre、J. Tate，*Good reduction of abelian varieties*，Annals of Mathematics 88 (1968), 492–517，Néron–Ogg–Shafarevich 判据：[期刊入口](https://annals.math.princeton.edu/1968/88-3/p05)，[DOI](https://doi.org/10.2307/1970722)。
- Y. Bilu、F. Luca、D. Masser，*Collinear CM-points*，Algebra & Number Theory 11 (2017)，Table 1 核 \(j=0,1728,-3375\)：[全文](https://msp.org/ant/2017/11-5/ant-v11-n5-p02-p.pdf)。本条不借用该文的主定理。
