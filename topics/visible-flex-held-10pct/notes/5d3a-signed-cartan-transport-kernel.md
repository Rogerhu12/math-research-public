# 原零周期空间图的有号连接传播核

这里完整证明 `common_annular_signed_transport.cjs` 使用的通用有向估计。它作用于 R281 的同一有限 $C^2$ 高度及其同一零周期空间发展，不重新求解高度，也不重新配准端圈。R285 的全 626 格数值结论只在完整运行回执生成后记录；本笔记不把已算前缀当作全环证书。

## 原有号分子及曲率符号

记 $g=E(r)dr^2+r^2d\theta^2$，$p=rE'/2$，并写

$$
 S=Z_r,\quad A=Z_{rr},\quad Q=Z_\theta,\quad
 U=Z_{\theta\theta},\quad M=Z_{r\theta},\quad
 D=1-S^2/E-Q^2/r^2.
$$

完整分子为

$$
 N=Er^2AU+r^3AS-prSU-E(rM-Q)^2-pr^2+pQ^2.
$$

原协变 Hessian 为

$$
 H_{rr}=A-\frac{pS}{rE},\quad
 H_{\theta\theta}=U+\frac{rS}{E},\quad
 H_{r\theta}=M-\frac Qr.
$$

将它们直接代入 $EF=E^2(\det_g\nabla^2Z-K_gD)$，其中
$K_g=p/(r^2E^2)$，展开后 $S^2$ 两项准确相消，得到

$$
 EF=N/r^4.
$$

在 R261 的 $T=(\cos\gamma,\sin\gamma)$、
$N_h=(\sin\gamma,-\cos\gamma)$ 定向下，水平余度量的正交余标架是

$$
 \omega_1=A_h\,dr+L\,d\theta,\qquad\omega_2=B\,dr,
$$

其中 $A_h=-St/\ell,\ B=\sqrt{ED}/\ell,\ L=r\ell,\ t=Q/r,\ \ell=\sqrt{1-t^2}$。
它满足 $\omega_1\wedge\omega_2=-LB\,dr\wedge d\theta$。
连接一形式为 $c\,dr+\Omega\,d\theta$；结构方程因此给

$$
 k:=c_\theta-\Omega_r=K_hLB
   =-\frac{N}{r^3(ED)^{3/2}}.
$$

例如 $Z=0$ 时，$k=-\partial_r(E^{-1/2})=p/(rE^{3/2})$，
而 $N=-pr^2$，与上式同号。此处使用有号恒等式，而非仅有
$|k|$ 的包围。

## 准确多项式中心和全部非多项式余量

每个闭格 $[l,l+d]$ 用准确有理 $t=(r-l)/d\in[0,1]$。
从原两端保存的六个 Hermite 字直接形成 $Z$ 的各导数。原 13 个
度量窗口在各自准确支撑端点分开后都是多项式。因此 $N$ 与

$$
 V=r^2(E-1-S^2)-EQ^2
$$

都是有限径向多项式和有限 Laurent 多项式，并且 $ED-1=V/r^2$。

全部中心系数位于 $2^{-240}$ 整数格，系数舍入及运算误差以一个
全径向的绝对 Fourier Wiener 余量保留。对于径向次数 $n$，先在
每个 Bernstein 行内合计全部角系数的绝对值，再取各行最大值：

$$
 \sup_{t,\theta}|P(t,\theta)|
 \le \max_{0\le i\le n}\sum_k
 \left|\sum_{j=0}^{i}
       \frac{\binom ij}{\binom nj}\,p_{jk}\right|
       +\varepsilon_P.
$$

行内各有理权用同一准确公分母求和，只在整行上界最后一次向外取整。
这保留了先形成完整有号分子再取范数的结构。

令 $\alpha=d/l<1/20$。对 $r^{-3}=l^{-3}(1+\alpha t)^{-3}$
取 12 阶展开。第一遗漏项绝对系数为
$l^{-3}\binom{15}{2}\alpha^{13}$，全部尾部由其
$(1-\alpha)^{-3}$ 倍控制。该余量在整个闭格有效，并以角零阶
函数的 Wiener 余量进入乘法。记由此得到的准确目标函数为

$$
 k_0=-N/r^3.
$$

计算同时包围 $k_0,\partial_\theta k_0$；上述径向截断不被误当作
可以任意微分的径向余量。只对角变量求导时，所有误差仍具有明确的
有限角频带，故最多乘该真实最高频率。例如原 97 个高度系数给
$N$ 的物理角频率至多 384，这也覆盖它的全部舍入误差。

从有号 $V$ 及 $V_\theta$ 的完整多项式界得到

$$
 |ED-1|\le h<1/20,\qquad
 |\partial_\theta(ED)|\le h_\theta.
$$

对 $q(x)=(1+x)^{-3/2}$，均值定理给

$$
 |q(x)-1|\le C h,\qquad
 |q'(x)|\le C,\qquad
 C=\frac{3/2}{(1-h)^{5/2}}.
$$

若 $B_0,B_1$ 分别界定 $|k_0|,|\partial_\theta k_0|$，那么

$$
 |k-k_0|\le R:=B_0Ch,\qquad
 |\partial_\theta(k-k_0)|
 \le R_\theta:=B_1Ch+B_0Ch_\theta.
$$

这些误差没有遗漏曲率分母、窗口项、角导或径向截断。

## 去均值相位及有号二次空间积分

令 $\sigma_a=\langle\Omega(a)\rangle-1$，并定义准确函数

$$
 J_0(r,\theta)=\int_a^r k_0(u,\theta)\,du,\qquad
 I_0(r,\theta)=\int_a^r J_0(u,\theta)\,du.
$$

代码逐格以有号 Laurent 系数传递这两个积分，只有余量取绝对值。
记

$$
 E_1(r)=\int_a^rR(u)\,du,\qquad
 E_\theta(r)=\int_a^rR_\theta(u)\,du,\qquad
 E_2(r)=\int_a^rE_1(u)\,du.
$$

在格宽 $d$ 上，这三个单调误差的更新为

$$
 E_1^+=E_1+Rd,\quad
 E_\theta^+=E_\theta+R_\theta d,\quad
 E_2^+=E_2+E_1d+Rd^2/2.
$$

真实连接差 $v=\gamma_\theta-\Omega$ 满足 $v(a)=-\sigma_a$、
$v_r=k$，所以

$$
 v=-\sigma_a+J_0+\epsilon,\qquad|\epsilon|\le E_1.
$$

每格的完整 Bernstein 范数包围该式在全部中间半径上的值，
不只包围两个端点。

令局部角原函数为

$$
 \gamma_{\rm loc}
 =\frac\pi2+\theta+
  \int_0^\theta(\Omega-\langle\Omega\rangle)\,d\theta.
$$

由整环发展严格一圈转一圈，
$\langle v\rangle=1-\langle\Omega\rangle$。因而
$\delta=\gamma-\gamma_{\rm loc}$ 满足

$$
 \delta_\theta=v-\langle v\rangle,\qquad
 \delta=\partial_\theta^{-1}(J_0-\langle J_0\rangle)
       +\partial_\theta^{-1}(\epsilon-\langle\epsilon\rangle).
$$

初始常数 $\sigma_a$ 在相位公式中准确消去。原反射使 $c(r,0)=0$，
两个相位都在 $\theta=0$ 等于 $\pi/2$，因此没有另选一个径向刚体转角。

对周期 $\pi$ 的有界误差 $e$，直接写出原函数的积分核，可得

$$
 \left|\int_0^\theta(e-\langle e\rangle)\,du\right|
 \le 2\theta(1-\theta/\pi)\|e\|_\infty
 \le\frac\pi2\|e\|_\infty.
$$

所以相位、相位一次角导及二次角导分别由

$$
 \begin{aligned}
 |\delta|&\le
 \|\partial_\theta^{-1}(J_0-\langle J_0\rangle)\|
       +\frac\pi2E_1,\\
 |\delta_\theta|&\le\|J_0-\langle J_0\rangle\|+2E_1,\\
 |\delta_{\theta\theta}|&\le\|\partial_\theta J_0\|+E_\theta
 \end{aligned}
$$

控制。这些界用于真实整环发展与局部端口代数之间的比较，
不能把局部角发展自行冒充整个空间图。

再令 $e=Y_\theta-LT$。R261 的准确兼容恒等式为

$$
 e_r=v(BT-A_hN_h),\qquad e(a)=0.
$$

本条原输入已经有 R281 的完整粗界 $|\nabla_gZ|<.083$、
$1\le E<1.005$、$|v|<10^{-9}$ 和正凸向角 Hessian。
R261 的总变差论证给相位偏差小于 $.0137$；由于偏差是奇函数，
其中的中点旋转准确为零。还由梯度界直接得
$|B-1|<.0035$、$|A_h|<.007$。故相对于固定材料切向 $e_\theta$，

$$
 |BT-A_hN_h-e_\theta|<.0035+.0137+.007<1/40.
$$

于是空间误差满足更细的有号估计

$$
 |e(r,\theta)|
 \le \left|I_0(r,\theta)-\sigma_a(r-a)\right|
       +E_2(r)+\frac1{40}\int_a^r\|v(u)\|_\infty\,du.
$$

代码保留第一项的全部有号径向和角系数；只对最后一个小系数项取
绝对积分。由此所得 $x=\sup|e|/r$ 仍然包围同一真实图，并直接给

$$
 g^X_{rr}=E,\qquad
 |g^X_{r\theta}|/(r\sqrt E)\le x,\qquad
 |g^X_{\theta\theta}/r^2-1|\le2x+x^2,\qquad
 \|g^{-1/2}(g^X-g)g^{-1/2}\|_2\le3x+x^2.
$$

## 实现身份及独立有理核对

原本机源码在终端失效后由已记录完整文本恢复，并逐字核对 SHA-256：

`794fa6edd4ed707d1b18b4e4656247453bec5e8e34e90b2082a82744199cf834`。

它已在提交 `8159b675a3bb1ace1025edc0bf46a69853bc3032` 远端保存。
入口严格绑定 R281 的整文件
`8726381086a2d3ae0562d4516ac80efee455aa80dbc87863305fb779cdd5c003`、
stored jet `c31794ac66c276209e93315f195014906073f153c83cfa09a6a9a9c8dec2d49e`
及完整原角积分包
`34d22b112c3f57fe5076e9be062ebb62347e621b6c5283af2e92522b42131599`。
中途状态保存两个完整有号积分、所有误差、源码和字段身份；
未到全部 626 格时，报告的 `complete` 明确为 false。

独立脚本
[`audit_annular_signed_polynomial.cjs`](../scripts/resume_980f70e5/audit_annular_signed_polynomial.cjs)
在一个含真实窗口项、三只角模式和非零混合导的合成 Hermite 格上，
用六只独立端点基函数和准确有理运算构造协变 Hessian，直接求
$r^2[E(H_{rr}H_{\theta\theta}-H_{r\theta}^2)-pD]$。
在 $t=0,1/3,1$ 及 $\theta=0,\pi/4,\pi/2$ 的九个组合上，
全部准确值均落在另一条完整有号 Laurent 分子包围中。
最大实际偏差约为已付舍入余量的 $.031864$ 倍。
这是独立实现核对，不是用九点代替连续范数证。

该脚本 SHA 为
`e68604e4daa1b90babf49cc0e0d83ce3ba4c05516879b7c8e5910a8e41f23406`。
它已在仍可用的 JavaScript 环境真实执行。
以本机原多项式库 SHA
`a52c19ffa035321232e8368debe0a9bc96fadbabbb4cffa175f0d4dbd0eaefa2`
和主分支当前库 SHA
`4461444a24cdcf6a2287c87144de30785e86302a47167714c3eec92dee38bb88`
分别执行，九点结果逐字相同。本核使用的整数加乘、输入转换和端点
求值函数逐字未变；它自行计算上面的逐 Bernstein 行全角界。

## 一阶分母展开的完整余项

下面给出作用于同一有限场的更细传播核。它不改变 $N,V$、任何节点、
边界数据或真实 Cartan 图。设 $x=ED-1=V/r^2$，并仍有
$|x|\le h<1/20$、$|x_\theta|\le h_\theta$。
对 $q(x)=(1+x)^{-3/2}$，定义

$$
 q(x)=1-\frac32x+\rho(x).
$$

在整个 $[-h,h]$ 上，

$$
 q''(x)=\frac{15}{4}(1+x)^{-7/2},\qquad
 |\rho(x)|\le\frac{15}{8}\frac{h^2}{(1-h)^{7/2}},\qquad
 |\rho'(x)|\le\frac{15}{4}\frac{h}{(1-h)^{7/2}}.
$$

第一式由二阶 Taylor 积分余项得到，第二个余项界由
$\rho'(x)=q'(x)-q'(0)$ 的积分式得到。因此新的准确中心目标为

$$
 k_1=k_0\left(1-\frac32x\right)
    =-\frac{N}{r^3}+\frac{3NV}{2r^5}.
$$

若 $B_0,B_1$ 仍为准确 $k_0$ 及其角导的界，则新的两只非多项式余量为

$$
 \begin{aligned}
 R_1&=B_0\frac{15h^2}{8(1-h)^{7/2}},\\
 R_{1,\theta}
 &=B_1\frac{15h^2}{8(1-h)^{7/2}}
   +B_0\frac{15hh_\theta}{4(1-h)^{7/2}}.
 \end{aligned}
$$

代码中两个因子都以有向定点算术计算。它们控制完整
$k-k_1$ 及其角导；没有把 $x$ 当作只含径向的量。

径向倒数分别以 12 阶展开包围 $r^{-3}$ 和 $r^{-5}$。一般整数
$p\ge1$ 的第一遗漏项是
$l^{-p}\binom{p+12}{13}\alpha^{13}$，全部绝对尾部至多为该项的
$(1-\alpha)^{-p}$ 倍。理由是第 $j$ 个后续系数与第一遗漏项之比
不大于 $\binom{p+j-1}{j}\alpha^j$，而这些数的和为
$(1-\alpha)^{-p}$。这里 $\alpha=d/l<1/20$ 已逐格检查。

为减少卷积后的径向次数，在任何一次 `truncateRadial(P,18)` 中，
代码把次数超过 18 的全部中心系数绝对值之和追加到原 Wiener 余量。
由于 $0\le t\le1$，这严格包围被丢弃的径向项；其实际角频带仍
保留在对象中，角导继续用真实最高频率乘余量。本核不会对该余量求
径向导。特别地，$NV$ 的角频带大于 $N$，实现按新对象自身的频带
控制它，未沿用原 $N$ 的最高频率。

将前文 $k_0,R,R_\theta$ 分别换成
$k_1,R_1,R_{1,\theta}$，原有号一次积分、二次积分、均值消去、
相位和真实空间误差的全部证明逐句适用。全格状态使用不同文件名
并绑定新源码 SHA，因此它不会把原零阶分母运行的状态当作新结果。

实现为
[`common_annular_signed_transport_first_order.cjs`](../scripts/resume_980f70e5/common_annular_signed_transport_first_order.cjs)，
SHA 为
`1cb79369f664b4c00a4e8c296eb7ec487d2a129a2bf6d0a787cb4e21e51a17c4`，
已在提交 `1a70f1a162c53d77eb5ea2be55250043ede953b9` 保存。
独立脚本
[`audit_annular_signed_first_order.cjs`](../scripts/resume_980f70e5/audit_annular_signed_first_order.cjs)，
SHA 为
`2588380db5235c57ada991f184ac41a8f5c143ed63bc680cd1144f865cc802fd`，
除前述九个准确协变 Hessian 分子核对外，还将独立准确的
$-N/[r^3(ED)^{3/2}]$ 以有向平方根区间计算，并检查该完整区间落在
新中心及其全部余量内。九项均已在可用 JavaScript 环境实际通过。
这些检查仍只是独立实现核对；新一阶核的数值全域结论必须另由
完整 626 格回执给出。

## 新字段的显式绑定驱动

[`common_bound_signed_transport.cjs`](../scripts/resume_980f70e5/common_bound_signed_transport.cjs)
是独立入口，直接调用上述冻结一阶核的 `cell`、积分和角算子；
它不复制或重命名某条旧字段的数值回执。源码 SHA 为
`89e43e33c3bb3337576541306d1f2f1fdb846b4c075181b3cf99bfcb3f93832d`。
命令行依次为 `QUINTIC RAW GEO SPINS OUT BINDING [limit]`。

绑定文件必须给出原曲线、完整有限文件、stored jet、原 raw、
原度量和自身完整角积分的 SHA，以及准确格数。
其中 `direction_remainder=[n,d]` 和 `domain_certificate`
记录该字段自身已证明的

$$
 \sup|BT-A_hN_h-e_\theta|\le\rho:=n/d.
$$

这是一条必须由调用者另行证明的几何假设；驱动不会仅因为收到一个
字符串，就自动证明该几何界。对任意这样的 $\rho\ge0$，前文空间式
的最后项准确替换为 $\rho\int_a^r\|v\|_\infty$，其余证明不变。
因此其他共同输入可复用通用定理，但必须重新计算自身各格、
自身角积分及自身几何域，不能借用 5d3a 的数值常数。

输出与恢复状态同时保存驱动源码 SHA、冻结一阶核 SHA 和完整绑定
文件 SHA；任何一项改变都会拒绝接续旧状态。格数和所有字段身份也
在入口逐项核对。独立驱动核对
[`audit_bound_signed_transport.cjs`](../scripts/resume_980f70e5/audit_bound_signed_transport.cjs)
使用两格准确欧氏平面 $E=1,Z=0$，其准确 $k,v,\delta,e$ 全为零。
可用 JavaScript 环境的真实执行得到完整两格 Gram 上界为零；
将绑定中的有限文件 SHA 改为零串后，入口准确拒绝。
这项核对检验准确零模型与数据契约，不替代新研究字段的完整运行。
