# R12 附录：正时间真实共同幂分母在旧范数理想之外的全部固定奇阶平方源排除

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。

**状态：完整的同来源构造和排除定理。** 固定原 Haar 尾 $C=A^{(m_0)}$ 及非负系数 $a\in\ell^2\setminus\ell^1$。本稿在已经付清的正时间共同幂范数逼近中，递归选定同一个 $R_\varepsilon$，使每个 $R_\varepsilon S_a(t)$（$t>0$）都属于真实共同全部幂理想、在全部原普通旗商上准亲和，并且不属于旧增生范数理想；但在原全空间上，对于每个固定整数 $k\ge0$，均不存在有界同源分子
$$
Y^2=C^{2k+1}\bigl(R_\varepsilon S_a(t)\bigr)^2,\qquad Y\in C'.
\tag{1}
$$
这里也允许 $t=0$，此时只声称平方源排除及共同幂性质。本稿不排除任意其它 $R$，不将原全空间的头系数论证搬到未知旗商，也不宣称原普通 ISP 完成。

依赖[真实正时间共同幂范数来源与严格理想分离](R12-appendix-positive-time-common-power-norm-sources-and-strict-accretive-ideal-separation.md)、[完整低阶平方系数的最优线性幂与原费用](R12-appendix-all-low-square-coefficients-optimal-linear-exponent-and-actual-tail-window.md)、[原正时间半群及第一生成元域](R150-appendix-positive-time-semigroup-first-domain-classification.md)、[旧自适应共同幂来源](R12-appendix-one-actual-common-flat-product-all-fixed-odd-square-sources-excluded.md)。旧最后一项的对象是 $RP_\theta$；本稿的 $R_\varepsilon S_a(t)$ 位于其旧范数理想之外，不能由该项的范围直接推出。

## 1. 固定原对象与有限因子

令 $\mathscr A=C'$，用 $w_j=\alpha_{m_0+j}$ 表示原物理权，并记
$$
\beta_n=\|C^n\|=\prod_{h=1}^n w_{v_2(h)},\qquad
\eta_j=w_{j+1}/w_j\le e^{-770\,16^{m_0+j}},
$$
$$
N_j=C^{2^j}/\beta_{2^j},\qquad
V_j=(I-N_j)(I+N_j)^{-1}.
\tag{2}
$$
全部 $N_j$ 都保留真实 carry，满足
$$
N_j=E_j+\eta_jE_j^*N_{j+1},\quad
N_j^2=\eta_jN_{j+1},\quad \|N_j\|=1.
$$
原最大增生实现及其半群、预解源为
$$
X_a=\overline{\sum_{j\ge0}a_jV_j},\qquad
S_a(t)=e^{-tX_a},\qquad L_a=(I+X_a)^{-1}.
\tag{3}
$$
有限柱是已付的共同核心，$S_a$ 是收缩 $C_0$ 半群。记
$$
\mathcal B_a=\overline{L_a\mathscr A}^{\|\cdot\|},\qquad
\mathfrak F=\bigcap_{r\ge1}C^r\mathscr A.
$$
令 $j_0=\min\{j:a_j>0\}$，$d=2^{j_0}$。对 $\nu>j_0$ 定义
$$
s_\nu=\sum_{j<\nu}a_j,\quad
g_\nu^2=\sum_{j<\nu}a_j^2,\quad
e_\nu=\sum_{j<\nu}a_j\eta_j,
$$
$$
\kappa_\nu=\sqrt{s_\nu^2+4g_\nu^2}+2e_\nu,\qquad
F_\nu=\frac2{\kappa_\nu}\sum_{j<\nu}a_jN_j=C^dU_\nu.
\tag{4}
$$
前稿已在原范数中证明
$$
\|F_\nu\|\le1,\quad F_\nu\to I\text{ 强*},\quad
\|(F_\nu-I)L_a\|\to0,
$$
$$
\sup_{t\in K}\|(F_\nu-I)S_a(t)\|\to0
\quad(K\Subset(0,\infty)).
\tag{5}
$$
$U_\nu$ 是原 $C$ 的有限多项式，常数项
$2a_{j_0}/(\kappa_\nu\beta_d)$ 非零，故为 $\mathscr A$ 内真正有界单位。

删除固定低头长度 $\ell<\nu$ 后，仍使用实际原幂：
$$
F_\nu^{[\ell]}=\frac2{\kappa_\nu}
                 \sum_{\ell\le j<\nu}a_jN_j.
$$
原 dyadic 张量恒等式使此算子准确为 $I_{<\ell}$ 张量一个尾算子，并有
$$
\|F_\nu-F_\nu^{[\ell]}\|
 \le d_{\nu,\ell}:=\frac{2s_\ell}{\kappa_\nu},
\qquad
\|F_\nu^{[\ell]}\|\le1+d_{\nu,\ell}.
\tag{6}
$$
删头后不宣称收缩；后续所有乘积均保留第二个界。

## 2. 同一个实际半群的精确头尾运输

对 $\ell\ge1$ 置
$$
H_\ell=\sum_{j<\ell}a_jV_j,\qquad
X_{a,\ge\ell}=\overline{\sum_{j\ge\ell}a_jV_j},\qquad
S_{a,\ge\ell}(t)=e^{-tX_{a,\ge\ell}}.
$$
$H_\ell\in\mathscr A$ 是有界增生算子。由
$(I+N_j)^{-1}=(I-N_j)(I-N_j^2)^{-1}$ 及 (2)，可取
$$
\|V_j\|\le4,\qquad \|H_\ell\|\le4s_\ell.
\tag{7}
$$
后两对象是真正的 $I_{<\ell}$ 张量尾实现，不是有限头截断。

下面付清强域关系。$X_a$ 与 $X_{a,\ge\ell}$ 的有限柱实现只相差有界 $H_\ell$；有界扰动不改变核心闭包的图收敛，因此
$$
D(X_a)=D(X_{a,\ge\ell}),\qquad
X_a=X_{a,\ge\ell}+H_\ell
\quad\text{于这个共同域}.
\tag{8}
$$
每个有限尾和都与 $H_\ell$ 交换。已付的有限和半群强极限于是给
$H_\ell S_{a,\ge\ell}(t)=S_{a,\ge\ell}(t)H_\ell$；等价地，可在 Laplace 预解式上取强极限。因而 $H_\ell$ 保持尾生成元的域并与它交换。乘积半群
$e^{-tH_\ell}S_{a,\ge\ell}(t)$ 的生成元正是 (8)，由生成元唯一性，
$$
S_a(t)=e^{-tH_\ell}S_{a,\ge\ell}(t).
$$
所以在整个 Hilbert 空间上有真实有界身份
$$
\boxed{S_a(t)e^{tH_\ell}=S_{a,\ge\ell}(t),\qquad
       \|e^{tH_\ell}\|\le e^{4t s_\ell}.}
\tag{9}
$$
这不是通过未经付费的无界逆像运输得到的式子。

记
$$
b_\ell=\|a_{\ge\ell}\|_2+
             12\sum_{j\ge\ell}a_j\eta_j\longrightarrow0.
$$
Cayley 预解式比较给
$\|V_j-(I-2E_j)\|\le12\eta_j$。
向量 $(I-2E_j)\Omega$ 两两正交，故在同一真实核心上
$$
\|X_{a,\ge\ell}\Omega\|\le b_\ell.
$$
收缩半群的域内积分和半群律精确给
$$
\boxed{
\|(S_{a,\ge\ell}(t)^r-I)\Omega\|
=\|(S_{a,\ge\ell}(rt)-I)\Omega\|
\le rt\,b_\ell
}\qquad(r\in\mathbb N,\ t\ge0).
\tag{10}
$$
这直接处理移动幂，未从固定次强收敛推断移动次收敛。

## 3. 原全低阶引理的扰动形式

引用已刊完整低阶关系。对整数 $h\ge0$，置
$$
n=2h+1,\qquad r=2h+4,\qquad
\mathfrak C_h=2[12(h+1)]^{h+2}.
$$
若 $D=2^\ell>n$、$A\in\mathscr A$、$Q$ 为真实纯尾算子，并且
$$
A^2=C^nQ^2+C^nE,\qquad E\in\mathscr A,
$$
则
$$
\|Q^r\|\le
\mathfrak C_h
\left(1+\frac{\|A\|}{\beta_n}+\|Q\|\right)^{r-2}
\left(B_n\tau_\ell\|A\|^2+\|E\|\right),
\tag{11}
$$
其中
$$
\tau_\ell=w_\ell\sum_{j<\ell}
                  \frac{2^{\ell-j-1}}{w_j}\le2\eta_{\ell-1},
\qquad
B_n=(n+1)w_{\lceil\log_2(n+1)\rceil-1}^{-n}.
$$
全部 $c_0,\ldots,c_{2h}$ 都参与该已刊恒等式，故这里用线性次数 $r=2h+4$，不再用早期仅偶系数的指数次数。

新增 $C^nE$ 的第 $l$ 个原头系数（$0\le l\le n$）范数不超过
$\beta_n\|E\|/\beta_l\le\|E\|$。因此同一完整有理系数恒等式直接给 (11) 的扰动项，不需要任何逆像或压缩逆。

## 4. 一个固定来源的完整递归

固定 $0<\varepsilon\le1$。取单位有限柱向量可数集 $(x_j)$，其线性张成稠密且 $x_1=\Omega$。依次选严格递增宽度 $\nu_i$；选完第 $i$ 个宽度后记
$$
G_i=\prod_{j\le i}U_{\nu_j}\in\mathscr A^\times.
$$
同时处理 $0\le k\le i$，置
$$
h_{i,k}=di+k,\qquad n_{i,k}=2(di+k)+1,\qquad
r_{i,k}=2(di+k)+4,\qquad r_i^*=\max_{k\le i}r_{i,k}.
\tag{12}
$$
这些次数不依赖任何假设分子。

当此前宽度、切口及误差预算均已固定时，选 $\nu_j$ 大于它们，并要求
$$
\|(F_{\nu_j}-I)L_a\|\le\varepsilon2^{-8j},
$$
$$
\sup_{t\in I_{\varepsilon,j}}
 \|(F_{\nu_j}-I)S_a(t)\|\le\varepsilon2^{-8j},
\quad
I_{\varepsilon,j}=
 [\min(\varepsilon,1/j),\,\max(\varepsilon^{-1},j)],
$$
$$
\max_{a\le j}
\bigl(\|(F_{\nu_j}-I)x_a\|
+\|(F_{\nu_j}^*-I)x_a\|\bigr)\le\varepsilon2^{-8j},
\tag{13}
$$
以及对全部此前 $i<j$，
$$
d_{\nu_j,\ell_i}\le2^{-(j-i)}\delta_i.
\tag{14}
$$
由 (5)--(6)，这是当步有限组可同时满足的条件。

然后才选择 $\ell_i>\nu_i$。令
$$
M_i(\ell)=\|G_i^{-1}\|e^{4i s_\ell},\qquad
A_{i,k}(\ell)=3+M_i(\ell)/\beta_{n_{i,k}}.
$$
要求 $2^{\ell_i}>\max_{k\le i}n_{i,k}$，并对全部 $k\le i$ 满足
$$
\mathfrak C_{h_{i,k}} B_{n_{i,k}}\tau_{\ell_i}
M_i(\ell_i)^2 A_{i,k}(\ell_i)^{r_{i,k}-2}
\le\tfrac12e^{-i r_{i,k}},
\tag{15}
$$
$$
i r_i^* b_{\ell_i}\le2^{-i}.
\tag{16}
$$
这样的 $\ell_i$ 确实存在。对固定当步 $i$，$G_i$ 及所有次数已固定，而
$s_\ell\le\|a\|_2\sqrt\ell$；故 (15) 中除 $\tau_\ell$ 外的对数至多为
$O_i(1+\sqrt\ell)$，被 $\tau_\ell\le2e^{-770\,16^{m_0+\ell-1}}$ 严格压住。(16) 只用已经付清的 $b_\ell\to0$。

最后选正数 $\delta_i$，使
$$
\delta_i\le\tfrac14,\qquad r_i^*\delta_i\le2^{-8i},
$$
$$
6\mathfrak C_{h_{i,k}}\delta_i
 A_{i,k}(\ell_i)^{r_{i,k}-2}
\le\tfrac12e^{-i r_{i,k}}
\quad(0\le k\le i).
\tag{17}
$$
再进入第 $i+1$ 步。全部选择只依赖原 $a,C,\varepsilon$ 和已选有限前缀；未知 $\|Y\|$ 没有进入构造。

## 5. 全部乘积、删头误差和真实准亲和性

定义同一原强*乘积及其尾：
$$
R_\varepsilon=\mathrm{strong*}\!-\!\lim_m\prod_{j\le m}F_{\nu_j},
\qquad
T_i=\mathrm{strong*}\!-\!\lim_m\prod_{i<j\le m}F_{\nu_j}.
\tag{18}
$$
(13) 的稠密测试及收缩望远镜给这些极限存在，都是收缩，$T_i\to I$ 强*，且
$$
R_\varepsilon=C^{di}G_iT_i,\qquad R_\varepsilon\in\mathfrak F.
\tag{19}
$$
同向量与同源范数望远镜还给
$$
\|(T_i-I)\Omega\|\le\frac{\varepsilon2^{-8i}}{255},
\qquad
\|(R_\varepsilon-I)L_a\|\le\varepsilon/255,
$$
$$
\sup_{\varepsilon\le t\le\varepsilon^{-1}}
 \|(R_\varepsilon-I)S_a(t)\|\le\varepsilon/255.
\tag{20}
$$
此外，对每个固定正时间紧集，有限前缀乘 $S_a(t)$ 在算子范数中、局部一致地趋于 $R_\varepsilon S_a(t)$；这是 (13) 的后段条件，未将强极限直接称为范数极限。

对固定 $i$，实际删头积
$$
\widetilde T_i=\mathrm{strong*}\!-\!\lim_m
                         \prod_{i<j\le m}F_{\nu_j}^{[\ell_i]}
\tag{21}
$$
也存在。其有限乘积范数不超过
$\prod_{j>i}(1+d_{\nu_j,\ell_i})\le e^{\delta_i}$；
结合原稠密测试的可和误差得到强*收敛。范数望远镜严格给
$$
\boxed{\|\widetilde T_i\|\le e^{\delta_i},\qquad
       \|T_i-\widetilde T_i\|\le e^{\delta_i}\delta_i\le2\delta_i.}
\tag{22}
$$
$\widetilde T_i$ 是真实 $I_{<\ell_i}$ 张量尾算子，并属于原交换代数。

为支付非零、单射和稠密像，另取宽度 $\mu_i$，使 $F_{\mu_i}^i$ 在前 $i$ 个测试向量上强*趋 $I$，且
$\|(F_{\mu_i}^i-I)L_a\|\le2^{-i}$。置
$$
W_i=G_i^{-1}U_{\mu_i}^{\,i}.
$$
注意 (4) 的共同次数是 $d$，所以 (19) 精确给
$$
\boxed{R_\varepsilon W_i=W_iR_\varepsilon
       =T_iF_{\mu_i}^{\,i}\longrightarrow I\text{ 强*},\qquad
       \|R_\varepsilon W_i\|\le1.}
\tag{23}
$$
因此 $R_\varepsilon$ 准亲和。全部因子在原有界强多项式闭包中，故 (23) 保持任意原普通不变旗；固定 Hilbert 旗商代表上的压缩保持乘积及强*收敛，任意固定有限放大同理。这给完整的旗商准亲和性。

$S_a(t)$ 的原尾强*单位已付，故 $R_\varepsilon S_a(t)$ 在同样的全部旗商上准亲和。由 (13)、(23) 亦有
$R_\varepsilon\mathcal B_a$ 范数稠密于 $\mathcal B_a$，但没有据此把
$R_\varepsilon S_a(t)$ 放入 $\mathcal B_a$。

## 6. 移动纯尾幂的原下界

固定 $t\ge0$、$k\ge0$。当 $i$ 足够大时，$t\le i$、$k\le i$。令
$$
Q_i=\widetilde T_i S_{a,\ge\ell_i}(t),\qquad r=r_{i,k}.
\tag{24}
$$
它是真正纯尾，$\|Q_i\|\le e^{\delta_i}<2$，全部因子同属 $\mathscr A$，所以
$$
Q_i^r=\widetilde T_i^{\,r}S_{a,\ge\ell_i}(rt).
$$
原收缩尾与 (20) 给
$$
\|(T_i^r-I)\Omega\|
 \le r\varepsilon2^{-8i}/255\longrightarrow0,
$$
因为 $r\le r_i^*=O_d(i)$。而 (17)、(22) 给
$$
\|\widetilde T_i^{\,r}-T_i^r\|
 \le2r\delta_i e^{r\delta_i}\to0,\qquad
\|\widetilde T_i^{\,r}\|\le e^{r\delta_i}\to1.
$$
最后 (10)、(16) 给
$\|(S_{a,\ge\ell_i}(rt)-I)\Omega\|\le2^{-i}$。因此
$$
\boxed{Q_i^{\,r_{i,k}}\Omega\longrightarrow\Omega,\qquad
       \|Q_i^{\,r_{i,k}}\|\ge\tfrac12\text{ 最终成立}.}
\tag{25}
$$

## 7. 同分子平方方程的矛盾

假设 (1) 有真实有界分子 $Y$，记 $y=\|Y\|$。只乘已经定义的有界单位：
$$
Y_i=Y G_i^{-1}e^{tH_{\ell_i}}.
$$
由 (9)、(19)，精确得到
$$
\|Y_i\|\le yM_i(\ell_i),\qquad
Y_i^2=C^{n_{i,k}}T_i^2S_{a,\ge\ell_i}(t)^2.
\tag{26}
$$
令
$$
E_i=(T_i^2-\widetilde T_i^{\,2})S_{a,\ge\ell_i}(t)^2.
$$
(22) 及收缩性给 $\|E_i\|\le6\delta_i$，于是
$$
Y_i^2=C^{n_{i,k}}Q_i^2+C^{n_{i,k}}E_i.
$$
将同一原来源代回 (11)，并用
$$
1+yM_i(\ell_i)/\beta_{n_{i,k}}+\|Q_i\|
\le(1+y)A_{i,k}(\ell_i),
$$
(15)、(17) 准确给
$$
\boxed{\|Q_i^{\,r_{i,k}}\|
 \le(1+y)^{r_{i,k}}e^{-i r_{i,k}}\longrightarrow0.}
\tag{27}
$$
未知固定 $y$ 的全部移动次幂在这里保留。它与 (25) 矛盾，证明 (1) 对该同一 $R_\varepsilon$、全部固定 $t\ge0,k\ge0$ 均无解。

## 8. 这些实际分母确实在旧范数理想之外

这里只加强前稿的直接距离推论，以明确第 7 节处理的新来源。前稿已付
$$
\lim_{h\to0,\ h\ne0}
 \|S_a(t+h)-S_a(t)\|=2\|S_a(t)\|.
\tag{28}
$$
其原有限头与纯尾高频测试同样给：对任意固定
$K\in\mathrm{UHF}$，$t>0$，
$$
t\mapsto\|KS_a(t)\|\text{ 连续},\qquad
\lim_{h\to0,\ h\ne0}
 \|KS_a(t+h)-KS_a(t)\|=2\|KS_a(t)\|.
\tag{29}
$$
为说明这里没有漏掉移动测试：先在范数中用有限头 $K_M$ 逼近 $K$；前稿完整 carry 预算将 $S_a(u)$ 逼近
$A_M(u)\otimes B_M(u)$，其中 $\|B_M(u)\|\to1$ 局部一致。原高频尾向量取 $\omega=\pi/h$，左乘同一个 $K_M$ 后，下界成为
$2\|K_MA_M(t)\|$；固定 $M$ 先令 $h\to0$，再令 $M\to\infty$。上界由标量范数连续和三角不等式得到。这正是前稿的同源测试，未把相似变换当作酉。

每个有限前缀
$R_{\varepsilon,i}=\prod_{j\le i}F_{\nu_j}$
属于 $\overline{\mathbb C[C]}^{\|\cdot\|}\subset\mathrm{UHF}$，并且
$R_{\varepsilon,i}S_a(u)\to R_\varepsilon S_a(u)$ 在正时间紧集上范数一致。故 (29) 继续给
$$
\lim_{h\to0,\ h\ne0}
\|R_\varepsilon S_a(t+h)-R_\varepsilon S_a(t)\|
=2\|R_\varepsilon S_a(t)\|.
\tag{30}
$$
前稿已证明
$\mathcal B_a=\{B\in\mathscr A:
\|(S_a(h)-I)B\|\to0,\ h\downarrow0\}$。
对 $P=R_\varepsilon S_a(t)$ 和任意 $B\in\mathcal B_a$，利用真实交换性，
$$
2\|P-B\|\ge
\|(S_a(h)-I)P\|-\|(S_a(h)-I)B\|
\longrightarrow2\|P\|.
$$
取 $B=0$ 得
$$
\boxed{
\operatorname{dist}(R_\varepsilon S_a(t),\mathcal B_a)
=\|R_\varepsilon S_a(t)\|>0\qquad(t>0).
}
\tag{31}
$$
正性来自已付准亲和性。于是第 7 节排除的确是
$\mathfrak F\setminus\mathcal B_a$ 内的实际新分母，而不是旧
$\mathcal B_a$ 内来源的改名。

## 9. 真实闭域后果与未覆盖范围

任意固定非零解析芽写作 $f(C)=C^ku(C)$，其中 $u(C)$ 为原有界单位。假设
$Y^2=C(f(C)R_\varepsilon S_a(t))^2$ 时，将 $Y$ 乘 $u(C)^{-1}$ 即返回 (1)。
若真实有界 $F,G\in\mathscr A$ 满足 $FG=f(C)\ne0$，将假设分子乘 $G$ 也返回同一已付结论。

因此，原全空间上的任何稠密闭稳定平方根 $T$，其域都不能包含
$\operatorname{Ran}(f(C)R_\varepsilon S_a(t))$。这里稳定根的含义仍是
$D(T^2)=D(T)$ 及 $T^2=C|_{D(T)}$：原有界强多项式闭包保持闭图，故
$TP$ 对上述有界 $P$ 由闭图定理成为 $\mathscr A$ 内有界算子，且
$(TP)^2=CP^2$，与第 7 节矛盾。相应已刊的规范半值域外部模型也没有有界平方根，但不据此排除未知旗商的其它根域。

当 $\varepsilon\downarrow0$，(20) 仍给
$R_\varepsilon S_a(t)\to S_a(t)$ 在每个正时间紧集上一致范数收敛。
每一项的根排除由第 7 节逐项支付；未把不存在平方根当作一般范数闭性质。

本稿仅处理按 (13)--(17) 递归选定的 $R_\varepsilon$ 及列明因子。一般共同平坦分母、其它重叠乘积、不同实际平方分子来源和原普通不变格，仍未由此解决。
