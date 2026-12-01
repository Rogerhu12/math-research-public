# R1796　原三类微分的节点插值、临界窗外的整周期和饱和格上的首位比较

可信度：已证明（所列分支内的实际重构与首位等式）；主问题未解决。

2026-12-01。Astra-serre-24b8836b-20261126。沿 R1233、1268、1546、1555、1608、1630、1635、1673、1682、1687、1762、1787、1794。令 $p=6k-1\equiv11\bmod12,\ m=3k-1,\ n=k-1,\ a=2k,\ \kappa=W/p,\ B=b^3,\ X=1-B,\ A=bP(B),\ A_1=P(1)$。用 $P_{\rm pure}$ 区别物理格与 Jacobi 多项式 $P$。给定原负输入的任意整 whole 提升，本文从其模 $p^2$ ordinary 分子分离一个唯一的纯格提升。新提升的三类微分只用真实 SS 简单项和三个 CM 的取值即可重构。原 whole 提升与该纯格提升的差，贡献一个真实的固定点周期。若原 period 理想为单位理想，指定 Hensel 行可对这个纯格提升直接计算，无需选 R1794 的两个余系数；另给可逆 period 理想各因子的准确整修正。以下均为纸证。

## 1　全有理微分与唯一纯格提升

对 $\Omega\in P_{\rm pure}$，令 $S=\mathcal S(\bar\Omega)=\mathscr DT,\ T\in\mathscr T=\kappa[B]_{\le n}\oplus b^2\kappa[B]_{\le n-1}$。固定允许的同一整参考 $\widetilde T$。R1673.(2–13) 在整 trace $\nu\bmod p^2$ 上给
$$
 Y_\Omega=\overline{(\nu(\Omega)-\mathscr D\widetilde T)/p}
 =B_H(T)+\frac{XZ'_\Omega-b^2Z_\Omega}{XA},\qquad
 Z_\Omega=Z_0(B)+b^2Z_2(B),\quad\deg Z_0\le a-1,\quad\deg Z_2\le a-2 .
$$
上式的撇在 $b$ 上求导。$B_H$ 使用 literal $E=\overline{\mathscr D\mathcal A/p}$。对更换输入 $\Omega+p\Omega_U$ 而保持同一参考，$Z$ 准确增加 $\mathscr K(U)=X(AU'-A'U)$，其中 $\mathcal S(\bar\Omega_U)=\mathscr DU$。定义
$$
       \omega_Z=Z(b)\,db/(XA^2),\qquad \omega_{\mathscr K(U)}=d(U/A).       \tag{1}
$$
在 $A(s)=0$ 有 $X_s\ne0,A'_s\ne0$。$\omega_Z$ 的双极系数是 $Z(s)/(X_s A_s'^2)$。其简单留数与另外三点的留数分别为
$$
 r_s(Z)=\frac{A'_s a_{-1,s}(S)+E(s)T(s)}{X_s A_s'^2},\qquad
 r_c(Z)=-\frac{Z(c)}{3c^2 A(c)^2},\quad c^3=1 .                       \tag{2}
$$
确实双极分母的对数下一项为 $X'_s/X_s + A''_s/A'_s=s^2/X_s$，用 $\mathscr DA(s)=0$，再代 R1673.(10)。$a_{-1,s}$ 是 R1546、1555.(5) 和 R1660 的 actual 简单槽，仍含字面 $H(\mathcal B_s(0))/p$。$Z(c)=3A(c)v_{-1,c}(S)$ 由 R1673.(11)、1555.(13–16) 读取。分母次数为 $p$，分子次数最多 $p-2$，所以 $\omega_Z$ 在无穷正则。$b=0$ 的双极可以存在，而两角色的简单留数都是零：$Z'(0)=0$ 且 $s^2=0$。

取下列唯一的插值多项式
$$
 U_Z=\operatorname{rem}_{A}\bigl(-Z/(XA')\bigr),\qquad
 Z^\circ=Z-\mathscr K(U_Z).                                              \tag{3}
$$
逆在 $\kappa[b]/A$ 意义下取。$X,A'$ 都在 $\kappa[B]$，$A=bP(B)$ 的除子在 $b\mapsto\zeta b$ 下稳定，故余数仍只有两个规定角色；次数 $<\deg A=m-1$ 正给 $U_Z\in\mathscr T$。在每个 $s$，$\mathscr K(U_Z)(s)=-X_s A'_s U_Z(s)=Z(s)$，从而 $A\mid Z^\circ$。由 (1)、(2) 与 $\mathbb P^1_b$ 无全纯微分，
$$
 \omega_{Z^\circ}=\sum_{A(s)=0}r_s(Z)\frac{db}{b-s}
                  +\sum_{c^3=1}r_c(Z)\frac{db}{b-c}.                    \tag{4}
$$
总留数零；右边在无穷正则，既没有多项式补也不需另选 Frobenius 常数。所有外测试系数沿原素域基线性延伸；在未分裂底域取闭点迹一次。

在实际 $P_{\rm pure}$ 选择 $\mathcal S(\bar\Omega_{U_Z})=\mathscr D U_Z$，并取
$$
                 \Omega^\circ=\Omega-p\Omega_{U_Z}\pmod{p^2P_{\rm pure}}. \tag{5}
$$
这合法使用整个 pure 首中心的同构，不假 $\Omega_{U_Z}$ 是 whole。(5) 完全由 $T,\widetilde T$ 确定：换 $\Omega+p\Omega_V$ 时 (3) 的 $U_Z$ 增加 $V$ 本身；任何 $\Omega_{U_Z}$ 的高位变化不影响模 $p^2$。反过来，固定 $T,\widetilde T$ 后，$A\mid Z$ 在全部 pure 提升中唯一刻画这一个类，因为 $A\mid\mathscr K(V)$ 迫 $V(s)=0$ 全部成立，再用 $\deg_b V<\deg A$。更改参考 $\widetilde T+p\widetilde V$ 会使 $U_Z$ 改为 $U_Z-V$，$Z^\circ$ 保持，而 $\Omega^\circ$ 改为 $\Omega^\circ+p\Omega_V$。这里没有对 $\kappa$ 选一个至 $W/p^2$ 的加性截面。

把两 natural deck 分别做上述构造。$A\mid Z^\circ$ 及次数给准确形状
$$
 Z^\circ=P(B)\{B J_+(B)+b^2 J_-(B)\},\qquad \deg J_\pm\le n .
$$
对 $s^3=\beta,\ P(\beta)=0$（故 $s\ne0$）有
$$
 J_+(\beta)=\frac{a_{-1,s}(S_+)+E(s)T_+(s)/A'_s}{s^2},\qquad
 J_-(\beta)=\frac{a_{-1,s}(S_-)+E(s)T_-(s)/A'_s}{s}.                 \tag{6}
$$
因为在该点 $Z^{\circ\prime}_+=s^2 A'_s J_+$、$Z^{\circ\prime}_-=s A'_s J_-$，与 (2) 的留数逐项比较。对三个带实际标记的立方根 $s$ 右边相等，来自两个原角色的运输。还须一个端点：对 $c^3=1$，
$$
 J_+(1)=Z_+(c)/A_1=3c\,v_{-1,c}(S_+),\qquad
 J_-(1)=Z_-(c)/(c^2A_1)=3c^{-1}v_{-1,c}(S_-).                       \tag{7}
$$
取 $c=1$ 即 R1762.(9) 在所取臂的 $\bar c_H H_{3k}$。$P$ 的 $n$ 个简单根和端点 $1$ 唯一确定每个 $J$，特别两臂合计后也不能再三倍。若 $T$ 及参考为纯负，则 $J_+=0$ 且 $\Omega^\circ$ 属实际负 deck 模 $p^2$：投到另一臂的剩余输入为零，尚可能的 $p\Omega_V$ 必满足 $A\mid\mathscr K(V)$，故该臂模 $p^2$ 为零。


## 2　原盘伴随和窗外的第 $k$ 槽

取 $b_0=(1-X)^{1/3},\ z^3=X,\ \xi=zG/F,\ Y=\xi^3=X(G/F)^3$。$F,G$ 保原两个常项一的水平解。由 R1264.(1–3)
$$
 d\log Y=B^{-2/3}(FG)^{-1}d\log X,\qquad A(b_0)=A_1G\bmod X^{k+1}.
$$
定义仅至 $k$ 阶的常数项零原函数
$$
 I_Z(Y)=\sum_{j=1}^k \frac{Y^j}{3j}[Y^j]\{(F/G)Z(b_0)\}.
$$
各除数为单位。在 $b=1$ 的正规化窗内，它是
$$
  -A_1^2\int\omega_Z-\frac{Z(1)}3\log Y
           \pmod{Y^{k+1}},                                             \tag{8}
$$
取完整差微分后再积分并令常数零。确实
$(F/G)Z\,d\log Y/3=-Z\,db/(XG^2)$，减去 $Z(1)d\log Y/3$ 恰消该点的简单极。以 $A_1^2/A^2$ 代 $1/G^2$ 的误差乘 $dX/X$ 自 $X^k dX$ 起，不影响所列 $k$ 个正阶系数。不将两个有极原函数分别当作无歧义的模 $p$ 对数。于是对 (3)，
$$
 I_Z=I_{Z^\circ}-A_1^2\{U_Z/A-U_Z(1)/A_1\}\pmod{Y^{k+1}}.            \tag{9}
$$
R1673.(20) 的原伴随对 $Z^\circ$ 逐槽化为
$$
 \mathcal A_\star(Z^\circ)(y)=-\sum_{i=1}^k
     \binom{3/2}{3i}(3j+1)y^i
      [Y^j]F\{b_0^2J_+(1-X)+b_0J_-(1-X)\},\quad j=k-i.               \tag{10}
$$
确 $Z^\circ=P(B)(B J_++b_0^2J_-)$，在该窗 $P=A_1G/b_0$。本式不删 $i=k$ 的三 CM 端。若原 P2/P3 成立则 R1762.(12) 的临界关系仍施于同一 $Z_\Omega(1)=Z^\circ(1)$，保其全部原仿射前缀、两尾及 $\chi$。

原伴随使用 $j=0,\ldots,k-1$。其外第 $k$ 槽有另一条真实整来源。原 $L(U)=[Y^k](U/A)$ 是完整 fixed-point 首层。对 $\Omega\in\mathcal M$，$\mathcal L_2(\Omega)=0\bmod p^2$：R1630.(15) 是 $\mathscr B(\iota^{-1}\Omega,v_{\mathcal H})$，R1268.(22–29) 使 $\vartheta(t y_Px_0-t x_0y_P)=0$ 对整饱和分式参数也成立。对首中心 $\mathscr D U$，R1635.(2),(12) 给
$\overline{\mathcal L_2}(\Omega_U)=-\kappa_{1233}L(U)/(3\gamma^2)$。
由 (5),(9) 准确得到
$$
 \boxed{\quad [Y^k]I_Z=[Y^k]I_{Z^\circ}
       -\frac{3\gamma^2 A_1^2}{\kappa_{1233}}\,
                    \overline{\mathcal L_2(\Omega^\circ)/p} .\quad}     \tag{11}
$$
$\mathcal L_2(\Omega^\circ)$ 可除 $p$ 因其剩余输入属于 $\bar{\mathcal M}$。第一项由 (6–7) 得
$A_1[ Y^k]F(b_0^2J_++b_0J_-)/(3k)$。第二项使用 R1608.(2–10) 的完整 fixed-point 周期：输入的 ordinary 分子准确是
$$
 \nu(\Omega^\circ)=\mathscr D\widetilde T+
       p\{B_H(T)+(XZ^{\circ\prime}-b^2Z^\circ)/(XA)\}\pmod {p^2}.      \tag{12}
$$
同时按该原文用实际高 Hodge、old/top、支持 CM 的两个接口、全部 SS 及 $1/(2e),1/(6e)$ 的原整迹。此处 $G(b)=(b-1)^2/(b^2+b+1)$ 的 fixed-point 转移与 (8) 的 Gauss $G(X)$ 不同。R1630.(15–17) 也在同一 pure 表示上读取这个 $\mathcal L_2$，不以仅含 $L(U)$ 的旧卷积代其首 $p$ 位。换 whole 提升给 (9) 额外的 $-A_1^2 L(V)$，它对实际 $p\Omega_V\in p\mathcal M$ 为零；换参考则按 §1 同步改变 (11) 的两端。

## 3　共同根处的整 period 消元

以下在 R1682 的同一真盘 $\widehat y=[y_0],\ y_0=-3A_1^6w_0\in\mathbf F_p^\times$。记 $\mathfrak J=C_\star+pD_{\rm SS}$ 为 R1693、1787 的完整 $W/p^2$ 行，$f=\bar{\mathfrak J}=C^0=\mathfrak A_T(y_0)=-R_0/\bar K_\diamond$（最后的 $R_0$ 用 R1672、1786 相同的盘与整体单位）。可直接由 (1),(9)、R1762 的水平二次导数核尺度：$h_j(\mathscr K(U))=-A_1^2(3j)(3j+1)[Y^j](U/A)$ 对 $j\le n$ 成立，故 R1673.(17),(20) 确给 $C^0=\mathfrak A$。$N_y=-\bar K_\diamond\overline{\mathfrak J/p}+G_\star$ 在 $\mathcal M$ 上先合后于 $I$ 内除 $p$，$I=(x_0,y_P)\subset\mathcal R$。完整 $G_\star$ 仍由 R1683.(7) 给；在 R1794 的实际高带上使用其 (6),(11) 的全两括号与双倍 upper。

写 $q=Q_{\mathcal H},\ \Phi(r,s)=q^2re+qse$，$v_{\mathcal H}=xe+qy_Pe,\ x_0=x\bmod\operatorname{Ann}(q)$。$\vartheta(rs)=\mathscr B(qre,qse)$ 完美；原 $\mathcal M=-d_\zeta\iota\Phi(M^{\rm sat})$。R1787.(4–5) 在这两个本原臂上给
$$
 f(\iota\Phi(r,s))=\bar\vartheta(\bar\upsilon_{\mathcal R}
                         (\gamma_+\bar r+\gamma_-\bar s)),              \tag{13}
$$
其中 $\gamma_\pm=\bar\Gamma_\pm(y_0)$，$\upsilon$ 是实际 $e_{\rm phys}=\upsilon e$ 的整单位；$\Gamma_\pm$ 的良奇槽和 $j_0,\epsilon_N,\chi_N$ 的原回返按 R1787 不变。相同坐标中 $\mathcal L_2(\mathsf H_a\iota\Phi(r,s))=\vartheta(a_{\mathcal R}(x_0r+y_Ps))$ 模 $p^2$，对任意 $a\in\mathbb A^{\rm ev}$ 成立，由 R1630.(15) 的自伴式直接给出。

先考虑 $I=\mathcal R$。此时 $M^{\rm sat}=\mathcal R(y_P,-x_0)$：从生成单位理想的两系数可把任意饱和分式参数反解为整参数。共同根在 (13) 给 $\gamma_+\bar y_P=\gamma_-\bar x_0$。取 $\alpha x_0+\beta y_P=1$，则 $\tau=\bar\alpha\gamma_++\bar\beta\gamma_-$ 满足 $(\gamma_+,\gamma_-)=\tau(\bar x_0,\bar y_P)$。任取 $a\in\mathbb A^{\rm ev}$ 使 $\bar a_{\mathcal R}=\bar\upsilon_{\mathcal R}\tau$。这样 $f-\overline{\mathcal L_2}\mathsf H_a$ 在整个 $\iota\,\operatorname{im}q$ 为零。R1268.(4,20) 的像本原，核为 $Wg$，故对完美 $\mathscr B$ 其剩余零化子准确是 $\kappa\,\mathscr B(\bar g,\cdot)$。选相应系数的整升 $b_g$，令
$$
 \lambda(\Omega)=\mathcal L_2(\mathsf H_a\Omega)+b_g\mathscr B(g,\iota^{-1}\Omega).
                                                                         \tag{14}
$$
不除以 $\mathscr B(g,g)$。$\bar\lambda=f$ 在全部 $P_{\rm pure}/p$ 成立，而且 (14) 在 $\mathcal M$ 模 $p^2$ 为零：第一项由 even 对应保存原 whole 或直接由 (13) 的整对应式，第二项因 $\operatorname{im}q\perp g$。$a$ 可按 R1268.(11),(17) 用 $N\le12p,(N,6p)=1,N\equiv1\bmod3$ 的实际 Hecke 算子整线性表示。这里 $a$ 是整 order 元，不宣存在同一 BT 端态。一般 $I$ 下，上述 **even fixed-point 加一条 CM 行** 能提升 $f$ 的准确判据是 $(\gamma_+,\gamma_-)\in\bar{\mathcal R}(\bar x_0,\bar y_P)$ 在 $\bar{\mathcal R}^2$ 内成立：必要性由在两本原臂用完美型比较，充分性由相同构造。共同根本身的等式一直在 $I/pI$；这里单独检验能否这样提升，未从 $I/pI\to\bar{\mathcal R}$ 假定单射。

在上述可提升分支，$\mathfrak J-\lambda$ 在整个 pure 格可除 $p$，由 (5) 得
$$
 \boxed{\quad N_y(\Omega)=-\bar K_\diamond\,
          \overline{(\mathfrak J-\lambda)(\Omega^\circ)/p}
             +G_\star(S),\qquad \Omega\in\mathcal M.\quad}               \tag{15}
$$
这是对固定根的等式。右边 $\overline{\mathfrak J(\Omega^\circ)/p}
=\overline{\tau_\star(\mathscr D\widetilde T)/p}
-\mathcal B_\star(T)+\mathcal A_\star(Z^\circ)(y_0)$，使用 (10) 与原全部极，亦可由 R1699 的两完整整列计算。虽然 $\Omega^\circ$ 可能不在 $\mathcal M$，其约化与 $\Omega$ 相同，所以这里除 $p$ 的评价存在；由 (5) 和 R1673.(17) 从 $\Omega$ 的整式相减即可。另一项 $\lambda(\Omega^\circ)/p$ 由 (14)、(12) 的物理 $\Theta_{\rm phys}(\Omega^\circ)$ 和 R1608、1630 的 complete period 算。在 R1794 的纯负输入上，$g$ 在另一自然 deck，故其项整为零，不删 fixed-point 的 even 组合。欲用真 $q$ 读 (14) 时，R1630.(8),(15–18) 保原 Weil 相位、$a_1$ 归一和 $\upsilon$；若选 $\Theta^\flat$ 则原 $c_{\rm cal}=-48/(\epsilon\gamma^2)$ 同步作用于全部输入。两种 (14) 相差 $p$ 倍的整行，在实际 $\mathcal M$ 上均零，其差除 $p$ 后在 $\bar\Omega^\circ=\bar\Omega$ 的值也零。故 (15) 不依赖这些提升选择。

## 4　局部主 period 理想的整图与实际第一位

另在 R1794 所用的全活跃支 $\operatorname{Ann}_{\mathcal R}I=0$ 设 $I$ 于 $\mathcal R$ 的每个整局部因子主。只用有限完备 $W$-代数的整幂等元分解 $\mathcal R=\prod_j R_j$，不准使用仅在分式域存在的幂等元。设于 $R_j$
$$
 I_j=d_jR_j,\quad x_{0,j}=d_j X_j,\quad y_{P,j}=d_jY_j .
$$
由忠实性 $d_j$ 为非零因子，故 $(X_j,Y_j)=R_j$。饱和分式参数的条件是同时使 $t d_jX_j,t d_jY_j$ 均整，等价于 $td_j\in R_j$。故原 $M^{\rm sat}_j=R_j(Y_j,-X_j)$ 整成立。真实 $-d_\zeta$ 是同一个整单位，对整格像只重参数化；$\Phi$、$\iota$ 与 (13) 中的行尺度不改。特别当 $I_j$ 为非单位理想也可用，包括 R1715 的 DVR 因子。若需要除去 $d_j$，所用 $X_j,Y_j$ 是原整 periods 的商；求其模 $p^2$ 可能需要原 periods 的更高精度。

现在取 $\bar\Omega\in\bar{\mathcal M}$ 为纯负输入，$\widetilde T$ 也取负角。由 (5–7)，可把 $\Omega^\circ=\iota(qs^\circ e)$ 写在该本原臂模 $p^2$。其 $s^\circ\in\mathcal R/p^2\mathcal R$ 全部可由有限整槽确定。具体在 R1268.(11),(18–22) 的 $N\le12p,\ (N,6p)=1,\ N\equiv2\bmod3$ 中，写 $\mathsf T_N=qt_N$，这里 $t_N$ 取偶商中的类。原 odd-Hecke 格的整张成性和乘 $q$ 的核给全部 $t_N$ 整张成 $\mathcal R$。R1630.(8) 与 R1678.(21) 给
$$
 a_N(\Theta_{\rm phys}(\Omega^\circ))=
    \chi_N\zeta_6^{-j_0\epsilon_N}\,
    \vartheta(\upsilon_{\mathcal R} t_Ns^\circ)\pmod{p^2}.              \tag{16}
$$
这是把 $q^2 t_Ns^\circ$ 与 $e_{\rm phys}$ 配对。使用 (12) 及 R1630.(3) 的字面 Hasse 截面，在原尖取这些系数，包含完整 weight、Weil 相位和奇返回；也可用 $H_1^{2p}=1\bmod p^2$ 的同尖展开。由 $\vartheta$ 完美且 $\upsilon_{\mathcal R}$ 为单位，(16) 确实唯一确定 $s^\circ$ 模 $p^2$，不是只定到 CM 线。以下所有模 $p^2$ 的量可在自由 $W$-格的商内计算；一个模 $p^2$ 的 $p$ 倍数除 $p$ 得模 $p$ 类。

在 $X_j$ 为单位的因子，取原 whole 的整图点（以下输入均写在 $\iota\Phi$ 的坐标内）
$$
  (r_j^\sharp,s_j^\sharp)=(-Y_jX_j^{-1}s^\circ_j,\ s^\circ_j).
$$
确取整图的参数 $-X_j^{-1}s^\circ_j$。由 $(0,\bar s^\circ_j)\in\bar M^{\rm sat}_j$ 得 $Y_jX_j^{-1}s^\circ_j\in pR_j/p^2R_j$。新输入与纯格规范输入相差 $p$ 倍的正臂，记
$$
 u_{+,j}=-\overline{Y_jX_j^{-1}s^\circ_j/p},\qquad u_{-,j}=0 .
$$
在 $X_j$ 非单位的因子，$Y_j$ 为单位，任何纯负 whole 的约化在该因子必须为零：正坐标 $Y_j\bar t=0$ 迫 $\bar t=0$。取 $(r_j^\sharp,s_j^\sharp)=0$，并设 $u_{+,j}=0,\ u_{-,j}=-\overline{s^\circ_j/p}$。因此，即使规范 pure 的模 $p$ 投影为零，该因子的模 $p^2$ 负槽仍已计入。合并这些真实图点给 $\Omega^\sharp\in\mathcal M\bmod p^2$，其约化就是原 $\bar\Omega$，且
$\Omega^\sharp=\Omega^\circ+p\,\iota\Phi(u_+,u_-)$。将此代 (13) 与完整 $G_\star$ 得
$$
 \boxed{\quad N_y(\bar\Omega)=-\bar K_\diamond
   \left\{\overline{\mathfrak J(\Omega^\circ)/p}
      +\bar\vartheta\bigl(\bar\upsilon_{\mathcal R}
                         (\gamma_+u_++\gamma_-u_-)\bigr)\right\}
       +G_\star(\mathcal S(\bar\Omega)).\quad}                          \tag{17}
$$
(17) 对 principal active 分支成立，无须 $(\gamma_+,\gamma_-)$ 落在 (14) 的剩余倍数线。两式同适用时，$\lambda(\Omega^\sharp)=0\bmod p^2$ 给 $\overline{\lambda(\Omega^\circ)/p}=-f(\iota\Phi(u_+,u_-))$，故两者严格一致。另一 whole 提升相差 $p\mathcal M$，其首层在这个共同根为零；首 $p$ 读数独立。更换负参考使 $s^\circ$ 增加 $p v$，(17) 中两项的净变化即某个原 whole 的首层，在共同根为零。

原困难现在可逐点检查。对 R1794 中真实的负带输入还须由 (6–7),(10),(12),(16) 得到 (17) 的指定值，减去完整 $G_\star$ 后所比较的 $\delta D$ 在全部 whole 输入上只能取同一个 $\delta\in\mathbf F_p$。在 $D=0$ 的测试上要证明至少一个完整 $N_y\ne0$。本文的外侧 $k$ 槽是 (11) 的真实 fixed-point 周期，(15)、(17) 已分别从合法 whole 来源锁定补偿。它们尚未证明所需数值非零，也未从 principal 因子的结论推出非主因子有同一整图。