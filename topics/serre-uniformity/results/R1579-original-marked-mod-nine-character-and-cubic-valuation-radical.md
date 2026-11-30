# R1579　同一模六标记的模九提升与三非整除指数根基

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume / root。**已证明下列实际模九角色及无条件根基下界；原完幂仍未排。**

沿 [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) 的同指标四域，$A=A_d$、$K=\mathbf Q(\sqrt{-d})$、$d=19,43,67,163$，$B_p(G_d)=Z^p>1$，$F=F_p$ 是同一原 Frey 曲线，$p\equiv-1\bmod12$ 充分大。定义
$$
 R_3=\prod_{3\nmid v_\ell Z}\ell .
$$
对任给 $\eta_0>0$，有
$$
                     R_3\gg_{d,\eta_0}p^{256/103-\eta_0}.             \tag{N9.1}
$$
此积可含偶指数和奇指数。R1578 的 $R_2$ 是另一乘积，两个集合可重叠，不要求其交非空。R1336 §5 由 Everest–Reynolds–Stevens 对固定指数三的定理给出充分大 $p$ 时 $R_3>1$，否则 $B_p=(Z^{1/3})^{3p}$ 是固定曲线上的立方分母。全篇纸证。

## 1. 从原标记的模九差取一个二维仿射表示

$A$ 在三处有好超奇异约化，因三惰于 $K$ 且有最大整环 CM。用 $A[3]\simeq k=\mathbf F_9$ 的 CM 坐标写 $\phi z=z^3$、$k=\mathbf F_3(j)$，$j^2=-1$。三处惯性在 $k^\times$ 中，因为 $K_3/\mathbf Q_3$ 未分歧。原形式群的 $[3](T)$ 的线性项为 $3T$，二至八次项均被三整除、九次项为单位，故每个非零三挠参数的三进赋值为 $1/8$，生成的域的分歧指数至少八。惯性在八个非零点上传递，像为全部 $k^\times$。反线性元恰在 $G_K$ 外（实际 CM 自同态的 Galois 作用）。因此 $\mathbf Q(A[3])$ 群为 $k^\times\rtimes\langle\phi\rangle$，其共轭作用在 $\mathbf F_3$ 子空间 $W=k\phi\subset\operatorname{End}_{\mathbf F_3}(k)$ 上因去掉 $\pm1$ 而成为阶八二面体 $D_4$。写 $W$ 中的 $w\phi$ 为 $w$；$b\in k^\times$ 作用为 $w\mapsto b^{-2}w$，$\phi$ 作用为 $w\mapsto w^3$。

经 R1336 (PM.2) 指定的模六标记识别模三，在 $\mathbf Z/9$ 上任取该标记的基变换提升。定义
$$
 C(g)=\big(\rho_{F,9}(g)\rho_{A,9}(g)^{-1}-1\big)/3\bmod3
      =a(g)j+w(g)\phi .
$$
两行列式均为模九圆分角色，故 $C(g)$ 无迹；$\operatorname{tr}_3(z\mapsto wz^3)=0$，上式的线性项确恰为 $\mathbf F_3j$。乘法给标准左余循环，两个分量子空间都在正规化子下稳定，遂得真同态 $g\mapsto(w(g),\bar g)$ 至 $W\rtimes D_4$。提升改变只使 $w$ 加一余边界，等同于平移共轭。

对每个 $\ell\mid Z$，R1336 §2 的真实 Tate 极小参数给惯性上 $v_\ell\Delta_F=6p\,v_\ell Z$。$A$ 在此好，且 $\ell\nmid6dp$；$F$ 的可能无分歧二扭不改变惯性。固定驯生成元及三进单位基后，以三除 R1336 的 Tate 幺幂矩阵得到 $C(g)$ 为非零秩一幂零矩阵，恰当且仅当 $3\nmid v_\ell Z$，否则惯性像为零。由于
$$
                       (aj+w\phi)^2=-a^2+N_{k/\mathbf F_3}(w),
$$
非零幂零迫 $a\ne0$、$N(w)=1$。于是 $R_3>1$ 给平移核非零。九元加法群对四阶旋转不可约，全部平移均在实际像里，又已满射 $D_4$，故实际像就是 $W\rtimes D_4$。

## 2. 固定四次域和导子恰为平方的变化部分

在复加法角色 $\psi_s(w)=\zeta_3^{\operatorname{Tr}_{k/\mathbf F_3}(sw)}$ 中，取 $N(s)=1$ 的四元轨 $\mathcal O$，基点 $s=1$。它在 $D_4$ 中的稳定群 $H_1$ 由 $w\mapsto w^3$ 生成。令 $C$ 为原投影三除法域中 $H_1$ 的固定域。它是依赖 $A$ 的固定四次域。在 $W\rtimes H_1$ 上取真实角色 $(w,h)\mapsto\psi_1(w)$，并经实际仿射同态拉回到 $G_C$，得到三次 Hecke 角色 $\Theta$。余边界在固定 $s$ 的评价为零，故此角色与模九基的提升无关。令 $\epsilon$ 为 $K/\mathbf Q$ 的特征，$\epsilon_0$ 为 $\mathbf Q(\sqrt{-3})/\mathbf Q$ 的特征，$\eta=\epsilon\epsilon_0$。因为稳定子含反线性元，$\epsilon|_{G_C}$ 非平凡；$\Theta$ 在平移上非平凡。故 $\xi=\Theta\epsilon|_{G_C}$ 是真六次角色。

在每个 $\ell\mid R_3$，固定一原几何位，惯性生成元的平移为 $w$，$Nw=1$。在 $\mathcal O$ 中，$\operatorname{Tr}(s w)=0$ 恰有两个 $s$，因为纯虚非零元是 $\pm j$，范数为一。另两标签的三次惯性均非平凡。$C$ 在 $\ell$ 未分歧，四标签按算术 Frobenius 轨分为素位，故各轨长折算为剩余次数后，非平凡的驯导子总指数恰二。乘 $\epsilon|_C$ 在这些素上不改变惯性。其余 $\ell\mid Z$ 全未歧。$\ell\nmid3dZ$ 由 $A,F$ 同时好而未歧（在 $p$ 同样成立）；在 $3,d$ 处基域的各完成固定，次数除六的有限阶角色导子有固定上界，因为这些完成域的乘法群模六次幂有限。于是两者的有限导子满足
$$
 R_3^2\ \le\ N_C\mathfrak f(\Theta),\,N_C\mathfrak f(\xi)
                           \ \ll_d R_3^2.                               \tag{N9.2}
$$

## 3. 小好素数上全部 Euler 幂相等

记 $V=\operatorname{Ind}_{G_C}^{G_{\mathbf Q}}\Theta$，用四个标签作为诱导基。群元 $(w,g)$ 的迹就是 $\sum_{s\in\mathcal O^g}\psi_s(w)$；这是因为在稳定群上选用的延拓对线性稳定子平凡。比较两个真表示
$$
            1\oplus\eta\oplus(\epsilon V)
                 \quad\hbox{与}\quad
            \epsilon\oplus(\epsilon\eta)\oplus V .                      \tag{N9.3}
$$
在 $\epsilon=1$ 处，迹及所有正次幂的迹都相同。对好素数 $q\nmid6dpZ$ 且 $\epsilon(q)=-1$，记其原模三作用为 $b\phi$，则 $\det(b\phi)=-Nb=q\bmod3$，因此 $\eta(q)=Nb$。模九迹差给
$$
  \frac{a_q(F)}{3}\equiv\operatorname{tr}\big(C(g)\rho_{A,3}(g)\big)
                  =\operatorname{Tr}(w b^3)\pmod3                     \tag{N9.4}
$$
（$a_q(A)=0$）。这里 $ajb\phi$ 的迹确为零。由原模六和模 $p$ 两次真实同构，$6p\mid a_q(F)$；$q<9p^2$ 的 Hasse 界逼 $a_q(F)=0$。在四个标签里，$s$ 被此反射固定的条件是 $s^3=s b^{-2}$，即 $s=\pm b^{-1}=\pm b^3$ 作为一对（$b^4=\pm1$）。若 $Nb=-1$，固定集空，$1+\eta(q)=0=\operatorname{tr}V(g)$；该仿射元所有奇次幂仍有同一反射，偶次幂都落在 $\epsilon=1$，所以 (N9.3) 的幂迹均相同。若 $Nb=1$，固定集是 $\{\pm b^3\}$，(N9.4) 表明二项都为一，$\operatorname{tr}V=2=1+\eta$。在 $W$ 中 $\operatorname{Tr}(wb^3)=0$ 是该反射的负一特征线：其不变的对偶线由 $b^3$ 给出，特征不为二。故仿射元平方的平移 $w+g w$ 为零，线性像平方也为一。其所有奇次幂有相同迹，偶次幂亦已核。由所有幂迹的 Newton 恒等式，(N9.3) 在每个这样的小好素数上确有相同的 Euler 多项式。

## 4. 同一 Z 的完整坏素误差与极点

用星号在两边同时去掉有理 $2,3,d,p$ 的全部 Euler 因子，令
$$
 A_1=(\zeta L_{\mathbf Q}(\eta)L_C(\xi))^*,\qquad
 A_2=(L_{\mathbf Q}(\epsilon)L_{\mathbf Q}(\epsilon\eta)L_C(\Theta))^* .
$$
$\eta,\epsilon,\epsilon\eta$ 都是固定非平凡二次角色。取 $X=p^2$ 和固定非零非负 $w_0\in C_c^\infty((1,2))$。如 R1578 §3，两边的 Dirichlet 系数都由 $d_6(n)\ll_\varepsilon n^\varepsilon$ 控制。若 $n<2X$ 且 $(n,Z)=1$，两系数逐项相同。每个实际坏 $\ell\mid Z$ 均为 $\pm1\bmod p$，所以
$$
 \left|\sum_n (a_1(n)-a_2(n))w_0(n/X)\right|
          \ll_\varepsilon X^{1+\varepsilon}\log(2X)/p.                 \tag{N9.5}
$$
这里包括三整除指数的全部坏素，按 $n$ 为其倍数计入总误差。

$A_2$ 整。给 $A_1$ 的留数取绝对值。由阶六角色 $\xi$ 的固定核得循环六次域 $J/C$，正规闭包包含在前面的实际可解仿射域。次数 $[J:\mathbf Q]=24$ 固定，导子–判别式及 (N9.2) 给 $|\operatorname{disc}J|\ll_d R_3^{10}$，因为 $\xi^j$ 的导子均整除 $\xi$ 导子。分解
$$
               \operatorname{Res}_1\zeta_J/
               \operatorname{Res}_1\zeta_C=\prod_{j=1}^5 L_C(1,\xi^j)
$$
中各 $\xi^j$ 皆非平凡。固定度的可解正规闭包族满足 R1578 §4 已核的 Dixit Th. 3.2，所得左边 $\gg_{d,\varepsilon}R_3^{-\varepsilon}$。另外四个因子在 $1$ 的绝对值 $\ll_{d,\varepsilon}R_3^\varepsilon$，由固定域上的 Hecke 凸性在 $\Re s=1$ 得出（或在 $1+\varepsilon$ 用绝对收敛，再用函数方程及纵带凸性）。缩小各 $\varepsilon$ 后，$|L_C(1,\xi)|\gg_{d,\varepsilon}R_3^{-\varepsilon}$。固定非零 $L_{\mathbf Q}(1,\eta)$ 及四项删因子均有一致正绝对下界。故 $|\operatorname{Res}_1 A_1|\gg_{d,\varepsilon}R_3^{-\varepsilon}$。

R1578 §4 的 Han Wu Th. 1.1 与 Blomer–Brumley Th. 1 同样适用于这两条固定四次域上的有限阶 Hecke 角色。写 $b=103/512$，对 $\alpha=\Theta,\xi$，(N9.2) 给
$$
 |L_C(1/2+it,\alpha)|\ll_{d,\varepsilon}
             R_3^{2b+\varepsilon}(1+|t|)^{O(1)} .
$$
用 $\widehat w_0$ 移线后，(N9.5) 左边未取绝对值的和为 $X\widehat w_0(1)\operatorname{Res}_1 A_1+O_{d,w_0,\varepsilon}(X^{1/2}R_3^{2b+\varepsilon})$。若 $R_3>p^3$，已足所需；否则取 $\varepsilon$ 小使 (N9.5) 为 $o(XR_3^{-\varepsilon})$，由三角不等式得 $p\ll R_3^{2b+2\varepsilon}$，即 (N9.1)。仅用凸性给 $R_3\gg_{d,\eta_0}p^{2-\eta_0}$。原 $\log Z=O_d(p)$ 仍容许这些必要条件，全部 $\tau,\rho$、调节子为零及全负支均保留。
**来源与 root 独核。** 原六标记、坏位和固定完幂指数来自 R1336；解析输入沿已核的 [R1578](R1578-original-marked-quadratic-character-and-odd-valuation-radical-bound.md) §4。root 独核 $k^\times$ 的全惯性、$W$ 上的 $D_4$ 共轭、非零幂零矩阵的 $Nw=1$、四个对偶标签的两条驯分歧、两种反射的全部 Euler 幂，以及真六次角色的非平凡性。留数允许复值并取绝对值，使用固定二十四次可解闭包族和其余四个非平凡 Hecke 值的上界，不假设符号为正。固定 $3,d$ 导子仅取一致上界；未提前使用尚需另证的整 $T_3$ 同构。全部三倍指数坏素同样入误差，$R_2$ 与 $R_3$ 的支持不强行取交，原全局上界尚未矛盾。
