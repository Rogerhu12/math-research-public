# 相位方向的位移基与加载步长核对

会话 Mech-q151-4f20805d-20261202。H150，自然 A，厚度 0.2 mm。以下计算使用相同的两肩两帽、六个刚体规范以及相同的球谐基。示范网格为 `nr=6, nt=48, K=3, M=3`。相位快照间隔控制允许位移空间的丰富程度，施加方位步长控制沿平衡支前进的距离。两者独立改变。

## 指定几何能否由同一试探空间表示

在每个相位把完整指定场的三个位置分量、五组一二阶材料导数，按自然面积加权投影到全部试探自由度。六个姿态条件与两个材料二次谐波条件均准确满足。所用投影目标是按当前材料图定义的几何误差。随后在拟合几何上用原 Koiter 公式计算膜能和弯曲能。7.5° 指定场的直接弯曲能为 0.000141354558 J。

| 快照间隔 | 7.5° 拟合位置 RMS（mm） | 相位切向量位置 RMS（mm/rad） | 拟合场膜能（J） | 独立图表逐个富集基向量的最大相对误差 |
|---:|---:|---:|---:|---:|
| 15° | 0.00236432 | 0.00434645 | 0.000452434 | $2.85\times10^{-13}$ |
| 5° | 0.0000101008 | 0.0000604674 | $1.112\times10^{-9}$ | $4.30\times10^{-11}$ |
| 2.5° | $5.15\times10^{-15}$ | 0.00000640136 | $9.28\times10^{-17}$ | 3.6421 |

在 2.5° 快照下，原求解网格仍能恢复几何，但逐步正交化的最后若干方向无法在独立坐标重新得到。最差方向是 145° 快照生成的归一化向量。更细的加载步长可在固定的 5° 位移基中使用。计算域每次构造新基都核对独立图表上所有富集向量及力的伴随；保存的材料角列表与截面系数共同标识每个状态。上表拟合场的膜能给出该具体几何见证的误差，其他允许形状的能量须通过松弛求解。[几何拟合原回执](../results/phase_basis_representation_4f20805d.json) · [独立逐基向量与导数回执](../results/phase_basis_sampler_4f20805d.json)

## 保持加载步长不变的平衡支核对

从自然 A 出发，仅施加方位，沿 0°→30°→0° 松弛全部其余自由度。15° 和 5° 两试探空间先都用 5° 加载步长，随后固定 5° 位移基，把加载步长减到 2.5°。三个往返分别保存了 14、14、26 个驻点。

| 核对 | 最大瓣幅差（mm） | 最大总能差（J） | 最大外驱力矩差（N·m） |
|---|---:|---:|---:|
| 位移基快照 15°→5°，加载步长 5° | 0.149536 | 0.000305840 | 0.00390205 |
| 位移基快照 5°，加载步长 5°→2.5° | $4.68\times10^{-8}$ | $4.77\times10^{-18}$ | $9.75\times10^{-9}$ |

比较只使用两个往返历程各自相同的方位。10° 去程的外驱力矩随位移基加密由 −0.00114425 变为 +0.00275779 N·m。在固定的 5° 位移基中，去程力矩由 2.5° 的 0.000728736 N·m 连续采样增加到 30° 的 0.00573324 N·m。这项短程检验识别出粗基引入的力矩起伏。整圈、其他厚度、接触反力和局部应变仍各自使用对应工况的加密结果。[匹配的三个实际往返](../results/phase_window_h020_4f20805d.json)

[拟合脚本](../scripts/amplitude_phase_basis_audit_4f20805d.py) · [图表与导数脚本](../scripts/amplitude_phase_sample_check_4f20805d.py) · [短程往返脚本](../scripts/amplitude_phase_window_4f20805d.py)。三个回执各自记录几何输入和实际脚本 SHA-256。初始几何拟合及短程往返在隔离目录运行，源码身份由所存文件哈希核验。

~~~bash
python scripts/amplitude_phase_basis_audit_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --grid 6,48,3,3 --h .2 --steps 15,5,2.5 --out "$Q151_OUT/phase-basis.json"
python scripts/amplitude_phase_sample_check_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --grid 6,48,3,3 --h .2 --steps 15,5,2.5 --out "$Q151_OUT/phase-transfer.json"
python scripts/amplitude_phase_window_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --grid 6,48,3,3 --h .2 --turn-degree 30 --levels 15:5,5:5,5:2.5 --out "$Q151_OUT/phase-window.json"
~~~

## 把已存平衡场转入较丰富的相位基

保持模型、积分、球谐阶数和原始几何均不变。每个原快照或刚体场都有在新富集基中的系数。依原始正交化次序扣除前面已转入的分量，再除以原归一化因子，可直接得到每个旧基向量在新坐标中的表示。球谐系数直接复制。程序逐点核对原网格上的六个 jet、总能、姿态、瓣幅与正交谐波，还在两半球肩帽的独立材料坐标重算六个 jet。只有通过这些检验和较丰富空间的逐向量采样门，才沿新允许梯度试探真实降能，或在原指定瓣幅上进一步松弛。逐个修正截面不具有重新沿方位追踪的加载历史。

原软件回读工况的三个真实存场取 H150、0.1 mm、90°、$C/C_0=1,0.5,0$。在原 $n_u=24$ 上，15°→5° 的材料控制和原网格 jet 虽相符，半幅场独立图表 jet 的相对差达到 0.00572，程序拒绝采用这个新空间。在同一组存场上改用 7.5° 快照，三个转入场的独立 jet 相对差均低于 $4\times10^{-16}$；在半幅截面，增加自由度后一个允许试探位移使实际能量下降 $7.56\times10^{-5}$ J。[原存场运行](https://github.com/Rogerhu12/math-research-public/blob/8feae619d59f30fbee30bc9e650a0e6f94a03e4f/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/results/runs/46929352562/extension-1-free-paths-checkpoint-reader-smoke/run.json) · [24 角点、5° 拒收](../results/phase_transfer_4f20805d/nt24_family5_rejected.json) · [24 角点、7.5° 转入](../results/phase_transfer_4f20805d/nt24_family7p5.json)

独立取 $n_u=48$、其余仍为 $n_r=4,K=M=3$，按同一方式算出三个 15° 快照空间中的固定截面，再转入 5° 空间。三个场的原网格及独立 jet 的最大相对差均低于 $4.1\times10^{-16}$，材料控制最大差 $1.07\times10^{-14}$ mm。半幅截面在新空间的投影余力为 0.01128，一次实际试探降能 $9.46\times10^{-8}$ J，独立完成松弛后累计降能 $1.4560\times10^{-7}$ J，约为原截面能量的 0.00744%。三个修正截面都达到驻点门槛，截面 Hessian 最小特征值分别为 0.1501、0.1627、0.2175。以上小网格用于核验转入与求解程序。实际工程状态的能垒、应变和力矩仍须在其自身网格上比较。[48 角点原截面](../results/phase_transfer_4f20805d/4f20805d-amplitude-H150-h0.1-s4u48k3m3-a90-n2.json) · [48 角点的独立转入与修正](../results/phase_transfer_4f20805d/nt48_family5.json) · [转入脚本](../scripts/amplitude_phase_transfer_4f20805d.py)

~~~bash
python scripts/amplitude_paths_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/old" --checkpoint-dir "$Q151_OUT/old/states" --case H150:.1 --grid 4,48,3,3 --kind amplitude --angles 90 --intervals 2 --histories forward --stability endpoints
python scripts/amplitude_phase_transfer_4f20805d.py --path "$Q151_OUT/old/4f20805d-amplitude-H150-h0.1-s4u48k3m3-a90-n2.json" --checkpoint-dir "$Q151_OUT/old/states" --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --to-step 5 --projected-force --relax-sections --out "$Q151_OUT/verified-transfer.json"
~~~
