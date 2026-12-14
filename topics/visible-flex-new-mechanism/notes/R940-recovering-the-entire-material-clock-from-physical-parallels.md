# 整球外在平行圈的反求

**数值探索，尚未得到合格的固定靶。** [整球度量恢复公式](../results/R940-the-normal-speed-and-one-angular-primitive-determine-the-entire-rotational-metric-error-on-a-closed-sphere.md)的法速平方 $A$ 与角原函数 $W$ 在以下试算都以 $B=b=1$ 归一。解在物理球上，材料角来自每个平行圈的弧长，比较半径是该圈长除以 $2\pi$。绝对误差取 $A+W^2-1,-W,0$ 的二阶对称矩阵谱范数。每次改物形，静态靶亦可变。因此这些续幅点之间没有共享同一度量的断言。每个静态解单独做内在转角时，物像恒定，仍须真正变像。

## 平腰三个初形

[计算脚本](../scripts/r940_normal_speed_and_angular_primitive_on_the_three_mirror_sphere.py)用
$\alpha(t)=t+d\sin 2t+b_4\sin 4t+b_6\sin 6t$，
$\rho'=\cos\alpha$，$z'=-\sin\alpha$。令第一变分为 $(u,w)\cos2\theta$。在 $A=1,W=0$ 处线化，先有 $\cos\alpha\,u'-\sin\alpha\,w'=0$，再由 $W_\theta=0$ 得
$$
           \rho u'+3\cos\alpha\,u-4\sin\alpha\,w=0 .
$$
取 $w\sim t^2$，$u\sim2\alpha'(0)t^3/3$ 起步，调 $d$ 使 $w(\pi/2)=0$。在整球径高基函数上用这一模式作初始方向，联解 $A,W$ 与长短腰差，附加支撑、焦率及半径的单边罚。角积分用第一类余弦离散插值的反导数，初阶、混合和二阶空间导数用解析基函数。复步 Jacobian 独立方向差分相对误差均低于 $5\cdot10^{-9}$。

[Run 49210412208](https://github.com/Rogerhu12/math-research-public/actions/runs/49210412208) 的命令参数依次为 $b_4,b_6,n,m$。每个角谐波有 $n$ 个径向基，最高角模 $2m$。对计算所得各步实系数按脚本的 float64 顺序取 SHA-256，表中误差是最后一步独立网的峰，焦为最大主率绝对值乘初径估计的十分之一。

| 参数 | 腰差比 | 误差 ppm | 焦 | SHA-256 |
|---|---:|---:|---:|---|
| -.24 0.06 11 7 | 0.301288 | 70493.58 | 1.325471 | c2850af71a8303eb4ddd020a239cabe7b1c414bbae79d92914d84bab7dab581c |
| -.38 0.16 15 11 | 0.301652 | 60085.61 | 1.291390 | ffb6ac05b85aca52de3335ac7cb27b40d3d6c871a55b760feeac95d733ac2671 |
| -.40 0.18 11 7 | 0.301598 | 68665.53 | 1.330436 | c356ff5f29c893afe78052dcb10dd6e2f0a890e037d4936352ff1c795ae01487 |

较高阶的 $(-.38,.16)$ 输入在目标 $.065$ 处工作网 $.2845$ ppm，独立网 $1.5332$ ppm，焦 $.67688$。至目标 $.14$ 已有 $233.86$ ppm，焦 $.98665$。末端两个宽腰例的中心支撑也已失去正号。三组独立网均不达标。这里的独立网仅为另取 $3n+1$ 个径向点及每季度 $4m+1$ 个角区间，未作连续包络，也未作远点法管认证。平腰方案的[整正帽镜序与实际扩短轴腰的单号证明](../results/R940-a-one-sign-mixed-curvature-forces-the-mirror-order-on-the-entire-positive-cap.md)排除了指定的两条解析极盘和中段回返。本次试算释放了极盘和其余形状，故失败没有排除整个类别。改以腰部交替高度提供材料差，径向奇偶性改为与四分之一角移联动。


## 交替高的四个共振初形

[Run 49210813236](https://github.com/Rogerhu12/math-research-public/actions/runs/49210813236)，脚本同上，参数首项为正时选择 ALTSEEDS 对应行。用六个 $\sin(2jt)$ 系数，第一项由 $u(\pi/2)=0$ 求根，余五项如脚本所列。径高基函数改为
$$
 \rho=s+s^3\sum_i c^{i\bmod 2}U_i(x)\cos(2i\theta),\qquad
 z=H c^3+cx+\sum_i x^{p_i} c^{1-i\bmod2}V_i(x)\cos(2i\theta),
 \quad p_0=p_1=1,\quad p_{i>1}=2.
$$
此时 $(\pi-t,\theta+\pi/2)$ 对应物像转四分之一圈再反高，两个镜面仍在。同一材料恢复公式通过两极，纬圈短长比在南北镜换下不变。直径量规用 $2\max|X|$，仅是上估计的离散版本。腰高 $h$、腰镜半径 $r$ 和极高 $H$ 给出[正反配准法](../results/R940-signed-height-across-the-alternating-waist-under-all-rigid-alignments.md)的简单下界
$$
 \min\left(2|h|,\sqrt2r,\ 2H\sqrt{\frac{h^2+r^2/2}{H^2+h^2+r^2/2}}\right).
$$
正号取腰轨道仿射下界两端较小值。负号取同一腰轨道及极点两条仿射下界的交点。表中为最后一步。压到这么大的腰高度均导致独立网中心支撑转负，不能据该判据宣称嵌入，所有焦亦超界。故下一组试算直接取两镜离腰位移，利用线性模在离腰处的更大模长。

| 参数 | 材幅估计 | 误差 ppm | 焦 | SHA-256 |
|---|---:|---:|---:|---|
| 1 0 15 9 | 0.300654 | 158762.81 | 2.160755 | bf8985e6d4c3064ad78b795634b43347d436f2db6935d5d85d5264039422ea28 |
| 2 0 15 9 | 0.300486 | 148748.88 | 1.794498 | d7f52094c2c994f4e3ff29bd1dc7c7db18d7e2e62e4842d6ec3c3e4092e35188 |
| 3 0 17 10 | 0.301041 | 206656.70 | 2.006001 | dc87e1d63c9cf48ce433fb8bb82682782ee3a2227a70038be776e6e6d9025905 |
| 4 0 17 10 | 0.300699 | 215028.00 | 2.058337 | 125acc9a23d1af5f1aa7f2c0d2a44b51ab19074adea92f98d70ffc106f9c324a |

## 离腰第一批

[Run 49211187709](https://github.com/Rogerhu12/math-research-public/actions/runs/49211187709) 用 [离腰两镜脚本](../scripts/r940_normal_speed_and_angular_primitive_on_the_off_waist_material_mirrors.py) 在第二参数所给纬度的最近工作行锁定线性位移方向的投影。微分时直接作用于两原函数，方向差分相对误差小于 $6\cdot10^{-9}$。独立网材幅使用两镜的正反轨道界，腰和极点仍参加。初固定方向下最好的 $.09$ 目标是第二组的 $972.3$ ppm，焦 $1.012$。下列为各末步独立网。中心支撑均为负，所有焦亦超过一。下一步使径向法速靶也自由随纬度改变，同时逐步修正位移投影方向。

| 参数 | 材幅估计 | 误差 ppm | 焦 | SHA-256 |
|---|---:|---:|---:|---|
| 1 0.89 15 9 | 0.303636 | 133852.96 | 1.313405 | b0a792972625c9b53eb32dee8e3ad5904191da4632b29177e847635adf68f3ae |
| 2 0.94 16 10 | 0.299555 | 145624.27 | 1.884812 | 9dcfb4700c757e9196474def72265b7bf4e50bc307712a4ff2f27569ca43d478 |
| 3 1 17 11 | 0.299864 | 138335.31 | 1.539991 | 30e346e6faa91fe8d87fb504d2a17929de551e3b1e33572ff6903d80282bd0f8 |
| 4 0.98 17 11 | 0.300182 | 138569.18 | 1.234229 | d11b653ea7a4aa8c828d1d0a52d178cd683ef91628c03b897dc07bf407410fbf |

## 可变纬速靶

[Run 49211352105](https://github.com/Rogerhu12/math-research-public/actions/runs/49211352105) 用同一离腰脚本和上一组相同参数，但取 $b(t)^2$ 为 $A$ 的角均值，按 (3) 全谱归一并逐轮转动目标投影。径向罚的系数为 $.003$。末步的独立网实际径向法速和焦率暴露了径向压缩与采样的问题。只有第三组续到了 $.302$，该组末步独立网误差 $259888$ ppm，焦 $7.817$。自由径向钟的结果不能用于固定输入精化。

| 参数首项 | 末步目标 | 最小法速靶 | 最大法速靶 | 焦 | SHA-256 |
|---|---:|---:|---:|---:|---|
| 1 | 0.165 | 0.1378 | 4.4377 | 14.494 | 24efd61d0a020e1183d5a419cdd142dbe9540ab9f49bd4878bf46327bc81c36f |
| 2 | 0.215 | 0.0934 | 1.1419 | 694.03 | 890cd2d428a8ba6e7614e7806a2898a1ba1be0217279439fd8b6bb31cd756469 |
| 3 | 0.302 | 0.2329 | 3.9411 | 7.8166 | 94865d34e73aa45781676642387d458f555f207a285eb36da62a2d329b52f1ea |
| 4 | 0.24 | 0.0164 | 4.3425 | 6.3966e+6 | a0a2649787533fb2fa7214815c03864d5029432c58fdc17741f6bd2b9b681d99 |

下一组恢复单位法速，另改中心对称类，保留三个半转，放开三镜。

## 无镜三半转的整球反求

[无镜脚本](../scripts/r940_the_physical_parallel_primitive_for_three_half_turns_without_mirrors.py)采用 $J_z$ 半转及 $(t,\theta)\mapsto(\pi-t,-\theta)$ 的 $J_x$ 半转。相乘给出另一横轴半转。使用 [半转角规范和位置界](../results/R940-the-entire-arclength-clock-and-the-quarter-shift-test-with-only-a-half-turn.md)。对腰部，$L$ 仍为偶且 $\pi$ 周期，故 $\theta=0,\pi/2$ 的距离恰为材料角四分之一圈。半转成对足的距离差给出材幅下界。第二参数指定世界角 $\pi/4$ 处的高度相对目标径差之半的倍数，作为附加罚项。高度并不计入表格位移。三组非零附加项及一组对照的脚本参数和末步结果如下。全域积分在实际角上用离散傅里叶反导，零均角项排除径向配角的漂移。

[Run 49211813754](https://github.com/Rogerhu12/math-research-public/actions/runs/49211813754) 的独立网由 $3n+1$ 径点及半圈 $8m+4$ 点组成。零对角高度的输入在末步保住了中心支撑的正号，但误差和焦仍未过。指定这些非零对角高度未改善该输入。

| 参数 | 末目标 | 材幅估计 | 误差 ppm | 焦 | SHA-256 |
|---|---:|---:|---:|---:|---|
| -0.38 0 14 8 | 0.302 | 0.30173 | 80127.4 | 1.10823 | d3d6d40d2ee6dce46745aedb5d939a83868e4802de87dfab95bcf98b54b04c39 |
| -0.38 .35 14 8 | 0.265 | 0.26441 | 132406.9 | 1.60642 | 9e784498d37efd88172c920dfc00efe06a3525ca1079875a714f27629359d32f |
| -0.24 .55 14 8 | 0.265 | 0.26417 | 170305.6 | 1.52901 | 60782611b06f89ce9e49b61453ebd065b63df560a77899aa8dae3a1ae0003a45 |
| -0.38 .16 14 8 | 0.302 | 0.30133 | 93615.9 | 1.95608 | 693b461acffa6ca261a07e484c71b89ac4ec637db4223fcb3864710e2f412694 |

## 南北峰值独立且保双竖镜

[双极起射脚本](../scripts/r940_the_entire_asymmetric_two_pole_mode_and_the_off_center_material_shift.py)在 $0\le t\le\pi$ 释放赤道的全部奇偶性。输入由 $\alpha=t+\sum p_j\sin jt$ 生成。两侧分别从正则极点射到 $t=\pi/2$，南侧用 $(-1)^j p_j$。调 $p_1,p_2$ 使半径相同、线性模满足 $u_N w_S+u_S w_N=0$，南侧 $w$ 的高度方向需翻号。按比例拼合一次模后，整球的径高修正用 $\cos jt$ 多项式，$t=\pi/2$ 不再是拼接界。由[只保半转时的轨道估计](../results/R940-the-entire-arclength-clock-and-the-quarter-shift-test-with-only-a-half-turn.md)，两镜在固定 $t$ 给出
$$
  L=(r_+-r_-)^2,\quad C=r_+r_-+(z_+-z_-)^2/2,\quad
  d_+^2\ge L+\min\{2r_+r_-,(z_+-z_-)^2\},\quad
  d_-^2\ge\max\{L,2H^2(L+2C)/(2H^2+C)\}.
$$
末式同时用两极距，取两条仿射函数的交点或区间端点。该估计无需把两镜的不同轨道中心都当作原点。

[Run 49212261938](https://github.com/Rogerhu12/math-research-public/actions/runs/49212261938) 四组均续到 $.302$。第二组中间参数行仅约 $.29614$，离心行约 $.30305$，但误差和焦超标。表格为独立网末步。下一组在位置场中再释放方位角。

| 参数 | 材幅估计 | 误差 ppm | 焦 | SHA-256 |
|---|---:|---:|---:|---|
| 1 1.57 23 8 | 0.30101 | 72874.6 | 1.08941 | 74ec4f352dd3d75bdf971ced602ee4095eaf87fda58dd7bbc3c32c2d1ba18271 |
| 2 1.45 25 8 | 0.30305 | 71493.9 | 1.08060 | 66ede60876c4724cf678c1255e0fe98f6cb1404a77ba1e8fbc44acfd413cfc43 |
| 3 2.21 25 8 | 0.30304 | 100262.4 | 1.18862 | ce4b8eeb473a2b2a089a4616ed86c7d777ab74a5a22ce0d2d4b7fca66ed1d2fd |
| 4 1.57 23 8 | 0.30164 | 81506.8 | 1.12201 | 591ebb03fe1183b3b9d9613f999dbd5b25fc43e6536f1a81000c6c82f97b4f8d |

## 放开三维平行圈的世界方位

[三坐标脚本](../scripts/r940_the_three_physical_fields_and_the_entire_parallel_arclength_equations.py)允许平行圈用三坐标独立取值，分别用奇余弦、奇正弦和偶余弦。仍以其实际弧长建立材料坐标，按完整交叉积计算曲率与支撑。前版漏掉诊断输出函数，补上后[Run 49213151016](https://github.com/Rogerhu12/math-research-public/actions/runs/49213151016)完成。下表为目标 $.14$ 的各独立网，哈希覆盖包括该步之后在内的全部实际续算。输入 $(-.40,.18)$ 在该目标处误差 $96.1$ ppm，焦 $.974$，至 $.215$ 时局部纬圈速逼近零，独立网焦大于一千。故需控制真实参数退化。此测量没有给远足管，也未固定精化。

| 参数 | 材幅估计 | 误差 ppm | 焦 | SHA-256 |
|---|---:|---:|---:|---|
| -.32 0.12 14 9 | 0.14000 | 1335.18 | 0.98505 | 71c7989bc669bca67c4319eb3e85dda1cb653bf64329ad531bac59c712a3ed96 |
| -.38 0.16 16 10 | 0.13999 | 267.44 | 0.99472 | 875663311be2b906f077b9a64d74b3ea07c202cc008c1e41d2f17aae277b1fa1 |
| -.4 0.18 16 10 | 0.14000 | 96.13 | 0.97396 | c5c8112864462ba32c02e4fc60991dd89f6426a73eeb809c4ae0979160639419 |
| -.24 0.06 12 8 | 0.14000 | 5060.93 | 1.04206 | 373a82de283bf76def05d87f8446cc0548bb76e682a1304e0fe6ba8fec3b41dd |

## 真管八窗中的整球试算

[Run 49213362066](https://github.com/Rogerhu12/math-research-public/actions/runs/49213362066) 的[脚本](../scripts/r940_the_three_physical_fields_preserving_the_full_polar_gain_of_the_reference.py)用[八个真管实母](../results/R940-eight-smooth-references-with-a-true-rolling-radius-and-the-polar-price-of-their-alternating-modes.md)中的四个。按极点正则振幅解出径高模，保留未截断的径高参考及该初始方向，三独立坐标仅拟合其余部分。工作网自带其本身的高阶模式混叠。例如窗口 7，目标 $.008$，工作网 $.943$ ppm，独立网 $33.15$ ppm。至 $.14$，独立峰在径向约 $1.09$，不在极点。表格为共同目标 $.14$，哈希含各自的后续步，后续均超焦。故改解同一三维位置的直接材料角方程，保留样点数较高的检查。

| 参数 | 材幅估计 | 误差 ppm | 焦 | SHA-256 |
|---|---:|---:|---:|---|
| 2 .89239 15 9 | 0.14168 | 37894.38 | 7.63134 | 8862cc73c557ed7626426e3c80b168dde30981cc7b9d5b784302a73a43ac2ffb |
| 3 .92767 16 10 | 0.14073 | 28298.84 | 1.50557 | ae395006fd5ec08df54ff2b511e51aa1ea215ff37d52c9b7c548fb53918972d1 |
| 7 .99747 16 10 | 0.13986 | 33512.70 | 1.43091 | a25e39016f0c9dfdd1d23dbe03365430a0382da176c5dee6314f087b5972e368 |
| 8 .9503 15 9 | 0.13995 | 27798.23 | 1.30211 | c615a41ea642d93d64553f852055e77d95c4a41c7f965b5af7eea97bb5d77fb3 |

## 直接材料角的整球解算

[Run 49214052975](https://github.com/Rogerhu12/math-research-public/actions/runs/49214052975) 将同一物形的三个分量改在材料角 $q$ 展开。为使 $\cos2q$ 径向量 $u$ 成为一阶等距，单位角向量必须是 $-u\sin(2q)/2$，故水平方向绝对分量基为 $u(3\cos q+\cos3q)/4,u(-3\sin q+\sin3q)/4$。独立度量比较把比较半径取为 $\sqrt{\langle|X_q|^2\rangle}$，以 $1,R$ 归一后取全谱。工作采样为 $2n$ 个径向点、$2m+2$ 个四分之一角区间，独立网为 $3n+1,4m+3$。方向差分相对误差均小于 $7\cdot10^{-11}$。末步材幅估计在 $.303$ 和 $.305$ 之间，焦和度量均未达。第七组在 $.008$ 虽有小于一的独立网 ppm，仍未给出固定输入精化和变像。其 $.09$ 和 $.14$ 的峰焦位置已接近负曲率带。下步用全纬度形算子的响应筛选输入。

| 参数 | $.008$ ppm | $.09$ ppm | $.302$ ppm | 末焦 | SHA-256 |
|---|---:|---:|---:|---:|---|
| 2 0.89239 18 8 | 1.3279 | 1161.9 | 95420.3 | 1.1766 | 3adb0f5b10f8ffef3071456d3208fba90696d6ea9425a27fd8e1cf9f440643c0 |
| 3 0.92767 24 7 | 0.4796 | 1139.9 | 87289.6 | 1.2239 | c78b1d9867783d0258b9e32628a7fe670e07c145461d60566167cadf6a37cedc |
| 7 0.99747 24 7 | 0.8432 | 1242.7 | 90584.5 | 1.2058 | 45bb00095def09c22b8d36e2e8aa3b6c401354524400805ef066d87ff0a68bbf |
| 8 0.9503 18 8 | 1.3170 | 1005.9 | 94297.7 | 1.2203 | bb9bb71050c6aafddec632e334db7b600df89adad69112ba6326e0854aacf0a8 |

## 平腰全纬定形与实际大幅

[Run 49214598477](https://github.com/Rogerhu12/math-research-public/actions/runs/49214598477) 的[平腰实算](../scripts/r940_cartesian_fields_on_four_planar_resonances_screened_for_curvature.py)将上一节的输入换成四个 $w(\pi/2)=0$ 的共振。以线性形算子作初筛。具体地，$a=\sin\alpha/r$，$n=\alpha'$，第一变分为
$$
 \begin{pmatrix}
 A\cos 2q & M\sin2q \\
 M\sin2q & -(n/a)A\cos 2q
 \end{pmatrix},\qquad
 A=3u/(r^2\sin\alpha),\qquad M=6(u\cot\alpha-w)/r^2
$$
其中第二基向量向北。在四组中，第一组的线性外推到 $.302$ 所得峰焦约 $.981$，但短轴的角曲率已会反号。实际优化保留三个独立物理分量，全角径向采样规则同前，各方向差分相对差均低于 $5\cdot10^{-11}$。四组末步材幅估计均超过 $.301$，真实静态解的度量并未合格。下一步解连续有号时间多项式，放开共用靶的全部分量。

| 参数 | $.09$ ppm | $.14$ ppm | $.302$ ppm | 末焦 | SHA-256 |
|---|---:|---:|---:|---:|---|
| 1 1.570796 19 9 | 20.915 | 411.4 | 50298.8 | 1.0385 | 8d5e3e8cc887c75b4633e87fda821f93c57cba8358a2215bd0714383f4ccbf54 |
| 2 1.570796 19 9 | 17.365 | 367.4 | 50787.6 | 1.0680 | 326876d9a75f4ed7f93546099668bfcef078a126af86dcff2027f967d5469b1a |
| 3 1.570796 22 9 | 12.615 | 327.4 | 48348.7 | 1.0273 | 8a4263a1f167cf00042e7caca52483e954bd47f31e94863553b6dcfdf656e322 |
| 4 1.570796 22 9 | 17.400 | 341.7 | 49435.2 | 1.0173 | 1cdd06a3700321883036610ec3b22631447f6b5c4bcf393608819b5a6b90666f |

## 全时间位置多项式与共同张量

[全时检验](../results/R940-one-common-time-moment-and-node-tests-for-the-full-tube-of-a-signed-mirror-polynomial.md)中的时间均值直接在真实三坐标位置上消去共靶。用角频 $2i+1$ 与 $2i$ 对应水平及竖直，时间频 $k$ 的水平正弦系数为余弦的 $(-1)^{i+k}$ 倍，竖直只保留 $i+k$ 偶。时间反演与双镜轴交换严格配对。[第七窗精确共振](../results/R940-an-exact-alternating-resonance-in-the-seventh-rolling-window-with-polar-gain-above-12647.md)的旋转母线直径≤2.076、管≥.272，双镜一阶增益>2.5294。此处改用平腰参考。初始试算的竖直系数索引多取了一块，已改正。搜索中各步可重新取张量，尚无冻结重算。

[自由腰 Run 49215138399](https://github.com/Rogerhu12/math-research-public/actions/runs/49215138399)的[脚本](https://github.com/Rogerhu12/math-research-public/blob/30afc82ede45fd61589954f2d6dc1419e558c7da/topics/visible-flex-new-mechanism/scripts/r940_a_time_polynomial_of_actual_mirrored_spheres_with_shared_free_metric.py)直接变化全部位置，独立网的材幅四组均超过 $.301$。焦均略超，误差尚远。独立网为 $3n+1$ 个径点、$3m+3$ 个四分之一角区间和 $2d+3$ 个半时段余弦区间。

[指定腰 Run 49215789064](https://github.com/Rogerhu12/math-research-public/actions/runs/49215789064)的[脚本](https://github.com/Rogerhu12/math-research-public/blob/0e74182bf28f7dea40ec4acd3c7e9a3d3b659da3/topics/visible-flex-new-mechanism/scripts/r940_a_signed_cartesian_movie_with_a_prescribed_polynomial_waist.py)用[十二阶腰与整球逼近](../results/R940-complete-position-density-through-both-poles-at-a-prescribed-moving-waist-with-607-separation.md)。几何未知量时间次数为 $d$，独立空间采样同上，独立半时段 48 段。该实现的两张网各自取本底最大半径，指定腰的系数因此有微小差别，表中只报检查网自己的结果，不能拿来做同一输入精化。另一个现象很大。小幅端实际腰差随当前腰围一起变化，直接强求同目标数值误促使径向长度压缩。第 5 组目标 $.025$ 已有 $\max|E-1|>.22$，继续到 $.17$ 超焦约 17 倍。下一版固定两网腰值，按实际腰差修正小幅目标并抑制材料退化。所有表中误差均为检查网采样值，各次方向差分相对误差小于 $10^{-10}$。

| 方案及参数 $b,d,n,m$ | 末目标 | 材幅 | ppm | 焦 | SHA-256 |
|---|---:|---:|---:|---:|---|
| 自由 3 6 9 5 | 0.302 | 0.30165 | 12624.9 | 1.0057 | a82d9c14e27759dbad102c840f957760520001b904aec468fb28bfb506f834b2 |
| 自由 4 4 10 6 | 0.302 | 0.30181 | 18060.5 | 1.0082 | 48b61cce1252f37957971342fbc78d228f678e036e61b024a48d36fa29472d0a |
| 自由 5 6 9 5 | 0.302 | 0.30182 | 12241.2 | 1.0057 | 941f4e3b1dc151b3254793b6a320da6cf0587220fbc7f1f491c94250ceb562e6 |
| 自由 6 4 10 6 | 0.302 | 0.30187 | 15428.1 | 1.0105 | 64e9355ce52cf216fab0bcf14d49cfcfbe90a71e2a246446a3874512f84edd0a |
| 指定 3 6 10 6 | 0.115 | 0.11444 | 3554328.1 | 11224.6244 | 0ed6f8fdc753101a3fb55ec0ee4ae178f7282497e3f76b60f444ebda15e61dea |
| 指定 4 5 10 6 | 0.115 | 0.11479 | 24273.1 | 20.0058 | 9a50204dd3c3f25bd4474183a403878552eea66a029d3d04bb6761001b6375fe |
| 指定 5 6 10 6 | 0.17 | 0.16540 | 1057952.1 | 17.6571 | 56d7017ae6bcbe036ab1a0060f58d1d8bb78f9124ac179821ed84abb665739b0 |
| 指定 6 5 10 6 | 0.09 | 0.08982 | 30603.0 | 6.5551 | a3216268222baa3c6c57c097851fd96b8051c0b9f4cbb16a051fddb8ec6be460 |

## 真实时系数的子午样条分块

[Run 49216676973](https://github.com/Rogerhu12/math-research-public/actions/runs/49216676973) 的[径向分块](https://github.com/Rogerhu12/math-research-public/blob/3c34697f0e3f3ca9eea717d06b62b57d20d6b3f1/topics/visible-flex-new-mechanism/scripts/r940_radial_blocks_for_a_signed_free_waist_and_both_complete_caps.py)保留真实旋转母线和共振一阶模，用四次夹持样条拟合整球改变量。极高对应第零和第一两个相同竖控，第二个下标仅取常项和二次角谐波。横控从下标三开始，末两控相等。竖向最后一控为零、倒数第二控为倒数第三控除以 $2+h_{\rm prev}/h_{\rm last}$，故腰二阶法向参数导数恰好为零。逐径段取有支撑的全部时间与角频列，累积对称带状正规矩阵。初径量规取 $2(1.06)$ 作拟合罚阈，检查则用各初形自身的中心半径最大采样值给材幅及焦的分母。工作网每段五个点，检查网每段八个另取偏移点并加腰，四分之一角网分别 $2m+1,3m+5$ 段，半时段分别 $d+1,4d+4$ 段。表中 $.15$ 的误差取全时二阶余量，但仍只在检查空间网且用浮点运算。方向导数检查相对误差最大 $1.08\cdot10^{-6}$。末步的共同张量行列式以参考旋转正交架量度，四组均有严重退化。转为在每个实际共同张量中正交化三残差并限制材料压缩。[全腰共同四阶喷及法曲率次数](../results/R940-a-common-fourth-jet-on-the-whole-moving-waist-and-the-sharp-cost-of-the-normal-time-polynomial.md)提供另一种处理腰附近时间依赖的办法。

| 参数 | $.15$ 全时 ppm | 末目标 | 末材幅 | 最小行列式 | 末焦 | SHA-256 |
|---|---:|---:|---:|---:|---:|---|
| 2 5 16 8 | 924.84 | 0.25 | 0.25140 | 0.0002076 | 2.7298 | 0ec02b4c5ba53a86b8df4c731b23067dcb4fed56dad5d8d80568495143708566 |
| 3 5 16 8 | 708.82 | 0.275 | 0.28294 | 0.001985 | 4.9378 | ed62f4c670c3fc2d076a81eb3d6c0d112bf240ad9716994391d38b78006fa35f |
| 5 6 14 8 | 133.44 | 0.25 | 0.24944 | 0.02139 | 5.1831 | b20f13e437ee605af381282e5d9d241b094ec508cea9912382b3e933af832a85 |
| 6 6 14 8 | 147.98 | 0.292 | 0.28877 | 0.003869 | 1.5204 | 0eb312748affd6835cb284ece8603f88eeb03c84dd58621bf173603dcf440c04 |

## 两个时间多项式空间的全时余量

[Run 49216325125](https://github.com/Rogerhu12/math-research-public/actions/runs/49216325125)用[自由腰](https://github.com/Rogerhu12/math-research-public/blob/1474ff56a9f704e94096a8bb85c112a38b0edb2c/topics/visible-flex-new-mechanism/scripts/r940_a_time_polynomial_of_actual_mirrored_spheres_with_shared_free_metric.py)和[指定腰](https://github.com/Rogerhu12/math-research-public/blob/1474ff56a9f704e94096a8bb85c112a38b0edb2c/topics/visible-flex-new-mechanism/scripts/r940_a_signed_cartesian_movie_with_a_prescribed_polynomial_waist.py)提高分辨率。两套独立网分别每半时段 38 和 48 个等余弦角小区间，径向 $3n+1$ 点，四分之一角 $3m+3$ 个区间。指定腰的工作和检查网已取同一个参考半径，角方向的数值积分仍用 40 点 Gauss–Legendre。目标按实际腰差下调。四次方向检查相对误差均小于 $7\cdot10^{-11}$。

自由腰两例到末目标均在检查空间点通过全时管的数值余量。第 6 例的极高余量 $.76649$，柱向支撑余量 $.09858$，焦矩阵余量 $.02119$。其中心支撑变负至 $-.03058$，说明保留中心支撑会丢失此项输入。材幅按实际腰差与初半径估计给出。共同张量最小行列式 $.44865$。真实度量误差仍过高，峰在 $(a,t,q)\approx(.476,1.274,.524)$。指定腰两例均退化，误差超过一的末步不能用全时管检验推论。这里没有全空间证书，亦没有冻结输入精化。

| 参数 | 末目标 | 末材幅 | 采样 ppm | 全时余量 ppm | 末焦 | SHA-256 |
|---|---:|---:|---:|---:|---:|---|
| 自由 5 6 13 7 | 0.302 | 0.301894 | 6809.38 | 6851.26 | 0.971493 | 87d4b99c3302c8b359dbaca4b4b3f57e919dae73cbb73628aab7963a1e6c21a2 |
| 自由 6 7 12 7 | 0.302 | 0.301841 | 6030.26 | 6062.46 | 0.972669 | 114f5ddaa976e7f6f3c3839f1ed5542da30184b4f6fd56556ab2eab6c34949fd |
| 指定 5 6 12 7 | 0.24 | 0.229922 | 1343945.86 | 1347690.54 | 610.194 | e271148a4feb3d52d331069aad54d6dacf2c075493b717c826cf79d4f13420e5 |
| 指定 6 5 12 7 | 0.205 | 0.225648 | 2708679.72 | 2715036.24 | 5.36557e+6 | 30cc1a41d7439d6300365681dacf39ba988be1147ecaa1fe23d5ebc88377855c |

## 以真实共同张量正交化的分块

[Run 49217306103](https://github.com/Rogerhu12/math-research-public/actions/runs/49217306103) 的[脚本](https://github.com/Rogerhu12/math-research-public/blob/7cf70fef315f3fdd715b6fd71ed86e20a9e49dfd/topics/visible-flex-new-mechanism/scripts/r940_radial_blocks_for_a_signed_free_waist_and_both_complete_caps.py)取真实张量分量 $a,b,c$ 的全时均值 $E,F,G$，记 $r=F/E,H=G-F^2/E$，解三个残差
$$
      a/E-1,\qquad \sqrt{2}(b-ra)/\sqrt{EH},\qquad (c-2rb+r^2a)/H-1.
$$
目标函数中的均值跟随物形一起变化，并在导数里计入。$E,H$ 离开 $[.625,1.62]$ 施加双侧罚。拟合标尺半径为 $1.055$，检查网用真实初形中心半径最大采样。采样同分块首轮。四组均续至 $.302$，第 6 例的全时管三项在空间检查点均为正，极高余量 $.64257$，其余两项如下。这组比首轮改善，仍须降度量误差。峰点 $(a,t,q)\approx(.773,1.300,.325)$。目标函数方向差分相对误差小于 $9\cdot10^{-9}$。

| 参考 d n m | 材幅 | 全时余量 ppm | 柱向余量 | 焦余量 | SHA-256 |
|---|---:|---:|---:|---:|---|
| 2 6 14 9 | 0.300810 | 7108.51 | -0.002034 | 0.003719 | af9e48bcb9eb13241617c2eab31ed12075a03c44a3ad19d8635196b41e91dbac |
| 3 6 14 9 | 0.301131 | 6973.65 | -0.002734 | 0.011014 | ad552adea24ad75e48a4ae978b4ec04532ccbf527cc389240708db094186289b |
| 5 7 15 8 | 0.300634 | 6319.39 | 0.004409 | -0.001453 | 984607c684a826f82adc40651a29ca08340aa0f79579f5cabe963841cc809b9f |
| 6 7 15 8 | 0.301205 | 5877.27 | 0.002218 | 0.013591 | 34188e1c9453cc48667ed0a8ce3e840f9bf4511ce4a0838633f4c477a29c53e9 |

## 直接指定解析腰的逆曲率

[Run 49217536943](https://github.com/Rogerhu12/math-research-public/actions/runs/49217536943) 的[脚本](../scripts/r940_radial_blocks_with_a_common_waist_normal_acceleration.py)在赤道保留解析法向 $N$ 和曲率 $p$，指定 $X_{tt}=-(K/p)N$。腰两端的三行样条按此预置。表中参数追加 $-KR_*^2$，$R_*=1.055$ 为拟合标尺，独立半时段 $4d+4$ 段，工作半时段 $d+3$ 段，其余采样同上。全姿态已非时间多项式，这里只报采样。方向差分相对误差均低于 $2\cdot10^{-8}$。四组到参数 $.302$，但初形半径均超过 $1.10$，挤掉材幅。腰上的高斯方程准确，中间肩部未收敛。四组全域峰均在 $(a,t,q)\approx(.383,1.374,.433)$。续[配对正因子插值](../results/R940-degree-seven-normal-curvature-by-a-new-signed-interpolation-of-the-same-two-ovals.md)。

| 参数 | 材幅 | 采样 ppm | 腰上最大 K 偏差 | 焦 | SHA-256 |
|---|---:|---:|---:|---:|---|
| 2 6 14 8 1.12 | 0.290258 | 20254.04 | 2.534e-13 | 1.050831 | bd66a705463cad0ea7d90f59c2808ab7eb35edc072faf7d38b9bb6341c0bfdaf |
| 3 6 14 8 0.65 | 0.290031 | 20100.80 | 2.528e-13 | 1.100616 | 7e10f3099dd4ab4b11ef745bf84788f4a5712ff22e12574847f43736f6535196 |
| 5 6 14 8 0.5 | 0.290049 | 19815.14 | 2.551e-13 | 1.067221 | 89188415986460d4fbdb57f4745f72897c5133dea4cebe28db7bac28750a7a35 |
| 6 6 14 8 0.8 | 0.290296 | 19841.00 | 2.545e-13 | 1.063137 | 7731b45f14136b72b26d2ea6b073d38700613a4e90401cd14689bcbcb813bae7 |

## 七阶配对后的真实位置

[Run 49218294564](https://github.com/Rogerhu12/math-research-public/actions/runs/49218294564) 的[脚本](../scripts/r940_a_paired_seventh_factor_and_both_caps_in_radial_blocks.py)替换上一组的中间腰。参数、采样和终点标尺相同。用[正因子配对](../results/R940-degree-seven-normal-curvature-by-a-new-signed-interpolation-of-the-same-two-ovals.md)插值每个角标的转率，在一周期的 1024 点上取前 96 个实余弦系数。平面法向量作完整周期变换，保留到 193 阶的奇谐波，直接原函数给位置。法向加速度仍使用转率倒数，并预置[第三阶高度喷](../results/R940-a-common-fourth-jet-on-the-whole-moving-waist-and-the-sharp-cost-of-the-normal-time-polynomial.md)，未预置第四阶水平喷。末步七阶标量的共同曲率相对误差小于 $2.5\cdot10^{-8}$，直接倒数的腰上曲率偏差小于 $2.6\cdot10^{-13}$。目标函数方向差分相对误差小于 $3.3\cdot10^{-8}$。其余位置上效果较差，首轮不再继续增加已预置的腰喷阶数。转自由腰整球高阶修正。

| 参数 | 材幅 | 采样 ppm | 焦 | SHA-256 |
|---|---:|---:|---:|---|
| 2 6 14 8 1.12 | 0.290158 | 25225.89 | 1.061451 | c20e152eba0a061ca5205347b1628c8e31ec98c9707344a8181314abf0c37b40 |
| 3 6 14 8 0.65 | 0.289461 | 25157.35 | 1.057729 | b2e2db011604a4e96067d7875daf70d3d620611c3c63edbcddcfec211d3af91e |
| 5 6 14 8 0.5 | 0.290201 | 25097.40 | 1.090368 | 959495f1d3898355cc565b874e3625dab7570a225ef8e202bef3757b2240109e |
| 6 6 14 8 0.8 | 0.289884 | 24646.81 | 1.069501 | eebdc98617b234131dab22ca22457113182ca3dd150739d867acfe1b2b488a3d |

## 在同一六号整球时间族升阶和冻结

[Run 49218579359](https://github.com/Rogerhu12/math-research-public/actions/runs/49218579359) 的[脚本](https://github.com/Rogerhu12/math-research-public/blob/7694d1d817e0fc0fa18f4257d9c4bd50cd91ea8a/topics/visible-flex-new-mechanism/scripts/r940_growing_both_movie_degrees_at_the_same_physical_parameters.py)从前述 $6,7,15,8$ 的物理输入及末步参数 $.302$ 出发。按每一独立极轴、支撑控制号、角谐波和时间谐波嵌入高阶空间，未改动初始场。第一次对照将初始低阶场的准确时间均值张量固定，并在每个新材料点按低阶场求值，另三次允许共靶与物形一起改变。三段拟合在整时间共用正交架中以 $r$ 为三个归一残差向量，对 $r\sqrt{1+\beta\|r\|^2}$ 做正规方程，$\beta=0,4\cdot10^5,4\cdot10^6$。工作、检查网的各方向采样规则同分块首轮，随角与时间阶改变。非线性步之前的目标函数方向检查相对误差均低于 $2.6\cdot10^{-8}$。

| 时间阶 角半阶 共靶 | 材幅 | 全时余量 ppm | 柱向余量 | 焦余量 | SHA-256 |
|---|---:|---:|---:|---:|---|
| 10 10 冻结 | 0.301144 | 4127.01 | 0.002653 | 0.019752 | 77a2ccb1920e74520e707621e90bba3e8f37d39a5e187f4232948c12a09df81d |
| 10 10 自由 | 0.300889 | 2314.36 | 0.001446 | 0.013390 | 63731355385906b24ae093cda3248be15637529d9da7a51a459db570e6c910df |
| 12 8 自由 | 0.300457 | 2667.84 | 0.006952 | 0.013463 | d119fb5b0ae80a5b3f2d56a46748026e87610874abd01b2ff213b7e0c4cc1a65 |
| 7 12 自由 | 0.299809 | 3013.77 | -0.000964 | 0.002120 | 671303446957001ecd0fe6bd8f970065a206e07d263d7173cd2e85005334e43a |

原场全时余量 $5877.27$ ppm。真正冻结分支高阶后为 $4127.02$ ppm，仍未达到求解容差。另三支的靶已改变。其中双十阶自由支的空间检查点全时管余量为正，极高余量 $.64221$。仅加角的分支材幅未达，柱向余量为负。接下来将双十阶场本身作为输入，不同于原始六号场，再比较子午、角和时间升阶，并另取其自身时间均值为冻结靶。

## 冻双十阶共靶并升二十三子午段

[Run 49219645924](https://github.com/Rogerhu12/math-research-public/actions/runs/49219645924) 的[原生脚本](https://github.com/Rogerhu12/math-research-public/blob/5d44788d0e8768cdefa299edd081ff29335871c1/topics/visible-flex-new-mechanism/scripts/r940_growing_both_movie_degrees_at_the_same_physical_parameters.py)从原六号完整路径及上一节双十阶自由场重建。新子午结为旧第5至12段中点（从0起）。按每个独立谐波用 Greville 点求同一条四次样条在新结上的表示，重建全套约束后逐系数核对到 $10^{-11}$。各分支共用同一初始场，其中冻结支以该双十阶场的精确时间均值为静态靶。三段各18步，$\beta=3\cdot10^6,3\cdot10^7,3\cdot10^8$，焦及柱支撑权 $2,4,8$，其余参数如脚本。

| 子午段 时间阶 角半阶 共靶 | 最后材幅 | 三步全时 ppm | 最后柱余 | 最后焦余 | SHA-256 |
|---|---:|---:|---:|---:|---|
| 15 12 12 自由 | .300209 | 2176,1968,1689 | −.002545 | .008826 | d859a503e37e82ffe9aa785e1ba6dc9d6c7b4ed57e85d0662ffb45d82f5d43b9 |
| 23 10 10 自由 | .300512 | 1676,1653,1532 | −.000056 | .012608 | 9eff7a4c2d56a953695657eeb5a1d34062464142694fd305a5703a2b3d5da40a |
| 23 12 10 冻结 | .300774 | 1562,1455,1390 | −.003791 | −.010465 | cd8262513866d7b5372ecc36a09f0eaa6ed25bc7028dc12f8aa39a969861065a |
| 23 12 10 自由 | .300621 | 1570,1503,1433 | .001465 | .010613 | 58187cd13bbc01db62cd5aaddb06f4392a4565d4b7dde13a2f22fc8176cd7efb |

实际冻结支在第二步得到 $1455.4145$ ppm、材幅 $.3009068$、柱余 $.0008965$、焦余 $.010799$。再加压虽降谱误，柱和焦均失去正余量。自由支第三步 $1433.4119$ ppm、极高余 $.64247$，其空间检查网全时三余均正。最大离散谱误在 $(a,t,q)=(.6854274,1.2610426,.4039191)$，这里 $a$ 是有号时间。冻结支的 peak 字段按自由时间均值定位，不能作为冻结误差峰位置。空间仍只在分离网验证，尚未有全位置管或一 ppm 结论。

## 第十一组固定端点度量的四重对称中间姿态

[Run 49226541515](https://github.com/Rogerhu12/math-research-public/actions/runs/49226541515) 的[原生脚本](https://github.com/Rogerhu12/math-research-public/blob/3ee502f03b9796581f68f142a9167e53a0d4b5f3/topics/visible-flex-new-mechanism/scripts/r940_a_fourfold_middle_probe_of_the_true_eleventh_opposite_metric.py)重算[第十一组](../results/R940-exact-opposite-metrics-with-a-true-full-tube-and-a-simultaneous-macroscopic-displacement-on-the-eleventh-sphere.md)射击解。取未扰动的 $b=0$，以两端的精确共同度量 $g_e=g_X+e^2dV^2$ 作为定靶。每个 $e$ 分别拟合一张有赤道镜和四重旋转的球。直接在原 $X$ 上加位置场。水平两分量用 $\cos((2i+1)\theta)$ 与 $(-1)^i\sin((2i+1)\theta)$ 共系数，竖直用 $\cos(2i\theta)$ 且 $i$ 偶。极与腰按脚本绑二喷。子午四次样条在 $t=(\pi/2)(\xi+.08\sin(\pi\xi))$ 打等 $\xi$ 结。每段训练五点，角在 $[0,\pi/4]$ 取 $2m+2$ 点。另以每段十一点加赤道及角 $3m+5$ 点查谱范和最大绝对主曲率。

从 $e=.04$ 续到 $.369$，每步先用 $10^{-6}$ 正则至多十五次，再用 $10^{-8}$ 至多二十次。焦罚权 $c$ 乘超过 $4.64$ 的绝对主曲率部分再除五。在 $e=.369$ 固定度量，把靶正交架上 Gram 残差乘 $\sqrt{1+\beta\|\mathrm{res}\|_F^2}$，依次用 $\beta=10^4,10^6,10^8$ 各至多二十二次。下表列未加压的小幅和末幅，再列末幅加压末步。摘要按同次运行十四次续步和三次加压各自终值的系数小端 binary64 顺序串联。

| 子午段 $m$ $c$ | 小幅 ppm | 末幅 ppm | 末幅焦率 | 加压 ppm | 加压焦率 | SHA-256 |
|---|---:|---:|---:|---:|---:|---|
| 36 8 0 | 90.60 | 35749.1 | 15.761 | 23942.7 | 15.412 | 913adedeb4035f3a0bb92ca5d4e51c55f30045dcc7178d9e8a6b9bbb4b9b596d |
| 60 12 0 | 9.02 | 57650.7 | 38.954 | 36463.1 | 40.213 | ac2500e7adc03a93f30d7e6728c4b754f0426ce276d4d5138722f654e4b075f2 |
| 60 12 0.6 | 9.02 | 65865.6 | 4.932 | 36539.7 | 26.336 | 994d7b153b549649a1a5062a68253890667703081a535d8e431002f4d9b6c32e |
| 84 16 0.6 | 1.80 | 85538.9 | 5.068 | 42494.2 | 45.738 | 469144330b460350513bba17cdecb91b464a34ac67580afd99e4f2dd25e938b8 |

小幅最细例约 $1.8$ ppm。末幅同例在焦罚下仍超过八万 ppm，继续压谱误后曲率也大幅越界。以上均是有限网试算，不能排除孤立中间解。对连接两端的连续族，另有[正片反号的严格障碍](../results/R940-an-elliptic-sign-reversal-excludes-the-eleventh-connection-and-bounds-the-ordinary-affine-mode-by-one-quarter.md)，其证明不使用本节试算。

## 二六同振的相反端试算

[Run 49229051224](https://github.com/Rogerhu12/math-research-public/actions/runs/49229051224)，[原生脚本](https://github.com/Rogerhu12/math-research-public/blob/da5b80c56c099affe6c40cbc7692f06027256044/topics/visible-flex-new-mechanism/scripts/r940_two_six_opposite_spheres_under_the_elliptic_sign_constraint.py)。在[单模上界](../results/R940-the-focal-bound-closes-the-tangential-exception-for-all-single-rotation-modes.md)的旋转中面上改叠两个频率 $j=2,6$。沿用第七组极弧长正弦角剖面，自由系数增到十八，分别射击腰端 $u_j=0$。振幅 $e_2,e_6$ 独立。两位移都有半转，四分之一圈换号，且腰镜令 $u_j$ 奇、$w_j$ 偶。沿 $\theta=0$ 取四个角标和南北对点，同第十一组矩法用合成位移 $\sqrt{(\sum e_j u_j)^2+(\sum e_j w_j)^2}$ 作标幅，并检查相应的两项半径及高度支配条件。

在[第十一组](../results/R940-exact-opposite-metrics-with-a-true-full-tube-and-a-simultaneous-macroscopic-displacement-on-the-eleventh-sphere.md)的二型公式中，先按各自角位叠加 $f\cos j\theta,b\sin j\theta,d\sin j\theta,A\cos j\theta,M\sin j\theta,N\cos j\theta$ 六个量，每项带上自己的振幅，再算真实曲率。$b=(Jus/j+jwc)/r,d=sf/j,A=Ju/(r^2s),M=jJ(uc/s-w)/r^2,N=-kA/a$，其中 $J=j^2-1,a=s/r$。设合成后量仍记同一字母，$\zeta^2=1+(b^2+f^2)/(1+d^2)$。原中面 $k<0$ 处，正片不翻号需
$$
                (A/a)^2\le\zeta^4+M^2/(-ka).
$$
否则两端二型定号且异号。脚本对此用靠近 $k=0$ 略收紧的罚项，并独算 $k<0$ 上真端 Gauss 曲率的正部。

四支依次取弧长标与初始六模幅度 $(.985,0),(.985,-.003),(.985,.003),(1.06,-.001)$。四级径向基数、角分段和正弦数为 $(96,12,12),(132,16,12),(180,20,18),(240,24,18)$，径向近极加密。复步导数首检相对差小于 $1.8\cdot10^{-8}$。另用径向基数 720、角分段 80 恢复两个腰值并检验。表中 $R$ 是复查网最大原点距，标比是半标幅除 $R$，$K_+$ 是 $k<0$ 的真端 Gauss 正部峰值。摘要按末级恢复前系数小端 binary64 顺序。

| 支 | 复查腰余 | 标比 | $R\max|\kappa|$ | $K_+$ | SHA-256 |
|---|---:|---:|---:|---:|---|
| 0 | 9.738e-14 | 0.23802 | 5.8872 | 4.1706 | 3466385156f777b29769d4d1d4f7c44d346166938033c306f226f86383131ce4 |
| 1 | 2.150e-14 | 0.23840 | 5.8859 | 4.1829 | f55f737bacf7f4b59772d7ff4acd9c35173efc6bf2ea136a673f05ad14c71988 |
| 2 | 3.046e-15 | 0.23840 | 5.8859 | 4.1829 | b7671b20f90cc1d7491b6428ce8bb99994503366b0579c37bc7869007541bb0c |
| 3 | 1.767e-4 | 0.24024 | 6.1771 | 4.3092 | 8bb51756c07d692f07d2fd3f87c694bd5dbe97d4d6f050b8683a507cbcf599fb |

第三号支连腰值也未恢复成功。前三支虽在离散精度下有两模共振，标幅、焦界及正片同号仍均未达。这里只检验了四次局部求解，不能从表中推出混模障碍。
