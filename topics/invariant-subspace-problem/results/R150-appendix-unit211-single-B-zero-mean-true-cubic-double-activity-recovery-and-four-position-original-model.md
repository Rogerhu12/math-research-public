# unit211：单 B 零均值图的真三次双活动恢复与四位置普通消去

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯手证明；数学程序执行 0 次。** 本文继续同一固定原 K、真实 $2A+B+C$、光滑 $(1,4)$、单位点在曲线上、精确二重 ruling，且 $H(B)=0$、$\tau(g_B)=0$。

上一稿把两个原 B 一 jet 精确返回固定 K 的两位置式，并得到真实 marked S 的五次极式。本篇继续保真实双活动 A：从该极式除去 B、Z 后的整三次，唯一恢复 A 与 C，并把全部原条件普通送回只含 R、B、S、Z 的位置基。判别式关系保全 nil 厚度；未挑根、未试算、未将所剩位置商预称有限或空。

这不是旧 K16、旧两端 quartic 首算或四乘五框架的续跑。新的三次由同一原 B 的两个真实一 jet、其二 jet 付款及真实 S 产生。

## 1. 同图原来源与真实五次

沿用：

- [原梯度头 Lambda 单位](R150-appendix-unit211-single-B-residual-zero-mean-original-gradient-head-unit-and-true-B-tangent-recovery.md)，a364c1bc9af2161cd1ed40bdda5d0f8878e63260，4022；
- [真实二 jet 与 marked 二次判别式](R150-appendix-unit211-single-B-residual-zero-mean-true-two-jet-negative-half-weight-and-marked-root-discriminant-units.md)，1b0069b757eb0aefdfa7c5939a9d76d33deb3bd0，4030；
- [真实一 jet 两位置式与 marked S 极式](R150-appendix-unit211-single-B-zero-mean-original-first-jet-two-position-equations-and-marked-S-polar-model.md)，378c4f3b783767d417447091d25bb8c29ba2afe1，尤其§3–8的全部普通误差；
- [第二原中心与真实四列](R150-appendix-unit211-one-four-double-contact-second-original-center-phase-descent-and-third-contact-position-model.md)，c43abc1d8415df4ab1ca01ef0589f3000767de85；
- [完整原 N/mean](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，a5be88d5ad766175a70d02ef6157b602a98308e7。

所有符号均在同一适配 $R=[1:0]$ 的真实 frame 中；K 与原列、germ 同时运输。A、B、C、Z、S 在该 frame 中有限，所有已经说明的不同点差和真实尺度都是原单位。写
$$
k_P(T)=K(v(P),v(T)),\qquad v(T)=(1,T,\ldots,T^5)^{\mathsf T}.
$$
上一稿固定
$$
\begin{aligned}
\mathcal J_B(T)
&=k_{BZ}\partial_1k(B,T)-\partial_1k(B,Z)k_B(T),\\
\mathcal V(T)
&=k_{BZ}k_{RB}k_S(T)-k_{SZ}k_{RB}k_B(T)
-k_{SB}k_{BZ}k_R(T).
\end{aligned}
\tag{1}
$$
其中
$$
k_{BZ},k_{RB},k_{SZ},k_{SB}
$$
已各有原单位来源。$k_{RZ}=0$ 来自原 $U(R)=0$，不是外部 mean。

令
$$
f_5(T)=(T-A)^2(T-B)(T-C)(T-Z),\qquad
\zeta=[T^5]\mathcal V .
$$
完整普通返回为
$$
\boxed{\mathcal V=\zeta f_5+\mathcal R_V,}
\tag{2}
$$
$\mathcal R_V$ 是上一稿§6明列的五项 confluent 插值余式；每个系数都回原同点 ruling、value、germ 及 $k_{RZ}$ 来源。特别地
$$
\mathcal V(B)=0,\qquad
\mathcal V(Z)=-k_{SB}k_{BZ}k_{RZ}.
\tag{3}
$$
上一稿的 Lagrange 证书准确给
$$
\zeta\ell_S(K^{-1}\operatorname{coef}f_5)
=k_{BZ}k_{RB}
-\ell_S(K^{-1}\operatorname{coef}\mathcal R_V),
\quad
\ell_S=\frac{(X-BY)Y^4}{S-B}.
\tag{4}
$$
因此 $\zeta$ 已由原源普通支付；下面的首一化不借未知参数头。

## 2. 先修原 k_RZ 误差，再做完整三次除法

定义真正的普通五次
$$
\boxed{
\widehat{\mathcal V}(T)
=\mathcal V(T)+
\frac{k_{SB}k_{BZ}k_{RZ}}{Z-B}(T-B).
}
\tag{5}
$$
这里只反原 $Z-B$ 差。由 (3)，在尚未施 $k_{RZ}=0$ 时就有字面恒等式
$$
\widehat{\mathcal V}(B)=\widehat{\mathcal V}(Z)=0.
$$
所以可在任意交换底环，以两个首一线性因子作完整普通短除：
$$
\boxed{
C_3(T)=\frac{\widehat{\mathcal V}(T)}{(T-B)(T-Z)}
=c_3T^3+c_2T^2+c_1T+c_0.
}
\tag{6}
$$
(6)的斜线表示已证明余数为零的普通多项式商，不是反演 $(T-B)(T-Z)$。所有四个系数由 (1)、(5)唯一确定，未选择一个 S 根或一个活动根。其最高系数
$$
\boxed{c_3=\zeta}
\tag{7}
$$
因为 (5) 的修正至多一次。

把 (2)代入，得到完整未取商关系
$$
\boxed{
C_3-\zeta(T-A)^2(T-C)=
\frac{\mathcal R_V+
[k_{SB}k_{BZ}k_{RZ}/(Z-B)](T-B)}
{(T-B)(T-Z)}=:\mathcal R_C.
}
\tag{8}
$$
右侧分子在 B、Z 都字面为零。用同样的首一除法，其所有系数是已显示原余式系数的普通组合，分母仍只含 $Z-B$。并且 $\deg\mathcal R_C\le2$。这把原双活动 A 的厚度准确带进三次，未以“存在一个重根”的支集说法代替 (8)。

## 3. 真实 subdiscriminant 的原单位来源

用 (4)、(7) 的原单位首一化：
$$
f(T)=C_3(T)/\zeta=T^3+pT^2+qT+r.
\tag{9}
$$
为避免与外部位置 R 混淆，$r$ 只表示此三次的常数系数。

记原真实二加一因子的三个系数为
$$
p_0=-(2A+C),\qquad q_0=A^2+2AC,\qquad r_0=-A^2C,
$$
$$
e_p=p-p_0,\qquad e_q=q-q_0,\qquad e_r=r-r_0.
\tag{10}
$$
由 (8)，这些就是 $\mathcal R_C/\zeta$ 的三个普通系数，全部已有原标签。

定义
$$
\boxed{\Delta=p^2-3q.}
\tag{11}
$$
完整差式为
$$
\boxed{
\Delta-(A-C)^2=(p+p_0)e_p-3e_q.
}
\tag{12}
$$
原 $A-C$ 是不同活动点的旧单位，因此 (12)普通支付
$$
\boxed{\Delta\in\mathscr R^\times.}
\tag{13}
$$
它是实际 subdiscriminant 的原单位，而非对一个未付 norm 或任意消元首项的局部化。若使用未首一系数，则对应量为
$c_2^2-3c_3c_1=\zeta^2\Delta$，两者有相同的已付原支持。

## 4. 真 A、C 的唯一恢复及全部普通差

定义
$$
\boxed{
A_*=\frac{9r-pq}{2\Delta},\qquad
C_*=-p-2A_*.
}
\tag{14}
$$
除的仅为 $2,\zeta,\Delta$；$\zeta,\Delta$ 已分别在 (4)、(12)支付。

这些不是以两个根中选一个的方式定义。直接展开 (10)–(12)，完整误差为
$$
\boxed{
\begin{aligned}
2\Delta(A_*-A)
={}&9e_r+(6A-p)e_q\\
&-\{q_0+2A(p+p_0)\}e_p,\\
C_*-C={}&-e_p-2(A_*-A).
\end{aligned}}
\tag{15}
$$
所以整个真实 A、C 都由 R、B、S、Z 及同一个 K 唯一恢复，包括原基环的所有幂零厚度。这里没有删除 A 的二重结构，也没有把 C 与 A 交换。

原 $A-B,A-Z,A-C,C-B,C-Z$ 及真实 $k_R(A),k_R(C)$ 的单位像，在替换后按 (15)原样运输。它们仍须保留为对应的原支持；不把 (14) 后的任意新函数都当单位。

## 5. 判别式的显示普通原来源

定义首一三次判别式
$$
\boxed{
D=p^2q^2-4q^3-4p^3r-27r^2+18pqr.
}
\tag{16}
$$
原 $(T-A)^2(T-C)$ 的判别式字面为零。为了不只引用这个支集事实，固定以下有限差商：
$$
\begin{aligned}
D_p^\Delta&=(p+p_0)q^2-4(p^2+pp_0+p_0^2)r+18qr,\\
D_q^\Delta&=p_0^2(q+q_0)-4(q^2+qq_0+q_0^2)+18p_0r,\\
D_r^\Delta&=-4p_0^3-27(r+r_0)+18p_0q_0.
\end{aligned}
$$
逐坐标差幂给
$$
\boxed{D=e_pD_p^\Delta+e_qD_q^\Delta+e_rD_r^\Delta.}
\tag{17}
$$
右端所有乘子都普通；(8)、(10)已将三个 $e$ 完整回原。因此 $D=0$ 是新位置三次的实际原必要式，绝非通过未知多项式除法得来的模某因子结论。

令
$$
K_3=2p^3-9pq+27r.
$$
直接普通恒等式是
$$
\boxed{K_3^2-4\Delta^3=-27D.}
\tag{18}
$$
在真实双活动商中还准确有
$$
K_3=2(A-C)^3.
$$
也可只用 (18)和 $\Delta$ 的单位得到 $K_3$ 的普通 inverse；本篇的 A、C 恢复并不需要除 $K_3$。

## 6. 判别式一式的全厚度反向因式

现在反向从任意交换 QQ 底环上的首一三次 (9)出发，仅假设 $\Delta$ 为单位，按 (14)定义 $A_*,C_*$。无需原 A、C，也不需要域或约化假设。

准确的普通恒等式为
$$
\boxed{
f(T)=(T-A_*)^2(T-C_*)
-\frac{9D}{4\Delta^2}(T-A_*)
-\frac{K_3D}{8\Delta^3}.
}
\tag{19}
$$
一个自足核对是置
$$
t=T+p/3,\qquad u=K_3/(6\Delta).
$$
则 $A_*+p/3=u$、$C_*+p/3=-2u$，而右端变为
$$
t^3-\frac{K_3^2+27D}{12\Delta^2}t
+\frac{K_3(K_3^2+27D)}{108\Delta^3}.
$$
用 (18)，这正是
$t^3-\Delta t/3+K_3/27=f(T)$。所以 (19)是完整普通身份，而非在三个几何根上核值。

同时
$$
\boxed{
3A_*+p=A_*-C_*=\frac{K_3}{2\Delta},\quad
f'(A_*)=-\frac{9D}{4\Delta^2},\quad
f(A_*)=-\frac{K_3D}{8\Delta^3}.
}
\tag{20}
$$
施加 $D=0$ 后，(19)精确给
$$
f=(T-A_*)^2(T-C_*).
$$
由 (18)，$K_3^2=4\Delta^3$ 为单位，故 $A_*-C_*$ 也是单位。完整重复根 A 与简单根 C 被唯一恢复，三重根没有被逐点删掉，而是由原 $\Delta$ 单位准确排除。

## 7. 原位置关联图的双向等价

把 (5)–(8)与 (19)合起来：

- 正向：原同点五次 $\mathcal V=\zeta f_5$、真实 $A^2BCZ$ 和原位置差给 (6)、$\zeta\Delta$ 单位、$D=0$ 以及 (14)–(15)。
- 反向：先保原 $k_{RZ}=0$，用 (1)、(5)–(7)构造整三次；在 $\zeta\Delta$ 已说明的原支持上施 $D=0$，(19)普通给
  $$
  \boxed{
  \mathcal V=\zeta(T-B)(T-Z)(T-A_*)^2(T-C_*).
  }
  \tag{21}
  $$
  所有实际活动差、原无基点条件和尺度条件均在 $A_*,C_*$ 处保留。

因此这是一组真实因子关联的概形等价；(15)、(17)、(19)分别给正向恢复差、判别式原源和反向完整误差。没有在任意厚化上选一个重根的“节”，也没有用几何点计数代替临界概形。

上一稿的两位置式现在取
$$
\begin{aligned}
\mathcal E_A^*&=
k_R(A_*)\,\partial_T\mathcal J_B(A_*)
-k'_R(A_*)\mathcal J_B(A_*),\\
\mathcal E_C^*&=
k_R(A_*)\,\mathcal J_B(C_*)
-k_R(C_*)\mathcal J_B(A_*).
\end{aligned}
\tag{22}
$$
它们与原 $\mathcal E_A,\mathcal E_C$ 的差由 (15)的两个普通位置差返回。这里的参数导数 $\partial_T$ 先对原核求导，再在 $A_*$ 评价；**不对作为位置数据的 $A_*$ 另求导**，所以没有丢失或新增 germ 项。

(22)仍和两个真实 covariant B 一 jet 双向可逆；第一步是上一稿显示的原旧单位矩阵，第二步是 (15)的普通替换。七行四列的所有原组合继续有效，不以它们的子式取代完整源向量。

## 8. 固定 K 下确切只余四个位置参数

在原 R 有限的图，记原坐标为 $R=[r_{\rm ext}:1]$。可采用完全明确的 Möbius 矩阵
$$
M_R=\begin{pmatrix}r_{\rm ext}&1\\1&0\end{pmatrix},
\qquad \det M_R=-1,
$$
$$
[X_{\rm old}:Y_{\rm old}]
=[r_{\rm ext}X+Y:X].
\tag{23}
$$
它把当前 $R=[1:0]$ 送回原 R。令 $S_5(M_R)$ 是第五对称幂在
$(Y^5,XY^4,\ldots,X^5)$ 基中的实际矩阵，则
$$
\boxed{K_R=S_5(M_R)^{\mathsf T}K_{\rm original}S_5(M_R).}
\tag{24}
$$
该矩阵及其 inverse 只用常数单位和 $r_{\rm ext}$；所有核系数始终是原固定 K 的真实运输，不是假设 K 具有任意 Möbius 对称性。

其它原有限位置 P 在新图中是 $1/(P-r_{\rm ext})$；原 $P-r_{\rm ext}$ 已由 R 与各点分离支付。若原 P 是无穷远，则新坐标为零，完整保留。原 R 自己在无穷远时采用对应真实参数图；不能据此把已闭的原 R=∞ 数值结论搬到所有 R。

因 (1)、(5)、(6)只使用 R、B、S、Z 和 K，(14)准确消去了原 A、C。故在 (23)图，新的位置底环可以明确先写为
$$
\mathbb Q[r_{\rm ext},B,S,Z]
$$
再按已列原支持局部化，并加入
$$
k_{RZ}=0,\qquad D=0,\qquad
\mathcal E_A^*=\mathcal E_C^*=0
\tag{25}
$$
及所有仍保的原 ruling／固定中心／原梯度条件。这里只说明所需位置变量为四个；**(25)没有被称为完整临界理想，也未被证明为零维或单位理想。**

其中 $\zeta$ 与 $\Delta$ 是从真实原值差和 $A-C$ 支付的单位像；$k_{RS}$、$\ell_B(R)$、任一新位置多项式的首项仍未付款。S 的选取也不是自由选根：它在本图由 marked B 和原首一 H 唯一给出，反向使用时仍必须保相应真实 ruling 条件。

## 9. 全部原 P/N、mean、尺度的有限差商运输

本篇不只保位置式。将任何原多项式条件写成
$F(A,C;\mathbf t)$，其中 $\mathbf t$ 包含其余原权重、真实尺度、K、位置和 germ 数据。固定逐坐标差商，字面有
$$
F(A_*,C_*;\mathbf t)-F(A,C;\mathbf t)
=(A_*-A)Q_A+(C_*-C)Q_C.
\tag{26}
$$
例如先把 A 替换而保持 $C_*$，再把 C 替换而保持 A，即明确决定两个商。对每个幂使用
$u^j-v^j=(u-v)\sum_{i=0}^{j-1}u^{j-1-i}v^i$；没有抽象求根步骤。

若原项是已知单位分母上的 $N/U$，令星号表示 (14)替换，则
$$
\boxed{
\frac{N_*}{U_*}-\frac NU
=\frac{U(N_*-N)-N(U_*-U)}{U_*U}.
}
\tag{27}
$$
两个分母是同一原旧单位在两张等价关联图上的真实像，必须按原支持一起保留。这里没有把未知分母的 norm 取逆。$U_*-U$ 也按 (26)普通返回，所以原单位的付款随 (15)运输。

(26)–(27)适用于：

- 全部十六个真实最高梯度系数以及全部十一个第二梯度系数；
- A 的实际 value 和第一 germ，B/C 的真实值、所有活动 mean 与 Z 的原 mean；
- 原 $K^{-1}f_5$、两真实湮灭泛函、quartic pencil 无基点与固定 K 相容；
- 原 weights、$\rho,m,\kappa,\theta_A$ 和所有已列物理单位。

A 的导数列继续使用实际
$\kappa\theta_A(v/k_R)'_{A_*}$，不换成裸导数或两个简单点；所有参数导数都先作用于原核多项式，再替换位置。S、R 仍无 mean 来源，不能额外施加其 mean。

于是完整原临界环可以在这个恢复图上保真呈示。四个位置变量与可恢复的 A、C 不等于“只剩四条方程”；其余原条件仍需全部施加，最终环未称为自由、有限或已空。

## 10. 精确新增范围

本篇给出的是：

1. 用 $k_{RZ}$ 的真实误差先修五次，再形成首一三次的完整普通定义；
2. subdiscriminant 单位与两原活动位置的唯一恢复；
3. 判别式及其反向因式的全厚度普通返回；
4. 在同一固定 K 下，把全部原条件送回四个位置参数的精确接口。

独立纸核只对§6所显示的普遍三次恒等式进行，未将其扩大为固定 K、原五次或整个物理图的外部审核。全文没有任何数学程序执行或冻结目标续跑。后继必须继续这些真实位置式与原完整梯度的相容；本文不预报排空。
