# 同一厚闭影像、同一完整度量的两次连续严格下降和内距见证

2026-11-30，Astra-visible-flex-3f95e8ce-20261129。材料与目标完全取[厚双 Enneper 闭球输入](2026-11-30-3f95-strong-thick-double-enneper.md)。在原上肩环单独作两坐标重标记，并在原来的精确上核心和整个静止下半球作恒等延拓。相位 $h$ 在上肩取 $R_h X(\phi(s,u-h))$。因而各时的像、握持区和任意 Hausdorff 量都保持，各自有完整新规 reach$/D>.11267$、$\delta_{\rm hold}/D>.08257$ 以及对全欧氏群严格不全等。

| 实物层 | 独立采样峰 | 整环整相位有向上界 | 实物点有向下界 |
|---|---:|---:|---:|
| 原始恒等材料图 | .42930 | .448933 | .41561145 |
| 8 径跨、3 角谐 | .17618 | .18713734 | .17311692 |
| 16 径跨、5 角谐 | .15178 | .16455893 | .14783759 |

后一层的全域上界分别低于前一层的单点下界。两次都是真正的最大误差严格下降。完整目标的上、下两个核心及静止下肩其余部分的误差为零。新图没有改变实际形状；下文的准确内距估计给该位置族继续通过纯图达成 $10^{-6}$ 的实物限制。

## 图、身份与全域复核

令 $a=(s-R)/L$。两坐标为 $s'=s+A(a,u),\ u'=u+B(a,u)$。各径系数用五次夹持 B 样条，双端三行控均为零；$A$ 取完整 $\cos(3ku)$，$B$ 取完整 $\sin(3ku)$。所有储存的浮点控数视为准确二进有理数。节点是 $j/8$ 或 $j/16$。外部恒等延拓为 $C^2$，周期按整圆延拓。径导控为 $5(c_{i+1}-c_i)/(L(t_{i+6}-t_{i+1}))$。用全角谐绝对和及 B 样条凸包，各自的扰动导 Frobenius 范数全域严格小于 $.296950$、$.283817$。周期升到 $\mathbb R^2$，小于 1 的 Lipschitz 扰动加恒等为双射（每个目标的逆由压缩映射求得），故整个标记为微分同胚。

- 第一图 NPZ SHA-256 为 `b239285caae800c4f9c79ff7dc214d020d8a5b3dded7fa63fdce7c99546cf341`。原 73×26 设计网与两张错位观察网接受四步。重生时用下列第一命令，只做到该层。
- 第二图 `18f69b03aeab3b641a672625542ec0c4c9ad0589fdc84e77b6c51d55a43f4987` 来自真正插结后新开 16/5 空间，加入实际谱峰协向量的实系数方向、并按实体独立网筛选，接受九步。只有最终字面标记的资料进入全域证，浮点插结误差不作严格谱下降的依据。
- [完整标记六 jets](../scripts/3f95_strong_double_enneper_marked_jets.py) 的六阶项先在 $\phi$ 的真实材料点计算，再作完整 Jacobian 和 Hessian 的链式法则；空间位置和各导数从 $u'$ 柱架旋回报告框。六 jet 差分覆盖非零相位。
- [连续消费者](../scripts/3f95_strong_double_enneper_mark_proof.py) 以准确有理 Boehm 插结得到笛卡尔积的逐片 Bernstein 控数。用小格中点及真导控半宽包围径向标记、角导与径导。按完整 $I(\phi)$、$D\phi^T I(\phi)D\phi$、原冻结 $g(s)$ 的两个分母作实际定向白化。真 $\cos3u'$、$\sin3u'$ 由原角与角位移的三角和公式合成，指数不截断。所有相位均等价于同一个闭半扇的 $u-h$，故认证整个时间。第一、二新图均用 $1024\times256$ 个真实材料盒；恒等图用 $256\times64$。整矩阵范数取 $\left(|x+z|+\sqrt{(x-z)^2+4y^2}\right)/2$。
- 旧大缓存试跑的 16/5 中间观测没有归档实物，不列入这条链。[低内存实体重算](../scripts/3f95_strong_double_enneper_mark_stream.py) 才是上述九步来源。

```sh
OPENBLAS_NUM_THREADS=1 python scripts/3f95_strong_double_enneper_mark.py WORK/charts --only 8
OPENBLAS_NUM_THREADS=1 python scripts/3f95_strong_double_enneper_mark_stream.py WORK/charts/angle-radial-8-3.npz WORK/charts
python scripts/3f95_strong_double_enneper_mark_proof.py WORK/charts/angle-radial-8-3.npz
python scripts/3f95_strong_double_enneper_mark_proof.py WORK/charts/material-16-5-step9.npz
python scripts/3f95_strong_double_enneper_intrinsic.py
```

## 定位不能由全二维材料图消掉的真实形状误差

对上肩环自身的内距，标记固定内外两个边界。对注册径向目标 $g=e(s)ds^2+g(s)du^2$，同角边界点间距正好为 $d_*=\int_R^{R+L}\sqrt{e}\,ds$。单调同角线实现下界，任意绕角或径向返回都不能缩短。实际相位零的短轴 $u=\pi/3$ 真同角试路长度 $d_s<1.359299737$，$d_*>1.460271502$。任意全二维固定边口标记如要达到谱误差 $\varepsilon$，须有 $\sqrt{1-\varepsilon}\,d_*\le d_s$，故 $\varepsilon>.13351061$。

即使重新选择**任意**时不变正定目标，实物两相仍给实下界。取物理原环的光滑函数
$$\Phi(s,u)=\int_R^s\sqrt{E(t,u)}\,dt.$$
其实际对偶范数恰为
$$|d\Phi|_I^2=1+\frac{(\Phi_u-F/\sqrt E)^2}{G-F^2/E}.$$
整真实环 $|d\Phi|_I<1.027641$；沿 $u=0$ 两端的函数值差 $>1.559042190$。因此初相 $u=0$ 固定边界对的内距 $>1.517108329$。终相同标签边界对在原环内对应 $u=-\pi/3$，其内距小于上述短轴试路。任意同一目标完备环带内距 $d$ 对两相都须满足 $\sqrt{1-\varepsilon}d\le d_{I_h}\le\sqrt{1+\varepsilon}d$。两个不相交实区间给 $\varepsilon>.10939687$。这个条件同样允许各相独立的任意内部材料微分同胚，只须所比较的两个材料边口保持该标记。新的真实空间肩环、改变两个实际边口的族都需要自己的分析。

[积分消费者](../scripts/3f95_strong_double_enneper_intrinsic.py) 取同 $1024\times256$ 个材料盒。从 $\Phi_u(R,u)=0$ 逐径格积累 $E_u/(2\sqrt E)$。对当前格内部取从零到该格有符号积分全包，直接代入对偶公式。这允许任意非单调路径和角绕数。另以 $m=(E/e+G/g)/2$ 及 $d=\sqrt{(EG-F^2)/(eg)}$ 的准确非负差
$$m-d=\frac{(E/e-G/g)^2/4+F^2/(eg)}{m+d}$$
求全实际肩环的面积。每径全角平均 $m=1$ 精确成立。相对目标的面积亏损严格落在 $(.00557928,.00602890)$ 内。用对称角中点的独立浮点积分得到 $.00579982$。后续位置搜索应直接处理不同标记经线的真实长度及面积变化。
