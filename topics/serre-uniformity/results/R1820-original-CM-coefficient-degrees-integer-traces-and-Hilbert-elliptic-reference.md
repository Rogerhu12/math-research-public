# R1820：实际整数迹、CM 系数域在 p 的分解与 Hilbert 类域上的真椭圆参考

**状态：已证明下述带明示前提的结论；Serre 一致性主目标仍开放。**

日期 2026-12-04。沿用[四同余类构造](R1819-original-all-prime-low-weight-linear-level-CM-comparison.md)。$K$ 为真 Cartan 商域，$D=|d_K|$，$h=h_K$，$p>37$ 是真异常素数，$m=\gcd(12,p+1)/2\in\{1,2,3,6\}$。主陈述仍允许非整 $j$。

## 1. 先明确被比较的系数

设 $\Psi\xi$ 为前稿的低层 Hecke 特征，$\delta=\sqrt{d_K}$。在特征零定义
$$
           \psi=(\Psi\xi)\kappa_\delta^m .
$$
其还原对应 $\lambda^m\kappa_s|_{G_K}$，所以 $\operatorname{Ind}\bar\psi$ 在 $\mathbf Q$ 上就是 $E[p]$ 纯对称幂分量的有理二次扭（此处省略已明确的标量扩张到 $\overline{\mathbf F}_p$）。这步可使特征零层数上升；前稿的线性层只属于原先的 $\Psi\xi$。对于 $m$ 奇，低层形式有 Nebentypus $\varepsilon_K\chi_{-4}$，在 $K$ 分裂且 $q\equiv3\pmod4$ 的好素数处其系数是纯虚数。本文在 $\mathbf Q$ 上直接与纯对称幂比较时，始终使用还原后的 $\psi$。

$\psi$ 在主理想上的公式为 $\psi((\alpha))=\epsilon(\alpha)\alpha^m$，这里 $\epsilon$ 取 $\pm1$。对素于全部导子的正有理整数 $n$ 有
$$
        \psi((n))=n^m\varepsilon_K(n)^m .
$$
式子来自前稿 (4)，或直接用低层有限因子 $\chi_{-4}^m$ 乘上 $\kappa_{N\delta}^m=(\varepsilon_K\chi_{-4})^m$。因此对容许的分裂素数 $q=\mathfrak q\bar{\mathfrak q}$，令
$$
 x_q=\psi(\mathfrak q),\qquad b_q=x_q+q^m/x_q .
$$
有 $\psi(\bar{\mathfrak q})=q^m/x_q=\bar x_q$。共轭等式来自 $|x_q|=q^{m/2}$；取理想类阶 $r$、$\mathfrak q^r=(\alpha)$ 即见
$$
             x_q^r=\gamma_q=\epsilon(\alpha)\alpha^m,
             \qquad|\alpha|=q^{r/2}.                     \tag{1}
$$
$\gamma_q$ 非实，因为其主理想 $\mathfrak q^{rm}$ 与共轭不同。若 $q$ 奇且在 $K$ 分裂，$q$ 一定在 $\psi$ 的导子之外。若 $q=2$ 分裂，偶 $m$ 时取前稿的平凡二处型，奇 $m$ 时取前一[线性稿 §5](R1818-original-linear-ray-class-marking-and-prescribed-dyadic-CM-reference.md)的 $\eta_0=\kappa_\delta$，其论证对奇 $m$ 不变，由此 $\psi$ 在二处也不分歧。以下分裂 $q$ 的结论均可用此共同取向包含 $q=2$。

## 2. 一个素数的真实系数次数及其整数检验

记 $d_q=[\mathbf Q(b_q):\mathbf Q]$。对任何普通类群扭、每个分裂 $q$，有
$$
       \frac r{\gcd(r,m)}\mid d_q,\qquad d_q\le r.        \tag{2}
$$
特别 $m=1$ 时，单个 CM Hecke 系数的特征零次数恰等于 $[\mathfrak q]$ 的理想类阶。

证明如下。$x_q^r-\bar x_q^r=(x_q-\bar x_q)U$，其中 $U$ 是 $b_q,q^m$ 的整多项式（用两根的二阶递推），而左侧由 (1) 非零，故 $U\ne0$。于是 $x_q-\bar x_q=(\gamma_q-\bar\gamma_q)/U\in K(b_q)$，给 $K(x_q)=K(b_q)$。每个 $b_q$ 的共轭都实：其两根的乘积仍为 $q^m$，且每一嵌入下两根绝对值由 (1) 都等于 $q^{m/2}$。所以 $[K(x_q):K]=d_q$。$x_q^r=\gamma_q\in K$ 给 $d_q\le r$。取 $K(x_q)/K$ 范数，$\operatorname{N}(x_q)^r=\gamma_q^{d_q}$。取两边主理想、比较各素理想赋值，得 $(\operatorname{N}x_q)=\mathfrak q^{md_q}$。理想类阶 $r$ 整除 $md_q$，证明 (2)。

定义 $P_0(T,Q)=2,P_1(T,Q)=T,P_{n+1}(T,Q)=T P_n(T,Q)-Q P_{n-1}(T,Q)$，所以 $P_n(z+Q/z,Q)=z^n+(Q/z)^n$。$b_q$ 是
$$
                P_r(T,q^m)-\operatorname{Tr}_{K/\mathbf Q}\gamma_q
                                                               \tag{3}
$$
的一根；$m=1$ 时 (2) 证明这个首一 $r$ 次多项式即是其最小多项式。

若 $p>4q$，原曲线在该分裂 $q$ 有一个真正的椭圆 Frobenius 迹 $a_q\in\mathbf Z$、$|a_q|\le 2\sqrt q$：具体依 [R63 §§3.1–3.4](R63-all-prime-classes-and-quotient-discriminant-growth.md)，潜在乘法的模 $p$ Tate 两特征值均在 $\mathbf F_p$，而局部像在非分裂 Cartan，故只有标量，迫 $q\equiv1\pmod p$，违反 $p>4q$。潜在好时有限特征零惯性在模 $p$ 忠实且为循环群，全部分解群模 $p$ 位于交换 Cartan，故任一 Frobenius 提升在特征零已中心化惯性。将惯性作用沿一个 Frobenius 截面延拓而在截面上取恒等，得一个有限循环全分歧好约化扩张，保持剩余域 $\mathbf F_q$。取这个截面及其实际好约化迹 $a_q$。对某个真实符号 $e_q=\kappa_s(\operatorname{Frob}_q)$（在所选截面上），前稿的全局比较给
$$
       b_q\equiv e_q P_m(a_q,q)\pmod{\mathfrak P}.
$$
这对 $\kappa_s$ 先前在 $q$ 分歧也有效，因为使用同一 Frobenius 提升，乘积表示局部不分歧。将其代入 (3) 得单个有理整数约束
$$
         p\mid \operatorname{Tr}\gamma_q-e_q^r P_{mr}(a_q,q).
                                                               \tag{4}
$$
若该整数等于零，设 $\pi_q$ 为 $X^2-a_q X+q$ 的一根。两对根具有相同的和与积，故 $\gamma_q=e_q^r\pi_q^{mr}$ 或其复共轭。由于 $\gamma_q$ 非实，这强迫 $\mathbf Q(\pi_q)=K$。$\pi_q\in\mathcal O_K$ 的范数为 $q$，故 $q$ 上方的两素理想都主。因此对任一非主分裂素理想，
$$
                    p<4q^{mr/2}.                            \tag{5}
$$
确实非零整数 (4) 的绝对值严格小于此数（$\gamma_q$ 非实使自身的迹严格小于两倍绝对值）。若 $p\le4q$，非主给 $r\ge2$，因而 (5) 也自动成立。对于 $m=1$，这是 [R58 (58.6)](R58-ring-class-splitting-and-small-split-primes.md)；一般 $m$ 用实际较低幂与原曲线整迹，在 $m=2,3,6$ 分支分别给指数 $r,3r/2,3r$。

## 3. m=1 的完整特征零系数域

本节假设 $p\equiv1\pmod{12}$、$m=1$，故 $K\ne\mathbf Q(i),\mathbf Q(\sqrt{-3})$，$D>4$。$T=K(\psi(\mathfrak a))$ 取遍素于导子的理想，$F$ 是对应的还原后权二 theta 新形式的系数域。则
$$
                 T=KF,\qquad [F:\mathbf Q]=h.            \tag{6}
$$
说明如下。可略去任意有限额外素集来生成 $T/K$，因为用弱逼近可把理想乘一主元避开该素集，而主理想值在 $K$。惰性素理想本为有理主理想，分裂处按 §2 有 $K(x_q)=K(b_q)$，故 $T=K(F_0)$，其中 $F_0$ 只由这些好分裂素数的实迹生成。所有未分歧的 Hecke 系数都在 $F_0$，因为惰性素数迹零。它们已生成新形式全系数域：任一固定它们的嵌入由新形式重数一使整条规范新形式固定。等价地，可对两个同权新形式的相等用强重数一。故 $F=F_0$ 全实。

Tonghai Yang 的 Theorem 3.5(1) 对虚二次 $K$ 的 $(1,0)$ 代数 Hecke 特征、$\psi((\alpha))=\epsilon(\alpha)\alpha$、奇有限特征 $\epsilon$ 且 $\epsilon^2=1$，给 $[T:K]=h$。原文 §3 在 (3.1)–(3.2) 将 $T=K(\psi)$ 取为与该角色关联的简单 CM 阿贝尔簇 $A(\psi)$ 的 CM 系数域，$\dim A(\psi)=[T:K]$。其 (3.6) 对二次 $\epsilon$ 自动满足；这里 $D>4$、$\epsilon(-1)=-1$ 都由前述假设保证，未预设所构造 Hecke 形式系数有理或 $h=1$。于是 (6) 成立。[Yang，§3，Theorems 3.1、3.5(1)](https://people.math.wisc.edu/~tonghaiyang/HKCM.pdf)

$\psi$ 的 $h$ 个普通类群扭构成一个 $\operatorname{Gal}(\overline{\mathbf Q}/K)$ 轨道：每个固定 $K$ 的嵌入作用后主理想值相同，故商是普通类群角色；实际嵌入共有 $[T:K]=h$ 个且在这些理想值上互异。其迹系统也两两不同：对分裂 $q$ 若两个根乘 $\zeta$ 后迹相同，就须 $x_q\zeta=x_q$ 或 $\bar x_q$，后一项的 $r$ 次幂与 (1) 不同。故全部这样 $q$ 上迹相同迫类群角色平凡；惰性素理想主，去有限集的理想生成全部类群。

## 4. p 在实系数域的分解

继续 $m=1$。假设 $p\nmid h$。则 $p$ 在 $F$ 的正规闭包中不分歧；其在 $F$ 的分解型正是有限群 $X=\operatorname{Hom}(\mathrm{Cl}(K),\mathbf C^\times)$ 上置换
$$
                        \xi\longmapsto\xi^{-p}              \tag{7}
$$
的循环型。特别，剩余度一的素理想数等于 $|\mathrm{Cl}(K)[p+1]|$；对任意 $n\ge1$，剩余度整除 $n$ 的素理想按各自的剩余度加权后的总数是 $|\mathrm{Cl}(K)[(-p)^n-1]|$。

选择实际全局标记的 $p$ 进嵌入。对每个分裂 $q\nmid 2pD$，有 $x_q^h\in K_p^\times$ 为单位，其实际约化 $\lambda(\mathfrak q)\kappa_s(\mathfrak q)$ 在 $\mathbf F_{p^2}^\times$，这里在好处理解，若因 $s$ 分歧可再去掉该有限集。$p\nmid h$ 使 $X^h-x_q^h$ 在对应剩余根处导数非零；Hensel 的唯一提升遂给 $x_q\in K_p$。令 $\varphi$ 是未分歧算术 Frobenius。在 $K_p$ 上它是 $K/\mathbf Q$ 的共轭。$\varphi(x_q)$ 与 $\bar x_q$ 有同一 $h$ 次幂，且剩余元相同（实际两线 Galois 特征互为 $p$ 次方），故唯一性进一步给 $\varphi(x_q)=\bar x_q$。所以真实选中的 $b_q$ 均在 $\mathbf Q_p$，给 $F$ 的一个度一完备化。

全部共轭由 §3 的类群扭给出，在所选分裂素数上的值是
$$
              b_q^\xi=x_q\xi(\mathfrak q)+\bar x_q\xi(\mathfrak q)^{-1}.
$$
所需单位根的阶整除 $h$、素于 $p$，全在未分歧扩张。故 $F$ 全部共轭的合成在 $p$ 未分歧。$\varphi$ 对这些单位根取 $p$ 次方，对 $x_q,\bar x_q$ 交换，所以 $\varphi(b_q^\xi)=b_q^{\xi^{-p}}$。好分裂素数已生成各迹系统，证得 (7)。若 $p\mid h$，不能直接用此 Hensel 论证；即便此时，凡 $p\nmid r$ 的单个 $b_q$ 仍在真实嵌入下属于 $\mathbf Q_p$，只需把上段的 $h$ 换回该素理想的阶 $r$。这些是局部有理性和分解型；它们与 (6) 的特征零次数并行成立。

## 5. Hilbert 类域消去普通类群扭

仍设 $m=1$，令 $H$ 为 $K$ 的 Hilbert 类域。每个容许的 $K$ 能预先固定一条几何 CM 域为 $K$ 的椭圆曲线 $B_K/H$，使任意本分支的真实异常曲线在 §1 的有理二次扭及 $K$ 上 $\delta$ 扭后所得 $A/K$ 满足
$$
                       A[p]|_{G_H}\simeq B_K[p].            \tag{8}
$$
这里参考可以用低层的 $\Psi$（不乘 $\kappa_\delta$），其类型一且主理想因子仍二次。Yang Theorem 3.5(1) 及 Proposition 2.2 说明其简单 CM 阿贝尔簇在 $K$ 同源于 $\operatorname{Res}_{H/K} B_K$。更具体地，Proposition 2.2 的证明取 $\Psi\circ N_{H/K}$：$H$ 的范数理想在 $K$ 的普通类群平凡（Hilbert 类域的 Artin 互反），故该 Hecke 特征取值于 $K$，相应 CM 椭圆曲线 $B_K/H$ 的 Hecke 特征正为这个复合。该定理给 CM 域；无需假设这条曲线的端同态序取满序。[Yang，§2，Propositions 2.1–2.2 及 §3](https://people.math.wisc.edu/~tonghaiyang/HKCM.pdf)

普通类群角色在 $G_H$ 平凡，故 (8) 的第一条 Cartan 线一致。$K$ 在 $p$ 惰性，$B_K$ 两条 CM 线的剩余元由 $K$ 的两个嵌入给出、互为 $p$ 次方；$A[p]$ 的两条线亦互为 $p$ 次方。为避免以整 CM 序在 $p$ 最大作隐含前提，可在固定 $K$ 的 $H$ 等源类中选有满 CM 序的 $B_K$：若其端同态序为 $\mathcal O_f\subset\mathcal O_K$，全部 CM 端同态在 $H$ 定义（基域含 CM 域，几何微分使 Galois 在端同态上平凡）。在复格子 $\Lambda$ 模型上，$\mathcal O_K\Lambda/\Lambda$（或等价地先同尺度放大格子）为有限 CM 升序核；该核在同一导子的局部格子上是唯一的通往满序的升序同源核，亦可用下一段的群概形描述。取其 $H$ 有理商即给满序同源模型，不改变 Hecke 特征。于是 $T_p B_K$ 可视为 $\mathcal O_K\otimes\mathbf Z_p$ 上秩一格，故 (8) 为实际剩余表示同构。

具体地，可避免直接用升序核唯一性：令 $f=[\mathcal O_K:\mathcal O_f]$，则 $f\mathcal O_K\subset\mathcal O_f$ 全在 $H$ 定义。在 $B_K[f]$ 内取所有 $[a](B_K[f])$ ($a\in f\mathcal O_K$) 所生成的有限子群；特征零下它在 Galois 下稳定。用 $B_K(\mathbf C)=\mathbf C/\Lambda$ 描述，该群等于
$(\sum_{a\in f\mathcal O_K}(a/f)\Lambda+\Lambda)/\Lambda=\mathcal O_K\Lambda/\Lambda$。商曲线格子 $\mathcal O_K\Lambda$ 是 $K$ 的可逆分式理想至同尺度，所以其端同态序恰为 $\mathcal O_K$。

因 $\Psi$ 在二之外的有限导子平凡，$B_K$ 在二以外好约化：任一剩余特征为 $\ell\ne2$ 的处，取另一辅助 Tate 素数，两个 Hecke 特征实现均未分歧，Néron–Ogg–Shafarevich 判据即给好约化。若 $j(E)$ 整，$A/H$ 也在二外好。于 $H$ 的任一共同好素位 $w\nmid p$，(8) 给两条真正的整数 Frobenius 迹模 $p$ 相等。若 $Nw<p^2/16$，Hasse 界便使这两个整数相等。$A$ 几何非 CM，故不能与 $B_K$ 同源；即使用尽所有这些相等式，仍须在变化的 $H$ 和曲线上取得统一的可分辨素位，才能得到绝对上界。已知 $D$、$h$ 与分辨素位都可在现有估计中变化。
