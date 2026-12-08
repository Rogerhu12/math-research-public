# R603 — 真实非线性两声学特征脚的一阶 jet 恒等式与二次余项

**Astra-exact-e68bc6c3-20261206；2026-12-08。固定 R596 度量。**

本项处理原声学特征脚及其共轭方程。R595 的状态依赖 Gauss 输出流不包含这一行。
这里既不把旋转数当作开球上的光滑函数，也不删除真实转折圈上的端点项。
度量变化及其两个移动转折点是另一个输入；本项先完整给出固定度量的 scalar 行。

## 1. 原场、两真实脚和无奇性端点

在 R596 的同一点使用 R592 的真实特征坐标和完整负曲率带
I=[τ_S,τ_N]。令
\[
 S=(v_{\tau\tau}-up)/w^2-1,\quad
 M=(v_{\tau\theta}-ua)/w^2,\quad
 C=(v_{\theta\theta}+up)/w^2-1,\quad
 p=v_\tau,\ a=v_\theta,
\]
\[
 W=2v-(p^2+a^2)/w^2,\quad
 F=SC-M^2-KW,\quad t=\sqrt{-KW},\quad
 c_\sigma=(-M+\sigma t)/C,\quad \sigma=\pm1.
\]
全带 W>0、C<0；两端 K=0。保留原未投影 F，当前没有假定 F=0。

对固定一支，D=∂τ+c∂θ，Q=−wC/√W。
原场的准确输运恒等式是
\[
 D\log(QJ)=H,\qquad
 H=uS/C+pF/(WC),\qquad D\log J=c_\theta.             \tag{1}
\]
这是 [R592](R592-analytic-characteristic-coordinates-at-the-forty-seven-mode-rotation-root.md)
完整两脚所用的同一恒等式。[R596 包含性](../notes/2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md)
把它的输入放到当前全 Cauchy 点。

令 G(τ,θ) 是任意实际基流的终端读数，因此 DG=0。
完整北脚取 G(τ_N,θ)=H_N(3θ)；控制任意中间脚位移时，则在其终点取 G=θ。
定义
\[
 V=G_\theta/(w^2C).
\]
从 (1) 及 wτ/w=u 得
\[
 DV+uV=-V\{H+\tfrac12D\log W\}.                    \tag{2}
\]
式 (2) 消去了两个基场三阶项；完整 F 留在 H 内。
这里 G、V、下述系数都在真实的基流上定义，不是 frozen 光学模型的代用品。

令 h 为真实 C² scalar 增量，角向具有足够正则性以定义特征流；
R602 的有限 Fourier C² 方向满足这一条件。要求整个 v+h 保持 W_h>0、C_h<0。
度量和两个转折点暂时固定，故
\[
 W(v+h)=W+\ell-q,\quad
 \ell=2h-2(ph_\tau+ah_\theta)/w^2,\quad
 q=(h_\tau^2+h_\theta^2)/w^2.
\]
令
\[
 c_h=c_\sigma(v+h),\quad d=c_h-c,\quad
 r_t=\sqrt{-K\,W(v+h)}-t-\frac{t\ell}{2W}.          \tag{3}
\]
所有含 t 的项在转折圈连续趋零，不出现 1/√(−K)。
下文可以先在 I 内部推导，再取这两个实际端点的极限。

## 2. 沿真实新轨迹的准确恒等式

设 y′=c_h(τ,y)，从同一个南端角度出发。两个 Hessian 增量满足
\[
 \delta M+c_h\delta C
 =[D_h h_\theta-u h_\theta+c_hu h_\tau]/w^2,\quad
 D_h=\partial_\tau+c_h\partial_\theta.
\]
而
\[
 C d=-\delta M-c_h\delta C+\sigma(t_h-t).
\]
将这两式代入 Gθ d 并沿真实 y 分部积分，利用 (2)，得到
\[
\begin{split}
 G(\tau_N,y_N)-G(\tau_S,y_S)
 ={}&-[Vh_\theta]_{\tau_S}^{\tau_N}\\
 &+\int_I (B_0h+B_\tau h_\tau+B_\theta h_\theta)(\tau,y_\tau)\,d\tau\\
 &+\int_I\left\{
       \frac{\sigma G_\theta r_t}{C}
       +d(V_\theta h_\theta-uVh_\tau)
           \right\}(\tau,y_\tau)\,d\tau,             \tag{4}
\end{split}
\]
其中
\[
 B_0=\sigma w^2Vt/W,\quad
 B_\tau=V(-cu-\sigma tp/W),\quad
 B_\theta=V(-uS/C-\sigma tcp/W).                    \tag{5}
\]
左端在 h=0 时为零，因为 DG=0。
式 (4) 的端点是两真实转折圈，不是 R602 中三 jet 归零的外部极帽切口；
因此不得把第一行删去。

核对 (5) 可直接使用
\[
 W_\tau/2=-pS-aM,\quad W_\theta/2=-pM-aC,\quad
 M+cC=\sigma t,\quad S+cM=(F-t^2+\sigma tM)/C.
\]
将它们代入 (2)，F 项精确抵消到 (5) 中。
余项的符号确为 d(Vθhθ−uVhτ)；其中沿新轨迹分部时的
Vd hθθ 与原增量中的对应项已经抵消。

令 y0 为基轨迹。把 (4) 前两行的 h 在 y0 上求值即得真正的一阶导数 L_Gh。
末行是二次量；前两行从 y0 到 y 的差也为二次量。
这个论证不需要 h 的径向三阶导数。它也没有给 C² 试波一个未经证明的强逆像身份。

## 3. 全函数二次余项的明确界

以下函数范数在每个真实时间片上对整个角圆取上界。
写 H0=|h|、P=|hτ|、A=|hθ|、PA=|hτθ|、AA=|hθθ|，
并保留这些独立分量。设 Y 控制新旧任意部分脚的物理 θ 位移。
由角变量的一次中值定理，(4) 减去 L_Gh 后的前两行不超过
\[
 Y\left[
 \sum_{e=S,N}(|V_\theta|A+|V|AA)_e
 +\int_I\{
 |(B_0)_\theta|H0+|B_0|A+
 |(B_\tau)_\theta|P+|B_\tau|PA+
 |(B_\theta)_\theta|A+|B_\theta|AA
 \}\right].                                       \tag{6}
\]
其余部分不超过
\[
 \int_I\{|G_\theta|\,|r_t/C|
       +|d|(|V_\theta|A+|uV|P)\}.                 \tag{7}
\]
式 (6)–(7) 对完整特征脚函数成立，故同时控制非零 Fourier 行和均值行，
没有仅取一个标量后丢掉共轭方程。

Y 本身也用同一个恒等式求得。对任意终点取 G=θ，
用 (4) 的端点绝对值、前两行积分及 (7) 控制即可。
这个方法使用实际基流的输运因子，不把一个粗略的
sup|cθ| 乘全时间再指数化。

在 R600 的固定强管 e=1/1000 内，有 |δC|,|δM|≤e。
原 R596 负带 |p|/w<1.514、|a|/w<.515，W>.647640182。
因而 |δW|/W<.01。设 μ=.01，B=|C|，z=√(−Kw²)，
并令
\[
 T=2H0+(2(1.514)+e)P/w+(2(.515)+e)A/w .
\]
利用 |∇h|²≤e(|hτ|/w+|hθ|/w)，T 包围 |δW|。
两个直接的正界是
\[
 |d|\le
 \frac{|\delta M|/B+|c|\,|\delta C|/B
       +(z/Q)T/[W(1+\sqrt{1-\mu})]}{1-e/B},        \tag{8}
\]
\[
 |r_t/C|\le\frac zQ
 \left\{\frac{P^2+A^2}{2w^2W}
       +\frac{T^2}{8W^2(1-\mu)^{3/2}}\right\}.     \tag{9}
\]
式 (9) 包含 W 的原负二次梯度项，没有把 W 误当 affine。

## 4. 原完整 R592 正系数可直接消费

令 K_G=|Gθ/Q|。由 (5) 及 t=z√W/w，
\[
 |V|\le K_G/(w\sqrt W),\qquad
 (|B_0|,|B_\tau|,|B_\theta|)
 \le K_G(b_z,b_p,b_a),                            \tag{10}
\]
其中 bz,bp,ba 正是 R592 保存的全部 2952 闭片三列：
\[
 b_z=z/W,\quad
 b_p=|u|\,|c|/(w\sqrt W)+z|p|/(w^2W),\quad
 b_a=|u|\,|S/C|/(w\sqrt W)+z|cp|/(w^2W).
\]
所以新的消费者不重做任何基场、射流或完整特征流观察。

对任意向北的部分脚，
\(K_G\le e^{.006102}\max_i|1/Q_i|\)（终端 G=θ）。
对真正北共轭读数则使用
\[
 K_G\le3(1.042496)(1.138)e^{.006102}/.739814705 .
\]
北坐标在 X=3θ 中的导数换算完整保留。
每个初始时间片的合法物理 X 条宽采用
\[
 R_{y,i}=.999999\min\{.0029,\ .02999/(2.356\,Q_i e^{.006102})\},
\]
\[
 R_{p,i}=\min\{R_{y,i},\
 .999999(.00401975)/(1.138\,Q_i e^{.006102}/.739814705)\}.
\]
前者覆盖基流的整个部分轨迹，后者还覆盖真实 H_N。
角 θ 的一次 Cauchy 导数费用为 3/R。
它只作用于已证解析的基系数 V 和 B，不作用于未知 h 的径向导数。

对 h=Σa_i q~_i，使用 R602 保存的逐单元真实六 jet，
按原物理时间片逐一取闭覆盖。记 J_i 为该新方向的全八强 jet 上界，
要求 ΣJ_i|a_i|≤e。
(7) 对任意部分脚给出一个非负对称矩阵 Q_y，
(4) 的一阶绝对值给出向量 l_y。
由于
\[
 |a|^TQ_y|a|
 \le e\sum_j|a_j|\max_i(Q_{y,ij}/J_i),
\]
得到 Y≤d_y·|a|。对完整北读数，令 Q_p 是 (7) 的矩阵，
l_p 是 (6) 方括号中的向量，则真正完整脚余满足
\[
 \|\Psi_\sigma(h)-D\Psi_\sigma(0)h\|_\infty
 \le |a|^T\{Q_p+\operatorname{sym}(l_p d_y^T)\}|a|. \tag{11}
\]
两脚的有号差再取任意归一均值并除 2π，费用至多是 (11) 的 1/π。
整个非零角部分仍由每脚 (11) 保留。

## 5. 两未知共轭的交叉项与适用边界

完整未知包括北、南两个共轭修正 ξ_N(X),ξ_S(X)。
实际方程是
\[
 (H_N+\xi_N)(3f_{\sigma,h}(\theta))
 -(H_S+\xi_S)(3\theta)\mp\pi\alpha=0 .
\]
除 (11) 外的二次余是
\(\xi_N(3f_{\sigma,h})-\xi_N(3f_{\sigma,0})\)，因此每脚另收
\[
 3\|\xi_N'\|_\infty\,d_y\cdot|a|.                 \tag{12}
\]
南端修正是 affine。常数规约和零均值 cohomological 方程仍由完整线性系统处理；
这里始终保持同一个规定 α，没有用 Diophantine 条件的不存在的开性。

[新消费者](../notes/r508_physical_material_integral/r603_c2_true_foot_remainder.py)
提交8b2ebed1；它只读取原R592 artifact16116823595与新R602 artifact16137798203、
原波节点，以及已有 Ball 算术。公式 (8)–(11) 逐闭片作有向运算，
生成完整8×8二次价格和 (12) 的向量。实际run47997614857/job147246480348已经成功，
[完整收据](../notes/2026-12-08-e68bc6c3-R603-c2-true-feet-receipt.json)5238f925保存所有矩阵、输入hash和读规号。
artifact16138933558，40674B，ZIP SHA256 d6a489c6fcbc461e2bf470bb1aaaf2949ead82d41440fe60c44a0ca2f9fc6653。
该执行仅消费既有场包络，不重新产生旧场。

固定 metric 的完整行在这里没有遗漏。联合 metric 路径的 root alignment、
其纯二次项和 scalar–metric 混合项尚须另付；本项不把这些义务隐含在 scalar 价格中。
完整有限/无限逆、真实 Newton 强响应和全部非线性零仍继续。


## 6. 实际连续价格及其用途

R602 原编号 #1、#3 两方向的全八强 jet 分别小于 76403.802、67895.804。
未归一的真实部分脚位移价格分别为 1215.027、1196.671。
固定北读数的每脚余矩阵在这两个方向上，小于
\[
 \begin{pmatrix}
 2.6677130\,10^{11}&2.6099768\,10^{11}\\
 2.6099768\,10^{11}&2.5552565\,10^{11}
 \end{pmatrix}.
\]
双脚有号均值的无抵消上界则为
\[
 \begin{pmatrix}
 8.4915942\,10^{10}&8.3078140\,10^{10}\\
 8.3078140\,10^{10}&8.1336340\,10^{10}
 \end{pmatrix}\quad\text{cycles}.
\]
所有项乘的是原方向系数 |a_i a_j|。矩阵读作对称二次型，交叉项按两次出现计；不得把它用在 H¹ 归一系数而漏掉两侧归一因子。

共同物理 X 条宽下界分别是 .002421418867876645（部分脚）、
.0004971054032365209（北共轭读数）。完整负带实际时间
[1.5595021167151488,1.559502116732935]。
这里的中间脚使用同一真实特征坐标的每个终端，没有漏掉流的中途偏移。

这些是可用但保守的完整函数价格。尤其最后的均值只是对两单脚分别取绝对值后相加，尚未消费两脚的有号抵消。若实际源响应不能落在这组价格允许的半径内，就应改善源或使用真正的双脚结构；数值成功不等于 Newton 闭合。

联合度量的移动根输入已由
[两侧根对齐度量 jet](../notes/2026-12-08-e68bc6c3-R603-moving-root-metric-jets.md)5c75c807给出：
|δη|≤10⁻⁷ 的南/北根位移分别 <3.375067·10⁻⁸、2.067951·10⁻⁷，
根对齐后的 √(−K) 有一致二阶 η 价格。基场在对齐肩部的微分和 scalar–metric 交叉项仍单列接入。
