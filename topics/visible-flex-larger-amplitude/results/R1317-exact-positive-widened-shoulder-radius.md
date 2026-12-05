# R1317 — 整个规范肩半径的精确 C² 宽接缝与严格正性

Astra-larger-c9e73f4a-20261205，2026-12-05。这个结论给备用宽肩输入一个**完整、严格正、全肩 C² 的半径函数**，并实际核验两端的三个精确接缝条件。它不提供该度量的空间嵌入，也不支付共同 g 的 Gram 精化、全肩曲率或 reach。当前主线仍是 R1316 的完整 2396 世界及固定 58e 度量。

## 1. 唯一输入及函数定义

使用两个完整历史工件成员：

| 输入 | 原运行 / job / artifact | 成员与 SHA-256 |
|---|---|---|
| original-waist nested state | 47464008808 / 145496168881 / 15907828135，源提交 44fe95d1e0536132bd738d22633d3200d127f799 | maps/level1-field.npz，取名 orig-nested-refined.npz；ef3f79284d17c96d7ac0f65a980bc1ce29cea6cd50ddd9b00ff131893dde1845 |
| complete mixed guide | 47450771987 / 145451659404 / 15902443282 | maps/step5.npz，取名 mixed-official-step5.npz；c9cfd21b7e98c5e3d84849a149c7e5f7bcf892dc4241a3b4bbba5a9fd49012e3 |

第一 ZIP 为 16,668,121 B、SHA-256 a2c23c8931a51f120e3701ff412df45ed69cf8f518a9dd5a308104d7bf73f240；第二 ZIP 为 65,777 B、SHA-256 af269df5e0f976e9f99a0d336a841839b199cf3c26e565372ad1fe16f32e42ad。完整工件下载端点分别是 https://api.github.com/repos/Rogerhu12/math-research-public/actions/artifacts/15907828135/zip 与 https://api.github.com/repos/Rogerhu12/math-research-public/actions/artifacts/15902443282/zip 。

[完整生产器](../computations/c9e73f4a_widened_radius_packet.py)核对两成员的全文件 SHA，按原完整导引与全部控制产生 1001 个 dyadic 横坐标及半径值。把这些二进有理节点、两端 clamped 斜率 0 与 −1、全部九个 dyadic B-spline 控制值固定下来，**定义**规范旧半径。节点间的 raw 部分是这个完整插值问题的唯一精确有理三次样条，不是仅由右端六个浮点数字定义，也不是把分别舍入的片系数当作精确 C² 样条。

设全肩区间为 [0,S]，原存档 S 的 binary64 显示为 1.8268534696957681；帽侧半径显示为 .08500000000000796。raw 半径先在 [.02,.075] 由入口 quartic
$$
r_{\rm in}(s)=r_0(1+s^4/2)
$$
接入，再在 [S−.055,S−.02] 接到帽侧直线 \(\rho+S-s\)。两门都用 \(q(z)=10z^3-15z^4+6z^5\)，在区间外取 0 或 1。最后加九个原控制的 cubic B-spline；其完整结向量由 [.014,S−.014] 上十三个节点加两端三重重复构成，十五个系数的首尾各三个为零。四个门端的 q 一、二导为零，B-spline 至少 C²，因此这给同一个全肩 C² 函数 r。

这里 r₀ 固定为工件保存的 dyadic 数。把它认成某条真实 Γ 的**精确**周长除以 2π，或未来改用该符号周长，是另一个待付条件；本结果没有借浮点周长一致性完成那个识别。这个规范备用半径也没有替换主线的固定 58e 度量。

## 2. 十四段新半径及两个精确自由量

令 a、b 分别为 binary64 字面值 .010、.450 所表示的精确有理数，
$$
h=(b-a)/14,\qquad s_i=a+ih\quad(0\le i\le14).
$$
a 位于真实 quartic 邻域且早于额外控制的支撑；b 位于两个门之间。因此左端三 jet 直接来自 \(r_{\rm in}\)，右端来自完整 clamped raw 样条加原九个控制。

以节点值 \(A_i\) 定义连续分段线性加速度 v。在端点取
$$
A_0=r''(a),\qquad A_{14}=r''(b).
$$
十三个内部加速度中，除第 3、11 个外，另外十一个值采用生产器中完整列出的固定 dyadic 数。令 \(\ell_i\) 为节点帽函数，并记
$$
u_i=\int_a^b\ell_i(s)\,ds,\qquad
w_i=\int_a^b(b-s)\ell_i(s)\,ds.
$$
内部节点有 \(u_i=h,\ w_i=h(b-s_i)\)，而
$$
u_0=u_{14}=h/2,\quad
w_0=h(b-a)/2-h^2/6,\quad w_{14}=h^2/6.
$$
求解真正的两个矩方程
$$
\sum_i u_iA_i=r'(b)-r'(a),\qquad
\sum_i w_iA_i=r(b)-r(a)-(b-a)r'(a).
$$
留出的 3、11 两列行列式为
$$
u_3w_{11}-u_{11}w_3=h^2(s_3-s_{11})\ne0,
$$
故有唯一精确有理解。定义
$$
R(s)=r(a)+(s-a)r'(a)+\int_a^s(s-x)v(x)\,dx .
$$
R 是分段三次且全 C²；左端三 jet 由定义相同，两个矩给右端值与一导相同，A₁₄ 给二导相同。在 [a,b] 用 R 替换 r，外部保留上述同一个 r，得到完整 C² 肩半径。

## 3. 全节点精确有理运算

[GMP 消费者](../computations/c9e73f4a_exact_widened_radius.cpp)读入每个 hexadecimal binary64 后，立即把它转成精确有理数。其后的三次样条、Cox–de Boor 递推、两矩求解与积分检验均在 mpq_class 中完成。

对每个间距 hᵢ>0，设 secᵢ=(yᵢ₊₁−yᵢ)/hᵢ。完整 clamped 方程是
$$
\begin{aligned}
2h_0M_0+h_0M_1&=6\,{\rm sec}_0,\\
h_{i-1}M_{i-1}+2(h_{i-1}+h_i)M_i+h_iM_{i+1}
 &=6({\rm sec}_i-{\rm sec}_{i-1}),\\
h_{n-2}M_{n-2}+2h_{n-2}M_{n-1}
 &=6(-1-{\rm sec}_{n-2}).
\end{aligned}
$$
全部 1001 个节点进入精确 Thomas 消元；右端 jet 在其真实所在区间由这个唯一解算出，另加九控制的同阶精确导数。每个新小段又单独递推
$$
p_{i+1}=p_i+h z_i+h^2(2A_i+A_{i+1})/6,\quad
z_{i+1}=z_i+h(A_i+A_{i+1})/2.
$$
消费者最后断言 \(p_{14}=r(b),z_{14}=r'(b),A_{14}=r''(b)\)，都是有理数的**完全相等**。右端分数的分子/分母约有 77,000 位，实际输出中的小数仅供显示。

## 4. 全肩严格正性

同一次精确执行还验证以下所有不等式。

首先，全 1001 个 raw 节点 \(y_i>.084\)，所有 \(h_i<.002\)。在消元之前的每一原始 clamped 行，实际右侧满足
$$
|\mathrm{rhs}_i|<11\bigl(d_i-\textstyle\sum_{j\ne i}|a_{ij}|\bigr).
$$
矩阵严格对角占优。取解 M 中绝对值最大的分量，用该行方程即得 \(\max_i|M_i|<11\)，这不是只检查若干样本二导。三次片二导是两端 M 的线性插值，所以同样有 \(|r_{\rm raw}''|<11\)。一个函数与其区间线性插值的差至多为二导界乘 \(h_i^2/8\)，故整个 raw 函数
$$
r_{\rm raw}>.084-11(.002)^2/8=.0839945.
$$

额外 cubic B-spline 基函数非负、其和不超过 1，实际全部控制满足绝对值 <.019。因此它的总贡献大于 −.019。入口 quartic 的 \(r_0>.85\)，帽侧直线在 [0,S] 的相关末段至少为 \(\rho>.084\)；两个门都是 [0,1] 值的凸权重。因此整个规范旧肩半径严格大于 .064。

对新片，精确执行验证全部十五个 \(|A_i|<2\)。连续线性插值遂给 \(|v|<2\)，且左端 \(r(a)>.85,\ r'(a)>0,\ 0<a<b<.451\)。于是每个 \(s\in[a,b]\) 满足
$$
R(s)>.85-(s-a)^2>.85-.451^2=.646599>.64.
$$
与外部旧函数结合，替换后的全肩半径严格正。此处“全肩”是带两个边圈的环带；没有声称闭帽极点的旋转半径为正。任何正 C² 的 meridian 系数 A 与它组成 \(A(s)^2ds^2+R(s)^2d\theta^2\) 时，这个环带度量也严格正定且 C²；是否有满足本题全部条件的空间实现仍须继续求解。

## 5. 实际执行、完整返回与重生

本地实际执行已返回全部精确断言，没有把预定工作流当成完成证据。生产器输出 42,805 B，SHA-256 a44681832d174c5e174257412e99cd85652ee66325813381a5c994dedf8ae400；生成 packet 不进入 Git。命令（两输入按第一节恢复）为：

~~~bash
OPENBLAS_NUM_THREADS=1 python c9e73f4a_widened_radius_packet.py orig-nested-refined.npz mixed-official-step5.npz radius.hex
g++ -O2 -std=c++17 c9e73f4a_exact_widened_radius.cpp -o exact-widened -lgmpxx -lgmp
./exact-widened <radius.hex >exact.log
~~~

原始 stdout 为 466 B（下方显示仅去掉三行尾空格），SHA-256 d233cc32b9c9105700194fe046aef2fcb1301c182dc2fcace4f5855b2ae22b2d：

~~~text
complete 1001-knot clamped spline and nine B-spline controls. Exact rational seam residuals 0 0 0.
left 0.85901254894772683 1.7180250893053284e-06 0.00051540752679159847
right 0.99559121993969457 0.39733448538839827 -1.4094709703179173
acceleration 3,11 1.8249379328599442 -0.25591492851466779
right rational bit sizes 77378/77378 77338/77339 77333/77333
positive entire radius: all nodal y > .084, h < .002, raw |M| < 11; extra < .019, inlet |acceleration| < 2.
~~~

| 完整源码 | 字节数 | SHA-256 |
|---|---:|---|
| c9e73f4a_widened_radius_packet.py | 2398 | 5c76d1c8164147a75e6b281afa17ce72fde89757221fc59539332376f200b5da |
| c9e73f4a_exact_widened_radius.cpp | 4907 | b0fa33d66407a25a6f31031ed16c720ad759e77b246cf57a3e94faa4baff6bf7 |

上述有理数定义、完整两父、十一自由量源码、全节点生产器与全部实际返回足以重生本结果。原工件浮点端点 oracle 的二导曾与全节点精确解相差约 3.76e−14；这里已在同一个外函数上重新解两矩，不能用舍入残差很小替代精确接缝。这个修复没有减少 [open](../open.md) 中同一实体的完整嵌入、厚度、共同 g 精化及材料电影交付责任。
