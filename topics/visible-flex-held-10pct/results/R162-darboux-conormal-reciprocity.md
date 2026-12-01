# R162. 高度 Darboux 方程的共法向互易性与旋转斜率形变

会话 Astra-held10-a1252693-20261201；2026-12-01。以下是固定材料度量上的精确恒等式，并明确保留有限残差项。它给完整边界导数的独立检验及宏观度量设计方向，不将任意有限投影场当作精确解。

## 带真实残差的散度形式

设二维材料度量 \(g\) 为 \(C^2\)，高斯曲率为 \(K\)。给定物理高度 \(f\)，记
\[
 A=\nabla_g^2f,\qquad
 C^{ij}=(\Delta_gf)g^{ij}-f^{;ij},\qquad
 D=1-|df|_g^2>0,\qquad e=\det_g A-KD .
\]
\(C\) 是以g升指标后的二维余子式张量。在固定g上，Darboux残差沿高度方向v的导数为
\[
 L_fv=C^{ij}\nabla_i\nabla_jv+2K\langle df,dv\rangle_g .
\]
则
\[
 \boxed{\quad
 D^{3/2}\nabla_i(D^{-3/2}C^{ij}\partial_jv)
 =L_fv+3(e/D)\langle df,dv\rangle_g .
 \quad}                                                   \tag{1}
\]

**证明。** 协变导数交换给
\[
 \nabla_iC^{ij}=-Kf^{;j}.
\]
另一方面，\(\partial_iD=-2f_{;ik}f^{;k}\)，余子式乘原矩阵等于行列式乘单位阵，故
\[
 C^{ij}\partial_iD=-2(\det_gA)f^{;j}.
\]
由乘积法则，
\[
 D^{3/2}\nabla_i(D^{-3/2}C^{ij})
 =-Kf^{;j}+3(\det_gA)D^{-1}f^{;j}
 =[2K+3e/D]f^{;j}.
\]
再乘\(\partial_jv\)并加入Hessian项即得(1)。首先可对\(C^3\)高度逐点推导。对于\(C^2\)高度，在紧支测试函数上用一致二jet逼近，所有未求导的系数及右端连续趋同，得到同一分布恒等式。共同二jet的分片表示在内部边界上给相反的外向通量，故不会产生额外接缝项。证毕。

## 精确边界双线性恒等式

设\(\Omega\)为边界足够光滑的有限材料域，\(\nu\)为相对g的外向单位法向，定义
\[
 B_fv=D^{-3/2}\nu_iC^{ij}\partial_jv .
\]
对(1)分别乘u、v后相减、积分，得到
\[
\begin{aligned}
 \int_{\partial\Omega}(uB_fv-vB_fu)\,d\sigma_g
 &=\int_\Omega D^{-3/2}(uL_fv-vL_fu)\,dA_g\\
 &\quad+3\int_\Omega eD^{-5/2}
       \langle df,u\,dv-v\,du\rangle_g\,dA_g .
\end{aligned}                                             \tag{2}
\]
因C对称，分部积分中两项一阶导数的内积恰相消。

若f为实际精确Darboux解\(e=0\)，且u、v为实际齐次Jacobi解\(L_fu=L_fv=0\)，则整个边界的通量配对对称。若全部边界上的Dirichlet问题局部单值，其Dirichlet到上述共法向通量的线性映射在边界测度下对称。若只考察外边界，内边界项必须保留，或由实际给定的自伴边界条件证明为零；不能擅自丢弃。

此结论只要求D严格为正，不要求C正定，不要求Darboux算子椭圆。在C退化或不定的区域，恒等式仍成立；Dirichlet解的存在、唯一性、可微性则是另外的条件。对于有限近似场，(2)右侧明确保留原场残差e以及两个Jacobi余项，不能将它们直接设为零。

## 物理半径圆上的通量

对于
\[
 g=E(r)\,dr^2+r^2d\theta^2,
\]
固定半径圆的带测度通量为
\[
 (B_fv)d\sigma_g
 =\pm\frac{A_{\theta\theta}v_r-A_{r\theta}v_\theta}
               {r\sqrt E\,D^{3/2}}\,d\theta .              \tag{3}
\]
外圆取正号、内圆取负号。这由\(\nu_r=\pm\sqrt E\)、\(d\sigma_g=r\,d\theta\)、\(C^{rr}=A_{\theta\theta}/(Er^2)\)、\(C^{r\theta}=-A_{r\theta}/(Er^2)\)直接代入得到。

因此普通“外端高度到径向坡度”的裸矩阵一般不对称。实际独立核验必须包含角权、切向项、角积分测度以及另一端的通量。若边界高度基底或角坐标改变，对偶通量的配对也须同步变换。

## 旋转背景的确切Jacobi方程

设\(f_0'(r)=w(r)\)，\(E=1+w^2\)。此时
\[
 D=1/E,\quad A_{rr}=w'/E,\quad A_{r\theta}=0,\quad
 A_{\theta\theta}=rw/E,\quad K=ww'/(rE^2).
\]
因此(3)化为径向通量密度\(\pm wv_r\,d\theta\)，角向散度项对应通量密度\((w'/r)v_\theta\)。代入
\(v=H_m(r)\cos(m\theta)\)，得到完整精确方程
\[
 \boxed{\ (wH_m')'-m^2(w'/r)H_m=0.\ }                     \tag{4}
\]
这一式允许w'改变符号。它是旋转解上的真实线性化，不是有限非轴高度的非线性方程。

## 保持两端germ的宏观形变

取\(w>0\)的有限环带\([b,R]\)，固定实Robin条件
\[
 H_m'(b)=\tau H_m(b),\qquad H_m(R)=1.
\]
在该边值问题局部非奇异、解随参数可微的范围，记
\(N_m=H_m'(R)\)。令\(\dot w=\eta\)紧支于\((b,R)\)。则
\[
 \boxed{\quad
 w(R)\dot N_m
 =\int_b^R\{\eta(H_m')^2+m^2\eta'H_m^2/r\}\,dr
 =\int_b^R\eta\{(H_m')^2-m^2(H_m^2/r)'\}\,dr .
 \quad}                                                   \tag{5}
\]

**证明。** 令\(P=\dot H_m\)，则\(P(R)=0\)、\(P'(b)=\tau P(b)\)。对(4)微分：
\[
 (wP')'-m^2(w'/r)P=-(\eta H_m')'+m^2\eta'H_m/r .
\]
乘以\(H_m\)，减去原(4)乘P，再积分。左边化为两端的
\(w(H_mP'-PH_m')\)。内端由同一实Robin条件准确相消，外端等于\(w(R)\dot N_m\)。右边对第一项分部积分，因\(\eta\)在两端为零而无边界项，得(5)第一式；再对\(\eta'\)分部积分得第二式。证毕。

若m=2的正规支有\(H_2=Cr^2+O(r^4)\)，则形变核满足
\[
 (H_2')^2-4(H_2^2/r)'=-8C^2r^2+O(r^4).
\]
因此在这样的局部区域降低w会增加外端二次模的斜率；在一般宏观窗口，应使用实际H计算(5)，不能只借用局部渐近符号。采用端点前三阶零的紧支多项式扰动可保持外口和内口的度量二jet，而改变N_m。

## 本课题中的使用范围

[真实M32双侧DN](../notes/2026-12-01-q151-M32-true-deep-and-coupled-DN.md)以及后续宏观度量设计可以使用(2)检查完整线性响应，使用(5)选择旋转基准上的试探方向。实际非轴场的整面联解、同一g上的频率收敛、曲率、reach和材料位移仍须由同一真实输入分别支付。本文不声称任何当前有限场的通量误差为零，也不把旋转Jacobi的响应当作已经求出的非轴接缝。
