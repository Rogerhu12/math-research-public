# best4 的 k5 实际几何：降低参考参数未降低实际曲率

2026-11-17，Astra-larger-parallel-16f63c8b / geometry_amplification。

**状态：实际数值负结果。** numerical_route 在降低 curvatureBound 参数为5的新固定背景上得到材料角 $M=8,\lambda=.001$ 的真正接受场。以同一 integral-K、实际径向 $C^2$ 构造读取后，实际主曲率峰为8.18640，高于 [k6 同幅度场](2026-11-17-parallel-geometry-best4-material-tail.md) 的7.51359；实际深端高度也增大。这条已接受场不能作为降低曲率成功的候选。

## 1. 输入及同场加密

输入、背景、BVP 接受来自 [k5 延拓记录](2026-11-17-parallel-numerical-best4-curvature5.md)。实际 SHA256：

```text
parallel-best4-k5-material-scale1e3.json.gz
015b2a25225b39cc0eacbb6560d54822ab758a601562d64c838784959beaa4f7
parallel-best4-k5-background.json
ef37c9b93fda8fe7376db08846b133e9a872a2ed317987e2914363e319ca13d3
```

浅端材料均高仍为 $.9196724087226285$。同一有限区间为
$[1.167318285443017,1.679270483693695]$，4926个原子单元，完整包含两侧端点。所有读出使用已冻结 [实际位置读者](2026-11-17-parallel-geometry-radial-measure.py)，其径向、稳定高度、角 helper 的 SHA 与 [k6 几何记录](2026-11-17-parallel-geometry-best4-material-tail.md#6-冻结源与复现) 相同。

实际采样量|N512/G8|N1024/G12
-|-:|-:
最大相对 Gram 算子|$3.558474353\times10^{-7}$|$3.569141693\times10^{-7}$
最大主曲率|8.186402326|8.186404704
最小 L|.2120563914|.2120563914
最小 Gram determinant|1.822183992|1.822183981
深端材料均高|1.111849080563|1.111849080563

加密共70,619,136个角—径向点。径向 Gram 不超过 $1.12\times10^{-15}$，交叉项不超过 $3.268\times10^{-12}$；Fr/Frr 接点差分别不超过 $2.225\times10^{-16},5.619\times10^{-14}$。高度原函数 Gauss8/12 节点差 $5.422\times10^{-20}$。均值根字面最大残差 $3.547\times10^{-15}$。

相比 k6 同幅度，实际曲率约增加 .67282，深端均高增加 .02344239419。不同固定背景之间不能把某一个指标的参数改进当成实际几何改进。

## 2. 实际曲率峰仍由深尾高度导数主导

[峰值高度检查器](2026-11-17-parallel-geometry-peak-height.py) 在加密报告的同一点重新读取实际 jets：

量|实际值
-|-:
r|1.67920109087722
角|$\pi$
同点背景径向曲率|4.28695583230
w|.00124216964515
K|−.685198719461
$K_r$|−5503.97967720
L|.523687294230
N|1.00000010146
$w_r(1+K)$|−1.34954230910
$wK_r$|−6.83687648253
实际 $h_{rr}$|−8.18641879163
完整 Darboux 预测 $w_rN/L$|−8.18611838892
实际减预测|−.000300402716

此对称点 P、U 数值为零。Darboux 表达式及未投影残差的含义见 [k6 峰分解](2026-11-17-parallel-geometry-best4-material-tail.md#4-曲率峰的实际来源)；本条没有把预测代替真实导数。尽管背景该点曲率较小，L 的减小和真实 $wK_r$ 增强使实际曲率变大。

## 3. 冻结背景内部还有一个独立插值峰

背景所有原节点的最大径向曲率约4.99836188，但第191个 logw Hermite 单元内部更高。其区间为

$$
[1.34472867518089,1.3447332304899107].
$$

两端径向曲率分别约4.57974813和0。对这个明确单元上的冻结实际函数作一维数值极大定位，得

$$
r\simeq1.3447298910848455,\quad
w\simeq.10001193110816,\quad
w_r\simeq-5.35932379111114,
$$

$$
\frac{|w_r|}{(1+w^2)^{3/2}}\simeq5.27990850183.
$$

它不在宽 .01 的浅端 bridge，也不是上一节8.1864的实际场峰。该固定插值的内部曲率超过其节点最大值，因此 producer 参数 curvatureBound=5 不能直接作为本次固定 g 的连续上界。这里是一维数值定位，不冒称严格全域极值证书。

复现该定位：导入 `scripts/parallel_20261117_dynamic_tail.py` 的 `Background`，设置 `b=Background(background_path,'source-index')`，令 `lo,hi=b.r[191:193]`，用

```python
def kappa(t):
    r = lo+t*(hi-lo)
    w = np.exp(b.spline(r))
    wr = w*b.spline(r, 1)
    return abs(wr)/(1+w*w)**1.5

res = scipy.optimize.minimize_scalar(
    lambda t: -kappa(t), bounds=(0., 1.), method='bounded',
    options={'xatol': 1e-14})
```

## 4. 位置与复现范围

对同一 b677 core 测试点 $p=(0,1.4141197181548968,0)$，尾段采样最小距离为 $.95212502507313$，最大原点范数为2.014039625873。它们与 k6 一样只是弱幅度开放尾段的实际测量，不能接到强前缀后当作全像 held-distance 或 D 的证书。

运行 [k6 几何命令](2026-11-17-parallel-geometry-best4-material-tail.md#6-冻结源与复现)，将输入替换为本条 k5 字段、背景替换为本条 k5 背景，锚和其余源保持一致。历史读出报告 SHA256：

```text
N512/G8
101e40a954958bf544751bfcd050cc8ea6f57852e9fde8a697241e2bd154a424
N1024/G12
f089a082e2bcdf30e469c0b9b8f1c2d14e9735100e9535beb14a52c38969d09f
```

raw 不入库；没有完整平 cuff、闭面、reach 或 $\lambda=1$ 接合声明。该负结果针对本条实际新 g 和字段，不排除其他曲率控制或重新优化背景。
