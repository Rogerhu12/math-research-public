# R288 — 原肩完整Cartesian位置和正交框架的后验几何

**已证明：** 下列准确初始赤道构造、原全框架残差恒等式和支持函数/半径后验界。**实际原肩的完整数值包围尚未返回。** 本条不是整个闭曲面或全时族完成的声明；它把R250的同一个真实发展接到全局几何，而不换成另一张插值曲面。

## 1. 相同的原自由赤道

沿用R247的准确均值修正。设原固定初始材料图为
$u=\xi+q(\xi)$，$J_0=1+q_\xi>0$；原校正后的有限迹为$N_0<0$。
它们均为$\pi$周期的偶三角多项式，且准确满足
$\langle N_0J_0\rangle=-1$。这里的修正由完整原binary64字作为准确有理数算出；极小非零$M_0$不被删除，R250初值仍是$e=(0,M_0,0)$、$v=0$。

令
$$
 \psi=\partial_\xi^{-1}(-N_0J_0-1),\quad
 \phi=\xi+\psi,\quad
 T_0=(-\sin\phi,\cos\phi,0),\quad
 n_0=(\cos\phi,\sin\phi,0),\quad A_0=e_z .
$$
$\psi$取零均值奇原函数，故$\phi(0)=0$。
$\phi_\xi=-N_0J_0$，所以物理弧长下的曲率准确为$-N_0$。
又有$\phi(\xi+\pi)=\phi(\xi)+\pi$，于是$J_0T_0$反周期，均值为零。
定义唯一零均值原函数
$$
 \gamma=\partial_\xi^{-1}(J_0T_0).
$$
它是同一严格凸、对径中心为原点的自由赤道，满足$\gamma_u=T_0$。
不是把原support曲线或旧冻结赤道当成新$N_0$的解。
由于$u(0)=0,u(\pi/2)=\pi/2$，两轴函数值的差仍是原材料轴的差。

### 严格有限Laurent包围

本节用完整$\exp(i\xi)$基；原$\exp(2ik\xi)$系数放入偶数索引，数值不变。
所有中心为$2^{-240}$整数，绝对余量单独保留。

对$\psi$分别以有限Taylor多项式计算$\cos\psi,\sin\psi$。
若保留到$2n$、$2n+1$次，且$|\psi|\le b$，余量分别是
$$
 b^{2n+2}/(2n+2)!,\qquad b^{2n+3}/(2n+3)!.
$$
这是实Taylor余量，适用于整个实角；不是以有限角采样估计的尾。
每次乘法后舍去的高频中心系数绝对和完整加入一致余量，原输入误差和整数舍入也全保留。再与准确$\sin\xi,\cos\xi$相乘得到$T_0,n_0$。

对任何零均值周期函数$f$，其零均值原函数可写为
$$
 (\partial_\xi^{-1}f)(x)=
 \frac1{2\pi}\int_0^{2\pi}(\pi-s)f(x-s)\,ds,
$$
故其一致范数不超过$(\pi/2)\|f\|_\infty<(11/7)\|f\|_\infty$。
最后一个严格不等式也可由
$\int_0^1x^4(1-x)^4/(1+x^2)\,dx=22/7-\pi>0$
直接得到。代码对原函数中心逐频除以准确整数频率，把除法舍入逐项加入余量，再把输入一致余量乘$11/7$。
实际函数及中心的零均值/反周期在上述代数中保持。
$-N_0J_0-1$的中心舍入导致的常数项在明确的准确均值恒等式下移除，其绝对值仍计入余量；没有修改真实总转角。

在$\xi=0,\pi/2$，全部Laurent相位属于$\{1,i,-1,-i\}$，
故两轴中心值由整数准确求和，随后加入上述余量。
默认使用24项、256阶全角中心。原$J_0$和$-N_0$的正下界先验证，
任何未付分母都使程序拒绝继续。

## 2. 完整位置与框架的原残差

令$D=\partial_\ell-(V/J)\partial_\xi$，沿用原物理角图
$J=u_\xi,V=u_\ell$以及
$$
 p=M/r,\qquad L=(M^2-rr_{\ell\ell})/N,\qquad C=M^2-rr_{\ell\ell}.
$$
真实发展正是R241已经定义的
$$
 DX=A,\quad DA=Ln,\quad DT=pn,\quad Dn=-LA-pT,
$$
初值为上一节$\gamma,A_0,T_0,n_0$。
它与R250和R286所验证的真实曲面完全相同。

对任意在原格间连续、格内可微的有限Cartesian试场
$(\widehat X,\widehat A,\widehat T,\widehat n)$，
记$\mathcal T f=Jf_\ell-Vf_\xi$。
三个坐标上的完整残差分子分别为
$$
 P_X=\mathcal T\widehat X-J\widehat A,
$$
$$
 P_A=N\mathcal T\widehat A-JC\widehat n,\qquad
 P_T=r\mathcal T\widehat T-JM\widehat n,
$$
$$
 P_n=rN\mathcal T\widehat n+JrC\widehat A+JMN\widehat T .
$$
其分母依次是$J,JN,Jr,JrN$。
原$N$为负时使用其绝对值的正下界，不改变任何分子符号。
这些都是原有限角多项式与R277真$r,r_{\ell\ell}$的完整式，
没有删去变图对流，也没有对一个仅有$C^0$界的余量求导。

代码对原真子午线每一分支分别算完整分子；真实knot小带的两分支各自覆盖整个闭带，再取最大值。整个原字段的网格、准确物理cut和图退出都由已经付过的R250分割提供。试场采用12个Cartesian分量、完整$\exp(i\xi)$频率、8次准确有理Lagrange多项式，每原格2子格；所有保留系数在相邻原格必须准确相等。

## 3. 不带指数损失的框架和位置误差

令$F=[A,T,n]$，$\widehat F=[\widehat A,\widehat T,\widehat n]$。
$DF=F\Omega$中的$\Omega$是R241的原实反对称矩阵。
设每个闭格上$\epsilon_F$包围完整9个框架残差的Frobenius范数，
$\epsilon_X$包围位置残差的欧氏范数。

沿固定物理角的特征，齐次右乘正交矩阵保持Frobenius范数。
因此若格左误差为$E,Z$，格宽为准确有理$h$，格内及格右可用
$$
 E_{\rm new}=E+h\epsilon_F,\qquad
 Z_{\rm new}=Z+h(E+\epsilon_X)+\tfrac12h^2\epsilon_F .
$$
这与R250的三角传播使用同一理由；这里处理的是完整空间位置和框架本身。
初值由第1节的严格包围减去实际试场首系数后逐分量取范数，
不是把有限FFT/求积初值直接设为准确赤道。

格间试场只需连续；有限径向导数在格界可以跳变。
实际$F,X$继续由原连续系数方程定义，所以不会因辅助试场的分段而引入真实裂缝。单独的数值RK4/FFT误差不需要被假设为零，它们均体现在实际有限试场与原方程的完整残差中。

## 4. 从同一真实发展得到支持函数与半径

R250已付六体中的$v=(P,Q,S)$仍给出真实
$$
 X_u=P A+(r+Q)T+S n .
$$
写$W=r+Q$。在$W>0$的格上，实际外法向为
$$
 n_X=\frac{Wn-ST}{\sqrt{W^2+S^2}}.
$$
由真实正交性可得$\|n_X-n\|\le2|S|/W$。
若R250格末误差为$B$，则可用
$$
 W_*\le r+\widehat Q-B,\qquad
 S^*\ge|\widehat S|+B,\qquad \eta=2S^*/W_* .
$$
每次先实际验证$W_*>0$。

设同一格上的有限Cartesian多项式给出
$|\widehat X|\le R$、$\widehat X\cdot\widehat n\ge\sigma$。
直接在保留符号的多项式上形成$\sum_i\widehat X_i^2$与
$\sum_i\widehat X_i\widehat n_i$，再作完整径Bernstein/角Laurent包围。
于是
$$
 |X|\le R+Z,\qquad
 X\cdot n_X\ge
 \sigma-Z-RE-(R+Z)\eta .
$$
第二式利用$n$是真单位向量：
$X\cdot n-\widehat X\cdot\widehat n
=(X-\widehat X)\cdot n+\widehat X\cdot(n-\widehat n)$。
它没有把近似框架的单位性当作准确事实，也没有将框架列$n$
误当成有限原发展已经相容的曲面法向。

这个入口与R286的实际主曲率矩阵、R250的真实度量一起使用。
把它们合到整个闭面时，帽、真实空间桥、完整锥、四标以及全时共轭仍必须分别满足自己的条件；正支持的全局嵌入和R200法向层论证只有在这些输入真正齐全后才可应用。

## 5. 已实际完成的独立实现检查

新12个分子在32组准确有理输入上，与直接代入
$D\widehat X-\widehat A$及三个原向量方程独立交叉相乘，
**384项准确等式全过**。

原单位圆例$J=1,N_0=-1$的两个轴包围都准确等于1，轴差和初始位置余量准确为0。此例检验完整角频率、反周期与原函数的归一化。

另外以常转动系数和非恒原角warp构造显式可解的12分量运输参考，
独立真解对照步长.01/.005的误差为
$4.946236753511357\,10^{-10}$、
$3.0809244044860407\,10^{-11}$，
误差比16.05439181276013。
参考例的$r,r_{\ell\ell}$只选择原线性运输系数，不被冒称为本题真实物理子午线或一个收敛的共同场。

这些检查已在可用code-mode V8中实际执行；文件读取、完整原场与云资源行为尚须下一节的真实运行。不能以这些小例替代整个原肩。

## 6. 原工件消费者与严格范围

新workflow只接受根64/290全证run47034166041成功的原工件；
先核完整父manifest及实际字段、有限body试场、context、真分割和逐格行的SHA，
再读取同一99f9dea8原字段生成Cartesian试场。
没有重新求原非线性问题，也没有拿另一层的分子、$B$或初始赤道来补当前层。

源码、试场、原上下界及已付前缀的身份全部写入自己的检查点；
恢复严格要求同源同输入。每32格留一份完整状态，生成数组只在Actions工件中。
原空间消费者完整结束以前 whole_original_shoulder_spatial_certificate 为false；
即使该项完成，closed_surface_complete仍为false。

本机终端仍明确unavailable，源按已授权非force接口保全。
实际开始和半小时周期均在云中真pull并检查两份README，有变化先保留差异、终止旧规则任务，再按新规继续。R222的完整闭族界未因本条更新。


## 7. 此版本的源身份

| 源 | SHA256 |
|---|---|
| certified_free_equator_cartesian.cjs | 45fac920d2459cc439d54d7c23d22729b50a9c2e65f755675673659ce7cdd007 |
| fixed_chart_cartesian_trial.cjs | 934ada9e1b2c1e86d27053c605489a9fced66f3f60d5ed629bf4d6027d025f1d |
| build_cartesian_polynomial_trial.cjs | 7fa450ac576dc2649f4685774df093b35d38165cba48b66995a47ffe375f0716 |
| cartesian_polynomial_trial_reader.cjs | ec3aadab7459e9b638fb122fe997c0e4524cbc5222d37ca6f43c290cce184d41 |
| scaled_cartesian_frame_residual.cjs | 38cfc888704e00c353e191c55539309293aa589f1b9fc8edb65a8966acc1f2a2 |
| certify_cartesian_shoulder_geometry.cjs | 4d9bcd2b4f4283f9c94b5bafc6fda113dfb6de5bd278d54d4e3265c353697bed |
| verify_cartesian_shoulder_geometry.cjs | 51e2148fc57cb1bbe99a226f555a3ad1c9fef3b00700c835c3b43a3f676f215f |
| certify_paid_cartesian_geometry.py | f60dcee7d8c350e923b82cd295adb35c0d682631194bd805ebad5a8b95c97ec0 |
| read_signed_shoulder_body.cjs（仅增加显式可选readerFactory入口，默认算法保持） | 273152b25b08d18433d380b82880871cf4f99edd0af7cd92a5676991aa6ba3d0 |


## 8. 独立框架计算与同物理闭格合并

原R250六体度量证已由R292完整返回。为让框架部分可与后续自己的
度量任务并行，本次新增独立消费者：它只用同一个原field、准确初始赤道
和R277真子午线，先完整支付上文的E/Z、半径及相对真实框架n的支持界。
此阶段不把框架n称为实际曲面法向。

它使用自己的Cartesian trial和真实分割，文件头明确标识12分量及
完整exp(iξ)基；不会把Cartesian文件伪装成6体trial。
分割仍取同一原格/两子格、14阶真剖面、1/512最大宽度和全部真knot带。
框架证最后保存的每行含原格、子格、准确左右端点、E/Z、有限radius和
frame-support及全部源/输入/分割SHA。

合并器只接受两份各自complete的真实证书，先核field、canonical、
全部原输入和准确均值修正，再逐行核原格、子格、真实左右端点及240位尺度。
它消费已付六体试场Q/S和对应B，原式给出
$W_*>0$、$\eta=2S^*/W_*$，
将已付frame-support再减 $(R+Z)\eta$。
原六分子和12框架分子都不重复计算。角图、实际X或物理域没有改变。

| 新源 | SHA256 |
|---|---|
| certify_cartesian_frame.cjs | `bd8d5e27f1137c95b555affcf0f2f6d449ed70ff6ea225d94f1fc09bee866393` |
| partition_cartesian_polynomial_trial.py | `f019349144b057c41f5fd8d4fe4743d2c31d5571c462cc9a895ff638fc8419c5` |
| certify_paid_cartesian_frame.py | `abc3c76ed7c55be884cac3b03d9ad10a85ccf70b4e84ebd603318777649817a7` |
| combine_cartesian_shoulder_geometry.cjs | `f6cd2ece3219641493c1657be0f510718751636dacb8ca83af911f5eafb796a2` |

独立frame run为47041736351，源workflow93962d96。
旧串行47040086371在job明确queued、steps=null时被本任务同组替换，
随后已收cancelled回执；没有中断或丢弃已支付的空间数组。
唯一后续合并workflow1ae693c9只在frame与原metric两个完整任务都成功后运行。
实际frame/空间数值尚未返回，仍不更新完整闭族。

最后如采用原共同接口确定的竖移dz配准肩部，必须在该坐标的半径上界加
$|dz|$，支持下界减$|dz|$；metric与曲率对该平移不变。
未平移原X的几何界不直接冒作已配准闭面的界。
