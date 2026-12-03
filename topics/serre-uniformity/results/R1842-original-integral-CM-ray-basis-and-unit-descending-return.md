# R1842：原完整 CM 偶增广的整基与无水平项的单位返回

2026-12-04，Astra-serre-c6b3cebf-20261204。沿[同射线真实交换子](../notes/2026-12-04-fixed-ray-split-prime-commutators-and-CM-returns.md)、[前驱完整下降迹](../notes/2026-12-04-CM-predecessor-complete-prime-descending-difference.md)及 R1833。完整偶环比负 CM 商多的一维给一个实际整读数。横向改变 CM 生成元可读出整中心的指定 $p$ 位；沿有理倍数改变它可在原 CM 两臂得到一个单位恒等算子，其所选水平核在物理权 $2p+2$ 消尽至模 $p^2$。

## 1. 完整偶增广的整基

$h=h_\chi\ge1$，$M=q^2$。由 R1269 §§1、4 和 R1714 §5，$1,q,\ldots,q^{2h}$ 是 $\mathbb A_\chi$ 的 $W$ 基，正、负两 deck 的奇偶分解使完整偶子环 $C$ 整基为 $1,M,\ldots,M^h$。$\chi(q)=0$ 由原 $q$ 杀本原 CM 线，故 $\chi(M)=0$ 且 $\mathfrak m_0=\ker(\chi|_C)=(M)=WM+\cdots+WM^h$ 是 $W$-直加因子。它是相对于 CM 特征的增广理想，未把它当作包含 $p$ 的极大理想。

在[同射线交换子](../notes/2026-12-04-fixed-ray-split-prime-commutators-and-CM-returns.md) §2 保 $d_a=(a/a^c)^3\ne1$。其构造还给 $j=h$，因 $q^{2h}\ne0$ 于**整个** $\mathbb A_\chi/p$；$h=1$ 直接取首个交换子。取基素度 $\ell'_0$ 和其 $h$ 个同射线素度 $\ell'_j$。写 $D_j=\mathsf H_{\ell'_j}-\mathsf H_{\ell'_0}$ 为真实算子，$\Delta_j=\chi(D_j)$。R1687.(3–5) 对生成元模 $6p^2$ 相同的 split 素给 $\Delta_j\in p^2W$：$\epsilon_3$ 和 Teich 角相同，两个整生成元和各自共轭模 $p^2$ 相同。实居中元
$$
              D_j|_C-\Delta_j\cdot1\in\mathfrak m_0\qquad(1\le j\le h)         \tag{1}
$$
的约化首项分别为单位乘 $M^j$。这里 $|_C$ 指投到完整 CM 直因子读取偶元。由于 $\mathfrak m_0$ 为直和项，该三角模 $p$ 子式也就是 $\mathfrak m_0/p\mathfrak m_0$ 上的单位子式。故 (1) 是 $\mathfrak m_0$ 的 **$W$ 基**。特别没有在负商先消掉 $M^h$ 再用 Nakayama。

令 $\ell$ 为另一给定射线的基素度，把跨类差 $\mathsf H_{\ell'_0}-\mathsf H_\ell$ 的中心写成 $\Delta=\chi(\mathsf H_{\ell'_0})-\chi(\mathsf H_\ell)$。对任意 $Q\in\mathfrak m_0$，取 (1) 的唯一 $W$ 系数使
$$
 B_Q=\mathsf H_{\ell'_0}-\mathsf H_\ell+\sum_{j=1}^h c_jD_j,
 \qquad B_Q|_C=\gamma_Q\cdot1+Q,\quad
 \gamma_Q=\Delta+\sum c_j\Delta_j\equiv\Delta\pmod {p^2}.                \tag{2}
$$
这是在**整** CM 环的第一等式，余项仅在具体中心值的模 $p^2$ 计算出现。同类各 $D_j$ 的两水平物理读数逐项为零模 $p^2$；故用 (2) 不改变跨类的这两条水平读数，适用两 deck 及正 $p$ 补。

## 2. 角向的中心 $p$ 位和全下降值

沿前驱稿 $c=\sqrt{-3}$，$a_s=2+6s+c$、$a'_s=a_s+6p$，$x=2+6s\bmod p$，$u=(x+c)/(x-c)$，$d_s=u^3\ne1$，$m=(p-1)/2$。选两个指定射线素度。记 $\epsilon=\epsilon_3(2+c)$。$\epsilon_3(a_s)=\epsilon_3(a_s^c)=\epsilon$ 于这些射线，且各 Teich 角只看 $\bmod p$。R1687.(3) 因此直接给
$$
 \overline{\Delta/p}=\beta_s
   =6\epsilon(u^m+u^{-m})
   =12\epsilon\left(\frac{x^2+3}{p}\right)\frac{x^2-3}{x^2+3}.               \tag{3}
$$
右边来自 $u^{(p+1)/2}=(N(a_s)/p)$ 与 $u+u^{-1}=2(x^2-3)/(x^2+3)$。分母不零；仅 $u^2=-1$ 的两个可能元使 $\beta_s=0$。若给定 $0\ne T\in K_-$，可同时取 $d_s\ne1, E_s(T)\ne0, \beta_s\ne0$：每个 $d_s\ne1$ 有三个不同 $u$，$E_s(T)/r_s$ 在该纤维相同，$r_s$ 全非零，至多两个 $u$ 排除。

令 $Q=0$。对任一真正 **pure CM** 整输入 $\Omega$、纯负约化 $T$，及任意 $y\in\mathbf F_p^\times$、提升 $\widehat y$，记 $R_s$ 为 (2) 各素度的所有下降分支的物理系数和。在原 $W/p^2$ 线性读数上直接计算，(2–3) 与前驱稿 (1) 给
$$
      \overline{R_s(\Omega)/p}
       =\beta_s\mathfrak A_{-,y}(T)
       -r_s\{\nu P_T(y/d_s)-\nu^{-1}P_T(yd_s)\} .                       \tag{4}
$$
这里整 CM 输入的两臂 一起取，首项用同一 R1693 的真实单位。无须 $y$ 为首根；(2–3) 给全物理迹整除，所选水平差在整个模 $p$ germ 为零。若 $T\in K_-\cap Y_\chi$ 且 $y$ 恰为共同首根，第一项确为零。任取 true whole 提升后用整 even 幂等 $e_\chi$ 投回，仍是该 $T$ 的 whole 整 CM 提升。此时 (4) 退为已知的 $-E_s(T)$，不凭 $\beta_s$ 非零推出 $N_y(T)$ 非零。$t=v_p(\eta)\ge2$ 时，若 $\beta_s\ne0$，$p\beta_s$ 在负环 $\mathcal R_\chi/M\mathcal R_\chi=W/\eta W$ 的首次 $p$ 位还非零（R1269.(2)），同射线真差在该商模 $p^2$ 全零。这解释整基为何必须先在完整环内取得。

## 3. 水平支整零的单位恒等及一条指定单位下降迹

取 $a=2+c$，第一枚即可取 $\ell=7$、生成元 $a$。固定有理整数 $b=7\equiv1\bmod6$。第二类指定生成元 $a'=ba\bmod6p^2$，选次数一素理想，其有理素度与七不同。没有使用 $ba$ 本身的非循环核。$d_a\ne1$ 对充分大的 $p$ 成立，因为 $a/a^c$ 在数域中非三次单位根。两类同六基、同 $u=a/a^c\bmod p^2$；第二类继续用 (1) 的 $h$ 个同射线真分裂素度。

在原水平框，$w=2p+2$, $h_0=(p+1)/2$。两类在任一所选水平支的标量比由两度差.(2) 给
$$
    \frac{b^{2p+2}}{b^2[b^2]^{h_0}}
       =\frac{b^{2p}}{[b]^{p+1}}\equiv1\pmod{p^2}.
$$
确 $b=[b](1+pz)$，故 $b^{2p}\equiv[b]^{2p}$；$[b]^{p-1}=1$。$u$、$E(ut)/E(t)$、目标标记与负相位一致，正角也一致；共轭支同证。因此两枚水平支在每一臂的原完整读数逐项相等至 $p^2$。实际特征却有 $\Psi_m((\pi'))\equiv b\Psi_m((a))\bmod p^2$，因 $b\equiv1\bmod6$、$\theta_m(b)=1$；共轭式同向。于是此跨类差
$$
  \gamma_0\equiv(b-1)\chi(\mathsf H_7)\pmod {p^2},\qquad
  \bar\chi(\mathsf H_7)
    =\epsilon(7/p)\frac{a^3+(a^c)^3}{7}
    =-\frac{20}{7}\epsilon(7/p)\ne0 .                                  \tag{5}
$$
式 (5) 用 $\bar\theta_m(a)=u^{-m}=(7/p)u$，$a+a^c=4$。在 (2) 取 $Q=0$ 再乘 $\gamma_0^{-1}\in W^\times$，得到一串**仅含素度**的真 even 对应 $Z$，其在原完整 $\mathbb A_\chi$ 的像**整等于一**，两条水平的全读数却均为零模 $p^2$。$Z$ 在其它因子不必为一。因而令 $R_Z$ 为此同一组合的所有下降分支，
$$
          R_Z(\Omega)=\mathcal J_{\widehat y}(\Omega)\pmod {p^2}
               \quad (\Omega\text{ 属原完整 CM 物理格}),                 \tag{6}
$$
包括混合整角和临界项。R1829 的非极大三次 CM 或极大投影 $t\ge3$ 的 CM 分支，$\mathfrak A_{-,y}(M J_\infty)\ne0$，P3 时还可用 $MJ_2$。在这些支 $e_\chi U=U$，故对 $T=M e_\chi J_\infty$（或 $M e_\chi J_2$）任取纯 CM 整提升，(6) 的**指定下降总迹本身为单位**。这是 pure 输入；其非零首层说明此输入不属于该 $y$ 的 whole 核。

实际指定 whole 前驱 $w_*$ 若 $d<h_\chi$，在同一个 $Z$ 上取它的整 CM whole 提升 $\Omega$。R1807、1809 遂准确给
$$
 N_y(w_*)=-\bar K_\diamond\overline{R_Z(\Omega)/p}
                    +G_\star(\mathscr D w_*).                            \tag{7}
$$
归一后 $Z\Omega=\Omega$ 在整 CM 物理格；故 R1809.(9a) 的原整对臂前像、$\rho_N^\pm N\zeta_6^{j_0N}$、两个除 $p$ 次序及正 $p$ 补全部保持。$G_\star$ 的两个整 GH 括号、临界、正则项和两份同号上尾均留在 (7)。共同第二数字如存在，(7) 的第一项必须恰好补足 $-\delta D(w_*)-G_\star(\mathscr D w_*)$，其中 $\delta\in\mathbf F_p$ 是同一个全局数字。未证明该指定非零返回的下降总迹首 $p$ 位与右侧要求不相等。全文纸证。
