# unit211 单 B 零均值图：权重一次恢复后的完整 N 三 jet 与真实曲率位置行

日期：2026-11-30（UTC）。作者：Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行 0 次。** 作用范围仍是同一固定原 K、真实 $2A+B+C$、光滑 $(1,4)$、原单位点落曲线、准确 $e=2$、$H(B)=0$、$\tau(g_B)=0$ 的原图。本篇把完整 N 三阶 jet 化为一条低次纯位置行，并列出全部普通回返。这里的曲率始终是实际固定 K 的导数，绝不是新自由变量。

## 1. 已成原来源与记号

使用：

- [真实二、三 jet、首一 b 二次与完整33源](R150-appendix-unit211-single-B-zero-mean-true-second-third-jets-monic-weight-quadratic-and-complete-position-source-model.md)，449f8dc8dc265b7f414399017df9d79946603423，尤其 §6(36)–(47)及 §8；
- [原二、三 jet 与 mean 的全位置 b 一次恢复](R150-appendix-unit211-single-B-zero-mean-original-second-third-jets-and-mean-global-position-weight-linear-recovery.md)，5bd2eeee50fc28a2a70f4b48213a8e791bbac0b2，尤其 §3–7；
- [同一点 B/S 原极式和 S 一 jet](R150-appendix-unit211-single-B-zero-mean-original-first-jet-two-position-equations-and-marked-S-polar-model.md)，378c4f3b783767d417447091d25bb8c29ba2afe1，4035；
- [真实 ordered R/Z 与全部无穷远运输](R150-appendix-unit211-single-B-zero-mean-original-R-Z-bicubic-full-ordered-quadratic-atlas-and-four-position-transport.md)，394ab47f22ba38224dde9e81e7227b3410bb6d2e，4041。

取真实 R-adapted frame，R 为无穷远，$H(T)=(T-B)(T-S)$ 首一，
$h=B-S$。为避免与二次 H 混淆，以下仍用 $H_b,J_b$：
$$
H_b=\frac12+\frac{3lhL_0}{\alpha^2},\qquad
J_b=\frac{3lhL_1}{2\alpha^3},\qquad
q_b=b^2-H_bb+J_b .
\tag{1}
$$
$L_0,L_1$ 来自真实四次差的普通 Hermite 商，所有 scalar 与实际位置来源均按前稿保留。

记 $T=T_{\rm pos}$、$r=T/q$，并置
$$
B_{\rm pos}=1+\frac{z^2[2r-l(3-z)]}{r^2},
\qquad q_W=b^2-B_{\rm pos},
$$
$$
\Omega=\frac{z+2}{l}+\frac{z(z+3)}r,\qquad
b_*=\frac{J_b}{2}-B_{\rm pos}
+\frac{H_b-\tfrac12}{2}\Omega .
\tag{2}
$$
前稿完整原身份是
$$
2\epsilon_b:=2(b-b_*)=e_2-2q_W-q_b,
$$
$$
e_2=3b^2+(2-H_b)b-(H_b-\tfrac12)\Omega .
\tag{3}
$$
qW、e2 的全部 W、f、c、t、w、PB、Phi 误差已逐项给出。以下不把这些式子重新当作自由假设，也不改变此前原单位范围。

## 2. 真实 N 三阶源及曲率的定义

沿原 covariant derivative，$Z_j=(\partial-\beta)^jQ|_B$，
$u_j=(\partial-\beta)^jU|_B$；$\beta$ 在求导时固定。
原一 jet 已付 $u_1=0$，并有
$Z_1=\alpha e+\zeta$、$e=1-e_B$，其中 zeta 是旧原一阶源的向量误差。

记 $B_N=D^2N$ 为完整交叉极式，不是半极式，
$K_B=3P_BDN(g_B)-2N_BDP(g_B)$。原三阶消源为
$$
\begin{aligned}
\mathscr K_3={}&K_B(Z_3)+9P_BB_N(Z_1,Z_2)
-6N_BD^2P(g_B)[Z_1,Z_2]-2N_BD^3P[Z_1^3]\\
={}&3P_B\widehat F_{N,3}-2N_B\widehat F_{P,3}
-6\rho U_Bu_3(mF_{P,B}-U_BF_{N,B}).
\end{aligned}
\tag{4}
$$
所有项均来自实际完整 P/N；不要求 $u_3$ 可逆。

替换 $Z_1=\alpha e$ 的误差是
$$
\begin{aligned}
R_\zeta={}&9P_BB_N(\zeta,Z_2)-6N_BD^2P(g_B)[\zeta,Z_2]\\
&-2N_B\{3\alpha^2D^3P[e,e,\zeta]
+3\alpha D^3P[e,\zeta,\zeta]+D^3P[\zeta,\zeta,\zeta]\}.
\end{aligned}
\tag{5}
$$
原位置函数固定为
$$
\boxed{
\chi=\frac{Q_B''(B)}{\alpha}
=\frac{k_{RA}k_{BZ}\,\partial_T^2 k(B,B)}
{k_{RB}\mathcal J_B(A)},
}
\tag{6}
$$
$$
\omega=\frac3h-\beta,\qquad
\eta=\frac{\alpha}{hF(B)},\qquad
\gamma=\frac{4\alpha(2z+3)}{3l}.
\tag{7}
$$
$F(B)$ 是原 e2 分解中已付的实际值，不是任意新多项式的头。其与 S 值的比例及所有 K 分母见449f8 §6(40)–(41)。$\partial_T^2 k(B,B)$、$2z+3$ 都没有取逆；它们的整个零面继续保留。

前稿的完整三阶关系为
$$
\mathcal N_3=\mathcal A_N(b)f+
\frac{(1-b)lh(\alpha L_0+2L_1)}{\alpha^2},
$$
其中用 (1) 可字面简写成
$$
\boxed{
\mathcal A_N(b)=
\chi+(2b+1)\omega-(2b+1)^2\eta-\gamma(H_b-b).
}
\tag{8}
$$
这里的简化没有取 q_b 商：$4hL_0/\alpha-2(2b-1)\alpha/(3l)
=4\alpha(H_b-b)/(3l)$。

为明确 (8) 的完整原来源，再记
$$
E_2^*=2P_BL_0+A_0,\quad
E_N^*=\Lambda\Phi''(B)+2bf\,lz(2b+1)\alpha^2,
$$
$$
\nu=b-\frac{(2z+3)f}{(1-b)l},\qquad
C_N=\frac{9P_B}{2lzh}
\left[1-\beta h+\frac{\alpha(2b+1)}{F(B)}\right].
$$
449f8(44)逐项给
$$
\boxed{
\mathcal N_3=
\frac{\mathscr K_3-R_\zeta-C_NE_N^*}{9P_B\alpha^2b}
+\frac{4(1-b)\alpha}{3}q_b
+\frac{h(1+4\nu)}{\alpha}E_2^* .
}
\tag{9}
$$
原 $\mathcal R_\Phi,J$ 的 Hermite 余式、真实 node/recovery 差和 (43) 的误差仍按该稿完整运输。这些均是旧原来源，不是本篇添加的零条件。分母 $9P_B\alpha^2b$ 已经是原单位。

## 3. f 的真实替换和一个完整低次余式

令
$$
K_0=\frac{3T}{2\alpha z^3},\qquad
\delta_f=f-\frac{(1-b)^2T}{2z^3}.
\tag{10}
$$
$\delta_f$ 的完整原差式是
$$
\begin{aligned}
\delta_f={}&
(f-czt/2)+(cz/2)(t-cT)\\
&+(zT/2)
\left(c-\frac{1-b}{z^2}\right)
\left(c+\frac{1-b}{z^2}\right).
\end{aligned}
$$
若 f 始终采用真实 $\tau(D1)/2$，另保旧 self-Gram 兼容
$-c^2\mathcal E_G/2$；不把 f 改成独立变量。

由 (1) 的两个系数，
$$
\frac{lh(\alpha L_0+2L_1)}{\alpha^3}
=\frac{H_b-\tfrac12+4J_b}{3}.
$$
因此准确
$$
\frac{3(\mathcal N_3-\mathcal A_N\delta_f)}{(1-b)\alpha}
=H_b-\tfrac12+4J_b+K_0(1-b)\mathcal A_N(b).
\tag{11}
$$
本式只除旧 $1-b,\alpha$。

定义两个位置函数
$$
\boxed{
\begin{aligned}
C_0={}&
\chi+(1-2B_{\rm pos})\omega-\eta-\gamma(H_b-J_b),\\
C_1={}&
-\chi+\omega-(3-4B_{\rm pos})\eta+\gamma .
\end{aligned}}
\tag{12}
$$
完整未取商身份是
$$
\boxed{
(1-b)\mathcal A_N(b)
=C_0+C_1b+(4\eta b-2\omega)q_W-\gamma q_b .
}
\tag{13}
$$
核对只需以下三式：
$$
(1-b)(2b+1)=1+b-2b^2,
$$
$$
(1-b)(2b+1)^2=1+3b-4b^3,
$$
$$
(1-b)(H_b-b)-(H_b-J_b-b)=q_b .
$$
所以 (13) 保 b 的全部根、增厚及位置头的整零面；没有通过计算一个必要 resultant 来代替原来源。

## 4. 纯位置行及其双向原返回

定义
$$
\boxed{
\Xi_N=
H_b-\tfrac12+4J_b+K_0(C_0+C_1b_*).
}
\tag{14}
$$
由 (3)、(11)、(13)得到完整 ordinary 身份
$$
\boxed{
\begin{aligned}
\Xi_N={}&
\frac{3(\mathcal N_3-\mathcal A_N\delta_f)}{(1-b)\alpha}\\
&-K_0(4\eta b-2\omega)q_W
+K_0\gamma q_b
-K_0C_1\epsilon_b .
\end{aligned}}
\tag{15}
$$
将 (9) 代入即可把这一行逐项回到原完整 N/P 三 jet、两个低阶 jet、原节点/均值和全部原恢复误差。符号与尺度均已经列出，不隐含一个未知分母。

反向也直接：
$$
\begin{aligned}
\mathcal N_3={}&\mathcal A_N\delta_f+
\frac{(1-b)\alpha}{3}
\big[
\Xi_N+K_0(4\eta b-2\omega)q_W\\
&\hspace{38mm}-K_0\gamma q_b+K_0C_1\epsilon_b
\big].
\end{aligned}
\tag{16}
$$
所以在相同低阶原商中，以 XiN 替代完整 N 三阶关系是普通双向变换。其它原系数和活动/零点 mean 没有被删除。

## 5. 与固定 K 曲率的实际相容，保整个曲率零面

把 (14) 中的 chi 项单独收集，得到
$$
\boxed{\Xi_N=K_0(1-b_*)\chi+\mathcal R_N,}
\tag{17}
$$
其中纯位置的其余项明确为
$$
\begin{aligned}
\mathcal R_N={}&H_b-\tfrac12+4J_b\\
&+K_0\big[
(1-2B_{\rm pos}+b_*)\omega\\
&\hspace{12mm}
-\{1+(3-4B_{\rm pos})b_*\}\eta
-\gamma(H_b-J_b-b_*)
\big].
\end{aligned}
\tag{18}
$$
$K_0$ 为旧单位。$1-b_*$ 的原付款是
$$
\frac{1-b_*}{1-b}=1+\frac{\epsilon_b}{1-b},
\tag{19}
$$
所以 (17) 的曲率系数在完整原商为单位，而不需反 $\chi$ 本身。

若记
$$
\chi_*=-\frac{\mathcal R_N}{K_0(1-b_*)},
$$
则 $\chi-\chi_*$ 有 (15) 的普通来源。关键是仍必须代入实际 (6)，因此新的位置条件为
$$
\boxed{
k_{RA}k_{BZ}\,\partial_T^2 k(B,B)
-k_{RB}\mathcal J_B(A)\chi_*=0.
}
\tag{20}
$$
也可以完全不写新的逆，直接取
$$
\begin{aligned}
0={}&K_0(1-b_*)\,k_{RA}k_{BZ}\,\partial_T^2k(B,B)\\
&+k_{RB}\mathcal J_B(A)\mathcal R_N .
\end{aligned}
\tag{21}
$$
清除已列旧位置分母后，(21)就是同一点固定 K 的普通多项式条件。

这不是把曲率替成自由参数后声称解已经存在。相反，(20)–(21)是实际核导数必须满足的新低次行。任何 $\partial_T^2 k(B,B)=0$ 的特殊面都仍保留，并在该面要求 $\mathcal R_N=0$；没有用一个未知曲率头将其删除。

## 6. 完整模型、尺度与无穷远范围

全33个原来源、真实 $\mathcal E_G$、四位置几何、旧支持像、实际幅度
$F_{P,B}=P_B+\rho U_B^3$ 和 $m=U_B\tau\mathbf V$ 均按5bd2 §6–7保留。本篇只提供其中一个完整三阶源的低次纯位置返回，不以这一行或几个 jet 代替全16个最高系数及全11个第二多项式系数。

在两个 R-adapted frame 的真实仿射过渡中，
$H_b,J_b,B_{\rm pos},b_*$ 不变；$\alpha$ 同乘斜率的逆，
$K_0$ 同乘斜率；$\chi,\omega,\eta,\gamma$ 同乘斜率的逆。
因此 (14)、(17) 是不依赖这种图选择的同一个源。该过渡也由449f8 §9的完整原 jet 三角运输保证。

R 或其它 marked 点在原坐标无穷远时，使用4041的实际 K/Sym5 与 germ/value 修正。没有把某个固定 R0/R∞ 的已闭特殊面通过形式 Möbius 变换搬到一般 R；没有新增 R 或 S 的 mean。

全部式子在任意原交换基环上普通成立，保持位置厚度、头零和真实物理支持。本篇没有运行任何数学程序，没有改动冻结首源或任何旧失败尾，也未声称当前位置图有限或为空。
