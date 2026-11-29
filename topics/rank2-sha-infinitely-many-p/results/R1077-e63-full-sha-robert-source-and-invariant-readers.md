

# R1077 — 固定 E63 的通常全 Sha 源、完整下降角色与不变读者

## 1. 两个独立有理点、完整 CM 导子和七处本原读数

**状态：已证明以下固定对象和原局部读数；主目标未完成。**

取 K=Q(δ)，δ=1+2ω，ω²+ω+1=0，κ=2−δ，barκ=2+δ；在 κ 处 δ↦2，ω↦4。固定 E:y²=x³+63。

### 1.1 两个有理秩方向

P=(1,8)、Q=(−3,6) 在 E 上。5、11 都是好素数。在各剩余曲线上取二挠点 (c,0)，分别 c=3、−2。标准二同源 Kummer 同态以 x−c 的平方类给出：其除子为 2[(c,0)]−2[O]，在根和 O 用首项延拓；亦可由三点共线时三个 x−c 之积为平方直接证明。模 5，P、Q 分别给非方 3、方 4；模 11，分别给方 3、非方 −1。故原 P、Q 在 E(Q)/2 独立。−63 非有理立方，E(Q)[2]=0，因而 rank E(Q)≥2。此证不用数据库秩、Sha 偶性或未经验证的点基。

### 1.2 四个本地因子和原始性

以 E₁:y²=x³+1 的 CM 型为准，ψ₀((a))=a/ε₀(a)，ε₀(a) 为模 2δ 的唯一六次单位。θ⁶=63 时原相似为 (x,y)↦(x/θ²,y/θ³)；所以 ψ₆₃=ψ₀(63/·)₆⁻¹，ε₆₃(a)=ε₀(a)(63/(a))₆。准确为

    ε₆₃(a)=ε₂(a₂) εδ(aδ) Tκ(aκ/a_barκ),
    f=4 δ⁴ κ barκ=252 O,           N(E/Q)=3·252²=190512.      (1)

Tκ:F₇×→μ₆ 是取 κ 处剩余的逆，aκ、a_barκ 各在相应剩余域用普通 F₇ 表示。最后的 N(E/Q) 是此 CM 角色诱导的权二新形式导子 |disc K|Nf。

在 2 处，63/(−1)=1−64 在 Q₂ 是六次幂：在 1+4Z₂ 的平方像中取平方根后，立方为自同构。−1 的六次 Kummer 角色为其二次角色；K₂(i)/K₂ 从 Q₂(i) 基变换给 χ₋₄∘N。因此

    ε₂(a)=T₂(a mod 2) (−1)^((N a−1)/2),

其中 T₂:F₄×→μ₃ 按唯一奇阶提升。1+2b 的范数模 4 是 1+2Tr(b mod 2)，迹满，故 4 正是此处导子。

在 7 处，R374 §§1–3 原 (4) 给 (−28/·)₆=u₇，u₇=π₀/barπ₀ mod 7，π₀=a/ε₀(a)。这给 7 的本地单位因子 Tκ(aκ/a_barκ)。63/(−28)=−9/4 在 7 是单位；在剩余特征 7、六与 7 互素的局部域，单位的六次根扩张无分歧，故这一步不改两支的惯性。它们分别为 aκ 与 a_barκ 的本原六次角色；二者导子都恰一次。这里没有把两支当作同一个几何七点。

在 δ 处，写

    aδ=(−1)^i ω^j 4^k(1+δ³)^l mod δ⁴,
    εδ(aδ)=(−1)^i ω^(j+l).                                    (2)

i 模 2，j,k,l 模 3。μ₆ 给模 1+δ² 的全部单位，1+δ² 上对数与加法格互逆，4=1−δ²、1+δ³ 给 δ²/δ⁴ 的两独立分次，故确为 54 个单位的唯一表示。7 在 Q₃ 是平方，√63=3√7 属 Kδ；立方根 ∛63/δ 的立方的 δ 赋值为 1，是 Eisenstein 统一元。其三次扩张的非平凡自同构使统一元乘 ω 或 ω²，差的扩张域整赋值为 4。唯一上下分歧跳数为 3，故相应导子 δ⁴ 恰切。

补充核定 (2) 的原相位。六次 Kummer 角色在 δ 的立方部分于 Z₃× 上平凡，因复共轭固定自变量并反转 μ₃。在全局单位 ω 上，(63/(ω))₆=1；2 处二次修正为 1，7 两支贡献 ω²，故 δ 的立方部分取 ω。令 a=1+2δ³=1−6δ，Na=109。模 (a) 有 δ≡−18、ω≡45≡63²，所以 (63/(a))₆=63¹⁸=1。2 的二次部分因 109≡1 mod 4 为 1，7 的两模比为 3/6=4↔ω，因此 δ 的立方部分在 a 上为 ω²。又 a≡(1+δ³)² mod δ⁴，得 1+δ³ 取 ω。原 ε₀ 在 δ 是模 δ 的符号，即 (−1)^i。这证明 (2)，并给 (1) 逐素的原始性。全局单位 v 上 ε₆₃(v)=v。

### 1.3 全部 3888 个非坍缩父标和首个原局部矩

在物理 E₁ 上固定由上述 θ 和同一周期运输的本原 f 点。令 h=4δ⁴barκ。CRT 把每个实际标记唯一写为 T=U_a+B_b，其中 U_a=[Tκ(a)]U₁∈E[κ]×，B_b 是 E[h] 的本原点，b=(b₂,bδ,b_barκ)∈(O/h)×。共有 12·54·6=3888 个不同 B_b；a∈F₇×。写

    ε_h(b)=ε₂(b₂) εδ(bδ) Tκ(b_barκ)^−1 .
    ε_h(v)=1 对所有 v∈μ₆，ε₆₃(a,b)=Tκ(a) ε_h(b).             (3)

取 div V=Σ_{a,b} Tκ(a) ε_h(b)[U_a+B_b] 的正物理 Robert 单位张量，负型作外系数共轭。其度与两 Abel 分量均零：对每一 CRT 坐标，总有另一个非平凡因子可求和。固定原乘法规范不影响下述对数微分。若把符号定义成标记 −T，须同时作 U₁,B_b 的同一换号，不能只换局部式的号。

在固定 κ-adic 嵌入，E₁ 在 7 普通。[κ] 的微分在剩余域为零，次数为 7，故其特殊纤维纯不可分；[barκ] 的微分为单位。E[κ] 在此盘退化到 O，E[h] 则全 étale，不同 B_b 有不同特化。t=−x/y 精确满足 t([v]P)=v t(P)。u=t(U₁) 有 vκ(u)=1/6（vκ(κ)=1）：[κ](t) 的一次系数 κ，第一个非零模 κ 的系数在七次，是单位，2 至 6 次系数被 κ 整除；非零小根的 Newton 边即给此值。

在 B_b+P 的 t 盘，全部水平零极严格为 U_v (v∈μ₆)，权 ε_h(b)v。其他 3887 个父盘不交。逐标量除出这些线性因子后，余为整正规单位乘垂直常数，其对数微分系数整。原投影至多除六，亦是 7 单位。令 F_b(t)=(dlog V(B_b+P))/dt，则

    F_b(t)=ε_h(b) Σ_{v∈μ₆} v/(t−vu) + G_b(t),
    G_b∈O_local[[t]],      F_b(0)=−6ε_h(b)/u+O(1).              (4)

更一般，[t^(m−1)] 的极部恰为 −6ε_h(b)u^(−m) 当 m≡1 mod 6，否则为零。特别 (4) 逐盘真非零，估价恰 −1/6。其整盘水平除子在物理 μ₆ 的 +1 权，和本原 eτ 的 μ₆ 限制相同；外共轭 V_− 在共轭系数嵌入同样读一次。若在固定 κ 物理嵌入直接取 barε，则首次为 m=5；这两种读法不可交替混用。

ε_h(vb)=ε_h(b)，3888 个父标形成 648 个自由 μ₆ 轨，各轨六个首项同号。未加权总和的首极因 ε_h 在三个父分量上各非平凡而为零。保全父标的固定量为

    Σ_b ε_h(b)^−1 F_b(0)=−6·3888/u+O(1) ≠0 .                  (5)

3888 是 7 单位。少了 2、δ、barκ 三个非平凡匹配相位中的任一完整因子，该首极便在相应单位群求和中消掉。(5) 是本原物理角的一阶固定读数。由原 E₆₃ 的坏 Selmer 条件控制这一特别的有权父平移，还须独立证明。

导子相位所用原六次互反见 [R374](R374-original-degree-seven-reciprocity-fixed-sextic-curves-and-periods.md) §§1–3；本节在此逐素补齐63的本原导子，不据数据库秩推断全Sha。

## 2. 通常全 Sha 的原全射线两变量类与当地整 Coleman 源

**状态：已证明(E1)–(E4)的原坏必要条件；未证无穷p非零。**

取 $E:y^2=x^3+63$，物理微分 $dx/(2y)$，$K=\mathbf Q(\delta)$、$\delta=1+2\omega$。取任一 $p>253$ 在 K 惰性，$\Phi=K_p$、$\mathcal O=\mathbf Z_{p^2}$、$q=p^2$、$\Delta=\mu_{q-1}$、$\tau(a)$ 为 Teichmüller 部分。以下使用本曲线已另核的完整 Hecke 角色
$$
 \psi((a))=a/\varepsilon(a),\qquad
 D=4\delta^4\kappa\bar\kappa=252,\quad\kappa=2-\delta.
$$
这里 D 是实的导子生成元，$\varepsilon$ 在 2、δ、κ、barκ 四处本原且 $\varepsilon(u)=u$ 对 $u\in\mu_6$。在任一分支不得合并后两个 7 标签。写 $r=\mathrm{rank}\,E(\mathbf Q)\ge2$（另证）、$t_p=\mathrm{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$、$s=r+t_p$。p∞-Selmer 有限余生成给全 Sha 初级群无限等价 $t_p>0$。

### 2.1 全球 Selmer 维数与行列式

局部根数为 $W_2=-1$（$v_2(63)=0$），$W_3=-1$（$v_3=2$ 且 $63/9=7\equiv1\pmod3$），$W_7=(-1/7)=-1$（$v_7\Delta_E=2$，$12/\gcd(12,2)=6$），$W_\infty=-1$，其余良好。总根数为 +1。因此 $s$ 为偶数，若全 Sha 初级无限，有 $s\ge4$。这里用 Várilly-Alvarado, *Density of rational points on isotrivial rational elliptic surfaces*, Lemma 4.1、Proposition 4.3 的无条件局部式，以及 Nekovář, *On the parity of ranks of Selmer groups IV*, Theorem 1(a) 在 $k=k_0=k'=\mathbf Q$ 的 Selmer 奇偶；E 是 CM 模曲线的 Hecke theta 形式所对应的椭圆曲线。没有使用代数秩恰为二或 Sha 有限。[局部根数](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-s.pdf)；[Selmer 奇偶](https://webusers.imj-prg.fr/~jan.nekovar/pu/parity4app.pdf)。

取原 CM Tate 基、$V=T_pE\otimes\mathbf Q_p$ 视为 $\Phi$ 线，$W_0=T_pE^{-1}(1)$、$W=W_0\otimes\mathbf Q_p$。$\rho$ 为 $V$ 的乘法角色；Weil 配对给 $\rho\bar\rho=\chi_{\rm cyc}$。通常 $H^1_f(K,V)$ 的复共轭为 $\Phi/\mathbf Q_p$ 半线性，其不变量经二次限制与 $H^1_f(\mathbf Q,V_pE)$ 相同，因次数 2 可逆且局部 Kummer 条件可作 res/cor。半线性下降给 $\dim_\Phi H^1_f(K,V)=s$；$W=\bar V$ 同维。惰性唯一 p 位的 $H^1_f(\Phi,V)$ 是一维 $\Phi$ 线，非挠点的实际形式对数非零，其 CM 倍张满；$H^1_f(\Phi,W)$ 同理。非 p 坏位的惯性有限标量非平凡，由 $\varepsilon$ 在 2、δ、κ、barκ 本原；pro-ℓ wild 的非平凡剩余作用或 tame 非平凡的有限素于 p 标量使有理惯性上同调全零。有限两变量 jet 在此未分歧。其它非 p 良好位有理非分歧修正按 usual 条件；局部 Kummer 有理像皆零。对全域每个 relaxed $W$ 类以对偶侧的真实 MW 类作全局 Tate 互反，唯一 p 位的像正交整个 Kummer 线，即在 $H^1_f(\Phi,W)$ 中。因此基域 $H^1$ 等 usual，维 s。全局 $H^0=0$，Euler 特征为 −1，$H^2$ 维 s−1。

取 $\Lambda=\mathcal O[[\Gamma_+\times\Gamma_-]]$、$I=(U_+,U_-)$。$\Gamma\cong1+p\mathcal O$，$s_\pm(a)$ 为 $\log\langle a\rangle$ 在 p 级实/虚基的坐标；$\mathbb W$ 的普遍作用为 $W_0$ 乘 $[g_a]^{-1}=(1+U_+)^{-s_+(a)}(1+U_-)^{-s_-(a)}$。在完整射线 $L_j=K(Dp^j)$ 用
$$
 B_j=((\mathcal O_K/D)^\times\times(\mathcal O_K/p^j)^\times)/\mu_6,
 \qquad \chi_f([t,a])=\varepsilon(t)\tau(a)^{-1}.
$$
该有限角色在对角六单位平凡，导子是 Dp，无穷主单位扭转为 $\langle a\rangle^{-1}$。取独立平滑 $c=253=11\cdot23\equiv1\pmod D$，$(c,6pD)=1$。Johnson-Leung–Kings, *On the equivariant main conjecture for imaginary quadratic fields*, Definitions 3.2、3.5（式 8–9）、Lemma 3.7 说明 Kato 逆 theta 的真范数、张量指定 Tate 基及真迹给此有限角色的规定类。Theorem 5.1 给该本原角色的秩一、挠及 determinant 整格，不需其等变 μ 猜想。有限群环上对主单位的连续扭转为群环自同构，按 Lemmas 4.7、6.1 的同一基变换运送各有限层 Tate 基和 Frobenius，得到 $\mathbb W$ 的原类 $\mathcal Z$；全部 $c^2-c[g_c]$ 的增广 $c(c-1)$ 是单位。[JLK 原文](https://epub.uni-regensburg.de/13800/1/MP52.pdf)。

在 $R=\widehat{\Lambda_I}=\Phi[[U_+,U_-]]$ 上，perfect complex 闭点特殊化为上述基域上同调。极小自由模型为 $R^s\xrightarrow{D_0}R^{s-1}$ （次数 1、2），$D_0$ 的元素皆在 $IR$；一般秩 $s-1$。行列式基的闭链向量是极大有符号子式乘一个 R 单位，每一项都在 $(IR)^{s-1}$。置 $h=s-1$，于是 $\mathcal Z$ 到 $H^1(K,\mathbb W/I^h)$ 的像有理为零。整 jet 的模 p 各分次上 $[1,-1]$ 作用为 −1，$H^0=0$，乘 p 长正合列给其 $H^1$ 无 p 挠。因此该**系数截断**的上同调像整为零。

对 $k\ge1$、$j=k+1$，取 $u_j=({}_c\theta)^{-1}(\varpi/(Dp^j))$。在原 $L_j$ 的模 $p^k$ Kummer 张量中，全 Sha 初级无限蕴含
$$
 \sum_{[t,a]\in B_j}\varepsilon(t)a^{-1}
     (1+U_+)^{-s_+(a)}(1+U_-)^{-s_-(a)}[t,a]u_j
                      =0\pmod{(p^k,I^3)}.                       \tag{E1}
$$
这是同一有限原始类限制后的 Mackey 全迹。$1+p^{k+1}\mathcal O$ 的坐标在 $p^k\mathbf Z_p$，$2$ 可逆，故零、一、二次的六个系数均与提升无关。$[1,-1]$ 在 $\mathbb W/(p^k,I^3)$ 上作用 −1，此射线平凡化系数；阿贝尔群的中央元 −1 也使限制的膨胀核为零。全部 $a^{-1}$ 是完整 Tate 权，cyclotomic 已在单位 Kummer 中。

### 2.2 真物理映射和当地整格

E₆₃ 是 E₁ 的正实六次扭转，取 $\theta^6=63$、$\theta>0$，$(x,y)\mapsto(\theta^2x,\theta^3y)$。真实 Betti 基为 $\varpi=\Omega_{63}/(1-\omega)$（$\Omega_{63}$ 实周期），$\bar\varpi=-\omega\varpi$。实导子 D 给 $T_t=[t]\varpi/D$、$\bar T_t=T_{-\omega\bar t}$。$C=(1-\omega)^{-1}$，权 $I_t=C\varepsilon_t+\bar C\bar\varepsilon_t\in\{-1,0,1\}$。$C(-\omega)=\bar C$ 及 Hecke 共轭相容给复共轭不变；$G_K$ 在标记的标量 $a/\varepsilon(a)$ 有 ε 值一，故 $\sum I_t[T_t]$ 有理。$I_{-t}=-I_t$；Pic 类是有理挠点。5 处好约化群有 6 点，形式核无挠；无有理二挠因 −63 非立方，无三挠由 $x(x^3+252)=0$、63 非平方及 −252 非立方。故该 Pic 类为零，唯一有理 $M(O)=1,\ \mathrm{div}M=\sum I_t[T_t]$，且 $M(-P)=M(P)^{-1}$。对与 D 互素的任意 $\alpha$，推前除子及奇度核中的 $Q,-Q$ 配对给
$$
                       [\alpha]_*M=M\circ[\varepsilon(\alpha)^{-1}].        \tag{E2}
$$

$m=D=252$，$h_t(O)=1,\ \mathrm{div}h_t=m[-T_t]-m[T_t]$。$P_w=[D^{-1}w]\varpi/p^j$（逆取模 $p^j$）。写 $\Theta_j(f)=\sum_w w^{-1}[g_w]^{-1} f(P_w)$，均用加法 Kummer 记号。原 Kato 逆 theta 与 $\psi_c(z)=\sigma(cz)/\sigma(z)^{c^2}$ 差常数。其 Galois 评价以真 CRT 准确分作 $P_w+T_{p^{-j}t}$，共同 CM 单位相位在 θ 上平凡。$t,-t$ 配对、六重 CRT 商及 $cT=T$ 给
$$
 (\psi_c(P+T)/\psi_c(P-T))^m=h_t(cP)/h_t(P)^{c^2}.
$$
同除子且 O 值一。令 $F_\varepsilon=\sum_t\varepsilon_t h_t$；全 w 重标 $w\mapsto cw$ 后，在 (E1) 截断以前的原和为 $-\varepsilon(p)^j(c^2-c[g_c])\Theta_j(F_\varepsilon)/(12m)$。$F_\varepsilon([u]P)=uF_\varepsilon(P)$，$F_{\bar\varepsilon}([u]P)=\bar u F_{\bar\varepsilon}(P)$，所以 $\Theta$ 只留第一项。$\sum I_t h_t=-2mM$（除子且在 O 定标）遂给
$$
 \sum_{[t,w]\in B_j}\varepsilon(t)w^{-1}[g_w]^{-1}[t,w]u_j
      =\varepsilon(p)^j\frac{1-\omega}{6}\,
                  (c^2-c[g_c])\Theta_j(M).                       \tag{E3}
$$
原始全 ε 和保留零 $I_t$ 所在的物理标记；$M$ 经过这个投影才代表它。外部系数共轭给另一式。

$p$ 处 $a_p=0$，立方在 $\mathbf F_p$ 为置换；$\mathrm{Fr}_p^2=[-p]$，$\psi((p))=-p$ 故 $\varepsilon(p)=-1$。$E$ 的严格 LT 级数取 $[-p]s=-ps+s^q$，物理参数 $-x/y$ 与之有导数一的整同构（两余式皆 $s^q$，逐阶分母 $(-p)^n+p$ 赋值一）。$Q_j=(-1)^jP_1^{(j)}$ 真实满足 $[-p]Q_{j+1}=Q_j$，其中 $P_1^{(j)}=[D^{-1}]\varpi/p^j$。由 (E2) 及奇性，(E3) 是 $(M(Q_j))_j$ 的真范数系统比较，Coleman 函数即 $M$ 的实际严格展开。良好约化使全部素于 p 的原零极与 O 分开。$|(\mathcal O_K/D)^\times|=12\cdot54\cdot6\cdot6$；射线层与 $K(E[p^j])$ 的相对全局次数是该数除六，即 $3888$（CM 标量映射满，核取 $w=\varepsilon(t)$ 的 CRT 类）。当地未分歧扩张次数除该数；两边 res/cor 可消此单位。特别没有遗留 17 盘或单个 7 盘。Schneider–Venjakob Theorem 2.2 与 Remark 2.3 仅在真 $\Phi(E[p^j])$ 塔使用。[LT Coleman 对应](https://arxiv.org/pdf/1511.04922)。

最后，$\bar W_0$ 在原系数嵌入上的惯性为 $\tau^p$，Tate 对偶为 $\tau$，二者均非平凡；外部共轭互换。当地 $H^0,H^2$ 皆零，$H^1$ 的剩余维为二。对每一有限长 $\Lambda$ 商按 $(p,I)$ 分次，$H^0,H^2$ 继续为零，$H^1$ 对短正合列精确。相容提升两个剩余基并比较长度给 $H^1(\Phi,\mathbb W)\cong\Lambda^2$ 及对每个 $(p^k,I^h)$ 的准确基变换。故全球系数截断的零在当地给真实
$$
 \operatorname{loc}_p\mathcal Z\in I^{s-1}H^1(\Phi,\mathbb W),
 \qquad
 e_\tau(M(Q_j))_j\in I^{s-1}\mathcal U_\tau,\quad
 e_{\tau^p}(M(Q_j))_j\in I^{s-1}\mathcal U_{\tau^p}.            \tag{E4}
$$
后两项的 $I$ 分别按 $d^{-1}[d]$、$\bar d^{-1}[d]$ 作用；Shapiro 恒等系数只给单位 $|\Delta|$。所有固定因子在 (E3) 都是单位。特别坏时同一两层的原源各在 $I^3$。这一陈述属本曲线全 usual Sha 的必要条件；7 盘的任一局部首项仍须经 (E1) 或 (E4) 的完整同角读者。
