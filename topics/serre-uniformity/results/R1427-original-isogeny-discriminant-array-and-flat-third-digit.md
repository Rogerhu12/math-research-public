# R1427　原两组同源判别式、同一射线主元及精确第三位

2026-11-29。**已证明下列原数组及局部等价式；主目标仍OPEN。** 沿用 [R1424](R1424-original-denominator-adjoint-character-and-CM-marking-readouts.md)、[R1426](R1426-original-full-adjoint-ray-and-same-generator-local-constraints.md) 的四个固定 $d=19,43,67,163$、$A=A_d$、$F=F_p$、$i:F[p]\to V=A[p]$、$B_p(G_d)=Z^p>1$、$N=\operatorname{rad}Z$。$p$ 充分大且 $p\equiv-1\bmod12$；$K=\mathbf Q(\sqrt{-d})$、$D=\mathbf Q(A[p])^{\mathbf F_p^\times}$、$L=D(\zeta_p)$、$W=\{B_z:x\mapsto z\bar x\}$。固定同一 $\zeta_p$、Weil 乘子 $\mu$、实生成元 $e_0$、$V=\mathbf F_{p^2}e_0$、$J=[\sqrt{-d}]$。本篇的 $C$ 表示一条直线，$C_\mathfrak Q$ 才表示 R1426 的矩阵首差。

在 $q\mid B_{(p+1)/3}$ 的真几何同约化、$q\equiv1\bmod p$、$q$ 分裂于 $K$、$\operatorname{Frob}_q(A[p])=\pm I$ 的好邻点，固定一个 $L$ 位 $\mathfrak Q$ 和相容几何延拓，记 $T=\bar\varphi i^{-1}$ 为到固定 $A$ 的实际比较。$L$ 在 $q$ 完全分裂。下文把两个 **不同** 的 $W$ 值互反读数用同一主元给出。旧的伴随在 $G_L$ 上有型 $W$；新的同源判别式有型 $W(1)$。即使 $A$ 在模 $p^2$ 上标量而旧三坐标全零，新读数仍须给同一 $T$ 下的固定 $A$ 数组排列。在原同指标 $c=1$，两组的差可取确定的系数 $\eta=\pm1$。其 $p$ 局部为零当且仅当原椭圆对数的第三位为零；该全局类由原分母的带标记权重及最小局部条件唯一定出（§5）。这里并未给满足这些条件的邻位质量上界。

## 1　整组原商与满增广 Kummer 群

对 $E=A,F$ 取
$$
 U_{E,C}=\Delta(E/C,\omega_C)/\Delta(E,\omega),\qquad
                 \varphi_C^*\omega_C=\omega.
$$
$F$ 行的 $C$ 表示 $i^{-1}C$。比值与源微分缩放无关，Galois 只置换直线，故各数属于 $D$。在 $q\nmid p$ 的潜在好处，进良约化域后商及归一微分都好，故为单位。两曲线在 $p$ 好超奇异，$D$ 仅一 $p$ 位且 $\Gamma=\operatorname{Gal}(D/K)$ 简传递于直线；全部商比例的 $p$ 估值相同。对任一曲线
$$
              \prod_C U_{E,C}=p^{12},\qquad
              \sum_C U_{E,C}=p\tau(p).
$$
第一式用标准 Tate 真商 $p^{12}\Delta(q^p)/\Delta(q)$ 及 $\Delta(\zeta^j q^{1/p})/\Delta(q)$。将各乘积求积，非 $p$ 倍的 $(1-q^{n/p})$ 共轭积为 $(1-q^n)$，$p$ 倍的给 $(1-q^{n/p})^p$，得所写常数（$p$ 奇时全部 $\zeta^j$ 的积为一）。第二式是权十二归一算子 $pT_p\Delta/\Delta$；不使用 $\tau(p)\ne0$。故 $v_p(U_{E,C})=12/(p+1)$，此处 $v_p(p)=1$。

$N$ 的任一素因子 $\ell$ 在 $D/K$ 的每个上方位完全分裂。确实 $\ell$ 在 $K$ 分裂时 R1424 §2 给固定 $A$ 的 Frobenius 标量；在 $K$ 惰性时外陪集元素平方为标量。$\ell$ 在 $D$ 未分歧。取一位 $\mathfrak l\mid\ell$，令 $v=i(\zeta_p)$、$w=i(q_T^{1/p})$ 为同一 Tate 基的标记（去不分歧二次扭，可同时变号），$C_\infty=\mathbf F_pv$。$D_\mathfrak l$ 的剩余基数 $Q_\mathfrak l$ 满足 $p\mid Q_\mathfrak l-1$，因为 $\ell\equiv1\bmod p$ 或惰性 $\ell\equiv-1\bmod p$ 且此时剩余域含 $\mathbf F_{\ell^2}$。去未分歧二次扭后，Tate 模上的商和 $\mu_p$ 均平凡，原射影作用平凡，故 $t=q_T^{1/p}\in D_\mathfrak l$。设 $m_\ell=6v_\ell Z$，则 $v_\mathfrak l(t)=m_\ell$。对 $C_j=\mathbf F_p(w+jv)$ 得
$$
 \operatorname{ord}_\mathfrak l U_{F,C_\infty}=p(p-1)m_\ell,\qquad
 \operatorname{ord}_\mathfrak l U_{F,C_j}=(1-p)m_\ell .
                                                               \tag{DW.1}
$$
对同一 $K$ 位上的 $p+1$ 个 $\mathfrak l$，连通线跑遍全部 $C$。所以 $W_C^0=Z^{6(p-1)} U_{F,C}$ 为代数整数，在上述每个轨恰于连通线有赋值 $(p^2-1)m_\ell$，其余线赋值为零。特别把 $E_0=\{(a_C):\sum a_C=0\}\subset\mathbf F_p^{p+1}$ 送到 $\prod_C U_{F,C}^{a_C}$ 的模 $p$ 次幂类时，单一整轨的赋值在增广上是 $-m_\ell$ 乘恒等。$0<v_\ell Z<p$ 由 R1424 已付。此 $p$ 维子空间与全部固定 $A$ 类张成空间不交，因后者在 $N$ 是单位。$[L:D]$ 与 $p$ 互素，结论由范数也保持于 $L^\times/L^{\times p}$。

准确地 $D\cap\mathbf Q(\mu_p)=\mathbf Q(\sqrt{-p})$，因为 $D$ 是满标量的固定域，而 $\det(aI)=a^2$。故 $\Omega=\operatorname{Gal}(L/D)$ 经 $\omega$ 同构 $\mathbf F_p^{\times2}$。在 $L$ 上，上述 $p$ 维 Kummer 扩张和固定 $A$ 的根彼此线性无关。它们的加法 Galois 群均受 $\Omega$ 以非平凡 $\omega$ 作用；R1426 的四维 $D$-阿贝尔扩张基变 $L$ 后该作用平凡，故与前两者的合成也线性无关。

取 $h_{E,\mathfrak Q}(C)=\log_{\bar\zeta}(\bar U_{E,C}^{(q-1)/p})$。好邻位处实际几何同构 $\varphi:\bar F\to\bar A$ 保归一判别式比（不依赖微分尺度），故 $h_F(C)=h_A(TC)$。可先减同一固定槽 $C_0$ 读增广的全部 $p$ 坐标。给定 $h_A$ 和 R1426 四坐标后，所有射线素理想的 Kummer 增广词有 $p^p$ 种可能；在实际邻素数中，$s=0$ 时这个词只能位于给定 Weil 行列式平方类的 $\mathrm{PGL}_2$ 轨，至多 $p(p^2-1)/2$ 个。$s\ne0$ 时 $T^{-1}JT=J+C_\mathfrak Q/s$，两个解相差左乘中心化 Cartan；其射影群阶 $p+1$，行列式平方类给其二次商，故至多 $(p+1)/2$ 个。这里是实际充分给定资料后的必要条件，不以 Chebotarev 密度估算 EDS 因子的数目。

## 2　新的二维角色及每个原分母的全部当地类

写 $B_{\mathbf F_p z e_0}=B_{z/\bar z}$，有 $\sum_C B_C=0$。这是 $C\mapsto B_C$ 的 $\operatorname{Gal}(D/\mathbf Q)$ 等变赋值：实共轭取横线，Cartan $a$ 乘 $a/\bar a$。置
$$
   k_E=\sum_C [U_{E,C}]\otimes B_C\in H^1(\mathbf Q,W(1)).
$$
在 $D$ 用 Kummer 再取不变元唯一给原 $\mathbf Q$ 类，$p\nmid [D:\mathbf Q]$。$k_A$ 为 R1426 (1426.10) 的非零生成元。固定 $\zeta$ 将 $G_L$ 上的值写为 $W$；改变 $\zeta$ 同时改全部离散对数及 Tate 基。邻位有 $k_F(\operatorname{Frob}_\mathfrak Q)=\sum_C h_A(TC)B_C$。

在 (DW.1) 的同一 $\mathfrak l$，可在 $L$ 的上方位用同一剩余域。记 $v=ze_0,w=a v$，$\bar a=a^p$。Tate 乘积的主单位是 $p$ 次幂（$\ell\ne p$），所以在局部 Kummer 模中 $[U_{F,C_\infty}]=[p^{12}]$、$[U_{F,C_j}]=[t]+j[\zeta]$。又
$$
 \sum_{j\in\mathbf F_p} j\,{j+a\over j+\bar a}=\bar a
$$
由 $\sum_j 1/(X+j)=-1/(X^p-X)$、$\sum j=0$ 得。于是完整的当地公式是
$$
      k_F=[p^{12}/t]\otimes B_C+[\zeta]\otimes B_{(z/\bar z)\bar a},
       \qquad C=\mathbf F_pv.                                    \tag{DW.2}
$$
若 $w$ 换为 $w+j_0 v$，则 $t$ 乘 $\zeta^{j_0}$、第二算子多 $j_0 B_C$，正相消。它在每个 $\mathfrak l\mid N$ 的赋值张量为 $-m_\ell B_C$。单个非零惯性及 $W(1)$ 单性给 $k_F|_{G_L}$ 的满二维像；它与 $k_A$ 独立，因为后者在 $N$ 未分歧。在 $d$ 两者于原有理局部群皆零（R1426 §1），在 $Ndp$ 外未分歧。

## 3　同一理想生成元和一次固定的 $p$ 局部补偿

置 $\mathcal H=\operatorname{Gal}(L/\mathbf Q)$，其阶素于 $p$。$W(1)|_\Omega$ 是非平凡 $\omega$，故与 R1426 的 $M=\epsilon_d\oplus W$ 不同型。令 $e_0,e_1\in\mathbf F_p[\mathcal H]$ 分别投影到 R1426 的两种型及 $W(1)$；本节 $e_0$ 仅表示幂等元，不表示 §1 的实基向量。先有
$$
      (e_0+e_1)(\operatorname{Cl}(L)/p)=0,\qquad
      e_1(\operatorname{Cl}_{\mathfrak p^b}(L)/p)\simeq W(1)
                                                    \quad(b\gg_p1). \tag{DW.3}
$$
$L$ 在 $p$ 仅一位 $\mathfrak p$：满标量的平方行列式在 $p$ 的 Cartan 惯性中已经全出现，故 $L/D$ 的 $\Omega$ 也是惯性。$e_0$ 普通类群消失由到 $D$ 的范数与 R1426 (1426.3) 给出。对 $e_1$，普通未分歧类域的 $\mathcal H$ 等变 $W(1)$ 商降到 $H^1(\mathbf Q,W(1))$。在 $p$，未分歧局部商的惯性共轭平凡，$\Omega$ 在目标上以非平凡标量作用，故定位为零；从 $L_\mathfrak p$ 限制的局部核也零，因为有限群阶素于 $p$。在 $d$ 有理局部 $H^1$ 全零，其余处按未分歧下降。R1426 的放松 $p$ 对偶群恰一维且 $k_A$ 的 $p$ 定位非零，故此未分歧商必零。放松 $p$ 后，同样的限制/膨胀把所有 $W(1)$ 商准确对应原一维对偶群。反过来 $k_A$ 已给一个非零商。因 $W(1)$ 绝对单，根据半单性得第二式。$b$ 可固定足够大使 $1+\mathfrak p^b$ 在 $L_\mathfrak p$ 是 $p$ 次幂：对 $v_p>1+1/(p-1)$ 的深度用 log、除 $p$、exp 即可；随后不再依所取素理想。

由有限射线正合列和 (DW.3)，局部单位模 $p$ 次幂在 $e_1$ 上到射线商满，$k_A\circ\operatorname{rec}_\mathfrak p$ 识别后一个商。取一次 $\mathcal H$ 等变线性截面
$$
 j:W(1)\ \longrightarrow\
        e_1(\mathcal O_{L_\mathfrak p}^{\times}/
                            \mathcal O_{L_\mathfrak p}^{\times p}),
 \qquad k_A\operatorname{rec}_\mathfrak p j=1 .
$$
存在性用 Maschke。故
$k_F\operatorname{rec}_\mathfrak p j=\lambda_F\,1$，$\lambda_F\in\mathbf F_p$ 与 $\mathfrak Q$ 无关。两条相同所在域的 Frobenius 均按算术约定。

对任意 $\mathfrak Q\nmid pdN$，令 $u=k_A(\operatorname{Frob}_\mathfrak Q)$。可选 $\alpha=\alpha_\mathfrak Q\in L^\times$、分式理想 $\mathfrak b$，使
$$
 (\alpha)=\mathfrak Q^{\,\widetilde e_0+\widetilde e_1}\mathfrak b^p,\quad
 (\mathfrak b,pdN)=1,\qquad e_1[\alpha_\mathfrak p]=-j(u)
 \quad\text{于局部单位模 }p .                                      \tag{DW.4}
$$
为严证，先分两个幂等元作。$e_0$ 的普通类消失，按 R1426 的主化得 $\alpha_0$；再对其取 $\widetilde e_0$ 群环幂，则 $p$ 局部 $e_1$ 分量为零，理想的主项从 $\widetilde e_0^2$ 换回 $\widetilde e_0$ 只差 $p$ 次幂。$e_1$ 部先由弱逼近选 $\beta$ 在 $p$ 局部单位类为 $-j(u)$、在 $Nd$ 的全部位为单位。其普通主理想的 $e_1$ 射线值为 $-k_A\operatorname{rec}_\mathfrak p\beta=u$，因为 $k_A$ 在 $p$ 外未分歧，主 idèle 互反为零。故 $\mathfrak Q^{\widetilde e_1}/(\beta)^{\widetilde e_1}$ 在整个射线类群模 $p$ 为零。依此取一个 $p$ 次幂理想校正及 $\gamma\equiv1\bmod\mathfrak p^b$ 的生成元，得 $\alpha_1=\gamma\beta^{\widetilde e_1}$。校正理想代表可同时避 $Nd$：用弱逼近的主因子，$p$ 处取 $1\bmod\mathfrak p^b$。相乘即 (DW.4)。先主化 $e_0$ 后再取一次幂等元不会改变所需射线读数；整数提升差 $p$ 的群环元亦然。

在 $\mathfrak l\mid N$ 置 $g_\mathfrak l=\log_{\bar\zeta}(\bar\alpha^{(Q_\mathfrak l-1)/p})$，此处遍历 **$L$ 的全部位**。对同一 $\alpha$，
$$
 \begin{split}
 C_\mathfrak Q &=\sum_{\mathfrak l\mid N} m_\ell\,g_\mathfrak l
                                    L_{v_\mathfrak l}/\mu,\\
 k_F(\operatorname{Frob}_\mathfrak Q)-\lambda_F k_A(\operatorname{Frob}_\mathfrak Q)
     &=-\sum_{\mathfrak l\mid N}m_\ell\,g_\mathfrak l B_{\mathbf F_pv_\mathfrak l}.
 \end{split}                                                       \tag{DW.5}
$$
第一式也是 R1426 在 $L$ 上的 norm-compatible 原式，$e_0$ 在 $M$ 上恒等、$e_1$ 零。R1426 第四坐标 $S_\mathfrak Q$ 仍由 $\operatorname{Norm}_{L/K}\alpha$ 的同一 Fermat 商给出（$S$ 属 $\epsilon_d$）；对 $q$ 真邻位剩余次数一，无额外幂。第二式中局部算术 Artin 将单位 $\alpha$ 作用于 $\ell^{1/p}$ 的指数是 $-g_\mathfrak l$。主 idèle 的总和零把它再反号，故最后系数正是 (DW.2) 的赋值 $-m_\ell B_{\mathbf F_pv_\mathfrak l}$。$p$ 分量由 (DW.4) 为 $-\lambda_F u$，在全局式移项给所写减号。$N$ 外的 $\mathfrak b^p$ 无像。所有坐标在各位用同一 $\zeta$ 与 Galois 运输写；把和转回 $D$ 必先取域范数，不逐位误除 $[L:D]$。

因此邻位必须满足
$$
 \sum_C\big(h_A(TC)-\lambda_F h_A(C)\big) B_C
          =-\sum_{\mathfrak l\mid N}m_\ell g_\mathfrak l B_{\mathbf F_p v_\mathfrak l}.
                                                                    \tag{DW.6}
$$
特别若 $u=0$，可取 $e_1[\alpha_\mathfrak p]=0$，$p$ 项消去；不必宣全部固定 $A$ 的未投影词为零。若 $C_\mathfrak Q=S_\mathfrak Q=0$，首个 $L_v$ 加权和为零，第二个 $B_C$ 和仍须满足 (DW.6)。改变一次选定截面 $j$ 时 $\lambda_F$ 及所容许的 $\alpha$ 一同变化。

## 4　同一 $p$ 位的整形式群比较与两层精度

R1424 §1 已把真实 $i$ 对齐为 $T_pF\simeq T_pA$ 的局部整同构。取其逆。Tate，*p-Divisible Groups*（1967），[§2.2 Proposition 1、§4 Theorem 4 和 Corollaries 1–2](https://www.math.purdue.edu/~tongliu/teaching/598/p-divisible.pdf)，先将它连同逆延成 $\mathbf Z_p$ 上 $p$-可除群同构，再由两好超奇异特殊纤维连通得到积分形式群同构。取原好模型微分（$p>3$ 可用短式和 $-x/y$ 的整参数）。若该同构切向是 $c\in\mathbf Z_p^\times$，在源复合 $[c^{-1}]$ 得切向一的唯一严格同构
$$
                   f_0=\exp_F\circ\log_A .
$$
模 $p$ 只改 $i^{-1}$ 的非零标量，故全部 $p+1$ 条原直线及其 $\theta$-轨乘保持。此式没有把两条曲线或其代数判别式视作相同。

取 $A$ 在 $\mathbf Z_{p^2}$ 上的复乘 Teichmüller 单位群 $\mu_{p^2-1}$ 的平均参数 $x$；将一个切向一的参数 $x_0$ 替作 $\sum_{\lambda}\lambda^{-1}x_0([\lambda]P)/(p^2-1)$ 即得 $x([\lambda]P)=\lambda x(P)$。固定 $0\ne P\in A[p]$。$v_p(x(P))=1/(p^2-1)$，因为好超奇异高度二给 $[p](x)/x$ 的 Newton 边连接 $(0,1)$ 和 $(p^2-1,0)$，中途系数被 $p$ 整除。$y=x(P)^{p-1}$ 是 $D$ 的完备化在 $\mathbf Q_{p^2}$ 上的参数，$y^{p+1}=\kappa p$，其中 $\kappa\in\mathbf Z_{p^2}^\times$：左侧在全惯性不变且剩次域正是 $\mathbf F_{p^2}$。这里保留真实单位 $\kappa$，没有另添一个 $(p^2-1)$ 次根。

给 $x$ 及 $f_0(x)$ 均按上述参数转回原模型。R1426 的 Kato 规范给整单位级数
$$
 H(x)=(\Delta_A/\Delta_F)^2
       \frac{\theta_{5,F}(f_0(x))}{\theta_{5,A}(x)}\in1+x\mathbf Z_{p^2}[[x]] .
$$
确实 $\theta_{5,E}=\Delta_E^2/\psi_{5,E}$ 在切向一的参数的首项为 $\Delta_E^2x^{24}/5$，两个短式、$5$、两判别式在本位皆整且相关首常数是单位。定义
$$
                 P_H(Y)=\prod_{a\in\mu_{p-1}} H(a x),\qquad Y=x^{p-1}.
$$
系数整且仅有 $Y$ 幂。取每条线 $C=\mathbf F_p zP$，$z$ 的 Teich 提升 $\tilde z\in\mu_{p^2-1}$，则
$$
 (U_{F,C}/U_{A,C})^2=(\Delta_F/\Delta_A)^{2(p-1)}
                                 P_H(\tilde z^{\,p-1}y).             \tag{DW.7}
$$
这是对 $C^\times$ 的 Kato 全乘积，和式中的 $B_C$ 总和零，故所有与线无关的首常数在 $W$ 投影掉，平方在模 $p$ 可逆。相同方法对单个 $E$ 可用未经比较的 $\theta_{5,E}$，先除全轨首项；其依线的根单位及 $p$ 估值在 $W$ 投影零（残域单位可作 $p$ 次幂，统一 $p$ 赋值由 §1）。

给每个 $W$ 系数泛函取 $\mathbf F_p$ 坐标、将各 $B_C$ 系数任取整数提升 $b_C$。则 $\prod_C P_H(\tilde z^{p-1}y)^{b_C}$ 的模 $p$ 次幂类就是 (DW.7) 对应坐标的两倍。取模 $y^{p+3}$ 只需 $H$ 至 $x^{(p-1)(p+2)}$，故都是原有理模型形式群、实际 $\psi_5$ 与固定 CM 参数的有限截断；负整数次幂仍由单位整展开。对主单位 $V$, 
$$
 [V]=0\quad\Longleftrightarrow\quad
 V\equiv1+\tilde a^p y^p+\kappa^{-1}\tilde a\,y^{p+2}
                 \pmod {y^{p+3}}
          \quad\text{对某 }a\in\mathbf F_{p^2}.                    \tag{DW.8}
$$
残域单位先去 Teich 部分。确实 $(1+\tilde a y+O(y^2))^p$ 在此精度恰为所写两项：$p y=\kappa^{-1} y^{p+2}$，含至少两个 $y$ 且系数被 $p$ 整除的项深于上界。反向 $1+y^{p+3}\mathcal O$ 全为 $p$ 次幂，因为 log 后可除 $p$，所得深度至少 $2/(p+1)>1/(p-1)$，再 exp。$D$ 到 $L$ 的局部扩张次数素于 $p$，不改变该检验。这里的 $y^p$ 与 $y^{p+2}$ 不可分开视作自由常数。

(DW.7–8) 实际判定 $k_F-k_A$ 的 $p$ 局部是否为零，也可对 $k_F-a k_A$ 用相同两组原数陆续检验 $a\in\mathbf F_p$。这不需要先知道某个固定 Hasse 值非零。若两局部图在单位上独立，则可在 §3 选截面入 $k_F\operatorname{rec}_\mathfrak p$ 的核，得到 $\lambda_F=0$：二映射合起来满两份 $W(1)$ 后以半单性取分裂。若成比例，则唯一比例为 $\lambda_F$。局部未分歧子群在此等型上为零（$\Omega$ 作用且在惯性中），所以在单位上的比例等价于完整局部 Kummer 比例。$k_A$ 的这一定位已由 R1426 证明非零。以上只提供真曲线上的有限检验及精确补偿；形式群同构本身不推出 $H$ 各 $p$ 次幂条件成立。

## 5　原 $c=1$ 第三位给冲消标量及严格局部零的充要条件

本节另取 R1404 的**同指标** $c=1$。以下 $e=p^2-1$，写 $s=v_p(\log_{M_d}([p+1]G_d))-1\ge1$。令 $\eta=\pm1$ 是将 $F$ 的好模型变到与 $A$ 同一短式判别盘所需的不分歧二次特征的算术 Frobenius 值（无须扭时为 $1$）。则在 (DW.4–6) 可一次选取仅依赖固定 $A,p$ 和原有限平坦局部条件的截面，得到
$$
 \lambda_F=\eta,\qquad k^\#=k_F-\eta k_A,\qquad
 \operatorname{loc}_p k^\#=0
 \quad\Longleftrightarrow\quad
 s\ge2
 \quad\Longleftrightarrow\quad
 \forall(C,w)\quad [P_C-B_C]\in pJ_C(H_w).                      \tag{DW.9}
$$
无论第三位是否零，$k^\#$ 是以下问题的**唯一全局解**：在 $Ndp$ 外未分歧，在 $d$ 为零，在 $p$ 属原最小有限平坦局部条件的正交线，在每个 $\ell\mid N$ 的奇异坐标即 (DW.2) 的 $-m_\ell B_C$（按前面所有标记运输）。因此右侧是否全可除，可由**同一组原分母权重和原连通线**决定；这里没有计算出某一个原分母所给的具体第三位。

**5.1　真实两条短式。** R1336 §2、R1337 与 R1411 §3 给原 $j(F)=J([p]G_d)$、$j(A)=J(G_d)$，其中 $J=(-4x/d)^3$。在 $M_d$ 上 $[p]G_d=-G_d+[p+1]G_d$，$J$ 是偶函数。$-G_d$ 是固定非挠点，故其 $x,y$ 均非零（$x=0$ 为三挠、$y=0$ 为二挠）；$J$ 在此有非零不变微分导数。排固定有限多个分母及此导数非单位之 $p$。对于此固定良约化整图，沿 $[p+1]G_d$ 取群参数的线性项为单位，非线性项严格更深，且 log 与群参数同深。因此
$$
          t:=v_p(j(F)-j(A))=s+1\ge2 .
$$
$p$ 充分大时 $j(A),j(A)-1728$ 为单位。取实际短整式 $A:Y^2=X^3+aX+b$，$a,b,\Delta_A$ 都为单位。用 $j(F)=1728\cdot4a^3/(4a^3+27b'^2)$ 唯一解出 $b'\equiv b\bmod p$，且 $v_p(b'-b)=t$。$F':Y^2=X^3+aX+b'$ 在 $\mathbf Q_p$ 好且与 $F$ 同 $j$；$j$ 非特殊，故两者差一个二次扭。该扭未分歧：两者任一素于 $p$ 的 Tate 模均在惯性平凡，分歧二次扭会改变这一性质。选不分歧二次扩张上的同构 $\phi:F\to F'$，其 Galois 比为上述 $\eta$ 特征。所有商判别式比本来就不依赖微分及这同构的正负。

**5.2　同一个挠根的第一次非零位移。** 用短式整参数 $u=-X/Y$，以 $\mathscr P_E(u)=[p]_E(u)$ 表示乘法。系数是整 Weierstrass 形式群的通用多项式，故两曲线的全部系数差被 $p^t$ 整除。在 $n<p$ 的槽，$\log_E$ 及其逆到该阶皆为 $p$ 整的通用多项式（积分所除的整数至多 $n$）。由 $\mathscr P_E=\log_E^{-1}(p\log_E)$，这些系数差实际被 $p^{t+1}$ 整除。第 $p$ 槽有通用多项式同余
$$
  [u^p]\mathscr P_E\equiv H_p(a,b):=[X^{p-1}](X^3+aX+b)^{(p-1)/2}
                                                    \pmod p .
$$
确实 $p[u^p]\log_E=[u^{p-1}](\omega/du)$，$\omega=dX/(2Y)$。在逆对数复合的高次项，度 $2,\ldots,p-1$ 的逆系数整且取到总阶 $p$ 只用整的低阶对数；度 $p$ 的逆系数至多有一个 $p$ 分母，乘 $p^p$ 后消失。特征 $p$ 下上述微分系数是 $\operatorname{res}_O u^{-p}\omega$；有 $u^{-p}\omega=-(X^3+aX+b)^{(p-1)/2}dX/(2X^p)$，$X$ 在 $O$ 的极阶二，故留数恰为 $H_p$。

$H_p$ 在原非特殊超奇异点对横向参数 $b$ 的一阶导数非零。可取无分歧扩底及 Legendre 标记，$H_p$ 在此只差微分归一的可逆因子；其剩余多项式为差一个符号的 $\sum_{i=0}^m\binom mi^2\lambda^i$，$m=(p-1)/2$，由同一 $[X^{p-1}]$ 直接展开。两端 $\lambda=0,1$ 值非零（后一项 $\binom{p-1}{m}$）。由系数递推它满足 $\lambda(1-\lambda)H''+(1-2\lambda)H'-H/4=0$。离两端的一个重零会逐阶令全部导数为零，因次数 $<p$ 而矛盾。$\lambda\mapsto j$ 在 $j\ne0,1728$ 处 étale，此可由 $j=256(1-\lambda+\lambda^2)^3/(\lambda^2(1-\lambda)^2)$ 直接微分；本短式的 $b\mapsto j$ 在该点亦有单位导数。因此
$$
 \delta:=p^{-t}[u^p](\mathscr P_{F'}-\mathscr P_A)\bmod p
       =\overline{(b'-b)/p^t}\,\partial_b H_p(\bar a,\bar b)\ne0 . \tag{DW.10}
$$
将通用多项式同余在相距 $p^t$ 的 $b,b'$ 相减，原 $p$ 倍误差自动为 $p^{t+1}$ 倍。

在 $T_w=\mathbf Q_{p^2}(A[p])$ 中取 $P\ne O$，$u=u(P)$ 的估值为 $1/e$。根据以上所有槽的估计，
$\mathscr P_{F'}(u)=p^t\tilde\delta u^p+\text{严格深项}$：低槽即使在一次处也有 $t+1+1/e>t+p/e$，高槽有 $t+(p+1)/e>t+p/e$。不变微分给 $\mathscr P'_{F'}(u)=p(1+O(u))$。因 $t+p/e>2$，Hensel 在同一完备域得唯一近根 $u'$，有
$$
              \frac{u'-u}{u}=-\tilde\delta\,p^{t-1}u^{p-1}
                                  +\text{严格深项}.                 \tag{DW.11}
$$
这里 $\tilde\delta$ 任一整提升；首 Newton 改正的估值 $t-1+p/e>1$，二阶整尾除以一次导数后仍严格更深。$p$ 挠中任意不同两根的坐标距恰为 $1/e$，因为形式差的参数等于坐标差乘单位，且所有非零根同估值。配对 $P\leftrightarrow P'$ 因而为双射（零根配零），是 $G_{\mathbf Q_p}$ 等变群同构 $\nu:A[p]\to F'[p]$：系数相距 $p^t$ 的两群法合成相距 $>1/e$，故两根之和仍配到唯一近根。这只比较同阶根，未假设椭圆曲线同构或全 Tate 模标记与近根标记相等。

恰要把这同构同原 $i$ 比较。$S=\nu^{-1}\phi i^{-1}$ 与满 Cartan 惯性交换，是 $\mathbf F_{p^2}^\times$ 中的乘法。任一外 Frobenius 共轭将它送往 $\bar S=\eta S$。故 $\eta=1$ 时 $S\in\mathbf F_p^\times$，$\eta=-1$ 时 $S\in J\mathbf F_p^\times$。实际 $F$ 的第 $C$ 条线对应 $F'$ 的 $\nu SC$，并有 $B_{SC}=\eta B_C$。换回 §2 标记时带此确定符号。

**5.3　判别式比、临界主单位与 $W$ 张量。** 写 $H_E(u)=5\theta_{5,E}(u)/(\Delta_E^2u^{24})$，这是常数一的整单位级数，其余系数是两短式上的通用整表达（只需倒 $5$）；故 $H_{F'}\equiv H_A\bmod p^t$。在 (DW.11) 的同一对根上 $H_{F'}(u')/H_A(u)-1$ 的估值严格大于 $t-1+(p-1)/e$，因为变换参数多一个 $u$，变换模型则有 $t$。所以除去公共判别式后，单点 $\theta$ 比的首差是 $-24\tilde\delta p^{t-1}u^{p-1}$。可在此首项将 $u$ 替换为切向一的平均参数 $x$。令 §4 的 $P=e_0$ 并对 $C_z=\mathbf F_p zP$ 取其全部非零点乘积。Kato 给商判别式比的平方；用 $2^{-1}$ 取主单位部分的唯一平方根，任意剩余根单位在模 $p$ 次幂类中消失。又与 $z$ 无关的 $\Delta$ 因子在 $W$ 的总和为零。故每线的主单位比在 $W$ 投影前去公共因子后为
$$
         1-12(p-1)\tilde\delta\,p^{t-1}\tilde z^{\,p-1}y
              +\text{严格深项} .                                   \tag{DW.12}
$$
确实同线 $p-1$ 个非零点的 $\tilde z^{p-1}$ 相同。全线乘积由标量 $\mathbf F_p^\times$ 固定，落在 $D_{\mathfrak p}$；在平均参数内这正是 $x$ 的指数只余 $p-1$ 的倍数。主单位平方根也在此域。所以严格较深是此域整数赋值的下一层，特别 $t=2$ 时误差属于 $(y^{p+3})$。

$t=2$ 时 $p y=\kappa^{-1}y^{p+2}$；(DW.12) 无 $y^p$ 项，在 $y^{p+2}$ 有非零系数 $-12(p-1)\bar\delta/\bar\kappa$ 乘 $z^{p-1}$。全张量 $\sum_C z^{p-1}\otimes B_{z/\bar z}$ 非零：把 $W_{\mathbf F_{p^2}}$ 投影到取 $B_w\mapsto w$ 的特征坐标，$\sum_C z^{p-1}z/\bar z=p+1\ne0$。故至少一个 $\mathbf F_p$ 坐标非零，(DW.8) 判其非 $p$ 次幂（$a^p=0$ 强迫 $a=0$）。$t\ge3$ 时 (DW.12) 全落入 $1+y^{p+3}\mathcal O$，故全是 $p$ 次幂。前面的 $S$ 重标记只是把实际 $k_F-\eta k_A$ 变为 $\eta$ 倍上述张量，因而它在 $p$ 精确当 $t\ge3$ 为零。R1404 开头及 §3 的原最大共同幂给 (DW.9) 最后一步。并且对全部 $t\ge2$，实际差可由 $U_{D_{\mathfrak p}}^{p+2}\otimes W$ 的类表示。

**5.4　有限平坦正交与全局唯一性。** 记 $\mathcal F$ 为 R1426 §1 的原伴随最小局部条件，将其取在 $W$ 上。$p$ 位的一维 $\mathcal F_p$ 是权二有限平坦变形的切空间；其元素可由 $V$ 对 $V$ 的有限平坦、被 $p$ 杀掉的自扩张 （在 $\mathbf F_p[\epsilon]/\epsilon^2$ 上忘去系数作用） 表示。正是 R161 §2 在 $a_p=0$ 处的 $W$ 直和分量，R1426 已将它运到四个原 $A$ 并证明 $\mathcal F$ 和 $\mathcal F^\perp$ 的两个最小全局 Selmer 群都零、$\operatorname{loc}_p k_A\notin\mathcal F_p^\perp$。若需自全伴随取 $W$ 分量，此局部条件本来在 $W$，不把未经证明的投影当新平坦扩张。

Abrashkin，*Galois moduli of period $p$ group schemes over a ring of Witt vectors*，[Introduction, 3.3 Definition (2) 与 Theorem 1，印刷 p.2](https://www.mathnet.ru/links/e1d79b1d415bba22e857145d2236a7c6/im1316_eng.pdf#page=2)，(1987，英译 1988)，在 Witt 环上给此类周期 $p$ 群概形几何点 Galois 模 的 Serre **upper** break 至多 $1/(p-1)$。原文以 $v>1/(p-1)$ 时 $\Gamma^{(v)}$ 作用平凡定义该条件；原文取 $O=W(k)$、$k$ 完备域中的完美剩余域，特别可取 $k=\mathbf F_p$；其定理直接适用。在 $T_w$ 系数 $V,W,\mu_p$ 都平凡；驯扩底的 Herbrand 函数将正 upper breaks 乘 $e=p^2-1$。故 $\mathcal F_p$ 的每个加法 cocycle 对局部算术 Artin 的 $U_{T_w}^{p+2}$ 取零。这是扩张表示本身的界，未用一般任意 Kummer 扩张的界。

一个 $D$ 位的 $U^{p+2}$ 单位，在 $T_w$ 中属于 $U_{T_w}^{(p-1)(p+2)}$，因为 $T_w/D_{\mathfrak p}$ 的分歧指数正是 $p-1$。对 $\ell_f\in\mathcal F_p$，限制到 $T_w$ 的局部 Tate 配对对一项 $[a]\otimes B$ 由局部 Kummer–Artin 对偶给出 $\operatorname{Tr}(B\,\ell_f(\operatorname{rec}_{T_w}(a)))$（配对经所选 $\mu_p$ 与 $1/p\in\mathbf Q/\mathbf Z$ 识别；对调杯积或反转 Artin 只改全局同一号）。上述每项 Artin 都为零。限制后 invariant 乘 $[T_w:\mathbf Q_p]$，此数素于 $p$，故原 $\operatorname{loc}_p k^\#\in\mathcal F_p^\perp$。

两条 $p$ 局部线 $\mathbf F_p\operatorname{loc}_p k_A,\ \mathcal F_p^\perp$ 线性独立。可将 §3 的固定截面 $j$ 选在后一条线的 Artin 核内：用其任一生成元 $b$，单位上的 $k_A,b$ 是两个独立 $\mathcal H$-等变映射。否则会有非零线性组合在单位上零，即未分歧；但 $\Omega$ 是惯性且在 $W(1)$ 上以非平凡标量作用，所以这样的局部类零。两映射的联合像满 $W(1)^2$（绝对单性及半单性），再取到 $(1,0)$ 因子的等变截面。由此同一 $j$ 对所有原数据给 $\lambda_F=\eta$。在 (DW.5–6) 的第一行及 $\alpha$ 的定义无其他变化。最后，若两全局类满足本节开头相同的原分母**奇异**坐标、$p$ 条件及其他最小条件，则差在每个 $\ell\mid N$ 未分歧，在 $p$ 属 $\mathcal F_p^\perp$，全局属于零群 $H^1_{\mathcal F^\perp}(\mathbf Q,W(1))$。实际 $k^\#$ 提供存在性，因而唯一。这一点同时保留 (DW.2) 的全部未分歧当地值，不以自由改变 Frobenius 值换取唯一性。

## 6　把第三位写成固定 $p$ 射线在原分母的迹

沿 §5 取 $P=e_0$，平均前的参数为原短式的有理 $u=-X/Y$。$\tau$ 取满局部分解群实现中的原实反射（在 $T$ 上作用与原全局 $\tau$ 相同）；它固定 $e_0$、在 $\mu_{p^2-1}$ 上取 $p$ 次幂，故平均参数与 $\tau$ 相容，$\tau(y)=y$。所以 $\kappa=y^{p+1}/p\in\mathbf Z_p^\times$。对 $C_z=\mathbf F_p z e_0$，令
$$
 b_{\rm top}=\sum_C[1+\tilde z^{\,p-1}y^{p+2}]\otimes B_{z/\bar z}
     \ \in H^1(\mathbf Q_p,W(1)).
$$
在 $D_{\mathfrak p}$ 写出的右侧由全分解群固定。确实 $\gamma_a(y)=\tilde a^{p-1} y$，且 $(\tilde a^{p-1})^{p+2}=\tilde a^{p-1}$；$\tau$ 使 $z$ 及 $B$ 同时共轭。限制/膨胀的有限群次数素于 $p$。按 (DW.8) 及 §5.3 的两特征坐标，$b_{\rm top}\ne0$。§5.4 的原分歧界遂给 $\mathbf F_p b_{\rm top}=\mathcal F_p^\perp$。对 $t=2$ 或 $t\ge3$ 同时有精确等式
$$
   \operatorname{loc}_p k^\#=c_3 b_{\rm top},\qquad
   c_3=-12(p-1)\eta\,\bar\kappa^{-1}\,
          \overline{(b'-b)/p^2}\ \partial_b H_p(\bar a,\bar b).       \tag{DW.13}
$$
单位幂与 (DW.8) 的截断同时相容。$\bar\kappa$ 和 $\eta$ 在 $\mathbf F_p$，而非须在 $\mathbf F_{p^2}$ 任取一个比例。

取 $\mathcal F$ 在 $p$ 的局部条件放松为整个 $H^1(\mathbf Q_p,W)$，保其余全部最小条件。R1426 的 $\mathcal F$ 和 $\mathcal F^\perp$ 两个最小全局 Selmer 群皆零，故 Poitou–Tate 的变条件正合列给放松后的全局群经定位同构于 $H^1(\mathbf Q_p,W)/\mathcal F_p$，精确一维。定义其中唯一的 $h$ 使
$$
   \langle h_p,b_{\rm top}\rangle_p=1 .
$$
此处统一采用取算术 Artin 的顺序：在平凡化 $W$ 的当地域 $D_v$，对项 $[a]\otimes B$ 读
$\operatorname{Tr}(B\,h(\operatorname{rec}_{D_v}(a)))$，然后用 $1/p$ 识别 $\mathbf F_p$ 与 $\tfrac1p\mathbf Z/\mathbf Z$。这是局部 Kummer–Artin 配对；若杯积另一顺序差一个整体符号，就同时改变各位。求有理处配对可在所有 $D$ 位求和除以 $[D:\mathbf Q]$。特别 $p$ 位唯一，在 $D_{\mathfrak p}$ 上未作除法的归一读数为 $[D:\mathbf Q]$。因 $b_{\rm top}$ 生成正交线、局部 Tate 配对完美，此归一必可作。$h$ 及其在 $D$ 上的阿贝尔扩张仅依赖 $A,p,e_0$，即使原 $F$ 未给定亦可定义。

在 $D$ 处 $W$ 平凡，且 $k^\#$ 的每个奇异位系数为 (DW.2)，$h$ 在这些位未分歧。主互反/全局 Tate 对偶给
$$
 \boxed{\qquad c_3
       =\sum_{\ell\mid N}\frac{6v_\ell Z}{f_\ell}\,
                 \operatorname{Tr}\!\big(B_{C_\mathfrak l}
                              h(\operatorname{Frob}_\mathfrak l)\big).
       \qquad}                                                       \tag{DW.14}
$$
这里 $\mathfrak l$ 为 $D$ 中任一 $\ell$ 位，$f_\ell=[\kappa(\mathfrak l):\mathbf F_\ell]$；是分裂情形的 $1$ 或惰性情形的 $2$。$D/\mathbf Q$ 在 $\ell$ 未分歧，而 $\operatorname{Frob}_\mathfrak l$ 是 $D$ 上的算术 Frobenius。各共轭位将 $B_{C_\mathfrak l}$ 和 $h$ 值同时共轭，迹相同；故商去 $[D:\mathbf Q]$ 后的位数系数为 $1/f_\ell$。局部未分歧 $h$ 对单位零，其与 $k^\#$ 的配对是**负**的 $m_\ell$ 倍所示迹；移到 $p$ 配对的另一侧给正号。其余有限位两者均未分歧或有一者定位为零，无穷位在奇 $p$ 无项。这把原 $(b'-b)/p^2$ 与同一组带标记的真实 $Z$ 质因子相连；每个求值使用固定的 $A$ 射线。

此射线可用固定 $A$ 的实际单位、(DW.8) 及主理想直接刻画。由 R1426 (1426.3),(1426.10)，$e_W(\operatorname{Cl}(D)/p)=0$，固定的 $k_A$ 给模 $p$ 全单位的唯一 $W$ 拷贝：R1426 的原 Robert 生成性亦直接付此点。唯一 $p$ 位的赋值群是平凡型，不影响这份 $W$。局部 $W$ 等型 $e_W(\mathcal O_{D_{\mathfrak p}}^\times/\mathcal O_{D_{\mathfrak p}}^{\times p})$ 中恰有两份 $W$。确实类域论与限制/膨胀把它的 $\mathcal G$-等变对 $W$ 的映射空间识别为 $H^1(\mathbf Q_p,W)$；未分歧部分零，赋值部分是平凡型，可用半单性延拓单位上的等变映射。局部 Euler 特征与 $H^0(W)=H^0(W(1))=0$ 给此空间维数为二。绝对单性给所述重数。在局部 Kummer 张量中 $k_A,b_{\rm top}$ 独立（一个不在 $\mathcal F_p^\perp$，一个生成它），因此它们给的两个从 $W^\vee$ 到局部单位的像正为这两份直接和。由全局主 idèle 关系，$h\operatorname{rec}_{D_{\mathfrak p}}$ 杀实际固定单位线；其在 $b_{\rm top}$ 上的上述归一唯一确定整个等变映射。这是可用 (DW.8) 的有限局部截断，类的两个尾槽必须一并按该式折算。其 $D_{\mathfrak p}$ 局部 Artin 导子指数准确为 $p+3$：$U^{p+3}$ 全为 $p$ 次幂，而在 $U^{p+2}$ 上非零由与 $b_{\rm top}$ 配对非零给出。

如需逐个读 (DW.14) 的 $h(\operatorname{Frob}_\mathfrak l)$，取 $e_W$ 的群环整提升，写 $(\beta)=\mathfrak l^{\widetilde e_W}\mathfrak b^{p}$，$\mathfrak b$ 避 $p$（由上述指定类群分量零及弱逼近）。全局主元关系给
$h(\operatorname{Frob}_\mathfrak l)=-h(\operatorname{rec}_{D_{\mathfrak p}}\beta)$，在 $p$ 外各处 $h$ 未分歧，$p$ 倍理想无像。这里求值的唯一线与 (DW.13) 用同一标记及归一。此计算或 (DW.14) 并未证明其右侧必零或必非零。


## 7　高度与所余问题

固定 $A$ 的每个 $U_{A,C}$ 在所有有限位整，并有 $h(U_{A,C})\le6\log p+O_d(1)$。对任意复嵌入，目标周期格在固定微分下是源格的指数 $p$ 超格，其共体积为原来的 $1/p$；权十二判别式乘共体积六次方在标准基本域有一致上界（向尖指数衰减，余为紧集）。$F$ 组在原 $\ell$ 的公共分母仍由 (DW.1) 给出，原位联合射影高度的相应上侧为 $6(p-1)\log Z$，加上其他位亦未给所需小常数。单个不依赖 $T$ 的模函数若要在给定乘子的全部标量盲点标记上有 $t$ 重零，这些标记正覆盖一整个一般 $j=j(A)$ 纤维，故其总极度至少 $t\deg j$。这只说明纯纤维消失的成本；(DW.5–6) 增加的是同一主元在原分母的读数。仍未排除全部邻质量恰落在容许排列，亦未解决原 Serre 绝对一致性。全文仅纸证。

**root 核验。** 逐字回读 R1404 的最大共同幂，核同一 $M_d$ 对数深度及所有原商/位的量词；亲读 Tate §4 Theorem 4 与 Corollaries 1–2、Abrashkin Introduction 3.3 及 Theorem 1，使用其 Serre upper numbering 的准确界。独核整组 Tate 指数、同一主元的两处 Artin 符号、有限射线截面构造、Hasse 简单根与横向参数、Hensel 根配对和实际原标记、$-12(p-1)$、主单位两槽及严格深尾。再核有限平坦正交、原两个最小 Selmer 零群的使用、固定 $h$ 的归一及所有 $D$ 共轭位给出的 $1/f_\ell$。本文没有把此精确求值和断言为非零，也未用密度或词数替代原分母质量。
