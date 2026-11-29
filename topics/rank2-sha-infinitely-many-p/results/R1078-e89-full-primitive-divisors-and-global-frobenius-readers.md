

## 19. 固定辅助分点的定量范数与真实 Weil 非剩余

本节承接 [§18的(U1)–(U4)](R1078-e89-sign-pair-full-sources-and-four-division-readers.md)。保持其中 的 E=E₋₈₉、P=(5,6)、K=Q(ω) 与普通射线 (π)。β=barπ，πβ=p，物理 E 在这个 p 位上的 Frobenius 是 [π]，a_p≠1 mod p。可用同一个固定有理点 P★=2P。排有限 p 后，对每一个所余 p，存在 C_p≥0 及 j 的一个同余类，使其中每个充分大 j 均有良辅助素 q_j 满足
```
 Ann_O(P★ mod q_j)=(p^j),       j≤v_p(Nq_j−1)≤j+C_p.          (U5)
```
不同 j 的 q_j 因真实出现理想不同而不同。常数与同余类可依 p。

**首一函数与固定坏素。** 记 G∈{P,2P}，D_j 为 (U3)，r_j=p^(2j−2)(p−1)^2 是 full primitive 点的个数。有理 Galois 至多共轭 O 的作用，保理想 (p^j)，所以保所有 primitive 点的 ± 对，D_j∈Q[x] 严格首一，D_j(G)∈Q×。对每个固定坏有理素 ℓ（含 2、3、89、G 分母及原固定例外），一次选局部有限扩张使 E 有良模型及坐标变化 x=u²x′+r。此处 j 不变式为零，所以 E 潜在良。u、r、两个 G 的运输皆取于这个固定扩张。p≠ℓ，所有 primitive U 在好模型仍有满 p^j 阶，故 x′_U 整。若 G′ 约化 O，则每个 v(x′_G−x′_U)=v(x′_G)，固定不变。若 G′ 仿射，排掉它在固定有限剩余域中的阶的素因子 p，全部差皆单位。D_j 含 r_j/2 个因子，故原 Q_ℓ 归一的赋值满足
```
 v_ℓ(D_j(G))=r_j b_(ℓ,G).                                    (U6)
```
这里 b_(ℓ,G)∈Q 是只依 ℓ、G、模型的常数；扩域赋值除固定分歧指数。从而这些有理素对 θ_j(G)=log_p D_j(G)、log_p p=0 的贡献精确为 r_j Σb_(ℓ,G)log_p ℓ，p 估价至少 2j−2−O_p(1)。

p 处每个 full U 有满 étale β^j 部、约化有阶 p^j。两个 G 在所余 p 仿射且约化阶素于 p（a_p≠1），所以 v_p(D_j(G))=0。其余良 ℓ 按 (U3) 的简单零逐个验值。K 的 q|ℓ 如遇 primitive Gbar，所遇的 ±U 对唯一，y_Ubar≠0，且 [p^j] 为形式单位，所以 v_ℓ(D_j(G))=v_q(B_(p^j)(G))>0；其共轭 q 同样成立。未遇时为零。于是扣除 (U6) 后
```
 θ_j(G)−r_j Σ_(ℓ fixed) b_(ℓ,G)log_p ℓ
   = (1/2) Σ_(q good primitive for G) v_q(B_(p^j)(G)) log_p Nq. (U7)
```
分裂 ℓ 有两个单项，惰性 ℓ 有 log_p ℓ=(1/2)log_p Nq。符号 −1 的对数零。原赋值未约去。

**正规化倍点式。** 对所用奇范数 a 取 ψ_a，除子 [a]^*[O]−N(a)[O]，在 t=−x/y 的首项为 a t^(1−N(a))；奇阶核的点和是 O，所以存在，首项定唯一。ψ₂ 同法为 −2y。除子与 O 首项给
```
 ψ_a([2]X) ψ₂(X)^N(a) = ψ₂([a]X) ψ_a(X)^4.
```
逐个核点包含排除且首项之比一，给 D_j=ψ_(p^j)ψ_(p^(j−1))/(ψ_(p^j/π)ψ_(p^j/β))。四式同时取商得
```
 D_j(2P)/D_j(P)^4 = ψ₂([p^j]P) ψ₂([p^(j−1)]P) /
    {ψ₂([p^j/π]P) ψ₂([p^j/β]P) ψ₂(P)^r_j}.                  (U8)
```
所有值非零；沿同一 K↪Q_p 嵌入求值。

**有限相位上的真首项。** 设 T 为 Pbar 的唯一素于 p 挠提升。因 Pbar∈E(F_p)，[π] 模 p 是 Frobenius，唯一性给 [π]T=T。R=P−T 在 pZ_p 形式盘，l=log_E(R)≠0，因 P 非挠且该盘对数单射。置 T_j=[p^j]T，形成有限循环，βT_(j−1)=T_j。排除 [6]P 约化 O 的有限大素后，所有 T_j 的约化均不是二挠或三挠，x、y 皆为 p 单位。对与 dx/(2y) 对偶的 D 有 Q=Dlog ψ₂=3x²/y，每个 Q(T_j) 是单位。有限组盘内
```
 log_p ψ₂(T_j+exp_E z)=log_p ψ₂(T_j)+Q(T_j)z+O_p(z²)
```
在足够小 z 的共同领域有效。四个 z 分别是 p^j l、p^(j−1)l、(p^j/π)l、(p^j/β)l；Teich 中心依次为 T_j、T_(j−1)、T_j、T_(j−1)。常数精确相消。r_j log_p ψ₂(P) 和四个二阶项的估价均 ≥2j−2−O_p(1)。故
```
 θ_j(2P)−4θ_j(P)
 = p^(j−1)(π−1) l (β Q(T_j)−Q(T_(j−1))) + O_p(p^(2j−2)).   (U9)
```
若每个周期相位括号均零，迭代周期 e 得 β^e Q(T_0)=Q(T_0)。这与 Q(T_0)≠0、N(β)=p 矛盾。选一个非零相位 j₀，沿 j≡j₀ mod e 的全部充分大 j，左侧估价恰 j+C_p，C_p=v_p((π−1)l(βQ(T_j₀)−Q(T_(j₀−1))))−1≥0。

若 P 和 2P 的所有良 primitive q 都有 v_p(Nq−1)>j+C_p，则因 (U1) 给 Nq≡1 mod p^j，每个 log_p Nq 也严格更深。由 (U6)、(U7)，θ_j(2P)−4θ_j(P) 对充分大 j 也更深，违反 (U9)。保留 (U7) 的每个原整数重数及 −4 这个 p 单位，还可选 q 满足 v_p(v_q(B_(p^j)(G)))+v_p(Nq−1)≤j+C_p，对 G=P 或 2P，因为若每个非零和项估价均更高便得到同一矛盾。若 q 来自 P 的本原部分，乘2在 O/(p^j) 为单位，同一 q 也是 2P 的本原素；而 [p^j]P 已落入 q 形式群，q∤2 时 [2] 在该群的一次系数为单位，故 v_q(B_(p^j)(2P))=v_q(B_(p^j)(P))。于是这个计重强化也保同一个 P★。在下述 C_p=0 的版本，所选 q 更满足 v_q(B_(p^j)(2H)) 为 p 单位。

在 k_q 将 P★bar 分成真 CRT 两轴 A∈E[π^j]、B∈E[β^j]，二者组成 Z/p^j 基。故 e_(p^j)(A,B) 确为本原 p^j 次单位根。当 j>C_p+1，k_q× 的 p 初级部分阶至多 p^(j+C_p)，该具体 Weil 值不属 (k_q×)^(p^(j−1))；固定素于 p 剩余次数的驯标扩域保持该事实。层 j=k+1 与 (U2) 同精度。该已证非剩余携 τ_πτ_β，而原 π、β 行各携其本身一角。

**可选的恰一层版本。** 若允许辅助 Mordell 点依 p、仍使它在一切 j 中固定，可将 C_p 减为零且用所有充分大 j。在上述 π≡1 mod4 的射线上，β≡1 mod4、p≡1 mod4。选真本原 T∈E[4](Q_p)，Q(T) 为单位。取整数 x_H 使 v_p(x_H−x_T)=1，令 H=(x_H,√(x_H³−89))，在 Q_p 选与 y_T 匹配的根。x 在这个非二挠点是整 étale 坐标，所以 v_p log_E(H−T)=1，H 非挠；x(2H) 也在 Q。对 H、2H 的 D_j 值仍全在 Q。到 K(H) 使用同一全计重式，1/2 改为 1/[K(H):Q]，每个 q 的剩余/分歧次数均按标准理想范数计入。固定 p、H 后，另有的有限坏处即使该 p 整除 H 的好模型剩余阶，只须取 j 高过该固定剩余阶的 p 指数，则 (U6) 同证。T_j 全等于 T，(β−1)Q(T) 是单位。故所有大 j 均有 Ann(2Hbar)=(p^j)、v_p(Nq−1)=j。此说明强调 H 依 p，而 (U5) 的 2P 对所有 p 均固定。

**一阶配对的准确类型。** 对 k=j−1，取 [p^k]A′=A、[p^k]B′=B；e_(p^(j+k))(A′,B′) 是所测 Weil 值的 p^k 根。σ 位于剩余域 Galois 群时，(σ−1)A′,(σ−1)B′ 在 E[p^k]，它们二者在层 p^(j+k) 的互配为一（k≤j）。故在 H¹(k_q,µ_(p^k)) 准确有
```
 δ_Gm e_(p^j)(A,B)
  =e_(p^k)(eπ κ(P★), [p^(j−k)]B)
   +e_(p^k)([p^(j−k)]A, eβ κ(P★)).
```
κ(P★) 为该固定 Mordell 点真实全球 Kummer 的良 q 限制。两个加数各是一次 Kummer 类与零次点相配；有限域上两个一次类的普通 cup 落在零的 H²。要从原 Robert 源迫此特定非剩余成为幂，另需同源的双槽或有极边界计算。

原完整O-ann及分母理想的输入是§18逐项核过的 M. Streng, Divisibility sequences for elliptic curves with complex multiplication, Algebra & Number Theory 2(2) (2008), 183–208, https://msp.org/ant/2008/2-2/ant-v2-n2-p04-p.pdf ，特别§3和末节理想本原除子。此处新定量不由该存在定理猜得，而由(U6)–(U9)连同所有原重数推出。

## 20. 两条全域单轴三阶类与全部原驯标逐点控制

取固定秩至少二的正支 E=E₈₉，f=2·89δ，K=Q(ω)，O=Z[ω]，ε 为 R1078 §2 原 CM 有限字符，ε(u)=u。普通目标 p=πβ 仍沿该节射线，p>1069，c₀=1069。使用原 π、β 两个通常 Selmer 直因子，真物理 E，或以同一 θ₊ 完整运输后再回 E。以下假设此 p 上通常全 Sha(E/Q)[p∞] 无限。中间的全域单轴整除也适用于 §2 的负支；最后的单轨结论使用正支的具体 f。

**全域系数专化与有限层。** 置 𝕎₂=Λ₂^#⊗Tπ⁻¹(1)，I=(Tπ,Tβ)。§2.1 已由行列式及残余 −1 无不变元证原 Z 在 H¹(K,𝕎₂/I^(s−1)) 中整零。取 S 含 p、坏约化位及平滑分歧位。JLK 原 j_* 类和原射线椭圆单位在 G_{K,S} 上定义；系数也由此商作用。即使 §2.1 末句以 H¹(K,−) 记零，对连续紧系数或其截断，inflation H¹(G_{K,S},−)→H¹(G_K,−) 仍单射：若膨胀的连续 cocycle 是某个系数元素的 coboundary，对商的任一元素任选原像即得同一 coboundary。故原整零已在同一个 G_{K,S} 内。s≥4，透过整系数选择 Tβ→0 和 Λ₂/I³→Λπ/Tπ³ 的自然正方形，真正单轴 Zπ 的全截断像为零。确切短列
```
 0→𝕎π --Tπ³→𝕎π→𝕎π/Tπ³→0
```
在拓扑 Z_p 模上有连续截面，故 G_{K,S} 的连续上同调长正合列给 Zπ=Tπ³Yπ，Yπ∈H¹(G_{K,S},𝕎π)。这里从同一原整类的系数像已零出发，不由各有限模的零猜逆极限原像。所得为全域三阶；原 ordinary 当地加强为四阶，未将后者搬到全域。

固定 j≥3，c=1+p，取 Γπ 生成元 γ 使其原 π-Tate 标为 c。沿
```
 B_j=(Z/p^j)[Γπ/(γ^(p^(j−1)))]
```
并限制到 Fπ,j=M(E[π^j])，M=K(E[f])。抽 B_j 单位群元系数时原逆 Tπ 已在 mod p^j 由固定 Tate 基平凡化，Yπ 给 yπ,j∈H¹(Fπ,j,µ_(p^j))。仅需这一有限类，在各良 q∤pf 处非分歧，故可由当地单位及其剩余值表示。无需假定任意有限 Kummer 类本来就有一个全域普通单位代表。真实 Shapiro 坐标的 m 次分量带 c^(−m)[γ]^(−m)σγ^m；作 σγ 在原输入上的作用，对和乘 c[γ]。故 Tπ 作用于抽出的 Kummer 坐标为 Dπ−1，其中 Dπ=c⁻¹σγ。

原 β 变量的专化是真的 norm：先在双塔实际限制上写原 f 两标记的 ψ_(T,m₀)，m₀=1068，div=m₀([T]−[O])，O 首项一。对固定 π 点 A，完整 β^j primitive 纤维是全 β^j 减全 β^(j−1)，由原 [β]_*Vε=Vε、ε(β)=1，它给 Vε([β^j]A)−Vε([β^(j−1)]A)。按真 π 标重排及逆 Tate，素 β 的算子为 1−β⁻¹[gβ]⁻¹，a_p≠1 mod p 使其增广为单位。固定原 c₀²−c₀[g_c₀]、ε(p)^j/6 以及驯归一同为整单位。它们都是一次作用在整个原源的群环元。若先在双塔检查，再降到 Fπ,j，核 H¹(Gβ,µ_(p^j))=0：原 CRT 有中央元素 π 标1、β标−1、f标1，作用后者为−1，p 为奇。没有除 β 塔的野次数。以此把原 Λ 单位的逆吸收到 yπ,j，保持 S 外非分歧，因其在 B_j 中为 Galois 作用的有限整组合。对任何实际 π^j 生成点 A，遂有
```
 Xπ(A):=Σ_(t∈Δ) t⁻¹ Vε([t]A) = (Dπ−1)³ yπ,j  mod p^j.       (V1)
```
Δ=µ_(p−1)，不带 1/(p−1) 的和仅差 p 单位。更换 A 用相应原 Galois 共轭同步运输 yπ,j。β^j 轴 B 用另一原全域直因子，Xβ(B) 用共轭有限字符及 β 嵌入，同证。两个实际源的无穷塔都仍包含原 p 的两位后才作这一步专化。

**同一辅助剩余域的真实短和。** 记 h_f=7920。在 f 的 CRT 中，µ₆→(O/2)××(O/δ)× 为同构，所以
```
 (O/f)×/µ₆ ≅ (O/89)× ≅ F_(89²)×,     |ker ε|=h_f.
```
ε 在 µ₆ 是恒等，故 ker ε 与该商同构，循环。物理 E 的主理想 Hecke 标 r/ε(r) 给原 Galois 在 E[f] 的作用，像为整个 ker ε：任取 ker ε 的一个类，可取与导子互素的主理想生成元落在此类。固定 g∈ker ε 为生成元。这里直接在 E 上规范 ψ_(T,m₀)，σψ_T=ψ_(σT)，不引入额外的模型相位。

给 k=j−1，d=ceil(k/3)，m=p^(d−1)。选良度一素理想 q=(r)，使 r mod f=g，且其两个 p 进分量均 ≡c^(m/h_f) mod p^j；这里 h_f 是 p 单位，取主单位中的精确 1/h_f 次幂。CRT 与射线类素理想定理给无穷 q。真实 ε(r)=1，故两 Frobenius 分量就是该 (r) 的两个物理标。q 在 M 的剩余度恰 h_f。Frob_q^h_f 在 π、β 轴均以 γ^m 作用；在各单轴层及其共同分点域中，选同一个上方素，整体的剩余域均为
```
 k*=F_((Nq)^(h_f p^(j−d))),       v_p(|k*×|)=j.              (V2)
```
事实上两分量模 p^j 的野阶各恰 p^(j−d)，在合成取阶的最小公倍数；Nq 两分量之积在 1 附近的深度为 d，因为 2/h_f 是单位。

置 S_m(D)=1+D+⋯+D^(m−1)。真正短和满足
```
 S_m(Dπ)^3 Xπ=(Dπ^m−1)^3 yπ,j,    S_m(Dβ)^3 Xβ=(Dβ^m−1)^3 yβ,j.
```
在 (V2) 的未分歧单位剩余上，D^m=c^(−m)σγ^m 就是乘 c^(−m)(Nq)^h_f≡c^m mod p^j。故两源上式均为 p^k 次幂，因 3d≥k。这是对同一 q 的实际 Frobenius 转置，未以单一 wild 平均代替两原单位。

**两轴的原野除子与已知实际 Weil 值。** 在 π 轴取整除子 Wπ，每个 r₁,r₂,r₃∈[0,m)、t∈Δ 的项是
```
 t⁻¹c^(−r₁−r₂−r₃) [t c^(r₁+r₂+r₃) A]     (coefficients mod p^j). (V3)
```
以 t 与 −t 配置相反整数提升使度精确为零。Wβ 同法以 B、β 嵌入。其 Abel–Jacobi 像严格为 Sπ=(p−1)m³A 和 Sβ=(p−1)m³B，因每个标的坐标与逆 Tate 系数在模 p^j 精确相消，且所有支撑点本来就在 E[p^j] 中，故这已是实际点相等。更换任一系数的整提升只改变 H(W) 一个 p^j 次幂，只要 H 在其支撑正规非零。两点的阶均为 p^e，e=j−3(d−1)∈{2,3,4}。它们构成 E[p^e] 的两轴基，e_(p^e)(Sπ,Sβ) 原始。在 (V2) 这不是 p^(j−1) 次幂。可取野 Miller 函数 Fπ、Fβ 的除子为 p^eWπ、p^eWβ；支撑分属两个不交的 primitive 轴，Weil 函数公式给 Fπ(Wβ)/Fβ(Wπ) 是该值或逆（依配对取向），常数因各度零消。同时 (V1)–(V3) 只直接给 Vε(Wπ)、Vbare(Wβ) 为 p^k 次幂。

**全部原 f 标逐点。** Frob_q 的 p^(j−d) 次幂在 E[p^j] 及 µ_(p^j) 上恒等，在 f 标上是 g^p^(j−d)，仍生成 ker ε。于是每个 ψ_(T,m₀)(Wπ) 在同一 ker ε 轨上有相同的模 p^j 乘法类，β 亦然。对 u∈µ₆，用规范 Miller 除子及 W 度零，
```
 ψ_(uT,m₀)(Wπ)=ψ_(T,m₀)([u]⁻¹_*Wπ)=u_π⁻¹ ψ_(T,m₀)(Wπ) mod p^j.
```
几何标采取乘法张量的加法记号；[u]⁻¹ 推前 Wπ 是 u_π⁻¹Wπ mod p^j。于是与 ε(u)=u_π 正好相消，β 轴及 barε 同理。六个自由标识补全每一个 primitive f 标。选原始生成标 T₁，则实际 m₀ Vε(Wπ)=Σ_T ε(T)ψ_T(Wπ) 等于 φ(f)ψ_(T₁,m₀)(Wπ)，φ(f)=6h_f=47520 是 p 单位。由此对每个 primitive T 都能分别读出两轴实际 p^k 次幂。

若 S∈E[f] 的湮灭理想为真因子 b|f，ε 的本原导子恰 f，故有 l≡1 mod b 而 u=ε(l)≠1。u/l∈ker ε 将 S 送到 uS，Frob 不变性和上述 µ₆ 协变于是使 (1−u_axis⁻¹)ψ_S(W)=0；该标量为 p 单位。S=O 取 ψ_O=1。故在 (V2) 中同有
```
  ψ_(T,m₀)(Wπ), ψ_(T,m₀)(Wβ) ∈(k*×)^(p^k)    对全部 T∈E[f]。   (V4)
```
这里 imprimitive 项已由协变逐点核。任一除子支撑于 E[f] 的真有理函数 H（取分点域定义）亦满足 H(Wπ)、H(Wβ) 为 p^k 次幂，因 m₀H(W)=Σ_T ord_T(H) ψ_T(W)，两边几何常数由 degree W=0 消。完整 E[f] 的固定极所给的环面坐标因而受原输入控制。由全部 E[f] 点为其固定 prime-to-p 阶挠点，相关广义 Jacobian 的 p 初级椭圆因子仍可保留 (V3) 的非零 AJ。要迫真正野 Miller 商也成为 p^k 次幂，必须再比较 Fπ(Wβ)、Fβ(Wπ) 的实际野支撑，或找到一个 (V4) 中的固定函数在无穷 p 违反真实全域条件。

全整系数BU输入的原证明另见 [R1067 §105 的BU2](R1067-original-global-derived-classes-and-exact-tate-readers.md)；本节用 [本R1078 §2.1](R1078-e89-sign-pair-full-sources-and-four-division-readers.md)对当前物理E89的同一usual全Selmer和原类版本。非主I³没有被改写成I³H¹；先专化到一个变量后才作主理想除法。

## 21. 固定单本原分点的全部精度与真实Kummer反向

沿 R1078 §20 正支 E₈₉、f=2·89δ、m₀=1068。取 T₁ 为一个本原 f 标，g 生成 ker ε，其阶 h=7920。将两个通常 Selmer 的原全域结论按 (V1) 专化到 π；本节使用正支的原 π 源。仍假设该固定曲线在所论 p 上通常全 Sha 的 p 初级群无限。取 c=1+p。

### 21.1. 固定目标函数与新辅助射线 所用目标 p 仍在 §2 的普通射线；再取 p≡1 mod 32·27，p 不等于 1 mod 5,11。此保无穷素：在原有 π≡1 mod4、π≡−1/2 mod 89δ 的原射线上令 π≡1 mod32·27（−1/2≡1 modδ），在独立的 5、11 剩余位置取非一范数的单位。CRT 与 K 的射线类素理想定理给无穷度一 π。于是 e₀=gcd(p−1,h)=144，μ₆⊂(F_p×)^h。一次选下列与 p,j,q 无关的函数，O 首项沿用同一物理局部参数：
```
     H(X)= ∏_(0≤i<144) ψ_([g^i]T₁,m₀)(X),        H_odd(X)=H(X)/H(−X).
```
H 在 O 的极阶为 144m₀；H_odd 在 O 正规且值一。两者定义在固定 f 分点域 M。H_odd 非恒：其零、极分别为 [g^i]T₁ 与 −[g^i]T₁，i<144；两组不交，因为 −1 不在 ker ε，且同组标互异。

对每个 j≥4，d=ceil(j/3)，L=lcm(h,p−1)，t∈Z_p× 为一个本原 Teich 生成元。原辅助 q=(r) 的物理 CM 标签指定为
```
   r≡g mod f,   rπ ≡t·c^(1/L) mod p^j,
                  rβ ≡c^(p^(d−1)/L) mod p^j.                     (W1)
```
L 是 p 单位，主单位中两有理幂唯一。g∈ker ε 故两项确为该 q 的物理 Tate 标签。每次有无穷度一 q 可取。既有 S 例外全删。若 F_j=M(E[π^j],E[β^j])，其上同一良素的剩余域为
```
 k_j=F_((Nq)^(L p^(j−1))),            v_p(|k_j×|)=j.
```
因 f 标阶 h、π 标阶 (p−1)p^(j−1)、β 标阶 p^(j−d)。Nq 在 L 次幂后主单位同余 c^(1+p^(d−1)) mod p^j，估价 v_p((Nq)^L−1)=1。单 π 与 f 分点合成 M(E[π^j]) 已给这个 k_j。以下每个乘法值的同余均在同一个 k_j×/(k_j×)^(p^j) 内，选定的两个 p 进系数嵌入不交换。

### 21.2. 单点保住原全精度 固定任一 π^j 本原 A。在 M(E[π^j])，Frob_q^L 恰以 γ (标签 c) 作用于 A、在 f 上恒等。因 (V1) 的 y_j 在 q 外非分歧，Dπ=c⁻¹σγ 在其当地剩余 Kummer 类上是标量 c⁻¹(Nq)^L。因此 (Dπ−1)^3 作用可 p^(3d) 除；原真全域三阶整除直接给
```
   Σ_(u∈Δ)u⁻¹ Vε([u]A)=0       in k_j×/(k_j×)^(p^j).
```
无需另取短平移和。若仅有一次 T 整除，按同一计算仅获 p^d。这里 d<j。

Frob_q 的 p^(j−1) 次幂在 π 标签只留下 t 的 p^(j−1) 次幂，在 μ_(p^j) 留下同一 Teich；它的 f 作用位于 ker ε，故固定完整物理 Vε。由于 t 的该幂仍生成 Δ，这给实际各 u 的 Vε([u]A)=u Vε(A)。于是 (p−1)Vε(A)=0，已经是单个原始分点的 p^j 次幂。

### 21.3. 固定有限支撑的准确合并 Frob_q^((p−1)p^(j−1)) 在 A、μ_(p^j) 上恒等；其在 ker ε 生成子群 ⟨g^144⟩。因此 ψ_(T,m₀)(A) 模 p^j 在各该陪集逐个相等。另一方面，因 μ₆⊂⟨t^h⟩，对任意 v∈μ₆ 有一真 Frobenius 幂使它在 f 上恒等、在 A 与 μ_(p^j) 上同时为 v（取 hp^(j−1) 的适当倍）。从而
```
   ψ_(vT,m₀)(A)=ψ_(T,m₀)([v⁻¹]A)=v⁻¹ ψ_(T,m₀)(A).
```
第一式用 div=m₀([T]−[O]) 和 O 首项，可能的 v^m₀=1；第二式为上述真正 Frobenius，在乘法张量的加法记号中。每个完整 primitive f 标唯一为 v[g^i]T₁，ε(v[g^i])=v（取 ε(T₁)=1，即以 T₁为CRT单位标）。故准确有
```
 m₀Vε(A)=6(h/144) H(A),     H(A)∈(k_j×)^(p^j).                  (W3)
```
若 V 以 V(O)=1 归一，上式野 eval 中应核常数：每个 ψ 的 Laurent 首项一且 Σε(T)=0，故原乘法张量 V 的 O 正规值确为一；没有另添常数。由于 v=−1 的同一 Frobenius 幂，H(−A)=−H(A) 在该剩余乘法商中。因此 H_odd(A)=2H(A)，(W3) 等价于 H_odd(A) 为 p^j 次幂。

这一单点函数、其全部真正标记和同一 q 的特定 Frobenius 均已固定；H_odd(A) 的一次真非剩余便否定该 p 的 bad 假设。H(A) 在 π 处因 A 为本原形式分点而有估价 −144m₀（取 A 的参数为当地均匀化元），所以其全球 Kummer 类不是 p 次幂。该估价位于与 (W1) 不同的局部域；同一 (W1) 的真取逆已经在 H_odd 中消去此极。若借助 Chebotarev 安排 H_odd(A) 的非剩余，仍须在 (W1) 的同一纤维上付真正的 Kummer 扭范数或 Frobenius 提升项。若在该 q 另取原 β 源，π-Teich t 非平凡，β 轴纯点及固定 f 域的剩余群通常没有同一 p 分量；上面仅比较确实存活的 π 原槽。

### 21.4. 同一Frobenius的有限Kummer充要判据

承接 E₈₉ 正支全域单轴原类的 (V1)。E 是物理曲线；M=K(E[f])，h=7920，G_f=ker ε=<s>。p 为该原射线的大普通素，Δπ=<ζ>，b=gcd(h,p−1)=144，ℓ=lcm(h,p−1)，(p−1)/b 可被6整除。j≥3，m=p^j，c=1+p，d=ceil(j/3)。L₀=M(E[π^j])，A_j 为真π^j生成点。CRT 给上面驯标记、π轴及另一β轴的独立物理乘标；额外物理归一固定域若使用，须先按原文回到 E 上的 M，不凭任意扩域后的野次数下降。令 B=ψ_(T,1068)(A_j)，T 原本原 f 标，ψ 的 O 首项一；a=∏_(i=0)^(b−1) s^i B（这里 s 在 A_j 上恒等）。各因子在 A_j 正规且非零。a 为真正数域元素。

**指定辅助素与实际深度。** 在 M 的乘标选 s，在 π^j 分量选 ζ c^(1/ℓ)，在 β^j 分量选 t∈1+p^d Z_p；允许 t=1。真正 q-Frob 由该 CRT 指定。σ 为在 L₀ 上的作用，σ=σ₀ σ_w，σ₀=(s,ζ)，σ_w=γ^(1/ℓ)，其中 γ 的 π 乘标为 c。n=ord σ=ℓp^(j−1)。L=L₀(μ_m) 等于加入另一物理 β^j 轴，因为 Weil 配对与固定 π 基给另一轴作用。g 为指定作用在 L 的元素，χ(g)=ζ c^(1/ℓ)t，ord g=n。以下取 d≥2；d=1 时额外要求 c^(1/ℓ)t 的主单位首位非零（从而 r 的 p 次模阶为满），例如在该精度选择 t∈1+p² 即可，对 j=3 时也可选深一但不抵消的 t。任取整数 r>1 满足 r≡χ(g) mod m，则 v_p(r^n−1)=j。确实 r 的 Teich 阶 p−1，主单位部分在 p² 中非平凡，v_p(n)=j−1；LTE 给结论。换任一模 m 的提升不改 mod p² 主单位。k=F_((Nq)^n)，v_p(|k×|)=j，µ_m 包含其中。

原真全域 Tπ³ 在 (V1) 的单位剩余中以 D=c⁻¹σ_γ 作用。q^ℓ 在 π 轴为 γ，固定 f 标，故 D 在此处的有限一轴剩余作用是 t^ℓ；当 j≤3d，(t^ℓ−1)^3≡0 modm。原固定平滑和 β Euler 的整单位已经在 (V1) 支付。这一步给每个这样的 q 上原 eτπ V(A_j) 是 m 次幂。下面的素于 p 有限群等式给相同 q 上 a 本身是 m 次幂。无须把 β 的强辅助同余误当目标 p 的条件。

**完整 Kummer 反向。** 对该 σ、g、r，有等价
1. 每个实现 g 的良 q、在以上实际 k 的相容嵌入中，a 都是 m 次幂。
2. N_r(a)=∏_(k=0)^(n−1)(σ^k a)^(r^(n−1−k)) 在 L₀ 是 m 次幂。
3. a 在 L₀×⊗Z_p 中属于 (r−σ)(L₀×⊗Z_p)。

证明。让 L' 加入 a 的全部 Gal(L/K) 共轭的 m 次根，得到 K 上有限 Galois Kummer 闭包。取 g 的一提升 B₀ 及 α^m=a，可除去固定坏素。Chebotarev 用在 L'/K：对每个提升选一个度一良素的上方素使其实际 Frobenius 正是此提升（共轭类中换上方素）；这给原指定 CRT 类。若需要再固定独立 prime-to-p ray 数据，须把它一开始计入 L₀ 并核以下 β 惯性，此处使用原 f,p^j 射线。k 上 m 次幂充要于提升的 n 次幂固定 α。因此在 (1) 下每个 τ∈Gal(L'/L) 均有 (τB₀)^nα=B₀^nα=α。乘积 (τB₀)^nB₀^(−n) 的共轭展开，Kummer 配对与 ζ↦ζ^r 给其在 α 的因子为
   ∏_(i=0)^(n−1)〈τ,g^(−i)a〉^(r^i)=〈τ,N_r(a)〉^r 。
最后等式用 g^n=1 及 r^n≡1 modm（k=0 的系数也一致）。r 为 p 单位，Kummer 配对在全部共轭所张成的有限模上完美，故 N_r(a)∈(L×)^m。β 处 L₀ 未分歧：M 只在原 f 坏位分歧，另一 π 轴来自普通好约化的 étale 分点；μ_p 在该位非平凡全分歧，故 L₀∩μ_m={1}。L/L₀ 阿贝尔，且真实 β 惯性内有对 μ_m 作用 −1 的元素。于是 H¹(Gal(L/L₀),μ_m)=0，由中央 −1 和2为单位（亦可直接对一个 cocycle 作 coboundary）。Kummer restriction 单射，得某 b₀∈L₀, b₀^m=N_r(a)。直接望远镜给 σN_r(a)/N_r(a)^r=a^(1−r^n)；从而
   (σb₀/b₀^r) a^((r^n−1)/m) ∈ μ_m∩L₀={1}。
此式也准确支付所有提升共有的 n 次幂常数：在 L' 中取 b̃=∏_(k<n)(B₀^kα)^(r^(n−1−k))，有 b̃/b₀∈μ_m，所以 B₀b̃/b̃^r=σb₀/b₀^r；望远镜给上式的左端正是 B₀^nα/α。由于 (r^n−1)/m 是 p 单位，得到 (3)；如果 a 是 S-unit，取任意 Galois 稳定的相应 S，则 b₀^m=N_r(a) 逐赋值给 b₀ 本身 S-unit，整差也在 S-unit⊗Z_p 中。如有 (3)，写 a=(r−σ)y。给定实际上方 Q，σ 固定 Q，故 0=v_Q(a)=(r−1)v_Q(y) 迫 y 在该处是单位张量；赋值正合列张量 Z_p 仍正合。任意这样的上方 Q 在 k 中将 σ 实现为 (Nq) 次乘方，Nq≡r modm，故 (1)。同样也可由 (2) 直接用提升式回到 (1)。不需要抽象 Kummer 扩张分裂。

**它看到的原角。** 令 e 是阶 ℓ 元素 σ₀ 上特征 ζ 的幂等元。乘法张量用加法记号。由 (l,i)↦(l+i modh,l mod(p−1)) 的双射，
   e a=(1/ℓ)Σ_(l<ℓ,i<b)ζ^(−l)(s^(l+i),ζ^l) B
      =b e^(G_f)_1 e^(Δπ)_τ B 。
其余每个 σ₀ 驯块上 r−σ 为单位，因约化后的两特征相异而野部分幂零。非分裂系数环可先经 prime-to-p 未分歧扩张分解再忠实下降。物理 [u]，u∈μ₆，同时将 T,A 换为 uT,uA；ψ_(uT)(uP) 与 ψ_T(P) 仅差 O 首项带来的 u 的 1068 次幂，因 6|1068 而为1。故上式正是原 ε 全本原标签和的 π-轴 eτ 槽，差一个明确的 p 单位归一：若采用 m₀V_ε=Σ_t ε(t)ψ_(T_t,m₀)、ε(T)=1，则 e_τ V_ε=(6h/m₀)e^(G_f)_1e^(Δπ)_τ B（O 正则规范及除去常数按前稿）。在剩余 k，Frob 的纯驯幂实现 σ₀ 并在 μ_m 以 ζ 作用，所以 a 和 e a 的 m 次幂类相等。纯驯幂可取 n 的 CRT 幂：对 h 及 p−1 为1、对 p^(j−1)为0，β 主单位同时消。在 (p−1)/b 含2时还有一个纯驯幂固定 f、作用 A↦−A、µ_m 取逆，所以 a(A)a(−A) 的剩余 m 次幂类是零；固定母函数在 O 的 144·1068 极完全位于这个自动部分。

在 e 块的模 m 群环中，r−σ 与 t^ℓ−c⁻¹γ 只差 p 单位群环因子：取 σ_w 的 ℓ 次幂，几何和增广为 ℓ mod p。故 V1 给对所有所选 t 同时的整差，因为在此商中 (c⁻¹γ−1)^3=(t^ℓ−1)^3≡0 modm。另外 m 在 (r−σ) 的像中，是因为 r^n−1=m·(p单位) 且 σ^n=1。这解释有限精度可等价写成 (3) 的精确 Z_p 格。上述 Chebotarev 判据给单点违反原坏条件的完整有限证书。它本身没有证明某个研究 p 存在此种违反，亦没有从多 r 的交得到超出原三阶的约束。

## 22. 超奇异辅助素上的单个野 Miller 值与两个固定 Mordell 点

**已证明。** 本节仍用 §2 的同一固定 $E=E_{89}$、普通目标 $p=\pi\beta$ 及两条物理源。超奇异的是辅助有理素数 $\ell$，不是目标 $p$。记 $K=\mathbb Q(\omega)$、$\delta=1+2\omega$、$\mathcal O=\mathbb Z[\omega]$。所有乘法 Kummer 类沿 §20 用加法记号，实际函数评价仍是通常乘法。

### 22.1. 两个固定点的全部 Tate–Kummer 像

由
$$
 \iota:E_{-89}\longrightarrow E,\qquad (x,y)\longmapsto(-x,-iy)
$$
固定
$$
 P=(-2,9),\qquad Q=\iota(5,6)=(-5,-6i).
$$
§1 已证明所取两点非挠。置
$$
 M'=K(i,E[f_-],\mu_{1068}),\qquad
 f_-=4\cdot89\delta,\quad f_+=2\cdot89\delta .
$$
这是固定的、在 $\mathbb Q$ 上 Galois 且在 $K$ 上阿贝尔的域。它的分歧支撑固定。作用 $i\mapsto-i$ 固定 $P$、把 $Q$ 送到 $-Q$；对任何 $\mathcal O$ 线性关系取和与差，得 $P,Q$ 在 $\mathcal O$ 上独立。

在 $E(M')/\mathrm{tors}$ 内，$\mathcal OP+\mathcal OQ$ 在它的 $K$ 线性张成中的饱和指数有限。除去其素因子、固定挠群的素因子及固定坏素。以下对这些有限例外之外的目标 $p$ 工作，不假定 $E(M')$ 由 $P,Q$ 生成。

物理 CM Artin 标签为 $a/\varepsilon(a)$。在定义 $M'$ 的一个固定射线模上令 $a\equiv1$，并用 CRT 在两个 $p$ 位独立指定任意单位。射线类素理想定理遂给
$$
 \operatorname{Gal}(M'(E[p^\infty])/M')=(\mathbb Z_p^\times)^2.       \tag{X1}
$$
给两点都添入相容的全部 $p$ 幂除点。其在 $M'(E[p^\infty])$ 上的 Galois 群，经两个 Kummer 坐标，成为 $T_p(E)^2$ 的闭 $\mathbb Z_p$ 子模。该子模模 $p$ 若非满，(X1) 的两个独立 Tate 标将其分解成 $\pi,\beta$ 两轴；至少一轴存在非零 $(a,b)\in\mathbb F_p^2$ 杀掉像。于是 $aP+bQ$ 的该轴 Kummer 类在 $M'(E[p^\infty])$ 上为零。inflation–restriction 的核
$$
 H^1((\mathbb Z_p^\times)^2,E[\pi])
 \quad\hbox{或}\quad
 H^1((\mathbb Z_p^\times)^2,E[\beta])
$$
由中央 $(-1,-1)$ 的 Sah 恒等式消失：该元素作用为 $-1$，而 $2$ 可逆。原 $\pi$ 或 $\beta$ 除法类已经在 $M'$ 上为零，与上述饱和性矛盾。这里全 $p$-Kummer 投到一轴与该轴除法只差另一轴标签的单位。最后闭子模的 Nakayama 引理给
$$
 \operatorname{Gal}\bigl(M'(E[p^\infty],p^{-\infty}P,p^{-\infty}Q)/
                         M'(E[p^\infty])\bigr)=T_p(E)^2.          \tag{X2}
$$
故不改 $M'$ 和全部 Tate 标签时，可以独立指定两个有限 Kummer 坐标。

### 22.2. 同一个辅助素的两固定点剩余值

取
$$
 j\ge13,\quad k=j-1,\quad d=\lceil k/3\rceil,\quad
 m=p^{d-1},\quad h=p^{j-d},\quad e=j-3(d-1)\in\{2,3,4\}.
$$
于是 $d\ge e$，$h$ 为奇数。记 $c=1+p$。先取
$g=\sigma\iota_c\in G_{\mathbb Q}$，其中 $\iota_c$ 是复共轭，
$\sigma$ 固定 $M'$，其两个 Tate 标签为 $(1,c^m)$。
在 $E[p^j]$ 上 $g^2=[c^m]$，在 $E[p^d]$ 上 $g^2=1$，且 $g$ 交换两轴。同时 $gP=P,\ gQ=-Q$。

取 $[p^d]P'=P,[p^d]Q'=Q$。由 (X2)，可任意独立指定
$$
 v=gP'-P',\qquad w=gQ'+Q'\qquad\text{于 }E[p^d].
$$
准确地，
$$
 (g^2-1)P'=(1+g)v,\qquad (g^2-1)Q'=(g-1)w.                  \tag{X3}
$$
因为 $p$ 为奇数，右边分别遍历交换两轴的对合 $g$ 的正、负自由直线。又 $\delta g=-g\delta$，且 $\delta$ 为 $p$ 单位。选正直线的一个生成元 $T_+$，使 (X3) 两值分别为 $-T_+$、$-\delta T_+$。

这些条件只涉及固定的一个有限 Galois 层。Chebotarev 给无穷有理素 $\ell$，并选其上方素使实际 Frobenius 为所定元素。删去固定坏素及本次层的有限分歧素。因为 $g$ 在 $\mu_{1068}$ 上为复共轭，且 $\det g=-c^m\bmod p^j$，有
$$
 \ell\equiv-1\pmod{1068},\qquad
 -\ell\equiv c^m\pmod{p^j},\qquad v_p(\ell+1)=d.             \tag{X4}
$$
特别 $\ell\equiv2\pmod3$。立方映射在 $\mathbb F_\ell$ 上为置换，故 $E_{\pm89}$ 在 $\ell$ 都有迹零。以 $F$ 记 $E$ 的实际 $\ell$-Frobenius，则 $F^2=[-\ell]$。在良约化的 $p^d$ 挠群与两预像上用 (X3)，得到
$$
 [(\ell+1)/p^d]\bar P=T_+,\qquad
 [(\ell+1)/p^d]\bar Q=\delta T_+ .                            \tag{X5}
$$
这里负号由 $F^2-1=[-(\ell+1)]$ 付清，未把减法 Frobenius 换成其逆。

### 22.3. 真实剩余域和它的 Kummer 坐标

置 $k^*=\mathbb F_{\ell^{2h}}$。LTE 与 $h=p^{j-d}$ 给
$$
 v_p(\ell^h+1)=v_p(|k^{*\times}|)=j .
$$
由于 $h$ 为奇数，
$$
 F^{2h}=[-\ell^h],\qquad E(k^*)=E[\ell^h+1].
$$
$C=F^h$ 是 $k^*/\mathbb F_{\ell^h}$ 的对合，在 $\mu_{p^j}$ 上取逆，在 $E[p^j]$ 上交换两轴。在 $E[p^d]$ 上它与 $F$ 相同。

对于任意 $U\in E(k^*)$，取一个 $[p^j]U'=U$。其 $p^j$-Kummer cocycle 在算术 Frobenius $F^{2h}$ 上的值严格为
$$
 (F^{2h}-1)U'=-[(\ell^h+1)/p^j]U .                          \tag{X6}
$$
右边的额外整数因子是 $p$ 单位。这是有限域 Kummer 的实际坐标，不是一个未定非零比例。

### 22.4. 与两个固定点相连的原三短和除子

选 $\pi^j$ 生成点 $A$，使
$$
 S_\pi=[(p-1)m^3]A=e_\pi[p^{d-e}]T_+.
$$
可解，因为左边系数的 $p$ 估价恰为 $j-e$。取 $B=CA$。沿 §20(V3) 的三短和与完整 Teich 权，以 $t,-t$ 的相反整数提升取 degree-zero 除子 $W_\pi$，再令 $W_\beta=CW_\pi$。这与另一轴使用相同整数提升的原除子完全一致；其两个支撑是互不相交的本原轴，均不含 $O$。

其 Abel–Jacobi 像 $S_\pi,S_\beta=CS_\pi$ 都恰有阶 $p^e$，且
$$
 \begin{split}
 S_\pi+S_\beta&=[(\ell+1)/p^e]\bar P,\\
 \delta_\pi(S_\pi-S_\beta)&=[(\ell+1)/p^e]\bar Q .
 \end{split}                                                \tag{X7}
$$
这里 $\delta_\pi$ 是 $\delta$ 的 $\pi$ 标签，另一标签为 $-\delta_\pi$。因 $\ell\equiv3\pmod4$、$h$ 为奇数，第一点在 $E(\mathbb F_{\ell^h})$，第二点在 $\iota(E_{-89}(\mathbb F_{\ell^h}))$。两个物理曲线号及 $i$ 的 Frobenius 负号均保留。

### 22.5. 一个有序 Miller 值本身的野非幂

在 $k^*$ 取
$$
 \operatorname{div}F_\pi=p^eW_\pi,\qquad F_\pi(O)=1 .
$$
Abel–Jacobi 给存在性；由于 $O$ 不在支撑上，规范使该函数在 $k^*$ 上下降。令 $F_\beta=CF_\pi$，则它有完全相同的规范且
$\operatorname{div}F_\beta=p^eW_\beta$。

置 $z=F_\pi(W_\beta)$。固定 Weil 配对取向，使
$$
 \frac{F_\pi(W_\beta)}{F_\beta(W_\pi)}
   =\frac z{Cz}
   =z^{\,1-\ell^h}
   =e_{p^e}(S_\pi,S_\beta)=:\zeta .                           \tag{X8}
$$
另一常用取向同时把右边取逆，不改以下结论。两个轴点构成 $E[p^e]$ 的基，故 $\zeta$ 本原。在 $k^{*\times}$ 的 $p$ 初级循环子群内，$C$ 是取逆，故 (X8) 精确给
$$
 z_{(p)}=\zeta^{1/2},\qquad \operatorname{ord}z_{(p)}=p^e.    \tag{X9}
$$
$1/2$ 是 $\mathbb Z/p^j$ 中的逆元。特别 $z$ 不是 $p^{j-1}$ 次幂；不是只知道两个 Miller 值的商不为幂。

同一固定点的真实 Weil 值为
$$
 e_{p^e}\bigl([(\ell+1)/p^e]\bar P,[(\ell+1)/p^e]\bar Q\bigr)
       =e_{p^e}(S_\pi,S_\beta)^{-2\delta_\pi}.                \tag{X10}
$$
这是对 (X7) 用交替双线性直接得到的行列式，指数为单位，故仍本原。

最后说明原 Sha 输入已经给了什么。若两固定曲线在这个 $p$ 同时有无限通常全 Sha，则在 $K$ 的辅助素 $(\ell)$ 上，实际 $F^2=[-\ell]$ 固定全部原 $f_\pm$ 标，其两个 $p$ 标签均为 $c^m$。§20 的三短和转置系数为
$$
 (c^{-m}\ell^2-1)^3\equiv(c^m-1)^3\pmod{p^j},
$$
可被 $p^{3d}$ 整除。于是正支及以 $\iota$ 运输的负支、各自的两轴原 Robert 行都给相应 $W$ 上的 $p^{j-1}$ 次幂。负支必须保持
$f_-=2f_+$、原 $1069^2-1069[g_{1069}]$、完整两 primitive $\beta$ 范数；比较共同父帧时还要保持整组 $2^{-1}[g_2]^{-1}$ 和原 N4 父标负号。

本节的 $f$-Frobenius 平方为一，不能套用 §20 的 $7920$ 单轨分标。已证的是 (X8)–(X10) 的单个实际野非幂与固定点来源。原两 Robert 完整行尚未把这个 $z$ 本身变成 $p^{j-1}$ 次幂；尚缺的仍是同一来源的双槽、移动野标比较，主目标未完成。

## 23. 两个相反 Tate 原类控制同一个有极父函数及实际野剪切

**已证明。** 本节用 §22 的辅助超奇异几何，但全域论证使用同一 $E_{89}$ 的两个真正 Tate 直因子。它并非从一个当地乘法恒等式重新制造第二个全域输入。保 $p=\pi\beta$、$c=1+p$；现在可取任意
$$
 j\ge3,\quad k\le j,\quad d=\lceil k/3\rceil,\quad
 m=p^{d-1},\quad s=-\ell\equiv c^m\pmod{p^j},
$$
且 $\ell\equiv-1\pmod{1068}$。按 §22.3 取同一剩余域 $k^*$，使
$v_p(|k^{*\times}|)=j$。不需本节的 $\ell$ 同时满足 §22 的两个固定点条件。

### 23.1. 保留两个不同逆 Tate 扭的同一单轴特化

设通常全 $\Sha(E_{89}/\mathbb Q)[p^\infty]$ 无限。对
$\eta\in\{\pi,\beta\}$ 保留
$$
 \mathbb W_\eta=\Lambda_2^\#\otimes T_\eta^{-1}(1),\qquad
 I=(U_\pi,U_\beta).
$$
§2 的两变量完整 BU 输入在同一 $G_{K,S}$ 中给
$$
 \mathcal Z_\eta\longmapsto0
   \quad\hbox{于 }H^1(G_{K,S},\mathbb W_\eta/I^3).
$$
两个原类均只专化 $U_\beta\mapsto0$，留下 $\Lambda_\pi$。$T_\eta$ 本身一律保留；尤其 $\eta=\beta$ 时不把 $T_\beta$ 改成 $T_\pi$。按 §20 的自然系数正方形和同一连续短正合列，分别得到
$$
 z_{\eta;\pi}=U_\pi^3Y_{\eta;\pi}
 \quad\hbox{于 }H^1(G_{K,S},\Lambda_\pi^\#\otimes T_\eta^{-1}(1)).
                                                               \tag{Y1}
$$
这一步仅在单变量主理想上除法，没有将多变量的系数截断零改写成 $I^3H^1$。

取 $B_j=(\mathbb Z/p^j)[\Gamma_\pi/\gamma^{p^{j-1}}]$，抽其固定 $\pi$ 野坐标。在 $M'(E[\pi^j])$ 的 Shapiro 子群上仍保 $T_\eta^{-1}(1)$，随后限制到两个轴的全分点域，才用对应 $\eta$ 轴基把它识别为乘法 Kummer。

原 $\beta$ 变量保全部 primitive $v\in(\mathbb Z/p^j)^\times$。当 $\eta=\beta$ 时保实际 $v^{-1}$ 权，当 $\eta=\pi$ 时不带这个权。这里使用原完整 primitive 数组、原平滑和共同的驯单位归一；不把 $\beta$ 野逆 Tate 和当作无权 $\pi$ 范数，不除野次数，也不逆一个未核为单位的 Euler 因子。

在本辅助素上，$F^2=[s]$ 固定全部 $M'$ 与原标记。原剩余 Kummer 的转置标量严格是
$$
 \frac{\chi_{\rm cyc}(F^2)}{T_\eta(F^2)}
       =\frac{\ell^2}{s}=s\pmod{p^j}                         \tag{Y2}
$$
对两个 $\eta$ 相同。也可直接在 $\eta=\beta$ 的原数组核验：$F^2$ 同时令
$a\mapsto sa,\ v\mapsto sv$，保留的 $v^{-1}$ 权重排后恰给额外 $s$，所以剩余 $\pi$ 群元作用是 $\ell^2/s$，而不是裸 $\ell^2$。

对 (Y1) 施三个真实短和 $S_m(\gamma)^3$，(Y2) 使其像被 $(s-1)^3$ 消到模 $p^k$。令
$$
 r_1,r_2,r_3\in[0,m),\qquad
 a=t\,c^{r_1+r_2+r_3},\quad t\in\mu_{p-1},
$$
且 $v$ 仍遍全部 $(\mathbb Z/p^j)^\times$。令 $\varepsilon_\pi=\varepsilon$、
$\varepsilon_\beta=\bar\varepsilon$，全部外系数用同一个选定 $\pi$ 嵌入表达。于是两个实际原式为
$$
 \begin{split}
 R_\pi&=\sum_{r_1,r_2,r_3,t,v}
          a^{-1}V_\varepsilon(aA+vB)=0,\\
 R_\beta&=\sum_{r_1,r_2,r_3,t,v}
          v^{-1}V_{\bar\varepsilon}(aA+vB)=0
       \quad\bmod p^k .
 \end{split}                                                  \tag{Y3}
$$
第一式对 $c^{r_1+r_2+r_3}$ 也有原逆 Tate；第二式则保全部 $v^{-1}$，没有附加一个错误的 $a^{-1}$。

### 23.2. 两条原行确实支付同一个有 $O$ 极的父函数

记 $m_0=1068$，并沿 §20 的原正支字符取
$$
 H_0(P)=\prod_{T\in(\ker\varepsilon)T_1}\psi_{T,m_0}(P).
$$
它保全部 $7920$ 个正权，$O$ 的极阶为 $7920m_0$。本节 $F^2$ 固定每个原标记，绝不使用 §20 那条不同辅助射线上的 $7920$ 单轨 Frobenius。

对原标记分解 $T=uT_0,\ u\in\mu_6,\ T_0\in(\ker\varepsilon)T_1$。在 degree-zero Kummer 测试中，真实 $O$ 规范给
$$
 \psi_{uT_0,m_0}(aA+vB)
 =\psi_{T_0,m_0}(u_\pi^{-1}aA+u_\beta^{-1}vB),
 \qquad u_\beta=u_\pi^{-1}.
$$
$r_1,r_2,r_3$ 不动，重排 Teich $t$ 和完整 $\beta$ 单位 $v$。在第一式中 $a^{-1}$ 的变化抵消 $\varepsilon(u)$；在第二式中 $v^{-1}$ 的变化抵消 $\bar\varepsilon(u)$。因此 (Y3) 两行均可准确换成同一个 $H_0$，乘同一单位 $6/m_0$。换言之，
$$
 \begin{split}
 \mathcal R_\pi&=\sum_{r_1,r_2,r_3,t,v}a^{-1}H_0(aA+vB)=0,\\
 \mathcal R_\beta&=\sum_{r_1,r_2,r_3,t,v}v^{-1}H_0(aA+vB)=0
       \quad\bmod p^k .
 \end{split}                                                  \tag{Y4}
$$
原负角并没有被当成正角；它恰由另一真实 Tate 输入给出。由于两轴标记都本原，全部评价点避开 $O$ 及固定 tame 支撑。相反系数提升使每行 degree 精确为零，故函数规范中的常数也严格消失。

### 23.3. 一个实际非 CM 剪切的完整整数公式

取 $\lambda\in p^d\mathbb Z/p^j$，令 $n=v_p(\lambda)$ 且 $2n\ge k$。
置
$$
 R=B+\lambda A .
$$
对每个固定 $r_1,r_2,r_3,t$，作完整单位重标
$$
 w=\frac{v}{1+\lambda v/a},\qquad
 v=\frac{w}{1-\lambda w/a}.
$$
这在 $(\mathbb Z/p^j)^\times$ 上为真双射。令
$u=(1-\lambda w/a)^{-1}\in1+p^d$，则
$$
 aA+vR=u(aA+wB).                                             \tag{Y5}
$$
由 (X4)，$s$ 生成模 $p^j$ 的 $1+p^d$ 主单位群。$F^2$ 固定 $H_0$ 的全部系数与标记，所以对任意 $u\in1+p^d$，实际 Frobenius 幂给
$$
 H_0([u]Z)=u^2 H_0(Z)
   \quad\hbox{于 }k^{*\times}/(k^{*\times})^{p^j}.             \tag{Y6}
$$
这里右边的 $u^2$ 采用乘法张量的加法标量记号；它来自
$\chi_{\rm cyc}(F^2)=s^2$，不是假定 $H_0$ 是二次多项式。

由 (Y5)–(Y6) 逐项得到
$$
 v^{-1}H_0(aA+vR)
 =\frac{w^{-1}}{1-\lambda w/a}H_0(aA+wB)
 =\left(w^{-1}+\frac{\lambda}{a}\right)H_0(aA+wB)
       \quad\bmod p^k,                                      \tag{Y7}
$$
所有后项由 $2n\ge k$ 消失。因此这个实际剪切的完整 $\beta$ 逆 Tate 行等于
$$
 \sum_{r_1,r_2,r_3,t,v}v^{-1}H_0(aA+vR)
      =\mathcal R_\beta+\lambda\mathcal R_\pi=0
          \quad\bmod p^k.                                  \tag{Y8}
$$
第二项由另一真正全域类支付，且 $H_0$ 的 $O$ 极从未预先删除。

例如 $j=k=3,d=1,m=1,\lambda=p^2$ 合法。完整 $\beta$ 逆 Tate 除子的 Abel–Jacobi 像为
$p^2(p-1)B$，与 $\pi^3$ 轴基的相应 Weil 值有准确的 $p$ 阶，能在 $|k^{*\times}|_p=p^3$ 中由 $p^3$ 次幂条件检测。此时 $p^2\lambda=0\bmod p^3$，故剪切没有改变该 Abel–Jacobi 像。

(Y8) 仍保全部 $v$ 的整包。它尚未将 §22 的单个 $z=F_\pi(W_\beta)$ 识别为一条原 Robert 行；仅凭改变基而保持 Weil 配对，也没有产生矛盾。接续必须给同一野 Miller 函数与这些完整行之间的实际比较。

## 24. 原 Robert 源、有限辅助射线的完整增广与消旧上同调

采用 R1078 §§2,19–23 的 $K=\mathbb Q(\omega)$、$p=\pi\beta$ 和真实物理曲线 $E_\pm:y^2=x^3\pm89$。$\lambda_i=(\ell_i)$ 是 §22 型的互异辅助素，$p^{d_i}\Vert\ell_i+1$。每个商保留全部 $p^{d_i}$ 阶，不取非整的平凡角色投影。下文给出完整原源的必要条件与一个已付的辅助层增阶，原野 Miller 值的非消另须比较。

### 24.1. 有限射线因子上的整行列式

固定真实 $\pi$-Tate 分量 $W=T_\pi(E)^{-1}(1)$。取复位、两处 $p$、原导子 $f$、全部 $\lambda_i$ 入 $\Sigma$。$H_i$ 为 $(\mathcal O_K/\lambda_i)^\times$ 的 $p$-Sylow，$\Gamma_\pi$ 为在 $\pi$ 外不分歧的 $\mathbb Z_p$ 扩张。类数一、CRT 和单位阶 $6$ 素于 $p$ 给真实射线的这部分为 $\Gamma_\pi\times\prod_i H_i$。保原有限驯角色并以真正 $T_\pi^{-1}$ 连续扭转为中心，记
$$
 R=\mathbb Z_p[[T]][\textstyle\prod H_i],\qquad X_i=[\tau_i]-1,\qquad J=(T,X_1,\ldots,X_n).
$$
$R/J=\mathbb Z_p$。Bullach–Hofer, *The equivariant Tamagawa number conjecture for abelian extensions of imaginary quadratic fields*, Doc. Math. 28 (2023), 369–418，Ex. 2.3(c)、Prop. 3.2(a,c)、Th. 5.5 与 Prop. 5.6(a)，对这一条 $\mathbb Z_p$ 轴及任意有限阿贝尔 $p$ 扩张给真实范数相容椭圆单位的整行列式基。每个 $\Sigma$ 中的有限位都不在 $\Gamma_\pi$ 完全分裂。$\pi$ 分歧；其余素理想某个幂的生成元若在 $K_\pi$ 只剩有限阶因子，作为代数数就是单位根，与其非一范数矛盾。选择 $\Sigma$ 外平滑素 $t$，以标记的同余条件杀有限层单位的挠。若有例外，排固定 $N_{K/\mathbb Q}(N(t)-\psi(t))$ 的素因子，使真实平滑因子在这一个原 $R$ 局部块为单位。比较已固定的 $1069^2-1069[g_{1069}]$ 用 Johnson-Leung–Kings Prop. 3.3(3) 的两边相乘恒等。原 $f$ 中已经分歧的素可加厚来取得所需无挠标记，再范数回去不引 Euler 缺因（同文 Prop. 3.3(2)）。$\pi$ 专化保原 $\beta$ 本原范数及其 Euler；原普通射线上的中心 $1-\psi_\pi(\beta)^{-1}$ 为单位。这里没有除 $p^{d_i}$。这一整行列式论证同样适用于任意有限组互异良辅助素的实际射线 $p$ 因子；下文选惰性素是为保§22的物理标记，下一节可另选分裂辅助素。

D. Burns, *On derivatives of $p$-adic $L$-series at $s=0$*, J. reine angew. Math. 762 (2020), 53–104, Lem. 4.1(i,iii) 的紧支持/Artin–Verdier 图给
$$
 R\!\varprojlim_L R\Gamma_{\acute et,t}(\mathcal O_{L,\Sigma},\mathbb Z_p(1))
       \longrightarrow D_\infty[-1]\longrightarrow Y_\infty[-2].
$$
这里先在每个真实有限射线层 $L$ 以残域限制的 mapping fibre 构造平滑项，再用 Artin–Verdier 对偶给有限层三角，取范数逆极限后才施原驯投影及 Tate 自同构。Burns 该处有限层的证明只用这两个构造，故此处不将圆分轴假定挪给原 $\pi$ 轴。三角与范数、Shapiro 相容。固定唯一复位的选点将 $Y_\infty$ 的原块定为自由秩一；剔除这条明确的自由因子回到开集 $G_{K,\Sigma}$ 的行列式，平滑三角只乘前述真单位。这一步使用开集复形，在含有限 $p$ 群环时不假设本原 $j_*$ 复形的任意增广专化无 Tor。

来源：[Bullach–Hofer](https://doi.org/10.4171/DM/907)；[Burns](https://nms.kcl.ac.uk/david.burns/web_page/burns-dpals.pdf)；[Johnson-Leung–Kings](https://epub.uni-regensburg.de/13800/1/MP52.pdf)。

### 24.2. 全部整水平一次、二次矩

剩余原角色含 $-1$，故 $H^0(G_{K,\Sigma},\bar W)=0$，且 $p$ 上同调维数为二。完美性、向剩余域的基变换和 Euler 特征给开复形的极小自由模型
$$
 R^{b+1}\overset{D}{\longrightarrow}R^b
$$
（次数一、二）。将 Y1 的行列式基投到核，得到全部带号最高子式组成的向量，差一个整单位。可先在总商环核，再由自由模到总商环单射回整式。专化 $J=0$ 是上述真正 $W$ 的 $G_{K,\Sigma}$ 复形。每一新增 $\lambda_i$ 在 $W,W(-1)$ 的 Frobenius 特征值分别为 $-\ell_i,(-\ell_i)^{-1}$，均非 $\mathbb Q_p$ 中的一；局部化长正合表明加 $\lambda_i$ 不改 $H^2\otimes\mathbb Q_p$。原严格控制给后者维数至少 $s_E-1$，$s_E$ 为通常 Selmer 的 corank。对增广矩阵在 $\mathbb Z_p$ 上作 Smith 化，以整基提升回 $R$，末 $s_E-1$ 行遂全在 $J$。故原类在 $H^1(G_{K,\Sigma},W_R/J^{s_E-1}W_R)$ 的像为零；全 Sha 坏时尤其给 $J^3$。此处是系数截断中的消失。

在 $T=0$ 和一次循环 $H_i$ 上，截断 $\mathbb Z_p[H_i]/(X_i^3)$ 以 $1,X_i,X_i^2$ 分解为 $\mathbb Z_p,\mathbb Z/p^{d_i},\mathbb Z/p^{d_i}$。因为 $p>3$，二项展开及乘 $X_i$ 给后两条的准确阶。多素时混合项 $X_i X_l$ 阶 $p^{\min(d_i,d_l)}$。在实际 Tate 与射线标签同时分裂到所需精度的域上逐项读 Kummer 后，真标签 $[\tau_i^{a_i}]$ 给 $1,a_i,\binom{a_i}2,a_i a_l$；如原行动逆转，先把 $a_i$ 换实际 $-a_i$。这些全是物理 $f\prod\lambda_i\pi^j$ 的完整平滑源，保留每个原 $f,\pi$ 标记。

### 24.3. 本辅助素处的未派生行

加 $\lambda_i$ 前的 $f,p$ 分点层在该处不分歧；剥去 CRT 可分的素于 $p$ 因子后，$H_i$ 在其本位全分歧。Johnson-Leung–Kings Prop. 3.3(1) 给此处真 Robert 为单位。任一上层单位具有同下层单位相同的剩余值，其比位于可唯一 $p$ 除的主单位群。在真正的当地 $p$ 进单位中均从下层提升，Shapiro 推回带
$$
 N_i=\sum_{a=0}^{p^{d_i}-1}[\tau_i]^a.
$$
可保全部其他因子并在其分裂域读。非平凡 $H_i$ 特征值上 $N_i=0$；在整三次截断中 $N_i=p^{d_i}$ 因 $p>3$，在 $\mathbb F_p[H_i]$ 中 $N_i=X_i^{p^{d_i}-1}$。因此这一项自身的未除水平一二阶读数还不给 §22 的野 Miller 非幂。

### 24.4. 在标记辅助素分裂旧上同调后增加实际剩余余维

设 $\Sigma_0$ 为旧集合，$M'=K(i,E[f_-],\mu_{1068})$，$L_0=M'E[p]$。将两物理源、两轴、共轭的全部有限类
$$
 H^1(G_{K,\Sigma_0},\bar W^\vee(1))
$$
在 $L_0$ 的核所切出的域、以及两原 Mordell 点的模 $p$ Kummer 域并成正规域 $D/\mathbb Q$。$D/L_0$ 是初等阿贝尔 $p$ 扩张，是有限多个残余 Tate 空间的加法子商。在 $M'$ 上取作用于模 $p$ 分点为 $-I$ 的中心同态，其在这些子商上为 $-1$，在 $M'E[p^\infty]/L_0$ 上则由 CM 交换性平凡。故
$$
 D\cap M'E[p^\infty]=L_0.
$$
取 $\sigma$ 在 $D$ 平凡而有 §22 指定两轴标签 $(1,c^m)$，$g=\sigma\cdot\mathrm{conj}$。$g^2$ 在 $D$ 平凡。物理 $P,Q$ 在 $i$ 共轭下符号相反，$p$ 奇允许将其 $p^d$ 除点先选在对应正负共轭挠子；所得初位移在 $pE[p^d]$。在保 $D$ 下可分别加任意 $p$ 倍两点 Kummer 位移，这是因为 §22 的全 Kummer 像以及取 $p$ 次幂杀 $D/L_0$。具体取 $g^2$ 位移为 $-pT_+,-p\delta T_+$：正支解 $(1+g)v=-pT_+$ 用 $v=-pT_+/2$；负支解 $(g-1)w=-p\delta T_+$ 用 $w=p\delta T_+/2$。$T_+$ 在 $E[p^d]$ 的 $g$ 正线本原。Chebotarev 给相应的任意多个互异 $\lambda_i=(\ell_i)$，全部在 $D/K$ 分裂。对 $d\ge e+1$，物理标记变为
$$
 [(\ell_i+1)/p^{e+1}]\bar P=[p^{d-e}]T_+,\qquad
 [(\ell_i+1)/p^{e+1}]\bar Q=\delta[p^{d-e}]T_+.
$$
所以同一个完整野函数仍读出本原 $p^e$ Weil 值。

令 $\Sigma_+=\Sigma_0\cup\{\lambda_1,\ldots,\lambda_n\}$。开曲线局部化给准确 Gysin 列
$$
 \bigoplus_i H^0(k_i,\bar W(-1))\longrightarrow H^2(G_{K,\Sigma_0},\bar W)
 \longrightarrow H^2(G_{K,\Sigma_+},\bar W)
 \longrightarrow\bigoplus_i H^1(k_i,\bar W(-1))\longrightarrow0.
$$
第一个箭头的 Artin–Verdier 对偶，是 $H^1_c(\mathcal O_{K,\Sigma_0},\bar W^\vee(1))$ 到各 $H^1(k_i,\bar W^\vee(1))$ 的限制。它通过忘紧支持至普通 $H^1$；旧边界的 $H^0$ 项先被杀。每个 $\lambda_i$ 在 $D$ 分裂，故整个限制为零。最右各维一，得到真正 $h^2_{\rm new}=h^2_{\rm old}+n$。在模 $p$ 增广上复形的矩阵经过基变换至少有 $n+s_E-1$ 行落入全部原自变量的增广理想，所以原 Robert 坐标在模 $p$ 属于该总次幂。对每一不同新增素取一次读数以后，仍有原剩余阶的约束。这是模 $p$ 增阶；Y2 的整三阶来自另一条整 Smith 论证。因此坏时原类在模 $p$ 的总增广 $J^{n+3}$ 系数截断中为零；取每个新增变量的一次项后仍保原三阶必要零。这个构造本身尚未把原全源低阶项识别为§22的单 Miller 值。

## 25. 实际水平 Robert 混合导数、完整 Mordell 线与 §22 的单个野 Miller 值

固定 R1078 中任一 $E_\pm$、其一个真正 CM 轴 $W=T_\eta(E)^{-1}(1)$，记 $V=W^\vee(1)=T_\eta(E)$。原导子、$1069$ 平滑、另一 $p$ 位本原范数等悉依 §§2、20、22；比较负曲线时仅在 $K(i)$ 上作原同源运输，保 $2^{-1}[g_2]^{-1}$，不更换同标负支的原负号。下用 §24.1 的有限射线整行列式。$P_W$ 为原固定非挠 Mordell 点在 $W$ 的整 Kummer 类，排其在所在饱和格之固定有限指数的素因子，其模 $p$ 像本原。对正曲线可用 $P=(-2,9)$；负曲线的点为 $(5,6)$，在共同模型上为 $Q=(-5,-6i)$。

### 25.1. 同一超奇异辅助素的局部横向 Bockstein

先用 §24.4 的加深版本 $a=1$，$d\ge e+1$，$N=p^{e+1}$；取 $F=K_{(\ell)}$，余域是 $\mathbb F_{\ell^2}$。在测试用 $\mathbb F_{\ell^{2h}}$ 可定义 §22 两个高层野除子，而以下各点的 Kummer 及 cup 必须先在 $F$ 计算。$F$ 包含 $E[N]$ 和 $\mu_N$，且在负曲线上固定约定的 $i$。置
$$
 U_+=S_\pi+S_\beta,\qquad U_-=\delta_\pi(S_\pi-S_\beta),\qquad
 \zeta=e_{p^e}(S_\pi,S_\beta)=z/{}^Cz .
$$
按 §22 的共同取向，若交换 Weil 定义则同时取逆。§24.4 标记给 $[(\ell+1)/N]P=U_+$、$[(\ell+1)/N]Q=U_-$ 于特殊纤维。$F$ 在 $N$ 除点上的实际 Frobenius 为 $[-\ell]$，故 $\kappa_N(P),\kappa_N(Q)$ 均未分歧，Frobenius 值分别为 $-U_+,-U_-$。选择同轴提升 $[p]\widetilde S_i=S_i$。Weil 配对的可容性给 $e_N(\widetilde S_i,U)=e_{p^e}(S_i,U)$ 对 $U\in E[p^e]$ 成立。将原 $H_\lambda$ 的射线投 $t_\lambda:G_{K,\Sigma+\lambda}\to\mathbb Z/N$，在本位惯性满。系数短正合是
$$
 0\to W_N X\to W_N\otimes (\mathbb Z/N)[X]/(X^2)\to W_N\to0,\qquad
 g\mapsto\rho_{W_N}(g)(1\mathbin{\pm} t_\lambda(g)X).
$$
其全球连接为 $\pm t_\lambda\cup\kappa_N$，由 cochain 取任意常数项提升立即得。相同号依原群环行动是否为逆。收缩 $\widetilde S_\pi,\widetilde S_\beta$ 后取当地不变量，未分歧–驯完美对偶只多相同的惯性定向单位。将值的 $p^e$ 阶线用 $\zeta$ 安置，所得矩阵是
$$
 \begin{array}{c|rr}
 &P&Q\\ \hline
 \widetilde S_\pi&-1&\delta_\pi\\
 \widetilde S_\beta&1&\delta_\pi
 \end{array}
 \qquad(\det=-2\delta_\pi\in(\mathbb Z/p^e)^\times).
$$
收缩前的全域类分别属于各自原曲线/原轴。收缩是 $F$ 中的 Tate 检验，整个方阵组合的是两真实物理类及两 Tate 轴。若先扩到余域 $\mathbb F_{\ell^{2h}}$，未分歧类的 restriction 在本已平凡的 $E[N]$ 作用下乘 $h$，不能在那里倒推上式。

### 25.2. 预定一条原 Mordell 线后，选取实际有限辅助素

固定 $b\ge1$、$A=\mathbb Z/p^b$，$W_b=W/p^b$、$V_b=V/p^b$。$\Sigma_0$ 是原全域开集的有限坏位、两处 $p$ 和复位。置
$$
 B=H^1(G_{K,\Sigma_0},\bar W),\quad
 D_1=\ker\bigl(H^1(G_{K,\Sigma_0},\bar V)\to\textstyle\bigoplus_{v\in\Sigma_0}H^1(K_v,\bar V)\bigr),\quad
 r=\dim H^2(G_{K,\Sigma_0},\bar W).
$$
原有限坏位的真实非平凡驯惯性、两普通位的非异常性及形式轴惯性给 $H^0(K_v,\bar V)=0$；复位用 Poitou–Tate 修正群。于各 $b$，有限系数 Poitou–Tate 因而识别 $H^2(G_{K,\Sigma_0},W_b)^\vee=D_b$，其中 $D_b$ 为上式以 $V_b$ 替换的严格核。$B$ 维 $r+1$，$D_1$ 维 $r$。

取 $L=M'E[p^\infty]$。在 $L$ 上所有剩余类都是加法同态。向 $L$ 的限制对 $\bar W,\bar V$ 均单射，由真 CM 环面有中心 $-I$、对其使用 Sah 引理可知。两个字符在环面不同，故其切出的剩余加法扩张独立。在 $W$ 轴，原 $P$ 的整 Kummer 限制在 $L$ 映满 $\mathbb Z_p$：模 $p$ 非零来自上述单射及原始性，闭子群 Nakayama 即得。只加入其 $W$ 轴的 $p^b$ 除点，再能留作未知的旧 $W$ 剩余类恰为 $B/\mathbb F_p\bar P_W$，因为因子化过一个循环 $p^b$ 群的 $\bar W$ 加法同态仅一维。对偶轴的上述 $D_1$ 仍完全可用。此处不要求实际点的另一轴同时分裂。

由这些同态线性独立，群元素的评价满射到其全对偶。施 Chebotarev 于有限层得到 $r$ 个不同的、在有理数上分裂的素理想 $\lambda_i$，不取互共轭者，均分裂 $M'E[p^b]$ 和所选 $W$ 轴的 $P/p^b$。可同时令 $D_1$ 的 $r$ 个评价为一组基、$B$ 的 $r$ 个评价为一组基于 $\operatorname{Ann}(\bar P_W)$。选定理想而非将共轭理想并入同一模数；需要同时控制所有共轭域时先取正规闭包，再选定 Frobenius 代表及其上方素点。惯性群的真实射线 $p$-商 $H_i$ 循环，其阶 $p^{d_i}$ 满足 $d_i\ge b$，因 $N\lambda_i\equiv1\bmod p^b$。

### 25.3. 开复形消去全部旧 $H^2$，保全部有限 $p$ 挠

记 $\Sigma_+=\Sigma_0\cup\{\lambda_i\}$。系数短正合与原全域及每个旧有限位的 $H^0(\bar V)=0$ 给 $D_b[p]=D_1$，其中嵌入用 $\bar V\to V_b,\ u\mapsto p^{b-1}u$。在新增 $\lambda_i$ 系数已平凡，在未分歧 $H^1(k_i,-)$ 上同一嵌入仍单射。$D_1$ 在新增素的评价单射，因此 $D_b$ 的评价也单射：每个非零有限 $p$ 群的核都含 $p$ 阶元。Gysin 左端
$$
 \bigoplus_i H^0(k_i,W_b(-1))\longrightarrow H^2(G_{K,\Sigma_0},W_b)
$$
的对偶即上述严格限制，故该箭头满。局部化于是给
$$
 H^2(G_{K,\Sigma_+},W_b)\ \xrightarrow{\;\sim\;}\ \bigoplus_i H^1(k_i,W_b(-1))\simeq A^r.
$$
各识别选择相容的原 Tate 生成元。模 $p$ 此 Gysin 更是两边同维的同构，故 $H^1(G_{K,\Sigma_+},\bar W)=B$，所有这些模 $p$ 类在每个新素均未分歧。此论证未设原 $H^2(\mathbb Z_p)$ 无挠，也未设旧 $\Sha[p]$ 由有理点生成。

### 25.4. 方幂零商中的原带号最高子式

在 §24.1 的真实原轴 determinant 先令 $T=0$ 再取商
$$
 S=A[\textstyle\prod_i H_i]/(X_i^2\ ;\ 1\le i\le r)
   =A[X_1,\ldots,X_r]/(X_1^2,\ldots,X_r^2).
$$
$X_i=[\tau_i]-1$，$p^{d_i}\ge p^b$ 且 $p^b\mid p^{d_i}$，所以这确是自由的方幂零单项式基。$J=(X_i)$ 满足 $J^{r+1}=0$，顶级 $J^r=A X_1\cdots X_r$；不除 $r!$。完美开复形的极小基数在剩余域为 $r+1,r$，得 $S^{r+1}\to S^r$。其 $J$ 增广余核依 §25.3 是 $A^r$，故增广矩阵整为零（长度或有限群阶数）。因而 $H^1(G_{K,\Sigma_+},W_b)=A^{r+1}$，可选末基为本原 $P_W\bmod p^b$。

整一阶矩阵是系数列 $0\to W_b\otimes_A J/J^2\to W_S/J^2W_S\to W_b\to0$ 的 Bockstein。局部在每个 $\lambda_i$，$P_W$ 精确为零，且 §25.3 将全部 $H^2$ 单射到这些残数。因此末列全在 $J^2$。模 $p$ 其余每行的 $X_l$ 系数是 $t_l\cup B$ 在 $\lambda_i$ 的惯性残数；$l\ne i$ 时两类未分歧，所以为零；$l=i$ 时为 $\mathrm{ev}_{\lambda_i}(B)$ 乘真惯性单位及共同作用号。§25.2 使 $r$ 行在除 $P$ 以外的基上独立。每个最高子式都在 $J^r$；任何含末列的子式实际为零。不含末列的子式是 $u_bX_1\cdots X_r$，其模 $p$ 系数非零，故 $u_b\in A^\times$。§24.1 的真正 Robert determinant 基只多一整单位，于顶次只读其增广单位。由 $H^0$ 在任何这类增广滤层为零，顶系数的上同调类在回到 $W_S$ 时也唯一。得到实际同一个有限辅助层的全部原带权类
$$
 Z_{\Sigma_+,S}=u_b X_1\cdots X_r\ \kappa_{p^b}(P_W)\quad\hbox{于 }H^1(G_{K,\Sigma_+},W_S).
$$
$[\tau_i^{n_i}]$ 在该商等于 $1+n_i X_i$；有逆标签时用实际负指标。因此顶读数是完整的 $\prod_i n_i$ 水平离散对数权，已包括真正每一 $\lambda_i$ 的其余本原标签及全部原导子、$p$ 塔两位 Euler 和平滑；没有将导数换为任意造出的 Kummer 类。

### 25.5. 同一单野 Miller 值与独立测试素

现在测试 $\ell_*$ 采用 §22 的原未加深选择，$\kappa_{p^e}(P)(\mathrm{Fr}_{\ell_*^2})=-(S_\pi+S_\beta)$，并可要求 $K_{(\ell_*)}$ 分裂所有前述辅助 $p$ 射线因子。这些射线因子及其共轭分别在各自不同 $\lambda_i$ 全分歧、其它新素不分歧；任一非平凡阿贝尔 $p$ 子扩张在至少一个新素分歧。§22 的原 $f,p$ 分点和 $P,Q$ 的 $p$ 除点扩张在这些好素均不分歧，故相交平凡，原 Chebotarev 可同时指定。若只先分裂 $p$ 射线，剩余素于 $p$ 的标签一律保在真实范数，不要求每个标签都是 $\mathbb F_{\ell_*^2}$ 有理。在 $b=e$ 的 §25.4 顶格，取 $W=T_\beta$ 的本原轴、选同一 §22 小域 $F=K_{(\ell_*)}$ 并与 $S_\pi$ 作 Weil 收缩，则
$$
 e_{p^e}\!\left(S_\pi,\,\mathrm{ev}_{\mathrm{Fr}_{\ell_*^2}}[X_1\cdots X_r]Z_{\Sigma_+,S}\right)
      =\zeta^{-u_e},\qquad \zeta=z/{}^Cz .
$$
以 $Q$ 为负物理原点时同式为 $\zeta^{\delta_\pi u_e^-}$，择反 Tate 轴用 §25.1 相应行。若不先分裂 $S$ 或不作顶级的规范嵌入，系数不能任意逐项扭转。$\zeta$ 原在 $\mathbb F_{\ell_*^2}$，且 §22 的 $z$ 的整个 $p$-初等分量就是 $\zeta^{1/2}$。因此真实水平导数检测的阶恰 $p^e$。这支付了某个实际多素水平原导数与原野 Miller 值之间的非零比较。辅助素数目为真正的 $r=\dim H^2_{\rm old}(\bar W)$；当旧 Selmer 有更多方向时，这个数随之增加。此处尚未将标记固定到两个辅助素、或得到 $r\le2$ 于无穷 $p$。

## 26. 通常 Selmer 余秩决定所需水平素数，有限旧挠群只付一次整 Smith 代价

续 §§25.2–25.5。使用同一真实 $W=T_\eta^{-1}(1)$ 和原平滑 Robert 源。令
$$
 H^2_{\rm old}(W)\simeq \mathbb Z_p^n\oplus C,\qquad
 n=s_E-1,\qquad C\simeq\bigoplus_{a=1}^t\mathbb Z/p^{e_a},\qquad
 c=\sum_{a=1}^t e_a .
$$
有理秩等式是 R1078 §2 的原通常 Selmer 严格控制；全域有限生成，$\mathrm{cd}_p=2$。$H^1_{\rm old}(W)$ 是秩 $n+1$ 的自由模，因为剩余 $H^0=0$。给定 $b>c$ 和 $P_W\in H^1_{\rm old}(W)$ 本原，如 §25.2 的固定物理非挠点。写 $A_b=\mathbb Z/p^b$。

### 26.1. 只在两个自由格上选择 Frobenius

用 §25.2 真实有限局部 $H^0=0$ 及 Poitou–Tate 得
$$
 D_b=H^1_{\rm str}(K,V_b)\simeq
        \operatorname{Hom}(H^2_{\rm old}(W)/p^b,\mathbb Q_p/\mathbb Z_p).
$$
逆系统 $V_{b+1}\to V_b$ 对偶的 $H^2_{\rm old}(W)/p^b\to H^2_{\rm old}(W)/p^{b+1}$ 是乘 $p$，由 $H^3=0$ 或由同一复形的系数映射核实。因此严格整格 $D_\infty=\varprojlim_b D_b$ 自由秩 $n$，其 $D_b$ 中的像恰 $\operatorname{Ann}(C)$；在任一分解中为自由直因子 $A_b^n$。它在 $D_1$ 中仍有 $n$ 个独立方向。$H^1_{\rm old}(W)/p$ 亦由系数短正合单射至 $H^1_{\rm old}(\bar W)$，维 $n+1$。以 §25.2 的同一双角色独立 Kummer/Chebotarev 选择恰 $n$ 个 $\lambda_i$，分裂 $E[p^b]$ 及 $P$ 的 $W$ 轴 $p^b$ 除点，在 $D_\infty/p$ 上的 $n$ 个评价为基；在 $H^1_{\rm old}(W)/p$ 上 $n$ 个评价的核恰 $\mathbb F_p\bar P_W$。不要求它们控制所有非提升的模 $p$ 类。因 $E[p^b]$ 分裂，各 $\lambda_i$ 的 $H^1(k_i,V_b)$ 是自由 $A_b$ 线，故在 $D_\infty/p^b$ 上评价同构。Gysin 左箭头 $A_b^n\to H^2_{\rm old}(W_b)$ 投到自由商是同构，其原箭头单射，余核同构 $C$。由局部化
$$
 H^1_{\rm new}(W_b)=H^1_{\rm old}(W_b),\qquad
 0\to C\longrightarrow H^2_{\rm new}(W_b)
 \xrightarrow{\rm res}\bigoplus_i H^1(k_i,W_b(-1))\to0 .
$$
右端为 $A_b^n$，故此列整分裂，但不预选规范分裂。在模 $p$ 作相同 Gysin，$H^1_{\rm new}(\bar W)=H^1_{\rm old}(\bar W)$ 且 $h^2_{\rm new}(\bar W)=n+t$。特别所有可用的一次类在新增地点未分歧。

### 26.2. 带全部旧有限挠的最高子式

现在取 $S=A_b[X_1,\ldots,X_n]/(X_1^2,\ldots,X_n^2)$、$J=(X_i)$。§24.1 的原极小矩阵在该商有大小 $(n+t)\times(n+t+1)$。其增广余核按上式是 $C\oplus A_b^n$。取与 $\mathrm{res}$ 相容的 Smith 基，把 $C=\ker\mathrm{res}$ 的生成元安在前 $t$ 个目标坐标，末 $n$ 个为实际留数目标。这样的定基可直接构造：先取余核中所需的 $t+n$ 个生成元，并提升至自由目标模；模 $p$ 它们是基，故提升构成基。此时关系子模就是前 $t$ 个坐标中的 $p^{e_a}$ 倍；用源内的基变换得增广矩阵
$$
 \begin{pmatrix}\operatorname{diag}(p^{e_1},\ldots,p^{e_t})&0\\
                 0&0\end{pmatrix}.
$$
由于 $b>c\ge e_a$，每个挠核生成元 $p^{b-e_a}$ 模 $p$ 为零。于是增广核约化到 $H^1_{\rm new}(\bar W)=H^1_{\rm old}(\bar W)$ 的像为恰 $n+1$ 维，由原可提升整数类张满。$P_W$ 可作为最后一个自由源基：先提升其自由坐标的本原向量，然后用比例为 $p^{b-e_a}$ 的挠核坐标调整其精确类；这一列运算保增广矩阵。

所有最高子式次数至少 $n$。达到 $n$ 次必须使用全部 $t$ 个常数 Smith 枢轴，因为漏任何一个则至少需要 $n+1$ 个 $J$ 因子，而 $J^{n+1}=0$。剩余 $n$ 个线性因子只能来自最后 $n$ 行和最后 $n+1$ 列。它们正是实际自由留数对上述增广核类的一阶 Bockstein，因 $H^1_{\rm new}(W_b)$ 在每个 $\lambda_i$ 未分歧，第 $i$ 行只含 $X_i$ 倍该处 Frobenius 评价和取向。对固定 $P_W$ 该行整零，对其余自由列余下 $n$ 次子式模 $p$ 为单位。每个省掉挠列的最高子式原已因次数过高消失。故原 §24.1 的完整物理源严格给
$$
 Z_{\Sigma_+,S}=p^c u_b X_1\cdots X_n\ \kappa_b(P_W),
 \qquad u_b\in A_b^\times.
$$
$u_b$ 依定向，但 $u_b\bmod p$ 非零，且 $c$ 由旧开复形、与辅助素和目标精度无关。这里 $S$ 没有阶乘，也未把 $p^c$ 约去。固定原曲线与研究 $p$ 时，$b$ 可任意增大。若 $C=0$ 即回复 §25.4。

### 26.3. 真正单水平素的有限证书及野 Miller 阶

对任何至多 $m$ 个辅助素（不要求上面为证明所选的特定素），§24.2 整 Smith 结论在原 $T=0$ 有 $J^n$ 消失下界。其证明只需新地点 $W(-1)$ 的有理 Frobenius 非一；对良分裂 $\lambda$ 这成立，因为 $\psi_\eta(\lambda)$ 的复绝对值是 $\sqrt{N\lambda}>1$。在 $m$ 个不同方幂零方向中 $J^{m+1}=0$。因此当 $m<n$ 时，任意这样的原区域完整源都为零，无论 $b$ 为何。与 §26.2 合并，原源一个非零方幂零水平证书所需的最小不同辅助素数恰 $n=s_E-1$，允许提高精度以支付 $p^c$。Gebel–Pethő–Zimmer, *On Mordell’s Equation*, §2 以一般二下降或同源三下降确认全部 $|k|\le10000$ 的有理秩不依赖 BSD；§5.1 明给 $|k|<100$ 的有理秩至多二。与 R1078 §1 对正负各两点的独立下界合并，两固定曲线的 Mordell–Weil 秩均恰二。因此对每条曲线，最小数为一、存在至多两个辅助素的非零证书、$s_E=2$、通常 $\Sha(E/\mathbb Q)[p^\infty]$ 有限这四项等价；其中至多二与恰一的等价还用 $p$-parity。原刊 [§§2、5.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/9BCC27AD0EA056233BFF224A5EEEDD7A/S0010437X98000153a.pdf/on_mordells_equation.pdf)。

§22 的野测试可配任意选定 $e\ge3$：令 $d\ge\max(e,5)$，$j=3(d-1)+e$，$m=p^{d-1}$，$h=p^{j-d}$，$k=3d\le j$。$c_0=1+p$、$-\ell\equiv c_0^m\bmod p^j$，原短包 Abel–Jacobi 仍是 $(p-1)m^3A_j$，阶恰 $p^e$。两原点、$C$-Frobenius 与 Weil 互反的证明逐项不改；原 $S_m^3$ 有真实的 $p^{3d}$ 预算，而野单项在 $\mathbb F_{\ell^{2h}}^\times$ 的最大可除指数是 $j-e=3(d-1)$。取 §26.2 的 $b=e>c$，§25.5 真顶值为 $\zeta^{-p^c u_b}$，阶恰 $p^{e-c}$。若需给定阶 $p^{e_0}$，选 $e=c+e_0\ge3$ 再选 $d$ 与实际分点；Weil 可容性给 $\zeta^{p^c}=e_{p^{e_0}}([p^c]S_\pi,[p^c]S_\beta)$。若 $c+e_0<3$，先取更大的 $e$ 构造，再将已得根投到所需阶。没有通过在原有限域中直接除 $p^c$ 来抬高阶数。

原问题尚需给无穷研究 $p$ 的单素或二素非零实际值。这里排除了残余 $H^2$ 有限挠在辅助素个数上的额外代价。

## 27. 两个实际水平素数在同一普通位的原 Robert 非零证书

沿 R1078 §26 的物理普通射线、有限例外、两条曲线及真实 $1069$ 平滑。可单独固定其中一曲线与 $W=T_\pi(E)^{-1}(1)$，其对偶 $V=T_\pi(E)$。以下证明的正向起点是 $s_E=2$，所以此构造尚未给无穷研究 $p$ 独立提供两个素数。其意义是把原全域证书化为一个固定普通位内的有限系数读数。取 $v=\pi$ 为 $V$ 的形式位。

### 27.1. 一个补偿过的对偶 Mordell 类

令 $C=H^2_{\rm old}(W)_{\rm tors}$，$c=\operatorname{length} C$，$A=\mathbb Z/p^b$。取原两条真正 Tate 轴上的整 Kummer 类 $P_W,Q_V$；可取同一固定非挠有理点的两投影。$P_W$ 按 §25 本原。普通位 $v$ 的形式 Kummer 群在非异常射线上是自由秩一的整线；非挠 $Q$ 在该位对数非零，故其局部整类的 $p$-除深度 $L<\infty$。具体地，在好普通约化的有理局部点上先乘素于 $p$ 的约化群阶，再用形式对数。另一个 $p$ 位在 $V$ 上是非异常未分歧轴，其有限 Kummer 线为零。以原 $H^0$ 消失控制整系数，无额外 $p$ 挠。

取任意 $b>L+2c$（必要时再增大到 $b\ge3$）。当 $s_E=2$，§26 的 $n=1$ 给一个分裂好素 $\lambda$。它分裂完整 $E[p^b]$、原有限数据和 $P_W$ 的这一轴 $p^b$ 除点。该处评价在 $D_\infty/p^b=\operatorname{Ann}(C)$ 上是同构；左边为严格对偶类。故可从 $Q_V\bmod p^b$ 减去一项严格类得 $Q'\in H^1_{\rm old}(V_b)$，使 $\mathrm{loc}_\lambda Q'=0$，且原所有 $\Sigma_0$ 处的局部值保持不变，特别在 $v$ 的阶为 $p^{b-L}$。令 $D_b^0=\ker(D_b\to H^1(k_\lambda,V_b))$。因 $D_b$ 的自由直因子同构于该目标，$D_b^0\simeq C^\vee$，其指数整除 $p^c$。

### 27.2. 第二个素数上真实的有限—奇异残数

用 §25 的实际 CM 环面和 Sah 单射限制到 $M'E[p^\infty]$，$Q'$ 仍是阶至少 $p^{b-L}$ 的 $V_b$ 值同态。取评价有此阶的元素，再取其 $p^c$ 次，则所有 $D_b^0$ 的真实同态评价为零，$Q'$ 的评价阶至少 $p^{b-L-c}$。在独立 $W_b$ 轴同时令 $P_W$ 的评价为单位。此独立性在整层可核：两轴所切的有限阿贝尔 $p$ 扩张的共同商一方面由同一驯环面元素以 $W$ 值数乘，另一方面以 $V$ 值数乘；选择两值之差为单位的元素即杀共同商。$W$ 的像模 $p$ 全满使它在 $A$ 中全满。新增第一条射线本原 $p$ 子扩张的任何非平凡子域均分歧于 $\lambda$，而前述分点及所有旧类在 $\lambda$ 未分歧，故亦可分裂该射线。取有限正规包后施 Chebotarev，得不同于 $\lambda,\bar\lambda$ 的有理分裂好素理想 $\mathfrak q$（固定其上方 Frobenius 代表），满足上列要求且分裂原有限数据与 $E[p^b]$。

在旧开集同时加 $\lambda,\mathfrak q$。Gysin 的 $\mathfrak q$ 列在模去 $\lambda$ 列后为零，因为其对偶恰限制到 $D_b^0$ 的评价。这也在剩余层成立：$D_1$ 中在 $\lambda$ 为零的核恰是 $D_b^0[p]$，由 §25 的整局部单射与严格条件。于是 $H^2_{++}(W_b)$ 是以 $C$ 为核映满两条真实残数线 $A^2$ 的扩张，右端自由故整分裂。同时 $H^1_{++}(W_b)$ 在旧 $H^1_{\rm old}(W_b)$ 外增加一条自由奇异线。其在 $\mathfrak q$ 的实际残数是单位：新两列 Gysin 中第一列单射，第二列属于其像，故关系模投向第二坐标为同构。可选择该线生成元 $x_*$。它在 $\lambda$ 可能也有残数。

取真水平群环的方幂零商 $S=A[X,Y]/(X^2,Y^2)$，在 $p$ 轴取 §26 的中心 $T=0$。真实开复形仍由 §24.1 给同一平滑 Robert 行列式基。取与两条真实残数相容的 Smith 基，常数枢轴为 $p^{e_i}$，$\sum_i e_i=c$，零块为两行三列。增广核末三自由列可选为两条可整提升的旧类及 $x_*$，其中一条旧类取 $P_W$，另一条在 $\lambda$ 的评价模 $p$ 为单位。子式须同时取全部常数枢轴，故原类准确落于 $XYH^1_{++}(W_b)$ 的系数像，单一顶级系数 $Y_b$ 由 $H^0$ 消失唯一确定。省掉 $x_*$ 的子式在两个未分歧旧列上取两行实际水平 Bockstein。在 $\lambda$ 行只剩 $X\,\mathrm{ev}_\lambda$，在 $\mathfrak q$ 行只剩 $Y\,\mathrm{ev}_{\mathfrak q}$，各有真实驯定向单位。$P_W$ 在前者为零、在后者为单位。故此子式为 $p^c uXY$，$u\in A^\times$。其余可贡献子式的输出是旧类，均在 $\mathfrak q$ 未分歧。由 $x_*$ 的真实残数，
$$
 \partial_{\mathfrak q}Y_b=p^c u'\qquad (u'\in A^\times).
$$
这里使用二素的原完整源，未除 $p^c$；$X,Y$ 是不同实际射线方向，不出现 $2!$。

### 27.3. 固定普通位内的完整读数

对 $Y_b\cup Q'$ 在 $K$ 用全域 Tate 互反。$\lambda$ 处 $Q'$ 整零。在 $\mathfrak q$，$Q'$ 未分歧，$E[p^b]$ 全分裂，故当地不变量是上式真实驯残数与 $\mathrm{ev}_{\mathfrak q}Q'$ 的完美一维配对，阶至少 $p^{b-L-2c}>1$。其余好素两项均未分歧；原坏素上 $Q'$ 等于固定 Mordell 有限 Kummer，其 $p$ 分量为零（原有限 Tamagawa 与约化挠例外已排）。另一个 $p$ 位及复位如 §27.1。于是
$$
 \mathrm{inv}_{v}\bigl((\mathrm{loc}_{v}Y_b)\cup\kappa_b(Q_V)\bigr)
 =-\mathrm{inv}_{\mathfrak q}\bigl((\mathrm{loc}_{\mathfrak q}Y_b)\cup
                                      (\mathrm{loc}_{\mathfrak q}Q')\bigr)
 \ne0.
$$
$Q'$ 只用作全域证明；左边可一直使用预选的真实同一 $Q_V$。$b$、两个辅助素、水平离散对数及取向构成有限证书。反向若 $s_E\ge4$，§26 的 §26.2 下界使任意两个这样的方幂零方向上完整原类为零；故此读数也为零。原两曲线秩恰二及奇偶性给出：通常 $\Sha(E/\mathbb Q)[p^\infty]$ 有限，等价于某个双水平原源在唯一普通位 $v$ 的上述有限读数非零。对判据中的任意实际二素，要求源落于顶级系数像才取 $Y_b$；本构造已整证该条件。上式是真正的有限系数 cup，不需先把有理 $\exp^*$ 除以 $p$ 或忽略 $Q_V$ 的有限深度。

## 28. 双水平普通读者的整半局部 Coleman 公式与一个有限代数和

承 §27.1–27.3，固定真实原物理曲线、$v=\pi$、$W=T_\pi^{-1}(1)$ 和 $1069$。取 $A=\mathbb Z/p^b$，两个不同好素理想 $\lambda=(l),\mathfrak q=(k)$，均分裂原有限射线及 $E[p^b]$，并避另一素的共轭与原导子。可取本原生成元 $l,k\equiv1\bmod f$，或始终保 $\psi(\lambda),\psi(\mathfrak q)$；这两个真正 Frobenius 在所选嵌入都是 $1\bmod p^b$。以下不要求 $s_E=2$ 来形成或计算有限和。$V_f$ 是 R1078 §2.2 的原 $m^{-1}\sum_t\varepsilon(t)\psi_{T_t,m}$ 乘法张量，$m=1068$，$G=D\log V_f$，$D$ 对实际物理微分。为不反复写相同周期亦可用固定 $\theta$ 把全部对象一起搬至 $E_1$；$\theta$ 与 $D$ 的尺度始终为整单位。$G$ 是一个固定有理函数，极在完整不变的原 $f$ 标，$G(O)=0$ 是原正秩的精确底 CW₁ 消失。

### 28.1. 非分歧辅助射线的整一次读者

令 $H=H_\lambda\times H_{\mathfrak q}$ 为两实射线的 $p$-Sylow；其在 $\pi$ 处不分歧。半局部整数环 $B=\prod_{\mathfrak P|\pi}\mathcal O_{F_{\mathfrak P}}$ 是实际有限 $H$-Galois étale 代数，每个 $F_{\mathfrak P}/\mathbb Q_p$ 非分歧。

具体的下降在使用当地自由性以前进行。在含全部 $f,\lambda,\mathfrak q$ 标记的非分歧分裂域，先对每个 $h\in H$ 形成下节所示张量的整和
$$
 U_h(Z)=\sum_{([u],[v'])\mapsto h}
 V_f\big([u]R_\lambda+[v']R_{\mathfrak q}+[\alpha]Z\big).
$$
系数为乘法张量，所写的和是乘法单位群上的加法记号。原 $V_f$ 在物理模型上由实际射线作用 $a/\varepsilon(a)$ 保持其完整除子及 $O$ 规范，故其系数在原基域；在 $E_1$ 帧则用已在 $\Phi=\mathbb Q_p$ 内选定的 $\theta$。固定大 $p$ 外，完整有限标记域至其 $H$ 商的核 $J'$ 阶素于 $p$：类数一、CRT、$\mu_6$、固定 $f$ 因子与可能的六次模型因子都已计入，各辅助残余乘法群的全部 $p$ 部正是 $H_i$。$J'$ 逐个置换上述和内的标记，固定 $V_f$、$\alpha\in\mathbb Z_p^\times$ 与 $h$。所以这些整单位张量先下降到 $B$；用张量不变量描述时只有 $|J'|$ 的素于 $p$ 除法，实际源的标签和仍全取，未按轨平均。原 $\beta$ 未分歧塔若有 $p$ 次数，另在原全本原范数中处理，不列入 $J'$。在已经下降的 $F_{\mathfrak P}$ 内其剩余度只有 $p^a$，因此普通未分歧字符的剩余 Frobenius 是 $\bar\beta^{p^a}=\bar\beta\ne1$，$V$ 的对偶形式惯性不因非分歧基变换而变。原 CB18 的未分歧 $H^1$ 消失同样用 $\bar\beta^{p^a}-1$ 为单位，不除 $\beta$ 塔的次数。有限 $p'$ 层如有 $\bar\beta^{[F':\Phi]}=1$，只在其中枚举、相加单个坐标；以下自由模、无 $p$ 挠、整同构均不在该完整标记域断言。

记 $\sigma$ 为每分量上的算术 Frobenius。在真实 $\pi$-LT 范数单位上，正确的方程与各层点评为
$$
  \mathcal N F=\sigma F,\qquad u_j=(\sigma^{-j}F)(P_j),\qquad [\pi]P_{j+1}=P_j.
$$
这里 $\phi(x)=[\pi]x$，$\phi(\mathcal N F)=\mathrm{Norm}_{B[[x]]/\phi B[[x]]}F$；必要时投实际 $e_\tau$，不把 $F_{\mathfrak P}$ 当一个具有新剩余基数的 LT 基域。上述积分 Coleman 比较可直接由有限自由范数证：对兼容单位 $u_j$，先在相应 $\pi^j$ 分多项式上提升 $\sigma^j u_j$ 至系数为 $\mathcal O_{F_{\mathfrak P}}$ 的整单位幂级数。从第 $j$ 层沿 $\sigma^{-1}\mathcal N$ 反推各低层，恢复这些层的规定值。单位幂级数在逐系数 $\mathfrak m$-进拓扑紧，取逐层子列逆极限得到同一个插值；两个插值之比减一若非零，按 Weierstrass 准备在开单位盘中仅有有限个零，故唯一，继而范数方程也由插值唯一性成立。具体可等价先对每个 $n$ 造同时插 $1,\ldots,n$ 层的单位：从任意第 $m\gg n$ 层提升 $F_m$，取 $(\sigma^{-1}\mathcal N)^{m-n}F_m$。它在第 $n$ 层准确；与其相邻的范数迭代之比属于 $1+p^{m-n}B[[x]]$，因模 $p$ 时 $\mathcal N F\equiv\sigma F$，且 $\mathcal N(1+p^r h)\in1+p^{r+1}B[[x]]$ 对 $r\ge1$。后式由相对乘法迹模 $p$ 为零及行列式展开。令 $m\to\infty$ 并用范数连续性即可同时得全部低层，无需不同分多项式互素。

沿 R1078 §2.1 与 T14，中心剩余 $H^0,H^2$ 均零，故真实局部模在 $\mathbb Z_p[H][[T_\pi]]$ 自由秩一并精确基变换。亦可先在剩余闭点用同一二项完美复形，消单位微分后只剩一次的一自由项。$\mathrm{CW}_1(F)=(D\log F)(O)$ 对实际逆 Tate 扭的 $\Gamma_\pi$ 平凡；$H$ 则置换 $B$ 的分量并作用于其整数。在 $T_\pi=0$，该映射是整的 $H$-模同构到 $B$。其满性可直接核：在一个非分歧分量取剩余正规基生成元 $d$ 提升至整数环，对种子 $1+dx$ 迭代 $\sigma^{-1}\mathcal N$，其收敛极限满足范数方程，$\mathrm{CW}_1\equiv d\bmod p$，其余分量取 $1$。真实 $e_\tau$ 保一次导，逆 Tate 扭和真实物理参数只作单位尺度。$\operatorname{Tr}(d)\not\equiv0$，因为正规基的和非零；各 $H$ 共轭在 $B/p$ 张满。故两侧原秩一自由 $\mathbb Z_p[H]$ 模由 Nakayama 同构。特别没有除可能为 $p$ 的未分歧度数。把 $B$ 忠实平坦扩至一个足以分裂 $B$ 的非分歧整数环，固定一个几何嵌入 $\iota$ 并按所有嵌入排列为完全正则 $H$ 标列；$b\mapsto\sum_{h\in H}\iota(h(b))[h]^{-1}$ 是这个排列。选择相反的全体标签会同时倒转两个离散对数。

### 28.2. 原两素数的素类标签及所有单位

写 $R_\lambda,R_{\mathfrak q}$ 为 CRT 在 $1/(flk)$ 中给出的实际两本原点，于同一周期 $\Pi$ 的 $E_1$ 帧分别可取 $[(fk)^{-1}]\Pi/l$ 与 $[(fl)^{-1}]\Pi/k$。分点上的逆元在相应有限剩余环中取。原 $f$ 标的 $lk$ 因子以 $t\mapsto lk t$ 重标回 $V_f$，给 $\varepsilon(lk)$；按本节取法它为一。在真 $\pi$ 塔，野坐标还乘 $\alpha=(flk)^{-1}\in\mathbb Z_p^\times$。固定 $u\in(\mathcal O/\lambda)^\times,v'\in(\mathcal O/\mathfrak q)^\times$ 后，未平滑局部函数是
$$
  V_f\big([u]R_\lambda+[v']R_{\mathfrak q}+[\alpha]Z\big).
$$
所有标记素于 $p$，互素的非零辅助分量使 $Z=O$ 不撞原 $f$ 零极。因此在该点的形式开盘上得到整单位的幂级数张量；取 $e_\tau$ 后乘性常数无贡献。$\pi^{-j}$ 在两辅助分点上的移动恰为 $\sigma^{-j}$，对于 $V_f$ 中原 $f$ 的移动以其真实 $\varepsilon(\pi)=1$ 重标；这是 §28.1 的 Frobenius 修正。由 $[\pi]_*V_f=V_f$，范数方程在正规化常数或 $e_\tau$ 后成立。平滑的 $c=1069$ 在两辅助分量上也同时乘 $c$；它们未必满足 $c\equiv1\bmod\lambda\mathfrak q$。按 §2.2 的原 Miller 等式，对两个辅助标签同步重标，平滑成为 $c^2-c[g_c]$ 连同辅助 $[c]$ 的真实置换，增广 $c^2-c$ 为单位；不能逐标把未置换的 $c$ 项提走。$\beta$ 的全本原范数用 $[\beta]_*V_f=V_f$ 同样同步移动两标签，在原群环给全 Euler，其增广 $1-\beta^{-1}$ 为单位。原 $1/6$、$\varepsilon(p)^j$、实际 $\theta$ 与 $\alpha$ 的单位尺度依 §2.2。正负原导子各自取 $f$；若跨支比较再保该节 $2^{-1}[g_2]^{-1}$ 与共同父标的原负号。上述各置换在 $H$ 上是单位群元素；未进入 $H$ 的全部 $p'$ 标签在每一个对应纤维实际加总。

去掉这些已明的可逆群环**整体**后，§28.1 的读者就是在完整标签上放
$$
 \sum_{u,v'}G([u]R_\lambda+[v']R_{\mathfrak q})\,
              [u]_{H_\lambda}^{-1}[v']_{H_{\mathfrak q}}^{-1}.
$$
这是真正 $B$ 的全嵌入读数，在固定非分歧分裂环里可直接求和。$\ell_\lambda(u),\ell_{\mathfrak q}(v')\in A$ 表相对所选真实循环生成元的离散对数；因 $p^b\mid |H_i|$，在 $X^2=Y^2=0$ 时逆标签准确为 $1-\ell_\lambda(u)X$ 与 $1-\ell_{\mathfrak q}(v')Y$。单位从整个环转为其增广之前，有如下原恒等：
$$
 \sum_{v'\ne0}G(P+[v']R_{\mathfrak q})
       = k\, G([k]P)-G(P).
$$
这是全 $[k]$ 范数的微分再减零分支；若采用其它生成元须在前项乘 $\varepsilon(k)^{-1}$。在 $P=O$，此值为零；另一素同理。分别在 $P=[u]R_\lambda$ 求总和及其 $\ell_\lambda$ 加权和时，按 $u\mapsto ku$ 换标，附出的常数 $\ell_\lambda(k)$ 乘 $\sum_{u\ne0}G([u]R_\lambda)=0$，余项乘 $k-1\equiv0\bmod p^b$。交换两素得另一条纯一次和也为零。于是原半局部读者在整 $S$ 中确只剩 $XY$ 项，且整个平滑/Euler/CRT 单位只乘其增广。设
$$
 \mathcal K_{\lambda,\mathfrak q,b}=
  \sum_{u,v'\ne0}\ell_\lambda(u)\ell_{\mathfrak q}(v')\,
                   G([u]R_\lambda+[v']R_{\mathfrak q})\pmod {p^b}.
$$
该式无遗漏的有限 $p'$ 轨、除子或第二个 Tate 因子。由于 $XY$ 为终级、$H$ 在其上作用平凡，Frobenius 置换如实给 $\sigma\mathcal K=\mathcal K$，故结果落 $A$；不要求个别标记为 $\mathbb F_p$ 有理。两普通嵌入若交换，一律共轭全部输入。

当 $s_E=2$，选 §27.1–27.3 的 $(b,\lambda,\mathfrak q)$，真正有限 cup 非零使 $\mathrm{loc}_\pi Y_b\ne0$，§28.1 的整同构迫 $\mathcal K_{\lambda,\mathfrak q,b}\ne0$。反之若此有限代数和非零，实际完整源非零，而 $s_E\ge4$ 时两素方幂零群环由 §26.2 整为零。故通常全 $\Sha[p^\infty]$ 有限等价于至少一组这样的 $\mathcal K$ 非零；证明一个具体非零值本身，无需以 Selmer 维数为输入。当前仍欠无穷研究素数的非零证明。
