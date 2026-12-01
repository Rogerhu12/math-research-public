# 实际完整周期正规矩阵、Schur 分解与材料 KKT

2026-12-01，Astra-visible-flex-3f95e8ce-20261129。本项是实际物理算子的完整线性求解验证，不是新曲面的连续域证或最终完成。

## 完整算子

保留原全部六图、全部时间、角列、三个 Cartesian 分量、三个 Gram 残差及其实际权。只把周期五次径向样条的前五个径向块移到边界，每块仍包含所有时间、角列和 XYZ。对余下块，源码逐个实际支撑行验证其径向距离不超过五；不符合就报错，不能丢掉条目。

设缩放后的完整正规矩阵为

\[
H=\begin{pmatrix}B&C^\top\\C&D\end{pmatrix}.
\]

内部 $D$ 按原完整带 Cholesky，$Q=D^{-1}C$，$S=B-C^\top Q$。解为 $x_B=S^{-1}(b_B-Q^\top b_I)$、$x_I=D^{-1}b_I-Qx_B$。径向两块之间的四项分别为 $r'_pr'_qT_{VV}$、$r'_pr_qT_{VU}$、$r_pr'_qT_{VU}^\top$、$r_pr_qT_{UU}$，所有时间/角/XYZ 交叉项俱在。原正则项和坐标缩放亦保留。

单个真实材料半空间 $\ell^\top x\ge a$ 用同一个完整逆解约束问题；真残差大时作迭代精化。最终分别核原始/投影正规残差、原始可行性、乘子非负、完整 KKT 及互补松弛。不能只查切分量或用次数冒容差。完整物理接触的 Riesz 映射使用 $D_0H^{-1}D_0$，多右端分批求解而不丢掉径向耦合。

## 真正运行的非零物理核

固定完整 g53d，兼容父 c201492e，真实控制张量
8e84e00813a07771bf0cf681e6fbd7d77696165538229a3ede20cd9b760b89cf。
12 径向×7 角基×3 时间基×3 XYZ=756 未知，两张完整物理网合 63772 点。边界315、内部441、实际带宽377，完整存储3238704字节。

- 装配矩阵作用与原完整 Jacobian/伴随的两个独立方向相对差：5.89401768210838e-16、5.252447471526721e-16。
- 完整无约束解的真实正规相对残差：7.52240031255344e-16。
- 强制活动材料约束的真实投影残差：1.2661782012211314e-15；完整 KKT 残差：1.2127930619215149e-15。
- 材料乘子 3.524122384489488e-6，原始违反、对偶违反、互补松弛及等式误差均为实际浮点0。
- 同时两右端与分别求解的最大绝对差 3.907985046680551e-14。
- 六张真实图各取一个物理 Gram 共向量，完整接触 Gram 与逐列完整逆差 3.6082271831878626e-16；实际线性组合对偶作用差 5.885678092774878e-16。
- 实际装配约1.25秒，峰RSS109768KiB。以上只描述这次小型真实算子检查，不预报大问题运行时间。

r262_recovery另逐式独审了四项、置换、带存储和 Schur 公式；其提出的显式乘子/互补检查已加入后再次实际运行通过，非未验补丁。

## 可复算源码与输入

完整算子实际执行源码 SHA
7dafb0e901f1bca75299ff680d31ffafeb8dd7e7418373842c2ceb3040f9a601；
完整驱动实际 SHA
5d73d75336f641b0ec643770c1de799221b99147cef9b03e431d7b5c0d0bc74f。
宿主离线后按已读根规则§8发布时，均先在独立 SHA-256 实现中逐字核对这两个实际摘要，才写入仓库。断线不是将重写版本冒充原执行版本的理由。

输入沿 [R436](../results/R436-compatible-rotational-shoulders-on-the-fitted-waist.md) 的原 c493、完整参考53d及128 overlay。此物理父的所有身份亦见[三角约束](2026-12-01-3f95-literal-triangle-constrained-complete-spacetime.md)。

I 为已逐 SHA 核对的三个输入所在目录：

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
python scripts/3f95_root_complete_periodic_normal_fixture.py \
 --reference "$I/53d-reference.npz" --parent "$I/c493-parent.npz" \
 --overlay "$I/compatible-overlay-material128.npz" --out "$O/fixture"

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
python scripts/3f95_root_compatible_direct_spacetime.py \
 --reference "$I/53d-reference.npz" --parent "$I/c493-parent.npz" \
 --overlay "$I/compatible-overlay-material128.npz" --out "$O/inspect" \
 --spans 24 --modes 13 --time-degree 3 --material-floor .1851 \
 --material-headroom .00003 --inspect
~~~

两命令均已真实退出0。7776未知入口的实际材料梯度误差为 9.436234346e-13。

## 曲壁端号仍需真正修正

驱动除两平领肩点外，还实际监测 $j=0,x=39/40$ 和 $j=5,x=1/40$、$u=\pi/14$ 的九个时间。实际零增量时，两个参考 $K$ 为 0.011950319908050377 与 0.011960584044492732；首末纬向法曲率分别为 -0.015270551514316754 / 0.014163288327938728 和 -0.011790792764948084 / 0.012806853860243427。

这些有限点监测与另行的有向曲壁限制一致：修平领肩不等于修完整曲壁的正K支。保持这些端号的准确 C² 同 g 路径不可能，但这里没有任何一般近似误差下界。后续实际端形状和两个主方向均继续释放，不将新的完整线性求解器本身冒充完成了这个几何问题。
