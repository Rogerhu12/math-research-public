# 同一可见精确闭族的剩余缺口

题目仍开放。验收对象是连通闭曲面上的**一个固定度量和一个连续的完整嵌入族**。本页记录能够接入这一目标的当前估计。R582 以前的逐路线区间、参数约定、证明与输入链接已按原字节保存在[前一版 GAPS](https://github.com/Rogerhu12/math-research-public/blob/52b1600f4a0177159c166e1f8e4209b3cab02c39/topics/visible-flex-exact-nearby/GAPS.md)，blob `8135f8b7bb49904f9e5e1ab3c96947a3b31a15ee`，42658 字节。题目的数量与正则性要求见[README](README.md)。

## 哪些结论已经落在同一个场上

下表中 \(P_m\) 保留物理角 \(\cos(3j\theta)\) 的 \(0\le j\le m\)，每一条方程在连续经向变量上成立。负带波算子的输入、输出另用两端真实特征角和相应半阶权。有限材料角投影与这些端口之间需要转换。

| 真实场 | 同场已证 | 还须完成 |
|---|---|---|
| R590 的 \(P_{46}\) 非线性零，同一负带内部壳和旋数 | R591 在此解给出 \(.69252788056<b<.70718570481\)，全整数主弦乘 \(j\) 大于 .5714555。R592 给同场两条解析特征坐标。完整负带传播在 \(j\ge262144\) 与 \(j\le46\) 之间的双向半阶权范数小于 \(2\times10^{-43}\)；所有二阶及以上中央作用在 \(J=2^{30}\) 小于 .00375。定向首作用的非恒部分小于 6.593767，完整反行及波形误差在 \(J=2^{42}\) 小于 .061722。R593 真正帽图与 R594 的同场五组比较给完整混合高逆小于 4.979874。其有限边框有至多 36,657 个非负频率，其中低头 20,480 个。[完整同点匹配压缩](results/R594-the-infinite-matching-compression-at-the-forty-seven-mode-rotation-root.md)。完整剩余材料方程（含两极口）在 \(H^1\) 对偶范数中小于 \(1.800\times10^{-11}\)。[全角余源](notes/2026-12-08-e68bc6c3-R590-full-angular-crossing.md) · [同场中央传播](notes/2026-12-08-e68bc6c3-R590-complete-negative-wave.md) · [定向首作用](notes/2026-12-08-e68bc6c3-R590-real-first-direction.md) · [反行变化与极图门](notes/2026-12-08-e68bc6c3-R590-first-wave-variation.md) · [解析标签](results/R592-analytic-characteristic-coordinates-at-the-forty-seven-mode-rotation-root.md) | 在紧支输出截断下，连续经向材料头 0…46 的逆小于 401766，同一输出的光学高逆小于 5.674752。负带标量体经此低块回传小于 1.608×10⁻¹⁴。内截面 355 个材料高度和 355 个共法可从独立有限光学坐标精确重建，重建因子小于 1.000000006。还须验证该场 36,657 个幅值的完整有限 Schur 补，含正帽、其余有限方向、高块回传、外列及规范，并把实际余源移入强非线性像。[同一输出的两个逆](notes/2026-12-08-e68bc6c3-R594-compact-output.md) · [负带双向体配对](notes/2026-12-08-e68bc6c3-R594-negative-jacobian-bridge.md) · [内部截面与有限 Schur 矩阵](notes/2026-12-08-e68bc6c3-R594-interior-port-gram.md) |
| R596 的有限宽正领匹配解，\(P_{46}=0,\rho=\alpha\) | 原极口全角 Cauchy 匹配，完整材料弱余小于 \(1.804\times10^{-11}\)。[参数及同场包含](notes/2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md)给此点真实端图和紧支输出的光学高逆小于 5.674752。加 \(\xi\) 与规定旋数均值后，整个 47 模连续经向块、\(\eta,\kappa\)、两帽和规范已闭；其[旋数 Schur 主元](notes/2026-12-08-e68bc6c3-R596-complete-meridional-phase-column.md)大于每单位 \(\xi\) 的 .00052853 cycles。 | [实际 36,657 个幅值](notes/2026-12-08-e68bc6c3-R596-finite-principal-preconditioner.md)仍需在同一左右试场中计完整有限/无限双向反馈及对旋数行的贡献。物质内截面的[有符号局部径泡逆](notes/2026-12-08-e68bc6c3-R596-signed-bubble-inverse.md)已给两向残差小于 \(2.963\times10^{-6}\)，两翼全径拼接、实际余源到强范数像的闭合与固定握区连续族仍待完成。 |
| R580 的 \(P_{24}\) 非线性零，负带内部温和壳 \(d_1\) | 两个原始正帽的投影边值、两规范和真实旋数 \(\alpha=(-1114+3\sqrt3)/1693\) 同时成立。 \(\lvert\xi\rvert<2.482509\,10^{-7}\)，场与两参数的乘积范数小于 \(4.505093\,10^{-11}\)。R579 的 \(.69235791178<b<.70735567359\) 给出全整数主对角弦长乘 \(j\) 大于 .5714555。R582 给同两端真解析标签及三阶导数。R583 给整帽 Frobenius 图。R584 的[全分层匹配估计](notes/2026-12-07-e68bc6c3-R580-layered-comparison.md)从 16,384 起用十二个阈值、五个普通投影，2⁴² 起另保例外投影。完整两帽、真实双向传播与全部中转给压缩逆小于 4.995921。另一种保留 43,864 个幅值的压缩逆小于 4.086425。 | 还须消去至多 29,392 个角频率幅值组成的有限边框。其低头从连续经向材料投影转到真实两端口时，需要计入北原始帽伴随及其余频率的双向反馈。须针对这一点核对全余源与非线性闭零半径。 |
| R556 的 \(P_3\) 非线性零，同一旋数 | \(.62474060<b<.77497298\)，全整数主弦乘 \(j\) 大于 .1464809701。R557 的两真帽、R561 标签、R566 同一负带的完整传播给出七带压缩逆小于 12；一组非均匀切口以 28672 起算，保留的有限边框至多 62225 个非负频率。R573 给真实中央两端口全部远频块。 | 实际有限 Schur 补还须计已经消去的无限高块对它的反馈。已有连续径向材料头、指定入射的有限弱匹配矩阵和远频泄漏可作输入。须在同一个方程与试验空间中消去整个剩余边框，或证明可容当前余源的有限维度数及外部正则估计。 |
| R571 的 \(P_{15}\) 固定正领宽度 \(2^{-15}\) 解，\(b=.7,\rho=\alpha\) | 两条正领与原极帽全角 \(C^2\) 匹配，原始口等于自然口。完整 \(E_{24}\) 材料径向线性逆小于 64921.163。R569/R572 及固定宽推论给同场 Fredholm 和可选物理控制列。原冻结列下完整场力 \(H^1{}^*\) 小于 \(4.448\,10^{-9}\)，两个切口余为零。 | 用于锁 \(b\) 的附加负壳宽度 \(\delta\) 按存在性选定。频率 \(j\asymp\delta^{-3/2}\) 开始分辨该壳，须处理全部过渡频率才能继承一个指定的有效截止。还可直接定价有限余核的约化方程。改变辅助列、删规范时须把原非零 \(\kappa\) 环带源按残差符号加回。 |

当前依据分别见 [R579](results/R579-the-signed-physical-phase-at-the-unshelled-twenty-five-mode-zero.md)、[R580](results/R580-the-prescribed-physical-rotation-at-a-twenty-five-mode-meridional-zero.md)、[R582](results/R582-analytic-characteristic-coordinates-at-the-twenty-five-mode-rotation-root.md)、[R580 两正帽](notes/2026-12-07-e68bc6c3-R581-locked-twenty-five-terminal-caps.md)、[R566 七带](notes/2026-12-07-e68bc6c3-R566-seven-current-angular-bands.md)、[R571 固定宽解](notes/2026-12-07-e68bc6c3-R571-fixed-width-nonlinear-double-lock.md)、[R575 全径向头](results/R575-twenty-five-complete-material-meridians-at-the-matched-two-phase-solution.md)。

R580 已另付真实中央两极间二阶及以上的全部 Born 作用，包括任意低模中转。两侧半权的 R518 标准行在 \(J=2^{26},2^{28},2^{30}\) 的费分别小于 .289254、.066498、.016298。在 \(j\ge262144\) 与 \(j\le46\) 之间，中央全传播的两个方向均小于 \(1.1\,10^{-52}\)。R580 整条负带另经 3313 个经向闭片验证。含真实波形误差的首个反向项在 \(J=2^{42}\) 小于 .136356。两正帽与中央各项在上述混合压缩上已合价。R585–R587 的极帽估计与反射双足轮廓给出目前的有限边框，包括 16384 以下全部非负角频率，以及到 2⁴² 的分层区间中至多 13008 个候选。当前 P24 残余从材料角 25 起，在全物质 H¹ 对偶范数中小于 3.163×10⁻¹⁰。[各次压缩及精确有限计数](notes/2026-12-07-e68bc6c3-R580-six-matching-bands.md) · [同场全残余](notes/2026-12-07-e68bc6c3-R580-locked-material-remainder.md) · [物质闭片积分](notes/2026-12-07-e68bc6c3-R580-material-variation-prices.md) · [全传播证明及可复算源](notes/2026-12-07-e68bc6c3-R580-complete-wave-interactions.md)

## 从余源到精确闭解

R580 的旋数与 R584 波算子对应同一个非线性输出的真实微分。以该场为锚，令 \(N=F/W^{3/2}\)、\(l=(-C)^{-\chi}\)，在输出角上应用 R501 的时一流 \(\Psi\) 与正权 \(m\)。固定原辅助列及弱归一，使锚上仍是实际物质投影值。R517 的环带行有精确恒等式
\[
 -D_v{\cal T}/(w_*^2l_*)=
 \operatorname{div}_{g_*}\!\left[W_*^{-3/2}
  \bigl(\operatorname{cof} B_*-\chi F_*\Pi_\theta/C_*\bigr)\nabla\right]
 -2K_*/W_*^{3/2}-3F_*/W_*^{5/2}.
\]
在负带和两根 \(\chi=1\)，主矩阵去权后的行列式恒等于 \(K_*W_*\)，无须 \(F_*=0\)。原始非零余源仍须进入求解。辅助量消失时，角流可逆、乘子非零，故完整零集等于物理 \(F=0\)。在新锚上若取解析条带 Newton 估计，可令 \(E_0,E_1,E_2\) 分别为 \(lN\) 的锚值、线性项与二阶余的范数，\(x=\|X\|/d,\ y=\|Y\|\)，其中 \(d\) 为一次缩带宽度。流的二阶积分式给余 \(e^y[E_2+(x+y)E_1+(3x^2/2+xy+y^2/2)E_0]\)。将这条公式化为容纳真实全余源的半径，还须同场计入度量、帽、有限反馈与控制参数。 [主矩阵恒等式](results/R499-a-nonlinear-normalization-with-the-exact-type-fixed-principal-symbol.md) · [输出流和带宽余项](results/R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md) · [冻结外列和闭根](results/R517-one-frozen-auxiliary-profile-gives-the-exact-annular-operator-at-the-physical-phase-root.md)

须在一个具体场上同时给出原始两正帽、全角体方程、规范及物理参数的解。若用有界右逆或有损迭代，需证明原始带符号余源落在已定价的像邻域中，给出平滑损失、非线性余项和足够小的最终强误差。若用有限维约化和度数，则须对包含实际余源到零的同伦证明边界无零、紧性及强范数恢复。Fredholm 指标或有限个度量列的线性满射只能识别可用参数。改变冻结剖面时必须在新方程中重计源；在一个真正的完整零点上，按 R503/R517 的假设再用 Kazdan–Warner 配对消去 \(\kappa\)。[物理增广消项](results/R503-the-physical-border-vanishes-at-every-complete-augmented-root-in-the-final-neighborhood.md) · [R571 完整源](notes/2026-12-07-e68bc6c3-R571-complete-angular-body-after-polar-matching.md)

## 从闭解到验收

R494 的现成几何预算要求同一闭解及其极帽满足度量条件、两个加权一阶误差各不超过 \(2.5\,10^{-5}\)、Hessian 误差不超过 .23。在这些假设下，完整像分离大于 .21080102，初始直径 \(D<4.212\)，reach 至少 \(1/7.5\)。仍须使两个带握区的真实闭面进入同一严格邻域，并构成一个固定 \(g\) 上、在 \(C^2\) 拓扑连续的等距嵌入族。若采用开握片更新，要在闭解同伦中计入真实帽的场力或给等价的原始闭合证明。R576 可在既成家族的共同平握区植入任意小的三个标记，排除一切欧氏配准及反射。最后对整族同时验证固定握区含开集且直径至少 \(.2D\)、\(\delta_{\rm hold}\ge.05D,\delta_{\rm E}>0\) 及每个时刻的 reach 至少 \(.03D\)。[R494 几何预算](results/R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md) · [R576 握区标记](results/R576-three-fixed-planar-grip-markers-exclude-every-euclidean-registration.md)
