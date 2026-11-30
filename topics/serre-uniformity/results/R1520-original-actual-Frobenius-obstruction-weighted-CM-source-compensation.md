# R1520　原 sharp Frobenius 的全局障碍类、指定加权读数与真实 CM 源补偿

2026-11-30。会话 Astra-serre-24b8836b-20261126，global_route、o1_theta_resume、o2_gaussian_resume。**已证明（原实际类的识别、指定加权与源补偿的精确抵消）**。全文纸证，未执行数学程序。

本篇将 R1498 的 actual quotient 首 p 函数识别为原基椭圆曲线上的 Frobenius lifting 障碍共链，逐点保留两个三挠端、全部内部 SS 和原 cusp。该类的主部恰是原 f₀ 的有界部分 Z₀/(A₁²f₁)，不只是一个同维空间中的任意单位方向。随后对 R1519–R1521 的真实 J_M 计算完整加权类，并保留 Y 自身的首 p 源项；两者在 Serre trace 中准确抵消。这一抵消是本篇的已付边界，不以母类或中央点单项非零代替原 P3、whole-MW 或 I/pI 的非零。

## 1. 原对象与固定 lifting 的方向

保持
$$
p=6k-1\equiv11\pmod {12},\quad p>37,\quad
a=2k,\quad n=a-1,\quad
E_0:V^2=U^3+v^2,
$$
$$
Q=(0,v),\quad Q^-=(0,-v),\quad
B=(V+v)/(2v),\quad X=1-B,\quad
U^3=\gamma^3BX,\quad\gamma^3=-4v^2,
$$
$$
\kappa=\gamma/(2v),\quad
\kappa^2\gamma=-1,\quad
\omega=\frac{dU}{2V},\quad D=d/\omega.
\tag{1520.1}
$$
所有整常数沿 R1498 的同一未分歧标记环；约化后
$\gamma^p=\gamma,\ v^p=-v,\ \kappa^p=-\kappa$。
记 P 为原首一 Jacobi，P(0)=P₀、P(1)=−P₀=A₁，
$P(1-B)=-P(B)$，原物理 Hasse
$$
h=(U/\gamma)P=A_1f_1.
$$
R1495 的 constants 为
$$
\beta_0=\frac{((a-1)!)^2}{(2a-1)!},\qquad
I_0=\beta_0/2,\qquad
\delta=\frac3{\kappa^2\beta_0}.
\tag{1520.2}
$$
特别 $\delta\in\mathbf F_p^\times$，
$\beta_0/(3\gamma)=-1/\delta$。

取 R1498 的原 ordinary connected quotient，保持实际 ρ、ϱ=[ρ] 和
$\epsilon=\rho^6$。使用 R1521 的同一个 sharp 靶
$$
U_t^\sharp=\varrho^{-4}U_t,\qquad
B_t^\sharp=
\begin{cases}
B_t,&\epsilon=1,\\
1-B_t,&\epsilon=-1.
\end{cases}
\qquad V_t^\sharp=v(2B_t^\sharp-1).
\tag{1520.3}
$$
其约化是
$$
(U_t^\sharp,V_t^\sharp)=(U^p,-V^p).
$$
这是标准 Frobenius 后的反演所对应的实际标架，不能在中途换回
$(U^p,V^p)$ 而不改变符号。靶不变导子始终由
$dU_t^\sharp/(2V_t^\sharp)$ 归一。源侧配对用的是 (1520.1) 的 ω。

在 ordinary 开集用此 actual sharp lifting；在各 SS 的正规小图取一个
regular local lifting of the same residual map。两者之差除 p 是
Frobenius-linear derivation。以靶不变导子平凡化，写其系数为 d_s：
$$
\frac{\Phi_{\rm ord}^\sharp-\Phi_s}{p}=d_sD_t^\sharp
\quad\pmod p.
\tag{1520.4}
$$
此式表示对局部函数的作用；右边在剩余靶点评价导数。规定 Čech 方向为
ordinary 减 local regular。其类属于
$$
H^1(E_0,F_\sharp^*T_{E_0})\simeq H^1(E_0,\mathcal O_{E_0}).
$$
这就是在当前固定整曲线和 sharp 方向上的 lifting 障碍类，以下记 DI。
改变各 regular local lifts 只加正则 0-cochain，未加权类不变。
我们固定 Serre trace 为 $\sum_s\operatorname{Res}_s(d_s\omega)$。

## 2. 全 SS 主部直接等于原 f₀ 的有界部分

R1495 的 Cauchy 多项式满足
$$
\frac{R_c}{P}
=\sum_{P(\beta)=0}
 \frac1{\beta(1-\beta)P'(\beta)^2(\beta-B)},\qquad
L(R_c/P)=P^{-2}-aI_0,
$$
$$
L=BX\partial_B-a(X-B).
\tag{1520.5}
$$
令
$$
K_\beta=\beta(1-\beta)P'(\beta),\qquad
\mathcal Z=\frac{R_c}{3\kappa UP}
=\frac{Z_0}{A_1^2f_1}+\frac{V}{\delta U},\qquad
\mathcal Z_{\rm bd}:=\frac{Z_0}{A_1^2f_1}.
\tag{1520.6}
$$
这里的 Z₀ 是 R1275/R1497 的原有界 primitive；它含在原
$Z_0/f_1+A_EI_Q=-\kappa f_0/f_1$ 中，I_Q 没有被删除。

先看内部 SS。它们 U≠0，B 是正规参数，可取 local lift
$B_t^\sharp=B^p$，并在同一整三次曲线上取已选剩余 U 根。
R1498 的全部坐标给
$$
\operatorname{PP}_\beta
 \frac{B_t^\sharp-B^p}{p}
=\operatorname{PP}_\beta
 \left((BX)^{p-a}\frac{R_c}{P}\right).
$$
由于 $D_t^\sharp B=3U^{2p}/(2v)$，
$U^{2p}=\gamma U(BX)^{p-a}$，故
$$
\operatorname{PP}_s(d_s)=\operatorname{PP}_s(\mathcal Z)
=\operatorname{PP}_s(\mathcal Z_{\rm bd})
\quad(P(B(s))=0).
\tag{1520.7}
$$
此处保留全部三个不分歧升点。每个升点的 trace 为
$$
\operatorname{Res}_s(\mathcal Z\omega)
=\frac1{9\gamma K_\beta^2}.
$$
三点之和是 $1/(3\gamma K_\beta^2)$。在计算中
$\operatorname{Res}_\beta(R_c/P)dB=-1/(\beta X_\beta P'(\beta)^2)$，
这个 Cauchy 负号与 $U^3=-4v^2BX$ 的负号同时保留。

在 Q、Q⁻ 使用真正的一阶参数 U，local lift 取
$U_t^\sharp=U^p$，V 由原曲线及剩余 $-V^p$ 的根确定。
R1498 全 E_a 端点给
$$
[U^{-1}]_{Q,Q^-}\,
\overline{(U_t^\sharp-U^p)/p}
=-\frac{\gamma^{p+1}}{P_0^2}.
\tag{1520.8}
$$
除以 $D_t^\sharp U=-2V^p$ 后，配源 ω，在两个点各得
$$
\operatorname{Res}_{Q,Q^-}(d_s\omega)=\frac1{\gamma P_0^2}.
\tag{1520.9}
$$
这是 U 参数的公式，已经保留 E₀→B 线的 ramification three。

另一方面，(1520.5) 在 B=0 给
$$
R_c(0)/P_0=I_0-\frac3{P_0^2};
$$
B=1 按反射。利用
$I_0/(3\kappa)+v/\delta=0$，
$\mathcal Z-V/(\delta U)$ 在两个端点恰有 (1520.8–9) 所给的简单主部。
故真正全主部身份为
$$
\boxed{\qquad
\operatorname{PP}_s(d_s)=
\operatorname{PP}_s(\mathcal Z_{\rm bd})
\quad\text{对全部 SS，包括 }Q,Q^- .
\qquad}
\tag{1520.10}
$$
实际 fine node 的简单极界来自 R1498/R1516，排除了未写出的高极。
在 cusp O 取同一个 actual Tate lifting，d_O=0。

## 3. 全局障碍类和其准确单位

$\mathcal Z=R_c/(3\kappa UP)$ 在 O 至少五阶零。
取原参数 $t=-U/V$，则
$$
\mathcal Z_{\rm bd}=\mathcal Z-\frac{V}{\delta U}
=\frac1{\delta t}+O(t^5),\qquad
\omega=(1+O(t^6))dt.
\tag{1520.11}
$$
因此 (1520.10) 不仅给一项总和，也给同一个全局 cohomology class：
$$
\boxed{\quad
{\rm DI}=[\operatorname{PP}_{SS}\mathcal Z_{\rm bd}]
       =[-\operatorname{PP}_{O}\mathcal Z_{\rm bd}],
\qquad
\langle{\rm DI},\omega\rangle=-\frac1\delta\ne0.
\quad}
\tag{1520.12}
$$
等价的完整 finite trace 为
$$
\frac1\gamma\left\{
\frac2{P_0^2}+\frac13\sum_{P(\beta)=0}\frac1{K_\beta^2}
\right\}
=\frac{\beta_0}{3\gamma}
=-\frac1\delta .
\tag{1520.13}
$$
这里的两个端点不能从和中删去。

也可独立核 (1520.13)：令
$$
Z=T_Z/P=I_0-R_c/P,\qquad
N_\mu=\frac{2I_0B-Z}{3BX}.
$$
其 B=0、1 的残数各为 $-1/P_0^2$，内部 β 残数
$-1/(3K_\beta^2)$，在无穷的 B⁻¹ 系数为 $-2I_0/3$。
有理曲线总残数给所有有限残数之和 $-2I_0/3$，即 (1520.13)。

这与旧 $C(\omega/h^2)=-\omega$ 相容，但新增识别是：**原 actual
quotient 的全部 regular-lift 差，连同两个 CM 主部，正是同一
$Z_0/(A_1^2f_1)$ 的 Čech 类**。并非从 Cartier 单位猜测另一个类的归一。
同一原函数还满足
$$
D\mathcal Z_{\rm bd}=h^{-2}-U/\delta.
$$
其 I_Q 补偿在回到 f₀ 时照原式保留。

## 4. 两个有限 Cartier 计算

为计算真实带极的插入，必须固定 §2 的 local lifts，不能仅把它看成
H¹(O) 上对任意有理 J 的自然乘法。

仍记
$$
C_p(B)=\frac{1-B^p-X^p}{p}\pmod p
      =\sum_{i=1}^{p-1}\frac{B^i}{i},
$$
$$
E_a=aI_0\sum_{\ell=1}^{a}
 \frac{\binom{2a-\ell}{a}}{\ell}(X^{-\ell}-B^{-\ell}).
$$
它们都是 R1498 的完整原端项。以下 C 表示绝对 Cartier，并始终保
$v^p=-v$。有两个精确式：
$$
\boxed{\quad
C(E_a\omega)=-\frac{3v}{\delta}U^{-2}dU,\qquad
C(C_p(B)\omega)=-\frac3\delta U\omega .
\quad}
\tag{1520.14}
$$

第一式的证明：E_a/V 对反射不变，故 $E_a\omega=E_a\,dU/(2V)$
是 U⁻³ 的无常项多项式，范围 $U^{-3},\ldots,U^{-3a}$。
其最深系数为
$$
\frac{I_0\gamma^2}{2v}U^{-p-1}dU.
$$
因为 3a=p+1，只有此槽被 Cartier 读取；逆 Frobenius 对 v 给负号，
且 $I_0\gamma^2/(2v)=3v/\delta$。这证明第一式。

第二式先由反射看 $C_p$ 是 BX 的 degree≤m 多项式，
m=(p−1)/2。把 ω 写为 $V^{-p}(U^3+v^2)^m dU/2$，分子只含 U 的三倍次数、
总次数≤3p−3。两个候选 p−1、2p−1 中只有 2p−1 为三倍，因此
$C(C_p\omega)=bU\omega$。

求 b 可在 Q 用 $z=U^3/v^2,\ X=(1-\sqrt{1+z})/2$。所需次数
$n_*=2a-1<p$，所以有限 C_p 在此安全窗口等于
$-\log((1+\sqrt{1+z})/2)$。形式留数换元 $z=-4X(1-X)$ 给
$$
[z^r]\frac{((1+\sqrt{1+z})/2)^{-\alpha}}{\sqrt{1+z}}
=(-4)^{-r}\binom{2r+\alpha}{r}.
$$
对 α 在零求导，得到
$$
[z^r]\frac{-\log((1+\sqrt{1+z})/2)}{\sqrt{1+z}}
=(-1)^r4^{-r}\binom{2r}r
       (\mathsf H_{2r}-\mathsf H_r).
\tag{1520.15}
$$
此等式先在 Q 中成立；在 r=n_* 时
$2n_*=p+a-1<2p$，binomial 恰含一次 p，
harmonic 差中恰有一个 1/p 项。其余项模 p 全消。Wilson 给
$$
(2a-1)!(a-1)!=1,\qquad
\frac1p\binom{4a-2}{2a-1}=-\beta_0\pmod p.
$$
连同 $v^p=-v,\ (4v^2)^{n_*}=-\gamma$，得到
$b=\beta_0/\gamma=-3/\delta$。这是同一个物理常数，未作浮动归一。

## 5. 两 CM 正规 lift 的完整 regular remainder

在 Q、Q⁻，继续用 §2 的 regular lift $U_t^\sharp=U^p$。
令
$$
d_U=\frac{\overline{(U_t^\sharp-U^p)/p}}{-2V^p},\qquad
r_U=d_U-\mathcal Z_{\rm bd}.
$$
这个 r_U 在两个点均正则；不能因此删掉它与有极 J 的乘积。

R1498 的完整 B_t 式以及实际三次方程给
$$
\overline{(U_t^\sharp-U^p)/p}
=U^p\left\{
c_\gamma+\frac23C_p+\frac{X^p-B^p}{3}
 \left(\frac{R_c}{P(BX)^a}+E_a\right)
\right\},
$$
其中 $c_\gamma=\overline{(\gamma^{1-p}-1)/p}$ 保留原整标量。
用 $V^p=v(X^p-B^p)$，全部 Cauchy 项恰成为 $\mathcal Z$，于是
$$
\boxed{
r_U=\frac{V}{\delta U}
-\frac{U^p}{6v}E_a
-\frac{U^p}{2V^p}
       \left(c_\gamma+\frac23C_p\right).
}
\tag{1520.16}
$$
这是同一 actual quotient 减同一正规 local lift 的剩余函数，不是另选一个
primitive。它作为有理函数在 V=0 可能有极；那里我们本来使用 B 局参，
故不把 U-reference 错用到那三个点。

由 E₀ supersingular，$C(\omega)=0$。因此 cγ 项的 Cartier 为零。
在 (1520.14) 下，(1520.16) 的前两项 Cartier 分别是
$dU/(2\delta U)$ 和 $-dU/(2\delta U)$，准确抵消。剩余为
$$
\boxed{\qquad
C(r_U\omega)=\frac{U^2}{\delta V}\omega
           =\frac1{3\delta}d\log V .
\qquad}
\tag{1520.17}
$$
这条式子保留了两个实际 CM regular remainders 所能影响的全部高极插入。

## 6. 原 J_M 的指定加权类恰由中央值读取

先令 J∈k(B) 只可能在 B=1 有有限极，并在 B=∞ 有界。
在全部 SS 使用 §2 固定的 local lifts，定义
$$
\mathscr W(J):=
[\operatorname{PP}_{SS}(J^p d_s)]\in H^1(E_0,\mathcal O).
$$
这是一个**规定了 local lifts 的加权主部类**；不声称有理 J 在 H¹(O)
上自然给乘法。

在 Q 以外，J 正则，故 (1520.10) 可直接相乘。在 Q 必须加入 (1520.16)。
因此
$$
\langle\mathscr W(J),\omega\rangle
=-\operatorname{Res}_{O}(J^p\mathcal Z_{\rm bd}\omega)
+\operatorname{Res}_{Q}(J^p r_U\omega).
\tag{1520.18}
$$
第一项为 $-J(\infty)^p/\delta$。第二项不能省略：
Cartier 与 residue 相容及 (1520.17) 给
$$
\operatorname{Res}_{Q}(J^p r_U\omega)
=\left(\frac1{3\delta}\operatorname{Res}_{Q}J\,d\log V\right)^p.
$$
V 的三个零点正是 B=1/2 的三个不分歧升点，各给 J(1/2)；
在 O，dlog V 的残数为 −3。没有其它未列的有限极。因此
$$
\operatorname{Res}_{Q}J\,d\log V
=3\{J(\infty)-J(1/2)\}.
$$
两项相加，
$$
\boxed{\qquad
\langle\mathscr W(J),\omega\rangle=-\frac{J(1/2)^p}{\delta},
\qquad
\mathscr W(J)=J(1/2)^p\,{\rm DI}.
\qquad}
\tag{1520.19}
$$
最后一式用 H¹(O) 一维且 (1520.12) 非零。这里 J∞ 没有被假定为零；
它是由两个真实项抵消的。

尤其对 R1519–R1521 的原候选
$$
Y=\frac{E(B)}{\kappa B^nU},\qquad
M=E+(BX/a)E',\qquad
J_M=M/X^a,\qquad \deg E\le n,
$$
此公式准确适用。一般 $\deg M=a$，所以
$$
J_M(\infty)=-(n/a)[B^n]E
$$
可以非零。原中央读数是 $J_M(1/2)=2^aM(1/2)$。
(1520.19) 没有证明该值非零，更没有把它等同原 I/pI 的可达行。

## 7. 接回实际 Y 首 p 共链时，源补项恰好抵消

仍用 R1521 的原实际整提升 $\widetilde E$，定义
$\widetilde Y=\widetilde E/(\kappa B^nU)$，以及真实
$$
y_1=\overline{
\{\widetilde Y\circ\Phi_{\rm ord}^\sharp+\widetilde Y^p\}/p},
\qquad
H_Y=\frac{\gamma^2X^a}{B^nU^2},\qquad
DY=H_YJ_M.
$$
在每个已规定的 regular local lift $\Phi_s$ 上，定义源补偿
$$
e_s=\overline{
\{\widetilde Y\circ\Phi_s+\widetilde Y^p\}/p}/H_Y^p.
\tag{1520.20}
$$
$\kappa^p=-\kappa$ 使整除成立。一次 Taylor 且
$(D_t^\sharp Y)(F_\sharp s)=(DY(s))^p$，准确给
$$
\boxed{\qquad
y_1/H_Y^p=J_M^p d_s+e_s.
\qquad}
\tag{1520.21}
$$
这是同一个实际 rational function 的局部表达，不是任意 formal lifting。

内部 SS 处 Y 正则、H_Y 单位，故 e_s 正则。在 Q⁻，Y 的极阶≤p−1，
H_Y 的极阶为 p；regular U-lift 使分子极阶≤p(p−1)，除 p 不改变
这个 Laurent 下界，故 e_{Q^-} 至少 p 阶零。在 O 取原 actual Tate lift：
Y 至少二阶零，H_Y 恰一阶零，R1521 的实际靶使分子至少 2p 阶零；
因此 e_O 至少 p 阶零。Q 是唯一仍可能有极的 source correction，
不能由前述正则性删除。

原全 $y_1/H_Y^p$ 在 O 至少 p 阶零，除此之外仅有上述 SS/CM 极。
所以它的全主部是一个全局有理函数的主部，总 cohomology class 为零。
由 (1520.19–21)，得到这个实际源项的准确槽：
$$
\boxed{\qquad
[\operatorname{PP}_{Q} e_Q]=-J_M(1/2)^p\,{\rm DI},
\qquad
\operatorname{Res}_{Q}(e_Q\omega)=
+\frac{J_M(1/2)^p}{\delta}.
\qquad}
\tag{1520.22}
$$
故指定 weighted DI 与原插值 Y 自身的 source 共链在 trace 中恰抵消。
不能只取 (1520.19) 的单项来排 P3。

换 $\widetilde E$ 的一次 p 提升会改变 $y_1$ 和 $e_Q$ 的函数，
如 R1521 的 R_E 所示，不能忽略。但其在本槽上的变化是某个 p 次幂函数
乘 ω 的 residue；由 $C(\omega)=0$，该 residue 为零。
因此 (1520.22) 没有把整提升任意选零，仍为该指定读数的提升无关结论。

原 P3 是 $y_1/H_Y^p-\chi Z_{\rm can}$ 在内部 SS 和 Q⁻ 正则，
并保 Q 的整个高极及 O 的 p−1 极。这比单个 Serre trace 强得多。
本篇没有用 (1520.22) 删去这些高主部，也没有代替 R1523 已保的完整
Cartier 行和 $\chi r_T$ 对数项。

## 8. 原 whole Ω 的边界及继续方向

(1520.10) 将实际 first-p 几何 cochain 钉到同一原 f₀ 的 bounded 部；
(1520.19) 给原 J_M 的完整指定加权类；
(1520.22) 又实算了必须保留的原 CM source 补偿。
因此母类的单位没有单独存活为一个未被补偿的 whole-MW 读数。

回到 R1473/R1477 的原 Ω，仍须把原固定 divisor P、CM/twister、全部
node 相对平凡化及实际系数的下一位一起收缩。尤其未加权
$u_N+\tfrac94v_N$ 不等于 (1520.19) 单项，$\widetilde T_0+pT_1$
也没有因一个 specific Y 的 source 槽已读出而一般化为已知。
原 I/pI 仍为真正饱和格的商，全部 inactive 块及所有原盘参数保留。
后续需使用更细主部/whole Ω 的实际整关系；本篇不重复把母类单位当作新排除。

### 来源

- R1275、R1495、R1497：原 f₀/f₁ 的 bounded primitive、全部 Cauchy 权和 δ 的固定尺度。
- R1498：actual sharp 靶、全 Miller 源、所有 SS/CM/cusp 极界与整个 E_a。
- R1511、R1516：真实双分量节点、两整投影及其模 p²/微分共链；不把 ordinary splitting 延过 SS。
- R1519、R1521：原 Y、J_M、整提升 R_E、两 CM 端及实际 Tate 的 O 界。R1523 的更细 Cartier 输出仍另保。
- P. Achinger, J. Witaszek and M. Zdanowicz, “Global Frobenius liftability I”,
  作者 2020-02-10 版本，Proposition 3.3.1(a) 与其前一段固定 lifting 的 obstruction，
  https://achinger.impan.pl/article1.pdf ，printed pp.12–13。
  该原源支持 fixed-lift Frobenius-linear Čech obstruction 的标准解释；
  本篇全部 actual coefficients、主部及 trace 均已独立给出。

固定 source/target lifting 的障碍在 $H^1(F_\sharp^*T_{E_0})$；本篇不把它与允许更换整曲线时的 $\operatorname{Ext}^1(\Omega^1,B^1)$ 障碍混为同一个对象。外部来源仅用于这个标准解释，式 (1520.7)–(1520.22) 的全部系数、相位、主部与抵消已在本篇计算。对于有极 $J$，采用的是明确规定局部 lifts 的主部类，不是 $H^1(\mathcal O)$ 上未定义的有理函数乘法。真实 $e_Q$ 的反类和 $J_\infty$ 抵消作为永久边界保留；继续原 whole $\Omega$ 时必须重新携带它们。
