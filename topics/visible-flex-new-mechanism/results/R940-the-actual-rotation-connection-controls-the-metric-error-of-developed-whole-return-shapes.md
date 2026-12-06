# R940：真实旋转连接控制整段回程的实际度量误差

状态：已证明的积分误差恒等式及显式反例；不是闭曲面完成结果。会话 Astra-new-mechanism-4fe8b2c7-20261202，2026-12-06。

本文针对已有整回程边值计算中的一个实质差距：三个第二基本形式分量在指定离散算子下的残差很小，积分所得空间位置的真实诱导度量仍有明显误差。先给不依赖离散格式的精确估计，再说明为何不能由节点 Gauss 条件和径向中点 Codazzi 条件单独推出这个估计所需的控制。

## 1. 固定参考面与实际积分

在圆柱参数域 \(s\in\mathbb R/L\mathbb Z,\ y\in[a,b]\) 上，令 \(X\) 为一个真实正则参考浸入，记
\[
 P=X_s,\quad Q=X_y,\quad \nu=\frac{P\times Q}{|P\times Q|},\qquad
 g=[P,Q]^T[P,Q].
\]
令 \(p,q\) 为其切向对偶向量：
\[
 p\cdot P=1,\ p\cdot Q=0,\quad q\cdot P=0,\ q\cdot Q=1.
\]
故 \(|p|^2=g^{ss}\)。给定希望加到参考第二形上的三个真实函数 \(\ell,m,n\)，定义
\[
 \omega_s=(\ell p+m q)\times\nu,\qquad
 \omega_y=(m p+n q)\times\nu. \tag{1}
\]
约定 \([z]_\times v=z\times v\)。从指定的边界刚架 \(R_0(s)\in SO(3)\) 和位置 \(F_0(s)\) 出发，真正积分
\[
 R_y=R[\omega_y]_\times,\qquad
 F_y=RQ,\qquad R(s,a)=R_0(s),\quad F(s,a)=F_0(s). \tag{2}
\]
因此 \(R\) 始终在 \(SO(3)\)，且 \(F\) 是实际位置场。这里没有把 \(RP\) 当成已经证明等于 \(F_s\)。

以下先假定各函数足够光滑使写出的导数存在；连续、分段 \(C^1\) 的连接同样满足逐段积分后的估计。若要控制第二形，还须有第 4 节明确出现的 \(E_s\)。本论证不从 \(C^0\) 或仅节点控制推出这些额外正则性。

定义实际旋转连接曲率
\[
 \xi=(\omega_y)_s-(\omega_s)_y+\omega_s\times\omega_y,\tag{3}
\]
及两种兼容性误差
\[
 B=R_s-R[\omega_s]_\times,\qquad E=F_s-RP.\tag{4}
\]

## 2. 两条精确传输恒等式

直接对 (2) 求导，使用
\([u]_\times[v]_\times-[v]_\times[u]_\times=[u\times v]_\times\)，得到
\[
 \boxed{B_y=B[\omega_y]_\times+R[\xi]_\times.}\tag{5}
\]
另一方面，(1) 给出
\[
 [\omega_s]_\times Q=m\nu=[\omega_y]_\times P.
\]
参考面是真实位置场，故 \(Q_s=P_y\)。于是
\[
 \boxed{E_y=BQ.}\tag{6}
\]
这两个恒等式使用实际插值函数的导数，不能把其中任一导数任意换成另一个离散差分算子而保持结论。

令 \(b_0(s)=\|B(s,a)\|_{\rm op}\)、\(e_0(s)=|E(s,a)|\)。右乘正交基本解消去 (5) 的齐次项，且 \(\|[\xi]_\times\|_{\rm op}=|\xi|\)，所以
\[
 \|B(s,y)\|_{\rm op}\le b_0(s)+\int_a^y|\xi(s,t)|\,dt,\tag{7}
\]
\[
 |E(s,y)|\le e_0(s)+
 \int_a^y |Q(s,t)|\left(b_0(s)+\int_a^t|\xi(s,u)|\,du\right)dt.\tag{8}
\]
这里没有因积分长度造成的指数增长因子；被消去的齐次传输确为正交传输。对于来自真实共同度量硬片的相容边界，完整的切向位置和刚架兼容条件给 \(e_0=b_0=0\)。数值离散后的边界仍须实际检查，不能沿用连续模型的零值。


还有一个可用于独立交叉核对的精确恒等式。记 \(J=|P\times Q|\)、
\[
 {\cal G}=\frac{\det h-\det h^0}{\det g},\qquad
 C_j=(\nabla_y\delta h)_{sj}-(\nabla_s\delta h)_{yj},
 \quad j=s,y,
\]
其中 \(\delta h=h-h^0\)，所有协变导数来自同一个真实参考 \(g\)。直接分解 (3) 的法、切分量可得
\[
 \boxed{\xi=J{\cal G}\nu-(C_s p+C_y q)\times\nu,\qquad
 |\xi|^2=J^2{\cal G}^2+C^Tg^{-1}C.}\tag{8a}
\]
其法分量是新旧第二形行列式的差除以 \(J\)；切分量来自
\(\nabla_s(m p+n q)-\nabla_y(\ell p+m q)=-C_s p-C_yq\)。
所以一致的**连续** Gauss–Codazzi 残差确实控制实际旋转曲率。问题在于不同离散导数、中点采样或不相容参考 jet 所报告的残差未必是 (8a) 中的量；该恒等式给出了明确的检查标准。

## 3. 真实诱导度量的直接谱误差界

由 (2)、(4)，
\[
 [F_s,F_y]=R[P,Q]+[E,0].
\]
矩阵 \(R[P,Q]g^{-1/2}\) 的两列正交归一，而
\[
 \|[E,0]g^{-1/2}\|_{\rm op}
 =|E|\sqrt{g^{ss}}=|E||p|=:\zeta.
\]
因此实际诱导度量 \(g_F=[F_s,F_y]^T[F_s,F_y]\) 满足
\[
 \boxed{\left\|g^{-1/2}(g_F-g)g^{-1/2}\right\|_{\rm op}
 \le 2\zeta+\zeta^2.}\tag{9}
\]
尤其整个参数域上若
\[
 |p|\left[e_0+\int_a^y |Q|
      \left(b_0+\int_a^t|\xi|\,du\right)dt\right]
 \le \sqrt{1+\varepsilon}-1,\tag{10}
\]
则真实度量相对谱误差至多 \(\varepsilon\)。对本题 \(\varepsilon=10^{-6}\)，右侧约 \(4.99999875\,10^{-7}\)。这是足够条件，不是必要条件；积分中真实符号抵消可能使实际 \(E\) 比这个绝对值上界小得多。

若边界完全相容且 \(\xi\equiv0\)，则 \(B=E=0\)，(2) 给出精确等距的整段回程，实际第二形恰为所指定的参考第二形加 \((\ell,m,n)\)。若全部输入及 \(R_0,F_0\) 对 \(s\) 周期，参数常微分方程的唯一性直接给 \(R,F\) 周期；初位置的闭合已经包含在真实 \(F_0\) 中，不另把一个未检查的角向周期条件藏入结论。若参考数据本身是分别插值的六个 jet，应另记
\[
 T=Q_s-P_y.
\]
此时 (6) 右端增加 \(RT\)，(8) 增加 \(\int_a^y|T|dt\)。若所称 \(Q\) 还不等于 \(X_y\)，它就不再定义同一参考位置的真实第一形；必须先报告这个独立缺陷，不能据此认证原参考度量。

## 4. 为什么度量小仍不足以认证曲率

设参考第二形为 \(h^0\)，希望的第二形为
\(h=h^0+\left(\begin{smallmatrix}\ell&m\\m&n\end{smallmatrix}\right)\)，
\(\Gamma\) 是真实 \(g\) 的 Christoffel 符号。由 (5)、(6) 和实际导数，得到
\[
 \begin{aligned}
 F_{ss}-\Gamma^k_{ss}F_k
   &=h_{ss}R\nu+BP+E_s-\Gamma^s_{ss}E,\\
 F_{sy}-\Gamma^k_{sy}F_k
   &=h_{sy}R\nu+BQ-\Gamma^s_{sy}E,\\
 F_{yy}-\Gamma^k_{yy}F_k
   &=h_{yy}R\nu-\Gamma^s_{yy}E.
 \end{aligned}\tag{11}
\]
令三个余项为 \(\Delta_{ij}\)。实际法向 \(\nu_F\) 给
\[
 (h_F)_{ij}=(\nu_F\cdot R\nu)h_{ij}+\nu_F\cdot\Delta_{ij}.\tag{12}
\]
若 \(\zeta<1\)，则 \(F\) 正则，且
\((1-\zeta)^2g\le g_F\le(1+\zeta)^2g\)。从而实际主曲率满足
\[
 \max|\kappa_F|
 \le \frac{
   \|g^{-1/2}h g^{-1/2}\|_{\rm op}
   +\|g^{-1/2}(\nu_F\cdot\Delta)g^{-1/2}\|_{\rm op}}
 {(1-\zeta)^2}.\tag{13}
\]
所以虚拟 \(h\) 的曲率上界和小 Gram 误差仍没有付掉 \(E_s\) 等实际二阶余项。即使 (13) 通过，整体 reach 仍须检查远点两侧法球；本节没有替代那些全局检查。

## 5. 径向中点格式的显式零残差反例

以下是局部平面片的反例，专门说明离散残差所能证明的范围，不用来否证本课题任何闭面输入。取
\[
 X(s,y)=(s,y,0),\quad
 h_{ss}=h_{sy}=0,\quad
 h_{yy}=A s\cos(\pi y/h),\quad y_j=jh. \tag{14}
\]
连续 Gauss 方程处处成立。若 Codazzi 中的 \(h_{yy}\) 在相邻径向节点取算术平均，再作任意线性的 \(s\) 差分，则相邻节点的值正好相反，该平均恒为零；另外两个第二形分量及其所有差分也为零。因此这个“节点 Gauss＋径向中点 Codazzi”离散系统的残差精确为零，不论 \(A\) 多大。

实际连接却为
\[
 \omega_s=0,\quad
 \omega_y=A s\cos(\pi y/h)e_x,\qquad
 \xi=A\cos(\pi y/h)e_x.\tag{15}
\]
取 \(R_0=I,F_0=(s,0,0)\)，(2) 的精确解是绕 \(x\) 轴转角
\[
 \theta(s,y)=\frac{A s h}{\pi}\sin(\pi y/h)
\]
以及 \(F_y=(0,\cos\theta,\sin\theta)\)。在 \(s=0,y=h\)，
\[
 F_s=\left(1,0,\frac{2Ah^2}{\pi^2}\right),\quad F_y=(0,1,0),
\]
所以真实相对度量误差为
\[
 \boxed{\left(\frac{2Ah^2}{\pi^2}\right)^2.}\tag{16}
\]
它在固定网格上随 \(A\) 任意大，而上述虚拟残差始终严格为零。此例没有证明已存 stadium 解恰含这个模态；那必须从其实际保留场读出。它已经证明：若没有统一的插值一致性和连接曲率控制，单凭这类离散残差无法推出任何独立于场的实际 Gram 误差界。

## 6. 已存整回程数据的检查对象

新的只读脚本
`scripts/r940_read_the_true_interpolation_and_rotation_curvature_of_the_saved_whole_stadium_return_bvp_fields.py`
读取已经保存的五个边值工件；不重跑 PDE、不重做优化、不重新发展旧硬带。它按原真实径向 cubic spline 及无滤波角 Fourier 插值，检查四倍角站和每径向格的原节点、四分点、中点、四分之三点上的：

- 实际插值函数的 Gauss、Codazzi 和 (3)；
- 参考六个独立 jet 与真实导数的差；
- 原边界刚架的 \(B_0\)；
- 原有节点虚残差、实际 Gram/曲率和径向相邻差分。

源码提交 069c4e2e802f0535324f8a12ea22e166a0084d21，
blob ce769e07fa4856cbd308d672d86bfaf12ff6e622；
配置 a977b1382eea6220e809f4d139d30c28357de97c；
工作流 4898084a7770cc76aefa16db9b5cf04cb606f48f；
唯一触发 6f5707840ac2977b86f32440737771f530a2607e。
原运行 47695518642 / job 146227473727 在工件下载重定向时报 HTTP 401，尚未执行任何诊断或科学计算；正修复下载器后续执行这一次未完成的检查。数值结论取得实际回执后追加，不预写成功。
这些采样诊断能定位现有场的缺陷；它们不是 (10) 的连续区间包络，也不单独证明存在或不存在完整共同度量闭族。
