# R2089 — 原纯三次理想格与有效的四次 1728 接触根基

2026-12-07（台北），Astra-serre-272e3495-20261206。
最终冻结 3bcecb8d3bf7d690e0bfc852d91e6108d6b74ff0，
blob eb91be81f6958708d0f67f702d71d09b5711cafb。全文根审，
height 独核全部短和，kummer 独核原群与最高层接口。

## 原命题及范围

设原非 CM \(E/\mathbf Q\) 的 \(J=j(E)\) 非有理立方。
令 \(M=\mathbf Q(\sqrt{-3})\)，\(\Pi_M\) 为同一曲线上实际 Cartan 号域
等于 \(M\) 的异常素数 \(p>37\) 的最高整正规化层之积；可取任意有限集合。
定义
\[
 A=\prod_{\substack{q\ge5\\3\nmid v_qJ}}q,\qquad
 B=\prod_{\substack{q\ge5\\v_q(J-1728)>0\ {\rm odd}}}q .
\]
\(A\) 保留正赋值和负赋值；\(B\) 是正接触根基。
对任意固定 \(\epsilon>0\)，存在**有效**的
\(\eta(\epsilon)>0,C_\epsilon>0\)，使
\[
 \boxed{A\le\Pi_M^\eta\quad\Longrightarrow\quad
             B\ge C_\epsilon\Pi_M^{4-\epsilon}.} \tag{2089.1}
\]
单枚原 \(p\) 的版本以 \(A\le p^\eta\) 为假设。
若该 \(p\mid B\)，则 \(B/p\gg_\epsilon p^{3-\epsilon}\)。
任意有理分母及原二、三处局部型均保留。

同商有一枚 \(p\equiv5\pmod{12}\) 时，R2040 的
\(\Pi_M^2\ll A\log^5(3A)\) 已排缓变 \(A\)。
本条实质新增为十一模十二的原输入；不把该旧支重复计数。
(2089.1) 仍是必要下界，未排除任意增长的 \(A,B\)。

## 根审的关键接口

取真正的 \(F=\mathbf Q(\sqrt[3]J)\)，签名 \((1,1)\)，
而非把原 \(J\) 替成有理立方。其判别式 \(\ll A^2\)。
原射影三挠 \(S_4\) 的分划稳定子 \(D_8\) 中，
旋转二号 \(\nu\) 及 \(\mu\nu\) 的诱导分别是
符号扭标准三维表示与标准三维表示。
实际双换位惯性积 \(b_0\mid B\)，两角色的去二三导子范数恰为 \(b_0^2\)：
每个相应有理素的剩余环是两个一次因子，或一个二次因子。

每个理想类选择 \(N\mathfrak b\ll A\)，全部整理想写为
\((\alpha)\mathfrak b^{-1}\)，再按正实生成元的单位对数基本区间分块。
变换 \(g_j=(e^{-t_j},e^{t_j/2})\) 保持范数和实行列式。
最短格向量因此有绝对下界，边界误差不支付 \(e^{R_F}\)。
这是 Widmer 原 Theorem 2.2 的实际使用处；root 已直接读该原条款。
乘积碰撞须用 \(g_j^2\)，未把实归一变换误作算术变量替换。

锁住二三及类代表坏素的 \(L=M_0(N\mathfrak b)^2\) 剩余类后，
余下真本原有限模数范数 \(Q=m^2\)，\(b_0/N\mathfrak b\le m\le b_0\)。
平移 \(Luv\) 的 \(u\) 始终在同一个单位扇区。
短区间用
\[
 U=\min\!\left(\frac{Y}{C L^3V^3H^{3\lambda}},\frac Q{CY}\right),
 \quad V=\lceil Q^{1/(2r)}\rceil,\quad H=20+b_0;
\]
长区间也选同扇区的 \(u\)，不强取 \(u=1\)。
真正 \(YU<Q\) 的乘积整性与理想约数数给二次碰撞矩，
有限剩余环的 \(2r\) 矩给 \(y\ge H^{1/2+d}\) 的固定幂节省。
所有类、单位块及小模数的 \(A^{O(1)}\) 损失由最终所选 \(\eta\) 支付。
到 \(H^{30}\) 以后改用 \(O(A^C H^2(1+y^{2/3}))\) 的可积尾。

有效主项来自原 \(S_4\) 正规闭包 \(\zeta_N\) 中的三重度。
须使用真实 \(|D_N|\ll(6A b_0)^C\)，得到
\(L_F(1,\nu)\gg1/\log(3A b_0)\)；若仍只写含可能更大的 \(B\)，
便不足以支付此短和主项。最终冻结稿已明确补正这一点。

最后比较
\[
 \zeta_{\mathbf Q}^{(S)}L_F^{(S)}(\nu)
 \quad\text{和}\quad
 L_{\mathbf Q}^{(S)}(\chi_M)L_F^{(S)}(\mu\nu).
\]
一个实际四循环素 \(q\ll H^{1/2+\delta}\) 在三挠上迹非零，
而 \(q\equiv-1\pmod3\) 使 Tate 迹 \(\pm(q+1)\) 模三为零，
故该素必须走潜好分支。
同一个 Frobenius 在有限全歧好化后仍有剩余域 \(\mathbf F_q\)，
且所有原同商最高层同时满足 \(\Pi_M\mid a_q\ne0\)。
Hasse 给 \(\Pi_M^2\le4q\)，从而 (2089.1)。

若 \(A<p\)，此原输入在 \(p\) 的裸三角必平。
不能把 R2087 的 \(\theta_p\ne1\) 窗口接在这里宣称最终矛盾。
原完成量词仍未达成。

## 完整冻结证明

### 纯三次理想格与原爱森斯坦商在 1728 处的四次支撑

设 $E/\mathbf Q$ 非 CM，$J=j(E)$ 非有理立方，实际非裂 Cartan 正规化子二次商域为 $M=\mathbf Q(\sqrt{-3})$。令
$$
 A=\prod_{\substack{q\ge5\\3\nmid v_qJ}}q,\qquad
 B=\prod_{\substack{q\ge5\\v_q(J-1728)>0\text{ 且为奇数}}}q .
$$
$P$ 为同一条曲线的全部此商异常素数 $p>37$ 的最高整正规化素数幂之积。对每个 $\epsilon>0$，存在有效的 $\eta=\eta(\epsilon)>0$、$C_\epsilon>0$，使
$$
 A\le P^\eta\quad\Longrightarrow\quad B\ge C_\epsilon P^{4-\epsilon}.\tag{1}
$$
假设可改为 $A\le p^\eta$，则 $B\gg_\epsilon p^{4-\epsilon}$ 对原单枚素数成立。若 $p\mid B$，则其外接触根基 $B/p\gg_\epsilon p^{3-\epsilon}$。特别对每一固定非立方有理立方类，此结论对足够大 $p$ 适用，不限制 $J$ 的分母、在二三处的分歧或二挠号域。若同一商包含一枚五模十二的原素数，R2040已有 $P^2\ll A\log^5(3A)$；故此缓变 $A$ 的实质新增是十一模十二的原输入。对任意增长的 $A,B$ 仍保留 R2040 的 $P^2\ll AB\log^5(3AB)$。

## 一、三次域内的二次角色

取 $F=\mathbf Q(\sqrt[3]J)$，签名 $(1,1)$。令 $N=\mathbf Q(\mathbf P E[3])$。[R2040 §§1–3](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md) 已证明真群为 $S_4$。对三个二加二分划，稳定一个分划的 $D_8$ 固定域就是 $F$ 的一个共轭。令 $s=\chi_M$ 为四线置换符号，$\nu$ 为 $D_8$ 的旋转子群 $C_4$ 所切的二号，$\mu=s\circ N_{F/\mathbf Q}$。在 $D_8$ 上 $\nu=\lambda s$，$\lambda$ 为原正方形的交替坐标线之号。四循环在 $\lambda$ 与 $s$ 上均为负，在 $\nu$ 上为正；交换两顶点的反射在 $\lambda$ 上为正、$s$ 上为负。因而
$$
 \operatorname{Ind}_F^\mathbf Q\nu=\rho,\qquad
 \operatorname{Ind}_F^\mathbf Q(\mu\nu)=\sigma,\qquad \rho=s\sigma
$$
分别为旋转和标准三维表示。R2040 证明 $\rho,\sigma$ 均不可约，且因 $\zeta_N$ 中 $L(s,\rho)$ 的重数为三，Stark 的原估计给**有效**的 $L_F(1,\nu)=L_\mathbf Q(1,\rho)\gg1/\log(3AB)$。以下取真实双换位惯性积 $b_0$；R2040 §2 同一不同指数计算用真实惯性支撑给 $|\operatorname{disc}N|\ll(6Ab_0)^{C}$，因此同一个 Stark 三重度论证实际给 $L_F(1,\nu)\gg1/\log(3Ab_0)$。第四节的主项使用这一较强版本。

记 $b_0$ 为所有 $q\ge5$ 中三挠投射惯性为双换位者之积。由 R2040，$b_0\mid B$，三循环惯性只可能在 $q\mid A$；五模十二原素存在时 $b_0=1$。旧 $P^2\ll A b_0\log^5(3A b_0)$ 的证明只计入真正两种非平惯性，照其 §§1–3 即得，故可以用 $b_0$ 代替 $B$。在 $F$ 上三循环惯性与 $D_8$ 交平，因而 $\nu,\mu\nu$ 的去 $2,3$ 导子仅来自 $b_0$。更准确地，双换位在三个分划的 $C_4$ 中仅属一个，且是其中的唯一对合；在另两个稳定群中 $\nu$ 真非平。惯性在这三个分划上皆恒等，所以 $q$ 在 $F$ 不歧，分解群置换两个非平分量。其局部导子因此是两个一次度素理想之积或一个二次度素理想，范数恰为 $q^2$。$\mu$ 在 $q>3$ 未歧，故两角色均有此型。二、三处的实际有限角色导子均整除绝对固定的有理理想 $M_0\mathcal O_F$：绝对伽罗瓦度至多 $24$、各剩余特征固定，按局部不同指数界即可统一选一个 $M_0=2^{C}3^{C}$。无穷型在正实生成元上平凡。

下面证对每个 $\delta>0$，存在有效 $\rho_0(\delta)>0$，在 $H=20+b_0$、$A\le H^{\rho_0}$ 时有
$$ \quad P^2\ll_\delta H^{1/2+\delta}.\tag{2}$$
由旧式，若 $A\le P^\eta$ 且 $P$ 足够大，则 $b_0\ge P^{\,2-2\eta-o(1)}$；取足够小的 $\eta$ 使得该 $A\le H^{\rho_0}$。重命名 $\delta$ 得 (1)。因此以下可假设 $H$ 充分大。纯三次域的判别式绝对值 $\ll A^2$：三以外三循环均驯全歧、判别式指数二，三与二的野部有绝对界。Minkowski 给每个理想类一个整代表 $\mathfrak b$，$n=N\mathfrak b\ll A$。类数和调节子满足 $h_F(1+R_F)\ll A^{C_1}$，常数有效；例如用解析类数公式、$\zeta_F=\zeta_\mathbf Q L_M(\eta_J)$、标准有效凸性上界，这里的 $\eta_J$ 是 $M(\sqrt[3]J)/M$ 的三次角。或用固定次数的判别式类数调节子上界。实基本正单位 $\epsilon_F>1$ 的 $R_F=\log\epsilon_F$ 有绝对正常数下界：固定次数的整数最小多项式在单位高度有界的区域只有有限多个，可直接有效枚举。以下 $A^{O(1)}$ 可一致写成 $(2A)^{O(1)}$。

## 二、理想类、单位与真正有限模数

固定 $\chi=\nu$ 或 $\mu\nu$。所有整理想按类表示为 $\mathfrak a=(\alpha)\mathfrak b^{-1}$，$\alpha\in\mathfrak b$，取唯一的正实生成元满足
$$
 0\le t(\alpha)=\log\frac{\sigma_{\mathbf R}\alpha}{|N\alpha|^{1/3}}< R_F .
$$
其范数条件为 $|N\alpha|\le Y=yn$。将 $[0,R_F)$ 均分成 $\lceil R_F\rceil$ 块，块长处于两个绝对正常数之间。起点 $t_j$ 的块用实复嵌入中的乘法变换 $g_j=(e^{-t_j},e^{t_j/2})$ 归一。它的实行列式为一，保持绝对范数。归一后的集合是 $Y^{1/3}$ 倍一个有一致 Lipschitz 边界的有界区域：方向在正实坐标与复半径的固定比值区间内，角变量任取，端面为 $|x||z|^2=1$ 及两固定斜率的圆锥面；原点可用圆锥参数补齐。每类每块的任何缩放理想格，其非零点在归一后欧氏长至少为绝对正常数，因为 $|x||z|^2$ 是非零整数。若理想含在 $\mathfrak m$，则最短长至少 $c(N\mathfrak m)^{1/3}$。由 Widmer [Theorem 2.2，Lipschitz class, narrow class, and counting lattice points](https://www.math.tugraz.at/~widmer/Publications/Narrow_Lipschitz.pdf)，此类区域中任一理想格或陪集的计数是体积除共体积，加 $O(1+Y^{2/3})$；该误差一致，未以 $e^{R_F}$ 放大格。宽 $w$ 的边界带用一致 Lipschitz 面的欧氏球覆盖及最短距估计给
$$ O((w+1)Y^{2/3}+(w+1)^3) \tag{3}$$
个格点（当 $w\le Y^{1/3}$ 可用半径 $w+1$ 的球；更大时直接包住整个区域及位移集）。

将 $\alpha$ 按 $L\mathcal O_F$ 剩余类分段，$L=M_0 n^2$。$\alpha\in\mathfrak b$ 的条件已由剩余类确定，因为 $n\mathcal O_F\subset\mathfrak b$。在 $\chi$ 的有限模数中剥去 $2,3$ 及 $q\mid n$ 的部分；它们对 $\mathfrak a=(\alpha)\mathfrak b^{-1}$ 的贡献在固定剩余类恒定，包括不互素时值为零的情形。具体地用近似定理取正实 $\alpha_0\in\mathfrak b$ 在所有导子素处具有与 $\mathfrak b$ 相同赋值，比较 $\alpha/\alpha_0$ 的模导子剩余；$L$ 的当地赋值至少为 $v(\mathfrak b)+v(\mathfrak f_{\rm small})$。可预删 $2,3$，使用绝对稍增大的 $M_0$。于 $q\nmid L$，$\alpha_0$ 是单位，因此这些部分给一个固定相位乘 $\psi(\alpha)$。$\psi$ 是 $\mathcal O_F/\mathfrak m$ 上本原有限角色，
$$ N\mathfrak m=Q=m^2,\qquad m=\prod_{q\mid b_0,\ q\nmid n} q,\qquad b_0/n\le m\le b_0. $$
各处分量就是一节的二次号。没有假定理想类代表与变化的 $b_0$ 互素，也没有选择随复频率变化的标架。剩余类数 $O(L^3)\ll (2A)^6$。

## 三、半径三次方计的 Burgess 和

给定 $0<d\le1/20$。存在有效 $a_d,c_d>0$，使当 $A\le H^{a_d}$ 时，对 $y\ge H^{1/2+d}$ 有
$$
 \left|\sum_{N\mathfrak a\le y}\chi(\mathfrak a)\right|
 \ll_d y H^{-c_d} .\tag{4}
$$
先证 $y\le H^{30}$，且按上节处理 $2,3$。取 $\lambda=d/100$，固定 $r>100/\lambda$，取 $V=\lceil Q^{1/(2r)}\rceil\ll H^{1/r}$。对每一非零剩余类块，把盘平移 $Luv$，其中 $1\le v\le V$ 为有理整数，$u$ 遍历在**同一**对数纵横比块、$U/2<Nu\le U$ 内且与 $\mathfrak m$ 互素的正实代数整数。这样在归一坐标中的位移长度 $\ll L V U^{1/3}$。由 (3)，$L^3 V^3 U\ll YH^{-3\lambda}$ 时每次移动误差 $O(YH^{-\lambda})$。移动前后的固定有限剩余类相同。特征的剩余部分乘法分离 $\psi(\alpha+Luv)=\psi(u)\psi(\alpha/u+Lv)$；所有计数用原始变量 $\alpha$ 和 $u$ 模 $\mathfrak m$，不将实对角变换 $g_j$ 当作算术变量代换。

模 $\mathfrak m$ 的完整 $2r$ 阶矩满足
$$
 \sum_{x\bmod\mathfrak m}\left|\sum_{v\le V}\psi(x+Lv)\right|^{2r}
  \ll_{r,\gamma}H^\gamma(QV^r+\sqrt Q V^{2r}).\tag{5}
$$
原因与[固定爱森斯坦短和稿第二节](../notes/2026-12-07-short-eisenstein-ideal-sums-and-the-fourth-power-conductor-product-of-every-noncube.md) 完全相同。在每个 $q\mid m$，剩余环为 $\mathbf F_q^2$ 或 $\mathbf F_{q^2}$，各投影均带非平凡角色。singleton $v_i$ 的局部异常只能在 $q\mid\Delta_i=\prod_{k\ne i}(v_i-v_k)$；损失一倍 $q$。将 $d'\mid(m,\Delta_i)$ 的质因子分往其它各指标，使 $d'_k\mid v_i-v_k$，真不等给至多 $2V/d'_k$ 个选择。和掉 $d'$ 只付 $H^{o_r(1)}$。这只用有限剩余环、互素的有理 $L$ 和 Weil 界。

先设 $Y<\sqrt Q H^\lambda$，
$$
 U=\min\{Y/(C L^3 V^3 H^{3\lambda}),\,Q/(C Y)\}
$$
其中 $C$ 为足够大绝对常数。先令 $a_d$ 足够小，使 $L^3=O(A^6)\le H^{\lambda}$、$Q\gg H^{2-3a_d}$。由 $y\ge H^{1/2+d}$ 可得 $YU\gg\sqrt Q H^{4\lambda}$、$U\gg H^{3\lambda}$。用 Widmer 格点计数及 Möbius 删去 $\mathfrak l\mid \mathfrak m$，候选 $u$ 数目为
$$
 |\mathcal U| \gg A^{-1} U H^{-o(1)}
$$
（更一般可把 $A$ 换 $2A$）。主项系数是区域体积乘 $(\operatorname{covol}\mathcal O_F)^{-1}\prod_{\mathfrak l\mid\mathfrak m}(1-1/N\mathfrak l)$；误差 $O(H^{o(1)}(1+U^{2/3}))$，因 $A$ 相对 $U$ 足够小而被吸收。各 $q\mid m$ 只删真实剩余因子，筛除因子数 $H^{o(1)}$。

设 $I(x)$ 数 $\alpha/u=x\bmod\mathfrak m$ 的原块对。$\sum I\ll Y|\mathcal U|$。若两对同商，则 $\alpha u'-\alpha'u\in\mathfrak m$。用实对角算子 $g_j^2$ 归一两乘积，各坐标 $O((YU)^{1/3})$；所以其差的绝对范数 $O(YU)<Q$。必有 $\alpha u'=\alpha'u$。其非零共同值归一后在半径 $O((YU)^{1/3})$ 的球内，总数 $O(YU)$。每种理想分解有至多绝对常数个可取的 $u$ 生成元，因为其 $t(u)$ 在长度至多一的指定区间，正单位的对数间距有绝对正下界。范数至多 $YU$ 的任一主理想的理想约数个数 $\ll H^{o(1)}$（三次域中逐有理素数的约数数由固定次除数函数控制）。故
$$ \sum I^2\ll YU H^{o(1)}.$$
把 (5) 与这两计数代进 $2r$ 阶 Hölder，除以 $|\mathcal U|V$ 后，每块之和至多
$$
 Y\Big[O(H^{-\lambda})+
 (2A)^{O(1)}H^{o(1)}
 \big((\sqrt Q+Q/V^r)/(YU)\big)^{1/(2r)}\Big].\tag{6}
$$
当 $Y\ge\sqrt Q H^\lambda$，取 $U=H^{3\lambda}$ 仍取**同一形状**的互素 $u$，因上式计数至少有一个。仅用其中一个 $u$ 即可。此时位移仍满足边界预算。对每个 $x$ 的 $\alpha$ 在 $\mathfrak m$ 的一个陪集，归一后由最短点距 $\gg Q^{1/3}$，计数 $\ll1+Y/Q$。相应 (6) 中的括号改为
$$
 (\sqrt Q+Q/V^r)(Y^{-1}+Q^{-1})\ll H^{-\lambda}+Q^{-1/2}.
$$
即使单位扇区倾斜很大，也没有将 $u=1$ 强行用于该区。

求和的类、对数块和有限剩余类总数至多 $(2A)^{C_2}$，且每项外的 $Y=yn\ll (2A)y$。先定 $d,\lambda,r$，再令 $a_d$ 极小，使 (6) 的全部 $(2A)^{O(1)}$ 损失小于所获固定幂节省的一半。除数估计取预先固定的有效小指数，即得 (4) 至 $H^{30}$。所有固定正数可依序有效取得。

至无穷的尾另估。在每块再按 $\mathfrak m$ 分成完整剩余，$m$ 与 $L$ 互素、$m\gg H/(2A)$，完整非平角色使全部体积主项相消；总剩余类数 $\ll L^3Q$。Widmer 的余项给
$$
 |S_\chi(y)|\ll (2A)^{C_3}H^2(1+y^{2/3}) .
 \tag{7}
$$
$C_3$ 绝对，先缩 $a_d$ 使常量因子 $\le H$。共同删去 $6A b_0$ 之上的全部素理想时，以理想 Möbius 排除，除数总数 $H^{o(1)}$。对 $N\mathfrak d\le H^{d/2}$ 用 (4) 的 $d/2$ 版本，对较大有效除数用 $\#\{\mathfrak a:N\mathfrak a\le x\}\ll x\log^2(2x)$（逐项由 $\zeta(s)^3$ 控制）。(4) 于 $H^{30}$ 以内及 (7) 的无穷可积尾均保留，缩小 $a_d,c_d$ 即可。在 $s=1$ 部分求和，一直积至 $H^{30}$ 只损 $\log H$，以后由 (7) 的 $y^{-4/3}$ 尾绝对可积。故取 $Y_* =H^{1/2+d}$，有
$$ L_F^{(S)}(1,\nu)=\sum_{N\mathfrak a\le Y_*}^{(S)}\frac{\nu(\mathfrak a)}{N\mathfrak a}+O_d(H^{-c'_d}).\tag{8}$$

## 四、用同一有理素数读取最高深度

令 $S$ 为 $6A b_0$ 的有理素因子，比较
$$
 F_+(s)=\zeta_\mathbf Q^{(S)}(s)L_F^{(S)}(s,\nu),\qquad
 F_-(s)=L_\mathbf Q^{(S)}(s,\chi_M)L_F^{(S)}(s,\mu\nu)
$$
的有理整数系数截和 $S_\pm(X)$。使用有理侧的 $\zeta$ 与 $\chi_M$，无需在变化域上估计主角色的理想类数点误差。给定 $0<\delta\le1/10$，取 $X=H^{1/2+\delta}$，$d=\delta/10$，$A\le H^{\rho_0(\delta)}$，$\rho_0$ 小到可应用第三节。负侧有理因子删素后在任意长度区间的和 $O(H^{o(1)})$（模三非平加 Möbius）。若其变量 $>H^d$，固定另一变量，先得此部分 $O((X/H^d)\log^2(2X)H^{o(1)})$；其余 $\chi_M$ 短且 $\mu\nu$ 长于 $Y_*$ 时，用 (4) 的长区间两端并求调和和，总代价 $\ll XH^{-c}\log(2X)$。两短部分 $\ll H^d Y_*\log^2(2X)$，故 $S_-(X)=O_\delta(XH^{-c_4})$。

正侧把 $\nu$ 大于 $Y_*$ 的部分同样估掉；否则有理主变量计数为 $\prod_{q\in S}(1-1/q)X/N\mathfrak a+O(2^{|S|})$，全部边误 $\ll Y_* H^{o(1)}\log^2(2X)$。用 (8) 恢复真主项，得
$$
 S_+(X)-S_-(X)=X\prod_{q\in S}(1-1/q)
 L_F^{(S)}(1,\nu) + O_\delta(XH^{-c_5}).
$$
由一节的 Stark 界，以及至多三次局部 Euler 逆因子在一处之积 $\gg_\gamma (A b_0)^{-\gamma}$，主项严格胜过误差。故至少一个未删素数 $q\le X$ 的两个局部有理 Euler 因子不同。按 R2040 (3)，其实际一次射影 Frobenius 为四循环：群迹差为四倍的四循环指标，未歧时某次幂四循环迫使一次本身四循环。亦可在 $F$ 上读作 $\nu=+,\mu=-$ 的一次素理想，因 $q\equiv-1\bmod3$ 时三次分划仅有一个一次度分量。

于是 $q\equiv-1\bmod3$，但原 $E[3]$ 的 Frobenius 迹非零；Tate 半单化的 $\pm(q+1)$ 不可能。保留同一 Frobenius 在一有限全歧扩张上取好模型，剩余域仍是 $\mathbf F_q$，整数迹 $a_q\not\equiv0\bmod3$。$q$ 不等于任何原异常素数，否则原潜好超奇异与 $q>3$ 会迫该迹为零。在所有原同商最高层，该 Frobenius 皆在外陪集，故 $P\mid a_q$，Hasse 得 $P^2\le4q\le4X$。这证明 (2)，从而 (1)。

此处使用的纯三次域类数只用于把**全部实际理想**写成正确的主元区域，并保留其单位作用。证明未假设纯三次类数为奇、假设任一二次理想类角色在主元上非平、或把原非立方输入变成有理立方。$A$ 的小固定幂条件用于三维格上的总误差；未证明可从 (1) 删除它。

