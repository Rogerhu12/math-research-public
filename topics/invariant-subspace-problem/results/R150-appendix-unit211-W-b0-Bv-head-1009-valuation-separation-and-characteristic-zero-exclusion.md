# R150：W/b0 的 Bv 头 1009 赋值分离与特征零完整闭支排除

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted，GPT-6 Astra Pro。

**状态：完整纯证明，无新数学执行。** 新的真 N1 范数已经在特征1009下排除整个 \(f=0,\ B_v=0\) 原图。本篇逐项支付同一点的约化与坐标分母，进一步证明：对任一当前特征零 W/b0 原点及任一1009延拓赋值 \(\nu\)，
$$
\boxed{\min\{\nu(f),\nu(\mathfrak b)\}=0,\qquad
\mathfrak b=2T+2m\sigma-\ell\mu.}
\tag{1}
$$
约定 \(\nu(0)=+\infty\)。从而整个特征零 \(f=\mathfrak b=0\) 原闭支为空，\(\mathfrak b\) 在完整特征零 \(f=0\) 原商中为单位。这里 \(\mathfrak b\) 是原 Bv 的未约分子；它与值头 \(h_B+h_C+1-2\lambda\) 只差旧单位 \(\ell\)。

本篇使用新的正确 N1 来源，不恢复已经撤回的 e207 泛覆盖。它也不排除整个 f0，不把两个“头”当作完整 NV 的因子分解。

## 1. 原记号与已完成的模原结论

固定原 \(p+q=2\) 同次规范，并使用方向
$$
\rho^2=\delta,\quad
h_B=1+\frac{T+m\sigma}{\ell}-\rho\sigma,\quad
h_C=1+\frac{T+m\sigma}{\ell}+\rho\sigma.
\tag{2}
$$
因此 \(\sigma=(h_C-h_B)/(2\rho)\)。记
$$
e=u-1,\quad Q=ek,\quad \delta=1-Q,\quad
V_{\rm bar}=uk+2,\quad m=u-\ell,\quad M=\delta\ell^2-m^2,
$$
$$
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\quad
T_0=2u-\ell Q-2u^2,\quad \Phi=T_0+4u-4+Q,
$$
$$
\mu=2\lambda-3,\quad
\kappa=\frac{uQ\ell}{A_*},\quad T=\kappa\mu,\quad
P=P_{02}.
\tag{3}
$$
另记第一 NV 头为
$$
\mathfrak a=T+u\sigma.
$$

[完整 Bv 零支真 N1 排除](R150-appendix-unit211-W-b0-f-zero-entire-Bv-factor-true-N1-norm-original-exclusion.md)已在当前特征1009原单位图给
$$
(I_{\rm phys},f,\mathfrak b)=(1).
\tag{4}
$$
其唯一新源 f007df943c40b1f5ace1f2536bf32f644c3c5c22 于读取提交
b3d4a04c77197263fbc6a00ed3bb3f1fb68b6211 执行一次：
2026-11-29 04:34:25.952088—04:34:34.052769 UTC，
8.100652080996952秒，exit0，35条完整记录。
它由真实完整 N1 的三阶范数得到普通 \(C_{130}(\mu)\) 必要覆盖，十五个完整常数域均返回普通八原加 \(W_3,\phi\)；全部原重数保持至单位提升。此处引用的是带原来源的理想结论，不是数值根搜索。

(4) 的原环已包括全部既刊权单位及 \(D,\sigma,K_3,\lambda,t\)，另在 Bv 零图内部支付了下文的参数单位。以下证明每个假设落在 (1) 禁区的特征零点，约化后确实进入这一准确图；不能仅由 (4) 本身跳到特征零。

## 2. 同一原点的整模型及原单位

令 \(\mathcal O_\nu\) 为赋值环，\(\mathbf k_\nu\) 为剩余域，\(\nu(1009)>0\)。先行完整结果给：

- [一般 mu 极点排除](R150-appendix-unit211-W-b0-entire-general-mu-pole-exclusion-and-1009-integrality.md)与[完整归一 Gram 整性](R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)使 \(\mu,\lambda,T,f,\sigma,w,h_B,h_C,x,y,t\) 及全部所用原 Gram 坐标都整。
- [整个 D 正阶排除](R150-appendix-unit211-W-b0-entire-D-positive-exclusion-and-three-1009-units.md)及其逐个前置原证明支付
  $$
  \mathcal S=\{u,e,k,V_{\rm bar},Q,\delta,\ell,M,m,k+2,Q-2,
  \Phi,k+4,T_0,A_*,J-Q,2u-1,P\}
  \tag{5}
  $$
  的十八个1009单位，并有 \(D,\sigma,K_3\) 为单位。
- [整个 lambda 正阶排除](R150-appendix-unit211-W-b0-entire-lambda-positive-exclusion-and-original-dZ-1009-unit.md)支付 \(\nu(\lambda)=0\)；[整个 t 正阶原均值与 jet 排除](R150-appendix-unit211-W-b0-entire-t-positive-exclusion-and-original-t-1009-unit.md)支付 \(\nu(t)=0\)。后者是完整真 dual、N/P 和 jet 的原身份，不借未付的 \(\mu\) 单位。
- [原 U0 尺度](R150-appendix-unit211-W-b0-original-U0-1009-unit-and-etale-cubic-scale-recovery.md)由 \(P=-2U_0^3\) 支付同次规范的 \(\nu(U_0)=0\)。

这些来源都是已经完成的原赋值边界结论。本篇不重算其投影、常数域或原恒等式。

由 \(\rho^2=\delta\)，\(\rho\) 为单位；取必要的有限扩域不影响反证。原
$$
b=\frac{\ell+m/\rho}{2},\quad c=\frac{\ell-m/\rho}{2},\quad
p=1+\rho,\quad q=1-\rho
$$
都整，且 \(pq=Q,\ bc=M/(4\delta)\) 为单位，故 \(p,q,b,c\) 逐个为单位。
全部 dual 乘法与同一 Gram 的必要 N/P 条件因此可以约化。
\(\kappa\) 由 (3)、(5) 为单位，\(\mathfrak b\) 为整坐标，所以 (1) 两项本来都非负。

部分旧整性稿将 sigma 取反；本篇只引用其平方、整性及单位结论，所有一次式和三矩均使用 (2) 的方向。

## 3. 反设同时正阶，并支付新正支撑

假设存在原点使
$$
\nu(f)>0,\qquad \nu(\mathfrak b)>0.
\tag{6}
$$
[第一 NV 头的赋值分离](R150-appendix-unit211-W-b0-first-NV-head-1009-valuation-separation-and-characteristic-zero-exclusion.md)已经给
$$
\min\{\nu(f),\nu(\mathfrak a)\}=0.
$$
故在 (6) 下 \(\nu(\mathfrak a)=0\)。普通恒等式
$$
2\mathfrak a-\mathfrak b=\ell(\mu+2\sigma)
\tag{7}
$$
于是迫
$$
\nu(\mu+2\sigma)=0.
\tag{8}
$$
这正是新 N1 源最后正支持目标使用的附加单位；没有把它事先扩到全 W 或整个 f0。

现在在同一剩余域 \(\mathbf k_\nu\) 中约化，省略横线。所假设的点满足
$$
f=0,\quad \mathfrak b=0,
\tag{9}
$$
(5) 及 \(D,\sigma,K_3,\lambda,t,\mu+2\sigma\) 都非零。所有原条件仍在同一个点上成立。

## 4. Bv 坐标的每一个新分母都有原来源

定义
$$
\xi=\ell/\kappa-2=\frac{(2u-1)(k+2)}{V_{\rm bar}},\qquad
c_J=2-\xi=\frac{J}{uQ}.
\tag{10}
$$
初始 \(\xi,\xi+2\) 已为旧单位，但此时尚不能自行反演 \(c_J\)。

[Bv0 的整 J 交支原排除](R150-appendix-unit211-W-b0-Bv-zero-J-unit-and-f-zero-full-NV-monic-mu-two.md)只用当前 \(q_2,E_2,H,\mathfrak b\) 与旧单位，已证明 \(c_J\) 为单位。其反证在 \(J=0\) 商内迫 \(\mu=-3/2,\ \ell=94/27\)，再将真实二矩化为
$$
36\ell^3-250\ell^2+595\ell-640
=-174014/2187\equiv248\pmod {1009},
$$
得到非零常数矛盾。该证明不使用 f0、旧 e207 或某个模因子单一嵌入，所以适用于 (9) 的整个剩余域。

为明确其余几何分母，置
$$
a_\kappa=2\kappa-1,\quad
\mathfrak y=2\mu+3,\quad
\mathfrak b_\mu=2\mu^2+7\mu+7,
$$
$$
F_3=a_\kappa\mu^3+2\xi\mu^2+(7\xi+9)\mu+7(\xi+2),
$$
$$
Q_B=c_J(a_\kappa\mu^2-4\mu-5)+(2\ell/u)(2\mu+3).
$$
其完整原倍在 Bv0 上为
$$
(\ell\kappa/2)F_3=H,\qquad
M Q_B=-q_2/(uQ)-8m^2E_2.
\tag{11}
$$
因此它们在 (9) 的原点为零。

[三个显式原单位逆](R150-appendix-unit211-W-b0-Bv-zero-explicit-mu-and-singleton-shift-units.md)给
$$
\mu\left(-\frac{a_\kappa\mu^2+2\xi\mu+7\xi+9}
{7(\xi+2)}\right)
=1-\frac{F_3}{7(\xi+2)}.
\tag{12}
$$
故 \(\mu\ne0\)。同文的普通身份
$$
F_3+\frac3{2c_J}Q_B-(\xi+2)=\mathfrak y L_Y
\tag{13}
$$
及 \(\xi+2\) 旧单位给 \(\mathfrak y\ne0\)。最后完整
$$
R_H=c_J\mathfrak b_\mu-\frac{2\kappa}{u}\mu\mathfrak y=0
\tag{14}
$$
给 \(\mathfrak b_\mu\ne0\)。这里只在原 Bv0 剩余图使用这些逆；不以特征零的开条件自动支付剩余非零性。

设
$$
C_\kappa=\mu^3-9\mu-14-\xi\mathfrak b_\mu .
$$
(11)、(14) 正是两条单位系数仿射恢复，因此
$$
\kappa=\frac{C_\kappa}{2\mu^3},\quad
u=\frac{C_\kappa\mathfrak y}{\mu^2c_J\mathfrak b_\mu},
\quad \ell=\kappa(\xi+2),\quad C_\kappa=2\mu^3\kappa\ne0.
\tag{15}
$$
这与新源完全相同，不为不同条件另选参数。

其余依赖 \(\xi\) 的旧支持逐个拉回如下：

| 新参数中的量 | 同一原点上的单位身份 |
|---|---|
| \(\xi\) | \((2u-1)(k+2)/V_{\rm bar}\) |
| \(\xi+2\) | \(A_* /(uQ)\) |
| \(B_w=2u-1-\xi\) | \(Q(2u-1)/V_{\rm bar}\) |
| \(C_w=u\xi-(2u-1)\) | \(2e(2u-1)/V_{\rm bar}\) |
| \(N_w=(2-\xi)B_w+C_w\) | \(\ell B_w/u\) |
| \(u-\xi\) | \(mB_w/(u\xi)\) |
| \(c_J\) | 由 (11) 前的完整 J 零支排除支付 |
| \(C_\kappa\) | \(2\mu^3\kappa\) |

故新源的所有坐标分母都在这个剩余点非零，原支持也没有被某个依赖 \(\xi\) 的“范数逆”替代。

## 5. 完整同点恢复进入已经排空的原图

[首一 xi 三次原接口](R150-appendix-unit211-W-b0-Bv-zero-mu-parameter-monic-xi-cubic-and-original-NV-interface.md)给
$$
k=\frac{2B_w}{C_w},\quad Q=(u-1)k,\qquad
q_\xi=\frac{W_3}{\mu^2\mathfrak b_\mu^2}.
\tag{16}
$$
完整普通身份为
$$
W_3=2\mu^3\mathfrak b_\mu\mathfrak y
\bigl[(\ell/u-2+\xi)B_w-C_w\bigr],
\tag{17}
$$
且 \(q_\xi\) 对 \(\xi\) 首一三次。原 W 权条件使 (17) 为零；(12)–(15) 支付 (16) 的所有分母。没有选取三次的某一个根或去掉重数。

由 \(\mathfrak b=0\)、\(T=\kappa\mu\)，
$$
\sigma=\frac{\kappa\xi\mu}{2m},\quad
\lambda=\frac{\mu+3}{2},\quad w=\lambda-1-\kappa\mu.
\tag{18}
$$
原 N0、P1 与 f0 给同一 Gram 的唯一恢复
$$
S=\frac{(1-u)T_0-\lambda P}{Q},\qquad
t=-\frac{T_0S+(\ell+\kappa\mu)P}{bc\Phi},
$$
$$
V=S+bct,\quad W_1=T_0/2,\quad
x=\frac{(u-\ell Q)V-mW_1}{M},\quad
y=\frac{\ell W_1-uV}{M}.
\tag{19}
$$
源中的 \(t\) 分子
\((T_0-2\kappa Q)S+P\ell+\kappa[2(1-u)T_0-3P]\)
与 (19) 相等，因为 \(QS=(1-u)T_0-\lambda P\)。
所以这是原点的恢复，不是新方程的一个任意解。

原真 dual E1、singleton 两均值、完整 \(N_4\) 的 NV 和新 N1 极化，均由第2节的整坐标同点约化。特别 N1 使用
$$
N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)-4\lambda wP;
$$
没有采用被撤回的 ordinary mean(row1)。完整 \(E_2,H,q_2\) 也保持为零。

于是 (9)、(15)–(19) 及第4节的支持表确实给出了 (4) 所排除原图的一个点。新源的十五域普通单位身份在任意特征1009扩域仍成立，因此不要求 \(\mathbf k_\nu=\mathbb F_{1009}\)。
把 (4) 的原理想身份代入，得到 \(1=0\)，矛盾。

这排除 (6)。两项先已非负，故 (1) 得证。其中特征零 \(f\) 或 \(\mathfrak b\) 恰为零、赋值为正无穷的情况也被同一个论证覆盖。

## 6. 特征零原商的单位与完整厚度

假设特征零规范原物理商有点满足 \(f=\mathfrak b=0\)。
[整 b0 的规范 Artin 包络](R150-appendix-unit211-W-entire-b0-23088-normalized-Artin-length.md)已使全部所用规范比值、Gram 与值坐标代数化；\(\rho\) 与需要的原尺度只另加明确的首一二次、三次恢复。选择所得数域中任一1009上的素理想，就得到第2节适用的赋值，违反 (1)。

因此整个特征零规范原商加 \((f,\mathfrak b)\) 后没有复点。
对当前有限生成有理局部化环，弱 Nullstellensatz 与
\(\mathbb Q\to\mathbb C\) 忠实平坦性给
$$
\boxed{(I_{\rm phys},f,\mathfrak b)=(1)
\quad\text{于当前特征零原单位环}.}
\tag{20}
$$
所以 \(\mathfrak b\) 在整个 \(f=0\) 原商中为单位，亦即未约头和除以 \(\ell\) 的 Bv 都为单位。这是完整理想的存在性结论，涵盖非约化厚度；本篇没有声称新算出一组 QQ 单位乘子。

对称地，(20) 也使 \(f\) 在 \(\mathfrak b=0\) 原商中为单位。
赋值版更具体：只要 \(\nu(\mathfrak b)>0\)，就有 \(\nu(f)=0\)；只要 \(\nu(f)>0\)，就有 \(\nu(\mathfrak b)=0\)。

## 7. 两个头的准确合并及未闭范围

与先前第一 NV 头结果合并，对任意当前原赋值点有
$$
\nu(f)>0
\quad\Longrightarrow\quad
\nu(\mathfrak a)=\nu(\mathfrak b)=0.
\tag{21}
$$
在特征1009与特征零的完整 f0 原商内，两者都可同时局部化而不丢掉任何分量。

但 (21) 不使 \(f\) 成为整个 W 的单位，也不使 \(\mathfrak a,\mathfrak b\) 在未附加 f0 的全图成为单位。关系 (7) 仍不能将两个单位之差当成单位，因此未由本篇支付整个 f0 的 \(\mu+2\sigma\) 或 \(\mu\)。完整 NV 有其余项，不能把“两个头都已排零”误读成完整 NV 已迫矛盾。

本稿全文只使用已完成的原来源及新 N1 首次实际结果，没有数学执行、参数更换、预算延续或旧 C124/十四域重跑。现在继续的是一般 f0 的新 N1 与完整其它原条件；整个 f0、W、一般 Phi 以及普通复可分无限维 Hilbert ISP 的完成条件仍未由本条支付。
