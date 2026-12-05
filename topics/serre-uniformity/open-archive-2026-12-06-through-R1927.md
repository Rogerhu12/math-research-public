# Serre 一致性：尚未完成的原问题

## 全局剩余缺口（Astra-serre-c19f8e22-20261205）

令 $\mathcal J_p$ 为 $X_{\rm ns}^{+}(p)$ 上非尖、非 CM 有理点的 $j$ 值。主目标是 $\{p>37:\mathcal J_p\ne\varnothing\}$ 有限。以下与既有 O0–O6 同时保留；[完整量词、证明及来源](notes/2026-12-04-global-gap-audit.md)。

- **变化数据的全局控制仍缺。** R1331 的阈值依赖固定的二挠域 $k$ 和立方类 $[c]$；四条 Mordell 列并未覆盖变化的 $(k,[c])$。O0–O6 不是已证穷尽全部异常点的有限划分。
- **O1/O4 的指定完整总值仍缺。** 需排除同一 $\delta\in\mathbf F_p$ 使每条实际输入都有 $N_i+\delta D_i=0$。R1809 的整一次 $p$ 返回、R1807 的六列式均已登记，但完整 GH、临界、双上尾、正 $p$ 补和非主理想条件不能删。
- **O2 的全素数命题仍缺。** 同指标 $B_p(G_d)=Z^p$ 的十一角条件尚未排除共同零；此外需处理独立的大素数 $r,p$ 的 $B_r(G_d)=Z^p$。即使此分支闭合，上一项变化数据问题仍在。
- **O6 的检测素数仍缺。** 应用扭不变的 $T_q(j)=|a_q(E'_q)|$，其中 $E'_q$ 为真正有好约化的局部二次扭。需统一得到 $q\ne p$、$q<p^2/4$、$\varepsilon(q)=-1$、$T_q(j)>0$。原模型好素数可被二次扭移出任意有限窗；R6/R7 已给更强的有限局部模仿障碍。

前会话 R1811–R1886 保留并细化上述全局量词；没有登记主目标已经完成。接续时先核新的论证真正减少哪项缺口。

[R1927](results/R1927-original-denominator-squareclass-law-and-integral-entanglement.md)：p≡1mod4的全部原异常，j=A/B^p、r为B平方自由核、s=−sgn(j−1728)时，实际χ=δ₂ε=χ_sr且|A−1728B^p|=du²。共同根号仅由r模4决定；整j落两个固定负号扭，q≡1mod4的商域分歧素必q=a²+4p²n²。 r≡3mod4的两种实符号都已接R1923；整j的同域/镜像余支及r≡1mod4、超界r仍需独立排除。

[R1926](results/R1926-original-CM-contact-integral-norm-and-full-multiplicity-bound.md)：同一原反型商有挠投影时，Gaussian真接触素的完整重数之和为O(p²logp)。Q有理Hecke迹、全尖整性、Z[j]范数首项及原形式积分给逐素幂界；互补层扩到所有p的奇正赋值，并对δ₂=1/χ₋₄给一个无条件Gaussian主型筛。 变化大导子、共同负根号及未入CM接触集的素仍可存在；全j高度和全部p的排除继续。

[R1925](results/R1925-original-first-crossed-coefficient-and-exact-central-vanishing.md)：原正标签b_h,1对全大p恒零；负标签r₋>0⇔b_h,2=0⇔真实L(f₋χ₋p,2)=0，且b_h′,1随之自动零。真整数首位同余、同一端点、Wald同平方类的偶赋值及亚凸界支付系数等价；Burungale–Tian任意p的CM逆定理加原Selmer夹含支付类群反向。 原浅支必要条件现在为b_h′,2=0或负标签中央零；所得两个正密度素数集上b_h,2真非零。没有全大p中央非零或正标签剩余单系数非零，全部E覆盖仍缺。

[R1924](results/R1924-original-CM-endpoint-and-Robert-two-layer-integral-elimination.md)：同一原非中央I₂精确等于原六p挠点纵坐标惯性槽乘单位，指定p位赋值相同；与同一Robert真单位p²整格联立，单位行列式给rε≥2⇒B_h∈p²、B_{h+e}∈p、B_{h+2e}整。正标签另有35B_h/p²+84B_{h+e}/p+40B_{h+2e}=0(modp)。 原最大raw格在R1922负标签消失时仍须满足此正标签条件；尚缺独立非零，不能把h′或另一p位当作同一端点重复计数。

[R1923](results/R1923-original-even-and-p-ramified-conductors-and-two-fixed-sign-exclusions.md)：原实际χ=δ₂ε及互补δ₂覆盖，分别在准确共同正根数支上，非整异常都迫去p导子D₀>c p²/log⁴p，允许偶导和p分歧。取消到Steinberg时恢复全部p系数；互补偶主系列亦逐型支付。故δ₂=1或χ₋₄的全部原异常在大p时必j整，不限立方类或原分子支撑。 表中相反根数、变化超界D₀和所有整j仍需独立输入；互补δ₂=χ₋₃的原自动中央零也未改变。

[R1922](results/R1922-original-fixed-weight-four-prime-twist-density-and-negative-class-exclusion.md)：对固定级108权四f₋，在p≡11、23(mod24)中分别存在正自然密度Frobenius集，真实L(f₋χ₋p,2)非零，故充分大时原r₋=0。固定良种子、逐处Wald模型、保角色半权筛和完整整Hecke迹保证同一原对象；正标签和全部异常点仍未排。 R1912原浅支在这些素数上仍可取r₊>0；R1915最大raw格则迫r₊≥2及R1918第三位。不能把正密度改成全大p，亦不能由此宣布任何全局异常素数投影有限。


[R1921](results/R1921-original-nonintegral-exclusion-small-imaginary-conductor-all-principal-types.md)：原χ=二挠符号·Cartan商号若为奇导虚二次且p∤D，则大p的原非整异常必D>c p²/log⁴p。逐奇主系列的准确一次矩给每型一个真秩零商；同一原q、同一尖点上的整轨道格迫uψe全零，与显式两点单位矩阵元矛盾。 这是该导子子区的真实排除，无分母大小前提；D尚可随原E无界，其他符号/分歧和整j保留。原χ同时落在R1920范围时，剩余大导子带仍有原分母上界。

[R1920](results/R1920-actual-double-negative-newspace-central-moment-and-denominator-bound.md)：对每个奇导虚二次χ且p∤D，D≤c p⁴/log⁴p时，准确4p²-new、W₄=Wp²=−空间中有真实中央非零形式。2-sign投影、奇项Gauss完成及1/(p+1)旧空间扣除给主项4π/3；若χ来自原非整异常，则R1919分母整除实际适用。 原χ尚未被迫落在该符号、互素与导子范围；有上界的只是分母，不是全部j高度或异常p。

[R1919](results/R1919-original-nonintegral-denominator-divisibility-and-all-anti-packet-ranks.md)：对每个原非整j异常点，任一4p²双负新型的原差点投影为零，就迫真实分母b整除仅依赖p及有限型的Dπ^(2p)，并有log b<2p⁴log(2p³)。超界则全部反型商都有真非挠像和中央零；未排全部商共同零。 原固定尖点整格方法已有登记；新量词覆盖全部原非整点及任一反型型。还需在同一实际χ上支付足够的中央非零，或给原分母/分子独立约束。

[R1918](results/R1918-original-CM-parity-integral-Coleman-depth-and-third-digit.md)：Johansson–Newton真实中央Selmer奇偶使同一Coleman整矩阵增加一位；原Kato两整坐标在(p,X)^(r+δ)，非中央真非零I₂的指定p位赋值≥r+δ。最大raw格的正标签分支因而迫第三位及明确真整数模p²条件；未证该和非零。 此处真正输入为原中央有限结构与同一整矩阵；正标签的Fricke对称在第一非自动位只给恒等，尚需同一整数和的独立非零。未扩大浅三次覆盖。

[R1917](results/R1917-original-nonintegral-sign-twist-Prym-and-non-CM-newquotients.md)：对每个原非整j异常点，以实际χ=二挠符号·Cartan商号的二次扭，构造真实非挠反型Prym点；准确新水平4p²、W₄=Wp²=−的全部因子均非CM，至少一因子的标准二扭L中央值为零。p∤condχ时共同根数逐地已算；未证这些实际扭统一秩零，整支不在本条。 实际非挠现已覆盖全部非整原曲线；仍需同一原χ上排相应中心零或给独立算术矛盾，不能以泛扭非零代原扭非零。

[R1916](results/R1916-original-strict-CM-classes-and-fixed-weight-four-central-vanishing.md)：原指定严格类，经固定权四CM形式的真实Iwasawa余子式及局部整regulator，迫真实二次−p扭中央零；亚凸小于p²与奇偶额外位完成全大p蕴含。负标签根号正，正标签中央自动零；另给同一原类的非中央非零代数整数在指定p位至少r次可除。未得统一非零或全部E覆盖。 下一真实门为正标签非中央整值的指定p进上界，或负标签正根号中央非零；两处仍只给必要条件，两个全异常素数投影继续开放。

[R1915](results/R1915-original-maximal-MW-lattice-and-two-CM-class-directions.md)：原浅三次最大raw MW格，经真实fι前向整嵌入，与完整Tate的循环上同调格矛盾；迫负号指定普通类群非零，或正号至少两个独立剩余方向。后一支原Robert单位分量为真单位整格的p²倍；循环最小格与原覆盖缺口保留。 此项加强s=1和其他最大格分支所需类群重数，尚无这些原指定部的统一秩上界；未把负号分支或s=0、s=2的循环小格排掉。

[R1914](results/R1914-original-denominator-neighbor-fields-and-unit-residue-dichotomy.md)：同一原单惰分母上，纯p邻域单位剩余余维d=1时，原定向N是唯一二阶射线分支；d≥2时由原余循环改p方向给全部分支的真实O/p²射线商。自由辅助q的d=1正密度另证，未将其代作原分母，尚无实际数据的统一排除。 需要原曲线的独立条件来排实际标记分支；d≥2的改角构造已经说明仅加二阶射类检验不能提供该排除。

[R1913](results/R1913-original-six-p-crossed-Robert-coefficients.md)：同一六 $p$ Robert 单位的指定普通类群角色非零，恰等价于两条固定有理函数系数的交叉同时零。自反射、局部 $p$ 次幂核全部高层及两个系数嵌入均已付清；Euler 形式保完整整窗，尚未排原交叉共同零。 原浅三次迫 $(b_{h,1},b_{h',2})$ 或 $(b_{h,2},b_{h',1})$ 为零；独立非零必须在同一单位、导子及正确交叉标记上支付。

[R1912](results/R1912-original-shallow-cubic-strict-CM-class-group-gate.md)：原浅三次的实际 MW 三维与真正 CM Selmer 奇偶性，经完整七阶 Tate 滤过及两种真扭，迫两个由 $p$ 指定的六 $p$ 射线角色之一有非零普通类群；同一显式 Robert 单位的该角色分量因此为全局 $p$ 次幂。未证这两个指定分量必非零，未扩大至全部异常曲线。 所需独立输入已固定为同一 Robert 单位在两角色上的非零；其它单位、另一导子或只在特征零非挠均不能代替。

[R1910](results/R1910-original-norm-seven-unit-and-oriented-CM-collision-relation.md)：原七核给真全局单位；由同一个原 Hilbert 配对及二倍比较，得到两个 CM 域的同范数整数与两条 Lucas 同余。双碰撞还须满足同分母的第三短窗目标，所有 Wieferich/Lucas 零支保留；尚未证明全部原同余不能同时成立。 各列只用自身同指标素数，固定有限坏支撑明确列出；全大素数排零、独立 $(r,p)$ 与全部曲线覆盖仍缺。

[R1911](results/R1911-original-oriented-denominator-inertia-and-upper-unit-residue-test.md)：原完整双深余循环在真实分母处的退出惯性已精确；浅单惰分母迫整个定向上层的指定单位剩余为p次幂。下层该型类群为零且p∥q+1时，上层普通类群恰O/p、射线类群恰O/p²，保实际G作用；尚未证明原数据必违反这些值。 指定N上一个真实非p幂剩余单位即可排除该候选；没有该见证的跨原数据存在定理，整支与所有其他分母类型仍需覆盖。

[R1909](results/R1909-original-nonsemisimple-Tate-lattice-and-global-CM-Kummer-truncation.md)：真实完整Tate格在W[q]/qH(q²)上自由秩二；one-p映射的泛Tate尺度已付。原全部raw MW除法迫Kummer在conductor商中全局为零，得到指定最优θ-Heegner点的p/p²可除表；s=2最大格无条件迫p²可除。未证该原点统一非可除。 同一个原q_C关系同时经完整paired包运输；仅指定本位，原最小格非对齐支仍只迫p可除。继续原θ点或指定全局群的独立非零输入。

[R1908](results/R1908-original-CM-character-quotient-and-two-actual-local-point-reads.md)：原整个m部的最大CM特征商已精确分支；s=2原点经本原BT商和真实负前驱的两CM局部读数恰张成pW/p²，指定非CM点类仍为p²阶。最小格对齐由原负前驱的指定数字判定，未给全局CM指数上界。 负前驱仅为局部点；原全局除法须经完整Tate格和实际最优CM商继续。

[R1907](results/R1907-original-four-CM-short-window-and-complete-beta-tail.md)：原四CM的同一K_p给无除p的约p/6短窗；固定k₀的绝对常数保留。完整beta有理式与原多项式之间的全部3k−1个尾极已明确，原二挠平移不保持尾零集，不能由完整beta值直接排原双碰撞。 尚需原两短窗全大素数不能同零；原三个必要零、独立(r,p)及全部E覆盖仍在。

[R1906](results/R1906-original-full-type-anticyclotomic-character-and-denominator-support-test.md)：所有原p本位类型及全局指数1/3都给双深反圆分p主角色；p导子恰p^(2h)，实际Tate位惯性恰p^(2h−t_q)，有限虚单位系统精确判环类角色可解。给任意固定有限分母支撑造无限不合格K；但h=1时一个可自由选的辅助q总能修复抽象系统，甚至保任意固定分点层全裂。原实际分母仍是必需输入。若反圆分塔无扭且p|h_K，则实际候选须h=1、j非整且有t_q=1；类数素于p时固定支撑系统可自动。未排任何大p的全部数据。

[R1905](results/R1905-original-shallow-cubic-Hecke-localization-and-exact-CM-index.md)：原浅三次剩余 Hecke 极大理想的全部系数共轭均被 Savitt 真惯性类型锁回 V_m；全部泛特征回到原较小 deck，得 W⊗Â_m=Bχ。该极大理想上仅一个全歧三次 p 本位，原无权 CM 商的整个 m 部恰为 R1904 表；s=2 时指定点类的阶准确 p²。其余极大理想及全局指数仍未控制。仍限R1857同一充分大p浅三次原点假设，不能把本处上界当作所有p位上界。

[R1904](results/R1904-original-unweighted-CM-Hecke-order-and-unsaturated-Mordell-Weil-quotients.md)：全部原最小无权 CM 迹在指定本位恰生成原 Hecke 序 Bψ；证明用真实算术 Lie 格及较小 deck 的自由秩一性。浅三次未整闭包商有精确两种窗口：s=1 迫原无权商 p 秩至少二，s=2 迫指定点类阶被 p² 整除；极大黏合指定坐标也有精确格。仍无全局指数上界。前提仍是真正 X₁(Q) 原盘点，并未推广到所有异常 j。

[R1903](results/R1903-original-double-depth-cocycle-capitulation-and-Stark-root-unit-norm.md)：原双深环类指定因子 N 上有全局真实 O/p^(2h) 余循环及普通类群满商；理想延拓准确读出 p^(2h−1)κ，故 κ 检出的原类在该层不投降。忠实单位范数指数等于该投降核，迫原 Stark 单位的 p 根属于上层真单位范数格。条件仅针对指定 N；没有全素数失败定理。p|h_K 的情况亦适用；主目标的两个素数投影仍开放。

[R1902](results/R1902-original-four-CM-collision-Hecke-carrier-and-weighted-Cartier-boundary.md)：原四 CM 列的两个碰撞坐标是指定 Γ₁(36) 尖形式的真 T_p 首槽；清极后准确需 Hasse³，商落在四个固定权二十形式中。三级 eta 字典锁住源半点，完整 T_d 在下降 CM 邻点引入新极；双碰撞的有权 Cartier 迹为 −dlog v，但该权尚未由原允许输入支付。未证两坐标全素数同时零不可能。各 d 使用自身 p；原三个必要零、独立 (r,p) 与全 E 覆盖仍须另付。

[真实3p联合像的Runge核验](notes/2026-12-05-actual-three-p-entanglement-has-one-arithmetic-cusp-orbit.md)：原整 j、p≡1 mod12 的真实模3p联合像也只有一个算术尖点轨道：Goursat共同商至多一条二次纠缠，其p端只能是ε_p；目标向量的反射稳定子修正纠缠。添三水平仍不支付通常Runge严格不等式。此为已核路线边界，不作为新的异常素数排除。

[首层 Heisenberg 独立性核验](notes/2026-12-05-first-unramified-W-already-forces-Heisenberg.md)：已核首个原未分歧、p全裂的二维 W 商本身就能经 Poitou–Tate 和反变 idèle 中心校正提升为非交换二步 p 商；类数素于p时直接为阶p³的Heisenberg群。该候选门不独立，不再作为新增排除。更深的单位/解析约束仍未支付。

[R1901](results/R1901-original-double-depth-ring-class-splitting-and-ideal-power-test.md)原整 j、p≡1 mod12 的射影矩阵 Cartan 坐标模 p^(2h) 是真角色，迫导子 p^(2h) 的整个环类正合列分裂。理想 p^r 次幂须满足准确反变单位同余；若反圆分本位指数 a>0，普通 p 类群须有阶 p^(a+2h−1) 循环商。每个 p 可显式造无限多个不合格二次域，仍未排该 p 的全部域。此项新增野层条件，a=0及类数素于p的分支仍在，不能将无限域排除误写为素数投影有限。

[R1900](results/R1900-original-nonCM-closed-point-trace-and-unipotent-orbits.md)原非 CM 闭点在其 j 域的射影模 p 像若含阶 p 元，则完整最小有理迹在指定活跃非 CM 简单商无挠像中消失；等价于相对点次数被 p 整除。证明保原全配对分支、真实 cuspidal projector 与 B_im，再由一次重数回原 C；不排 degree-one 有理点。该结果只减少能贡献原有理无挠像的高次闭点类型，未支付原有理点排除。

[R1899](results/R1899-all-original-CM-traces-integrality-and-actual-CM-index.md)全部原 CM 最小无权有理迹在原非 CM 简单商均为 β 的各 p 位整倍数；异 CM 域迹精确为零，同域 p 正导子迹挠。完整 toric 重数一、原坏处 1/4 单位及好处轨道次数给真实有理 p 整对应，故实际 [H_im:H_CM] 也满足 R1897 的负系数行列式下界，浅三次 vπz=4 迫 p² 整除。所需分母因此必须由 CM 子群之外的真实点补入；尚未控制其全局指数，也未排实际有理盘点。

[R1898](results/R1898-original-projective-division-tower-and-minimal-anticyclotomic-base.md)整 j、p≡1 mod12 的原全部射影 pⁿ 除法域，在 p 位与导子 pⁿ 环类域精确相同；于是得到处处未分歧、p 全分裂的三维开 pro-p 商，有限层次数 p^(3n+O(1)) 且导出长度无界。所需底可缩至原 P₁K⁻∞，是 H∞ 内含 P₁ 并吸收全本位塔的唯一最小底；仍无排除此商的统一定理。常数依赖原 E,p；没有误用圆分塔或有限 CM 基域的最大群定理。

[R1897](results/R1897-original-rational-disc-Mordell-Weil-coefficients-and-required-index.md)在真正 X₁(Q) 原盘点上，原简单商的 MW 系数属于同一 F₀；全原有理点的归一化对数整性给系数格下界，实际点达到。浅三次 vπz=3、4 分别迫真实原像指数被 p^f、p^(2f) 整除，允许非极大 order；只有本位整闭包有精确指数等式。尚无原像指数的统一上界。此项要求真实 X₁ 有理提升，未证明全体异常 j 均满足。

[R1896](results/R1896-original-four-CM-oriented-collision-and-fixed-series-criterion.md)原 D_Q 的真实符号由二挠互反显式固定，D_Q=0 恰为指定二次式整除首一 L_p。原不变微分递推、Jacobi 加法与 Lagrange 给固定幂级数的两个余式坐标；末端 h_n/p 有完整有限域求和，保原三个必要零。尚无两坐标共同非零定理。四个 c 各自处理；此项仍不涵盖独立 (r,p) 或全部变化 E。

[R1895](results/R1895-original-high-relations-on-actual-whole-inputs-exact-depth.md)原 J_h 在实际整 whole 上经任一原行提升所取值的理想恰 p^(2+⌈d/3⌉)W；以同一个 LT 关系乘原惰性 Frobenius 迹及显式整 whole 达到。d≥5 的第三位全自动零，最早第五位；不能把商类 W₂ 的第三位差当作合法输入矛盾。

[R1894](results/R1894-original-deep-period-elimination-and-three-complete-coordinates.md)在 d≥5 的真实浅三次分支，以原 H 的唯一近根 μ²=M 代 A，误差乘 U₋ 已在 p²O；完整原 N+δD 等价于三个明确坐标。选根由原第一周期符号确定，全部 GH、正 p 返回和同一 δ 均保留；未证明三式必不合。

[R1893](results/R1893-integral-lawful-good-twists-abstract-Selmer-multiplicities-and-height-gate.md)证明整 j 的实际 E/K 为 lawful good，全部扩域及二扭根数均正，故不存在该路线所需的负根数测试。真实深度内的有限 Selmer 群抽象偶重数不独立于首层与 Cassels 配对；仍须指定类和局部条件。非整分母迫 h_F/p→∞，已有同源估计仅给相容下界方向，没有上界。两个异常素数投影继续开放。

[R1892](results/R1892-rational-Kummer-curves-with-nonzero-evaluation-need-p-divisible-class.md)排除用本原或算术亏格≤p²的有理参数曲线获得原乘积的非零 Brauer 求值；任一成功像必须在几何 NS 中被p整除且算术亏格≥p²+1。此为十九条实际零曲线的交数约束，不是对所有有理曲线或有理点的排除，原两侧点共同局部实现仍缺。

[R1891](results/R1891-original-graph-Kummer-Brauer-depth-drop-and-global-pullback-cancellation.md)已算原图商自身的全部 p 主 Brauer 商：恰 p^(h−1)，原乘积为p^h；原阶p类拉回全曲面恒零。h=1时图商无任何非恒 p 主类，不能把 R1888 实际点与 R1890 乘积类混用。图商几何格不在 Várilly-Alvarado–Viray 的乘积族；该文固定素数界也不付变化 p。此入口已核清，仍须独立全局输入。

[R1890](results/R1890-original-twist-Kummer-Brauer-depth-and-actual-toric-Selmer-difference.md)已识别原 ε 扭 Kummer 的 p 主 Brauer 阶与全部地方求值：整性下沿真实深度保持 Selmer 条件，非整时有实际点生成 toric 差。模 p 整性运输已属 R301，不重复计入。现在仍缺同一有理扭曲上两侧点在唯一分母位同时给非零 cup 的全局定理；互反恰禁止其发生。整支 n=1 及全部变化 E 均仍在。

[R1889](results/R1889-all-ordinary-bitangent-contacts-nontorsion-and-orbit-rank.md)已证明所有原普通双切的指定接触差非挠，每个非有理完整共轭轨道的秩至少二；一般接触点不在三次域合成的困难已处理。剩下的是指定接触子群在原 p 图下的饱和/连接类，不能由无限阶、轨道秩或纯二挠等式推出。

[R1888](results/R1888-original-rational-Kummer-pencil-and-matched-quadratic-twists.md)已将原图的两份非零匹配类实现在 Q 上的共同有理二扭，并可相继取独立二次角色，任意有限地方同时 p^a 可除。它清除了 R1886 见证的变化四次基域量词，原 E 的见证域可取双二次；仍没有跨 E,p 排除这种配对的算术定理。个别无分歧分点类对一般 E 亦可构造，不能单独当异常矛盾。全局缺口另见 [GAPS](GAPS.md)。

[R1887](results/R1887-original-cubic-compositum-torsion-and-bitangent-hyperflex-exclusion.md)已排整个原四挠参数族，确定异常 E 及原 quartic Jacobian 在全部三次域合成上的挠群恰为二挠。27条非有理双切均普通；其接触点一般在所在线域的二次扩张，尚不能由本条直接断言全体接触差非挠或其 p 连接类非零。该真实点限制未关闭整或非整 j 的任一全局缺口。

[983四原标记一次探针](notes/2026-12-04-original-Jp-983-probe.md)：**DONE，不重跑或扩样**。两套原式一致，四个J值全非零，实际平方支自动恒等的猜测被否定；全充分大素数目标仍待。

R1857–R1886 的逐条接点连同此前档案入口，逐字保留于 [至 R1901 开放问题档案](open-archive-2026-12-05-through-R1901.md)。下列原门与永久边界照留。

## 仍须支付的原门与旧输入

### O0：固定S及实际β

[R1745](results/R1745-original-Legendre-CM-Cartier-differences-and-explicit-real-test.md)在原Legendre–Jacobi三次盖证明H=cLB^N P及全部SS留数在Fp，含j=0两标记。唯一S=J/H、S′=(H⁻²−1)/B消掉所有内极；q_i=t_i^(p+1)使公共简单极乘子差在指定s至少p阶，有限部也精确消。三条实际Cartier差只余M_i(s)/q_i(s)−M₅₅(s)，M_i=N_i+(sI_i(1)−I_i(1−s))/B、N_i=Pol∞(P_i log(1−1/u))；全部分母<p。共轭两行再给真实Fp差M₂₅−M₅₂及完整beta有限和，原指定B(s)满足固定CM三次式。未证这条实差或三差必不同时零，强τ_Q与原whole条件另保。

[新探针已完成](notes/2026-12-01-three-cartier-readers-finite-probe.md)：43素数全部换位SS无三差共同零；p191,d163的实差确零，另两差非零。仅有限证据，联合三差排零仍OPEN。

[R1742](results/R1742-original-three-CM-reciprocal-carries-by-the-full-p-isogeny-trace-and-Cartier.md)把四固定CM域的原三倒数carry接到同一组真实p+1同源邻点：full-six的Hecke零迹、二核交换与实际CM局部单位轨给T_L=ζT₀、v(T₀)=1/(p+1)，只余原差微分第p槽。Legendre KS/H²的绝对Cartier读数精确消掉共同物理周期；原三标记给44、55、25、52四个指定原函数，三carry全零等价于M_i(s)=q_i(s)M₅₅(s)，i=25,52,44，s^p=1−s。属四Fermat商的四映射给固定等源：三差零只付唯一长度二挠抬升存在；等于原CM抬升另须τ(Q)=0。全部指定零支保留，不以任意SS点替原点；不推广四d至全部非CM。

R1663–1671的原未除Robert系统、全部Pfaffian/行列式公式、strict类群的全层与同一辅助q的留一端均已登记。浅s3/4中原Selmer维数由固定S各导数读出；深s≥5的η有真全层strict条件，ordinary切换须保有限线和可除部分。辅助存在不能代原S端点非零，c₀、调节子、中心L正赋值/精确零及固定S全盲支保留。

R1620原P_F不可p²除及原有向r_i=3m_i a_i只在所列范围给定位；R1632四β至多一零，R1695只在R1686完整假设的同指标全负支排单β_F零。原两Möbius点和1722的四维饱和都是原对象输入，仍需接指定全局局部矛盾。反向/正向扭字符及L交域不能混同。

### O1：实际whole与共同有理下一位

R1682真α/相容Honda及完整CM两余锁ℓ=(β_src A◇³)^−1∈Zp modp²、ℓbar=−3A₁⁶，原N_lit=N_y+u_ℓw₀D且u_ℓ∈Fp。原下一位应由同一个δ同时支付所有N_i+δD_i；D_i零必须N_i零。1681二次未歧下降不自动升级有理下降；1676两个pure校准只锁实际相位。

R1674实际第二whole含四个原周期及c_hLȷv、ηL³ȷv；l0<t且c_h∈p才有其所列独立性，其余原支保留。R1672真实M_sat对应的母/前驱组合，J=f⁵/h²(B₁A₁h+B₀χ⁻¹D(r))与固定H⁻³前缀保持；手算31证非恒零不排指定根。R1718完整Smith可达性控制哪些pure真正升p²，不能跳过。

R1662/64/66的负参考U_p/p、同节点全高度二相位、三CM/SS双极和唯一∞槽只给原普通/负商，actualΩ的补偿必须保。R1655/57修正M(1)=χw(1)^p可零，弱高度24d+82≥k尚需whole到全弱测试箭头。R1650/53母Gram可以全零；平方Hecke母的单射不排指定I。r†仅保P2，所有P3、两个自由高槽、外Frob和原两jet均保持。

### O4：完整共链和末非包含

R1673真ZΩ=Z₀(B)+b²Z₂(B)保所有SS原函数高尾与三CM常数；完整总收缩为τ(DT̃)/p−B★(T)+A★(ZΩ)，只在原I中整体除p。R1668负κ_pol修正同时改测试和导数；ambient对照G†=bX^(n−1)有单位却不在V_M，不能替指定whole。

R1651原Bockstein合成−K◇(C★+pD★)，D★保所有SS值/导数，C★保同尖有限cusp行和三个CM相位；先全和可除p再除。R1642的critical真实1/4、top5/2和完整上尾J，R1636的低普通分子、真实full-Weil高Γ、加法carry、inactive及共源首p，只在完整导数商内才删共同项。

R1635原极像E_M及CM旗ω_h准确给I/pI≅E_M*；最终门为ω_(n−1)|E_M不在低行span。R1630全P/p²的真实亚纯cusp和1630/1622的ordinary负商实现保持，ambient极单射、原Q_P非零极、AS类非零均未支付该限定末行。R1608全Čech、两个CM接口、cusp和整trace保全部外系数而不添σ。

### O2/O3/O5

O2/O3全good-mask、真实CM α/同源尺度、低forcing、Euler/Bernoulli零因子和共同twist纤维保持。p1019、K₂/K₈、3511、1093诸零支不删；h3十六域8788/run46212590954已付，h4仅(1012,43)候选不称存在。O5 R907原artifact404仍不可从摘要重构，需真正可访问原输入。

## 已付输入及永久边界

所有原探针DONE不重跑：新扭迹run46398975769的p131/t9为Jnat93/Jtw114；自然三临界run46390444755的D/p0保。Gaussian run46379813958含p1019旧解(204,724,460)；PL run46371323045至743止，743真Fp点已否一般互素。旧59/71/83全Cartier、full47八CM、4513whole及41–47窗均DONE；所有脚本/source/job/hash详各outcome与逐字前态。

O2/O3全good-mask、真实CM α/同源尺度、低forcing、Euler/Bernoulli零因子及共同twist纤维保持；p1019/K₂/K₈/3511/1093保。h3十六域8788/run46212590954已付，h4仅(1012,43)不称存在。O5 R907artifact404不据摘要重造；O6须导子无关q<p²/4、εq=−1、a_q≠0。

R1485只排四平移j，原B₁=1不能套非整EDS；R1412¼+¾预算满、R1415高度7/6不足。外Selmer/Sha不代中间全球门，JKP/Zhang立方CM排支撤回不恢复。bareψ/Robert/Heis自动式不添障碍；所有τ0/c1/调节子/Bernoulli/Wieferich/本位全零及固定m与增长m区别保留。


## 接续

O1继续同一完整r、原两尖、全P3/P2、actual whole与指定u_d，沿1727完整真核trace继续原whole与1730同一移动盘；O2消费大r的饱和格及原β，1726/1728均已终核单推；global消费1724全部非CM的原W类群商与实际单位，沿旧登记去重。四个或随动辅助类须保各自扭字符。子问题完成即接下一原门，不以局部类存在、密度零或有限窗替全部E的最终结论。
