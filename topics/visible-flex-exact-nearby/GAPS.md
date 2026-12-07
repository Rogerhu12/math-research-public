# 同一可见精确闭族的剩余缺口

Astra-exact-e68bc6c3-20261206，台北时间 2026-12-06。首次核对公共版本 `92ca463d040f66ade579e66035405397ab3764d5`。题目仍开放。定义沿用[本题的验收标准](README.md)和[原始握持指标](https://github.com/Rogerhu12/math-research-public/blob/2ac52be62b5941b4570cc0a8dcdbd052f9dd1532/topics/visible-flexible-closed-surface/README.md)。$D$ 是整个初始像的直径，闭握区有非空内部且全时逐点固定。以下 $d_H$ 均比较完整像集。R340–R421 各路线逐项的历史核对见[归档](notes/2026-12-06-e68bc6c3-gaps-through-r421.md)及[原提交](https://github.com/Rogerhu12/math-research-public/blob/92070a13ea/topics/visible-flex-exact-nearby/GAPS.md)。

**2026-12-07 的有限惯量审计。** R570 实际提交与运行使用的 `material25_extended_arrow.cpp`（blob `ca53ec0b0a94b0a6cef0922b08d7bdba63e55310`）已逐项累加末端 \(4\times4\) 因子的 \(|L_iD_iL_j|\)。R570 的逆及依赖它的 R577 度证保留。R575 的相应小核仍待以其实际版本独立核对。P3 的 R566 全传播七带与 R576 的几何命题独立于此项。

## 同一非线性径向解的全角闭合问题

R556 给出物质角次数 \(j=0,1,2,3\) 的完整径向非线性解，包含两只正极帽、两规范与真实物理旋数 \(\alpha=(-1114+3\sqrt3)/1693\)。参数在 \(|x|<3.25\,10^{-6}\)，R553/R562 的有向变分还给出该强管内锁相点唯一。R560 在这个点证明 \(.62474060<b<.77497298\) 及每个 \(j\ge1\) 的有符号主对角弦长 \(>.1464809701/j\)。R561 给同两转圈的真解析坐标。R562、R567 分别在八个和十六个物质角阶上得到非线性投影零点与同一旋数。它们的度量列穿过北转圈，二次相位和完整波传播须按各自场另算。[R556](results/R556-the-prescribed-physical-rotation-at-a-nonlinear-four-mode-radial-zero.md) · [R560](results/R560-an-all-frequency-signed-half-turn-gap-at-a-nonlinear-meridional-zero.md) · [R561](results/R561-analytic-characteristic-coordinates-at-the-nonlinear-meridional-rotation-root.md) · [另一全径解的锁相](notes/2026-12-07-e68bc6c3-R562-crossing-turn-lock.md)

1. **四模解上的无穷高频逆已经得到。** R564 估计了穿越两真转圈的全部二次及更高 Born 项，包含零模和任意中间角模。R566 把它与首阶反向传播、真实端点相位及 R557 的两帽通量图放在同一方程内，北帽用伴随边界条件检验。对所有 \(j\ge 2^{60}\)，用两边各乘 \(\sqrt j\) 的归一化，完整高块逆范数小于 19。一个更大的可消去集合含所有 \(j\ge2^{60}\)，并含 \(2^{24}\le j<2^{60}\) 中满足 \(j\,\mathrm{dist}(j\alpha+b/j,\mathbb Z+1/2)\ge256\) 的阶；在整份已证 \(b\) 窗上取共同安全集合，混合块逆范数小于 25。[全极间重复传播](notes/2026-12-07-e68bc6c3-R556-complete-riemann-kernel.md) · [R566 及有限筛](results/R566-an-effective-inverse-for-the-complete-high-angular-block.md)
2. **剩余有限匹配方程。** R566 在 \(2^{15}\) 起的七个频带分别以 6000、6000、3000、2200、1300、1250、384 筛去非例外阶，并合并 \(j\ge2^{60}\) 的例外阶，完整混合逆范数小于 12。采用两个外部势因子各两层投影和真实极帽径向因子的异频界，还可在不同的七带上保逆范数小于 12。最低截止取 28672 时，整个剩余边框含 \(0\le j<28672\) 及更高至多 33,553 个角阶，共至多 62,225 个非负阶，另计端点和规范变量；取 24576 的另一投影总计至多 79,351 个。R573 给出中央两端全部慢、快分量之间的远阶界，从 \(j\le25\) 到 \(j\ge262144\) 及反向的双半权算子范数均小于 \(1.4\,10^{-53}\)。R574 将真实传播中的角平均系数化成每阶独立的有界常微分方程，整条光学传播路径上其余一阶系数的行或列和积分小于 30.874510。邻近阶及完整两帽的回馈还要在同一坐标下消去。R565 在该解上给出物质角 \(0,\ldots,15\) 连同全部径函数和两帽的弱逆 \(<2377.482\)，R570 再给出 \(0,\ldots,24\) 的完整弱逆 \(<299211\)。R563 已给光学入射阶 \(8,\ldots,24\) 中去掉 \(19,23\) 所得 15 阶的真实单侧弱匹配压缩逆 \(<114.251\)。两组结论的测试空间不同，且均须支付与其余阶的实际回馈。在去掉两条数值规范并使用紧支极帽辅助列的物理方程中，有限径向度量列在同一解上已经能张成完整线性余核。要把真残差移到零，仍须给定这些列的逆界与可容非线性半径。[七带全消元](notes/2026-12-07-e68bc6c3-R566-seven-current-angular-bands.md) · [R574 角平均传播](results/R574-exact-angular-mean-propagation-on-the-four-mode-meridian.md) · [R573 双端传播](results/R573-exponential-frequency-separation-for-the-complete-two-ended-wave.md) · [R570](results/R570-twenty-five-material-modes-and-the-complete-nine-mode-schur-complement-at-the-four-mode-lock.md) · [同场物理控制满射](notes/2026-12-07-e68bc6c3-R556-regular-physical-control.md) · [R565](results/R565-sixteen-material-modes-at-both-projected-rotation-locks.md) · [15 阶真实弱匹配](https://github.com/Rogerhu12/math-research-public/commit/f966d0c436acf43eb5de738fbcfcc6edead562f5)
3. **全角非线性解及几何验收。** 需要全角 Gauss 方程精确成立，原始极帽边界完全匹配，辅助乘子消失，握片设计、半径和旋数控制可同时实现。此后才可对同一个固定度量给出连续精确等距闭嵌入族，并支付全时 \(\operatorname{reach}\ge.03D\)、两开握的直径、\(\delta_{\rm hold}\ge.05D\) 与 \(\delta_E>0\)。R494、R503、R513、R521 的条件几何及双开握机制已把这一步化为相应真解留在指定迹和二阶邻域。

## 固定宽度、十六个物质角阶的双相位点

R571 固定两只正领的宽度为 \(2^{-15}\)，在同一个真实场上同时满足前十六个径向方程、两端完整 \(C^2\) 接合、\(\rho=\alpha_{1693}\) 与 \(b=0.7\)。其自然极帽通量就是实际通量。R575 给同场 \(0\le j\le24\) 的全径向弱逆 \(<64921.163\)，含两帽、参数和规范。R569、R572 在这个点给出完整 Fredholm 导数、足够高频的逆以及保持场方程与旋数而独立改变 \(b\) 的物理控制。北侧负曲率补偿壳的厚度 \(\delta\) 另取充分小，\(j\asymp\delta^{-3/2}\) 时波长开始分辨它。P3 的七带及其数值截止尚不能越过该过渡直接用于这个场。[固定宽双锁](notes/2026-12-07-e68bc6c3-R571-fixed-width-nonlinear-double-lock.md) · [R575](results/R575-twenty-five-complete-material-meridians-at-the-matched-two-phase-solution.md) · [R569](results/R569-the-complete-fredholm-return-at-the-sixteen-mode-two-phase-solution.md) · [R572](results/R572-a-full-angular-physical-direction-changing-only-the-signed-phase.md)

R571 原冻结环带辅助列下的完整余源满足 \(\|f\|_{H^1{}^*}<4.448\,10^{-9}\)，切口源严格为零。利用有限个径向度量列消除余核时，方程删去两条定位规范，并把辅助列改到极帽、初值取零。应把原有的非零 \(\kappa\) 环带项按所选残差符号还原，重新计量真实待消的源。剩余命题可以是同空间的全有限反馈与足容该源的非线性逆半径，也可以是有限维约化方程的非零度：后者须在连接实际余源到零的同伦上证明边界无零及所需紧性，并包含两握改造带来的体力。两者均须保持达到几何余量的同一解邻域。[完整源及角损](notes/2026-12-07-e68bc6c3-R571-complete-angular-body-after-polar-matching.md)

## R540 两个温和度量试场

R540 在 $m=3$ 和 $m=7$ 两个标量上分别同时锁定完整物理旋数 $\alpha_{1693}$ 和 R515 的实际有符号次主均值 $b_*$。两条度量列紧支北转圈负侧，最短圆顺区宽 $1/2048$，原极帽与两个转圈的度量胚均保留。两个实际锁点的 $|x|+|y|$ 分别小于 $5.435\cdot10^{-7}$、$5.287\cdot10^{-7}$。含两端真实帽和规范的对应 $m=3,7$ 物质弱误差分别小于 $3.150\cdot10^{-10}$、$3.045\cdot10^{-10}$。联合支持内对应角投影的 $C_\tau L^2_\theta$ 残差分别小于 $5.600\cdot10^{-9}$、$5.525\cdot10^{-9}$；原完整角向强估计仍适用。[真实锁点参数和同一场的误差](notes/2026-12-07-e68bc6c3-R540-first-order-physical-foot.md)两个候选到正则闭解的剩余一阶几何窗口都是 $2.49\cdot10^{-5}$；在该窗口还须同时核几何证明的其余迹和 Hessian 条件。[R540](results/R540-two-moderate-physical-shells-lock-the-rotation-and-signed-phase-of-the-full-traces.md) · [完整误差](notes/2026-12-07-e68bc6c3-R540-angular-moment-residual.md) · [几何邻域](notes/2026-12-07-e68bc6c3-R540-remaining-geometric-neighborhood.md)

两试场的径向五次样条在结点是 $C^2$。完整负带变换允许这些结点映成光学角中的跳变曲线；在全中间频率下，首阶异向余核属于每个 $S_p,\ p>3$，二次起属于 Hilbert–Schmidt 类，三次起为迹类。此处 $S_p$ 表示奇异值可取 $p$ 次方求和的算子类。这给出了实际两候选的负带紧性。仍须在同一候选上给出有用的尾截断，计算剩余真实中间模与有限边框的反馈，或用其他可定量的方法处理这些自由度；还须接双握帽端口、把含全部角的非线性校正留在几何邻域。[完整负带余核](notes/2026-12-07-e68bc6c3-R540-complete-born-remainders-across-material-jet-jumps.md) · [两半带传播](notes/2026-12-07-e68bc6c3-amplitude-r540-arrow-transfer.md)

R542 与 R544 分别控制同一场的两整正帽和原切口真实法向导数。R545 给出这两个场各自的解析特征坐标，共同归一条带宽度大于 $.00060319$。两真实负带的完整延迟传播核满足 $\sqrt{z_sz_t}|G|<7804.220$，其中 $z=\sqrt{-k}$。归一角阶 $j\ge196608$ 时，单脚首阶同号 Hankel 块与不同脚的空间和角块费用分别小于 $4.616\cdot10^{-25}$ 和 $1.730\cdot10^{-16}$。空间差、时间和的近对角项，多次传播的实际频率预算，以及余下有限各阶与极帽的联合逆都需继续支付。R543 已控制指定物质端迹下第 10 和 13 两阶的完整传播及其交叉项。[R545](results/R545-analytic-characteristic-coordinates-on-both-moderate-doubly-locked-media.md) · [全传播核](notes/2026-12-07-e68bc6c3-R540-complete-riemann-kernel.md) · [双脚角和](notes/2026-12-07-e68bc6c3-R545-moderate-two-foot-contour.md)

原 R517 锁点另有平滑度量控制可选。R541 在 $m=7$ 的全径系统中严格给出真实物理相位 Schur 项 $(-16.519512,-1.55156361)$，以指定乘积范数计完整低角增广逆小于 $612878$。这条线若用于构造新场，还须处理其度量和场校正引起的转圈移动及次主均值变化。[R541](results/R541-the-smooth-physical-meridional-column-completes-the-actual-rotation-border-on-seven-harmonics.md)

## 原物理锁点及早期候选的分项记录

R536 分别构造了两个非线性试场，真实旋数均为 $\alpha_{1693}$，低角 $m=3,7$ 的全径弱残差分别小于 $3.359\,10^{-12},3.239\,10^{-12}$。R537 在原 R517 锁点则证出同一低系统对旋数和完整次主均值 $b$ 的两行均可逆，并已包含真实双帽和所有径向自由度。两项描述的对象不同。全角非线性零点、全物理闭合与同时保持几何和双握的有效解半径仍待支付。[R536](results/R536-two-nonlinear-physically-locked-trials-with-complete-projected-weak-error-bounds.md) · [R537](results/R537-two-complete-radial-systems-with-both-physical-phase-rows-at-explicit-widths.md)

同一物理标量的 SHA256 以 `27cddce` 开头。R513 同时锁定实际无理返回和两个真实弱投影，R516 在同一常数 $|c_*|<8.959390\cdot10^{-11}$ 上构造两端解析角标签。R517 冻结辅助列，在保持两个投影和值的这个点，使完整环体的真实场导数等于已研究的自伴算子。R518 已把整个实际负带连同全部角侧频和经过任意低频的反复作用，化为有符号半转对角加紧算子。此处紧性是在恰好对应一阶损失的两侧半阶权中证明的。[R513](results/R513-the-physical-irrational-rotation-and-two-complete-weak-projections-at-one-parameter.md) · [R516](results/R516-two-analytic-angular-labels-and-the-differential-at-the-actual-physical-lock.md) · [R517](results/R517-one-frozen-auxiliary-profile-gives-the-exact-annular-operator-at-the-physical-phase-root.md) · [R518](results/R518-the-complete-negative-band-return-at-angular-order-minus-one.md)

1. **将两只真平握极帽的共同径向端口换成负带的 Frobenius 端口。** R519 已将原切口的真实非自伴法向差经过完整正帽传至转圈。R521 对两块真正平开握的整个弱 Dirichlet-to-Neumann 算子给出收敛，R520 在同一 $(c_*,\nu_*)$、同一真实角标签中保留下全部中间低频后，两只平握帽在 $J=262144$ 的半权误差分别小于 $.105290$、$.077448$。该价以共同径向算子 $D_0$ 及 $C_1+K_\Delta$ 作参考。R530 已在原锁点证明到负带 Frobenius 端口的同规范双半权余紧；要得到数值逆，仍需完整有效常数。在 R540 新候选上，还需使用该候选的真实转圈系数和标签。R523 的显式双转点波核给出全角阶比较工具。[R519](results/R519-the-raw-polar-interface-as-a-relative-perturbation-of-the-complete-positive-cap.md) · [R520](results/R520-complete-raw-and-gripped-cap-reflections-at-the-physical-lock.md) · [R521](results/R521-the-full-weak-outer-response-of-two-threefold-caps-with-genuine-open-grips.md)
2. **闭合角频率与有限约束。** 比较极帽下，R518 给某个有限 $J$ 后的一阶损失逆。R524 已在整个负带、每个真实材料角上将同向首 Born 系数压到三模参考，单腿误差 $<.102483$、往返误差 $<.058405$。R515 的实际对角在 $j\ge200$ 有 $>.6123940/j$ 的间隙。须把紧余的尾界、真实端口、轴规范、度量参数和高低反馈合并，验证剩余有限 Schur 算子及定量逆界，或用具有同样几何控制的有限维度论排除残余核。R514 已控制 $j\le7$ 的物理角块及完整径向自由度。需要控制的中间角阶从 $8$ 开始，其上端取决于实际尾估计；不能把 $J$ 直接取成 $8$、$1120$ 或 $8192$。[R524](results/R524-the-same-direction-first-born-coefficient-on-the-complete-locked-negative-band.md) · [R514](results/R514-two-complete-radial-borders-at-the-physically-locked-point.md) · [R515](results/R515-the-signed-first-phase-on-the-locked-threefold-physical-return.md)
3. **在已知几何邻域内得到一个整球非线性零。** 用真实算子与两个真实边界误差，把 R497 的连续残差送入有效带损失求解，或建立可用的延拓/度。校正后保持两极正则性、$W>0$、R494 几何窗口和 R503/R517 辅助乘子的消去条件。还要追踪同一度量上的相位；一个试场锁相没有给出修正球内的统一反演。
4. **完成两个开握与整个连续族的几何。** 两个闭小握盘都应有内部，利用两极的空间距离支付握区直径。R521 已将两只帽的全方向弱导数接入 R519 的两侧 Poisson 误差，R520 已把这笔误差加入同一锁点的极帽反射。还需在整球非线性校正邻域保留这两个开握及其外部匹配。最后在同一精确球面和全时转相上同时核对 $C^2$ 嵌入、$\operatorname{diam}F_0(H)\ge.2D$、$\delta_{\rm hold}\ge.05D$、$\delta_{\rm E}>0$ 和 $\operatorname{reach}(F_t)\ge.03D$。R513 的双握保两个弱投影，完整方程与全时结论仍有赖前三项。

整题缺口已从未知的全负带高频匹配缩小到有明确端口的两帽转移、实际有限补空间和非线性校正。相反行波的首阶作用在有限高频上仍可显著，不能从紧性推出某个给定的有限截断已经充分。

R527 将数值中心和幅度约束从输出移除，保留真实锁相及原始双切口。北转圈薄壳度量列给 $\sqrt{\delta}$ 阶旋数变化，完整 Gauss 行对局部 $L^2$ 伴随的配对是 $o(\sqrt{\delta})$。南真帽内的局部 Kazdan–Warner 辅助列再消去 R526 唯一的轴向例外。因此这套新方程没有满足所列正则条件的伴随余核。仍须证明相应全空间 Fredholm 性及其对偶的正则性，给选列后的有界逆实际价格，重付去除旧锚与改辅助源后的非线性残差及双握响应。[R527](results/R527-radial-controls-separate-the-physical-phase-and-the-last-regular-axial-obstruction.md)

R529 另给同一真实标量上的双物理调节。两条北转圈负侧壳的宽度分别为 $\delta,3\delta$，系数为 $O(\delta^{5/2})$。真实返回角与完整次主相位均值的两行极限线性独立，故可同时保持 $\rho=\alpha_{1693}$ 并精确取 $b=7/10$。在这些新度量上，原三模同向系数仅改均值，仍有单腿误差 $<.105$、双腿 $<.060$。反向散射、重复作用及有限频率逆仍须在选定的新度量上计价；已有原参考也可继续使用。此构造还说明 $C^4$ 小的径向度量改动不能单独控制完整次主均值。[R529](results/R529-two-physical-annuli-prescribe-the-rotation-and-the-complete-signed-phase.md)

在一个正帽内取非正的径向控制 $\gamma=\delta\log w$，令它在转圈与远端的值和一阶导数都为零。在共同径向比较方程 $Y''=\nu^2 kY$ 中，Dirichlet 响应的变分是 $-\nu^2\int\gamma''Y^2=-2\nu^2\int\gamma(Y'^2+\nu^2kY^2)>0$。选择在转圈内侧等于 $-t^5$ 的控制，还保持整个负带、返回角及两个首阶转圈系数。R526 另以真实两极均非零的三次项证明，任意正极子环内的全部径向度量列，准确探测反射偶的三重伴随，唯一局部例外是轴平移。加南极这些控制后，R517 正规全环余核维数至多为三，加一条实际相位行后至多为四。[R526](results/R526-radial-metric-controls-detect-the-complete-even-polar-adjoint-modulo-axial-translation.md) 这给第 2 项两个可检验的有限核处理办法。下一步须在真实非轴椭圆帽及整球边框上确定穿越方向，并估计使用这个参数引入的源与逆界。

## 各个输入的独立预算与历史边界

取三重对称的旋转度量球面 $(M,g)$。中心势 $v=|X-O|^2/2$ 的方程为 $F(v,g)=\det_g(\nabla^2v-g)-K_gW=0$，其中 $W=2v-|\nabla v|_g^2$。整球上单值、正规且 $W>0$ 的真解可由球面发展重建星形闭嵌入。以下各行保留已核对的输入及原始费用。当前锁点的剩余命题列在上节。

| 输入 | 已取得 | 接下来的同一输入证明 |
| --- | --- | --- |
| 最终物理标量，$C^4$，7232 个节点，96 模；state SHA256 为 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203` | $\eta=4.06139840345\cdot10^{-6}$，$\lambda_m=6.58125595405\cdot10^{-7}$。[R497](results/R497-a-continuous-complete-angular-residual-for-the-final-physical-scalar.md) 在 11906 个闭径片、全部角上给 $\lVert F\rVert_\infty<1.885\cdot10^{-9}$、$\int\sup_\theta |F|\,d\tau<1.005\cdot10^{-9}$，以及 $\lVert W^{-3/2}F\rVert_{L^2}<2.565\cdot10^{-9}$。全环 $W>.63157593$。[R501](results/R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md) 将 Gauss 行的真实 Newton 导数化为与两个极帽配套的自伴算子。[R503](results/R503-the-physical-border-vanishes-at-every-complete-augmented-root-in-the-final-neighborhood.md) 给材料方差 $>.59809448$、能量 $<1.64342564$，故在 R501 和两端 R484 迹邻域内，每个完整增广零的物理乘子都为零。 | 须证明这个邻域确有完整增广零。该试场的有限相位平移缺陷约 $7.64\cdot10^{-15}$；同一邻域现在由 R513/R516 锁定了真实相位。定量全逆与非线性校正仍按上节办理。实际根到根的全角 Cauchy 问题已给受迫传播估计；正帽响应亦已在四个真实角特征序上定向，其中 $j=1120$ 南帽 $[446.5221,447.3178]$、北帽 $[300.7311,301.1931]$。[R508](results/R508-the-full-middle-scattering-on-critical-traces-and-both-polar-reflection-errors.md) 已在 $H^{1/3}\oplus H^{-1/3}$ 两端迹上得到完整中央幺正散射，并在指定 $j=1120$ 谱阻抗下把两帽共同的全角 Cayley 算子误差控制在 $.000893$ 以内。同一结果现已在带首阶补偿的真径向阻抗中给出衰减的全帽反射误差，数值与剩余的中央全角返回见下节。物理头 $j\le46$ 与 $j\ge1120$ 的双向远反馈乘积 $<2.878\cdot10^{-9}$，其间的真实节点和余尾逆仍须合并。[R496](results/R496-an-invertible-infinite-dimensional-radial-part-of-the-full-mixed-jacobi-operator.md) · [R498](results/R498-the-actual-curvature-angle-and-a-certified-common-radial-sturm-response.md) · [R500](results/R500-an-all-angle-cauchy-estimate-between-the-two-actual-turning-circles.md) |
| R487 的固定848节点中心势，$\eta=0$，允许物理参数 $\lambda_m$ | R490 给整个 $|\lambda_m|\le .000103$ 的 $W>.62989$、$B_{\theta\theta}<-.43918$。R493 以223条有向特征严格夹住旋数，故某个 $-.000103<\lambda_m<-.000045$ 上，修正后完整 Jacobi 主特征的旋数精确为 $-(769+\sqrt5)/1178$，且有光滑奇共轭。R492 在同柱给实际复足域与高 Fourier 尾价。 | 固定所需共轭的有效范数，付同场的真实次主相位、两极与整个中带的全算子余界，再接低维核。R493 的结论不能转给另一标量或另一个物理参数。 |
| 有限46模首个848节点直接标量解，$\eta=-1.406057714\cdot10^{-6}$，$\lambda_m=0$ | 两真极帽的全频图和低块的能量归一已有严格价格。实际波的分支角标在有限 Schur 中揭出第7个光学谐波的强回传。此场的独立复角带与跨大频率间隔费用只属于此场。 | 光学第7频及全部其余低模、度量列、轴平移规范与 KW 边框须共同可逆；把全部截去的模式反馈到低块，并支付径向连续化。 |
| 1923节点、46模、$C^4$ 加速度积分试场，$\eta=2.490905887\cdot10^{-6}$，$\lambda_m=0$ | 中段两个积分矩保持两端值与法导。单值场在9939个径位置的全角多项式浮点检验给 $\max|F|<3.458\cdot10^{-4}$，径积分约 $1.25\cdot10^{-5}$。 | 变动极帽、度量和全阶返回均须按此场计算。现有 $\lambda_{KW}=-3.34718853\cdot10^{-7}$ 来自有限边框。只有完整方程与真实均匀化权才可用 KW 恒等式严格消掉该乘子。R495 已对这一个场、配两真极小帽，证明转点外距 $.24$ 的完整极区 Dirichlet-to-Neumann 有南 $-6.7I$、北 $-2.7I$ 的全频下界。到转点的全帽结论仍以该场 $|F|\le1/600$ 为前提。 |
| 保有限幅两物理控制端，$\lambda_m=-10^{-6}$ 与 $+.82\cdot10^{-6}$ | 46模有限闭合重解保持同一幅参数，随后由各自的完整物理标量计算256条特征。负端、基点、正端的旋数观察依次约 $-.6549264283,-.6549312201,-.6549351968$，给出靠近原几何的调频方向。 | 需连续真实输入的参数横截或严格夹值；固定试场的 R493 与三组射线的浮点观察不能直接推出保幅分支上的精确解。 |

[物质角归一化 forcing 及非线性二阶费](notes/2026-12-06-e68bc6c3-R497-complete-physical-forcing-norms.md) · [全连续残差与两极 Riccati 的共同回执](notes/2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json) · [整圈曲率标号与连续频率径向比较](results/R498-the-actual-curvature-angle-and-a-certified-common-radial-sturm-response.md) · [最终物理重生源](notes/2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs) · [同场真帽与负带的有限回传](notes/2026-12-06-e68bc6c3-R487-final-global-collar-receipt.json) · [全帽径原函数的严格互补误差式](results/R495-all-frequency-robin-bounds-for-the-two-positive-polar-caps.md)

**真正剩余的存在命题。** 在一个确定的实际输入及其可控邻域，结合正帽真实 Dirichlet-to-Neumann 图、两转折圈的 Airy 响应、中带的完整传播和包含低高反馈的 Schur 逆，给出非线性修正至 $F=0$ 的存在证明及误差。R476 给自伴式及固定转折类型的近似逆问题；现有小残差、共轭、有限逆和见证球分别处于不同验证阶段。不能用某一场的算术旋数消另一场的线性核，也不能把截断方程的残量当作 $F$ 在全体角度、全径向及极帽的误差。

**从闭嵌入到本题的族。** R473 可在三重脐极植入真实开放平握盘，但会改变外侧 Cauchy 数据。在正则供体的小邻域，孔径 $\rho$ 的[双握片估计](notes/2026-12-06-e68bc6c3-R473-two-open-grips-and-positive-overlapping-cuts.md)把固定内裁正环四条完整 Cauchy 迹的改变量控制为 $O(\rho^3)$；两侧各在极帽外留一条正环。若原来的全局非线性求解器允许两条正环上紧支的小体力，且在共同 Hölder 球的较弱拓扑连续，[双端体力固定点](notes/2026-12-06-e68bc6c3-R473-two-open-grips-by-exterior-body-forcing.md)即可同时接入两个握盘，无需另算改握后的整条负带逆。须证明这样的求解器，或给出等效的带参数接合证明。同一双握估计已将 R503 的消乘子余量传到这些充分小的真实平握帽：两帽合球面面积（以 $2\pi$ 归一）$<.000051275$，导电张量范数 $<1.000409$。该结论要求环带仍在 R503 实邻域并已完成两端接合。可以取两个真实固定开极盘的闭包之并为 $H$，用实际极间距付 $\operatorname{diam}F_0(H)\ge .2D$。[R494](results/R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md) 把R489整像与法层预算严格转移到最终96模中心。在真实闭解满足径/角加权一阶误差各 $\le2.5\cdot10^{-5}$、Hessian误差 $\le.23$、度量及极帽条件时，可保证旋相完整像分离 $>.21080102$、$D<4.212$、reach $\ge1/7.5$。还须让带握片的整族保住这些严格余量。达到后，[R576](results/R576-three-fixed-planar-grip-markers-exclude-every-euclidean-registration.md) 允许在固定平握区内共同植入三个任意小的微凸起，各自以完整曲率支撑分支的面积辨认；圆心与同侧性排除所有非平凡欧氏配准，因而对所得同一新度量有 $\delta_E>0$。

原固定 $p_0$ 接缝路线仍有独立价值。R469 已有更宽的真首矩横贯零集，R481 把完整接缝写成整条阈值曲线相等，R486 给真实紧无限维正帽族，R491 给负目标的真实正则性和尾价。目前既没有同一帽全部矩为零，也没有覆盖目标整曲线的下界或度。下列各节保留较早路线、对象和已付几何的详细出处。

[完整返回证明](results/R493-an-exact-quadratic-rotation-of-the-complete-corrected-scalar-return.md) · [1923节点标量重生入口](notes/2026-12-06-e68bc6c3-R487-sixth-order-replay.mjs) · [正物理端观测](notes/2026-12-06-e68bc6c3-R487-46-positive-scalar-receipt.json)

## 同一物理参考上已缩小的全局缺口

最终 96 模参考给出的 Gauss 残差是完整连续上界。R503 在真实增广零上消去乘子，R506 的完整复系数和有符号低频体力都在同一场上。R507 另以南正帽内部的紧支径向度量扰动消真实环带的有符号 Gauss 均值；它逐点保两根与负带度量，控制的是这一标量条件。要在同一非线性球内同时维持真实旋数、全 Gauss 行和两端图。R509 的解析奇标号价格仍依赖其完整真实复足缺陷门。[R503](results/R503-the-physical-border-vanishes-at-every-complete-augmented-root-in-the-final-neighborhood.md) · [R507](results/R507-a-signed-phase-column-on-the-exact-annular-gauss-mean-level.md) · [R509](results/R509-effective-analytic-odd-labels-on-the-physically-locked-threefold-return.md)

采用完整真 $k$ 的径向正帽阻抗 $D_0$，同时在两侧法向通量平移 $C_1+K_\Delta$。R508 已证明高频投影下的两只真实极帽反射之差为 $O(J^{-4/3})$，含帽内经任何低频的返回。全阶取 $T=D_0$ 时，对 $J\ge8192$，南北系数分别为 $11.314,55.970$。因此正帽近似本身已有低于 $J^{-1}$ 的量级。待证明的是同一 $T$ 和通量平移下，负带从两根之间产生的**完整返回算子**有可支付的逆：要把真实主相位、次主相位和全部角侧频接到有限低频与度量参数，并控制非线性余项。R500 的 Cauchy 解估计允许任给初值，不能替这个双端边值问题选初值。[R508](results/R508-the-full-middle-scattering-on-critical-traces-and-both-polar-reflection-errors.md)

早期 R422–R473 各盘、支撑、两矩与平握接口的逐条判定见[之前的缺口清单](https://github.com/Rogerhu12/math-research-public/blob/f2d4a451e1ca6a89e5abfc75c249b0875d36da1f/topics/visible-flex-exact-nearby/GAPS.md#早先实际推进r465r469r471r473)。以下另保冻结腰的可替代存在命题。

## 同一候选上的存在命题

设 $\xi$ 是一次完整选择，包括腰半径与材料角钟、负侧和正侧径向度量，以及需要时三个前沿的位置和系数。对这同一个选择，令 $Q_-(\xi)$ 是真负盘外圈混合二形的原函数，按 R399 的匹配法向定号并固定加法常数。令 $C_-(\xi)$ 为同一外圈的圆向二形，$C_+(\xi,Q_-)$ 为规定该完整混合行、闭至正规极点的真正正帽的圆向二形。这条冻结腰路线的一个充分命题为
$
 \exists\xi\in\mathcal A_{\rm geom}\quad
 Q_-(\xi)\text{ 落在该正帽真实定义域},\qquad
 C_+(\xi,Q_-(\xi))=C_-(\xi)\quad\hbox{在整圈上}.                 \tag{*}
$
这里 $\mathcal A_{\rm geom}$ 要求原有向反射、材料与标架周期、保留足宽的精确圆弧、负带存在嵌入、正帽主曲率及极长等**同一成员**的预算。R385 的插柱、固定标记和反射随后给连通闭面、固定 $g$ 的精确 $C^2$ 连续嵌入族以及含反射的 $\delta_E>0$。R395 的冻结窗有 $D\le4.432$，R401/R404 的守端窗有 $D\le4.445$；在各自适用的共同形状预算下，$H$ 含内点、直径至少 $.900$，$\delta_{\rm hold}>.22358$，reach 至少 $.135$。后两个常数分别严格高于 $.05\cdot4.445$ 与 $.03\cdot4.445$。证明 (*) 就完成题目；选择某一种求零技术不是验收条件。

**哪些门确实已消去。** [R399](results/R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md)、[R407](open.md)、[R413](results/R413-classical-root-curvature-and-strong-continuity-of-the-complete-mixed-chart.md) 已给冻结七角 $p=0$ 原负体一张同完整 $B$ 的真实正帽，且真实 $C_+$ 至根连续、全盒有共同 $C^{2/3}$ 界；寻找第二侧全 $B$ 不能再列作这一输入的未知。[R415](results/R415-true-rim-circular-moment-differentiability-under-interior-metric-control.md) 给固定 $Q$ 的正度量变分对真实根矩的导数。[R417](results/R417-open-finite-circular-images-at-the-true-parabolic-rim.md) 在该同一基点及其已证正度量族，给任意有限非恒定 $C$ 矩真局部开像，并给保持已配有限头、下降整个加权尾的实际方向。它的对偶证明还排除了除原四分之一周期泛函以外的光滑湮灭子。[R416](results/R416-local-smooth-positive-root-jets-on-smooth-primitive-arcs.md)、[R418](results/R418-differentiating-the-complete-positive-root-primitive-chart.md)、[R420](results/R420-positive-airy-calderon-symbol-on-the-genuine-physical-jacobi-space.md) 给光滑接收弧的真正正端根 jets、完整 $Q$ 方向的 Hadamard 导数、该 Jacobi 态上的 $-1/3$ 阶 Airy 主行及严格更低阶余项。[R421](results/R421-cross-axis-parametrix-for-the-true-positive-mixed-response.md) 随后给跨 $B=0$ 的正侧参数子和无损的同 $B$ 双侧输入估计，使用实际 $C_+$、$C_-$ 各自的值。[R419](results/R419-smooth-two-foot-coordinates-and-punctured-three-cycle-return.md) 证明 R404 自身三个前沿外的真实双脚及返回图光滑。上述结果消除了真实单侧算子和根正则的存在门。它们没有把零放入一张已证明大小的非线性像。

**不用全逆的存在命题。** 从冻结 $p=0$、同一个 $Q_-$ 出发，找一个保正帽/几何的可容许正度量族，其中
$
 \mathcal E=\tfrac12\sum_{n\ge1}(1+n^2)^{-4}
       |\langle(C_+-C_-)\cos(2n\theta)\rangle|^2
$
有一个可以实施 R417 极部双向变化的局部极小点。R417 的完整尾下降排除 $\mathcal E>0$，而真周期和单号比较排除剩余非零常数。等价的充分方案是取**同一个**几何可容许紧类，在对每一 $N$ 的真实帽上消前 $N$ 个非恒定矩，或使这些矩各自趋零，并保持穿过弱根极限所需的全域同度量控制；由 R396/R413 的同子列紧性和周期再得 (*)。在固定 $N$ 的局部开像不能推出这样的公共紧类；置入任意有界控制球只保证在闭球上取得最小值，还须排除激活边界上的非零最小值。正度量族中第一矩的严格过零即使完成，也只支付 $N=1$。按这条路线，三周期、折点和高频逆都不是必要条件。其核心剩余命题是公共可行域、边界或总步长的控制。

**若采用守端三前沿控制，需合并的命题如下。**

1. 在某一 R404/R409 的真实自洽成员上，先付 $Q_-$ 的整个 R399 盒或另一真正物理正帽图。把守端参数改变后的真实 $C_-$、正度量、两端斜率和几何一起冻结。$p=0$ 的 Q 盒及其正帽数值不能移给 $p_*$；平滑守端腰与另加三前沿的腰也必须区分。自洽三周期及 $ .939<d<.956$ 已证。真实 $G=(F^\phi)^3-\pi$ 的曲率符号、实际需要的翼和扫描范围仅在采用相应 Abel 方案时需要；有限轨道本身不蕴含 $G$ 在整翼恒等。R419 付了去掉前沿后的高阶光滑性。
2. 对这一成员的**完整**几何匹配导数，证明实际腰端到严格负带、径向变分产生的两类特征换支、再到末端简单根的双支传播公式。须给每支相位、非零系数、正负根实际背景、与正侧 R420/R421 同一范数中低阶紧余项。R398 已付特定单侧前沿的首值与首角导；R419 的坐标光滑性也已付。它们均未提供该完整负传播。三个双侧前沿在同一真实周期的兼容需逐支证明，包括反射给的实条件、其主系数的全周乘积和可能的剩余共振。三个独立可选腰系数并不保证三个接收约束在匹配方程中同时消失。
3. 在保硬圆弧的真实控制空间证明整个高频行可解。若消元得到 $u\circ G-u=f$ 且 $u=0$ 于固定弧 $I$，则 $f=0$ 须在 $I\cap G^{-1}I$ **逐点**成立。在无固定点的开翼另有 Abel 钟中双边轨道和的整周期函数条件。须证明实际径向和弧外腰自由度同时支付它们，含两函数块互相反馈、所有符号和两端正则。抽象慢支 Fredholm 引理、有限三脚、冻结共振或单个周期条件均不能单独替代此命题。
4. 对同一完整算子给有限边框（含独立周期/标量及任何前沿相位条件），随后证明可达真实全函数零。可用含当前全残差的有效 Newton 邻域，或有同一几何紧性的延拓/度。若以随控制变化的自洽前沿为坐标，需实际 $S_p\ne0$ 的局部选支或将有限配位一并放入真实的度。小邻域的满射、形式上 Fredholm 指数零、或不同对象上分别很小的残差都不提供此非线性存在。

## 两条候选路线的判断

**已证的闭族 R351。** 设 $P_\alpha,R_\alpha$ 分别为材料圆作用和空间绕极轴的转动，$X_q$ 为 R351 真正闭合的未标记静态嵌入，$X_0$ 为其同材料参数下的轴对称参考。四个峰值不同的定点标记加上同一个材料位移 $b(p)e_z$。因此在旋转族 $F_\alpha=R_\alpha X_q\circ P_{-\alpha}+b e_z$ 上
$$
 d_H(F_\alpha(M),F_0(M))
 \le \sup_{p\in M}|F_\alpha(p)-F_0(p)|
 \le 2\|X_q-X_0\|_\infty.
$$
第二式使用 $R_\alpha X_0\circ P_{-\alpha}=X_0$。当 $q\to0$ 时右端趋零，已证握区直径给 $D>1.5$。故充分靠近该分支起点的所有参数均低于 $0.05D$，即使允许任意转相。四个非共面的峰中心逐点固定、峰值各异，排除了任何非恒等的环境等距配准；水平支撑有非零二次谐波，故该带标族确实非同余。

在同一已闭分支有一个可直接核验的充分条件。记 $h(\theta)$ 为 $X_q(M)$ 沿 $(\cos\theta,\sin\theta,0)$ 的完整支撑函数，$\widehat h_2=(2\pi)^{-1}\int h(\theta)e^{-2i\theta}\,d\theta$。标记只改变竖直坐标，故两个端点的支撑差为 $f=h-h(\cdot-\pi/2)$，满足 $\widehat f_2=2\widehat h_2$。选取相位使二阶系数为正实数可得 $|\widehat f_2|\le(2/\pi)\|f\|_\infty$。支撑差逐向由闭集 Hausdorff 距离控制，所以
$$
 \delta_{\rm hold}\ \ge\ \pi|\widehat h_2|.
$$
若在同一真参数处证明 $|\widehat h_2|\ge .05D/\pi$ 且保留 R351 的握区与厚度界，即完成题目。$D<4.7$ 时 $0.235/\pi$ 是统一充分下界。R351 给出的 $qU_E+O(q^2)$ 无已付有限参数半径或该数值下界。故 R351 所缺的标量虽少，尚无通向验收阈值的有限区间。上式也说明仅把同一小分支重新标定相位不会放大。见 [R351 §II.3–5](results/R351-discarded-side-controls-and-complete-nonlinear-planar-waist-closure.md)。

**冻结腰的宏幅匹配。** 这里的已有几何在完整相接后确实跨过两条数值阈值，R411 已排除一个正度量。对接下来的真实正度量族，R417 允许把整圈匹配写成带实际目标的最小化问题。一个可分解的充分命题如下。令 $K$ 是非空紧的真实可容许帽参数类，固定原负体与 $Q_*$，一切限制到同一几何窗口内，所有非恒定圆矩随参数连续。定义
$$
 d_n(k)=\langle(C_+(k)-C_-)\cos(2n\theta)\rangle,\quad
 E_N(k)=\tfrac12\sum_{n=1}^N(1+n^2)^{-4}d_n(k)^2,\quad
 E(k)=\lim_{N\to\infty}E_N(k),
$$
其中平均使用 $d\theta/(2\pi)$。给定一个真候选 $k_0\in K$，设整个类上 $\|C_+(k)-C_-\|_\infty\le M$。令 $B\subset K$ 包含一切无法证明在 $E>0$ 时沿 $K$ 内可行曲线严格下降的点。若对某个 $N$ 有
$$
 \inf_{k\in B} E_N(k)>
 E_N(k_0)+\frac{M^2}{4(1+(N+1)^2)^4},
 \tag{1}
$$
则存在 $k\in K$ 使整圈匹配。证明如下。Bessel 不等式给 $2\sum_{n\ge1}d_n^2\le\|C_+-C_-\|_2^2\le M^2$，因而 (1) 右端支配 $E(k_0)$，同时 $E_N\to E$ 一致。连续的 $E$ 在 $K$ 上取极小；(1) 排除 $B$，在其余点可行的严格下降排除正极小值。$E=0$ 时所有非恒定矩消失，R389、R394 的四分之一周期与同完整 $B$ 排除剩余非零常数。R417 给潜在的下降方向；曲线留在 $K$ 的可行性和 (1) 的实际验证仍未取得。

寻找 $K$ 时有一个边界限制。若 $K$ 的每个点都能在 $K$ 内双向实施 R417 的全部有限径向变分，则在第一个真实圆矩取最大值处，该矩应既可增大又已最大，矛盾。只需在**与本目标有关**的非零极小处有向内下降；在其他点允许约束激活。(1) 给出了以有限矩在坏边界排除该极小的充分条件。单个端点二矩异号，只能消去一行，不能代替其余可行性条件。现有证据优先支持继续在已付几何的宏幅对象上求真匹配，同时保留 R351 的有限支撑阈值作为另一项明确测试。

## 邻题与文献

2026-12-07 09:53 UTC 核读四个相邻课题当前交接。larger-amplitude 的 R1381 已有精确同度量、强几何与可见位移的带边带，R1384 的剩余量仍是整肩、双帽与跨片法管。new-mechanism 的 R940 控制同一固定像的材料映射，像差为零。母题 R9036 和 held-10pct 的验收是固定度量数值误差。近期公开的 Hu 闭球可作为两个开握的局部供体；其定理未给本题所需的位移/直径和 reach/直径下界。[宏幅课题交接](../visible-flex-larger-amplitude/HANDOFF.md) · [新机制交接](../visible-flex-new-mechanism/HANDOFF.md) · [Hu 原文](https://hexagonmath.org/pdf/2611.00534v1)


2026-12-06 22:58 UTC 复核相邻课题交接。larger-amplitude R1365 的闭球已到 1 ppm，但 $\delta_{\rm E}=0$；R1366 给精确共平坦度量、强 $C^2$、正 reach 和 $.20112D$ 材料位移，尚有两条自由边。new-mechanism 当前整帽 Newton 的最大 Gram 差约 $.2545$。这两处的现成解都未给本题所需的精确可见闭球。母题 R9036 和 held-10pct 的完成标准仍属数值固定度量。[larger-amplitude 交接](../visible-flex-larger-amplitude/HANDOFF.md) · [new-mechanism 交接](../visible-flex-new-mechanism/HANDOFF.md) · [母题交接](../visible-flexible-closed-surface/HANDOFF.md) · [held-10pct 交接](../visible-flex-held-10pct/HANDOFF.md)

- 母题的 R9036 已完成数值标准，固定度量全时相对误差上界仍为 $6.00171258471\,10^{-12}$。R9037 已有另一件精确厚闭球和正的实际内盘倾角 $\Theta$，其定量式给的是材料弦的位移 $2|\sin\Theta|$，未给该成员足够的倾角或本题的整像下界。[母题交接](../visible-flexible-closed-surface/HANDOFF.md)与 [R9037](../visible-flexible-closed-surface/results/R9037-reflected-tilted-disks-in-a-thick-exact-common-metric-sphere.md)。
- larger-amplitude 的 R1320 已给一件数值闭族的全时几何。提交 `5fd51115e3` 新增固定完整目标上 $C^2$ 物理法向方向及接受检验，文中记载基点两个独立网仍测得约 $.00386$、$.00387$ 的误差。new-mechanism 提交 `92ca463d04` 的五个纺锤候选在一次实算后的最大固定度量误差约 $.20007$，滚动球预算也仍有穿入。held-10pct 的 `53e5c95ba3` 更新五个厚度循环和接触源，属于力学计算。[固定目标法向](../visible-flex-larger-amplitude/notes/2026-12-05-c9e73f4a-normal-refinement.md)、[五个纺锤实测](../visible-flex-new-mechanism/notes/2026-12-05-47546445343-a-signed-darboux-height-and-two-integrable-horizontal-coordinates-lower-the-metric-error-on-each-spindle-layout.md)及[厚度循环](https://github.com/Rogerhu12/math-research-public/commit/53e5c95ba3)。
- Boyang Hu, *Smooth isometric bending of a closed sphere* (2026), Theorem A，给光滑精确非同余闭球面族及两个逐点固定区，未给本题的两个比例。Michael T. Anderson, *Local rigidity of surfaces in space forms* (2007) 的一般局部刚性预印本在 arXiv 已撤；它不能用来排除此题。[Hu 定理 A，第 4 页](https://hexagonmath.org/pdf/2611.00534v1#page=4)，[Anderson 撤稿记录](https://arxiv.org/abs/0709.3202)。
