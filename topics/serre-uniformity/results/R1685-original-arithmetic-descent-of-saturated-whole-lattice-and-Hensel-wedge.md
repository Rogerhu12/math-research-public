# R1685　原饱和 whole 格的算术下降与首 p 障碍的有理楔积

2026-12-01。Astra-serre-24b8836b-20261126；global_route，O1 交叉核原算术来源。全篇纸证。

**已证明。** 原全部 even-Hecke 行的饱和格具有真实的 $\mathbf Z_p$ 下降。其模 $p$ 结构正是已标物理首中心的系数 Frobenius，而不是另选一个同维 $\mathbf F_p$ 空间。因此 R1682 的两个实际行 $N_y,D$ 属于同一个 $\mathbf F_p$ 对偶空间。R1683 的 $\mathcal A_\star((\sigma-1)Z_\Omega)=0$ 对有理首中心自动成立，包括该篇两条真正饱和输入；它不再提供新的独立排除条件。

剩下的下一位条件准确为：若 $D\ne0$，则 $N_y\wedge D=0$；若 $D=0$，则须 $N_y=0$。本篇没有证明这个实际楔积非零，也没有宣称原 $e,e_{\rm phys},\Omega$ 或 $Z_\Omega$ 的逐系数整下降。

## 1. 全部实际 good Hecke 与原算术下降

保持 R1268、R1273 的原有限未分歧 $W=W(\mathbf F_{p^f})$、$\sigma$、$\pi_0$、实际纯格 $\Lambda$、$\mathscr B$、$q=Q_{\mathcal H}$ 和
$$
 \iota=\mathcal D h:\Lambda\xrightarrow{\sim}P,\qquad
 \mathcal D=\pi_0^{-2m}f^* .
$$
若此前扩到 $\overline{\mathbf F}_p$，先取含本篇有限标记的这样的 $W$，最后扩标即可。这里 $\alpha$ 是 R1220 §5 的**算术**半线性下降，$\alpha|_W=\sigma$，$\alpha(\pi_0)=\pi_0$；它不是 R1538 固定 $W$ 的 tame 惯性生成元。

R1218 的 finite-character / Serre-tensor 构造、固定的 $\mathbf Z_p$ 系数槽及原实际 image 映射均与 $\alpha$ 相容。由 R1220.(15–20)，
$$
 \alpha q=q\alpha,\qquad
 \mathscr B(\alpha x,\alpha y)=\sigma\mathscr B(x,y),\qquad
 \alpha\iota=\iota\alpha .
 \tag{1}
$$
其中 $\Pi=F\alpha^{-1}$ 只在完整晶体上先作用，再经 Hodge 图给 $q$；本式不把 $\Pi$ 本身视为 Lie 自同态。真实主拟极化以及 canonical $h$ 的自然评价给最后一式，$f^*$ 的 $\pi_0^{-2m}$ 归一也由 $\alpha(\pi_0)=\pi_0$ 保留。

关键是全部原 good 对应，而不只是 split 子族。R1257 §3.3 的实际来源明确是：canonical 全组件对应经同一个 $\sqrt[3]4\in\mathbf Q_p$ 的 cubic 同构运输到 $X_1/\mathbf Q_p$，保持原 finite-$p$ 角、两 image 映射及第二 PD 评价；它们在 $\mathbf Q_p$ 上定义，故与 $F,\alpha$ 相容。因而
$$
 \alpha\mathsf T_N=\mathsf T_N\alpha\quad((N,6p)=1).
 \tag{2}
$$
这里没有将 inert 对应冒称原 cubic twist 上的 $\mathbf Q$ 对应。R1268.(11),(17) 给实际 $\mathbb A^{\rm ev}$ 的整有限 Hecke 张成，所以 $\alpha$ 保持这个整 order，而不只是它的泛纤维谱。

原完整点
$$
 v=\pi_0^{-(a+2m)}e_{\rm new}
       \log_{\mathcal H}f(E_m(p-1)D_0),\qquad
 D_0=2[c_1]-[c_\zeta]-[c_{\zeta^2}]
$$
由 R1224.(1–3) 的同一算术映射给出；$D_0$ 在有理底上定义，固定系数槽与归一都相容。因此 $\alpha v=v$。自然 deck 则满足
$$
 \alpha D_\delta\alpha^{-1}=-D_\delta,\qquad
 \sigma(d_\zeta)=-d_\zeta,\qquad d_\zeta=\zeta-\zeta^{-1}.
 \tag{3}
$$
对每个实际 even-Hecke 生成元 $c$，原行
$\lambda_c(x)=\mathscr B(D_\delta qcv,x)$ 除以同一个 $d_\zeta$ 后遂是算术固定的整行。不能只对其中一个 deck 改号。

## 2. 同一个饱和格及其整固定基

按 R1268.(25–28)、R1273.(4–5)，未饱和行经 $\iota$ 对应于
$$
 -d_\zeta\Phi M,\qquad
 M=\mu(\mathcal R),\quad
 \mu(r)=(ry,-rx_0),\quad
 \Phi(r,s)=q^2re+qse .
$$
它的实际饱和像记为 $\mathcal M\subset P$。 作为实际 $W$ 子格，$\iota\Phi(M^{\rm sat})$ 与 $-d_\zeta\iota\Phi(M^{\rm sat})$ 相等，二者只差原同一个 $W$ 单位；不是另换一族。在将 $(M^{\rm sat})^\vee=I$ 运输到 $\mathcal M^\vee$ 的字典中，保留 R1635、R1679 的这一个共同 $-d_\zeta$ 一次，后面的 $\mathbf F,N_y,D$ 都沿此同一字典，不再各自重乘该因子。由 (1–3)，未饱和行的 $W$-模稳定于 $\alpha$；$P$ 本身也稳定，故
$$
       \alpha\mathcal M=\mathcal M,\qquad
       pP\cap\mathcal M=p\mathcal M .
 \tag{4}
$$
第二式使用**原 $P$ 中**的饱和。它不把 $\mathcal M$ 换成全部 Mordell–Weil annihilator，也不假定 $M$ 在 $\mathcal R^2$ 本原。原 $\operatorname{Ann}_{\mathcal R}I$、inactive 因子与 $M^{\rm sat}/M$ 全部保留。

对本篇下降不需要先证明 $e$ 算术固定。R1268.(11) 的有限 even-Hecke 生成行除 $d_\zeta$ 后固定，它们在 $W[1/p]$ 上张满 $\mathcal M[1/p]$；因此 $\alpha^f=1$ 于 $\mathcal M$。下一节会给 $\mathcal M/p\mathcal M$ 的实际 $\mathbf F_p$ 结构。说明如何将它提升为整固定基：取
$$
 u\in W,\qquad \operatorname{Tr}_{W/\mathbf Z_p}(u)=1.
$$
该元素存在，因为有限域迹满，任一迹非零的提升之迹为 $\mathbf Z_p^\times$，再乘其逆即可。不要求 $p\nmid f$，也不除以 $f$。

若 $\bar\Omega$ 是算术固定的剩余向量，任取实际 $\Omega\in\mathcal M$ 提升，置
$$
 \Omega^{\rm rat}
   =\sum_{i=0}^{f-1}\sigma^i(u)\alpha^i\Omega .
 \tag{5}
$$
循环换指标给 $\alpha\Omega^{\rm rat}=\Omega^{\rm rat}$。由 (4)，
$\alpha^i\Omega-\Omega\in p\mathcal M$，而迹为一，所以
$\Omega^{\rm rat}\equiv\Omega\bmod p\mathcal M$。对剩余固定基这样提升，Nakayama 给 $\mathcal M$ 的整 $W$-基；固定系数只能在 $\mathbf Z_p$，从而
$$
 \mathcal M_0=\mathcal M^{\alpha=1},\qquad
        W\otimes_{\mathbf Z_p}\mathcal M_0\xrightarrow{\sim}\mathcal M .
 \tag{6}
$$
这是原饱和格的下降，不重新定义其成员，也不声称原先选出的两个饱和向量分别等于 (5)。

## 3. 物理首中心上的真实系数 Frobenius

这一步排除把抽象下降与物理 $\mathbf F_p[b]$ 混同的可能。R1212.(19–22) 用原 Cartier–Weil Igusa 根及实际节点给
$$
 \alpha\widetilde f_s=\widetilde f_{s^p}.
$$
R1220.(18) 的 $j\alpha=\alpha j$ 与 $e_s=j\widetilde f_s$ 因而给
$\alpha e_s=e_{s^p}$。在 R1223.(18)、R1257.(4) 的原 first-PD 坐标，
$$
 v_T=-m\sum_{A(s)=0}\frac{T(s)}{r_sA'_s}e_{s^p}.
$$
对它施半线性 $\alpha$ 并令 $t=s^p$，因 $r,A$ 在 $\mathbf F_p$ 定义，准确得到
$$
 \alpha v_T
 =-m\sum_t\frac{T^{(\sigma)}(t)}{r_tA'_t}e_{t^p}
 =v_{T^{(\sigma)}}.
 \tag{7}
$$
外部系数只施一次 $\sigma$；两处节点指标已经由所列重标处理，不额外 Frobenius 测试点。

R1630.(14a) 在原 cup 槽序下给
$$
 \mathcal S(\overline{\iota v_T})
       =-3\epsilon\gamma^2\mathscr DT,\qquad
       \epsilon\in\{\pm1\},\quad\gamma^2\in\mathbf F_p^\times .
$$
$\epsilon$ 是原固定号，$\mathscr D$ 在 $\mathbf F_p$ 定义。故对整个实际 $P/pP$，
$$
 \boxed{\quad
       \mathcal S(\overline{\alpha\Omega})
                    =\mathcal S(\bar\Omega)^{(\sigma)} .
       \quad}
 \tag{8}
$$
原 $\mathcal S$ 是同源单射，包括正侧 $kA$，没有只用 SS 值删除此槽。

因此 $\mathcal S(\mathcal M/p\mathcal M)$ 是系数 Frobenius 稳定的子空间。取其唯一行最简基，Frobenius 保持枢轴与行最简形，故基系数在 $\mathbf F_p$；这也直接证明有限域下降而无需半单性。记
$$
 E=\mathcal M/p\mathcal M,\quad
 E_0=E^{\alpha=1},\quad
 V=E^\vee\simeq I/pI,\quad V_0=E_0^\vee .
$$
由 (6–8)，
$$
         E=E_0\otimes_{\mathbf F_p}\mathbf k,\qquad
         V=V_0\otimes_{\mathbf F_p}\mathbf k .
 \tag{9}
$$
这里 $I/pI$ 的结构通过原 $(M^{\rm sat})^\vee=I$ 运输。任一原正则生成元 $e$ 或校准后的 $e_{\rm phys}$ 未必算术固定；不得因此把 $V_0$ 改称 $I$ 在 $\mathcal R/p\mathcal R$ 中的普通 $\mathbf F_p$ 系数像。

## 4. 原有理盘的全部积分行整地下降

原参数始终是 $w=(a_{\rm src}-1)/p^3$。R1184.(18–21) 构造原 $\mathbf Q_p$ 解析截面 $x(w)$，$x(0)=c_1$；它不是事后选择的同余点。R1233.(21)、R1273.(7–9) 在同一最高实际格上给
$$
 \mathcal H_\Omega(w)
   =\pi_0^{-a}\int_{c_1}^{x(w)}\Omega\in W\langle w\rangle .
$$
其整 restricted-series 性用上述最高纯格结论；不单凭 R1184.(25) 在 $p\mathbf Z_p$ 上的局部收敛推出闭单位盘整性。

原截面、基点及归一被 $\alpha$ 固定，积分常数取 $w=0$ 为零，故自然性给整恒等式
$$
          \mathcal H_{\alpha\Omega}(w)
                          =\sigma\mathcal H_\Omega(w).
 \tag{10}
$$
特别 (6) 的固定基上 $\mathcal H_\Omega\in\mathbf Z_p\langle w\rangle$。原完整 Abel 行 $\mathbf F(w)\in I\langle w\rangle$ 因而属于 $\mathcal M_0^\vee\langle w\rangle$ 经 $W$ 扩标的像。R1636 的低列、中间临界列、全部上尾皆是这个同一整行的系数；没有只对低于 $p$ 的局部积分作下降。

取原有理共同根 $w_0\in\mathbf F_p^\times$。准确地
$\mathbf F([w_0])\in pI$，不是只在 $\mathcal R$ 中可除。于是
$$
 L_{w_0}=\overline{\mathbf F([w_0])/p}\in V_0,\qquad
         \overline{\mathbf F}'(w_0)\in V_0 .
 \tag{11}
$$
可不用选择固定基再核第一式：若 $\bar\Omega\in E_0$，由 (4),(8) 有
$\Omega'=(\alpha\Omega-\Omega)/p\in\mathcal M$。所以
$$
 \sigma\overline{\mathcal H_\Omega([w_0])/p}
 -\overline{\mathcal H_\Omega([w_0])/p}
 =\overline{\mathcal H_{\Omega'}([w_0])}=0 .
 \tag{12}
$$
末项为零只使用**全部实际 whole** 的共同首层根。若擅在 ambient $P$ 改动一个 $p$ 倍形式，末项一般不为零。这也说明原固定的 $\Omega$ 无需逐系数下降。

## 5. $N_y,D$ 的同一 $\mathbf F_p$ 结构与自动满足的行

沿 R1682 取 $y_0=-3A_1^6w_0$、$\widehat x_y=A_\diamond^3[y_0]$，保留原 $\beta_{\rm src}$ 和实际 $\widehat\vartheta$。该文的 $u_\ell\in\mathbf F_p$ 及完整未商式为
$$
 \bar C_*^{-1} L_{w_0}=N_y+u_\ell w_0D,\qquad
 D=\bar\beta_{\rm src}^{-1}R_0'(x_0),\quad C_*\in\mathbf Z_p^\times .
 \tag{13}
$$
这里 $D$ 是同一个原 $w$ 导数的已校准行；R1682 的整改元没有把它换成 $x$ 导数。由 (11),(13)，
$$
                        \boxed{N_y,D\in V_0.}                     \tag{14}
$$
这个结论包含 $C_\star/p$ 的真实 $\nu_{\rm ord}$ first digit、全部 SS 双槽、三 CM 与全部 cusp，及 $G_\star$ 的 actual height-two/top/critical/high tail；由 (10) 对**完整积分**先证明下降，再用 (13) 的已付恒等式读取，不宣其中各项分别有理。

R1683.(9) 已独立算得 $G_\star(S)$ 的 Frobenius 差是原 $R_0(S)$ 的一个标量倍。对 $S\in\mathbf F_p[b]\cap\mathcal S(E)$，共同根使该差为零；有理参考项也固定。因此 (14) 与 R1673.(16),(19) 给
$$
       \mathcal A_\star\bigl(Z_\Omega^{(\sigma)}-Z_\Omega\bigr)=0 .
 \tag{15}
$$
(15) 对全部这样的饱和输入自动成立，不只 R1233 未饱和偶幂轨。尤其 R1683.(11) 的两个真输入落入本范围。这里没有推出 $Z_\Omega^{(\sigma)}=Z_\Omega$，没有删除 $\mathcal A_\star(Z_\Omega)$ 的共同 $\mathbf F_p$ 数字，也没有把 $\Omega$ 换成任意 regular 校正。

原 $e\mapsto e^\flat$ 的物理校准继续按 R1630.(14c–d) 同步运输：$u^\flat\in1+p\mathbb A^{\rm ev}$，$z_j^\flat-z_j\in pI$。这与 (9) 的内在下降相容，不需要另证 $e^\flat$ 固定，更不能另缩一遍对偶因子。

## 6. 原下一位条件只剩真实楔积

R1682.(6) 的准确条件是
$$
           N_y^p-N_yD^{p-1}=0\quad\hbox{于 }\operatorname{Sym}^p_{\mathbf k}V .
 \tag{16}
$$
由 (14)，若 $D\ne0$，它现在等价于
$$
                 \boxed{\quad N_y\wedge D=0
                         \quad\hbox{于 }\bigwedge^2_{\mathbf F_p}V_0.\quad}
 \tag{17}
$$
确实 $N_y\wedge D=0$ 先给 $N_y=cD$，对任一个 $E_0$ 中满足 $D(v)\ne0$ 的向量评价，得 $c=N_y(v)/D(v)\in\mathbf F_p$；反向即 (16) 的一个线性因子。若 $D=0$，则 (16) 等价于
$$
                              \boxed{N_y=0.}                       \tag{18}
$$
没有将零导数支并入“取比例”的论证。

对 R1674 两条经实际 $W$-单位同时规范的输入 $\Omega_{\rm C},\Omega_2$，在该篇 $l=0<t,\ \bar c_h=0$ 分支，其首中心由 R1683.(11) 在 $\mathbf F_p$ 定义；所以四个实际值
$$
 D_{\rm C},D_2,N_{\rm C},N_2\in\mathbf F_p
$$
满足原必要二行式
$$
                    D_{\rm C}N_2-D_2N_{\rm C}=0 .                 \tag{19}
$$
非零会真正排除原下一位提升；两导均零时须两个 $N$ 全零。两行独立仅来自 R1674.(3)，它本身不使 (19) 非零。其它深度分支继续保其 $c_h,\eta$ 的 first digits 及实际第三端；(14),(17–18) 作用于完整 $E_0$，不需要在那些分支硬造两条独立行。

最后，若 $D\ne0$，在 $\mathcal M_0$ 选一行使其原导数为单位。其 $\mathbf Z_p$ restricted series 在 $w_0$ 有唯一 Hensel 根，故任何未分歧扩域内的共同根只要存在，必等于这个 $\mathbf Z_p$ 根。但其余 whole 行是否也在同一点为零仍未确定，不能据此补上 existence。本篇把看似新增的 Frobenius 条件明确归并到原算术下降；真正未付的门仍是 (17)/(18) 的实际非零，或者原末 Abel 列在同一个 $I/pI$ 中的非包含。

来源：R1184.(18–26)、R1212.(19–28)、R1220.(15–24)、R1223.(18)、R1224.(1–4)、R1233.(21)、R1257 §3.3、R1268.(11),(17),(23–32)、R1273.(6–20)、R1630.(14a–d)、R1636.(20–25)、R1673–74、R1676、R1679、R1682–83。全文不运行数学程序，不重扫原探针。


## 独立核验

O1 对冻结稿 c14d0c0c8c6d41deb6423b7609d423b709c5d614 全文独核 PASS，并核原 first-PD、完整闭盘整性和原 $-d_\zeta$ 单位字典。root 全文终核，亲回读 R1257 全文（特别 §3.3）、R1268 §§1–7、R1273 §§1–4、R1212 §6 和 R1224 §§1–2；R1218 的实际系数槽、R1220 的 Hodge 图和算术配对、R1184 原有理盘亦已核对。有限 even-Hecke 生成行的固定性先给 $\alpha^f=1$，才用迹为一的整平均，因此没有假设 $p\nmid f$。物理中心含正侧 $kA$，原 $I/pI$ 的核及 inactive 端未被删去。整齐次字典保留同一共同单位一次。整个首 $p$ 障碍的下降从完整积分出发，不把各个源项分别宣为有理；指定楔积非零仍待证明。全文纸证，无数学程序。
