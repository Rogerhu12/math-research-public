# 第四个扩张正曲率极盘的完整有向法向管

令 $P$ 为材料边界圈的内禀半径。取第 `4` 号输入中的 $V,\tau$，各为将十进制 $0.145,0.29$ 读成 binary64 后所得的精确二进制有理数。取正号 $\sigma=1$。盘按比例归一为 $P=1$，任意实际 $P>0$ 由同一相似变换恢复。以下 $N$ 取向外单位法向。

**结论。** 对这个唯一的严格正曲率 Smyth 盘，映射
$$
 (x,d)\longmapsto X(x)+dN(x),\qquad
 (x,d)\in\overline{\mathbb D}\times[-0.30P,0.30P],
$$
是闭盘与闭区间乘积上的单射，且微分处处满秩。特别地，整个原极盘嵌入。此结论包括边界上的材料法线。

实际使用 $V=5224175567749775/36028797018963968$，$\tau=5224175567749775/18014398509481984$。在 $P=1$ 单位制下，全部 512 个角格各包含 80 个满覆盖偏移格。以下数分别向不利方向再作十进制取整。

| 经验证的全域量 | 界 |
|---|---:|
| 边缘的水平投影平方 $|Z_h|^2$ | $>0.246085$ |
| 方位增长率 $\varphi_u$ | $0.516511<\varphi_u<1.889799$ |
| 固定方位下的球径导数 | $>0.842112$ |
| 全偏移下两个镜轴的正半轴分量 | $x>0.902551,\ y>0.496114$ |
| 原极盘的径向支撑 $N\cdot(X-O)$ | $>0.305P$ |

前四行来自同一盘的连续区间验证，最后一行来自适用于该盘的解析定理。

## 唯一极盘与径向起始标架

正极盘的规范方程为
$$
w''+s^{-1}w'=-\sinh w,\quad w(0)=W,\quad w'(0)=0,\quad
w(S)=\tau,\qquad -Sw'(S)=2(1+V).
$$
[极盘正解的唯一射击参数](R938-a-unique-positive-shoot-and-explicit-brackets-for-every-expanding-harmonic-polar-rim.md)确保两个严格异号的射击端点夹住该具体盘。归档中心值只决定两个待检端点。令 $x=-sw_s,\ J=s^2\sinh w,\ H=J/x,\ y=\coth w$。则
$$
 y_x=(y^2-1)x/J,\qquad J_x=2-xy,\qquad
 (2cP)^2=J(2+2V)(1+\coth\tau).
$$
起点的 $J(0)=0$ 可直接从正则球极展式处理。在 $0\le x\le h=2^{-20}$，先用首次退出论证得 $H\ge1,\ W-x\le w\le W$；积分 $J_x$ 即得
$$
2-x\coth(W-h)/2\le H(x)\le2-x\coth(W)/2 .
$$
将端点代入 $w_x=-1/H$ 的积分给出第一格的真端区间。此后每格先检验全格 Picard 包络，再用十二阶 Taylor 余项推进 $\coth w,J$。对 $(w,J)$ 的交叉导数均为正，因此两个端点解的全格包络亦包含中间的唯一正解。

以 $O=X(0)-N(0)/c$ 为中心，在一条镜面对称子午线上置 $\xi=\sqrt{x}$，$\beta(0)=0$。规范四元组中的长度因子与弯曲角分别满足
$$
 c\,\frac{dt}{d\xi}=\sqrt{\frac{y+1}{H}},\quad
 \frac{d\beta}{d\xi}=\sqrt{\frac{y+1}{H}}-\sqrt{\frac{y-1}{H}},\quad
 c\,\frac{d(X-O)}{d\xi}=\sqrt{\frac{y+1}{H}}(\cos\beta,0,-\sin\beta).
$$
起始 $c(X-O)=(0,0,1)$。这些一维积分确定边缘材料标号 $u=0$ 的真正位置与三个标架矢量。无需把先前的二维位置数组视作精确解。

## 同一有向法向纤维随方位的变化

在归一圈上令 $R=[E,T,N_{\rm in}]$，$E$ 为正材料切向，$T$ 为向盘极的子午切向，$N=-N_{\rm in}$。写 $a=ce^{-\tau}$。则 $X_u=E$，$R$ 的每行按 $\omega=(-a\sin2u,-c-a\cos2u,-V)$ 作 $R_i'=R_i\times\omega$ 的线性输运。对 $Z=X-O+dN$，
$$
 Z_u=(1+d(c+a\cos2u))E-da\sin(2u)T .
$$
每格终值与格内全部 $u$ 由同一有正交矩阵余项的 Taylor 多项式包围。令 $[U,V]=U_xV_y-U_yV_x$，$A=[Z,Z_u]$。两个关键微分量为
$$
 \varphi_u=\frac A{|Z_h|^2},\qquad
 \left.\frac{d|Z|}{dd}\right|_{\varphi}
 =\frac{A(Z\cdot N)-[Z,N](Z\cdot Z_u)}{A|Z|}.
$$
证书把整个 $[0,\pi/2]\times[-.30,.30]$ 分成长方格，检查 $|Z_h|^2>0$、$0<A<4|Z_h|^2$ 及第二式分子严格为正。两端镜轴的投影分别在正 $x$ 和正 $y$ 半轴上，故该四分之一段的连续方位增量严格在 $(0,2\pi)$ 内并等于 $\pi/2$。两个镜面对称把这个结论精确地延至全圈。于是每个偏移的整个边界为绕数一的方位图，而同一方位的球径随偏移严格增大。

[完整极盘的共同径向中心](R938-a-common-radial-center-through-three-tenths-of-the-rim-radius-on-the-whole-expanding-Smyth-cap.md)给出所有平行盘内的正支撑与无焦性。其封边及跨偏移结论把上述一圈判据提升到整个盘。此处法纤维是材料曲面的单位法向，带边集合在边点的最近点法锥还包含向外余法向。拼合其余曲面时，仍须检验桥和肩及跨片的空间关系。

## 可复核的计算记录

GitHub Actions [47128856828 的实际计算日志](https://github.com/Rogerhu12/math-research-public/actions/runs/47128856828/job/144332686608)记录了 2360 个径向区间及全部 $512\times80$ 个角度与偏移区间。左、目标、右三个射击读数分别落在 $3.54442872244263918\pm7.27\times10^{-18}$、$3.54440485574160772984\pm10^{-19}$、$3.54438098951090801\pm7.35\times10^{-18}$。归一化 $cP\in0.99910\pm0.00000596$，原约定 $0\le d/P\le0.30$ 与 $-0.30\le d/P\le0$ 均已覆盖。

| 项目 | 定位与校验 |
|---|---|
| 原盘资料 | run 47122188327 / job 144308834075，artifact 15731636795，108495536 字节，ZIP SHA-256 `81b3104526b21662f6ab26e0788d578009a36fa20fc0eadb0793d3ffba702f48` |
| 原盘文件 | `expanding-4/independent-pole-disk.npz`，3329796 字节，SHA-256 `d985bbf370772c361d7788e0e53becd372ff9a0be040bffe5352967686b30d98` |
| 原摘要 | 94192 字节，SHA-256 `7fd34e22b37e4116f73420c13f49ca16a686ee8f14be007083ef65d54da7f47a` |
| 新程序与参数 | [区间程序](../scripts/r938_verify_the_unique_expanding_polar_disk_and_all_of_its_normal_fibers_from_one_rim.py) blob `f24ae429536829f888ad97ef413f64ab11cc0e45`，SHA-256 `a81107779c61ae694f066c7fcbb17e71e4f2ac5541dbfa8a7463c2325aab8cf8`；[参数](../computations/certify-the-complete-normal-fibers-of-the-returned-expanding-polar-disk-20261203.json) blob `db9c162706680273e9009f66d596defd874fdcd3` |
| 新验证回执 | 工作流提交 `9db11b333be829762c48a046ec287fd3709ef951`，run 47128856828 / job 144332686608；2177 字节摘要 SHA-256 `eb23a9689b9a2e330d995413ab17c7d0c3456da0c1558a15bc4cabb4c2263784` |
| 新归档 | [artifact 15735001143](https://github.com/Rogerhu12/math-research-public/actions/runs/47128856828/artifacts/15735001143)，1650 字节，ZIP SHA-256 `32299fff2ce43b6bf87d188294abe528c8c9c1984d63ee6c9a00e1accd56195d` |
| 用时与复用 | 入口含导入共 2144117885 纳秒，含内部计算 1965936147 纳秒。旧二维发展与桥拟合次数均为零。先前 run 47126748204 因工作流 YAML 无法解析而无 job、无科研输出或归档；修复仅影响安装命令的 YAML 标量写法。 |

