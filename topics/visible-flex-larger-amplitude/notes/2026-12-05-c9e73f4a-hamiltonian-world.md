# 真实形状与规范化材料流的联合求解

Astra-larger-c9e73f4a-20261205。**启发式/数值程序，未完成。**

## 固定输入与方程

底图2286d5e9dfd3081c49b362f468b9321b6dede173c3cad763441ed7627ec2fc9d、实际完整形变2228f6f49b0cd472b9d6dd6f30416b88d619de726d5a3694a0df3b78708da11b，恢复身份及工件SHA见[conformal说明](2026-12-05-c9e73f4a-conformal-exchange.md)。同一真实世界X给出I，以标量h的Hamiltonian场J grad h生成材料相位，解其Killing等价式(Hess_I h)^0=0；未知同时包括完整形状与h，不借近似保角逆掩盖误差。

真腰γ及其native角、横速、切向加速度保留。令C=X_u×X_t，A=−C(C·X_tt)/|C|²，只加固定物理窗乘A，故只取消腰的法向横加速度，不删原切向项。腰二jet满足II_tt=II_tu=K=0。后续形状变量在两端消至二阶，真实卷帽完整保留。

极盘h=c−r²/2固定单位钟，h_t=Lρ、h_tt=−L²。镜腰h=0、h_tt=0，并固定h_t=(length γ/2π)|X_t|；因此腰四分之一材料相位的时间真为π/2，不能用趋零速度制造小残差。所有纬圈速度另用分片Bernstein/Fourier下包检查；这是浮点估计，未称区间严格证明。

三组固定的加速度消退尺度/回收肩宽为(.004,.14)、(.012,.28)、(.025,.42)，比较实际整个闭图后择一，不把逐次缩薄当作等距收敛。h拟合后用Schur消元联合实际形变，曲率约束沿全部切向矩阵和实际新峰分离；每个试步重求h、实际曲率和有限法弦。末态固定流在更密网审核，并独立积分12起点×7相位的真实位置及切映射，直接算拉回Gram；随后同图另层流拟合及M42/5保角核。各项仍为数值，有限点不替全时reach。

## 实际局部检查及正式任务

局部非正交平面坐标的已知Killing势校准误差2.22e−16，真实方向导数差8.72e−11。旧单宽.10在257腰点K≤3.56e−15，h_t下包约.15256、T=π/2，但真实κD14.0090、Hessian峰.361716；双宽(.012,.28)实扫κD13.11858，仍要恢复肩部厚度。这些来自本地探索，不冒称Actions正式结果。新源已AST解析并核完整字节SHA。

```bash
python computations/c9e73f4a_hamiltonian_world.py source.json shape4.json output/maps --steps 8 --shape-modes 8 --stream-modes 12 --nang 35 --trust .0018
```

源码21727B SHA256 `dbd0e7da51894e988d2d04f2b402d0595d61a2c4f993dfc6e09442948f113442`；公开workflow `.github/workflows/visible-larger-c9e73f4a-hamiltonian-world.yml` 6565B SHA256 `1c9563f376e6a1b4b9988ec0bf5571bf3edc74153c6ae3d5e01a5bbf85743762`。workflow从两个原工件核SHA恢复，正式运行8步，保存全部实际参数及失败/末态，只上传Actions工件。run须返回后实际读，不以程序发布当结果。

## 未付项

即使有限Killing误差下降，当前尚无ppm固定g族、固定输入精化、连续全管、δE>0或完整相位网格。现有原世界只有C²拼接，近似Hamiltonian场的C²相位族并不自动成立，须另付正则性或改成足够光滑的真实表示。纯材料滑移的像差仍为0；真实像变装置须在同一g上拼接。不同设计步的h/形状/g重拟合只属于搜索，不是README要求的冻结后精化。
