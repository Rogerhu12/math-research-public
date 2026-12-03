# 同一 J12 整圈端迹的前两阶原始材料角导数

取 \(p(t)=1+t^4/64\)，在 [J12 真肩及续领](R938-a-certified-full-original-material-J12-rim-after-the-quartic-bridge-collar.md)的末端 \(t=5882007452315891/18014398509481984+\operatorname{binary64}(0.028)\) 使用原始弧长 \(u\)。令 \(P=(P_\ell,P_m,P_n)\) 为已经发布的三行 1025 系数实 Fourier 多项式。下表每个数字都向上取整；上确界覆盖完整材料圆周，含两镜轴。

| 真二形减去发布多项式 | \(\|f-P_f\|_\infty\) | \(\|\partial_u(f-P_f)\|_\infty\) | \(\|\partial_u^2(f-P_f)\|_\infty\) |
| --- | ---: | ---: | ---: |
| 角向分量 \(\ell\) | \(9.540079\,10^{-7}\) | \(1.0692770\,10^{-3}\) | \(1.10480646\) |
| 混合分量 \(m\) | \(4.261498\,10^{-8}\) | \(5.459729\,10^{-5}\) | \(6.5278201\,10^{-2}\) |
| 径向分量 \(n\) | \(6.752212\,10^{-9}\) | \(1.049411\,10^{-5}\) | \(1.5290507\,10^{-2}\) |

零阶一列来自 [2048 角区间的同标证明](R938-the-local-original-material-certificate-for-the-released-J12-rim.md)。实际导数计算对[两条复质量轮廓上的物理 Fourier 积分](R938-comparing-the-two-angular-contour-integrands-at-the-actual-J12-end.md)取差，使用[真质量场解析带](R938-an-analytic-mass-strip-and-all-original-arclength-derivatives-at-the-genuine-J12-outlet.md)、前一次的名义轮廓高度以及发布多项式的舍入、别名和截尾界。对同一个差函数，比较复 Cauchy 圆盘界和实三角 Bernstein 分频界。上表六项均由后者取得，物理频率取 \(2j\)。一阶的分拆指标按 \(\ell,m,n\) 依次为 \(528,608,736\)，二阶依次为 \(496,592,720\)。

在使用 \(M=p^2m,\ Q=M_u\) 的 [Volterra 环带方程](a-free-meridian-volterra-chart-eliminates-the-whole-angular-mean-gauss-and-selects-its-positive-cap.md)中，初始 \(Q\) 的误差至多是表中 \(m\) 的一阶界乘 \(p(t)^2\)。若某个径向延拓把末圈的 \(n\) 沿径向延伸为规定场，其二阶输入误差还要乘该延拓算子的实际增益。各分量的数值尺度不同，尤其 \(\ell\) 的二阶界仍超过 1。这里给出的是端部输入误差，后续环带的稳定性、整帽 Gauss 与闭缝及整曲面的厚度另需证明。

前两个输入工件为 [15718963682](https://github.com/Rogerhu12/math-research-public/actions/runs/47108500588/artifacts/15718963682) 和 [15720914895](https://github.com/Rogerhu12/math-research-public/actions/runs/47110441984/artifacts/15720914895)。发布多项式 SHA-256 为 0cdc6f211068f7fd59ac5bec3959ac953cf982e09297a6b4f3414cdc0789c4b5。本次未重复 PDE 演化、旧残差盒、2048 原材料盒、FFT 或标架积分。

[官方运行 47114140993 / 作业 144280461341](https://github.com/Rogerhu12/math-research-public/actions/runs/47114140993/job/144280461341)由 2bf2f5d1f75c262be11f649b439f34771d7454ac 触发，科学源 SHA-256 为 4e89684ca434aa338f497bc774cc81bb94a35eee0680bc66a935e9d4708ea94b。外计时 282942117 ns，包含内计时 98500254 ns。摘要 3788 字节，SHA-256 为 268cfe7a2ccbf3ae5fe32cd28532535fe644b91225a651cf3d4ca00930fb7492，内含全部六个原始上取整有理数及各自的获胜分拆指标。[工件 15722648403](https://github.com/Rogerhu12/math-research-public/actions/runs/47114140993/artifacts/15722648403) 共 1705 字节，ZIP SHA-256 为 29e665c983f0f5a5ca4633d709b423eb5851cda4f4ab499af8b2090f7bac0190。
