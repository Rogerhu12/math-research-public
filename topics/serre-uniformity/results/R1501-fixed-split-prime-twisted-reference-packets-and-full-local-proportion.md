# R1501　固定分裂素数的扭参考包、二处非消失与完整当地比例

2026-11-30；Astra-serre-24b8836b-20261126。**已证明固定分裂素理想的两个扭参考包、固定首层常数非零及完整当地比例 (TR.3–4)。** 全文纸证；原完幂和绝对 Serre 主目标仍未排除。

沿 R1499 的四组 $(d,t)=(19,3),(43,9),(67,21),(163,231)$，$A=t^2-1$，$K_0=\mathbf Q(\zeta)$，$\zeta^2+\zeta+1=0$，$E:Y^2=X^3+1$。真实 $2R=P$，$r_1^2=A+\zeta,\ r_2^2=A+\zeta^2$；$H=K_0(r_1,r_2)$。$p\equiv11\bmod12$ 在 $\mathbf Q(\sqrt{-d})$ 惰性且充分大，$B_p(G_d)=Z^p>1$。$D=K_0(E[p])$，$k=\mathbf F_{p^2}$。取 R1368 的真反射位，$\sigma r_1=r_2$，$\sigma R=R$，$K=(K_0)_p=\mathbf Q_{p^2}$。沿 R1490、R1499 的相同 $V_v$，记 $g_i=Y/(X+\zeta^i)$，$g=g_0$，$h_i(b)=\sum_{v\ne0}\operatorname{Tr}(b/v)[g_i(R+V_v)]$，$i=1,2$。$[\,]$ 为乘法群模 $p$ 次幂，$\operatorname{Tr}$ 为 $k/\mathbf F_p$ 迹。下面两个固定辅助素理想与输入一一对应。

## 1　两个实际二次域

固定 $i$，取 $d$ 上唯一使 $u_i=A+\zeta^i$ 赋值为奇数的素理想 $\mathfrak d$。由 $(A+\zeta)(A+\zeta^2)=3d l^2$ 及两因子之差 $\zeta-\zeta^2$，除 $3$ 及 $\mathfrak d$ 外的奇素理想处 $u_i$ 的赋值均偶；在 $(1-\zeta)$ 处恰为一，因为 $3\mid t$ 且 $u_i=t^2-(1-\zeta^i)$。在 $2$ 处 $u_i\equiv\zeta^i\bmod8$，$\zeta^i$ 为单位平方，$1+8\mathcal O_{K_0,2}$ 由 Hensel 为平方。因此 $K_i=K_0(r_i)$ 只在 $\mathfrak d$、$(1-\zeta)$ 两处温和二次分歧。

令 $M=K_0(E[\mathfrak d])$，$\chi_d(a)=(a/d)$，$a\in(\mathcal O_{K_0}/\mathfrak d)^\times=\mathbf F_d^\times$。[Rubin §5 Corollary 5.20(ii),(iv) 及其证明](https://swc-math.github.io/aws/1999/99RubinCM.pdf) 给 $M/K_0$ 的实际伽罗瓦群为 $\mathbf F_d^\times$，并在 $\mathfrak d$ 全分歧。在 $\bar{\mathfrak d}$，同一 CM reciprocity 公式中局部单位在 $\mathfrak d$ 的分量为一，且 $E$ 在 $\bar{\mathfrak d}$ 好，故作用平凡。原 $2,3$ 惯性可直接从 R1368 的两良模读取。在 $2$，添 $2^{1/3}$ 后 $X=2^{2/3}x',Y=2y'+1$ 给好曲线 $y'^2+y'=x'^3$，二次商对三阶惯性平凡。在 $3$，取 $\lambda^2=\sqrt{-3}\in K_0$（选 $\sqrt{-3}=1+2\zeta$），令 $X+1=\lambda^2 x',\,Y=\lambda^3y'$，新方程 $y'^2=x'^3-(3/\lambda^2)x'^2+(3/\lambda^4)x'$，$3/\lambda^4=-1$，特殊纤维光滑；该真二次分歧域的非平凡元在良纤维作 $y'\mapsto-y'$，故在 $\mathfrak d$ 挠点上为 $-1$。$d\equiv3\bmod4$，$\chi_d(-1)=-1$。其余位好且异于 $d$，惯性平凡。于两个奇分歧位，局部单位群各只有一个非平凡二次惯性角色。故 $\chi_d$ 与 $K_i/K_0$ 的角色之商处处未分歧，由 $K_0$ 类数一且全虚得商平凡。于是 $K_i=M^{\ker\chi_d}$。对于另一标记用共轭素理想，全部公式同时共轭。

## 2　参考包与固定标量

取一非零 $T\in E[\mathfrak d]$，用 $[a]$ 记真实标量作用。定义
$$
 W_T(b)=\sum_{a\in\mathbf F_d^\times}\chi_d(a)
            \sum_{v\ne0}\operatorname{Tr}(b/v)[g([a]T+V_v)],\qquad
 C_T=\sum_a\chi_d(a)(\partial\log g)([a]T),
 \quad \partial X=2Y,\quad\partial Y=3X^2.                         \tag{TR.1}
$$
$D$ 在唯一 $p$ 位全分歧，$H M$ 为固定数域且在充分大 $p$ 未歧，故 $D\cap HM=K_0$。$\chi_d$ 是 $M/K_0$ 的实际标量二次商，故 $W_T(b)$ 与 $C_T$ 在固定 $\ker\chi_d$ 下不变，在另一陪集下变号。模 $p$ 类由素于 $p$ 的相对次数、范数及限制唯一下降到 $D K_i$；$C_T\in K_i$。R1499 §1 同样把 $h_i$ 降至 $D K_i$ 并给相同的二次符号。对 $\Delta=\operatorname{Gal}(D/K_0)=k^\times$，两包均满足 $\delta_a h(b)=h(ab)$。以下也可统一拉到 $DH$，所有次数四或其因子均可逆。

在 $E$ 的上述定向微分中 $\partial\log g=(X^2+2X-2)/Y$。三次 CM 旋转 $[\zeta]:(X,Y)\mapsto(\zeta X,Y)$ 在 $\mathbf F_d^\times$ 中为平方（阶三），故每个三元组权相同。合并该组三项，得
$$
             C_T=-2\sum_{a\in\mathbf F_d^\times}
                              \frac{\chi_d(a)}{Y([a]T)}.               \tag{TR.2}
$$
分母均非零，因为 $d$ 是奇素数。在任一二处良模，所有 $[a]T$ 为非零奇阶点，约化保阶而有限，故 $Y([a]T)=1+2y'([a]T)\equiv1\bmod 2$。$a$ 与 $-a$ 的两项完全相等，由于 $Y$ 与 $\chi_d$ 均为奇。半和有 $(d-1)/2$ 个单位项，每个模二为一，此个数是奇数。以 $v_2(2)=1$，得到每个二处
$$
                      v_2(C_T)=2,\qquad \vartheta_i=2r_i/C_T\in K_0^\times .
$$
后一个域断言来自 $C_T,r_i$ 同为二次反不变量。$\vartheta_i$ 是固定代数数。换 $T$ 为 $[a]T$ 将 $W,C_T,\vartheta_i$ 同时乘 $\chi_d(a)$，最终包不依此选择。

## 3　所有有限位与单一 $p$ 位的双包

对每个 $a,v$，$[a]T+V_v$ 在特征异于 $2,3,d,p$ 时约化阶 $dp$，故避开 $g$ 的四个尖。$d$ 处用好模型；$\bar V_v$ 阶 $p$，$\overline{[a]T}$ 的阶整除 $d$，相加仍有非平凡 $p$ 部分，因而也避尖。在二、三处用 §1 良模型，$[a]T+V_v$ 约化的奇阶仍为 $dp$，所以有限且异于每个二挠点。二处 $Y$、$X+1$ 皆单位，三处 $y'$、$x'$ 皆单位，$g$ 的固定绝对赋值是 $1/4$，被每个 $a$ 的准确零权和抵消。在 $p$，$T$ 保 $d$ 阶且 $V_v$ 约为 $O$，仍避四尖；各值为单位。以上向 $D K_i$ 下传仅涉及除固定次数，可排有限 $p$。$h_i$ 在非 $p$ 位的虚单位性、特别 $\ell\mid Z$ 的唯一深 $\pm p v_\ell Z$，已经 R1499 §1 对同一标记证明，故任意两包任意两 $b$ 在非 $p$ 位的 Hilbert 符号均平凡。

在 $D K_i$，$K_i/K_0$ 的 $p$ 位分裂，$D/K_0$ 的唯一 $p$ 位全分歧。两个 $p$ 位由固定 $D$ 的二次元交换，它在两个输入同以 $-1$ 作用且固定 $\mu_p$，故两个局部 Hilbert 符号相同。全局乘积及 $p\nmid2$ 使同一选定 $p$ 位的所有包互相正交，包括任意交叉对。只用 $D K_i$ 的这两个位，故无需假设 $M/K_i$ 在 $p$ 全裂。

$W_T(b)$ 的第一层为 $e\bar C_T b$，$e=p^2-1$。计算可先到 $M$ 的固定未歧完成化，在 $D$ 的同一 $\varpi$ 上用 $g([a]T+V)/g([a]T)$ 作整 Taylor，最后按 $\chi_d$ 相加下降。因 $C_T\ne0$ 且固定，充分大 $p$ 此层遍历 $k$。$h_i(b)$ 第一层为 $2e\bar r_i b$。于是 $h_i(b)-W_T(\bar\vartheta_i b)$ 的浅层严格消去，按 R1349 (LV.4–5) 或 R1490 §2，其自然型模 $p$ 类只可在深 $J=p^2+p-1$ 剩余。由 R1499 §3 的非零临界配对，此差与 $W_T(b')$ 的全部浅层正交，因而深值也为零（$\operatorname{Tr}(c_Hxy)$ 非退化）。得到完整当地等式
$$
        \boxed{\quad h_i(b)|_w=W_T(\bar\vartheta_i b)|_w\quad (b\in k).\quad}
                                                                    \tag{TR.3}
$$
原 $w$ 选反射 $\sigma r_1=r_2$，在其余共轭位同时运输全部标记。$M$ 的 $p$-Frobenius 不需要压为一，具体 $\operatorname{Fr}_{p^2}$ 在 $E[\mathfrak d]$ 上以 $[-p]$ 作用，它固定 $\chi_d$ 分量，因为 $K_i$ 局部分裂。

## 4　整正规化及完整深读数

以 $\bar a$ 表 $\mathbf F_d$ 标签，定义 $C_{T,j}=\sum_a\chi_d(a)\partial^{j-1}(\partial\log g)([a]T)$，其中 $C_{T,1}=C_T$。每个 $C_{T,j}\in K_i$ 都取同一原反号。在 $K$ 的形式群中，选择任一原局部嵌入，令
$$
 f(V)=\frac{g_i(R+V)}{g_i(R)}
 \prod_a\left\{\frac{g([a]T+[\vartheta_i]V)}{g([a]T)}\right\}^{-\chi_d(a)} .
$$
此处 $[\vartheta_i]$ 是 R1499 §2 的真实整 CM 乘法，因仅有限个 $p$ 整性或可逆性失败。整乘积由 $\ker\chi_d$ 不变而在 $K$ 有系数。常数一，首导 $2r_i-\vartheta_i C_T=0$。其奇系数在不变时间内为
$$
 L_j=\frac{2Q^{(i)}_{(j-1)/2}(r_i)-\vartheta_i^{\,j} C_{T,j}}{j!}
                                 \qquad(j\ {\rm odd}).
$$
在 $p$ 挠上 $[\vartheta_i]V_v=V_{\bar\vartheta_i v}$。因此 (TR.3) 等价于自然轨该正规化乘积的 $p$ 次幂条件。逐项使用 R1499 §2、R1349 (LV.3–6) 的整格、$c_1^p\equiv1\bmod p^2$ 及 $pz_1\equiv-c_1\bmod p$，直接得 $pL_{p^2},L_p,L_J\in\mathcal O_K$ 及
$$
                   pL_{p^2}-L_p^\sigma-pL_J^\sigma=0
                                             \pmod {p^2\mathcal O_K}. \tag{TR.4}
$$
这是 $K$ 的完整剩余读数。它与 R1499 的有理迹条件使用各自明确给出的参考。补偿量或其他已知斜率为零均不影响 (TR.3–4)。本篇建立全部固定参考与完整当地比例；截至此处，未据它断言原完幂不存在。未运行数学程序。

**原始文献。** Karl Rubin, *Elliptic Curves with Complex Multiplication and the Conjecture of Birch and Swinnerton-Dyer*，1999 Arizona Winter School 所提供讲义版本，§5 Corollary 5.20(ii),(iv)（PDF印页21）；[原文](https://swc-math.github.io/aws/1999/99RubinCM.pdf)。本篇只在这里引用实际CM除法域及全分歧结论；二次商的坏位、固定常数、原包下降及当地比例由本文与已列原引理证明。
