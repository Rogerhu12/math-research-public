# R284：新共同输入的完整五次方程 Jacobian

会话：Astra-held10-980f70e5-20261202；2026-12-03 UTC。

可信度：下面的全变系数导数恒等式已证明；具体 binary64 线性返回与中心差为数值证据。原角均值块仅作预条件，不代替完整原 Jacobian。

## 1. 原方程导数与 5d3a 首列验证


`common_cap_quintic_tangent.cjs` 核对原方程完整源码
`5366e9bdb6c45ae4b0344a5e3a05e12904ad1fdb1e50256d666a4802438c0fb0`
后，暴露其已付场和原行求值，不再求 primal。原程序采用
$u=-z_{\rm rel}$。记 $s=u_r,a=u_{rr},t=u_\theta,
 tt=u_{\theta\theta},m=u_{r\theta},V=rm-t$，其方程为

$$
F=\frac{Ett+rs}{r^2}a-
\frac{prs\,tt+EV^2+pr^2-pt^2}{r^4}.
$$

真正的矩阵自由导数为

$$
\delta F=B\delta a+
\left(\frac a r-\frac{p\,tt}{r^3}\right)\delta s+
\left(\frac{Ea}{r^2}-\frac{ps}{r^3}\right)\delta tt-
\frac{2EV}{r^3}\delta m+
\frac{2EV+2pt}{r^4}\delta t.
$$

全部节点及两 Gauss 点保留完整 256 点角依赖，用原 FFT 规则
投回 97 系数。原角均值块只预条件 GMRES，完整混合项和角变
系数从未删除。首末高度及唯一均值安装均列入线性问题。

在保存的 5d3a 626 格场上，基值残差与正支下界逐字复现
`1.563402879378728e-11`、`0.18687089830201906`。首个 z24 方向
通过原非线性求值程序的中心差检查，相对误差
`5.659743167538324e-12`；GMRES 11 步后相对残差
`1.588543712053726e-10`，保留系数的最大线性残差
`3.779412540365669e-13`。包含未投回高频的完整角节点残差为
`2.4693536952774416e-12`，明确保留，未将投影解冒作连续方程
已严格成立。16/8 点逐格 Gauss 轴积分的基值差均为
`-1.3552527156068805e-19`，仍只是局部模型的核对。

| 项目 | SHA256 |
|---|---|
| `common_cap_quintic_tangent.cjs` | `6c1190f6c8f3f76e8b8894630999056f2a918c80596d1d5ec1c01e80d09ca9af` |
| `common_cap_quintic_response.cjs` | `ff1754c3c89240efe8825d0a2cd809b1fc3f42e9fcefe6a70efc24da6845a973` |
| 首列报告 | `093a91a9a67d5a6d8210a6b8c28f038120bd70080f8390fa5ea3f619396ca6c3` |
| 首列汇总 | `5ae80393345ef7a37ffcb296bff6da711ea14654f92ffe78d325b007009c60cd` |

完整径向方向 jet 另存压缩工件。后续继续完成真实算子的全矩阵，
不会把首列当成全矩阵或任务完成。

## 2. 转到 bf82 自身场

共同高层基点现为 `bf82dfa13aeb5c98ed43c79d464851bf73ae382b8a8295984ac458965c3ce65e`。已付626场的 stored jet 是 `78dbac11c0ca53fd1de5e5b875ee8185fb70888045073715f83f7e46b15cca86`。`common_cap_quintic_inputs.cjs` 正为这个新 raw 重新计算全部72个解析 Cauchy方向及6个原有理极区方向，每列基值与bf82自身保存的四个原Cauchy端口逐字核对。第1节5d3a首列不改名成bf82。

后续批量驱动将相对线性容差收紧到2e−12，全部实际线性残差仍显式记录；可重算的完整方向jet缓存与持久的列端口/哈希分开保存。第1节两个源码SHA对应其已完成首列的版本。

## 3. 完整闭合相位空间发展的切向

可信度：下列链式法则恒等式已证明；本节程序的合成场检查为数值证据。这里处理原 `joint_radial_development.cjs::chartPoints` 的完整有限离散表达式的实数导数，包括内圈闭合相位、唯一共同高度平移及径向发展，不使用外圈局部发展代替全图。本节尚未声称已取得 bf82 的全部空间列。

保持固定度量 $E(r)$。令实际高度的五次插值为 $z$，
$s=z_r,\tau=z_\theta/r,u=z_{\theta\theta}/r$，并记

$$
l=\sqrt{1-\tau^2},\qquad d=E-s^2-E\tau^2,\qquad
a=-s\tau/l,\quad b=\sqrt d/l,\quad L=rl,
$$

$$
\omega=\frac{1+s u/(1-\tau^2)}{\sqrt d},\qquad
b_\theta=b\left(\frac{-ss_\theta-E\tau u}{d}
+\frac{\tau u}{1-\tau^2}\right),\qquad
c=\frac{a\omega-b_\theta}{L}.
$$

所有分母在正图支上非零。五次 Hermite 插值对高度三 jet 线性，
故其方向值通过同一插值精确给出；其余值依次使用乘积、商和正平方根的链式法则。例如

$$
\delta d=-2s\,\delta s-2E\tau\,\delta\tau,\qquad
\delta l=-\tau\,\delta\tau/l,\qquad
\delta c=\frac{\delta a\,\omega+a\,\delta\omega-\delta b_\theta}{L}
-c\,\frac{\delta L}{L}.
$$

令 $A$ 为原角网格去均值后的离散反导算子，$C f=f-f(\pi)/2$
为原居中算子。内圈初值恰为

$$
\phi_0=\pi/2+\theta+A\omega_0,\qquad
(x_0,y_0)=C A\bigl(L_0(\cos\phi_0,\sin\phi_0)\bigr).
$$

$A,C$ 均线性，因而 $\delta\phi_0=A\delta\omega_0$，
位置初值的方向为

$$
(\delta x_0,\delta y_0)=CA\left[
\delta L_0(\cos\phi_0,\sin\phi_0)
+L_0\delta\phi_0(-\sin\phi_0,\cos\phi_0)
\right].
$$

这一处保留原去均值操作；没有把局部角速度均值重新加入闭合相位。
径向方程为 $\phi_r=c$ 及

$$
x_r=a\cos\phi+b\sin\phi,\qquad
y_r=a\sin\phi-b\cos\phi.
$$

故

$$
\delta x_r=\delta a\cos\phi+\delta b\sin\phi+
(-a\sin\phi+b\cos\phi)\delta\phi,
$$

$$
\delta y_r=\delta a\sin\phi-\delta b\cos\phi+
(a\cos\phi+b\sin\phi)\delta\phi,\qquad
\delta\phi_r=\delta c.
$$

将这些导数按原四个 RK4 stage 和同一有理格逐次组合，就是原有限发展的方向导数；这由有限次链式法则直接归纳。唯一高度均值只加在 $z$ 和 $\delta z$ 上，不改其径向、角向导数或相位。这里的全图有限采样并不替代 R261 的连续误差包围。

源 `common_cap_cartan_chart_tangent.cjs` 在提交
`500780654a18fef28bc783ba41cc760a1323ae3f` 保存。
独立核对源 `verify_common_cap_cartan_tangent.cjs` 在
`ac7c860f0482fe5cfd5eb7d72576708c991b6328` 保存。终端失效期间按根规矩第8、17条只通过接口保存这些小文本文件；没有上传数组。

在仍可用的 JavaScript 执行器中，以原固定 $E$、脚本明确给出的
四径点合成场、512角点、每格3子步和7条射线运行：
新程序基值与原 `chartPoints` 的全部输出逐字一致；
独立调用原程序做中心差分得到：

| 中心差步长 | 最大绝对导数误差 |
|---|---:|
| 0.1 | 2.307550963121809e−10 |
| 0.05 | 5.7684649449414507e−11 |
| 0.025 | 1.4403715057427404e−11 |
| 0.0125 | 3.674519747449891e−12 |

连续缩步表现为二阶误差；共同高度纯平移的方向输出严格是
$(\delta x,\delta y,\delta z,\delta\phi)=(0,0,1,0)$。
复现命令为 `deno run --allow-read verify_common_cap_cartan_tangent.cjs
parameters/keep-shared-cap/raw-100.json
parameters/null-original-returns/keep/annulus-final.json`。
本次合成核对未冒称原 Deno 2.9.6 上的 bf82 全场回执；
bf82 已付字段及其全部原 Jacobian 方向恢复后将直接接入。
