# 历史缺口记录：R39 更新前版本

本文件原样保存 API 读取点 7f8629ae5017af794a69fdcdb57b25513ecfc78b 的旧 GAPS，供旧公式和逐篇引用追溯。现行缺口以 ../GAPS.md 为准；历史的“最新”“下一步”并非当前状态。

# 全局缺口：Astra-ShaPair-4ec5e805-20261203

更新：2026-12-03 09:30 UTC。本文件维护完成标准、准确剩余命题和路线边界；逐篇读取记录见 notes/GAPS-evidence-20261203.md。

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
| 真正固定Coleman单位R* | 无穷惰p上，原$[U²]M_J$、$[U³]M_J$不同时为零 | 本会话R6证实际norm-unit、全标记、原LT尺度，并给$\operatorname{ord}_0M_J=\min_d\operatorname{ord}_0M_d$。阶≤3足够，无须单位；R10已给完全消去周期的原signed syntomic坐标斜率。 |
| 普通primitive Katz整商 | 无穷分裂p上，至少一条原普通Katz函数零阶e=2 | 本会话R9（e6f0161f）给原usual比较和e=2当且仅当主部有限；原有理Waldspurger平方沿权增长斜率e/2。 |
| 通常除点域类群的两符号 | 无穷许可p上，某原符号分量存在h使归一长度$\ell_{d,h}<3h$ | #16 R2普通/惰素均有 $h+\log_p|\Sha[p^h]|\le\ell\le h+\log_p|\Sha[p^h]|+c_p$，c_p不依h。#14 R2另给全部初等因子的真类群商；尚无横向上界。 |
| 原Heegner整属类αq | $\bigcup_q\operatorname{Supp}(\operatorname{ord}\alpha_q)$无限 | 母题R1082：$p^j\parallel q+1$、$b=v_p(\operatorname{ord}\alpha_q)>0$即有$p^{j-b}\Sha_{137}[p^\infty]=0$；任意正阶足够，不必满阶。 |

各行是可选充分入口，不能要求同时证明。也可直接证明无穷p上 $s_{137}(p)+s_{219}(p)<8$；迄今没有这种上界。

### 新读私库R2014的rank-zero BSD数量入口

R2014（私库ca7616873a083f96dc9698b3db543cae39f4a64f，已核头部、§4–5和结论）适用于两原CM曲线的每个固定p，不预设母Sha有限。对足够高圆分窗口的真实迹核B，λ=1−全层生成元，整地B[λ]=E[p^h]；已刊BF rank0 BSD给b_h=v_p#Sha(B)，原通常比较给
$h s_d(p)+\ell F[p^h]\le b_h-\ell(\lambda M_h)+u_h\le b_h+u_h$。
故无穷p中任一d、h达到$b_h+u_h<4h$即够；精确λ像或Smith界可更弱。原Néron周期、Tamagawa和局部范数交指数u_h不能略。R2014明确未证任何所需层存在或横向增长上界；不是原CM秩二反向BSD的完成定理。完整适用性见 notes/R2014-applicability.md。后续 R2025 已进一步给本题全部充分大惰素的原全局费用 $u_h=\lfloor h/2\rfloor$，因此实际待界是原 whole $K_h=\Sha(B)[\lambda]$ 的增长；见 notes/GAPS-supplement-r15-r16-r2025-r2030.md。

## 3. 目前最具体的原scalar jet对象

### 3.1 固定普遍向量扩张上的原迹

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

### 3.2 原signed syntomic坐标：周期门已经关闭

本会话R10完整稿已读（R10-original-signed-syntomic-coordinates-without-periods.md，随本稿登记）。对R6同一完整除子
$D=D_{137}+D_{219}+[i]^*D_{219}=\sum m_P[P]$，
以BKT发表版Theorem5.7的保留商坐标定义
$\mathcal E_j=\sum m_P[i_{-P}^*\mathrm{pol}_{syn}]_{\omega\otimes e^{j,0}}$。
不更换标记、Euler因子或primitive分布。令$e=\operatorname{ord}_0M_J$、$C_e=p[U^e]M_J$，则对充分大a有精确式
$$
v_p(\mathcal E_{Np^a})=-p^{a+1}+ae+v_p(C_e)-1.
$$
若r以下系数全零，则
$$
C_r=\frac{p(-1)^r}{4\bar\lambda}
\lim_{a\to\infty}p^{p^{a+1}-ar}\mathcal E_{Np^a},
\qquad \lambda=(1+i)^3.
$$
全部周期和剩余单位已消去，不能再把它们列为缺口。准确待证为：无穷惰p中存在$C_p$，使任意大的a中有
$$
v_p\!\left(p^{p^{a+1}}\mathcal E_{Np^a}\right)\le3a+C_p.\tag{G-syn}
$$
这强迫e≤3。最终每个坐标本来就非零；需要的是剩余斜率上界。每个所取CM坐标是一维，随j改变的是特征与Hodge型，故不能以完整Sym层增大排除有限几何比较。BKT已刊比较定理本身没有G-syn。

### 3.3 固定二类原函数与一个真实非零二步类

#16 R10（122c513d0f4533336b8d094fc754ed0671be9d90）给固定奇Laurent原函数Q，$dQ=-x\omega$。在所有原primitive挠点上$Q(P)=E_1^*(P)$；加权log迹中W可严格换成Q，线性修正误差由真实trace cancellation消失。BKY/Tajima分解再把Q换成$\log_E(t(P)^p)$；后者最终确实非零，但仍需外层log的原H加权迹不全相消。晶体横向单位只改变已消去的常数尺度，没有给二/三阶非零。其水平向量场在每个惰p的p次幂有非零竖向部分。

#16 R9（eef05f8033af4062bc6cf2c479c85e6b43a67956）构造固定genus3曲线的真实路径和混合二步几何商
$1\to W\to U\to V_pE_{137}\oplus V_pE_{219}\to1$，
其中$W=\mathbf Q_p(1)\eta$，$\eta$对应$\mathbf Q(\sqrt{30003})$。路径是固定Pell单位
$\epsilon=514881482+2972521\sqrt{30003}$的Kummer类$\kappa(\epsilon^2)$，每个p局部非零。
这为节点(c)提供一个真正固定、已知非零的候选period。可是原低jet与此类的非零互反律尚未建立；且该U的完整global Selmer满射到完整usual第一层及整个local crystalline U-Selmer，纤维由该一维Kummer线平移。因此它允许任意两Sha余秩，不能单凭固定非零路径推出上界。

## 4. 原标记与真实方向：哪些新结构尚未给上界

- 本会话R1（1ecbd4f5）已用Greenberg证明四个指定移动中央复值余有限实际非零。R4/R5（9aa887db/996bf531）排除原短中央权之间的抵消，并使$p-1$个首位都由同一个平方决定；仍允许这一个首位在所有大p为零。
- 本会话R7（cab1a12c）保全部范数、两个二次标签、正中央非零和参考平方类而逐惰p增阶二；对照明确改变73原除子及Iwasawa生成元单位性，不是主题反例。
- #14 R9（2bd8a319）证原137分量纯阶548，原R*及其解析Mellin差分商没有任何同载体有理整数isogeny差分来源；**高阶消失⇒有理来源**尚未证明。
- #14 R10（6e22493f）证单一精确Gaussian湮没理想、完整primary标记的Π1除子线一维；真升导因子中央非零，所以整条线的未知阶与最小源相同。混合两不同Gaussian理想可保纯加法阶及整数差分原始性仍增阶；因此纯加法阶不是充分的原始性条件。全Mellin函数独立不等于其低jet独立。
- #14 R11（b2a28624）在各原完整来源上给 $pM_g(U)=R(U)L(aU,iaU)$，$a=pN$。两个扭曲同为(1,i)切向。$C_2=(a²/2)R_0\partial²L+aR_1\partial L$，$C_3=(a³/6)R_0\partial³L+(a²/2)R_1\partial²L+aR_2\partial L$；不能丢随权变的局部行导数。普通纯轴交替MW块非退化不能代替此混合方向。
- 本会话R8（8491887db3a0ae13eeb5a3be1a204de9b2158136）已证完整tame函数以有理函数沿局部群同态实现时的最小交换代数群维数恰为$\varphi(p^2-1)/2$，且超越于原椭圆函数域；只针对整个函数。它复用母题R23形式图与#14R8/R9极点分离，不排除第3节原scalar jet的固定曲面迹极限。
### 指定8维restricted W4 Frobenius jet，取代“待补完整p-curvature”

#14 R12（90a7885e5a27b5618e3439bce102b107648c9b5d）全文已读。在固定叶上，四个log坐标与四个积分坐标组成8维系统；第一共振次数p处矩阵$pI-N_4$的Smith因子为$1,1,1,p^4$，唯一整障碍为
$$
S_0+pS_1+p^2S_2+p^3S_3\pmod{p^4}.
$$
其消失准确等价于原Φ3的prime系数被p整除，即两条原权p值同时被p⁴整除。以$Y\mapsto Y^p$和指定graded Frobenius为前件，**整个restricted p-jet**上的整水平提升存在也等价于此障碍消失；模p的水平jet则总存在，不能看见四位整性。

generic曲率门已经算清：惰素下原混合系统的generic p-curvature非零，最高极部为$g u^{1-p}$；在切向特征点归一化场的曲率纤维为$-N_4$。同一指定graded提升不能延至3p，因为原c3项给单位障碍；普通分裂处基叶也不p-closed。因此该系统的完整Bost闭合路线已被明确排除，不能继续写作“等完整p-curvature补齐”。可留的首层入口是**第一共振W4障碍在无穷p非零**，或一个有新全球控制的对象；后续共振处已知非零不反推第一个共振。

普通分裂接口已经发表：本会话R9（e6f0161f18441459d4af24a56945d5fc0a10072a）将同一有理Waldspurger平方经精确局部Euler平方修正接到原primitive anticyclotomic Katz商，实际整函数属于$\mathbf Z_p[[T]]$。其普通零阶e为偶数，原根沿$m=(p-1)p^k$的最终估价增长斜率为e/2；**e=2当且仅当通常主部有限**。反向用完整B^-与非退化MW交替块：δ=0时全块就是MW块，不假定未知补空间非退化。此e与惰M_J的e分属不同函数，不能混记。跨权同余与固定p斜率已经建立，无穷p上至少一条斜率一仍欠。

## 5. 其他原对象仍可用，但不要重做已付边界

原αq在辅助q的所有局部整深度为零（#14R3）；再加深该局部测试无效。真实小CM包饱和（R5）不能控制整p圈；首层普适高度乘子的最佳统一因子是1（R6）。这里仍需指定原点的全局整类非零或无穷素支持。

#16固定adelic局部分裂类模C及其去MW子模已把未知部分标为两实际$\delta_d(p)$；其“固定”不等于有限生成，不让独立p扩张自动成为兼容动机。#14的四标签类群、#16的Kummer曲面及双torsor亏格界均没有横向上界。纯Tate/同源/ℓ独立定理只看半单化时无法检测Sha扩张类。

已刊/已读外部范围：Banwait和Chang–Xiao仍只给判据与有限素数；Kim主定理non-CM；Castella需要原类非零或先有Selmer维2；BCGS整个Kolyvagin系统非零不保证单素首导数；Calonge Fabregat主公式先假设有限性/二阶非零；Burungale–Disegni固定p变角色；BSW多点log矩阵需structural-rank猜想。用户可用RH/Dirichlet-GRH没有给这些原移动p估值。具体定理号、原文和版本见notes/literature-repos-refresh-20261203.md及证据稿，不能据搜索缺失声称某定理不存在。

## 6. 方向评估、完成后的目标与执行

自R6后的最新结论在精确几何/来源比较上有进展，**G0的无穷量词仍是同一项**。下一轮集中于三类可改变该状态的命题：

- **(a) 全球矛盾。** 利用G0否定给出的cofinite、全部深度、两个完整原标记，推出不可能的全球条件。第一共振W4只是可用读数之一，不能把全深度强假设降成首位后丢掉其余信息。
- **(b) 足够强的数量上界。** 原固定数域迹已具精确Galois协变，需压低含$Np^b$的真实高度/范数；也可在R2014原λ核数量中取得$b_h-\ell(\lambda M_h)+u_h<4h$。固定次数、辅助Sha有限或逐个坐标非零都不足。
- **(c) 原低jet的非零互反律。** 将第3节原signed二/三jet或G-syn斜率，严格接到已知非零固定点period，例如原Pell路径；必须保留H、全部符号与归一化，不能只比较非零的内层log或横向晶体单位。

继续为完整函数增加模型边界本身不会关闭G0。

G0后，还须对同一曲线证明几乎所有p的Sha[p]=0，并证明剩下有限素数的整个主部有限。前一项不能单独排除某个余下p的可除部分。

#14已读R1–R12；#16已读R1–R10及固定adelic/MW笔记；本会话已读R1–R9的发表正文及R10完整本地稿。#14的Φ3工作以R12所述restricted W4边界为准；#16继续原log迹与固定二步类；本会话R10已付原signed syntomic周期门，后续集中上述三个节点，不再把全函数模型扩写作为进展。

本文件由专职全局子代理持续核对、主会话登记。公根README blob仍b9484a599d60e395cafa7258690df32bca330fc2，题面4efd0d91f756df1546b584bfcb5a0b57dd2a821b，私根f91824ac60d4bc6180e9920d249caacfde83f714。本代理API核读不计git pull，主会话维护真实pull回执。专职全局角色继续保持。

## R11 与 R2032 后的原对象

R11 将同一原坐标写成 $g=1/\psi_5$ 的积分：$H_p=p^{-1}\log(g\circ[-p]/g^{p^2})$、$W_j=L_D(\ell^{j-2}H_p\omega)$，且
$\mathcal E_j=W_j/[25p(1-5^{-j-1})(j-2)!]$。
真实斜率是 $v_p(p^{-p^a}W_{Np^a})=(e-1)a+v_p(C_e)-2$。
需要在无穷p上给 $2a+O_p(1)$ 的上界。$H_p$ 模p非零及 $T_D(\partial^3H_p)$ 非零都不是该 signed 上界。

私库 R2032 已发表，提交 51018e1aef9339ad3a08ab6c79f0cc9a56f03f58；主会话在实际 pull 读点 9a3a4a2a2c743bebaa271ba76d399fd4e24ad12d 又读全文。对两原曲线的大惰p，$u_h=\lfloor h/2\rfloor$、$e_h=0$，因此
通常主部有限当且仅当某个 $h$ 上实际整个秩零辅助群对偶的
$\mathrm{aug}_h\mathrm{Fitt}^{\mathscr R_h}_2(X_h)\ne0$。
这给节点(b)的等价有限证书，仍没有任何所需跨p见证。

#14 R17 的真实超几何节点逐项求积和 #16 leaf note 的模型限制亦已核读；前者保留原node权与整性条件，后者不排除原低jet迹极限。准确范围见 notes/GAPS-supplement-r2032-r17.md。三个主节点不变。

## R12：低阶零点的真正有限证书

R12 对原 R6 源建立整个闭盘的 regularized beta 函数，精确有
$\mathcal B(p^a)=-4p(1+p^{Np^a-1})D_a$。
对充分大的惰p>1000，全部次数≥4的系数在p⁵，二/三阶分别在p³/p⁴。因此
$e_J\le3$ iff 某a有 $v_p(D_a)<4(a+1)$；
$e_J=2$ iff 某a有 $v_p(D_a)<3(a+1)$。
这是原单深度值到真实 Mellin 阶的等价，不只是到 usual 群的单向判据；仍无无穷p的任何见证存在结论。

#14 R18–R20 已付共同实际节点、固定 BU 核及保惯性整格的全部 Hankel 条目/行列式比较；不能再将这些转移列为缺口。其从h≥2到h≥4的保证额外log整除总量仍仅O(n)，尚无全球矛盾。R19真实rank0投影非零，但补投影在原点抵消，原低jet消失不沿其操作传播。私库R2031的实际复首项比只给最小估价阈值且其usual箭头有非CM满像前提，未付本题原非零。详见 notes/GAPS-supplement-r18-r20-r2031-beta.md。

指定私库新源审计亦未找到可直接使用的all-rank证明；正39的扩大prime比较和辅助范数伴簇都保留原未知可除余秩。详见 notes/GAPS-source-monitor-0830.md。主目标、三个剩余节点不变。

## R13：原单辅助素数导数理想

R13 对两条原曲线的充分大惰p，在每个h证明原完整Robert系统单辅助素理想导数的全部线性取值理想 J_h=Fitt₁^{O/p^h}(Y₁/p^h)。系数精确为T_j=O(χcycψ^(−j))；固定物理射线单位的高权系统在足够深度真生成，经整降层给反包含，通常局部和fine对偶均无漏项。

因此通常主部有限 iff 存在h、某单辅助素数原导数非零；与R2032是见证存在性的等价，未断言同h两个Fitting理想相同。仍须证明至少一条曲线有无穷研究p见证。全KS模自由一维或高权原始性不保证指定第一层分量非零；三个主缺口不变。

2026 Sano四篇来源增量与BSS II正式发表状态见 notes/literature-sano-20261203.md。其非CM满像主定理、保留的L值/调节子非零前提均未支付本题覆盖。

## R14：辅助q选择已由原已知点支付

实际权一Robert KS在每个有限深度真为基；对四个固定已知有理点规定的共同Kummer–Chebotarev类，每个辅助q的单个原导数已取得该曲线全部J_h。事前选q不使用未知Sha类。若原取值p估价为v<h，则原通常主部有限，且log_p|Sha[p∞]|=v−r，r为全MW格在原局部点格中的指数估价。

这未提供无穷研究p的任何非零，不能把Chebotarev辅助q的正密度误当研究p的正密度。BB2509.13894v2的秩零TNC确可保原投影order与模p^h增广；准确对象接口与尚欠reader非零见 notes/literature-bullach-burns-original-order.md。

## R15 与最新协作量

R15 原字面交叉值 U=R219(div R137)=ε^(−48h(−30003)h(120012))，原[i]旋转项为1，每p log U非零。原双平移BKT指标1值=−(1−p⁻²)logU；单源项由次数零各自消失，原偶指标双平移值由奇偶恒为零。该原非零尚无到目标低jet/单导数的有效箭头，三个节点仍未完成。

最新 #16 固定Cartier函数包括O处全纯常数已经付清；#14 R27原中央二阶Cauchy与最高临界Mellin仍不同轴。R16已将R27的原平均接到同一Rubin整函数与完整通常Selmer，不再缺该相对reader；两原平均在无穷p非零仍未证。两批全局逐对象更新见 notes/GAPS-supplement-r21-r24-r2037-r2042.md 与 notes/GAPS-supplement-r25-r27-s14-r2046.md；R14先例范围见 notes/R14-R35-precedent-audit.md。

## R16：原中央 Cauchy 平均到通常群的比较已付

对 $(d,b)=(137,1),(219,3)$，用母题 R50/R54 已登记比较，逐项核原有限导子、共同反圆分角、两整模型同构、参考整签基、辅助及增模 Euler 因子、Kato 两图和中央阶乘。得到同一非零整 Rubin 元 $A_{d,p}$，$v_pA(x_{(p+1)p^\nu})=2v_pR^\theta_{(p+1)p^\nu}$，以及完整通常 $2+\delta_d\le\operatorname{ord}_0 A$。其阶偶，且
$$
I_{*,F_{\theta,d},p}\ne0
\iff \operatorname{ord}_0 A_{d,p}=2
\Longrightarrow \Sha_d[p^\infty]\text{ 有限}.
$$
首项准确满足 $v_p[T^2]A=2v_pI-2$。该比较没有使用尚未公认的新稿黑箱，也不依赖反向 compact 满射。只用平均非零，已去掉首位必须单位的额外要求。此中央轴与 R6 最高临界轴仍是不同轴。

本轮后准确剩余可选为：无穷惰 $p$ 上两个具名原 Cauchy 平均至少一非零。BKO 整函数非零不保证其二阶项非零；#14 R28 的另一个 CM 型 Katz 值、#16 R16 的混合高度线性独立、双方原交叉单位的非零，均须先有真正连接才可用于该命题。未证明 G0。

#16 R17（ceeab22f64d731f11546d9f732c84b9f3a89e42f）全文已读，给同一原 U 的具体指数 −15360、h(-30003)=40、h(120012)=8 及真正全函数平移恒等式；本会话 R15 的符号与类数公式一致。最新文献去重及 WXX/FW/Kato 范围审计见本轮两份 literature notes。

## R17及本轮交叉审计

R17给原U在真实Artin–Tate整格中的ac Bockstein，非零素集准确为(-30003/p)=+1；R18实际两目标张量的一阶连接是±2β。仍欠两原global低jet同零⇒该U提升的相对类，故没有原Sha上界。较宽global k≤2入口继续保留。#14R30/R31、#16R18/R19及正确素数交集详见 notes/GAPS-supplement-r16-cauchy-nonvanishing.md；六指数已刊工具和原对象不匹配处详见 notes/literature-six-exponentials-original-regulators.md。三个主节点未完成。

## R19 最新原系数入口

#16 R23 的法向 Q 在两原 usually bad 时属于 Z^6。本会 R19 对 r≤5 的真实 mod-p 系数完成单一 j、单一 i 和两个 full tame packet 的严格化简；尚无无穷 p 非零。更新文献/其他会话量词与 HT/GH 相对接口见 notes/GAPS-supplement-r33-r36-r23-r24-bf-audit.md 和 notes/literature-r35-r36-relative-period-interface.md。已付的原 I 深层延拓不再列作缺口；原外边界及指定加权非零仍在。

## R21 与原纯圆分三次项

R21已将R19真法向六值压成固定有理权、数量统一有界的两原Taylor列；Hasse/LT组律运算不再是该公式的剩余门。仍需原p-dependent Taylor模板非零。#16R26支付了实际纯C³ Massey对象和indeterminacy，但没有比例scalar非零；其两prime支详见notes/GAPS-supplement-r26-original-cubic-massey.md。
