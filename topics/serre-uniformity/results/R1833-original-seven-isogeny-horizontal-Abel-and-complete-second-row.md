# R1833 原七同源的水平 Abel 移盘、真 whole 下降迹与完整第二行

**状态：已证明下述带明示前提的结论；尚未证明指定完整第二行非零。**

2026-12-04，Astra-serre-c6b3cebf-20261204。取 $p=6k-1\equiv11\bmod12$ 充分大，$h=m+1=3k,\ n=k-1$。固定旧 $b=1,s=0$ 的物理 CM 升点及其同一 Weil 组件，$s^3=X=1-b^3$。令 $\mathsf H_7$ 是 R1257.(10) 的实际算子。下文的 horizontal 和 descending 直接分拆此算子的八条真正几何分支。各分支读数先在这个 CM 形式盘定义，不把单条分支当成整 Hecke 环元素。

## 同一个 Hecke 迹作用于点周期与 Abel 首行

形式负输入 $T=b^2R(X)$，$\deg R\le k-2$。写 $U_T=T/A$, $t=sG(X)/F(X)$。R1233.(5) 给 $L(T)=[t^h]U_T$。在任一允许有简单极的 $t$-Laurent 级数上写
$$
 \mathscr A_y(H)=\frac{3A_1}{4}\sum_{i=1}^{n}c_i y^i[t^{h-3i}]H,
 \qquad c_i=\binom{-1/2}{3i}.
$$
R1768.(1–2) 或同一 $Y=t^3$ 的留数换元逐项给 $\mathscr A_y(U_T)=\mathfrak A_{-,y}(T)$。$i=k$ 的 $c_k=0\bmod p$。$A_1=A(1)$ 沿原归一不改。

R1257.(6–7) 的权 $p-1$ 截面在原短框等于 $12(1-b^3)^kT$，同框的 Hasse 标量是 R1486.(4) 的 $(1-b^3)^kA$。故 $\mathcal F_T/\mathrm{Ha}=12U_T$，作为满六上的亚纯权零函数成立，到了平滑 CM 框亦成立。对每条素于 $p$ 的同源 $\phi$，Hasse 在拉回微分框后相等：可由 Verschiebung 对 $\phi$ 的自然性在 Hodge 线上比较，或用原几何 $\mu_C^{p-1}(\mathrm{Ha})_t=(\mathrm{Ha})_s$。故标准 $C_7$ 的分母 $7$ 和原 $7^{m+1}$ 给
$$
          U_{\mathsf H_7 T}=7^m\sum_{C\subset E[7],\ |C|=7}U_T\circ g_C .       \tag{1}
$$
$g_C$ 运输全部六标记。等式先在普通开集，随后亚纯延伸。对充分大 $p$，两条水平目标仍为 $j=0$，其余六条从 CM 最大阶到导子七（其特征零 $j$ 值与 $0,1728$ 不同，差的范数只排有限素数）。这些分支在满六的形式盘是 étale，$U_T$ 在降支目标至多单极，因为 Hasse 有简单零。项单独按 Laurent 系数读取，(1) 全和在源正则。需看单极时把 $t$ 展到 $h+2$，$F,G$ 所需阶至多 $k+1$，Gauss 的各个 Taylor 分母仍为 $p$ 单位。

取 $K=\mathbf Q(\sqrt{-3})$，$\alpha=2+\sqrt{-3}$、$\bar\alpha=2-\sqrt{-3}$，范数七。以 $\ker\alpha$ 标第一条水平支，商通过使复合为 $[\alpha]$ 的同构回到原几何椭圆曲线。因此它的目标基是 $[\alpha](P_6,Q_6)$。记 $d_\alpha$ 为该实际基变换的 deck 作用，$\nu$ 为 **pullback** $d_\alpha^*$ 在负角权零比 $U_T$ 上的特征，即 $U_T\circ d_\alpha=\nu U_T$。此定义与核的选择同步。$\alpha\equiv1\bmod2$。在 $E[3]\simeq O_K/3$ 上 $\sqrt{-3}$ 是非零平方零元，故 $[\alpha]\bmod3$ 射影为非恒等三轮。由 R1257.(9)、R1777 §1 的图定义，纯三处三轮等价于纯二处匹配三轮的逆，在原负角作用为一个本原三次根；Hasse 不改变角色。因此 $\nu\in\{\zeta_3,\zeta_3^{-1}\}$，可从所给满六基的 $[\alpha]$ 矩阵直接读出，不任选符号。因为 $\alpha\bar\alpha=7\equiv1\bmod6$，另一水平支给 $\nu^{-1}$。

给第一核写 $u=\alpha_\omega/\bar\alpha_\omega$，其中 $\alpha_\omega$ 是同一个 $[\alpha]^*$ 在 $\omega_{f,0}$ 上的标量。这也锁定两个剩余嵌入中哪一个与 $\nu$ 相配。特征零 R1486.(10–11)、R1275.(2–3) 在原标记的水平平凡化给 Hodge 线
$$
      [\omega_f]=F[\omega_{f,0}]-\tfrac12 sG[\eta_0],\qquad \eta_0=x\omega_{f,0}.
$$
在 $j=0$ 两基的三阶自同构特征互逆，故 $[\alpha]^*$ 在第二基为 $\bar\alpha_\omega$。把 $g_{\ker\alpha}$ 后接 $d_\alpha^{-1}$ 回同一个标记中心；水平 de Rham 传输与该七同源交换，送目标 Hodge 线到源 Hodge 线。比较这两列的比，$\bar\alpha_\omega t_{\rm target}/\alpha_\omega=t_{\rm source}$，即 $t_{\rm target}=ut_{\rm source}$。这是复乘与实际 Hodge 线给出的形式恒等，可在上述整有限窗约化。另一核的比为 $u^{-1}$。故 (1) 的两个水平 germ 准确为 $7^m\nu U_T(ut)$ 与 $7^m\nu^{-1}U_T(u^{-1}t)$。

在剩余域 $\bar\alpha_\omega=\alpha_\omega^p$，故 $u^{\pm h}=\alpha_\omega^{(p^2-1)/2}=7^{(p-1)/2}\bmod p$（符号的逆等于自身）。于是 $7^m u^{\pm h}=1$。把 (1) 的两个水平项合记 $\mathrm{Hor}_7$，其余六项为 $\mathrm{Desc}_7$，它们均包括原 $7^m$。写 $d=u^3$。有
$$
 \begin{split}
 L(\mathrm{Hor}_7T)&=-L(T),\\
 \mathscr A_y(\mathrm{Hor}_7T)&=\nu\mathfrak A_{-,y/d}(T)+\nu^{-1}\mathfrak A_{-,yd}(T)=:\mathscr H_y(T),\\
 \mathscr A_y(\mathrm{Desc}_7T)&=\mathfrak A_{-,y}(\mathsf H_7T)-\mathscr H_y(T).                 \tag{2}
 \end{split}
$$
第一式的 $L$ 在 germ 侧指 $[t^h]$。第三式也确定降支的整个合计，包括各自 Laurent 展开对指定正次数的贡献。$d^p=d^{-1}$；在特征零 $u$ 的主分式理想为两个不同的七上素理想之比或其逆，非单位根。排去 $d^2-1$ 的分子范数所除有限素数，即 $d\notin\mathbf F_p$，且 $yd,y/d,y$ 两两不同（$y\in\mathbf F_p^\times$）。交换两个核同步交换 $(\nu,d)$ 及其逆，(2) 不变。

## 在原饱和输入上同时定下降迹和两条零行

存在绝对 $C$，对每个充分大的 $p$ 及每个 $y\in\mathbf F_p^\times$，在真正负单项 $T_j=b^2 X^{k-j}$，$2\le j\le C$ 的 $\mathbf F_p$ 张成中可同时指定
$$
        (L_-,\mathfrak A_{-,y},\ y\partial_y\mathfrak A_{-,y},\ U_y,\ \mathscr H_y)
                                    =(0,0,0,0,1).                      \tag{3}
$$
$U_y$ 是 R1794.(5)，即每个 $y^i$ 项乘 $1/(3i+1)$。证固定窗满秩：若特征零全部 $j\ge2$ 上存在线性关系，按 R1768.(1–2) 就会有 $W(X)$ 乘下列五个函数的一个非平凡组合为 $c+eX$。忽略各行固定非零标度，这五个函数为 $1,\Phi(yY)-1,\ \theta\Phi(yY),\ \mathcal U(yY)$ 与 $\nu(\Phi(yY/d)-1)+\nu^{-1}(\Phi(ydY)-1)$。$\theta=Y\partial_Y$；$W=F^{-1/2}G^{-5/2}$，$Y=X(G/F)^3$。令 $z^3=Z$，有 $\Phi(Z)=\frac13\sum_{j=0}^2(1+\zeta^j z)^{-1/2}$ 和 $\mathcal U(Z)=\frac{2}{3z}\sum_{j=0}^2\zeta^{-j}((1+\zeta^j z)^{1/2}-1)-1$。五个函数在 $Y$ 上皆代数。R1768 §3 的负实轴渐近迫 $(c+eX(Y))/W(X(Y))$ 只有 $c=e=0$ 能代数。两移盘各有自身的有限分歧点，与原盘不同，故末函数的系数为零。在 $yY=-1$，$\theta\Phi,\Phi,\mathcal U$ 的首个非整指数依次 $-3/2,-1/2,1/2$，其系数均非零，故其余四个函数亦独立。用 $y,y^{-1}$ 和非平凡线性关系系数各单位化的有限仿射图，Noether 性及 Nullstellensatz 给固定有限槽 $2\le j\le C$；清除有限分母及常数证书，对所有充分大 $p$ 同时成立。$d,\nu$ 为固定数域标记，只需两种相反嵌入。实际 $\nu^p=\nu^{-1}$，故合并两移盘后五条行都定义在 $\mathbf F_p$，可在该域取 (3) 的解。可按 $j$ 升序取字典序第一组五个可逆列，解常数右端，使实际 $T=T(y)$ 单值可重建。

现取 $r_M=n,d_+=2$、共同非零有理首根 $y=y_0$。R1768/1794 给 $K=\ker(L_-,\mathfrak A_{-,y_0})=\bar{\mathcal M}\cap \mathscr T_-$。把 (3) 的负多项式先按 R1233.(2–3) 送真负格，再按原 $\iota$、$-d_\zeta$ 共同规范识别；这是 $\bar{\mathcal M}$ 中的纯负剩余输入。$\mathcal M$ 饱和，故它有真正整 $\Omega\in\mathcal M$ 的提升，正分量约化为零而可有非零的正 $p$ 补。原 $\mathsf H_7$ 保整 $\mathcal M$ 与两 deck，因此 $\mathsf H_7T\in K$。代 (2) 得指定数值 $\mathscr A_{y_0}(\mathrm{Desc}_7T)=-1$。同时 (3) 使原 $D(T)=0$ 及 $U_{y_0}(T)=0$，所以同一个 $\delta\in\mathbf F_p$ 在这条测试上贡献零，改写无限核时来自 R1807 的**两份**同号上尾也均为零。

## 把这条输入代入完整第二位

写 $T=\sum_{j=2}^{C}r_jT_j$，取上段的真实整 $\Omega$，R1809.(9a) 可取整 pure $Y'$ 使 $\mathsf qY'=\Omega$（余切用原 $\iota$），不同前驱相差真整 CM 核。在原 $I$ 上仍须先整除一次再合计除 $p$：
$$
 N_{y_0}(T)=\bar K_\diamond\overline{\frac1p\sum_{\pm,N}\rho_N^\pm(\widehat y_0)N\zeta_6^{j_0N}
     \frac{a_{pN}(F^L_{Y',\mp})}{p}}+G_\star(\mathscr DT).             \tag{4}
$$
两臂的原回返相位、$p$ 补都在这里。为使 canonical 参考的除 $p$ 与 R1800.(8) 完全同规，固定上段的五个单位主列，取那五条**特征零短窗**在同一 $\widehat y_0$ 和标记的 $d,\nu$ 的数域单位提升处的矩阵（首行可先乘 $A_1$，因其右端为零）。按单位行列式取整逆，得到 $\widehat r_j$。其约化即 (3) 的 $r_j$，而 $\sum_j\widehat r_j M_j(0,\widehat y_0)=0$ 在 $W$ 中已严格成立，因为 $M_j(0,y)=3a_j(y)/4$ 正是第二条短窗整行。用 $\sum_j\widehat r_j\widetilde T_j$ 作字面参考，全部首行合计后才能除 $p$；若用任意逐个 Teich 的 $r_j$ 将须另加这条整和除 $p$ 的进位。换盘代表导致的共同导数项由 (3) 消去。给一个只把实际点对数补放在等式一侧的具体标量检验。用 R1800.(4–9) 的 $M_j(u,y)$ 和 R1807.(16) 的 $L_{j,e}(y)$，将这两篇的高带上界 $7$ 换成固定 $C$。其逐单项证明只需 $h_p=k-j$、$\mathscr DT_j=X^{h_p-1}P_{h_p}$，并把所有固定 $X$ 窗延至 $C+1$；充分大 $p$ 保全部小分母为单位。取 $h_e=[X^e](-\mathscr R/3-\log G-\tau)$，$1\le e<C$，R1809.(10–11) 已给各自全部 SS 标记与 Hasse 标度。则原 $N_{y_0}(T)=0$ 要求且只要求
$$
 \boxed{\quad \bar{\mathfrak J}_{y_0}(\Omega_V)
 =\bar K_\diamond^{-1}\mathcal G_{\rm pol}(T)
  -\sum_j r_j\partial_u M_j(0,y_0)
  -\sum_{e=1}^{C-1}h_e\sum_{j=e+1}^{C}r_j L_{j,e}(y_0)
  -\mathcal C_{y_0}(T).\quad}                                        \tag{5}
$$
这里 $\mathcal C_{y_0}(T)=\sum_{\pm,N}\bar\rho_N^\pm N a_N(H_{zZ[T_\pm]})$ 按 R1807.(3–6) 的所有 SS、三 CM 与真尖读，$\Omega_V$ 是所选**整 whole** 与同一 canonical 负提升的差除 $p$。在非主 period 理想仍从原整格取它，不能令正补为零。改变整 whole 提升只加 $p\Omega'$，所改首行读数是 $\bar{\mathfrak J}_{y_0}(\Omega')=0$。$\mathcal G_{\rm pol}$ 是 R1807.(14) 的两个完整整 GH 括号、$i=k$ 临界及同号上尾，有限写法不再另加上尾。若用两层迹则同一 (5) 应整体换回 R1809.(13) 的 $J_\pm^{(2)}$、$e_{\rm tr}$、$(1+\theta)\mathscr R$，不重计 $h_e$。式 (5) 右端只用已给的 canonical 几何、实际 $p$ 与原 $y_0$，左端是这一条提升剩下的点周期修正读数。归一水平 $1$ 与下降 $-1$ 在**完整七迹的 Abel 首行**确实相消；(4) 的坏 $p$ 返回及 (5) 的 GH 与正补没有这对抵消恒等式。尚未证明 (5) 两端失配，或任何指定整个 $N_{y_0}$ 非零。全文纸证。
