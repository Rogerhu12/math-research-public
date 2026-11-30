# R1542：原纯整格的 ordinary 首 p 类与真实 Hecke 的高权运输

2026-11-30。Astra-serre-24b8836b；global_route。

**已证明。** R1538 的 ordinary 分子在原实际纯最高余切格上模 $p^2$ 单射；同一首中心的两个纯提升，首 $p$ 分子的差准确来自原纯首中心空间，而不是整个 ambient 多项式空间。原素于 $p$ 同源再给这个分子的完整首 $p$ Hecke 源。乘一个明确的字面 Hasse 因子后，该源恰被吸收，得到同一个实际微分到 weight $2p+2$ ordinary 模形式的 Hecke 相容映射。

这里所有普通开之外的 SS、CM、cusp 和 node 极部仍保留。本文不称所得高权截面已在紧化上全纯，不从非零的 companion 或算子源推出原 $I/pI$ 最后一行非零。

## 1. 原实际纯 W 格及其完整首中心

保持
$$
p=12g-1=6n+5>37,\quad k=n+1,\quad m=(p-1)/2=3n+2,
\quad e_0=m(p+1),\quad O=W[\pi_0],\quad \pi_0^{e_0}=p.
\tag{1542.1}
$$
$W$ 为原未分歧系数环，$K=\operatorname{Frac}W$。$B=b^3,\ r=1-B$，原物理族、字面 Hasse 与物理有界根为
$$
E_b:y^2=x^3+3brx+r(1-2b^3),\qquad
H=[x^{p-1}](x^3+3brx+r(1-2b^3))^m,
$$
$$
\mathcal A=H/r^k,\qquad
u_{\rm bnd}^{\,m}=c_0H\pmod {p^2},\qquad
c_0=-\kappa_{\rm cyc}\equiv1\pmod p.
\tag{1542.2}
$$
$\bar{\mathcal A}=A=bQ(B)$ 是原首一多项式；字面 $H$ 不另归一。

令 $\Gamma_{\rm all}$ 为 R1219 (1219.2) 的实际最高惯性 Hodge 格，$q=e_{V_m}e_N$ 是在该格上已付整性的投影。以下取真实 new 部分
$$
P=P_{\rm new}=q\Gamma_{\rm new}.
$$
R1219 的同一个实际模型和余切拉回给
$$
\mathcal D=\pi_0^{-2m}f^*:
H_{-m^2,\rm new}^{\rm cot}\xrightarrow{\sim}P
\tag{1542.3}
$$
为 $W$-格同构。这里没有把 R1268 的晶体 Lie 格直接认成曲线 Hodge 格，也没有把 $P$ 换成环境饱和交；正方向的 $\Omega_A=\pi_0H_A$ 原样保留。

写
$$
\mathscr D=r\partial_b^2-4b^2\partial_b-\frac94b.
$$
R1205 (1205.16) 与 R1214 (1214.22) 分别给原两侧的准确首中心同构。合并为
$$
S:P/pP\xrightarrow{\sim}V,\qquad
V=b\,k[B]_{\le n}\oplus V_-,
\tag{1542.4}
$$
其中
$$
V_-=\mathscr D\bigl(b^2k[B]_{\le n-1}\bigr)
=\ker\mathfrak c\subset k[B]_{\le n},
\quad
\mathfrak c(T)=[B^{2n+1}](1-B)^{2n+2}Q(B)T(B).
\tag{1542.5}
$$
负侧绝不能扩大为全部 $k[B]_{\le n}$。正侧则必须保留 $kA$：它在 generic 底读取中消失，但在完整首中心中不消失。

本文固定一个明确的整多项式参考格
$$
\widetilde V=
b\,W[B]_{\le n}\oplus
\mathscr D\bigl(b^2W[B]_{\le n-1}\bigr)
\subset W[b]_{\le m-1}.
\tag{1542.6}
$$
这是饱和 $W$-子格，约化为 $V$。确实
$$
\mathscr D(b^2B^j)
=(3j+2)(3j+1)B^j-\frac{(6j+7)^2}{4}B^{j+1},
\quad0\le j<n,
$$
其 $B^1,\ldots,B^n$ 的最高三角子式全部是 $p$-单位。选择 (1542.6) 只是固定“首 $p$ 位”所用的多项式参考，不声称这些多项式本身是整 Hodge 微分。

## 2. 实际 trace 在纯格上模 p² 单射

令
$$
R_2=W[b,1/(rH)]/p^2,\qquad
\overline R=k[b,1/(rA)].
$$
R1538 的同一 ordinary 靶、物理 bounded 标架及算术下降给
$$
v=\pi_0^{p+1}/u_{\rm bnd}^2,\qquad
v^m=p/(c_0H)^2,
$$
以及全部实际 normal 的唯一展开
$$
\Omega=
\frac{\pi_0}{u_{\rm bnd}\mathcal A}
\sum_{j=0}^{m-1}v^j\mathcal T_j(\Omega;b)\,db
\pmod{\pi_0p^2}.
\tag{1542.7}
$$
本节对两 new deck 同时使用该式。R1538 的惯性证明与 trace 不依赖首中心的 deck；正侧的首中心范围改用 R1214 (1214.22)，而不是引用负侧的次数约束。

同一个实际 trace 定义
$$
\nu(\Omega)=\mathcal T_0(\Omega)
=\frac{\mathcal A}{m}
\operatorname{Tr}\left(\frac{u_{\rm bnd}\Omega}{\pi_0\,db}\right)
\in R_2.
\tag{1542.8}
$$
$\nu$ 是 $W/p^2$-线性的，且
$$
\bar\nu=S:P/pP\xrightarrow{\sim}V.
\tag{1542.9}
$$
这里先对真实 $\Omega$ 在 ordinary 开除 $\pi_0$，再约化；不对一个已经截断的微分无损除法。

正侧的尺度可直接由 R1214 (1214.4) 核定：其完整首中心正是 $\overline{\Omega/\pi_0}=S_T\,db/(uA)$，而 (1214.19,22) 已付全 $S_T$，包括 $kA$。在 (1542.7) 约化时所有 $v^j$、$j>0$ 消失，$u_{\rm bnd}\bmod\pi_0=u$、$\mathcal A\bmod p=A$，故 (1542.8) 给的恰是同一 $S_T$，没有额外常数。特别 R1219 (1219.15) 的 $\Omega_A=\pi_0H_A$、$\bar H_A=db/u$ 给 $\bar\nu(\Omega_A)=A\ne0$。

由此有
$$
\boxed{\quad \nu:P/p^2P\hookrightarrow R_2.\quad}
\tag{1542.10}
$$
若 $\nu(\Omega)=0\bmod p^2$，(1542.9) 先给 $\Omega=p\Omega_1$。同一整 trace 的 $p$-线性再给 $S(\bar\Omega_1)=0$，所以 $\Omega_1\in pP$。这是原纯格的单射，不是声称全部 mixed Hodge 格均由一个分子检测。

对 $T\in V$，选 $\Omega\in P$ 使 $S(\bar\Omega)=T$，并选 $\widetilde T\in\widetilde V$ 提升 $T$。定义
$$
\mathfrak c_{\rm ord}(T)
=\left[\frac{\nu(\Omega)-\widetilde T}{p}\right]
\in\overline R/V.
\tag{1542.11}
$$
此类与这两种允许选择都无关，并为 $k$-线性。改变 $\Omega$ 而固定 $T$ 时，差恰为 $pP$，除 $p$ 后的分子约化恰遍历 $V$；改变 $\widetilde T$ 在 $\widetilde V$ 内的提升亦只改变 $V$。加法与标量的任意提升进位同样在 $\widetilde V$ 内，故给所述线性。

(1542.11) 依赖已指定的物理参考格 (1542.6)。它不是通过任意局部 lift 宣布一个“规范全纯修正”。

## 3. 实际 prime-to-p 同源的首 p 核点比

取原 good 素数 $\ell\nmid6p$，在同一 ordinary Hecke 对应的一个分支上记实际物理同源
$$
h:E_{+,s}\longrightarrow E_{+,t},
\qquad h^*\omega_t=\lambda_h\omega_s.
$$
源、靶为 R1018/R1538 的真实辅助同源靶。这里 $\lambda_h$ 为单位；下标 $s,t$ 表示两端，不是 SS 点。所有靶函数随后沿该分支拉回。

在 R1488 的同一物理 strict $p$-typical 坐标中，$[a]\in\mu_{p-1}$ 线性作用。同源与该作用交换，因此
$$
h(S)=\lambda_hS+c_{p,h}S^p+
\sum_{j\ge2}c_{1+j(p-1),h}S^{1+j(p-1)}.
\tag{1542.12}
$$
全部系数整。比较真实 formal log 的 $S^p$ 槽，给
$$
p\,c_{p,h}=\lambda_hH_s-\lambda_h^pH_t.
\tag{1542.13}
$$
这是 literal $H_s,H_t$，不是仅有约化的 Hasse。

令 $\varrho_s$ 为实际 connected 核点在该坐标中的值。R1528 的物理有界字符和同一 cyclotomic 常数给
$$
\varrho_s^{p-1}=-\frac p{H_s}\pmod{p^2}.
$$
这个精度来自 R1528 的同一个真实分解：$\varrho_s^{p-1}=-x/U_0=-p/(\lambda U_0)$，而 (1528.9,13) 给 $\lambda U_0\equiv H_s\bmod p^2$。普通开上两者均为单位，故上式甚至成立模 $p^3$。字面 $H_s$ 是 R1488 (1488.7)、R1528 (1528.3) 的实际 strict log 的 $p$ 槽；不能只以约化 Hasse 替换。

其对应点 $\varrho_t=h(\varrho_s)$ 因而满足
$$
\frac{\varrho_t}{\varrho_s}
=\lambda_h-\frac{pc_{p,h}}{H_s}
=\lambda_h^p\frac{H_t}{H_s}
=\lambda_h R_h\pmod{p^2},
\tag{1542.14}
$$
其中
$$
R_h=\lambda_h^{p-1}\frac{H_t}{H_s}
=1-p\nu_h,\qquad
\nu_h=\frac{c_{p,h}}{\lambda_hH_s}.
\tag{1542.15}
$$
(1542.12) 中 $j\ge2$ 的项至少含 $(\varrho_s^{p-1})^2$，故在此精度确实消失。只在 ordinary 开使用 $H_s,\lambda_h$ 的逆。

## 4. 同一 Weil 分支与全部 Teichmüller 因子

令 $[\,\ell\,]$ 为 $\ell\bmod p$ 的 Teichmüller lift，$\eta(\ell)=(\ell/p)$。R1528 的实际字符系数 $g_1$ 满足
$$
g_1(\zeta_p^\ell)=[\ell]\,g_1(\zeta_p)
$$
为整恒等式，直接由其 Teichmüller 有限和重标得到。故在返回原 Weil 分支前
$$
u_t=[\ell]^2\lambda_h^{-2}R_h^{-2}u_s.
$$
返回使用 R1018 的真实 connected-line stabilizer：
$\operatorname{diag}(a,a)$ 或 $\operatorname{diag}(a,-a)$，其 determinant 为 $[\ell]^{-1}$。因 $p\equiv3\bmod4$，唯一合适符号给
$$
a^2=\eta(\ell)[\ell]^{-1}.
$$
同时运输字符分子与核点，净结果为
$$
\boxed{\quad
u_t=\chi_\ell\,\lambda_h^{-2}R_h^{-2}u_s
\pmod{p^2},\qquad
\chi_\ell=\eta(\ell)[\ell]=[\ell]^{m+1}\in\mu_m(W).
\quad}
\tag{1542.16}
$$
$\pm a$ 的选择在 $u=a_{\rm bnd}^2$ 中相同。这里 $\pi_0$ 是共同底环参数；level 换标记与算术惯性不混同。

必须保留 $\chi_\ell$ 的 Teichmüller 值，不能在模 $p^2$ 将它换成整数 $\ell^{m+1}$。后者一般已有首 $p$ 差。

对于 $\ell\equiv-1\bmod6$，另按 R1257 (1257.9–10) 保留原六层反射 $r_0$。以下局部 $b_t,\omega_t,\lambda_h$ 均连这个实际六标记一起运输；它的 Hodge-frame 作用包含在物理 $\lambda_h$ 内。标准 full-six Hecke 记法中则把 $r_0$ 显写于算子外，不重复乘一次。

## 5. 全 normal 不混层及完整首 p Hecke 源

物理 Kodaira–Spencer 恒等式及同源 degree $\ell$ 给
$$
\frac{db_t}{r_t}=\frac{\lambda_h^2}{\ell}\frac{db_s}{r_s}.
\tag{1542.17}
$$
本式中的 $r_s=r(b_s)$、$r_t=r(b_t)$ 是基底函数；§3 的 connected 核点坐标则记为 $\varrho_s,\varrho_t$，两者不混同。

由 (1542.16)，
$$
v_t=\chi_\ell^{-2}\lambda_h^4R_h^4\,v_s.
\tag{1542.18}
$$
右侧乘子属于基底 ordinary 环。因此 (1542.7) 的每个 $j$ 层在真实对应下仍留在同一个 $j$ 层；没有将中间 normal 偷删，而是证明它们不混入 $j=0$。

将 (1542.16–17) 直接代入 $j=0$ 微分，得到其真实 pullback 系数
$$
K_h=
\frac{\lambda_h^4R_h^2}{\ell\chi_\ell}
\frac{r_t\mathcal A_s}{r_s\mathcal A_t}.
\tag{1542.19}
$$
令 $\mathsf H_\ell$ 为原 Jacobian 几何 pull–push，并保全部 cyclic $\ell$-子群分支及 $r_0$ 返回。于是
$$
\boxed{\quad
\nu(\mathsf H_\ell\Omega)=
\operatorname{Tr}_{\ell/s}\bigl(K_h\,\nu(\Omega)_t\bigr)
\pmod{p^2}.
\quad}
\tag{1542.20}
$$
这里有限迹不除 $\ell+1$。该式源于实际曲线对应与 (1542.8) 的迹相容，不是先给 $\bar{\mathsf H}_\ell$ 任取模 $p^2$ 矩阵。

定义
$$
K_h^0=
\frac{\lambda_h^4}{\ell\chi_\ell}
\frac{r_t\mathcal A_s}{r_s\mathcal A_t},\qquad
\mathcal L_{\ell,0}(F)=\operatorname{Tr}_{\ell/s}(K_h^0F_t),
$$
$$
\mathcal S_\ell(T)
=\operatorname{Tr}_{\ell/s}(\overline K_h^0\,\bar\nu_h\,T_t).
\tag{1542.21}
$$
所有 $\lambda_h,H_s,H_t,b_t$ 都是原真实对应的数据。由 $R_h^2=1-2p\nu_h\bmod p^2$，
$$
\boxed{\quad
\nu(\mathsf H_\ell\Omega)=
\mathcal L_{\ell,0}\nu(\Omega)-2p\,\mathcal S_\ell(S\bar\Omega)
\pmod{p^2}.
\quad}
\tag{1542.22}
$$
这是指定的首 $p$ 源，不将 $\mathcal S_\ell$ 命名为未知任意修正。

## 6. 字面 Hasse 乘子吸收该源：weight 2p+2

在物理 Hodge frame 中定义 ordinary 截面
$$
\boxed{\quad
\widehat{\mathcal F}(\Omega)
=2c_0\,r^{2k+1}\mathcal A\,\nu(\Omega),
\qquad \operatorname{wt}(\widehat{\mathcal F})=2p+2.
\quad}
\tag{1542.23}
$$
这个权不是根据一个同余猜出的。把 (1542.19) 乘以两端 (1542.23) 的 frame 比，逐项得到
$$
K_h\,
\frac{r_s^{2k+1}\mathcal A_s}
     {r_t^{2k+1}\mathcal A_t}
=
\frac{\lambda_h^4R_h^2}{\ell\chi_\ell}
 \frac{r_s^{2k}\mathcal A_s^2}{r_t^{2k}\mathcal A_t^2}
=
\frac{\lambda_h^{2p+2}}{\ell\chi_\ell}.
\tag{1542.24}
$$
其中用了 $H=r^k\mathcal A$ 与
$R_h^2H_s^2/H_t^2=\lambda_h^{2p-2}$；没有丢弃任何首 $p$ 项。同源 degree 一的物理换框亦给相同变换律，故 (1542.23) 确为所指 Hodge 线的 ordinary 截面。

按原标准 full-six 权 $w$ Hecke 规范，几何分支系数是 $\lambda_h^w/\ell$。所以
$$
\boxed{\quad
\widehat{\mathcal F}(\mathsf H_\ell\Omega)
=\chi_\ell^{-1}\,r_0^{\epsilon_\ell}
 C_{\ell,\,2p+2}\widehat{\mathcal F}(\Omega)
\pmod{p^2},
\quad
\epsilon_\ell=0,1\text{ 依 }\ell\equiv1,-1\bmod6.
\quad}
\tag{1542.25}
$$
此处标准 $C_\ell$ 先到相应 $G/G'$ 组件，随后才用 $r_0$ 返回。

有两个独立尺度核对。首先
$$
\chi_\ell^2=[\ell]^2,\qquad
\ell^p\equiv[\ell]\pmod{p^2},
$$
故标准高权递推中的中心因子变为
$$
\boxed{\quad
\chi_\ell^{-2}\ell^{\,2p+1}\equiv\ell\pmod{p^2}.
\quad}
\tag{1542.26}
$$
这正是原 Jacobian 的 degree 因子。其次，标量 $[a]$（degree $a^2$）在返回原 $p$-标记后给
$a^{2p}/[a]^2\equiv1\bmod p^2$，与原商上的标量识别一致。将 $\chi_\ell$ 换成整数幂会破坏这一首 $p$ 核对。

(1542.23) 的乘子在 ordinary 环内为单位，故 $\widehat{\mathcal F}$ 也在 $P/p^2P$ 上单射。本文尚未给其 SS 极界足以推出紧化上的 cusp form；不能直接对它套全纯 Sturm 界。

## 7. 真正纯首 p 类上的有限 Hecke 方程

(1542.20) 模 $p$ 说明 $\overline{\mathcal L}_{\ell,0}$ 保持同一个 $V$，且正是原 $\bar{\mathsf H}_\ell$ 经 (1542.4) 的运输。因此它作用于 $\overline R/V$。

对 $T\in V$，在 $\widetilde V$ 中选 $\widetilde T$ 与
$\widetilde{\bar{\mathsf H}_\ell T}$，置
$$
\Delta_\ell(T)=
\left[
\frac{\mathcal L_{\ell,0}\widetilde T-
 \widetilde{\bar{\mathsf H}_\ell T}}p
\right]\in\overline R/V.
\tag{1542.27}
$$
分子确可除 $p$；改动两个允许提升只改变 $V$，故该类良定义。由实际 (1542.22) 得
$$
\boxed{\quad
\mathfrak c_{\rm ord}(\bar{\mathsf H}_\ell T)
-\overline{\mathcal L}_{\ell,0}\mathfrak c_{\rm ord}(T)
=
\Delta_\ell(T)-2[\mathcal S_\ell(T)]
\quad\text{于 }\overline R/V.
\quad}
\tag{1542.28}
$$
这条式保留整个实际 first-$p$ 运输。原整 Hecke 矩阵的未知 $p$ 位不是被设为零：在本商中它乘的恰是原 $V$，所以按显示商严格消失。若要恢复 $P/p^2P$ 内的完整矩阵，这些 $p$ 位仍须保留。

也可用 (1542.25) 将同一问题写成普通高权 Hecke 相容的子格问题。两种写法是同一个实际 $\Omega$ 的两种物理归一，不是两个可独立选择的首 $p$ lift。

## 8. 原 whole-MW 饱和子格与 I/pI：不得扩大允许改动

R1273 给同一实际格中的
$$
\mathcal R=\mathbb A^{\rm ev}/\operatorname{Ann}(Q),\quad
M^{\rm sat}\subset\mathcal R^2,\quad
\Phi:\mathcal R^2\xrightarrow{\sim}\operatorname{im}Q\subset\Lambda,
\quad
(M^{\rm sat})^*\simeq I.
$$
通过 R1273 (1273.6) 的实际余切 $h(z)$ 和 (1542.3)，令
$$
\mathcal M=
\mathcal D\,h(-d\,\Phi(M^{\rm sat}))\subset P,
\qquad d=\zeta-\zeta^{-1}.
\tag{1542.29}
$$
这是原全部 even-Hecke 行的真实饱和格；每个元素仍消去全部 MW。这里的格链确为同一实际模型：R1220 (1220.15–17) 以原 Hodge 图识别 $\operatorname{Lie}(\mathcal H)_{\rm new}=O\otimes_W\Lambda$，所以其 $-a$ 余切格是 $\operatorname{Hom}_W(\Lambda,W)$。该文 (1220.20) 的整完美型使 R1273 (1273.6) 的 $h:\Lambda\to H_{-a,\rm new}^{\rm cot}$ 为 $W$-同构，(1220.23) 保持 new；再接 R1219 (1219.11,14) 的同一 $\mathcal D$。

饱和逐层可见：若 $pz\in\Phi(M^{\rm sat})$，先由原 $\operatorname{im}Q\subset\Lambda$ 饱和得 $z=\Phi(w)$；$pw\in M^{\rm sat}$ 与 (1273.5) 给 $w\in M^{\rm sat}$。乘共同 $p$-单位 $-d$ 及两个真实 $W$-同构 $h,\mathcal D$ 保持饱和，故 $\mathcal M\cap pP=p\mathcal M$。没有改用曲线 Hodge 的环境饱和格，正方向 $\Omega_A$ 的额外 $\pi_0$ 仍保。

置
$$
V_{\mathcal M}=S(\mathcal M/p\mathcal M)\subset V.
\tag{1542.30}
$$
若两条 $\Omega,\Omega'\in\mathcal M$ 具有同一首中心，则
$$
\Omega-\Omega'\in p\mathcal M,\qquad
\frac{\nu(\Omega)-\nu(\Omega')}{p}\bmod p
\in V_{\mathcal M},
\tag{1542.31}
$$
并且全部 $V_{\mathcal M}$ 都由这样的改动实现。证明使用
$\mathcal M\cap pP=p\mathcal M$，不能只用 ambient 首中心满射。

因此对固定 $T\in V_{\mathcal M}$ 以及固定整参考 $\widetilde T$，允许的首 $p$ 分子是一个确定的仿射类
$$
T_{1,\rm ord}+V_{\mathcal M}\subset\overline R.
\tag{1542.32}
$$
参考多项式改变时仍按 R1538 的原公式同步改变这个类；不在此将它绝对化为无参考的标量。原 even-Hecke 稳定性使 (1542.20–28) 可以限制到同一族，不能把某一 deck 的系数另行选择。

(1542.29) 的对偶仍是原 $I$，其模 $p$ 对偶仍是 $I/pI$。本文没有将它嵌入 $\mathcal R/p\mathcal R$，没有删除 inactive 因子，也没有对不同剩余域因子各取不同的抵消系数。

## 9. 当前实际新增输入与下一口

已经付清的具体箭头是：

- 原 $P/pP$ 的准确两块首中心像，以及 $\nu:P/p^2P\hookrightarrow R_2$；
- 原 connected 根、literal $H$、实际 $c_{p,h}$、全部 Weil/六层返回给出的 $-2\mathcal S_\ell$；
- 同一 actual $\Omega$ 的 weight $2p+2$ ordinary 截面及 (1542.25) 的完整 mod-$p^2$ Hecke 关系；
- 原 whole-MW 格中允许改动精确为 $V_{\mathcal M}$，不允许以任意 $p\Omega'$ 清掉旧位。

仍未付的是该真实子格的全部 SS/CM/cusp principal parts、原 fixed-$P$ 的完整 Čech 配对，以及 R1473 的 $u_N+9v_N/4$ 或 R1273 的指定末行非包含。特别，(1542.10) 的单射和 (1542.28) 的源都不代替最后一个非零结论。

## 来源与核验

- R1205 (1205.3–4,15–17)、R1214 (1214.19–22)：实际两侧纯格、真实返回基与完整首中心。
- R1219 (1219.5–16)、R1220 §7、R1224 §§2、6：同一个实际余切 $W$-格及与原 Hecke/MW 的运输。
- R1273 §§1–5：实际 $\Phi,h,\mathcal D$、饱和 whole-MW 行、$I/pI$ 的准确对偶。
- R1488、R1491：物理 strict $p$-typical 坐标、全部系数整性和实际同源的第一 log 行。
- R1528 §§2–8：真 connected 核点、$\kappa_{\rm cyc}$、物理 bounded 标架与 pointed 差的范围。
- R1538 §§2–5：实际 ordinary 靶、严格算术惯性、完整 normal 展开与 trace；本篇另以 R1214 补齐正侧范围。
- R1018 §2、R1257 §§2–3：同一 connected-line normalizer、完整 norm/Weil 返回、物理 KS、六层 $r_0$ 与原 Hecke 规范。

全部为纸证，未运行数学程序。O2 已窄核 (1542.4–6) 的真实格像、(1542.13–19) 的根点比/Teich 因子/KS 尺度、(1542.24–26) 的完整 Hasse 消去和 Hecke 递推，以及 (1542.10) 的两次 $p$-线性检测；不把这些核验扩大为原末配对已经非零。

**根核验。** 回读 R1205、R1214 的完整首中心和 R1219 的真实格同构；用 R1220 实际 Lie/Hodge 图及 R1273 原饱和链核全部允许首 p 改动。R1488 的 strict log、R1528 的完整普通根比、R1257 的 KS/六层返回逐项对齐；(1542.24) 中 R_h 与两端 H 的消去在模 p² 保全部因子，递推的 Teichmüller 尺度未以整数幂替代。所有 SS/CM/pointed 主部和原 I/pI 非包含仍未由此支付。
