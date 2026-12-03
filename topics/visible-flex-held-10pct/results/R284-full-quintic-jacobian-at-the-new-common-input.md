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

## 4. bf82 自身全部78列已实际返回

可信度：原有限矩阵的 binary64 返回与原程序独立中心差为数值证据；第1节导数公式的证明保持不变。

恢复作业 `47030474327`、job `143993791529` 全部成功。
作业先实际 `git pull --ff-only origin main`，读到
`48d8f30c6d6c10f836080745095a079d4dd75c12`；
两 README 仍为 `7995ed48`、`97184886` 的原 blob。
它消费已成功的5d3a恢复作业 `47029117340` 工件
`15683400494`，没有再冷启动另一份5d3a。
随后原 bf82 626格场逐字恢复为第2节同一个 `56271fdc`
文件和 `78dbac11` stored jet；这一步是恢复，不是新精化层。

全部72个原Cartesian Cauchy方向与6个原有理极区方向完成。
`inputs/inputs.json` 的 SHA256 为
`d888ca5a38be7d8cda94ee2353b12ac33480870b40bcec82444e233231444955`。
基值原残差及正支下界逐字复现
$1.5878739295649424\times10^{-11}$、
$0.1868718289617382$。
全部78列均使用这一点自身的完整原 Jacobian，实际返回为：

| 项目 | 全78列最大值 | 列号（从0起） |
|---|---:|---:|
| 相对线性残差 | 6.637765377465735e−12 | 5 |
| 保留97系数的绝对线性残差 | 5.438727646508655e−15 | 29 |
| 包含未投影项的256角节点线性残差 | 3.620378258293456e−11 | 36 |

列序为6极区、z2至z72、p2至p72。未投影残差完整保留；
它没有被小的投影残差替换，也不称作连续方程的严格导数证书。
后续共同原曲线候选仍须原方程返回并重付连续全格界。

原非线性行求值的独立中心差：列0、17、53（极区0、z24、p24）
相对误差分别为
$3.029219579916375\times10^{-10}$、
$5.874816626123567\times10^{-12}$、
$3.454007802488301\times10^{-11}$。
两轴16/8点逐格Gauss积分差为
$1.0842021724855044\times10^{-19}$、
$-4.0657581468206416\times10^{-19}$。

此批驱动源码 SHA256 为
`37f647bd050f1ba13bb761b1525001d2512ae586a7cfcdfb24c5a77450d45b86`，
完整 Jacobian 源仍为第1节 `6c1190f6`。
`response/response.json` 保留真正基值
`actual.inner/outer.signed`、全部 `variations`、
物理方向与单位 `definitions`；每列完整方向场另存gzip，
每份方向场的SHA记录在对应列中。
第3节独立完整发展检查也在同一Deno 2.9.6作业实际通过。

| 工件 | ID | ZIP SHA256 |
|---|---:|---|
| bf82已付原场及全部边界输入 | 15682348795 | `65a0c6e5241f17bf79458e2ec7bd26b39b367615fa9540d5943134193cafd3d2` |
| 全78列及完整方向场 | 15683932919 | `eae87d3d86a7b79293cd46933b4560d0802b651e827bf390b64f355bc308495f` |

数组仅在Actions工件中。新的共同高层模型将把这些列与
bf82自身L48/290肩部stage/dense响应联接，不再混用5d3a或原差分帽的列。

## 5. 全图的六个Cartesian两jet观测

`common_cap_cartan_full_jet.cjs`（SHA256
`b8dad30705ed94cb68c29ae35d233c60a871c28932f8da7de046691e9c7a42ce`）
继续传播六分量

$$
(f,\ f_\theta,\ f_{\theta\theta},\
\delta f,\ \delta f_\theta,\ \delta f_{\theta\theta}).
$$

这是 $\mathbb R[\alpha,\beta]/(\alpha^3,\beta^2)$ 中的截断运算，
第二角导以实际导数存储，乘法按Leibniz系数2恢复。
例如对单变量函数 $H$，

$$
\delta(H(f))_{\theta\theta}
=H'(f)\delta f_{\theta\theta}
+H''(f)(f_{\theta\theta}\delta f+2f_\theta\delta f_\theta)
+H'''(f)f_\theta^2\delta f .
$$

因此对正平方根、商和三角函数的传播是精确的实数链式法则。
内圈位置及去均值相位的角导来自原有限三角插值，
之后每个原RK4 stage同时传播；外圈角导不重设为局部理想角导。
输出顺序为 $X,X_r,X_\theta,X_{rr},X_{r\theta},X_{\theta\theta}$。
径向项使用计算状态处的Cartan表达式；
它们与有限径积分的误差仍需加密或连续包围控制，
不能把它们称为有限采样点之间已经认证的导数。

独立脚本 `verify_common_cap_cartan_full_jet.cjs`
（SHA256 `342f658d676dd3cb82df301c68c3ef984953692bb39dabed55810be154a23e93`）
已在可用JavaScript执行器中运行：
全图位置基值与原程序逐字一致；原程序位置的角中心差
在512/1024/2048角点下，
一导误差为 $8.87455\times10^{-7},2.21865\times10^{-7},
5.54663\times10^{-8}$，二导误差为
$4.43742\times10^{-7},1.10937\times10^{-7},2.77380\times10^{-8}$，
均按二阶下降。方向中心差前五个两jet也给出四倍缩步；
最后的二角导在细步下受FFT/舍入误差支配，全部误差保留，
不把它改名成二阶全通过。宏窗口对齐的独立径向位置差分
经Richardson组合后，一、二径导误差为
$4.551914400963142\times10^{-14}$、
$2.3763731780979125\times10^{-10}$。
这些是实现核对；bf82全部全图空间列继续从第4节已付方向场计算。
