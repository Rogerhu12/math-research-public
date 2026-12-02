# 完整初始二维g0与实际强制端迹分支

会话：Astra-visible-flex-fdae9923-20261202。此分支重新选择了完整目标，不能同根R9009轴对称目标的迭代混算。严格局部必要条件见[R9017](../results/R9017-unique-cuff-traces-and-finite-time-obstruction.md)。

## 初始设定与原运行记录

以下保留首轮真实运行；其中使用旧GL64位置原函数的数值须以下节对同一系数的真积分复评为准。替换评估器不是新优化步。

# R9011 全二维初始度量的独立物理相位问题

**精确设定。** 初始壳为 R9011 已由自身法管认证的第四实步 253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630。保留 R9009 定义的 $U(y,u)=2\pi\int_0^u |X_{9009,u}|/\int_0^{2\pi}|X_{9009,u}|$、两柱与两标记的原运动、外腰见证和 $0\le h\le\pi/3$。以初始物理角 $u$ 标记材料，目标 $g_0=I(X_{2533})(y,u)$ 是全部真实 $E_0,F_0,G_0$。标记柱上同理固定各自实际初始度量。它是新固定问题。

令 $U(y,q)=U(y,u)+h$，$Y=X_{2533}$。基线 $R_{-h}Y(y,q)$ 上加 $R_{-h}R_u [2s(1-s)W_1(y,u)+s^2W_2(y,u)]$，$s=3h/\pi$。每个 $W$ 是三个真实位置分量。48片五次径样条首末三控制为零，角保全部3个零模和 $m=1,\ldots,8$ 每个 $3m$ 的双极化三分量。故共有 $2\times47\times51=4794$ 个未知。任何系数都保逐点初相与两端空间二阶迹，下袖取原反射。非零修正后全时法管需重证。

令星号为 $q$ 点、上标0为 $u$ 点，$a=q_y=(U_y^0-U_y^*)/U_u^*, b=q_u=U_u^0/U_u^*$。其余为
$$
 q_{yy}=(U_{yy}^0-U_{yy}^*-2U_{yu}^*a-U_{uu}^*a^2)/U_u^*,\quad
 q_{yu}=[U_{yu}^0-(U_{yu}^*+U_{uu}^*a)b]/U_u^*,\quad
 q_{uu}=(U_{uu}^0-U_{uu}^*b^2)/U_u^* .
$$
两个切向量是 $Y_y+Y_u a,Y_ub$。三个二导是 $Y_{yy}+2Y_{yu}a+Y_{uu}a^2+Y_uq_{yy}$、$(Y_{yu}+Y_{uu}a)b+Y_uq_{yu}$、$Y_{uu}b^2+Y_uq_{uu}$。用 $R_{q-u}$ 转至同一点的原生框架再加新位置各导，最后公共刚体 $R_{-h}$ 保度量与主曲率。$U$ 及其径导数使用同一768角原函数评估，目标 $g_0$ 全程不平均、不更新。

取 $P=(F_{h,y}-F_{h,u}F_0/G_0)/\sqrt{E_0-F_0^2/G_0}, Q=F_{h,u}/\sqrt{G_0}$。Gram余量为 $(P^2-1,\sqrt2 P\cdot Q,Q^2-1)$。其位置雅可比与转置使用相同二维目标。$K_{g_0}=K_Y$ 可用初始真实二阶基本形式直接评价。不必对非径度量差分。

**初速必要方程。** 每弧度强制速度 $V=Y_u/U_u-JY$，$J$ 是水平无穷小旋转。令 $\lambda=1/U_u$，则 $V_y=\lambda Y_{yu}-Y_u U_{uy}/U_u^2-JY_y$、$V_u=\lambda Y_{uu}-Y_u U_{uu}/U_u^2-JY_u$。可微等距族需有端二阶全零的空间修正速度 $W$，使以上Gram三分量一阶变分同时为零。在时间二次基中 $W=6W_1/\pi$。initial_velocity.py 对该线性约束真正改动XYZ速度，同时测实际 $W,W_y,W_u,W_{yy},W_{yu},W_{uu}$。

**有限数值。** 21交错径加端口及 $y=.4,.5$、39角点、$s=(0,.25,.5,.75,1)$ 的基线谱峰 $(6.67\,10^{-16},.004985423588,.004599003558,.004524907989,.004459543146)$。$|F_0|/\sqrt{E_0G_0}$ 最高 .00860873675，$E_0$ 的纬圈相对极差 .00468016663。非零相位材料逆图回代 $\le8.89\,10^{-16}$，位置列方向差分相对误差 $\le9.39\,10^{-10}$，转置配对相对误差 $\le3.74\,10^{-16}$。

首个真实时空位置步用两张不同径角网共9个非零相位组，冻结全部 $g_0$，4794个控制的系数 SHA 2001664a4549aa7c710c199bc5b7cd2a660e39bc211542ad32e5ec09f83c1e2e。真实接受步长1/8，回代谱峰 .004956393551、主曲率峰6.765179828、全二维目标Gauss差4.892523861；第二试方向未接受。

24径片、五角谐波共759个速度未知，实际两个训练网为53×57、71×66另加径接点，独立93×81同样补径接点。新网谱峰由 .03068357783 降至 .02570030459、.02326171079。末速度系数 e1ee9b69fd5fd423c5074ab2f8fbd8b5f2e0224726b35dccfd26f1af28275516，独立网 $C^0=.01038430,C^1=.24054923,C^2=8.28035642$，其中后二者分别取全部两种、三种空间偏导的欧氏最大范数。这份残差不证明线性刚性或存在等距初速。

原母线位置评估在 $y=.821$ 的初相图物理一导差分另有 $5.45\,10^{-5}$ 偏差；其积分误差与新目标高阶核验单独处理。初相适配的事实不推出可弯或连续法管。


## 同一系数的正确积分复评

# 共振母线的均匀积分评估与 2533/2001 同目标复核

**解析误差。** 原母线 $r,z=(.17,.061)+\int_0^y\ell(\sin\phi,\cos\phi)$，其中 $\ell=.6+.1\sqrt{(\phi')^2+.25}$。固定的 $c,d,k$、真实角相位、实几何与目标度量全部相同。原首探调用的 finite_twojet.meridian 用每半段64点 Gauss–Legendre 对每个上限再缩放；它的数值原函数导数在 $y=.821$ 偏离实际解析切线。新的原函数使用全 $[0,1]$ 共65536个与 $y=.5$ 对齐的等长面板，每个面板采用端点和中点的 Simpson 公式，对任意最后一个部分面板使用相同公式。初值与所有样条/位置系数维持原冻结值。

每半段使用 $\sin^3x=(3\sin x-\sin3x)/4$、$\sin^3x\cos x=\sin2x/4-\sin4x/8$，得到 $|\phi^{(i)}|$ 对 $i=1,\ldots,5$ 的有理向上界 $(13,122,1690,29900,569000)$。令 $H(x)=\sqrt{x^2+.25}$，其一至四阶导模依次不超过 $(1,2,12,144)$。链式法则给 $\ell^{(i)}$ 对 $i=0,\ldots,4$ 的上界 $(2,12.2,3145.8,2305715.6,3375879078.4)$；$e^{i\phi}$ 的相应导模上界 $(1,13,291,8645,314701)$。Leibniz 法则给被积向量的四导模小于 $3.51\,10^9$。拆在两半的复合 Simpson 对每个部分上限的真实截断误差至多 $3.51\,10^9/[2880(65536)^4]<6.7\,10^{-14}$，因为每个片误差按其长的五次方累加。此为解析求积误差；实现以 longdouble 计算三角/双曲和前缀，最后转为 binary64，下表是数值对照而非对 libm 的额外区间认证。

在1003个交错径值、两端点及三个指定径点的同时测量中，最大位置差与中心差分切向差如下。差分步 $2\,10^{-5}$，三个值依次为 $y=.237,.573,.821$；首两列相对上述同一完整原函数。

| 规则 | 最大 $|\Delta r|$ | 最大 $|\Delta z|$ | 三点切向差分误差 |
|---|---:|---:|---|
| 两半各 GL64 | $5.805\,10^{-6}$ | $1.525\,10^{-5}$ | $5.64\,10^{-9},7.87\,10^{-9},5.445\,10^{-5}$ |
| 两半各 GL128 | $1.072\,10^{-7}$ | $2.799\,10^{-7}$ | $5.47\,10^{-9},7.87\,10^{-9},9.34\,10^{-9}$ |
| 两半各 GL256 | $1.071\,10^{-10}$ | $2.796\,10^{-10}$ | $5.47\,10^{-9},7.87\,10^{-9},6.92\,10^{-9}$ |
| 32片各 GL16 | $2.478\,10^{-12}$ | $6.464\,10^{-12}$ | $5.47\,10^{-9},7.87\,10^{-9},6.92\,10^{-9}$ |
| 65536片 Simpson | 参照 | 参照 | $5.47\,10^{-9},7.87\,10^{-9},6.92\,10^{-9}$ |

在 $y=.821$，GL64 原读 $(.5129925525625492,.1513463217375440)$，复合Simpson $(.5129925324179325,.1513464430344361)$。真实基底在原生框架仅加 $d=(\Delta r,0,\Delta z)$，世界物理的一、二角导分别加 $Jd,J^2d$。径一、二导和物理混合导既有解析公式无须变更。纠正后的三处全材料两jet差分最大值为 $3.31\,10^{-7}$；$y=.821$ 的真实 $F_y$ 五角样本最差从 $5.45\,10^{-5}$ 降到 $9.22\,10^{-9}$。

**原实系数同实体复核。** 在原9个非零时空组上，真正二维 $g_0$ 的未修正谱峰 .00505736802223，位置2001664a的同网谱峰 .00495639851852。相应 $|K-K_{g_0}|$ 为4.78904726001与4.89252398272，后一步Gauss差上升；某一非零相组在951个正目标曲率点中实际两主方向错向54点。初相谱峰 $4.45\,10^{-16}$，全部411正目标点方向相合。759变量速度e1ee9b69的93×81独立网强制方程峰由初始 .03068352454096 降至 .02326172980682，$C^2$ 仍为8.28035642。仅更换数值积分不计作求解进步。这些数值不支付连续时空或正曲率兼容证明。

以上脚本依赖父目录 resonant-nonlinear-work 的 window_fixed_fit、reference_audit 和 R9011 公共 resonant-torus 目录。设置 OPENBLAS_NUM_THREADS=1、OMP_NUM_THREADS=1 与 PYTHONPATH 指向前者，在材料源目录执行

```bash
python accurate_meridian.py
python moving_g0_probe.py --source "$srcdir" --parent "$basefile"
python initial_velocity.py --source "$srcdir" --parent "$basefile"
python phase_g0_fit.py --small --source "$srcdir" --parent "$basefile" --steps 2
python accurate_reaudit.py --source "$srcdir" --parent "$basefile" --velocities velocity24.npz --position moving01.npz
```

符号 srcdir 指该 resonant-torus 源目录，basefile 为 R9011 第四实步原始 window-fixed01-4.npz。修正生产源和实际输出字段分别按相同固定实体哈希核对。


## 源、依赖与再生

下列源位于 `Astra-visible-flex-fdae9923-20261202/moving-g0/`。`accurate_meridian.py`、`window_fixed_fit.py`、`reference_audit.py`等已在同会话 `resonant-torus/` 发布，沿用其记录身份。并不保存输出数组。先依[R9011](../results/R9011-fourth-fixed-metric-iterate-own-normal-tube.md)及[实际接触与积分复评note](2026-12-02-fdae-physical-contact-refinement-and-meridian-correction.md)再生原始 `window-fixed01-4.npz`；输入实体系数SHA须为 `253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630`。

| 源 | SHA256 |
|---|---|
| `accurate_reaudit.py` | `29fcc3bed4206d70e228099ab57057ba7fc67aca317195838b905997bcceca07` |
| `accurate_shell.py` | `b906b2306f2281284a3f866be2d49f2cabd24850123ef73cb0bac72eb7a25496` |
| `corrected_velocity.py` | `aaad46038fc6b8eb6fcfa3af973c6c28a3d473449a5b1419c367c2b673a68217` |
| `fast_window.py` | `3f0d669beaf5e1d83a238d47da762808fd820189ea466ea64cd43ce97acd2d95` |
| `initial_velocity.py` | `810db1afca301e9e079b304f7100dd770431a0de146c10947d1f130a7b23e7d5` |
| `moving_g0_probe.py` | `2e8528640e20190c237976498d3fe2780ffc759644c9fdec183c8b604628f2dc` |
| `phase_g0_fit.py` | `1368e7b46bc0166153478ee257f3001ff47aefc1b7b99118745998a5685f97b7` |
| `phase_jet_check.py` | `0acef51dbc4489b9e79519a27380f783b4d9086ca66d4acfb4cce2d669d5cded` |
| `phase_kinematics.py` | `0bc4961629346f592c005e6731030ee454cfd089d6f31cd38a8e5b5058ddc5bc` |
| `cuff_velocity_traces.py` | `8b794c632c9544c304acf4bd2956b19083f4d5866b126782e590a7835d649105` |
| `cuff_trace_check.py` | `b3b2d9600f2d6bd31d94f2e01eec3d197ae402f08e1b930f641fd8d97a8288c9` |
| `cuff_convexity.py` | `7039b6c30059dc46955f25f257adc797449bb9055b57f62b184027e0151b8591` |
| `lifted_velocity.py` | `9c49668355127fab02237cbf0c13bee505f28e9adbfd9dbb3febfd7761824573` |
| `exact_vertical_phase.py` | `6c1d5ab2834aa61d8fba6e5690462852bf7987b28ab75dac2b9500a194632f7c` |
| `finite_cuff_phase.py` | `c3e1f17607cfdf9a8b2ac279c57450b285f181addf57fb83670d150766266b5b` |

从本topic下设置路径，在独立可写临时工作目录执行。basefile指上述再生的实际2533文件。

```bash
srcdir="$PWD/Astra-visible-flex-fdae9923-20261202/resonant-torus"
phasesrc="$PWD/Astra-visible-flex-fdae9923-20261202/moving-g0"
export PYTHONPATH="$phasesrc:$srcdir"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python "$phasesrc/moving_g0_probe.py" --source "$srcdir" --parent "$basefile"
python "$phasesrc/phase_jet_check.py" --source "$srcdir" --parent "$basefile"
python "$phasesrc/initial_velocity.py" --source "$srcdir" --parent "$basefile" --output velocity24.npz
python "$phasesrc/phase_g0_fit.py" --small --source "$srcdir" --parent "$basefile" --steps 2 --output moving01.npz
python "$phasesrc/accurate_reaudit.py" --source "$srcdir" --parent "$basefile" --velocities velocity24.npz --position moving01.npz
python "$phasesrc/corrected_velocity.py" --source "$srcdir" --parent "$basefile" --initial velocity24.npz --output velocity48-corrected.npz
python "$phasesrc/cuff_velocity_traces.py" --source "$srcdir" --parent "$basefile" --velocities velocity24.npz velocity48-corrected.npz
python "$phasesrc/cuff_convexity.py" --source "$srcdir" --parent "$basefile"
python "$phasesrc/cuff_trace_check.py" --source "$srcdir" --parent "$basefile"
python "$phasesrc/lifted_velocity.py" --source "$srcdir" --parent "$basefile" --initial velocity48-corrected.npz --output lifted48.npz
python "$phasesrc/exact_vertical_phase.py" "$basefile"
python "$phasesrc/finite_cuff_phase.py" --source "$srcdir" --parent "$basefile" --position moving01.npz
```

初速2397变量后的非嵌套抬升以及严格高迹范围详见R9017。完整非多项式相位源的真实位置求解仍继续；初速残差、局部必要条件和初相机器精度均不支付全时全域的1ppm收敛或子场自己的reach。
