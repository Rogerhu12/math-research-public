# R938 实际第68圈提前接帽与四次加速度校正

**可信度：启发式／数值证据；连续前缀定理仅用于其本身。**

这次沿用同一条宽腰、同一组材料标号和细层单矩位置，在第68圈 $t=0.30131541102249393$ 就放开帽面。原来夹紧到第74圈 $0.326517005228893$。在新接缝以内，原固定位置关于原 $g$ 的连续误差上界仍为 $2.667713731486599\times10^{-7}$。在真腰与这圈之外，以同一组三维位置迹产生一张新的闭帽候选。远处实际极点及外图保持8bf实体的原定义。[原连续前缀](../results/R938-the-fixed-fine-wide-annulus-has-continuous-Gram-error-below-one-millionth.md)

## 实际输入与科学费用

公开 Actions run **47071443584**，job **144131619122**，触发 `8f73d109e7817d53eab21294706733ee50839f2c`。科学子进程外计 **24322383619 ns**，其中含内计 **23430139225 ns**；两数不相加。0次旧负曲率 PDE、0次旧228系数拟合、0次旧60列LP。以前未保存的新右圈3840角全六迹单独求值一次。

- 科学脚本 [r938_release_the_sixty_eighth_true_wide_waist_cut_with_clamped_acceleration_moments.py](../scripts/r938_release_the_sixty_eighth_true_wide_waist_cut_with_clamped_acceleration_moments.py)，git blob `6cb1d614b28aa41e9be38caf57ac143bab833f38`，文件SHA-256 `c7ca07a425db8f3861488ea754377660c75d718f0014cce0f5ab4776f22b9a9b`。
- [完整配置](../computations/run-the-real-earlier-wide-waist-cut-with-new-acceleration-fields-20261203.json) blob `620c5b71f7ce3bb0f6989c32e4e1f678bf3f5e8e`，文件SHA-256 `2e25275355681f4554bd48461be6e8b436ffef270a964f2c296a6aec4eb7909b`；workflow `visible-release-six-wide-waist-intervals-into-an-actual-Cartesian-cap-20261203.yml` blob `6a42fcf3155cb3355de49bd6e2f8ba1a7b95f04e`。
- 源位置定义 `6fd6b36e98672f8184b14464a9ddf545f121216c1fd7fdaf6c6e5171dd5311c3` 来自run 47049343096、art 15692780558，ZIP `acb2dd44dfd757965dd5aa0315f1ff10ca2c7b41138318714f349fb322a7127a`。直接读原存细层第68/74圈完整3840物理标号的三条位置迹。
- 原远帽位置 `8bf5d50bfcc8b64ee660d814d68e37fa4b8ee55795d27946c3ac228facffa8aa` 来自run 47062752065、art 15698565278，ZIP `aba182ff436e1341d6faf8c95b4aec076567b297cec3a6fc4d371c5878f42e20`。恢复它所需的旧材料坐标来自run 47048948420、art 15692267486，ZIP `bde8f406c6e9b99ce106ba2cc4fe20f793b3085861b2838a71f2436942d7fdf7`；旧平锥坐标没有充作此次负肩出口。

## 实物与全目标

令 $a=t_{68}$、$C=t_{74}$、$b=C+.42$。先在 $[a,C]$ 用左右 $X,X_t,X_{tt}$ 的五次Hermite位置连接真圈，再接原8bf外部。把这个位置和整个 $[a,b]$ 的双端三迹五次桥作一次可调混合，另用径向加速度 $x(1-x)P_j^{(1,1)}(2x-1)$, $x=(t-a)/(b-a)$, $j=2,\ldots,6$。两个Jacobi积分矩为零，故位移、斜率和加速度在两端均夹紧；实际代码显式用 $x^3(1-x)^3$ 因子消去数值余项。两镜角分量由同一Cartesian位置逐次微分。所有后验布局冻结同一126个系数（含一混合系数）。在中网选择混合 $0.375$，随后的四个实际接受分量分别为 $1/8,1,1/2,1$。相应规范化最大违反量由 $0.9755151$ 依次降到 $0.9373067,0.8336719,0.8048970,0.7801951$。

训练使用计划半径 $R=.30$ 和直径门 $D_\text{sample}\le3$，将 $\max(R\max \lvert\kappa\rvert,R/r_{\rm chord})$ 作为同一个厚度预算，并同时考察公共度量和全有序相位。最终另列实际直径下的 $\max(\max\lvert\kappa\rvertD/10,D/(10r_{\rm chord}))$。$r_{\rm chord}$ 是有限位置与实际法向的已测法弦半径。三项都还没有达到题设。真实腰的固定标签半弦见证约为 $0.9351688$，整个族的宏幅和正常管仍须在最终同一实体上完成。

| 冻结后的实际读取 | 粗层 | 中层 | 细层 |
|---|---:|---:|---:|
| 共用度量的最大相对Gram误差 | .18179569 | .18201904 | .18373814 |
| 所有已采有序相位对的最大相对误差 | .42352376 | .42866554 | .43039207 |
| 实际位置 $D_\text{sample}$ | 2.93762867 | 2.93760092 | 2.93768290 |
| $\max \lvert\kappa\rvertD_\text{sample}/10$ | 1.23646005 | 1.23832173 | 1.24907067 |
| $r_{\rm chord}/D_\text{sample}$ | .08497617 | .08525499 | .08500038 |

两项中，三网都是局部曲率给出较大的违反量。上一整帽8bf的细层公共误差为 .23756646、相位为 .54859111、曲率乘积为 1.31662327。冻结位置确有改善，精化时误差仍停留在有限量级。

新释放六个间隔以五次桥起步时，与全部七个旧真实圈的差（依次 $X,X_t,X_u,X_{tt},X_{tu},X_{uu}$）为 $2.413\times10^{-6},.0003300,.0003741,.08166,.05881,.21506$。因此这里只对 $t\le a$ 使用原连续前缀证书。在 $a$，三主位置迹同其3840角插值在舍入尺度相合；独立原真场的一、混合、二角导缝差约 $1.86\times10^{-8},1.66\times10^{-8},2.69517\times10^{-5}$。在右 $b$ 细层最大全二角迹差约 $1.52\times10^{-9}$。实际末场用同一位置的角谱解析导数；另用480、960角的独立位置差分检验，$X_{tu}$ 的最大差 .09077→.04529，$X_{uu}$ 的最大差 .06971→.02922，尚有明确的角分辨率误差。全连续接缝与全闭面reach均未由这些有限读数证明。

## 输出身份

- summary 22723 bytes，SHA-256 `5ed7ed9aa32c0f168b5c8c3704bd7053a04aeb1eec7480fa5b237386455d5203`；art **15701542835**, ZIP 7846009 bytes，`c6cb0b188c5d1c6ac71cc56d6f0fb9dcfaf05d0bfdd990e08423e50089261c8d`。
- 最后冻结向量 `new-early-cut-acceleration-state.npz` 2342 bytes，`c5b2fbc0ef01f96139166b09965f49601dd87ba3ced7fd8389f843d0d32c6f5c`。右侧实际3840角实体 `original-right-rim-3840.npz` 474518 bytes，`58ba078b9cdae5d5cac8d3f6c24a6b22e4477095a587eb90ac016564646e381f`。
- 三份全位置六迹依次为 405674 / `1aa3ee45b708d3b297d5a8948f7e982e65d7aa680eba43a444278ea8c68fb01c`，1296046 / `359b6ed05489d03dae2bf96bd457f67dec827c381479681d6b828f48e1ddd072`，3816815 / `f071b3af49c8c82342c2048f83e88de26580cf37a61f7bb3013c88e894b98135`。完整四次切空间计划和每一有限试步均在同一归档。
