

# R295续：固定CM投影与有向Hecke读数

承接 [原混合导子与theta续卷§§18–32](R295-original-s-mixed-conductors-and-magnetic-translates.md)。各节仍是同一原S路线；本课题主目标未完成。

## 33. 固定有理CM投影、双退化迹与原零质量

沿 ordinary-cm-product 与 ray-hecke-moments 两稿。将目标 p 也限为在固定有限正规射线域 F 完全分裂、避开此前全部固定坏素。这是原 R295 允许的正密度集合。可扩大 F 含 μ_L、所有固定余角域，保证 π,b、所有有限射线角色在两个 p 理想处的所需标量为1（π,b 指有限射线剩余为1，非其代数数值为1）。所有保留的 θ(ψ₁₇χ) 的 p-Hecke 两根均为 b 与 π；b 在选择的 p 位为单位。各 f 的 tame Nebentypus 在 p 取1。

在固定水平 Γ₁(L) 的权二经典尖形式上，取固定谱投影 P 到所有与 E₁₇ 在完全分裂于 F 的辅助素 Hecke 特征相等的新形式之全旧空间。该空间的源新形式是上一稿已证的固定列。良好 Hecke 算子在固定水平同时半单，保 Q 上的 q 结构。该特征条件因 a_l(E₁₇) 有理而在所有代数共轭下稳定；相应谱投影在固定有理良好 Hecke 代数中。确可在固定复化交换半单代数中先用各有限个互异的特征作 Lagrange 投影，加总后由 Galois 下降得有理投影。这一 P 及所需有限多枚好 Hecke 素可一次选出，目标 p 再避它们。P 同所有坏素 U_a 交换。

记 tr 是 Γ₁(L)∩Γ₀(p) 到 Γ₁(L) 的非归一迹。两个退化映射分别忘去 C 或商去 C。对权二微分，后者拉回为 pV_p（Tate 的 μ_p 商使 q↦qᵖ，dq/q 乘 p；L 标在商中的 diamond_p 因 p≡1 mod L 为恒等）。前者拉回为恒等的 q 级数。忘群推前复合前者拉回是 p+1，复合商群拉回是 T_p，因而 tr f=(p+1)f，tr V_pf=T_pf/p。于是对任何上述保留的源 f 及它在 L 的任一旧伸缩
    tr(f−πV_pf)=(p+1−π(π+b)/p)f=p(1−b⁻²)f.
这个因子特征零非零；它在所选位不应被臆定为单位。p-new 的两退化迹均为零（正交新空间与两旧拉回正交）；任何非所述 CM 型的 p-old 在迹后被 P 消去。任一保留的 f 的普通 p 线由 f−πV_pf 张成，其 U_p 本征值为 b，可重复任一 tame 旧向量。故上一稿真正的原首系数为
    C_p= a₁(P tr H_p)/(p(1−b⁻²))
       = Σ_a (6t_a)⁻¹ a_a(P tr e(Fₐ′+b⁻¹Gₐ′))/(p(1−b⁻²)).
这等式不要求 H_p 的各个其它本征组分消失。

另需剔清原 G 中的 ℓ_p(−17)。因为 b,π≡1 mod 4M，P_a(bx,by)=P_a(x,y)。对固定真 P_a，在 x 或 y 上删 π 整除和删 b 整除得到同一零阶 q 级数：用 x=πx′ 或 x=bx′（以及 y 同理），源权均不变、Norm 均乘 p；分别进行两变量容斥。于是 Fₐ(0)=Gₐ(0)=Tₐ。在完全分裂的辅助素射线上，零阶原和 Σ_{v unit}d_N(v) 各 N 恰为0（原 mixed primitive μ 质量零及逐轴逆容斥）。沿 p 回返求极限，并按原辅助删除 (1−V_l)² 逐个反演，得 H_p^0=Σ_a(6t_a)⁻¹U_a(1+U_p⁻¹)eTₐ 在所有该射线的 m 处系数为零。上稿同样的平方自由好素分离证明其保留 CM 首读数也零。在 P tr 后 U_p=b，一致得到
    (1+b⁻¹) Σ_a(6t_a)⁻¹a_a(P tr eTₐ)=0.
因 |b|_C>1，可除。原移位 ℓ_p(−17) 的整项在此总和准确消去，不能由该固定非零对数直接推出原一阶非零。余下两种真实单位图上的坐标对数差及其 b⁻¹ 仍须保留。

**相关Stark公式的实际范围。** 根核Darmon–Lauder–Rotger，*Stark points and p-adic iterated integrals attached to modular forms of weight one*，§3.2 Lemma3.2及Theorem3.3：在分裂p的rank(2,0)分配中相应regulator有一零列；其所证非零的Heegner乘积针对rank(1,1)，Theorem3.3另要求共同水平无平方因子。§1.1/§3.1对cuspidal weight-one源要求两个p根不同；本节p全split F使有限角两个根都为1。因此不能把该定理的非零结论接到本节的原CM总读数。这里只核范围，未采用未支付的Gross–Zagier或Stark比较。原文：https://people.maths.ox.ac.uk/lauder/papers/DLR.pdf 。

## 34. 所有有向Hecke读数与四个固定原CM角色

固定原 E₁₇、源 S,g₂、四类稿及 CSP 稿的 M，h_i 是 H_a 到 H₀ 的固定行列式一参照。今只需活类 a=2,4，记 c_a=1,δ；任意 N 是好 split 素幂的积，每个素可独立任选其上方理想决定 A、B=bar A，N=AB。所有这些素避此前固定有限外集。相位/整性证沿混合稿：在任意这种 N 上，源、目标完整68格传递只在 N 支撑，六单位稿同一对参考与整逆给活类的全部 d_N∈A₀μ₆，选择的固定 ℓ₀ 仍分开六数。目标 p 可限制为上篇固定域 F 完全分裂，以后辅助有理素 l 只需在 K 分裂。

### 1. 任意支撑的字面行列式一坐标

q=(x,y)，jq=(−bar y,17bar x)，G=[q,jq]P_{a,ε}，其中 P_{a,ε}=[[1,c_a/a],[0,ε/a]]。在原 g=G/B 上移去 w=εA/B 的首对角，得
    h′=diag((ε A)⁻¹,B⁻¹)G=[q′,jq′]P_{a,1}， q′=(x/(ε A), y/B).
这是有理矩阵的等式，因为新的 jq′ 乘 ε⁻¹ 恰是同一对角作用于旧 jq。整格条件亦逐项相容：置 X=x/A,Y=y/B，原 c_a q+εjq≡0 mod a 等价于 c_a X−εbar Y≡0，c_a Y+17 εbar X≡0 mod a。h′ 的分母仅在选定 split 支撑。还原核心在 diag(w,1) 的标量仍 B/√N，恰消 A/√N。遂原值在指定 ℓ₀ 的约化仅依 q′ mod aM，经 ev_i T⁺(h_i)T⁺(h′h_i⁻¹)D 取得。对活真元组取值均在 A₀μ₆，所给约化一一恢复原数。把每项的整性指示和 ε 求和计入，可用一张固定表 P_a(X,Y) 读取全部这些 N，绝不需要 A_m,B_m 在辅助轴回返。每标号原计数因子仍为 6t_a。

需保证延拓后的 P_a 有物理取向相位。令外部分裂 l∤4M·68 及固定坏集，取 λ 生成其一理想，r=ηbarλ/λ≡1 mod4（η∈μ₆）。即使 λ∤x，对有理 g 仍可取 g′=dgk，d=diag(r,1) 或 diag(1,r)，k=[[1,(c_a/a)(1−bar r)],[0,bar r]]。行列式未变，g′在 X,Y 的坐标恰将其中一个乘 r。此处无需新 q 表示某个实际整数斜率，因为在模 aM 的单位 r 有真实有理传递作延拓。CSP稿§1对任意 split 格链的真实正归一 T⁺ 严格复合，允许其分母重复任意次数。d在源固定截面线上、k在该活类像线上均取标量，正如取向边稿§2及全部取向角色稿§1–3；源端选择的 barλ 与目标端 λ 的复归一乘积为 l，恰等于两正归一 √l 的乘积，故两端总标量仍是
    τ_{a,x}(l)=χ_a(l)， τ_{a,y}(l)=χ_a(l) κ(𝔩)，
χ₂=(−4/·)，χ₄=(−2/·)=(−8/·)，κ=ψ₀/ψ₁₇。该证明在原物理像线上出发，也用于随后已经取向的像，因为这两个端算子各自只乘标量，不改变该线。原 deg34/deg2 的全部 CM 正负相位已在全部取向角色稿计算。det d·det k=1，并且 d 与 d_w 交换，故传递到任一所得 k(q′) 后，结果仍是真 d 初值乘所列六根单位，而 h′h_i⁻¹∈Γ。两条形式取向链若落在同一 q′ mod aM，固定 CSP 有限表示使末值在 ℓ₀ 相等，六相位分离使其在 K 相等。完全类似地，对两个独立单位旋转 x→ux,y→vy, ε→uvε，归一 h′ 仅首端乘 diag(v⁻¹,v)，在原 D 上为恒等（源 S 角0且 g₂ 角0）。于是可在所有已实现点之取向及单位轨上延拓一致，余轨置零。非整条目给零，因为外取向 r≡1 mod4，单位按所列 ε 换标，均保整性。ε 求和后的 P_a 因而分别 μ₆ 不变，且对每个外好 split 理想，在 X 或 Y 乘 r 的两种动作下分别有上述准确特征。

分治剩余类时先固定 (X,aM)、(Y,aM) 两理想及其生成元，除去它们，在两个有限射线单位群上作普通乘法 Fourier 展开；旧伸缩与非原始 Euler 删除仍保留。因为这些有限角色线性独立、取向不改理想层，每个非零分量 ξ_x(X)ξ_y(Y) 必须满足
    ξ_xᶜ/ξ_x=χ_a∘Norm，   ξ_yᶜ/ξ_y=(χ_a∘Norm) κ。
确实对每个外好 split l 求 ξ(r)，独立单位不变消掉 η，故得到在每个度一素理想的式子。由类域论及 Chebotarev 延至 G_K 上的角色相等：度二素理想在 K 的素理想中密度零，任何固定 ray 类均可取度一素理想。整个变量若经过共轭以写经典 theta，此处 ξ 的命名始终按原 x,y 本身的理想角，不按变换后新命名的共轭角。令
    u=ξ_x ξ_yᶜ， v=ξ_xᶜ ξ_y.
则所有分量 v/u=κ⁻¹=κᶜ；后一式由两真 CM 角色的相同 Norm 得。任意两个同一取向方程的解只差从 Q 限制的 Dirichlet 角色，因为其比在 G_K 上受 c 不变，有限一维角色可延至 G_Q（给复共轭任选 ±1，指数二扩张由 c 分裂）。这不声明不同权 P_a 的 Dirichlet 共同扭全相同。

### 2. 任一有向 split 理想上的共同局部因子

设目标 p 在固定 F 完全分裂，p 自身沿 s=r!。固定有限辅助好 split 素集，逐个指定 𝔩|l，π_l=ψ₁₇(𝔩)、b_l=barπ_l、λ_l=ψ₀(bar𝔩)/b_l=κᶜ(𝔩)、α_l=b_l λ_l。在整数 m=∏l^e 上写有向理想 𝔪=∏𝔩^e，只包含每个有理素的一侧。因 A_pˢ,B_pˢ 最终≡1 mod aM，P_a(X,Y) 的 ξ 分量的使用相对单 p 原级数新增整体系数恰 u(𝔪)⁻¹；即 ξ_x(A_m)⁻¹ξ_y(B_m)⁻¹。在 x=d_x t 的非单位固定层中同理，因为 A_m,B_m 与 aM 互素，t 同除相同单位，绝不改该层或旧伸缩。真实 U_a 频数以及 ε 求和仍在每分量的系数内。定义 H^j_{p,ξ} (j=0,1) 为单 p 的两分支合计经典普通形式在这一分量上的零阶和一阶，包括该分量原系数、相应的 a 及 U_a/(6t_a)，重复角色可分开编号。H^0 用 F_a(0)+U_p⁻¹G_a(0)，H^1 用原 F′、G′。

对每个有向 𝔪 定
    Y_j(𝔪)=Σ_ξ u(𝔪)⁻¹ a_m(H^j_{p,ξ}).
逐轴删辅助 l。形式双数 1+Tz，T²=0，z=ℓ_p(π_l/barπ_l)。第一交叉缩放 (x,y)=(π_l x′,b_l y′)，在两 p 分支均额外加 z，原余角乘 u(𝔩)。另一交叉缩放取反向，加 −z，余角乘 v(𝔩)。最后同时乘 l 的 log 移位为零，余角乘 u v。除 u(𝔩)^e 后，这在 E 表下降 𝔩 指数一级的算子上给
    (1−(1+Tz)E)(1−λ_l(1−Tz)E).
当指数只有1时 E² 的系数视为零。最重要的是 λ_l 与 z 对全部 ξ 相同。对固定 𝔪 按全部 l|m 取这些一次局部删除的乘积，施于 Y_0+TY_1，所得是真 mixed 单位图的零阶和一阶 X_0(m)+TX_1(m)。前稿已证 X_0(m)=0，对全部 m 成立；逐指数反演知 Y_0(𝔪)=0。故即使 λ_l≠1，取一阶时所有局部 z·(1−λ_l) 项都乘较低层统一的 Y_0=0。没有将不同 ξ 的零阶系数逐个设零。于是
    X_1(m)=∏_{l|m}(1−E_l)(1−λ_l E_l) Y_1(𝔪).
另一方面，已经核实的真实 mixed μ p 轴导数及各轴逆容斥给
    Σ_{e≥0}x_l(e)Z^e=(1−Z)(1−λ_l Z)/((1−π_l Z)(1−α_l Z))，
    X_1(m)=C_p∏ x_l(e).
此式无需辅助 l 完全分裂于 F：原 e=1 的重复数 l−1、e≥2 的 l，完整 Euler 常数 (1−b_l⁻¹)(1−α_l⁻¹) 和 S 零质量使额外放缩导数全消，均在混合导子稿对任意 split l 证明。因而
    Y_1(𝔪)=C_p∏_{𝔩^e‖𝔪} Σ_{j=0}^e ψ₁₇(𝔩)^j ψ₀ᶜ(𝔩)^{e−j}.
特别在不同有理素上的平方自由积，这给完整的有向乘法 trace-system，而非只有一次的迹。所有等式在 C_p=0 时仍真。

### 3. 实际固定首读数和四个字符

令 H^1_{p,ξ}=Σ_{f,d} c_{f,d,ξ} V_d f 为各自的新/旧展开。在上节 m 与 Lp 互素，只有 d=1有贡献，左侧的各本征系统按 𝔩 是 u(𝔩)⁻¹ a_l(f)。右侧是在 G_K 上 ψ₁₇⊕ψ₀ᶜ 的迹。对每个不同于目标的 (f,ξ) 系统，选一枚未使用的度一素理想使其迹不同，且与先前所选有理素都不同；Chebotarev 保任意一次开迹不等有无穷度一新素。应用上一稿同样的平方自由分离：展开 Σ_{I} 常数(I)·Y_1(∏_{l∈I}𝔩)，使各系统得到 ∏(当地迹−所排系统当地迹)。在目标值非零，各非目标系统至少一因子为零。不需要这些人为乘 u⁻¹ 的局部表确是 Q 的 Hecke 算子。故 C_p 准确等于全部目标对 (f,ξ) 的 c_{f,1,ξ} 之和。

比较固定辅助 ν≠p 的 ℓ-adic 表示，迹相等及有限指标限制半单给
    (ρ_f|G_K)⊗u⁻¹ ≅ ψ₁₇ ⊕ ψ₀ᶜ.
若取第一线 ψ₁₇u，另一线须是其共轭。因为 uᶜ/u=κᶜ=ψ₀ᶜ/ψ₁₇ᶜ，这第二线恰为 ψ₀ᶜ u。两线无穷型不同，唯一且受 c 交换；由指标二诱导及新形式重数一，目标对的 f 恰为 θ(ψ₁₇u)。反过来此 CM 形式若在固定 tame level 出现，确具有目标的两条迹。于是原 C_p 只需
    Σ_ξ a₁(P_{θ(ψ₁₇ ξ_x ξ_yᶜ)} H^1_{p,ξ})
的指定总和，式中投到该 f 的全部旧空间并保当前普通 p 线；水平不相容时投影为零。没有推出任何特定 H^1_{p,ξ} 的其它组分皆零，更没有由一条非零 CM 投影推出总和非零。

在这组实际留下的三 CM 输入上，取目标 ψ_f=ψ₁₇u 的 (1,0) 线，两个源为 ξ_x、ξ_y（权一处，因 Petersson/对偶而取源角色之逆）。四种商准确是
    ψ_f/(ξ_x ξ_yᶜ)=ψ₁₇，        ψ_f/(ξ_xᶜ ξ_y)=ψ₀，
    ψ_f/(ξ_x ξ_y)=ψ₀ (χ_a∘N)， ψ_f/(ξ_xᶜ ξ_yᶜ)=ψ₁₇ (χ_a∘N).
这给在 K 上选择目标一线后、经典 GL₁ 分解的四个 (1,0) 角色；整个 Q 表示相应按诱导读取。在原两输入反向等总权变化中，两同向分量的权变化抵消，两个混合向是在 anticyclotomic 方向互逆的变化。另一 p 分支同时反转 p 的 CM 嵌入，零阶四个角色集合相同。固定的是两个 χ_a 扭，变化的一对为原 ψ₁₇ 和 ψ₀。这是角色及真实 Hecke 读数的相容性，尚未给 p-adic L 的逐项实正规化、Ichino 的矢量相位或第一导数的非零。

ψ₀ 对应 y²=x³+1，导子 2δ；2、δ 主单位生成元规范和 μ₆ 的约化分别验必须含这两处。ψ₁₇ 为原 y²=x³+17，导子 34δ。χ₂ 的基本判别式为 −4，χ₄ 为 −8，分别是二次曲线扭 d=−1、−2。2 在 K 不分歧且惰性，单位过滤上推 Norm 在每一层满（剩余域迹满，逐层提升），故这两个 Dirichlet 角的 Norm 拉回在 2 的真导子指数分别2、3，大于 ψ₀、ψ₁₇ 在2的指数1；其余位不新增分歧。相应两对的 Hecke 导子是 4δ,68δ 和 8δ,136δ。四个有理曲线是 E₋₁,E₋₁₇ 和 E₋₈,E₋₁₃₆，其中 E_d 指 y²=x³+d。这里只使用上面逐式证明的固定角色、曲线和导子身份，不以数据库秩条目或中心值小数作为非零证明。原多个组件相位、同一个p中的真实CM周期及跨p非零仍须证明。

**任意辅助指数的零质量补证。** 原S在O为零。原单位质量逐轴作Möbius删除，每一组全部删轴的端值都是B_{N′}⁻¹S(O)=0，因此primitive μ_N总质量对任意取向和任意指数为零。逆容斥中删去一个轴的低层重复数，在该轴指数1时为l−1、指数≥2时为l；从d₁=0作对N的强归纳即得Σ_unit d_N=0。这里无六倍回返条件；六倍回返只服务于另稿的复反射公式。

## 35. 四角色的固定三重积、原中央阶与实际专化判据

### 35.1. 原字符与两个固定的有限提升

用 R295 的 K=Q(δ), δ²=−3, ψ=ψ17 及 ψ0（E1 的二δ-primary generator）。原取向稿已经在同一 GL1 规范证明 κ=ψ0/ψ, κ((z))=[z mod 17]^48，方括号是固定 F289× 到 μ288 的嵌入，在 μ6 上取原嵌入。取 χ=χ−8∘N。χ 在有理对角上平凡。构造 p 无关的有限理想角色 A,B 并严格要求 A^c/A=χ, B^c/B=κ。

令 U=(O/8)×，H=(c−1)U。指定 A(bar z/z)=χ−8(Nz)。若 bar z=z mod8，因 ω−barω=δ 是二处单位，在 1,ω 基里 z 的 ω 系数为零，故 z 为有理奇数而 Nz 为平方。以上确为 H 的良定义角色。μ3⊂H 且其像平凡；−1=barδ/δ，Nδ=3 在 χ−8 的核。因而这个角色从 H/μ6 延拓到 U/μ6：有限交换群子群的任意复角色可延拓（逐个添加生成元并取其有限次根）。固定一个延拓。类数一给模8的理想角色。二处不分歧二次扩张在单位主滤层的 Norm 满射，可由相继剩余迹满射及完备性得出。χ−8 的导子8，故 χ 的当地导子指数3，从而 A 自身恰有导子8。这里无需选择依 p 变化的延拓。

令 B((z))=[z mod17]^3 sgn(z modδ)，sgn 是 F3× 的非平凡符号。对 u∈μ6，两因子均为 u³，乘积1。B 的实际导子是 17δ，且 c 在 F289 上取17次幂，在 F3 上恒等，给 B^c/B=[z]^48。令
\[
 \lambda_0=\psi/(AB),\qquad\lambda_1=A^c,\qquad\lambda_2=B^c .
\]
按 (无 c,无 c),(c,c),(无 c,c),(c,无 c) 排列，λ0 与后两角色的四个乘积准确为
\[
       \psi_0\chi,\qquad\psi,\qquad\psi\chi,\qquad\psi_0.
\]
第二项就是原 E17。λ1^{1−c}=χ, λ2^{1−c}=κ，所以 λ0=ψ λ1^{-c}λ2^{-c}。原有向总矩得到这四个真实角色。此处换了分配角色的三元组，原 theta 积向量没有被声称等于下文最优化的 test vector。

### 35.2. 固定素数射线与全部插值假设

g=θ(λ1), h=θ(λ2) 均 cuspidal，因为其与共轭之比非平凡。真实原始 tame levels 分别 3N(8)=192，3N(17δ)=2601，gcd=3，所以连同 φ=θ(λ0) 的三个 tame levels 的 gcd 平方自由。各原始导子由二、三、十七的唯一素理想组成，故在 c 下稳定。类数一，导子 ray groups 的素数支持仅 2,3（即使补上 λ0 导子中的17局部高次幂亦须另行检查；本构造 17 处至多一阶）。p>7 split，故 p 不整除它们。中央角色：λ0λ1λ2=ψ0χ，χ 在有理对角平凡，故三者中心特征乘积等于 η_K/Q，正是 Castella (3.6)；在普通分支匹配其 (2.1) 的 ω 半扭。λ0 有准确权二 CM 型，两个 split p 值的赋值是0和1。故模 p 的 p-distinguished 与诱导表示绝对不可约均成立；对后一结论，限制 G_K 的两条残余线在一个 p-inertia 上分别含模 p cyclotomic 与平凡。

取 degree-one 素理想生成元 z 的射线 z≡1+2δ mod8，模17取任意 z^48≠1 的固定非零剩余类，模δ取任一非零类。这些条件由 CRT 相容，在固定 ray class 内有正密度素理想（可取其有理共轭并集）。N(1+2δ)=13≡5 mod8，因此 χ−8(p)=−1；κ在此射线上非平凡。对固定 p>7，A,B 的上述比值为阶与 p 互素的根单位，约模 p 仍非平凡。得到 (4.2) 的三个 p-distinguished 条件。也可在此处的模17条件固定 1+2δ 本身：对 N(z)=13, z=1+2δ，在 F289 有 bar z/z=7+δ，从而 z^48=(bar z/z)^3=8+8δ=barω。可令射线含已知普通锚 p=13。

三个辅助 Elliptic 中央值为 E1=36a1, E−8=576e1, E−136=166464ds1（由 E1、E17 二次扭 −2 得负常数两曲线）。John Cremona allcurves/allbsd 与模符号的确切 L(E,1)/Ω 依次为 1/6,1,4，特别都非零。根实际复核 ecdata 的 allbsd blob 6520c43b8d6ec6d2e76e8a9ea8789f066d544c76 中 36 a 1、576 e 1 和 blob 3a0cdcc8df7622f38554f963115a23bed77a8703 中 166464 ds 1：三模型均是所写曲线，rank 0、torsion 6/2/1、Tamagawa product 6/4/4、analytic Sha 1。LMFDB 经审 reliability 说明该范围 rank 0 的有理 L/Ω 与 analytic Sha 由精确 modular symbols 得到；故这些有理值由定义恒等式 L/Ω=Sha_an·c/tors² 读取，不使用近似小数，不假设 analytic Sha 等于实际 Sha。原 E17 的正符号已见 R290、R295 §5；正偶阶消失亦由 R295 (13) 和 s0=0。局部总符号逐处为正：在2，17为六次幂（平方因 17≡1 mod8，立方在主单位可逆），四曲线两两相同；在17与3，χ−8 在当地平凡（17,3的 χ−8 都为 +1），每曲线与自己的扭曲相同；其余良好素数有限 epsilon 因子为1。自对偶正规化使每项为 ±1，故成对乘积为正。这也逐项核 Hsieh 的有限根数条件 (2.4)，它沿同一支不变。E17 与 E1 在3的额外模型同构无须使用。

Castella §3.1–3.3 原文要求 p split、p∤h_K、固定 prime-to-p conductors、λ0 型 (−1,0)（其理想值约定等于本篇正权一）、(3.6) 和 §3.2 的 c-稳定导子。Lemma 3.2.1 是对当地残余比 ξ0^{c−1}|_{G_{K_p}} 非平凡的条件，由上一段的普通惯性得到。该 lemma 的 prime-to-p ray-torsion 限制亦如上。§6.1 原文用两不同 split 辅助素数求存在；不能用这一存在命题代替本构造。§3.3 Prop 3.3.1 证明 p.13 所提两个 ramified local principal series 并非一般 CM 结论。此处直接满足 Hsieh Theorem A / Castella Thm 2.2.1(i) 的 genuine squarefree gcd，故走有 (i) 的普通分支，完全不借 p.13 的 principal-series 例外。重量 (2,1,1) 满足 unbalanced 范围 k0≥k1+k2。Hsieh 引言的 arithmetic k≥2 定义不能单独覆盖本点；实际使用2025-11-11作者本正文§3.1印刷p.23：局部代数点允许k≥1、classical集合允许权一（arithmetic仍k≥2）；再用§3.7印刷p.30首段明定的X^f⊂X^+_{I1}×X^cls_{I2}×X^cls_{I3}及k1≥k2+k3。正是Castella §2.2的X^cls两支。原所引(3.14)是印刷p.33的测试向量公式，并非经典点定义。另两残余比由 ray 已证；π0 的残余既绝对不可约又 p-distinguished 支付 (ii)。原物理四角色之前的实际 x、y 分配在二处两比均分歧，三者 local supercuspidal 时不能用同一 squarefree 论证。

### 35.3. 与原中央导数的精确比较

令 Kν(W)=Castella §3.3 的 L^-_{p,ν}，该符号用 Tw_{ν^{-1}} 后取 Γ^-；ι 使 1+W 取逆。选源文 unbalanced ordinary test vectors，令 Lalt 为 Thm 2.2.1 的三乘积函数在固定 φ 权二点。按其 §3.3
\[
 W_1=u^{-1}\sqrt{(1+S_1)(1+S_2)}-1,\qquad
 W_2=\sqrt{(1+S_1)/(1+S_2)}-1.
\]
有一个不随 S1,S2 变的非零 wp，使
\[
 L_{\rm alt}^2=w_p\,K_{\psi_0\chi}^{\iota}(W_1)K_\psi(W_1)
            K_{\psi\chi}^{\iota}(W_2)K_{\psi_0}(W_2).
\]
证明：以上 squarefree 情形已给 Thm 2.2.1 的**完整**插值。固定 φ 点，在任意两个非平凡 p-power torsion 参数 ζ1,ζ2 的交叉网格，(3.9) 是真实诱导张量的四个复 L 函数分解；(3.10) 是同一选择普通子空间的四个 p epsilon 因子分解。两式只需真实角色张量分解。因 (3.11) 的 Petersson 范数、adjoint 因子和 congruence generator 都在同一 φ 点，(3.12) 比较的常数与 ζ1,ζ2 无关。Lemma 3.2.1 可取源文 Katz congruence generator。Σ_exc 各项 (1+ℓ^{-1})² 为固定非零数。故 (3.13) 的计算逐项适用，Weierstrass 对两个变量依次用无限 torsion 点唯一性给幂级数等式。此证明保原文每个 local Euler 和 period 的正规化；没有假设新三乘积与原物理 S 的 test vectors 可互换。

三个辅助 K 的原点非零：Thm 2.1.1 在权一对偶的代数角色给原复中央值；两 p Euler 因子在特征零非零（ψν 的 Frobenius 根有复绝对值 √p）。补去固定 tame conductor 素理想所出现的 Euler 因子，未分歧时在中心也由同一绝对值非零。此处额外素理想均在 K 中惰性或分歧，Γ^- 上其 Frobenius 为1（c固定且 inversion, p奇），所以这些项独立于 W。

Tw_{ψ^{-1}} 用 Katz 在 ψ^{-1} 与 anti 字符处的值；R295 (16)–(19) 的 ε_m=ψ(ψ/barψ)^m，恰用 ε_m^{-1} 得 L(ψ^{2m+1},m+1)。相反 Artin 约定在 Γ^- 上施 ι。改变拓扑生成元使 1+W 取非零 p-adic 幂，在原点保持消失阶。采用 R295 §3 的同一晶格周期（若采用 2πi 的复周期约定，同原 Katz 插值一起换算）。在 W2=0, W1=W 上，R295 (4) 的 Kψ=非消解析因子·J_p² 与上式遂给
\[
 \operatorname{ord}_{W=0} L_{\rm alt}(u(1+W)-1,u(1+W)-1)
 =\operatorname{ord}_{0}J_p .
\]
故替代三乘积在这条方向的一阶导数非零，当且仅当真实 J′_p(0) 非零，后者按 R295 (5)–(6) 足以给 usual-full Sha[p∞] 有限。

### 35.4. 不同的、严格较弱的中央 cohomology 判据

Castella §4.1 Thm 4.1.3 对四个 self-dual CM 角色逐一适用：原扩域 K 整类数一，导子与 p 互素，四个权二诱导的两个残余普通线在 p-inertia 上区别，四根号全正。§4.3 的 (4.2) 已逐项验证，Prop 4.3.2、Cor 4.3.4 遂给 balanced/unbalanced 群按四个 CM 角色及两个 Γ 方向的实际分解。Thm 5.1.1 的对角类对 §2.2.1 选取的 test vectors 给局部 regulator = Lalt，含有限余核 regulator；Thm 5.2.1 的 (i),(ii) 如上。它的非挠结论与 squared characteristic-ideal 等式先在两变量上得到。

固定 W2=0 后首先按 §6.3 p.24 对四直和**重新**应用 Thm4.1.3；它给 Xφ 在一变量 Λ 上为 torsion、char=(Lalt|diag)^2（可倒 p），与从原两变量特征理想盲目模 W2 有别。上面两个 W2 分量的中央值非零使其特化有限；另一个 W1 辅助分量在 (W1) 的特征元为单位。用 Prop5.1.2 证明中的 Poitou–Tate 两相邻局部条件和专化互易式，正如 §6.3 p.24 式 (6.3),(6.4)，余下 char(Xbal_tors)=char(Selbal/Λ·boldκ)²。同一普通 local decomposition 将源文的 distinguished projection 固定在 λ0λ1^c λ2^c=ψ 分量。就在 DVR Λ_(W)，compact balanced 只剩秩一无挠的 Srev=Sel_{0,∅}(K,Tψ⊗Ψ_W^{c−1})，于是自由；dual torsion 的 W 长度恰等于 compact index 的 W 长度两倍。原点标号在源文 S1=S2=u−1，对应 W=0。

只取 Lemma6.2.1 后文真正使用的两条控制：(a) compact 特化到中心 compact 群的映射在倒 p 后**单射**（由乘 W 正合列和中心 H⁰ 消失）；(b) dual discrete control 在倒 p 后使 Xrev/W 与中心 reverse Selmer 的对偶同维。对 (b) 用该引理的 dual 图及复共轭换 "(∅,0)" 与 "(0,∅)"，后者同时互换 ψ 和 ψ^c。权二 CM 的当地 H⁰ 在所需处消失，有限误差只在倒 p 前存在。这里没有使用 compact 满射，也没有假设 H² 无 W-torsion。

把 Λ 在素理想 (W) 局部化为离散赋值环 D，剩余域为系数域 L，记 M=(Xrev)_(W)，Z=(Srev/Λ·boldκ)_(W)。两者中 M 秩一而 Z 有限长，(6.4) 与其余三个分量在这个素理想无支撑给出 length_D(M_tors)=2 length_D(Z)。其用途仅为零支撑等价。秩一紧群 Srev_D 自由，故 boldκ 的中心残类非零 ⇔ Z=0；compact 注入 (a) 使这段等价直接对 **actual projected** κalt,p 成立。而由 D 模结构定理，dim_L(M/WM)=1+dim_L(M_tors/WM_tors)，由 Nakayama 此维数等于1 ⇔ M_tors=0。每个 D/(W^j) 在维数中只贡献1，在长度中贡献 j，故不能把这两种数值互换。综合给 κalt,p≠0 ⇔ dim_L(M/WM)=1。应用 (b) 再用 Lemma6.2.2：当 res_p≠0，该维数为 r−1，其中 r=dim Sel(Q,VpE17)。res_p 确不为零：选 R294 的任一无限阶有理点，在良好 p 的 Qp 局部群中仍无限阶，乘以约化群阶再取形式对数非零。因原秩恰二，Kummer 正合与有限余生成性给出
\[
 \kappa_{\rm alt,p}\ne0
 \quad\Longleftrightarrow\quad \dim_{\Q_p}\operatorname{Sel}(\Q,V_pE_{17})=2
 \quad\Longleftrightarrow\quad \#\Sha(E_{17}/\Q)[p^\infty]<\infty .
\]
这复用 §6.3 的证明，不把本构造声称为 §6.1 的两个 split 导子。p=13 原证书使该固定选择的 κalt,13 非零。同一固定三元组在每个 ray 素数的两变量大类均非挠；无穷多个 p 的**中央特殊化**非零仍缺。这里没有证明 κalt,p 非零推出 J′_p 非零，也没有证明这些不同 p 的 Hida 对角类来自单一固定 Chow 类。

原始文献：F. Castella, Generalised Kato classes on CM elliptic curves of rank 2, 2026-02-13 author version, §§2.1–3.3 pp.7–14, §§4.1,4.3 pp.15–18, §§5.1–5.2 pp.19–21, §§6.1–6.3 pp.21–26, https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf 。M.-L. Hsieh, Hida families and p-adic triple product L-functions, American J. Math. 143(2) (2021), 411–532, DOI 10.1353/ajm.2021.0011；2025-11-11 作者本 Theorem A pp.6–7、§3.1 p.23、§3.7 p.30（经典点域）、式(3.14) p.33（测试向量）、§7.1 Theorem7.1 p.90, https://www.math.ntu.edu.tw/~mlhsieh/research/TRIPLE3.pdf 。J. Cremona, elliptic curve data, allcurves/allbsd https://github.com/JohnCremona/ecdata ，数据的严格范围 https://www.lmfdb.org/knowledge/show/rcs.rigor.ec.q 。

范围补记：κalt,p 在通常 Selmer 中还处于当地零的 strict 交；如 R39 已登记的 p-adic logarithm 独立性，不能把它等同于单个固定代数系数 Mordell 点组合的非零 Kummer 类。固定两个点的 wedge 及 p-adic 对数收缩仍需与此实际对角类作新的、非零的比较，13 锚本身不提供跨 p 比较。

## 36. 原S的irregular二支差、真实测试投影及十九锚

### 36.1. 共同的 Hsieh 目标

用上一稿的 λ0=ψ/(AB), λ1=A^c, λ2=B^c, χ=χ−8∘N，κ=ψ0/ψ。现在选择另一条固定理想 ray，使 p>7, p split K, χ−8(p)=1, κ(𝔭)≠1。可直接取 z≡4+δ mod 8·17δ 的 ideal ray（对模δ规范只有其非零剩余类重要）。N(4+δ)=19。该 ray 含 p=19 且有正密度。设两个 λ_{1,+}=λ1、λ_{1,-}=λ1^c，固定 f=θ(λ0), h=θ(λ2)。f 的 residual 绝对不可约、p-distinguished 以及 Hsieh (ev),(sf), Σ^-=∅ 同上一稿。反过来 g=θ(λ1)=θ(λ1^c) 是真正 cuspidal，因 λ1/λ1^c=χ 非平凡，但 p 上两个 Frobenius 根相等。此处使用 Hsieh 的 f-dominant 解析构造；Castella (4.2) 对 g 的假设在本 ray 失效，不取此前 generalized Kato 特化等价。对原 S 我们仍有 R295 的 full-Sha 充分判据。

选源 §3.3 的 u，取局部解析 s=log((1+S1)/u),t=log((1+S2)/u)。则 1+W1=exp((s+t)/2)，1+W2=exp((s−t)/2)。令 F_± 是用相同目标 f 家族、选同一 congruence generator 的 Hsieh 读数。四 Katz 分解对两枝均有效，因为只需 dominating f 的 (CR)。F_+ 的原 ψ 在第二槽 W1，其他三个 Katz 在零不消。F_- 的 ψ 则在第三槽 W2，带反演，另一 W1 与 W2 槽在中心均非零。设 d=ord_0 J_p≥1，于是 F_+=unit·(s+t)^d，F_-=unit·(s−t)^d 作为中心解析 germ（局部 analytic unit，仅说因子分解，未规定两 unit 相等）。特别 ∂s F_+=∂t F_+；∂s F_-=−∂t F_-，包括高阶时同为零的情况。

原 q 展开 g_±(s)=Σ_{(a,𝔭 c_A)=1}λ_{1,±}(a) exp(−sℓ_𝔭(a))q^{Na}，ℓ_𝔭(a) 是 Castella (3.1) 的固定整数值 p-adic weight exponent。由固定 class number一及 Artin 规范，ℓ_𝔭((z)) 等于 log_p⟨z⟩/log_p u，或在对偶 Artin 规范整体反号；二者处理始终相同。于 s=0，两个未稳定 weight-one theta 完全相同，p-stabilization 也逐项相同（λ1(𝔭)=λ1(bar𝔭)）。在整个 family，g_-=g_+⊗χ−8，按 q 展开逐项核，此处 p-stabilized 的 χ−8(p)=1。

各 tame 坏位只有 2、3、17。这里每个 ℓ 在 K 中惰性或分歧，且当地 Ψ_𝔭、Ψ_bar𝔭 都未分歧、在唯一素理想 Frobenius 相等，因为其理想在 c 下固定。在等式 g_-=θ(λ1Ψ_bar𝔭) 的描述下，两枝是相同的局部诱导表示族。换言之，Hsieh §6.1 的共同局部 twist-minimalizing characters、§3.5 Def.3.3 的同一组选根，以及它和 §3.7 (3.8)–(3.9) 的 V_ℓ、β_ℓ、U_{d_f/n_I} 的 tame test recipes 可以不随正负重选；若在辅助有限系数扩域中选根，一并固定相同局部根。f 家族及 h 家族相同；两三元组 weight map 相同。Hsieh 2025-11-11 作者本 §3.6 印刷 pp.28–30 将共同 Θ 同时作 p-depletion 并作用于 h*，再与 g* 相乘，施 e=lim U_p^{m!}、辅助 tame U、Tr_{N/N_f}、f congruence projector 和首 Fourier 系数。其 §3.1 印刷 p.23 定义 k≥1 的局部代数点及 classical 点（arithmetic 仍要求k≥2），§3.7 印刷 p.30 首段明确 Xᶠ=X⁺_{I₁}×Xᶜˡˢ_{I₂}×Xᶜˡˢ_{I₃} 中取 k₁≥k₂+k₃，因此所用 h 的权一古典点在范围内。因此在 s=0 两条实际读数对任意 t 相同，不靠为两平方根独立定号。

依此在零点得到一条含绝对测试向量的等式
\[
 \partial_s(F_+-F_-)=2\partial_tF_+,\qquad
 J'_p(0)\ne0\ \Longleftrightarrow\ \partial_s(F_+-F_-)\ne0 .
\]
令 D=∂s(g_+−g_-)|0。源文 §3.5 Def.3.3 的 g*（其局部自守多项式见印刷p.31式(3.9)）为共同有限线性 q-操作随 s 的族，故 ∂(g_+^*−g_-^*)=该操作在0作用于D。所有来自 Θ、h*、共同 tame 正规化的导数乘 g_+(0)−g_-(0)=0。剩余读数是对 D*·(h*|Θ_0^{[p]}) 的原始有限 tame U、普通 e、tame trace、同一个 f-Hida idempotent 及其首项，不删去 p-depletion 或 tame U。在原中心 Θ₀(n)=1 对所有 p∤n。具体说，§1.1 印刷 p.2 的 ψᵢω⁻ᵏⁱ 参数使 (2,1,1) 的三条 p 部分为 (ω²,ω,ω)，原半扭取 a_intro=2；§3.1 印刷 p.23 改用 ψᵢω²⁻ᵏⁱ，各支 ψᵢ,(p) 相应为 (1,ω⁻¹,ω⁻¹)，同一半扭在 §3.5 (ev) 取 a=−1。野角色均平凡。§3.6 印刷 p.28 给 Θ=ψ₁,(p)ω⁻ᵃ⁻¹⟨·⟩₁¹ᐟ²⟨·⟩₂⁻¹ᐟ²⟨·⟩₃⁻¹ᐟ²，后面三因子的指数在 k₁=k₂+k₃ 时为零；另一二次半扭会改变原 ψ 的四个 GL₁ 因子，故此处的选择已由原动机固定。p|n 的 Fourier 项仍由定义删去。§3.6 Def.3.5 印刷 p.30 及 §3.7 把 e 与所选 f-isotypic Petersson 读数相连。印刷 p.33 的式(3.14) 是 φ 的实际自守测试向量公式，θ_p^κ 作用于原 π_{h,p} 的一个向量。

### 36.2. D 的系数只含一个取向素数

两枝具有同一有限 central character，普通 p 分量的 U_p 特征值沿整个 s 完全相同（唯一理想 bar𝔭 的 finite λ 值在本 ray 相同，Ψ_𝔭相同）。所以 U_p D=λ1(bar𝔭)D，a1(D)=ap(D)=0。对任一 tame-good ℓ，split K 写 ℓ=z_ℓ bar z_ℓ。若 χ−8(ℓ)=-1，则中央 aℓ(g)=0，D_ℓ 为
\[
 -2\lambda_1((z_\ell))\,\bigl(\ell_{\mathfrak p}((z_\ell))-\ell_{\mathfrak p}((\bar z_\ell))\bigr).
\]
这不依所选取向，换向同时反转符号。若 χ−8(ℓ)=1，两枝的整个 ℓ Hecke 多项式相同；惰性 ℓ 的 aℓ 恒0而 determinant 也相同。两、三处当地整个族相同，故对原有的 bad Euler factors 亦无导数差。记 ε_g Nebentypus。在二支的共同 Euler 乘积上微分，并按 Dirichlet series 形式乘法解释 V_m 的 q 膨胀，获得逐 Fourier 系数有限的恒等
\[
 D=\sum_{\ell\ {\rm split}\ K,\ \chi_{-8}(\ell)=-1}
 D_\ell\sum_{j\ge0}(-\epsilon_g(\ell))^j V_{\ell^{2j+1}}g_\alpha .
\]
这里排除 tame/original p；p 的传播已由共同 U_p 根支付。在每个 n，若 n 有两个上述 ℓ 的奇指数，则第二个 ℓ 处仍留 a_{ℓ^{odd}}(g)=0。若恰有一个，则贡献仅来自它；如没有，全部零。于是 D_n 有时为零，在所有情况下都是代数数乘单个 split-prime log 或零。例如 13=(1+2δ)(1−2δ) 且 χ−8(13)=−1。两素理想不同，故 (1+2δ)/(1−2δ) 非根单位，其 log 在这条 ray 每一个 p（均不等于13）非零，证 D_13≠0。

这是 q-adic 逐项恒等。在每个固定 ℓ,j，V_{ℓ^{2j+1}}gα 是同一 automorphic representation 的古典有限 tame 平移。先在该较高层对它与原 h^{[p]},f 及其任何有限 test translates 作自守三线性 period，中心复 L 含原零因子 L(E17,1)。由 Ichino 的三线性积分公式（可对有限纯向量逐项，绝对平方为零）每个这种 fully traced period 都零。故不能把上述无限和与跨 tame levels 的普通投影、各自标准 trace 按 Schwarz 和交换来求 J′。有限项刚性化后的 trace 本身不保此无穷 q-adic 极限。R295§33 的有理 P_CM 只施于已经 classical ordinary 的同层读数，不能把未投影逐项古典 tame trace 反作变动层的通用连续延拓。

### 36.3. 本射线的原十九中央证书

取 z=4+δ。N z=19≡3 mod8，χ−8(19)=1。模17，bar z/z=(4−δ)²/19=−2−4δ，平方 7−δ，三次方 8+8δ=barω，因此 κ((z))≠1。按原 R295 的 x=z^-2+az⁴+bz¹⁰+⋯（此处 z 是 x 的解析参数），由 x′²=4x³+68, x″=6x² 得 a=−17/7,b=a²/13。−(log σ)″=x 给 log(σ/z)=−az⁶/30−bz¹²/132+O(z¹⁸)。原多项式 x²P4(x³)=x¹⁴+53a x¹¹−84a²x⁸+O(x⁵)。为求原 s18 只需这些项：
\[
 s_{18}/a^2=(14-17/66)/13+91+(17/15)^2/2-238/15+53(11-17/15)-84
 =231619/450+907/858 .
\]
公分母64350与十九互素，分子231619·143+907·75≡285=15·19 mod361。故 v19(18!s18)=1。R295 (7) 取 n=0，给 J′19(0)≠0，usual-full Sha(E17/Q)[19∞] 有限。这也给上文原 Hsieh 投影在**本条 irregular ray** 的真非零锚。十九处 F± 的正负相位没有由这个数值指定。

参考 Hsieh, Hida families and p-adic triple product L-functions, American J. Math.143 (2021),411–532, DOI 10.1353/ajm.2021.0011，作者更新本 https://www.math.ntu.edu.tw/~mlhsieh/research/TRIPLE3.pdf ，pp.23,30–33,90；Castella, Generalised Kato classes on CM elliptic curves of rank 2, §3.3 (3.8)–(3.12), https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf 。Lauder–Rotger, Elliptic Stark conjectures at irregular weight one CM forms, §§1–2 原文 https://people.maths.ox.ac.uk/lauder/papers/LR1.pdf 的 (5), Conj.2.1 是关于 g-dominant iterated-integral generalized eigenform 与 regulator 的猜想；这里用的 f-dominant 普通投影和 D 有区别，本稿不以该猜想支付非零。

## 37. 原S全纯边的三组环面代数与实际成分投影

### 37.1. 实际边与不变的局部类型

沿用原三元组 λ₀=ψ/(AB)、λ₁=Aᶜ、λ₂=Bᶜ，χ=χ₋₈∘N、Aᶜ/A=χ、Bᶜ/B=κ=ψ₀/ψ。固定原十九射线上的 p，取正整数 m≡0 mod lcm(12,p−1)；关于任意趋零精度可取 m=2(p−1)pʳ。令 fₘ=θ(λ₀ψ₀ᵐ)、g₊,ₘ=θ(Aᶜψ₀ᵐ)、g₋,ₘ=θ(Aψ₀ᵐ)、h=θ(Bᶜ)。取相容的原 p-stabilizations。权为 (m+2,m+1,1)。这里 ψ₀ᵐ 在所有原坏处的有限导子均消，在选定 p 位也无需引入变动 tame 或 Teichmüller 因子。将 ψ₀ 取 unitary part ψ₀ᵘ=ψ₀/N¹ᐟ²，在 2、3、17 有 (ψ₀ᵘ)ᵐ=1 **作为整个当地角色**：在整单位的相位是 μ₆；2、17 的统一化元是有理数，其单位化取值由有理中心的二次角色给出（至多再乘 μ₆），而 3 处 δ²=−3，故 δ 的单位化取值的十二次方为 1。因此这些地方的三组 unitary local representations 只要 12|m 就可用同一表示模型；古典 V_d 的 d 的权幂仍按真正 adelic normalization 带回，不能由表示不变抹去。

把 ψ₀/barψ₀ 记 η。在 fₘ 一侧固定 (m+1,0) 线，中心自对偶扭为 N⁻ᵐ。四个 GL₁ 角色以 (++),(cc),(+c),(c+) 为序（符号表示是否共轭 g,h）。在 + 支为
    ψ₀χ ηᵐ,  ψ,  ψχ ηᵐ,  ψ₀，
在 − 支为
    ψ₀ηᵐ,    ψχ, ψ ηᵐ,  ψ₀χ。
这是逐项乘 λ，使用 N^m=ψ₀ᵐ barψ₀ᵐ 的恒等。故 + 支在此边的所有古典点均有 L(E₁₇,1)=0。Hsieh Thm.A、§3.1印刷p.23与§3.7印刷p.30的经典点域、Thm.7.1 的未平衡古典插值允许权一 h；无升阶的边上第一支恒零，由在 p-adic 小圆盘稠密的上述权及解析恒等原理成立。对两支读数作同一 f 家族正规化，s=0 时两者沿所有 f 变化逐项相等（上一稿的共同 test 条件不依 f 固定不变）。因此沿 f,g 同变、h 固定的边，二支差的一阶导与只沿 g 变化的一阶导相同，均取同一非零权参数单位，且边的一阶导就是 − 支的一阶导的相反数。于是 J′ₚ(0)≠0 等价于 − 边在中央的这个一阶导非零。沿边 p-adic 参数修正可乘非零常数，不影响零的阶。固定 p，原边 Hsieh 元素（含 congruence ideal 与其 Euler 正规化）在 J′=0 时于中央至少二阶；此陈述没有把每个普通 p 的该元素自行等同一个无分母有理数列。

在每一个地方选择 unitary automorphic descriptions，若某一项取对偶，统一将相应 torus character 也取逆。以下处处只涉及 B 的同构类、Archimedean K-type 的绝对权及两个合法的环面 functional。整体符号通过四个 GL₁ 的乘积核：坏处由 12|m 不变，好处分歧不增，∞ 的高分量之绝对指数从 1 到 2m+1，局部根号改变因子 (−1)^m=1。零权三 rank-zero 与原 rank-two 四个根号为正。所以三个置换所需的两个 Rankin 符号及 triple 全局符号均为 +。角色 μ₁=χ₁χ₂,μ₂=χ₁χ₂ᶜ 在有理中心相同，分别与主表示的中心角色相抵。这个 self-dual equality 可在原三条 CM 线的有理数上逐项核：η|A_Q^×=1，ρ=ψ^u 或 ψ₀^u 的限制为 η_K；诱导的中心额外乘 η_K，三个额外因子和前述有理限制相抵，A、B 在共轭或未共轭时的限制一致。

### 37.2. 三个所需的 quaternion algebras

在 Cai–Fan–Jiang 原定理中主表示 π 可以取 triple 的任意一个，另两个从 K 诱导。两个 toric characters 正是上述 μ₁,μ₂；在第二个 toric functional 上按源取 πᴮ∨ 与 μ₂⁻¹。对每个 μ，Cai–Shu–Tian §3A 在 Lemma 3.1 前的局部准则为 ε(1/2,π×μ)=μ(−1)η_K(−1)inv(B)。K 当地分裂或 π 为 principal series 时 B 必分裂；在无穷处，holomorphic discrete series 权 k 与角指数 n 给 B 分裂当且仅当 |n|≥k。绝对值容许换取共轭嵌入。权一极限的表示也不转到 Hamilton quaternion，直接从 archimedean local JL 或其 SO₂ 权谱取得该判断。

先付三组共用的十七处根号。E₁ 在 17 好，ε=+1。E₁₇ 的 Q₁₇ 参数由 K₁₇ 未分歧二次扩张诱导，当地 unitary 角色是 ψ₀ᵘκ⁻¹。ψ₀ᵘ(17)=−1（E₁ 的惰性 Frobenius²=−17）；κ(17)=1，因为其余处无分歧、作为理性主 17 的自反角色取 1。余域 F₂₈₉ 上的 κ 非平凡而在 F₁₇× 上平凡；在迹零线 δ 上 κ(δ)=(δ¹⁶)³=−1。以迹合成一个非平凡加性特征，各射影直线的加性和除迹零线为 −1，在唯一迹零线为 16。于是整个 Gauss 和为 17κ(δ)=−17（取逆同式）。与单位化 uniformizer 值 −1 相乘，除以 17 后得 +1。该加性特征可取导子零，未分歧二次诱导常数为 1。这证 ε(E₁₇)=+1。χ₋₈ 在有理 17 当地平凡，ηᵐ 此处平凡，所以每一对包含一个 E₁ 与一个 E₁₇ 时其 Rankin 根号为 +1。

* 主表示 fₘ。固定的两个 toric μ 无穷型绝对指数均 m，因此 |n|<m+2，均需 definite。十七处其 μ(−1)=−1，g 的 A 或 Aᶜ 未分歧，h 的 Bᶜ 在 −1 取 −1。把一个 GL₁ 与两源同时共轭所得另一个配对，两个 toric L 对每对各含一个 E₁ 与一个 E₁₇，故 ε=+1。η_K,17(−1)=1，准则给 B 在 17 分歧。三处 λ₀ 的 finite δ-sign 已由 B 抵消，A 未分歧；从分歧二次域诱导的未分歧角色受 c 不变且可延拓至 Q₃，故 fₘ,₃ 为 principal series。除 2、17 无其它可能有限分歧。由全局偶数个分歧处，两个 B 都是判别式 17 的 definite algebra。
* 主表示 g₋,ₘ（同法 +）。另二者 fₘ,h 给两个 toric μ 的无穷指数绝对值均 m+1。该值恰为本表示权 m+1，∞ split，两者均只需极端**原始 holomorphic/antiholomorphic K-type**。g 在 17 无分歧，在 3 来自未分歧当地 A 的诱导，为 principal series；除 2 外无可能有限 division。互反律排去仅一个有限分歧，两个 B 都是 M₂(Q)。
* 主表示 h。另二者 fₘ,g₋,ₘ 给两个 toric μ 绝对指数 2m+1 和 1。∞ split；一个 archimedean functional 涉及 m 次 raising（或其对偶 lowering），另一个在 h 的原权一 K-type。十七处 A 未分歧，λ₀=ψ/(AB) 的 −1 值为 −1，因为 κ(−1)=1 而 B(−1)=−1。每个 toric L 对在此将 h 的两条线相换，仍是一原 E₁、一原 E₁₇。故两个映射均需 B₁₇ division。h 在二处从未分歧 B 字符于未分歧二次扩张诱导，是未分歧 principal series；其余可分歧只剩 3。互反律迫 3，两个 B 均为 indefinite 判别式 51 的代数。

三个排列分别得到一对彼此相同的 B，故各自可应用 Cai–Fan–Jiang Thm.1.1 (=3.2) 的**带相位** seesaw。在源文 Haar 归一下，
    Pᴵ(φ⊗θχ(Φ))=(Pᵂ_{πᴮ,μ₁}⊗Pᵂ_{πᴮ∨,μ₂⁻¹})(θπ(φ,Φ)).
右侧的 θπ 是原来的 Schwartz 输入的 Shimizu lift，未随意选两支新的 test vectors，也未用绝对平方强行选相位。源文 §3 的等范数 torus，取 (u,v)↦(uv,u bar v) 配 Hilbert 90，保住 μ 的正确限制，不额外选择 norm-one torus 的平方根。对原 Hsieh 测试还要指出所用的局部成分。CFJ §2.1（作者本 pp.7–8）将两 CM 源的张量在等行列式群 G⁰ 上分解为 ⊕_B πχᴮ，选择的局部 θχ 像正是相应的不可约 πχᴮ。令 pr_B 是到它的等变投影。由局部 Shimizu 的不可约像、两 toric Hom 非零和 CFJ Thm.4.1 的 bilinear pairing，在 π⊗πχᴮ 上存在非零的对角不变三线性形式：在两个 Shimizu lifts 的像中选使两 Waldspurger 双线性配对的乘积非零的测试，然后用该定理两侧的相等。把这个非零形式在其余等变直和项延零，Prasad–Loke 的当地重数一迫 π⊗πχ 上所有对角不变形式都在这些余项上为零。故任何原局部向量在三线性求值时可用 pr_B(v) 代替；这不声称 v=pr_B(v)。在几乎所有地方原球面向量已属所选分量：分裂素只有一个 B；惰性未分歧素，两 CM 球面 Whittaker 向量在 diag(a,1) 上仅支于偶数 valuation（a_q=0 的球面递推），所以两个都属于由同一个未分歧自扭 W↦η_K(det)W 的 + 线，未分歧 split B 给同号对。亦可直接用 CFJ 未分歧归一与当地球面三线性值非零。对原整体向量变动一处时，固定其余各处所得的整体 period 是该处对角不变形式，故逐一作有限多次投影不改变原 I。在 ∞，π=gₘ 的排列中 fₘ 是 Hsieh (3.14) 经 ρ(J∞) 的反全纯向量，与 h 的全纯向量配对，不能把两条都当作未反转的 holomorphic 线。

在这一投影后可抽象选 Schwartz 原像：有限处 smooth 不可约非零像即全所选分量，∞ 在 K-finite 模块逐 K-type 取像；未分歧处取标准 Schwartz，余下有限处对有限和逐项操作。全局取 CFJ §2.2 的实际 theta lift 归一及其非零全局标量。这只给与 I 同值的投影后测试的存在性，未提供原未投影向量的字面原像，亦未计算这些选择对原 physical Schwartz 输入的所有有限处分母或随 m 的矩阵相位。一支单独的 Waldspurger 测试不能仅凭上述存在性替代整个原 Hsieh 测试。

### 37.3. 未平移积分与无升阶环面读数

未平移的 gₘh 从二正定 norm form N(x)+N(y) 以及各自 finite test functions 给出，harmonic factor 是两维第一坐标的 m 次幂。相应 quaternion norm 是 B=(K,−1)：在 3 为 division（−1 的剩余类非平方）、∞ division，在惰性 2 处 −1 为单位 norm，在好处也无分歧。故以 fₘ 作 Shimizu lift 时原三处 principal series 不发生于 B₃×，这个未平移的 fₘ-projection 为零。一般 V_a gₘ V_b h 改为 aN(x)+bN(y)，相应 B=(K,−b/a)。必须保住当初 Hsieh 的 tame U,V、twist、trace 等真实组合；单凭未平移 holomorphic product 无从求所需原一阶。对保留这种二范数表示的每一项，若投影非零，则其 B 是上述唯一 B_f，故 b/a 在 17 的惰性估值为奇数、在 2 的惰性估值为偶数；这是逐项必要条件，未估算可能其余项的和。

第二个排列给更直接的固定 CM 点读取。取 finite component 稳定一给定开紧子群，B=M₂(Q) 的 archimedean 模型中，把 K× 嵌入取 CM elliptic point τ。一条 μ 无穷角权恰 m+1，故沿 K∞× 取这个角色的积分只保 gₘ 的 holomorphic 权 m+1，另一边按对偶取其共轭，没有额外 Shimura–Maass 微分。对这个向量的一支 toric period 分解成有限个 K×A_Q×\A_K×/(K∞×U_T) 类的求和，是 gₘ 在具有相应 level structure 的 CM 点的普通值，乘 μ 的有限标号、微分的自同构标量及 Haar 权。固定 finite level 下，CM 点集、有限标号和 Haar 权分母不随 m 变。两支求和共同作用在 θπ(φ,Φ) 上；预先替换为 rank-one q₁-归一张量，会遗漏 Shimizu 对所给局部测试的作用和全局归一。若用含 p 的稳定化模型则固定的是该 p 的层；要与另一个 p 使用同一整轨迹，仍得逐项删除真实 p-Euler factors。

可以直接分开代数 CM 求值和上述未计算的投影系数。固定 finite level，取完整 level ≥3 以及一个固定大数域，覆盖固定 CM 点、CM endomorphisms、level structure、角色值。选代数 invariant differentials；除固定有限素集之外每个微分都是其良好椭圆模型的整基。θ(Aψ₀ᵐ) 的 q¹-正规化 Fourier 系数是代数整数，所有 m 的共同域可固定（K 类数一）。乘适当固定的模数以取 fine level 后，q-expansion principle 给该 theta 在整 modular curve 的相应 Hodge 幂上有整延拓，离固定坏处成立。用上述微分在 CM 点求值，离同一有限集亦为整。剩余处若改微分为 aω，权 k 值乘 a⁻ᵏ；其成本必须逐同余与复规范合并，不由固定坏集的支持推出固定分母。更重要的是所需 Hsieh 投影除以变化的 fₘ Petersson norm/congruence ideal；上面的有限求和及 q-expansion principle 都没有自动约掉这个分母。这里没有由十九锚、积分分母的固定支撑或一支 toric evaluation 的非零推出无穷多个 p 的结论。

原始引文：Li Cai, Yangyu Fan, Yong Jiang, *Ichino periods for CM forms*, Journal of Number Theory 266 (2025), 195–224, DOI 10.1016/j.jnt.2024.07.011，作者稿 https://arxiv.org/pdf/2310.02801 ，Theorem 1.1 (=3.2), 1.4 (=4.1)，尤其 §2.2, §3 的 Shimizu normalization。Li Cai, Jie Shu, Ye Tian, *Explicit Gross–Zagier and Waldspurger formulae*, Algebra & Number Theory 8 (2014)，§3A, Lemma 3.1 及其前的 epsilon convention，https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf 。Hsieh 作者稿 https://www.math.ntu.edu.tw/~mlhsieh/research/TRIPLE3.pdf ，§3.1、§3.7、Thm.7.1。

## 38. 原移动边的伴随值约分与同一CM环面的字面平方

### 38.1. 选定 f 的 Katz 生成元后相邻权的精确比

记 λ=λₘ=λ₀ψ₀ᵐ，fₘ=θ(λ)，k=m+2，m>0 且 12|m。在一个目标 ordinary p 上再限制 2(p−1)|m（例如取合适固定倍数乘 pʳ），以便所有含二分之一的 tame 解析幂均以同一取向回到中心。令 rₘ=λ(𝔭)/λ(bar𝔭)，其中 λ(bar𝔭) 是实际普通根。使用 Castella Lemma 3.2.1 的 Katz congruence ideal generator；采用 Katz functional equation 反射后的那个生成元，把它的实际取值**定义为**
    η♯(m)=L_{p,c}(Ξₘ)，  Ξₘ=λᶜλ⁻¹N⁻¹。
其中 c 是固定 primitive adjoint tame conductor；用同一个 c 的插补删除规则。解释如下。λₘᶜλₘ⁻¹ 在 anticyclotomic 群中变化，Castella §3.2 的 (c−1) 自变量与该比值一致；它经 (χᶜ)⁻¹N⁻¹ 的反射就是 Ξₘ。Katz–de Shalit 的函数方程使选择的反射读数同样生成 p 反转后的理想。这里只选这条真实解析函数，未将函数方程的 p-adic 单位作为一个在所有有限处均可抛去的常数。即使只在原中心的局部解析环工作也足够：该读数在0不消，因为下述组分是非零的 adjoint 值、普通根的比例 r₀≠1,p，以及非零周期；更换为它不改变原中央零的阶。12|m 时所有坏处 unitary λₘ 的局部类型固定，c 可固定。目标 p 避有限 tame 特征阶，因此 reduction 不改变 conductor。

按 Castella Theorem 2.1.1，Ξₘ 的无穷型 (k,2−k) 给 Γ(k)(2π/√3)^{k−2}(Ωₚ/Ω∞)^{2k−2}。Ξₘ(𝔭)=rₘ⁻¹/p，Ξₘ(bar𝔭)=rₘ/p。未分歧当地 ε=1，Katz 对 𝔭 的修正 L(0,Ξ𝔭)/L(1,Ξ𝔭⁻¹) 与 p 两处删除合起来，恰留下
    (1−rₘ)(1−rₘ/p)=Eₚ(fₘ,Ad)
（Hsieh §3.7 (3.10)）。保留的复 L 值是 L(1,λᶜλ⁻¹)，若使用非 primitive c 只多 Σ_{ℓ|c} 的固定 Euler 乘积，因为这些 ℓ 的单位化角色与 m 无关。下取 primitive 正规化。反过来 Hsieh (2.18) 用完整 L(1,π_f,Ad)，其中 \(Ad\,π_f=\eta_K\boxplus AI_K(\lambda/\lambda^c)\)；在 s=1 的两个无穷因子为 Γ_R(2)Γ_C(k)=2^{1−k}π^{−k−1}Γ(k)。源式另有 2^{-k}，故存在非零常数 D（此处尚可是实/复数）使
    ‖fₘ°‖²=D·2^{1−2k}π^{−k−1}Γ(k)L(1,λᶜλ⁻¹)。
确实 tame level index、B_{π_q}、L(1,η_K) 均不随 m 变；伪本征根 w(fₘ) 的有限 ε 由各 bad unitary type 决定，无穷 i^k 亦因 12|m 固定。两个共轭 Hecke L 值由理想换 a↦bar a 相等。Hsieh、Castella 的自守向量和算术新形式一律取 q¹=1。将上述两式**先作同一 m 的比再除 m=0 的比**，所有固定因子包括 D 消掉，得到
\[
 \frac{\eta^\sharp(m)/(E_p(f_m,\mathrm{Ad})\,\|f_m^\circ\|^2)}
      {\eta^\sharp(0)/(E_p(f_0,\mathrm{Ad})\,\|f_0^\circ\|^2)}
 =\left[\left(\frac{\Omega_p}{\Omega_\infty}\right)^2
          \frac{8\pi^2}{\sqrt3}\right]^m .
\]
跨数域使用此式时，左右两侧是同一插补周期规范下的代数周期比；没有单独给 Ωₚ 或 π 赋外素估值。它同时对 conjugate CM type 使用其共轭周期及对应的普通根。除去这个分式，Hsieh Prop.3.7 (印刷 p.33) 在 n=1（原三者均 p 未分歧）还有 d_F^{−κ/2} 的相对因子 (d_fd_g)^{−m/2}，以及 [ω_{f,p}^{−1}α_{f,p}²|·|ₚ](p)⁻¹ 的相对因子 (ψ₀(𝔭)/ψ₀(bar𝔭))^m，连同 I(ρ(t₁)φ_F^*) 的原始 p 稳定/平移向量本身。前一因子支于固定 tame 素但阶随 m，后一因子复模 1 而两个 p 位的阶相反、绝对值 m。不得把它们单个当作全局整单位。特别，采用 Katz 生成元消去了原 adjoint L 及两个 Γ(k)；这不意味着同时保留未乘 η 的 Petersson 投影的小复范数。

### 38.2. 无 Shimizu 原像假设的原单 Rankin 对

改记 k=m+1，gₘ=θ(Aψ₀ᵐ)（− 支），以 μₘ=ψψ₀ᵐ/A 作为 ideal character，作 unitary period 时取 μ=μₘ/N^{k/2}。领域 K=Q(δ)。取反的普通 branch 与权角必须同时对偶，下面的 ν 以 Hecke 理想值记。两个真正的 GL₁ 因子为
    νₘ=ψηᵐ，   ν_* = ψχ，     η=ψ₀/barψ₀，   χ=Aᶜ/A。
这是在 gₘ 主、fₘ 和 h 的 CM 线中取 h 的 B 线时所得的同一个原 Rankin 对： (λ₀ψ₀ᵐ)B=ψψ₀ᵐ/A。选另一 g 支 θ(Aᶜψ₀ᵐ) 时改为 ψχηᵐ 和 ψ，其中 L(ψ,1)=0，因此对那一支所有 finite translates 单 toric functional 均为零。下只用 − 支，ν_* 是固定 rank-zero E₋₁₃₆ 的 Hecke 角色。按先前判别式稿，− 支的 B=M₂(Q) 于所有地方，toric 无穷角的绝对值恰等于 g 的权 k；保留原 holomorphic 或在完全对偶的描述下相应 antiholomorphic 极端 K-type，无 raising。Cai–Shu–Tian Theorem 1.8 的两条假设正是此处的中心相消及逐位 Tunnell–Saito 符号。此定理允许 2 惰性且 2|N_g，不引用另有经典 Heegner hypothesis 的 Hida–BDP 变族定理。

下面固定 toric 向量而非使用任意未说明的平方根。取 τ=ω=(−1+δ)/2，y=Im τ=√3/2，最优基 (1,ω)，乘 a+bω 的矩阵取 ((a−b,−b),(b,a))。则 j=((-1,−1),(0,1)) 在 GL₂(Q) 实现 c，j²=1。在 ∞，j=g_τ diag(−1,1)g_τ⁻¹，其中 g_τ 将 i 送到 τ 的上三角实矩阵。这给真实的反全纯极端线和固定反射相位。在所有有限处 j 为整可逆。在 2,3,17 各选择一个有限 right translate of the newvector 后，取 μ⁻¹-isotypic projection
    e_μ v = vol(T_ℓ)⁻¹ ∫_{Q_ℓ×\K_ℓ×} μ(t)π(t)v dt .
被积的乘积由中心相消下降到 compact T_ℓ。由于局部 toric Hom 非零且新向量的 translates 生成不可约空间，可选择使投影非零的 translate；这只涉及固定有限数据，且有限平均的分母是开稳定子指数。所有其余有限处取 q¹-normalized 新向量，∞ 用 g_τ 对应的极端权线。目标 p 的未稳定向量仍是球面。12|m 确保上述所有 bad types、有限 torus 角色和对应光滑向量的矩阵/有限平均可以逐项固定。若要在 p-adic 权中插补这些归一，限制 2(p−1)|m，以实现 tame determinant 的各个半幂。有限当地代数系数（允许邻顶点归一 √ℓ）可在一次固定扩域中选择，θ group 当地模型来自固定有限 Artin 角色再作未分歧固定扭。

17 处还能明确取球面顶点的一个邻点 v₁。这里 q=17，g 在当地由惰性未分歧 AI 生成，两个 Satake 根互为相反数；可作一个未分歧 unitary 扭以正规化中心，邻点向量的相对统一相位对下述范数没有影响。F_{q²}×/F_q× 正则作用于 q+1 个邻点，μ 在该商上为非平凡的 κ 的幂。中心球面归一为 Φ(0)=1，0-adjacency 给 qΦ(2)+Φ(0)=0。在右移各邻点时选同一 determinant 规范（由 torus 整单位传递），两个不同邻点相距2，对应 matrix coefficient 是 −1/q；整单位中心不引入相位。于是
    ‖e_μv₁‖²/‖v₀‖²=(1−Φ(2))/(q+1)=1/17。
这证明已选投影确不消。其余固定坏处只需上述存在性及固定分母，各处的数值没有填成 1。

在一切 12|m，g 的 unitary central character ω_g 固定。令 v 为以上选定的全球向量，并取
    ṽ(x)=ω_g⁻¹(det x) v(xj)
作为反中心表示 πᵛ 的向量。由于 μ μᶜ=ω_g⁻¹∘N 及左 GL₂(Q) 不变，在相同 Haar 归一下逐项换元得
    P_{μ^{-1}}(ṽ)=∫ v(tj)ω_g⁻¹(Nt)μ⁻¹(t)dt
                  =∫ v(j^{-1}tj)μᶜ(t)dt=P_μ(v).
CST 的 P⁰ 乘的类数/体积也完全相同。这是同一个 period 的字面平方。有限 compact T 上选的 μ⁻¹ 线维数一，且与 πᵛ 的 μ 线完美配对（compact 投影的对偶是相反角色投影），所以 ṽ 的相应非零线和 v 的 pairing 非退化。好处球面与其对偶同样，无穷极端 K-type 两线对偶亦非退化。可用 CST Theorem 1.9 的变式把挑选的向量代入；在每个非标准坏处 β⁰ 由相应 toric eigenspace 上的常数或球面明确给出，既非零也不随 m 变。这里比较独立的单 Rankin Torus 与 Katz 原 GL₁ 分支，全程不需要先算出 Hsieh 三元组所有测试的 Shimizu preimage。

### 38.3. 同一代数 CM 取值的周期规范

将以上 P⁰ 写成 finite ideles 上的求和，保留局部向量及整个有限平均。K 类数一，可取代表于 Ô_K×；原 toric 在 ∞ 的选择使被积的一维 angular character 相消。故在原 τ chart 的各 finite adelic translates 的同一 holomorphic gₘ 值上，只需固定个数的有限标号及固定 Haar 权。当地紧单位上的 μₘ 与 m 无关。各右平移是实际 unitary automorphic right translation；换为古典 q 操作时保其 det 的 k/2 幂。在固定全 level 的 adelic 模型，这些取值用一个固定数域的 CM data（包括固定的 determinant 平方根）及 invariant differential 表示。选与 Katz 同一 CM 周期对：C/(Ω∞O_K) 上取代数微分 dz，换到 C/O_K 即 Ω∞dz。q-expansion 规定用 2πi dz，故记这个有限和用代数微分求值为 Tₘ，单位化 adelic period 与它满足
    Tₘ=(2πi/(√y Ω∞))^k P⁰_μ(v)
（若给 torus Haar 额外固定归一，在所有 m 同乘一个常数）。在 adelic finite translates 上此等式在**同一 τ chart**施行，若改写到别的 CM 点必须运输微分与 isogeny 的 determinant 因子。每个 Tₘ 在固定数域中：gₘ 的归一 theta q 系数在固定域，所有 primitive finite types、上面有限平均及 CM 点对应固定层的代数数据；有限 slash 改坐标至多带固定代数数的整数/二分权幂。对所有复共轭采用其共轭 τ、测试及微分，同一个配对等式共轭成立。

CST p.2539, Theorem 1.8/1.9 在 B=M₂ 上用 C∞=4^{k−1}π^{k+1}/Γ(k)。其两个 Petersson pairing 是同一自守表示在新向量及本稿所选向量上的配对之比；按 restricted tensor factoring，所有未变同球面位的因子完全相消。坏位类型/向量已固定；∞ 的新标准组合与两极端权 lines 的配对比固定：在 Whittaker 模型，把正/负半轴两个离散系列最小权向量相加即给源 p.2539 的 U₁,∞-不变的 normalized Whittaker，两个半轴支撑不交且各 Mellin 是 Γ_C(s+(k−1)/2) 的一半。固定 g_τ 和 j 互相共轭，极端线的 norm 不因这个 unitary translation 改变，反射的固定 i^k 等相位在 12|m 固定。有限处若用实际 contragredient 新向量与 det twist 再作 j 的模型相比较，其正规化常数只含那几个固定 ramified Whittaker values/epsilon；好处 W(1)=1。全局因此仅有一个与 m 无关的非零常数，绝不留一枚变动的 adjoint L-value。这也直接由原 Waldspurger 的 ||gₘ||²/L(1,Ad gₘ) 与 Hsieh (2.18) 作同一消去得到。被删掉的 tame L 因子取返回 primitive，仍只涉及 2,3,17 的固定 unitary parameters。由 (2πi)^{2k}/y^k 与 C∞⁻¹ 的乘积，及 y=√3/2、k=m+1 为奇数，存在一个固定非零 C 使
\[
 T_m^2=C\,\Omega_\infty^{-2m-2}\Gamma(m+1)
              (2\pi/\sqrt3)^m L(\nu_m,1)L(\nu_*,1). \tag{A}
\]
此处用 νₘ 为理想指数 (m+1,−m) 的 arithmetic ideal character，复 L(s) 若按 Castella 用 inverse 型，则两个同值写作 L(νₘ⁻¹,0), L(ν_*⁻¹,0)；因为 ν·νᶜ=N，换理想为共轭即可。公式也解释了选择最优 τ 的作用：若换用 τ=δ、而把其 differential 错当同一个，右边会人为出现变权的 2 的幂。

(A) 的常数可证明是固定代数数，无需把任一给定 p 的 local unit 当作全球单位。Katz algebraicity 使其右侧除 C 的量在 Qbar。由原十九锚 J′₁₉≠0，Katz 的目标分支在所有足够靠近中央的非中央 weight 上非零，固定 ν_* rank-zero 的分支在0非零。于是取某个 36·19ʳ 的正古典权，两边都非零；任何一次如此便将同一个 C 定成非零代数数之比。固定 C 和其逆在所有有限处的分母/分子由同一个有限集和有界次数支付；这个论证并未把变动的 Tₘ 自身的分母同样当成有界。若改 invariant differential，则 Tₘ 与 Ω∞ 必须按权成对改动。(A) 仅需 m>0 的离散系列，m=0 的 identity 由下面解析极限取，未把 CST 离散系列的 arch 公式直接套权一极限。

### 38.4. p-depletion 的字面平方及原特殊化

对每个目标 p，在 GL₂(Zₚ) 中选基把 O_{K,p}² 的分裂 torus 对角化，第一坐标对应 𝔭（即 ordinary canonical direction）。p 未稳定的新球面值与这一选择相容。在固定 finite toric 代表中可令 p component 为单位 1，两条 classical vectors 的当地 stabilizers 在 torus 上均包含整对角单位；选上述固定 Igusa 取向插补。算术根记为
    β=A(𝔭)ψ₀(𝔭)^m， α=A(bar𝔭)ψ₀(bar𝔭)^m .
此处古典 V f(q)=f(qᵖ)，单位化 adelic 对应 p^{-k/2}R(diag(p⁻¹,1))，因右移回 Q-有理 diag(p,1) 后在 ∞ 出现 p^{k/2}。在 μ 的 period 上该算子为 p^{-k/2}μ(𝔭)，其中 μ(𝔭)=ψ(𝔭)ψ₀(𝔭)^m A(𝔭)⁻¹p^{-k/2}。因此 (1−αV)(1−βV)（于原 α-stabilized ordinary form 上也等于 1−VU）给
\[
 E_m=(1-\nu_m(\mathfrak p)/p)(1-\nu_*(\mathfrak p)/p).
\]
Katz Thm.2.1.1 在两条 ν⁻¹ 上各自的未分歧 modified Euler 与双删除相乘精确是 (1−ν(𝔭)/p)(1−ν(bar𝔭)⁻¹)=(1−ν(𝔭)/p)²。固定 primitive tame 删项若需要，可全部并入先前的 C，不能移入 κ 变动的 p 支。于是原单 toric 读数的 p-depleted 取值在上述权等于
    Tₚ(m)=Ωₚ^{m+1} Eₘ Tₘ .
这个等式左边以相容 canonical Igusa differential 求值；正规化改变时左右同变。Tₚ 是固定 p 的解析权函数：在该 CM Hida branch 上取其 α-stabilized q-series，施 1−VU，再取有限多个固定 tame 模操作与固定 ordinary CM Igusa 点的求值。Katz–Hida 的 q expansion/Igusa realization 见 Castella *On the p-adic variation of Heegner points*, Prop.2.5 及式 (2.3)；这里只用该处关于 p-adic modular form 在固定 ordinary Igusa 点的 specialization，未使用该文 §2.5 限制 D_K<−3 且满足 Heegner hypothesis 的专门选点或其 Theorem 2.11。此处所选 K-CM elliptic curve 的 ordinary p-divisible group 给其 Igusa 结构，有限 translate 的分析取值随同一 branch 变化；其 determinant 的半幂在 2(p−1)|m 的权上取同一解析延拓。

由 (A) 与上述两枚 Euler，先在正的插值权、再由解析恒等原理，
\[
 T_p(m)^2=C\,
  {\mathcal L}_{p,\psi}^{-}(W(m))\,{\mathcal L}_{p,\psi\chi}^{-}(0).
 \tag{B}
\]
其中 W(m) 的字符为 η⁻ᵐ 在 anticyclotomic 群上的限制，或同时将 Artin 约定反转所得的反演；原 ψ 固定，绝不另挑 Teich 角。由于 p split、K 类数一、η 的 ordinary CM Galois character 在 anticyclotomic Lie 代数非零，W′(0)≠0；例如在 1+pO_{K,p} 的 norm-one 元 (u,u⁻¹) 上正是 u 的 ±2 次幂。固定 ν_* 在中心非零：复 rank-zero 已有精确中央证书，且两个 unramified Euler 不能为零（复绝对值 p^{-1/2}）。结合 R295 的原 Kψ=unit·Jₚ² 得在每个指定 p，
    ord₀ Tₚ = ord₀ Jₚ，   Tₚ′(0)≠0 ⇔ Jₚ′(0)≠0。
这才是回到原 usual-full Sha 充分门的比较；既不用原 Hsieh 物理 Schwartz 向量的未知 integral preimage，也不把单个位的 adjoint 单位看作跨 p 固定的阶。

跨 p 时 (A) 仍有 Γ(m+1)。古典二元 theta 在固定 CM 点的绝对矩满足 |Σ_z c(z)z^m e^{-cNz}|≪C₁^m Γ(m/2+1)·poly(m)，每个固定变换和有限数目的复共轭可同时取某个 C₁。Tₘ 的自然复上界因而约为 C₁^m√(m!)·poly(m)；若以 m! 去正规化得到小 house，便引入每一个 ℓ≤m 的 v_ℓ(m!)。对每个固定 p，(B) 只使 bad 的原单 period 在零点至少二阶；未由此取得原全局分母抵消、非零简单导数或无穷个好素。先前 small Petersson quotient 与本稿无变动 adjoint 的大 CM 值不能交叉拼接成同一个算术数。

来源：Cai–Shu–Tian, *Explicit Gross–Zagier and Waldspurger formulae*, Algebra & Number Theory 8 (2014), pp.2538–2540, (1-1), Theorems 1.8–1.9，https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf 。Hsieh, 作者 2025-11-11 本 https://www.math.ntu.edu.tw/~mlhsieh/research/TRIPLE3.pdf ，(2.18), (3.10), (3.14)–(3.15), Prop.3.7。Castella, https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf ，Thm.2.1.1, Lemma3.2.1, (3.11)–(3.12)；其 Hida 求值 (2.3) 见 https://web.math.ucsb.edu/~castella/Heegner.pdf 。

## 39. 单Gaussian的真实周期与原S整个截面的识别

### 39.1. 全有限轨共用同一二元 theta 模型

沿用本卷§38的单 toric 平方，τ=ω、k=m+1、μₘ=ψψ₀ᵐ/A，πₘ=θ(Aψ₀ᵐ)，源微分的晶格是 Ω∞O_K 且 Ω∞=sΩ，s=(1−ω)⁻¹，Ω>0。选定坏位的一个 w∈GL₂(A_f)，其各分量就是前稿选出的 newvector right translates，其他地方取1。所取 test vₘ 对 12|m 有 vₘ=e_μ R(w)vₘ⁰。由于局部 e 的积分相当于在 P 的积分变量中再作 compact torus 变元，归一 vol=1 后 P_μ(vₘ)=P_μ(R(w)vₘ⁰) 字面相等。后一个表达对所有 6|m 都有定义；在部分 m 某个定向局部投影未预先计算也无妨。

K 类数一，A_Q×K×\A_K× 的有限 ideles 可取整单位代表，再除 finite stabilizer 得固定有限多 t_i∈Ô_K×。可以统一采用 full principal level；所有权的 ψ₀ᵐ 在整单位上平凡，包括三处，但此断言在 6|m 时**并不要求**三处 uniformizer 的 unitary 值也相等。toric finite 权 μₘ(t_i) 和 Haar 权因而不随 m。有限章和在所有 m 一律使用相同点、同一有限 translate w。取 b>0 有理数，使 det(w)Ô=bÔ。令 r_i=t_iw，d_i=det(r_i)/b∈Ẑ×。右乘 diag(d_i⁻¹,1) 属于全部原 K₁(N_g)，不改变 primitive 新向量。继而统一在左乘 Q-有理矩阵 diag(b⁻¹,1)，将所有这些有限矩阵同时化为 γ_i∈SL₂(A_f)，且同一 arch point τ 变为 τ/b，经典 adelic factor 从 y^{k/2} 变为 (y/b)^{k/2}。

在类数一及 6|m 下，gₘ 的 q¹ 归一为原二元 theta
    (1/6) Σ_{x∈O} Φ_A(x)x^m q^{N x}，
其中只是将有限 ray 角写于主元 x、在 conductor 不互素处取零。ψ₀((x))ᵐ=xᵐ，A((x)) 对全部六单位不变。保持 norm 的正交群作用与 SL₂ 的有限 Weil 表示对易；有限 adelic translate γ_i 只将有限 Schwartz 函数换为 r_f(γ_i)Φ_A，∞ 持原 holomorphic harmonic xᵐ。可直接用 theta kernel 的 SL₂(A_f) equivariance 或用局部傅里叶转换和 Poisson 求和；Weil index 属于固定 norm 二次型，不把无穷多项式的 degree 另附到 finite transform。所有各项的有限 Haar/char 权和为一个固定 Φ∈S(A_{K,f})；包括初 1/6 及任何统一的有限归一。其支撑在一个固定 fractional lattice，且在一个固定更小 lattice 上周期。前稿的代数 CM 数于是满足（所有12|m，右侧也一直定义到6|m）
\[
 T_m=b^{-1/2}\frac{2\pi i}{\Omega_\infty}
       \left(\frac{2\pi i}{\sqrt b\,\Omega_\infty}\right)^m
       \sum_{x\in K}\Phi(x)x^m e^{2\pi i\tau N x/b}.
\]
任取 η∈μ₆，x↦ηx 的正交变换与 r_f(γ_i) 对易，故 Φ 仍分别取 μ₆ 不变值。在这里若将同一 t_i w 错换成各自不相容的实平方根 determinant，便会失去共同 b。

用 + 支 θ(Aᶜψ₀ᵐ) 时，初 finite weight 是 Φ_Aᶜ(x)=Φ_A(bar x)。c 为同一 norm 二次型的正交变换，也与每一个 r_f(γ_i) 对易；μ(t_i) 未动。因而经 x↦bar x 换元，+ 支是同一个 Φ 而将 x^m 换作 bar x^m。对所有正的 6|m，它的 Rankin L 恒含 L(ψ,1)，所以 Waldspurger 给这个原 period 恒零（若局部 Hom 不存在，period 本身亦零）。m=0 不直接套 CST 的离散系列无穷常数：按本节§39.3对7处同一解析求值的有效延拓，本卷§38(B)给 T₇(0)=0，且两枚中心 Euler 与 Ω₇ 都非零，故代数 T₀=0；g₊,₀=g₋,₀，反轴的常数项也为零。这个推论不借§39.3后半的相位定号，其非零输入只用 m=6。非六倍的两个方向和均自动被 μ₆ 对称杀掉。于是
    Σ_x Φ(x)bar x^m exp(2πi τ Nx/b)=0  对每个 m≥0，
而 x^m 方向有前稿实际 Tₘ，不曾从一个方向的零直接推出另一方向零。此处陈述的全权延拓只涉及固定 finite lift 和单 toric period，m≡6 mod12 的局部测试是否成为非零 test 已由下文的整个截面鉴定处理。

### 39.2. 曲率与两个椭圆变量

在上述 fractional lattice 上 exp(−πi Nx/b) 是一个有固定有限周期的相位：只要 λ 同时在原周期格且 Tr(x barλ)/b、Nλ/b 均为偶整数，则平移 λ 不变。吸收此相位得 Ψ。置 a=π√3/b，β=2πi/(√b Ω∞)，并定义
\[
 H(t,s)=e^{-ts/(2a)}
          \sum_{x\in K}\Psi(x)e^{-aN x+t x+s\bar x}.
\]
Gaussian 衰减使此函数在 C² 局部正规收敛。取固定 lattice L=nO_K，n 为充分可除正整数，使 Ψ(x+λ)=Ψ(x)，并对所有在支撑格中的 x 及 λ∈L 满足
    Tr(bar(δλ/b)x)∈2Z.
这么选可行，因为所有 rational denominators 固定。对自由双变量先把 (t,s) 平移 (a barλ,aλ)。以 x−λ 重标给乘子 exp(aNλ+tλ+s barλ)。另作 (a barλ,−aλ) 平移时，项的附加指数 a(barλ x−λ bar x) 属于 2πiZ：等式由上一 trace 条件及 δ=i√3 直接代入。因此合成后是只动 t 的平移，Gaussian 补偿因子 exp(−ts/(2a)) 准确抵掉 s barλ。相同计算交换两轴得
\[
 H(t+2a\bar\lambda,s)=e^{aN\lambda+t\lambda}H(t,s),\qquad
 H(t,s+2a\lambda)=e^{aN\lambda+s\bar\lambda}H(t,s).
\]
这给正次数外积线丛的两个字面 multiplier。上一节全轴零给 H(0,s)≡0。定义整函数
    G(z)=β H(βz,0)，
其 m 阶导数为上节定义的 Tₘ，并对 6∤m 为零。令 Λ_G=(2a/β)bar L，γ=|β|²/(4a)=π/(√3|Ω∞|²)。则
\[
 G(z+\ell)=\exp(2\gamma\bar\ell z+\gamma|\ell|^2)G(z)
 \quad(\ell\in\Lambda_G).
\]
有 (2a/β)=−δΩ∞/√b，故 Λ_G 与 (Ω/√b)O_K 可公度（s,δ∈K×）。由 G(0)=0，其值不能含一个先验任意增添的常量。

原 S₀(z)=S(z/√34) 具有**同一个 γ**。在 Λ_E=Ω∞O_K 上等边晶格的 Weierstrass quasi-period 是 η_ℓ=π barℓ/area(Λ_E)：反全纯系数由 Legendre 关系定出，可能的正则线性系数被 [ω] 的三次旋转迫零。area=√3|Ω∞|²/2，而 S 是 degree 34 的 σ^{34} 乘椭圆函数，故缩放 z/√34 后乘子正是 exp(2γ barℓ z+γ|ℓ|²)；σ 自带的 ± 半字符也由偶次34杀掉。可取 Λ_S=√34·Ω∞O_K 对所有平移，原 S₀(0)=0，且 s₆=1。两个 theta 截面共同的 γ 是下文实周期分离的必需条件。

### 39.3. 在固定七处拉直所有十二倍权的符号

6|m 时 ηᵐ=(ψ/barψ)ᵐ，因 ψ₀/ψ=κ 且 κ²ᵐ=1。故 L(νₘ,1)=L(ψ^{2m+1},m+1)。把 R295(15) 代入上稿(A)，存在一个固定 A≠0 使
    Tₘ²=A·34⁻ᵐ(m!sₘ)²   （12|m,m>0）。
它包含固定代数 L(ν_*,1)/Ω∞，A 为固定非零代数数。逐权平方不能在这一行自行定号。

辅助选 p=7 只为比较解析权的相位。它是好 ordinary split，于 A,B,ψ,ν_* 的 tame 导子均无关。在7处 g 是否 irregular 无需假设；单 toric 的 Hida family、canonical Igusa 求值及两个 p-Euler 只用实际 CM branch。对原 S，R295 §§2–4 的 Amice 构造可对 **7S** 使用：原多项式仅固定分母7、普通 sigma 仍在 tZ₇[[t]]，再除7得有界 Q₇-值测度，容许统一的 −1 估值误差。R295(20) 的原正权插值全数仍真，(21) 的误差至多 v₇≥m−1，足以同样取极限、证明整支 (4) 于 Q₇。这里没有调用原 full-Sha 比较在额外七处的推广。

单 Euler 正号也可直接核。R295§19.1 已用与原13算子交换及全格范数给真实 inverse 7-core 在 S 线的 c₇∈μ₆，标号按 R300(22)–(25)。其真正 core 测度给 G₇(t_m)=(1−c₇ eₘ)Mₘ，eₘ=πᵐ/barπ^{m+1}，Mₘ=Ω₇ᵐm!sₘ。另一边真实的完整正权平方及 (4) 给 G₇(t_m)²=(1−eₘ)²Mₘ²。取 m=6，M₆≠0（s₆=1、7∤6!）且 e₆∈7⁶Z₇，两个括号均≡1 mod7，故只能取正，c₇=1。这固定了所有 6|m 的真实单 Euler 号。采用相容的同一 Ω₇ 和普通方向。

于是对 12|m，我们有两个在 p-adic weight m 中解析的函数
    T₇(m)，  34^{-m/2} Ω₇ G₇(t_m)·(1−ν_*(𝔭)/7)。
后者的 34^{-m/2} 由 ⟨34⟩^{-m/2} 插补，因为 6|m/2。第一项在上稿 §4 由原 p-depleted CM Igusa 测试定义。二者平方比为 A；二者都非零解析函数：G₇(t₆)≠0，其在稠密的十二倍正权不可能全零。开盘上解析函数环为整环，选 A 的一个根，乘积 (T₇−√A U)(T₇+√A U)=0 强制全盘一项恒零。将两边共同的非零 Euler、相同 Ω₇^{m+1} 消掉（p-adic 根号用一次非零插值权定回同一代数数），得一个固定 c∈Qbar× 满足
\[
 T_m=c\,34^{-m/2}m!s_m\qquad(12\mid m).
\]
对 m=0 两边为零。此处并不声称同一 p-adic branch 已为 m≡6 mod12 的原复值符号作决定。

### 39.4. 实傅里叶周期分开整截面

令 ζ=exp(πi/6)，ζ²∈μ₆。G 和 S₀ 各自 μ₆ 不变，十二倍系数已全部相等，故作为整函数
    G(z)+G(ζz)=c(S₀(z)+S₀(ζz))。
取 G 的真实磁周期格内任意正实周期 a₁，G(ζ·) 的相应正实周期 a₂；在正实数的有理可公度类中有
    a₁∈(Ω/√b)Q×， a₂∈(√3 Ω/√b)Q×。
确实 Λ_G 与 ΩO_K/√b 可公度，K∩R=Q，而 ζ=(3+δ)/(2√3)；乘以 ζ⁻¹ 后的格与 √3Λ_G 可公度。相同地 S₀ 与 S₀(ζ·) 的正实许可周期类分别是 b₁∈√34 Ω Q× 与 b₂∈√102 Ω Q×。a₁/a₂、b₁/b₂ 均无理。对任意这四个函数 U 及其真实许可正实周期 a，定义 h_U(t)=exp(−γ t²)U(t)（t∈R）。由 §2 的字面 multiplier 得 h_U(t+a)=h_U(t)，对旋转 ζ 也成立，因为 bar(ζa)ζt=at。四个真实周期函数的实轴恒等式因 γ 相同而保留。

对任何一个这样的连续周期函数，频率 ξ 处的长区间平均 M(h(t)e^{-2πiξt}) 存在；把区间分整周期即见除非 ξ∈a⁻¹Z 否则平均为零，否则为普通 Fourier 系数。h_{S₀} 和 h_{S₀(ζ·)} 都不是常数，因其在0为零且 S 非零；所以均至少有一个非零频率。右边二函数的非零频率格属不同 Q-线，不会互相相消。左边同样只有两条不同的可能 Q-频率线。故每一条右频率线都与左边**唯一**一条线相同，亦即要么 a₁/b₁、a₂/b₂ 有理，要么 a₁/b₂、a₂/b₁ 有理。对每个这样的配对单独取所有非零 Fourier 系数，余下两条不同 Q-线的函数对此频率均无贡献。于是该对的差没有任何非零 Fourier 系数；因其两个周期有理可公度，该差为具共同周期的连续函数，Fourier 唯一性令其为常数。零处两边都为零，所以常数也是零。这一步保住了可能附加的 exp(γz²)，并通过原零点杀掉它。解析恒等定理遂给严格的二选一
\[
 G(z)=c\,S(z/\sqrt{34})\quad\hbox{或}\quad
 G(z)=c\,S(\zeta z/\sqrt{34}).
\]
第一种须 b∈34(Q×)²，第二种须 b∈102(Q×)²；其中 b 是原 chosen translate 的 determinant ideal，并非另选复 period 代表。换 ω/δ 取向、双重对偶或重新选择允许的 w 时应重新核这条 b 分类。两式在 m≡6 mod12 时给相反的固定符号，绝不逐 m 自选。由此 fixed toric 原 raw moments 以及全部有限处分母都与 R295 真有理 hₘ=m!sₘ 按固定 c、34^{-m/2} 和至多六倍交替相位关联。这个完整鉴定表明该单截面回到了原 S；它没有证明 J′ₚ 在无穷多个普通素数非零。

来源：R295 主卷 (1),(4),(15),(18)–(21)、其混合导子续卷 §19 的 7-core，以及 R300(22)–(25)；另见上稿使用的 CST Theorems 1.8–1.9 的实际单环面积分及 Katz 插补。

## 40. 原惰性环面两枝的全深差商与固定非单位微分

**已证明。** 沿 §§38–39 的同一 $K=\mathbb Q(\sqrt{-3})$、$\tau=\omega$ 的实际 CM 点 $A$、原代数微分 $\omega_A$、完整 tame 环面泛函，以及 R301(2),(4),(19)–(22)、R303(28)–(30)。取 $p\equiv11\pmod{12}$，除去固定 tame 分母、固定扩域的分歧素及下文 $c_G\ne0$ 的分子分母，选其上方一个位。原来的整个 $J_p$ 保留，不改成一个固定低权矩。

### 40.1. 同一个有限 Schwartz 函数的整差商

§39 的共同有理行列式记为 $b>0$，共同有限 Schwartz 函数记为 $\Phi$。实际当地修改仅在 $S=\{2,3,17\}$，故 $b$ 为 $S$ 单位；$\Phi$ 是 $\mu_6$ 不变的，并在 $S$ 外取 $\mathcal O_{K,\ell}$ 指示。把 §39 的相同有限平移作用在未专门化的上半平面变量，在一个充分深、固定的 tame level 分支上得到真实的权 $m+1$ 模形式
$$
 \begin{split}
 h_m^-&=b^{-(m+1)/2}\sum_{x\in K}\Phi(x)x^m q^{Nx/b},\\
 h_m^+&=b^{-(m+1)/2}\sum_{x\in K}\Phi(x)\bar x^{\,m}q^{Nx/b}.
 \end{split}                                                   \tag{I1}
$$
分数指数使用同一个固定 cusp width；$\sqrt b$ 及物理相位一次固定。对 $12\mid m$，§39 的两个可能 $\zeta_{12}$ 旋转相位一致，故
$$
 h_m^+(A,\omega_A)=0,\qquad
 h_m^-(A,\omega_A)=T_m=c_G34^{-m/2}m!s_m,\quad c_G\in\overline{\mathbb Q}^{\,\times}.
                                                               \tag{I2}
$$
$m=0$ 的零使用 §38(B) 在辅助 $7$ 处、其非零 $E_0\Omega_7$ 及两个权一形式在 $m=0$ 相等；不在权一错误套用离散系列公式。

令
$$
 d=p+1,\quad k_r=(p-1)p^r,\quad m_r=dk_r=(p^2-1)p^r,\qquad
 D_r=\frac{h_{m_r}^--h_{m_r}^+}{p^{r+1}}\quad(r\ge0).
$$
$K_p/\mathbb Q_p$ 未分歧二次，故 $x^p\equiv\bar x\bmod p$。于是
$(h_d^--h_d^+)/p$ 是整的权 $p+2$ 形式，其指定值为
$c_G34^{-d/2}(p+1)!s_{p+1}/p$。此值模 $p$ 非零时，R303(29) 给这个 $p$ 的通常全 Sha 有限。

全部 $D_r$ 也为整形式：若 $x$ 是 $p$ 单位，则 $x^{p^2-1}$、$\bar x^{p^2-1}$ 在 $1+p\mathcal O_{K_p}$，其 $p^r$ 次幂之差可被 $p^{r+1}$ 除；非单位的 $m_r$ 次幂则在 $p^{m_r}$。因此指定 cusp 的每个系数整。由于 $p$ 不除 tame level，在相应几何 full-level 的固定连通分支上用整 $q$ 展开原则：清分母后，降模截面在一个 cusp 的完成处为零，便在光滑不可约特殊纤维上为零，逐次除 $p$ 即恢复整性。不把不同 tame 分支无证混同。

### 40.2. 真正非零的 $q$ 展开极限

在该 cusp 的系数 supremum 范数中，
$$
 D_r\longrightarrow
 \mathcal L=\frac{p^2-1}{p\sqrt b}
       \sum_{\substack{x\in K\\x\ p\text{-单位}}}
        \Phi(x)\log_p(x/\bar x)\,q^{Nx/b}.                    \tag{I3}
$$
证明直接在单位上展开
$\exp(p^r\log(x^{p^2-1}))$：除 $p^{r+1}$ 后的误差对全部单位一致趋零。非单位误差的赋值至少 $m_r-r-1\to\infty$。又
$b^{-m_r/2}\to1$。每个范数壳有限，超距三角不引入随壳点数增长的误差。

(I3) 有一个固定的非零系数。首先有 $x_0\ne0$ 使
$\Phi(x_0)\ne\Phi(\bar x_0)$；否则 §39 的两个 Gaussian 轴相同，而其中一轴全零、另一轴是已证非零的原整截面，矛盾。

选 $\beta_0\in K^\times$，使其分式理想仅支于 $S$，并在这些素处与 $(x_0)$ 有相同赋值。类数一保证存在。三个有理素 $2,3,17$ 在 $K$ 都不分裂，所以
$\beta_0/\bar\beta_0\in\mu_6$。射线类素理想定理允许一次选定 degree-one 素生成元 $z$，在 $S$ 各处足够接近 $x_0/\beta_0$，使
$$
 \Phi(\beta_0z)=\Phi(x_0),\qquad
 \Phi(\beta_0\bar z)=\Phi(\bar x_0).
$$
令 $q_0=Nz$。$\Phi$ 支撑中范数为 $N\beta_0q_0$ 的元素仅可能在
$\mu_6\beta_0z$ 和 $\mu_6\beta_0\bar z$ 两轨：在 $S$ 外无分母，每个 $S$ 处的赋值由范数唯一确定，而 $q_0$ 分裂为两个素理想。因此相应 $q$ 系数精确为
$$
 \frac{6(p^2-1)}{p\sqrt b}
   \bigl(\Phi(x_0)-\Phi(\bar x_0)\bigr)\log_p(z/\bar z).       \tag{I4}
$$
对所有好惰性 $p\ne q_0$，它在 $\overline{\mathbb Q}_p$ 中非零：
$z/\bar z$ 在 $q_0$ 的一个素理想上有非零赋值，故不是根单位；
它在 $p$ 为单位，而有限局部扩张的单位上的 $\log_p$ 核是挠群。

若只为一个给定 $p$ 要求模 $p$ 的单位，可在同一 tame 射线上另加
$z\equiv1+p\sqrt{-3}\bmod p^2$，于是
$\log_p(z/\bar z)/p\equiv2\sqrt{-3}\bmod p$。此时 $z$ 随 $p$ 而变；
固定 $z$ 的 (I4) 只称有理 $p$ 进非零。上述非零完全在同一 $\Phi$ 内证明，尚未推出原指定超奇异 CM 值非零。


### 40.3. 全深读数的确切阶乘和两个收敛单位

记
$$
 c_p=[z^{p+1}]\log(\sigma_1(z)/z),\qquad pc_p\in\mathbb Z_p^\times.
$$
R301 给 $s_m=17^{m/6-1}\alpha_m$ 和
$J_p(k)=k!(34c_p)^{-k}\alpha_{(p+1)k}$。代入 (I2) 得每个 $r$ 的准确恒等式
$$
 \frac{D_r(A,\omega_A)}{k_r!}
   =\frac{c_G}{17}\,u_r\,\frac{J_p(k_r)}{p^{r+1}},             \tag{I5}
$$
其中
$$
 u_r=
  17^{m_r/6}34^{-m_r/2}(34pc_p)^{k_r}
  \frac{(pk_r)!}{p^{k_r}k_r!}
  \binom{(p+1)k_r}{k_r}.                                    \tag{I6}
$$
这是 $((p+1)k)!/(k!)^2=\binom{(p+1)k}{k}(pk)!/k!$ 的直接代入，没有删去变权阶乘。

(I6) 前三因子趋于 $1$：各底为 $p$ 单位，指数是固定整数乘
$(p-1)p^r$。第四因子
$$
 C_r=\frac{(pk_r)!}{p^{k_r}k_r!}
    =\prod_{\substack{1\le a\le pk_r\\p\nmid a}}a
    \equiv1\pmod{p^{r+1}}                                   \tag{I7}
$$
也趋于 $1$。确实 $pk_r=(p-1)p^{r+1}$，分成 $p-1$ 个完整模
$p^{r+1}$ 的块；每块单位的乘积为 $-1$，因为逆配对后只剩 $\pm1$。

令 $a_0=p^2-1,b_0=p-1$，
$B_r=\binom{a_0p^r}{b_0p^r}$。Lucas 给 $B_0$ 为单位。逐因子分开 $p\mid j$ 的项，
$$
 \frac{B_{r+1}}{B_r}
 =\prod_{\substack{1\le j\le b_0p^{r+1}\\p\nmid j}}
      \left(1+\frac{(a_0-b_0)p^{r+1}}j\right)
 \equiv1\pmod{p^{r+2}},                                     \tag{I8}
$$
因为 $a_0-b_0=p(p-1)$。故 $B_r$ 为 Cauchy 列并收敛到
$\beta_p\in\mathbb Z_p^\times$，进而 $u_r\to\beta_p$。

原 $J_p$ 在 $0$ 解析且 $J_p(0)=0$。于是 (I5) 给
$$
 \lim_r\frac{D_r(A,\omega_A)}{k_r!}
       =\frac{c_G}{17}\beta_p\frac{p-1}{p}\,J'_p(0).         \tag{I9}
$$
另一方面，未除 $k_r!$ 的 $D_r(A,\omega_A)$ 对每个 $p$ 无条件趋零，
因为 $v_p(k_r!)=p^r-1$，而 (I5) 其余部分的赋值有统一下界。
因此不能把 (I3) 的非零 $q$ 展开先作通常 CM 评价，再称它等于 (I9)。

### 40.4. 一个固定微分精确支付全部阶乘

取一次固定的代数根
$$
 \lambda^{p^2-1}=-p.
$$
此处只使用这个根，不把它无证认作某个既定严格 Lubin–Tate 参数。置
$$
 w_r=\frac{p\,k_r!}{\lambda^{m_r}} .
$$
因 $\lambda^{m_r}=-p^{p^r}$、$v_p(k_r!)=p^r-1$，每个 $w_r$ 都是
$\mathbb Z_p$ 单位，且 $w_0=-(p-1)!$。准确地
$$
 \frac{w_{r+1}}{w_r}=C_r\equiv1\pmod{p^{r+1}} .
$$
整条尾乘积仍有同一精度，故 $w_r\to w_p\in\mathbb Z_p^\times$；
这里不仅使用“相邻比趋于一”。

模形式的微分齐次性给真正逐权 CM 点值
$$
 \boxed{\quad
 p\lambda\lim_rD_r(A,\lambda\omega_A)
   =\frac{c_G}{17}w_p\beta_p\frac{p-1}{p}\,J'_p(0).
 \quad}                                                       \tag{I10}
$$
同一个 $A$、同一个非单位微分 $\lambda\omega_A$ 已足够，不需逐权任意除数。
(I10) 的非零逐 $p$ 即足够原 R303 的通常全 Sha 判据；仍未证明它对无穷 $p$ 非零。

这一固定微分也给精确的解析边界。对任意 $a\in\mathbb C_p^\times$，
$$
 D_r(A,a\omega_A)=a^{-(m_r+1)}D_r(A,\omega_A).
$$
若 $v_p(a)<1/(p^2-1)$，则其赋值主项至少为
$$
 p^r\bigl(1-(p^2-1)v_p(a)\bigr)+O(1)\longrightarrow+\infty;
$$
故这些值无条件趋零。若 $J'_p(0)\ne0$，(I10) 的临界框非零。
因此不存在沿同一 Hodge 纤维、同时含 $a=\lambda$ 及任一上述外侧子环的连通刚性环域，使整列 $D_r$ 局部一致收敛到一个解析函数：外侧极限恒零，恒等原理便使临界框也为零，矛盾。
这不排除仅在 $|a/\lambda-1|<1$ 的局部盘存在极限，也没有构造从 cusp 到该盘的共同 Banach 域。


### 40.5. 惰性球面迹及相邻 CM 曲线的实际 Hodge 格

两枝在 $p$ 都球面且 $a_p=0$，中心角色相同，环面字符在单位上平凡。先共同未分歧扭去中心。非分裂紧环面在 $PGL_2(\mathbb Q_p)$ 树的第 $n$ 球面上传递：$\mathcal O_{K_p}/p^n$ 的本原有理直线都是单位乘标准线，其稳定群是有理单位，故轨大小为 $(p+1)p^{n-1}$。

记球面整和为 $A_n$。真实树递推
$$
 A_1^2=A_2+(p+1),\qquad
 A_1A_n=A_{n+1}+pA_{n-1}\quad(n\ge2)
$$
在 $a_p=0$ 上给：奇 $n$ 环面平均为零，偶 $n=2j>0$ 的平均为
$(-1)^jp^{-j}$。撤回中心扭后，统一附上 $\omega_g(p)^j$。
两枝的因子完全相同，没有从 $p$ 邻点平均产生一条额外的差读数。
代数微分的尺度须另算。

取几何循环 $C_n\subset A[p^n]$ 和商 $\phi_n:A\to A_n=A/C_n$。
未分歧 height-two CM Lubin–Tate Newton 多边形给本原 $p^j$ 参数的赋值
$$
 \frac1{(p^2-1)p^{2(j-1)}}.
$$
在 Néron 微分下，$\phi_n^*\omega_{A_n}/\omega_A$ 的赋值为全部非零核参数赋值之和。确实有限平坦商的形式参数由 Weierstrass 准备写为
$t\prod_{P\ne0}(t-t(P))$ 乘整单位，取线性系数即得
$$
 v_p(\phi_n^*\omega_{A_n}/\omega_A)
 =\sum_{j=1}^n\frac{\varphi(p^j)}{(p^2-1)p^{2(j-1)}}
 =\frac{p(1-p^{-n})}{p^2-1}.                                \tag{I11}
$$

Andreatta–Iovita, *Katz type p-adic L-functions for primes p non-split in the CM field*,
Comment. Math. Helv. **99** (2024), 641–716，Lemma 3.1（印页659）给
$$
 v_p(\operatorname{Hdg}(A_n))=\frac1{p^{n-1}(p+1)}.
$$
其 §§4.1、5.2 的 Hodge 格由
$\Omega_{A_n}=\delta_n\omega_{A_n}$ 生成，其中
$\delta_n^{p-1}$ 生成 Hodge 理想。因此
$$
 v_p(\phi_n^*\Omega_{A_n}/\omega_A)=\frac p{p^2-1}.           \tag{I12}
$$
它与 (I10) 的尺度 $1/(p^2-1)$ 恰差 $1/(p+1)$。出版文 §§5.1–5.3 的评价在有足够大 $p$ 导子及 canonical subgroup 的 $A_n$ 上进行，不能直接当成原未分歧行的权一 $q$ 极限在 $(A,\lambda\omega_A)$ 的评价。[出版全文](https://ems.press/content/serial-article-files/48931?nt=1)。

(I1)–(I12) 已给同一原源、同一 CM 点的确切全深判据；$q$ 展开非零、相邻曲线可评价及原临界框非零是三个有明确比较问题的陈述。


### 40.6. 同一临界框上的真实数字路径依赖

仍不换 (I1) 的两个形式。对任意固定 $N\ge1$，置
$$
 a_N=1+p^3+\cdots+p^{3(N-1)},\quad
 k_{r,N}=a_N(p-1)p^r,\quad m_{r,N}=(p+1)k_{r,N},
$$
并用
$$
 D_{r,N}=\frac{h_{m_{r,N}}^--h_{m_{r,N}}^+}{a_Np^{r+1}} .
$$
因为 $a_N$ 为 $p$ 单位，§40.2 的同一个一致估计给每条固定 $N$ 的路径
$D_{r,N}\to\mathcal L$，包括 (I4) 的同一个固定非零系数。原有限权、tame 泛函、CM 点及 $\lambda\omega_A$ 都未改变。

记 $s_p(n)$ 为 $p$ 进数字和，$F(n)=n!\,p^{-v_p(n!)}$。把 (I5) 的阶乘完全展开，令 $k=k_{r,N},m=(p+1)k$，得到
$$
 \begin{split}
 p\lambda D_{r,N}(A,\lambda\omega_A)
  ={}&\frac{c_G}{17}\,17^{m/6}34^{-m/2}(34pc_p)^k
       (-1)^{a_N}p^{\,1-N}\\
    &\cdot\frac{F(a_N(p^2-1)p^r)}{F(a_N(p-1)p^r)}
       \frac{J_p(k)}{a_Np^{r+1}} .
 \end{split}                                                   \tag{I13}
$$
为核其中唯一的 $p$ 幂，Legendre 精确给
$$
 1+\frac{s_p(k)-s_p((p+1)k)}{p-1}=1-N.
$$
各非零三位块之间有一位空隙，所以两个数字和分别为
$N(p-1)$ 和 $2N(p-1)$，没有跨块进位。

(I13) 的单位阶乘比确有非零极限。对任一固定偶数 $A$，
$F(Ap^{r+1})/F(Ap^r)$ 为 $1,\ldots,Ap^{r+1}$ 中全部 $p$ 单位的乘积；
分成 $A$ 个完整块即得它模 $p^{r+1}$ 等于 $1$。
将此分别用于 $A=a_N(p^2-1)$ 和 $A=a_N(p-1)$，得比值是 Cauchy 单位。
其余单位因子趋于 $1$，且
$J_p(k)/(a_Np^{r+1})\to(p-1)J'_p(0)/p$。

因此若 $J'_p(0)\ne0$，每个 $N$ 的真实临界极限均存在，且
$$
 v_p\!\left(\lim_r p\lambda D_{r,N}(A,\lambda\omega_A)\right)
 =v_p\!\left(\frac{c_G}{17}\frac{p-1}{p}J'_p(0)\right)+1-N.   \tag{I14}
$$
同一非零 $q$ 极限在同一框上，随真实趋零权路径产生任意低的估值。
故不存在一个对这个共同 $q$ 范数连续、并与全部这些古典 CM 评价相容的普遍评价泛函；这个结论甚至不需要连接临界框与外环。若 $J'_p(0)=0$，则每个固定 $N$ 的 (I13) 极限同时为零。要使用原 $J'_p(0)$，必须保持指定数字路径或完整的原测度／平方公式。

这一区别有一个纯手算的实际锚 $p=23$，不作为无穷素数结论。沿 R301(17) 取 $t=z^6$，
$$
 W=1+At+Bt^2+Ct^3+\cdots,\qquad
 A=-1/7,\ B=A^2/13,\ C=AB/19 .
$$
模 $23$，$(A,B,C)=(13,13,21)$；由
$[t^n]\log(\sigma_1(z)/z)=-[t^n]W/((6n)(6n-1))$，
前三项为 $(8,6,20)$，$\exp(34\log(\sigma_1/z))$ 的前三项为 $(19,5,22)$。
原多项式
$$
 P=W^{14}-\frac{53}{7}tW^{11}-\frac{12}{7}t^2W^8
                         -\frac{80}{7}t^3W^5
$$
的 $t^0,\ldots,t^3$ 系数为 $(1,20,3,6)$。所以
$$
 \alpha_{24}=6+3\cdot19+20\cdot5+22=185\equiv1\pmod{23},
 \qquad s_{24}=17^3\alpha_{24}\equiv14\pmod{23}.
$$
R303(29) 遂给原 $J'_{23}(0)\ne0$。固定比较常数 $c_G$ 在 $23$ 即使不是单位，仍非零；它不改变 (I10)、(I14) 的非零与不连续结论。
