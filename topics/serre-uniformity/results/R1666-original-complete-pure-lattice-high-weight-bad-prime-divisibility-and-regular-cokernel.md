# R1666　全纯格输入的高权坏后整除、物理高度二输出与负余商的全点公式

2026-12-01。保持 R1664 的 $p=6k-1\equiv11\bmod12,\ p>37,\ n=k-1,\ a=2k,\ m=3k-1$、宽六尖 $R=q^{1/6}$、$B=b^3,\ X=1-B=s^3$、$\mathcal A=b\widehat P(B),\ A=\bar{\mathcal A}=bP(B)$ 及全部外系数的线性约定。原输入格记作 $P_{\rm pure}$，避免同 Jacobi 多项式混淆。记 $S=\mathcal S(\bar\Omega)=\mathscr DT$、$\Sigma=\{t:A(t)=0\}$、$Y=(\nu_{\rm ord}(\Omega)-\mathscr D\widetilde T)/p\bmod p$，$\mathfrak K_\Omega=[b^{p-1}]\operatorname{Pol}_\infty(X^aAY)$。$\ell_H(T)$ 与 $e_H(T)$ 始终是 R1611.(25) 的字面 Hasse 两行。$j_\Omega=e^4s\nu_{\rm ord}/\mathcal A,\ j_b=e^4b,\ j_\Omega^{\rm hi}=H_1^2j_\Omega$。该高权级数是 R1630.(4) 的实际 $\Theta_{\rm phys}$ 在指定整尖的同一个整体单位倍（含 $1/12$）；权为 $2p+2$。这里的 $U_p$ 保系数，只抽 $R^{pi}$ 的下标。

## 一、沿实际节点同时选取两张 Honda 标记

需要的是 R1546.(9) 的 $\vartheta_t^{p+1}$，不用另一个旧参数 $W_t=\pi_0/z_t$。公式 R1611.(32) 的左端是物理普通分子的 $b-t$ 二阶极系数，右边的 $X_t,A'_t,\mu_t^{-1}T(t)$ 也均在既定物理框中。故可在原节点用同一相容标记计算；不能将另一条 level 线的坐标和本条的商靶拼接。

具体步骤如下。取 R1459 与 R1477 §1 的原带 Weil 值和 connected line 的 full node。R1459 的实际正规化子在 $(\text{line},\text{Weil branch})$ 上传递：$\mathbf F_{p^2}^\times$ 传递于有理线，固定给定线的标量给平方 determinant，固定它的半线性反射给 $-1$；因 $p\equiv3\bmod4$ 补齐所有 $\mathbf F_p^\times$。若原接口未在所需轴，取这个**实际**作用同步运输两个挠点、其指定商、六层标记、源靶、$\Omega$ 与 Hodge 微分。Moore 常数随 determinant 变，其 $(p-1)$ 次幂保持一。两侧比较均在这个同一搬运的图，原有限迹与共同分歧因子按 R1459 一同搬回；不只是改变分支方程中字母的名字。

在这个图取实际源的 Honda 标记 $\iota_0:\widehat E_0\simeq\mathcal F_0$，固定二级系数 $\kappa_H=1$，靶取 **$\iota_0^{(p)}$**。原 [HT 札记](../notes/2026-11-29-original-Honda-quotient-target-and-Hodge-frame.md) (HT.1,3–7,19) 是这一条线的商范数、真实 marked 同构和形变参数；在闭点相对 Frobenius 正是 $T\mapsto T^p$。令 $y$ 是未改的该线 level 参数。HT.19 给 $t_{\rm H}+y^{p-1}\in\varpi^{p-1}p^{p-1}\mathscr R$，而 R1477.(9) 已把这条 raw 同余付到原 full 环的 $\mathfrak m^{p^2(p-1)}$。R1477 §1/§4 中同一接口 $W=y^2=\pi_0\alpha^2$；R1546.(6),(8) 正以 $q=\varpi\alpha$、$qw=\varpi$ 读取它，故在这个实际标准框
$$
 t_{\rm H}=-q^{p-1}+O(q^{p^2(p-1)}),\qquad \vartheta_t=-1 .
$$
换该有理线的一个非零有理生成元只改 $q$ 的首因子为 $\mathbf F_p^\times$，其 $(p-1)$ 次幂为一。物理 $b=\mathcal B_t(t_{\rm H})$、$\omega_{\rm phys}=\Lambda_t(t_{\rm H})\omega_H$ 及 $u=\tau_t q^2L_t^{-2}$ 继续取 R1546.(10–11) 的**真实**单位；特别不置 $\tau_t,B_{1,t},\Lambda_t(0)$ 为一，不改 $H(\mathcal B_t(0))/p$。

若必须比较两套 $\kappa_H=1$ 的源、靶 Honda 形式坐标，设其剩余线性项分别为 $a_s,a_t$。在闭残纤维以每套 $[p]$ 的首个非零项 $T^{p^2}$ 比较同构，得 $a_s^{p^2-1}=a_t^{p^2-1}=1$。靶 Honda Hasse 形变坐标的首变换因子为 $a_t^{1-p}$（由两框的 $T^p$ Hasse 系数或 HT.§6），源 level 参数的首变换因子为 $a_s$。于是首系数 $\vartheta$ 的变换因子为 $(a_sa_t)^{1-p}$；其 $(p+1)$ 次幂为一。高阶形式坐标项不影响这个首项。若在整标记还区别 $\sigma(\tilde a)$ 与 $\tilde a^p$，HT.§6 的该比为整单位且剩余为一；本段只读取剩余首项。一般非标准 $\kappa_H$ 则必须按 HT.26 先运回，不能把其 $\vartheta$ 裸代标准 $\Delta_H=1-t_{\rm H}^{p+1}+\cdots$。因此，对 R1611/R1664 同一个实际读取，
$$
             \boxed{\quad\vartheta_t^{p+1}=1\quad(t\in\Sigma).\quad}      \tag{1}
$$
该计算未将 R1212 旧参数的 $\tau$ 与 R1546 的 $\tau_t$ 认同。特别 (1) 包含 $b=0$ 及所有内部 SS，并保持 $t^p$ 的节点置换，无外系数 Frobenius。

## 二、一个原整正则生成元及整格上的全部好 Hecke

R1664.(4) 与 (1) 先给
$$
 \overline{U_pj_\Omega^{\rm hi}/p}
       =\xi^{-1}(\mathfrak K_\Omega-\ell_H(T))\,j_b,                  \tag{2}
$$
故仍有一个可能的实际尖标量，没有从极部消失径直删掉它。

现在逐项用 R1560.(6–13)。在完整未分歧 DVR $W$ 上，原 Hecke order $\mathbb A$ 和原 Lie 格有整同构 $\mathbb A\xrightarrow{\sim}\Lambda_{\rm Lie},\ u\mapsto ue$。原 $\iota=\mathcal D h:\Lambda_{\rm Lie}\to P_{\rm pure}$ 也是整同构，给 $\iota\mathsf T_N=\mathsf H_N\iota$；$\iota$ 将同质正侧送到 $P_+$。R1560.(10) 在 $W$ 上成立：
$$
 P_{\rm pure}=\sum_{1\le N\le12p,\ (N,6p)=1}W\mathsf H_N\iota(e).
$$
特别没有取泛纤维迹后再无证地对格饱和。R1560.(11–12) 的 $\Omega_*\in P_+/p^2P_+$ 是具有指定 ordinary 分子 $\widetilde T_e+p\widetilde{\mathcal R}_e$ 的真实全局提升。可取任一同质整 lift；该篇 (13) 给 $\iota^{-1}\Omega_*=u e$，$u\in1+p\mathbb A^{\rm ev}$ 是整单位。因 $\mathbb A$ 交换，
$$
 P_{\rm pure}=\sum_{1\le N\le12p,\ (N,6p)=1}W\mathsf H_N\Omega_* .
$$
这个构造只需要一个原生成元；从别的 pure lift 改以 $p\Omega'$ 时，R1664 的首 $p$ 读数已在原格内证明不变。

对 $\Omega_*$ 的齐次正侧，$T\in\mathbf k[B]_{\le n}$，取同齐次 $\widetilde T$。R1560.(1),(4–5),(11) 的实际正分子及 proper 余项（含三个 CM）均在 $b\mathbf k(B)$ 角色，故 $Y=bR_1(B)$。这也可用整 $\mu_3$ 投影与 $p\ne3$ 核验。于是 $X^aAY$ 属 $b^2\mathbf k(B)$，其无穷多项式部分的每个非零指数均为 $2\bmod3$。因 $p-1\equiv1\bmod3$，有 $\mathfrak K_{\Omega_*}=0$。R1611.(25–27) 对这个正 $T$ 给 $\ell_H(T)=0$。故 (2) 给 $U_pj_{\Omega_*}^{\rm hi}\equiv0\bmod p^2$。

还须逐个运回实际 Hecke。R1630.(6–7) 是原 full-six 源、靶标记、物理 Hodge scaling、同一实际 $\Theta_{\rm phys}$ 上的整模 $p^2$ 等式
$$
 j^{\rm hi}_{\mathsf H_N\Omega}
   =\chi_N^{-1} r_0^{\epsilon_N} C_{N,2p+2}\,j_\Omega^{\rm hi} \pmod {p^2}.
$$
这里只需证明全部实际尖展开的 \(p\) 倍系数为零模 \(p^2\) 这一性质被真实对应保持，不从首系数公式推断完整标量交换。先付源的范围：R918 §§2–3 的原 graph 曲线只有一个宽六尖；固定 Weil 组件的 full-six 曲线有十二个宽六尖，fine 到 graph 的有效次数为十二。因此原几何 graph 群在这些尖传递，而且尖处不分歧。R1630.(5) 的实际截面先取同一 graph/new 角色，其它 Weil 组件按原完整标记运输。故 \(\Omega_*\) 的其它实际尖展开只差 \(R\mapsto\zeta_6^uR\) 和固定 Hodge 单位；刚证的全部 \(p\) 倍系数零在每个源尖成立。这一论证不把 good Fermat cover 本身当作 full \(\Gamma(6)\) 曲线。

对素数 \(\ell\nmid6p\)，逐个取真实 Tate 商。étale 的 \(\ell\) 个商可令 \(R_a=\zeta_\ell^aR^{1/\ell}\)，\(0\le a<\ell\)，作为同一 transported 六标记展开 \(F_{\rm et}(R_a)\) 的输入。因六在模 \(\ell\) 可逆，可以按原核重标这些分支且令 \(R_a^\ell=R\)；所运六基是同一个 \((P',\ell Q')\)，不随 \(a\) 改变。有限和只保留源下标被 \(\ell\) 整除的项，因此输出 \(R^{pj}\) 只读取 \(a_{\ell pj}(F_{\rm et})\)。另一个 \(\mu_\ell\) 商给固定单位倍的 \(F_{\rm mult}(R^\ell)\)；若输出 \(R^{pj}\) 有此项，其源下标为 \(pj/\ell\)，因 \(\ell\ne p\) 也被 \(p\) 整除。两个 tame 六基变换 \(\operatorname{diag}(1,\ell)\)、\(\operatorname{diag}(\ell,1)\) 相差 \(\operatorname{diag}(\ell,\ell^{-1})=\pm I\bmod6\)；权 \(2p+2\) 为偶，不引入遗漏的标记因子。另选六次根仅乘固定根相位的各次幂，仍不改所读下标的 \(p\) 整除。所有 Hodge 乘子及回程系数 \(\ell^{2p+1}\) 在这里都是固定整单位，有限迹没有除分支数。

于是每个输出实际尖的 \(p\) 倍系数仍在 \(p^2\)，包括改变 Weil 组件后的展开。互素乘法及原素数幂递推保此性质，遂推广到 R1560.(10) 所需全部 \(N\)。最后指定尖的 odd return 是 \(R\mapsto\zeta_6^{j_0}R\)，\(j_0\in\{1,3,5\}\) 仍取 R1257 的实际值；逐系数有 \(U_p r_\zeta=r_{\zeta^p}U_p\)，且 \(\chi_N^{-1}\) 为整单位。因此对每一个 \(\mathsf H_N\Omega_*\)，\(U_pj^{\rm hi}\equiv0\bmod p^2\) 真实成立。按上述**实际**生成式，
$$
 \boxed{\quad U_pj_\Omega^{\rm hi}\in p^2\mathcal O[[R]]
              \quad(\Omega\in P_{\rm pure}),\qquad
             \mathfrak K_\Omega=\ell_H(T).\quad}                      \tag{3}
$$
正则生成元及 odd 对应仅用于整个 $P_{\rm pure}$ 的恒等式。之后可以限制回 $\mathcal M$，不宣称 $\mathcal M$ 自身由这些 odd 对应生成。

## 三、实际低权读取及负余商的逐点公式

R1664.(3) 中现有 $Z_T=\mathcal JT$。再用 R1611.(27)，得到同一物理高度二函数上的全部读数
$$
 \boxed{\quad
 \frac{\overline{U_pj_\Omega/p}}{j_b}
   =\xi^{-1}\!\left(\ell_H(T)-e_H(T)-
             \frac{(\mathcal JT)(\xi s)}{A(\xi s)}\right)
   =2\xi^{-1}\frac{\mathcal W_2(\mathscr DT)(\xi s)}{A(\xi s)} .
 \quad}                                                              \tag{4}
$$
$U_p$ 是线性的，$\mathcal W_2(S)=\operatorname{Car}^{\rm lin}_b(\mathcal V_p S)$。若从绝对 Cartier 写出 (4)，在输出还原 $\sigma$ 会在 $b$ 函数上出现 $\xi s$、在节点出现 $t^p$，不会把 $T$ 的外部系数再次 Frobenius。高权系数全消与低权坏后系数有非零 SS 留数可以同时成立。

尤其对原负 $S_-$ 写 R1555 与 R1560 的 proper 主部函数 $\mathcal R_{\rm PP}(S_-)$，在 $t\in\Sigma$ 的全部两项记 $d_{-2,t}$、$d_{-1,t}$，在 $c^3=1$ 的单极记 $v_{-1,c}$；这些是实际物理 $b$ 参数的值。$Y-\mathcal R_{\rm PP}$ 是既定多项式格的一个向量。对负输入，其原一维 regular 商 $\kappa_{\rm pol}$ 由
$\mathfrak c(L)=[B^{a-1}]X^a PL=[b^{p-1}]X^a A L$ 读取；正多项式块对此系数为零。R1560.(17) 若取原基的系数 Teich 提升，与本篇 $\mathscr D\widetilde T$ 的差属于 $p\widetilde V$，除 $p$ 后属于 $\ker\mathfrak c$。在负侧这是由 $\mathscr D(b^2B^i)$ 的原整基；正侧 $\mathscr D$ 的整三角对角 $-9(i+1/2)^2$ 全是单位。因此相同的 $\kappa_{\rm pol}$ 适用。

置唯一指定的多项式测试
$$
 D_{\rm tail}(b)=\sum_{j\ge p}[b^j](X^a A)b^{j-p}
       =b^2\sum_{i=0}^n [B^{a+i}](X^aP)\,B^i .
$$
$X^a A$ 的次数为 $p+m$。在无穷展开，$[b^{p-1}]\operatorname{Pol}_\infty((X^a A)/(b-t))=D_{\rm tail}(t)$，与 $t$ 微分得双极权 $D_{\rm tail}'(t)$，不多负号。这是完整 proper 有理函数，故无其它未定多项式。由 (3) 得
$$
 \boxed{\quad
 \kappa_{\rm pol}(S_-)=\ell_H(T)
 -\sum_{t\in\Sigma}\{d_{-1,t}D_{\rm tail}(t)+d_{-2,t}D_{\rm tail}'(t)\}
 -\sum_{c^3=1}v_{-1,c}D_{\rm tail}(c).
 \quad}                                                               \tag{5}
$$
这给 R1560.(20–21) 的同一个实际余商一条直接式。各高 Hodge jet、字面 $H(b_0)/p$ 和三个 CM 有限项仍出现在各原 $d_{-1},d_{-2},v_{-1}$ 中；不是以未标记的正规差替它们。(5) 可代入 R1651/1660 同一 SS 收缩的 $D_{\rm tail}$ 方向。其余测试的有限部、无穷尖项和 $I/pI$ 中的饱和比较仍须独立付款。

对原 $r=[H^{-3}]_{<k}+u_1B^k+u_2B^{k+1}$ 可取 $T=N_r(1-B)$ 的实际 pure lift 施 (4)。所有这些输入仍须通过原 $r$ 的 P2 与同一 $\chi\ne0$ 的全 P3；(3) 在 P3 线外也成立。全文为纸证，包含母自配对约化为零的分支。
