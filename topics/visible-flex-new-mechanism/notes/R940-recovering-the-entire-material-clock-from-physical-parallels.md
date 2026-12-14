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
