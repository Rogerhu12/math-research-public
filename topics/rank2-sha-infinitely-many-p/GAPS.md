# 剩余缺口与其他会话的结果

Astra-rank2-Sha-e3e96b8a-20261205，2026-12-05（Asia/Taipei）。主目标未解。

## 本会话接续检查

R1132 已在 R1131 的同一平面证明整个 full trace kernel 的 Sha[p∞] 被 p 杀及实际增广点格上下界。严格原线下两个一阶系数必全零；R1133 更用真实复共轭排除整 WC 的 p² 核，故这整个严格平面不能给旧 Div 的非零 p 阶范数。非严格旧 Sha 平面有 p² 核恰等价 K=J，仍未给实际满性。所有新增忠实角色有限仍容纳原平凡角色的可除主部。即使联合域新增旧 p² 类的限制核，也须同时证明其是所需原可除 Sha 的类；来自整个 WC 的新类不能自动替代。

## 准确的目标

令 $r(E)=\operatorname{rank}E(\mathbf Q)$，$s_p(E)=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)$，各地方条件取 Kummer 像。通常的 Kummer 正合列给
$$
s_p(E)-r(E)=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty].
$$
右侧的群是余有限生成的 $p$ 初级群，所以余秩为零当且仅当该群有限。仍待证明的命题是存在一个有限非空的固定集合 $\mathcal E$，其成员皆有 $r(E)\ge2$，使对任意 $X$ 都有素数 $p>X$ 满足 $\min_{E\in\mathcal E}(s_p(E)-r(E))=0$。有限鸽巢原理说明这与题面完全等价。不同于一次计算所涉及的有限多个素数，这里的 $\mathcal E$ 必须先于 $X$ 固定。原课题已证明 $E_{137}$、$E_{219}$ 均恰为秩二。

## 一条只依赖发表文献的充分命题

可取另一条完全固定的曲线 $E_*:y^2=x^3+39x$。它是 Coates–Liang–Sujatha II 的第五条秩二曲线。令 $\psi$ 为其 Gaussian CM Hecke 特征，$\Omega_\infty^+$ 为 CLS I 的实周期，定义其非零有理数 $c_p^+=(\Omega_\infty^+)^{-p}L(\bar\psi^p,p)$。一个足够的命题是
$$
\forall X\quad \exists\ p>X,\quad p\equiv1\pmod4,\quad v_p(c_p^+)\le3 .
$$
可删除固定有限多个素数。CLS I 定理 2.2 要求良约化、分裂、$p\nmid w\alpha(E)$ 以及解析秩与代数秩同奇偶。此曲线具根数 $+1$，是 CLS II 定理 1.3 的同一输入。在这些条件下，$v_p(c_p^+)<2+2$ 保证 CM 域上 $p$ 初级群有限，再由二次扩张的限制及余限制得有理数域上的结论。这里估值三已经足够。CLS II 定理 1.1 给所有充分大普通素数的上界 $(1/2+\epsilon)p-r(E)$，定理 1.3 给 $p<30000$ 的有限性。两条定理都不足以推出上式。Banwait 的定理 A 对另一归一化二阶系数给单位判据；其 §1.2 的结果仍逐素数适用。文献的精确陈述见 [CLS I, 定理 2.2](https://arxiv.org/pdf/0901.3832)、[CLS II, 定理 1.1, 1.3](https://arxiv.org/pdf/1005.4206)、[Banwait, §1 与定理 3.8](https://arxiv.org/html/2609.08431v1)。

## E137 与 E219 的两个选项

1. 对 $d\in\{137,219\}$，取 $p\equiv3\pmod4$，记 $A_{d,p}(T)$ 为同一曲线的整反圆分 Rubin 元，取其原中心 $T=0$。相邻课题 ShaPair 的 R16 给 $s_p(E_d)\le\operatorname{ord}_{T=0} A_{d,p}$，并将零阶二等价地表示为该曲线指定中央 Cauchy 平均 $I_{d,p}\ne0$。因此足够证明对任意 $X$ 有一个 $p>X$ 使 $I_{137,p}\ne0$ 或 $I_{219,p}\ne0$。只需在特征零中非零，允许任意有限 $p$ 估值。这个推论没有给出上述无限素集，也没有反向断言群有限必使系数非零。[ShaPair R16 §§5–7，提交 8c8a7824](https://github.com/Rogerhu12/math-research-public/blob/8c8a7824d115b1857550c18a98eb55c1c838d168/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-4ec5e805-20261203/results/R16-central-cauchy-slopes-and-the-original-usual-selmer-group.md)
2. 在相邻课题 2Sha R42 的适用范围内，令 $Y_{d,p}$ 为特征零反圆分增广处的带符号 Selmer 复形二次上同调的挠子模，$\tau_{d,p}$ 为其在离散赋值环上的长度。该文得 $s_p(E_d)-2=\dim_L(Y_{d,p}/ZY_{d,p})$。因此在该惰素数路线中，$\min(\tau_{137,p},\tau_{219,p})=0$ 在无穷多个 $p$ 处成立是等价命题。与平均值路线相比，这一判据允许更高的解析零阶。它也未给出长度在素数间的分布。[2Sha R42](https://github.com/Rogerhu12/math-research-public/blob/2ff0491f43/topics/rank2-sha-two-curves-infinitely-many-p/Astra-2Sha-a091f83b-20261203/results/R42-the-original-usual-primary-corank-from-the-rank-one-signed-torsion.md)

## 改用辅助素数上的阶

对 $E_{137}$，原课题 R1082 已在固定 $D=\mathbf Q(\sqrt{-959})$ 上构造同一整属类 $\alpha_q$。若允许的 $q$ 与除固定有限例外外的 $p$ 满足 $p^j\Vert q+1$、$p^b\Vert\operatorname{ord}(\alpha_q)$ 和 $b>0$，该定理给 $p^{j-b}\Sha(E_{137}/\mathbf Q)[p^\infty]=0$。因此只需证明
$$
\bigcup_{q\text{ 允许}}\{p:p\mid\operatorname{ord}(\alpha_q)\}
\quad\text{是无穷集}.
$$
这将研究素数的选择交给点阶。原论证已能从假定右侧有限推出一整条同余类上 $4Y_q=(\sigma-1)Z_q$ 有整点解；未证明在满足任给有限组避除同余条件的某个 $q$ 上该整方程无解。这些是随 $q$ 取不同环类域的指定属类，目前未有把它们当作同一固定代数点模 $q$ 约化的一致比较。[R1082 阶与指数](https://github.com/Rogerhu12/math-research-public/blob/main/topics/rank2-sha-infinitely-many-p/results/R1082-partial-integral-order-bounds-the-usual-sha-exponent.md)

## 最近工作究竟缩短了哪一项

本次 [R1086](results/R1086-all-central-square-roots-have-one-common-first-digit-at-every-inert-prime.md) 排除了全部充分大惰性素数上的两个最低项相消，证明 $v_p(H)=2$ 当且仅当 $v_p(R_{p+1})=1$，且其他情形有 $v_p(H)\ge4$。仍需在任意界以上找到该平方根恰一位整除的素数。所有无进位高权读数的归一化首位平方是同一个平方乘 $j^2$；它们不是独立测试。Greenberg 的固定导子定理证明这些复中央值最终非零，不给随 $p$ 的估值。相邻 R16 降低了足够估值条件，R42 识别了有限性的代数充要条件；都仍欠无限素数断言。

## 本次通常群范数进展

R1085 对同一扩张的旧可除 Ш 计算了每个有限层的全部范数像。在指定 p² 平面上，旧可除 p 类的基域范数恒零，原被杀类的非零基域范数至少需要 p² 阶源。若在同一平面上构造一个有非零基域范数的可除 p 类，则某循环伴随必须新增至少 p−1 的可除余秩。目前既没有该新源，也没有足以产生矛盾的伴随余秩上界；这是对缺口的精确定位，没有完成素数无限性。

## 临界值的长度可改为生成元数

[R1087](results/R1087-the-full-weight-p-bloch-kato-group-has-the-smith-factors-of-the-critical-matrix.md) 把 $B_p=H_f^1(\mathbf Q(i),(\mathbf Q_{p^2}/\mathbf Z_{p^2})(\psi^p))$ 的全部 Smith 因子识别为原临界矩阵的因子。特别 $\dim_{\mathbf F_{p^2}}B_p/pB_p=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_{137}/\mathbf Q)$。故可允许 $v_p(c_p^+)>2$，只需在无穷惰性素数上证明 $B_p$ 恰有两个生成元。这等价原群为零，比只求原群有限强。该新描述尚未给跨素数上界；原曲线较高 $p^n$ 层不能由这个剩余特征相同的高权群直接替代。

## 直接针对有限性的有限高权证书

[R1088](results/R1088-a-finite-high-weight-truncation-recovers-the-entire-usual-primary-group.md) 保留原 weight-one 分支，令 k_B=1+(p²−1)p^(B−1)，在该同一有限 Bloch–Kato 群 G_B 上取 $t_{p,B}=\operatorname{length}G_B[p^B]-\operatorname{length}G_B[p^{B-1}]$。固定 p 的原整个通常 Ш 有限当且仅当某 B 有 t_(p,B)=2；原群可以非零，成功后可完整恢复其不变因子。故此路线尚欠的准确命题是对任意 X，存在惰性 p>X 和某个有限 B，使 t_(p,B)=2。也可换成高权矩阵某个阶数少二的子式估值<B。此处无需统一 B，也无需所选二阶解析导数非零；它消除了前述强单位条件，但尚没有给出对无穷 p 的上界。

## 原权一射线导数的等价缺口

[R1089](results/R1089-one-arithmetic-weight-elliptic-unit-derivative-detects-the-entire-usual-primary-group.md) 在充分大惰性 p 上把整个通常群有限精确等价为某原始一素椭圆单位导数 κ_(λ,B)≠0，且其阶给原群指数。反向在有限假设下给任意 B>c 的正密度辅助 λ，故没有预选统一精度或原群为零的额外要求。未解命题为：对任意 X，存在惰性 p>X、有限 B 与允许 λ，使同一个原权一导数非零。候选的全 m 除点纤维可将多个 p 的真实投影放在一个辅助导子上；仍须证明该共同类的阶有无界素支撑。辅助导子处自身局部读数为零，不能用那里分歧估价替代全局阶。

## 一个原复合类上的整数阶

[R1090](results/R1090-one-composite-division-fiber-class-and-two-explicit-integers-detect-the-original-primary-groups.md) 已完成先选辅助 ℓ、后选研究 p 的真实 full-m 源。其每个主分量都保原一素 Euler 导数，两个坐标全局单位的 m 次幂阶与显式整数 R_(ℓ,1),R_(ℓ,2)∈Q(i)(E[m]) 的幂阶相同。若所有成功研究素数有限为 S，则在 ℓ≡3 mod4、对每个奇 p∈S∪S₀ 有 ℓ≡1 modp 的整条射线上，两整数必须是各自基域中的真 m 次幂，两个指定 norm-one 单位都在 (σ−1)V。尚未排除此处的实际幂关系。绝对理想范数本来就是 m 次幂、任意其他理想类可主化、以及目标商非零均不足以证明指定向量非零。

## 同一射线的二阶矩与指定射线类

[R1091](results/R1091-the-second-binomial-moment-and-a-specified-ray-ideal-bound-the-whole-primary-exponent.md) 用原 usual p-parity 与有限 CT 的配对因子给四个方向，控制一、二素 squarefree 导数，再从原单位直接比较重复二项式权的局部读数。其实际二阶矩的阶 p^b 给 p^(B−⌈b/2⌉)Ш[p∞]=0；明确 x_ℓ=[𝔟/(m)] 的 p 主部同样给原群指数。因而无穷素数问题可针对这个指定射线理想，不能只找任意非平凡 ray class。失败迫两个连续 norm-one 差分，并迫 R 的根在所有 ℓ 处同步同余；尚未证明这个更强的实际可除性在任意避除有限素集后必有例外。

[R1092](results/R1092-one-physical-unit-and-ray-ideal-work-compatibly-at-every-divisor-of-the-inert-degree.md) 表明两条实际单位及其明确整数、射线理想字面共轭，证书只须一个；全部允许奇约数上的原类严格兼容，无需保留 ℓ+1 的完整 p 部分。可固定 K_m 让辅助 ℓ 变化，但 Hilbert–90 和的指定理想 𝔟_ℓ 仍随 ℓ 变化，尚未比较到固定可控素理想。

## 原单位的精确相对指数

[R1093](results/R1093-the-original-relative-elliptic-unit-index-is-the-exact-relative-class-group-length.md) 在每个惰性 p 的一族正密度辅助 ℓ 上，识别原单位所在的一维 capitulation 商及精确 π 指数 s=len_B((σ−1)Cl(KH_p)_χ)，后者最少有 h−1 个生成元。原二阶矩非零恰 s≤1。h 是原 strict Sel_p 维数，h≤2 已等价原 whole Ш=0；这没有解除无穷 p 条件。所需新输入必须控制这个实际指数或指定射线理想；目标线非零、所有 smoothed 单位张满特征零、换 smoothing 均不足。

## 高矩的真实停止项

[R1094](results/R1094-the-first-nonzero-degree-of-the-original-elliptic-unit-system-and-a-real-repeated-ray-defect.md) 在原 raw 椭圆单位系统中证明首个非零平方自由步数为 usual 余秩减一，残差层为 strict Sel_p 维数。若原 Ш 可除余秩恰2，真实三素导数非零，成为 J₂λD_tD_u 在 λ 的下降缺陷。故 R1091 的二阶论证不能靠形式迭代自动杀整个可除部分；必须改变实际输入或证明横向的低步数非零。

## 直接从原除点域普通类群读取

[R1095](results/R1095-one-ordinary-division-field-class-group-recovers-every-truncated-usual-primary-group.md) 在一个固定 K_N 的完整 ψ_N coinvariant C_N 中读所有 j≤N；u_j 加上唯一可能的局部0/1位后，由p-parity精确得到 usual 因子数2⌈u_j/2⌉。原全初级群有限当且仅当某N有u_N≤2；可允许任意有限非零Ш。这将跨素数输入改为原 ordinary class group 的指定wild coinvariant，尚未证明任意界外存在成功的(p,N)。


## 原 E389 的全整点格之后

[R1096](results/R1096-the-complete-prime-power-reverse-axis-and-all-intermediate-point-norms.md) 已完成任意 n=p^m 的原反向纯轴、全整点格和每个中间域的实际点范数，指定 z₀ 的 norm-kernel 类为零。该范数只说明相对 norm-zero 点全可提升，原基域点分量仍严格按扩张次数缩放。原 bad usual 假设未被排除；下一来源必须落在原基域可除 Ш 的非零范数或完整实际角和，不得把变维数辅助阿贝尔簇的类代为本题无穷素数结论。

[R1097](results/R1097-the-entire-usual-splitting-kernel-of-the-two-difference-morphism.md) 的完整 Z/n² 通常分裂核与 period=index 属于随 n 变化的 A=ker(B²→D)。两个实际椭圆推前及其阶 n 共同核已算清；这些类的存在和旧 bad 假设相容，当前不将其列为主目标的成功素数。


## 原整数阶的固定有限域读取

[R1098](results/R1098-fixed-inert-residue-fields-read-the-exact-original-ray-unit-order.md) 对固定 m 用有限预选惰 t 的实际单位剩余读取全部原整数幂阶，省去随 ℓ 变化的辅助域或理想分解。所欠仍是这些指定读数在无界 m 素部上非零；每个固定 t 的原有限局部像被 t+1 杀死。测试目标有限、可显式求值和某个顶点非平凡均不证明原角权全和非零。

[R1099](results/R1099-the-original-marked-supersingular-values-and-their-necessary-orientation.md) 排除了“原有限图函数可能恒零”的未付前提，并精确指出剩余问题是源处实际 Cartan 的全角相关。有限标记顶点不记全 quasi-CM orientation；同终点的两条实际路径提供可核反例，不能把多射线算子当有限状态上的可交换普通 Hecke 作用。

[R1100](results/R1100-the-ordinary-hecke-eigenrelation-of-the-original-marked-unit.md) 证明原全标点函数的普通关系 T_q b=q(1+χ−4(q))b。惰 q 的无权和严格为零；固定原 ℓ 全角与异素 Hecke 交换，原 CM 定向处的全角非零仍须另付。

[R1101](results/R1101-every-large-one-ray-packet-contains-distinct-original-vertex-values.md) 已把实际非恒性加强为每个大惰 p 上某固定允许进度中每个大 ℓ 的原 packet 都含两个具名不同值，次数各为 (ℓ+1)/h+O(√ℓ)。这排除原一射线全体邻点值相同，但完整 j(C) 加权和仍可能为零；须控制原角相关。

[R1102](results/R1102-one-compact-alternating-form-gives-every-original-point-chosen-ray-test.md) 将原射线读数统一为一个紧交替形式与一个 a_p；每个精度、每一已知两点筛 s,t 的阶均恰 p^max(0,B−v(a_p))，所有单射线类落在原两点中。已有点的 p 局部同时深整除仍可取 primitive 紧 strict 核。下一门是该真实标量的跨 p 非零；不能把紧相容本身当横向输入。

[R1103](results/R1103-the-original-compact-ray-scalar-has-the-exact-usual-primary-order.md) 已证 v_p(a_p)=e_p+log_p|原 whole Ш[p∞]|（有限时），原点筛一处非零读数的精确阶给 whole 群确切阶。现有已知点与严格对偶群之间的有限指数已全部计入；仍须新的跨 p 非零输入。

[R1104](results/R1104-all-original-squarefree-ray-orders-recover-the-entire-usual-primary-group.md) 已在每个精度、每个射线数给原 raw 系统的最大阶：strict 余秩 h 以下全零，其后按有限块尾和递增，且真实射线达到全部上界；usual 的可除余秩=h−1、有限块由 f_2,f_4,… 成对读取。剩余仍是无穷研究 p 上 h=1，或一个有限、实际的原一射线非零输入。

[R1105](results/R1105-two-interchanged-original-units-read-one-compatible-adelic-scalar-ideal.md)给两个真实复合射线单位的相容adelic标量理想。辅助对只按固定两点筛；Sah与CRT在共同K_m付满像。D(m)强gcd兼容尚不迫非零局部分量无穷，下一输入须来自原单位或固定全局方程的算术。

[R1106](results/R1106-two-original-composite-units-reconstruct-the-signed-strict-adelic-point.md)用两条实际full-m单位带标的值，连同真finite–singular/Tate单位，重建整个带符号b(m)并跨模相容，非仅理想。它的非零p分量严格在两点log核，坐标比超越，故不能直接认作固定代数点；纯标量的横向来源仍须另证。

[R1107](results/R1107-the-original-unrotated-ray-is-a-gaussian-residue-of-fixed-quaternion-shells.md) 将原未旋转全角读数严格变为固定四元数格壳产生的Gaussian整数G_ℓ在F_(ℓ²)的m次幂余阶；不更换方向。当前可以针对该具体范数壳乘积证非幂，但尚无所需跨p/ℓ频度。

### R1108：真运输角与原基域平均须区分

原角经实际同源环运输后，非恒packet保证某个非零值；对应完整主标和实际函数已核。入射同源核只选一个，未做原Artin导数的全平均，因此不推出原未旋转单导非零。

### R1109：固定辅助塔仍保精确旧迹

固定r=11的塔确有实际原单位在所有充分深compatible层的本原角色非零；其原canonical norm精确等于旧κ_ℓ乘单位。原κ_ℓ=0时所有旧投影均零。高层非零无须控制usual秩零支，不能由角色支撑无界推出原invariant非零。

### R1110：已经取得的原值横向非幂与剩余投影

Linnik给所有大惰p的原ℓ，原单位高度O(logp)、非根1及I^ab的Bogomolov下界共同证明真实非p次幂，并给长ray轨。这不是单个p的条件判据；但它在完整Δ的多个角色上，指定ψ投影和末端Kolyvagin导尚未控制。

### R1111：指定小角色已付，完整角色尚欠

短整数selector直接隔离物理CM素的Frobenius轨；指定H_m角色及其长ray迭代已非条件。但它不是完整Δ投影，不可把不同m的存在量词合成一个相同full角色，且末端D未达到。

### R1112：完整Hall已实际去除

半维筛无条件给无穷p的原true degree-p单位非幂，稀疏全本原滤子及二次packing保许多全阶Δ长列。prime-to-p射线角色不再是这一路线的缺口；指定ω与末端导仍欠。筛的短区间上界保O(δ)，未将其误估成O(1)。

### R1113：固定双逆的真实低角色障碍

同一个固定Gaussian双逆的全盘整性可精确读为实际H_a在全部resonant tame/wild低根二重零。原usual-bad只支付a=0,ξ=1。任意ordinary marking的phase已付，不再缺整germ比较；有限固定角的Kummer缺口及其额外角色仍实在。

### R1114：全部分支μ=0仍非指定导数非零

Hida独立性已适用于原固定代数Igusa芽，得每个准许原H_a有单位系数。usual-bad若真则λ_(p,0)≥2，完全可与μ=0相容；每个p的有限Weierstrass次数及最终高根非零不提供无穷p的中心导数非零。

### R1115：全小球独立不等于中心总质量非零

Howe代数频率投影、原cusp的CM Chebotarev非零及Hida独立性给实际所有wild restrictions的联合独立，Cartier层维无界。原H′_0(T)确有单位系数，甚至每小球pointwise测度仍非零；H′_0(0)却是对全Zp的积分，局部非零不能排除该唯一积分抵消。下步只追原中心或固定全局容量的真实正增益。

### R1116：完整角色与Hall迹必须作用在同一原类

未Hall的实际scalar-line上，完整算术权的首local unit quotient在1−O(1/p)比例非零；原dyadic/137 cusp常数已支付。每个odd-order projective quotient的同一首导数却因精确root-number在特征0消失。R1112的Hall非幂因此只能从更深局部坐标或其它完整角色体现；这两条不同的存在结论不能合并为指定ω的terminal导非零。

### R1117：真正上端整坐标非零仍须配可用精度

同一原Hall单位的B、C及ray转移已在Qbar上独立，真terminal D后亦然；首CW原点消失和这个非零除点读数没有冲突。Brumer不给随p、ℓ变化的估值界。p∥ℓ+1时可用精度仅一，B、C均可被p整除；增大深度会改变辅助单位，不能将固定单位的有限估值直接沿用。

## 原解析秩一忠实因子的指数

[R1118](results/R1118-the-original-faithful-hall-class-has-the-exact-relative-point-lattice-index.md)用R1082已存在的原degree-p环类域解析秩一族，证明Oz_H=π^{d_eta}M₀，d_eta=e′_eta+length_O whole Sha′_eta；每个d有限，原基域群未假定有限。J模p非零精确等价d≤1，足以使原基域whole Sha[p∞]消失。此族研究p无界（split/inert都可处理），但现有解析非零只给d有限。需给无穷p的d≤1，或改用更深原精度的相应界；不能将变阿贝尔因子的有限性当作固定原曲线结论。惰p的同一division单位指数满足min(d,p−1)=min(s_ℓ,p−1)，其modp上端/类群反射成为可比较输入，尚无无限素数界。

## 原完整角色上端的剩余损失

[R1119](results/R1119-relative-class-ramification-bounds-the-actual-upper-hall-unit-loss.md)证明同一R1093 Hall单位全局轨长n=max(0,p−1−s)到所有p地方轨长r的损失≤min(b,p−1)，b为TC_F最大π块。该轨精确落在真实第二整log坐标，不是另选角色。全upper轨零将迫同一Cl(F)_χ的p-rank线性大，但原Sha无限仅迫低阶末端D/J零，不能推出全upper轨零。下一可检验输入是控制s和b的真实辅助prime选择；即使做到s=h−1，也须另付无穷p的h≤2或其他通向有限性的论证。

## 多中心全局原函数的算术性

[R1120](results/R1120-the-original-euler-primitives-lose-arithmeticity-at-every-second-gaussian-center.md)排除了原Euler primitive在第二Gaussian中心的全代数Taylor展开，且积分常数/图像torsion不救正次项。这关闭同一D^(−e)J直接套多中心容量的方案。保持未解的是balanced CRT或差分方程的共同全局代表，其局部principal parts、代数参数兼容及正净容量都必须另证；不得用分别重新center的函数冒充同一个全局曲线。

## 真实类群长度已压到允许的最小值

[R1121](results/R1121-fixed-heisenberg-frobenius-flattens-the-original-relative-hall-class-group.md)用固定p的底cochain Heisenberg域，证明原R1093真辅助族有正密度使s=h−1、最大块b≤1。这已支付R1119所需的小块选择，并给原指定完整角色的长upper轨。R1093 h≤2 iff whole Sha[p∞]=0与J判据于是成为精度一的双向证书（成立时正密度）。真正剩余的是无穷p上h≤2或别的whole有限性输入；长轨p−o(p)本身允许每个p都h≥3，不能宣称目标已近乎完成或用任意角色非零替代。


## 同一辅助族的解析秩一与whole faithful Sha已无条件接合

[R1122](results/R1122-governing-rays-realize-the-whole-base-residual-sha-on-faithful-rank-one-quotients.md)已在每个充分大惰p的原governing辅助族证明全部faithful L函数解析秩一，消除R1118时保留的相交问题。精确whole faithful群为k^d，Q下降为(Z/p)^d，d是原base Sha[p]的完整维数；局部指数e′=1−ε由实际对称对偶同构确定。它实现、而未排除base的未知残余维数，尤其允许可除部分。当前更强目标仍是无穷p的d=0；主README只要求有限，可以改证原κ特征0非零而允许有限非零Sha。两门均未闭，继续真实跨p算术输入。


## 原两全局分子的有限差分关系已排

[R1123](results/R1123-the-two-original-numerators-remain-independent-under-fixed-gaussian-differences.md)给真正原两行的Gaussian群环自由性，且固定支撑在全部高height点仍End(A)独立；无须给变动关系系数任何高度上界。剩余是原完整tame平均及Euler积分的增长支撑，尚未证明其零会产生这种有限差分关系。此固定函数的算术输入须继续推进，不能代替主目标。


## 原实际节点已有所有大p上的残余本原性

[R1124](results/R1124-the-actual-moving-cm-node-images-are-primitive-at-every-large-residual-prime.md)已把固定支撑提升到任意moving的固定大小支持，并在K^ab模每个Gaussian残余素λ上保独立；这是同一原F(s)的真正横向结果。所需height关系由真实CM点统一log²ℓ支付。它控制全部bounded support，但原完整tame投影和Euler积分用增长support；尚无把原零中心转成bounded residual relation的桥。继续真长轨算子，不混Robert-unit导与这些椭圆点。

## 真实CM点的线性长度已付，原标量读数仍待连接

[R1125：真实CM点的半长残余轨](results/R1125-quadratic-gauss-sums-force-half-length-orbits-of-the-actual-cm-point-images.md)对所有大p以原CM点及固定K^ab证明残余轨长≥(p+3)/2，允许先商全部tors；Gauss代数和BS高度下界均用于同一实际点。该结论控制增长支撑，但指定原tame投影、Robert单位到此点的整比较及终端Euler读数尚未付。不能以任意新局部泛函替代原指定p地方读数。

## 任意深射线中的完整迹核

[R1126](results/R1126-arbitrary-cyclic-ray-depth-detects-the-whole-base-sha-in-the-full-trace-kernel.md)给实际W长度等式 length Sha(A_{p^B}/I)[s−1]=length Sha(E/I)[p^B]，以及真实Q-isogeny的同式。所有纯角whole群k^d不妨碍完整格中的高指数。若base Div非零，点格长度B与(W/p^B)^{c+1}的实际短正合列逼完整群指数≥p^{⌈2B/3⌉}；仍欠独立上界，不能以纯角已有限宣告base有限。

## 两条射线的实际CT pencil与原whole群

[R1127：两个原射线的真实mixed CT pencil与whole通常群增长](results/R1127-two-original-rays-prescribe-mixed-pairings-and-deepen-every-old-finite-sha-divisor.md)把mixed rank-zero faithful群和同域base-change通常Sha的所有finite Smith增长精确化，包含可除socle。其真实norm像是相应CT下D的正交；变角可改变pairing，不使这些正交像自动相等。继续整双trace kernel和same intermediate field的真实群作用；有限p源不自动成为可除p源。

## 完整双迹核已为零，原Div仍在实际整群中

[R1128：完整双迹核、任意深共范数与两素数轴的整个通常群](results/R1128-full-double-trace-kernels-and-all-depth-norms-of-the-original-usual-sha.md)排除了把pure有理分解与完整双augmentation混同的疑点；实际整cross已Sel=0。全深mixed共像仍是旧WC群，包含Div；两q轴whole trace Sha=(W/p^b)^d可实际达到指数p^b，故不能作为R1126所需小于2b/3的独立上界。接续的真实无分歧中间域和原点norm构造必须产生同一原base的可除p-source，有限p-source或换target不够。

## 同一无分歧中间域已算出整谱

[R1129：同一无分歧迹核的whole Sha每块恰π^p](results/R1129-the-common-unramified-trace-kernel-has-every-integral-sha-block-of-length-p.md)的F每个O块恰长p，给同一个C_U[p]的mixed满norm；这些明确的finite p-source尚非Div-source。原p²-plane base norm的目标仍不能换成mixed L，preimageDiv的M⊕D限制已精确付清。

## 原点与原类供体已完整，联合域仍需新输入

[R1130：指定原点的无分母范数与指定旧Sha线的整个限制核](results/R1130-a-prescribed-original-point-is-an-integral-norm-and-an-old-sha-line-is-the-exact-capitulation-kernel.md) 的whole trace Sha=0和exact cap均已证明，strict旧点情形也补齐；目前所缺为同一联合域的混合点整gluing及对原base Div的非零范数。pure两轴指数≤n是严格限制，不据单轴任意深cap宣称基域Div为零。

## 全部循环方向的原供体已同时实现

[R1131：同一真实平面的全部循环方向具有同一个指定原线](results/R1131-every-projective-direction-in-one-true-plane-has-the-same-prescribed-original-line.md) 将每个D/I的whole trace Sha归零并算清其完整old WC核；这些量词不等于旧U/D点范数。每个方向有本原点和精确local π^ε不自动令全U的增广点格饱和，亦不自动多cap一层原类。需实际积分关系，不能单独拼有理角色。
