# R1687　原 CM 线的完整首 p Fourier 系数与实际全局高权参考

2026-12-01。Astra-serre-24b8836b-20261126，global_route；O1 提供同标记 tame 二层的独立矩阵核。全文纸证，未运行数学程序。

本篇给原实际 CM 生成元的一条全局模 p² 恒等式。它不是把实际余切格换成全纯经典 theta：先以同一 literal Hasse 的 2p 次幂清除全部真实 p 倍 SS 极，再与一个明确的高权 CM 形式比较。所得商保原 SS 极、所有 fine 尖和 graph 标记。其首 p 差直接进入 R1678 的实际 Z 原函数，并可在 R1674 的真实 whole 测试中替换 CM 一端。

本篇不证明指定共同根处的最后楔积非零。非 CM 前驱的除 Hecke 值、完整 companion、实际 CM/SS/尖有限部，以及浅赋值分支中的原修正都保留。

## 1. 固定的原 CM 线、字符和两个不同的共轭记号

保持
$$
p=6k-1\equiv11\pmod {12},\quad p>37,\quad m=(p-1)/2,
\qquad K_0=\mathbf Q(\sqrt{-3}).
\tag{1687.1}
$$
固定 R575 的正 CM 嵌入以及同一个 p 进嵌入。对 α∈O_K 且 p∤α，写 red_p(α) 为其剩余类，α^c 为代数共轭。于是
$$
\operatorname{red}_p(\alpha^c)=\operatorname{red}_p(\alpha)^p,
\qquad
\theta_m(\alpha)=[\operatorname{red}_p(\alpha)]^{(p-1)m}.
\tag{1687.2}
$$
方括号只表示 Teichmüller 提升，绝不表示代数共轭。

这是 R348.4–5、R390.2/§2 与 R575.1 的同一个字符。因为 (p−1)m≡2 mod 3 且 m 奇，
$$
\theta_m(\zeta_3)=\zeta_3^{-1},\qquad
\theta_m(\sqrt{-3})=-1 .
$$
主元乘 ζ₃ 时 αε₃(α)θ_m(α) 的变化是 ζ₃·1·ζ₃⁻¹；乘 −1 时是 (−1)(−1)·1。因此
$$
\Psi_m((\alpha))=\alpha\epsilon_3(\alpha)\theta_m(\alpha)
\tag{1687.3}
$$
确实与理想主元的选择无关。R1212.CM1 的 bar 若解释为 red_p，则 CM3 完全保留；不得把该 bar 同后面的 α^c 混用。

R1212.CM2 选定的最高 CM 型恰为 m。令原 R1269 的本原 CM 向量为 g=ae，保持原 B(g,e)=1、qg=0、η=B(g,g)。使用同一个实际字典
$$
\mathscr I(z)=-d_\zeta\iota z,\qquad
\Omega_g=\mathscr I(g),\qquad
u_g=a_1\Theta_{\rm phys}(\Omega_g)\in W^\times .
\tag{1687.4}
$$
其中 −dζ 只是 R1685 所明确的原共同 W 单位，不换格。u_g 为单位：R1630 的真实 a₁ 对偶生成元是某个偶代数单位乘 e，故其在 g 上的值是该单位的 CM 特征值再乘 −dζ。

本篇不把 u_g 任意选成 1。若需要 a₁=1，可把整个物理/Abel 读数同时乘 u_g⁻¹；不能只缩 CM 一列而保持原 whole 系数不变。

## 2. 实际 good Hecke 系数的整 Teich 消去

R1257 §3.3 的 T_N 是 canonical 全组件的对应，经原 ∛4∈Q_p 的 cubic 同构运输到 X₁。故在 g 上，其特征值是 canonical 未扭 Ψ_m 的 a_N。这里不把它换成全局 Q 上 Ψ_mκ₄ 的特征值。

R1630.8 给
$$
a_N\Theta_{\rm phys}(\Omega_g)
=u_g[N]^{m+1}\zeta_6^{-j_0\epsilon_N}a_N(f_{\Psi_m})
\pmod {p^2},\qquad (N,6p)=1.
\tag{1687.5}
$$
对 N≡−1 mod 3，两边的 CM 理想和为零；对其余 good N，有 N≡1 mod 6，ε_N=0。因而下面逐理想合计没有丢 odd-return 相位：它在非零项上为 1，在另一类上乘零。

若 Nα=αα^c=N，则
$$
[N]=[\operatorname{red}_p\alpha]^{p+1},\qquad
(p+1)(m+1)+(p-1)m=p^2+1.
$$
于是有整等式
$$
\boxed{\quad
[N]^{m+1}\alpha\theta_m(\alpha)
=\alpha[\operatorname{red}_p\alpha]^2 .
\quad}
\tag{1687.6}
$$
设
$$
q_{p^2-1}(\alpha)=\frac{\alpha^{p^2-1}-1}{p}\in O_{K_p}.
$$
由 α=[red α](1+pv)，有 q_{p²−1}(α)≡−v mod p；等价地 [red α]≡α^{p²} mod p²。因此
$$
\boxed{\quad
\alpha[\operatorname{red}_p\alpha]^2
\equiv\alpha^{2p^2+1}
\equiv\alpha^3\bigl(1+2p\,q_{p^2-1}(\alpha)\bigr)
\pmod {p^2}.
\quad}
\tag{1687.7}
$$
首 p 的号为正。若误用 [red(α^c)]，第一项已变为 α(α^c)²，不能再使用 (1687.7)。单位条件已排除这个错误方向。

于是所有 good 指标上，实际归一化系数由同一个明确的理想和给出：
$$
\frac{a_N\Theta_{\rm phys}(\Omega_g)}{u_g}
\equiv
\sum_{N\mathfrak a=N}\epsilon_3(\alpha)\alpha^{2p^2+1}
\equiv
\sum_{N\mathfrak a=N}
\epsilon_3(\alpha)\alpha^3
\bigl(1+2p q_{p^2-1}(\alpha)\bigr)
\pmod {p^2}.
\tag{1687.8}
$$
各理想取同一个允许主元；乘 μ₆ 不改变右边。共轭理想也保留，故没有仅在一条复 CM 特征线上取值后省略另一项。

## 3. 高权 CM 形式及同一个完整 H₆ 向量

置
$$
K=2p^2+2,\qquad d=K-1=2p^2+1\equiv3\pmod6,
$$
$$
\Phi_d((\alpha))=\epsilon_3(\alpha)\alpha^d,\qquad
f_d(q)=\sum_{\mathfrak a}\Phi_d(\mathfrak a)q^{N\mathfrak a}.
\tag{1687.9}
$$
这与 R1554 §1 的同一 Eisenstein 整数 ideal theta 构造一致。导子为 (√−3)，故 f_d 是层 9、权 K、平凡 nebentypus 的 CM 新形式。其系数为有理整数，a₁=1；在 2,p 惰性，准确有
$$
a_{2n}(f_d)=-2^{K-1}a_{n/2}(f_d),\qquad
a_{pn}(f_d)=-p^{K-1}a_{n/p}(f_d),
\tag{1687.10}
$$
非整数下标取零。它支持 N≡1 mod 3。

这里必须重新在权 K 构造 tame 二旧向量，不能把权二的二旧系数字面沿用。令 h(τ)=f_d(exp(2πiτ/3))。支持条件给 h|T=ζ₃h；Fricke₉ 使 h|S 为标量。由 S²=(ST)³=−I 和 K 偶，标量同时平方、立方为 1，故 h|S=h。于是 h 的模三角色 ν 满足 ν(S)=1、ν(T)=ζ₃，和 R390/R1554 的权四角色相同。

在原宽六尖 R=q^{1/6}，取真实三个二商矩阵
$$
M_0=\begin{pmatrix}1&0\\0&2\end{pmatrix},\quad
M_1=\begin{pmatrix}1&3\\0&2\end{pmatrix},\quad
M_\infty=\begin{pmatrix}2&0\\0&1\end{pmatrix}.
\tag{1687.11}
$$
三者模 3 相同至中央 −I。将它们的 slash 向量同乘 2^{K/2}，准确得到
$$
F_0=f_d(R),\qquad F_1=f_d(-R),\qquad
F_\infty=2^Kf_d(R^4),\qquad
F_0+F_1+F_\infty=0 .
\tag{1687.12}
$$
最后关系由 (1687.10) 的 2 递推逐 Fourier 系数成立。F₀ 与 F∞ 在 R¹、R⁴ 两槽给单位三角矩阵，故这是真整秩二平面。

若 M_iγ=γ_iM_j，模 3 的 determinant −1 共轭使 ν(γ_i)=ν(γ)⁻¹；中央 −I 的影响由偶权消去。因此该平面是完整 mod-two 标准表示乘 ν⁻¹，保持 R575 的实际 graph 运输。T³ 交换前两向量并固定第三。原 H₆ 的对角三循环于是取唯一一条对应的整固定线，记其 a₁=1 生成元为 F_K。

该 a₁ 规范是整的：若 a₁ 在一个三循环特征线上模 p 为零，T³ 交换两条线且把 a₁ 乘 −1，就迫另一条线上也为零；这与 a₁(F₀)=1 矛盾。p>3 使全部有限平均整，故不发生新 p 分母。所选线取与原 Ω_g 同一个 graph 和自然 deck；所有其他 fine 尖均由同一矩阵运输，不能各自重标首系数。

若同一标记三循环按 F₀→F₁→F∞→F₀ 作用，则以原 graph 选定的 ζ_H∈{ζ₃,ζ₃²} 写，其规范生成元还可准确写成
$
F_K=F_0-\zeta_HF_\infty,\qquad
a_j(F_K)=a_j(f_d)-\zeta_H2^K a_{j/4}(f_d).
\tag{1687.12a}
$
这里 ζ_H 由原循环与正线固定，不是可重选的相位；反向循环同步共轭它。该式由 (F₀+ζ_HF₁+ζ_H²F∞)/(1−ζ_H) 和唯一关系直接化得。

由于 F∞ 只含偶指标，规范后 F_K 的所有奇指标恰为 f_d 的同指标。因此 (1687.8) 已与 F_K 的全部 good 系数严格对齐，包含一般复合 N。又由 (1687.10)，
$$
U_pF_K=0\pmod {p^2}.
\tag{1687.13}
$$
这是全级数结论，不只 a_p=0。所有其他 fine 尖的运输仍在同一三旧平面中；每个已归一旧向量的 p 倍系数都带 p^(K−1)，故该整除在这些尖也保持。

## 4. 全 SS 清极和所有 fine 尖的比较

H₁ 始终是 R1678.9 的字面物理 Hasse 截面，
$$
H_1=(d_{\rm T}e)^{p-1}s\mathcal A .
$$
在同一物理 Tate frame 的每个 transported fine cusp，其约化是 canonical Hasse 的展开 1。故
$$
H_1^{2p}\equiv1\pmod {p^2}
\quad\text{在每个实际尖的整 q₆ 环中}.
\tag{1687.14}
$$
即使某个整 literal presentation 本身尚未选作 graph-invariant，任意原 tame 运输 γ 都有 H₁^γ≡H₁ mod p；二项式展开给
$$
(H_1^\gamma)^{2p}\equiv H_1^{2p}\pmod {p^2}
\tag{1687.15}
$$
作为同权截面。因此本篇清极后的 graph/自然 deck 是实际的，不凭单个 q 展开重新规定。

令
$$
A_g=H_1^{2p}\Theta_{\rm phys}(\Omega_g)/u_g .
$$
其权恰为 K。R1630.11–12 保留原每个 SS 的 p 倍简单极；在同一横截面令 x 为 special SS 局参，则 \bar H₁=x·unit，而危险项为 p c/x。乘 H₁^{2p} 后，它在模 p² 中等于 p c x^{2p-1}·unit，因而全纯。这里没有移动原 literal H₁ 的零提升，也没有删掉 H(B_s(0))/p。

原 Θ 的其他有限点，包括三 CM，在 good frame 已无极。H₁ 为整截面，不引新极。原每个 fine cusp 的 Θ 均消失，H₁ 在该 Tate frame 为单位；所以 A_g 是同一完整 fine 曲线上的全纯 cusp 截面。全部边界由真实 Hasse/KS 与 R1630 已付极界给出，不把只在 ordinary 开集的分式宣称全局正则。

因此 A_g−F_K 属同一个模 p² 的全纯权 K cusp 模。以下可直接用该高权线丛的 q-expansion 单射；不需要也不使用对大 meromorphic 空间的 12p 检测。

## 5. 从全部 good 系数到全 q 恒等：原 new 条件不能省略

R1630.8、(1687.8)、(1687.12)、(1687.14) 给 A_g−F_K 的全部 (N,6p)=1 系数为零。两者处于同一个非平凡自然 μ₃ 角色，因此没有 3 的倍数指标。R1666 的真实 full-graph/fine-cusp 证明给 U_pΘ_phys=0 mod p²；配 (1687.14) 及 (1687.13)，两者的所有 p 倍指标也都为零。

故差只可能有偶数指标。在选定真 q₆ 尖，
$$
(A_g-F_K)|T^3=A_g-F_K .
\tag{1687.16}
$$
q-expansion 单射把该等式延到整张 fine 曲线。模 p² 单射先模 p 使用几何连通性，再在同一 p-flat cusp 模内除 p 一次；其余 Weil/细标记组件用原运输的尖，并非另加任意常数。

T³ 是纯 mod-two transposition。原 graph 与它的共轭生成全部 mod-two 群；再和 graph 合成，得到完整 mod-two×mod-three 群。于是差的自然 μ₃ 作用必须平凡。它原已在非平凡 μ₃ 特征中，且 ζ₃−1 为单位，所以差为零。

这一步正是 R1257 奇投影的原几何 new 来源；群论证明适用于此处已清极的权 K 模。没有仅由 good 系数相等，或仅由 a₁ 相等，直接宣布两截面相等。

因此得到实际全局恒等式
$$
\boxed{\quad
H_1^{2p}\Theta_{\rm phys}(\Omega_g)
=u_gF_K\pmod {p^2}.
\quad}
\tag{1687.17}
$$
在 ordinary 函数域中等价写为
$$
\Theta_{\rm phys}(\Omega_g)=u_gF_K/H_1^{2p}\pmod {p^2}.
\tag{1687.18}
$$
右边是实际 meromorphic CM 参考。由 (1687.17)，它的表面高分母在本模 p² 窗内准确降为 R1630 的原 p 倍 SS 简单极；不声称这些简单极为零。原 Ω_g 本原，所以 R1630.12 反而保证至少一处这样的极非零。

## 6. 同参考 Z_g 的完整 first-p 读取

使用 R1678 的同一个 W-线性参考 \mathcal Q 及 literal companion Θ_H。定义真正的整差
$$
c_j(g)=
\overline{\frac{
u_g a_j(F_K)-a_j\Theta_H(\mathcal Q\Omega_g)}p},
\qquad 1\le j\le p-1.
\tag{1687.19}
$$
分子逐项可除 p：由 (1687.17) 及 (1687.14)，它就是原
a_j(Θ_physΩ_g−Θ_H(\mathcal QΩ_g))。
并且这些 c_j 来自整个全局 holomorphic cusp 差
$$
\mathcal C_g=
\overline{\frac{\Theta_{\rm phys}(\Omega_g)
-\Theta_H(\mathcal Q\Omega_g)}p}
=(d_{\rm T}e)^{2p}\Theta_R(sZ_g).
\tag{1687.20}
$$
原 SS 极在两项中相同而相消；CM 和全部 fine 尖仍由 R1678 完整处理。不是仅拿一串形式系数选择任意全纯 lift。

令 \mathcal R_j=Pol∞(s⁻¹R^{j-p})，Π₀₂ 为原两 deck 投影。R1678.17–19 于是精确给
$$
\boxed{\quad
Z_g=\bar d_{\rm T}^{-2p}
\sum_{j=1}^{p-1}\frac{c_j(g)}j\,\Pi_{02}\mathcal R_j ,
\qquad
\mathfrak A_\star Z_g=\sum_{j=1}^{p-1}\omega_jc_j(g).
\quad}
\tag{1687.21}
$$
其中 ω_j 是 R1678 的同一个 CM 伴随核，不重标 y、β_src、q₆ 或 σ。F_K 在偶数、二层坏指标上的系数由 (1687.11–12) 的实际 graph 生成元给出；不以一个未经定义的坏 T₂ 代替。每列的三角 carry 全沿 R1678，不省前列对后槽的贡献。

这比只由 12p 检测声称某个 U(B) 可恢复更明确：CM 一端的全局 first-p 输入已经由明确 ideal theta、literal Hasse 和原固定 companion 给出。但 \mathcal Q、u_g 的实际规范必须同时保持，不能把参考中的首 p 位另选成零。

## 7. 前驱仍需要真实的除 Hecke 行

令 w 为 R1269 的原 CM 前驱，qw=g−ηe。对 N≡−1 mod 3 的 good 指标，原 odd Hecke 元可写 T_N=q s_N，s_N∈A^ev，模 Wa 的歧义保留。于是有整恒等式
$$
T_Nw=\chi(s_N)g-\eta s_Ne.
$$
由 R1630.8，
$$
\boxed{\quad
a_N\Theta_{\rm phys}(\mathscr Iw)
=[N]^{m+1}\zeta_6^{-j_0}
\{\chi(s_N)u_g-\eta a_1\Theta_{\rm phys}(\mathscr I(s_Ne))\}
\pmod {p^2}.
\quad}
\tag{1687.22}
$$
若 s_N 改为 s_N+ca，右边两项的 cηu_g 完全相消。故本式是指定原向量的值，而非一个非规范除法。N≡1 mod 3 时 T_Nw 仍在原负块，真实 a₁ 杀该块，所以该系数为零。

t=v_pη≥2 时第二项在本窗消失；t=1 时必须保留。即使 χ(T_N)=0，也不能由此算出 χ(s_N)：这里除 q 发生于原整代数，q 不是单位。本篇没有把 CM 一端的 explicit theta 任意外推到这一非 CM 前驱。

## 8. 进入真正 whole 楔积，并给出一个可单独消费 CM 端的实分支

保持 R1674 全部符号，
$$
\jmath_C=p^{-l}\Phi\mu(r_h),\qquad
\jmath_2=\Phi\mu(r_2),\qquad
b_0=p^l B_0,\ b_1=p^l B_1,\quad t=v_p\eta.
$$
其真实整式是
$$
\jmath_C=B_1g-B_0w+(\eta/p^l)L\jmath v,
$$
$$
\jmath_2=b_1g_2-b_0w_2+b_3g-b_2w+c_hL\jmath v+\eta L^3\jmath v .
\tag{1687.23}
$$
两向量都来自原饱和 whole 格。取原 derivative-killing 组合
Ω°=\hat u_C\mathscr I(\jmath_2)−\hat u_2\mathscr I(\jmath_C)。
其 g 系数是 \hat u_Cb₃−\hat u₂B₁。沿同一个 \mathcal Q，(1687.21) 可直接替换 R1678.24 中 \mathfrak A_\star Z_{Ω°} 的这部分；w,g₂,w₂,L\jmath v,L³\jmath v 的原值仍各保。

特别，\tau(\mathscr D\mathcal QΩ°)/p 始终在整个实际组合中先求和再除 p。式 (1687.23) 中本身被 p 整除的项，仍可能通过该完整除 p 行贡献；不能因它们对 \bar Z 的线性组合为零，就把它们从总 Ob 删除。critical/high Abel、真实 b_i 首位及 (1687.22) 的 η 修正也都保留。

有一个实际更强的分支可直接用 CM 单端。若
$$
l\ge2,\qquad t\ge l+2,\qquad v_p(c_h)\ge2,\qquad
\det\begin{pmatrix}B_1&-B_0\\ b_3&-b_2\end{pmatrix}\in W^\times ,
\tag{1687.24}
$$
则 (1687.23) 在 Λ/p²Λ 中化成该单位矩阵乘 (g,w)。这是因为 b₀,b₁、η/pˡ、c_h、η 所乘的全部其他端确属 p²Λ。因此 g,w 各自有真正 whole 提升模 p²；此处不是把任意 ambient CM 向量宣布为 whole。

在该分支，原共同根与其一次提升必须同时通过 Ω_g 与 \mathscr Iw 的真实两精度 Abel 测试。CM 一端的 first-p 值由 (1687.19–21) 代入 R1678.24 得到；另一端须用 (1687.22) 及它自己的完整 companion。R1685 的实际有理下降把最后条件写成
$$
D_gN_w-D_wN_g=0
\quad\text{在同一 }\mathbf F_p\text{ 结构中}.
\tag{1687.25}
$$
这里两行来自 R1685 的同一 Fp 张量，再在所列 W 向量上作标量扩张；不要求这套未经算术 α 规范的 g,w 各自给 Fp 数值。若 D_g=D_w=0，则还必须有 N_g=N_w=0，不能只保自动为零的楔积。N_g 只有在上述 whole 提升及共同首根使整分子可除 p 后才如此读取；不在 ambient 单列中提前反除 p。

浅分支 t=l+1、l=1 或 v_p(c_h)=1 不使用 (1687.24)。仍按 (1687.23) 的所有端进入完整 (1678.24)。本文给的是可直接代入指定楔积的实际 CM 全局源与准确分支，不把 theta 的非零、Z_g 的可恢复性或高 Wronskian 不恒零当成 (1687.25) 在指定根处不为零。

## 来源与审计边界

- R348.4–5/§3、R390.2/§2、R575.1及完整实际六层：字符的 residue 意义、主理想单位条件、canonical/κ₄ 的区别；R1212.CM1–3 的现行澄清保同一最高标签 m。
- R1257 §3.3及§§4–5、R1630.7–14：真实 good 对应、odd-return、原 a₁ 生成元、全部 p 倍 SS 极及 fine q-expansion；R1666 给全 graph 尖的 U_p 首 p 整除。
- R1554 §1、R390 §6：同一 ideal theta、模三角色及 tame 二层；(1687.11–12) 独立保完整权 K 与三个实际矩阵。
- R1678.9–24：实际 12d_T⁴、literal companion、唯一 Fermat primitive、全部 SS/CM/尖界、有限 Fourier 三角逆及同一个 I 内收缩。
- R1269、R1672/74、R1685：原 g,w、真实饱和 whole 两端、浅/深赋值及同一 Fp 楔积。原最后非零仍须由这些实际行继续证明。


**独立审计。** O1 全文核验；root 全稿终核，并亲回读 R348/R390/R575 的实际角色与六层、R1257 的 canonical 对应、R1630 的完整 Hecke/SS/尖输入、R1554 §1 和 R390 §6 的同一个 ideal theta 及 tame 二层、R1678 的同参考恢复。逐式手核 Teich 消去中的共轭与正号、权 $K$ 的三个矩阵和 $2^K$ 因子、全部 fine 尖的 Hasse 清极、纯 mod-two transposition 消去剩余偶指标、同一 companion 的前 $p-1$ 差，以及 (1687.24) 的每一真实 $p^2\Lambda$ 修正。式 (1687.25) 作为同一 $\mathbf F_p$ 张量作标量扩张，不把非固定的 $g,w$ 各自数值强称 $\mathbf F_p$。两导数同时为零仍需两余项为零。未新增数学程序，O0–O6 仍 OPEN。
