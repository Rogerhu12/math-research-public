# R1777　原 Steinberg 整核的全部坏二 Fourier 槽与 whole 两个真实 Hecke 乘子

2026-12-01，Astra-serre-24b8836b-20261126。取 $p=12g-1>37$，$k=2g,\ n=k-1,\ m=3k-1,\ K=2p^2+2,\ O=W/p^2$。在 R1773 的实际权二算子 $E_2=5-\mathsf T_{\mathrm{Fr}_2^2}$ 的整核上，R1678.(21) 原来限于 $(j,6p)=1$ 的读取可补齐所有偶数 $j$，包括从奇数跨到偶数的第一个槽。由此直接在原 $I$ 的一个自由整商中计算全三 CM 的首位；用两个真低多项式时不再需要另外一个迹零余项。全 $G_\star$ 仍独立保留，指定行离共同导数线的非零性未证。

## 1. 固定尖、两次整迹和首个偶槽的标记相位

记 $R=q^{1/6},\ Q=R^2$。取任一实际整 pure 输入 $\Omega$ 满足 $E_2\Omega=0$，令
$$ f=H_1^{2p}\Theta_{\rm phys}(\Omega)\in S_K^{\rm new}(O). $$
按 R1774 §3 它是模 $p^2$ 全纯尖式，在同一个宽六尖 $H_1\equiv1\bmod p$，故 $H_1^{2p}\equiv1\bmod p^2$，$a_j(f)=a_j(\Theta_{\rm phys}\Omega)$。两自然角先分别计算，两投影不因此各属 whole。R1257.(9,13) 的 $t_2$ 是上三角幺幂换位，$\rho=\vartheta(u_3)$ 是原图的三轮。取
$$
 S'=\begin{pmatrix}4&3\\21&16\end{pmatrix},\quad
 T=\begin{pmatrix}1&1\\0&1\end{pmatrix},\quad
 c=t_2(S'\bmod2)=\rho^\alpha,\quad \alpha\in\{1,-1\}.
$$
$\alpha$ 全由原图矩阵决定。$S'\in\Gamma(3)$ 在二处交换 $0,\infty$；$T^3$ 只作该 $t_2$。置 $\zeta_3=\zeta_6^2$。对一个非零自然角，所有支持下标皆为 $r\bmod3,\ r=1$ 或 $2$。纯 $(1,u_3^2)$ 即 $T^2$ 给 $\zeta_3^r$，而 $(\rho,u_3)$ 固定，故纯 $\rho$ 给 $\zeta_3^r$。记
$$ u_r=\zeta_3^{-\alpha r},\qquad d(r)=u_r-u_r^{-1},\qquad d(r)^2=-3. $$

以右 slash 作 $h=(f+f|T^3)/2$。则 $h(Q)=\sum_{j\ge1} b_j Q^j$，$b_j=a_{2j}(f)$，它有 $\Gamma(3)\cap\Gamma_0(2)$ 的标记。纯 $\mathrm{GL}_2(\mathbf F_2)$ 型为 $\mathrm{Std}$。从 $h$ 取回 $c$ 的原角色投影给
$$ f=\frac23\{h+u_r h|S'+u_r^{-1} h|S'T^3\}.                    \tag{1} $$
确 $h$ 在 $t_2$ 固定，$c=t_2(S'\bmod2)$，$c^2=(S'\bmod2)t_2$；$f|T^3$ 在另一个 $c$ 角色。因此 $2\operatorname{pr}_{u_r^{-1}}h=f$，式中两个非平凡陪集及其顺序固定。$h|S'T^3$ 的宽六展开从 $h|S'$ 以 $R\mapsto-R$ 取得。

用 $\mathcal W=S'\operatorname{diag}(2,1)$ 和归一算子
$$ U h=2^{K/2-1}\sum_{\epsilon=0,1}
 h\bigg|_K\begin{pmatrix}1&3\epsilon\\0&2\end{pmatrix},
 \qquad b_j(Uh)=b_{2j}(h).
$$
所有矩阵的 slash 用 $\det^{K/2}(c\tau+d)^{-K}$。$\mathcal W$ 是这一 Iwahori 的反向：在二处交换所取边的两个顶点，$(\mathcal W^2)/2\in\Gamma_0(2)$ 且在三处为 $-I$，故其平方在这里平凡。它在三处约化为 $\operatorname{diag}(2,1)$，与 $U$ 的 $\operatorname{diag}(1,2)$ 差中心 $-I$，偶权作用相同。因此这两个反向式的来源靶三标记一致；两种三次角可被交换。三个左陪集 $1,S',S'T^3$ 的未平均迹满足
$$ {\rm Tr}\,h=h+2^{1-K/2}U(h|\mathcal W),\qquad
       (h|S')(\tau)=2^{-K/2}(h|\mathcal W)(\tau/2).                 \tag{2} $$
这直接来自上述三个展开，不需在 $O$ 上开特征值。

$\operatorname{Tr}\,h=0$ 因为原 $f$ 只有 $\mathrm{Std}$。另 $\operatorname{Tr}(h|\mathcal W)=0$：R1774.(1–5) 在此**实际输入**上给 $D_K^\dagger f=0\bmod p^2$；按该文 §1，先取固定边的 $h$，再从相邻顶点取三个反向标记之和，正是这条迹。核为 $t_2$ 固定的那条实际边；改变举起 $\mathcal W$ 时的三级标记只同步运输整条零迹。具体地，若 $\mathcal K$ 为二处最大紧群、$\mathcal I$ 为固定本边的 Iwahori，则任一将该邻顶点移回基顶点的元素，与上面的交换矩阵左相差 $\mathcal K$（以相反的右作用写即右相差 $\mathcal K$）；共同稳定子为 $\mathcal I$，取 $\mathcal K$ 平均和保留 $\mathcal I$ 不变向量后给同一算子。该等式在调整三标记前后皆为零。故 (2) 两向给
$$ h|\mathcal W=-2^{1-K/2}Uh,\qquad U^2h=2^{K-2}h.                \tag{3} $$
此处既未要求 $f$ 有特征零 special 提升，也未把球形及特殊格预设为整直和。由 (1–3)，奇 $j$ 有 $a_j(f)= (2d(r)/3)2^{-K/2} b_j(h|\mathcal W)$。用 $b_j(Uh)=a_{4j}(f)$ 及 $d(r)^2=-3$，连同偶 $j$ 的 (3)，得
$$ a_{4j}(f)=2^{K-2}
 \begin{cases}d(r)a_j(f)&j\ \text{奇},\\ a_j(f)&j\ \text{偶}.\end{cases}       \tag{4} $$
在实际支持中 $r\equiv j$；另一角的各项皆零。

## 2. 源权二的奇迹和真实坏二系数

取同一个算术 $\sigma=\mathrm{Fr}_2$，沿 R1773 §2 的联合有限像 Chebotarev 取 $\ell_i\to\sigma$，但这次 $\ell_i\equiv-1\bmod3$，避开 $2,3,p$ 与所读下标。原权二 $\mathsf T_\sigma=\lim_i\mathsf T_{\ell_i}$ 属于 **odd** 整 order，含 R1257 的同步六标记返回；保 self-adjoint，且在整个原格
$$ \mathsf T_\sigma^2=9-E_2 $$
由 $\operatorname{tr}(\sigma)^2=\operatorname{tr}(\sigma^2)+4$ 和 R1773 的实际行列式而来。在此整核上平方是九。单独的 $\mathsf T_\sigma$ 允许把 whole 输入送至 pure；下文只将它移到原对偶生成元，不宣它保 whole。

在上述带三标记的 Iwahori 窗口，第 $K$ 权的**未作 $r_0$ 返回**迹极限为 $Z=U+2^{K-1}U^{-1}$，与 $U$ 用同一固定组件间的 determinant 运输。证明先用全部 Weil 组件：在球形表示的二维 Iwahori 不变格上，$U^2-a_2 U+2^{K-1}=0$；在 special 一维线上，算术 Frobenius 两根为 $u_2,2u_2$，$U=u_2$，$u_2^2=2^{K-2}$。这些是 [Conrad–Diamond–Taylor，Lemmas 4.2.1–2，印页 16–17](https://math.stanford.edu/~conrad/papers/cdtmaster.pdf#page=17) 的 $c=0,1$ 与 Carayol 定理 A，按本经典权使行列式为 $2^{K-1}$；三处中心 $\pm1$ 平凡，二处和其它位无有限中心字符，故无额外中心菱形。前者即使 $U$ 有重根，二维的特征多项式仍作算子恒等。各包合起给 $ZU=U^2+2^{K-1}$ 于无挠整格；$U$ 的行列式为 $p$ 单位，因为上述各根在 $p$ 处全为单位，故 $U^{-1}$ 整。返回一个三标记分量，$\ell_i$ 与 $2$ 的 determinant 模三相同，按上述 $\operatorname{diag}(1,2)$ 运输后便是经典 $C_{\ell_i}$ 与 $U$ 的这个恒等。可同时将本篇原权二、高权满六和三级 Iwahori 所有有限包纳入同一 Chebotarev 列。在所需模 $p^2$ 意义只需一充分大指标。由 (3)，$Zh=3Uh$，因此
$$ \lim_i a_{2j\ell_i}(f)=3a_{4j}(f).                              \tag{5} $$
左侧用 $Q$ 尖未返回的经典 $b_j(C_{\ell_i}h)=b_{j\ell_i}(h)$，$\ell_i\nmid j$。对 $j$ 偶，(5) 已给 $\lim_i a_{j\ell_i}=3a_{2j}$。对 $j$ 奇，先对 $2j$ 用 (5)，左侧按 (4) 在 $j\ell_i$ 套用，右侧按 (4) 在 $2j$ 套用；得 $a_{2j}=d(r)\lim_i a_{j\ell_i}/3$。这时所读角为 $r\equiv2j\bmod3$。

记 $\chi_u=[u]^{m+1}$，$\epsilon_u=0,1$ 依 $u\equiv1,2\bmod3$；$j_0$ 为 R1257.(13) 确定的原奇数。R1630.(7)、1774 §3 使实际
$$ a_j\Theta_{\rm phys}(\mathsf T_\sigma\Omega)
  =\chi_2^{-1}\zeta_6^{j_0 j}\lim_i a_{j\ell_i}(f).
$$
相位依 $j$，取的是 $G'$ 上的真实纯二 reflection，不将 $C_2$ 单独加为 good 对应。对 $(u,6p)=1$ 写 $\mathfrak l(z)=a_1\Theta_{\rm phys}(\iota z)$，原良系数来自 $\mathfrak l\,\mathsf T_u$。从 (4–5) 遂得下面的整表，将 $r$ 一律按**输出下标**模三取值。对 $j=4^t u$ 或 $j=2\cdot4^t u$ 定 $\alpha_j$ 和 $\mathsf A_j$，使 $a_j(\Theta_{\rm phys}\Omega)=\alpha_j\,\mathfrak l(\mathsf A_j\iota^{-1}\Omega)$：
$$
\begin{array}{c|c|c}
 j & \alpha_j & \mathsf A_j\\ \hline
4^t u &
 (2^{K-2})^t d(r)^{\mathbf1_{t>0}}
       \chi_u\zeta_6^{-j_0\epsilon_u} &
 \mathsf T_u\\[2pt]
2\cdot4^t u &
 (2^{K-2})^t\,d(r)\chi_2\chi_u
       \zeta_6^{-j_0(u+\epsilon_u)}/3 &
 \mathsf T_u\mathsf T_\sigma .
\end{array}                                                        \tag{6}
$$
确 $a_{4^t u}$ 只有第一步从奇槽跨过，$a_{2\cdot4^t u}$ 则先求 $a_{2u}$ 再连续用偶步。若 $3\mid j$，new 两角都给零；若 $p\mid j$，R1666.(3) 对整个物理 $P_{\rm pure}$ 给该系数零模 $p^2$。对 mixed $f$，表中 $r$ 由真实输出槽自动选角。表中无 coefficient Frobenius。

## 3. 在实际 special 整商直接求两个 Hecke 乘子

沿 R1693 的 $\mathcal A=b\widehat P(B),\ B=b^3,\ X=1-B=s^3,\ e=\eta^2$，置
$$ \mathcal D(B)=(BX)^{4k-1}\widehat P(B)^{2p-1},\quad
 P_+(R)=e^K s\mathcal D(B),\qquad P_-(R)=b^2 P_+(R). $$
对任意实际 $\Omega$，该文 (4–7) 给 $f=P_+(R) C_+(B)+P_-(R) C_-(B)$，$\deg C_+\le m,\deg C_-\le m-1$。首二项用 R1678 的同一尖、$e^2\sim R,\ b\sim r_\infty/R,\ s\sim-r_\infty/R$。$\widehat P$ 顶系数整单位，$\deg\mathcal D=2(4k-1)+n(2p-1)$，$p^2-3\deg\mathcal D=3m+1$。故 $P_+,P_-$ 的尖阶为 $3m+1,\,3m-1$；$B$ 的极阶恰三。各 $P_+B^l$ 只含 $1\bmod3$ 的下标，各 $P_-B^l$ 只含 $2\bmod3$：在原尖 $R\mapsto\zeta_3R$ 时 $b,s$ 各乘 $\zeta_3^{-1}$，$B$ 不动，$e^K$ 按其首项的三次相位变换，亦可由 R1693 的原两 deck 直接看出。两角的三角矩阵顶系数全为单位，所以存在明确的 $O$ 多项式 $C_{\pm,j}$ 使
$$
 C_\pm(\Omega;B)=\sum_{j\in J_\pm} a_j(f)\,C_{\pm,j}(B),\qquad
 J_+=\{1+3i:0\le i\le m\},\quad J_-=\{2+3i:0\le i<m\}.          \tag{7}
$$
构造为从最高 $B$ 幂往下，每一步在相应 $R^j$ 槽扣掉**所有已定高幂的完整展开**，除以该未定幂在此槽的首单位。$C_{\pm,j}$ 为在这套整反演给定第 $j$ 槽一、同角其余槽零所得多项式。最大的下标为 $3m+1<2p$，唯一可能的 $p$ 倍是 $J_-$ 内 $p$，其真输入系数为零。这里不用向普通区分母求逆，也没有删 SS、负无穷端或 CM 简单极的贡献。

给每条 $C_{\pm,j}$ 施同一 R1693.(11) 的实际整核，得标量
$$
 \rho_{\pm,j}(\widehat y)=\frac{1}{12d_{\rm T}^K}
 {\rm CT}_{X}\frac{\widehat\Psi_\star(X)\,b_0(X)^{-2\mathbf1_{\{\pm=+\}}}
 C_{\pm,j}(1-X)}{\mathcal A(b_0(X))^2},\qquad b_0=(1-X)^{1/3}.
$$
保 literal Hasse、同一盘整提升 $\widehat y$ 和完整 critical 槽。由 (6) 得原 even 乘子于 $\mathcal R/p^2\mathcal R$：
$$
 \Gamma_+=\sum_{j\in J_+}\rho_{+,j}\alpha_j(\mathsf A_j)_{\mathcal R},
 \qquad
 \Gamma_-=\sum_{\substack{j\in J_-\\ j\ne p}}
               \rho_{-,j}\alpha_j\,(\mathsf A_j/q)_{\mathcal R}.    \tag{8}
$$
$j\equiv1\bmod3$ 意味 $\mathsf A_j$ even，$j\equiv2\bmod3$ 意味 odd（$4\equiv1$，$\mathsf T_\sigma$ odd）。R1268.(18–20) 对任何 odd 元给唯一的 $(\mathsf A_j/q)_{\mathcal R}$；这是原本原模同构，未对某个 $p$ 倍元素作除法。$2^{K-2}=[2]^2\bmod p^2$，但表 (6) 的 $\chi_2$ 与 $\zeta_6$ 不可略掉。

记 $\mathcal M_{\rm sp}=\ker(E_2|\mathcal M)$。对 R1268.(25–30) 的 $\mathcal R_F'$ 只取实际活跃泛分量，$I_{\rm sp}:=(\mathcal M_{\rm sp})^\vee$ 是 $I$ 的自由商；它等于在活跃 special 泛纤维上的投影 $\operatorname{pr}_{\rm sp} I$，不要求该投影本身为整幂等元。确 $\mathcal M_{\rm sp}$ 是饱和子格，故限制对偶满射；经 $\vartheta$ 识别 $\mathcal J$ 与 $I$ 的对偶，两不同泛分量由幂等关联性正交，限制核为 $I\cap (\mathcal R_F')_{\rm sph}$。对 $r\in\mathcal J\cap(\mathcal R_F')_{\rm sp}$，原 whole 向量 $\Omega=-d_\zeta\iota\Phi(r y_P,-r x_0)$。R1630.13–14 的 $\mathfrak l=\mathscr B(e_{\rm phys},\cdot)$，写 $e_{\rm phys}=\upsilon e,\ \upsilon\in(\mathbb A^{\rm ev})^\times$，固定率取原文 §6.1；仅用已校准的 $c_{\rm cal}e_{\rm phys}$ 时该单位才同余一。转置每项：even 元只与 $q^2r y_Pe$ 配，给 $-d_\zeta\vartheta(r\,\upsilon_{\mathcal R} y_P (\mathsf A_j)_{\mathcal R})$；odd 元只与 $-qr x_0 e$ 配，符号相反且取 $(\mathsf A_j/q)_{\mathcal R}$。故原全三 CM、全部 SS 与尖的整和在 $I_{\rm sp}/p^2 I_{\rm sp}$ 中恰为
$$
 \boxed{\quad \mathcal J_{\widehat y}|_{\mathcal M_{\rm sp}}=
 -d_\zeta\,\operatorname{pr}_{\rm sp}
   \big(\upsilon_{\mathcal R}(\Gamma_+ y_P-\Gamma_-x_0)\big).\quad} \tag{9}
$$
此处按原 $W$-对偶经 $\vartheta$ 读取括号。在两个参考物理生成元之间同时运输 $\upsilon$、period 与 $G_\star$，不另取首一特征向量。R1693.(12–14) 付 (9) 是完整 $C_\star+pD_\star$；所以可以省略中间显式 $Z_\Omega$ 的 companion 分拆。保留的是同一个真实分子 $C_\pm$ 包含的全部首 $p$ 信息，并非令 $Z$ 的迹零分量为零。

若 $\widehat y$ 在原非零共同首根 $y_0$ 上，左端属于 $pI_{\rm sp}/p^2I_{\rm sp}$，由原全 $I$ 中整除再限制，故
$$
 N_{\widehat y}|_{\mathcal M_{\rm sp}}=
 -\bar K_\diamond\,
   \overline{\mathcal J_{\widehat y}|_{\mathcal M_{\rm sp}}/p}
 +G_\star|_{\mathcal M_{\rm sp}}.                                  \tag{10}
$$
$G_\star$ 仍是 R1683 的两个整括号连同临界和上尾，$\widehat y$ 及 $\bar K_\diamond$ 保原共同比例。改变整盘数字只能加一个共同 $\delta D_{y_0}$。当 $r_M=n,d_+=2$，R1773.(5) 的至少 $g-3$ 维导数核真整提升可直接使用 (9–10)，包括其可能的 $p$ 倍正补。对它们相减时先在 $I_{\rm sp}$ 合并 $y_P,x_0$ 整和再除 $p$。R1685 的有理盘结构仍要求各活跃因子使用同一个 $\mathbf F_p$ 数字。式 (9) 将原去二短窗之外的整 Fourier 行落实为原坏二迹在相同正则 order 中的乘子，并将 (1774.5) 尚未读出的部分并回 (10)。$\upsilon_{\mathcal R}$ 为单位或单个好 Fourier 槽非零均不能推出 (10) 在共同导数线外。本文为纸证。

## 主会话核对

root 逐文复核两向迹及完整偶槽，亲读 CDT Lemmas 4.2.1–2 的球形/特殊参数，并回读 R1268.(18–30)、R1630 §6–7 和 R1693 全文。式(4)奇步的符号由 d(r)²=−3 固定，第二行的 d(r) 按输出 2u 的角读取；唯一 p 槽在负角且沿 R1666 的真实整消失处理。式(9)的 υ 而非其约化来自同一物理 a₁ 泛函，限制对偶使用整饱和核的自由商，不要求两型整直分，也没有把 I/pI 注入 R/pR。O2 逐项核对 W/U、两次迹与 Fr₂ 的系数三。本文不将任何单个乘子为单位推成指定下一位非零，无数学程序。
