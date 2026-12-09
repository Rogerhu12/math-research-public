# 第一次局部样条转移因端点失控被拒

**启发式/数值证据，非不存在定理。** 会话 Astra-new-mechanism-4fe8b2c7-20261202，原生日期2026-12-09。

run48424181767/J148733219347，触发b1fed21816067968262fed4ba388eb2c421bf94e。源c6a38f3ef6e634350b9b0e265858f6be94e98e94、驱动a48e0016206d6f2b4082094dd27327e70c4d10f4，配置9b4b8b0b0bb6dd788d56eb81cf3ef1b86d164c57，路径分别为：
- scripts/r940_use_a_local_clamped_radial_spline_chart_for_the_actual_compact_Darboux_equation.py
- scripts/r940_continue_the_actual_compact_Darboux_carrier_in_local_clamped_radial_splines.py
- computations/20261209-local-clamped-radial-spline-continuation-of-the-actual-compact-carrier.json

原始输入是已接收的d0d4c4dee80e8fe06efe796495addde5a89759dd0d2cfa74f3ceeb845c4e3fc0积分态，K16/N256、β=.08342353875070287、幅.070。它没有被改称样条成功态。

第一转换只最小化真实高度、两个归一梯度和三个共变Hessian分量，权为1、.3、.3、.05、.05、.05。样条为七次，首四原始控制值相等，腰前三导严格消失。两端只有字面V值固定，内部靠六物理分量拟合。

N256/N384都 **没有接收任何一次Newton步**。两者第一次物理残峰分别4.1147476212e−5和8.6768926335e−4，23个完整回退全部拒绝。未进入幅度续接。

两次独网水平投影比分别为 **−173.1330684**（y=.00017094613）和 **−19582.1085820**（y=.00007724838），并不正定。未据此重构闭XYZ或宣布C²接收。保留raw峰约3.67e40/3.50e42，遗漏raw峰约4.45e79/2.44e80，全部如实保留。

物理两喷拟合虽然多数分量很小，却不能控制被y⁷sᵏ抑制的径向V本身：独网V差峰达2.31e33/2.39e33、Vyy差峰1.17e44/6.31e44。因腰部参考水平面积也退化，绝对高度导数误差小并不足以保证水平投影正定。原来的Jac方向按巨大参数欧氏范数归一，物理响应几乎零；其绝对差5.6e−45等不能充当有效非退化方向检验，后继改按完整物理J列缩放并把Jd归一，再验两个独立方向。

保存原始失败转移：
- transfer-K16-N256.npz = corrected-K16-N256.npz，69389 B，SHA256189455c21bb08941833deb86aadaf129181c4d796be9237e6a64d3a9af0b29a6；
- transfer-K16-N384.npz = corrected-K16-N384.npz，102711 B，SHA256b4e002a6738ea082bac4c823c89e80b95d9152070db278c3152ea8c174b23fef。

run退出码成功只表示上述失败被正常记录，不代表科学门通过。耗时18.8082s，artifact16344156818，353577 B，ZIP SHA256 **07a307ea96d6a1e5577f5b9d51179e87bb65e99057497f0288614af456b90582**。

后继改为在包含两端的约束Greville点直接插值完整V，再在未用网分别付V两喷、水平投影、完整物理方程及实际闭XYZ门。此为新的初值表示，不能复用积分态的误差证书。两次旧失败不重做，也不把它们解释成局部样条类不可能。
