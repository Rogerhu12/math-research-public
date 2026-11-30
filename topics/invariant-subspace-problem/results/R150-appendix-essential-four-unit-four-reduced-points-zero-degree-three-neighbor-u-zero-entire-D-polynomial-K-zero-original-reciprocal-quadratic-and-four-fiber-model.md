# R150：整个 D 多项式 K 零面的原双向恢复、倒坐标首一二次与四维纤维模型

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**新增结论。** 在同一三邻 u0 完整原 K4 图中，取旧 D 多项式的一次头 $K=0$。整个闭面可由一个有旧单位常数项的二次式恢复，并普通支付新坐标 $t_K$。取其真正倒数后，得到在全部 n 参数上成立的首一二次；它保留原二次头零面、双根和所有交厚度，不选择某个根。

连同真 $P_D$ 的首一 z 二次，固定 n 的原 $(\alpha,\beta,z)$ 核心长度至多4。全部 κ 恢复、剩余八值、实际 K边和共同尺度仍保留。尤其原 $E_\kappa$ 在该模型中直接使用，不能被这个闭面上恒零的正乘 $S_\kappa$ 替代。

本篇不证明整个 K0 面为空，不把 K 或新二次判别式认作单位。数学程序执行0次。

## 1. 原图及准确依赖

原范围继续是四个约化单位活动点、孤立零点恰三邻、完整活动 K4、原 m 非零、u=0与真实零点分歧，并保已强制的 κjet 条件。K在本篇仅表示旧 D 源中的一次多项式；它不表示固定物理矩阵 $K_{\rm phys}$ 或 $\kappa_{\rm jet}$。

直接引用：

- [旧两 D 源全基自由七元及原返回](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-full-base-free-seven-fourteen-and-original-localized-length.md)；
- [整 κ 的邻值加权 η 恢复与全四 mean](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-entire-kappa-neighbor-weighted-eta-recovery-and-full-mean-scalar.md)，4090；
- 4093剩余八值／实际 K边／同一物理 m 完整稿，blob 48d15652419fe9a4f3888b97083805051ad6542e；
- [整个一般 u0 的 c=0 原排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-entire-c-zero-ordinary-exclusion.md)，blob 1cef19ff7d8891fd8bb9c78266afd9bebe8907d2；
- [整个 u=alpha=0 原排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-alpha-zero-entire-ordinary-exclusion.md)，blob 2ff0933dc81b1b335589557a79a3a5d7e0c14ac5；
- [非邻定义商的有限普通回填](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-entire-D-first-nonneighbor-finite-original-correction.md)。

所以本图的 $n,d,R,c,z,\alpha$ 都有已成的原付款。引用这些旧结论不重新计算其闭面。

仍记
$$
d=1-n,\quad R=2n-1,\quad c=1+2d=3-2n.
\tag{1}
$$
保持旧实际多项式
$$
\ell=\frac{3d\alpha+3\beta^2-3\beta/2}{2n},
\quad
r=\frac{d(2n\alpha+3\beta)}{2n},
$$
$$
q_z=z^2-\ell z-\alpha^2r,\qquad \nu_1=Lz+\alpha^2K,
\tag{2}
$$
$$
\begin{aligned}
L={}&8n^2R\alpha(n\alpha+\beta)
+n(-10d^2+6d-1)\alpha\\
&+2n(2n+1)\beta^2-(5n^2-5n+3)\beta+dc/2,\\
K={}&cd^2+2n(d^2+3d-1)\beta
+2n^2(2d^2+2d-1)\alpha.
\end{aligned}
\tag{3}
$$
这里没有把未付K倒入系数环。研究的原闭面是 $(I_{\rm original},K)$。

## 2. 全部一次头的普通可逆坐标变换

置
$$
U_d=d^2+3d-1,\qquad V_d=2d^2+2d-1.
$$
有字面恒等式
$$
\boxed{3V_d-2U_d=-cR.}
\tag{4}
$$
所以 $(V_d,U_d)$ 与 $(2,3)$ 组成的二阶坐标变换只有旧单位行列式。无须分别反演 $U_d$ 或 $V_d$。

定义
$$
\boxed{t_K=\frac{2n(2n\alpha+3\beta)}c.}
\tag{5}
$$
$t_K$ 是本篇新辅助坐标，和命名非邻误差 $U_D/(2m)$、物理位置或共同尺度均不同。

置
$$
\boxed{
\alpha^\circ=\frac{U_dt_K+3d^2}{2n^2R},
\qquad
\beta^\circ=-\frac{V_dt_K+2d^2}{2nR}.}
\tag{6}
$$
只作线性乘回，得到未施K=0的完整身份
$$
\boxed{
\alpha-\alpha^\circ=-\frac{3K}{2n^2cR},
\qquad
\beta-\beta^\circ=\frac{K}{ncR}.}
\tag{7}
$$
因此整个 K0上，(6)双向恢复α、β。式(4)保证所有原一次头零面同时保留。

若把 $t_K$ 作为独立变量而非缩写，保其真实定义误差
$$
\epsilon_t=ct_K-2n(2n\alpha+3\beta).
$$
则(7)准确替换为
$$
\boxed{
\alpha-\alpha^\circ=-\frac{3K+U_d\epsilon_t}{2n^2cR},
\quad
\beta-\beta^\circ=\frac{2K+V_d\epsilon_t}{2ncR}.}
\tag{8}
$$
下文同时保(8)，不把独立辅助变量当成已经满足定义的字面值。

## 3. 整个 L 值的精确二次式

定义
$$
\boxed{
H_\infty
=4R U_d(U_d-V_d)+(2n+1)V_d^2
=8n^4-16n^3+32n^2-30n+9,}
$$
$$
\boxed{B_K=2d^3-d^2+3d-1.}
\tag{9}
$$
将(6)代入完整 L，逐项收集 $t_K$ 得
$$
\boxed{
2nR^2L(\alpha^\circ,\beta^\circ)
=Q_K(t_K):=H_\infty t_K^2+2B_Kt_K+d.}
\tag{10}
$$
这里的二次头 $H_\infty$ 没有付款。

为使(10)可独立逐项核对，先写
$$
s=\frac{ct_K}{2n},\qquad q=\frac{cd^2}{2n},
\qquad n\alpha^\circ=\frac{U_ds+3q}{cR},
\quad
\beta^\circ=-\frac{V_ds+2q}{cR}.
$$
对完整L乘 $(cR)^2/(2n)$ 后：

- $s^2$ 系数为 $H_\infty$；
- s系数为
$$
\frac c{2n}
\left[R(6d^2+6d-1)U_d+
(16d^3+R(5d^2-5d+3))V_d\right]
=\frac c n B_K;
$$
- 常数系数为 $c^2d/(4n^2)$。

第二项的括号字面为 $2B_K$；最后一项可按
$$
\begin{aligned}
&8(4n-1)d^3
+Rd(-20d^2+8d+3)+ncR^2\\
&\hspace{35mm}=1
\end{aligned}
$$
普通合并。再代 $s=ct_K/(2n)$，得到(10)。

## 4. 全部 K 与定义误差的实际 L 差商

记
$$
E_d=-10d^2+6d-1,\qquad B_d=5n^2-5n+3,
$$
$$
D_\alpha=
8n^3R(\alpha+\alpha^\circ)+8n^2R\beta+nE_d,
$$
$$
D_\beta=
8n^2R\alpha^\circ+2n(2n+1)(\beta+\beta^\circ)-B_d.
$$
这是固定先α后β的有限差商，字面
$$
L(\alpha,\beta)-L(\alpha^\circ,\beta^\circ)
=(\alpha-\alpha^\circ)D_\alpha
+(\beta-\beta^\circ)D_\beta.
\tag{11}
$$
定义
$$
Q_L=-\frac{3D_\alpha}{2n^2cR}+\frac{D_\beta}{ncR},
$$
$$
Q_t=-\frac{U_dD_\alpha}{2n^2cR}
+\frac{V_dD_\beta}{2ncR}.
$$
代(8)，得到
$$
\boxed{L-L^\circ=KQ_L+\epsilon_tQ_t.}
\tag{12}
$$
分母均只是旧 $n,c,R$ 幂。

结合 $\nu_1=Lz+\alpha^2K$，(10)提升为完全普通式
$$
\boxed{
zQ_K=
2nR^2\nu_1
-2nR^2K(\alpha^2+zQ_L)
-2nR^2z\epsilon_tQ_t.}
\tag{13}
$$
所以在整个 K0原面，原 D 节点使 $Q_K=0$，连同所有非约化厚度。没有在这里除 $H_\infty$。

## 5. 原单位常数项支付整个 tK

因为QK的常数项是旧单位d，(13)给明确付款
$$
\boxed{
\begin{aligned}
1={}&
\frac{2nR^2}{zd}\nu_1
-\frac{2nR^2(\alpha^2+zQ_L)}{zd}K
-\frac{2nR^2Q_t}{d}\epsilon_t\\
&-\frac{t_K(H_\infty t_K+2B_K)}d.
\end{aligned}}
\tag{14}
$$
因此 $t_K$ 在整个 $(I_{\rm original},K)$ 商中为单位；它不是一般未施K0图上的付款。

从(2)、(5)还有字面式
$$
\boxed{r=\frac{dc}{4n^2}t_K.}
\tag{15}
$$
若 $t_K$ 独立并保 $\epsilon_t$，准确未取商式为
$r=dc\,t_K/(4n^2)-d\epsilon_t/(4n^2)$；后面的r恢复同时保这项原定义费用。
故整K0也支付旧D系数r。这里不需要 $H_\infty$、判别式或 $U_d,V_d$ 的逆。

定义多项式代表
$$
x_K=-\frac{H_\infty t_K+2B_K}{d}.
\tag{16}
$$
则
$$
\boxed{t_Kx_K-1=-Q_K/d.}
\tag{17}
$$
由(13)，其全部原误差已经显示。它不是先另添一个无来源的倒数变量。

## 6. 真首一倒坐标二次及双向全部误差

定义
$$
\boxed{
q_x=x_K^2+\frac{2B_K}{d}x_K+\frac{H_\infty}{d}.}
\tag{18}
$$
它对 xK真正首一，系数只用旧d逆。未知 $H_\infty=0$ 整面仍在该二次代数中。

若暂把xK作为独立变量，记
$$
\epsilon_x=t_Kx_K-1.
$$
完整普通乘回是
$$
\boxed{
d\,t_K^2q_x-Q_K
=\epsilon_x\,[d(t_Kx_K+1)+2B_Kt_K].}
\tag{19}
$$
这说明 $(Q_K,\epsilon_x)$ 与 $(q_x,\epsilon_x)$ 在已付tK的同一原局部环中双向等价。反向代 $t_K=x_K^{-1}$ 不丢原厚度，且xK本身也由(17)为单位。

若需要避免任何“仅商内逆”的文字，取
$\epsilon_x=-Q_K/d$
的实际代表(16)；用
$x_K^2t_K^2-1=\epsilon_x(t_Kx_K+1)$
逐项消去(19)中的 $t_K^2$，便给q_x的有限普通原乘子。所用全部乘法均来自(13)、(17)，没有添加数学求解目标。

从(6)可写
$$
\boxed{
\alpha^\circ=
\frac{U_d+3d^2x_K}{2n^2R x_K},
\qquad
\beta^\circ=
-\frac{V_d+2d^2x_K}{2nR x_K}.}
\tag{20}
$$
只有已经在此原闭面支付的xK逆。$H_\infty$、$B_K$和二次判别式仍不反演。

全部参数厚度可由
$$
\boxed{
B_K^2-dH_\infty
=-nR^2(d^3-d^2+4d-1)}
\tag{21}
$$
直接看见。右侧三次未付款；(18)允许完整双根。该恒等式只描述判别式，没有据此删除任何分量。

## 7. 与真 D 二次相合的完整模型

在系数环
$$
A=\mathbf Q[n,(ndRc)^{-1}]
$$
上先形成完整首一二次
$$
B=A[x_K]/(q_x).
$$
保其全部根和厚度，再局部化于已付款xK。按(20)恢复同点α、β，保
$$
q_z=z^2-\ell(\alpha^\circ,\beta^\circ)z
-(\alpha^\circ)^2r.
\tag{22}
$$
它在 $B[x_K^{-1}]$ 上仍对z首一二次；r按(15)、$t_K=x_K^{-1}$ 恢复。

这不是把两个任意独立二次当原模型。正反向如下。

**从原图到(18)(22)。** 保原K0、两真D节点、Nw/ED恢复和全部矩定义。式(8)、(13)给QK，(14)付tK，(17)付倒坐标，(19)给q_x；真PD继续给q_z。

**从(18)(22)回原D图。** 在相同原单位像的局部化中，设 $t_K=x_K^{-1}$ 并按(20)恢复α、β。原K和εt由固定二阶逆(4)字面为零；(19)给QK，(10)给L，故 $\nu_1=Lz+\alpha^2K=0$。原qz给PD；旧
$$
\nu_1=\frac{8n}{R}(N_D-P_D)
+\frac{2n\kappa_D}{R}E_D-\frac{4\Delta_D}{zR}N_w^0
$$
再准确返回ND，Nw/ED全部保原误差。

原α已经整图付款，r在第5节付款，所以(22)还给字面
$$
z(z-\ell)=\alpha^2r+q_z.
\tag{23}
$$
因而真z逆也可由 $(z-\ell)/(\alpha^2r)$ 回返。这只说明同一原z单位像一致，没有反演任一新判别式。

## 8. 原 κ 恢复、八值和真实 K 条件仍然全部保留

把(20)代入4090的
$$
C=c\alpha-4nz,\quad
A_\eta=4ndC,\quad
\eta_*=\frac{W_\eta}{A_\eta},
$$
$$
\lambda_0=-\frac{dR}{2n},\qquad
h_*=\frac{RJ+2d\alpha\lambda_0+\beta\eta_*}{zR},
$$
保真实C的旧原单位像及其定义误差。不能把C的一个未知参数norm当成全系数环单位。

4093的完整八值是：

- 新原全mean值 $E_\kappa$；
- 尚保留的两个真实mean值；
- 真 $N_0,N_v-N_e$ 和三个同m的P/N组合。

它们都在同一个(18)(22)模型中求值，保持所有实际分母。原共同m、五条真实 K匹配与实际Gram尺度也仍使用4093的原表达式，不独立选择节点尺度。

对原 $E_\kappa$ 应使用它本身及旧单位正乘的实际清分母值。它不是 $S_\kappa$：在本面
$$
K=L=0,\quad Z_0=2n(\ell K-rL)=0,
\quad S_\kappa=0
$$
字面成立，后者不保原Eκ的效力。因此本篇的模型不能只施加一个旧正乘norm代替八值。

(20)带来的分母只有旧 $n,R,x_K$。例如按 α、β最高次数，$x_K^6E_\kappa(\alpha^\circ,\beta^\circ,z)$ 已清 xK分母；其余 $2n^2R,2nR$ 的实际幂依完整有限差商正乘。没有删除xK0再把剩余任一共轭作为整个商；xK0由第5节的真实原单位付款处理。

## 9. 未取商的原矩、非邻和幅度费用

本篇(7)–(19)是相同原坐标的有限多项式身份。接回恢复前原生成元时：

1. qz、ν1继续采用旧D源的全标签，Nw/ED、实际λ/h与高矩误差完整保留。
2. 辅助tK、xK的定义误差分别用(8)、(13)、(17)、(19)返回。
3. α、β被恢复值替换时，对每个实际原函数按固定先α后β的有限差幂展开；例如(11)已经把L的全部误差明确列出。
4. 命名非邻 $t_{\rm nn}=U_D/(2m)$ 尚未取商时，仍用已刊有限补稿的
$$
\tau_\triangle v=\frac12-dt_{\rm nn},\
\tau_\triangle v^2=\frac12+r_2-dt_{\rm nn}^2,\
\tau_\triangle v^3=\frac12+r_3-dt_{\rm nn}^3,
$$
以及实际Nw、D点P/N和γ定义差。$t_{\rm nn}$ 不与本篇tK混记。

因此本篇是对新增闭面K0的普通模型恢复。它没有把已恢复坐标的短式宣称为无费用的自由Gram恒等式，也没有把原机器返回范围扩大。

## 10. 固定参数的完整四维长度界

令 C是任意有限长度的允许 n 参数代数，长度为 $L_C$。由(18)首一性，
$$
C[x_K]/(q_x)
$$
长度准确为 $2L_C$。将乘xK的核／像作有限长度Fitting分解，原xK局部化等于稳定像，长度至多 $2L_C$；完整二次重数未删除。

在其上(22)对z首一二次，长度至多 $4L_C$。其它真实原单位像的局部化、八值取商及原K位置限制只会使这个有限纤维的长度下降。所以
$$
\boxed{
\operatorname{length}_C
(\text{整K0的原 }(\alpha,\beta,z)\text{ 必要核心})
\le4L_C.}
\tag{24}
$$
特别固定允许 n 的几何纤维至多4。

这里不声称(18)局部化后的代数在整个参数环A上自由二元，也不声称整个K0模型全基自由四元。n尚未受到一个本篇新一元常数约束；物理位置、三根标号、m及其它尺度不计入(24)。

整个K0是否被原八值排除仍开放。本篇完成的是原低次双向恢复、tK/r付款、全部未知头和厚度保留，以及正确有限纤维界；没有重做旧已闭α0/c0，也没有运行或接续任何冻结尾。
