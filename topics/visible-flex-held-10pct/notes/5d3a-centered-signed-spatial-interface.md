# 在真实空间接口中保留有号积分中心

本笔记证明 `common_5d3a_centered_signed_interface.cjs` 的完整接口公式。
它仍包围 R281 的同一个 626 格有限高度和同一个准确零空间周期发展；
它没有换场、改边界或另做刚体配准。本笔记只证明通用估计和实现，
数值整帽结论须等自身完整运行回执。

## 1. 同一真实图的两个有号积分

采用 [R285 核证明](5d3a-signed-cartan-transport-kernel.md) 的一阶分母目标
$k_1=-N/r^3+3NV/(2r^5)$，写

$$
 J_1(r,\theta)=\int_a^r k_1(u,\theta)\,du,\qquad
 I_1(r,\theta)=\int_a^r J_1(u,\theta)\,du .
$$

这里 $k_1$ 是包含准确径向倒数的目标函数；其有限径向多项式
表示及所有尾部已由 R285 的完整余量包围。
记曲率分母余量的积分为 $E_1,E_\theta,E_2$，并记
$V_{\rm abs}=\int_a^r\|v(u)\|_\infty\,du$。这些数都由同一全部闭格
运行保存，不是重新采样的近似积分。

定义原局部零均值相位和修正相位

$$
 \gamma_{\rm loc}=\frac\pi2+\theta+
 \partial_\theta^{-1}(\Omega-\langle\Omega\rangle),\qquad
 \bar\gamma=\gamma_{\rm loc}
 +\partial_\theta^{-1}(J_1-\langle J_1\rangle).
$$

R285 中初始常数 $\sigma_a$ 的准确消去给

$$
 |\gamma-\bar\gamma|\le \frac\pi2E_1,\qquad
 |\gamma_\theta-\bar\gamma_\theta|\le2E_1,\qquad
 |\gamma_{\theta\theta}-\bar\gamma_{\theta\theta}|\le E_\theta.
$$

三个式子都保留完整分母余量，且没有对仅有径向 $C^0$ 界的余量求导。

再令

$$
 D_1=I_1-\sigma_a(r-a),\qquad
 e_\theta=(-\sin\theta,\cos\theta).
$$

由准确恒等式 $e_r=v(BT-A_hN_h)$、$e(a)=0$，
以及本场已经证明的 $|BT-A_hN_h-e_\theta|<1/40$，

$$
 \left|Y_\theta-LT(\gamma)-D_1e_\theta\right|
 \le E_2+\frac1{40}V_{\rm abs}.
$$

因此真实空间切向的中心可取

$$
 \bar Q=L\,T(\bar\gamma)+D_1e_\theta,
$$

其剩余向量误差由

$$
 \varepsilon_Q
 =r\,\frac\pi2E_1+E_2+\frac1{40}V_{\rm abs}
$$

控制。这里用 $L\le r$。旧接口把 $D_1$ 的整个绝对值计入误差；
本接口把它的全部有号角系数保留在中心中。

## 2. 真实位置及三行径向 jet

所有水平切向都在 $\theta\mapsto\theta+\pi$ 下变号。
同一个反足中心把水平位置唯一固定，故由 $\bar Q$ 取该反足
原函数所得位置中心满足

$$
 |Y-\bar Y|\le \frac\pi2\varepsilon_Q,\qquad
 |Y_\theta-\bar Q|\le\varepsilon_Q.
$$

没有留下任意平移常数，也没有用名义轴端点替代真实积分端点。
竖直分量仍是原准确 $Z$。

另外两行 jet 用同一修正相位写成

$$
 \bar X_r^{\,h}=A_hT(\bar\gamma)+BN_h(\bar\gamma),\qquad
 \bar X_{rr}^{\,h}=(A_{h,r}+Bc)T(\bar\gamma)
 +(B_r-A_hc)N_h(\bar\gamma).
$$

其竖直分量准确为 $Z_r,Z_{rr}$。
这三行是同一个真实图各 jet 的包围中心；并不把这些代数中心
宣称为另一个空间图的相互径向导数。真实图满足 $\gamma_r=c$，
所以以上两行的误差只需用相位旋转及其角导包围。

具体地，若 $W$ 是任一上述水平行，写
$d_0=(\pi/2)E_1,\ d_1=2E_1,\ d_2=E_\theta$，则旋转的完整乘积法则给

$$
 \begin{aligned}
 \varepsilon_W&\le \|W\|d_0,\\
 \varepsilon_{W,\theta}&\le\|W_\theta\|d_0+\|W\|d_1,\\
 \varepsilon_{W,\theta\theta}
 &\le\|W_{\theta\theta}\|d_0
   +2\|W_\theta\|d_1+\|W\|(d_2+d_1^2).
 \end{aligned}
$$

各范数都由本场完整 Wiener 表达式实际求界。

位置二次角导继续保留一个独立保守界，避免对尚未控制的余量求导。
令 $Q_{\rm loc}=LT(\gamma_{\rm loc})$。
R281 的同场完整公式已经给出

$$
 \|\partial_\theta(Y_\theta-Q_{\rm loc})\|
 \le S_{\rm old}
 :=\|(Q_{\rm loc})_\theta\|\delta_*
   +r\delta_{\theta,*}
   +(r-a)(1.003\,v_{\theta,*}+20\,v_*).
$$

此处 $\delta_*,\delta_{\theta,*},v_{\theta,*},v_*$
均取同一 R285 全格返回；$1.003,20$ 是 R281 对同一
$BT-A_hN_h$ 及其一次角导的保守界。于是准确相减给

$$
 \|\partial_\theta(Y_\theta-\bar Q)\|
 \le S_{\rm old}+\|\partial_\theta(\bar Q-Q_{\rm loc})\|.
$$

右侧第二项是已保留中心的显式 Wiener 角导，故也被完整收费。
这项较保守的二次角导不会削弱已证明的一次位置误差。
随后与准确 collar 两 jet 相减，按原真实目标单位法向分成
法向和切向，并使用 R281 的完整投影乘积公式。
三坐标、三行径向 jet 和每行的前两次角导全部保留。

## 3. 两种定点表示之间的完整转换

有号状态端点 `J,double` 的每个中心系数为 $2^{-240}$ 整数，
其误差是有限物理角频带内的完整普通 Wiener 范数。
接口代数的系数为 $2^{-160}$ 整数，误差为权
$q^{|k|}$、$q=1025/1024$ 的完整 Wiener 范数。

设原对象最高物理频率为 $M$，原误差为 $\epsilon$。
转换时保留 $|k|\le384$ 的系数并逐系数向外收费；
更高的有限系数按其真实 $q^{|k|}$ 权加入尾部。
原误差则以 $q^M\epsilon$ 进入新余量。
权的各次幂本身也逐次向上取整。
因此转换后仍包围准确的 $J_1,I_1$，包括系数舍入、径向倒数尾、
径向高次项截断，以及跨格积分中的全部舍入。

此步骤只对具有明确有限角带宽的多项式误差加权。
非多项式曲率分母余量 $E_1,E_\theta,E_2$ 始终保留在外侧的
点态及角导误差中，没有把一个普通 $C^0$ 误差伪装成解析加权尾部。
接口的逆平方根、正弦余弦、乘法和原函数继续使用原完整 Wiener 代数。

## 4. 源码及独立核对

源码为
[`common_5d3a_centered_signed_interface.cjs`](../scripts/resume_980f70e5/common_5d3a_centered_signed_interface.cjs)，
SHA-256：

`2b1a01f27ea62fbe01aca61c805f297bc9686a4e593efb7a58c00510d25603b7`。

它绑定原 c317 stored jet、原完整 872638 文件、同一原 34d22
角积分、同一 61415 有限 collar，以及一阶核源码

`1cb79369f664b4c00a4e8c296eb7ec487d2a129a2bf6d0a787cb4e21e51a17c4`。

运行必须取得完整 626 格，且状态的最终格数、字段和源码身份都一致。
输出另保存本次完整状态文件 SHA，使两个有号积分的来源可复核。
原 `a9d90da5...` 接口与 `c1048d4d...` 桥核完全保留。

独立核对
[`audit_centered_signed_interface.cjs`](../scripts/resume_980f70e5/audit_centered_signed_interface.cjs)，
SHA 为

`257a6b97c56a152b401b7fe13225ad05a6ad5228a404ea8cef049edb69b41681`。

它从物理频率 16 转到保留频率 8，故实际含非零被丢弃模式。
在四个准确三角角点、零至二阶角导、输入余量两端，以及零均值
原函数上，用独立准确整数求值检查全部 32 项，均已真实通过。
另一次完整平面接口执行覆盖三行 jet；准确差为零，
输出的最大有向范数包围为 $2.128\,10^{-36}$，其中包含定点平方根
对极小范数的舍入。上述核对不代替当前 5d3a 全字段的实际回执。


## 5. 原角导常数 20 的独立统一证明

上文沿用的常数 20 可以直接从每个字段自身的已付小域及其原角频带
得到，不需要借用另一字段的二阶数值。准确前提为

$$
 |\nabla_g Z|<83/1000,\qquad 1\le E<201/200,\qquad
 |v|<10^{-9},
$$

以及 $Z$ 只有原 $k=0,\ldots,96$ 的 $\cos(2k\theta)$ 模。
任何径向 Hermite 插值及其一次径导都保留这个物理角频带，
所以 $s=Z_r$ 的最高物理频率至多 192。

写 $\ell=\sqrt{1-t^2}$、$R_0=\sqrt{ED}$、$q_0=s_\theta-t$。
由 $|\nabla_g Z|^2=s^2/E+t^2$ 立即有

$$
 |s|<.084,\qquad |t|<.083,\qquad \ell>.99,\quad R_0>.99.
$$

这里例如 $.083^2(1.005)<.084^2$ 且
$1-.083^2>.99^2$，都是准确有理比较。
有限三角多项式的 Bernstein 不等式给

$$
 |q_0|\le192\,\|s\|_\infty+\|t\|_\infty<17.
$$

从原完整连接公式
$A_h=-st/\ell$、$B=R_0/\ell$、
$\Omega=(1+s u/\ell^2)/R_0$，其中 $u=Z_{\theta\theta}/r$，
直接微分得

$$
 B_\theta
 =-\frac{s s_\theta+Et u}{\ell R_0}
   +\frac{R_0t u}{\ell^3}.
$$

在 $Lc=A_h\Omega-B_\theta$ 中，用
$R_0^2=E\ell^2-s^2$，所有 $u$ 项准确消去，得到

$$
 Lc=\frac{s(s_\theta-t)}{\ell R_0},\qquad
 L_r=\ell-\frac{t(s_\theta-t)}{\ell}.
$$

这是真正的恒等式，未以一个小采样值估计二阶导数。
因此

$$
 |Lc|<\frac{.084\cdot17}{.99^2}<1.46,\qquad
 |L_r|<1+\frac{.083\cdot17}{.99}<2.43,
$$

以及 $|A_h|<.008$、$|B|\le\sqrt E<1.003$。

最后 $T_\theta=-(\Omega+v)N_h$、
$(N_h)_\theta=(\Omega+v)T$ 和原结构方程
$B_\theta-A_h\Omega=-Lc$、$A_{h,\theta}+B\Omega=L_r$ 给

$$
 \partial_\theta(BT-A_hN_h)
 =-(Lc+A_hv)T-(L_r+Bv)N_h.
$$

取向量范数并应用三角不等式，

$$
 |\partial_\theta(BT-A_hN_h)|
 <1.46+2.43+(.008+1.003)10^{-9}<3.9<20.
$$

同一前提还直接给 $|BT-A_hN_h|^2=E-s^2\le E<1.005$，
所以原常数 1.003 也有效。R281 的同一 5d3a 场与任何另行核验
这三个小域及原 97 模的字段均可分别应用此证明。
不得只看到相同文件格式就假定新的原场满足这些前提。
