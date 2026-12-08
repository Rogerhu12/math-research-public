# R603 — 在固定参考域放置自由标量，消除未知径向三阶导数

**Astra-exact-e68bc6c3-20261206；2026-12-08。**

[完整联合脚点 Hessian 恒等式](2026-12-08-e68bc6c3-R603-complete-joint-foot-hessian.md)要求在整个参数段上控制速度的二阶导数。若始终把自由增量写成固定物理坐标中的 \(v_A+h\)，而对 \(h(T_\eta(t))\) 直接二次微分，纯 \(\eta^2\) 列会出现未知 \(h_{\tau\tau\tau}\)。只有已知基场的三阶界并不能处理这一项。本页使用完整自由函数空间的另一坐标，明确补上这一正则性接口。

## 1. 同一自由函数空间的根对齐坐标

令 \(T_\eta\) 为[已证的完整根对齐映射](2026-12-08-e68bc6c3-R603-root-alignment-shoulders.md)：平台宽 \(8\,10^{-5}\)，肩部宽 \(6\,10^{-5}\)，外面恒等，\(J=\partial_tT_\eta>.99\)。\(T\) 只依赖 \(\eta\)，原 \(\xi\) 控制在两个根邻域恒零。定义
\[
 v_{h,\eta}(x,\theta)=v_A(x,\theta)
                  +h(T_\eta^{-1}(x),\theta).
\]
这里 \(h\) 是整个参考径向区间上的任意 \(C^2\) 标量自由变量，并保留所需的解析角带；不是 R602 八个试验波的线性包络。对每个固定 \(\eta\)，这是与原 \(C^2\) 标量空间的双射。\(T\) 及逆连续地依赖 \(\eta\)，所以该表示在 \(C^2\) 拓扑连续。它在两外 cut 和整个原帽邻域恒等，不移动原 Cauchy 行、帽数据或规范。

在固定参考点 \(t\)，物理标量的实际 jet 为
\[
 \begin{aligned}
 v(T)&=v_A(T)+h,&
 p(T)&=v_{A,\tau}(T)+J^{-1}h_t,\\
 a(T)&=v_{A,\theta}(T)+h_\theta,&
 v_{\theta\theta}(T)&=v_{A,\theta\theta}(T)+h_{\theta\theta},\\
 v_{\tau\theta}(T)&=v_{A,\tau\theta}(T)+J^{-1}h_{t\theta},&
 v_{\tau\tau}(T)&=v_{A,\tau\tau}(T)+J^{-2}h_{tt}
                                      -J^{-3}J_t h_t .
 \end{aligned}
\]
These identities hold at the joins as well, since the quintic cutoff and its first two derivatives match there.

## 2. 真实脚点二阶导数只需未知二阶 jet

两实际速度是
\[
 \beta_\sigma=J\,{ -M+\sigma\sqrt{-KW}\over C},\quad
 W=2v-(p^2+a^2)/w^2,\quad
 M=(v_{\tau\theta}-ua)/w^2,\quad
 C=(v_{\theta\theta}+up)/w^2-1 .
\]
其标量依赖只用上表的 \(v,p,a,v_{\tau\theta},v_{\theta\theta}\)，不含径向第二 Hessian 项。因而二次微分时，自由 \(h\) 的一二阶 jet 都停在固定参考点。

例如把 \(T_1=\partial_\eta T\)、\(T_2=\partial_\eta^2T\)、\(J_i=\partial_\eta^iJ\) 记开，得到
\[
 p_\eta=v_{A,\tau\tau}(T)T_1-h_tJ_1/J^2,
\]
\[
 p_{\eta\eta}
 =v_{A,\tau\tau\tau}(T)T_1^2
  +v_{A,\tau\tau}(T)T_2
  +h_t(2J_1^2/J^3-J_2/J^2).
\]
同样，
\[
 (v_{\tau\theta})_{\eta\eta}
 =v_{A,\tau\tau\tau\theta}(T)T_1^2
  +v_{A,\tau\tau\theta}(T)T_2
  +h_{t\theta}(2J_1^2/J^3-J_2/J^2).
\]
\(v_{\theta\theta}\) 的二阶 \(\eta\) 微分只需已知 \(v_{A,\tau\tau\theta\theta}\)，\(a\) 只需已知 \(v_{A,\tau\tau\theta}\)。这些基场项由[双侧完整原场证书](2026-12-08-e68bc6c3-R603-two-sided-base-jets.md)提供；不把它们当未知修正的三阶界。

对自由方向 \(k\)，\(D_hp[k]=k_t/J\)，
\(D_\eta D_hp[k]=-k_tJ_1/J^2\)，混合项也只用 \(k\) 的已列 jet。在根平台先写 \(-k_{\rm metric}=s\,a_\eta(s)\)，再以 \(\sqrt{s}\sqrt{a_\eta}\) 微分，不引入未抵消的根奇性。肩部和中间的严格负曲率分母已分别另证。因此，原联合 Hessian PDE
\[
 D G_{ij}=-\beta_{ij}G_\theta
          -\beta_i(G_j)_\theta-\beta_j(G_i)_\theta
\]
在这个坐标中可以用未知 \(C^2\) 径向 jet 加解析角损失来消费。角 Cauchy 仍须收费；没有声称角导数零损失，或完整一致数值球已经闭合。

在 \(h=0,\eta=\eta_A\) 处，\(T=\mathrm{id}\)，且标量对 \(\eta\) 的物理导数为零。故原同点标量线性列、纯度量线性列和完整外边行都不因这个坐标选择而变化。这里出现的基场平移仅来自输出在参考坐标的读法。

## 3. 物理强 jet 不能直接等同参考强 jet

这张窄肩部坐标图的 \(J_t\) 必须显式收取。对五次 cutoff \(1-10z^3+15z^4-6z^5\)，
\[
 |\rho''|\le {6\over(6\,10^{-5})^2}.
\]
两个根中较大的移动界给
\[
 |T-t|<2.069\,|\delta\eta|,\quad
 |J-1|<64657\,|\delta\eta|,\quad
 |J_t|<345
\]
当 \(|\delta\eta|\le10^{-7}\)。于是自由标量的物理 \(v_{\tau\tau}\) 包含 \(-J_t h_t/J^3\)；不能把参考 \(.001\) 球自动称为 R600 物理 \(.001\) 球。

在根邻域，原证书给 \(|u_A|<.4\)，同参数窗的 \(|u|<.5\)，参考与移动后的 \(w\) 比小于 1.001。若参考八个物理 jet 的共同界是 \(\varepsilon\)，上表直接给移动后八 jet 共同界小于 \(400\varepsilon\)。例如参考根邻域 \(\varepsilon\le2\,10^{-6}\) 足以给此自由标量部分的物理界 \(.0008\)。别的标量方向及度量 jet 仍要分别加入 R600 的实际预算；没有替它们预先留出未证明的余量。外面 \(T=\mathrm{id}\)，无这项坐标放大。

## 4. 与原 Eulerian 弱余项连接

令 \(k=h\circ T^{-1}\) 是实际物理增量。由一维积分公式、\(J>.99\)、\(J<1.007\)，在原紧支肩部及平台
\[
 \|k-h\|_{H^1}\le 70000\,|\delta\eta|\,\|h\|_{H^2},
\]
其中 \(H^2\) 至少包括 \(h_t,h_{tt},h_{t\theta}\) 的普通材料 \(L^2\) 范数；两映射在该支外相同。证明分别写
\[
 k_t-h_t
 =J(T^{-1})^{-1}\{h_t(T^{-1})-h_t\}
   +\{J(T^{-1})^{-1}-1\}h_t
\]
和 \(k_\theta-h_\theta=h_\theta(T^{-1})-h_\theta\)。中间插值映射的 Jacobian 下界为 \(1/1.007\)，故各复合 \(L^2\) 范数放大至多 \(\sqrt{1.007}\)；代入上述位移、\(J-1\) 及 \(.99\) 即小于所列 70000。

因此，在原锚点作一次完整 Taylor 消费时，[R600](../results/R600-a-joint-scalar-and-metric-weak-taylor-bound-with-the-original-polar-rows.md)可以直接用于真实 \(k\)。相对于原线性列 \(L_Ah\) 还需加入
\[
 \|L_A(k-h)\|_{H^{-1}}
 \le70000\,\|L_A\|_{H^1\to H^{-1}}
               |\delta\eta|\,\|h\|_{H^2}.
\]
这是有角/强范数标明的二次坐标转换项；不把未知第三径向导数藏进旧弱界，也不据此声称整个反复迭代是固定 Banach 空间的无损 Newton 法。下一步仍须把真正全逆输出、逐步域及强预算接到这一实际坐标中。
