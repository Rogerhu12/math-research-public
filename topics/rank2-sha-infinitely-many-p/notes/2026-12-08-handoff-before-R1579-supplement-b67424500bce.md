# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1579-c23ea729584c.md](notes/2026-12-08-handoff-before-R1579-c23ea729584c.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1579：Both ordinary localizations of the fixed elliptic K2 class at 31

同一648旧标固定Ξ在31的第二ordinary regulator经connected-kernel真范数下降及W₂Fermat digit全19440项计算为unit；第一处已unit。全部惯性辅助p群层的两行P、Q皆群环unit，实际cup反Brauer行整满并split Kummer localization。底层同系数z_K∪η_K=−Q_K[v0]∪ν_a在每一p^a深本原；仍须控制不同的原BarT系数，未推出通常Sha上界。[完整证明](results/R1579-the-two-ordinary-localizations-of-the-fixed-elliptic-k2-class-and-the-original-elliptic-obstruction.md)。

实际同步：2026-12-10 07:04:39 UTC，Actions run 48492529300 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **c23ea729584c4b2401856a3cf80def93ddb3cb68**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## root继续审计

216号登记run 48492529300/job 148966696284的完整日志已由root读取；R1578固定层发布c23ea729584c4b2401856a3cf80def93ddb3cb68，R1579双ordinary类发布fb32f29d9c3b1d0c1cf764f0782dc24222512b2c。07:25 connector限流后退避并切回原生部分克隆；完整推导继续。下列四源已逐段审计：共同分母保真实reference；tame支撑用e子网格转native；原Kato符号的新增旧素检测先Cor到K；joint signed CRT保全部mixed消失与near-pole。主目标仍未完成，继续惯性外素及严格全局容量、原同系数cup上界。

实际同步：2026-12-10 07:28:43 UTC，root在原生部分克隆 /tmp/rank2-sha-root-0730 执行 git pull --rebase origin main，已读 **f7f92dc02c033c44dd0bf6f560a16c57c104b4d5**；根 README 与课题 README 的blob仍分别为b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb，相对已读版本diff均为空。

### R1576补证：One common denominator and simultaneous approximants to the actual Hankel entries

原未旋转norm N² shell全部角的最小共同分母满足log D_N≪N²P_N√(loglog N/log N)，3/2密度上筛保全部split外素。原CV/VV两真实旧tensor、角幂−n/2及反演给同一有理比值同时逼h_n(C)/h_n(V)，精度h_p+1+v_p n−Σ_{q≠p}v_p(q+1)。未除的整矩阵有共用行列分母；原entrywise reference分子仍保留，未偷作quadratic容量界。[完整证明](results/R1576-the-fixed-torus-spectrum-and-the-original-central-euler-product.md)。

实际同步：2026-12-10 07:29:19 UTC，Actions run 48496026533 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **3ab98a517a1feed789d32b130d82f28f0ff31264**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1578补证：Tame central values exclude large split primes from every original Hankel ideal

存在绝对ε=10^−5，充分大split q若gcd(L,q−1)≤q^ε，则真实J_m(L)在q对全部m均为零。完整tame子群folded AFE配截断mollifier得实际目标非零中心，物理reference只需branch非恒零；原anti-diagonal可连同其中心零所致更强pole及inner-ball误差一并处理。以e=(q−1)/g的原子网格转回native Le，合固定h给split容量对L的固定幂上界。惯性部分及更小全局界未付。[完整证明](results/R1578-the-tree-capacity-and-the-first-active-layers-of-the-physical-hankel-measure.md)。

实际同步：2026-12-10 07:29:22 UTC，Actions run 48496026533 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7745b8f4976cc7ef466856a5f540e0ce178903be**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1579补证：The original elliptic cup from two marked CM specializations of Kato's zeta element

opposite单位时，原648旧标Robert单位在全Tate塔的逆Soulé specialization整生成η；norm-compatible Steinberg符号{v0,u_n}以同原BarT系数全深给b_p[v0]∪η。两个axis partial norms无p损，精确等于同一Kato smoothed Siegel-unit zeta在同Weil组件两组CM标记的差；相对整数cohomology给实际广义Jacobian除子Kummer配对。7、13检测严格先Cor回K再用原系数local H⁰消失，不假设M_n上的Pic注入。[完整证明](results/R1579-the-two-ordinary-localizations-of-the-fixed-elliptic-k2-class-and-the-original-elliptic-obstruction.md)。

实际同步：2026-12-10 07:29:25 UTC，Actions run 48496026533 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **2ab04962da8eb348df1f120be0c2faeb63c1d31f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1578补证：One finite torus quotient retaining all physical signed faces

原完整quaternion shell的kernel CRT标签给固定K上的整A/B，除全部含even principal分量的mixed cyclotomic因子后度<∏(p^{2h}+p)/(p+1)、B(1)=±∏(p+1)，Mahler不增；多变量真整除给bounded h时log coefficient norm=O_h(log N)。各p-face全部原odd primitive值精确；cross=0得G−F_p∈Ψ_hΛ，所有logarithmic moments同时模p^h，无随阶数阶乘损；cross>0在Hurwitz序列付h−cross。近simple pole和代表元高度仍保留。[完整证明](results/R1578-the-tree-capacity-and-the-first-active-layers-of-the-physical-hankel-measure.md)。

实际同步：2026-12-10 07:29:28 UTC，Actions run 48496026533 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **81458ab19ede1d658956c771b859c76084f7c8db**；相对前次已读提交，根 README 与本课题 README diff 均为空。
