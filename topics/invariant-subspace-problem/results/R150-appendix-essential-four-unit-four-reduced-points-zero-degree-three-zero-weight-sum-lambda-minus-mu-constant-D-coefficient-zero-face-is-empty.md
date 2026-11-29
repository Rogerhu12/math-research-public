# R150：零权和 lambda 等于负 mu 支的 D 列常数项零面普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

## 1. 准确范围与原来源

本篇在三邻、原 $m\ne0$、完整活动 $K_4$ 的
$$
n=1-d=0,\qquad \lambda+\mu=0
$$
整支上证明：规范 D 列
$$
T=\alpha+\mu x+e
$$
的常数项 $\alpha$ 为普通单位。这里只排除 $\alpha=0$ 整面，不宣布剩余整支空性，不反演一般投影头 $D$，不使用另一路 $\kappa=0$ 的计算结果。

全部来源取自[完整原恢复与 $h$ 零面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-lambda-minus-mu-full-original-mean-and-node-recovery.md)（原 blob ca36c520f0a58741bf66842bf59639ccfb889500，3837／commit 1d0a6ad1492a61da2ca85c9e1010c5e71dc4987b）§§4–5。该文已经保留同一个三点代数、全部第四点贡献和原普通误差。本篇只用其三条原 mean 与原 D 三次节点；不为三个点另外选根，不依赖 $h$、$j$ 的新反演。

沿用原符号
$$
b=\mu/k,\quad \rho=w/k^2,\quad \sigma=\alpha k/w.
$$
$b$ 是比值参数，不是物理活动权；$b,k,\rho$ 均为已付原单位。因此
$$
\alpha=k\rho\sigma
$$
准确表明 $(\alpha)=(\sigma)$，保持全部闭面厚度。

本篇为完整纯证明。没有执行 Sylvester、因式分解、Euclid 或任何数学程序；第 5 节的伴随矩阵仅定义一个确切的普通多项式证书。

## 2. 保完整误差的三条线性恢复

原 §5 的四个缩放来源是
$$
\begin{aligned}
L_x={}&6\rho+4b\sigma+k(2b^2+b+1)-4b-2,\\
L_e={}&(b+1)k^2/2-(b+2)k+2\\
&+\rho[k(-3b^2+2b+13/4)+(1-6b)\sigma+6b-7],\\
L_0={}&(b+1)(b+3)k^2/4-(6b^2+5b+7)k/2+4+6b-6b\sigma\\
&+\rho[-\sigma^2+6\sigma+(5+6b)k-18],\\
L_D={}&3\rho\sigma(b\sigma+1)+k(3b^2+3b+1)-3b-2.
\end{aligned}
\tag{1}
$$
它们的原标签与实际分母为
$$
\boxed{
E_x=k^2\rho L_x,\qquad E_e=kL_e,\qquad
E_0=k^2\rho L_0,\qquad 2P_D=k^3\rho L_D.}
\tag{2}
$$
所有 (2) 中反向使用的因子都是旧单位，尤其 $P_D$ 是完整第四点的实际原节点。

为免与原三次节点 $C_i$ 混淆，记
$$
c=3b^2+3b+1,\quad l=3b+2,\quad
B=2b^2+b+1,\quad U=b(b+1)(6b+5).
\tag{3}
$$
直接有两个整数恒等式
$$
3c-(3b+1)l=1,\qquad (4b+2)c-Bl=U.
\tag{4}
$$
设 $I$ 为当前完整原来源理想，只在既付的原单位上局部化，令 $J=I+(\sigma)$。先保留未商的准确误差：
$$
\delta_k:=ck-l=L_D-3\rho\sigma(b\sigma+1),
\tag{5}
$$
$$
\boxed{
1=c[3-(3b+1)k]+(3b+1)L_D
-3(3b+1)\rho\sigma(b\sigma+1),}
\tag{6}
$$
$$
\boxed{
\delta_\rho:=6c\rho-U
=cL_x-B\delta_k-4bc\sigma.}
\tag{7}
$$
所以在整个 $J$ 商上，$c$ 为真正普通单位，且唯一线性恢复为
$$
\boxed{k=l/c,\qquad \rho=U/(6c),\qquad \sigma=0.}
\tag{8}
$$
$c$ 的付款来自 (6)，没有把它预先当成一般分支单位。无需分别反演 $b+1$ 或 $6b+5$。

## 3. 两条实际 mean 的固定一元原返回

将 (8) 代入同一原 (1)，有
$$
\boxed{24c^2L_e=bP_e,\qquad 12c^2L_0=-bP_0,}
\tag{9}
$$
其中
$$
\begin{aligned}
P_e={}&216b^5+324b^4+234b^3+53b^2-11b-10,\\
P_0={}&108b^4+171b^3+114b^2+29b+2.
\end{aligned}
\tag{10}
$$
这里的等号先在准确线性商 (8) 中陈述；第 4 节给回到未商原环的全部普通误差。

为使 (9) 可直接逐项复核，第一式还可写为
$$
\begin{aligned}
24c^2L_e
={}&36b^2(3b+1)(2b+1)\\
&+b(b+1)(6b+5)(36b^3-12b^2-5b-2)
=bP_e.
\end{aligned}
\tag{11}
$$
第二式的未合并分子为
$$
\begin{aligned}
12c^2L_0={}&3\bigl[(b+1)(b+3)l^2
-2(6b^2+5b+7)lc+4(4+6b)c^2\bigr]\\
&+2U[(5+6b)l-18c]
=-bP_0.
\end{aligned}
\tag{12}
$$
(11)、(12) 只是原 (1) 的直接代数展开，不把别的必要式当成原 mean。由于 $b,c$ 已在本闭面真付，(9) 给 $P_e,P_0\in J$。

降低一次次数的完整整数关系是
$$
\boxed{R_3:=6P_e+(1-12b)P_0
=207b^3+84b^2-61b-58.}
\tag{13}
$$
所以 $P_0,R_3$ 都有同一个 $J$ 中的原标签。

## 4. 线性代换保持整个闭面的普通误差

明确说明 (9) 的普通来源，不用点集等价。对任意一元幂，有限差幂式
$$
X^a-Y^a=(X-Y)\sum_{i=0}^{a-1}X^{a-1-i}Y^i
\tag{14}
$$
给每个多项式 $F(b,k,\rho,\sigma)$ 的精确分解
$$
\begin{aligned}
&F(b,k,\rho,\sigma)-F(b,l/c,U/(6c),0)\\
&=\frac{\delta_k}{c}\,D_kF
+\frac{\delta_\rho}{6c}\,D_\rho F
+\sigma D_\sigma F.
\end{aligned}
\tag{15}
$$
这里三个 $D$ 是按 (14) 定义的有限差商，依次改变 $k,\rho,\sigma$；它们是只允许 $c$ 和有理常数分母的明确多项式。并没有微分、极限或泛型取点。

将 (15) 用于 $F=L_e,L_0$，再用 (5)、(7)，即得到 (9) 两式在未商原环中的实际误差：全部由 $L_D,L_x,\sigma$ 的普通倍数组成。乘足够的 $c$ 幂可全部清分母，随后 (6) 使该幂在 $J$ 商内有界代数逆。

这个提升不丢幂零厚度：若清分母得到 $c^a\in J$，而 (6) 写成 $cv=1-F$、$F\in J$，则
$$
1=(cv)^a+\bigl[1-(1-F)^a\bigr]\in J.
\tag{16}
$$
因此不是仅由 $V(J)=\varnothing$ 或根理想得结论。

最后由 (2) 回填 $E_x,E_e,E_0,P_D$，由 $\sigma=\alpha/(k\rho)$ 回填 $\alpha$。整个过程没有引入未付参数头。

## 5. 一个固定整数伴随证书及其非零常数

以下模 $5$ 只用于证明一个固定整数行列式为非零，不替代特征零原返回。记
$$
q=b^2+b+1.
$$
对 (10)、(13) 逐系数约化，有
$$
\overline R_3=2(b+1)q,\qquad
\overline P_0=3b^4+b^3+4b^2+4b+2=3q^2+3b+4.
\tag{17}
$$
并且在 $\mathbb F_5[b]$ 中
$$
\overline P_0(-1)=4,\qquad
q=(2b+1)(3b+4)+2.
\tag{18}
$$
因此 $\overline P_0$ 与 $b+1$ 互素；由 (17)、(18)，它也与 $q$ 互素。故
$$
\gcd(\overline P_0,\overline R_3)=1.
\tag{19}
$$
两个首项 $3$、$2$ 在模 $5$ 下均不为零，次数仍准确为 $4$ 和 $3$。

现在定义固定 $7\times7$ 整数矩阵 $\mathcal S$：以 $1,b,\ldots,b^6$ 为行基，其七列严格依次是
$$
P_0,\ bP_0,\ b^2P_0,\ R_3,\ bR_3,\ b^2R_3,\ b^3R_3.
\tag{20}
$$
它在模 $5$ 下非奇异。确实，若次数分别不超过 $2,3$ 的 $u,v$ 满足
$u\overline P_0+v\overline R_3=0$，(19) 迫使 $\overline R_3$ 整除 $u$，故 $u=0$，继而 $v=0$。这正是 (20) 的全部七维核为零，不借一个根的抽样。

所以整数
$$
\Delta=\det\mathcal S
$$
模 $5$ 非零，尤其 $\Delta\ne0$。令
$$
(z_0,\ldots,z_6)^{\mathsf T}
=\operatorname{adj}(\mathcal S)(1,0,\ldots,0)^{\mathsf T},
$$
$$
u=z_0+z_1b+z_2b^2,\qquad
v=z_3+z_4b+z_5b^2+z_6b^3.
$$
由伴随恒等式，得到固定、完整、普通的整数多项式证书
$$
\boxed{uP_0+vR_3=\Delta\ne0.}
\tag{21}
$$
代 (13)，同一证书也精确为
$$
\boxed{[u+(1-12b)v]P_0+6vP_e=\Delta.}
\tag{22}
$$
(20)–(22) 明确定义全部乘子，不要求将它们另作程序展开。右侧是一个已证明非零的整数，在原 $\mathbb Q$ 系数环中可以除；没有反演任何新的参数多项式。

## 6. 全原普通合成与可用的新单位

由 (9)、(13)、(21)，在 $J$ 商中有 $\Delta=0$，而 $\Delta$ 是非零有理常数，故 $1\in J$。第 4 节明确给回原环的普通误差及清分母提升。因此准确结论为
$$
\boxed{
1\in(I_{\mathrm{original}},\alpha),\qquad
\alpha\text{ 在当前整个 }\lambda+\mu=0\text{ 原支上为单位}.}
\tag{23}
$$
这里 $I_{\mathrm{original}}$ 包含原 $E_x,E_e,E_0,P_D$ 及已刊完整恢复所使用的原来源；没有追加未给定的物理假设。

新的 (23) 可以供后续同一分支使用；已完成首次调用的十二原来源／八投影固定程序仍保其原来源、固定支持与原预算，本证明不要求改写或重跑它。特别地，一般 $A=D=0$ 投影头零纤维仍由其原范围处理，本篇没有借 (23) 宣布该头或整个 $n=0$ 原图排空，普通不变子空间问题仍未完成。
