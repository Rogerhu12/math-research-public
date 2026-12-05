# R1916 — 原六 p 严格类与固定权四二次扭的中央消失

日期：2026-12-05。Astra-serre-c19f8e22-20261205；kummer_escape 推导，root 与 audit_neighbors 独立核查 Kato 的 CM 整定理、真实余子式、局部整尺度、固定周期及亚凸界。root 另核原正负标签。

**状态：已证以下全充分大素数的蕴含。** 两个形式始终固定，变化量只有原素数 $p$ 及其二次角色。所得中央非自动条件落在负标签的正根号中央值；另得同一有限槽的非中央非零代数整数及其指定地方整可除性。尚没有排除正标签，也没有完成原浅三次或全部异常曲线的排除。

## 1. 固定的两个形式与原剩余表示

设
$$
 K=\mathbf Q(s),\quad s^2=-3,\quad
 E_0:y^2=x^3+1,\quad
 f_\epsilon=\operatorname{AI}_K^{\mathbf Q}(\psi_0^3\kappa_4^\epsilon),
 \qquad\epsilon\in\{+,-\}.
 \tag{1916.1}
$$
$\psi_0$ 是 $E_0$ 的正 CM Hecke 角色，$\kappa_4$ 是 R616、R1913 的同一个算术 $K(\sqrt[3]4)/K$ 角色。两个 $f_\epsilon$ 都是**固定**的有理权四、级 $108$、平凡中央角色 CM 新形式。

确实，R1913 的 $\psi_0((a))=u(a)a$ 以 $u(a)a\equiv1\bmod2s$ 归一。立方后有限修正为 $\epsilon_3$，在二处的三次因素消去；$\kappa_4$ 的准确导子为 $(2)(s)^2=(6)$，其三处 wild 因素不被 $\epsilon_3$ 消去。因此 (1916.1) 的 Hecke 导子为 $(6)$，诱导水平为 $3N(6)=108$。在有理主理想 $(a)$ 上，$\psi_0^3\kappa_4^\epsilon((a))=\chi_K(a)a^3$，给平凡中央角色；共轭素理想的值在 $K$ 中互为共轭，故 Fourier 系数有理。

取
$$
 p>37,\quad p\equiv11\pmod{12},\quad
 m=(p-1)/2,\quad e=p^2-1,\quad h=e/2-p+2,\qquad
 \vartheta_p=\chi_{-p}.
$$
$\omega$ 表示模 $p$ 圆分角色，$\widetilde\omega$ 表示其 Teichmüller 提升；$\vartheta_p$ 是导子 $p$ 的真实二次 Dirichlet 角色，模 $p$ 为 $\omega^m$。原 R1912–1913 的角色准确满足
$$
 \chi_\epsilon=\bar\psi_0^{\,h}\kappa_4^\epsilon
  =\bar\psi_0^{\,3}\kappa_4^\epsilon\,\omega^{m-1},
 \qquad h=3+(p+1)(m-1).
 \tag{1916.2}
$$
若 $\rho_{f_\epsilon}$ 是行列式为 $\chi_{\rm cyc}^3$ 的算术标准表示，则
$$
                 \bar V_\epsilon
                    =\bar\rho_{f_\epsilon}\omega^{m-1}
 \tag{1916.3}
$$
正是原二维 CM 剩余表示，没有换导子或改用 adjoint 比角色。

令 $r_\epsilon=\dim_{\mathbf F_p}\operatorname{Strict}
(\mathbf Q,\bar V_\epsilon)$，严格条件是原真实有限结构中 $p$ 局部类为零。存在仅依赖这两个固定形式的常数 $p_0$，使全部上述 $p>p_0$ 满足
$$
 \boxed{\quad
 L(f_\epsilon\otimes\vartheta_p,2)\ne0
             \ \Longrightarrow\ r_\epsilon=0 .
 \quad}
 \tag{1916.4}
$$
等价地，原指定严格类非零迫这个固定形式的真实二次扭中央值为零。$p_0$ 不依赖某个原非 CM 曲线、原点或分母。

## 2. 严格维数就是原普通类群的指定重数

置 $H=K_{(6p)}$，$\Delta_H=\operatorname{Gal}(H/K)$，$k_2=\mathbf F_{p^2}$。有准确同构
$$
 \operatorname{Strict}(\mathbf Q,\bar V_\epsilon)\otimes k_2
 \simeq
 \operatorname{Hom}_{\Delta_H}
 \bigl(\operatorname{Cl}(H)/p,k_2(\chi_\epsilon)\bigr).
 \tag{1916.5}
$$
R1912 已证明从左到右的单射；这里补反向，并保全部重数。

先由
$\bar V_\epsilon\otimes k_2=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}
 k_2(\chi_\epsilon)$ 用 Shapiro。$[H:K]=3(p^2-1)$ 素于 $p$，inflation–restriction 把上同调精确识别为 $H$ 上的等变同态。在普通类群中，每个 $p$ 位理想类由其惯性固定，而 $\chi_\epsilon$ 在该惯性非平凡，所以任意指定角色的类群同态都杀这些理想类。对应未分歧扩张因而在所有 $p$ 位完全分裂。$p'$ 局部 restriction 的单射使其在 $K$ 的 $p$ 位也为零。$2,3$ 的剩余局部 $H^1$ 为零，见 R1912 (1912.16)；其他位的未分歧条件在 $H/K$ 的未分歧扩张中相容。由此反向回到原严格类，证明 (1916.5)。

因此 (1916.4) 的结论等价于整个原普通类群角色部为零，也等价于 R1913 的该交叉系数对至少有一项非零。此处的等价仍使用同一个原六 $p$ Robert 单位及正确的共轭交叉。

## 3. 真 Iwasawa 余链中的 $p^r$ 可除

以下固定一个 $f=f_\epsilon$，写 $r=r_\epsilon$。令 $T_{f,p}$ 为 Kato 的 cohomological 整格，置
$$
 \mathcal T=T_{f,p}(3),\qquad
 \det\mathcal T=\chi_{\rm cyc}^3.
$$
其 Hodge–Tate 权按 LLZ 的约定为 $0,3$。在全圆分群
$\Delta_p\times\Gamma^1$ 中取有限角色
$\eta_0=\widetilde\omega^{m+1}=\widetilde\omega^{1-m}$ 的整幂等槽，令
$$
 R=\mathbf Z_p[[\Gamma^1]]=\mathbf Z_p[[X]],\qquad
 \mathfrak n=(p,X),\qquad
 \mathcal D=R\Gamma(G_{\mathbf Q,S},\mathcal T\otimes R^\#)_{\eta_0},
 \quad S=\{2,3,p,\infty\}.
 \tag{1916.6}
$$
$R^\#$ 用逆的 Galois 作用。该槽在闭点 $\mathfrak n$ 的剩余系数为
$\bar\rho_f\omega^{-m-1}=\bar V_\epsilon$。

这是实际有限 $S$ Galois 上同调的 perfect 复形，满足 derived base change。它也就是 Kato 所用的复形：在 $2$，非平凡 tame 三次因素使惯性上同调为零；在 $3$，非平凡 wild 三次因素或原非平凡 tame 因素使之为零。圆分塔在这两处未分歧，所以这一消失在整塔上保持；$j_*$ 与 $Rj_*$ 的差不产生额外局部项。

原剩余表示在全球及 $2,3,p$ 都无不变量，其对偶 Tate 扭亦然。局部 $H^2$ 因而为零。Poitou–Tate 用原完美交替自对偶给
$$
 \dim H^2(G_{\mathbf Q,S},\bar V_\epsilon)=r.
$$
剩余 $H^0$ 为零且 $p$ 上同调维数为二。Kato Theorem 12.4、§15.15 给泛 $H^1$ 秩一及 $H^2$ 挠。故 $\mathcal D$ 的极小自由模型可取为
$$
                  R^{r+1}\xrightarrow{\,D\,}R^r
                  \quad\text{（次数一、二）},\qquad
                  D_{ij}\in\mathfrak n.
 \tag{1916.7}
$$

令 $v$ 为 $D$ 的有符号最大余子式列向量，$C$ 为其坐标的最大公因子。因为 $R$ 是 UFD，满行秩给
$$
 \ker D=R(v/C),\qquad
 \operatorname{char}_R H^2(\mathcal D)=(C).
 \tag{1916.8}
$$
第一式可直接核：分式域中的核由 $v/C$ 张成，它的各坐标没有共同素因子；任何使所有坐标积分的分式标量都属于 $R$。第二式在每个高度一 DVR 上用 Smith 标准形，最大余子式的最小赋值恰为余核长度。

Kato **CM 专项 Proposition 15.21** 对固定 $f$ 的几乎全部 $p$，给整 Euler 元素及每个高度一素处的长度不等式，包括素理想 $(p)$。因此每个固定整 Betti 元 $\gamma$ 的 $z_\gamma^{(p)}(3)_{\eta_0}$，写在 (1916.8) 的生成元上时，其系数在每个高度一素处被 $C$ 除。于是
$$
 z_\gamma^{(p)}(3)_{\eta_0}
          \in Rv\subset\mathfrak n^rR^{r+1}.
 \tag{1916.9}
$$
这里的包含发生在真正的**自由一阶余链模**中，不是只在特征理想中。故没有忽略伪零模：例如 $D=[p,X]$ 的余核为 $R/(p,X)$，特征理想是单位，但余子式仍给一份 $\mathfrak n$。也没有声称 (1916.9) 必等于 $\mathfrak n^rH^1(\mathcal D)$。

现在在全圆分群的角色
$\eta=\chi_{\rm cyc}\vartheta_p$ 处特化。其 $\Delta_p$ 部就是 $\eta_0$；选
$\chi_{\rm cyc}(\gamma_1)=1+p$，则 $X\mapsto p$。特化后的真实整表示为
$$
                         T=T_{f,p}(2)\vartheta_p,\qquad T/p=\bar V_\epsilon .
 \tag{1916.10}
$$
(1916.9) 的余链坐标全被 $p^r$ 除，且二阶余链模无 $p$ 挠，所以除后的向量仍为余循环。因此真实全球 Kato 特化有
$$
                           z=p^r y,\qquad y\in H^1(G_{\mathbf Q,S},T).
 \tag{1916.11}
$$
与 $\mathbf Q(\mu_p)$ 上 Kato Theorem 12.5 的一级 $\vartheta_p$ 槽比较，只差除 $p-1$ 的整幂等归一，后者是 $p$ 单位。

## 4. 中央非零的反设，使奇数 $r$ 再增加一位

反设 $L(f\vartheta_p,2)\ne0$，令 $V=T\otimes\mathbf Q_p$、$A=V/T$。Kato Theorem 14.2(2)，应用到 $\mathbf Q(\mu_p)$ 的 $\vartheta_p$ 部并作 $p'$ 下降，给 Bloch–Kato $\operatorname{Sel}(A)$ 有限。此处只用该定理的有限性；不把其依赖固定扭的“几乎全部素数为零”直接用于移动的 $\vartheta_p$。

$\det T=\chi_{\rm cyc}$，外积给整完美交替配对。由 Flach 配对，具体按 Nekovář (6.3.1)、(6.4.2)、(6.5.1–2)，有限 $\operatorname{Sel}(A)$ 的 $p$ 挠维数为偶数。该来源的 §6.3 只要求 de Rham；这里不借用后面的 Barsotti–Tate 假设。

置
$$
 \operatorname{Rel}=H^1(G_{\mathbf Q,S},\bar V_\epsilon),\qquad
 \operatorname{Strict}=\ker(\operatorname{Rel}\to H^1(\mathbf Q_p,\bar V_\epsilon)).
$$
$2,3$ 的局部上同调为零，$p$ 局部 $H^1$ 为二维，Poitou–Tate 使全球局部化像为其自身的正交补，维数一。因此
$$
 \dim\operatorname{Rel}=r+1,\qquad
 \operatorname{Strict}\subset\operatorname{Sel}(A)[p]\subset\operatorname{Rel}.
 \tag{1916.12}
$$
为核第二式的好处条件，$V$ 的 Frobenius 特征值绝对值为 $q^{1/2}$，故
$\operatorname{Fr}_q-1$ 在 $A$ 上满；未分歧剩余类在 $A$ 中的局部像为零。反向的剩余有限类仅可能差 $H^0(A)/p$ 的边界，该边界也未分歧。所以 (1916.12) 的两端确在同一个有限 $S$ 群中。

当 $r$ 为奇数，偶维的中间群必须等于 $\operatorname{Rel}$。因此 (1916.11) 的 $y\bmod p$ 也满足中央有限条件。又 $H^0(\mathbf Q_p,A)=0$，该条件准确由
$H_f^1(\mathbf Q_p,T)/p$ 给出：若一个有限 $A$ 类被 $p$ 杀，从其有限有理类 $v$ 出发，$pv$ 属于
$H^1(\mathbf Q_p,T)\cap H_f^1(\mathbf Q_p,V)=H_f^1(\mathbf Q_p,T)$。于是
$$
              y_{\rm loc}=y_f+p y',\qquad y_f\in H_f^1(\mathbf Q_p,T).
$$
双指数映射杀 $y_f$。当 $r$ 为偶数，只用原 (1916.11)。两种情况共同给
$$
 \exp^*(z)\in p^{s_r}\exp^*H^1(\mathbf Q_p,T),
 \qquad s_r=2\lceil r/2\rceil .
 \tag{1916.13}
$$
特别 $r\ge1$ 时 $s_r\ge2$。这一额外位只在中央值非零的反设下使用。

## 5. 原一级特化的完整 $p^2/\tau$ 整尺度

令 $\tau=\tau(\vartheta_p)$，按固定复及 $p$ 进嵌入兼容归一，则
$$
                             \tau^2=-p,\qquad |\tau|=\sqrt p.
$$
$\mathcal T$ 的剩余 norm-one 惯性仍含阶 $(p+1)/3>1$ 的立方角，因此即使在
$\mathbf Q_p(\mu_{p^\infty})$ 上也无不变量；对偶同样如此。局部
$H^2_{\rm Iw}=0$，所以中央积分局部类均可由 $\mathcal T$ 的局部 Iwasawa 上同调上提。此处可用 LLZ §2.5、Lemma 3.10 的真控制等式。

$\mathcal T$ 的权为 $0,3$，$a_p(f)=0$，$p>4$，满足 LLZ 的 Fontaine–Laffaille 及非普通假设。LLZ Remark 3.6、Lemma 3.8 在 $n=1$ 的 $\mathcal H_1=1$ 情形，以及其 Definition 3.9，给
$\varphi^{-1}\mathcal L_{\mathcal T}$ 在相应有限角色及权 $j=1$ 的值属于完整整晶体格。Loeffler–Zerbes Theorem B.5(a)、Lemma B.4 则给同一个值为
$$
 \frac{p^2}{\tau}
 \left(\sum_{\sigma\in\Delta_p}\vartheta_p(\sigma)
      \exp^*(x_{1,1})^\sigma\right)\otimes t^{-1}e_1 .
 \tag{1916.14}
$$
其插值公式原本有 $\varphi$；前面的 $\varphi^{-1}$ 在**整个带
$t^{-1}e_1$ 的向量**上消去它。不能在此另丢一个 $p$。B.5 的条件 $(\dagger)$ 由 $\mathcal T$ 没有平凡商满足。B.4 使用未除 $p-1$ 的角色和，故与 Kato 的实际公式相容。

固定一次有理 $\omega_f\in S(f)$ 和正 Betti 元 $\gamma^+$，以
$$
                 \operatorname{per}_f(\omega_f)^+=\Omega_K\gamma^+
$$
定义固定复周期。Kato §14.22 的实际 Kuga–Sato/Fontaine–Messing 整比较，及其 Lemma 15.22，保证除固定有限素数外，$\omega_f$ 与 $\gamma^+$ 同时生成所需 Hodge 线和 Betti 整线。所以上述晶体格中的标量可以按这个**固定** $\omega_f$ 读取；没有逐 $p$ 放大周期。

Kato Theorem 12.5(1) 的临界指标取 $2$、层数取 $1$。因为
$(-1)^{4-2-1}\vartheta_p(-1)=+1$，它恰使用所选正 Betti 元。$f^*=f$，而扭在 $p$ 分歧，其 $p$ Euler 因子为一。由 (1916.13)–(1916.14)，得到
$$
 A'_p=\frac{p^2}{\tau}\,
          \frac{2\pi i\,L(f\vartheta_p,2)}{\Omega_K}
                  \in p^{s_r}\mathbf Z_p .
 \tag{1916.15}
$$
$A'_p$ 也属于 $\mathbf Q$：Kato 的未投影双指数像属于
$S(f)\otimes_{\mathbf Q}\mathbf Q(\mu_p)$，其二次角色和除以同一 Gauss 和后为 Galois 固定。归一幂等造成的 $p-1$ 因子为 $p$ 单位，不改变显示可除性。

## 6. 固定整数、亚凸大小与矛盾

固定 $f$ 的相应有理 parabolic modular symbol 周期 $\Omega_M$。固定级 $108$ 的整数 Manin 模有限生成，故可用一个与 $a,p$ 无关的整数 $C_f\ne0$ 清除该 eigensymbol 的分母。这里所评估的多项式
$$
                            pXY-aY^2\in\operatorname{Sym}^2\mathbf Z^2
$$
确为整多项式。因此
$$
 A_p=C_f\sum_{a\bmod p}\vartheta_p(a)
         \frac{1}{\Omega_M}\int_{a/p}^{i\infty}f(z)(pz-a)\,dz
       =\frac{C_f p\tau L(f\vartheta_p,2)}
                    {(2\pi i)^2\Omega_M}
       \in\mathbf Z .
 \tag{1916.16}
$$
积分等式可逐项用 $z=a/p+iy$ 和 Gauss 和核准，或先取 Mellin 收敛域再解析延拓。$\vartheta_p$ 为奇角色、权为四，使所有这些和落在同一个固定共轭槽，周期不随 $p$ 改变。

由 $\tau^2=-p$，两种归一的比为固定非零复常数
$$
                        \frac{A'_p}{A_p}
                     =-\frac{(2\pi i)^3\Omega_M}{C_f\Omega_K}.
 \tag{1916.17}
$$
这个常数为有理数可直接由同一有理 Betti 结构比较，也可作以下无需计算的存在性核验：若没有任何所考虑素数的中央值非零，(1916.4) 已真；否则固定一个非零 $p_*$，(1916.15) 的有理性和 (1916.16) 的整数性使 (1916.17) 为固定 $\mathbf Q^\times$。丢弃其分子分母所含的有限素数后，
$$
                              p^{s_r}\mid A_p .
 \tag{1916.18}
$$
所丢弃的集合仅依赖固定形式及固定周期；并未用某个数值非零计算。

Blomer–Harcos *Hybrid bounds for twisted L-functions* 的 Theorem 2，对固定全纯形式、平凡中央角色及素导子扭，给算术归一中的
$$
                    |L(f\vartheta_p,2)|\ll_{f,\varepsilon}
                                      p^{3/8+\varepsilon}.
$$
其酉归一中心 $1/2$ 正是这里的算术中心 $2$。故
$$
                        |A_p|\ll_{f,\varepsilon}
                                     p^{15/8+\varepsilon}<p^2
 \tag{1916.19}
$$
对固定 $\varepsilon<1/8$ 及全部充分大 $p$ 成立。

若 $r\ge1$，(1916.18) 使整数 $A_p$ 被 $p^2$ 除，而 (1916.19) 迫 $A_p=0$，与中央非零的反设矛盾。这证明 (1916.4)。本证明没有加入 Waldspurger 平方类或未经核验的二处半整权型。

## 7. 原标签的准确根号

与 R616 §3–4 的原权二 $g_{\theta,\epsilon}$ 比较，局部规范如下。

- 在二处，两条单位ary CM 角色的单位限制均为 $\kappa_{4,2}^\epsilon$，在有理素元 $2$ 的值为 $-1$；这是平凡二维中央角色与未分歧二次诱导的限制。$\vartheta_p$ 限制到未分歧二次 $K_2$ 后平凡，所以该处根号仍为 $-1$。
- 在三处，单位限制均为 $\epsilon_3\kappa_{4,3}^\epsilon$。新单位ary $\psi_0^3$ 在 $s$ 的无穷值为 $i^{-3}=i$，二处因 $s\equiv1\bmod2$ 为一，其余好处也为一；全局主元关系使三处值为 $-i$，与 R616 的原值相同。另有 $\kappa_{4,3}(s)=1$、$\vartheta_p(3)=1$。故两号三处根号仍分别为 $-1,+1$。
- 在 $p$，固定 $f_\epsilon$ 未分歧，酉 Satake 两值乘积为一。二次驯扭的两 Gauss 和相乘给 $\vartheta_p(-1)=-1$；原 R616 此处为 $+1$。
- 无穷处的权四根号为 $+1$，原权二为 $-1$。这次改号与 $p$ 处改号相抵。

于是
$$
          w(f_+\vartheta_p)=-1,\qquad
          w(f_-\vartheta_p)=+1.
 \tag{1916.20}
$$
尤其原负标签的类群若非零，(1916.4) 迫一个**正根号**的中央值为零，故该扭的解析消失阶至少二。反过来，其中央值非零就排掉整个原负标签严格部，并使 R1913 的负标签交叉对至少一项非零。

正标签的中央值已经由根号为负迫零，故对它不能把 (1916.4) 当作额外矛盾。若再有 R1915 的原最大 raw 格假设，而负标签中央非零，则正标签仍须有至少两个严格类；其中央值为零对此完全相容。

## 8. 同一原类的非中央非零代数整数

中央值的正标签自动为零，但 (1916.9) 还可以在同一个有限角色槽的另一临界权特化。固定兼容的复嵌入和 $p$ 进嵌入，令
$
 \nu_p=\widetilde\omega^{m-1},\qquad
 F_p=\mathbf Q(\mu_m),\qquad
 \mathfrak p\mid p
 \quad\text{由 }\nu_p(a)\mapsto[a]^{m-1}\text{ 指定}.
 \tag{1916.21}
$
这里 $[a]\in\mathbf Z_p^\times$ 是 Teichmüller 代表。由于 $m$ 为奇数，
$\gcd(m-1,2m)=2$，$\nu_p$ 的阶准确为 $m$，且是偶角色。$p$ 在 $F_p$ 完全分裂；以下赋值均以 $v_{\mathfrak p}(p)=1$ 归一。$F_p$ 只是本节的系数字段，勿与前文其他射类域记号混用。

全圆分特化角色改取 $\eta=\chi_{\rm cyc}^2\nu_p$；其有限部分仍为
$\widetilde\omega^{m+1}=\eta_0$，而 $X\mapsto(1+p)^2-1\in p\mathbf Z_p$。真实特化表示为
$
                       T_{f,p}(1)\nu_p^{-1},
$
剩余表示仍是 (1916.3)。由同一自由余链 (1916.9) 得 $z=p^r y$；此处没有使用中央非零，也没有添加 (1916.13) 的奇数额外一位。

记通常复 Gauss 和
$
                  g(\nu)=\sum_{a\bmod p}\nu(a)e^{2\pi ia/p}.
$
Loeffler–Zerbes 在线版本 §2.8 的约定为
$\tau_{\rm LZ}(\nu)=g(\nu^{-1})$，Lemma B.4 的实际角色和为
$\sum\nu(\sigma)^{-1}\sigma$。因此本次 Kato 的 Dirichlet 扭是
$\nu^{-1}$，不是 $\nu$。由于 $\nu(-1)=1$，
$
 g(\nu)g(\nu^{-1})=p,\qquad
 \frac{p^3}{\tau_{\rm LZ}(\nu)}=p^2g(\nu).
$
LLZ 的同一 $n=1$ 整性允许 $j=2=k-2$；LZ Theorem B.5(a) 的因子准确为
$2!p^3/\tau_{\rm LZ}(\nu)$。Kato Theorem 12.5 的临界指标此时为 $3$，正 Betti 号仍是
$(-1)^{4-3-1}\nu^{-1}(-1)=+1$。按 §5 相同固定周期读取，得到
$
 B'_p=\frac{2p^2g(\nu_p)L(f\nu_p^{-1},3)}{\Omega_K}
                        \in p^r\mathcal O_{F_p,\mathfrak p}.
 \tag{1916.22}
$
和中央情形相同，省去的 $p-1$ 幂等归一仅是 $p$ 单位。其代数性也完全显式：Kato 12.5 的像属于 $S(f)\otimes\mathbf Q(\zeta_p)$；经 $\sum\nu^{-1}(\sigma)\sigma$ 投影后，与 $g(\nu^{-1})$ 在 $\mathbf Q(\zeta_p)$ 的 Galois 作用下同以 $\nu$ 变换，故除后属于 $F_p$。

以同一个固定正 Betti eigensymbol、同一固定 $C_f$ 定义
$
 \begin{aligned}
 I_{p,\epsilon}
 &=\frac{C_f}{\Omega_M}
      \sum_{a\bmod p}\nu_p(a)
       \int_{a/p}^{i\infty}f_\epsilon(z)(pz-a)^2\,dz\\
 &=-\frac{2C_f p^2g(\nu_p)L(f_\epsilon\nu_p^{-1},3)}
                {(2\pi i)^3\Omega_M}
                 \in\mathcal O_{F_p}.
 \end{aligned}
 \tag{1916.23}
$
整性来自固定整数 Manin 格及 $(pX-aY)^2\in\operatorname{Sym}^2\mathbf Z^2$；角色加权的总和落在正 Betti 槽。负号与因子二可直接代入
$z=a/p+it$、$dz=i\,dt$、$(pz-a)^2=-p^2t^2$ 核验。对 $L(f\nu^{-1},3)$ 的 Fourier–Mellin 展开绝对收敛。

(1916.22) 与 (1916.23) 的比仍是 (1916.17) 的固定常数
$
                  -\frac{(2\pi i)^3\Omega_M}{C_f\Omega_K}.
$
固定有理 Betti 比较使它为固定代数数，并在除固定有限个有理素数外的所有地方为单位。也可不用中央值非零而验证这一点：本节 $s=3$ 的 Euler 乘积绝对收敛且非零，固定任意一个允许的 $p_*$，两个标准代数特化量的非零比已给这个同一常数的代数性；其固定数域中的分子分母范数只涉及有限个有理素数。故 §6 为方便所作的“若存在中央非零 $p_*$”分支并不限制本节。

因此，对每个标签及全部充分大原素数，
$
 \boxed{\quad
       I_{p,\epsilon}\ne0,\qquad
       v_{\mathfrak p}(I_{p,\epsilon})\ge r_\epsilon .
 \quad}
 \tag{1916.24}
$
非零性用 $3>(4+1)/2$，正处于算术归一 Euler 乘积绝对收敛半平面。它无需中央非零假设，故特别适用于正标签。R1915 最大 raw 格的正标签分支 $r_+\ge2$ 迫这个**非零**代数整数在原指定 $\mathfrak p$ 位被 $p^2$ 除。

(1916.24) 没有被称作矛盾：系数字段次数 $\varphi(m)$ 随 $p$ 增长，而且只控制指定一个 $p$ 位。各复嵌入的直接大小界至多为 $O_f(p^{5/2})$，其范数没有 §6 中小于 $p^2$ 的整数界。仍须证明同一个 $I_{p,+}$ 的指定 $p$ 进赋值不足二，或另给真正全局限制；不能把两个共轭端点或其他 $p$ 位重复计数。

## 9. 主源、量词及继续所需输入

各关键引用均按本文所用版本核对：

1. K. Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, Astérisque 295 (2004)：Theorem 12.4、12.5(1)（印刷 pp.221–222），Theorem 14.2(2)（p.235），§14.22 的固定 Betti/Hodge 整比较（pp.249–250），CM Proposition 15.21、Lemma 15.22（pp.266–267）。[原文](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=120)。未套用该文要求非 CM 大像的替代假设。
2. A. Lei, D. Loeffler, S. L. Zerbes, *On the asymptotic growth of Bloch–Kato–Shafarevich–Tate groups of modular forms over cyclotomic extensions*, Canad. J. Math. 69 (2017)：§2.5，Remark 3.6、Lemmas 3.8、3.10、Definition 3.9（pp.835–836）。[出版方全文](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/AF237CFD60836C63D28D513F904747B2/S0008414X00010749a.pdf/on_the_asymptotic_growth_ofblochkatoshafarevichtate_groups_ofmodular_forms_over_cyclotomicextensions.pdf)。
3. D. Loeffler, S. L. Zerbes, *Iwasawa theory and p-adic L-functions over Zp²-extensions*，§2.8 的 Gauss 和约定、Lemma B.4、Theorem B.5(a)，[作者预印本](https://arxiv.org/pdf/1108.5954) pp.38–39。
4. J. Nekovář, *Compatibility of arithmetic and algebraic local constants II*，(6.3.1)、(6.4.2)、(6.5.1–2)，其中准确给出所用 Flach 配对及有限模奇偶性。[作者全文](https://webusers.imj-prg.fr/~jan.nekovar/pu/tame.pdf)。
5. V. Blomer, G. Harcos, *Hybrid bounds for twisted L-functions*，Theorem 2，[作者全文](https://www.renyi.hu/~gharcos/hybridbounds.pdf)。
6. 原角色、导子及标签由 [R616](R616-original-CM-point-difference-and-explicit-height-basis.md)、[R1912](R1912-original-shallow-cubic-strict-CM-class-group-gate.md)、[R1913](R1913-original-six-p-crossed-Robert-coefficients.md) 固定；最大 raw 格加强由 [R1915](R1915-original-maximal-MW-lattice-and-two-CM-class-directions.md) 提供。

本文没有证明正根号的 $L(f_-\vartheta_p,2)$ 对所有充分大 $p$ 非零；即使它非零，原二择一仍可落在正标签。也没有将固定权四的“几乎全部 $p$”整定理移用于权随 $p$ 变化的形式。原浅三次覆盖、其他 raw 格以及整/非整全部异常曲线的两个素数投影仍开放。全文为符号证明与文献核验，没有运行数学计算或重启已登记探针。
