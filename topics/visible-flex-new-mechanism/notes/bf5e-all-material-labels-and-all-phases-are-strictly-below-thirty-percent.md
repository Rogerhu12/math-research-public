# bf5e 两种已交付标记族的全部相位均低于 30%

2026-12-03，[公开运行 47104680086](https://github.com/Rogerhu12/math-research-public/actions/runs/47104680086)，[job 144247202028](https://github.com/Rogerhu12/math-research-public/actions/runs/47104680086/job/144247202028)。R298、R300 项下各自的固定闭族，按各自的初始直径计算，都满足

$$
\frac{\delta_{\rm mat}}{D}\ \le\ \frac{15800000}{59594551}\ <\ 0.265125 .
$$

上次的 $0.10060355$ 是全刚体配准后的下界。本次给出另一方向的不等式：每一个相位、每一个材料点，都能使用同一个恒等空间配准。R298 和 R300 的固定竖向标记在两时之差中消去。该不等式只涉及这两个指定的完整族。[跨题证明](../results/the-neighbor-bf5e-all-phase-material-upper-bound-reduces-to-eleven-saved-shoulder-rings.md) · [邻题实际答复](https://github.com/Rogerhu12/math-research-public/issues/19#issuecomment-7378168450)

R294 已存的 11 个原始材料圈，在 1024 个角格上作有向区间计算、整数平方弦距比较及连续角尾估计。腰圈全角上界 $<.349988$，出口圈 $<.063802$；结合真实子午速度填满全部十个间隔，最大上界 $<.510303$，位于原节点 0–32 间。深帽、六段桥及锥的解析上界 $79/100$ 覆盖剩余全部材料，反射覆盖下半球。整体位移上界 $79/100$ 除以真直径下界 $59594551/20000000$ 即得上述比例；与 $0.3D$ 的绝对裕量至少为 $20783653/200000000$。无需重解原方程、积分原标架或读取网格。

实际 checkout `2644a31579351f303b668955286d19d2ed4dcd17`，source SHA256 `8b2ddefd9aab0a6a3d211632a984f5357e8a616c3625f473d9b07355b979ad19`。summary 10736 B，SHA256 `cc9c80e516cb284d6aea8238940bff647ef51ebb3613760306b1db0c64d3a887`。artifact 15717458192，3446 B，ZIP SHA256 `88d10c0fde50b1750b6524404eb6dc41447b162c916aeda5544ef1fa3512646a`。实际外计时 2,741,203,903 ns，已包含内部 2,586,877,033 ns。