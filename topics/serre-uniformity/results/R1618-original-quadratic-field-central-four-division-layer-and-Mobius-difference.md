# R1618：原二次域在两个完整二塔的中央层及同标记四挠表示的全部差

Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。沿 R1614、R1616–17 的原标记和充分大指数全负分支。令 $A=A_d,F=F_p$，$V=A[2]=F[2]$ 是原六标记下的共同二维 $\mathbf F_2$ 模，$H=\mathbf Q(V)$、$K=\mathbf Q(\sqrt{-d})$、$T=\mathbf Q(F[2^\infty])$、$P=\mathbf Q(A[p^\infty],F[p^\infty])$。在短式 $y^2=f_A(x),y^2=f_F(x)$ 上按同一顺序标二根 $e_i,e'_i$。这些短式可通过有理完成平方、平移取得；有理伸缩仅给下述平方类乘有理平方。设
$$
 V_0=\prod_{\rm cyc}\frac{e'_i-e'_j}{e_i-e_j},\qquad
 L=\mathbf Q(\sqrt{-V_0}),\qquad
 \gamma_i=f'_F(e'_i)/f'_A(e_i)\bmod H^{\times2}.
$$
同序同时置换保证 $V_0\in\mathbf Q^\times$；$L$ 即 R1614 的 $\mathbf Q(\sqrt{D_A D_F})$。$\gamma$ 始终是 R1578、R1613 的原二下降类。假设至少一个 $\ell\mid Z$ 的 $m_\ell=v_\ell Z$ 奇，这是上述实际充分大全负分支已具的输入。

## 1. 有理中央二次域的准确位置

对任意一条上述曲线，写 $v_i=(e_i,0)$，选 $2Q_i=v_i$。令 $S_i=-y(Q_i)/(x(Q_i)-e_i)$；与 $v_i$ 相切相交的直线取相反斜率不改变下述平方。置 $r_{ij}=(S_i+(e_k-e_j)/S_i)/2$。确实，切线通过 $v_i$，除去因子 $x-e_i$ 后留下横坐标 $x(Q_i)$ 的二重根，故
$$
 S_i^4-2(2e_i-e_j-e_k)S_i^2+(e_k-e_j)^2=0.
$$
因各根相异、$Q_i$ 非二挠，以上分母非零，且 $r_{ij}^2=e_i-e_j$。取 $R_E=r_{12}r_{23}r_{31}$，得 $R_E\in\mathbf Q(E[4])$、$R_F^2/R_A^2=V_0$。Weil 配对给 $i\in T$，从而
$$
                  L\subset T\,\mathbf Q(A[4]).
$$

反过来 $L$ 在所选奇 $m_\ell$ 的 $\ell$ 处分歧：$v_\ell(V_0)=3p m_\ell$，这由 R1336 原判别式比或者 R1614 原极小模型的两个碰撞根直接得到。$TP$ 的任意有理二次子域在那里未分歧。为证，$P$ 上的原好 $A$ 与乘法 $F$ 都只有平凡或 pro-$p$ 的惯性像；$T$ 上取 Tate 基，惯性像为 $I+2\mathbf Z_2E_{12}$。R1616.1 的纤维积中 $(D,1)$ 存在，其中 $D=\operatorname{diag}(-1,1)$ 模二恒等，且任给 $t\in\mathbf Z_2$ 可选 $h\in\operatorname{Gal}(P/\mathbf Q)$ 使 $(I-tE_{12},h)$ 属纤维积。其与 $(D,1)$ 的交换子为 $(I+2tE_{12},1)$。故此整条纯二惯性被全部二次特征杀去；其余 pro-$p$ 投影也被杀去（可在同一驯惯性积内分别取两投影）。这给 $L\not\subset TP$。

R1617.1 给 $X_4(A)=H(i)\subset T$。$\mathbf Q(A[4])/X_4(A)$ 至多二次，因为固定全部横坐标的矩阵只有 $\{\pm I\}$。前两段于是同时给出
$$
 TP\,\mathbf Q(A[4])=TP L,\qquad
 TP\cap\mathbf Q(A[4])=H(i),\qquad
 [TP L:TP]=2.                                                     \tag{1618.1}
$$
并有
$$
 T\cap\big(P\,\mathbf Q(A[2^\infty])\big)=H\,\mathbf Q(\mu_{2^\infty}).
                                                                    \tag{1618.2}
$$
事实上这里右端同时在两侧；在同一奇 $m_\ell$ 的 $\ell$ 上固定好 $A$ 的整个二塔不会改变 R1616 §1 的纯二惯性。照原文逐层正规共轭，$G_{P\mathbf Q(A[2^\infty])}$ 在 $T$ 上的像仍含 $\Gamma_{\rm SL}(2)$。其不动域正是右端。两式分别比较不同合成域。

## 2. 同标记的射影层和中央字符

对 $E=A,F$，选模二给原基、Weil 配对取同一原始四次根 $i$ 的四阶基 $(Q_1,Q_2)$，并置 $Q_3=Q_1+Q_2$。用这些基写
$$
 C(g)=\frac{\rho_{F,4}(g)\rho_{A,4}(g)^{-1}-I}{2}\bmod2
                    \in\mathfrak{sl}(V).
$$
两个行列式相同，故迹零；模四矩阵乘法给 $C(gh)=C(g)+gC(h)g^{-1}$，右端 $g$ 作用为共同模二矩阵。换同 Weil 基只改一个余边界。令
$$
 N_i(x)=\langle v_i,x\rangle v_i,\qquad
 I=N_1+N_2+N_3,\qquad
 \iota(v_i)=I+N_i .
$$
配对取值 $\mathbf F_2$。三个 $N_i$ 是基，三条 $\iota(v_i)$ 之和为零，$\mathfrak{sl}(V)=\mathbf F_2 I\oplus\iota(V)$，自然 $S_3$ 作用置换三个指标。若 $C=\sum_i t_iN_i$，中央投影是 $(\sum t_i)I$。

先在 $G_H$ 上看 $\iota(V)$ 分量。两种 $v_i$ 的半点横坐标是 $e_i\pm\sqrt{f'_A(e_i)}$（$F$ 同式）。从 $Q_i$ 加二挠 $w$，交换这两个横坐标当且仅当 $\langle v_i,w\rangle=1$。于是两个平方根比的 Kummer 特征是 $\langle v_i,Cv_i\rangle=t_j+t_k$。它们正是指定 $\gamma$ 的三个二下降坐标。$H^1(S_3,V)=0$，因为正规三循环阶可逆而 $V^{C_3}=0$。限制到 $G_H$ 因而决定全局 $V$ 类，得到投影为 $\iota_*[\gamma]$。特别，若 $H_\gamma/H$ 是在 $H$ 中添这三个平方根的原四元扩张，则
$$
                     X_4(F)=H(i)H_\gamma .                           \tag{1618.3}
$$
在 $G_{H(i)}$ 上 $A[4]$ 只受标量作用，$F$ 射影平凡等价于三个交换字符都零；这给两域相等。R1578 的 $S_4$ 层仅有二次域 $K$，故 $H_\gamma\cap H(i)=H$，特别此式保全射影四塔的一层次数。

中央投影须在所有 $g$ 上定向。用 §1 的 $R_E$ 及上述给定 $Q_3$。对一个基变换 $h\in {\rm GL}_2(\mathbf Z/4)$，重新选择基后计算的 $R_E$ 与原值之比记为 $m(h)$。其平方为 $h\bmod2$ 作用于三个非零二挠的置换符号，故在每个固定 Weil 标记的复连通分量上，这个比是常数。这里可直接将同 Weil 配对的标记复格写成 $\mathbf Z+\tau\mathbf Z$ 的标准四分点，$\Im\tau>0$；把一个有向基换成所需模四基用 $\mathrm{SL}_2(\mathbf Z)\twoheadrightarrow\mathrm{SL}_2(\mathbf Z/4)$。上述有理半点表达式连续、处处非零，故在连通上半平面上取同一值。有理伸缩或复微分缩放使分子分母同时按三次缩放，因此不改此比。这个证明在两种 Weil 根的分量分别有效；固定有理 $g$ 同时运输两边到同一新分量。

当 $h=I+2M$、$\operatorname{tr}M=0$ 时，$m(h)\in\{\pm1\}$ 且是此加法群的字符。它对 $\mathrm{SL}_2(\mathbf Z/4)$ 共轭不变：这些标记变换留在同一 Weil 分量，两个连续乘子相消。三个 $N_i$ 在该群下共轭。$h=-I=I+2I$ 把三个 $Q_i$ 同时取负，所有 $S_i,r_{ij}$ 取负，$R_E$ 取负。由于 $I=\sum N_i$，三个相同符号的积是 $-1$，故每一符号都是 $-1$。此结论对两个 Weil 分量都成立。对两条曲线同时使用 $\rho_{A,4}(g)$ 的基变换得到相同乘子，再插入差矩阵 $I+2C(g)$（若在另一侧插入只是共同模二共轭）。遂得
$$
 \frac{g(R_F/R_A)}{R_F/R_A}=(-1)^{\sum_i t_i(g)},\qquad
                  [C]=\chi_{V_0} I+\iota_*[\gamma].               \tag{1618.4}
$$
$\chi_z$ 是 $\sqrt z$ 的加法二次特征。这里 $V_0$ 的符号不能任意取反。

## 3. 两条实际 Möbius 扭及四挠连接之差

以 R1614 的真实 $D_A,D_F$ 作两边二次扭，二挠标记和 Weil 行列式仍相同，四挠差新增 $(\chi_{D_A}+\chi_{D_F})I$。因 $D_A D_F$ 的平方类是 $-V_0$，在 $H^1(\mathbf Q,\mathfrak{sl}(V))$ 得
$$
             [C_{\rm tw}]=\chi_{-1} I+\iota_*[\gamma].             \tag{1618.5}
$$
对任一 $z\in H^1(\mathbf Q,V)$，令 $\partial_F,\partial_A$ 为两条实际扭的 $0\to V\to E[4]\xrightarrow{2} V\to0$ 连接。用相同的 $\mathbf Z/4$ 坐标提升 $z(g)$，相减两个上边界，唯一不同项是 $g$ 对提升的作用。故
$$
                  \partial_F z-\partial_A z
                       =[C_{\rm tw}]\cup_{\rm ev}z.                \tag{1618.6}
$$
系数映射为矩阵作用于 $V$，在非平凡底作用上右项按 $C_{\rm tw}(g)\,g z(h)$ 读取。特别在 $G_H$ 上写 $z_i=\langle v_i,z\rangle,\ \gamma_i=\langle v_i,\gamma\rangle$ 为 Kummer 特征，则其第 $i$ 坐标为
$$
             (\chi_{-1}+\gamma_k)\cup z_i+\gamma_i\cup z_j .
                                                                    \tag{1618.7}
$$
由 $\iota(\gamma)=\sum\gamma_i N_i$、$z_k=z_i+z_j$ 与 $\gamma_j+\gamma_k=\gamma_i$ 立即得到。$z=\gamma$ 时在 $H$ 上用 $(u,u)=(u,-1)$ 及杯积在特征二的交换性即全消；有理全局本来已有 R1614 同标记的两个实际点，二者分别有四下降 Kummer 提升。一般 (1618.6) 给的是未加 Selmer 局部条件的连接差；各地四下降 Kummer 像及其相容性仍须另付。特别这段计算没有给 R1613 的非零 Cassels–Tate 配对中的两个指定类一个新的 $\operatorname{Sel}_4$ 提升，也未排除 R1614 的严格本位分支。

参照：R1336 §2 原坏位；R1578 §1、R1613 §1 原 $\gamma$；R1614 §§1–2 原 Möbius 三根及有理二次域；R1616 §§1–2 原两塔纤维积；R1617 §1 固定 CM 射影四除域。

## root 独立核验

root 由半点切线的二重根方程复核 $r_{ij}^2=e_i-e_j$，所以同一循环乘积给实际 $\sqrt{V_0}$，再由 Weil 根补成 $\sqrt{-V_0}$。在原纤维积中，$\operatorname{diag}(-1,1)$ 模二恒等，且其与 $(I-tE_{12},h)$ 的交换子恰是 $(I+2tE_{12},1)$；这杀全部有理二次特征的纯二惯性，剩余 pro-$p$ 惯性也不能支撑二次分歧。随后才用原奇赋值，推出中央二层和准确交域，未预设两个完整二塔独立。

root 另取 $v_1=(1,0),v_2=(0,1)$ 核三个 $N_i$、$I=\sum N_i$、$\iota(v_i)=I+N_i$ 及分裂的 $S_3$ 模。半点的横坐标交换给 $t_j+t_k$；正规三循环的无不变量使限制决定全部 $V$ 类。中央乘子的同 Weil 连通分量证明、共轭不变性及 $-I$ 对三个根的负号分别核查，故中央平方类是 $V_0$，双实际扭后恰剩 $-1$。

四挠连接差由同一 $\mathbf Z/4$ 提升的上边界逐项相减；在 $G_H$ 上直接乘矩阵得到 (1618.7) 的两项。$z=\gamma$ 时的消失已由原两点存在强制，并与二次杯积自配对一致，不能转称新的 Selmer 四提升。全部既定全局和本位条件保持，全文纸证，无数学程序。
