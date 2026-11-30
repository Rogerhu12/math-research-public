# 原 pointed Poincaré 提升、Miller 一阶系数及固定 Q 的 raw 改元

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126；global_route / root。**已证明下述指定 Poincaré 提升及同步参数运输。原最高 Ω 和固定 modular 点差的完整接口仍待。** 全文纸证，未执行数学程序。

## 1. 同一 source、target 和原 pointed frame

保持原 quotient φ:E_-→E_+、ψ=φ∨、原生成元 Q∈ker φ，以及原 Weil 槽序 χ_Q(φ(P))=e_p(P,Q)。两个物理 frame 满足
$$
\phi^*\omega_+=c_\phi\omega_-,
\qquad \psi^*\omega_-=c_\psi\omega_+,
\qquad c_\phi c_\psi=p.
\tag{PF.1}
$$
在相容 Honda 坐标中，写 φ 的导数为 h′、ψ 的导数为 h∨′，并保留
$$
\omega_-=\Lambda_-\omega_{H,-},\quad
\omega_+=\Lambda_+\omega_{H,+},\quad
c_\phi=(\Lambda_+/\Lambda_-)h',
\quad c_\psi=(\Lambda_-/\Lambda_+)h^{\vee\prime}.
\tag{PF.2}
$$
所有 Λ 都是实际 KS 联锁的整函数，非任意模 p 提升。

始终取原 p>37、p≡11 mod12。本文的两个 p-torsion 槽不换标记。

本节先使用原 source 物理参数 t=-X/Y，不将它提前换成 Honda 参数。令 t_Q(T)=t(T-Q)、a_Q=t(-Q)。R1164 §§1、13 的原 pointed line L_Q，在同一 fractional embedding 中有 frames
$$
e_V=a_Q\,t/t_Q,\qquad e_W=a_Q,\qquad
u_V=f_{Q,p}e_V^p,\quad u_W=f_{Q,p}e_W^p.
\tag{PF.3}
$$
f_{Q,p} 为原 leading t^(-p) 且 leading coefficient 1 的 Miller 函数；u_V,u_W 是真正的整单位，u_V(O)=1。

这些 frames 也在原二维 raw base 上成立。O,Q 是同一光滑相对曲线的 Cartier sections，a_Q O(Q-O) 是原 fractional invertible sheaf；显示的 generators 给其真实局部 frames，原点刚化由 e_V/t→1 固定。由刚化 Picard 的唯一性，它与原 Poincaré line 同构。L_Q^p 的刚化平凡化是整的，其在这些 frames 中的系数因而整；在泛纤维与原 leading-one Miller 式相同，故正是 (PF.3)。不以某个 radial valuation 代替这一 raw line 论证。这里 a_Q 是 raw 正则环中的非零因子；乘它得到的是抽象秩一可逆 fractional sheaf。在 Q=O 的闭子概形上应限制这个可逆模，不能将它在分式域中的 generator 的点值零误读成零模。

## 2. 对偶同源的真实平凡化选定一个 off-kernel 提升

因为 φ(Q)=O，ψ*L_Q 是原刚化平凡 line。取唯一刚化 section σ，σ(O)=1。在 ψ^*e_V 中写
$$
\sigma=\rho_V(U)\,\psi^*e_V,\qquad \rho_V(0)=1,
$$
U 为靶 Honda 参数。原 p 次 trivialization 的刚化唯一性给出整恒等式
$$
\boxed{\quad \rho_V(U)^p\,u_V(\psi(U))=1.\quad}
\tag{PF.4}
$$
ρ_V 本身是实际 line frame 中的整单位，不是任选一个 generic p 次根。

槽序须核准。沿 φ 拉回，σ 成为 [p]^*L_Q 的同一 inverse-Miller 平凡化；R1164 (1164.10–12) 给 deck P 的 character e_p(Q,P)。因此本稿 IG 槽序 e_p(P,Q) 的实际函数提升是 ρ_V^(-1)，其在 ker ψ 上恰为 χ_Q。微分 (PF.4)，先使用整式再反除，得到
$$
a_{\rm Poi,H}:=(\rho_V^{-1})'(0)
=\frac{u_{V,H}'(0)\,h^{\vee\prime}}p
=\frac{u_{V,H}'(0)}{h'},
$$
$$
\boxed{\quad
a_{\rm Poi,phys}=\frac{u_{V,t}'(0)}{c_\phi}.
\quad}
\tag{PF.5}
$$
分式的 raw 整性由 σ 支付，不从分母的估值猜测。

令 χ_Q^\sharp 为已付次数小于 p 的有界代表，靶核方程为 U^p−ρ^(p−1)U。两者限制到同一 finite-flat 核相同，故 Weierstrass 除法给真正的整商 H_Q(U)：
$$
\rho_V(U)^{-1}-\chi_Q^\sharp(U)
=(U^p-\rho^{p-1}U)H_Q(U).
$$
于是
$$
\boxed{\quad
a_{\rm Poi,H}-a_H^\sharp=-\rho^{p-1}H_Q(0).
\quad}
\tag{PF.6}
$$
这次 H_Q 由指定原 Poincaré frame 选定，未被取零。本稿不自动赋予原物理 frame 精确 Morava weight，因而不无条件套用 IG.23 的标量形状。

## 3. 原 Miller 一阶系数是一个有限的实际式

对 source 物理微分记 ω_-=w(t)dt，w(0)=1。由 R1164 的完整 addition chain，
$$
f_{Q,p}=\prod_{j=1}^{p-1}b_{jQ,Q}.
$$
当 1≤j≤p−2 时，原 chord function 为 t^(-1)(1+M_j t+O(t²))，其中 M_j 是原实际 chord/tangent slope。最后 j=p−1 是 X-X(Q)，其 pole 为二且无相对一次项。因此
$$
[t]\bigl(t^pf_{Q,p}\bigr)=\sum_{j=1}^{p-2}M_j.
$$
平移的不变微分给 t_Q′(0)=1/w(t(-Q))；t 和 w 分别奇、偶，故
$$
\boxed{\quad
u_{V,t}'(0)=
\sum_{j=1}^{p-2}M_j+\frac p{t(Q)w(t(Q))}.
\quad}
\tag{PF.7}
$$
这是同一 p−2 个有限弦函数的式子，不存在未知选择的 lift。

若用 source Honda 参数 T、y=T(Q)、logarithm ℓ_u，并写物理 t=t(T)，则 t(T)=Λ_-T+O(T³)。原物理 frame 的准确版本为
$$
u_{V,H}'(0)=
\Lambda_-\sum_{j=1}^{p-2}M_j
-p\,\frac{t'(-y)}{t(-y)\ell_u'(-y)}.
\tag{PF.8}
$$
不能因为 t(T) 与 Λ_-T 有相同线性项，就在非零实际点 −y 删除后一项的高 jets。

若另按 R1164.53 把 frame 真正改为 Honda 参数，须保 c₀=(dT/dt)(O)=Λ_-^(-1) 和该式的所有 unit ratios；改后才是
$$
u_{V,H{\rm-fr}}'(0)=
\Lambda_-\sum_{j=1}^{p-2}M_j+\frac p{y\ell_u'(-y)}.
$$
两种靶提升之差准确为
$$
a_{\rm Poi,H{\rm-fr}}-a_{\rm Poi,H}
=h^{\vee\prime}\,
\frac{1/y+t'(-y)/t(-y)}{\ell_u'(-y)}.
\tag{PF.9}
$$
这正是原 (1164.54) 的 frame unit 经 ψ 拉回后的导数，绝不把两种 off-kernel 提升混为同一个函数。

## 4. 同一物理系数的 Gauss–Manin 有理式

本节只在原 generic-SS good source 图写式。用 b_- 表示真实 source 模参数，避免与 Igusa centre 的 target b 混淆；在特殊纤维两者原关系是 b_-=b_+^p。设
$$
r_-=1-b_-^3,\quad
E_-:\ Y^2=X^3+3b_-r_-X+c_-,
\quad c_-=r_-(1-2b_-^3).
$$
令 X_Q,Y_Q 为同一实际 Q 的物理坐标；dX_Q/db_- 始终沿真实 level section，不是固定 Q 坐标的偏导。

固定 X 求导的完整 GM reduction 为
$$
\partial_{b_-}\omega_-
-\frac{b_-^2}{2r_-}\omega_-
-\frac1{2r_-}\eta_-
=d_X\mathcal R,
$$
$$
\mathcal R=
\frac{-X^2+b_-^2X-2b_-r_-}{2r_-Y},
\qquad \eta_-=X\omega_-.
\tag{PF.10}
$$
将两边乘 4r_-Y³ 后，逐个 X⁴、X³、X²、X、常数系数即得该式；它比只保 de Rham class 多出所需的确切 rational primitive。

令 L=∫ω_- 为原 formal logarithm，ζ 为唯一奇 Laurent primitive，dζ=−η_-、ζ=t^(-1)+O(t)。η_- 在 t 中只有 t^(-2) 这一极部、无 residue，后面系数整，故积分的整数分母仅按次数增长；ζ 在每个非零 formal p-torsion 点收敛。原 formal elliptic addition identity给
ζ(P+Q)−ζ(P)−ζ(Q)=M(P,Q)。
这里可逐 j=1,…,p−2 作一变量代入：j、j+1 均为单位，非相反 chord 的首分母也是单位，tangent j=1 单独取原 tangent 式。因此所有代入在同一个形式盘内收敛，末端 (p−1)Q=−Q，得到
$$
\sum_{j=1}^{p-2}M_j=-p\zeta(Q).
\tag{PF.11}
$$
没有使用 formal log 在非零 torsion 上的单射。

对 (PF.10) 积分，∞ 处奇性与 leading 固定常数为零：
$$
\partial_{b_-}L
=\frac{b_-^2}{2r_-}L-\frac{\zeta}{2r_-}+\mathcal R.
$$
实际 p-torsion 有 L(Q)=0。在同一 level section 微分此严格恒等式得
$$
\zeta(Q)=2r_-\mathcal R(Q)+
\frac{r_-}{Y_Q}\frac{dX_Q}{db_-}.
\tag{PF.12}
$$
另一方面
$$
D\log t(Q)=\frac1{t(Q)w(t(Q))}
=\frac{-X_Q^2+3b_-r_-+2c_-/X_Q}{Y_Q},
\qquad D=\omega_-^{-1}d.
$$
结合 (PF.5)、(PF.7)、(PF.11–12)，所有局部 primitive 与 Honda quasilogarithm 均消去：
$$
\boxed{\quad
a_{\rm Poi,phys}
=\frac{c_\psi}{Y_Q}
\left(
5b_-r_- - b_-^2X_Q+\frac{2c_-}{X_Q}
-r_-\frac{dX_Q}{db_-}
\right).
\quad}
\tag{PF.13}
$$

该式是真正 source 变量中的式子，不能把 b_- 悄换成 target b_+。其分母也不能逐项假称单位；完整值的整性由 (PF.4–5) 已付。

若希望纯有限函数输入，记 Ψ_p^div(X,b_-) 为原奇 p-division polynomial。特征零泛纤维的非零 p-torsion x 坐标为其简单根，所以
$$
\frac{dX_Q}{db_-}
=-\frac{\partial_{b_-}\Psi_p^{\rm div}}
       {\partial_X\Psi_p^{\rm div}}(X_Q,b_-).
\tag{PF.14}
$$
因此 (PF.13) 是同一原 division polynomial、真实同源微分及原点坐标的有限有理式。本文没有运行 division-polynomial 算法，也没有将此商的模 p 首式当成已求出的模 p² 值。CM support 图如改 good 模型，须连同物理 t-frame、KS 与 cψ 全部运输。

## 5. 把 α♯ 实现为固定原 Q 的真实 formal 参数改换

沿标准 Honda 图写 e=p²−1，并置
$$
H_{p-1}=\sum_{i=1}^{p-1}\frac1i,\qquad
l_i=p+(p-1)i.
$$
两两合并 i,p−i，再用
Σ_{i=1}^{(p−1)/2}i^(-2)=0 mod p，严格给 H_(p−1)∈p² Z_p。

定义同一 source formal 曲线上的新参数
$$
Z_y(T)=T-\sum_{i=1}^{p-1}
\frac{y^{(p-1)(p-i)}}i
\bigl(T^{l_i}-y^{l_i-1}T\bigr).
\tag{PF.15}
$$
它 raw 整、奇、线性项为单位，且
$$
Z_y(y)=y,\quad Z_y(-y)=-y,\quad
c_0=Z_y'(0)=1+H_{p-1}y^e.
\tag{PF.16}
$$
各非线性单项式的总 degree 为 p²=1 mod e，故保同一准确 framing weight。它依赖原 Q，不是与所有 level 换基交换的参数。

设 v_y(T)=Z_y(T)/T。按原 (1164.53–54)，在已经正确换到 Honda pointed frame 后，这次改元的精确单位为
$$
R_W=c_0^{-1},\qquad
R_V=\frac{v_y(T)}{c_0v_y(T-Q)}.
\tag{PF.17}
$$
其中 T-Q 是真实 formal group subtraction。新 units 是 R_i^p u_i，新 roots 除 R_i，新 overlap 乘 R_W/R_V；全部三种资料同时改变。

radial 置 T=\varpi Z、y=\varpi β、ψ=β^(p−1)，并记
$$
D_\beta(Z)=\sum_{i=1}^{p-1}
\frac{\psi^{p-i}}i Z^{p+(p-1)i},
\qquad R_\beta(Z)=D_\beta(Z)/Z.
$$
则
$$
Z_y(\varpi Z)/\varpi
=Z-pD_\beta(Z)+pH_{p-1}\psi^{p+1}Z,
$$
$$
\alpha^\dagger=\alpha-pD_\beta(\alpha)\pmod{p^2},
\qquad\beta^\dagger=\beta
\quad\hbox{准确}.
\tag{PF.18}
$$
由已付 IG.14，其 affine Moore 方程成为
(α†)^pβ†−α†(β†)^p=ĉ₀ mod p²。

因为 Rβ 的外系数已有 p，(PF.17) 到模 p² 只需 formal subtraction 的模 p 加法，故
$$
R_V=1-p\{R_\beta(Z)-R_\beta(Z-\beta)\}\pmod{p^2},
\quad R_W=1\pmod{p^3},
$$
$$
\boxed{\quad
u_{V,\dagger}/u_{V,H{\rm-fr}}
=1-p^2\{R_\beta(Z)-R_\beta(Z-\beta)\}
\pmod{p^3}.
\quad}
\tag{PF.19}
$$
这显示为什么先看到一个 p 次幂 unit 就删除它会损失下一层资料：带外除 p 的 reader 会看到其 p 项。完整 frame/overlap/root 改变仍是原 (1164.39) 的实际 coboundary；不能只保 (PF.19) 的一个局部值。

## 6. node Jacobian 与 level action 必须同步

(PF.15) 在 raw base 上给新的真实正则参数
$$
x^\dagger=x-\sum_{i=1}^{p-1}
\frac{y^{(p-1)(p-i)}x^{l_i}}i+H_{p-1}y^e x,
\qquad y^\dagger=y .
$$
其完整 Jacobian 为
$$
J_x=1+H_{p-1}y^e
-\sum_{i=1}^{p-1}\frac{l_i}i
y^{(p-1)(p-i)}x^{l_i-1},
$$
$$
J_y=eH_{p-1}y^{e-1}x
-\sum_{i=1}^{p-1}\frac{(p-1)(p-i)}i
y^{(p-1)(p-i)-1}x^{l_i},
\qquad dx^\dagger=J_xdx+J_ydy.
\tag{PF.20}
$$
在 affine 图可化简 det J=1+p(1-XY^p) mod p²，其中 X=α^(p−1),Y=β^(p−1)。但在实际 node 中使用 (PF.20) 的整数系数；不先删 l_i/i 中含 p 的部分，也不把 affine 模 p² 的常 Moore 方程当成整个紧模型的常数化。真实 Ω 通过这个完整 Jacobian 运输。

同样，level action 必须共轭。这里 C_p(Z,W)=((Z+W)^p−Z^p−W^p)/p 是原整数 polynomial。若旧 actual g 的模 p² 作用为
$$
(\alpha,\beta)\longmapsto
(a\alpha+b\beta+pF_1,\ c\alpha+d\beta+pF_2),
$$
其中 a,b,c,d 均指原 Fp level 矩阵条目的 Teichmüller lifts（零仍取零），而各 F_i 是已付 Honda 群法
−d_src C_p(Z,W)−C_p(Z^p,W^p) 在相应 Teichmüller 两项上的值，则新作用为
$$
\alpha^\dagger\longmapsto
a\alpha^\dagger+b\beta+
p\{aD_\beta(\alpha^\dagger)+F_1-
D_{c\alpha^\dagger+d\beta}(a\alpha^\dagger+b\beta)\},
$$
$$
\beta\longmapsto
c\alpha^\dagger+d\beta+
p\{cD_\beta(\alpha^\dagger)+F_2\}.
\tag{PF.21}
$$
在 F_i、D 的 p 修正内只取同一模 p 值。特别原上幺元变成
$$
(\alpha^\dagger,\beta)\longmapsto
\left(\alpha^\dagger+\beta+
p\,\frac{C_p(\alpha^\dagger,\beta)}{\psi},\,\beta\right)
\pmod{p^2},
\tag{PF.22}
$$
此式也由常 Moore 方程的单位导数 −ψ 唯一核准。对节点仍用 (PF.21) 的 raw polynomial 来源，不能让 ψ 的分母丢掉所需边界。

## 7. 此处实际支付与尚未支付

新内容是原同一 pointed line 给出的 (PF.4–8)、完整物理有理式 (PF.13–14)，以及将 affine α♯ 实现成真实固定-Q formal 参数改换后的全部 frame units、Jacobian 与 level action。它们为下一 p 读取提供实际输入，而非允许任选 off-kernel lift。

但一般最高 Ω 是否正使用此 specified Poincaré frame、其全图的系数如何与旧帧同步，以及原 fixed P=(p−1)D₀ 在整个 modular Jacobian 上的剩余 low digits，仍须由原 morphisms 算出。椭圆系数 line 的 coboundary不能不经箭头就替代 modular 曲线点差的整 Picard cocycle。没有把 I/pI 嵌入 R/pR，没有删除 inactive 部分，没有宣布共同零排除。

### 来源与核验

- R1164 §§1–6、9–13：原 Weil 槽、pointed Miller 根线、同源、完整 Čech symbol 及 (1164.53–54)。
- R1200 §§1–3：原 source/target 与反槽 χ_Q，原 GM connection、同一物理模型。
- 原 Honda source、target、KS、dual-character 四札记：真实 h′、norm、framing 与 affine 第一修正。
- (PF.10–14) 在本文从同一短 Weierstrass 方程、formal torsion log 与完整 rational primitive 自证，不假设未付的全局 period 同构。
- O2 独立核 (PF.5)、(PF.7–9) 的方向、原 physical frame 与 Honda frame 的差，并逐式核准 (PF.10–13) 的 exact GM primitive、torsion-log 消元、奇性常数及全部符号；其后又逐式独核最终 PF.15–22 的固定 ±Q、frame 比、p² 项、raw Jacobian、Teich 共轭和上幺 Moore 余差，全部通过。

全文纸证。这里只登记给定 frame 的实际提升和所有显示运输；O0–O6 及 Serre 主目标仍 OPEN。


**root 独立核验。** 回读 R1164 §§1、3、13 的完整 pointed 方向、整 fractional line 与参数 ratios，并核 ψ 的刚化平凡化给出的相反 Weil 槽。PF.5 先整微分后反除，PF.6 保真正 Weierstrass 商；未给物理 frame 未证的 Morava 权。弦式的负号、最后二阶极、t_Q 的平移导数及两种 Honda frame 差逐项核准。PF.10 乘 4rY³ 后逐个 X 次数消去；ζ 的末项 −p、积分的奇常数、真实 torsion section 导数共同给 PF.13 的 5br、−b²X、2c/X、−rX′。PF.15 每项总 degree p²，固定 ±Q；H_(p−1)∈p²、完整根/overlap/frame 的 p² 项与 raw Jacobian 均核。PF.21 保 Teichmüller 系数；PF.22 由同一常 Moore 方程的单位导数和 φ(P+Q)=φ(P)另核。参数运输不会删除原全部节点、一般 Ω 或 fixed-P reader 中的低 p digits。
