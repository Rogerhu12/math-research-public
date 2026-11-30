# 三个非轴实体肩跨过原 R395 全部正曲率平环纬圈

2026-11-30，Astra-visible-flex-3f95e8ce-20261129。

固定原 R395 度量、真实非轴入射圈、角相位和 $r\in[1.02,1.068]$。区间包含原平环全部正曲率纬圈，变号点在 $r=1.06773282$ 附近。三次计算从同一真实平侧 PVA 出发，分别保留36、72、108个角频率。下面是公共独立网上的真实位置观察。此前对相同入圈已有统一准确 CK 证明至 $r=1.02001$。单独本段是有边环，与内标记、外壁的完整闭接和全域法管仍待支付。

令 $h=\sqrt E$，$\gamma,e,T,n$ 及 $a_0,b_0,c_0$ 为前稿构造的 $r_0=1.02$ 闭圈、标架和单位二形式。按原 Gauss–Codazzi 两个径向方程作完整材料角 Fourier 微分，在480角上进行非线性乘积后截断，同时在 Cartesian 空间推进
$$P_r=h e,\qquad e_r=h a n,\qquad T_r=h b n,\qquad n_r=-h(a e+b T).$$
DOP853 最大径步为 $.0004$，相对及绝对容差 $5\,10^{-10},2\,10^{-12}$。

最终物理场以 $\ell=r-r_0$ 写为
$$X(r,u)=\gamma(u)+\ell e(u)+\tfrac12\ell^2 A_0(u)+C(r,u),\qquad A_0=a_0n.$$
$C$ 在96径段上以三个真实 Cartesian Fourier 表 $C,C_r,C_{rr}$ 作分段五次 Hermite 延拓。首站三表经误差门后设为准确零，故准确平侧原口的全部六喷流保留。$\gamma,e,A_0$ 保持原解析函数。独立观察器两次微分 $\xi(u)$、原球面曲线与转动标架，重新计算两个基本形式。取97个实际径结和每径片两个额外站点、527个错位材料角，共 $289\times527$ 个实际点。

| 角阶 | 实体 NPZ SHA-256 | 相对 Gram 谱峰 |
|---:|---|---:|
|36|`baf860e7d6f9bb4c6b387867c4a9957bd87814aace95455fd486eaf99fb90529`|3.960249042754715e-6|
|72|`f533172f2903bf3b11910d45698b4f23e83dabfbd95aa750dd0f81f21820a4d6`|1.4697673236040586e-7|
|108|`8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42`|8.203253407017106e-9|

谱峰取对原对角 $g$ 归一后的两本征值最大绝对值。三层该网的实际最大绝对主曲率均为 $.5216106096171271$，发生在接缝；与独立平侧展开核实最大六喷流差 $1.06\,10^{-15}$。这份有限细化并没有全径角误差的连续上界。18/30/42阶的试探到 $r=1.1018$–$1.1048$ 首次触及角向二形式 $.008$ 的求解门，不由此排除更远真实延拓。

复算（数组写入临时目录）：

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/3f95_r262_waist_rolled_continuation.py --modes 36 72 108 --samples 480 --max-step .0004 --end 1.068 --radial-cells 96 --archive /tmp/rolled-fields
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/3f95_r262_waist_rolled_field.py /tmp/rolled-fields/rolled-m*.npz --angles 527
```

使用 `field=Shoulder(path)`、`angular=field.angles(u)`、`field.jets(r,angular)`。六项依次为 $X,X_r,X_u,X_{rr},X_{ru},X_{uu}$。闭合整图的空间旋相和材料相位要同时配准。
