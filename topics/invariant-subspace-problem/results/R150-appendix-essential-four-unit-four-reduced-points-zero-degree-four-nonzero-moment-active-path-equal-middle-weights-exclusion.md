# R150：四邻非零矩活动路径的相等中权整面排除

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。

**状态：已证明，纯普通原身份；没有数学程序执行。** 在零点邻接全部四个活动点、$m\ne0$ 且活动边为路径 $A-B-C-D$ 的原图中，中间两个权不能相等。因此该原路径商中的 $b-c$ 为单位。这里的两条端边与中边均为真实 Gram 边；没有把活动点或零点重标为其它分支。证明不排除一般 $b\ne c$ 的路径，也不排除整个四邻图。

## 1. 已付原图与完整同点值

引用[八节点值普通消元与活动路径原均值模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-nonzero-moment-eight-node-value-elimination-and-active-path-mean-model.md)。记活动权为 $(a,b,c,d)$，边为

$$
G_{AB}=x,\quad G_{BC}=y,\quad G_{CD}=z,
$$

其余活动边为零。原全四 mean 精确给

$$
a+c=b+d=\tfrac12,\qquad y=x+z.
\tag{1}
$$

$x,z$ 由两端原 $\mathcal C_i$ 付为单位；$y$ 的零面是已闭的 matching 整面，所以 $y$ 也已付。所有权、$m$、$U_i$ 都为单位。保持全部原半权与零头付款的实际来源。

现在施加本篇唯一附加条件 $b-c=0$，写

$$
b=c=t,\qquad a=d=s=\tfrac12-t,\qquad
\delta=1-2t=2s,\qquad \alpha=1-t.
\tag{2}
$$

$t,s,\delta,\alpha$ 均为单位。特别是 $\alpha$ 由两端原三次值支付，而非凭一般位置假设。设

$$
S=x+z=y,\qquad \Delta=x-z.
\tag{3}
$$

$S$ 已为单位；$\Delta$ 此时不反演。

定义完整原值

$$
P_i=P(G_i),\quad N_i=N_B(G_i),\quad
\mathcal C_i=P_i+U_i^3,\quad
\mathcal H_i=N_i+mU_i^2.
$$

前篇的普通身份为

$$
Z_i=U_i\mathcal H_i-m\mathcal C_i=U_iN_i-mP_i,
$$

$$
F_i=N_i^2\mathcal H_i-m(U_iN_i+mP_i)Z_i
=N_i^3+m^3P_i^2.
\tag{4}
$$

$P_i,N_i$ 均由原 $\mathcal C_i,\mathcal H_i$ 支付为单位，且 $v_i=U_i/(2m)$ 在同一原商中唯一为 $P_i/(2N_i)$。零点三矩的原来源仍是

$$
\rho_j=\tau(v^j)-\tfrac12,\quad
\rho_1=0,\quad
4m^2\rho_2=E_w,\quad
8m^3\rho_3=2\mathcal C_w+3mE_w.
\tag{5}
$$

以下所有关于 $\rho_j$ 的代入，均可用
$U_i-mP_i/N_i=Z_i/N_i$
的普通差幂公式运输回 (4)–(5)；没有选择不相容的节点根。

## 2. 端点原交叉给一个完整的两支 CRT

在 (1)–(2) 下，

$$
\ell_A=\alpha x+tz,\qquad
\ell_D=tx+\alpha z,
$$

$$
\ell_B=(1+t)x+\alpha z,\qquad
\ell_C=\alpha x+(1+t)z,
$$

$$
k_B=\tfrac32x+\alpha z,\qquad
k_C=\alpha x+\tfrac32z.
\tag{6}
$$

全部四个 $\ell_i$ 与 $k_B,k_C$ 均由 $N_i,P_i$ 的完整表支付为单位。具体表为

$$
P_A=st\alpha x^3,\quad N_A=stx^2\ell_A/2,\qquad
P_D=st\alpha z^3,\quad N_D=stz^2\ell_D/2,
$$

$$
P_B=stz^2k_B,\quad N_B=stz^2\ell_B/2,\qquad
P_C=stx^2k_C,\quad N_C=stx^2\ell_C/2.
\tag{7}
$$

从同一个原尺度 $m$ 得普通交叉

$$
P_D^2F_A-P_A^2F_D
=\frac{(st)^5\alpha^2x^6z^6}{8}\,
  (\ell_A^3-\ell_D^3).
\tag{8}
$$

系数为已付单位，所以 $\ell_A^3-\ell_D^3$ 属于当前完整原理想。写

$$
Q=\ell_A^2+\ell_A\ell_D+\ell_D^2
=\frac{3S^2+\delta^2\Delta^2}{4}.
\tag{9}
$$

则

$$
\ell_A^3-\ell_D^3=\delta\Delta Q,\qquad
Q-\frac{\delta^2\Delta}{4}\Delta=\frac{3S^2}{4}.
\tag{10}
$$

第二式右端为旧单位，故 $(\Delta,Q)=1$。在完整原商中 $\Delta Q=0$，由此得到两个精确 CRT 分量 $\Delta=0$ 与 $Q=0$。这不是忽略重数的点集拆分；两个因子已由 (10) 普通支付为互素。

## 3. 第一分量 $\Delta=0$：首两个原矩直接返单位

此分量有 $x=z$。由 (6)–(7) 与同点恢复，

$$
v_A=v_D=1-t,\qquad
v_B=v_C=\frac54-\frac t2.
\tag{11}
$$

故完整第一、第二幂矩分别为

$$
2\rho_1=E(t):=2t^2-t+1,
$$

$$
8\rho_2=F(t):=4-7t+20t^2-12t^3.
\tag{12}
$$

普通身份

$$
F(t)-(7-6t)E(t)=3(2t-1)=-3\delta
\tag{13}
$$

给出旧单位。因此整个 $\Delta=0$ 分量被原两矩排除，不需第三矩、数值根或任何非原偏导。

## 4. 第二分量 $Q=0$：保全部二次根与权参数

定义

$$
q=\frac{\delta\Delta}{S},\qquad \zeta=q^2,\qquad
D=\delta^2+3t^2.
\tag{14}
$$

注意本篇 $D$ 只是这一显示权多项式，不是其它分支中的旧记号。由 (9)

$$
q^2+3=\frac{4Q}{S^2}.
\tag{15}
$$

整个 $Q=0$ 分量保留 $q^2=-3$ 的两个根，未任选一个。并且

$$
S^2D=\delta^2\ell_B\ell_C+4t^2Q.
\tag{16}
$$

所以 $D$ 在当前分量中由已经付清的 $\ell_B,\ell_C,\delta,S$ 支付为单位，不是未知新头。

原恢复写成

$$
\ell_A=\frac S2(1+q),\quad \ell_D=\frac S2(1-q),\quad
\ell_B=S\left(1+\frac{tq}{\delta}\right),\quad
\ell_C=S\left(1-\frac{tq}{\delta}\right),
$$

$$
v_A=\frac{\alpha(1+q/\delta)}{1+q},\qquad
v_D=\frac{\alpha(1-q/\delta)}{1-q},
$$

$$
v_B=\frac{4+\delta+(2-\delta)q/\delta}
           {4(1+tq/\delta)},\qquad
v_C=\frac{4+\delta-(2-\delta)q/\delta}
           {4(1-tq/\delta)}.
\tag{17}
$$

这些分母全是 (6) 的实际已付像及 $\delta,S$；没有反演未知 $q$ 线性式。

## 5. 第一原矩的完整四次必要式及普通误差

先不施加 $\zeta=-3$。由 (17) 精确得

$$
\rho_1=
\frac{\alpha(\delta-\zeta)}{1-\zeta}
+\frac{t[(4+\delta)\delta^2-(2-\delta)t\zeta]}
       {2(\delta^2-t^2\zeta)}
-\frac12.
\tag{18}
$$

令

$$
n_0=\frac{\delta^2(\delta^2-\delta+2)}2,\quad
n_1=\frac{\delta^4+4\delta^3-10\delta^2+2\delta-1}{4},
\quad n_2=2t^2,
$$

$$
N(\zeta)=n_0+n_1\zeta+n_2\zeta^2,\qquad
Q_\rho(\zeta)=4n_1+4n_2(\zeta-3).
$$

则 (18) 的完整清分母式为

$$
N(\zeta)=2(1-\zeta)(\delta^2-t^2\zeta)\rho_1.
$$

定义

$$
P_4(\delta)=\delta^4+14\delta^3-52\delta^2+42\delta-21.
\tag{19}
$$

逐项普通恒等式是

$$
P_4
=-8(1-\zeta)(\delta^2-t^2\zeta)\rho_1
 +(\zeta+3)Q_\rho(\zeta).
\tag{20}
$$

因 $\zeta+3=4Q/S^2$，(20) 给出完整原 $\rho_1,Q$ 的普通来源。在 $Q=0$ 商里等价于

$$
\rho_1=-\frac{P_4}{32D}.
\tag{21}
$$

特别地，$P_4$ 是首一四次；此处没有只检验其若干根。

## 6. 两个内部同点原交叉的偶部

式 (4)、(7) 给出

$$
F_A=(st)^2x^6
 \left(\frac{st\,\ell_A^3}{8}+\alpha^2m^3\right),
\quad
F_D=(st)^2z^6
 \left(\frac{st\,\ell_D^3}{8}+\alpha^2m^3\right),
$$

$$
F_B=(st)^2z^4
 \left(\frac{st\,z^2\ell_B^3}{8}+m^3k_B^2\right),
\quad
F_C=(st)^2x^4
 \left(\frac{st\,x^2\ell_C^3}{8}+m^3k_C^2\right).
\tag{22}
$$

另有完整普通因式

$$
\ell_A^3+S^3=\frac{\delta\Delta+3S}{2}Q,\qquad
\ell_D^3+S^3=\frac{3S-\delta\Delta}{2}Q.
\tag{23}
$$

定义

$$
J_B=S^3k_B^2+\alpha^2z^2\ell_B^3,\qquad
J_C=S^3k_C^2+\alpha^2x^2\ell_C^3.
$$

真正原源的全部乘子为

$$
J_B=
\frac{8\alpha^2F_B}{(st)^3z^4}
-\frac{8k_B^2F_A}{(st)^3x^6}
+k_B^2(\ell_A^3+S^3),
$$

$$
J_C=
\frac{8\alpha^2F_C}{(st)^3x^4}
-\frac{8k_C^2F_D}{(st)^3z^6}
+k_C^2(\ell_D^3+S^3).
\tag{24}
$$

所以 $J_B,J_C$ 在同一个 $Q=0$ 原分量内都为零。(24) 保留同一 $m$，没有把两个独立范数的零根拼合。

设

$$
A=4+\delta,\quad B=2-\delta,\qquad
\mathcal E_+=\frac{16J_B}{S^5},\quad
\mathcal E_-=\frac{16J_C}{S^5}.
$$

由 (17)，其原表达式为

$$
\mathcal E_\pm=
\left(A\pm\frac{Bq}{\delta}\right)^2
 +(1+\delta)^2
  \left(1\mp\frac q\delta\right)^2
  \left(1\pm\frac{tq}{\delta}\right)^3.
\tag{25}
$$

只相加、不除未知奇部，便可消去 $q$ 的奇次。定义

$$
Q_E(\zeta)=4B^2\delta^2+
4(1+\delta)^2
 \left[(3t^2-6t+1)\delta^2
       +(-2t^3+3t^2)(\zeta-3)\right].
$$

完整普通身份为

$$
E_6(\delta)=
2\delta^4(\mathcal E_++\mathcal E_-)
-(\zeta+3)Q_E(\zeta),
\tag{26}
$$

其中逐项展开所得六次为

$$
E_6(\delta)=
-\delta^6+13\delta^5+44\delta^4+42\delta^3
-69\delta^2+9\delta+18.
\tag{27}
$$

可直接检查 (26)：两式之和的一半为

$$
A^2+\frac{B^2\zeta}{\delta^2}
+(1+\delta)^2\left[
1+\frac{(3t^2-6t+1)\zeta}{\delta^2}
+\frac{(-2t^3+3t^2)\zeta^2}{\delta^4}\right],
$$

再用 $t=(1-\delta)/2$，在 $\zeta=-3$ 的值恰为 $E_6/(4\delta^4)$，差商恰为 (26) 的 $Q_E$。因此 (26) 已给回原 $F_A,F_B,F_C,F_D,Q$ 的完整普通标签。

## 7. 两个准确原必要式在 $\mathbb Q[\delta]$ 互素

普通长除法给

$$
E_6-(-\delta^2+27\delta-386)P_4=4G_3,
$$

$$
G_3=1723\delta^3-5324\delta^2+4197\delta-2022.
\tag{28}
$$

这里 $P_4$ 首一四次，$G_3$ 的三次头 $1723$ 在模 $5$ 后为 $3$，故两者实际次数均保持。

仅用纸面逐项乘法，在 $\mathbb F_5[\delta]$ 记

$$
h=\overline{P_4}
=\delta^4+4\delta^3+3\delta^2+2\delta+4,
$$

$$
g=2\overline{G_3}
=\delta^3+2\delta^2+4\delta+1.
$$

完整两步带余身份为

$$
h-(\delta+2)g=3\delta+2,
$$

$$
g-(\delta^2+3\delta+2)(\delta+4)=3,
\qquad \delta+4=2(3\delta+2).
\tag{29}
$$

所以 $h,g$ 互素。由于 $P_4$ 首一、两头均保持，若 $\mathbb Q[\delta]$ 中有非平凡公因子，其首一整系数形式模 $5$ 后仍是非平凡公因子，与 (29) 矛盾。因此

$$
(P_4,G_3)=\mathbb Q[\delta],\qquad
(P_4,E_6)=\mathbb Q[\delta].
\tag{30}
$$

这是保实际次数的特征零互素证明，不是把一个任意模空集提升为原物理空集。所有模 $5$ 身份均为本篇显示的手写多项式乘法，没有运行有限域算法或任何数学源码。

由 (20)、(24)、(26)、(28)，两个特征零互素式都具有当前同点原来源。因此整个 $Q=0$ 分量被原条件排除。这里不需要选 $q^2=-3$ 的一个嵌入，也不需要删去 $\delta$ 的任何未知因子。

## 8. CRT 合成、厚度与准确结论

(13) 排除 $\Delta=0$ 分量；(20)–(30) 排除 $Q=0$ 分量；(10) 已给 $(\Delta,Q)=1$ 及原 $\Delta Q=0$。由 CRT，两分量合成后整个 $b-c=0$ 路径原商为零，保留其所有非约化厚度。

所有新增分母都有原付款链：

- $x,z,t,s,\delta,\alpha,m,U_i$ 来自权与原端点三次值；
- $S=y$ 来自已闭 matching 整面；
- $P_i,N_i,\ell_i,k_B,k_C$ 来自同点 $\mathcal C_i,\mathcal H_i$；
- $D$ 只在 $Q=0$ 商内按 (16) 支付；
- 没有反演 $\Delta,Q$，也没有反演任何未知判别式或结果式。

于是，在整个当前原活动路径图中，$b-c$ 的零商为空，故 $b-c$ 为单位。这是完整代数商中的付款；没有宣称本文已经展开一条全局巨大常数乘子。其存在由已显示普通运输、$\mathbb Q[\delta]$ 的 Bézout 和精确 CRT 直接组成。

一般 $b\ne c$ 路径仍保留全部原四 mean、四 $\mathcal H_i$、四 $\mathcal C_i$、零节点三个幂矩与 $H(w)$，以及原物理十一 $H$、十六最高系数和五列条件。本文没有运行旧冻结目标或任何新数学程序。

