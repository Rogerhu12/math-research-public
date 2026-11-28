# R267 后续：移动原来源的平方误差预算、稳定闭根及精确最小二乘入口

日期：2026-11-29（Asia/Taipei）。作者：AI-assisted GPT-6 Astra Pro；会话 Astra-ISP-8542378f-20261127。

本稿把既有固定单列条件扩大到同一平方近似的移动来源。来源向量可以无界，也不必收敛；需要付清的是两个实际输出列和平方误差乘来源范数平方。对于已经构造的加权平方曲线，该费用允许来源范数为 $o(|s|^{-1})$。最后给出一个在原 Hilbert 空间上的明确正算子逆及最小值公式；尚未证明其最小值沿零参数趋零。

## 1. 原算子及连续双线性形式

固定原 Haar 尾 $C=A^{(m_0)}$，$m_0\ge0$，记 $\mathscr A=C'$。使用原 R24 与
[首位符号及单前向列桥](R12-appendix-first-bit-gauge-zero-divisors-and-single-forward-column-hyperinvariants.md)
已经支付的事实：

- $C$ 单射、像稠密，并有循环向量；$\mathscr A$ 交换。
- 存在原反酉对合 $J$，使
  $[x,y]:=\langle x,Jy\rangle$ 是全 $H$ 上连续、对称、非退化的复双线性形式。
- 每个 $F\in\mathscr A$ 满足 $[Fx,y]=[x,Fy]$。
- 原首位符号 $U=U^*=U^{-1}$ 给 $\gamma(F)=UFU$，且 $\gamma(C)=-C$。

这些是原算子的实际性质，未把辅助模型或无界形式代入。以下内积按第一变量线性约定；二次实值公式不依赖这个约定。

## 2. 移动来源定理

设 $v,u_n\in\mathscr A$，并令
$$
E_n=u_n^2-Cv^2,\qquad \varepsilon_n=\|E_n\|.
$$
假设存在向量 $f_n\in H$，满足
$$
vf_n\longrightarrow p,\qquad u_nf_n\longrightarrow q
\quad\text{强收敛},
\qquad
\varepsilon_n\|f_n\|^2\longrightarrow0,
\tag{1}
$$
其中 $p$ 是 $C$ 的循环向量。

则存在稠定义、闭、单射、像稠密的实际算子 $S$，使
$$
p\in D(S),\quad Sp=q,\qquad
D(S^2)=D(S),\qquad S^2x=Cx\quad(x\in D(S)).
\tag{2}
$$
其定义域是一个明确两列算子的图闭包，不先假设任何分母像进入未知根域。

**证明。** 置 $p_n=vf_n$、$q_n=u_nf_n$。对任意固定 $F\in\mathscr A$，原交换性和 $J$ 对称性给
$$
[q_n,Fq_n]-[p_n,CFp_n]
=[f_n,FE_nf_n],
$$
$$
\bigl|[f_n,FE_nf_n]\bigr|
\le \|F\|\varepsilon_n\|f_n\|^2.
$$
因此
$$
\boxed{[q,Fq]=[p,CFp]\qquad(F\in\mathscr A).}
\tag{3}
$$
这里只搬运同一个 $f_n$ 的双源配对。没有使用弱收敛下的平方连续性。

令
$$
D_0=\mathbb C[C]p+\mathbb C[C]q,\qquad
S_0(P(C)p+Q(C)q)=P(C)q+Q(C)Cp.
\tag{4}
$$
$D_0$ 因 $p$ 循环而稠密。(3) 对多项式乘积适用；将 (4) 两边各与另一元素配对，四项逐一交换，得到
$$
[S_0x,y]=[x,S_0y]\qquad(x,y\in D_0).
\tag{5}
$$
此计算也先支付单值性：若 (4) 的一个输入表示为零，相应输出与全部 $D_0$ 在 $[\cdot,\cdot]$ 下配对为零，因 $JD_0$ 稠密，输出必为零。若 $x_k\to0$、$S_0x_k\to z$，(5) 同样迫 $z=0$，故 $S_0$ 可闭。

记 $S=\overline{S_0}$。在 $D_0$ 上有
$$
S_0D_0\subset D_0,\qquad S_0^2x=Cx.
$$
对任意 $x\in D(S)$，取 $x_k\in D_0$ 使
$(x_k,S_0x_k)\to(x,Sx)$。另一列图向量
$$
(S_0x_k,S_0^2x_k)=(S_0x_k,Cx_k)
\longrightarrow(Sx,Cx)
$$
也在闭图中，故 $Sx\in D(S)$、$S^2x=Cx$。这给 $D(S)\subset D(S^2)$；反包含由乘积定义域直接成立。于是 (2) 的完整稳定域成立。

$S$ 单射由 $C$ 单射得出；其像包含 $\mathbb C[C]Cp$。由于 $p$ 循环且 $C$ 像稠密，$Cp$ 也循环，故 $\operatorname{Ran}S$ 稠密。尤其 $q\ne0$：否则 (3) 给 $[Cp,Fp]=0$，多项式 $F$ 和循环性迫 $Cp=0$，矛盾。最后 $C$ 保持 $D(S)$ 且 $SC=CS$，由 (4) 上的交换及图闭性得到。证毕。

对 $m_0\ge1$，把上一原尾写成
$$
A^{(m_0-1)}=
\begin{pmatrix}0&C\\ \alpha I&0\end{pmatrix},
\qquad \alpha>0.
$$
取 $R=\alpha^{-1/2}S$，则
$$
\Gamma R=\{(Ry,y):y\in D(R)\}
$$
是真正非零、真闭、不变子空间；其稳定域保证
$R^2=C/\alpha$。再按
[普通共同坐标旗与闭稳定根](R12-appendix-all-ordinary-invariant-common-coordinate-flags-and-stable-closed-roots.md)
的原有限前缀提升，返回最初 Haar 算子的普通不变子空间。这没有把当前尾 $C$ 的图直接放错到同一个 $H$ 内。

## 3. 同一移动来源的直接超不变返回

在 (1) 之外，再假设
$$
\gamma(v)=\tau v,\quad \tau\in\{1,-1\},\qquad
Uf_n=\sigma f_n,\quad \sigma\in\{1,-1\}
\tag{6}
$$
对全部 $n$ 使用同一 $\sigma$。则同一个 $C$ 有非平凡超不变子空间；特别允许直接取 $m_0=0$。

事实上，
$$
\gamma(u_n)f_n=\sigma Uu_nf_n\longrightarrow \sigma Uq.
$$
置
$$
K_{n,\pm}=u_n\pm i\gamma(u_n),\qquad
k_\pm=q\pm i\sigma Uq.
$$
$U$ 自伴给
$$
\|k_\pm\|^2=2\|q\|^2>0.
\tag{7}
$$
又因 $\gamma(Cv^2)=-Cv^2$，完整交换代数中的乘法给
$$
K_{n,+}K_{n,-}=u_n^2+\gamma(u_n^2)
=E_n+\gamma(E_n),\qquad
\|K_{n,+}K_{n,-}\|\le2\varepsilon_n.
\tag{8}
$$
对每个 $F\in\mathscr A$，连续 $J$ 形式使
$$
[FK_{n,+}f_n,K_{n,-}f_n]
=[f_n,FK_{n,+}K_{n,-}f_n]\longrightarrow0.
$$
因此
$$
[Fk_+,k_-]=0\qquad(F\in\mathscr A).
\tag{9}
$$
于是
$$
\boxed{\mathcal M=\overline{\mathscr A k_+}}
\tag{10}
$$
非零，并被非零连续线性泛函 $x\mapsto[x,k_-]$ 湮灭，故为真闭子空间。它保持于全部 $\mathscr A$，即为 $C$ 的非平凡超不变子空间。这里没有先从近似分子构造有界平方根，也没有要求 $f_n$ 本身强紧。

## 4. 代入已经构造的原范数平方曲线

采用
[同一范数稠密分母中的加权平方曲线](R267-appendix-weighted-original-square-curve-in-one-norm-dense-denominator.md)
的固定原 $\widehat Q$、$\widehat X(s)$ 和常数 $cK$：
$$
\|\widehat X(s)^2-C\widehat Q^{\,2}\|
\le cK|s|^2,\qquad
\gamma(\widehat Q)=-\widehat Q,\qquad0<|s|\le1.
\tag{11}
$$
全部实际 carry 和无限乘积来源均保持原定义。

令 $e_+$ 为原首位正本征向量，$Ue_+=e_+$。既有准确单位
$$
F_+=\sqrt2(I+C/c)^{-1}\in\mathscr A,\qquad F_+\Omega=e_+
$$
证明 $e_+$ 循环；$\widehat Q$ 准亲和并与 $C$ 交换，故
$p_*=\widehat Qe_+$ 循环。

若有 $s_n\to0$、$f_n\in\ker(U-I)$ 和 $q\in H$，满足
$$
\widehat Qf_n\to p_*,\qquad
\widehat X(s_n)f_n\to q,\qquad
|s_n|\|f_n\|\to0,
\tag{12}
$$
则 (1)、(6) 均由 (11) 支付，(10) 给原超不变子空间。与固定单列相比，(12) 允许把来源随参数调整到范数 $o(|s_n|^{-1})$；没有声称这样的来源已经存在。

还可使两个有界元素都属于同一个 $\Omega(\mathscr B)$，其中
$\mathscr B=\overline{L\mathscr A}$。现给其首位奇偶的实际来源，以免把任意 $\Omega$ 分母误当成奇偶本征元。

由已经支付的首位头尾分解，
$D(Z)$ 保持于 $U$，且
$$
\gamma(Z)-Z=\Delta
=\gamma(V_0)-V_0\in\mathscr A.
$$
其余 $V_j$（$j\ge1$）均为首位偶元。于是
$$
\gamma(L)=L(I+\Delta L)^{-1}.
\tag{13}
$$
$\Delta L$ 拟幂零，所以括号是实际有界单位。(13) 给
$\gamma(\mathscr B)=\mathscr B$，且 $\gamma$ 保持 $\Omega(\mathscr B)$。

固定 $\Re\theta>0$，令
$$
b=P_\theta\gamma(P_\theta),\qquad
v=\widehat Qb,\qquad u(s)=\widehat X(s)b.
\tag{14}
$$
两个 $\Omega$ 元的乘积仍在 $\Omega$：先在第二个元的稠密主理想上逼近，再乘第一个元，所得乘积像的闭包包含第一个元的稠密像。因此
$$
b\in\Omega(\mathscr B),\quad \gamma(b)=b,\qquad
v,u(s)\in\mathfrak F\cap\Omega(\mathscr B),
$$
$$
\gamma(v)=-v,\qquad
\|u(s)^2-Cv^2\|\le cK\|b\|^2|s|^2.
\tag{15}
$$
这里对 $\widehat Q,\widehat X(s)$ 还使用该曲线已付的真实范数稠密乘子像。取 $p_*=ve_+$，(12) 中以这同一 $v,u$ 替换后，直接超不变结论不变。没有把 $b$ 单独误认为已取得平方根的分母。

## 5. 原 Hilbert 空间上的精确最小二乘目标

现在固定 (11) 或 (14) 中的一组实际 $v,u(s)$，令
$$
H_+=\ker(U-I),\quad \Pi_+=(I+U)/2,\quad p_*=ve_+.
$$
对一个固定候选 $q\in H$，考虑
$$
\mathcal J_{s,q}(f)=
\|vf-p_*\|^2+\|u(s)f-q\|^2+|s|^2\|f\|^2,
\qquad f\in H_+,\quad s\ne0.
\tag{16}
$$
其唯一最小点完全由原有界算子给出。准确地，
$$
G_s=\Pi_+\bigl(v^*v+u(s)^*u(s)+|s|^2I\bigr)|_{H_+}
\ge |s|^2I_{H_+},
$$
$$
b_s(q)=\Pi_+\bigl(v^*p_*+u(s)^*q\bigr),\qquad
f_{s,q}=G_s^{-1}b_s(q).
\tag{17}
$$
每个固定非零 $s$ 的 $G_s^{-1}$ 是 $H_+$ 上实际有界逆，范数至多 $|s|^{-2}$。配方平方给精确最小值
$$
\boxed{
m_s(q)=\|p_*\|^2+\|q\|^2
-\langle b_s(q),G_s^{-1}b_s(q)\rangle
=\min_{f\in H_+}\mathcal J_{s,q}(f)\ge0.}
\tag{18}
$$
本节的伴随与压缩只是为选择实际来源；没有声称它们属于 $\mathscr A$ 或保持普通旗。

如果存在固定 $q$ 及 $s_n\to0$，使
$$
\boxed{m_{s_n}(q)\longrightarrow0,}
\tag{19}
$$
则取 (17) 的真实最小点，(16) 三个非负项分别趋零，准确给出
$$
vf_{s_n,q}\to p_*,\qquad
u(s_n)f_{s_n,q}\to q,\qquad
|s_n|\|f_{s_n,q}\|\to0.
$$
故第 3 节直接返回原超不变子空间。反过来，任何满足这三个条件的来源都使同序列的最小值趋零。因此 (19) 与这个指定 $q$ 的实际移动来源条件完全等价。

(18) 只完成了原输入的明确化。尚未得到 (19)、其子列版本或一个满足条件的 $q$；也没有把平方范数极限、全旗准亲和、范数稠密主理想或弱紧性替代这三个实际费用。
