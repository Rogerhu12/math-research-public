# R1563：原 ordinary 分子的整 old 槽与固定 P 首 p 补偿读取

日期：2026-11-30。Astra-serre-24b8836b；global_route。

**已证明下列实际读取式；O0–O6 仍 OPEN，未达到课题 README 完成标准。** 对 R1542 的同一个纯格 \(P\)，原普通分子 \(F=\nu(\Omega)\bmod p^2\) 不仅给 R1546 的极部：它在同一真实节点上还给 R1467 的 old 系数 \(u_{N,s}\) 的一个显示整读取。配合 R1477 的 top 系数，原固定 \(P=(p-1)D_0\) 的未改商核读数中 \(u_N+9v_N/4\) 可用同一 \(F\)、原 Hasse/Hodge 有限 jet 和固定的 actual-\(N\) 参考代替。

这个结果须在 R1560 的全局参考及真正 Hecke 输入上用。它没有允许给 whole-MW 任添 \(pP\)，没有将 \(\nu_0\) 冒称为固定 P 的完整中层迹，也没有删除 CM/twister 或另一个节点接口。真正饱和 \(I/pI\) 的末列非包含仍需证明。

## 1. 原坐标、完整展开及两个不同的 torus 读取

保持
$$
p=12g-1>37,\quad m=(p-1)/2,\quad d=p-1,\quad
e=p^2-1,\quad k=(p+1)/6,\quad r_*=m-1,
$$
$$
\varpi^e=p,\qquad \pi_0=\varpi^2,\qquad
r(b)=1-b^3,\quad H=r^k\mathcal A,\quad\bar{\mathcal A}=A.
\tag{1563.1}
$$
\(\Omega\) 是原实际纯格 P 的一条整微分。在 R1538/R1542 的同一靶 ordinary 开，
$$
\Omega=\frac{\pi_0}{u_{\rm bnd}\mathcal A}
 \sum_{\ell=0}^{m-1}v^\ell\mathcal T_\ell(b)\,db
 \pmod{\pi_0p^2},\quad
v=\frac{\pi_0^{p+1}}{u_{\rm bnd}^2},\quad
u_{\rm bnd}^m=c_{\rm cyc}H\pmod{p^2},
$$
$$
F=\nu(\Omega)=\mathcal T_0,\qquad c_{\rm cyc}=-\kappa_{\rm cyc}.
\tag{1563.2}
$$
所有 \(\ell\) 均保留。此处的 \(c_{\rm cyc}\) 不是下面的 Moore 常数。

先取 R1546 的一个非 CM SS 点及同一个 full 节点
$$
qw=\varpi,\qquad q=0\text{ 为 tail},\qquad w=0\text{ 为 centre},
$$
$$
q=\varpi\alpha,\quad w=\alpha^{-1},\quad
C=\alpha^p\beta-\alpha\beta^p=c_{\rm M},\quad c_{\rm M}^{d}=1.
\tag{1563.3}
$$
最后一式只按 R1467.3–4 的同一标准框和 Weil 分支使用。物理框差全部留在下面的 \(\mathcal B_s,\vartheta_s,\widehat\tau_s\)，不重新归一为一。

同一 connected/opposite 两线上的 determinant-one Teichmüller 对角作用为
$$
q\longmapsto\widehat a q,\quad w\longmapsto\widehat a^{-1}w,\quad
u_{\rm bnd}\longmapsto\widehat a^2u_{\rm bnd},\quad
v\longmapsto\widehat a^{-4}v.
\tag{1563.4}
$$
它固定 Weil 根、\(\varpi,\pi_0\) 和相应真实 quotient 的 b 及六标记；不是只在特殊纤维作一个切向缩放。故 (1563.2) 中第 \(\ell\) 项的权恰为
\(\widehat a^{-2-4\ell}\)。因 m 奇，\(0\le\ell<m\) 这 m 个权互异。

这里要分清两个测试：

1. 本文读取的节点 monomial \(q^{Nd}w^2\,dq/q\) 权为 \(\widehat a^{-2}\)，故只看 \(\ell=0\)。
2. R1453 在无支撑节点的完整未加权测试是
   \(f_0=\log(G_0(b_0)^2/F_s)\)。对角群同时固定节点和核线 0，故这个真正 cochain 及其 residue 测试不变；它选的是
   \[
   -2-4\ell\equiv0\pmod d,\qquad
   \ell=(m-1)/2.
   \]
   恰有 \(1+(p+1)\ell=m^2\)。

第二点不允许把整个 fixed-P period 写成 \(\nu_0\) 的一个裸 residue。本文先用第一点求出实际 normal 的系数，再代回 R1473 已付的真正中层测试。

## 2. W/p² old 系数确有意义

在原已固定的 \(qw=\varpi\) 中消去 \(\varpi\)，整节点是
$$
W[[q,w]]/\bigl((qw)^e-p\bigr).
\tag{1563.5}
$$
每个 monomial 用 \(q^ew^e=p\) 归约，可唯一写成 W 系数的、支撑满足
\(\min(i,j)<e\) 的完成级数。可先用 \(qw=\varpi\) 化为两轴级数，再按
\(1,\varpi,\ldots,\varpi^{e-1}\) 的 W 基展开；这同时证明唯一性。
系数累加时产生的 p 进位因而被保留，不把 \(q^ew^e\) 的字面系数随意读为零。

对 \(0\le N\le m-1\)，定义
$$
\mathfrak B_{N,s}(\Omega)
=[q^{Nd}w^2\,dq/q]\,\Omega\quad\text{于 }W/p^2,
\tag{1563.6}
$$
使用上述整 normal form。在 tail 表达中，同一槽是
\[
\varpi^{Nd}\alpha^{Nd-3}d\alpha.
\]
向上一个 p 的 old 项为
\(p\varpi^{Nd}\alpha^{Nd-3}d\alpha\)，也被同一个 W/p² 系数读取。

(1563.4) 表明不论 p 进位前后，所读权都为 \(-2\)，故其它
\(\mathcal T_\ell,\ell>0\) 不会进入 (1563.6)。这是一条实际有限群角色筛选，
不是先假设它们在节点无极。

R1546 已付每个 \(\bar{\mathcal T}_\ell\) 的极界 \(2\ell\)，以及原 raw
靶的深余
$$
t=\vartheta_s q^d+q^{L}\mathscr O_{\rm node},\qquad L=p^2d.
\tag{1563.7}
$$
ordinary 首 p 分子由 R1546 至多二阶极。本文所读的、归约前可能留下的
q 次数至多 \(e+(m-1)d\)。对函数代入、一次微分和至多二阶极，保守损失
\(4d\) 已够，而
$$
L-4d>e+(m-1)d\qquad(p>37).
\tag{1563.8}
$$
R1528 的有界根深余有相同余量。原余项可以有任意非负 w 次数；这里没有
假设它们仅含 \(w^e\) 的幂。在模 p² normal form 中最多可归约一次
\((e,e)\) 而仍留下非零 p 位，故 (1563.8) 排除所有此类余项。

普通展开中的 p² 尾从 \(w^{2e+2}\) 起。要降到本槽的 \(w^2\) 必须归约
两次，仍含 p²，故不影响 (1563.6)。这个论证在实际节点中进行，不从
punctured ordinary 上的 p² 同余无条件推整节点同余。

## 3. 保留字面 H0 的 explicit old reader

取 R1477/R1511 的同一个实际靶与物理 Hodge 图
\[
b=\mathcal B_s(t),\qquad \mathcal B_s(0)\text{ 为原未分歧 CM lift},
\qquad \vartheta_s\in W^\times .
\]
记
$$
H_s(t)=H(\mathcal B_s(t)),\quad
H_{0,s}=H_s(0)/p\in W,\quad
H_{1,s}=H_s'(0)\in W^\times,
$$
$$
C_s(t)=\frac{H_s(t)-pH_{0,s}}{H_{1,s}t}\in1+tW[[t]].
\tag{1563.9}
$$
这里 \(H_{0,s}\) 是字面整数值，不能用剩余 s 或另选 Hensel 零点替换。
它正是 R1546 simple 槽中必须保留的同一个首 p 常数。

定义 \(\widehat\tau_s\) 为
$$
\widehat\tau_s^m=c_{\rm cyc}H_{1,s}\vartheta_s
\tag{1563.10}
$$
的唯一 Hensel 根，其剩余值取原 \(u_I/q^2\) 的首项。该根可能与只由
mod-p Hasse 方程得到的任一提升相差 p 单位；本文保留 (1563.10)，
不将这个差设零。对 ordinary 的原有界根，(1563.2)、同一初始根与 m
为单位迫
$$
u_{\rm bnd}=
\widehat\tau_s q^2 C_s(t)^{1/m}
\left(1+\frac{pH_{0,s}}{mH_{1,s}tC_s(t)}\right)
\pmod{p^2},
\quad t=\vartheta_s q^d
\tag{1563.11}
$$
至本文窗口。这是在原 ordinary 环的唯一根比较；深余的 node 运输由 §2
支付，不是另换 pointed off-kernel 代表。

对 \(F=\nu(\Omega)\)，置
$$
\mathcal G_s(F;t)=
\frac{d\,r(\mathcal B_s(t))^k\mathcal B_s'(t)}
 {\widehat\tau_sH_{1,s}}\,
 C_s(t)^{-1-1/m}F(\mathcal B_s(t)).
\tag{1563.12}
$$
它允许 p 倍的有限 Laurent 主部。把 (1563.11) 和
\(\mathcal A=H/r^k\)、\(db=d\,t\,\mathcal B_s'(t)dq/q\)
逐项代入 (1563.2) 的 \(\ell=0\) 项，得到
$$
\frac{\pi_0F\,db}{u_{\rm bnd}\mathcal A}
=w^2\mathcal G_s(F;t)
 \left(1-p\left(1+\frac1m\right)
 \frac{H_{0,s}}{H_{1,s}tC_s(t)}\right)\frac{dq}{q}.
\tag{1563.13}
$$
\(\vartheta_s,q^d,q^2\) 分别在 \(dt/H\)、\(\pi_0/u\) 中准确相消。
因此主读取式为
$$
\boxed{\begin{aligned}
\mathfrak B_{N,s}(F)
={}&\vartheta_s^N[t^N]\mathcal G_s(F;t)\\
&-p\left(1+\frac1m\right)\frac{H_{0,s}}{H_{1,s}}\,
 \vartheta_s^N[t^{N+1}]
 \left(\frac{\mathcal G_s(\widetilde T;t)}{C_s(t)}\right)
 \pmod{p^2},
\end{aligned}}
\tag{1563.14}
$$
其中 \(T=S(\bar\Omega)\)，第二行外已有 p，故只取其 mod-p 值。
第一行必须用完整 F，不能把已知 \(pT_1\) 或其极删掉。
\(\widetilde T\) 依 R1560 固定 W 基/系数提升；它在第二行的不同整提升无影响。

为核准旧尺度，mod p 且所需低次 \(<p\) 时，
\(C_s=L_s^{1-p}\)、\(H_{1,s}=h'(s)B_{1,s}\)，
KS 给
$$
\overline{\mathcal G_s(T;t)}
=\frac{d}{\tau_s}\,
\frac{r(\mathcal B_s(t))^{k+1}T(\mathcal B_s(t))}
 {h'(s)r_s}\,\Delta_H(t)L_s(t)^3 .
\tag{1563.15}
$$
因为 \(d=2m\)，(1563.15) 正恢复 R1199/R1477 的原 \(\gamma_{N,s}\)。
这也核准了 (1563.14) 的正号及因子二。

(1563.14) 是有限读取。即使 \(T_1\) 有二阶极，所用低局部数据只到
\(\mathcal B_s,C_s\) 的第 \(N+3\) 阶；\(N+3\le m+2<p\)，这些二项展开
的所有分母都是 p 单位。生成 F 的 R1555 高 Hodge 数据仍按原来源保留。

## 4. 两条纯核方向的 old 系数

使用 R1467 的同一 normal：
$$
D_N=(N+1)d-2,\quad
F_{r_*}=(\alpha^2+3\beta^2)^{r_*},\quad
H_N=\Theta^NF_{r_*},\quad a_N=(-1)^N(N+2)!/2,
$$
$$
f_0=C^dH_N,\qquad
f_2=(\alpha^{p^2}\partial_\alpha+\beta^{p^2}\partial_\beta)H_N,
\qquad \eta=d\alpha/\alpha^p.
\tag{1563.16}
$$
在所选 \(\alpha=\infty\) 支，
\[
\beta=c_{\rm M}\alpha^{-p}(1+\alpha^{-e}+\cdots).
\]
则
$$
[\alpha^{Nd-3}d\alpha]\,f_0\eta=a_N,\qquad
\boxed{[\alpha^{Nd-3}d\alpha]\,f_2\eta=0.}
\tag{1563.17}
$$

第一式来自 \(C^d=1\) 及 \(H_N\) 的首项。证明第二式时写 \(H_N\) 为
\(\alpha^{D_N-i}\beta^i\) 的和。第一导数项由 degree \(D_N+e\) 降 e 到
目标槽，只可能来自 \(i=d\)，或 \(i=0\) 的一次 \(\beta\)-展开修正。
后一项的 \(\beta\) 次数为零，故没有修正。前一项也不存在：
种子 \(\beta\) 指数在 \(0,2,\ldots,2r_*\) 中，且 \(2r_*<d\)；
每次 \(\Theta\) 仅把已有指数加 d，指数零不能由 \(\partial_\beta\)
变为 d。第二导数项的正 \(\beta\) 指数至少 \(p^2\)，不可能进入该槽。
这证明整个 f2 的 old 系数为零，不只证明最高项不在此处。

## 5. same-reference 的 old 常数与实际 u_N

令
$$
L_N^{\rm old}
=[\alpha^{Nd-3}d\alpha]\,\Omega_N^{\rm ref}\in W/p^2
\tag{1563.18}
$$
是 R1467.24 的同一 actual-\(N\) 参考，在真实 PF 参数/frame/node
全部运输后的固定系数。其剩余为 \(4c_{\rm M}^{-r_*}\)。
不把这个数与 R1473 的 residue 常数 \(\kappa_0\) 混同。

参考还给一个准确递推。对未改 \(\alpha=A\)，R1467.8 为
\[
\mathscr D\alpha=\alpha^p(1+p\alpha^e)\pmod{p^2}.
\]
故对微分 monomial，
$$
\mathscr D(\alpha^j d\alpha)
=(j+p)\alpha^{j+d}d\alpha
+p(j+p+e)\alpha^{j+d+e}d\alpha .
\tag{1563.19}
$$
\(\bar\Omega_0^{\rm ref}\) 的 \(\alpha^{-e-3}d\alpha\) 槽为零，
这是 R1546.20 的同一 \(r_*<m\) 检查。一次加 e 的第二项因而不能影响
本 old 槽；再一次便含 p²。由
\(\Omega_N^{\rm ref}=a_N^{-1}\mathscr D^N\Omega_0^{\rm ref}\) 得
$$
\boxed{\quad
L_N^{\rm old}
=L_0^{\rm old}
 \left\{1+p\left(-N+2\mathsf H_{N+2}-3\right)\right\}
 \pmod{p^2}.
\quad}
\tag{1563.20}
$$
确切乘积为
\(\prod_{j=0}^{N-1}((j+1)d-2)/a_N\)；
其首 p 商是
\(-\sum_{j=0}^{N-1}(j+1)/(j+3)=-N+2\mathsf H_{N+2}-3\)。
所有分母至 \(N+2\le m+1<p\)。

保持 R1467.30–31 的原比较和同一选定的
\(\widehat{\widetilde\gamma}_{N,s}\)：
$$
[\Omega]_{N,\le1}=\varpi^{Nd}
\left\{\widehat{\widetilde\gamma}_{N,s}\Omega_N^{\rm ref}
+p\frac4{a_N}C^{-r_*}
  (u_{N,s}f_0+v_{N,s}f_2)\eta\right\}.
\tag{1563.21}
$$
取 (1563.6)、(1563.17) 的同一 old 槽，得到
$$
\mathfrak B_{N,s}(F)
-\widehat{\widetilde\gamma}_{N,s}L_N^{\rm old}
\in pW/p^2
$$
及实际解
$$
\boxed{\quad
u_{N,s}=\frac{c_{\rm M}^{r_*}}4\,
\overline{\frac{\mathfrak B_{N,s}(F)
-\widehat{\widetilde\gamma}_{N,s}L_N^{\rm old}}p}.
\quad}
\tag{1563.22}
$$
先比较整系数、确认 p 整除再除 p；没有对某个局部非整 summand 先除 p。
更换 \(\widehat{\widetilde\gamma}_N\) 的提升，(1563.22) 正好给相反的 old
补偿，实际 \(\Omega\) 不变。

原 top 系数继续使用 R1477.20：
$$
v_{N,s}=
\widetilde\gamma_{N,s}
\left(\mathsf H_{N+2}-\frac{11}{6}\right)
-\frac{c_{\rm M}^{r_*}}{N+3}\Gamma_{N+p+1,s}(T).
\tag{1563.23}
$$
\(\Gamma\) 的真实 \(\Delta_H L_s^{p+3}\)、\(L_{1,s}^p\)、actual CM lift
及首共振值均保留。没有用短 \(f_0^3\) 替代该高行。

## 6. 回到未改 beta 的真实 ordinary residue

令 \(h=m-N\)，并取 R1473 的未改真实商核 \(\beta_{\rm act}\)。
写
$$
\mathcal R_N^{\rm ref}
=\operatorname{Res}_\infty
 \bigl(\beta_{\rm act}^{dh}\Omega_N^{\rm ref}\bigr)\pmod{p^2},
\qquad
R_h^{\rm old}=
\operatorname{Res}_\infty
 \bigl(B^{dh}\omega_N\bigr)\in\mathbf k^\times .
\tag{1563.24}
$$
\(\mathcal R_N^{\rm ref}\) 是 R1473.5 的规定有限群读数；
它包含未改 \(\beta_{\rm act}=B+pD_A(B)\) 的准确 \(+h\) 项。
本文不再额外补第二次 \(+h\)。

去掉 (1563.21) 外层 \(\varpi^{Nd}\) 后的实际 normal 读数为
$$
\begin{aligned}
\mathcal J_{N,s}(\Omega)
={}&\widehat{\widetilde\gamma}_{N,s}\mathcal R_N^{\rm ref}
+p c_{\rm M}^{-r_*}
 \left(u_{N,s}+\frac94v_{N,s}\right)R_h^{\rm old}.
\end{aligned}
\tag{1563.25}
$$
代 (1563.22) 得不再含自由 old 变量的式子
$$
\boxed{\begin{aligned}
\mathcal J_{N,s}(\Omega)
={}&\widehat{\widetilde\gamma}_{N,s}\mathcal R_N^{\rm ref}\\
&+\frac{R_h^{\rm old}}4
 \left(\mathfrak B_{N,s}(F)
 -\widehat{\widetilde\gamma}_{N,s}L_N^{\rm old}\right)\\
&+\frac{9p}{4}\,c_{\rm M}^{-r_*}v_{N,s}R_h^{\rm old}
\pmod{p^2}.
\end{aligned}}
\tag{1563.26}
$$
第二行括号已在 pW，故 \(R_h^{\rm old}\) 只需原剩余值，任一 W 提升给
同式。第三行由 (1563.23) 完全确定。第一行和 \(L_0^{\rm old}\) 是
两个固定的有限 actual-\(N\) 参考读数，并非 actual \(\Omega\) 可选的参数。
(1563.20) 将所有 old 参考数归到 \(N=0\)。

因此 R1473 保留的 \(u_N+9v_N/4\) 现在有真实来源的有限 reader。
它包含 F 的实际 p 位、字面 \(pH_0\)、Hensel 根的一次 p 位和原
PF/frame/Jacobian。不能把右侧剩下的 universal finite reference 数
或全部 SS 和未经计算称为单位。

## 7. CM、全局参考与真正 whole-MW

本篇的 explicit 非 CM 式在每个相应原 full 节点逐一应用。
三个支持 CM 点须先使用 R1555 的真整换架
\[
u_b=z u_F,\quad H_b=z^mH_F,\quad
\nu_F=-z^2b^{-2}\nu_b,\quad b^3+z^3=1 .
\]
在同一 good \(E_F\) 图，分母为 \(u_FH_F\)，所以 (1563.9–14) 的局部
推导逐字使用 \(H_F,\mathcal S_\xi(t)\)，并将 \(r^k\) 替为一。
根仍取同一有向 bounded character 的原剩余值。此为换架后的同一 \(\Omega\)，
不在 CM 独立选择新 reference。所有有限 cover 的实际 ramification、
CM/twister 函数和两接口按 R1555、R1442、R1446 同时运输，不能只用一条
普通尾公式删除支持项。

现在取 R1560 的真正全局 \(\Omega_*\in P_+/p^2P_+\)：
$$
F_*=\widetilde T_e+p\widetilde{\mathcal R}_{\rm PP}(T_e),\qquad
F_a=\Psi_*(a)
=\sum_{N\le12p}a_N^{\rm H}\mathscr K_NF_* .
\tag{1563.27}
$$
右边保持实际 Hecke 的 finite expression、全部字面 kernel 和固定 W 基
提升。对 \(\Omega=\iota(ae_*)\)，(1563.14、22、23、26) 因而全由同一个
actual \(a\bmod p^2\mathbb A\) 读取。这里不再分别选各 SS 的 old 常数。

原 fixed-P 的合法总读取仍是已付 FP.8–10：
$$
\pi_0^{-m^2}
\left\langle
\frac1p\,dE_m
 \left[\mathscr L_p(g_{ij}-1)\right],\Omega
\right\rangle\pmod{p^2},
\tag{1563.28}
$$
\(g_{ij}\) 是原零多度线丛的整 transitions。
必须先取完整 Picard/Čech 类及整投影，再除 p。
在其原无支撑 ordinary 包的 normal 收缩中，凡原项使用
\(\mathcal J_{N,s}\)，现在准确代入 (1563.26)；
原源的 p 位、其它 source 次数、CM/twister、两接口均继续按同一
(1563.28) 求和。本文没有把该总类缩成单个 \(\nu_0\)-residue，
也没有用 R1199 已被 R1208 撤回的“CM 节点贡献全零”。

对真正 whole-MW，输入仍限制为
$$
a=-d_\zeta(Q^2r+Qs),\qquad (r,s)\in M^{\rm sat}
\tag{1563.29}
$$
的原整像，而非较大的 ambient 残核。
同一个首中心的两条允许 whole-MW 提升之差属于 \(p\mathcal M\)；
(1563.14) 对其差的响应准确由 \(V_{\mathcal M}\) 给出，
不允许把它扩大成任意 V。R1560 的换基保持
\(z_{j,*}-z_j\in pI\)，所以这些真实读取仍作用于同一个饱和 \(I/pI\)。

尚待证明的是 (1563.28) 在这个指定整子格上的末配对非包含，以及各
actual Hecke/源项的全和是否给所需非零类。本文已经消去的是该有限
收缩中额外的、先前只能逐盘保留的 actual old 变量；不是原 Serre 终门。

## 来源与纸核

- R1538、R1542、R1555、R1560：真实 ordinary 系数、同一全局参考、全部
  SS/CM/cusp 界与 actual Hecke 正则模。
- R1546 §§2–4：同一节点、全部 \(\ell\) 极界、raw 深余和字面 H0。
- R1467 §§2、6、8–9：未改 \(\alpha\)、actual-\(N\) 参考、同一 pure 两维
  核和 \(\frac94\) residue 比。
- R1473：未改商核的全部 normal 参考读数与准确 \(+h\)；R1477：同源
  \(\Gamma\) 与实际 top 值；R1511/R1516：实际物理初值和共振，未换 CM lift。
- R1453 §§1–3、R1018/R1196、fixed-P-next-p 札记：真正 connected-line
  cochain、完整 finite Picard 类与先投影后除 p 的次序。
- O2 逐项独核：torus 权与不同中层测试；(1563.12–14) 的全部号、因子与
  literal H0；f2 的 old 零槽；(1563.19–20) 的整数积及 harmonic correction；
  (1563.22、26) 的 old 解与未改 beta 配对尺度。

全文纸证，未执行数学程序，未新增有限素数窗口。


**根复核。** root 回读 R1467.30–34 的完整实际 normal、R1473.3–6 的未改 β 参考和 +h、R1477.12–20 的真实低/高 jet，以及 R1546 的 raw 深窗与 α^(−e−3) 零槽。逐式纸核 W/p² normal form 与一次 (e,e) 进位、全部 torus 字符、(1563.13–14) 的正负号/θ 因子/字面 H₀、f₂ 旧槽完整为零、old 参考的整数积、u_N 解及 (1563.26) 的全部尺度。低旧槽、真正 fixed-P 中层与 universal reference 常数分别保留；未由 ν₀ 单射代替总共链求值。
