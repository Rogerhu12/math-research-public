# R1674　原饱和母测试的第二条整行、全纯中心的规范逆与四个物理 Cartier 源

2026-12-01。全篇纸证。取 R1672 同一 $p,\mathcal M,\Lambda,\mathscr B,\ell,e,g,q,\mathcal R,\Phi,\mu,v$。以下用 $\iota=\mathcal D h$，$\Omega_j=-d_\zeta\iota j$。一切将 $\mathcal M$ 写入原 $I/pI$ 的等式都通过 $(M^{\rm sat})^\vee=I$。本篇给一条新的真实 whole 整输入，并在明确的两阶 CM 同余分支上给出两个独立的剩余测试、它们的全部 Abel 系数，以及杀原 Hensel 导数所需的同一行列式。

## 一、整格上的规范一阶逆

由 R1268–69 的 $\ker q=Wg,\ \ell(g)=1,\ \mathscr B(g,e)=1$，及 $q:X_{\rm Lie}\to Y_{\rm Lie}$ 满、$qY_{\rm Lie}=g^\perp\cap X_{\rm Lie}$ 本原，$q:\ker\ell\xrightarrow{\sim}g^\perp$ 是整同构。因此可在**整个** $\Lambda$ 上定义整算子 $L$：
$$
         qL(j)=j-\mathscr B(g,j)e,\qquad \ell(L(j))=0.              \tag{1}
$$
它交换两 deck，$Lq=1-g\ell,\ Le=0$。并且
$\mathscr B(Lu,v)=\mathscr B(Lu,qLv)=\mathscr B(qLu,Lv)=\mathscr B(u,Lv)$，故 $L$ 自伴。这里 $L$ 是带两个固定标量校正的逆；下文 whole 成员性另从原 $\mu$ 证明。

写 R1672 的 $w=q r_h e=Lg$，$qw=g-\eta e$。对 $s\in\mathcal R$ 以 $\widetilde s$ 记唯一 $\ell(\widetilde s e)=0$ 的 even 提升。令
$$
 g_2=\widetilde r_h e=L^2g,\quad c_h=\chi_{\rm CM}(\widetilde r_h)
 =\mathscr B(g,g_2)=\mathscr B(w,w),\quad
 \widetilde r_h-c_h=q^2r_2,\quad w_2=q r_2e=L^3g.
$$
最后一除使用 R1269 的整嵌入 $q^2\mathcal R=\ker\chi_{\rm CM}|_{\mathbb A^{\rm ev}}$。在 $\mathcal R$ 中 $\lambda r_2=r_h-c_h$。设 $v=xe+qye$，$b_j=\mathscr B(L^jg,v)$（$0\le j\le3$）。沿 R1672 写
$$
 x-b_0=q^2s_x,\qquad \widetilde y-b_1=q^2s_y,\qquad
 \widetilde s_x-b_2=q^2u_x.
$$
此处 $b_2=\chi_{\rm CM}(\widetilde s_x),\ b_3=\chi_{\rm CM}(\widetilde s_y)$。确实 $\mathscr B(g_2,xe)=\mathscr B(g_2,q^2s_x e)=\mathscr B(g-\eta e,\widetilde s_xe)$；另一式由 $\mathscr B(w_2,q\widetilde ye)=\mathscr B(g_2-c_he,\widetilde ye)=\mathscr B(g_2,q^2s_y e)$ 得。令 $\jmath$ 对正、负 Lie 两块分别作 $+1,-1$。原 $H_v=L\jmath v=qs_xe-\widetilde ye$，再用 (1) 两次给 $H_{v,2}=L^3\jmath v=q u_xe-\widetilde s_y e$。

于是有第二条**实际整 whole**：
$$
 j_2=\Phi\mu(r_2)=b_1g_2-b_0w_2+b_3g-b_2w+c_hL\jmath v+\eta L^3\jmath v,\qquad
                              \Omega_2=\Omega_{j_2}\in\mathcal M.   \tag{2}
$$
的确 $q^2r_2\widetilde y e=(\widetilde r_h-c_h)\widetilde y e
=b_1g_2+b_3g-\eta\widetilde s_y e-c_h\widetilde y e$；
$w_2x=b_0w_2+qs_x(g_2-c_he)
=b_0w_2+b_2w-\eta q u_xe-c_hqs_xe$。两式相减得到 (2)。
以 $j_{\rm C}=p^{-l}\Phi\mu(r_h),\ j_0=\Phi\mu(1)$ 记 R1672 的本原输入和原未除输入；$t=v_p(\eta)$，$l=\min(t,v_p b_0,v_p b_1)$。另有两条完整整关系
$$
 q^2j_2=p^l j_{\rm C}-c_h j_0,\qquad
 q^2 j_{\rm C}=-(\eta/p^l)j_0.                                     \tag{3}
$$
这里 $\lambda$ 在 $\mathcal R$ 上的乘法经 $\Phi\mu$ 正是 $q^2$；没有对任一非单位在剩余域作除法。

## 二、整个规范逆在同一物理中心的有限公式

对 $\bar j=v_T$ 写 $S_j=\mathscr DT$，实际物理 $\mathcal S(\bar\Omega_j)=3\bar d_\zeta\epsilon\gamma^2 S_j$。$d=m-1,\ A=bP(b^3)$ 首一。用 R1611.(18) 的同一线性算子
$$
 \mathcal W(S)=\operatorname{Car}^{\rm lin}_b\{\mathcal V_p(b^3)S\},
 \qquad \Pi_\infty U=U-[b^d]U\, A .
$$
对所有实际 $S_j$，
$$
 S_{Lj}=\Pi_\infty\big[-2\mathcal W(S_j-\overline{\mathscr B(g,j)}\,S_e)\big].
                                                                         \tag{4}
$$
证明。令 $U$ 为 $v_U=\bar j-\overline{\mathscr B(g,j)}\bar e$ 的原多项式，$T'$ 为 $v_{T'}=\overline{Lj}$ 的原多项式。R1307.(6) 的 cusp 公式给 $\ell(T')=\epsilon_\infty[B^n](T')_+=0$。因 $\mathsf QT'=U$，R1307.(8–11) 给 $\mathscr DT'=\mathcal J U$，且次数 $<d$；$\mathcal J U(s)=\mu_{s^p}^{-1}U(s^p)$ 遍历全部物理 SS 点，外系数固定。R1611.(20),(27) 又给 $\deg\mathcal W(\mathscr D U)\le d$ 与 $-2\mathcal W(\mathscr D U)=\mathcal J U-(\ell_H(U)-e_H(U))A$。去掉字面最高 $b^d$ 槽恰回 $\mathcal J U$，证明 (4)。正、负两块的 $A$ 补与实际 $S_e$ 的原标记均保留，$S_e$ 由 R1268/1307 同一 $a_1$ 的 Gram 对偶固定。

令 $\ell_A=\bar\ell(v_{T_A})\ne0,\ M_i=(-2\mathcal W)^i A$。在 $t\ge1$ 时，原两端满足 $\ell_A S_g=M_0,\ \ell_A S_w=M_1=-D_*(1-b^3)$。再置 $\delta_2=-[b^d]M_2$。则完整四端为
$$
 \begin{split}
 \ell_A S_{g_2}&=M_2+\delta_2 M_0,\\
 \ell_A S_{w_2}&=M_3+\delta_2 M_1+2\ell_A\bar c_h\,\mathcal W(S_e).
 \end{split}                                                          \tag{5}
$$
确实 $\mathscr B(g,w)=0$，故 (4) 应用在 $w$ 给第一式。第四端源来自 $g_2-c_he$；正 Lie 输入多项式只含 $b^3$ 的幂，R1611.(27) 两边界标量皆零，且输出只含 $b^3$ 的幂，不会再有 $b^d$ 项（$d=3n+1$）。于是得到第二式。反射母列全含旧 $b=0$/新 $X=1$ 的标记。在原 P3 下，$M_1=-\chi^{-1}D(r)(1-b^3)$，故
$$
 M_2=2\chi^{-1}\mathcal W(D(r)(1-b^3)),\qquad
 M_3=-4\chi^{-1}\mathcal W^2(D(r)(1-b^3)).
$$
同一 $\chi\ne0$、同一 $r=[H^{-3}]_{<k}+\rho_1X^k+\rho_2X^{k+1}$ 贯穿这两层，P2 保持 R1672 §2 的原加权式。若 $\bar c_h\ne0$，第四端的额外 $\mathcal W(S_e)$ 及 (2) 中 $\bar c_h S_{L\jmath v}$ 都不删。若 $t=0$，原负前驱与 $D_*$ 的等式不成立；直接以 (1),(4) 于 $g,Lg,L^2g$ 三次作用即可给四端，包含 $S_g-\bar\eta S_e$。

## 三、两条允许测试与它们在原 Abel 核中的系数

若 $l=0<t$ 且 $c_h\in pW$，(3) 给 $\bar q^2\bar j_2=\bar j_{\rm C}\ne0,\ \bar q^2\bar j_{\rm C}=0$。故 $\bar\Omega_2,\bar\Omega_{\rm C}$ 是两个独立的 **whole** 输入。在这分支 (2) 的完整剩余源仅取前四项，$c_h,\eta$ 仍在下一位有贡献。$b_i\bmod p$ 都来自已定原期值。具体 R1233.6/.14 的同一自然配对给 $\overline{\mathscr B(v_U,v)}=\epsilon\kappa_{1233}L_{\rm per}(U)$，延拓到相同 $\mathbf k$ 的外系数线性；$b_i$ 对应 $U=T_{L^ig}$。这些 $U$ 是上节已定源的唯一 $\mathscr D^{-1}$，输入次数 $<d$。不另选四个标量。

以下系数算子便于同时读取两行及导数。用 R1672 的 $X=1-b^3,\ T=X(G/F)^3$，其切向一的复合逆为 $X(T)$，$f=F(X(T)),\ h=G(X(T))$。对原任一整输入 $j$ 定
$$
 A_j(y)=\sum_{i=1}^{n}\binom{3/2}{3i}y^i
    [T^{n-i}]\frac{f^5}{h^2}\,S_j(b(X(T))),\qquad b(X)=(1-X)^{1/3}.
$$
R1672.(4) 同一 Jacobian 的证明对任一两块之和成立，给
$R_0(x;\Omega_j)=-3\bar d_\zeta\epsilon\gamma^2\bar K_\diamond\, A_j(x/\bar A_\diamond^3)$。在第一、第二条测试上分别用 R1672.(2) 与本篇 (2) 全部整系数约化后相加；$R_0'$ 只需对 $y$ 微分并乘 $\bar A_\diamond^{-3}$。

特别 $t>l=0$ 时，令 $U=A_1 f^5/h,\ V=f^5D(r)(X(T))/h^2$，$U_n=[T^n]U,\ V_n=[T^n]V$。P3 下
$$
 U_n=\tfrac{3A_1}{4}L_{\rm per}(T_A),\qquad
 V_n=-\tfrac{3\chi A_1}{4}L_{\rm per}(b^2P_A).
$$
第一式由 $[T^n]f^5/h=[X^n](1-X)^{-2/3}F^{3/2}G^{1/2}$ 及 R1279.(7)。第二式用 R1279.(5) 给 $D_*(X)=2b^2 A R_A(X)$，$A\equiv A_1 G\bmod X^{n+2}$，同一换元后得 $2\chi A_1[X^n]R_AF^{3/2}G^{1/2}$。设 $\mathfrak F_y(H)=\sum_{i=1}^n\binom{3/2}{3i}y^i[T^{n-i}]H$，则
$$
 A_{j_{\rm C}}(y)=\frac{4\epsilon\kappa_{1233}}{3\chi A_1\ell_A^2}
       \{ U_n\mathfrak F_y(V)-V_n\mathfrak F_y(U)\}.                \tag{6}
$$
两归一 $\ell_A$ 分别来自 Lie 母及 period 原向量。若 $t>l\ge1$，这两个 $n$ 槽各自为零，即 $U_n=V_n=0$，但首行仍依赖两个实际 $b_i/p^l\bmod p$，不能以 (6) 的零值代替。

更一般若 $t>l\ge1,\ \bar c_h=0$，第二行的剩余为 $\bar b_3\bar g-\bar b_2\bar w$；第一行为 $\bar B_1\bar g-\bar B_0\bar w$，$B_j=b_j/p^l$，故这两行独立恰在 $\bar B_0\bar b_3-\bar B_1\bar b_2\ne0$ 时成立。在这个指定行列式非零的分支，两个原端各自属于 $V_{\mathcal M}$，任何共同根须同时杀 $\mathfrak F_y(U),\mathfrak F_y(V)$。行列式为零时二阶测试不给这项分离。$\bar c_h\ne0$ 或 $t=l$ 时仍用 (2),(3)，不从 (3) 推两行必独立。

## 四、全下一位行列式与实际三 CM 收缩

取真实共同根 $w_0\ne0,\ x_\star=w_0/\bar\beta_{\rm src}$，记 $u_i=R_0'(x_\star;\Omega_i)$，$i=\mathrm C,2$。在剩余 whole 中
$$
              J^\circ=u_{\rm C}\bar\Omega_2-u_2\bar\Omega_{\rm C}
                      \in\ker R_0'(x_\star).                         \tag{7}
$$
以各 $u_i$ 的任一整提升结合同一两个整 whole，给 (7) 的合法提升。独立分支若两 $u_i$ 中至少一个非零，则这是真非零测试。若两者皆零，则分别取两个原测试即可。其余分支 (7) 允许为零，不给新的非零结论。

对于整 whole $\Omega$，令
$$
 N_\star(\Omega)=-\bar K_\diamond\{\overline{C_\star(\Omega)/p}
                                    +D_\star(\Omega)\}+G_\star(\Omega).
$$
$C_\star$ 是 R1651.(11–14) 的完整实际 $\Theta_{\rm phys}$ 两块 cusp 行；$D_\star$ 是该篇 (9) 的全 SS 双槽，$G_\star$ 是 (18) 的 $v_2/h_F^{p+1}$、critical 及上尾。于是 (7) 的测试给原提升所必需的字面条件
$$
           u_{\rm C}N_\star(\Omega_2)-u_2N_\star(\Omega_{\rm C})=0. \tag{8}
$$
两 $u_i$ 皆零则须 $N_\star(\Omega_{\rm C})=N_\star(\Omega_2)=0$。分母 $p$ 只在两个 whole 各自的完整和上取。特别第二条的整 $C_\star$ 行是
$$
 b_1 C_{g_2}-b_0 C_{w_2}+b_3 C_g-b_2 C_w+c_h C_{L\jmath v}+\eta C_{L^3\jmath v},
 \qquad C_i=C_\star(\Omega_i).
$$
$D_\star,G_\star$ 按同一组约化系数合成。若 $v_p(c_h)=1$，$c_h C_{L\jmath v}/p$ 有真实首位；$v_p(\eta)=1$ 时末项同理，估值至少二时对应项才消。第一条按 R1672.(10) 保 $t=l+1$ 的 $\overline{\eta/p^{l+1}}\overline C_{L\jmath v}$，等深时包括全部第三端的 $C,D,G$。这说明只给四个剩余 Cartier 源不会自动给下一位。

还可沿 R1673 的同一全域原函数算 (8)。在整 whole 上从同一整线性选取的 $\widetilde T$ 取参考 $\mathscr D\widetilde T$；原 $S=\mathscr DT$。写 $r_b=1-b^3$，其唯一有界 $Z_\Omega=Z_0(b^3)+b^2Z_2(b^3)$（分别次数 $\le a-1,a-2$）满足
$$
 Y=B_H(T)+\frac{r_b Z_\Omega'-b^2 Z_\Omega}{r_b A},\qquad
 Y=\overline{(\nu_{\rm ord}\Omega-\mathscr D\widetilde T)/p}.
$$
用 R1651 的固定两 deck 核 $W_\pm$ 及相应配对，下式对两个匹配角色求和，置
$\tau=\mathrm{Res}_\infty(\mathscr D\widetilde T)_\pm W_\pm db$，
$B_\star(T)=\sum_{b^3=1}\mathrm{Res}\,B_H(T)_\pm W_\pm db$。
完整首 $p$ 加 $D_\star$ 化为
$$
 \overline{\tau/p}-B_\star(T)
 -A_1^{-1}\operatorname{CT}_X
   \left[\frac{\bar\Psi_\star(X)}{G(X)}
      (3X\partial_X+1) Z_\Omega((1-X)^{1/3})\right].               \tag{9}
$$
对每条实际测试用其原 $T$（含 $3\bar d_\zeta\epsilon\gamma^2$ 的物理尺度）。(9) 是 R1673 的全 SS 分部及三 CM 留数的合计；按 R1673.(16),(19) 以 (9) 替换 (8) 中两个相应括号时，$G_\star$ 仍保原整套高项。改 $\widetilde T\mapsto\widetilde T+pT'$ 的余数与 $\tau$ 的首位相抵。若只在某向量换物理提升，还须该改动真属于 $p\mathcal M$。式 (8) 消去的是这个共同 Hensel 参数；它的实际左端是否非零仍需证明。
