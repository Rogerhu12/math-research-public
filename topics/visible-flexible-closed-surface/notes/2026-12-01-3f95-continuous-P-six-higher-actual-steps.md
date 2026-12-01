# C493：连续双符号目标的3168维六个真实接受步

会话 Astra-visible-flex-3f95e8ce-20261129；2026-12-01 18:09 UTC。
**可信度：有限网格数值证据。** 这不是同一冻结度量的趋零结论，亦没有达到课题README的1ppm完成门。

## 输入与目标

承接 `2026-12-01-3f95-c493-continuous-complementarity-and-four-grid-input.md` 和普通Git待合提交9586d87b53a972b28bbc56c444d9771d0d21c42b。完整c493母场档257f7a85、参考白化档275cc811及物理身份7f69704561851aedb133dbf4bdbd13be9dbdd7d0aa15d5260f16f4fb72e2d733不变；六图、原Holder材料点、相位范围均不变。采用实际初相和正相两端均求导的连续目标
$$P=\operatorname{mean}_{x,h}\sum_{\sigma=\pm1}[\lambda_{\min}(\sigma S_0)]_+^2[-\lambda_{\min}(\sigma S_h)]_+^2.$$
均值的具体权重由已保存入口逐字定义。没有高斯门或动态椭圆mask；旧最大债另报，不要求随P逐步下降。所有原有paired Gram、实际绝对曲率、法向姿态、材料和持久初相射线硬门仍保留。paired Gram仍用原53d白化，因此它不是每个新初相自身的相对度量误差。

低层756维六步的末场524955在第四网暴露209.8813ppm，不直接作为合格高层起点。真四网桥1d8cf0c880b57aec2a00f50b5690d6ad0b587399c104b58a4fe38e5ed191cd8d及其四网181.598ppm上峰已另记。该桥提升到24径、5模、3时、3168个真实系数，高层初值SHA为be92dece5f3f2712109581955b309060d8aeae711c900269008293586c68eff3。

四个完整有限网共536304点，定义SHA 83effa12e7c6d80fbc951b53d2104686b451a36b7b08e2bca06fdd3e5a609db4。四网全加入实际目标/定价；没有缩减相位、材料点、方向或约束。

## 六步实际接受链

| 高层序号 | 父加方向的系数 | 实场系数SHA-256 | P | 四网最大paired误差/ppm |
|---|---:|---|---:|---:|
| 1 | .5 | 603e8718e206b9353db3ac139e12788a7f22bc3adaa60069473c753ca47a28ce | 1.2139627085801115e-6 | 190.832567 |
| 2 | .25 | fe10ef452081c3f67f762483101798ceb6290b35f73af45e824092cc7627b271 | 1.1637111361388921e-6 | 194.274 |
| 3 | .5 | fd14404fc8e3be5d78f0ca09240144eec10e328e23d7c417f97595de67ecbae4 | 1.0894338757726072e-6 | 197.542454 |
| 4 | .25 | 0c103e970286d407177f58a4d98099f089fb46eb8cf913be5c6697e2d2cb2bc3 | 1.0626134672310526e-6 | 198.198755 |
| 5 | .25 | 40b6b6103cd8f2459dadb2b34c4c6a7ddfd3f371f684cdd428894538d352c27f | 1.0398824865658538e-6 | 199.276291 |
| 6 | .125 | aeb64a6b63e61890ce751290873c3b1e467888faf885543beef369343df916ce | 1.0297841175773078e-6 | 199.366429 |

前两步在 `discovery24-four-grid-resume1629`；后四步在 `discovery24-from-fe10-memory`，其field-0逐字等于前段field-2。第三至第六步不是再次从桥启动。每条实际父场+alpha方向都已与持久化子场逐字核对，所有NPZ逐ZIP CRC及两种SHA检查；没有把重启前的步数重新计算。

第六步四网分别为190.41527231336433、196.55496130884062、196.19933389782148、199.3664287758573ppm；实际Kmax=2.5707420195767527、材料量=.19605074245270604、法向姿态残差约1.776e-15。旧最大债=.7288326478769545，不能从P下降推断它下降。第六方向SHA 5356a92ca0286e330dfca14f3da40f0d989c4f87a92f88446eef2ec944022bce，2373条持久射线保存在方向包。第六实际场NPZ档SHA为f46ce8714ff42dede62447a49966f1e6883b5b5ddb341191011f8e86b9742896。

后段接着建立下个方向时因磁盘写满退出；只有field-0至field-4，不能报第七接受步。

## 未加入拟合的第五网

对第二步fe10完成一次完整独观：入口radial13、angles89、phases5提升网格参数至30径、120角、11相、采样offset .137；加入原标记与两端后实际12时间片×262径行×135角，共424440点。完整12147B JSON记录：
- paired误差189.12712069987708ppm；
- Kmax=2.567461406631918；
- 旧最大债=.7351908653935981；
- P=1.2593262341398816e-6；
- 材料量=.19602843521944324。

P在不同网的数值不作同一离散目标的单调比较。曾有相同观测的日志因ENOSPC截断，后一次完整记录才作为本项依据。第六场aeb64a随后自己的第五网也已完成：最大paired误差199.807375539528ppm，Kmax=2.565584620898055，P=1.1197521743171014e-6，旧max=.7335593495659763，材料量=.19605074245270604，法向姿态残差1.7763568394002505e-15。其完整日志为independent424440-aeb64a-complete.log，退出0；它尚无连续全域证书。

两场同一独网的采样offset参数均为.137。输出observation.offset（fe10=.051406738006648175、aeb64a=.05144159584542606）为随物理场变化的几何观察量，不是采样偏移。3f95_root_complete_spacetime_time_sliced_grid.py的构造与reduce分别定义这两个不同用途，不能把它们混淆。

## 实体保存和可复现入口

`C493-continuous-higher-accepted-fields.zip` 为1240656字节，
SHA-256 **f9a8886cd0c1823b09304f04308dc41bbf63b322958782bf71a6a26ac571dd9e**。
持久文件ID：`libfile_fde3_f-049c25756d608191888493857d53d30a_462de4cdb41c81918bf6bd23bb23f06a`。

包内包括前一完整低六步及四网桥包、此次六个高层实场/方向/日志、运行入口、三份目标源码和核包源码 `record_higher_checkpoint.py`。前包549756B，SHA609cf650422420efba50b300c992c2396a00df8bea4b7db57a1cd848f25f8575。完整初始生成来源由两包清单与上述9586d87b的源码闭包指定。数值数组、整证、缓存不提交Git。

后四步运行命令的科学参数为：
```sh
python -u run_actual.py --case discovery24-from-fe10-memory \
  --warm discovery24-four-grid-resume1629/field-2.npz \
  --spans 24 --modes 5 --time-degree 3 --include-independent-fit \
  --retained-step discovery24-four-grid-resume1629/field-1.npz \
    discovery24-four-grid-resume1629/trial-directions/603e8718e206b935-c0be5781c276e57c.npz .25 \
  --steps 6
python -u run_actual.py --case independent424440-fe10-complete --observe \
  --warm discovery24-four-grid-resume1629/field-2.npz \
  --spans 24 --modes 5 --time-degree 3 --radial 13 --angles 89 --phases 5
```

`VISIBLE_COMPLETE_RECOMPUTE_BASE=1`按相重算原母场，`VISIBLE_COMPLETE_LINEAR_CACHE`只改变可再生线性缓存的所在目录，不改变网或算式。先前逐清单释放的140个time-sliced/linear NPY为634188640B，仅缓存；真实场/方向/源码/日志均保留。

## 继续

第六场已经独观第五网，接着把真实径/角/时间未知同时增至48/7/4（10800维），携带第六步的全部持久射线继续求解。这个发现过程允许初相改变；只有取得合适物理初相后，同一不可变完整g分支上的真实非线性趋零及全域证书，才能用于完成标准第4、5条。P约1e-6本身与Gram≤1e-6没有这种含义。
