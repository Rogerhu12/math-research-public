# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1538-10e341158756.md](notes/2026-12-08-handoff-before-R1538-10e341158756.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1538：原普通矩内容的准确公分母增长阈值

令固定整导数A_n=D^{n+1}n!a_n/δ，d_n为所有p−1|n的原大split素数的p^{1+vp(n)}乘积，b_n=A_n/d_n⁴。每个研究p处全列b_n整恰等价于原C_p阶至少4，所有其他素数处均整；无条件d_n²|A_n。若h_p<4，公分母在该p的最终指数精确为(4−h_p)(1+floor log_p(N/(p−1)))−vp首系数。因此有限检测集恰给某整指数的多项式增长，无限检测集恰给log D(N)/log N趋于∞；每个检测p的整个通常主部有限。已去除移动水平分母和inert污染，尚须证明这个原公分母确实超多项式。[完整证明](results/R1538-the-exact-denominator-growth-threshold-for-the-original-ordinary-moments.md)。

实际同步：2026-12-09 13:42:11 UTC，Actions run 48315195459 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **10e341158756f2af6c27506b54ffc682d9fcd299**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1539：仅检测原ordinary证书的固定椭圆Hurwitz级数

以原Néron函数J=−y/x定义H_n，实际椭圆伪测度等于Ω_p^{-1}乘经典Bernoulli伪测度加整测度，故仅平tame分支有准确一阶单位极。固定Hecke级数l₅的Dwork方程消掉全部五个Igusa因子；所得H(T)=D_zΣa_n(H_n/n)⁴zⁿ于z=l₅(T)，在每个大ordinary p整恰等价于原C_p∈X⁴。惯性位由真Lubin–Tate尺度和四个(n−1)!证明整条原有理级数无条件整。故每个新增大分母素数都是原曲线整个通常主部有限的证书；复Gevrey阶仍为4，尚须证明这条固定有理级数使用无穷不同分母素数。[完整证明](results/R1539-a-fixed-elliptic-hurwitz-series-detecting-only-original-ordinary-certificates.md)。

实际同步：2026-12-09 13:42:14 UTC，Actions run 48315195459 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **4f35498fd8cac47095ecb9da0cb5e642d7318101**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1538补证：原Hankel矩阵的实际非零、临界高度和普通完整块

对原648点函数区分a_n与n!a_n两套真Hankel。后者在线性大shift由Laguerre Gram及真实Euler余项证明非零；前者由完整理想格Vandermonde给−3m(s+m)log m，恰抵普通半密度的阶乘分母首项。计入全部factorial carries后，逐项四阶content相较二阶带来的总改进仅O(m^{3/2})。更强，m=kp,s=Cp时真大矩阵模p分块公式以两个固定小Hankel给准确阶乘界，k可任意大固定；非trivial角分量不能被原四阶零删除。仍须剩余块的真实相消或另一全局输入。[完整证明](results/R1538-the-exact-denominator-growth-threshold-for-the-original-ordinary-moments.md)。

实际同步：2026-12-09 14:07:53 UTC，Actions run 48320095550 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e80a439b2bde47c47455f548e915780b66bca87c**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1539补证：真实五维顶形式群、原微分作用与Borel首分母

显式双覆盖Y→(P¹)^5的顶乘法形式上同调给L_Y(T)=Σd_m⁵T^m/m，d_{6j+1}=binom(3j,j)225^j，与原Néron log逐项校准，并与Hecke l₅在两种约化型均严格整同参。D₁⋯D₅的真实线性heat作用在全部好位整，准确产生四重平滑原H；它不是derivation，参数的秩5超几何方程也不冒充H的方程。有限部给固定K=−675/(xy)与准确非零平支augmentation。四次Borel虽改善复增长，在每个大ordinary p的p+4次已有准确−5赋值，普通半径恰p^{-5/(p−1)}；复格σ²清极另含未代数化的weight5周期。故仍须对原四次除法证明新增分母素数无穷。[完整证明](results/R1539-a-fixed-elliptic-hurwitz-series-detecting-only-original-ordinary-certificates.md)。

实际同步：2026-12-09 14:07:56 UTC，Actions run 48320095550 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **d29969437809369ddbf002fb0cf601b8ba8dcb2a**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1540：全部普通层原质量的同一固定椭圆函数

对原G的connected→étale完整Fourier计算，保留π^h∈kerη、全部旧标及两种Weil兼容选择，得到μ(a+p^h Z_p)=barπ^{-h}F([90]^{-1}[a]Q_h)，F为同一固定有理函数。除每dyad O(√X)个普通素数之外，所有h的每个非零原质量均为单位；有限平坦加法张量恰一个零Smith因子，真Néron Taylor矩阵模p亏恰1。第一层另有≫p^{1/3}个非零tame谱分量。完整原平支仍是全部Teich轨的和，augmentation恰零；质量单位及互补分支多不等于原二阶非零。[完整证明](results/R1540-one-fixed-elliptic-function-for-all-original-ordinary-residue-masses.md)。

实际同步：2026-12-09 14:07:58 UTC，Actions run 48320095550 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **c9d15709d9c2909a9de6c1dad6260aa3461920e0**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1541：整个通常主部无限强制的原Heisenberg层

用固定E225伴随模及其Tate twist的Diamond–Flach–Guo定理，在全部大inert p同时排除α²及其对偶的finite Selmer。原严格MW线x切出的X_n/V_n保持唯一标记；若通常Sha余秩b>0，则以同一x及b−1列真实strict lift给兼容、处处未分歧且旧位与p全裂的Heisenberg_d(O/p^n)。其中心准确给S_n⊗_{G_n,α²}I_x Cl(X_n)↠S_n^{b−1}，而基底V_n的同平方字符类群商为零。基域随n增长，inhomogeneous中心不受基底伴随消失直接排除。仍需无穷研究p上这条真实augmentation类群商的独立上界。[完整证明](results/R1541-the-marked-heisenberg-layer-forced-by-an-infinite-usual-primary-group.md)。

实际同步：2026-12-09 14:08:01 UTC，Actions run 48320095550 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **db0e8ecddb534e27bd93ec22308a56907a1656a6**；相对前次已读提交，根 README 与本课题 README diff 均为空。
