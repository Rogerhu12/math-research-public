# R1639　深度三处原有理有限线的唯一分歧跳与同挠域的高权 Robert 读取

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume / root。**状态：已证明原深度三的分歧跳与同一单位的高权读取；未证明高权值恒为本位单位。** 全文纸证。

保持 R1620、R1631、R1638 的全负原假设与标记 $A_*=A_d^{(D_F)}, V=A_*[p],D=\mathbf Q(V)$。本篇取 $s=3$、$\beta_F=0$。实际类 $\eta=(\phi_*)_*\delta_{p,F_*}(R)$ 在 $p$ 是 $A_*$ 的非零有限类。在原分裂 Tate 惯性集 $B$，使用同一 $a_\ell,m_\ell,i_w,r_w$ 与算术 Artin 余数和 $\Lambda_B$。置
$$
 q=p^2,\qquad e=q-1,\qquad a=1+e/2,\qquad k=\mathbf F_{p^2},\qquad
 K=\mathbf Q(\sqrt{-d}),\qquad \mathfrak p=p\mathcal O_K .
$$

## 1. 同一除域内的好约化模型与整坐标

定义 $A_g=A_*^{(-p)}$。R1614(M3) 在 $p$ 的平方类赋值为 $-3s=-9$，故 $A_g$ 在 $p$ 是原好超奇 $A_d$ 的单位扭，仍好超奇。$\chi_{-p}$ 是 $\omega^{(p-1)/2}$，因为 $p\equiv3\bmod4$，取判别式 $-p$。二扭在残余矩阵上作用为 $h\mapsto\det(h)^{(p-1)/2}h$；它保持行列式且是对合，故
$$
                   \mathbf Q(A_g[p])=D .
$$
固定 $\sqrt{-p}\in\mathbf Q(\mu_p)\subset D$ 和相应扭同构 $j:A_*\to A_g$。$C=\operatorname{Gal}(D/K)\simeq k^\times$，依 $A_g$ 的实际 CM 微分嵌入和 $\mathcal O_K/\mathfrak p$ 作用，以 $\chi_g:C\to k^\times$ 表 $A_g[p]$ 的标量。$\det$ 等于范数，故经 $j$ 识别的原 $V|_C$ 为 $\chi_g^{\,a}$，取 $\mathbf F_p$ 表示时另有其共轭 $\chi_g^{pa}$。$\gcd(a,e)=1$。$D$ 的唯一 $p$ 位 $w$ 的 $D_w/K_{\mathfrak p}$ 为 $e$ 次驯全分歧，$v_{D_w}(p)=e$，剩余域为 $k$。扭回时域等式和上述字符同时使用。

在 $p$ 极小 Weierstrass 式取 $T=-x/y$，微分首项 $dT$。$\widehat A_g$ 的 $\mathcal O_{K,\mathfrak p}$ 作用在完备整数环上整：$\mathcal O_K$ 乘法来自好模型；对任意当地整数经 $\mathcal O_K$ 逼近，每个固定幂次的系数在特征零由 $\lambda^{-1}(b\lambda(T))$ 给出，随 $b$ 连续，整数环闭合。这里 $\lambda$ 是同微分形式对数。写 $\mu_e$ 为 $K_{\mathfrak p}$ 的 Teichmüller 根。定义真正整严格坐标
$$
 X(T)=e^{-1}\sum_{\zeta\in\mu_e}\zeta^{-1}[\zeta]_{\widehat A_g}(T),
 \qquad X([\zeta]T)=\zeta X(T),\qquad X'(0)=1.                       \tag{1639.1}
$$
逆变换亦整。在 $X$ 坐标，$\lambda\circ T(X)=X+O(X^{q})$ 在特征零成立，因为非零项的次数全为 $1\bmod e$。选择 §4 的实物生成元 $P_g\in A_g[p]$，令 $\varpi=X(T(P_g))$。$A_g$ 在 $\mathbf F_p$ 的迹为零（惰性 CM），$\mathrm{Fr}^2=[-p]$；非零 $p$ 挠均在形式群中，$[p]$ 的线性系数 $p$、次数 $2,\ldots,q-1$ 的系数属于 $(p)$，次数 $q$ 的系数为单位。故 $v_p(\varpi)=1/e$，且 $c(\varpi)=[\chi_g(c)]\varpi$ 对所有 $c\in C$ 精确。这个 $\varpi$ 同时固定以下 Artin、导数和复周期取点的归一。

## 2. 实际 Kummer 扩张的唯一上下跳

取 $P_\eta\in A_*(\mathbf Q_p)$ 表 $\eta_p=\delta_{p,A_*}(P_\eta)$。在 $K'=K_{\mathfrak p}(\sqrt{-p})$ 上用 $j$ 将其看为 $A_g$ 的反号点。乘共同的 $p$ 进单位整数 $b=\# A_g(k)=(p+1)^2$ 杀剩余点，得形式核点 $P=[b]j(P_\eta)$；均匀赋值仍用 $v_p(p)=1$。实际对数值 $\lambda(P)$ 在反号部分，深度恰 $1/2$：形式对数和指数在 $K'$ 的极大理想上互为整点双射（分歧指数二，$1/2>1/(p-1)$）。反号线的正深度依次为 $1/2,3/2,\ldots$。如深度至少 $3/2$ 则 $\lambda(P)/p$ 已在极大理想，给一个 $p$ 原像；与 $[K':\mathbf Q_p]\mid4$ 的素于 $p$ 限制单射及 $\eta_p\ne0$ 矛盾。$b$ 和 $j$ 的变换只在本段计算扩张时使用，以下的同态仍取原 $\eta_D$。

在 $D_w$ 取 $[p]Q=P$。$Q$ 属形式群：超奇特纤的几何 $p$ 挠只有 $O$。由 §1 的 $[p]$ 系数或 Newton 多边形有 $v_p(T(Q))=1/(2q)$；确实深度 $\ge1/e$ 时所有项深于 $1/2$，深度 $<1/e$ 时唯一最低项为次数 $q$ 的项。$v_{D_w}(T(Q))=e/(2q)$ 的分母为 $q$。原 $q$ 个原像差全在 $D_w$，故 $E=D_w(Q)$ 恰为全分歧 $q$ 次 Galois 扩张，群为原 $\eta_D$ 的平移像 $V$（经 $bj$ 标记比较）。规范 $v_E(D_w^\times)=q\mathbf Z$，有 $v_E(T(Q))=e/2$。对每个非恒等 $\sigma$，
$$
 v_E\bigl(\sigma T(Q)-T(Q)\bigr)=q :
$$
$\sigma Q=Q+T_0$ 且 $T_0\in A_g[p]\setminus0$，$v_E(T(T_0))=q$，形式加法在第二变量的一次系数于闭点为一。选整数 $u,v$ 使 $u e/2+v q=1$，其中 $p\nmid u$。均匀元 $\Pi=T(Q)^u\varpi^v$ 给
$$
 v_E(\sigma\Pi/\Pi-1)=q-e/2=a.
$$
所有非平凡元相同，故唯一下跳为 $a$，Herbrand 换算在首跳以前为恒等，唯一上跳亦为 $a$。局部互反的上编号对应于是给
$$
 \eta_D(\operatorname{Art}_w U_a)=V,\qquad
 \eta_D(\operatorname{Art}_w U_{a+1})=0,\qquad
 U_i=1+\mathfrak m_{D_w}^{\,i}.                                      \tag{1639.2}
$$
参 [Milne, *Class Field Theory*, I §§1,4，特别 4.1–4.4（先在 Lubin–Tate 扩张上用 4.3，再按 4.4 取商）](https://www.jmilne.org/math/CourseNotes/CFT.pdf)。

## 3. 把原算术 Artin 精确写成一个有限系数

$a+1\le e$，故
$\mathcal O_{D_w}/\varpi^{a+1}=k[X]/X^{a+1}$，$X$ 对应实际 $\varpi$。常数由未分歧子环模 $p$ 给出。对任意当地非零元 $u$，允许其赋值非零，先置 $u_0=u\varpi^{-v_wu}$，把 $u_0$ 在此环的展开记 $U(X)$。定义
$$
 D_a(u)=[X^a]\,X\,U'(X)/U(X)\in k .
$$
$X\partial_X$ 保 $(X^{a+1})$，此定义与多项式代表无关，乘积转加法且杀 $p$ 次幂。Teich 常数在 $\eta_D$ 下为零。给 $\varpi$ 乘 Teich 常数不改其 Artin 值，而满 $C$ 对 $V$ 没有不变量；故 $\eta_D(\operatorname{Art}_w\varpi)=0$。

滤过 $U_i/U_{i+1}$ 作为 $C$-模为 $k(\chi_g^i)$。在 $1\le i\le a$ 只有 $i=a$ 可以出现 $V|_C$：两个特征指数是 $a$ 和 $pa\equiv e/2+p\bmod e$，后者大于 $a$。因 $|C|=e$ 可逆，$U_1/(U_{a+1}U_1^p)$ 的诱导滤过作为 $\mathbf F_p[C]$ 模也是半单的；最顶层 $D_a(1+\tilde b\varpi^a)=a b$，$p\nmid a$，因而其两维全保。固定等变同构
$$
 \Gamma_\eta(b)=\eta_D(\operatorname{Art}_w(1+\tilde b\varpi^a)),\qquad b\in k ,
$$
其中 $\tilde b$ 是任一整提升，由 (1639.2) 与两维相同可知它为同构。两个等变同态在唯一的顶层相等、在余商无到 $V$ 的映射，给出
$$
       \eta_D(\operatorname{Art}_w u)=\Gamma_\eta\bigl(a^{-1}D_a(u)\bigr).    \tag{1639.3}
$$
特别 $\Gamma_\eta$ 是由原 $\phi_*,\eta,\varpi$ 定义的非零标量识别，文中没有将其取成 $1$。相同式适用于 R1638 的全部虚单位及允许 $B$ 赋值的虚单位。眼前的 $D_a$ 是乘法微分的系数，不在高次数将 $p$ 进对数直接约化。

## 4. 变量原导子的高权代数 $L$ 值

令 $\psi_g$ 为 $A_g/K$ 的实际 Hecke 特征，$\mathfrak f_g=(f_g)$ 为完整导子。它和 $6\mathfrak p$ 的公共因子中没有 $\mathfrak p$；$p>7$，在 $p$ 取上述好极小微分，相应复周期格为 $\Omega_g\mathcal O_K$。选择素于 $6\mathfrak p\mathfrak f_g$ 的辅助理想 $\mathfrak a$ 使
$$
         N\mathfrak a-\psi_g(\mathfrak a)^a\in\mathcal O_{K,\mathfrak p}^{\times}.
$$
例如取 $D/K$ 中算术 Frobenius 为 $C$ 生成元的素理想，避开该有限集；两项模 $\mathfrak p$ 的指数分别为 $p+1,a$，两者不同模 $e$。这是选择平滑理想，不把它当作 $Z$ 的素因子。

取 $P_g$ 为 $\Omega_g/\psi_g(\mathfrak p)$ 的 Weierstrass 像，固定复与 $p$ 进嵌入。Rubin Def.7.16、8.1 给实际原导子 $\mathfrak f_g$ 挠点全 Galois 轨的平移乘积 $\Lambda$，Prop.8.2 给 $u_g=\eta_1^{(\mathfrak a)}(\mathcal O_K)=\Lambda(P_g)\in\mathcal O_D^\times$。写 $\Lambda_p(T)$ 为同一函数的 $p$ 极小模型形式展开，$T(X)$ 为 (1639.1) 的逆。由 Th.7.22(i)，$\Lambda_p(T(X))$ 为整单位级数。取 $[X^a]$ 再约化正给 §3 的 $D_a(u_g)$，因为求值点恰是 $\varpi$ 且 $p=0\bmod\varpi^{a+1}$。令 $\mathcal D$ 为 Rubin Def.7.19 的不变导数，即以 $\lambda$ 为参量的微分。先在特征零中计算
$$
 [X^a]\,X\,\frac{d}{dX}\log\Lambda_p(T(X))
   =\frac{\mathcal D^a\log\Lambda_p(0)}{(a-1)!}
   =12(-1)^{a-1} f_g^a\big(N\mathfrak a-\psi_g(\mathfrak a)^a\big)
                \frac{L_{\mathfrak f_g}(\bar\psi_g^{\,a},a)}{\Omega_g^{a}}. \tag{1639.4}
$$
第一步用 $\lambda(T(X))=X+O(X^{p^2})$ 及 $a<p^2$，导数在函数上取再于零点求值。第二步用 [Rubin, *Elliptic Curves with Complex Multiplication and the Conjecture of Birch and Swinnerton-Dyer*, Th.7.17、7.22 及其证明，印 pp.34–37](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=35)。Th.7.17 的公式本身带 $(a-1)!$ 及原导子 Euler 约定。两端在特征零精确约去同一阶乘后，左边因乘法对数导数整才可约模 $\mathfrak p$；没有在残域除以该阶乘。这里 $L_{\mathfrak f_g}$ 跳过全部 $\mathfrak f_g$ 素因子。事实上 $\mathcal O_K^\times=\{\pm1\}$，$\psi_g((b))/b\in\{\pm1\}$ 是原完整的有限特征（Rubin Prop.7.15 证明），$a$ 奇保其导子，故按 Def.7.14 亦等于原始 $L$ 值。$\mathfrak p\nmid\mathfrak f_g$，不能删 $\mathfrak p$ 的 Euler 因子。由于 $a>2$，此复 Euler 积在所取点绝对收敛且非零。由 Damerell 代数性、(1639.4) 和平滑因子单位，
$$
          \mathcal L_g:=L_{\mathfrak f_g}(\bar\psi_g^{\,a},a)/\Omega_g^a
                  \in K^\times\cap\mathcal O_{K,\mathfrak p}.
$$

以 R1638 的普通 $p$ 位像维数 $t$、严格类数维数 $c$ 记号，(1639.1)–(1639.4) 给出以下同原分支条件。

- 若 $t=1$，即普通 Selmer 群存在 $z_p=\eta_p\ne0$，则 R1638.2 迫 $\Lambda_B(u_g)=0$，故 $v_{\mathfrak p}(\mathcal L_g)>0$。这是一个非零高权代数值的真正整除条件。
- 若 $v_{\mathfrak p}(\mathcal L_g)=0$，则 $\Lambda_B(u_g)\ne0$，同一 $Z$ 至少有一个 $\ell\in B$ 及 $w'\mid\ell$，使这个真全局单位在 $w'$ 的剩余不是 $p$ 次幂。同时 $t=0$。还可判 $c=0$：取 $C$ 的不可约 $\mathbf Z_p$ 角色 $\chi$，其约化为 $\chi_g^a$ 与共轭组成的二维表示。$D$ 的根单位的 $p$ 部至多是圆分型（$[D:\mathbf Q]$ 素于 $p$，不能含 $\mu_{p^2}$），与 $\chi$ 不同。(1639.3) 非零、等变且杀所有 $p$ 次幂与该挠分量，故 $u_g$ 的整 $\chi$ 投影不属于 $\mu_D^\chi((\mathcal O_D^\times)^\chi)^p$；整投影合法因 $|C|$ 可逆。[Rubin, Cor.9.6、9.8，印 pp.46–47](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=47) 给 $\mathrm{Cl}(D)[p^\infty]^\chi=0$。限制 $\Delta$-等变类群映射于 $C$ 即得 $c=0$。于是 $\operatorname{Sel}_p(A_*/\mathbf Q)=0$ 且 $w(A_*)=+1$。
- 因此前一整除还适用于任何 $\operatorname{Sel}_p(A_*/\mathbf Q)\ne0$ 的情形，特别是 $w(A_*)=-1$。反向仅凭 $v_{\mathfrak p}(\mathcal L_g)>0$，只知这一个 $u_g$ 的加权和零，未定各个实际素因子残值或完整虚单位像。根数正且 $c=t=0$ 时仍未排除。$s=4$ 的好模型权一已见 R1638；$s\ge5$ 的 $\eta_p=0$。本篇没有在这两种情形另施深度三的分歧跳。

R978 的严格 Lubin–Tate/Robert 高系数用于固定 $j=0$ 曲线的环类范数及 Hurwitz 权。本篇取从原变量扭 $A_*$ 去掉**同一圆分二次特征**而得到的好曲线，挠域保持为 $D$，确定实际有理 Kummer 类的局部分歧跳并与 $\chi_g^a$ 匹配。高权代数值对哪些原指标是本位单位，以及正根数分支的同一 $B$ 上普通 Selmer 行的非零，仍待独立输入。


**root 独立复核。** 已手核行列式二扭是对合并保持同一个挠域、$a$ 与 $e$ 互素以及共轭指数 $pa\equiv e/2+p>a$。以实际反号点的对数深度 $1/2$，独立核 Newton 最低项、扩张次数恰 $p^2$、每个非平凡平移的差赋值及 Bézout 均匀元，得唯一上下跳而非只得导子上界；亲读 Milne I.4 的上编号和取商相容性。整 Teich 坐标的特征零对数在 $p^2$ 次前仅有一次项，故 (1639.4) 先在特征零取消真实阶乘，然后才由乘法对数导数的整性约化。另核全部局部元（含均匀元与常数）的 (1639.3)，保原 $\Gamma_\eta$ 而不设其尺度为一。

已亲读 Rubin Definitions 7.14/7.16、Theorems 7.17/7.22、Definitions 8.1、Proposition 8.2 与 Corollaries 9.6/9.8：满导子因有限特征取 $\pm1$ 且 $a$ 奇而不缩，根单位的圆分型与原 $\chi_g^a$ 不同；只有实际单位读数非零才由其整投影推出原严格类群核为零。复 Euler 积非零没有被用于推出 $p$ 进单位，正赋值和根数正的全部余支仍保留。R1638 的类群与本位维数均指原 $V$，未改成好模型的自然角色。全文纸证，未运行数学程序；O0–O6 全 OPEN。
