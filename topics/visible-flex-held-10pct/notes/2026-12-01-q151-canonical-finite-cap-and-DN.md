# q151 固定新度量上外高 .66 的完整有限二重帽

2026-12-01，数值回读。原环场 `238eec15a81a21af5c7ba0bc6c853bfe5e85b0beb9568b32c09b3ffcb4af8d7f`，固定物理度量 `e88b28b60b1e4af6cf044b057a53e31a33ebeb4ecfddd80601216470243d825c`。Actions 46639825781、工件 15486186734 的整包 `434940a6110342bb963fde26373844cd5fa208646352c737282c21db7780749d` 含1153个48维真实节点和全部74×24物理深端导数。外环1316结点在真端原值的原 collocation 最大残差为 $9.25380\,10^{-14}$，RMS 为 $9.868843\,10^{-6}$，BC 为 $8.85891\,10^{-14}$。端口归一高度逐位相同，物理一、二阶修正差分别为 $2.74494\,10^{-48}$、$5.25766\,10^{-20}$。深端三块最大值为 cut 0、射击 $1.53412484617\,10^{-10}$、远条件 $4.51758559\,10^{-15}$。

在 $r_{\mathrm{cuff}}=2.2023294850975573\,10^{-35}$ 以内固定原平片。直到下一原层圈 $r_{\mathrm{rot}}=2.2178072301668\,10^{-35}$ 保持精确原旋转图，水平位置为 $r\exp(i\theta)$。从 $r_{\mathrm{rot}}$ 到第8原层末圆 $2.236965823066026\,10^{-35}$，每个非零偶谐的高度用两端给定高、一、二阶的唯一径向五次 Hermite 插值，内端三项皆零。均值径向斜率取两端斜率及其导数的三次，内端两项均零。该区间和每一后续真实节点采用同一标量高度、同一水平径向发展方程。所有角模及其径向两阶在每一公共圆相接，角向与混合导数均由同一谐波标量导出。水平径向相位在旋转圈内取零，积分出的每一侧水平位置及前两径向导数在公共圆具有相同极限。到外环的公共圆取外环数值二jet，对应深侧读数差见上段。

| 完整有限帽发展采样 | 相对度量算子最大值 | 最大主曲率绝对值 | 水平Jacobian最小值 |
| --- | ---: | ---: | ---: |
| 6543 径 × 384 角 | $4.64644289\,10^{-8}$ | 3.058964913 | .9993476303 |
| 13084 径 × 640 角 | $1.39158763\,10^{-8}$ | 3.058964913 | .9993476297 |

这里改变的是同一有限非线性场的 Cartesian 发展积分与采样网。固定物理参考、同一三维场的径向求积精度以及原非线性状态重新求解的精度分别记账。固定标记开盘的旋转区域按原精确旋转浸入补全，其背景曲率已有 $3.016$ 上界。

在同一材料角 $\theta$、同一 $r=.295$，对照原 q151 全幅肩的 `cut-cartesian.npz`（`e4be5c10213fb03bd02f437129efc266f41c9a940f7e18a01c3d32d03f01529f`）。按原肩帽比较的取向施行刚体平面旋转、中心平移、高度反向，得到两场实际差。六项按 $X,X_r,X_\theta,X_{rr},X_{r\theta},X_{\theta\theta}$ 排列，其向量范数最大值依次为 $8.85688\,10^{-4},5.48211\,10^{-3},1.76071\,10^{-3},2.42195\,10^{-3},9.12577\,10^{-3},3.58121\,10^{-3}$。解的 .66 外高对应该整幅肩目标的一部分，当前两个实体的联合二jet仍有上述实际差。

对外口的全部24个物理高度隐式微分。源 `q151_outer_dn.py` 在1316个原结点、所有原四阶 Hermite collocation 方程和非线性深端真实导数上解24个右端。物理端口 $D_{22}=5.137359952147964$；全物理雅可比按非恒定斜率24、非恒定二阶24、均值坡修正1、均值二阶修正1、物理高度24排列，全行最大线性化缺陷 $4.54747\,10^{-13}$，范数后向误差 $9.61917\,10^{-19}$。记录 `outer-dn.npz` 的 SHA-256 为 `a9809be6ea279a779e8be39c75b33753035b5275084a4420b5ed919df2554732`。

复现时 `$ART` 指解压后的15486186734，`$NATIVE` 指已有原二重原生程序源和原24维图的工作目录。`$SHOULDER` 是上面指纹的原肩外圈。

```bash
python q151_feedback_check.py --field "$ART/q151-annulus/field-007.npz" --history "$ART/q151-annulus/history.json" --return "$ART/q151-deep/return.json" --out "$OUT/coupled.json"
python q151_cap_native_nodes.py --work "$ART/q151-deep" --source "$NATIVE" --out "$OUT/nodes" --substeps 6
python q151_cartesian_annulus.py --field "$ART/q151-annulus/field-007.npz" --history "$ART/q151-annulus/history.json" --native-nodes "$OUT/nodes/physical.npz" --angles 640 --per-span 4 --native-stride 1 --rim "$OUT/rim.npz" --compare-rim "$SHOULDER" --out "$OUT/complete-cartesian.json"
python q151_outer_dn.py --field "$ART/q151-annulus/field-007.npz" --history "$ART/q151-annulus/history.json" --boundary "$ART/q151-deep/boundary.npz" --out "$OUT/outer"
```

根代理在同一Actions原件上独立重算全部1316节点、24右端端口隐式导数，得到逐字节相同的 `a9809be6…` 封包及上述完整方程缺陷；原未相容的整幅肩仅作量化对照，未把它冒充已完成的C²接缝。

## 归档源码

| 文件 | SHA-256 |
|---|---|
| `q151_outer_dn.py` | `8185ab4884169f161bdbe5efcaa7f49e6ccb7668ec1f63707d99455a0ae881e4` |
| `q151_cap_native_nodes.py` | `d0709a2da91bfeb5853742f7c1b0954b45049634adc5dc61ee8ea010f7e934dd` |
| `q151_cartesian_annulus.py` | `4c18cbccbcacb0d96213855eabb86300184ab0eae5d9c9057d76a4f9813e8ce0` |
