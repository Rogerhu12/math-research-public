# 新窗热启动全场原方程的八点检查

取 R112 的 $\lambda_{\rm warm}=.3754538333421505$ 和原已接受 $.256$ 的全部 $1717\times145$ 径向源场、$p_0$ 与 47 个尺度。原六坡、真实端口、$q=.012$、$\delta=.06810713680087467$ 和 M48/1536 角保持原值。将 R112 返回的 47 个未缩放控制除以原尺度送给原模型。两个独立 Python 进程各自调用同一个原模型构造器，分别装入旧窗和新窗，在同一组归一化径向节点检查原 `model.fun`，并实际求全部 193 行 `model.bc`。样本比较基准为原已接受返回所存 Hermite 三次多项式的核点导数。两次均退出 0。

| 量 | 原窗及原参数 | 新窗及新参数 |
|---|---:|---:|
| 8 节点所有 145 行 RHS 与原多项式导数最大差 | $1.85\,10^{-14}$ | $5.425841\,10^{-6}$ |
| 最大加权边界残差，完整 193 行 | $2.384325\,10^{-10}$ | $5.161573\,10^{-9}$ |
| 8 节点 RHS 最大绝对值 | 13.6123396724 | 13.6123396727 |

逐节点差、径向点和输入散列见下面的 JSON。新窗最大差出现在归一坐标 $.120625$，近端点 $.35787157,.5375,.84875,1$ 的样本值与原窗同点相同至所报精度。此诊断没有全网格 RMS、域外包围或新窗求解接受。

~~~bash
python topics/visible-flex-held-10pct/scripts/geometry_f9f458c8_tall_window_rhs_probe.py old
python topics/visible-flex-held-10pct/scripts/geometry_f9f458c8_tall_window_rhs_probe.py new
~~~

[原模型探针源](../scripts/geometry_f9f458c8_tall_window_rhs_probe.py)；[两个独立进程的标量输出](2026-11-29-f9f458c8-math-tall-window-rhs-probe.json)；[原始接受清单](2026-11-29-design-lambda256-M48-strict-accepted.json)。
