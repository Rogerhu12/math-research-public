# R1641　指定母多项式的完整物理高度二读数、两个有理标记与四个混合项

2026-12-01。会话 Astra-serre-24b8836b-20261126；o1_theta_resume / root，global_route 窄核全标记桥。**状态：已证明真实母列身份、全部混合项与三个实际短槽；未证明原 P2/P3 不相容。** 设 $p=12g-1=6k-1>37$ 为素数，$a=2k,\ n=k-1,\ m=3k-1$。下文的 $B$ 是 R1589/1637 输入坐标，R1611 实际物理模型的坐标记为 $C=b^3=1-B$。$P$ 是同一首一 Jacobi，$P(1-C)=-P(C),\ P_0=P(0)=-P(1)$。分别以 $[T^d]$、$\operatorname{CT}_x$ 记普通系数和 Laurent 常数项。令 $\operatorname{car}_C F=\sum_{i\ge0}[C^{pi+p-1}]F\, C^i$；对有理微分则使用同一相对 Cartier，外输入作系数线性延伸。本文把完整标记母列识别为真实 $p^2$ log 的一个 Cartier 块，给出原偏置的逐行比较，并给出该块的四个有限混合项及不可删的 Fermat 商。未证明原 P2 与 P3 普遍不相容。

## 一、原母列与同一纯中心的高度二算子

设 $X=1-B,\ A_*(B)=XP(B),\ Z_B=BX,\ g_*(B)=-2(2B-1)P(B)+6Z_B P'(B)$。保持 $w(0)=0,\ w'=-B^aP^2/3$。R1589 定义的原母为
$$
 D_*=\operatorname{rem}_{A_*}(g_* w^p/B).
$$
R1611 的整物理族为 $F:b^3+s^3=1,\ E_F:y^2=x^3+3bs\,x+s^3-b^3$，纤维微分为 $dx/(2y)$。以 R1611.(6,11,18) 的字面 log 系数记
$$
 \mathcal V_p(C)=\overline{(\mathcal H_{p^2,F}-\mathcal H_{p,F}^{p+1})/p},
 \qquad W(C)=\sum_{i=0}^n[C^{pi+a-1}]\mathcal V_p(C)P(C)\ C^i .
$$
这恰是 R1611 的 $\mathcal W_2(A)(b)$，其中 $A=bP(b^3)$。实因输入的指数均为 $3h+1$，只有输出指数 $3i$，且 $p(3i)+p-1=3(pi+a-1)+1$。R1611.(20) 的 $b$ 次数界 $m-1$ 给 $\deg_C W\le n$。于是 $W=\operatorname{car}_C(C^{p-a}\mathcal V_pP)$。

精确的全域多项式身份为
$$
                         D_*(B)=2W(1-B).                            \tag{1}
$$
取内点 $B=\beta,\ P(\beta)=0,\ K_\beta=\beta(1-\beta)P'(\beta)$，在旧 $b$ 线上取 $t^3=1-\beta$ 的任何原升点。$\beta^a,K_\beta\in\mathbf F_p^\times$ 是 R1478/1549 的实际结论，例如 $\beta=b_0^3,\ b_0\in\mathbf F_{p^2}$ 给 $\beta^a=b_0^{p+1}$。因 $P'(1-\beta)=P'(\beta)$，R1307/R1611 的 $A'_t=3K_\beta/\beta,\ B_{{\rm good},t}=2\beta^{n+2}A'_t=6\beta^kK_\beta$。故
$$
 \mu_{t^p}=\frac{2\beta^p A'_{t^p}}
                   {B_{{\rm good},t^p}^{\,2} A'_t}
           =\frac{\beta^{1-a}}{18K_\beta^2}.
$$
对 $T_A\in\mathbf F_p[C]_{\le n}$，$\mathscr DT_A=A$，R1611.(27) 两项 $\ell_H,e_H$ 均严格为零。因 $(\mathcal JT_A)(t)=\mu_{t^p}^{-1}T_A((t^p)^3)$，有 $T_A((1-\beta)^p)=-2\mu_{t^p}W(1-\beta)$。R1604.(6–7) 的真实 $N_w=T_A(1-B)$ 给
$$
 w(\beta)^p=-3\beta^aK_\beta T_A((1-\beta)^p)
            =\frac{\beta W(1-\beta)}{3K_\beta}.
$$
乘 $g_*(\beta)/\beta=6K_\beta/\beta$ 就得 (1) 的内点。额外 $B=1$ 对应旧 $t=0$，此处 $A'_0=P_0,\ \mu_0=1/(2P_0^2)$，$T_A(0)=-W(0)/P_0^2$。由 $w(1)=-P_0T_A(0)$、$g_*(1)=2P_0$ 同得 $D_*(1)=2W(0)$。两多项式次数至多 $n$，这些是 $n+1$ 个不同点。没有选择 CM 自配对非零分支。

## 二、全 $r_0$ 的源及物理中心的短读数

置 $H=X^aP/P_0,\ r=[H^{-3}]_{<k}+u_1 B^k+u_2 B^{k+1},\ c_s=(s+1/2)^2[B^s]H$。原 P3 是 $D(r)=\chi D_*$，其中 $D(r)$ 是 R1570/R1589 的实际多项式，$\chi\in\mathbf F_p^\times$。高度二系数满足 $\mathcal V_p(1-C)=\mathcal V_p(C)$（亦由下节的两个整 log 的奇偶性直接得），而 $P$ 反射反号。反射 Cartier 微分给 $W(1-B)=-\operatorname{car}_B(X^{p-a}\mathcal V_p(B)P(B))$。注意两边微分换元均带负号，同时 $P(1-B)$ 再翻一次。于是全 P3 等价于同一 $\chi$ 下的全部 $0\le j\le n$ 行
$$
 3P_j\sum_{i=0}^{k+1}\frac{r_i c_{a-i}}{j+2a+1-i}
 =-\chi[B^{pj+p-1}] X^{p-a}\mathcal V_p(B)P(B),\qquad P_j=[B^j]P. \tag{2}
$$
这由 R1570 的 $D(r)=6\sum r_i c_{a-i}(\theta+2a+1-i)^{-1}P$。分母最小 $3k$、最大 $5k$。若施加实际两尖，$p\nmid7019$ 时 $u_1,u_2$ 就是 R1575.(6) 的同一对；P2 仍为 $[B^a]r X^{a-1}H=0$。未以任一短行取代所有 (2)。这里进入 R1611 的是指定母 $A$；没有把任意候选 $r$ 当成饱和 whole-MW 向量。

以下两处是无需自由 Hodge 常数的短 Taylor 读取。由 R1611.(24)，对 $F(C)=\mathcal V_p(C)$，将 $L_b^\dagger F=b\{9 C(1-C)F''+6(1-2C)F'-F/4\}$ 代入。其源在旧 $b=0$ 至少 $p-1$ 阶，在旧 $C=c=1/2$ 至少 $p-1$ 阶，因为原源的三项均含 $A^{p-1}$，后二者及 literal $E$ 的其余因子在这些位置整；在 $b=0$，除 $b$ 后得到 $C^{a-1}$ 整除所得源。两处物理 SS 的 $F$ 值均为 $-1$（R1511、R1611 §3）。故在 $C=0$，
$$
 F(C)=-\sum_{h=0}^{a-1}\frac{(1/6)_h^2}{(2/3)_h h!}C^h+O(C^a).
$$
首个下分母共振就在 $h=a$，不向其延伸。于是 $P_0w(1)=W(0)=-[C^{a-1}]P(C)\sum_{h<a}(1/6)_h^2 C^h/((2/3)_h h!)$。这是 R1500 §3 已给的同一最后安全槽的物理来源。

在 $y=2C-1$，$F$ 为偶多项式，故其中央一次初值严格为零。此处 $b\ne0$，齐次首段是 $(1-y^2)F_{yy}-(4/3)yF_y-F/36=0$。求系数到 $y^{p-1}$ 仅用到右端的 $y^0,\ldots,y^{p-3}$，分母 $2,\ldots,p-1$ 均单位。因此
$$
 F((1+y)/2)=-G_c(y^2)+O(y^{p+1}),\quad
 G_c(z)=\sum_{h=0}^{m}\frac{(1/12)_h^2}{(1/2)_h h!}z^h.
$$
对同一坐标的 $P((1+y)/2)=c_P y J_c(y^2)$，$c_P=P'(1/2)/2$ 为单位。原 Jacobi 方程给 $J_c={}_2F_1(11/12,11/12;3/2;z)$，它在 $h=g-1$ 终止，因 $11/12=1-g$ 于本域。相对 Cartier 在素域点 $c$ 的值为局部 $p-1$ 槽。由 $dC=dy/2$ 且 $2^{p-1}=1$，准确得到
$$
 W(c)=-c_P 2^{-(p-a)}
            [y^{p-1}](1+y)^{p-a}yG_c(y^2)J_c(y^2),
 \qquad W(c)=\tfrac32 P'(c)w(c).                                   \tag{3}
$$
第一式使用 $C^{p-a}$ 的 $W$，不是反射后的 $D_*$。第二式由第一节的中央节点 $C=B=1/2$。该卷积未判非零。

## 三、两位字面 log 的四个混合项

令 $L=bs,\ Z=C(1-C),\ S=1-2C,\ L^3=Z$；暂将 $L,S$ 视作独立整变量，再代回此曲线。定义
$$
 N(x)=x+3L/x+S/x^2,\qquad
 N^\sharp=x^p+3L^p/x^p+S^p/x^{2p},\qquad
 \Delta N=(N^p-N^\sharp)/p .
$$
$\Delta N$ 为整数 Laurent 多项式；整数 $3$ 固定，因此其 $x^{-p}$ 槽包括 $(3^p-3)L^p/p$，不能丢。按物理 Weierstrass 定义，对 $q=p,p^2$ 都有 $\mathcal H_{q,F}=\operatorname{CT}_x N^{(q-1)/2}$。置 $\operatorname{CT}_x N^m=L\widehat H(Z,S)$；由 $2i+3l=m$ 对每个 $L^iS^l$ 成立知 $i=1\bmod3$，确定整 $\widehat H$。其约化在曲线上正是 $P(C)$。定义
$$
 \delta\widehat H=\overline{\frac{\widehat H(Z^p,S^p)-\widehat H(Z,S)^p}{p}} .
$$
这里先按该整差相除再约化；$Z,S$ 的实际取值保持在两项内。

对 $j=-2,-1,0,1$ 令 $e_j$ 依序为 $1,0,2,1$，定义
$$
 L^{e_j}L_j=[x^{-j}]N^{m-1},\qquad
 L^{e_j}K_j=[x^{pj}]N^m\Delta N .
$$
整系数的 $L_j,K_j$ 均在 $\mathbf Z[Z,S]$，再沿原曲线约化。因为 fixed $x$ 指数 $h$ 对任一总幂 $d$ 的单项式给 $2i+3l=d-h$，恰给所示 $L$ 的模三余类。$\Delta N$ 中 $3L^p$ 的整数系数虽异于 $3^pL^p$，所示权仍相同。

在整环模 $p^2$，$N^{m(p+1)}=N^m\{(N^\sharp)^m+pm(N^\sharp)^{m-1}\Delta N\}$。$N^m$ 的指数范围 $[-2m,m]$ 只有零为 $p$ 的倍数，故第一项的 $\operatorname{CT}$ 正是 $\mathcal H_{p,F}\, L^p\widehat H(Z^p,S^p)$。第二项里 $N^m\Delta N$ 的指数严格在 $(-3p,2p)$，完整的 $p$ 倍数恰只须检查 $-2p,-p,0,p$。$(N^\sharp)^{m-1}$ 的对应槽约化为 $(L^{e_j}L_j)^p$。将 $\mathcal H_{p,F}^{p+1}$ 减去再除 $p$，得
$$
 \mathcal V_p=Z^a P\,\delta\widehat H
                      +m\sum_{j=-2}^1 Z^{a e_j}L_j^p K_j.          \tag{4}
$$

四个混合项还可直接由同一较短整数幂读取。置 $(d_{-2},d_{-1},d_0,d_1)=(S^p,3L^p,0,1)$，则
$
 L^{e_j}K_j
 =\overline{\frac{[x^{pj}]N^{(3p-1)/2}-\mathcal H_{p,F}d_j}{p}},
 \qquad j=-2,-1,0,1 .                                               \tag{4a}
$
因为 $N^m$ 的 $p$ 倍指数只有零，$[x^{pj}]N^mN^\sharp$ 就是显示的 $\mathcal H_{p,F}d_j$；先在整数 Laurent 环除 $p$ 再约化。特别 $L^2K_0=\overline{\mathcal H_{3p,F}/p}$，这一个真实 divided log 不能设为零。在中央 $S=0$，其值为
$
 L^2K_0(c)=\overline{\binom{(3p-1)/2}{(3p-1)/4}
                 (3L)^{(3p-1)/4}/p}\ne0:
$
分子阶乘中恰一因子 $p$，两个分母阶乘均小于 $p$，而 $L^3=1/4$ 为单位。这个单点值没有替换 $U_0$ 的完整 Cartier 读取。

反射不变亦可先看两 log：$p^2$ 层 $2i+3l=(p^2-1)/2$ 强制 $l$ 偶，$p$ 层 $l$ 奇但取 $p+1$ 次后亦偶。$Z$ 对反射不变。

写
$$
 U_j=\operatorname{car}_C(C^{p-a}Z^{a e_j}P K_j),\qquad
 W_{\rm mix}=m\sum_{j=-2}^1 L_j U_j .
$$
代 $Z=C(1-C),S=1-2C$ 后，$\deg K_j\le(m+p-pj-2e_j)/3$，由单项式剩余次数 $2(i-e_j)/3+l$ 得出。四个 $\operatorname{car}$ 输入的次数由上界依次至多 $16k-4,10k-3,16k-4,10k-3$；故 $U_{-2},U_0$ 次数至多一，$U_{-1},U_1$ 至多为常数。合计仅六个 $p$ 槽上界，但只适用于 $W_{\rm mix}$。余项是
$$
 W-W_{\rm mix}= C\,\operatorname{car}_C((1-C)^aP^2\,\delta\widehat H).
                                                                    \tag{5}
$$

## 四、Fermat 商回到真实全部母权

置 $w_1=w(1),\ w_c=w(1/2)$，并令
$$
 L_w(C)=\sum_{P(\beta)=0}\frac{w(1-\beta)^p}{C-\beta}.
$$
全根在 $\mathbf F_{p^2}$，故这是 $\operatorname{car}$ 对微分 $w(1-C)\,d\log P$ 的有理函数输出。确实每个简单极读其源留数于 $\beta^p$；多项式部分次数至多 $\deg w-1<p-1$。因 $3\,d w(1-C)=(1-C)^aP^2dC$，(5) 可直接作 Cartier 分部。对实际整 $\delta\widehat H$ 求导得到
$$
 d(\delta\widehat H)
 =\widehat H_Z^{\,p}Z^{p-1}dZ+
   \widehat H_S^{\,p}S^{p-1}dS-P^{p-1}dP ,
$$
偏导数在 $(Z,S)$ 上约化。利用 $\operatorname{Car}(dF)=0$，以及 $w(1-C)d\log Z$ 在 $0,1$ 的留数为 $w_1,0$、$w(1-C)d\log S$ 的有限留数仅为 $c$ 处的 $w_c$，相应多项式尾也均低于 $p-1$。于是
$$
 W=W_{\rm mix}+3C\{P L_w-(1-C)w_1\widehat H_Z+2 w_c\widehat H_S\}.
                                                                    \tag{6}
$$
两偏导是真字面 $P$ 的两列：$2Z\widehat H_Z+S\widehat H_S=nP$ 由整权 $2(i-1)/3+l=n$，$P'=S\widehat H_Z-2\widehat H_S$ 由曲线换元；因 $S^2+4Z=1$，得 $\widehat H_Z=SP'+2nP,\ \widehat H_S=nSP-2ZP'$。

特别 $W-3CP L_w$ 在每个内部 $C=\beta$ 严格为零，由 (1) 的逐点证明其两个值都是 $3\beta P'(\beta)w(1-\beta)^p$。$L_w$ 在无穷为 $O(C^{-1})$，故 $3CP L_w$ 的次数至多 $n$；在 $C=0$ 差的值是 $P_0w_1$，因此 $W-3CP L_w=w_1P$。六个槽的实际投影恰只含两个已标记标量：
$$
 W_{\rm mix}=3w_1\{P/3+Z\widehat H_Z\}-6Cw_c\widehat H_S .       \tag{7}
$$
所以 $W_{\rm mix}(0)=P_0w_1,\ W_{\rm mix}(c)=3P'(c)w_c/2$。两标量间并未证给定比例。

还可以完全分离这些真实混合槽。以模 $p$ 的 $L_j$ 定义，有
$$
 mL_{-2}=\widehat H_S,\qquad mL_{-1}=P/3+Z\widehat H_Z,\qquad
 L_1=3L_{-1}+2S L_{-2},\qquad L_0=-L_{-2}.                         \tag{8}
$$
前两式分别对 $\operatorname{CT}N^m=L\widehat H$ 的 $S,L$ 求导。第三式取 $\operatorname{CT}_x (x\partial_x N^m)=0$，再除 $L$。要核末式，原第二类物理 log 槽为 $\mathfrak g=[x^{-1}]N^m$：在原 cubic 上它是 $[x^{p-2}](x^3+3Lx+S)^m$（纤维微分乘 $x$）。R1611.(21–22) 的 $p$ 槽给 $\mathfrak g=D_E\mathcal H_{p,F}/c_L=2(SP+3ZP')$，用 $c_L=-1/(2\kappa),\ D_E(bsP)=-(SP+3ZP')/\kappa$。由 $[x^{-1}]x\partial_x N^m=-\mathfrak g$ 及 $N^m=N^{m-1}N$ 消去 $[x^{-2}]N^{m-1}$，恰得
$$
 (m+1)\mathfrak g=6mZL_0+3mS L_{-1}.
$$
代入 $m+1=1/2$、上列 $\widehat H_Z$，即 $mL_0=-nSP+2ZP'=-\widehat H_S$。这是多项式等式，包括 $Z=0$ 的两点。

因此 (7) 等价于下面两条真实齐次/仿射槽校准：
$$
 \boxed{\quad U_{-1}+3U_1=3w_1,\qquad
             U_{-2}-U_0+2S U_1=-6Cw_c .\quad}                     \tag{9}
$$
为证两式分别成立，将 (8) 代 $W_{\rm mix}$。所得零式的第一列是 $mL_{-1}$ 乘常数，第二列是 $\widehat H_S$ 乘一次式。在 $c$ 有 $L_{-1}(c)=0,\ \widehat H_S(c)=-P'(c)/2$ 单位；故该一次式必为某常数乘 $S$。再用 $mL_{-1}+S\widehat H_S/2=(1/3+n/2)P=-P/12$。$P$ 与 $S\widehat H_S$ 线性独立，因为在任一非中央根 $\beta$，后者为 $-2S(\beta)Z(\beta)P'(\beta)\ne0$，而前者为零；$n\ge7$ 确有这样的根。两列因此分离。反过来 (9) 代回立得 (7)。


实际上还可去掉三个不可能的输出槽。四个 $U_j$ 输入的最小 $C$ 阶依次至少为 $p,p-a,p+a,p$；结合 §3 的完整上界，$U_1=0$，$U_{-2},U_0$ 都是常数倍的 $C$。故 (9) 准确收紧为
$
 U_{-1}=3w_1,\qquad U_{-2}-U_0=-6Cw_c,
$
$
 \begin{split}
 w_1&=\tfrac13[C^{a-1}]P K_{-1},\\
 w_c&=\tfrac16\left(
 [C^{p-a-1}](1-C)^{2a}P K_0
 -[C^{p-1}](1-C)^aP K_{-2}\right).
 \end{split}                                                       \tag{10}
$
这些是原四混合项中仅三个真实槽；全部输入仍是 (4a) 的同一个物理整数多项式。没有假设它们相互独立，也没有删掉 (6) 的全部内点项。

在原两个有理标记上，若实际 P3 可解，则 $M(1)=\chi(U_{-1}+3U_1)/3$，且 $M(1/2)=\chi\,2^{-a}(4U_1-[C]U_{-2}+[C]U_0)/6$；这里的 $M=[Hr]_{\le a}$ 是新 $B$ 坐标，(9) 两式依次取常数或线性系数。这两式的混合槽仅用上节 $N^m\Delta N$ 和完整的整数 $3$ carry，未把六个可能的 $\operatorname{car}$ 槽当作独立常数。内点中 (6) 的 $P L_w$ 仍恢复完整的 $w(1-\beta)^p$，因此小维投影没有给全 (2) 一个小维秩界。本篇也不将单个中心的单位或另一条 principal-parts 单射转作所需的一般不相容。

来源为 R1500 §3、R1570、R1575、R1589、R1604、R1611 §§1、3、5、7–10 及 R1637。全部为纸证。


**root 独立逐式审校。** 回读 R1611.(6),(11),(18),(20),(24),(27)、R1570.(2)、R1549 的真实第二类 Hasse 和 R1612 的端点值，核全标记桥 (1) 的 $t\mapsto t^p$、一次权相位、$\mu$ 及附加点。由原非齐次 GM 源的准确零阶直接核两处安全 Taylor 窗及中央 $1/2$ 的相对 Cartier 参数，未将其零导初值移到一般 SS。整数常数 $3$ 的 carry、四个 $pj$ 指数、全部 $e_j$、首尾次数和 (4a) 的 $3p$ 分子均手核；没有运行程序。

对 (5)–(10) 用真整 Fermat 商求导后才作 Cartier 分部，保全部内部留数和外 Frobenius。初稿曾把 $CP L_w$ 的最高次数多算一阶；已在任何发布前按 $L_w=O(C^{-1})$ 更正为 $W-3CP L_w=w_1P$，并据此核定两标量式。另以两次 Euler 常数项恒等式复核 $L_0=-L_{-2}$，以中央与非中央简单根复核两列分离，最后用输入最小次数而非额外关系删去三个不可能槽。三个剩余槽只控制两个真实有理标记，整个 $D_*$ 仍含所有内点权。原全前缀、两自由槽、P2 与全部 P3 行仍须同时检验；O0–O6 全 OPEN。
