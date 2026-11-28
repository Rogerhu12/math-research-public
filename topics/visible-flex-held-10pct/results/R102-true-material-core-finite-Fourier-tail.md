# R102：真实材料核心的有限 Fourier 尾：完整有限输入、显式常数及实际有理计算

**可信度：已证明的条件估计；两份真实有限输入已执行精确有理计算。** 本文把 [R100](../results/R100-symmetric-beta-window-same-held-budget.md) 的平滑阶结论补成可计算的有限截止频率界。输入是同一真实支持函数的**全部**有限系数，而不是只保主模。所有上界由有理运算、有限正系数多项式和 Bernstein 凸包得到；没有把采样曲线当连续界。实际主输入仍是原 degree 9、$r=4$ 窗。$r=6,8$ 只作为独立的真积分核心比较，改变它们会改变补偿常数和核心，不是当前场的同 $g$ 精化。

本条不重证 R91/R94 的周期预算或 R100 的窗构造。新增责任是完整材料导数常数、所有分片跳跃的总变差、正确三重频率类的有限尾和一个将来接真实采样误差的显式合同。它不宣称目前宽界已支付前缀度量、有限 GL 位置误差或当前计算角的 Gram bin。

## 1. 完整有限支持输入与真实积分定义

取完整的有限实系数 $a_1,\ldots,a_m$，定义支持函数、曲率半径和材料弧长：

$$
h(\phi)=1+\sum_{j=1}^m a_j\cos(3j\phi),\qquad
\rho(\phi)=h+h_{\phi\phi}
 =1-\sum_{j=1}^m(9j^2-1)a_j\cos(3j\phi),
$$

$$
u(\phi)=\phi-\sum_{j=1}^m
 \frac{(9j^2-1)a_j}{3j}\sin(3j\phi),
\qquad \frac{du}{d\phi}=\rho.
\tag{1}
$$

设

$$
A=\sum_{j=1}^m(9j^2-1)|a_j|\le\frac89,
\qquad \rho_*=1-A>0,
\qquad b_\ell=\sum_{j=1}^m(9j^2-1)|a_j|(3j)^\ell.
\tag{2}
$$

于是 $\rho\in[1-A,1+A]$，$u$ 是全局递增坐标，且
$\|\partial_\phi^\ell\rho\|_\infty\le b_\ell$。真基础材料曲率为

$$
\kappa_0(u)=\frac1{\rho(\phi(u))},\qquad
\partial_u=\rho^{-1}\partial_\phi.
\tag{3}
$$

设 $T=2\pi/3$，$L=T/2$。由 (1)，$u(\phi+T)=u(\phi)+T$，故 $\kappa_0$ 以 $T$ 为周期，且每周期准确转角为 $T$。全文采用严格有理夹逼

$$
\pi_-:=333/106<\pi<22/7=: \pi_+,
\qquad T_-:=2\pi_-/3=111/53.
\tag{4}
$$

实际运行中的 $S$、$b$、$\lambda$ 和支持系数都按各自 binary64 值的精确有理数解释；没有把字面 `.675`、`.3`、`.128`、`.256` 偷换为十进制有理数。$k=1/2$ 是准确值。周期仍是数学上的 $2\pi/3$，不是某个有限积分节点表的长度。R94 已支付该区分所需的窗口空间预算。

R100 的对称窗为

$$
w_r(t)=C_r\int_0^t z^r(1-z)^r\,dz,
\qquad C_r=(2r+1)\binom{2r}{r}.
\tag{5}
$$

在一周期内令 $W_r=0$ 于 $|u-L|\le S$，令
$W_r=w_r((|u-L|-S)/b)$ 于 $S<|u-L|<S+b$，其余处为 $1$，然后按 $T$ 周期延拓。假设 $S+b<T_-/2$。由对称性，

$$
J:=\int_0^T(1-W_r)\,du=2S+b,
\qquad D:=\int_0^TW_r\,du=T-J>0.
\tag{6}
$$

这里的补偿常数和曲率是**真实积分定义**：

$$
\beta_r=\frac{\int_0^T(1-W_r)(\kappa_0-k)\,du}{D},
$$

$$
\kappa_\lambda=(1-\lambda)\kappa_0
 +\lambda\{k(1-W_r)+(\kappa_0+\beta_r)W_r\},
\qquad 0\le\lambda\le1.
\tag{7}
$$

对给定 $r$，$\beta_r$ 是一个与 $u$ 无关的常数；换 $r$ 时不沿用旧 $\beta$。每周期 $\int\kappa_\lambda=T$。设 $\Phi'=\kappa_\lambda$，从 $\Gamma'=i e^{i\Phi}$ 的真积分定义核心位置，并选三重旋转中心为原点。于是

$$
|\Gamma'|=1,\quad
\Gamma(u+T)=e^{iT}\Gamma(u),\quad
\Gamma(u+2\pi)=\Gamma(u).
\tag{8}
$$

最后一个等式也可直接由三段切向量积分和 $1+e^{iT}+e^{2iT}=0$ 得到。有限 GL 位置和独立返回的 `Ft/Ftt` 并不因名称相同就自动成为这个位置函数的一致导数；这种有限表达误差仍须另付。

## 2. 不遗漏反函数链式项的曲率导数递推

令 $v=\rho_*^{-1}$。以形式变量 $v,b_1,b_2,\ldots$ 定义正系数多项式

$$
P_0=v,\qquad
P_{j+1}=\mathcal D_+P_j,
\qquad
\mathcal D_+=b_1v^3\partial_v
 +v\sum_{\ell\ge1}b_{\ell+1}\partial_{b_\ell}.
\tag{9}
$$

只需计算到有限阶 $r+2$，所以 (9) 是有限多项式算法。设

$$
K_j=P_j(\rho_*^{-1},b_1,\ldots,b_j).
\tag{10}
$$

则 $\|\partial_u^j\kappa_0\|_\infty\le K_j$。理由不是对一个上界求导，而是先在实际变量 $v_0=1/\rho$、$x_\ell=\partial_\phi^\ell\rho$ 中使用准确恒等式

$$
\partial_u v_0=-x_1v_0^3,\qquad
\partial_u x_\ell=v_0x_{\ell+1},
$$

得到有符号微分多项式，再逐单项取绝对值。每一步的绝对系数被正导子 (9) 控制，由 $|v_0|\le v$、$|x_\ell|\le b_\ell$ 归纳即可。前三阶明确为

$$
K_1=b_1v^3,\quad
K_2=b_2v^4+3b_1^2v^5,\quad
K_3=b_3v^5+10b_1b_2v^6+15b_1^3v^7.
\tag{11}
$$

脚本独立核对这四个低阶正多项式身份，尤其保留材料弧长反函数产生的 $3,10,15$ 项。所有 $a_j$ 都参与 (2)，没有按“高模很小”删去一个系数。

## 3. 真补偿常数、窗导数与三类片的完整常数

由 $A\le8/9$，$\kappa_0\ge1/(1+A)\ge9/17>k$，故 $\beta_r\ge0$。沿用 R91/R94 的转角恒等式及 $0\le1-W_r\le1$，有

$$
\beta_r\le B_\beta:={\min}\left\{
 \frac{T_--kJ}{T_--J},\quad
 \frac{(K_0-k)J}{T_--J}\right\}.
\tag{12}
$$

第一项使用 $\int(1-W_r)\kappa_0\le T$，并且
$\partial_T[(T-kJ)/(T-J)]=J(k-1)/(T-J)^2<0$；第二项直接使用 $\kappa_0\le K_0$。定义 $G_*=K_0-k+B_\beta$。

对单位多项式 $w_r$ 的第 $j$ 阶导数，用其准确 Bernstein 系数在有限二分片上的凸包给
$\|w_r^{(j)}\|_\infty\le\omega_j$，从而

$$
\|\partial_u^j W_r\|_\infty\le W_j:=\omega_j/b^j
\tag{13}
$$

于任一开过渡片成立。实际脚本用完整多项式的 Bernstein 导数规则和每阶四层二分；没有用节点样本替换区间凸包，二分深度只影响上界松紧。

把全周期划成受保护片 P、常值窗片 C、过渡片 T。对 $0\le j\le r+2$ 采用以下非负常数：

$$
\begin{aligned}
K^P_0&=(1-\lambda)K_0+\lambda k,&
K^P_j&=(1-\lambda)K_j &&(j\ge1),\\
K^C_0&=K_0+\lambda B_\beta,&
K^C_j&=K_j &&(j\ge1),\\
K^T_0&=K_0+\lambda B_\beta,&
K^T_j&=K_j+\lambda\left[
 \sum_{\ell=1}^{j-1}\binom j\ell W_\ell K_{j-\ell}
 +W_jG_*\right] &&(j\ge1).
\end{aligned}
\tag{14}
$$

式 (14) 保留 (7) 的全部 Leibniz 项。最高阶 $\kappa_0^{(j)}$ 的系数是 $1-\lambda+\lambda W_r\in[0,1]$，所以只付一次 $K_j$；最后一个窗导数乘 $\kappa_0-k+\beta_r$，其余项如实按组合数相加。$\beta_r$ 对材料坐标求导为零，并不是将它在不同核心之间冻结。

在完整 $2\pi$ 周期，三类片的总长度为

$$
L_P=6S,\qquad L_T=6b,\qquad
L_C=2\pi-6(S+b)<L_C^+:=2\pi_+-6(S+b).
\tag{15}
$$

过渡片共六条，每条两个端点，共十二个。周期扇区接缝落在 $W=1$ 的常值邻域，不引入额外跳跃。

## 4. 真实有限正则性与全部跳跃

窗在各过渡端点的第 $1,\ldots,r$ 阶导数为零，而第 $r+1$ 阶的一侧值绝对量为 $C_rr!$。因此 $\kappa_\lambda\in C^r$，$\kappa_\lambda^{(r+1)}$ 在有限片上光滑、在端点可跳。每个端点的第 $r+1$ 阶曲率跳跃准确来自最高窗导数：

$$
|[\kappa_\lambda^{(r+1)}]|
=\frac{\lambda C_rr!}{b^{r+1}}
  |\kappa_0(u_*)-k+\beta_r|
\le\frac{\lambda C_rr!G_*}{b^{r+1}}.
\tag{16}
$$

令

$$
J_*:=12\lambda C_rr!G_*/b^{r+1},
$$

$$
V_\kappa:=L_PK^P_{r+2}+L_TK^T_{r+2}
             +L_C^+K^C_{r+2}+J_*.
\tag{17}
$$

逐片积分连续导数并加全部端点跳跃，得到
$\operatorname{TV}_{\mathbb S^1}(\kappa_\lambda^{(r+1)})\le V_\kappa$。

还须对位置付常数，不能直接把曲率尾当位置尾。对一组非负曲率导数常数 $K_0,\ldots,K_{r+2}$，定义完整正 Bell 递推

$$
C_0=1,\qquad
C_{n+1}=\sum_{j=0}^{n}\binom nj K_j C_{n-j}.
\tag{18}
$$

由 $T_\Gamma:=\Gamma'$、$T_\Gamma'=i\kappa_\lambda T_\Gamma$ 和 $|T_\Gamma|=1$，Leibniz 公式归纳给
$|T_\Gamma^{(n)}|\le C_n$。因而在每类开片上
$|\Gamma^{(r+4)}|\le C_{r+3}(K^{\rm piece})$。

曲率到第 $r$ 阶连续意味着 $\Gamma\in C^{r+2}$。$\Gamma^{(r+3)}$ 的唯一可能跳跃来自项
$iT_\Gamma\kappa_\lambda^{(r+1)}$，其余项只用连续的较低导数，所以

$$
|[\Gamma^{(r+3)}]|=|[\kappa_\lambda^{(r+1)}]|.
$$

因此

$$
V_\Gamma:=L_PC_{r+3}(K^P)+L_TC_{r+3}(K^T)
              +L_C^+C_{r+3}(K^C)+J_*
\tag{19}
$$

满足 $\operatorname{TV}_{\mathbb S^1}(\Gamma^{(r+3)})\le V_\Gamma$。这里复数模就是平面向量的欧氏范数，没有将两个坐标的最大值当成欧氏范数。

## 5. Fourier 系数与有限截止尾

统一以物理材料弧长 $u\in[0,2\pi]$ 定义

$$
\widehat f_n=(2\pi)^{-1}\int_0^{2\pi}f(u)e^{-inu}\,du.
$$

对具有上述有限片正则性的周期函数，普通分部积分到连续阶，再对有界变差导数作测度意义分部积分；其总变差已包括端点原子，故对 $n\ne0$ 有

$$
|\widehat\kappa_n|\le\frac{V_\kappa}{2\pi|n|^{r+2}},
\qquad
|\widehat\Gamma_n|\le\frac{V_\Gamma}{2\pi|n|^{r+4}}.
\tag{20}
$$

频率计数不能混淆。$\kappa(u+T)=\kappa(u)$ 仅允许 $n\in3\mathbb Z$；而 (8) 仅允许复位置 $n\equiv1\pmod3$。因此曲率每个正的 $3j$ 付两个符号；位置的绝对频率为正整数中余数 $1,2$ 两类，各付一次，不能再乘两倍，也不能只保正的 $1\bmod3$ 类。

给定有限整数截止 $K\ge1$、幂 $p>1$ 和余数 $\ell\in\{0,1,2\}$，令 $a_\ell$ 为严格大于 $K$ 且余数为 $\ell$ 的最小正整数。单调积分估计给

$$
\sum_{\substack{n>K\\n\equiv\ell\ (3)}}n^{-p}
\le R_p(K;\ell):=a_\ell^{-p}
       +\frac{a_\ell^{1-p}}{3(p-1)}.
\tag{21}
$$

证明是把首项单独取出，其余算术级数用
$\int_0^\infty(a_\ell+3t)^{-p}dt$ 控制。结合 (20)，对 $s=0,1,2$ 得到实际可计算的统一尾：

$$
\left\|\partial_u^s\sum_{|n|>K}\widehat\kappa_n e^{inu}\right\|_\infty
\le\frac{V_\kappa}{\pi_-}R_{r+2-s}(K;0),
\tag{22}
$$

$$
\left\|\partial_u^s\sum_{|n|>K}\widehat\Gamma_n e^{inu}\right\|_\infty
\le\frac{V_\Gamma}{2\pi_-}
 \{R_{r+4-s}(K;1)+R_{r+4-s}(K;2)\}.
\tag{23}
$$

所有右端由有限真实系数和有理标量构成。$K$ 是**物理材料角的绝对 Fourier 频率**，不是原求解器的状态组数 $M$，也不是计算角 $\psi$ 上某个 Gram 标量的 bin。式 (22)/(23) 的幂尾控制所有未保留频率，没有以有限几项之和代替无穷尾。

## 6. 接实际采样时必须再支付的显式量

为使上述解析常数能进入一个真正可执行的离散证书，以下给出一个独立条件桥。设 $f$ 是 $\kappa$ 或复平面 $\Gamma$，已证 $|\widehat f_n|\le A_f|n|^{-p}$。在均匀材料节点 $u_j=2\pi j/N$ 上有真实点值误差不超过 $\epsilon_{\rm point}$；计算 DFT 每个保留系数的舍入误差另有已证界 $\epsilon_{\rm FFT}$。令 $N\ge2K+1$，取这些系数定义一个**一致的**次数 $K$ 三角多项式 $\widetilde f_K$，其导数由同一组系数求导。

准确均匀 DFT 的 alias 公式和
$|n+\ell N|\ge|\ell|(N-K)$、$\sum_{\ell\ge1}\ell^{-p}\le p/(p-1)$ 给每个 $|n|\le K$ 的 alias 上界

$$
\epsilon_{\rm alias}\le
 \frac{2A_fp}{(p-1)(N-K)^p}.
\tag{24}
$$

于是

$$
\|\partial_u^s(f-\widetilde f_K)\|_\infty
\le \operatorname{Tail}_s(K)
 +W_s(K)(\epsilon_{\rm point}+\epsilon_{\rm FFT}
                    +\epsilon_{\rm alias}),\quad s=0,1,2,
\tag{25}
$$

其中

$$
W_0=2K+1,\qquad W_1=K(K+1),\qquad
W_2=K(K+1)(2K+1)/3.
$$

这是对实际点值、alias、舍入和全尾分别计费的合同，不是本次已执行的 DFT 证书。本次脚本没有采样真实曲线，也未核有限 GL 位置误差，因此没有把 $\epsilon_{\rm point}$ 设为零。若使用原独立返回的 `Ft/Ftt`，还须付其与 $\widetilde f_K$ 一致导数的差；(25) 本身不准许替换。进一步组成 $u=\theta(s,\psi)$ 时，须按 [R97](../results/R97-complete-prefix-c2-in-common-physical-material-angle.md) 支付相位反演、导数与完整 lift 传递，随后才涉及前缀残差或度量。

## 7. 实际源码与两次精确有理返回

核心定义直接绑定原 `resume_transfer/material_flattened_support_core.py`，SHA `1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20`；单位窗多项式复用 R100 的 `analytic/symmetric_beta_window_exact_certificate.py`，SHA `e6311287b0ef82a6266e4be0fc827fed992bd11b1ccf7dbc10b92cecac4f8d08`。新增两入口为：

- `analytic/true_material_core_finite_fourier_tail.py`，SHA `cfcff38a76df3bd6dc01c3ed0d2c39d195a06cfc7f608c647d3937644619ac2d`。先执行原 `accepted_original` 全来源门，随后只消费完整核心系数与实际标量。
- `analytic/returned_core_finite_fourier_tail.py`，SHA `50bc22df04b166a85173d6dd3a02eeff10c856fa4031f0f0e0fc16a826338109`。这是独立的“完整 BVP/RMS/BC 真返回但 metric 未过”读取合同；不调用或放宽原 accepted 门，不重新标签输入，不修改来源 run。它明确核原源码/输入、完整 raw/physical、参数与加性 $\delta$，随后调用第一入口的同一个已冻结有理函数。

两次实际工具调用均 exit 0，无 J、BVP、native、角采样或新场接受：

| 真实来源 | 实际运行 | 来源状态 | 本次范围 |
|---|---|---|---|
| $\lambda=.128/M24$，run SHA `683d916f31de1406defc42fd7630efdc127aaf093e529ed7ab8b2030c1ec7d9c` | `7f69ff`；0.203526 s；35548 KiB | 原全部有限门已接受，并在入口重核 | 原全部 24 支持系数的真核心尾 |
| $\lambda=.256/M32$，run SHA `e0d745d22d9079014073a58ebdab8d6aef2b4a192efe20c5cd64e14076a08ea9` | `6181ff`；0.237086 s；37940 KiB | RMS `1.9939392853265362e-7`、physical BC `7.009221141426285e-17` 过；metric `1.285293759938772e-6` 未过 | 原全部 32 支持系数的真核心尾；不晋级 |

第二份完整输入的准确 $A$ 为

$$
A=\frac{280741749365344642225471}{604462909807314587353088}
\approx0.4644482644184687<8/9.
\tag{26}
$$

它的 $\lambda$ 是准确的 `1152921504606847/4503599627370496`。两份来源都保持实际 $r=4$，并以同一组系数另列 $r=6,8$ 假设核心。完整可再生有理系数、导数常数和所有尾表只保留在 scratch 报告；Git 记录源码、参数、真实调用、哈希与少量标量摘要，不保存这些数组。

实际完整报告分别为：

- `held10-analytic-work/true-material-core-finite-fourier-tail-20261128-a/report.json`，SHA `7db6e114eadcb833bbb892d1c4b00756033dbd189118ba8ca1d40ead7ddd99fb`。
- `held10-analytic-work/returned-lambda256-true-core-finite-fourier-tail-20261128-a/report.json`，SHA `fe12e619648ca5abdbdb1450bada7fe690707dd4e0ece981666f6f00ccd624cb`。

## 8. 当前宽度及对真实 $3M$ 问题的适用边界

本次完整全域常数很保守，结果没有被选择性描述为成功的分辨率证书。例如原 $r=4$，第一份真实系数在 $K=73$ 的 $\Gamma''$ 尾界显示值约为 $1.317$；第二份在 $K=97$ 约为 $235.08$。后一个量显然不足以支付 $10^{-6}$ 的度量门。以上小数仅供阅读，准确上界是 scratch 报告里的 Fraction；小数显示不是区间端点。

更高平滑阶并不保证当前有限截止更好。对同一第二份有限支持输入，$r=6,8$ 在 $K=97$ 的相应显示值分别约为 $3883.3$、$115371.2$，原因是端点跳跃与高阶材料导数常数也增长。提高幂次的渐近收益必须和实际常数一起判断，不能只比较 $O(K^{-p})$。本次没有据这些宽界切换主窗、改变支持系数或重做原求解。

真实 $\lambda=.256/M32$ 的 metric 最高 bin $96$ 位于计算角 $\psi$ 的 **Gram 标量**，(22)/(23) 则控制材料弧长 $u$ 的核心函数。两者还隔着完整角图、核心 lift、有限纠正场、非线性 Frenet 速度和投影。故本条不将那个 bin 归因于窗端点，也不把真核心尾当成完整非线性残差尾。该问题由独立同场局部诊断继续辨别；本条给它可复用的准确解析输入和有限尾算法，并清楚保留尚未支付的组合责任。
