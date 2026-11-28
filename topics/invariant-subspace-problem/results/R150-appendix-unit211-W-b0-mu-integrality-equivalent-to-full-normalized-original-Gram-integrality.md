# R150：W/b0 的 mu 整性与完整归一原 Gram 整性等价

日期：2026-11-29（Asia/Taipei）。会话：Astra-ISP-8542378f-20261127；作者：AI-assisted GPT-6 Astra Pro。

## 1. 当前范围与结论

本篇只在当前正确 W、$b_0=0$ 的原物理图内工作。固定剩余特征 $1009$ 的扩张赋值 $v$；各条已经完成的整个正阶边界排除给
$$
e,k,u,Q,\delta,\overline V,\ell,M,m,\Phi,A_*
\quad\text{都是赋值单位}.                                      \tag{1}
$$
$k+2,Q-2,k+4,T_0,J-Q,2u-1$ 的单位性也已付，但下面只使用明确出现的单位。本篇没有新增 $P_{02}$、$D$、$f$、$\lambda$ 或任何几何头的单位假设。

记
$$
\mu=2\lambda-3,\qquad
\kappa=\frac{uQ\ell}{A_*},\qquad T=\kappa\mu .
$$
那么在这个原图中，
$$
\boxed{\quad v(\mu)\ge0
\quad\Longleftrightarrow\quad
\lambda,T,f,\sigma
\text{ 及全部下列归一原 Gram 坐标都整。}\quad}                  \tag{2}
$$
坐标的完整明列为
$$
p,q,A_1,r_B,r_C,t,\ X,Y,\ d_1,\ w,\ h_B,h_C .
$$
$a=1-\ell,b,c$ 也整，且 $b,c,p,q$ 都是单位。这里 $r_B,r_C$ 表示两条 Gram 边，避免与其他论文中用作参数的 $r=m$ 混淆。

所以，在已付权重边界之后，完整归一原模型的剩余极点问题只须处理同一个 $\mu$。本篇不预先解决一般 $\mu$ 极点，也不宣布整个 W 排空。

## 2. 已付来源与真实自由 f 图

采用[自由 lambda,T,f 的完整首一 f 二次](R150-appendix-unit211-W-lambda-T-f-global-monic-f-two-and-exact-I4-I6.md)的真实原均值恒等式。它的首一头来自完整 singleton 两行，保留 dual 平方的一次分量；没有使用已撤回的错误 compact mean1。

权重定义为
$$
\delta=1-Q,\quad m=u-\ell,\quad M=\delta\ell^2-m^2,\quad
bc=\frac{M}{4\delta},
$$
$$
J=2u(1-u)+\ell Q,\quad
T_0=2u-\ell Q-2u^2,\quad
\Phi=T_0+4u-4+Q,
$$
$$
P_{02}=(2-3u)(2u-\ell Q)-Qu+2u^3,\qquad
P_f=T_0(J-Q).
$$
在自由 $(\lambda,T,f)$ 图中，完整恢复是
$$
G=\lambda P_{02}-(1-u)T_0,\qquad
P_c=QP_{02}(\ell+T)-GT_0,
$$
$$
t=-\frac{P_ff+P_c}{bcQ\Phi},\qquad
V=\frac{Jf-G+bcQt}{Q},\qquad
W_1=\frac{T_0}{2}+2uf.                                    \tag{3}
$$
特别 $G$ 中是 $1-u$。式 (3) 没有倒 $P_{02}$。

取同一个实际二次扩张
$$
\rho^2=\delta,\quad
p=1+\rho,\quad q=1-\rho,\quad
b=\frac{\ell+m/\rho}{2},\quad c=\frac{\ell-m/\rho}{2}.
                                                               \tag{4}
$$
全部原两行恢复为
$$
X=\frac{W_1-qV}{b(p-q)},\qquad
Y=\frac{pV-W_1}{c(p-q)},                                \tag{5}
$$
$$
A_1=2f-2V+2bc\,t,\qquad
r_B=X-(1-\ell)p-ct,\quad
r_C=Y-(1-\ell)q-bt,                                      \tag{6}
$$
$$
d_1=2f-V-(1-\ell)u .
$$
(5) 正是 $V=bX+cY,\ W_1=bpX+cqY$ 的同点解；其分母只有已经明确的权重单位。

本篇引用的完整原值关系来自
[纯值六／四／五次全图关系](R150-appendix-unit211-W-pure-lambda-T-six-four-five-entire-value-equivalence.md)：
$$
M\sigma^2=D,\qquad
D=\ell A_2-T^2,\qquad
A_2=\frac{\mu^2+4\mu+5}{2}.                              \tag{7}
$$
本篇取 $\sigma=-s=(h_B-h_C)/(2\rho)$，其中 $s$ 是所引纯值论文的原中心；(7) 只含其平方。这里只用原 $E_2=0$ 的必要方向，不除 $D$，不要求 $\bar D\ne0$。

## 3. 先支付 lambda、T、sigma 与四个原权单位

假设 $v(\mu)\ge0$。由于 $2$ 和 $\kappa$ 都是赋值单位，
$$
\lambda=(\mu+3)/2,\quad T=\kappa\mu,\quad A_2,\quad D
$$
全部整。由 $M$ 单位及 (7)，
$$
2v(\sigma)=v(D)\ge0,
$$
所以 $\sigma$ 整；允许 $\sigma=0$，并把其赋值解释为 $+\infty$。

由 $\rho^2=\delta$，$\rho$ 为单位。因此 (4) 中 $p,q,b,c$ 先都是整。又
$$
pq=Q,\qquad bc=M/(4\delta)
$$
都是单位；在任意有序赋值群中，两个非负赋值之和为零使二者各为零。所以
$$
p,q,b,c,\quad p-q=2\rho
\quad\text{全部为赋值单位}.                               \tag{8}
$$
这个论证没有选某个剩余根或某个非零 $b$ 支，也不要求赋值离散。

此时把 $f$ 看作未定元，(3)–(6) 的每个恢复系数都在赋值环中：分子由已整的权、$\lambda,T$ 构成，分母都在 (1)、(8) 内。因此所有明列 Gram 坐标都是 $f$ 的整系数仿射多项式。尚未在这一步预设 $f$ 整。

## 4. 真 singleton 均值首一二次强迫 f 整

令
$$
\beta=bc[f]t=2u-\frac JQ .
$$
先行完整首一式已经证明
$$
u-\beta=\frac JQ-u=\frac{u\Phi}{2e}.                       \tag{9}
$$
右边是赋值单位。于是
$$
c_f=\frac{bc}{2u(u-\beta)}
=\frac{bc\,e}{u^2\Phi}\in\mathcal O_v^\times .             \tag{10}
$$

将真实两条 singleton 均值写成
$$
E_B=E_{Be}+\rho E_{Bo},\qquad
E_C=E_{Be}-\rho E_{Bo}.
$$
它们是原 dual 乘法给出的完整均值；当 (3)–(6) 的系数整时，$E_B,E_C$ 是 $f$ 的整系数至多二次多项式。由于 $2,\rho$ 单位，$E_{Be},E_{Bo}$ 也如此。

先行恒等式在整个自由图上准确给
$$
\boxed{
q_f=c_f\left(E_{Be}+\frac{\ell\delta}{m}E_{Bo}\right)
=f^2+q_1(\lambda,T)f+q_0(\lambda,T).}                     \tag{11}
$$
这里 $q_1$ 的 $(\lambda,T)$ 总次数至多一、$q_0$ 至多二；(10) 及 $m$ 单位使二者在当前赋值点都整。原解满足 $E_B=E_C=0$，故同一个 $f$ 满足首一 (11)。

若 $v(f)<0$，则
$$
v(f^2)=2v(f)<v(q_1f),\qquad v(f^2)<v(q_0).
$$
首项成为唯一最低赋值项，与 (11) 的零和矛盾。因此 $f$ 整。这个论证使用实际完整首一二次，不依赖某个一次头、pair cofactor 或残余 norm；所有 $q_1,q_0$ 的头消失纤维均包含。

现在 (3)–(6) 立即给 $t,V,W_1,X,Y,A_1,r_B,r_C,d_1$ 全部整。原四行
$$
(0,0,p,q),\quad(0,A_1,r_B,r_C),\quad
(p,r_B,0,t),\quad(q,r_C,t,0)
$$
与原 $d=(u,d_1,X,Y)$ 因而全部在同一赋值环内。

## 5. 同点值中心及反向

同一点的其余归一值坐标可写为
$$
w=\lambda-1-T,\qquad
h_B=1+\frac{T-m\sigma}{\ell}+\rho\sigma,\qquad
h_C=1+\frac{T-m\sigma}{\ell}-\rho\sigma .                  \tag{12}
$$
它们都整，因为 $\ell$ 是单位。这与原 $E_2$ 的关系相容：
$$
b(h_B-1)^2+c(h_C-1)^2
=\frac{T^2+M\sigma^2}{\ell}=A_2 .
$$
(12) 保两个原值，不对其中某个根作选择。

反向只需注意 (2) 右侧包含 $\lambda$；$\mu=2\lambda-3$ 便整。这完成 (2)。

## 6. 后继剩余模型的精确允许范围

在 (2) 的整图上，完整归一原多项式方程可以在同一赋值点取剩余：真正 dual 乘法、均值、全部 N/P 和值关系都继续保留。其系数所用分母只来自明列原单位，因此不用再为每条 Gram 边寻找不同的缩放。

这个结论没有支付以下剩余非零条件：
$$
P_{02},\quad D,\quad \sigma,\quad f,\quad
\lambda-\alpha,\quad 2\ell-1
$$
中的任意新因子。后继若要排空剩余模型，必须包含它们的全部零纤维；原特征零物理开条件本身不保证剩余仍在同一开集。

独立尺度 $U_0$ 不属于本篇明列归一坐标，未由 (2) 获得其单位性。也不能把归一方程的整性直接解释为物理 Gram 秩或非零张量在剩余特征下保持。

本篇是已付整个权边界与既有真首一二次之间的新赋值连接，没有新的计算门、数值点、投影或复现运行。一般 $\mu$ 极点的完整参数图另由其首次新输入处理；其结果尚未被本篇预设。
