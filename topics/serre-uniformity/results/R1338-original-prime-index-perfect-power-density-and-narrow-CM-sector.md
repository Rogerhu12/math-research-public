# R1338：四条固定 Mordell 列在素指标中的完幂相对密度为零

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

固定 \(d=19,43,67,163\) 之一及 [R1335](R1335-original-four-Mordell-rank-one-and-prime-index-perfect-power-descent.md) 的整 EDS \(B_n\)。[R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) 给从素指标完幂到同一条曲线的真模六及模 \(p\) CM 同余，[R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md) 进一步识别 \(G_d=\pm P_0\)。令
\[
 {\cal R}_d=\{r\ {\rm prime}: B_r=z^e,\ z,e\in\mathbf Z,\ z,e\ge2\}.
\]
则 \(\#\{r\le R:r\in{\cal R}_d\}=o(\pi(R))\)。这包括四域中尚待排除的全部惰性素指数。有限计数另有绝对常数 \(C,P_*,X_*\)：若 \(P\ge P_*,\ X_*\le X\le\min(R,P^2/64)\)，则
\[
 \#\{r\le R:\ r\ {\rm prime},\ B_r=z^p,\ z\ge2,\ p>P\ {\rm prime}\}
                         \le C R X^{-1/100}.                         \tag{CD.1}
\]
常数可对四列统一。这个估计对一切大指数同时成立，不要求 \(r\) 与 \(p\) 所在区间成比例。固定指数使用的有限性定理不提供本文可用的统一数值界。上述相对密度零与 (CD.1) 均不排除仍有无穷稀疏的惰性异常素数。

## 1. 窄扇区中 Mordell 生成元有大阶的普通 CM 素数

令 \(K=\mathbf Q(\sqrt{-d})\)，此四域类数一，单位只有正负一。应用 [M. D. Coleman，The Rosser–Iwaniec sieve in number fields, with an application，Theorem 3，特别 (6.18) 后的陈述](https://bibliotekanauki.pl/articles/1391692.pdf)。该定理对任意固定虚二次域、固定射线类、角宽 \(l>X^{-3(1-\varepsilon)/10}\) 且 \(l<1/2\) 给 \((X,2X)\) 中的素理想计数渐近。取平凡模、主类、实轴中心及 \(l=X^{-29/100}\)；例如取定理中的 \(\varepsilon=1/100\)，确实 \(29/100<3(1-\varepsilon)/10\)。其模单位的归一化角与通常的弧度仅差固定倍数。因此有 \(\gg_d X^{71/100}/\log X\) 个素理想，其范数在 \((X,2X)\)，生成元到实轴的角距离为 \(O_d(X^{-29/100})\)。剩余次数二的理想只有 \(O(\sqrt X)\) 个，有限分歧位也可去掉；每个有理分裂素数至多贡献两个理想。所得有理分裂素数 \(q\) 中，均可取
\[
 \pi=(a+b\sqrt{-d})/2,\quad a,b\in\mathbf Z,\quad
       N\pi=q,\quad 0<|b|\ll_d X^{21/100}.
\]
非零来自 \(q\) 非平方。\(A_d\) 在这些 \(q\) 好普通；其 Frobenius 是 \(\pi,\bar\pi\) 之一或其负，因为两者生成 \(q\) 上仅有的两个素理想且只相差单位。故 \(t_q=a_q(A_d)=\pm a\)，\(t_q^2-4q=-d b^2\)，且 \(q\nmid t_q\)。

取 \(M_d\) 也在 \(q\) 好，\(H_q=\operatorname{ord}_{M_d(\mathbf F_q)}(\overline{G_d})\)。若 \(H_q\le T=X^{23/100}\)，则 \(q\mid\prod_{1\le n\le T}B_n\)。由固定曲线的规范高度界
\[
            \log B_n\le n^2\widehat h(G_d)+O_d(1)
\]
知该乘积的对数 \(O_d(T^3)=O_d(X^{69/100})\)。每个 \(q>X\) 贡献至少 \(\log X\)。同整个扇区的 \(X^{71/100}/\log X\) 下界比较，充分大 \(X\) 存在（事实上有 \(\gg_d X^{71/100}/\log X\) 个）上述普通素数满足
\[
                            H_q>X^{23/100}.                          \tag{CD.2}
\]
此处没有假设生成元的约化为原根，也没有使用任何关于乘法阶的猜想。

## 2. 同迹几何 \(j\) 与素指标剩余类的计数

[René Schoof，Nonsingular plane cubic curves over finite fields，Theorem 4.6 的普通情形，印刷页 194–195](https://reneschoof.github.io/cubiccurves.pdf#page=12) 在 \(t^2<4q,\ q\nmid t\) 时给具有迹 \(t\) 的 \(\mathbf F_q\)-椭圆曲线同构类数 \(H(t^2-4q)\)，即该判别式的 Kronecker 类数（此处非加权）。其中不同几何 \(j\) 的数目不超过这个数。对 \(t=t_q\)，判别式 \(-d b^2\) 的中间整环是 \(\mathcal O_f=\mathbf Z+f\mathcal O_K,\ f\mid |b|\)。由原始二次型按内容分组，Kronecker 类数为各 \(h(\mathcal O_f)\) 之和。环类数公式给
\[
  h(\mathcal O_f)=f\prod_{l\mid f}
                    \left(1-\frac{\chi_K(l)}l\right),\qquad
  H(-d b^2)\le |b|\tau(|b|)^2 \ll_d |b|^{1+1/42}
                                  \ll_d X^{43/200}.
\]
这里用 \(h_K=1,\ \mathcal O_K^\times=\{\pm1\}\)，以及通常的固定幂除数界。\(j_d:M_d\to\mathbf P^1,\ j_d(x,y)=(-4x/d)^3\) 在 \(q>3,\ q\nmid d\) 次数六，每个有限值在几何点上至多有六个原像。故使 \(j_d(s\bar G_d)\) 属于上列普通同迹类的剩余指标 \(s\bmod H_q\)，至多 \(O_d(X^{43/200})\) 个。\(\bar G_d\) 的循环子群在这里按原阶 \(H_q\) 逐点计数。

具体应用到 \(r\in{\cal R}_d\) 时取一个素指数 \(p\mid e\)；\(B_r=z^e\) 即为非平凡 \(p\) 次幂。若 \(p,r\) 大于 R1336 的固定阈值，原结论给同一条 \(F_r\) 的 \(j=j_d(rG_d),\ F_r[p]\simeq A_d[p]\)，且 \(p\) 在 \(K\) 惰性。所选 \(q\) 分裂，故 \(q\ne p\)，即使定量应用中 \(q\) 与 \(p\) 的区间相交也一样。若 \(r\bar G_d=O\)，则 \(H_q\mid r\)；因 \(r\) 是素数且 \(H_q>1\)，整个计数中只增加至多一个指标 \(r=H_q\)。否则 \(q\nmid B_r\)，由 R1336 §2 的真局部模型 \(F_r\) 在 \(q\) 好。此时 \(a_q(F_r)\equiv t_q\bmod p\)。当 \(p>4\sqrt q\)，Hasse 迫两个整数相等，故上面的 \(O_d(X^{43/200})\) 个剩余类实际控制 \(r\bmod H_q\)。

## 3. 变指数的相对密度与大指数有限计数

先固定 \(X\)、由 (CD.2) 选定 \(q\) 并保持它不变。所有小于等于 \(\max(4\sqrt q,P_*)\) 的素指数只有有限个；对任一固定素指数，[Everest–Reynolds–Stevens 的固定指数有限性定理](https://doi.org/10.1112/blms/bdm061) 给有限多个 \(r\)。小 \(r\) 与上节 \(r=H_q\) 的例外也有限。其余全部 \(r\) 属于上节列出的剩余类。对固定模 \(H_q\)，素数等差数列定理使上相对密度至多
\[
                 O_d(X^{43/200})/\varphi(H_q)
                   \ll_d X^{-3/200}\log\log(3X).
\]
这里 \(H_q>X^{23/100}\) 且由 Hasse \(H_q\ll X\)，并用通常的 \(\varphi(h)\gg h/\log\log(3h)\)；非既约剩余类至多贡献模数的有限个素因子。最后令 \(X\) 任意大，得相对密度零；所取固定小指数的有限集合可以随 \(X\) 变化，极限次序没有将它当成统一有效界。

对 (CD.1) 取已给定的 \(X\) 及同一选素构造，\(q<2X\) 保证 \(4\sqrt q<P\)。所以这次不需删除任何介于固定阈值与 \(4\sqrt q\) 的指数。所控指标数不超过
\[
         O_d\bigl(X^{43/200}(R/H_q+1)+1\bigr)
               \ll_d R X^{-1/100}
\]
（包含有限个小 \(r\)，用 \(X\le R\)）。这一次只用普通整数剩余类的大小，无须对变化模使用素数定理。

作为旁推，全指标中真完幂项的自然密度也为零；相对素指标结论更强地控制了原最大素因子降阶。一般的全指标密度论证本来就可用整除性：固定素数 \(l\) 使 \(B_l>1\)，取 \(q\mid B_l\)；对充分大 \(l\) 可由 R1336 §2 取 \(q\) 为奇的好素数，且 R1335 的阶/Hasse 给 \(q>l\)。当 \(l\mid n\) 时，形式群或 [Reynolds, Lemma 2.1](https://arxiv.org/pdf/1101.2949#page=2) 给 \(v_q(B_n)=v_q(B_l)+v_q(n/l)\)。若 \(B_n\) 为趋于无穷的素指数幂，则这些 \(l\mid n\) 的指标必被任意预定的高次 \(q\) 幂整除，因而自然上密度零。固定的有限个小素指数仍由上述固定指数定理处理。对任意有限组这种 \(l\) 取并，剩余指标上密度至多 \(\prod_l(1-1/l)\)；Siegel 给几乎所有素指标 \(B_l>1\)，故可使乘积任意小。这个一般推论不把自然密度为零提升成有限性。