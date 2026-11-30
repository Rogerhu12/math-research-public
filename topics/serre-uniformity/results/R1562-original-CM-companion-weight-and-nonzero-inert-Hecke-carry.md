# R1562　原全标记正 Miller 列的 CM 伴随权、分裂本征及惰性一维补项

日期：2026-11-30。状态：下列完整模形式关系及至少一个惰性补项非零已证明；原 P2/P3 的不相容及 O0–O6 仍 OPEN。

设 $p=6k-1\equiv11\bmod12,\ p>37,\ N=k-1,\ a=2k$。R1554 的 $\eta=\eta(\tau),\ R=q^{1/6},\ c^2=-6912,\ r^3=c^{-1}$，原 Fermat 函数 $b^3=B,\ s^3=X=1-B,\ b\sim rR^{-1},\ s\sim-rR^{-1}$。$P$ 首一、次数 $N$，$\mathscr D=\{0,1\}\cup\{\beta:P(\beta)=0\}$ 为实际全部超奇 $B$ 标记。$w(0)=0,\ w'=-B^aP^2/3,\ \deg w=4k-1$。$\mathscr W=\eta^{4p}w/b^p$ 为已经证明的权 $2p$ 满六尖形式。下文所有良素数 $\ell$ 满足 $\ell\nmid6p$。

## 一、原 theta 的真正良对应

记 $g_d(R)=\sum_{\mathfrak a=(\alpha)}\alpha^d R^{N\mathfrak a}$，$\alpha\equiv1\bmod(1-\zeta_3)$，$d=3,2p-1$，沿用 R1554 的不计导子素理想规范。记 $A_\ell(d)=[R^\ell]g_d$。这是归一 CM 理想 theta 的实际良本征值。亦可不用一般本征定理直接验证：分裂时两素理想的局部级数分母为 $(1-\alpha^d T)(1-\bar\alpha^dT)$，常数积 $\ell^d$；惰性时唯一素理想范数 $\ell^2$，其合规生成元为 $-\ell$，局部级数 $1/(1+\ell^d T^2)$。乘其它素因子即给 $A_{\ell n}+\ell^d A_{n/\ell}=A_\ell A_n$，非整数下标按零。这里 $A_\ell=0$ 于惰性，且全范围在模 $p$ 下有
$$
                      \ell A_\ell(2p-1)=A_\ell(3).                  \tag{1}
$$
在分裂处 $\ell\alpha^{2p-1}\equiv\bar\alpha^3$ 用同一固定惰性 $p$ 的共轭，另一个素理想也是同样式；惰性处两边均零。

在满六层权 $u$ 上用通常 $T_\ell$，即双陪集代表 $\mathrm{diag}(\ell,1)$ 和 $\left(\begin{smallmatrix}1&6j\\0&\ell\end{smallmatrix}\right),\,0\le j<\ell$。它们的模六约化相同至中心 $\pm I$，$\ell\equiv\pm1\bmod6$ 且各权为偶；一般点的 $\ell+1$ 个不同循环子群各取一次。宽六尖真实 $R$ 的系数公式是 $a_{\ell n}+\ell^{u-1}a_{n/\ell}$。因 $\ell$ 奇，$R\mapsto-R$ 保此递推。R1554.(1–3) 于是给完整恒等
$$
             T_\ell\mathscr W=A_\ell(2p-1)\mathscr W,\qquad
             T_\ell(E_4/s)=A_\ell(3)\,E_4/s .                       \tag{2}
$$
特别 $\ell\equiv5\bmod6$ 时是真对应的 $\ell+1$ 项和为零。这与在级九 CM 源作坏 $U_3$ 有别：令 $\tau=3z$ 后，三个 $(\tau+3i)/3$ 仅差整数且 $j$ 相同。坏算子本身不产生三个不同几何靶的消去。

物理坐标为 $E_F:v_f^2=u_f^3+3bsu_f+s^3-b^3,\ \omega=du_f/(2v_f)$，同 R1486/1549。$c_4(E_F)=-144bs,\ c_6(E_F)=864(2B-1)$，Tate 框中则是 $E_4,-E_6$。$E_4=-r^{-2}\eta^8bs$ 由立方恒等及首项固定，$E_6=c(2B-1)\eta^{12}/2$。故共同标度为 $d\eta^2,\ d^2=-1/(12r)$：四、六次幂同时匹配这两个不变量，两者只剩无关偶权的共同正负号。换言之 $\eta^{2u}F$ 的物理函数为 $d^{-u}F$。$\ell$ 同源 $\phi_C:E_F\to E_{F,C}$ 对于指定目标标记的物理短框有 $\phi_C^*\omega_C=\mu_C\omega$，同一框归一 Hecke 公式为 $\ell^{-1}\sum_C\mu_C^u F_C$。比较全函数时 $d^{-u}$ 为共同标量。对 $\mathscr W$ 得
$$
      \sum_C\mu_C^{2p}\,\frac{w(B_C)}{b_C^p}
                =\ell A_\ell(2p-1)\frac{w(B)}{b^p}.                 \tag{3}
$$
在 $B_C=0$，$w(B_C)/b_C^p$ 是正则函数且恰有四阶零；不能把它读成一个极或先对 $b_C=0$ 作除法。$B_C=1$ 的 $w(1)$ 始终保留。在超奇点，目标的 $b_C,s_C$ 均在二次域，内部用 R1559 已先在原 $b$ 线上证明的两立方下降；两个端点用 $0,1,\mu_3$。两物理短框的 $\mathrm{Fr}_{p^2}=[-p]$，内部用 R1559，端点也是同一常判别式的 $v_f^2=u_f^3\pm1$；特征零迹 $a_p$ 的相同结论在此直接由 $\mathbf F_p$ 上立方置换计点给出 $a_p=0$。因而各 $\ell$ 线都是二次域子群，商映射在该域定义；几何商与指定靶间的保原点同构亦在该域，因两边 $\mathrm{Fr}_{p^2}$ 为同一中心标量。故 $\mu_C\in\mathbf F_{p^2}^\times$，几何目标的选定有向满六标记在同域；偶权不受中心号影响。CM 点可能有不同子群给同构标记或同 $j$，式 (3) 总按原子群计数。

## 二、实际第二类列的加权及唯一有界代表

令
$$
 g(B)=[u_f^{p-2}](u_f^3+3bs u_f+s^3-b^3)^{(p-1)/2}=-2H(B),
 \qquad H=(2B-1)P-3BXP' .
$$
此处 $g$ 在物理框的恒等式及 $g(x)\in\mathbf F_p^\times$ 于 $\mathscr D$ 是 R1547/49 已付；端点 $g(0)=g(1)=-2P(1)$ 亦非零。物理 $\eta_f=u_f\omega$ 有绝对 Cartier $\mathcal C\eta_f=g^{1/p}\omega$（奇三次乘幂的实际次数保证无第二个 Cartier 槽）。在各超奇 $\mathcal C\omega=0$。可分 $\phi_C$ 的第二列为
$\phi_C^*\eta_{f,C}=(\ell/\mu_C)\eta_f+c_C\omega+dR_C$，用常判别式物理 Vélu 第二列或 cup 配对给该 $\eta_f$ 系数；在可分 Vélu 模型 $R_C$ 为核点弦函数之和的实际有理函数，不能把任意特征 $p$ 的上同调等号当作有理精确。R1491 的同一式可直接对有限 étale 核复用：$\sum_{Q\in C}u_f(P+Q)\omega(P)=\ell u_f(P)\omega(P)+c\omega(P)+dR$ 由逐个标准弦加法求导，接靶短坐标尺度给 $\ell/\mu_C$。这里也可把精确项直接写明。对非零核点 $Q$，令 $m_Q(P)=(v_f(P)-v_f(Q))/(u_f(P)-u_f(Q))$；短 Weierstrass 加法公式直接给 $d m_Q=(u_f(P)-u_f(P+Q))\omega$。归一 Vélu 横坐标为 $u_f(P)+\sum_{Q\ne O}(u_f(P+Q)-u_f(Q))$，故第二列正是 $\ell\eta_f-\sum_{Q\ne O}u_f(Q)\omega-d\sum_{Q\ne O}m_Q$。再按实际靶尺度运输，其 $\eta_f$ 系数为 $\ell/\mu_C$，精确项仍是这个真有理函数的微分。所有恒等先在一般点计算，再全局延拓，所用分母不含 $p$。

Cartier 杀精确项，从而
$$
                         \mu_C^{p+1} g(B_C)=\ell\,g(B)              \tag{4}
$$
在每个实际 SS 标记成立。

把 (3) 在二次域取 $p$ 次，$\mu_C^{p^2}=\mu_C$；乘 (4) 并用 (1)，得到权 $p+3$ 的几何标记向量
$$
     F_{\rm ss}=g(B)\big(w(B)/b^p\big)^p,\qquad
     \ell^{-1}\sum_C\mu_C^{p+3}F_{{\rm ss},C}
                    = A_\ell(3) F_{\rm ss}.                         \tag{5}
$$
定义
$$
 R_*=\operatorname{rem}_{XP}\!\left(\frac{g(B)w(B)^p}{B}\right),
 \qquad \mathscr F_*=\eta^{2(p+3)}b^2R_*(B).
                                                                    \tag{6}
$$
余式以 $\deg R_*\le N$ 唯一规范，分母 $B$ 与 $XP$ 互素。$b^2R_*(B)=F_{\rm ss}$ 在 $XP=0$ 由 $b^{p^2}=b$ 验证；在 $B=0$ 两边为零，在 $B=1$ 右边按原 $w(1)$ 计算。$\mathscr F_*$ 是满六尖形式：仿射处全正则，宽六每个尖 $\eta^4$ 单零，$b,s$ 各单极、$B$ 三阶极，所以极大次数项仍给零阶 $(p+3)/2-2-3N=2$。向量并非恒零：若全部内部 $w(\beta)=0$，则 $w'=-B^aP^2/3$ 令每个内部零至少三重，$B=0$ 零为 $a+1$，总数 $3N+a+1>4k-1$（$k>1$）。更一般内部零至多 $\lfloor(2k-2)/3\rfloor$。这些是分配 $B=0$ 零后的严格多项式次数计数，未使用正定性。

原 P3 要求同一 $\chi\ne0$ 有 $M(X)=\chi B^a w(B)^p$ 于 $XP(B)=0$，且 $M(1)=1$ 单独保留。因此可定义
$$
 R_M=\operatorname{rem}_{XP}\!\left(\frac{g(B)M(1-B)}{B^{a+1}}\right),
 \qquad \mathscr F_M=\eta^{2(p+3)}b^2 R_M(B).
$$
真 P3 当且仅当 $R_M=\chi R_*$ 连同该端点归一；$g,B$ 在全部 $XP$ 节点均为单位。这一步也保留 $M(1-B)/b^{p+2}$ 在 $B=0$ 没有合法直接取值：该处在 (5) 是由实际 theta 四阶零所赋的零。P2、$M$ 的原前缀及原整除并未撤掉。

## 三、好 Hecke 在整个满六块的延拓及惰性补项

在满六射影群 $S_3\times A_4$ 上，Fermat 商由 $A_4$ 内正规 Klein 四群的商给出（R1486 该连通无歧四盖）。在 $B$ 上的剩余群是 $(A_3)_2\times (C_3)_3$。可取第一因子生成元作用为 $(b,s)\mapsto(\zeta b,\zeta^{-1}s)$：它是 $S_3$ 三轮换，二级奇置换交换 $B,X$ 并共轭轮换为逆。第二因子是 $\tau\mapsto\tau+2$ 的类，其由 $R\mapsto\zeta R$ 和两首项给 $(b,s)\mapsto(\zeta^{-1}b,\zeta^{-1}s)$。$\eta^4$ 的模群乘子在第一因子为一、在第二因子为 $\zeta$，例如由 $T$ 的 $\zeta_6$ 和 $S$ 的负号，R1552 已锁此满六标量。因此 $\eta^{2(p+3)}=(\eta^4)^{3k+1}$ 在第二因子乘 $\zeta$。$\mathscr F_*$ 的两个角色分别为 $\zeta^2,\zeta^2$，在 Klein 群上平凡。

良 $T_\ell$ 对剩余群的共轭是 $\operatorname{diag}(\ell,1)$ 在模六的作用。于 $\ell\equiv1\bmod6$ 两个因子均不动；于 $\ell\equiv5\bmod6$ 二级因子不动，三级 $C_3$ 取逆（直接对 $\tau\mapsto\tau+2$ 共轭），Klein 核仍不动。于是相应整尖形式除以 $\eta^{2(p+3)}$ 后，全函数域必分别为
$$
               b^2 L(B)\quad\text{或}\quad b s^2 L(B)
$$
的形式。确实九个 $b^i s^j,\ 0\le i,j\le2$ 是在 $\overline{\mathbf F}_p(B)$ 上的角色基；$\ell\equiv5\bmod6$ 时输出的两角色为 $\zeta^2,\zeta$，除以公共 eta 因子以后，要求 $i-j=2,\ i+j=0\bmod3$，故 $i=1,j=2$。一般有限 $B$ 点无极给 $L$ 无极；即使在 $B=0,1$，$B,X$ 三阶零，外因子各处的零阶都小于三，也不允许 $L$ 的有限极。全部尖处外因子的极阶分别为二、三，$\eta^{2(p+3)}$ 各有 $3k+1$ 阶零；尖性给两块均 $\deg L\le k-1$。这些论证在与 $p$ 互素的群阶 $72$ 下直接作用于几何约化的截面，不要求 Hecke 代数半单。

分裂类的 SS 值已经由 (5) 确定。$b^2 L$ 在所有 SS 标记为零时，$N$ 个不同内部 $P$ 根和 $B=1$ 共 $N+1$ 个不同的 $B$ 给 $L$ 零，故此整个块上限制单射。惰性类的全部 SS 值为零；$b s^2$ 已杀两个 CM 端，内部 $N$ 点只迫 $L$ 为 $P$ 的常数倍。因此在**整个**模曲线上，
$$
 \begin{aligned}
 T_\ell\mathscr F_* &= A_\ell(3)\mathscr F_* &&(\ell\equiv1\bmod6),\\
 T_\ell\mathscr F_* &= c_\ell\,\mathrm{Ha}_{\rm mod}\,\eta^8 s
                                               &&(\ell\equiv5\bmod6).
 \end{aligned}                                                       \tag{7}
$$
这里 $\mathrm{Ha}_{\rm mod}=d^{p-1}\eta^{2(p-1)}bsP$ 为权 $p-1$ 的真 Hasse 模形式，Tate 展开为一。确 $d^{p-1}=-r c^k$，用 $m=(p-1)/2$ 奇、$r^3=c^{-1}$、$12^m=1$（$p\equiv-1\bmod12$ 给 $(3/p)=1$）。$\eta^{2(p+3)}bs^2P=d^{-(p-1)}\mathrm{Ha}_{\rm mod}\,\eta^8s$；没有将不同权的形式直接认同。$c_\ell=-[R^\ell]\mathscr F_*/r$，因为 $\eta^8s\sim-rR$，而 $\mathscr F_*$ 无 $R^1$ 槽。$\eta^8s=-r^2 E_4/b$ 是 (2) 的物理反射臂：$\tau\mapsto\tau+3$ 在 $R$ 中给 $-R$，由首项正号交换 $b,s$，$\eta^8$ 在该平移下不变。故 $\eta^8s$ 的所有惰性良 $T_{\ell'}$ 为零，分裂特征为 $A_{\ell'}(3)$。乘上 $\mathrm{Ha}_{\rm mod}$ 后的同一等式仍是在权 $p+3$ 内读取：两权 Hecke 的 $\ell'^{\,u-1}$ 因子相差 $\ell'^{p-1}=1\bmod p$，Hasse 的完整尖展开为一，$q$ 展开原理即可。特别任意两惰性良算子的乘积杀 $\mathscr F_*$。

至少一个 $c_\ell$ 确为非零。反设全为零，写 $\mathscr F_*=\sum f_jR^j$。第二因子角色给 $j\equiv2\bmod3$。每个奇 $j$ 且 $p\nmid j$ 若满足此同余，必含某个惰性良素数 $\ell\equiv5\bmod6$ 的奇次方。由 $T_\ell\mathscr F_*=0$ 的系数式，逐次去掉 $\ell^2$，直至恰一次时得 $f_j=0$。于是
$$
                \mathscr D_*=\mathscr F_*(R)-\mathscr F_*(-R)
$$
的整个尖展开只有 $p$ 倍槽。它是同权的全局模形式，第二项是满六 deck 变换。此平移模二为换位、模三为恒等，故交换第一因子的 $\zeta^2$ 与 $\zeta$ 两特征；原 $\mathscr F_*$ 在 SS 上非零，SS 限制等变，所以 $\mathscr D_*$ 在至少一个 SS 点非零。考虑真正的权零函数 $\mathscr D_*^{p-1}/\mathrm{Ha}_{\rm mod}^{p+3}$。在该尖其展开是 $p$ 次幂，故其全局微分为零，完美几何常数域上该函数是 $p$ 次幂。然而在这个 SS 点，$\mathrm{Ha}_{\rm mod}$ 是简单零（内部由 $P$ 的简单性，两端由 $b,s$ 的简单零；满六至 Fermat 无歧），而分子非零，极阶 $p+3$ 不可被 $p$ 整除，矛盾。这证明 (7) 的一维补项至少被某个真正的惰性良对应击中。它不由某个矩阵秩或先验的全模普通性推出。

结论应用到同一 $M$ 时要求 $\mathscr F_M=\chi \mathscr F_*$，所以所有 (7) 的 $c_\ell$ 同乘这一个 $\chi$，原两端仍由第二节给定。该两步 Hecke 关系及至少一个惰性补项非零，尚未证明原 $S_2,S_3$ 与 P2 的指定比例不相容。

**来源。** R1486、R1491、R1502、R1547、R1549、R1551–54、R1559、R1561；完整归一列和本篇源于纸面推导。

**根复核。** root 回读原 G=E₄/s 的完整 CM 识别、实际常判别式 g=−2H 和全满六十二尖；独核好对应的宽六系数式、四/六次尺度 d、真实 Vélu 第二列及 μ^(p+1)g_t=ℓg_s、SS 全二次域下降、两个角色与两个有限多项式块、Hasse 的真实权和 cℓ 归一。最后的非零论证逐项核了惰性素因子的奇赋值递推、不同 deck 角色的 SS 限制，以及真正权零函数的非 p 倍极阶。没有将这个至少一处的非零转为两条指定 S 行的非零。全文纸证，未执行数学程序。
