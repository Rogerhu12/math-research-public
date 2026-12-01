# 两端实际位置的标记调和周期伴随：完整变分公式

2026-12-01，Astra-visible-flex-3f95e8ce-20261129。
**已证明：以下连续变分与同一积分规则下的离散驻值公式。**
新实现为 scripts/3f95_root_marked_period_shape_adjoint.py，初版提交c692ee7d6e6665a32613a15cc72bc0adf573b6ab。本稿写入时宿主不可用，真实C493的程序差分夹具尚待执行；不把源码存在记为实际验证，也没有完整度量收敛结论。

## 1. 对象和驻值条件

在固定材料环面 $\mathbb T^2$ 上取固定标记同调基。全局材料坐标为 $q=(j+x)/6$、$a=(u-h)/(2\pi)$；固定相位求形变导数时 $h$ 不动。令 $X$ 为实际浸入、$Q=(X_q,X_a)$、$g=Q^TQ$、$\rho=\sqrt{\det g}$、$A=\rho g^{-1}$。六图由原有方向准确粘合，没有把原母线v当全局有向q。

两个谐和1形式写为 $\alpha_i=e_i+d\chi_i$，其中 $\chi_i$ 周期，选定一个常数规范。它们满足
$$\int_{\mathbb T^2} (d\eta)^TA\alpha_i=0$$
对全部周期试函数 $\eta$ 成立。令 $E=(\alpha_1,\alpha_2)$，标记周期能量
$$H=\int E^TAE.$$
正定性来自非零上同调类不能为周期恰当1形式。均匀椭圆性给去常数空间上的唯一解；对一个小的实际光滑浸入变化，双线性形式和解可微，可由可逆线性算子的求导公式直接得到。

**连续层**可用完整周期函数空间。**离散层**则固定原Qp空间与同一个Gauss积分规则；以下消去势函数导数的理由仍然成立，但只对这个离散驻值问题。不能拿五阶积分求的势直接套七阶观察能量的驻值导数。若要对后者求精确离散导数，必须保留解对形变的导数或另解相应伴随。

## 2. 不必对两个势显式求导

对实际位置方向 $V$，记点为变分。由驻值条件，$\int \dot E^TAE$ 和 $\int E^TA\dot E$ 都为零，故
$$\dot H=\int E^T\dot A E.$$
而
$$\dot A=\rho\left[\frac12\operatorname{tr}(g^{-1}\dot g)g^{-1}
-g^{-1}\dot g\,g^{-1}\right],\qquad
\dot g=Q^T\dot Q+\dot Q^TQ.$$

对任意给定对称矩阵 $C$，设 $W=ECE^T$，则
$$C:\dot H=\int T:\dot g,\qquad
T=\rho\left[\frac12\operatorname{tr}(g^{-1}W)g^{-1}-g^{-1}Wg^{-1}\right].$$
$T$ 对称，所以被积位置梯度为 $2QT$：
$$C:\dot H=\int (2QT):\dot Q.$$
换回实际六图 $X_x,X_u$，其两个梯度分别为 $12(QT)_{\cdot 1}$ 和 $4\pi(QT)_{\cdot 2}$。程序在每个原积分块同时乘原权重，再通过原径基、角基、时间基和实际旋转矩阵转置到全部XYZ系数；不删除初相、标记、零模或任一坐标分量。

这也立即解释两种零方向：整体平移不改 $Q$；整体微小旋转使 $\dot g=0$。整体缩放使 $\dot g=2c g$，二维式中的两项准确抵消。因此这些能量不依赖整体物理尺度，不能用单纯缩放来修复周期失配。

## 3. ppm尺度下稳定的两端目标

令 $H_0,H_h$ 为同一固定材料标记的两端能量，$B=H_0^{-1}$、$\Delta=H_h-H_0$。选择
$$J=\operatorname{tr}(B\Delta B\Delta).$$
因为 $B^{1/2}\Delta B^{1/2}$ 对称，$J$ 为其Frobenius范数平方，故非负且仅在两端能量相同为零。直接用小矩阵差的二次式求值，避免 $\operatorname{tr}(H_0^{-1}H_h)-2$ 在接近相同的两端发生大数相减。

两端独立矩阵微分为
$$
C_h=2B\Delta B,\qquad
C_0=-2B\Delta B-2B\Delta B\Delta B.
$$
证明：先微分两个 $\Delta$，得 $2B\Delta B:(\dot H_h-\dot H_0)$；再用 $\dot B=-B\dot H_0B$ 微分两个 $B$，得余项 $-2B\Delta B\Delta B:\dot H_0$。矩阵循环迹和上述乘积的对称性给出所列公式。

分别用上一节对 $(H_0,C_0)$ 和 $(H_h,C_h)$ 回传，再相加，才是实际发现系数的总梯度。新发现方向会改变初相，故不能漏掉 $C_0$。如果未知空间本来准确零初相，原时间基在零相位使初相系数梯度作用自动为零，无须另改公式。

连续准确环面的标记 $H$ 满足det=1，但近似Galerkin矩阵不必逐字满足。若仅作为发现目标选用 $\widehat H=H/\sqrt{\det H}$，其伴随是
$$D\widehat H^*[C]=\frac{C-\tfrac12\operatorname{tr}(CH)H^{-1}}{\sqrt{\det H}}.$$
新程序用显式 --normalize 才开启，默认保留实际离散 $H$。任何此类数值归一都不是对连续周期矩阵的有向包围。

## 4. 实际C493接口和验证安排

入口消费已经存在的完整发现族 factory：3f95_r262_frozen_discovery_family.py。虽然该factory在后续固定问题中把初面作为参考，当前伴随并不冻结发现方向：差分包装器对所有时刻（包括h=0）加上原时间/径/角/XYZ方向的全部六jet。因此它真正在验证同一发现系数对两个物理端的导数。

命令形态如下；所有factory原输入仍保持真实路径和SHA：

```sh
python -u 3f95_root_marked_period_shape_adjoint.py \
  --factory 3f95_r262_frozen_discovery_family.py \
  --inputs 3f95_root_c493_complete_family.py field-4.npz \
    waist-design.npz direct128.npz direct128.npz waist-design.npz \
  --radial 4 --angles 12 --degree 2 --quadrature 4 \
  --shift-rate 1 --directions 2 --fd-steps .001 .0003 \
  --save actual-period-adjoint.npz
```

输出保实际物理/控制/源码身份、两端势函数余量、两个非零端梯度范数、真实随机全系数方向SHA、两种步长的双端全重解中心差分。另给独立线性矩阵标量化的差分，避免仅因 $J$ 很小掩盖漏导数。后续实际运行结果另登记，程序源本身不证明这些数值检查已通过。

这一梯度用于真实位置候选，仍须原完整非线性度量、曲率、材料、法姿和射线验收。周期一致只是等距的一项必要条件；即使该目标降为零，也不支付完整Gram、reach或精确解收敛门。
