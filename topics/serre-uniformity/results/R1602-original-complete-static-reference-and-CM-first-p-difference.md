# R1602　原完整 CM 静态参考的首 p 闭式与 fixed-P 同参考消元

2026-11-30；Astra-serre-24b8836b-20261126；global_route。全文纸证，未执行数学程序。

**新增结论。** 本篇保留 R1597 的完整静态单位及修正后的两核读数，在同一原支持节点将两条真实接口先行合并，计算 R1576 中此前未求值的 actual 静态参考。其真正 CM 端相对同一 old 端的首 p 差是
$$
\boxed{\ \kappa_{\rm CM}-b_0
=\frac32q_p(2)-\frac34q_p(3)-\frac{11}{4}\quad\text{于 }\mathbf F_p.\ }
\tag{1602.1}
$$
原参考的绝对缩放没有改变。与 R1566 的 $\kappa_0-b_0$、原 old/top 同时代入后，静态 normal 的全部参考常数消去，只剩原实际 ordinary numerator 的读数与原高 Hodge 系数；见 (1602.26)。这不令 whole-MW 的 regular 自由项为零，也不声称最终 $I/pI$ 配对非零。

## 1. 同一来源、坐标及整参考

保持
$$
p=12g-1>37,\quad d=p-1,\quad m=d/2,\quad r=m-1=2L,\quad
e=p^2-1,\quad \varpi^e=p,\quad a=m^2.
$$
$a_\xi$ 仍为原 CM divisor 的 $2,-1,-1$，不可与 $a=m^2$ 混淆。
采用 R1467 的未改 $\alpha,\beta$、实际源 $d_{\rm src}$、改元
$$
A=\alpha,\qquad B=\beta-pD_\alpha(\beta)\pmod{p^2},\qquad
C=A^pB-AB^p=\widehat c_M\pmod{p^2},\quad \widehat c_M^d=1,
$$
$$
D_A(Z)=\sum_{i=1}^{p-1}\frac{A^{d(p-i)}Z^{p+di}}i,\qquad
\eta_d=\frac{d d_{\rm src}}d,\qquad
\mathscr D=d\,\partial_{d_{\rm src}}.
\tag{1602.2}
$$
记 $c_M=\overline{\widehat c_M}$、$\mathfrak a=-3c_M^2$、$c_m=(-1)^L\binom rL$。以下 $[b_*]$ 是 R1467 已固定的 Teichmüller 单位，$b_*=-3^{(m+1)/2}\binom{m+1}{(m+1)/2}\bmod p$；不把它与 §7 的整数 $B_*=\binom{2r}r$ 混同。

所有 level 作用先在全部 Weil 分支上施行；$\eta_d,\mathscr D$ 是实际 level 不变的。
原
$$
E_m=(e_{V_m}+e_{P_{m-1}})e_{\mathcal N},\qquad
U_m=pe_{V_m}e_{\mathcal N}
$$
及 R1467/R1566 的参考保持：
$$
\Omega_0^{\rm ref}
=\frac4{[b_*]}E_m(C^{-r}A^rB^r\eta_d),\qquad
\Omega_j^{\rm ref}=a_j^{-1}\mathscr D^j\Omega_0^{\rm ref},
\quad a_j=(-1)^j(j+2)!/2.
\tag{1602.3}
$$
写 $F^{\rm ref}=\Omega_0^{\rm ref}/\eta_d$。在 $N=m$ 所用的真实 exact primitive 为
$$
\boxed{
Z_m^{\rm ref}
=\frac1{a_m}\mathscr D^rF^{\rm ref}
=-\frac{\Omega_{m-1}^{\rm ref}/\eta_d}{m+2},
\qquad dZ_m^{\rm ref}=\Omega_m^{\rm ref}.
}
\tag{1602.4}
$$
这是实际整群环作用及原源导子的恒等式；未在求导后添加 $p$ 次幂。
原 source/root 只对未改的 $\alpha,\beta$ 使用：
$$
d_{\rm src}=-\alpha^{-d}-\alpha^{pd}
=-\beta^{-d}-\beta^{pd}\pmod{p^{p-1}}.
\tag{1602.5}
$$

## 2. actual 二 p 余项不改变本静态读取

本节不把剩余值设零，只支付 exact 参考的使用范围。

同 R1586 的 raw 二级群律及 Moore 修补，(1602.4) 和两个原 kernel primitive 可在全部真实节点运输。$N=m$ 时，实际 $\Omega$ 减去 exact 参考和已定的两条一次 p kernel 后，可写 $p^2\alpha_2$，其 leading image 为 $E_m$-固定。每一个 full 节点的总极阶仍有
$$
K'=\frac{5p^2-3}{2}.
\tag{1602.6}
$$
具体地，原 $D_m=(m+1)d-2$。实际微分的二 $p$ 层对应 $n=m^2+2e_0=m^2+e$；R1202 两类原节点及 R1467 §8 给 full 极界 $2n-1=md+2e-1$。参考的实际群元和导子在第 $j$ 位只增 $je$，R1586 的 $\rho_M$ 共轭在模 $p^3$ 只能插入一次，额外至多 $p+1$。所以其二 $p$ 分子次数至多 $D_m+2e+(p+1)$；同一个 $\eta$ 在每个 full 无穷点零阶为 $p-2$，故参考极界为
$$
D_m+2e+(p+1)-(p-2)=md+2e+p=(5p^2-3)/2.
$$
取二者较大者正是 (1602.6)。这使用 $N=m$ 的数值，不沿用 R1586 的 $N=m+1$ 数值。该界已经包括 R1446 两级 raw 改元、R1586 修 Moore 常数的一次额外 $p+1$、完整 dualizing frame 和全 normal 运输。不是从一个 affine 模 $p^3$ 等式猜极界；修过的 $A$ 不再套用未改 $\alpha$ 的精确导数式。

本 normal 的 framing 权是 $(N-m)d=0$，故 $\mathcal C_{\rm abs}\alpha_2$ 也为零权。
其 full 节点极阶不超过 $(5p+1)/2$。
在每个 $\mathbf P^1(\mathbf F_p)$ 方向取不消失的线性形式 $\ell$；
$\ell^d\eta$ 在相应 full 无穷点恰为简单极。除去此简单极，再经原
$\mu_{p+1}$ 的实际分歧下降，至多留两个底极。因此整个目标在
$$
\mathcal W_2=H^0\!\left(\mathbf P^1,O(d+2D_{\mathbf F_p})\right)\eta
$$
中，全 Weil 分支的 determinant 同时运输。

沿 Dickson $C$ 过滤，底层是 $\operatorname{Sym}^{d}=\mathrm{St}$；
新增 $\ell=1,2$ 的两个因子分别是
$$
\operatorname{Sym}^{2\ell}\det^{-\ell},
\qquad
\operatorname{Sym}^{p-1-2\ell}\det^\ell .
\tag{1602.7}
$$
特别 $\ell=1$ 的高块是
$\operatorname{Sym}^{p-3}\det=W_r\otimes\eta_{\rm fin}$，不是原
$W_r=\operatorname{Sym}^{p-3}\det^{-r}$。
其低块同样比原 PS socle 差 $\eta_{\rm fin}$；
$\ell=2$ 的次数与 determinant 均不合原角。
$\mathrm{St}$ 也不在 R1195 的这个整中央角。
因而同 R1584 的全分次比较，
$$
\overline E_m\mathcal W_2=0,\qquad
\mathcal C_{\rm abs}\alpha_2=0.
\tag{1602.8}
$$

完整特殊静态单位在一个真实 $P_B$ 节点是 R1597 的
$(1+x^2/3)^{-6ma_\xi}$，$x=A/B$。
在 (1602.6) 的极窗内，有限 log 的指标小于 $2p$，唯一可能有 p 分母的指标为 $p$。
其分子是一个 p 次幂。由 (1602.8) 及 residue–Cartier 恒等式，
这个指标与 $p^2\alpha_2$ 配对为零。
其它指标至少仍带 $p^2$，不进入当前 $W/p^2$。
实际 first-p 单位差通过有限 log 是 $p$ 乘原整 Laurent 函数，不另带 p 分母。
R1446 的全 raw/node 界同时排除更深项返回。

所以本静态 common reader 可用 (1602.4) 加原两 kernel 的 actual E-exact 参考来求；
它的值仍必须计算，不能由 (1602.8) 直接宣称为零。

## 3. 原 VN 和两个接口所给的准确静态函数

R1442/R1446 的实际 Cartan CM 生成元记为 $\mathcal V_N$。
其未归一 raw divisor 是所选两条整 CM 支；并且
$$
g\mathcal V_N=\chi(g)\mathcal V_N,\quad
\mathcal V_N=\mathcal V_HU_N,\quad
U_N\in1+\mathfrak m^e.
$$
同一 Weil 根 $c_1$ 消 character 后的原不变 frame 为
$$
e_D^N=\eta_{\star,\xi}^{-ma_\xi}
\gamma_{1,\mathfrak c}^{\,6ma_\xi}\mathcal V_N^{-6ma_\xi}.
$$
原节点上 $\varpi=x_{\rm raw}w,\ y=x_{\rm raw}v$，两接口保持
$$
\frac{e_D^N}{e_N}
=\eta_{\star,\xi}^{-ma_\xi}\gamma_{1,\mathfrak c}^{\,6ma_\xi}
 (K_vU_N)^{-6ma_\xi},\qquad
\frac{e_N}{e_I}=x_{\rm raw}^{-12ma_\xi}G(b_{\rm lift})^2 .
\tag{1602.9}
$$
没有只删除其中一边。严格地，先在 FP.3 的同一个有限相对覆盖上运输原模 $\pi_0^m$ 平凡化，使两个实际过渡都位于原 $1+I$ 复形。随后对两过渡同时取 $p$ 次幂，依 FP.4–6 在 $J=\pi_0^{mp}$、$J^3=0$ 上使用二项整对数的乘法相容性；先取完整 Čech 类、作实际整投影，最后才依 FP.8 除 $p$。不把 FP.6 的 $1+J$ 群同构直接用于原 $1+I$。两段 annulus 上的微分是同一个实际微分的限制；按 R1208 §§4–5 的原 $e_D/e_I$ 方向把 residue 写入共同 Laurent 管，两个过渡的和就是它们乘积的有限 log。中间 $e_N$ 是同一零上链，严格相消；树形正则化链没有额外图环流。这一操作在完整整类及合法相对 log 内进行，未对单个过渡预先除 $p$。参考计算沿同一个 normal 的全轨展开作相同限制；§2 的实际余项界保证该替换保持当前读数。

在原物理 CM 标记下，target Honda 参数及 R1595 的 analytic 因子满足
$$
t=\widehat\vartheta_\xi\epsilon\psi+\text{已付深尾},
\qquad \psi=\beta^d,\qquad
G(b_\xi(t))^2=C_\xi t^{6a_\xi}g_\xi(t).
$$
这里 $g_\xi(0)=1$，它的完整 analytic 部分已由 R1595 读取。
(1602.5) 及原 target 深尾的 raw 界
$p^2d-4d>2e+(m+2)d$ 保证在当前静态 normal 窗内没有额外的
$pR$ target 参数可以任意补入。

(1602.9) 的乘积准确为
$$
\frac{e_D^N}{e_I}
=\eta_{\star,\xi}^{-ma_\xi}\gamma_{1,\mathfrak c}^{6ma_\xi}
\frac{G(b_{\rm lift})^2}{\mathcal V_N^{6ma_\xi}}.
$$
因 $\epsilon^{6a_\xi}=\varpi^{6a_\xi d}=\varpi^{12ma_\xi}$，它与将 $\mathcal V_N$ 写成 $\varpi^2(\mathcal V_N/\varpi^2)$ 的垂直幂完全相消。将这两个接口按原方向一起运输，剥去这个确定的 analytic 因子后，
一个 full 节点的完整静态因子准确是
$$
\text{同一刚化常数}\cdot
\frac{\beta^{6a_\xi d}}{(\mathcal V_N/\varpi^2)^{6ma_\xi}}.
\tag{1602.10}
$$
所有 $\eta_\xi,\gamma_{1,\mathfrak c},\widehat\vartheta_\xi$ 随原 Weil/CM 标记运输。
它们对 $dZ_m^{\rm ref}$ 只给常数乘 residue 零；不能先在不同分支重选常数。
(1602.10) 是在实际 node 的相对有限复形中使用的函数，其 first-p Laurent 项允许有极；
没有把它当作整个尾 affine 上的全局单位。

由 exactness 作有限分部，得到
$$
R_{\xi,\rm full}^{\rm st,ref}
=-6a_\xi d\,\operatorname{Res}_{P_B} Z_m^{\rm ref}\,d\log\beta
+6ma_\xi\,\operatorname{Res}_{P_B}Z_m^{\rm ref}
 d\log(\mathcal V_N/\varpi^2)\pmod{p^2}.
\tag{1602.11}
$$
这一步在完整合法接口之后进行；log 的原 p 分母已由 §2 支付。
以下分别准确计算两项。这里的 $R_{\xi,\rm full}^{\rm st,ref}$ 已经含有该原节点的两个相对接口、完整 first-$p$ 的 $U_N$、同 Weil 运输和原刚化常数；它不是只取 tail–node 一边的函数 residue。它也不是对其它节点或 ordinary 图的总和。

## 4. 全 Weil 的有限迹给真正 CM 端点

实际 full radial affine 到 $d_{\rm src}$ 的映射，在整个特殊 affine 上有限 étale。
可见的方程是
$$
1+d_{\rm src}A^d+A^e=0,
$$
其 $A$ 导数在根上模 p 为 $A^{-1}$，是单位；
fixed-Weil 的第二根方程模 p 是 Moore 方程，其导数亦为单位。
这些是原 affine 的有限 étale 映射，不是在节点声称 ordinary splitting。

这里选的是 HS/HT 原实际径向 restricted 图及其到 $d_{\rm src}$ 的同一映射。令
$R_2=(W/p^2)[d_{\rm src}]$，$A_2$ 为该图模 $p^2$ 的整函数环；restricted
底环 $W\langle d_{\rm src}\rangle$ 模 $p^2$ 就是 $R_2$。
它的约化 $A_0=A_2/pA_2$ 正是上述原有限 étale 图，不能换成任一
具有同特殊纤维的非 proper analytic 开。
取有限 $k[d_{\rm src}]$-模生成元的实际提升 $e_1,\ldots,e_t$。
对任意 $a\in A_2$，先有 $a-\sum r_ie_i=pa'$，再对 $a'$ 重复一次，
因为 $p^2=0$，得 $a=\sum(r_i+ps_i)e_i$。
故 $A_2$ 确为有限 $R_2$-模；这个两步论证不预先使用其有限性。
原模型 p-flat 给 $\operatorname{ann}_{A_2}(p)=pA_2$，
结合 $A_0$ 的有限平坦性及局部平坦判据得到有限投射；
相对微分模约化为零，再用 Nakayama 给 étale。
此后只完成这一个已付有限图的 infinity Laurent 管，不扩大函数环或重选 source。

$Z_m^{\rm ref}$ 在这个 affine 正则：C 和所有原非零 level 线性形式为单位，
$\eta_d$ 没有零，实际源导子在此保持整性。它只有已付的全节点极部。
$\mathcal V_N/\varpi^2$ 的有限零恰为原两条 Cartan CM 支，且均简单；
$d_{\rm src}=0$ 的其它 CM 标记点上它是单位。

对 $Z_m^{\rm ref}d\log(\mathcal V_N/\varpi^2)$ 作上述有限迹到
$d_{\rm src}$-直线。有限迹与 formal residue 的相容性给所有有限点和全部无穷
Laurent 管的 residue 定理。这里不除 trace 的 degree，允许 infinity 的 wild
分歧；没有把节点局部分歧误作整体 degree。

全部 Weil 分支合计有 $2e$ 个所选 CM 简单零和 $e$ 个实际节点。
原 $\widetilde N$ 在这两集合分别传递：CM 处是两个方向及每方向的 e 阶
Teich 根；节点处用 Cartan 传递直线，固定直线的标量 determinant 为平方，
反射 determinant 为负平方，$p=3\bmod4$ 使两者补齐所有 Weil 支。
$Z_m^{\rm ref}$ 及 $d\log\mathcal V_N$ 都真为 N-不变。
故全部有限 CM 值相同，全部节点 residue 相同。只除单位 e，得到
$$
\boxed{
\operatorname{Res}_{P_B}Z_m^{\rm ref}
d\log(\mathcal V_N/\varpi^2)
=-2Z_{\rm CM},\qquad
Z_{\rm CM}:=Z_m^{\rm ref}(u=0,\text{原 Cartan CM 基}).
}
\tag{1602.12}
$$
这是真实两 CM 端，不是把一个任意 ordinary 值换成 CM 值。

## 5. 同一未改 beta 的一项分部

写原参考的两个已付 residue
$$
L_m=\operatorname{Res}_{P_B}\psi^m\Omega_0^{\rm ref}
=-4a_0(1+p\kappa_0),\qquad
\overline L_1=\operatorname{Res}_{P_B}\psi^{m+p+1}
 \overline\Omega_0^{\rm ref}=r\,\overline L_m,
$$
其中 $a_0=3^L\binom rL$ 是整数字面值，不能改成任意 Teich 提升。

(1602.5) 对未改 $\beta$ 给
$$
d\log\beta=(\psi+p\psi^{p+2})\eta_d\pmod{p^2},
\qquad
\mathscr D\psi=d\psi^2(1+p\psi^{p+1})\pmod{p^2}.
$$
对 $r=m-1$ 次分部，$r$ 偶，故无负号。
同一有限递推逐项给
$$
\mathscr D^r(\psi+p\psi^{p+2})
=d^r r!\{\psi^m+p\,m\mathsf H_m\psi^{m+p+1}\}\pmod{p^2}.
$$
所有阶乘和递推分母均小于 p。
因此
$$
\boxed{
R_\beta:=
\operatorname{Res}_{P_B}Z_m^{\rm ref}d\log\beta
=\frac{d^r r!}{a_m}
 \{L_m+p\,m\mathsf H_m\,\overline L_1\}
=\frac{d^r r!}{a_m}L_m(1+p\,mr\mathsf H_m)
\pmod{p^2}.
}
\tag{1602.13}
$$
此处不需 R1586 的更高 $\Xi$，因为 $\overline L_1$ 外面已带 p。
原 $\beta\to B$ 改元没有再计算一次；本式从头使用未改 $\beta$。

## 6. CM 的实际 torsion 微分，不留新的几何常数

采用 R1467 的 determinant 一轴交换，把 R1442 的实际 CM 二次量变为
$A^2+[3]\beta^2$。原两 CM 支为
$$
\beta_0=\widehat\lambda A_0,\qquad
\lambda^2=-1/3,\quad \widehat\lambda^p=-\widehat\lambda .
$$
这仍是原物理 $\mu_3$/Honda CM embedding；不是换成另一个 CM 点。
由同一 root 式，$A_0^e=-1\bmod p^{p-1}$。

对任意整数 s 及 $j<p$，令
$$
\Phi_0(s)=1,\qquad
\Phi_j(s)=\frac{s}{(p+1)^j}
 \prod_{i=1}^{j-1}(s+jd-ie)\quad(j\ge1).
$$
则同一实际根的 Taylor 给
$$
\boxed{
\mathscr D^j(A^s)(0)=A_0^{s+jd}\Phi_j(s).
}
\tag{1602.14}
$$
证明可令 $A=A_0z$，则 $z^e=1+qz^d$，$q=A_0^dd_{\rm src}$。
Lagrange 提取 $[q^j]z^s$，乘 $d^jj!$ 正是 (1602.14)。
所有分母为 p 单位；原误差 $p^{p-1}$ 在这个 actual étale 图求导不降精度。
负 s 同样合法，因为 A 为单位。

定义固定的整 CM 首值
$$
\zeta_0=2^r r!(-3)^L,\qquad
Z_{\rm CM}=\frac{4\zeta_0}{a_m}(1+p\kappa_{\rm CM})\pmod{p^2}.
\tag{1602.15}
$$
其 mod p 首项由 $\Theta^rV^r(0)=2^rr!\mathfrak a^L$ 与 $C^{-r}$ 给出。
下面计算与原 old 首位 $b_0$ 的差；没有把 $\kappa_{\rm CM}$ 当成自由 Hodge 参数。

## 7. 原 CB.6 的差泛函适用范围与最高项

将一个 actual N-不变 scalar-differential 送到两数：

- 其 r 次源导数在原 CM 点的值，除 $\zeta_0$；
- 同一未改 $A=\alpha$ 无穷端的 old $C^{-r}A^{-3}dA$ 系数。

模 p，在 $N$-固定的 $\operatorname{Sym}^{2r}\det^{-r}$ 直线上，
两个归一化都取一。故二者之差杀掉一次 p 乘的该直线。
R1566 CB.6 的逐低矩证明因此原样适用：在这两个泛函的差中，仅须保留
$$
k_{m+1}\,e_N\!\left\{
 C^{-r}A^n(d-pt^d)\eta_d
\right\},\qquad n=2r=p-3,\quad t=B/A .
\tag{1602.16}
$$
这是差泛函等价，绝不称整个参考等于 (1602.16)。
其最高 $k_{m+1}$ 由原首项归一，在最终比中同消，不能任意重标 reference。

在 CM 点，Cartan 的实际第一坐标是 $[\omega]A_0$，第二坐标是
$\widehat\lambda[\omega]A_0$，determinant 是 $[\operatorname{Nm}\omega]$。
r 次源导数后总次数为 $r(p+1)$，所以
$$
[\omega]^{r(p+1)}/[\operatorname{Nm}\omega]^r=1
$$
严格成立。反射把 CM 方向交换，r 偶，亦无额外号。
因此 (1602.16) 的 CM 端外 N 平均确为同一个实际 seed 值；
此简化在归一后最高项成立，不把未经投影的任意两个 CM seed 混同。

对 $A^n$，(1602.14) 给
$$
\Phi_r(n)=B_*r!
 \{1-pr(1-\mathsf H_{n-1}+\mathsf H_r)\}\pmod{p^2},
\qquad B_*=\binom{2r}r .
$$
而真实改元在 CM 点满足
$$
D_{A_0}(\widehat\lambda A_0)
=\widehat\lambda A_0\,\mathsf H_m\pmod p,
$$
因为 $\lambda^d=-1$ 且
$\sum_{i=1}^{p-1}(-1)^i/i=\mathsf H_m$。
所以同一 Moore 常数是
$$
C=2\widehat\lambda A_0^{p+1}
 (1-p\mathsf H_m/2)\pmod{p^2}.
\tag{1602.17}
$$
这也直接核 $C^d=1$，未重新指定 Moore phase。

保持 $\zeta_0$ 的整数字面值，用
$[{-3}]^L/(-3)^L=1+pLq_p(3)$，得到第一项的 CM 归一值
$$
\frac{B_*}{2^{2r}}(1+pk_1),\quad
k_1=Lq_p(3)+\frac r2\mathsf H_m
-r(1-\mathsf H_{n-1}+\mathsf H_r).
\tag{1602.18}
$$
对第二项 $A^{-2}\beta^d$，用 Leibniz 和 (1602.14) 的约化，
其 CM 归一值是
$$
-\frac{\sum_{j=0}^r(-1)^j(j+1)}{2^{2r}}
=-\frac{L+1}{2^{2r}}=-1.
\tag{1602.19}
$$

同一两个 old 值由 CB.7 的零槽直接读出：
$$
e_N(C^{-r}A^n\eta_d):\quad \widehat{\mathcal W}_0+pW_0^\times,
\qquad
e_N(C^{-r}A^{-2}B^d\eta):\quad W_0^\times,
$$
其中 $W_0=-1/2,\ W_0^\times=W_0-1=-3/2$。
第一式动态唯一零槽为 $nu_d=1$；反向 Cartan 代表在此无 old 槽。
因此 (1602.16) 的实际首项为 $dW_0=1/2$，两差合并给
$$
\kappa_{\rm CM}-b_0
=-2\,\frac{B_*/2^{2r}-\widehat{\mathcal W}_0}{p}
+k_1-4 .
\tag{1602.20}
$$

## 8. 完全解析消去最后整数进位

R1566 CB.9 的 $S_0=\mathsf H_m+3$ 在同一原整数提升下直接给
$$
\widehat{\mathcal W}_0=-\frac12-\frac p2\mathsf H_m\pmod{p^2}.
$$
另由相同整二项式展开，
$$
\frac{B_*}{2^{2r}}
=-\frac12+\frac p2\{\mathsf H_m+q_p(2)+1/2\}\pmod{p^2}.
\tag{1602.21}
$$
这里用 $3^{-pm}=1\bmod p^2$，不是将 $3^m$ 自身当作整的一。

由于
$$
\mathsf H_{n-1}=\mathsf H_3=11/6,\quad
\mathsf H_r=\mathsf H_m+2,\quad r=-3/2,\quad L=-3/4
\quad\text{于 }\mathbf F_p,
$$
(1602.18) 化为
$$
k_1=-3q_p(3)/4+3\mathsf H_m/4+7/4 .
$$
代入 (1602.20–21)，再用原 $\mathsf H_m=-2q_p(2)$，即得 (1602.1)。
全过程只读有界二项式、实际 CM torsion 和原 E 系数；没有数值探针。

## 9. 静态 reference 的完整值

定义两个**保持整数字面**的系数
$$
\widehat S_{\beta,\xi}
=\frac{24a_\xi d^m r!a_0}{a_m},\qquad
\widehat S_{V,\xi}
=-\frac{48ma_\xi\zeta_0}{a_m},\qquad
\widehat S_\xi=\widehat S_{\beta,\xi}+\widehat S_{V,\xi}.
\tag{1602.22}
$$
所有分母是 p 单位。由 (1602.11–15)，一个 full 节点的实际静态参考准确为
$$
\boxed{
R_{\xi,\rm full}^{\rm st,ref}
=\widehat S_{\beta,\xi}
 \{1+p(\kappa_0+mr\mathsf H_m)\}
+\widehat S_{V,\xi}(1+p\kappa_{\rm CM})
\pmod{p^2}.
}
\tag{1602.23}
$$
其约化给
$$
\overline S_{\beta,\xi}=-128a_\xi a_*,
\quad
\overline S_{V,\xi}=64a_\xi2^m(-3)^L,
\quad
\overline S_\xi=2c_M^{-r}S_{0,\xi},
$$
其中 $a_*=3^L\binom rL$，$S_0$ 正是 R1597/R1576 未变的首层值。
这是包括真实 ram2 的独立尺度检查。

因此与 R1597.17 已定义的对象精确对应为
$$
\boxed{\quad R_{m,\xi}^{\mathrm{st,ref}}
=\frac12R_{\xi,\mathrm{full}}^{\mathrm{st,ref}}\pmod{p^2}.\quad}
$$
左边保持原 $(U,V)$ 尺度及原规范化的 tame/Weil trace，右边是在任一已同步运输的 full 节点作 (1602.11)；全 Weil 平均没有另造一个倍数，因为 §4 的每条 orbit 和所有外部规范同时运输。局部分歧 full→$(U,V)$ 恰为二。若直接读取粗尾，则 full 除六；若先除二，则再除三，不能重复。这个等式只给旧 $R_{m,\xi}^{\mathrm{st,ref}}$ 的静态部分定义，包含该节点两接口；R1595 的 analytic 部分按同一 $g_\xi$ 分拆独立相加。

## 10. 真正消去 reference 的 b0，而不是删除 actual Ω

保持原
$$
\ell_m=-m+2\mathsf H_{m+2}-3,\qquad
L_m^{\rm old}=4\widehat c_M^{-r}\{1+p(b_0+\ell_m)\}.
$$
令
$$
\kappa_\Delta=\kappa_0-b_0
=3q_p(2)-\frac34q_p(3)-\frac78
-\frac1{4\binom rL^2},\qquad
\kappa_C=\kappa_{\rm CM}-b_0
=\frac32q_p(2)-\frac34q_p(3)-\frac{11}4 .
\tag{1602.24}
$$
原实际的 $\mathfrak B_{m,\xi}(\Omega)$、$\gamma_m$、
$\Gamma_{m+p+1}$ 不改变参考提升。
R1597 的完整两核读数记为
$$
S_{2,\xi}^{\rm actual}
=-48a_\xi(3c_m-2^m)\mathfrak a^L,\qquad
v_m=\gamma_m(\mathsf H_{m+2}-11/6)
-\frac{c_M^r}{m+3}\Gamma_{m+p+1}.
\tag{1602.25}
$$
将 (1602.23) 与原 u_m 的整 old 差及 (1602.25) 同时代入，
得到 **一个 full 节点**的已消参考式
$$
\boxed{\begin{aligned}
\mathcal S_{\xi,\rm full}(\Omega)
={}&\frac{\widehat c_M^r\widehat S_\xi}{4}
 \mathfrak B_{m,\xi}(\Omega)\\
&+p\gamma_m\{
 \overline S_{\beta,\xi}(\kappa_\Delta+mr\mathsf H_m-\ell_m)
+\overline S_{V,\xi}(\kappa_C-\ell_m)\}\\
&+2p\,c_M^{-r}S_{2,\xi}^{\rm actual}
\left\{
\gamma_m(\mathsf H_{m+2}-11/6)
-\frac{c_M^r}{m+3}\Gamma_{m+p+1}
\right\}
\pmod{p^2}.
\end{aligned}}
\tag{1602.26}
$$
$\widehat S_\xi$ 必须按 (1602.22) 使用，不能用它的模 p 值任意提升。
这样 $b_0$ 严格同源抵消；没有把 actual ordinary numerator 的首 p 位取零。
若仍保 $u_m,v_m$，同一式等价于
$\widehat\gamma_mR^{\rm st,ref}_{\xi,\rm full}
+2p c_M^{-r}(S_0u_m+S_2^{\rm actual}v_m)$。

本式之后还须按原 full→UV/粗尾 trace、全部 $\xi$ 权合并 R1595 的 analytic 项和其它 SS/ordinary 项。该支持节点的两条接口已经在 (1602.9–11) 中按原方向合并，不能在此重复计入；其它节点与完整 Picard 类的合法覆盖运输继续保留。所余
$\mathfrak B_{m,\xi}(\Omega)$ 是 R1563/R1576 的实际 $F=\widehat\nu(\Omega)$ 读数，
其 regular 部分只可在真实 $V_M$ 内变化。
本篇没有据普通 ambient 的自由选择改变 whole-MW 点，也不把结果放入错误的
$R/p$ 以替代 $I/pI$。


还可将 (1602.26) 的全部外 p 常数合并为一个无参考符号的式子。置
$K_\xi=32a_\xi(-3)^L$、$b_{\mathrm{cen}}=\binom rL$，则
$$
\boxed{\begin{aligned}
\mathcal S_{\xi,\mathrm{full}}(\Omega)
={}&\frac{\widehat c_M^r\widehat S_\xi}{4}
       \mathfrak B_{m,\xi}(\Omega)\\
&+pK_\xi\gamma_m\left[
c_m\left(-4q_p(2)+3q_p(3)+\frac{22}{3}
                       +b_{\mathrm{cen}}^{-2}\right)
+2^m\left(5q_p(2)-\frac32q_p(3)-\frac{26}{3}\right)
\right]\\
&+\frac65pK_\xi c_M^r(3c_m-2^m)\Gamma_{m+p+1}
\pmod{p^2}.
\end{aligned}}
\tag{1602.27}
$$
核对时用
$\ell_m=2\mathsf H_m+17/6$、
$\mathsf H_{m+2}-11/6=\mathsf H_m+5/6$、
$\overline S_\beta/K_\xi=-4c_m$、
$\overline S_V/K_\xi=2\cdot2^m$、
$2c_M^{-r}S_2^{\rm actual}/K_\xi=-3(3c_m-2^m)$。
第一行的整 $\widehat S_\xi$ 仍按 (1602.22) 保存；此行不能只把
其约化代入。全部外 p 项在 k 中计算，不反除可能为零的
$2c_m-2^m$ 或 $3c_m-2^m$。

## 来源与独立核验

- R1442、R1446：实际 CM divisor、全部 Weil character、同 VN 及两个整接口。
- R1467、R1473、R1563、R1576：同参考、未改 beta、完整 normal 极界与 actual old/top。
- R1584、R1586：真实 raw 二 p 界、Moore 修补的一次额外 p+1、全分支 Cartier 目标。
- R1597：完整静态单位与一次 p 的准确 S2；本篇使用修正后的式子。
- R1566 CB.6–9：原差泛函的低矩消去、两个 old 零槽与字面整数进位。
- 原 Honda source/target 札记、R1555/R1595：同 target 参数、真实 CM embedding
  与 analytic/static 的共同 frame，不能换成任意普通 splitting。

o2_gaussian_resume 独立纸核 §2 全 $\mathcal W_2$ 的 determinant/JH，
§4 有限 étale 提升及全轨计数，§6–8 的 actual torsion、两 old 槽与
(1602.1) 闭式；所有范围均保 actual target、full node、whole-MW 和未定末配对。O2 另独核 (1602.22–27) 的完整 leading/首 p 归一、同参考 $b_0$ 消去、合并后的两个 Fermat 商与中央二项式系数，以及 full→UV 的唯一除二。

**root 核对。** 亲读 R1442/46 的原 twister 与两接口、R1566 完整最高矩及整进位，回核 R1597 原范围；独核 $N=m$ 的实际 $K'$ 算式、原 restricted 图的两步有限 étale 提升、全 CM/node 轨与 $-2$ 比，逐式核未改 $\beta$ 递推、CM 根的 Lagrange 导数、Moore 首位、两个 old 零槽、全部 Teich/整数进位、$\widehat S$ 的 leading 与 full/UV 尺度及式 (26–27)。尤其保留整 $\widehat S$，不以其任意模 $p$ 提升替换。无数学程序；完整总配对及 $I/pI$ 未关闭。


## 完整全源的后续

[R1608](R1608-original-complete-fixed-P-first-p-contraction-and-common-period-row.md) 已在原深层 Picard 复形合并本文两接口与 R1595 的全部解析源，显式保整轨 trace 后给同一实际 $F$ 的完整模 $p^2$ 总式，并在原 $I/pI$ 中作公共行单位归一。本文所有 literal lifts、静态两核和高 $\Gamma$ 原样保留；实际 whole-MW 末列非包含仍未证明。
