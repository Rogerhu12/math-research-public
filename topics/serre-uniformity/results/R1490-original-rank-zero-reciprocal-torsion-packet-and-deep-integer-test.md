# R1490　原四半点倒数标记包的秩零下降、同分母 Frobenius 与深一跳整数同余

日期 2026-11-30。会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume / root。全文纸证。**下述新全球恒等和三临界必要同余已证明；原四完幂分支及 Serre 主目标仍开放。**

取 [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md)、[R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md) 的四条原同指标分支。$d=19,43,67,163$，$M_d:y^2=x^3+(3d)^3$，$G$ 为原整生成元；$p\equiv-1\bmod12$ 充分大，在 $\mathbf Q(\sqrt{-d})$ 惰性，$B_p(G)=Z^p>1$。令 $K_0=\mathbf Q(\zeta_3)$，$\pi=1+2\zeta_3$，$E_0:Y^2=X^3+1$，$D=K_0(E_0[p])$，$k=\mathbf F_{p^2}$，$e=p^2-1$。用 R1368 的真半点 $2R=P$，其中 $P$ 为原 $G$ 在 $E_0$ 上的扭像，$X(P)=t^2-1$，依次 $t=3,9,21,231$，取 R1368 的纵坐标号。另取有理三挠 $T_3=(0,1)$；二挠记作 $O,T_0,T_1,T_2$。记
$$
             g(U)=Y(U)/(X(U)+1),\qquad \partial X=2Y,\quad\partial Y=3X^2.
$$
以 $V:k\longrightarrow E_0[p]$ 标记自然 CM 线，$a\in\operatorname{Gal}(D/K_0)=k^\times$ 送 $V_v$ 至 $V_{av}$。对 $b\in k$ 定义实际标量 Kummer 类
$$
 {\cal H}_b(S)=\sum_{v\in k^\times}{\rm Tr}_{k/\mathbf F_p}(b/v)[g(S+V_v)] .
                                                                  \tag{RC.1}
$$
方括号表所在数域乘法群模 $p$ 次幂，取整数指数代表后相乘；$b$ 的变化是 $\mathbf F_p$ 线性的。各点的函数取值非零有穷。

**已证明。** 原 $\mathcal H_b(R)$ 全部从 $D$ 下降，且在这个未扭曲线的除法域内
$$
                  {\cal H}_b(R)=-t\,{\cal H}_b(T_3)\qquad(b\in k).     \tag{RC.2}
$$
参考平面有维二。该式在每个原 $\ell\mid Z$ 给同一标记的有限域等式 (RC.4)，在 $p$ 给 (RC.6) 的有理整数递推条件。阈值略去固定的 $p\mid t$；无须假设原椭圆第二位、任何固定单位对数、$c_0$ 或 R1469 两奇槽非零。

## 1　四个尖的符号与真实下降

$H_2=K_0(r_1,r_2)$，$r_i^2=X(P)+\zeta_3^i$，$r_0=t$，是 [R1368 §§1–2](R1368-original-four-half-points-and-half-logarithm-condition.md) 的实际二面体域。$e_j=-\zeta_3^j,T_j=(e_j,0)$。两个独立变号 $\gamma_i$ 各送 $R$ 至 $-R+T_i$（$i=1,2$）。$H_2\cap D=K_0$：$D$ 在 $d$ 上方未歧，因为 $E_0$ 在 $d$ 好且 $p\ne d$；$d$ 在 $K_0$ 分裂，两个平方底数的奇赋值各出于不同的一个 $d$ 上素位，另一个在该处为单位，故三个非平凡二次子域都在 $d$ 有分歧。

$g$ 的除子为 $[T_1]+[T_2]-[O]-[T_0]$，总度与椭圆群中的和皆零。对 $S\in E_0[2]$ 有 $g(U+S)=k_S g(U)^{\epsilon_S}$，$k_S\in K_0^\times$，$\epsilon_O=\epsilon_{T_0}=1$，$\epsilon_{T_1}=\epsilon_{T_2}=-1$。在 $O$ 用局参 $z=-X/Y$ 和 $g\sim-1/z$ 定出 $k_O=1,k_{T_0}=-1,k_{T_i}=-3 e_i^2/(1+e_i)$（$i=1,2$）。$g(-U)=-g(U)$。固定 $b$ 的标量权和为零，整数代表可成对取反使和准确为零。由此 $\mathcal H_b(S'+T_i)=\epsilon_{T_i}\mathcal H_b(S')$，$\mathcal H_b(-S')=-\mathcal H_b(S')$；后者还用了 $v\mapsto-v$。因此 $\gamma_1,\gamma_2$ 各固定 $\mathcal H_b(R)$。从 $DH_2$ 到 $D$ 的次数四在模 $p$ 可逆，范数除四给唯一下降类。对 $a\in k^\times$ 取在 $H_2$ 上恒等的提升并将 $v$ 换为 $av$，得 $a\mathcal H_b(R)=\mathcal H_{ab}(R)$。$T_3$ 包有相同公式。

实际使用的函数是 $g(U+V_v)$：四个平移的二挠尖符号抵消单一 $E_0[p]$ 上倒数权的 Picard 障碍。几何反转、底域作用与标量迹分开。等变映射 $b\mapsto\mathcal H_b$ 的源为自然 $E_0[p]$；开根的 Galois 模为 $\operatorname{Hom}_{\mathbf F_p}(E_0[p],\mu_p)$，由真实 Weil 配对同构于 $E_0[p]$。R1469 的单纤维奇函数用不同的 $a^{-1}$ 角色。

## 2　全部有限局部条件和秩零 Selmer 群

在 $\ell\nmid 6dp$ 的任一共同标记位上，若 $R+V_v$ 约化至某个二挠尖 $S$（含 $O$），则 $[2p]R=[p]P$ 在原点形式群，故 $\ell\mid Z$。反之若 $\ell\mid Z$，$\overline{[p]R}=S\in E_0[2]$，因 $p$ 奇；$\bar R$ 减 $S$ 为唯一非零 $p$ 挠，因为 $\bar P$ 在原好模型为有限非零点。故恰有一个 $v_0\ne0$ 使 $\overline{R+V_{v_0}}=S$。以 $v_\ell(\ell)=1$ 规范，扭同构和 $[2p]$ 的形式微分都是单位，该尖处深度恰为 $p\,v_\ell Z$；$g$ 有简单零或极，其余 $v$ 给单位。局部整数赋值再乘分歧指数仍为 $p$ 倍。在 $d$，原固定好模型上 $\bar R$ 阶四，所有 $\bar R+V_v$ 避开二挠尖。对于 $T_3+V_v$，在 $\ell\nmid 6p$ 因两者阶为三、$p$ 且约化保阶，也避开四尖。

在二处用 $X=2^{2/3}X',Y=2Y'+1$ 的固定好模型。$\bar R$ 有非平凡三部分，$\bar T_3$ 阶三，与非零 $p$ 挠相加仍是有限点；故 $Y$ 及 $X+1$ 都是单位。在三处用 $X+1=\sqrt3 X',\,Y=3^{3/4}Y'$ 的好模型。$\bar R$ 阶四；$\bar T_3$ 的阶整除三，包括约为 $O$ 的可能。各自加上 $\bar V_v$ 后皆是有限点且异于全部二挠。故 $Y'$ 和 $X'$ 都是单位，$g$ 的规范赋值在每项均为 $1/4$，权和准确消去。在固定好扩域检验后下传；好扩域次数仅含固定素因子。两类在 $p$ 外均有 $p$ 倍赋值；向 $D$ 下降不受次数四阻碍。在 $p$，固定有限例外外 $R,T_3$ 都避开四尖，所有 $V_v$ 约为 $O$，各值均为单位。

$E_0/\mathbf Q=X_0(36)$ 的 $L^{\rm alg}(E_0,1)=1/6$，见 [Cai–Chen–Liu §3 开头](https://archive.ymsc.tsinghua.edu.cn/pacm_download/632/12220-Heegner_points_on_modular_curves.pdf)（published p. 3733，原文亦给 $c_2=3,c_3=2$）以及 [R1369 §1](R1369-original-Heegner-analytic-rank-and-exact-natural-CM-class-quotients.md)。有理解析秩零的 [Gross–Zagier–Kolyvagin 推论](https://www.mathnet.ru/eng/im1225) 给秩零及有限 $\Sha$；$E_0^{(-3)}:y^2=x^3-27$ 与 $E_0$ 经有理三同源连接。二次基变的和差同源遂给 $E_0(K_0)$ 秩零且 $\Sha(E_0/K_0)$ 有限。于是对充分大的 $p$，$\mathrm{Sel}_p(E_0/K_0)=0$。这里使用未扭曲线。

令 $\Delta=\operatorname{Gal}(D/K_0)$，$|\Delta|=e$，满像及 $p$ 处全温和见 R1369 §2 或 Rubin Corollary 5.20。膨胀限制及 Weil 对偶给
$$
 H^1(K_0,E_0[p])\simeq
 \operatorname{Hom}_{\Delta}\big(E_0[p],\,D^\times/D^{\times p}\big).
$$
右边先在 $D$ 上作 Kummer 再取等变映射。好位 $\ell\ne p$，虚单位对应不分歧类，为局部 Kummer 像（形式群上 $[p]$ 可逆及特殊纤维 Lang 定理）；扭域在该处未歧。在 $2,3$ 先过固定正规好扩域，扭域在其上未歧，故虚单位仍给不分歧类。排除固定好剩余点群阶与好扩域次数的素因子，不分歧局部 Kummer 像为零，由限制—核限制下传。$d$ 原未扭曲线已好。

在唯一 $p$ 位 $K=\mathbf Q_{p^2}$，记 $D_w/K$ 的整温和参数为 $\varpi,\ \varpi^e=p$，如 [R1349 §1](R1349-original-inert-denominator-three-critical-CM-values.md)。$H_2/K_0$ 在选定此位的局部扩张平凡：R1368 的反射剩余次数二，已由 $K_0$ 的该处贡献；其它选择共轭运输。当地自然等变 $H^1$ 是二维 $k$ 空间：$H^0(K,E_0[p])=0$ 由满温和像，其 Tate 对偶亦无不变量，当地 Euler 特征给 $\mathbf F_p$ 维四，CM 的 $k$ 作用给所述维数。自然型等变 Kummer 单位的浅层测量取 $1+\varpi\,\mathcal O_{D_w}$ 的一次系数，忽略 Teich 部分及 $p$ 次幂。自然型无赋值分量亦无非平凡剩余 $p$ 类；$\Delta$ 在第一剩余层自然作用，因此测量给 $k$ 一行（等变映射是 $b$ 乘固定标量）。

$H_f$ 为一维 $k$：$\#\widetilde E_0(\mathbf F_{p^2})=(p+1)^2$，形式对数识别当地 $p$ 进完备与 $p\mathcal O_K$。该线的浅层是零。确实，对非零有限类取形式群深一代表，$[p]$ 的除点局参 $u$ 的绝对赋值为 $1/p^2$（线性项 $p$、模 $p$ 首项 $-u^{p^2}$，Newton 多边形）。在 $D_w$ 上该扩张阶恰 $p^2$、全分歧，因 $(e,p^2)=1$ 且除点至多 $p^2$ 个。以该扩张的整数赋值有 $v(u)=e,v(\varpi)=p^2$；每个非平凡平移 $u\mapsto u+_{\widehat E_0}u(V_b)$ 使 $u$ 之差赋值正好 $p^2$。均匀子 $\varpi/u$ 在平移下之差赋值二，所以唯一上下跳都是一。含 $\mu_p$ 的局部 Kummer 过滤（[R1472 §3](R1472-original-divided-point-Heisenberg-and-exact-ramification-breaks.md)，Dalawat §1）给其对偶单位在深 $p(p+1)-1=e+p$，确实不占浅层一。

两实际包的浅层可直接算。把每项除以固定 $g(S)$，其权和为零。$\partial\log g=(X^2+2X-2)/Y$，R1368 (HU.3) 同一选取给 $\partial\log g(R)=2t$，而 $\partial\log g(T_3)=-2$。共同的切向一标记有 $z(V_v)\equiv v\varpi\bmod\varpi^2$；于是 (RC.1) 的一次系数是 $e\,b\,\partial\log g(S)$，因 $\sum_{v\ne0}\operatorname{Tr}(b/v)v=e b$。参考包的测量对每个 $b\ne0$ 非零。当地二维空间内，浅层的核遂恰为上述一维 $H_f$。所以 $\mathcal H(R)+t\mathcal H(T_3)$ 的原全球类在 $p$ 也有限。全局 Selmer 为零证明 (RC.2)。它给参考全局平面准确二维；其自身在 $p$ 占浅层，非零性不决定任何指定分母上的分裂。

## 3　指定分母的全标记等式

固定任意 $\ell\mid Z$ 及 $DH_2$ 上任一标记位 $w$。沿 §2 的 $v_0,S$，令 $U=R+V_{v_0}-S$，则 $[2p]U=[p]P$。$z=-X/Y$ 满足 $X=z^{-2}(1+O(z))$。R1336 的物理 $j(F)=-1728X([p]P)^3$ 给
$$
 j(F)z(U)^6\equiv -1728/(2p)^6=(\pi/p)^6
                                  \pmod{\mathfrak m_w}.
$$
这里是两个单位的剩余类相等。R1436 (TP.2) 由原 Tate 完整模 $p$ 表示给 $j(F)\in\mathbf Q_\ell^{\times p}$；$\ell\ne p$ 使剩余一主单位全为 $p$ 次幂。于是 $[z(U)]=[\pi/p]$。当 $v\ne v_0$，$g(R+V_v)$ 的单位剩余是 $k_S g(V_{v-v_0})^{\epsilon_S}$；当 $v=v_0$，其 Kummer 类是 $[k_S]+\epsilon_S[p/\pi]$，因 $g(U)\sim-1/z(U)$。合计 $[k_S]$ 消掉。在 $(D H_2)_w$ 的单位模 $p$ 次幂中得到
$$
 \epsilon_S\left(
  \sum_{\substack{v\in k^\times\\v\ne v_0}}\operatorname{Tr}(b/v)[g(V_{v-v_0})]
       +\operatorname{Tr}(b/v_0)[p/\pi]\right)
       =-t\sum_{v\in k^\times}\operatorname{Tr}(b/v)[g(T_3+V_v)] .
                                                                    \tag{RC.4}
$$
所有项可在该有限剩余域作模 $p$ 次幂读取，右边为固定参考包在同一位的未歧 Frobenius（通过 $x\mapsto x^{(Nw-1)/p}$）。$Nw$ 是该位剩余域的基数，它含 $\mu_p$。没有把裸挠因子或 $p/\pi$ 擅作 $p$ 次幂。更换标记位同时运输 $v_0,S$、各挠点与 Weil 配对。

## 4　较深一跳的整数递推

定义奇整多项式 $Q_i(x)$ 为
$$
 Q_0=x,\qquad
 Q_{i+1}=4(x^4-3x^2+3)Q_i''+(8x^3-12x)Q_i'.
$$
对奇正整数 $j$ 定义有理数
$$
 b_j=\frac{2\{Q_{(j-1)/2}(t)-tQ_{(j-1)/2}(1)\}}{j!}.               \tag{RC.5}
$$
则
$$
 b_p,\quad b_{p^2+p-1},\quad p b_{p^2}\in\mathbf Z_p,\qquad
          p b_{p^2}\equiv b_p+p b_{p^2+p-1}\pmod {p^2\mathbf Z_p}. \tag{RC.6}
$$
用 $w(S')=(\partial\log g)(S')/2$，倍点横坐标直接给 $w^2=X(2S')+1$；$w(R)=t,\ w(T_3)=-1$。故 $(\partial w)^2=4(w^4-3w^2+3)$、$\partial^2w=8w^3-12w$，真实 $\partial^{2i}w=Q_i(w)$。所以 (RC.5) 正是 $\log\{g(R+u)/g(R)\cdot(g(T_3+u)/g(T_3))^t\}$ 在不变时间中的第 $j$ 个系数，其中加法指与形式点相加；一次系数准确为零。对数以前的正规化级数属于 $\mathcal O_K[[u]]^\times$ 且首项一，两点的 $g$ 均为单位，均在该同一未分歧基域上。

为保留第二个格基，回到 R1349 §§1–3（该证明仅用惰性本地 CM 形式群和整主单位，此处平方 Frobenius 同为 $[-p]$）。取其 tame 参数 $u$ 与不变时间 $\lambda(u)=c u+v u^{p^2}+O(u^{2p^2-1})$，$c\equiv1\bmod p,\ pv\equiv-c\bmod p$。上段的整主单位幂级数 $f(u)$ 从 $1+O(u^2)$ 起，两包投影的等式 (RC.2) 意味 $e_\chi f(\varpi)$ 为当地 $p$ 次幂，此处 $\chi$ 为自然 Teich 轨 $\{a,a^p\}$。确实由 (RC.1) 取 $b=1$，其权 $\operatorname{Tr}(1/v)$ 正是 $e\,e_\chi$ 的群环系数模 $p$，$\Delta$ 在此完成化保持 $R,T_3$。写 $\log f=\sum H_i u^i$，AH 整格 (LV.4–5) 给投影对数两坐标 $A,B$ 满足 $A-(1+p)B^\sigma=0\bmod p^2$（$\sigma$ 为未分歧 Frobenius）。按 (LV.6)，
$$
 A\equiv pH_{p^2},\qquad B\equiv H_p+pH_{p^2+p-1}\pmod {p^2}.
$$
其中 $iH_i$ 整，$f=1+O(u^2)$ 还给 $H_p,pH_{p^2}$ 整；$pH_{p^2}$ 整亦可用对数展开的分母至多 $p^2/2$。两和其余项 $p^s H_{1+se},p^s H_{p+se}$ 对 $s\ge2$ 满足 $s-v_p(i)\ge2$，见 R1349 §3。参数代换只贡献
$$
 H_p=c^p b_p,\quad H_{p^2}=c^{p^2}b_{p^2},\quad
 H_{p^2+p-1}=c^{p^2+p-1}b_{p^2+p-1}+pc^{p-1}v\,b_p .
$$
因 $b_1=0$，一次越过间隔 $e$ 的项只来自 $p$ 次。$c^p,c^{p^2}\equiv1\bmod p^2$ 及 $(1+p)(1+p^2v/c)\equiv1\bmod p^2$ 使 $b_p$ 的附加 $p$ 位抵消。三个相关奇指标的 $b_j$ 均由 (RC.5) 在 $\mathbf Q$ 中，故 $\sigma$ 作用平凡，准确得到 (RC.6)。只保留首次 $\varpi$ 系数不足以给出这条模 $p^2$ 必要条件。

原 R1369 的正秩曲线为 $M_d$，R1469 奇平面的根模为另一扭权；本篇以四二挠符号抵消把全标记倒数包真正降至秩零 $E_0/K_0$。尚未证明 (RC.4) 或 (RC.6) 对四个固定 $t$ 在所有充分大 $p$ 必违反。未执行数学程序。