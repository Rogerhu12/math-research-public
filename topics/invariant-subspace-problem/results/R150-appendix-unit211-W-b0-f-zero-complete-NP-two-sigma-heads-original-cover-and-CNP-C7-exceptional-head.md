# 完整 f0 singleton N/P：两个 σ 一次头的原单位覆盖与 CNP/C7 的剩余头

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯代数证明，没有数学执行。** 本篇给两个完整 N/P 一次式的普通原覆盖：在当前物理 $\lambda,P,\delta,D$ 单位图中，它们的两个 $\sigma$ 首项生成单位理想。因此两个首项开图覆盖整个原方案，不丢共同头零或幂零厚度。

这个结论不支付另一个组合头 $H_N=3\ell B_e+mB_o$。在 $H_N=0$ 上，CNP 和 C7 两个必要式相关，仍须保留一条完整原一次式。本篇给该剩余支的同点二次参数、明确普通来源及完整重根边界，不预报它为空。

## 1. 原范围与完整同根定义

采用已刊[完整 singleton N/P 的五原 σ 消去和四次](R150-appendix-unit211-W-b0-f-zero-full-singleton-NP-five-original-sigma-elimination-and-quartic.md)，原正文对象 ad34be89e02a220e0e20a0a1595dbce7826a238b，及[新 C7/CNP 同 λ 模型](R150-appendix-unit211-W-b0-f-zero-new-C7-CNP-same-lambda-four-scalars-and-ten-original-model.md)的相同原约定。

系数域可以是 $\mathbb Q$ 或 $\mathbb F_{1009}$。先只使用原定义中的纯权单位，特别是
$$
\ell,m,M,\delta,P,\qquad
\delta=1-Q,\quad m=u-\ell,\quad
M=\delta\ell^2-m^2,\quad P=P_{02}.
\tag{1}
$$
以下普通恒等式不反演 $\lambda,D,\sigma$ 或任一个新头。最后物理覆盖推论才使用已刊：

- [整 λ 正阶排除与原 dZ 的 1009 单位](R150-appendix-unit211-W-b0-entire-lambda-positive-exclusion-and-original-dZ-1009-unit.md)，blob 929b7bdf583ec518de7d41c96693c97cbfccd39c；
- [整 D 正阶排除与三个原 1009 单位](R150-appendix-unit211-W-b0-entire-D-positive-exclusion-and-three-1009-units.md)，blob be7b4ae8ae02db27b26f613bbc27bd3c1d688127。

取
$$
a_0=\frac{T+\ell}{\ell},\qquad
\gamma=\frac m\ell,\qquad
\alpha=a_0+\gamma\sigma,\qquad
D=\ell(2\lambda^2-2\lambda+1)-T^2.
\tag{2}
$$
在同一个 $\rho^2=\delta$ 代数中，完整 singleton 原值记为
$N_e+\rho N_o$、$P_e+\rho P_o$。它们在正确 f0 坐标中不含 $\sigma$；
$\sigma$ 只出现在同一个谱目标
$h_B=\alpha-\rho\sigma$、$h_C=\alpha+\rho\sigma$。

四个完整误差保持
$$
\begin{aligned}
F_{Ne}&=N_e-2\lambda P(\alpha^2+\delta\sigma^2),\\
F_{No}&=N_o+4\lambda P\alpha\sigma,\\
F_{Pe}&=P_e-P(\alpha^3+3\alpha\delta\sigma^2),\\
F_{Po}&=P_o+P(3\alpha^2\sigma+\delta\sigma^3),
\end{aligned}
\tag{3}
$$
原二矩为
$$
E_2=\frac{M\sigma^2-D}{\ell}.
\tag{4}
$$
全过程不施加 $G_\nu=0$，不取某个 $\rho$ 或 $\sigma$ 根，也不调用 $\mu$ 的逆。

两个目标完全相消的一次式是
$$
\begin{aligned}
R_e&=\alpha F_{Ne}-\delta\sigma F_{No}-2\lambda F_{Pe}
    =a_0N_e-2\lambda P_e+(\gamma N_e-\delta N_o)\sigma,\\
R_o&=\alpha F_{No}-\sigma F_{Ne}-2\lambda F_{Po}
    =a_0N_o-2\lambda P_o+(\gamma N_o-N_e)\sigma.
\end{aligned}
\tag{5}
$$
写作
$$
R_e=A_e+B_e\sigma,\quad R_o=A_o+B_o\sigma,
$$
$$
A_e=a_0N_e-2\lambda P_e,\quad
A_o=a_0N_o-2\lambda P_o,\quad
B_e=\gamma N_e-\delta N_o,\quad
B_o=\gamma N_o-N_e.
\tag{6}
$$
$A_e,A_o,B_e,B_o$ 都不含 $\sigma$。未知 $B_e,B_o$ 此时均未反演。

## 2. 两个首项的完整普通覆盖

由 (3) 直接有
$$
2\sigma N_e+\alpha N_o
-2\sigma F_{Ne}-\alpha F_{No}
=4\lambda P\delta\sigma^3.
\tag{7}
$$
又因 $\gamma^2-\delta=-M/\ell^2$，
$$
\gamma B_e+\delta B_o=-\frac M{\ell^2}N_e,
\qquad
B_e+\gamma B_o=-\frac M{\ell^2}N_o.
$$
所以
$$
\ell^2\bigl[(\alpha+2\gamma\sigma)B_e
 +(\alpha\gamma+2\delta\sigma)B_o\bigr]
=-M(2\sigma N_e+\alpha N_o).
\tag{8}
$$
将 (7)–(8) 合并，得到没有新分母的原身份
$$
\boxed{
\begin{aligned}
0={}&\ell^2\bigl[(\alpha+2\gamma\sigma)B_e
 +(\alpha\gamma+2\delta\sigma)B_o\bigr]\\
&+M(2\sigma F_{Ne}+\alpha F_{No})
 +4\lambda P\delta M\sigma^3.
\end{aligned}}
\tag{9}
$$

乘 $M\sigma$ 后，使用
$M\sigma^2=D+\ell E_2$，得
$$
\boxed{
\begin{aligned}
4\lambda P\delta D^2={}&
-\ell^2M\sigma\bigl[(\alpha+2\gamma\sigma)B_e
 +(\alpha\gamma+2\delta\sigma)B_o\bigr]\\
&-M^2\sigma(2\sigma F_{Ne}+\alpha F_{No})\\
&-4\lambda P\delta\ell(2D+\ell E_2)E_2.
\end{aligned}}
\tag{10}
$$
每一个乘子都在旧纯权局部化的普通 $\lambda,T,t,\sigma$ 多项式环中。
特别是 (10) 没有用 $\sigma^{-1}$、$D^{-1}$、$B_e^{-1}$ 或 $B_o^{-1}$。

(10) 也可写成完全清除显示谱分母的式子。置
$$
U=T+\ell+m\sigma,\quad
\widehat B_e=mN_e-\ell\delta N_o,\quad
\widehat B_o=mN_o-\ell N_e,
$$
$$
N_{Ne}=\ell^2F_{Ne},\quad
N_{No}=\ell F_{No},\quad
N_2=\ell E_2=M\sigma^2-D.
$$
则
$$
\boxed{
\begin{aligned}
4\lambda P\delta\ell^2D^2={}&
-\ell^2M\sigma(U+2m\sigma)\widehat B_e\\
&-\ell M\sigma(mU+2\delta\ell^2\sigma)\widehat B_o\\
&-M^2\sigma(2\sigma N_{Ne}+U N_{No})\\
&-4\lambda P\delta\ell^2(2D+N_2)N_2.
\end{aligned}}
\tag{11}
$$
真实 Gram 本身的旧纯权分母再统一乘回即可得到普通原分子身份；
没有把未知几何因子清掉后暗作单位。

## 3. 当前物理图上的方案覆盖

设 $J$ 包含 $F_{Ne},F_{No},E_2$ 及任意其它保留的原条件。
在 $\lambda P\delta D$ 为单位的当前原图，(10) 精确给出
$$
\boxed{(B_e,B_o)=1\quad\text{于原商 }\mathcal R/J.}
\tag{12}
$$
因此 $D(B_e)$ 和 $D(B_o)$ 覆盖这个整个原方案。这里是显式单位理想，
不只是排除一个约化点集；纯权基中的幂零元也未删掉。

结论只在最后使用旧物理单位。若先不反演 $\lambda$ 或 $D$，
仍保完整身份 (10)，不能把它写成任意权环上的 $(B_e,B_o)=1$。
同样，(12) 是在实际原条件商中的覆盖，不宣称两个原值首项在未加
$F_{Ne},F_{No},E_2$ 的自由系数环中已生成单位理想。

由 $E_2=0$、旧 $M,D$ 单位，还可恢复
$\sigma^{-1}=M\sigma/D$。这只是本图已付几何单位的原来源；
证明 (10) 本身并未预先借它。

## 4. 两个首项开图的完整原等价

定义同一个 $\sigma$ 消去式
$$
C_7=B_oA_e-B_eA_o=B_oR_e-B_eR_o.
\tag{13}
$$
在 $2\lambda$ 单位图，(5) 给
$$
(F_{Ne},F_{No},F_{Pe},F_{Po})
=(F_{Ne},F_{No},R_e,R_o).
\tag{14}
$$
在 $B_e$ 开图，
$$
B_eR_o=B_oR_e-C_7,
\qquad (R_e,R_o)=(R_e,C_7).
\tag{15}
$$
在 $B_o$ 开图，
$$
B_oR_e=B_eR_o+C_7,
\qquad (R_e,R_o)=(R_o,C_7).
\tag{16}
$$
按 (12)，这两个等价覆盖所有原纤维。二矩、第三矩、真均值、
N1、NV、Pjet 等若原先在系统中，全部继续保留。

例如在 $B_e$ 开图，真正同点恢复为
$$
\sigma=-A_e/B_e,\qquad
M A_e^2-D B_e^2=0.
\tag{17}
$$
第二式来自首一二矩和第一式的普通差商，不选一个平方根。
在该开图，(17) 与 $E_2,R_e$ 是双向的；不在 $B_e$ 开图时不能只拿
(17) 的平方消去式替代它们。$B_o$ 开图同理。
这区分了完整同根模型和单独 norm 的必要性。

## 5. CNP/C7 的准确组合头仍须保留

五原 $\sigma$-free 恒等式中的
$$
U_T=(T+\ell)\gamma^2+\delta(T-3\ell)
$$
保持原定义。把 (5) 解出的 $2\lambda F_{Pe},2\lambda F_{Po}$ 直接代入，
不作新的反演，就得到
$$
\boxed{
\begin{aligned}
C_{NP}={}&M(3\ell\alpha-m\sigma)F_{Ne}\\
&+M(-3\ell\delta\sigma+m\alpha+3ma_0)F_{No}\\
&-M(3\ell R_e+mR_o)
-6\lambda\ell P U_TE_2
+8\lambda P\delta\ell^2E_{3,c}.
\end{aligned}}
\tag{18}
$$
这是完整原式恒等式，而非只把消去结果比较到一个标量。

令
$$
H_N=3\ell B_e+mB_o
=2mN_e+\frac{m^2-3\delta\ell^2}{\ell}N_o.
\tag{19}
$$
模 $F_{Ne},F_{No},E_2,E_{3,c}$，从 $(R_e,R_o)$ 到 $(C_{NP},C_7)$ 的矩阵是
$$
\begin{pmatrix}
-3\ell M&-mM\\ B_o&-B_e
\end{pmatrix},
\qquad \det=M H_N.
\tag{20}
$$
所以仅在 $H_N$ 开图，
$$
(F_{Ne},F_{No},E_2,E_{3,c},R_e,R_o)
=(F_{Ne},F_{No},E_2,E_{3,c},C_{NP},C_7).
\tag{21}
$$
$H_N$ 的单位性**不能**从 $(B_e,B_o)=1$ 推出。它的完整零面必须保留。

反而在 $H_N=0$ 的原商中，$3\ell,m$ 是旧单位，(12) 使
$B_e$ 与 $B_o$ 各自成为单位；二者不会同时为零，但指定的组合可以为零。
并且
$$
C_7=\frac{B_o}{3\ell}(3\ell R_e+mR_o).
$$
故模前述四个保留原式，
$$
\boxed{C_7=-\frac{B_o}{3\ell M}C_{NP}
\qquad\text{于 }H_N=0.}
\tag{22}
$$
两个必要投影在这里相关，不能据它们代替两个完整原一次条件。
可继续保留 $R_e$ 与 $C_7$，按 (15) 得到准确原商；本篇不删除这一条
尚须保留的原值。

## 6. 剩余 H_N 零支的新同点二次参数

该支还有一个由完整 N 原值给出的准确几何限制。直接展开 (3)、(19) 得
$$
\boxed{
\begin{aligned}
H_N-2mF_{Ne}
-\frac{m^2-3\delta\ell^2}{\ell}F_{No}
=4\lambda P\left[
ma_0^2+
\left(\frac{m^2}{\ell}+3\ell\delta\right)a_0\sigma
+4m\delta\sigma^2\right].
\end{aligned}}
\tag{23}
$$
记 $c=m^2/\ell+3\ell\delta$。乘 $M$ 再用 (4)，得到普通单位来源
$$
\boxed{
\begin{aligned}
16\lambda Pm\delta D={}&
M H_N-2mM F_{Ne}
-\frac{M(m^2-3\delta\ell^2)}{\ell}F_{No}\\
&-4\lambda PMa_0(ma_0+c\sigma)
-16\lambda Pm\delta\ell E_2.
\end{aligned}}
\tag{24}
$$
在 $H_N=F_{Ne}=F_{No}=E_2=0$ 且当前旧物理单位成立的商中，
(24) 证明 $a_0=(T+\ell)/\ell$ 为单位。这只支付这个条件支上的
$T+\ell$，不把它推广为整个自由 f0 图的新单位。

因 $\sigma$ 也由二矩和 $D$ 成为单位，可设新的同点参数
$$
\eta=\frac{a_0}{\sigma}.
$$
由 (23)，该支完整满足首一二次
$$
\boxed{
q_\eta=\eta^2+
\left(\frac m\ell+\frac{3\ell\delta}{m}\right)\eta
+4\delta=0.}
\tag{25}
$$
常数 $4\delta$ 是旧单位，所以 $\eta$ 的逆本身也由 (25) 给出；
无需新增纯权头。二矩同步运输为
$$
\boxed{D\eta^2-Ma_0^2=0.}
\tag{26}
$$
(25)–(26) 连同 $\sigma=a_0/\eta$ 是该部分方程的双向同点恢复。
其它完整原条件仍须按这个同点代入；两式不被宣称为整个原物理系统的充分条件。

$ q_\eta $ 的判别式有准确因式
$$
\boxed{
\left(\frac m\ell+\frac{3\ell\delta}{m}\right)^2-16\delta
=-\frac{M(m^2-9\delta\ell^2)}{m^2\ell^2}.}
\tag{27}
$$
新因子 $m^2-9\delta\ell^2$ 没有支付。其整零面上的二重根和基环厚度
全部留在首一二次环境中，不把该环境当作域或挑一个根。

## 7. 新增结论及执行边界

本篇新增的完整原几何信息是：

1. 由三条原式 $F_{Ne},F_{No},E_2$ 给出 (10) 的 $D^2$ 普通身份，
   从而在当前原物理图上得到两个 $\sigma$ 首项的完整方案覆盖。
2. (15)–(16) 给覆盖内精确的同根一次消元，明确单独平方必要式的边界。
3. (18)–(22) 给 CNP/C7 组合的真正未知头 $H_N$；pair-cover 不会支付它。
4. 在这个保留支中，(24) 以完整原身份支付 $a_0$，
   (25)–(27) 给不反任何新纯权头的同点二次及完整重根范围。

所有恒等式均为纯纸推导，不生成任何 gcd、结果式、因式或矩阵运行记录。
它们适用于完整自由 $\sigma$ 的原 f0 图，不施加 Gν，不续 edaf 的三十二子式
同 k 后尾，也不改动另行冻结或正在准备的 CNP/C7 首次输入。
本文没有断言 $H_N=0$ 为空、没有虚构新的原单位或点数结论。
