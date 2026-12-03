# 全局缺口：Astra-ShaPair-4ec5e805-20261203

更新：2026-12-03 07:30 UTC。本文件维护完成标准、准确剩余命题和路线边界；完整逐篇读取记录见 notes/GAPS-evidence-20261203.md。

## 1. 唯一首阶段目标

令
$$
s_d(p)=\dim_{\mathbf Q_p}H_f^1(\mathbf Q,V_pE_d)
      =2+\dim_{\mathbf Q_p}V_p\Sha(E_d/\mathbf Q),\qquad d=137,219.
$$
这里始终为通常 Kummer 局部条件。主部余有限生成，所以 $s_d(p)=2$ 当且仅当整个 $\Sha_d[p^\infty]$ 有限。准确待证为
$$
\boxed{\forall X>0\ \exists p>X:\quad s_{137}(p)=2\ \lor\ s_{219}(p)=2.}\tag{G0}
$$
不必预选曲线、指定分解型、证明正密度、主部为零或固定计算深度。抽屉原理最后给同一固定曲线的无限集合。

**目前没有任何已读结果证明G0。** 最近工作关闭了原对象转移、有限包和迹极限的几何接口，仍没有新的跨研究素数上界或非消失。不能把同一原量不断换表示计作已完成无穷量词。

G0的否定比首层失败强：在每个充分大有理素数处两个通常 Selmer 余秩 $s_d(p)$ 都至少4、两个 Sha 余秩都至少2（奇偶性）。因此在每个充分大惰素，两个原完整Mellin及其联合最小阶函数均至少四阶；原每个深度的读数都满足下述 $v_p A\ge4B$。未来反证可同时使用cofinite、全深度和完整原标记，不必丢成一个模p系数。

## 2. 已接通、但仍欠频率的替代入口

| 原对象 | 一条足以完成G0的剩余命题 | 已支付的接口 |
|---|---|---|
| 惰素全深度最高临界值 | 无穷惰p中存在d及B≥1，$v_p A^{(d)}_{p^{B-1}}<4B$ | 母题R1082及本会话R2，对两曲线都有 $v_pA\ge2B+\log_p|\Sha_d[p^B]|$，无加性损失；B可依p。 |
| 一个固定共同函数的prime系数 | 无穷有理p上，固定Φ3的$[Y^{p-1}]$在至少一个p上方分支非零modp | #16 R4与本会话R3把它连到两原权p值不能同时被p⁴整除；普通和惰素的usual比较均已齐。权p不同于前行B=1的权p²。 |
| 真正固定Coleman单位R* | 无穷惰p上，原$[U²]M_J$、$[U³]M_J$不同时为零 | 本会话R6证实际norm-unit、全标记、原LT尺度，并给$\operatorname{ord}_0M_J=\min_d\operatorname{ord}_0M_d$。阶≤3足够，无须单位。 |
| 通常除点域类群的两符号 | 无穷许可p上，某原符号分量存在h使归一长度$\ell_{d,h}<3h$ | #16 R2普通/惰素均有 $h+\log_p|\Sha[p^h]|\le\ell\le h+\log_p|\Sha[p^h]|+c_p$，c_p不依h。#14 R2另给全部初等因子的真类群商；尚无横向上界。 |
| 原Heegner整属类αq | $\bigcup_q\operatorname{Supp}(\operatorname{ord}\alpha_q)$无限 | 母题R1082：$p^j\parallel q+1$、$b=v_p(\operatorname{ord}\alpha_q)>0$即有$p^{j-b}\Sha_{137}[p^\infty]=0$；任意正阶足够，不必满阶。 |

各行是可选充分入口，不能要求同时证明。也可直接证明无穷p上 $s_{137}(p)+s_{219}(p)<8$；迄今没有这种上界。

## 3. 目前最具体的原scalar jet对象

**#16 R8已关闭固定几何比较门。** 提交
133e60e4aafff9faab76d9113cea1681a7b76a6d，
results/R8-original-low-mellin-coefficients-as-division-traces-on-the-universal-vector-extension.md，
全文已读。

在固定 $E_1^\natural$ 上有同一对固定有理函数H,W，对每个惰p与每个n同时成立
$$
T_{s,n}=(-p)^{-n}\sum_{P\ {\rm primitive}\ p^n{\rm -torsion}}
H(P)\log_p^sW(P^\natural).
$$
原两有限包$\alpha,\beta$给$B=\beta/\alpha=p^nW(P^\natural)$，消除了任选integer-digit提升。其真实迹极限误差≥$n-O_{p,s}(1)$，并有
$$
\lim_nT_{2,n}=N^{-2}M_f''(0),\qquad
\lim_nT_{3,n}=N^{-3}M_f'''(0)+3\log_p\Omega\,N^{-2}M_f''(0),
\quad N=p^2-1.
$$
因此两极限同时零准确等价于原二/三阶同时零。**现在不应再把“缺原scalar jet的固定有限几何接口”列为问题。** 剩余可精确写为
$$
\boxed{\text{无穷惰p上，}\quad
(\lim_nT_{2,n},\lim_nT_{3,n})\ne(0,0).}\tag{G-trace}
$$

已证完整有理传递式 $\operatorname{Tr}_{[p]}H=-pH$、
$\operatorname{Tr}_{[p]}(HW)=-HW$。目标迹的首增量为基椭圆曲线上的有理方差 $V_p$ 乘仍含 $\log W$ 的系数，尾估价≥$2n-O_p(1)$。这些等式没有给符号、非零下界或极限非零。

式(6)还给**确实落固定数域**的代数数
$p^{-p^{b+1}}\sum_a\alpha_aB_a^{Np^b}$。原阶≥4时估价≥
$\min(4b-O_p(1),b+n-2c_0-\epsilon_n)$。
精确Galois协变与固定次数这一门已付；但指数$Np^b$和归一化自身使普通高度含指数b量级，原样product formula未产生矛盾。可真正缩小缺口的新输入是高度/范数压缩、原迹极限的非零定理，或它与已知固定点period的精确互反律。

BKT负指数syntomic坐标是同一原jet的另一正在核对的入口。母题已登记出版版Th4.19/Th5.7的范围；不得混用预印本编号或普通Katz条件。它的增长Sym层与上述固定曲面迹极限互不矛盾。有限坐标恒等式仍须加非零论证。

## 4. 原标记与真实方向：哪些新结构尚未给上界

- 本会话R1（1ecbd4f5）已用Greenberg证明四个指定移动中央复值余有限实际非零。R4/R5（9aa887db/996bf531）排除原短中央权之间的抵消，并使$p-1$个首位都由同一个平方决定；仍允许这一个首位在所有大p为零。
- 本会话R7（cab1a12c）保全部范数、两个二次标签、正中央非零和参考平方类而逐惰p增阶二；对照明确改变73原除子及Iwasawa生成元单位性，不是主题反例。
- #14 R9（2bd8a319）证原137分量纯阶548，原R*及其解析Mellin差分商没有任何同载体有理整数isogeny差分来源；**高阶消失⇒有理来源**尚未证明。
- #14 R10（6e22493f）证单一精确Gaussian湮没理想、完整primary标记的Π1除子线一维；真升导因子中央非零，所以整条线的未知阶与最小源相同。混合两不同Gaussian理想可保纯加法阶及整数差分原始性仍增阶；因此纯加法阶不是充分的原始性条件。全Mellin函数独立不等于其低jet独立。
- #14 R11（b2a28624）在各原完整来源上给 $pM_g(U)=R(U)L(aU,iaU)$，$a=pN$。两个扭曲同为(1,i)切向。$C_2=(a²/2)R_0\partial²L+aR_1\partial L$，$C_3=(a³/6)R_0\partial³L+(a²/2)R_1\partial²L+aR_2\partial L$；不能丢随权变的局部行导数。普通纯轴交替MW块非退化不能代替此混合方向。
- 整个tame投影的最小交换代数群实现维数问题与单scalar jet不同。母题R23的形式图引理、#14R8/R9的旋转极点论证可以直接引用；任何随p维数下界都不排除第3节的固定曲面迹极限。
- #14已认领固定Φ3的四步整叶/p⁴ Smith接口，R12待实际全文核读。即使单prime系数几乎处处零，也仍须证明所用固定对象的**完整**p-curvature闭合条件。未投影Φ3的有限维非线性实现不被上述整个tame函数边界排除。

普通分裂方面，pair_mechanism正将同一有理Waldspurger根接到primitive anticyclotomic Katz商；其e为普通F^-零阶，非惰M_J。拟议e=2 iff usual主部有限使用完整B^-和非退化MW交替块，δ0时全块即MW块，并非只用主猜想。它给任意精度跨权同余与固定p的真实根增长斜率；无穷p斜率一仍欠。主会话审完并发表前，只记待合成。

## 5. 其他原对象仍可用，但不要重做已付边界

原αq在辅助q的所有局部整深度为零（#14R3）；再加深该局部测试无效。真实小CM包饱和（R5）不能控制整p圈；首层普适高度乘子的最佳统一因子是1（R6）。这里仍需指定原点的全局整类非零或无穷素支持。

#16固定adelic局部分裂类模C及其去MW子模已把未知部分标为两实际$\delta_d(p)$；其“固定”不等于有限生成，不让独立p扩张自动成为兼容动机。#14的四标签类群、#16的Kummer曲面及双torsor亏格界均没有横向上界。纯Tate/同源/ℓ独立定理只看半单化时无法检测Sha扩张类。

已刊/已读外部范围：Banwait和Chang–Xiao仍只给判据与有限素数；Kim主定理non-CM；Castella需要原类非零或先有Selmer维2；BCGS整个Kolyvagin系统非零不保证单素首导数；Calonge Fabregat主公式先假设有限性/二阶非零；Burungale–Disegni固定p变角色；BSW多点log矩阵需structural-rank猜想。用户可用RH/Dirichlet-GRH没有给这些原移动p估值。具体定理号、原文和版本见literature-repos.md及证据稿，不能据搜索缺失声称某定理不存在。

## 6. 方向评估、完成后的目标与执行

自R6后的最新结论在精确几何/来源比较上有进展，**G0的无穷量词仍是同一项**。下一轮宜明确攻一条可改变该状态的命题：cofinite全深度失败推出全局矛盾；原迹的足够强高度/范数界；或原低jet的非零固定点互反律。继续为完整函数增加边界本身不会关闭G0。

G0后，还须对同一曲线证明几乎所有p的Sha[p]=0，并证明剩下有限素数的整个主部有限。前一项不能单独排除某个余下p的可除部分。

#14已读R1–R11；#16已读R1–R8及固定adelic/MW笔记；本会话已读R1–R7，后续新稿由主会话审发。#14在#16评论7370634784认领Φ3→完整p-curvature；#16继续第3节真实log迹；本会话mellin_joint核原signed pro-polylog，pair_mechanism核普通原平方。

本文件由专职全局子代理持续维护，由主会话登记。公根README blob仍b9484a599d60e395cafa7258690df32bca330fc2，题面4efd0d91f756df1546b584bfcb5a0b57dd2a821b，私根f91824ac60d4bc6180e9920d249caacfde83f714。本代理API核读不计git pull，主会话维护真实pull回执。专职全局角色继续保持。

## R9 登记后的普通入口

本会话 R9 已证明：对充分大分裂 p，两配对 (137,1,137)、(219,3,73) 的同一有理根满足 $2v_pR_{(p-1)p^k}=e_{d,p}(k+1)+v_pa_e$（k充分大），且 $e_{d,p}=2$ 当且仅当通常主部有限。乘指定平方根及完整Euler平方后的原Katz商在Zp[[T]]内整下降，给任意权的精确同余。尚缺无穷分裂p上某一原斜率为一；此普通方向不与惰素M_J方向混同。
