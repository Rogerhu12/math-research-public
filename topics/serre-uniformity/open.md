# Serre 一致性：尚未完成的原问题

## 全局剩余缺口（Astra-serre-c6b3cebf-20261204）

令 $\mathcal J_p$ 为 $X_{\rm ns}^{+}(p)$ 上非尖、非 CM 有理点的 $j$ 值。主目标是 $\{p>37:\mathcal J_p\ne\varnothing\}$ 有限。以下与既有 O0–O6 同时保留；[完整量词、证明及来源](notes/2026-12-04-global-gap-audit.md)。

- **变化数据的全局控制仍缺。** R1331 的阈值依赖固定的二挠域 $k$ 和立方类 $[c]$；四条 Mordell 列并未覆盖变化的 $(k,[c])$。O0–O6 不是已证穷尽全部异常点的有限划分。
- **O1/O4 的指定完整总值仍缺。** 需排除同一 $\delta\in\mathbf F_p$ 使每条实际输入都有 $N_i+\delta D_i=0$。R1809 的整一次 $p$ 返回、R1807 的六列式均已登记，但完整 GH、临界、双上尾、正 $p$ 补和非主理想条件不能删。
- **O2 的全素数命题仍缺。** 同指标 $B_p(G_d)=Z^p$ 的十一角条件尚未排除共同零；此外需处理独立的大素数 $r,p$ 的 $B_r(G_d)=Z^p$。即使此分支闭合，上一项变化数据问题仍在。
- **O6 的检测素数仍缺。** 应用扭不变的 $T_q(j)=|a_q(E'_q)|$，其中 $E'_q$ 为真正有好约化的局部二次扭。需统一得到 $q\ne p$、$q<p^2/4$、$\varepsilon(q)=-1$、$T_q(j)>0$。原模型好素数可被二次扭移出任意有限窗；R6/R7 已给更强的有限局部模仿障碍。

最近 R1809/R1810 改进的是限定分支内的计算，并未关闭上述全局量词。接续时先核新的论证真正减少哪项缺口。


[R1815](results/R1815-original-variable-Cartan-field-and-exact-integral-twist-conductor.md)给全部整j的支撑界；p≡1 mod12时实际Cartan域决定一次扭N=D²或4D²，并得p≤2D。旧v₂(D)2排除不重复，小D及R1子族已有界；变化D/R仍无绝对上界，下一接真正线性Cartan标记和变化域的CM参考。

[R1814](results/R1814-original-low-Hecke-eigenfield-integral-splitting-and-gluing.md)将余一正低斜率域在原I中整地分离；低域位于非主处时非极大投影仅t3/4且序W+π²O_K，极大t≥3时序O_K×_κW。低域落主处、t2极大边界及全斜率≥1支仍保留。分类尚未与原指定Hecke谱矛盾，继续真实Hecke平移及完整第二位。

[R1813](results/R1813-original-growing-complementary-Hilbert-angles-and-four-point-shallow-ratios.md)将原互补必要角扩为全部8≤j≤κlogp/loglogp，保同一H_*与双回返；四原点的互补浅比不同值数趋∞。尚缺的是式(10)真q阶平移、式(11)原高卷积与固定除子项的校准总和不相容；浅比并非要求彼此相同，不把无界基数当矛盾。只覆盖四固定r=p分支，独立r,p和变化全局数据继续开放。

[R1812](results/R1812-original-arithmetic-orbits-of-nonprincipal-Hecke-heads.md)由真实算术下降排d₊2下唯一二次剩余域的非主处。余零的两处一次因子保留：r_M=n时两个真实负乘子张满两处socle特征线，但这与共同首根仍相容，尚须原同一δ的完整下一位；不把首层独立当新非零值。

[R1811](results/R1811-original-nonprincipal-period-head-rank-defect-and-Hecke-slope-budget.md)将共同首根在真实I/pI上的秩界扣去每个非主头的剩余次数；余一时全部小于1的特征值赋值只能同为1−1/t，余零时完整两周期乘积各自可除p。非主头须同时满足同一δ的两个完整读数；尚缺原指定Hecke谱或下一位的不相容性，主I支、全部G★与正p补仍保。

[R1810](results/R1810-original-global-tame-parameter-exact-Cartier-kernel-and-fixed-trace.md)以原八分歧点和真正a_λ≡[λ] modp²、≡1 mod8(p+1)构造全域P，保完整μ_{p²−1}到q²；P=X+uX^q+vX^{q(p+1)−p}的全部角变化逐槽相消，第一角边界由同Δ₁消。双Cartier无全纯余项，原D_b支撑固定且P值零；所有极纤维的逆像求和经真实同源迹改为八固定点核。泛点W(Z)^{1/p}先严格相消成有理函数再施Cartier，原标记/逆Frobenius/末槽均保。实际窗只删A_T的p与q+p−1两槽；没有据运输或留数断定四c共同零已排。

[R1809](results/R1809-original-integral-divided-inert-Hecke-operator-and-the-common-second-layer-trace-kernel.md)完整W非普通格L使原C_p/p整定；真尖相位由全部good交换与q²本原性锁定，返回恰−q(1+pd₁)，保even单位修正。原全部whole均有整pure的q前像，故(9a)以一次pN真实槽读取同一Ny；整核/余核各一条CM、其余2n个Smith因子为单位。fixed-P可提升支只保实际L₂(aqY)及全正p补，非主/无该行仍用真整前驱。第二高度的CM正则部准确为−R/(3P₀²P)−logG−τ；与1755二层整迹合成R(1+θ)核，两个完整GH/critical/两同号upper全保，尚未证指定总值非零。

[R1808](results/R1808-original-Coleman-norm-all-eleven-unit-angles-and-double-Cartier.md)原有向W_c沿[−p]的真实Coleman范数以固定六挠参考校准；Newton无限迹逐项给整估值，j=p先归一再读三层AH，所有费马商和两次返回完整相消。原六角与五互补角共用一个H_*=(c−Φ(c))/p=hτ(P_*)及同一实际X盘的双Cartier微分；两相邻互补斜率的单位组合消H_*，得(10)的全剩余条件与一个原整数算术条件。保末槽q(p+1)−1、外系数/双逆Frobenius和真实r，不换全域p次本原；尚未证四指定点全素不相容。

[R1807](results/R1807-original-all-height-derivatives-and-the-complete-Gross-Hopkins-rows-from-simple-Cartier-inputs.md)由1805的双Cartier与1798真负单极逐点比较，恢复全部SS的实际二次高度导数（含s=0）及canonical两臂；一阶Wronskian、三CM残数与有限对数重构完整物理f₂。CM留数锁λ=−1/3及pF_a=−A₁²，正阶转为全SS的Cauchy矩，六指定列只用前六矩。两个GH整括号的极部提升独立性在同一整数括号内付清，固定有理M首导、critical/两同号upper、全canonical残数及真实positive-p补合为(17)。仍须证某个实际总值非零，不以三角单位或独立矩代替。

[R1806](results/R1806-original-five-complementary-Hilbert-angles-and-unit-common-lift-slope.md)同一W_c/W₁的五个互补权k=p+1−j（j2..6）有明确非零参考浅槽；原全域虚单位在唯一p位的临界Hilbert配对迫各AH整差O_k=0，不需该角色类群消失。完整Appell与双标架给参考常数并保真实kp/e+k返回。实支两相邻互补斜率满足β f′_{p−2}−c f′_{p−1}=1，故H★=βO_{p−2}−cO_{p−1}唯一锁同一算术位；E₂+2cH★和O₁−(1−ρ)H★为纯函数。不是旧纵坐标自配的重复；只给新必要条件，未以单位斜率推四整数值非零。

[R1805](results/R1805-original-full-nonordinary-lattice-and-second-Hasse-residues-for-the-canonical-corrections.md)三个实际权二/p−1/2p系统的分裂素迹比较，先由3处原型付全局不可约，再用两条相反的ordinary线迫D_p真分裂；强Serre同表示降至权二、导子|18，与X₀(18)属零冲突，排全部源的ordinary支撑。一次p对应镜像往返在整核各取p，故全pure恰ker C_{p²}。canonical两J已由真实第二Hasse f₂的全SS/三CM留数2Res(f₂d(T/A))直接确定，无高Fourier未知；原六列无需投CM块。fixed-P与Γ可代同一F[T]，正p补、非主I、全G★/critical/upper仍在，指定总行非零尚开。

原Gaussian反序行确等17β²/800单位，但真实T₂平移同时交换P_O/P_T并有−(y/x)^p/β补项；搬展开中心后canonical log拉回仍是P_T。完整Robert整数权/二商/Weil根运输给两原低角色的(7A+9BZ)/(2κ)、(31A+33BZ+31CZ²)/(8κ)，原整多项式零时这些也自动零。因此裸q⁻¹单位不提供原D的新独立非零条件；该尝试已完整结束，不再只凭反序关系重做。[完整纸证与边界](notes/2026-12-01-gaussian-reversal-unit-and-two-torsion-primitive-boundary.md)。

新χ1-only DONE：run46764075072/job143059975135/sourcef66a433e，22:52:29–41。71/179/191/227的已知奇3/5原lift第一角31/82/77/178全非零，负号同排；全terminal/K(1)/±1及71/179原AH三槽比较通过。167和191另一扭根未算，不称全部额外根全排。[回执/hash](notes/2026-12-01-r1803-first-angle-outcome.md)，不重跑。

[R1804](results/R1804-original-integral-weight-two-p-Hecke-primitive-and-fourth-bad-slot-on-the-CM-residual-block.md)原全六覆盖的V₄商及纯mod2三循环同时保两臂，排通常导数的唯一常数核，故整权2p原函数在完整pure格上真与N·C_N^ret等变；原CM线准确是同标记F_{2p}。在CM剩余整个广义块，分裂素特征限制至G_{Q(ζ6)}，ordinary未歧商与两个非平凡惯性角色冲突。B=C_{p²}有B̄²=B̄，整投影3B²−2B³给canonical Z°=−C_{p⁴}H⁰/p的全部真槽。代回固定P、Γ及whole时保正p补/全G★；块外保φ(T)，六列投影后的秩未假定，指定总值非零尚开。

[R1803](results/R1803-original-first-angle-Dwork-cancellation-sixfold-return-and-exact-multiplication-lift.md)第一奇角的A与δB完整合并后只余原整Dwork对数高前缀；经同一二同源返回R1795的F₆并保Lucas两个截断端。真实[−p]的Ξ_C在全部有限点（含分歧点）正则，全无穷主部给唯一J/K短表；六挠参考锁κ_p，非例外只需模p²的短Cartier窗。实际c的原τ与同一算术位均保，t系数为1不等于两个自由参数。旧RC.6/半点单位为同一约束，不重复当新global源；没有证明四指定点全p非零。

R1797新五p原曲线分类DONE：179/191/227有原曲线非低阶奇3/5根（阶10/96/38），不能猜额外根全在扭支或原支仅低挠。131仅0±1、167额外扭根。四原c全非零，十个新的实际惰(p,d)同指标完幂组合被排；仅有限结论，第一角未计算。[运行与hash](notes/2026-12-01-r1797-signed-real-locus-outcome.md)，不重跑。

[R1802](results/R1802-original-marked-Hecke-first-digits-from-companion-primitives-and-supersingular-interpolation.md)在同一规范pure提升上，整权2p的显式全纯原函数给全部好Hecke矩阵的真实首数字：先合完整对应再整除p，减同一CM端值后于全SS节点插值，保原标记/两臂/外系数。十二真尖积分与直接原函数读取给同一唯一解；模p导数盲常数由exact微分的Cartier零性消去。包含CM的全格只有一个even单位，须在真实whole整权和之后才抵；从而两Γ首位修正O_y可直接计算，正p补在可提升分支回到原fixed-P周期。仍保全部G★、临界/两同号upper与非主I实际lift，未证指定Ny非零。

[R1801](results/R1801-original-signed-translation-waves-Frobenius-carries-and-real-first-angular-boundary.md)原有向二同源曲线P(C)=C⁴−3C²+3的平移给真波动算子；高奇窗A₅=𝓛A₃/12，低B₅保明确Frobenius混合carry。第一角完整第二返回化为整算子A/B/𝒯与真实特化δB，原斜率正是1−旧ρ₀。终深V′=−P^((p−1)/2)ρ^p及V=−Iρ^p+J^p，J由原全部p倍槽唯一锁，未丢积分常项。原四c属于h∈Fp支，71额外奇根在相反扭支；三个奇角与偶2共享同一算术位，指定四点全p共同零仍开。

[R1800](results/R1800-original-six-column-high-band-and-rational-companion-first-digit.md)同一j=2,…,7六个原负单项已足在每个非零几何y分离L、A、D、U；两个固定四列子式以辅助19的整消分母及单首有限商付全p有限例外。真实whole的四列余子输入有L=A=D=0且至少一组U≠0。字面Hasse展开给六个固定Q(u)[y]的M_j，合计J_H/p精确为Σe_j∂uM_j(0,y)，不逐项非法/p、不任配Teich首位。原period正p补、全G★/临界及两同号upper仍留，指定两个总等式是否可同时成立尚开。

R1797新奇角五p输入DONE：47/59/83/107只C=0/±1，71另有17/54及真提升940/4101；该a4由旧even排，故不得猜奇两行本身全p只有低挠。全部原c奇条件非零，适用的六惰组合与旧even同一批；第一角未算、不重跑、不外推。 [回执/hash](notes/2026-12-01-r1797-signed-angular-outcome.md)。

[R1799](results/R1799-original-calibrated-negative-Hecke-retraction-and-whole-companion-digit.md)原负单极核准确是B_C的原反向Cartier像，内点混合项是真Q像的Wronskian。有限全奇槽可取同时保持pure负格和原三CM整总行的左逆，且固定有限盘jet可同时保；真物理数组仅需字面Hasse companion。原整whole图修正恰抵全部J_T项，无须新加反射方程，故1794原非零U高带仍可用。主I给显式式(8)，非主/inactive保给定真饱和lift的式(9)；全G★及Γ₋首digit仍可能补偿，指定非零尚开。

[R1797](results/R1797-original-signed-Mordell-division-units-odd-angular-returns-and-common-arithmetic-lift.md)同一E[p]内唯一二除点给带符号W_c，原四c=3/9/21/231不扩分点域；全有限位支付虚单位，满导子Robert单位付奇角1/3/5与原类群线。真AH在第一角需两次返回，终槽e+p的整合式为h_(e+p)−h_q+h_p/p；奇3/5与原偶2消同一c modp²数字。四固定a的0/2/−1低挠剩余支在全部原p>37排除；其它几何共零及指定四点全p排除仍开。

[R1798](results/R1798-original-negative-simple-pole-Cauchy-kernel-and-paired-whole-reduction.md)由原单极的完整第p槽消去低Hodge卷积及H₀；实际二次高度Wronskian可从≤2p次源恢复。全负源的Cartier Cauchy核显式给出所有非对角项，唯一高对角项在交叉乘积中消去。忠实局部主I分支上保完整整period与正p补，每个反射对只添一条真实whole条件；r_M=n,d₊2及D=0内得到维≥(n−5)/2的几何测试子空间。保原CM端/全G★，未证其Ny非零，也未把固定高带U非零移入新核。

R1795首次五p原角输入已完成：47/59/71/83/107各全Fp共根恰0、2、−1，47三K逐项direct吻合；前三角显式p>37、p∤6da使六原惰组合(59,19/163),(71,19/43),(107,19/163)的同指标完幂真正被排。仅有限结论，[原运行/hash](notes/2026-12-01-r1795-angular-common-roots-outcome.md)，全p仍开。

[R1796](results/R1796-original-third-kind-lift-and-complete-period-Bockstein-at-the-common-root.md)实际ω_Z=Z db/(XA²)扣唯一d(U_Z/A)后只余三类微分；全SS简单槽和三CM端点插值唯一给Z°=P(B)(BJ₊+b²J₋)及规范pure提升Ω°。临界窗外k槽由完整fixed-point ℒ₂(Ω°)/p锁定。I=R时原Hecke周期加CM行λ满足λ̄=J̄且λ|M=0，故Ny=−K̄(J−λ)(Ω°)/p+G★；忠实局部主I可非单位，原≤12p奇槽完整恢复s°并支付两类整图修正。保正p补/全G★/同δ，未证指定值非零，非主I不外推。

[R1795](results/R1795-original-Mordell-division-virtual-units-and-simultaneous-angular-residue-obstructions.md)在原四固定Mordell列r=p≡11 mod12、B_p=Z^p>1上，同一真p分点的U_a=1−a/x(T)有增长窗j=2k的虚单位角；完整Robert单位的浅槽为单位，逐角类群消失并给与U₂的确切全球比例。原LT/Artin–Hasse读数保jp及e+j返回；j=2/4/6用同一U₋₁，消同一Fermat商得K₄(a)−aK₂(a)=K₆(a)−a²K₂(a)=0，另保首行锁定a modp²。两个形式多项式非零不排四个指定a共零，未宣全p排除。

[R1794](results/R1794-original-whole-lift-two-surviving-jets-and-doubled-Lucas-upper-tail.md)原r_M=n,d₊2的非零有理首根上，真实whole平移使物理Z全部非临界读数只余末五槽中的两槽，保固定critical、正p补及参考同步。固定负高带有L=A=A′=0且U≠0的真输入；同一完整G★的首次Lucas回返和upper同号，给G≤d+(9/4)K̄c̄_H𝒫_d−2K̄C_high w₀^(2k)U。左侧实际low仍可能补偿，未排指定根。

[本次完整前态](open-archive-2026-12-01-before-two-whole-jets.md)逐字保存所有旧结论的范围、零支及归档链。以下保当前原门，所有正文与前态条件继续适用。

[R1793](results/R1793-original-composite-Frey-marking-and-maximal-Mordell-denominator-power.md)在原四Mordell列定义完整指数m_u=gcd v_ℓB_u，同一F_r的所有大素幂标记可CRT合并。保留H_p>δlogm的真实射线商，核指数≥m^{3/8}；固定域的Zaman本原二次型界与大H格计数筛去全部scalar条件，再用无序素理想乘积/复格比较得log rad B_r≫log²m_r/log(2+logm_r)。故任意指标u、r=P⁺(u)有m_u≪_d r²loglog(3r)/log²(3r)。ERS小素有限性使全常数不宣有效；不将不同F合模，m=p,r=p仍未排。

[R1792](results/R1792-original-negative-period-weak-Cartier-preimages-and-necessary-whole-pole-order.md)原正到负A_C在指定三CM有极的n+1维弱空间满射，唯一核由真Jacobi两端槽给定；L、Abel、导数和完整高尾U均有同标度显式前驱。Gauss负轴平坦性与Q[y,z,…]/(yz−1)有限证书给全几何y≠0统一接触界。r_M=n,d₊2若真共同下一位存在，含正p补/物理Z/临界的完整low任一延拓、在该限定空间的每个前驱皆有三点极≥3(k−C)。未给实际low更小上界，未据必要界排根。

[R1791](results/R1791-original-seven-CM-shallow-conductors-and-Mordell-power-index-window.md)把1789/90的真射线与全层支撑界扩至七个固定类数一域及同扭标记，完整处理d7非极大序的有理2同源和split 2/3。除原(163,181)全层例外，n=s的原分母满足log den j≫p^s(s logp)²/log(2s logp)。对1336同一F_r与B_r⁶分母，得p^s≪_d r²loglog(3r)/log²(3r)，保原r,p同时充分大量词及任意指标传递；固定域/同标记界有效，裸构造未添数值起点，r=p仍未排。

[R1790](results/R1790-original-smooth-ideals-and-superpolynomial-shallow-Tate-conductor.md)在原n≤s<2n支，d=2n−s、b=d−j+1、f_j=∏_{s≤tℓ<s+j}ℓ；光滑理想与同一指数p^j核的复格计数给log f_j≫B logp·min(B logp,j logp/log(2j logp))，B=b，若slogp≤cp^b可取B=s。常数对D/F/n/s/j统一有效；n=s=1最浅素积超任意固定p幂，中层给d²尺度。原坏素/薄scalar/重复计数/非互素扣除全付，仍允许分母无界，不排整j或s≥2n。

[R1789](results/R1789-original-anticyclotomic-Tate-ray-and-exact-split-trace-depth.md)由给定原p^n标记的Cartan投影得反圆分射线λ：在每个t_ℓ<2n的真Tate位导子恰一阶，像阶p^{(2n−s)_+}，p位全裂。原好分裂迹差最低截断深度恰min(2n,s)；逐主元有精确剩余式，单负素时为min(2n,s+h_q+c_ℓ)。原线性CM分点域与射线域不交给每个实际CM类的精确条件密度；允许p|Dg_D及s=n，多位抵消保留，密度不指定小素。

[R1788](results/R1788-original-adjacent-Robert-trace-coefficients-and-actual-Tate-Artin-support.md)对原bad Gaussian/hex同一Robert横迹读相邻槽Y_D=X_{d−p−1}。Y_D非零以W型真单位、单辅助素杀Cl^W，并由同一Honda/AH本位Artin排M<s；整j全层同源。M<s须两原槽皆零，未称独立；M=s=ν时真最浅Tate位有权剩余和等于非零本位值，至少一处非p次剩余。指数三/多p位/含p范数及原标记全保，双零和一般分母支仍开。

R1787原T₇唯一上升CM链付固定最高带迭代独立；whole两Γ首层系数仅生成单位理想、泛点可逆，完整I/p及p²的rank/双Smith条件保全文与前态，仍不排指定根。

R1786原负period核对任意固定长P¹ jets（含两端/重根）及Abel积分U_a联合满；界仅依D。r_M=n,d₊2共根真pure whole=ker(L,H)，杀D仍独立指定jets/U。G★high=−K◇·3^{2k+1}A₁²w₀^{2k}U/4，完整Ny只迫其余项补偿，正p补/I内总除p保留。

R1783/85原坏Gaussian/hex的Honda首退给指定负权同N非CM伴随，M<ν兼正权；真实AH/CM唯一性/2、3导子保全文，未排两同余皆有。

新47/59/83负special三行已实际DONE：run46725783977/job142923237671，完整负周期与special均rank3，全部3minor gcd1；[全数组/哈希](notes/2026-12-01-special-negative-rank-finite-probe.md)。原配对证明排这三p全d₊≤2，无r_M=n假设；不外推全p。

R1784在原z及独立vpη1下付唯一偶次全歧非CM轨与全部原惰迹首位；s=M/vpη>1不外推，完整原环、尺度与分裂差见正文/前态。


R1782好p给阶p^min(2M,s−M)严格类、primitive长度vp g_D与整j各p^{2n}同除；v1仅M=s/s−1，t=v>0才循环，bad-p/s=M不套，完整原格/周期/联合界保正文。

R1780原special两Abel单射且Γ±系数线性张满，真共同根的I_s内rank与双Smith/Bockstein保全文；此强于仅单位理想，所有正p补/共同δ与活跃因子仍保。

R1781好惰原模次数vp(deg)=vp(g_D)+Σvp(q−εK(q))及平方同除g_DE_D保全文；全部小素/Manin/同源单位已付，bad-p不套ARS，1782再消E_D。

R1778原Baer/Cartan差给整j分裂迹modp^{2n}，含p|Dg_D；同原N及复合惰奇槽付Sturm p^{2n}≤4√B，排R=pR₀/R₀≤p^{1−η}大p支，大R/非整j仍开。

R1777真special核补全部2^v u槽并转置两C±，保全部相位/p倍真零；原J=−dζ pr_sp υ(Γ₊y_P−Γ₋x₀)，companion并原分子，whole先I内/p再加G★。

[本次完整前态](open-archive-2026-12-01-before-smooth-ideal-conductor.md)逐字保全部旧摘要、条件、零支及归档链。

R1775/76真Honda原W首退跳q−eδ−p与Dwork全部根式、同Norm η两槽给好坏惰p∤g_D最高恰s_T，整j同源。hex r1曾留的浅槽已付；β/Teich/多p位和p|g_D/非整浅Tate保全文/前态。

R1771/72原bad-p全射线矩、单辅助素消Clχ与局部整标记已付；hex指数三及不可反除含p范数次数保持，参见1775/76加强后的最高层。

R1773/74原二邻/E₂非零Smith单位及Λ2g/Rg整核已付；r_M=n,d₊2真whole杀D后≥g−3。literal H₁^{2p}、全三次迹及两Γ3反演保全文；不推period平坦或类型整分，1777/80续付C±。

原Ny、G★、正p补及I内整体/p仍未排；环境special不能直接冒作period活跃。

R1769原全ψ_D轨B_D真非零，固定分母后内容g_D控制变化四/六扭同参数例外积；bad扩展及全部零支见1771/72/75/76。

R1770原CM完整广义块rank2h+1≤n、h≤g−1，真Γ3计数排全R单CM DVR；r_M=n,d₊2 whole仍有≥g−3个D核测试，活跃/正p补/Ny未付，原式保全文。

g_D界Gaussian R^1.5log、hex D₁^4/3D₂^5/3log；不同p允许不同F，不给绝对常数，完整尺度及定义保R1769。

R1768原负period核固定D几何jets满评价、界依D，辅助19四槽排r_M=n,d₊1，d₊0本空；共同除子界和全部条件见全文/前态，不外推D~p或排指定根。

R1765–1767固定CM/二扭的真实η、指定mark最高Tate层及四大域仅(163,181)的完整条件保全文与前态；固定参考不冒四/六扭全部，非整s1/变化高类数域仍开。

[本次完整前态](open-archive-2026-12-01-before-joint-CM-fibres.md)逐字保全部旧内容和归档链；这里只缩短重复归档入口，未撤任何量词或零支。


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
