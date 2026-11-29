# R12 附录：真实共同全部幂分母的自适应构造与全部固定奇阶平方源排除

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。

**状态：完整的原来源构造及排除定理。** 本稿选取原 harmonic 收缩的同一无穷乘积，构造非零准亲和 $R\in\bigcap_{k\ge1}C^kC'$。它具有原强*单位及原 Banach 理想上的范数稠密乘子像；但对每个固定 $\operatorname{Re}\theta>0$ 和固定 $k\ge0$，方程
$$
Y^2=C^{2k+1}(RP_\theta)^2,\qquad Y\in C',
\tag{1}
$$
均无解。特别，这排除的是这些真实共同平坦分母的任何有界平方分子，不只某个近似根序列的列紧性。选择的无穷乘积在构造时固定，不能据此排除任意其它共同平坦分母。

依赖[原 harmonic 收缩及共同幂逼近](R12-appendix-accretive-sources-norm-approximated-by-common-power-quasiaffinities.md)、[同一头尾单位与复参数费用](R12-appendix-accretive-denominator-exact-tail-ranges-and-same-numerator-logarithmic-fees.md)、[固定奇阶头系数引理](R12-appendix-fixed-analytic-factors-of-accretive-denominators-and-all-odd-head-orders.md)、[实际范数理想](R12-appendix-actual-norm-ideal-full-multipliers-quasimultipliers-and-common-inverse-core.md)。本稿新增同一无穷来源的选择和全部尾费用；不重新登记这些依赖中的证明。

## 1. 固定原算子和合法的有限因子

固定原 Haar 尾 $C=A^{(m_0)}$，$\mathscr A=C'$。
为区分物理权与 harmonic 系数，记
$$
w_j=\alpha_{m_0+j},\quad
\eta_j=w_{j+1}/w_j,\quad
\beta_n=\|C^n\|=\prod_{h=1}^n w_{v_2(h)},\quad
b_j=(j+1)^{-1}.
$$
沿用完整原算子
$$
N_j=C^{2^j}/\beta_{2^j},\qquad
V_j=(I-N_j)(I+N_j)^{-1},
$$
$$
Z=I+\sum_{j\ge0}b_jV_j,\quad
L=Z^{-1},\quad P_\theta=Z^{-\theta}\quad(\operatorname{Re}\theta>0).
\tag{2}
$$
无穷行指已经付清的最大增生实现。$\operatorname{Re}Z\ge I$，有限柱是原核心。原范数理想为
$\mathcal B=\overline{L\mathscr A}^{\|\cdot\|}$。

对整数 $\nu\ge1$，置
$$
s_\nu=\sum_{j<\nu}b_j,\quad
g_\nu^2=\sum_{j<\nu}b_j^2,\quad
e_\nu=\sum_{j<\nu}b_j\eta_j,\quad
\kappa_\nu=\sqrt{s_\nu^2+4g_\nu^2}+2e_\nu,
$$
$$
F_\nu=\frac2{\kappa_\nu}\sum_{j<\nu}b_jN_j=C U_\nu.
\tag{3}
$$
前稿已完整保留 carry 并证明
$$
\|F_\nu\|\le1,\qquad
U_\nu\in\overline{\mathbb C[C]}^{\|\cdot\|}
\text{ 为有界单位},
$$
$$
F_\nu\to I\text{ 强*},\qquad
\|(F_\nu-I)L\|\to0,\qquad
\kappa_\nu\to\infty.
\tag{4}
$$
以下只选取 (3) 的实际因子，不更改它的数学定义或归一化。

固定有限头长度 $\ell<\nu$，仅删除该因子的低位项，定义
$$
F_\nu^{[\ell]}=\frac2{\kappa_\nu}
                    \sum_{\ell\le j<\nu}b_jN_j.
\tag{5}
$$
原 dyadic 张量身份使 (5) 准确为 $I_{<\ell}$ 张量一个尾算子，并仍与 $C$ 交换。其完整误差为
$$
\|F_\nu-F_\nu^{[\ell]}\|
\le d_{\nu,\ell}:=\frac{2s_\ell}{\kappa_\nu},
\qquad
\|F_\nu^{[\ell]}\|\le1+d_{\nu,\ell}.
\tag{6}
$$
后式不是收缩断言。对每个固定 $\ell$，$d_{\nu,\ell}\to0$；这正是后面逐步选择所需的可支付原输入。

## 2. 同源奇阶引理允许的有界误差

先记录前稿的直接扰动版本。固定 $k\ge0$，
$$
n=2k+1,\qquad r=2^{k+2}.
$$
取 $D=2^\ell>n$，设 $A\in\mathscr A$，$Q$ 为真实纯尾算子，并有
$$
A^2=C^n Q^2+C^n H,\qquad H\in\mathscr A.
\tag{7}
$$
令 $M=\|A\|$，
$$
\tau_\ell=w_\ell\sum_{j<\ell}\frac{2^{\ell-j-1}}{w_j}
\le2\eta_{\ell-1},
\quad
B_n=(n+1)w_{\lceil\log_2(n+1)\rceil-1}^{-n}.
$$
前稿给出仅依赖 $k$ 的有限整数多项式常数 $\mathfrak C_k$，使
$$
\boxed{
\|Q^r\|
\le\mathfrak C_k
 (1+M/\beta_n+\|Q\|)^{r-2}
 (B_n\tau_\ell M^2+\|H\|).
}
\tag{8}
$$

为核对新增误差项：前稿原系数中每个低阶回绕满足
$\|E_l\|\le B_n\tau_\ell M^2$。而 $C^nH$ 的真实第 $l$ 个尾系数，$0\le l\le n$，由原第一列估计为
$$
\|(C^nH)_l\|
\le\frac{\|C^nH\|}{\beta_l}
\le\frac{\beta_n}{\beta_l}\|H\|
\le\|H\|.
\tag{9}
$$
所以同一个整数奇阶恒等式直接给 (8)。这保留全部原有限头和同源误差，没有把尾闭包换成实际像。

本稿只逐次使用每个有限 $\mathfrak C_k$；不假设它们对移动 $k$ 一致有界。后面的选择将把每个实际常数一并支付。

## 3. 在选择之前固定全部参数预算

固定 $0<\varepsilon\le1$，以及满足 $x_1=\Omega$ 的单位向量可数集
$(x_a)_{a\ge1}$，其线性张成稠密，可取有限 Walsh 多项式。

逐步选择严格递增的宽度 $\nu_i$。在第 $i$ 步已经选好
$\nu_1,\ldots,\nu_i$ 后，记
$$
G_i=\prod_{j\le i}U_{\nu_j}.
\tag{10}
$$
它是真正的有界单位。定义紧参数集
$$
K_i=\{\theta:\operatorname{Re}\theta\ge1/i,\ |\theta|\le i\}.
$$
任意固定右半平面参数最终属于全部 $K_i$。

原头尾单位给
$$
P_\theta U_\ell^\theta=Q_{\theta,\ell}=Z_\ell^{-\theta},
\qquad Z_\ell=I+\sum_{j\ge\ell}b_jV_j.
\tag{11}
$$
这里 $U_\ell$ 是前稿实际固定单位，与 (3) 的 $U_\nu$ 是两种不同对象；上标 $\theta$ 只用于 (11) 的同一全纯芽。
为避免后续混淆，以下将 (11) 中的单位写为 $\mathcal U_\ell^\theta$。

由前稿明确界，存在仅依赖 $i$ 的有限 $a_i\ge1$、整数 $m_i$，使
$$
\sup_{\theta\in K_i}\|\mathcal U_\ell^\theta\|
\le a_i(1+\log\ell)^{m_i},
\qquad
c_i:=\max\!\left(1,\sup_{\theta\in K_i}
\frac{\Gamma(\operatorname{Re}\theta)}{|\Gamma(\theta)|}\right)<\infty,
$$
$$
\sup_{\theta\in K_i}\|Q_{\theta,\ell}\|\le c_i.
\tag{12}
$$
例如可按原式取 $m_i=i+1$，并对其 $D_{\theta/m_i}$ 在 $K_i$ 上取上确界。
置
$$
M_i(\ell)=\|G_i^{-1}\|a_i(1+\log\ell)^{m_i}.
$$

同时处理所有 $0\le k\le i$。对这些 $k$ 记
$$
n_{i,k}=2(i+k)+1,\qquad r_{i,k}=2^{i+k+2},\qquad
A_{i,k}(\ell)=1+M_i(\ell)/\beta_{n_{i,k}}+2c_i.
\tag{13}
$$
所有这些数量都由已经选定的有限前缀和原参数决定，与任何假设分子 $Y$ 无关。

选取一个实际头长度 $\ell_i>\nu_i$，使
$2^{\ell_i}>4i+1$，并且对全部 $0\le k\le i$，
$$
\mathfrak C_{i+k}B_{n_{i,k}}\tau_{\ell_i}
M_i(\ell_i)^2A_{i,k}(\ell_i)^{r_{i,k}-2}
\le\tfrac12 e^{-i r_{i,k}}.
\tag{14}
$$
这样的长度存在：对固定当步 $i$，除 $\tau_\ell$ 外只有固定次幂的
$1+\log\ell$；而
$\tau_\ell\le2\exp(-770\,16^{m_0+\ell-1})$。

还要求所有这些 $r=r_{i,k}$ 满足
$$
\sup_{\theta\in K_i}
\|(Q_{\theta,\ell_i}^{\,r}-I)\Omega\|\le2^{-i}.
\tag{15}
$$
这不是从 $Q_{\theta,\ell}\to I$ 直接推断移动幂。原 Gamma 向量界准确给
$$
\|(Q_{\theta,\ell}^{\,r}-I)\Omega\|
=
\|(Z_\ell^{-r\theta}-I)\Omega\|
\le
D_0\,\frac{\Gamma(r\operatorname{Re}\theta+1)}
                 {|\Gamma(r\theta)|}
       \|b_{\ge\ell}\|_2\,\|\Lambda\Omega\|.
\tag{16}
$$
$\|b_{\ge\ell}\|_2\le\ell^{-1/2}$、$\|\Lambda\Omega\|=1$。对当步有限个 $r$ 和紧集 $K_i$，(16) 的 Gamma 上确界有限，所以增大 $\ell_i$ 就能同时支付 (14)--(15)。

最后，选定一个正数 $\delta_i$，满足
$$
\delta_i\le\tfrac14,\qquad
2^{2i+2}\delta_i\le2^{-8i},
\tag{17}
$$
以及对每个 $0\le k\le i$，
$$
6\mathfrak C_{i+k}c_i^2\delta_i
 A_{i,k}(\ell_i)^{r_{i,k}-2}
\le\tfrac12e^{-i r_{i,k}}.
\tag{18}
$$
这是当步有限个正数的最小值；没有令它依赖未知 $Y$。

## 4. 实际宽度的递归选择及无穷积

选取第 $j$ 个宽度时，要求 $\nu_j$ 大于全部此前的宽度、切口，并且
$$
\|(F_{\nu_j}-I)L\|\le\varepsilon\,2^{-8j},
$$
$$
\max_{a\le j}
\bigl(\|(F_{\nu_j}-I)x_a\|
      +\|(F_{\nu_j}^*-I)x_a\|\bigr)
\le\varepsilon\,2^{-8j},
\tag{19}
$$
以及对所有已经固定的 $i<j$，
$$
d_{\nu_j,\ell_i}\le2^{-(j-i)}\delta_i.
\tag{20}
$$
(4)、(6) 保证这有限组条件可以同时满足。然后才按 §3 固定该步的
$\ell_j,\delta_j$。这给一个完整递归顺序；没有在最后更改早先选定的因子。

定义同一原无穷积及其尾：
$$
R=\mathrm{strong*}\!-\!\lim_{m\to\infty}\prod_{j\le m}F_{\nu_j},
\qquad
T_i=\mathrm{strong*}\!-\!\lim_{m\to\infty}\prod_{i<j\le m}F_{\nu_j}.
\tag{21}
$$
收缩性和 (19) 的同向量望远镜给这些极限存在，均为收缩，
$T_i\to I$ 强*，并有
$$
R=C^iG_iT_i\quad(i\ge1),\qquad
R\in\mathfrak F:=\bigcap_{i\ge1}C^i\mathscr A,
$$
$$
\|(I-R)L\|\le\varepsilon\sum_{j\ge1}2^{-8j}<\varepsilon.
\tag{22}
$$
每个 $F_\nu$ 保持函数正锥，故 $R$ 也保持函数正锥；这不是 Hilbert 正自伴断言。

对固定 $i$，使用 (5) 定义真正的纯尾积
$$
\widetilde T_i=
\mathrm{strong*}\!-\!\lim_{m\to\infty}
             \prod_{i<j\le m}F_{\nu_j}^{[\ell_i]}.
\tag{23}
$$
(19)--(20) 给同一稠密集上的可和误差，而其全部有限乘积范数不超过
$\prod_{j>i}(1+d_{\nu_j,\ell_i})\le e^{\delta_i}$。
因此 (23) 确实存在，且为 $I_{<\ell_i}$ 张量一个原尾算子。
有限乘积的范数望远镜再给
$$
\boxed{\|\widetilde T_i\|\le e^{\delta_i},\qquad
       \|T_i-\widetilde T_i\|\le e^{\delta_i}\delta_i\le2\delta_i.}
\tag{24}
$$
这里没有把删头因子当作收缩，也没有把强极限之差直接称为范数极限。

## 5. 同一个 $R$ 的原强单位及范数稠密来源

不能只由有限前缀推断无穷积准亲和。为实际支付这一点，另选宽度
$\mu_i$，使 $F_{\mu_i}^{\,i}$ 在前 $i$ 个测试向量上强*接近 $I$，误差至多 $2^{-i}$，并使
$$
\|(F_{\mu_i}^{\,i}-I)L\|\le2^{-i}.
$$
对每个固定 $i$，这由 (4) 及收缩望远镜得到。令
$$
W_i=G_i^{-1}U_{\mu_i}^{\,i}\in\mathscr A.
$$
(22) 准确给
$$
\boxed{RW_i=W_iR=T_iF_{\mu_i}^{\,i}.}
\tag{25}
$$
右边为收缩，并强*趋 $I$。所以 $R$ 单射且稠密像，特别 $R\ne0$。

原 R88 的有界强多项式逼近使所有 (25) 因子保持任意普通不变旗；固定 Hilbert 商代表上的压缩又保持这一强*单位。因此 $R$ 在所有原普通旗商、以及任意固定有限放大的普通旗商上都准亲和。

同时，由 (19)，
$$
\|(T_i-I)L\|\le\varepsilon\sum_{j>i}2^{-8j}.
$$
结合 (25)，得到 $\|(RW_i-I)L\|\to0$。统一收缩界和
$\mathcal B=\overline{L\mathscr A}$ 给
$$
RW_i b\to b\quad\hbox{于范数，对所有 }b\in\mathcal B.
$$
每个 $RW_i b$ 位于 $R\mathcal B$，故
$$
\boxed{\overline{R\mathcal B}^{\|\cdot\|}=\mathcal B.}
\tag{26}
$$
因此 $RP_\theta\in\mathcal B$，并且
$$
RP_\theta\in\mathfrak F\cap\Omega(\mathcal B),
\tag{27}
$$
因为已付 $P_\theta\mathcal B$ 范数稠密，(26) 将该稠密像继续运输。
这些分母也在全部上述普通旗上准亲和。(27) 是真实范数来源，不只 Hilbert 空间上的稠密像。

## 6. 移动纯尾幂的同一真空下界

固定 $\theta$、固定 $k$。当 $i$ 足够大时，$\theta\in K_i$ 且 $k\le i$。记
$$
r=r_{i,k},\qquad
Q_i=\widetilde T_i Q_{\theta,\ell_i}.
\tag{28}
$$
它是真正纯尾算子，$\|Q_i\|\le2c_i$。全部因子在原交换代数中，所以
$$
Q_i^r=\widetilde T_i^{\,r}Q_{\theta,\ell_i}^{\,r}.
\tag{29}
$$

(19) 对同一 $\Omega$ 的望远镜给
$$
\|(T_i-I)\Omega\|
\le\varepsilon\sum_{j>i}2^{-8j}
\le\frac{\varepsilon\,2^{-8i}}{255}.
$$
$T_i$ 为收缩，故
$$
\|(T_i^r-I)\Omega\|
\le r\frac{\varepsilon\,2^{-8i}}{255}\longrightarrow0,
\tag{30}
$$
其中使用了 $r\le2^{2i+2}$。另一方面 (17)、(24) 给
$$
\|\widetilde T_i^{\,r}-T_i^r\|
\le2r e^{r\delta_i}\delta_i\longrightarrow0,
\qquad
\|\widetilde T_i^{\,r}\|\le e^{r\delta_i}\longrightarrow1.
\tag{31}
$$
最后用已在选择时付清的 (15)，(29)--(31) 得
$$
\boxed{Q_i^{\,r_{i,k}}\Omega\longrightarrow\Omega.}
\tag{32}
$$
故其算子范数最终至少 $1/2$。这一结论同时支付移动次数、同一真空列和删头误差；没有用固定次幂的强收敛冒充它。

## 7. 任意同源有界分子均导致矛盾

假设 (1) 有某个真实有界解 $Y$。定义
$$
Y_i=Y G_i^{-1}\mathcal U_{\ell_i}^{\theta}.
$$
每个因子均已在原有界交换代数中定义，且
$$
\|Y_i\|\le\|Y\|M_i(\ell_i),
\qquad
Y_i^2=C^{n_{i,k}}T_i^2Q_{\theta,\ell_i}^{\,2}.
\tag{33}
$$
不对 $C^i$ 作无界除法。

以 (28) 的同一纯尾 $Q_i$ 写成
$$
Y_i^2=C^{n_{i,k}}Q_i^2+C^{n_{i,k}}H_i,
\qquad
H_i=(T_i^2-\widetilde T_i^{\,2})Q_{\theta,\ell_i}^{\,2}.
$$
由 (24)、$\|T_i\|\le1$、$\delta_i\le1/4$，
$$
\|H_i\|\le6c_i^2\delta_i.
\tag{34}
$$
将 (33)--(34) 代回完整原奇阶界 (8)，并记 $y=\|Y\|$。由于
$$
1+yM_i(\ell_i)/\beta_{n_{i,k}}+2c_i
\le(1+y)A_{i,k}(\ell_i),
$$
(14)、(18) 给
$$
\boxed{\|Q_i^{\,r_{i,k}}\|
\le(1+y)^{r_{i,k}}e^{-i r_{i,k}}
\longrightarrow0.}
\tag{35}
$$
固定未知 $y$ 的全部移动次幂费用在这里明确保留；构造中的
$e^{-ir}$ 而非仅 $2^{-i}$ 正是支付它的预算。

(35) 与 (32) 矛盾。因此 (1) 对每个固定 $k$、每个固定右半平面 $\theta$ 都无解。

## 8. 实际域、解析因子及准确范围

若 $f$ 为固定非零解析芽，写 $f(C)=C^ku(C)$，其中 $u(C)$ 是真实单位。将假设分子乘 $u(C)^{-1}$，第 7 节给
$$
Y^2=C(f(C)RP_\theta)^2
\quad\hbox{无有界 }Y\in\mathscr A.
\tag{36}
$$
因此任何原稠密闭稳定平方根 $S$ 的域，都不能包含
$\operatorname{Ran}(f(C)RP_\theta)$；完整域交换仍由有界强多项式作用于闭图支付。相应实际规范半值域模型也没有有界平方根，依据已付的完整外部来源定理。

若另有真实有界 $F,G\in\mathscr A$ 满足 $FG=f(C)\ne0$，同一个假设分子乘 $G$ 即返回 (36)。所以这里也涵盖已刊的实际解析右倍数因子，但没有把一般形式首阶当成这种因子。

$\varepsilon$ 可任意预设。对 $\varepsilon\downarrow0$ 分别构造 $R_\varepsilon$。由 (22)、$\|I-R_\varepsilon\|\le2$ 和 $L\mathscr A$ 在 $\mathcal B$ 中范数稠密，先得 $(I-R_\varepsilon)b\to0$ 对每个 $b\in\mathcal B$ 按范数成立。原 Gamma 积分使 $\theta\mapsto P_\theta\in\mathcal B$ 按算子范数连续；紧参数集的像是范数紧集，以有限网和同一范数上界即可得到
$$
\sup_{\theta\in K}\|(I-R_\varepsilon)P_\theta\|\to0
\quad\text{对每个 }K\Subset\{\operatorname{Re}\theta>0\}.
\tag{37}
$$
因此 (27) 中确有一列全部平方源被排除的共同幂准亲和分母，在原范数中逼近 $P_\theta$。这不是把平方根存在或不存在当成一般范数闭性质；每一项的排除都由上面的同源证明单独支付。

本稿只排这次按 (14)--(20) 选定的真实无穷积及其所列因子。其它重叠选择、其它共同平坦分母、任意未知闭根域，以及原普通 ISP，均没有由此解决。
