# R1443 — 同一完幂分母的全部 Tate 首单位与两个固定射线域的实际生成元

**状态：已证明（固定偶权的全局生成与同一原分母上的必要条件；主目标仍 OPEN）。**

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126。全文为纸证，不运行数学程序。

沿 R1441 的四个固定模型 $d=19,43,67,163$、同指标 $p$、$p\equiv-1\bmod12$ 且惰于 $k=\mathbf Q(\sqrt{-d})$。取任一固定偶数 $r\ge2,\ s=p-r$，$p$ 对 $d,r$ 充分大。记 $E=A^*$、$F=F^*$、$H=\mathbf Q(A_d[2]),\ L=H(\zeta_p)$。两曲线各自选择一次与原 Cartan 相容的高标记 $V_1$，以后在所有有限位共用各自的选择；低的三标记 $T_i,T'_i$ 按 R1441 的实际同一标号。用加法记 $L^\times/L^{\times p}$。写 $A_{ij}=[U^E_{s;ij}],\,F_{ij}=[U^F_{s;ij}]$，沿用该篇的整数权 $h_v$，在指数模 $p$ 的式子中只需其模 $p$ 值。下列两类固定的数都无条件给出非零 Kummer 子模：

* $A_{ij}$ 随二标记差给出维二的 $\mathrm{Std}\otimes\operatorname{sgn}^s\otimes\omega^s$；
* 固定 $\zeta=\zeta_p$，$C_{2s}=\sum_{a\in\mathbf F_p^\times}a^{-2s}[1-\zeta^a]$ 给出维一的 $\omega^{2s}$。

因此在真正的同一域 $L$ 中存在唯一 $b_s\in\mathbf F_p$，使 $F_{ij}=b_s A_{ij}$ 对所有 $i,j$ 成立。这个标量允许为零。设 $w\mid\ell\mid Z$，取与该几何位相容的 Tate 表示；$c$ 表示约至光滑 $\mu_2$ 的非零二标记，$i,j\ne c$ 为另两个，$v_{0,w}$ 表示实际生成元 $\zeta$ 在 Tate $\mu_p$ 内对应的 Cartan 高标号。则
$$
 b_s A_{ij}|_w=0,\qquad b_s A_{ic}|_w
   =-2(2^{2s}-1)N(v_{0,w})^{-s}\, C_{2s}|_w .                 \tag{T.1}
$$
右边共同标量非零，因为固定 $r\ge2$，$2^{2s}\equiv2^{2-2r}\bmod p$。当 $\ell\equiv-1\bmod p$ 时右端局部类总为零。所有正位、负位和 $p$ 上位共用同一 $b_s$。

## 1　固定 CM 三点包确为全局生成元

$k$ 的类数一、单位群 $\{\pm1\}$，$2,p$ 均惰。记 $k(\mathfrak m)$ 为模 $\mathfrak m$ 射线域，$f=(2p)$。对原 $E$ 的满整数环复乘，Weber 函数可取横坐标的一个 $k$ 仿射变换，因固定 $j\ne0,1728$。在 $k$ 上的 CM 主定理给
$$
 H=k(2),\qquad k(f)=k(X(E[f])),\qquad
 \operatorname{Gal}(k(f)/k)=\mathbf F_4^\times\times
       (\mathbf F_{p^2}^\times/\{\pm1\}).
$$
这里 $k\subset H$ 已由原三二挠置换符号给出，二次扭并不改变横坐标射影作用。在这个群中各分量按真实扭点标号的乘法来命名；向 $L/k$ 的映射是 $(t_2,t_p)\mapsto(t_2,Nt_p)$，因为高标记标量的 Weil 行列式正是 $N t_p$，$-1$ 的范数一。故 $[k(f):L]=(p+1)/2$，为 $p$ 单位。在 $G=\operatorname{Gal}(L/k)=C_3\times\Delta$ 上，取 $\mathcal O=\mathbf Z_{p^2}$ 的字符 $\chi=\lambda\omega^s$，其中 $\lambda$ 是任一非平凡三次字符，$\omega$ 为 Teich 提升。该字符在两局部剩余因子都非平凡，导子恰为 $f$。两个 $\lambda$ 在 $\mathbf Z_p$ 上是一个未分歧二次轨。

R1441 §3 已用 Jordan–Klagsbrun–Poonen–Skinner–Zaytman Th2.1、2.5 在固定 $H$ 及 $n=r-1$ 杀掉 $(\mathrm{Cl}(L)\otimes\mathbf Z_p)_{\omega^{1-r}}$，包括倒置 $p$ 的类群到普通类群的补偿。有限层椭圆单位指数定理给
$$
 \#(\mathcal O_L^\times/C_L)_\chi=\#\mathrm{Cl}(L)_\chi=1
$$
（此式的分量先取 $p$ 部）。用的是 Rubin 的 *The “main conjectures” of Iwasawa theory for imaginary quadratic fields*，Invent. Math. 103 (1991), Theorem 3.3；它要求 Hilbert 类域包含于 $L$ 且 $p\nmid w_{k(1)}[L:k]$，此处 $k(1)=k,\ w_{k(1)}=2,\ [L:k]=3(p-1)$。Rubin 的 [原文 DOI](https://doi.org/10.1007/BF01239508) 及作者 *Elliptic curves with complex multiplication*，载 *Arithmetic Theory of Elliptic Curves*（1999），[Remark 9.7，印刷 pp.212–213](https://cjhb.site/Files.php/books/Differential%20Geometry/04_Curves_and_Surfaces/Arithmetic%20Theory%20of%20Elliptic%20Curves%20-%20J.%20Coates.pdf)；Oukhaba–Viguié，*On the Gras Conjecture for Imaginary Quadratic Fields*, Canad. Math. Bull. 56 (2013), [引言 pp.148–149 和 §4](https://arxiv.org/pdf/1102.0903)，逐项给出 Rubin 的范围及以下 Robert 完整生成描述。这里没有把 $k(f)$ 射线类数当作 $L$ 的普通类数，也未从某一个平滑 Euler 系统的单向界推反向结论。

具体地，$C_L$ 的上述分量由各 $\mathfrak m$ 的 Robert 值
$\operatorname{Norm}_{k(\mathfrak m)/(L\cap k(\mathfrak m))}
\Psi(1;\mathfrak m,\mathfrak a^{-1}\mathfrak m)$
及其共轭生成，$(\mathfrak a,6\mathfrak m)=1$。根单位的型不符，额外 $(\sigma-1)$ 在这个非平凡三次型上可逆。若 $f\nmid\mathfrak m$，导子使该值的 $\chi$ 投影为零。若 $f\mid\mathfrak m$，$L\subset k(f)\subset k(\mathfrak m)$；从 $\mathfrak m$ 逐个去掉 $f$ 以外的素因子及多余幂。Oukhaba–Viguié §4 中 Corollary 4.2 前的原分布关系给每步一个群环因子 $1$ 或 $1-\mathrm{Fr}_{\mathfrak q}^{-1}$（$\mathfrak q$ 已除/未除较小导子）。双方所带 $r_{\mathfrak n}/r_{\mathfrak n\mathfrak q}$ 中 $r_{\mathfrak m}=\#\ker(\mu_k\to(\mathcal O_k/\mathfrak m)^\times)$；在本下降整段全为一。故整个 $\chi$ 部已由导子 $f$ 的平滑值生成，不除任何可能消失的 Euler 因子。

把上段原始值经复格 homothety 写成 $\Psi_\alpha(T_i+V_v)$，$\mathfrak a=(\alpha)$ 且所选点为原 $2p$ 射线的一生成元。同一射线 Artin 轨给全部 $(i,\{\pm v\})$，因为 $T_i=-T_i$ 且 $\Psi$ 为偶函数。若需消除规范的根单位，可先取所有 $\Psi$ 的十二次方，$12$ 为单位。令
$h_{ij}(V)=(X(V)-X(T_i))/(X(V)-X(T_j))$。
Robert 定义为常数乘各非零 $(\ker[\alpha])/\pm$ 的 $(\wp(z)-\wp(U))^{-1}$ 之积，故 $\operatorname{div}\Psi_\alpha=N\alpha(O)-[\alpha]^*(O)$。用 $\operatorname{div}h_{ij}=2(T_i)-2(T_j)$ 得有理函数等式
$$
 \left({\Psi_\alpha(V+T_i)\over\Psi_\alpha(V+T_j)}\right)^2
 =c_{ij}\,{h_{ij}(V)^{N\alpha}\over h_{\alpha i,\alpha j}([\alpha]V)}.        \tag{T.2}
$$
$c_{ij}$ 独立 $V$，可在 $O$ 取值。它在 $H$，因为 Robert 乘积的整体常数从比值消失、$\ker[\alpha]/\pm$ 在 $k$ 上稳定，且 $T_i,T_j$ 均为 $H$ 点。由 CM 标记推 Artin 作用亦可先对 $\Psi^{12}$ 使用相同有理函数结论。参见 [Jennifer Michelle Johnson，2005 博士论文 §3.2 的 Robert 函数乘积、除子与分布关系，印刷 pp.30–32](https://www.jenjohnsonleung.com/thesis.pdf)。

以 $h_v\equiv N(v)^{-s}\pmod p$ 作全部高标号的乘积，(T.2) 的常数项被 $\sum h_v=0\bmod p$ 杀掉。若 $\mathscr R^\alpha_{ij}$ 为左侧取平方前的这个高投影，则同一选定的标记严格给
$$
 2\mathscr R^\alpha_{ij}=N\alpha\,A_{ij}-(N\alpha)^sA_{\alpha i,\alpha j}.
                                                               \tag{T.3}
$$
所用全高权和与射线 $\omega^s$ 幂等投影、再从 $k(f)$ 到 $L$ 的范数只差 $p$ 单位；$\pm v$ 双计也是因子二。三次型的全部投影由 $i,j$ 的差生成，因 $1-\lambda(t_2)$ 是单位。由上面全导子的生成及指数一和 Dirichlet 给出的正秩，若全部 $A_{ij}=0$ 就会使全 $\chi$ 部的椭圆单位在 $L^\times/L^{\times p}$ 中消失，矛盾。这里全单位模 $p$ 进全域幂类是单射，因为一个单位的全域 $p$ 次根在所有有限位亦为单位。若比例函数先在 $k(f)$ 上作运算，扩域次数与 $p$ 互素也给同一单射。R1441 的不可约三差型使得到的映射为单射，其像维二。

事实上可统一用固定 $\alpha=(1+\sqrt{-d})/2$ 的单一平滑。四个 $N\alpha$ 依次为 $5,11,17,41$，都与 $6p$ 互素。它模 $2$ 为 $\mathbf F_4^\times$ 的非平凡元，$\lambda(\alpha\bmod2)$ 属于 $\mu_3\setminus\mathbf F_p$，因为 $p\equiv-1\bmod3$。故 (T.3) 在三次 $\lambda$ 部的系数 $N\alpha-(N\alpha)^s\lambda(\alpha\bmod2)$ 永为单位，另一共轭共轭给同结论。此给四个固定实际平滑的生成元；不对 $p$ 本位的局部化预设非零。

## 2　真正 Tate 首单位和圆分线

在 $w\mid\ell\mid Z$，$\ell\nmid6dp$，过容纳 Tate 扭和两套标记的有限当地扩张，次数素于 $p$：Tate 扭至多二次，原 $p$ 像在非分裂 Cartan 正规化子，二标记度整除六。该扩张可取含 $\zeta$；原剩余平坦/Cartan 条件给这里所取 $q_T^{1/p}$ 真在高标记域。向原 $L_w$ 下传时限制对模 $p$ 幂类单射。令 $v_{1,w}$ 对应所选 $q_T^{1/p}$，对 $v=a v_{0,w}+b v_{1,w}$ 使用 $\zeta^a q_T^{b/p}$，$0\le b<p$。$x_c\equiv-1/4$，非连通二点的横坐标深度至少 $v(q_T)/2$。当 $b\ne0$ 时，$x_v$ 的主项为 $\zeta^{\epsilon a}(q_T^{1/p})^{b_*}$，$b_*=\min(b,p-b)$，$\epsilon=+1$ 当 $b<p/2$，否则 $-1$。因此 $h_{ic}(V_v)$ 除以 $4\zeta^{\epsilon a}(q_T^{1/p})^{b_*}$ 是主单位。对 $\ell\ne p$ 所有主单位都是 $p$ 次幂。对每个 $b\ne0$ 有
$$
 \sum_a h_{av_0+bv_1}\equiv\sum_a a h_{av_0+bv_1}\equiv0\bmod p .
$$
因为 $N(av_0+bv_1)^{r-1}$ 与其乘 $a$ 的次数分别至多 $2r-2,2r-1<p-1$。所以整层的 $4$、$q_T^{1/p}$、$\zeta^{\epsilon a}$ 全消失，单看赋值的那一个和不够。非连通两点相比时整层比本已为主单位。

当 $b=0,\ a\ne0$，两非连通点仍相同；非连通点相比连通点的实际剩余比为
$$
 {4\zeta^a\over(1+\zeta^a)^2},\qquad
 h_{av_0}\equiv N(v_0)^{-s}a^{-2s}\pmod p .
$$
$\sum a^{-2s}=\sum a^{1-2s}=0$，$2s\bmod p-1$ 对固定 $r$ 与充分大 $p$ 不是 $0,1$。利用 $1+\zeta^a=(1-\zeta^{2a})/(1-\zeta^a)$，得 (T.1) 与其所列负号、尺度。这个计算对每个当地延拓位保留低的真实连通点；换 $q_T^{1/p}$ 的相位只是将 $a$ 平移，之前两个求和已消去。换 $\zeta\mapsto\zeta^u$ 时 $v_0\mapsto u v_0,\ C_{2s}\mapsto u^{2s}C_{2s}$，两作用精确互消。负位的 $C_{2s}$ 来自实圆分子域的单位幂类，因为其偶权且二次扩张次数可逆。当 $\ell\equiv-1\bmod p$，该实域的剩余域是 $\mathbf F_\ell$，无非平凡单位模 $p$ 幂类，所以其当地像为零。

$\omega^{2s}=\omega^{2-2r}$ 非平凡偶型。施用与 R1441 §3 同一 Jordan–Klagsbrun–Poonen–Skinner–Zaytman 定理在底 $\mathbf Q,\ n=2r-2$，固定有限 $K_{4r-4}(\mathbf Z)$ 给充分大 $p$ 时该型普通类群消失。唯一 $p$ 上素位的差仅平凡型，实子域的类群以扩张-范数二注入。Rubin [《Euler systems》讲义，§5.1 Theorem 5.1.1 及其证明](https://www.math.uci.edu/~krubin/oldcourses/09.234/lectures.pdf) 正取 $F=\mathbf Q(\mu_p)^+$：其非平凡偶特征圆分单位指数等于同特征类数，且 $\prod(\zeta^a-1)^{\omega^{-2s}(a)}$ 给圆单位该特征整生成元。因此这个全单位的实际幂类 $C_{2s}\ne0$。指数的 Teich 表示换成任意整数模 $p$ 代表只改 $p$ 次幂；$-1$ 亦为 $p$ 次幂。从有理圆分域上升至 $L$ 次数六，与 $p$ 互素。结合 §1，两独立类型在 $L^\times/L^{\times p}$ 中秩合为三。对任意预先固定的 $m$ 个互异偶数 $r$，充分大 $p$ 后各奇权 $s$ 互异、各偶权 $2s$ 互异且与奇权分开，故合成的真实根式扩张在 $L$ 上秩恰 $3m$。没有对增长 $m(p)$ 使用固定 $K$ 群阈值。

## 3　同一个全球标量的跨位条件

R1441 的全球 Hom 空间恰一维；§1 的 $A$ 提供固定非零基，所以 $F=b_s A$ 且 $b_s$ 唯一，适用于所有 $p$ 上位和所有分母位。$p$ 上按 R1441 (N.3) 的共同 $\zeta-1$ 参数有
$$
 \Gamma_F^{-s}\big(d_s^F(e'_i)-d_s^F(e'_j)\big)
 = b_s\Gamma_A^{-s}\big(d_s^A(e_i)-d_s^A(e_j)\big).
$$
负位、正位的 (T.1) 与此使用同一 $b_s$。在任意 $w\mid Z$，赋值模 $p$ 均为零，故能以当地 $p$ 次幂剩余符号 $\operatorname{Ind}_w$ 读为 $\mathbf F_p$：先去均匀参数的 $p$ 倍赋值，再把剩余单位的 $(\#\kappa(w)-1)/p$ 次幂写作 $\bar\zeta$ 的幂。这不依所选均匀参数。记相应一行的左低标记差残数为 $a_w=\operatorname{Ind}_w A_{ic}$，右端为 $c_w=-2(2^{2s}-1)N(v_{0,w})^{-s}\operatorname{Ind}_w C_{2s}$，取非连通差时相应 $c_w=0$。任意两行满足 $a_wc_{w'}=a_{w'}c_w$；也可一行取上述 $p$ 本位的 $\Gamma$-归一值，按统一剩余域嵌入处理。若某一正位的 $C_{2s}$ 非零，则 $b_s\ne0$，同一 $Z$ 的全部负位使整个 $A_{ij}$ Kummer 扩张在该 $L_w$ 分裂，全部正位的两个非连通低标记之差也当地分裂。若 $b_s=0$，则全部正位须使实际 $C_{2s}$ 分裂。在 $b_s\ne0$ 与负位条件皆保留时，任一负位上 $A$ 的非零局部像反迫 $b_s=0$ 且所有正位的圆分线分裂。没有把这些固定全局生成元的非零换成任意指定处的非零；全部指定处同时消失仍是允许的分支。全文为纸证。
