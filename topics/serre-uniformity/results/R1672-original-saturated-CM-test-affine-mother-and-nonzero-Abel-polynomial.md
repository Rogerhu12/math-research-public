# R1672　原饱和 CM 测试、完整仿射母列与一个非恒零 Abel 多项式

2026-12-01。全篇纸证。取 $p=6k-1\equiv11\bmod12,\ p>37,\ a=2k,\ n=k-1,\ m=3k-1$，$W$ 为原有限未分歧系数环，剩余域记 $\mathbf k$。本篇构造原 whole-MW 格的一条本原整测试，算出其准确饱和除数，并在 CM 同余深度严格大于该除数的分支，将它的全部剩余 Abel 系数直接写在原仿射 $r$ 的同一输出上。对所有充分大 $p$，若原 P3 成立，这个指定整测试上的首层多项式不恒零。最后给真正共同根处同一测试的下一位，保留等深与只差一层的分支。

## 一、整 CM 同余理想给一条实际饱和输入

用 R1268–70 的 $q=Q_{\mathcal H}$、$\Lambda=\mathbb A e=X_{\rm Lie}\oplus Y_{\rm Lie}$、$\mathscr B$、$\ell(t)=\mathscr B(e,t)$。取 R1269.(1) 的 $a_{\rm CM}$，$g=a_{\rm CM}e,\ \ell(g)=1,\ \eta=\mathscr B(g,g)=\chi_{\rm CM}(a_{\rm CM})\ne0$；$\eta$ 在 $W$ 中允许是非单位。令 $\mathcal R=\mathbb A^{\rm ev}/Wa_{\rm CM}$，$\lambda=q^2\bmod Wa_{\rm CM}$。原 $qY_{\rm Lie}=g^\perp\cap X_{\rm Lie}$ 本原且 $q|Y_{\rm Lie}$ 单射；$r\mapsto qre$ 给 $\mathcal R\simeq Y_{\rm Lie}$。因此有唯一
$$
 w=q r_h e\in Y_{\rm Lie},\qquad qw=g-\eta e,\qquad
 q^2r_h=a_{\rm CM}-\eta,\qquad \lambda r_h=-\eta\quad\text{于 }\mathcal R .
$$
这里 $q^2\mathcal R\hookrightarrow\mathbb A^{\rm ev}$ 是原整嵌入。用 $\mathscr B(g,e)=1$ 即可在 R1269.(3) 取该校正；泛纤维 $\lambda$ 可逆，整 $r_h$ 的存在来自前面的本原像，未在残余环除 $\lambda$。

写原完整点对数 $v=xe+qy e,\ x_0=x\bmod Wa_{\rm CM}$，$I=(x_0,y)$。令 $b_0=\mathscr B(g,v),\ b_1=\mathscr B(w,v)$。取 $y$ 的唯一 even 提升 $\widetilde y$ 满足 $\ell(\widetilde y e)=0$（任意提升加 $t a_{\rm CM}$ 使该值增加 $t$）。由于 $q$ 自伴，$b_0=\chi_{\rm CM}(x),\ b_1=\chi_{\rm CM}(\widetilde y)$。取唯一 $s_x\in\mathcal R$ 使 $x-b_0=q^2s_x$，并置 $H_v=q s_xe-\widetilde y e$。对原 $\mu(r)=(ry,-rx_0),\ \Phi(r,s)=q^2re+qse$，有整恒等式
$$
                 \Phi\mu(r_h)=b_1g-b_0w+\eta H_v.                  \tag{1}
$$
确实 $(a_{\rm CM}-\eta)\widetilde y e=b_1g-\eta\widetilde y e$，而 $xw=b_0w+qs_x(g-\eta e)=b_0w-\eta qs_xe$。换成 R1269 原无穷列校正的 $b_1$ 时其值只差 $\eta$ 的倍数，故三元理想仍是该文 (4) 的真实整理想。以下固定所选 $e$ 给出的字面 $w,b_1$。

令 $t=v_p(\eta),\ l=\min(t,v_p(b_0),v_p(b_1))$，零的赋值取 $+\infty$；记 $B_j=b_j/p^l,\ E_\eta=\eta/p^l$。则 $\Phi\mu(r_h)$ 在 $\Lambda$ 中的准确整阶是 $l$。下界来自 (1)。若 $t>l$，则 $q\bar w=\bar g\ne0$，两个剩余向量 $\bar g,\bar w$ 在相反的 deck 且非零；$\bar B_0,\bar B_1$ 至少有一个非零，故达到下界。若 $t=l$，对 $\Phi\mu(r_h)/p^l$ 施 $q^2$ 得 $-E_\eta\Phi\mu(1)$；由 R1270 §1 的 $y\in\mathcal R$ 为 $W$-本原，以及 $\Phi$ 的两个本原像落在相反的 deck，$\Phi\mu(1)$ 本原，同样达到下界。这也覆盖 $b_0,b_1$ 比 $\eta$ 同时更深的情形。

由于 $\Phi$ 为整本原嵌入，$\mu(r_h)/p^l\in M^{\rm sat}$。沿 R1273、R1635 的实际 $\iota=\mathcal D h$，记 $\Omega_j=-d_\zeta\iota(j)$（$j=g,w,H_v$），得到真实整 whole 输入
$$
 \Omega_{\rm C}=B_1\Omega_g-B_0\Omega_w+E_\eta\Omega_{H_v}
            \in\mathcal M=-d_\zeta\iota\Phi(M^{\rm sat}).            \tag{2}
$$
此处 $B_1=b_1/p^l$ 与 R1651 不变微分的同名首导数不同，以下用 $A_\diamond$ 表示已经包含该微分首导数的 R1651 常数。三个右侧输入均在原 pure 格中；whole 成员性由左侧同一关系给出。特别 $t\ge l+2$ 时在模 $p^2$ 已只余两端；$t=l+1$ 时仅在模 $p$ 如此。

## 二、两个物理源及原仿射前缀

写旧节点坐标 $C=b^3$，新坐标 $X=1-C$，旧 $A=bP(C)$，$P$ 是同一 $n$ 次首一 Jacobi 多项式，$A_1=P(1)=-P(0)$。以 $w_J$ 区别于整 Lie 向量 $w$：$w_J'(X)=-X^a P(X)^2/3,\ w_J(0)=0$，次数 $<p$。令
$$
 g_J=-2(2X-1)P+6X(1-X)P',\qquad
 D_*=\operatorname{rem}_{(1-X)P(X)}\!\left(\frac{g_J w_J^p}{X}\right).
$$
分母在全部这些节点可逆。R1641 §1 还将该列锁定为物理 height-two 行 $2W(1-X)$，这里只需它的全标记定义。

若 $t\ge1$，R1269.(3–5) 给 $\bar g=v_{T_A}/\bar\ell(v_{T_A}),\ \bar w=v_{b^2P_A}/\bar\ell(v_{T_A})$，其中 $\mathscr DT_A=A$。R1279.(3–5) 所取唯一归一原函数满足 $\Phi_A(C)=w_J(1-C)$，从真实导数、$P(1-C)^2=P(C)^2$、$C=1$ 处的零及次数 $<p$ 得出；全部节点上
$$
              \mathscr D(b^2 P_A)(b)=-2 A'(b)\,w_J(X)^p
                                      =-D_*(X) \quad(A(b)=0).
$$
在内部 $\beta=1-b^3$，$A'(b)=3K_\beta/\beta,\ K_\beta=\beta(1-\beta)P'(\beta)$，且 $g_J(\beta)=6K_\beta$；在 $b=0$，$\beta=1,\ A'(0)=P(0),\ g_J(1)=2P(0)$。等式两边在 $C$ 的次数均 $\le n$，这些 $n+1$ 个不同的 $C$ 确定全多项式，包含额外端 $\beta=1$。原 $\mathcal S(\iota v_T)=-3\epsilon\gamma^2\mathscr DT$，故 $t>l$ 时
$$
 S_{\rm C}=\mathcal S(\bar\Omega_{\rm C})
 =u\{\bar B_1 bP(C)+\bar B_0D_*(X)\},\qquad
 u=3\bar d_\zeta\epsilon\gamma^2/\bar\ell(v_{T_A})\in\mathbf k^\times . \tag{3}
$$
负号两度出现给第二项的正号。对 $t=l$ 不删 (2) 的第三向量。

R1589、R1621、R1629 的原仿射测试取
$$
 H=(1-X)^aP(X)/P(0),\quad
 r=[H^{-3}]_{<k}+\rho_1X^k+\rho_2X^{k+1},\quad M=[Hr]_{\le a}.
$$
若原 P3 成立则存在同一 $\chi\in\mathbf F_p^\times$ 使 $D(r)=\chi D_*$；P2 为 $[X^a]r(1-X)^{a-1}H=0$。原 M 在此坐标 $M(0)=1,\ M(1)=\chi w_J(1)^p$，后一值可以为零。若已用 R1575 的两尖固定 $\rho_i$，在它规定的范围沿用那一组值。下节对这组真实 $r$ 成立，并且只靠其固定低前缀即可，因而不必假定两尖消元在例外素数可逆。

## 三、全 Abel 多项式及有限低系数证书

先设 $t>l$。令 $F(X),G(X)$ 为 R1275/R1651 在 $b=1$ 的两个原解，取常项一。$\xi=zG/F,\ X=z^3,\ T=\xi^3=X(G/F)^3$；记 $X(T)$ 为其切向一的复合逆，并置 $f=F(X(T)),\ h=G(X(T))$。R1273.(28) 在此支给 $bP(C)=A_1G(X)\bmod X^{n+2}$。定义
$$
 J(T)=\frac{f^5}{h^2}\{\bar B_1 A_1 h+\bar B_0 D_*(X(T))\}.
$$
在 P3 下直接以 $\chi^{-1}D(r)$ 代 $D_*$。这是同一原 $r$ 的整段输入，不需从 SS 点恢复导数。置 $y=x/\bar A_\diamond^3$，$x$ 为 R1651 的原首层变量，则有多项式恒等式
$$
 -\frac{R_0(x;\Omega_{\rm C})}{u\bar K_\diamond}
   =\sum_{i=1}^{n}\binom{3/2}{3i}y^i[T^{n-i}]J(T).                \tag{4}
$$

证明。对 (3) 的整个和在 $b=\infty$ 取 R1651.(7,11,15) 的原剩余留数。两 deck 测试分别为 $b\,\mathrm{pp}_{\le0}((1-X)^{-1/3}\Psi)$、$b^2\mathrm{pp}_{\le0}((1-X)^{-2/3}\Psi)$。乘相应输入并用 $b^2db=-dX/3$。无穷点的分歧度三消去分母三，而 $X$ 线的无穷留数为负的 $X^{-1}$ 系数，故结果为 $[X^{-1}](1-X)^{-2/3} S_{\rm C}\bar\Psi$。这里 $S_{\rm C}$ 在右边以 $b=(1-X)^{1/3}$ 展开。删去的严格正次在两个多项式乘子下均到不了 $-1$；临界 $i=k$ 本身也读不到该槽。由 $d\xi/dz=b^{-2}F^{-2}$ 得 $T X'(T)/X=b^2F G$。令 $j=n-i$，原每一单项的读取是
$$
 [X^j]\,b^{-2} S_{\rm C}\frac{F^{4+3j}}{G^{3+3j}}
   =[T^j] S_{\rm C}(X(T))\,f^5/h^2;
$$
对左侧作系数留数后代 $T=X(G/F)^3$ 即得。此处 $F^p=1+O(X^p)$ 只在所列短窗内替换，所有 $\binom{3/2}{3i}=\binom{m+2}{3i}$ 均为单位。式 (4) 的系数恒等在任意共同根检验之前已成立；$i=0$ 本来不属于该 Abel 核。

**非恒零。** 对所有充分大 $p$，在 $t>l$ 及原 P3 下，(4) 的多项式非零。若 $\bar B_0=0$，则 $J(0)=\bar B_1 A_1\ne0$。其余情形若 (4) 为零，则 $J\equiv0\bmod T^n$，必存在 $c\in\mathbf k$ 使
$$
                     D(r)(X)=c\,G(X)\pmod{X^n}.                    \tag{5}
$$
下证对所有实际低前缀这一接触均不可能，包含 $c=0$。由 R1570、R1589.(1) 的全系数，置 $P_j=[X^j]P,\ c_s=(s+1/2)^2H_s,\ H_s=[X^s]H$，则
$$
 [X^j]D(r)=6P_j{\cal F}(j),\qquad
 {\cal F}(z)=\sum_{i=0}^{k+1}\frac{c_{a-i}r_i}{z+2a+1-i}\quad(0\le j\le n).
$$
原 $P_j/P_0=(5/6)_j^2/((4/3)_j j!)$ 与 $G_j=(1/2)_j^2/((4/3)_j j!)$ 在所用窗首尾均非零。因此 (5) 迫
$$
 {\cal A}(z)=(z+5/6)^2{\cal F}(z+1)-(z+1/2)^2{\cal F}(z)=0
                       \quad (z=0,\ldots,k-3).                     \tag{6}
$$
令 $z_i=i-2a-1,\ -1\le i\le k+1$，$L(z)=\prod_{i=-1}^{k+1}(z-z_i)$。全部极至多简单，且与所列零点互异：代表 $z_i+p$ 在 $2k-3,\ldots,3k-1$。$\mathcal F(z)=U/z+O(z^{-2})$，故 (6) 两项在无穷远的 $Uz$ 相消。于是
$$
          Q(z)=L(z){\cal A}(z)/z^{\underline{k-2}}
                      \quad\text{为次数至多五的多项式}.            \tag{7}
$$
这里 $z^{\underline h}=\prod_{j=0}^{h-1}(z-j)$。对 $i=0,\ldots,6$，实际 $k\ge8$，读 $Q(z_i)$ 时仅用固定的 $r_i,r_{i+1}$。乘入分母前的留数是
$$
 (z_i+5/6)^2c_{a-i-1}r_{i+1}-(z_i+1/2)^2c_{a-i}r_i.
$$
用 $c_{s-1}/c_s=s(s+a)/(s+1/2)^2$，以 $L'(z_0)c_a/z_0^{\underline{k-2}}\ne0$ 作公共归一，(7) 在七个节点的值为
$$
 v_i=d_i\{(i-1/3)(i-2/3)r_{i+1}-(i-7/6)^2r_i\},\qquad
 d_0=1,\quad \frac{d_{i+1}}{d_i}
   =\frac{(i+2)(i+7/6)(i-1/3)}{(i-7/6)(i-5/6)^2}.                \tag{8}
$$
具体地 $L'(z_i)=(-1)^{k+1-i}(i+1)!(k+1-i)!$，其除 $z_i^{\underline{k-2}}$ 后的相邻比是 $(i+2)(i+7/6)/((i-7/6)(i-2/3))$；再乘 $c_{a-i-1}/c_{a-i}$ 即 (8)。$a=1/3,\ k=1/6$ 都指模 $p$。七个节点相差一，必须有 $\Delta^6v_0=0$。

这最后一个条件是固定有理数的还原。低 $H_j$ 为 $(1/2)_j^2/((4/3)_j j!)$，故
$$
 H_0=r_0=1,\quad (j+1)(j+4/3)H_{j+1}=(j+1/2)^2H_j,\qquad
 i r_i=-\sum_{j=1}^i(i+2j)H_j r_{i-j}\quad(i\le7),
$$
后式来自 $H r'+3H'r=0$ 在原低前缀的系数。以下以辅助模数 $31$ 手算这些固定有理数；各递推直到所需端点分母都是 $31$ 的单位（在 (8) 的比只用 $i\le5$）。$H_0,\ldots,H_5=(1,6,4,18,16,23)$，$r_0,\ldots,r_5=(1,13,18,27,3,14)$；$d_0,\ldots,d_6=(1,27,24,7,10,0,0)$；故 $v_0,\ldots,v_6=(11,13,24,25,15,0,0)$。$r_6,r_7$ 仍 $31$ 整，末两个 $d_i$ 已零。于是
$$
 \Delta^6v_0=11-6\cdot13+15\cdot24-20\cdot25+15\cdot15
                   \equiv18\pmod {31}.                             \tag{9}
$$
这证明 (9) 左端作为固定有理数非零。除去其分子、分母与上述有限有理递推分母的素因子，即得所称对所有充分大 $p$ 的矛盾。$31$ 只用于证有理数非零，无须在辅助模数构造原族。由此 (4) 对这条实际饱和输入非恒零；它的次数至多 $n$，有 $y=0$ 因子，故该分支的原非零共同根在几何底域中也至多 $n-1$ 个不同值。并未证明给定 $w_0$ 上 (4) 的值非零。

## 四、同一指定测试在共同根处的完整下一位

固定真实非零共同根 $w_0$，用原 $x_\star=w_0/\bar\beta_{\rm src}$ 和同一整提升。对 $j=g,w,H_v$ 定 $C_j=C_\star(\Omega_j)\bmod p^2$ 为 R1651.(11–14) 的完整有限 cusp 行，即两 deck 分别取到 $m+2,m+3$，保实际 $\Theta_{\rm phys}$ 及 $q_6$ 相位；$D_j=D_\star(\Omega_j)$ 是 (1651.9) 的全 SS 两主部，$G_j=G_\star(\Omega_j)$ 是 (1651.18) 的全高度二源、临界和上尾。记 $\mathbf t=(B_1,-B_0,E_\eta)$，向量的三个位置依上序同取。R1651.(16–20) 在 (2) 上给
$$
 \bar C_*^{-1}\mathrm{Ob}(w_0)(\Omega_{\rm C})=
 -\bar K_\diamond\left\{\overline{(\mathbf t\cdot\mathbf C)/p}
                     +\bar{\mathbf t}\cdot\mathbf D\right\}
       +\bar{\mathbf t}\cdot\mathbf G
           \pmod{\mathbf k R_0'(x_\star;\Omega_{\rm C})}.            \tag{10}
$$
约简导数来自 (4) 时用 $dy/dx=\bar A_\diamond^{-3}$。此处只对同一 whole 成员的总和除 $p$，因为 $C_\star|_{\mathcal M}\in pI/p^2 I$；三个单端未必都在 $pW$。亦可按 R1668.(4),(7) 用该整 Hecke 元的完整第一位、正测试 $\bar W_+$ 与修正负测试 $\bar W_- -\eta_\star D_{\rm tail}$ 读取 (10)，包含三 CM、proper 无穷项与 $\ell_H$。

若 $t=l+1$，在第一括号中除 $p$ 后的第三项是 $\overline{\eta/p^{l+1}}\ \overline C_{H_v}$；其 $D,G$ 项才消失。若 $t\ge l+2$，第三项至模 $p^2$ 全消。若 $t=l$，三个整输入与其原系数都保留，应从 (2) 的完整首层求 $R_0'$，(3–5) 的两端公式不作等深替代。共同根提升时，(10) 的导数倍数须对所有实际测试取同一个标量；仅在某一测试上首层多项式不恒零不确定那一共同标量，也未证明原 P2 与 P3 一般不相容。
