# R1270：原 period 理想的 socle 与两条实际 CM period 判据

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；global_route / root。

**已证明。** 本篇在 R1268 的同一个 actual $W$-Hecke 正则格内，将原 period 理想在每个剩余 Hecke 极大理想处的共同消失，准确转成一条真实共同特征线上的两个原 CM period：
$$
L(U)=0,\qquad L(\mathcal C_{\sigma_{\mathrm{coeff}}U})=0.
$$
这里 $U$ 是原负 high-PS 多项式输入，所对应的是同一实际较小 Lie deck；$\mathcal C_{\sigma_{\mathrm{coeff}}U}$ 是 R1229 的真实 $Q$ 输入，不将半线性 Cartier 独自写成线性算子。

为了用一个非零特征向量检测整条 socle，先作足够的有限未分歧系数扩张，使各剩余 Hecke residue field 都等于底剩余域。不扩域时，须要求两个泛函在整个 residue-field socle 上消失；一个任取向量的两个 trace 值不足以推出该结论。

本篇不证明上述共同消失不可能，不证明一般 $p$ 的最后 CM jet 可达，也不把新的测试特征向量换成原 whole-MW 族的第一槽。

## 1. 同一个实际整格、Hecke order 与完整原点

取 R1268 的全部原数据：
$$
p=12g-1=6n+5>37,\qquad
W=W(k),\qquad F=\operatorname{Frac}(W),
$$
$$
\Lambda=M_{\mathcal H,a,\mathrm{new}}
=X\oplus Y,\qquad
\operatorname{rk}_W X=n+1,\quad \operatorname{rk}_W Y=n.
$$
$X$ 是包含实际 CM Lie 线的自然负 deck，$Y$ 是自然正 deck。保留原完美对称型 $\mathscr B$、实际 $Q=T\Pi$ 及原完整
$v=v_{\mathcal H}\in\Lambda$。

由 R1268，同质的原 $a_1$ 提升 $\ell$ 有唯一 $\mathscr B$-对偶 $e\in X$，并且
$$
\Lambda=\mathbb A_W e,\qquad
X=\mathbb A^{\mathrm{ev}}e,\qquad
Y=\mathbb A^{\mathrm{odd}}e.
\tag{1270.1}
$$
这里 $\mathbb A_W$ 是 R1257 的原 good local Hecke 在 $\Lambda$ 上的实际整像，不是残余半单化。它已在同一 End 格中饱和，且被
$$
\mathsf T_N,\qquad
1\le N\le12p,\qquad (N,6p)=1
\tag{1270.2}
$$
整线性生成。

记 $q=Q\in\mathbb A^{\mathrm{odd}}$，置
$$
\mathbb K=\operatorname{Ann}_{\mathbb A_W}(q),\qquad
\mathcal R=\mathbb A^{\mathrm{ev}}/\mathbb K.
$$
则 $\mathcal R$ 是秩 $n$ 的有限自由 $W$-代数，且
$$
\mathcal R\xrightarrow[\ r\mapsto qre\ ]{\sim}Y.
\tag{1270.3}
$$
其原完美关联型及 trace 泛函为
$$
\beta_{\mathcal R}(r,s)=\mathscr B(qre,qse),
\qquad
\vartheta(r)=\beta_{\mathcal R}(r,1),
\qquad
\beta_{\mathcal R}(r,s)=\vartheta(rs).
\tag{1270.4}
$$
所以 $\mathcal R\simeq\operatorname{Hom}_W(\mathcal R,W)$。

始终将原完整对数写为
$$
v=xe+qye,\qquad
x\in\mathbb A^{\mathrm{ev}},\quad y\in\mathcal R,\quad
x_0=x\bmod\mathbb K\in\mathcal R,
$$
$$
I=(x_0,y)\subset\mathcal R.
\tag{1270.5}
$$
$y$ 在 $W$-格中本原已经付清；它不因此成为 $\mathcal R$ 的单位。下面的检测正保留这一区别。

## 2. 有限未分歧扩张与原格的保持

令
$$
\mathcal R_k=\mathcal R/p\mathcal R.
$$
这是有限维交换 Frobenius $k$-代数，可能含 nilpotents。其有限多个 residue fields 都是 $k$ 的有限可分扩张，因为 $k$ 是有限域。可取一个有限扩张 $k'/k$ 包含所有这些 residue fields，并相应取有限未分歧整数环扩张 $W'=W(k')/W$。

这个操作只扩张系数，不换 $\mathcal H$、原 $c_1$、原 CM 标记、$\pi_0$ 或 high-PS source。所有格和实际算子按张量积延伸，原 full-six 相位、Frobenius 置换及 Cartier 系数字典均保持。

特别，原 actual lattice 与各种饱和都正确基变换。确实，若 $N$ 在一个有限自由 $W$-模中饱和，其商为自由 $W$-模；张量 $W'$ 后仍无挠，因此 $N\otimes W'$ 仍为饱和交。对 R1268 的 $M^{\mathrm{sat}}$ 和 $I^{\mathrm{sat}}$ 应用此事实，得到它们与 $W'$-基变换相容。相应 annihilator 是有限自由模之间线性映射的核，也因平坦基变换而相容。

以下为简记将扩张后的 $W',k'$ 仍写成 $W,k$。于是
$$
\mathcal R_k=\prod_{i=1}^t R_i
\tag{1270.6}
$$
中每个 $R_i$ 是 residue field 恰为 $k$ 的局部 Artin 代数。记其极大理想为 $\mathfrak m_i$，以及实际 character
$$
\chi_i:\mathcal R_k\longrightarrow R_i/\mathfrak m_i=k.
$$
这里没有把 $R_i$ 替换为 $k$：其完整局部厚度仍保留。

## 3. 每个局部分量的真实 socle 特征线

原关联型在基变换及约化后仍完美。不同局部分量的乘积为零，因此它在每个 $R_i$ 上亦完美。设
$$
\operatorname{Soc}(R_i)=\operatorname{Ann}_{R_i}(\mathfrak m_i).
$$
关联型给
$$
\mathfrak m_i^\perp=\operatorname{Ann}_{R_i}(\mathfrak m_i).
$$
右边维数等于 $\dim_k R_i/\mathfrak m_i=1$，故
$$
\boxed{\qquad \dim_k\operatorname{Soc}(R_i)=1.\qquad}
\tag{1270.7}
$$
这是局部 Frobenius 代数的结论，不是模 $p$ 半单性。

取非零 $s_i\in\operatorname{Soc}(R_i)$，在其它局部分量置零。则对每个 $r\in\mathcal R_k$，
$$
rs_i=\chi_i(r)s_i.
\tag{1270.8}
$$
并且
$$
\vartheta_k(s_i)\ne0.
\tag{1270.9}
$$
若其为零，则由 (1270.8)，$\vartheta_k(rs_i)=0$ 对全部 $r$ 成立，与关联型完美、$s_i\ne0$ 矛盾。

经同一实际正则模 (1270.3) 定义
$$
w_i=q s_i e\in Y_k.
\tag{1270.10}
$$
它非零，且是全部 actual even-Hecke 的共同特征向量。反之，具有 character $\chi_i$ 的共同特征空间恰为这条线：在正则 $\mathcal R_k$-模内，其条件正是被 $\mathfrak m_i$ 杀掉。

只需检测 R1268 有效生成集合中的 even 指数。因此“共同特征”可以严格写为有限条件
$$
\mathsf T_N w_i=\chi_i(\mathsf T_N)w_i
\quad
\left(
1\le N\le12p,\ (N,6p)=1,\ N\equiv1\pmod3
\right).
\tag{1270.11}
$$
这些实际矩阵包括原 even inert 乘积，不偷换成一个未经比较的 split-prime 整 order。

## 4. 原 period 理想的逐 socle 等价式

以下所有 $x_0,y,v$ 都是 (1270.5) 的约化。由两 deck 正交、
$Q$ 自伴及 (1270.4)，准确有
$$
\begin{aligned}
\mathscr B(w_i,v)
&=\mathscr B(qs_ie,qye)
 =\vartheta_k(s_i y),\\
\mathscr B(Qw_i,v)
&=\mathscr B(q^2s_ie,xe)
 =\mathscr B(qs_ie,qxe)
 =\vartheta_k(s_i x_0).
\end{aligned}
\tag{1270.12}
$$
代入 (1270.8)，得
$$
\boxed{\quad
\mathscr B(w_i,v)
=\vartheta_k(s_i)\chi_i(y),\qquad
\mathscr B(Qw_i,v)
=\vartheta_k(s_i)\chi_i(x_0).
\quad}
\tag{1270.13}
$$
两个式子共用完全相同、已证明非零的尺度 $\vartheta_k(s_i)$。

设 $I_i$ 是 $I_k$ 在 $R_i$ 中的像。因为 $R_i$ 局部，
$$
I_i\ne R_i
\quad\Longleftrightarrow\quad
\chi_i(x_0)=\chi_i(y)=0.
$$
所以
$$
\boxed{\quad
I_i\ne R_i
\quad\Longleftrightarrow\quad
\mathscr B(w_i,v)=\mathscr B(Qw_i,v)=0.
\quad}
\tag{1270.14}
$$
这是一条原完整 log 的双读数判据。它不将 $w_i$ 称为原有理点的对数。

遍历各局部分量得到
$$
\boxed{\quad
I_k=\mathcal R_k
\quad\Longleftrightarrow\quad
\text{没有非零实际 even-Hecke 共同特征向量 }
w\in Y_k
\text{ 满足 }
\mathscr B(w,v)=\mathscr B(Qw,v)=0.
\quad}
\tag{1270.15}
$$
此处共同特征的范围是 (1270.11) 的真实有限完整集合。

## 5. 两个配对就是同一原 CM period

R1223 给原输入
$$
\mathscr T_- = b^2k[B]_{\le n-1}
\xrightarrow[\ U\mapsto v_U\ ]{\sim}Y_k.
\tag{1270.16}
$$
这是 high-PS 输入的“负”标签；其实际 Lie 向量处在自然正 deck $Y_k$，两个标签没有互换。令 $U_i$ 是 $w_i=v_{U_i}$ 的唯一原多项式。

原实际 Hodge 输入为 $h_U=\Pi v_U$。R1233 在同一主拟极化与 canonical Lie 商中给出
$$
\operatorname{ev}(h_U,v)=\kappa L(U),
\tag{1270.17}
$$
其中
$$
\kappa=-\frac{24\gamma^2\,2^m\nu(m+1)(m+2)}{A_1}\in k^\times,
\qquad A_1=A(1).
$$
$\gamma,\nu,A_1$ 都是原已固定的单位；没有重新刚化一个 CM 相位。$L$ 是同一个原 $b=1$ 分支上的线性泛函
$$
L(U)=[t^{m+1}]\frac{U(b(t))}{A(b(t))},
\tag{1270.18}
$$
其中 $t$ 为 R1229 / R1233 的实际 CM period 参数；亦可用 $Y=t^3$ 写成原 $[Y^{n+1}]$ 读数。

真实自然评价和 $P_{\mathcal H}$ 的固定杯积次序，至多差同一个
$\varepsilon=\pm1$。因为
$\mathscr B(v_U,v)=P_{\mathcal H}(\Pi v_U,v)$，
(1270.17) 精确给
$$
\mathscr B(v_U,v)=\varepsilon\kappa L(U).
\tag{1270.19}
$$
这里的 $\varepsilon$ 不是任取单位，且对全部 $U$ 共用同一个号。本篇只比较零性，故不需改变 R1233 已付的双重 $\varepsilon$ 消去。

令 $\sigma_{\mathrm{coeff}}$ 仅对多项式的外部系数施 $c\mapsto c^p$。R1229 的实际字典是
$$
Qv_U=v_{\mathcal C_{\sigma_{\mathrm{coeff}}U}}.
\tag{1270.20}
$$
Cartier 本身半线性，右侧的复合才为 $k$-线性。取更大有限系数域后也保留这一复合；不能只把原 $\mathbf F_p$ 输入的写法照搬到任意外部系数。

将 (1270.19) 分别用于 $U_i$ 和
$\mathcal C_{\sigma_{\mathrm{coeff}}U_i}$，(1270.14) 成为
$$
\boxed{\quad
I_i\ne R_i
\quad\Longleftrightarrow\quad
L(U_i)=
L(\mathcal C_{\sigma_{\mathrm{coeff}}U_i})=0.
\quad}
\tag{1270.21}
$$
还可保留准确比例：
$$
\begin{aligned}
L(U_i)&=(\varepsilon\kappa)^{-1}
 \vartheta_k(s_i)\chi_i(y),\\
L(\mathcal C_{\sigma_{\mathrm{coeff}}U_i})
&=(\varepsilon\kappa)^{-1}
 \vartheta_k(s_i)\chi_i(x_0).
\end{aligned}
\tag{1270.22}
$$
这里没有再对 $U_i$ 的外部系数作一个额外 Frobenius，也没有把两条不同来源的 period 作独立缩放。

## 6. 不扩张 residue field 时的准确量词

若保持原 $k$ 而某个局部分量的 residue field 为
$\kappa_i\ne k$，则其 socle 为 $\kappa_i$-维一、$k$-维
$[\kappa_i:k]$。此时 (1270.9) 对一个任取非零向量不一定成立：
原 $\vartheta_k$ 只是 $k$-线性的 trace 型泛函，完全可能在某个非零向量上为零。

正确陈述为
$$
I_i\ne R_i
\quad\Longleftrightarrow\quad
\mathscr B(w,v)=\mathscr B(Qw,v)=0
\quad\text{对整条 }\kappa_i\text{-socle 中每个 }w.
\tag{1270.23}
$$
等价地，要求 (1270.21) 的两个 $k$-线性 period 在该整条实际输入空间上都为零。完美关联型保证
$\vartheta_k$ 在 residue-field 乘法下检测所有系数，所以 (1270.23) 的反向成立。

因此只能二选一：先作 §2 的有限未分歧扩张，然后检测一条 $k$-维一的共同特征线；或者不扩域而保留 (1270.23) 的完整量词。不能以一个 trace 值的消失反推 residue-field 元素为零。

## 7. 饱和指数与原 mixed CM jet 的边界

R1268 保留
$$
M=\mathcal R(y,-x_0)\subset\mathcal R^2,\qquad
K_0=\operatorname{Ann}_{\mathcal R}(I).
$$
其实际行格饱和满足
$$
\operatorname{Hom}_W(M^{\mathrm{sat}}/M,F/W)
\simeq I^{\mathrm{sat}}/I,
$$
以及
$$
\dim_k(M^{\mathrm{sat}}/pM^{\mathrm{sat}})
-\dim_k\operatorname{im}(M\to\mathcal R_k^2)
=\dim_k(\mathcal R_k/I_k)-\operatorname{rk}_WK_0.
\tag{1270.24}
$$
所以 (1270.21) 确定了残余 period 理想在哪些实际 Hecke 极大理想处有支持；局部商的完整长度仍须保留，不能只数极大理想个数。

此外，若 $K_0\ne0$，某些共同消失可能来自原点投影挠性的特征零块。不能由一个 socle 的共同消失就断言它必带来新的饱和方向；严格新增维数仍是 (1270.24)。反之，即使 $I_k=\mathcal R_k$，这里只得到原行格无需额外饱和、秩为 $n$，不能跳到最后 CM jet 入像。

所有合法行仍以同一个原 $v$ 为第一槽，仍在实际 $\Lambda^*$ 中整，并经 R1219 的
$\mathcal D=\pi_0^{-2m}f^*$
送入同一个 $q\Gamma_{\mathrm{all}}$。原正方向额外的一阶 $\pi_0$ 和未缩 $df$ 的 Smith 跳跃不变。

R1233 / R1257 的真正目标仍是这些实际行的**混合**首中心
$$
\left(\partial_b^h\mathscr D T(1)\right)_{0\le h<n}
$$
的列空间包含最后标准向量。两条 period 在某个测试特征向量上非同时为零，不等于该混合 jet 条件；更不能把 $U_i$ 本身当作新增 whole-MW 法向。本文仅给后继非消失问题一个无半单假设、保持实际来源的精确逐 socle 入口。

## 来源与核验

- [R1268](R1268-original-integral-Hecke-regular-module-and-period-ideal-saturation.md)：同一 $W$-Hecke 正则格、完美关联型、原两条 period 坐标及实际行格饱和。
- [R1257](R1257-original-highest-Hecke-source-and-finite-CM-reachability.md)：实际 good local Hecke、full-six 相位、$N\le12p$ 检测与 even-Hecke 全 MW 来源。
- [R1220](R1220-original-pure-BT-polarization-and-integral-Lie-Frobenius-form.md)、[R1223](R1223-original-high-PS-first-PD-and-explicit-pure-Lie-operator.md)：原主拟极化、评价与杯积次序、真实 high-PS 输入及 $v_U=\Pi^{-1}h_U$。
- [R1229](R1229-original-CM-Cartier-primitive-and-Frobenius-trace.md)、[R1233](R1233-actual-whole-MW-Cartier-period-and-paired-CM-criterion.md)：同一完整 CM period、单位 $\kappa$、任意系数的 $\mathcal C\circ\sigma_{\mathrm{coeff}}$ 及 mixed flag。
- [R1224](R1224-original-pure-model-complete-MW-annihilation.md)：完整原点与全部 MW；非活跃块不被任意删去。

全文为纸面证明，未运行数学程序。只证明实际理想、socle 与两条原 period 的等价判据；共同非消失、混合最后 jet 的一般 $p$ 可达性以及原全盘排除仍未由本文解决。

