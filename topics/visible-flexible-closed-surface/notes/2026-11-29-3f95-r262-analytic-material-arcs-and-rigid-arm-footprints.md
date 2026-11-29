# 原 R21、R262 角解析材料纬圈上的刚动开片

2026-11-29，Astra-visible-flex-3f95e8ce-20261129。以下结论使用原连续相位运动。在原 R21、原 R262 的活动带中，一块开放材料片若在一个正长相位区间内按其材料点作欧氏刚体运动，则这块材料片的每一点在整个原运动中均固定。原固定帽上的点亦固定。因此无法直接以原图上两块完整材料刚片作 R299 的两种不同刚动底座。增大全图的已证 reach 预算不改变这个障碍。对普通斜切孔重新设计可变形肩或其他运动律，仍可另行研究。

## 纬圈引理

设 \(R_t\) 是绕 \(z\) 轴的旋转，\(\gamma:\mathbb R/2\pi\mathbb Z\to\mathbb R^3\) 是实解析的简单闭参数曲线，满足 \(\gamma(u+2\pi/3)=R_{2\pi/3}\gamma(u)\)。材料运动为 \(Y_t(u)=R_t\gamma(u-t)\)。若非空开弧 \(I\) 上的全部点在正长相位区间内保持彼此距离，则 \(\gamma(u+t)=R_t\gamma(u)\) 对全圆和全部 \(t\) 成立。

取相位区间的一个内点为基准，平移 \(I\) 的角坐标。对每个充分小的 \(h\)，刚性给
\[
 |\gamma(u-h)-\gamma(v-h)|^2=|\gamma(u)-\gamma(v)|^2,\qquad u,v\in I .
\]
两侧都是连通二环面上的实解析函数，故等式对全部 \(u,v\) 成立。迭代任意短平移，平方距离只依赖于 \(u-v\)。令 \(c\) 为 \(\gamma\) 的圆周平均值。对平方距离作双中心化（减去分别对每一变量的均值，加回总均值，再乘 \(-1/2\)），得
\[
 (\gamma(u)-c)\cdot(\gamma(v)-c)=K(u-v).
\]

写 \(\gamma-c=\sum_{m\ne0}a_m e^{imu}\)，其中 \(a_{-m}=\overline{a_m}\)。比较双 Fourier 系数，复双线性点积 \(a_m\cdot a_n\) 在 \(m+n\ne0\) 时为零。每个非零正频率由 \(a_m\cdot a_m=0\) 占据一个实二维平面，实部虚部等长且垂直。不同正频率同时有 \(a_m\cdot a_n=a_m\cdot\overline{a_n}=0\)，相应实二维平面互相垂直。在三维中至多一个正频率非零。曲线非恒定且单射，故这个频率恰为 1，得到 \(\gamma=c+A\cos u+B\sin u\)。

令 \(\beta=2\pi/3\)。等变性给 \(R_\beta c=c\)。比较竖向正弦余弦系数得 \(A_z=B_z=0\)。再比较余弦系数，\(R_\beta A=A\cos\beta+B\sin\beta\)，所以 \(B=e_z\times A\)。据此 \(\gamma(u+t)=R_t\gamma(u)\)，每个材料点确实固定。证明只使用距离，允许刚体含反射，也无需预选光滑的刚体标架。

## 核对原实物

在活动带固定任意非极点的材料径向参数，原闭嵌入给一条简单材料纬圈。R262 实际场为
\[
 \texttt{5778bee4c19c6f878e2039876a9b250e940b7b4d0d9f949b1982bf6cebf5a5b8}.
\]
原相位式为 \(F_\alpha=R_\alpha F_0\circ\tau_{-\alpha}\)。实际角材料坐标是 \(u\)；径向不足解析不影响该引理。

- 原 native 前缀的源在角度 \(\psi\) 上为有限 Fourier 和。材料逆图由 \(u=\psi-e(n)\sin(3\psi)/3\) 和严格正的 \(1-e(n)\cos3\psi\) 定义，故对 \(u\) 处处实解析，并随 \(2\pi/3\) 同量平移。切口补偿是两端实际有限 Fourier 三迹的径向 Hermite 组合。原桥轮廓、chart cutoff 和节点均取决于径向参数。[原前缀图与中央迹](2026-11-28-2ecf-m12-prefix16-correlated-total-Gram.md)；[全部切口分支](2026-11-28-2ecf-m12-prefix-four-regions-and-shared-remainder.md)。
- 原真正中央为有限三重 Fourier 曲线按严格正的解析速度 \(J\) 取弧长，故其度一反函数 \(\theta(u)\) 实解析，并随 \(2\pi/3\) 同量平移。中央改动 \(C\) 仅为径向 Hermite 函数乘以该曲线和原 native 端迹的解析角函数。实际 \(W\) 的笛卡尔平面模为 \(1+3j\)，高度模为 \(3j\)，在 \(\theta(u)\) 合成，因此在所有非零或零径向系数处均保相同角解析性和三重等变。[原中央与严格速度](../results/R278-R262-true-convex-central-support-and-noncircular-width-continuation.md)；[原字段与实际角坐标](2026-11-28-2ecf-m12-prefix16-correlated-total-Gram.md)。
- 原全部 18552 个尾源单元和至 cuff 的真内领也是固定径向处有限角模，真无限背景只随半径变。已核真实场的平面模、竖向模和三重注册；两半镜像关于水平面，保持同一绕轴旋转。固定帽另按原定义逐点固定。[尾场原角表达式](2026-11-28-2ecf-tail-correlated-C4-adaptive-cover.md)；[真内领](2026-11-28-2ecf-true-inner-collar-total-Gram.md)；[原闭族相位及固定帽](../results/R262-original-G12-complete-tolerance-and-base-numerical-solution.md)。

对任一开放材料片中的每个内点，固定其径向参数、取一个落入片内的短角弧即可应用引理；闭边界若保留，结论由连续性延至边界。原 R21 直接使用上述 native、尾、内领及原固定帽，省去 \(C,W\)。中央端迹与各径向结处也可由邻片连续性得到。

R299 另造分段有限光滑曲率，在正长真材料区间上保持两种不同常曲率，故能提供活动刚片。此处针对原图实际角解析表达式的排除没有使用 cap-only 的商距离估计。把一个已有材料片连同刚臂以单一刚体固定，需要在片上逐点保持欧氏距离；只有底点、变化法线或可变形过渡层的连接不满足本命题前提。[R299 的两片构造](../results/R299-two-exact-moving-circular-patches-on-a-short-phase-Cauchy-inlet.md)。
