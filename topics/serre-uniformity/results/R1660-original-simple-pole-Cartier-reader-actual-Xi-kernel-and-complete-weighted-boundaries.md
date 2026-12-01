# R1660　原高度二简单极 Cartier 读数、actual Ξ 核与完整带权边界

2026-12-01，Astra-serre-24b8836b-20261126，global_route。R1651、R1611 的同源后继；全文纸证。

本篇给 R1611 双极算子的同一实际简单极伴随。它把 R1546 的第 p 个 Hasse–Honda jet 完全写成一个有限多项式的 SS 值与导数、原实际 H₀，以及已确定的低 Hodge 卷积。随后直接代入 R1651 的全 SS 收缩。没有将全局 regular 补项、原尖点 Bockstein 或 whole-MW 的限制删掉。

## 1. 同一实际输入与线性 Cartier

保持
$$
p=12g-1=6k-1>37,\quad m=(p-1)/2=3k-1,\quad n=k-1,\quad
B=b^3,\quad r=1-b^3,\quad h=r^kA,\quad u^m=h.
\tag{SP.1}
$$
这里 A=bQ(B) 是原首一多项式，deg A=m-1。取 R1542、R1546 的原纯格 P 及首中心
$$
S=\mathcal S(\bar\Omega)\in
V=b\,\mathbf k[B]_{\le n}\oplus
\mathscr D(b^2\mathbf k[B]_{\le n-1}),\qquad
\eta_S=\frac{S\,db}{uA}.
$$
负块不扩大，正块的整条 A 线保留。令 \(\mathcal V_p(B)\) 为 R1511、R1611 的同一物理常判别式高度二多项式；其系数在 \(\mathbf F_p\)，且
$$
\deg_B\mathcal V_p\le(p^2-1)/6,\qquad
\mathcal V_p(s^3)=-1\quad(A(s)=0).
$$
R1611 的同源函数是
$$
\mathfrak f=\frac{\mathcal V_p(b^3)}{r^{2k}A^{p+1}}.
$$
定义 \(\operatorname{Car}_b^{\rm lin}\) 为保留外部系数的线性读数
$$
\operatorname{Car}_b^{\rm lin}\left(\sum a_jb^j\right)
 =\sum a_{pi+p-1}b^i.
$$
有理版本用同一个线性化 \(C_{\rm abs}\sigma_{\rm coeff}\)；绝不将测试 S 的外系数另取 p 次幂。

## 2. 完整的有限多项式与各边界

定义
$$
\boxed{\quad
\mathcal W_1(S)
 =r^{1-k}\operatorname{Car}_b^{\rm lin}
       \{h^{p-1}\mathcal V_p(b^3)S\},\qquad
Q_1^{\rm lin}(S)=\frac{\mathcal W_1(S)}{rA}.
\quad}
\tag{SP.2}
$$
则 \(\mathcal W_1(S)\) 是真正的多项式，且
$$
\deg\mathcal W_1(S)\le p.
\tag{SP.3}
$$
证明先在整个 b 函数域用 Cartier 的 p 次幂提出规则：
$$
Q_1^{\rm lin}(S)\,db
 =C_{\rm abs}\sigma_{\rm coeff}
       \left(\frac{\mathcal V_pS}{h}\,db\right).
\tag{SP.4}
$$
在 r=0 的三个点，右边输入至多 k 阶极，k<p。因此输出至多简单极。A 在这些点非零，故 (SP.2) 中未除 r^{k-1} 的多项式确在每个该点含至少 k-1 阶零，支付所写整除。输入多项式的次数至多
$$
(p-1)^2+\frac{p^2-1}{2}+(m-1)
 =\frac{3p^2-3p-2}{2}.
$$
Cartier 后至多 \((3p-5)/2=3m-1\)，再减 \(3(k-1)\)，恰得 p。这是实际字面源的次数界，不由形式 Cartier 方程猜得。

在 A=0，\(Q_1^{\rm lin}\) 至多简单极；在 r=0 亦至多简单极；其它有限点无极。在无穷远，其多项式增长至多 m-1，因 deg(rA)=m+2。全部三 CM 与无穷远均包含在这一有理函数中。

记 \(Q_1^{\rm abs}\) 为 (SP.4) 的绝对版本。若在 \(A(s)=0\) 展开
$$
Q_1^\diamond(S)
 =\frac{q_{-1,s}^{\diamond}(S)}{b-s}
   +q_{0,s}^{\diamond}(S)+O(b-s),
\qquad \diamond=\mathrm{lin},\mathrm{abs},
$$
则
$$
q_{-1,s}^{\rm lin}
 =\frac{\mathcal W_1(S)(s)}{r_sA'_s},
$$
$$
q_{0,s}^{\rm lin}
 =\frac{\mathcal W_1(S)'(s)}{r_sA'_s}
 -\frac{\mathcal W_1(S)(s)
       (r'_sA'_s+r_sA''_s/2)}
       {(r_sA'_s)^2}.
\tag{SP.5}
$$
原 s 属 \(\mathbf F_{p^2}\)；由系数线性化，准确有
$$
(q_{j,s}^{\rm abs}(S))^p=q_{j,s^p}^{\rm lin}(S),\qquad j=-1,0.
\tag{SP.6}
$$
这只移动节点，不 Frobenius 外部 S。又由 Cartier 保留对数留数，
$$
q_{-1,s^p}^{\rm lin}(S)=-\frac{S(s)}{h'_s}.
\tag{SP.7}
$$
特别 \(Q_1(A)\) 没有内部 SS 极，且字面为
\(C_b^{\rm lin}(\mathcal V_p/r^k)\)。这不删其三个 CM 及 cusp 值。

## 3. 同一 actual Honda 盘的三个贡献

固定一处 \(A(s)=0\)，只使用 R1477、R1511、R1546 的实际数据：
$$
b=\mathcal B_s(t),\quad
t=\vartheta_s W^m,\quad
u=\tau_s W L_s(t)^{-2},\quad
c_s=h'_sB_{1,s},\quad
\tau_s^m=c_s\vartheta_s,
$$
$$
L_s=\Lambda_s/\Lambda_s(0),\quad
H_{0,s}=\overline{H(\mathcal B_s(0))/p},\quad
K_s=m/\tau_s.
\tag{SP.8}
$$
\(\mathcal B_s(0)\) 仍是原整 CM lift，不能改为剩余 s 或其 Teich 提升。记
$$
\eta_S=K_sW^{-2}E_s(t;S)\,dW,\qquad
\widetilde E_s=E_sL_s^{p-1},\qquad
E_{0,s}=S(s)/A'_s .
$$
R1511 的实际整典型同构给
$$
h(\mathcal B_s(t))=c_stL_s^{1-p},\qquad
Z_s=\overline C/h=z_{-1,s}t^{-1}+O(1),\qquad
z_{-1,s}=-H_{0,s}/c_s,
$$
$$
\mathfrak f=t^{-p-1}+Z_s-Z_s^p.
\tag{SP.9}
$$
在整个 Igusa 函数域有
$$
\mathfrak f\,\eta_S/h=(uA)^{-p}\frac{\mathcal V_pS}{h}\,db,
\qquad
C_{\rm abs}(\mathfrak f\,\eta_S/h)=\eta_{Q_1^{\rm abs}(S)}.
\tag{SP.10}
$$
因此不能再以 \(C_{\rm abs}\eta_S=0\) 删掉 \(Z_s^p\eta_S/h\)：乘 h 的倒数已经改变该输入。

取 (SP.10) 的 \(W^{-2}dW\) 系数。Cartier 的前像指数为 \(-p-1\)。三项分别为
$$
\begin{array}{c|c}
\text{原项}&\text{Cartier 后的 }W^{-2}dW\text{ 系数}\\ \hline
t^{-p-1}\eta_S/h&
(K_sc_s^{-1}\vartheta_s^{-2}\widetilde E_{p,s})^{1/p}\\
Z_s\eta_S/h&
(K_sc_s^{-1}\vartheta_s^{-2}z_{-1,s}E_{0,s})^{1/p}\\
-Z_s^p\eta_S/h&
-z_{-1,s}\vartheta_s^{-1}
 (K_sc_s^{-1}\vartheta_s^{p-2}\widetilde E_{p-1,s})^{1/p}.
\end{array}
\tag{SP.11}
$$
第二项中只允许 Z 的 t^{-1} 项与 E 的常项。第三项先写成
\(-Z_sC_{\rm abs}(\eta_S/h)\)：后者的最低项是 \(W^{m-2}dW\)，由 \(\widetilde E_{p-1,s}\) 给出，再乘 Z 的同一 t^{-1} 项。Z 的所有正则项在本槽均不能贡献。

设 \(\mathcal B_s(t)-s=B_{1,s}t+B_{2,s}t^2+\cdots\)。由原 KS 式，
$$
B_{2,s}/B_{1,s}^2
 =r'_s/(2r_s)+L_{1,s}/B_{1,s}.
$$
E 的公共乘子首对数导数是
\((k+1)B_{1,s}r'_s/r_s+3L_{1,s}\)。故 (SP.10) 右边的系数为
$$
\frac{K_s}{A'_s}
 \{q_{0,s}^{\rm abs}+\beta_s q_{-1,s}^{\rm abs}\},
\qquad
\beta_s=(k+\tfrac12)r'_s/r_s+2L_{1,s}/B_{1,s}.
\tag{SP.12}
$$
所有量都在同一个 b-s Laurent 参数中，特别保 B₂ 所给的有限部修正。

## 4. 第 p 个 actual jet 的完整公式

对 (SP.11)–(SP.12) 升 p，并用
\(K_s^{p-1}=(c_s\vartheta_s)^{-2}\)，得到
$$
\boxed{\quad
\widetilde E_{p,s}
 =\frac{q_{0,s^p}^{\rm lin}(S)+\beta_s^p q_{-1,s^p}^{\rm lin}(S)}
        {c_s(A'_s)^p}
 -z_{-1,s}E_{0,s}
 +z_{-1,s}^p\widetilde E_{p-1,s}.
\quad}
\tag{SP.13}
$$
于是原未改 E 的系数是
$$
\boxed{\quad
E_{p,s}
 =\frac{q_{0,s^p}^{\rm lin}(S)+\beta_s^p q_{-1,s^p}^{\rm lin}(S)}
        {c_s(A'_s)^p}
 -z_{-1,s}E_{0,s}
 +z_{-1,s}^p\widetilde E_{p-1,s}
 -\sum_{j=0}^{p-1}E_{j,s}[t^{p-j}]L_s^{p-1}.
\quad}
\tag{SP.14}
$$
全部外部 S 系数保持线性。\(H_{0,s}\) 的两项、一般内部 SS 的 pole Z，以及 Hodge 卷积都未舍去。

这里没有引入另一个自由高 jet：R1511 §6 的实际递推给 \(\mathcal B_s\) 至 p+1 和 L 至 p，由原 \(b_0,B_1,L_1\) 决定；首未定高共振在 \(L_{p+1}\)、\(\mathcal B_{p+2}\)，不进入 (SP.14)。\(E_{p-1,s}\) 也可直接用 R1611 的同一个有限 \(\mathcal W_2(S)\) 行读取。所需 \(H_{0,s},B_1,L_1,\vartheta_s,\tau_s\) 均为原实际框的量，没有将它们归一为 0 或 1。

## 5. 直接进入 R1651 的实际全 SS 收缩

写
\(\nu(\Omega)=\widetilde S+pT_{1,\rm ord}\)，其中 \(T_{1,\rm ord}\) 的 SS 主部为
\(a_{-2,s}(b-s)^{-2}+a_{-1,s}(b-s)^{-1}\)。
R1546.30、37 在同一尺度给
$$
a_{-2,s}=2A'_sB_{1,s}^2\vartheta_s^{p+1}E_{p-1,s},
$$
$$
a_{-1,s}=A'_sB_{1,s}\vartheta_s^{p+1}E_{p,s}
-\left(k\,r'_s/r_s+L_{1,s}/B_{1,s}\right)a_{-2,s}
-\frac{H_{0,s}S(s)}{h'_s}.
\tag{SP.15}
$$
故对 R1651 的每一个真实 \(W_\pm\)，该点的完整贡献准确为
$$
\begin{split}
a_{-1,s}W(s)+a_{-2,s}W'(s)
={}&A'_sB_{1,s}\vartheta_s^{p+1}W(s)E_{p,s}\\
&+2A'_sB_{1,s}^2\vartheta_s^{p+1}
 \left\{W'(s)-W(s)
       \left(k\,r'_s/r_s+L_{1,s}/B_{1,s}\right)\right\}E_{p-1,s}\\
&-\frac{H_{0,s}S(s)W(s)}{h'_s}.
\end{split}
\tag{SP.16}
$$
把 (SP.14) 代入即为有限字面高度二源、原低 Hodge 递推和 H₀ 的完全读数；不再将简单极写作一个未求的 \(\Gamma_p\)。

对全部几何 s 求和或对闭点取域迹一次，按 R1651 原两 deck 相加，得到其同一个 \(\mathfrak D_*\)。这里无新的 ram3：s 是普通 b 线的 SS 参数，三 CM 的 ram3 已在 R1651 的全局留数式另行支付。

因此 R1651.20 保持原式
$$
\overline C_{\rm common}^{-1}\operatorname{Ob}
=-\overline K_\diamond
 \left(\overline{\mathcal C_*^{\rm cusp}/p}+\mathfrak D_*\right)
+\mathfrak G_*
\pmod{\mathbf kR'_0(x_*)},
\tag{SP.17}
$$
其中 \(\mathfrak D_*\) 现在按 (SP.14)–(SP.16) 读取。原 \(\mathcal C_*^{\rm cusp}\) 仍须在 I 内先取全和再除 p；高 top、上尾和同源 \(\mathfrak f_\vartheta\) 仍在 \(\mathfrak G_*\) 内。没有由 \(\mathcal W_1\) 或 \(\mathcal W_2\) 单射推出此指定总行非零。

## 6. 同一物理同源上的一维完整 Cartier 余项

这一有限源还可在 R1646 的原函数域式直接使用。取同一平滑 Fermat 标记
$$
b^3+z^3=1,\quad h_F=zA,\quad
\omega_F=\frac{dB}{(bz)^2}=3\,\frac{db}{z^2}.
$$
置
$$
J_1(S)=\frac{S z^{-m}}{A^2},\qquad
\mathcal A_F(J)=
 \frac{C_{\rm abs}(J\mathcal V_p h_F\omega_F)}{\omega_F}.
$$
则整个曲线上准确有
$$
\mathcal A_F(J_1(S))=z^2 Q_1^{\rm abs}(S).
\tag{SP.18}
$$
另由 \(z^{-m}=z^{-p}r^k\) 和 \(\deg(r^kS)\le p-1\)，
$$
\boxed{\quad
\frac{C_{\rm abs}(J_1(S)h_F^2\omega_F)}{\omega_F}
 =z\,\big([b^{p-1}]r^kS\big)^{1/p}
 =z\,\big([b^{m-1}]S\big)^{1/p}.
\quad}
\tag{SP.19}
$$
最后一步用 k 偶。输出在三个 finite CM 端正则；作为微分是常数乘 db/z，只在真实三个无穷远有简单极。负中心块最高次数小于 m-1，故这条余项在该块为零；正块一般保留。它不是被任意删去的常数或未标记的 holomorphic 补项。

具体在 R1646 的完整同源式中，不能只使用
\(C(\nu^p\omega)=\nu C(\omega)\) 去掉末项。所用实际 \(\varphi^*\omega_t=\lambda^2\omega_s/\ell\) 及 h_s=\lambda^{p-1}h_t 给
$$
\begin{split}
\lambda^{p+3}\mathcal A_t(J_t)
={}&\mathcal A_s(\lambda^4J_t)\\
&+\frac{h_s}{\omega_s}
 \left\{C_{\rm abs}(\lambda^4J_t h_s^2\nu_\varphi\omega_s)
       -\nu_\varphi C_{\rm abs}(\lambda^4J_t h_s^2\omega_s)\right\}.
\end{split}
\tag{SP.20}
$$
对 \(J_t=J_1(S_t)\)，末个 Cartier 因子由 (SP.19) 全部给出，并沿真实 target/return 运输。只有这一个明确最高系数为零时才能删它；不能由普通开集等式认整曲线有极项为零。

(SP.18)–(SP.20) 是实际物理短框的全曲线接口，不将 O1 的另一个弱高权 Bol 前驱、P2/P3 候选或整个母空间直接识为原 \(\mathcal M\)。


## 7. 全 pure/whole 的 actual Ξ 输入确实在完整 Cartier 核中

这一节与第6节的 J₁ 输入不同，也与 R1651 的有极测试 W± 不同。保持 R1622、R1630 同一物理整映射
$$
\Xi_\Omega=\Theta_{\rm phys}(\Omega)/H_F^2.
$$
在 good Fermat 框中 \(\operatorname{Cent}_F(\nu)=12z^2\nu\)、\(H_F=z\mathcal A\)。故对同一个 \(\Omega\in P\)，
$$
\boxed{\quad
\overline{\Xi_\Omega}/12=J_S:=zS/A,\qquad S=\mathcal S(\bar\Omega).
\quad}
\tag{SP.21}
$$
系数 12 与原 R1630 的 1/144、固定 \(\epsilon\) 的校准共同保留；未重选 a₁ 对偶。若用 Tate q 级数表示，则带同一 \(\eta^8\) 的实际 weight-four trivialization，不把函数 J 与整 modular section 混称。

对整个曲线，
$$
J_S\mathcal V_p h_F\omega_F=3\mathcal V_pS\,db,
\qquad
\mathcal A_F(J_S)=z^2\mathcal W_{\rm abs,2}(S).
\tag{SP.22}
$$
而
$$
J_Sh_F^2\omega_F
 =3zAS\,db
 =3z^{-p}r^{2k}AS\,db .
$$
R1611.5 的原 exactness 给
$$
\eta_S=u^{-p}r^{2k}AS\,db,\qquad
C_{\rm abs}\eta_S=0 .
$$
提出真正的 p 次幂后，遂有
$$
\boxed{\quad
\operatorname{Car}_b^{\rm abs}(r^{2k}AS)=0,\qquad
C_{\rm abs}(J_Sh_F^2\omega_F)=0.
\quad}
\tag{SP.23}
$$
它对整个实际 P、两个自然 deck、原 A 线以及同一 \(\mathcal M\) 全成立；包含全部 SS、三个 CM 与三处 infinity。没有从 ordinary 相同值外推，也没有调用任意 weak Bol 前驱。

这里逐支有 \(\lambda^4h_s^2\omega_s=\ell\lambda^{2p}h_t^2\omega_t\)。先在目标上用 (SP.23)，再以这个真实 p 次因子运输 Cartier，才保证拉回后的末因子仍为零。

因此 (SP.20) 对 \(J_t=J_{S_t}\) 的末项全域严格消去，给
$$
\lambda^{p+3}\mathcal A_t(J_{S_t})
-\mathcal A_s(\lambda^4J_{S_t})
=\frac{h_s}{\omega_s}
 C_{\rm abs}(\lambda^4J_{S_t}h_s^2\nu_\varphi\omega_s).
\tag{SP.24}
$$
随后可以沿原全部 cyclic 分支取完整有限 trace，并作同一 odd return。这里外部 S 系数和 Hecke 系数不另 Frobenius。所有 scalar/return 必须保持 R1542、R1622 的实际规范。

其 mod-p weight-four 输入也是实际原 Hecke 运输。由 b 框
$$
K_h^0=\frac{\lambda_b^4}{\ell\chi_\ell}
       \frac{r_tA_s}{r_sA_t},\qquad
\lambda_b^4=(z_s^2/z_t^2)\lambda_F^4
$$
逐支乘 \(z_s/A_s\)，正好成为
\((\ell\chi_\ell)^{-1}\lambda_F^4 z_t/A_t\)。
于是同一 \(\overline\Xi/12\) 与原 leading Hecke 图相容。对 even Hecke，实际 \(\mathcal M\) 的允许输入保留；对 odd Hecke 本篇不宣称 \(\mathcal M\) 稳定。式 (SP.24) 是首 p 强迫项的真源关系，不单独证明全 fixed-P 功能行的非退化。

## 8. 实际带权 W± 的 Cartier 余项：共同 CM 槽与一个 infinity 槽

为直接区分上一节的实际输入与 R1651 的实际测试，把后者全部保留。令
$$
X=1-B,\quad a=2k=(p+1)/3,\quad
\psi(X)=\overline{\Psi_*(X)},\quad
K_j(X)=\operatorname{pp}_{X\le0}
           \{(1-X)^{-j/3}\psi(X)\}\quad(j=1,2),
$$
$$
\mathscr W_j=b^jK_j(1-B),\qquad
k_{2,0}=[X^0]K_2 .
$$
这些正是 R1651.6–8 的同一两个有限测试；\(\psi\) 的极阶至多 k-1。以下绝对 Cartier 公式把所有外部参数先作 \(p^{-1}\) 次幂，若用线性版本则按原 \(\sigma_{\rm coeff}\) 一次还原。

因为 \(h_F^2\omega_F=Q(B)^2\,dB\) 且 \(b^j=b^{-jp}B^{ja}\)，
$$
C_{\rm abs}(\mathscr W_jh_F^2\omega_F)
=b^{-j}C_{{\rm abs},B}
       \{B^{ja}Q(B)^2K_j(1-B)\,dB\}.
$$
括号内唯一有限极在 B=1、阶至多 k-1<p。其多项式部次数至多 ja+2n：
j=1 时是 4k-2<p-1，j=2 时恰 p-1，且后者的首系数是 k_{2,0}。故全曲线上
$$
\boxed{\quad
\frac{C_{\rm abs}(\mathscr W_jh_F^2\omega_F)}{\omega_F}
=b^{2-j}z^2
 \left\{\mathbf1_{j=2}\,k_{2,0}^{1/p}
       +\frac{c_{\rm CM}^{1/p}}{B-1}\right\}.
\quad}
\tag{SP.25}
$$
两 j 共用同一个实际 CM 留数
$$
\boxed{\quad
c_{\rm CM}
=-[X^{-1}]\,Q(1-X)^2\psi(X).
\quad}
\tag{SP.26}
$$
确实舍去 K_j 定义中正次幂不改变留数，而
\(ja-j/3=jp/3\) 在特征 p 为零；在所需小于 p 的窗内，
\((1-X)^{ja-j/3}=1+O(X^p)\)。再用 \(dB=-dX\)，得到相同的负号。未把 ram3 重乘到 B 线的 Cartier 公式中；搬回三处真实 CM 时仍用原 finite cover 的拉回与留数规则。

式 (SP.25) 列出全部 finite 和 infinity 槽，故没有一个藏在被舍多项式部里的未知项。特别不能把 (SP.23) 对 actual Ξ 的结论套到 \(\mathscr W_j\)。要在 R1651 的 whole 收缩中删这两个显示的数，仍须给同一 \(\mathcal M\)、common-root 或导数商的实际关系。局部复现 \(c_{\rm CM}\) 的 jet 也不等于证明那个测试输入属于 \(\mathcal M\)。



## 9. 两测试相加后回到原 fixed-P 的字面 logarithmic 源

式 (SP.25) 不只是两个位置相同的 CM 主部。乘回同一 \(\omega_F\)，严格得到
$$
C_{\rm abs}(\mathscr W_1h_F^2\omega_F)
 =-3c_{\rm CM}^{1/p}\,\frac{b\,db}{r},
$$
$$
C_{\rm abs}(\mathscr W_2h_F^2\omega_F)
 =-3c_{\rm CM}^{1/p}\,\frac{db}{r}
   +3k_{2,0}^{1/p}\,db.
$$
原 fixed-P analytic 单位 G 的实际 logarithmic 微分是
$$
d\log G(b)^2=-6\,\frac{(b+1)\,db}{r}.
$$
这也可直接由 \(G=(b-1)^2/(b^2+b+1)\) 核验；乘一个常数不改变该微分。其三个 CM 留数是原来的 \(4,-2,-2\)。因此
$$
\boxed{\quad
C_{\rm abs}\{(\mathscr W_1+\mathscr W_2)h_F^2\omega_F\}
 =\frac{c_{\rm CM}^{1/p}}2\,d\log G^2
   +3k_{2,0}^{1/p}\,db,
\quad}
\tag{SP.27}
$$
$$
\boxed{\quad
C_{\rm abs}^2\{(\mathscr W_1+\mathscr W_2)h_F^2\omega_F\}
 =\frac{c_{\rm CM}^{1/p^2}}2\,d\log G^2 .
\quad}
\tag{SP.28}
$$
第二行只使用 Cartier 固定 dlog、杀 exact db；所有外系数的两次逆 Frobenius 显式保留。

与 R1651 的两个实际分量相配时，完整 \(\mu_3\) 投影允许合并这些测试：\(\nu_+\) 的 b 字符为 1，\(\nu_-\) 为 0，\(\mathscr W_j\) 为 j，db 为 1；两个对角积字符均为零，两个交叉积字符非零。故对完整三 CM、全部 SS 与三 infinity 的原轨道迹，交叉留数均为零。此处不把一处未取迹的 CM residue 称作已合并的总和。

所以 (SP.27) 的 logarithmic 项准确回到原完整固定 P 的 analytic 源，而不是仅有相同 j 或同支持的另一个 CM 线。与此同时，(SP.28) 不能直接代替原 total Picard 的首 p 读数：在同源交换子中先乘 \(\nu_\varphi\) 时，
\(C_{\rm abs}(\nu_\varphi\,db)\) 一般不为零；原 FP 的先 p 次幂、取完整类、投影再除 p 的顺序仍必须遵守。本文支付这条有源全曲线 Cartier 回返，保留 (SP.17) 的原全部项及 actual \(\mathcal M\) 上最后非零门。


### 来源与独核

- R1511.19–26：实际整典型同构、C₀=-H(b₀)/p、AS display、全部原低 jet 与高共振位置。
- R1477.17、R1546.10–11、30、37：同一 normal、θ、τ、H₀ 以及两个实际 Laurent 主部。
- R1611.11–20、28–31：原 \(\mathcal V_p\)、绝对/线性 Cartier、全部实际标记与双极尺度。
- R1651.6–20：三 CM、全 SS、W′、有限尖系数以及 I 内可除 p 的完整 Ob 读取。
- R1646 的完整函数域同源式保留第二 Cartier 项；式 (SP.19) 是本篇直接计算。
- O1 提供 (SP.21)–(SP.26) 的原物理输入及全部带权边界；global_route 按同一 (h_F,omega_F)、真实 Ξ/12、exact Igusa 输入、B 线次数和外部 Frobenius 逐项核对。O2 独核 (SP.18)–(SP.19) 的同框系数。O1 另全文回读 §§7–8，并独核 (SP.27)–(SP.28) 的原 dlogG²、3 与 1/2 尺度。
- O2 已逐项独核 (SP.3)、(SP.5)、(SP.11)–(SP.16) 的三槽、有限部、所有 θ 次数及 H₀ 符号。全文不运行数学程序。


## root 独立核验

主会话全文纸核，并重新读取 R1546.28–38、R1611.5/.9–12/.25–27、R1630.1–11、R1651.6–14 及 R1595.3 的原式。$\mathcal W_1$ 在三个 $r=0$ 点的整除先由真实极阶给出；Cartier 后的次数界精确为 $p$。绝对和线性版本只交换节点 $s\mapsto s^p$，外部 $S$ 始终线性。展开 (SP.10) 时目标 $W^{-2}dW$ 的前像指数为 $-p-1$，分别迫三个槽为 $\widetilde E_p,z_{-1}E_0,\widetilde E_{p-1}$；$Z^p$ 项不能误用 $C\eta_S=0$ 删除。由 $K^{p-1}=(c\vartheta)^{-2}$ 恰得 (SP.13) 的分母，$B_2$ 与公共乘子合成的有限部亦逐项核验。

(SP.15) 的 $a_{-2},a_{-1}$ 明确是 $T_{1,\rm ord}$ 的主部，$\nu=\widetilde S+pT_{1,\rm ord}$ 的主部还另乘 $p$；出版稿已消除原行文中的这一歧义。代入全SS收缩前保 $a_{-2}W'$、全部几何根或域迹一次，以及 actual $H_0$。共同尖行仍先在原 $I$ 内求和、再除 $p$，从未逐槽或在 ambient 中反除。

$J_1$ 的余项由唯一 $b^{p-1}$ 槽给出；真实 $J_S$ 则由原 exact Igusa 微分给全域核，两种输入不同。物理 Hodge 比与基曲线 KS 微分的运输同时保留，逐支恒等式已补入正文，故 (SP.24) 的删除有实际来源。对有极 $W_\pm$，$B=1$ 留数的共同号来自 $dB=-dX$，负块多项式的唯一顶槽保为 $k_{2,0}$。两式加后直接微分原 $G=(b-1)^2/(b^2+b+1)$，给相同 $4,-2,-2$ 留数及 (SP.27) 的 $1/2$；完整 $\mu_3$ 轨的交叉项为零，不能在单点先删。第二次 Cartier 杀 $db$，不意味着在先乘实际 $\nu_\varphi$ 后仍可杀。O2 全文独审，O1 另核实际输入、标量与对数返回；无数学程序。原 $\operatorname{Ob}$ 在真实 $\mathcal M$ 上的最后非零门仍开。
