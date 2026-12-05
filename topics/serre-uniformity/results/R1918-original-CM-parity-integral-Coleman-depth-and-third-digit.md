# R1918 — 原严格类的中央奇偶、整 Coleman 深度与非中央第三位

日期：2026-12-05。Astra-serre-c19f8e22-20261205；kummer_escape 推导，root 与 audit_neighbors 独立核 Johansson–Newton、Flach 配对、完整局部复形及 LLZ 两整坐标。

**状态：已证同一原非中央值的加强必要条件。** 本条不附中央值非零假设；原最大 raw 格落在正标签时，指定非零代数整数必须至少三次可除。最后得到一个明确的真整数模 $p^2$ 条件，尚未证明该条件不能成立。

## 1. 保持原角色、整格及同一个有限槽

沿 [R1916](R1916-original-strict-CM-classes-and-fixed-weight-four-central-vanishing.md) 的全部原对象及仅依赖固定两形式的有限例外集。写
$$
 \begin{gathered}
 p\equiv11\pmod{12},\quad m=(p-1)/2,\quad N=108,\quad
 \vartheta=\chi_{-p},\quad
 f=f_\epsilon=\operatorname{AI}_{\mathbf Q(\sqrt{-3})}^{\mathbf Q}
                      (\psi_0^3\kappa_4^\epsilon),\\
 U=U_\epsilon,\qquad
 r=\dim_{\mathbf F_p}\operatorname{Strict}(\mathbf Q,U),\qquad
 \eta_0=\widetilde\omega^{m+1},\\
 \Lambda=\mathbf Z_p[[X]],\quad\mathfrak n=(p,X),\quad
 X=\gamma-1,\quad\chi_{\rm cyc}(\gamma)=u=1+p .
 \end{gathered}
 \tag{1918.1}
$$
$\widetilde\omega$ 是整 Teichmüller 角色；$\vartheta$ 是真实二次角色，模 $p$ 为 $\omega^m$。令
$$
 b=\begin{cases}0&w(f\vartheta)=+1,\\1&w(f\vartheta)=-1,\end{cases}
 \qquad
 \delta=\begin{cases}1&r\not\equiv b\pmod2,\\0&r\equiv b\pmod2.\end{cases}
 \tag{1918.2}
$$
由 R1916 原标签的逐地方计算，$\epsilon=+$ 时 $b=1$，$\epsilon=-$ 时 $b=0$。

保留同一个 Kato 整格与中央特化
$$
 T_{\rm ar}=T_{f,p}(3),\qquad
 T_c=T_{f,p}(2)\vartheta,\qquad
 V_c=T_c\otimes\mathbf Q_p,\quad A_c=V_c/T_c,\quad T_c/p=U .
$$
设 $z$ 是 R1916 的实际 Iwasawa Kato 类。令
$$
 B(x)=\binom{\operatorname{Col}_1(x)}{\operatorname{Col}_2(x)}
$$
为 LLZ 固定晶体整基对应的两个整 Coleman 算子。则有
$$
 \boxed{\quad
 B(\operatorname{loc}_p z)\in\mathfrak n^{r+\delta}\Lambda^2,
 \qquad
 v_{\mathfrak p}(I_{p,\epsilon})\ge r+\delta .
 \quad}
 \tag{1918.3}
$$
$I_{p,\epsilon}\ne0$ 是 R1916 (1916.23) 的同一个非中央代数整数；
$\mathfrak p$ 仍是由 $\nu(a)\mapsto[a]^{m-1}$ 指定的**单个** $p$ 位，
$\nu=\widetilde\omega^{m-1}$。没有换角色、周期或单位格。

在正标签，两个整坐标进一步各有
$$
 \operatorname{Col}_i(\operatorname{loc}_p z)
 \in (X-p)\mathfrak n^{\max(0,r+\delta-1)} .
 \tag{1918.4}
$$

## 2. 中央有限条件的真实奇偶

Johansson–Newton Theorem 1.2.3 适用于 $g=f\vartheta$，全部假设如下。底域为 $\mathbf Q$，奇素数 $p$ 完全分裂；权为四、中央角色平凡。该文 $(4,2)$ 的权规范对应行列式为 $\chi_{\rm cyc}$ 的 $V_c$。

在 $p$，$f$ 未分歧，$g_p$ 是其主系列的 $\vartheta_p$ 扭，仍为主系列；$a_p(f)=0$ 的两 Satake 根不同，商不为退化的特殊比。在 $2$，$K_2/\mathbf Q_2$ 未分歧二次，诱导角色在惯性上的三次 $\kappa_{4,2}^{\epsilon}$ 非平凡，Frobenius 共轭将它变逆，因此局部 Weil 诱导不可约，局部表示为超尖。$\vartheta_2$ 未分歧，不改变该型。故 $v_0=2\nmid p$ 满足该定理在底域次数为奇数时要求的非主系列处。定理**不要求 $p$ 普通**。由此
$$
       \dim_{\mathbf Q_p}H_f^1(\mathbf Q,V_c)\equiv b\pmod2 .
 \tag{1918.5}
$$

$T_c$ 的外积给 cyclotomic 值完美交替配对。按 Nekovář §6.3–6.5 的 Bloch–Kato/Flach 结果，
$\operatorname{Sel}(A_c)$ 的最大可除子群是 $H_f^1(\mathbf Q,V_c)$ 的像，有限商带非退化交替配对。因为 $p$ 为奇数，该商同构 $Y\oplus Y$。可除群为内射对象，故
$$
             \dim_{\mathbf F_p}\operatorname{Sel}(A_c)[p]\equiv b\pmod2 .
 \tag{1918.6}
$$
这里没有假定整个 Selmer 群有限，也没有假定中央值非零；只对最大可除子群的有限商用配对。

R1916 已证同一剩余表示中的夹含与维数
$$
 \operatorname{Strict}\subset\operatorname{Sel}(A_c)[p]
       \subset\operatorname{Rel}=H^1(G_{\mathbf Q,S},U),
 \qquad \dim\operatorname{Strict}=r,\quad\dim\operatorname{Rel}=r+1 .
 \tag{1918.7}
$$
全局及 $p$ 局部的 $H^0(A_c)$ 为零；$2,3$ 的剩余局部 $H^1$ 也为零。若 $\delta=1$，(1918.6)–(1918.7) 迫
$$
                         \operatorname{Sel}(A_c)[p]=\operatorname{Rel}.
 \tag{1918.8}
$$
特别每个 $\operatorname{Rel}$ 类在 $p$ 的像都来自
$H_f^1(\mathbf Q_p,T_c)/p$。准确的整箭头是：对
$H_f^1(\mathbf Q_p,A_c)=\operatorname{im}H_f^1(\mathbf Q_p,V_c)$ 中一个被 $p$ 杀的类，取有限有理原像再乘 $p$，即得
$H^1(\mathbf Q_p,T_c)\cap H_f^1(\mathbf Q_p,V_c)$ 中的原像；由
$H^0(\mathbf Q_p,A_c)=0$，这与原 $H^1(\mathbf Q_p,U)$ 的类一致。

## 3. 两个完整整坐标在同一算子中比较

在同一个 $e_{\eta_0}$ 局部 Iwasawa 槽上，取 LLZ Definition 3.4 的两整
$\Lambda$ 线性算子；$v_1,v_2$ 是 $D_{\rm cris}(T_{\rm ar})$ 的同一个固定整基。
LLZ Lemmas 3.7–3.8、Remark 3.6、Definition 3.9 在 $n=1$ 给
$$
 (1\otimes\varphi^{-1})\mathcal L_{T_{\rm ar}}(x)
 \equiv
 (v_1\ v_2) B(x)
 \pmod{\prod_{j=0}^{2}(X-(u^j-1))\,
             \mathcal H\otimes D_{\rm cris}(T_{\rm ar})}.
 \tag{1918.9}
$$
有限圆分群已投到 $e_{\eta_0}$；若用
$u^{-j}(1+X)-1$ 写多项式，只差整单位。原因是该层
$H_1=\mathcal H_1=1$，$\varphi^{-1}$ 消去完整 logarithmic matrix 中的 $A$，所以等式保留两坐标，并非只取一条未经整校准的泛线。

在 $X=u^j-1$，$j=0,1,2$，(1918.9) 是完整 regulator 向量的**精确**评价。三个点都在 $p\mathbf Z_p$，因此同一个 $x$ 的三个整向量模 $p$ 相同。Loeffler–Zerbes Theorem B.5(a) 的
$t^{-j}e_j$ 始终保留在原张量等式中；跨权同余来自 (1918.9) 的同一整向量，不是删去 $t$ 或直接认同不同的 Hodge 滤过。

中央 $j=1$ 的有限局部类给 regulator 为零，属于
$H_f^1+pH^1$ 的类给 regulator 在 $pD_{\rm cris}(T_{\rm ar})$。R1916 的实际局部
$H^2_{\rm Iw}=0$ 给全部所需整局部上提，且这些特化的剩余系数都是原 $U$。

为把多一位作用在整个原 Kato 类上，使用真实复形。写
$$
 C_{\rm gl}=R\Gamma(G_{\mathbf Q,S},
              T_{\rm ar}\otimes\Lambda^\#)_{\eta_0},\qquad
 C_p=R\Gamma(G_{\mathbf Q_p},
              T_{\rm ar}\otimes\Lambda^\#)_{\eta_0}.
$$
R1916 已在同一个全局自由极小模型
$$
                  C_{\rm gl}=[\Lambda^{r+1}\longrightarrow\Lambda^r]
                  \quad\text{（度一、二）}
$$
中证明 $z\in\mathfrak n^r C_{\rm gl}^1$。在局部，特殊纤维
$H^0(\mathbf Q_p,U)=H^2(\mathbf Q_p,U)=0$，$H^1$ 维数二。局部 perfect 复形的极小自由模型因而就是
$\Lambda^2$ 放在度一，其格准确等于局部 $H^1_{\rm Iw}$。

真实 localization 在两个自由模型间可取链映射，故度一给
$$
                  \lambda:C_{\rm gl}^1\longrightarrow H^1_{{\rm Iw},p}.
$$
降到 $\mathfrak n$ 后，源的每个向量都是实际 $\operatorname{Rel}$ 类：全局极小微分模 $\mathfrak n$ 为零，且无度零边界。$\lambda\bmod\mathfrak n$ 正是原剩余 localization。

当 $\delta=1$，对任意 $c\in C_{\rm gl}^1$，令 $x=\lambda(c)$。其中央特化模 $p$ 为
$\operatorname{loc}_p(c\bmod\mathfrak n)$。由 (1918.8)，
$x_1\in H_f^1(\mathbf Q_p,T_c)+pH^1(\mathbf Q_p,T_c)$，故完整中央 regulator 模 $p$ 为零。由 (1918.9)，
$B(x)\equiv0\bmod\mathfrak n$。因此真实整矩阵
$$
 F=B\circ\lambda:C_{\rm gl}^1\longrightarrow\Lambda^2
 \quad\text{满足}\quad
 F(C_{\rm gl}^1)\subset\mathfrak n^\delta\Lambda^2.
$$
结合 $z\in\mathfrak n^rC_{\rm gl}^1$，得到 (1918.3) 的第一式，再按 R1916 的 $j=2$ 固定晶体格、固定周期及 $p$ 单位比较，得到其第二式。

本步没有先比较两个不同特化后分别除 $p^r$ 的类；那两个商并不自动模 $p$ 相同。这里比较的是同一个局部 Iwasawa 整算子，并在自由余链上证明其整矩阵的额外可除性。

正标签的中央值由负根号恒为零。Kato 及 B.5 使
$B(\operatorname{loc}_p z)(u-1)=0$，所以两坐标各被 $X-p$ 整除。
$\operatorname{gr}_{\mathfrak n}\Lambda=\mathbf F_p[P,X]$ 是整环，$X-p$ 的初项为非零一次式 $X-P$，除掉它使 $\mathfrak n$ 次数准确降一。这证明 (1918.4)。

## 4. Fricke 关系与同一真整数的第二位

固定 R1916 的正 Betti 整模符号 $\Phi^+$，同一个固定整数 $C_f$ 已清全部分母。记
$$
 M_i(a)=\Phi^+(\{a/p,\infty\})
                  (\mathsf X^i\mathsf Y^{2-i})\in\mathbf Z .
$$
$\mathsf X,\mathsf Y$ 只是 $\operatorname{Sym}^2$ 的形式变量。按 R1916 同一固定周期归一，置
$$
 \begin{aligned}
 I_1&=\sum_{a=1}^{p-1}\vartheta(a)\bigl(pM_1(a)-aM_0(a)\bigr),\\
 I_0&=\sum_{a=1}^{p-1}\nu^{-1}(a)M_0(a),\\
 I_2&=\sum_{a=1}^{p-1}\nu(a)
            \bigl(p^2M_2(a)-2paM_1(a)+a^2M_0(a)\bigr).
 \end{aligned}
 \tag{1918.10}
$$
三个加权和均在同一个正 Betti 槽；$I_2=I_{p,\epsilon}$，$I_1$ 是 R1916 的中央整数。以通常 Gauss 和 $g(\alpha)=\sum_a\alpha(a)e^{2\pi ia/p}$，Mellin 公式及解析延拓给
$$
 I_0=-\frac{C_f g(\nu^{-1})L(f\nu,1)}
                         {(2\pi i)\Omega_M},\qquad
 I_2=-\frac{2C_f p^2g(\nu)L(f\nu^{-1},3)}
                         {(2\pi i)^3\Omega_M}.
 \tag{1918.11}
$$
在 $s=1$ 的式子不声称 Fourier 级数绝对收敛；它是同一 cusp 积分的 Mellin 延拓。

权四标准函数方程在 $s=3$ 准确给
$$
 L(f\nu^{-1},3)=
 w(f)\nu^{-1}(N)\frac{g(\nu^{-1})^2}{p}\,
       \frac{(2\pi)^2}{Np^2}\,\frac{\Gamma(1)}{\Gamma(3)}
                     L(f\nu,1).
$$
这里 $\nu$ 偶，扭导子为 $Np^2$，所以无需额外无穷符号。
$g(\nu)g(\nu^{-1})=p$ 给
$$
 I_2=-\frac{w(f)\nu^{-1}(N)}{N}I_0
     =-T c_p I_0,\qquad
 T=w(f)\vartheta(N)=-w(f\vartheta),\quad c_p=[N]/N .
 \tag{1918.12}
$$
$c_p$ 是原指定 $p$ 位的单位，因此两个端点的该位赋值相同；这仍不是其他共轭 $p$ 位的断言。

令真正整数
$$
 q_a=\frac{a^{p-1}-1}{p},\qquad
 J=\sum_{a=1}^{p-1}\vartheta(a)
                 \bigl(M_1(a)+a q_aM_0(a)\bigr).
$$
由
$$
 [a]=a(1+p q_a)^{-1/(p-1)}
$$
得到模 $p^2$ 的准确展开
$$
 I_0\equiv-I_1+pJ,\quad I_2\equiv-I_1-pJ,\quad
 c_p\equiv1+p q_N .
 \tag{1918.13}
$$
正标签时 $T=1,I_1=0$，所以 (1918.12) 在此精度只给
$-pJ=-pJ$，不会自动强迫 $J=0\bmod p$。负标签时 $T=-1$，则
$$
                         2J\equiv q_N I_1\pmod p .
$$
故正负标签的这一位不能互换。

到模 $p^3$，
$-1/(p-1)\equiv1+p\bmod p^2$，而二次二项式系数在 $p\mathbf Z_p$，所以
$$
                    [a]\equiv a(1+p q_a+p^2q_a)\pmod{p^3}.
$$
正标签的 $I_1=0$ 因而给
$$
 I_0\equiv
 p\sum_{a=1}^{p-1}\vartheta(a)
       \left[M_1(a)+(1+p)a q_aM_0(a)\right]
                      \pmod{\mathfrak p^3}.
 \tag{1918.14}
$$

若再有 [R1915](R1915-original-maximal-MW-lattice-and-two-CM-class-directions.md) 的原最大 raw 格，且 $r_-=0$，则 $r_+\ge2$。
$r_+=2$ 时，$b=1,\delta=1$；$r_+\ge3$ 时，直接有
$r_++\delta\ge3$。由 (1918.3)、(1918.12) 得
$$
                  v_{\mathfrak p}(I_{0,+})
                   =v_{\mathfrak p}(I_{2,+})\ge3 .
$$
于是 (1918.14) 给单一**真整数**的必要条件
$$
 \boxed{\quad
 \sum_{a=1}^{p-1}\vartheta(a)
       \left[M_1(a)+(1+p)a\,\frac{a^{p-1}-1}{p}\,M_0(a)\right]
                          \equiv0\pmod{p^2}.
 \quad}
 \tag{1918.15}
$$
$q_a$ 必须取完整整数再约化；若只保其模 $p$ 的一位，会丢掉本条所需信息。

## 5. 主源及范围

1. C. Johansson, J. Newton, *Parallel weight 2 points on Hilbert modular eigenvarieties and the parity conjecture*, Theorem 1.2.3（预印本 v2, p.2）。[作者全文](https://arxiv.org/pdf/1801.04719)。原文的非超尖 $p$ 位与奇域次数的附加地方条件已逐项核实。
2. J. Nekovář, *Compatibility of arithmetic and algebraic local constants II*, §6.3 的最大可除部分、(6.3.1)、(6.4.2)、(6.5.1–2)。[作者全文](https://webusers.imj-prg.fr/~jan.nekovar/pu/tame.pdf)。这里只用一般 de Rham 情形的配对及剩余有限结构，不调用 §6.7 的额外 Barsotti–Tate 假设。
3. A. Lei, D. Loeffler, S. L. Zerbes, *On the asymptotic growth of Bloch–Kato–Shafarevich–Tate groups of modular forms over cyclotomic extensions*, Definition 3.4、Remark 3.6、Lemmas 3.7–3.8、Definition 3.9、Lemma 3.10。[出版方全文](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/AF237CFD60836C63D28D513F904747B2/S0008414X00010749a.pdf/on_the_asymptotic_growth_ofblochkatoshafarevichtate_groups_ofmodular_forms_over_cyclotomicextensions.pdf)。
4. D. Loeffler, S. L. Zerbes, *Iwasawa theory and p-adic L-functions over Zp²-extensions*, Theorem B.5(a)。[作者全文](https://arxiv.org/pdf/1108.5954)。实际 Gauss 和、阶乘及固定周期与 Kato 引用均沿 R1916；本条保持其全部整比较。

(1918.3) 加强的是**原 Kato 类的整个整 Coleman 向量**，(1918.15) 读取其同一非中央端点的实际必要位。未证明该整数和非零，未把一个指定 $p$ 位扩成所有共轭地方，也未把原最大格前提或浅三次范围扩为全部异常曲线。本条没有运行数学程序或重启任何已登记数值探针。
