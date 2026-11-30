# R150：u0 分歧三点位置后的邻值一参数恢复与完整共同尺度

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 范围与准确结论

继续已经发表的
[u0 原物理六阶 jet](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-full-physical-six-jet-and-N-translation-head-unit.md)、
[分歧/E8 模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-two-jet-cover-ramification-and-whole-E8-position-model.md)
与[四阶两行模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-fourth-highest-jet-and-original-two-by-two-position-source.md)。所有点、权、尺度和矩阵 K 都是真实原模型；只在准确零点分歧面 x1=0 工作。

这一稿把 **已经具有真实三点支撑的四重极式** 与同一三个邻值的原三矩联立。设该极式在三个实际位置上的系数为 ci，令

$$
\ell_i=c_iK(\bar v(0),\bar v(t_i)),\qquad i=A,B,C.
$$

原单位给三 ℓi 均为单位，原零阶极式给 Σℓi=0。定义真正邻值差比

$$
\theta=\frac{v_A-v_C}{v_B-v_C}.
$$

θ、θ−1 为旧单位。本文给完整普通恢复

$$
\begin{aligned}
\mathcal J&=\ell_A\theta^2+2\ell_C\theta+\ell_B,\\
\mathcal L&=\ell_A\theta+\ell_B,\\
v_A&=-\frac{\ell_A\theta(1-\theta)}{\mathcal J},\\
v_B&=\frac{\ell_B(1-\theta)}{\mathcal J},\\
v_C&=\frac{\ell_C\theta}{\mathcal J}.
\end{aligned}
\tag{1}
$$

J、L 不是预先反演的新头：下文由原矩及已付邻值/邻值差逐项付款。还必须保留准确共同尺度

$$
\boxed{\mathcal L^2=C_{\rm phys}\mathcal J,\qquad
C_{\rm phys}=\frac{2\gamma m\xi}{\gamma_wH_4}.}
\tag{2}
$$

仅保比值而删(2)会丢掉同一个原 E* 的归一，因此不允许。

结论是新的 **原三矩及 E* 匹配接口**。其余完整 mean、全部 P/H 系数、节点条件与真实 K 仍须施加；本文不宣称整个分歧图空、有限或任意满足(1)的点都是 critical point。数学程序、导入、试跑均0次；冻结 E8 两行+h² FIRST 完全不改。

## 2. 位置变量、邻值变量及单位范围分开

沿已刊位置帧

$$
\bar v(t)=((1-t)^5,(1-t)^4(\rho-st),\ldots,(\rho-st)^5)^{\mathsf T},
$$

w=γw barv(0)，D 在 t=∞。三个实际邻位置 tA,tB,tC 全有限、非零、两两差为单位。原 affine 位置∞对应 ti=1，本文不反 ti−1。

实际向量写作

$$
u_i=\gamma_i'\bar v(t_i),\qquad
\kappa_i=K(\bar v(0),\bar v(t_i)).
$$

归一原 Gram 为 Gphys/γ，邻值

$$
v_i=\frac{K(w,u_i)}{2\gamma m}
=\frac{\gamma_w\gamma_i'\kappa_i}{2\gamma m}.
\tag{3}
$$

所以 κi 的单位来自原 Ui、实际尺度和 m，不是一个未知位置范数。vi 与 vi−1、三个 vi−vj 都是当前恰三个不同非零邻值图的旧单位；这些是邻值差，不能与位置差混同。

定义

$$
e_i=v_i^2-v_i,\quad
E_*=\sum_{i=A,B,C}a_ie_i u_i,\quad
\xi=-zR/2,\quad R=2n-1.
$$

原四阶极式头 H4 已付，故

$$
\frac{\bar V^{-1}E_*}{H_4}
=\sum_{i=A,B,C}c_i(1,t_i,\ldots,t_i^5)^{\mathsf T},
\qquad
c_i=\frac{a_ie_i\gamma_i'}{H_4}.
\tag{4}
$$

所有 ai、ei、γi′、H4 都有真实原单位来源。因此 ci、ℓi=ciκi 为单位。并且

$$
\sum_i\ell_i
=\frac{K(\bar v(0),E_*)}{H_4}
=\frac{H_0}{H_4}.
\tag{5}
$$

H0 是已给最高式低阶误差，未取商时不删掉。

## 3. 如何从两行模型取得同一个 ci，而不选根

记两行模型的候选向量

$$
V_*=\bar K^{-1}(e_4+\eta e_5).
$$

原极式恢复的完整差是

$$
\frac{\bar V^{-1}E_*}{H_4}
=V_*+\sum_{r=0}^3\frac{H_r}{H_4}\bar K^{-1}e_r.
\tag{6}
$$

对三个实际位置，定义普通 Lagrange 系数行

$$
\Lambda_i(Y)=
\frac{Y_2-(t_j+t_k)Y_1+t_jt_kY_0}
{(t_i-t_j)(t_i-t_k)},\qquad \{i,j,k\}=\{A,B,C\}.
$$

于是

$$
c_i=\Lambda_i(V_*)+
       \sum_{r=0}^3\frac{H_r}{H_4}\Lambda_i(\bar K^{-1}e_r).
\tag{7}
$$

(7)保留所有低阶 H 误差。它只用三个已付真实位置差，不从一个 arbitrary candidate 的系数直接声称它为单位。

本文保全同一个三次位置多项式的三个根，不选一个嵌入、不删重复条件或幂零。ci 的单位在 **完整原物理商** 中由(4)付款；它不能未经证明地外推到自由的 (ω,η) 参数环。

## 4. 原三矩的 Frobenius 恒等式及全部误差

令 τ 只在三个邻点求和，τ1=n。记真实原三矩误差

$$
M_1=\tau v-\frac12,\quad
M_2=\tau v^2-\frac12,\quad
M_3=\tau v^3-\frac12.
$$

这些误差是原零点定义/mean/最高矩经已付 2m 的准确单位尺度，沿已刊三邻 u0 模型保留。

写实际邻值根多项式

$$
p(T)=\prod_i(T-v_i).
$$

为标明未取商的系数误差，设

$$
g_1=\sum_iv_i-1,\quad
g_2=\sum_{i<j}v_iv_j-2nz,\quad
g_3=\prod_iv_i-z.
$$

当前 u0 的原定义关系给这些量；未取商时

$$
p(T)=T^3-(1+g_1)T^2+(2nz+g_2)T-(z+g_3).
$$

由 τ(vp(v))=0 的字面恒等式，

$$
\begin{aligned}
\tau e^2-\xi
={}&-M_3+(1-2nz)M_2+zM_1\\
&+g_1\tau v^3-g_2\tau v^2+g_3\tau v.
\end{aligned}
\tag{8}
$$

对 i，取 Li(T)=(T−vj)(T−vk)。因为 Li 在另外两点精确为零，

$$
\tau(eL_i(v))=a_ie_i p'(v_i).
$$

因此未取商时准确有

$$
\boxed{
a_ie_i p'(v_i)-\xi
=(\tau e^2-\xi)
 +(1-v_j-v_k)(M_3-M_2)
 +v_jv_k(M_2-M_1).}
\tag{9}
$$

式(8)、(9)就是全部普通原乘子。它不把 Frobenius 配对当作另加的自由迹参数，也不要求从三根中挑一个。

在完整原矩商中得到

$$
\boxed{a_ie_i p'(v_i)=\xi.}
\tag{10}
$$

p′(vi) 是两个已付邻值差的乘积，所以(10)保全部底环厚度。

## 5. 从真实极式系数到三条同尺度关系

由(3)、(4)，

$$
\ell_i=\frac{2\gamma m}{\gamma_wH_4}a_ie_iv_i.
$$

设

$$
C_{\rm phys}=\frac{2\gamma m\xi}{\gamma_wH_4},
\qquad
F_i=\ell_i p'(v_i)-C_{\rm phys}v_i .
$$

未取商时，

$$
\boxed{
F_i=\frac{2\gamma m}{\gamma_wH_4}\,
v_i\bigl(a_ie_i p'(v_i)-\xi\bigr).}
\tag{11}
$$

因此三 Fi 有(8)、(9)的完整普通来源。另有

$$
\epsilon_\ell=\ell_A+\ell_B+\ell_C
=\frac{2\gamma m}{\gamma_wH_4}(M_3-M_2).
\tag{12}
$$

(12)也与(5)的物理极式来源一致。

Cphys 本身为旧单位，但本文不会只用三个 Fi 的比值而丢掉这个真实尺度。

## 6. θ 图与 J 的普通单位证书

令

$$
e=v_B-v_C,\qquad
\theta=\frac{v_A-v_C}{e}.
$$

e、θ、θ−1 均为旧单位。为展示图的未取商返回，保

$$
\epsilon_\theta=(v_A-v_C)-\theta(v_B-v_C).
$$

它是此参数图的定义误差，不能作为新的外部原条件。

设

$$
R_{AB}=\ell_A\theta v_B+\ell_Bv_A.
$$

未取定义商时，准确有

$$
p'(v_A)=e^2\theta(\theta-1)
       +e(2\theta-1)\epsilon_\theta+\epsilon_\theta^2,\quad
p'(v_B)=e^2(1-\theta)-e\epsilon_\theta .
$$

因此完整普通恒等式是

$$
\boxed{
\begin{aligned}
e^2(\theta-1)R_{AB}
={}&v_BF_A-v_AF_B\\
&-\epsilon_\theta
 \{\ell_Av_B[e(2\theta-1)+\epsilon_\theta]
                  +\ell_Bv_Ae\}.
\end{aligned}}
\tag{13}
$$

式(13)已经包含完整定义误差；所除的全部因子都是旧邻值差。

令

$$
R_C=(1-\theta)\ell_Bv_C-\theta\ell_Cv_B .
$$

准确普通关系为

$$
R_C=R_{AB}-\theta\epsilon_\ell v_B-\ell_B\epsilon_\theta.
\tag{14}
$$

现在定义 J 如(1)。其完整付款恒等式是

$$
\boxed{
\begin{aligned}
E_J:=\mathcal Jv_B-\ell_B(1-\theta)
={}&\ell_B(1-\theta)g_1
 +2\theta\epsilon_\ell v_B\\
&-(2-\theta)R_{AB}+\ell_B\epsilon_\theta .
\end{aligned}}
\tag{15}
$$

因为 vB、ℓB、1−θ 已付，

$$
1=\frac{v_B}{\ell_B(1-\theta)}\mathcal J
 -\frac{E_J}{\ell_B(1-\theta)}
$$

给 J 的完整普通逆。没有先倒这个新二次头。

## 7. 三个邻值与差值头的逐项返回

令

$$
E_A=\mathcal Jv_A+\ell_A\theta(1-\theta),\quad
E_B=\mathcal Jv_B-\ell_B(1-\theta),\quad
E_C=\mathcal Jv_C-\ell_C\theta.
$$

其中 EB=EJ，且

$$
\boxed{\ell_BE_A=\mathcal J R_{AB}-\ell_A\theta E_J,}
\tag{16}
$$

$$
\boxed{(1-\theta)\ell_BE_C
       =\mathcal J R_C+\theta\ell_C E_J.}
\tag{17}
$$

所以(1)的每条恢复都有显示原乘子，不只在约化几何点上成立。

对 L 的普通误差是

$$
\boxed{
\mathcal L-\mathcal J(v_B-v_C)
=\theta\epsilon_\ell-E_J+E_C.}
\tag{18}
$$

J 和 vB−vC 已付，故 L 也由(18)成为单位。恢复后全部差准确为

$$
v_A-v_C=\frac{\theta\mathcal L}{\mathcal J},\quad
v_B-v_C=\frac{\mathcal L}{\mathcal J},\quad
v_A-v_B=\frac{(\theta-1)\mathcal L}{\mathcal J}.
\tag{19}
$$

未先反演 L，也未把三根 Vandermonde 的条件删掉。

## 8. 不得丢掉的共同尺度

在 Σℓi=0 和(1)的恢复中，直接得到

$$
\frac{\ell_i p'(v_i)}{v_i}=\frac{\mathcal L^2}{\mathcal J}
\quad(i=A,B,C).
\tag{20}
$$

所以三个完整 Fi 同时等价于共同尺度(2)，再连同(13)的比值恢复。特别对 B 点，记 v° 为(1)的显式像，

$$
\boxed{
\mathcal J^2 F_B(v^\circ)
=\ell_B(1-\theta)
      \bigl(\mathcal L^2-C_{\rm phys}\mathcal J\bigr).}
\tag{21}
$$

从原 FB 到 FB(v°)的差不是忽略掉：依固定次序 A、B、C，用

$$
F(v)-F(v^\circ)=
 \sum_i(v_i-v_i^\circ)
 \frac{F(v_1^\circ,\ldots,v_{i-1}^\circ,v_i,v_{i+1},\ldots)
       -F(v_1^\circ,\ldots,v_i^\circ,v_{i+1},\ldots)}
      {v_i-v_i^\circ}
$$

的普通有限差商返回，分母只有已经付好的 J。再用(16)、(17)接回原(8)–(15)。这里的差商都是多项式，不反 vi−vi°。

因为 ℓB(1−θ) 为单位，(21)精确保留共同尺度，不需要再任取归一化。

由原 H4=(2γmξ/γw)C4，还得到有用的准确形式

$$
\boxed{C_4\mathcal L^2=\mathcal J.}
\tag{22}
$$

再代原四阶最高式 C4=−d x2²/z，给

$$
\boxed{d\mathcal L^2x_2^2+z\mathcal J=0.}
\tag{23}
$$

(22)、(23)只是同一原尺度的运输，不是额外添加的独立几何条件。

## 9. 全部旧单位像与禁止反演的头

除 ℓA,ℓB,ℓC、θ、θ−1、J、L 外，必须保真实 vi−1 的完整像：

$$
v_A-1=
\frac{(\ell_A+2\ell_B)\theta-\ell_B}{\mathcal J},
$$

$$
v_B-1=
-\frac{\theta(\ell_A\theta-2\ell_A-\ell_B)}{\mathcal J},
$$

$$
v_C-1=
-\frac{(\theta-1)(\ell_A\theta-\ell_B)}{\mathcal J}.
\tag{24}
$$

这些是原单位的整个像。不得先反 ℓA+2ℓB 等单独系数，也不能删掉该系数为零时的参数面。

由同三根恢复

$$
z=v_Av_Bv_C
=-\frac{\ell_A\ell_B\ell_C\theta^2(1-\theta)^2}
        {\mathcal J^3},
$$

$$
n=\frac{v_Av_B+v_Av_C+v_Bv_C}{2z},\qquad d=1-n,\quad R=2n-1.
\tag{25}
$$

n、d、R 及其它原物理单位都以这些准确像继续保。不能把它们的未知范数当成一般纯位置单位。

η=0、各旧参数的非付头零、整 E8 所有位置、原三次的位置全部根均仍保留。本篇没有把某个 ci 的一般位置表达系数当作全基底单位。

## 10. 三矩与真实 E* 匹配的反向恢复

反向取满足 Σℓi=0、已列单位及尺度(2)的参数，按(1)、(25)构造 vi,n,z。令

$$
p(T)=\prod_i(T-v_i)=T^3-T^2+2nzT-z,
\quad
\xi=-zR/2,
$$

$$
a_i=\frac{\xi}{v_i(v_i-1)p'(v_i)}.
\tag{26}
$$

全部分母都是当前保留的旧单位像。

完整 Lagrange 恒等式

$$
1=\sum_i\frac{p(T)}{(T-v_i)p'(v_i)}
$$

给

$$
\sum_i\frac1{p'(v_i)}=
\sum_i\frac{v_i}{p'(v_i)}=0,
$$

$$
\sum_i\frac1{v_ip'(v_i)}=\frac1z,\qquad
\sum_i\frac1{(v_i-1)p'(v_i)}=-\frac1{zR}.
$$

前两式取系数，后两式在 T=0、1 评价；没有选择一个根。于是由(26)直接得

$$
\sum_i a_i=n,\quad
\sum_i a_iv_i=\sum_i a_iv_i^2=\sum_i a_iv_i^3=\frac12.
\tag{27}
$$

令非邻点权 d=1−n，则总权为1。

按原位置的

$$
\gamma_i'=\frac{2\gamma m}{\gamma_w\kappa_i}v_i
\tag{28}
$$

恢复三个实际尺度。由(20)、(2)，

$$
\frac{a_ie_i\gamma_i'}{H_4}
=\frac{C_{\rm phys}}{\kappa_i}\frac{v_i}{p'(v_i)}
=\frac{\ell_i}{\kappa_i}=c_i.
\tag{29}
$$

因此恢复的是同一个真实 E*，而非它的任意倍。全部根、权、尺度和幂零同时保留。

反向结论的范围严格是三矩、邻值定义及 E* 匹配接口。原其它 Gram/mean、全部 H/P 系数、节点值、同一个 D 的尺度和所有尚未使用的物理条件仍须施加；本篇不以(27)–(29)替代这些原条件。

## 11. 与既定 FIRST 的关系

一参数 θ 模型并未执行，也没有据此新增计算、选择位置根或改动已冻结整 E8 两行+h²输入。它提供该新位置模型之后可以使用的普通低参数接口，特别保持：

- J、L 的原普通付款；
- vi−1、n,d,R 的完整旧单位像；
- 必不可少的共同尺度(2)；
- 全部真实三点和原矩误差；
- 其它完整原方程及所有未付头零面。

下一次需要计算时，仍须以这个完整新接口及准确原目标独立登记，不能把它包装成3971或任何其它冻结尾的算法重放。
