# R1571：原 first-p 亚纯 RC 的完整 SS 收缩与同一 CM 有限部

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；global_route / root。

**已证明以下原来源的全局恒等式。** 对 R1555/R1560 实际负 deck 的第一 p 分子，允许它在内部 SS 有二阶极、在三个支持 CM 的商点有简单极。本篇把 R1567 中的 meromorphic RC 部分完整移到原 CM 端；无穷远的零由真实次数界证明。局部 RC 的 p 次帧、三个 SS 升点及 B=1 的三次分歧均保留。

这不是全 fixed-P 配对。R1567 的两个 actual critical 修正、同参考 κΔ／高 Γ 项、原有限 Picard 共链的含 p 分母部分和两个 CM node 接口仍须一并结算。没有用 regular 输入公式直接删除 T1 的极部。

## 1. 原有理输入的准确范围

保持
$$
p=12g-1=6k-1>37,\qquad n=k-1,\qquad
m=3k-1=(p-1)/2,
$$
$$
B=b^3,\quad X=1-B,\quad P(B)=Q(B),\quad
A(b)=bP(B),\quad A_1=A(1)=-P(0).
\tag{1571.1}
$$
P 是 R1201/R1209 同一个首一 Jacobi polynomial，次数 n；此处均在特征 p 中。物理字面整 H 的提升没有重新首一化。

记
$$
\mathscr W_{\rm mer}^{-}
=\{S(B)\in\mathbf k(B):
\operatorname{pole}_{P=0}S\le2,\ 
\operatorname{pole}_{B=1}S\le1,\ 
S\text{ 在 }B=0\text{ 正则},\
S=O(B^n)\text{ 于 }\infty\}.
\tag{1571.2}
$$
R1555 的真实负 deck T1 属于这个空间。理由不是任选亚纯 lift：
它原在 b 线的 SS 极至多二阶，负 deck 要求是 B 的有理函数，
故 b=0 处不可能出现阶 1、2 的极；B=1 的三个 simple CM 极同样按
真实 μ3 角色下降。无穷界是同一整 holomorphic P 格在 cusp 的迹所得。

R1560 指定 actual a 时，应代入其真实
$$
S=(T_{1,a})^{-},\qquad
T_{1,a}=\overline{(\Psi_*(a)-\widetilde T_a)/p},
$$
而不是任取 $\mathscr W_{\rm mer}^{-}$ 的一个元素代表 whole-MW。
其 regular 部分继续按原 V_M 允许变化。

## 2. 同一个低一阶 RC 有理原函数

取原 $\lambda_1=-6b/(1-b^3)$。对每个普通计算点，仍用 R1201.23
的有限 Picard–Fuchs period 和原归一：
$$
K_b(v)=\frac d{dv}\log G_1(b+J_b(v))^2,\qquad
\frac d{db}\log G_1^2=\lambda_1,
$$
$$
E_{S,b}(v)=r(b+J_b(v))^{k+1}S((b+J_b(v))^3)
 f_0(J_b(v))^3,\qquad r=1-b^3.
$$
这里 G1 只是原完整 $-6(b+1)/r$ 的已付三次对称 λ1 分量；
没有把固定 P 的共链换成另一个单位。

置
$$
\mathcal C_m(K,E)=\frac2{m(m+1)!}\operatorname{RC}_{m-1}^{2,3}(K,E),
\qquad
\mathcal T(K,E)=\frac2{m(m-1)m!}
                   \operatorname{RC}_{m-2}^{2,3}(K,E).
\tag{1571.3}
$$
R1201 的逐系数恒等式给 $\partial_v\mathcal T=\mathcal C_m$。
同文的有限 framing 计算是有理微分恒等式，因此对有理 S 仍成立。
定义实际显式函数
$$
J_S(B)=3b^p r^{m-1}\mathcal T(K_b,E_{S,b})|_{v=0}.
\tag{1571.4}
$$
原三次角色仍为零，故它确为 B 的有理函数。不是事后任选一个原函数。

记 R1209 的同一个算子输出为
$\mathcal P_m^{\lambda_1}(S)(b)=\mathsf P_S(B)$。
原 (1209.17) 逐项保持：
$$
\boxed{\quad
\frac{dJ_S}{dB}=B^{2k-1}X^k\mathsf P_S(B).
\quad}
\tag{1571.5}
$$
所有 RC 导数阶小于 p。证明在普通开集以原有限 ODE 检验，再由有理恒等式延伸；没有宣称全连接有两个全局水平解。

## 3. 真实 E0 原函数与全局有理微分

沿 R1486 同一个原标记
$$
E_0:\ V^2=U^3+v_0^2,\quad
U=\gamma bz,\quad z^3=X,\quad
V=v_0(2B-1),\quad\gamma^3=-4v_0^2,\quad
\kappa=\gamma/(2v_0),
$$
$$
\omega_0=dU/(2V),\quad
D U=2V,\quad D B=3U^2/(2v_0),\quad
h=(U/\gamma)P(B)=zbP(B).
\tag{1571.6}
$$
h 是 R1486 的同一字面特殊纤维 Hasse；$h''_D=-Uh/4$，故 h 的零点是简单零，$D^2h$ 在这些点为零。

置
$$
\mathcal H_S=-\frac{\kappa\gamma^p}{3U^p}J_S(B).
\tag{1571.7}
$$
由 (1571.5) 和 $U^{p-2}=\gamma^{p-2}(BX)^{2k-1}$，严格有
$$
\boxed{\quad D\mathcal H_S=X^{1-k}\mathsf P_S(B).\quad}
\tag{1571.8}
$$
完整常数不是只到单位：$-\kappa\gamma^2/(2v_0)=1$。
又直接换成 B 微分得到
$$
\boxed{\quad
\frac{\mathcal H_S\omega_0}{h^2}
=\frac{\kappa^2}{9}
 \frac{J_S(B)}{(BX)^{2k+1}P(B)^2}\,dB .
\quad}
\tag{1571.9}
$$
使用的是 $-2v_0\kappa/\gamma^2=\kappa^2$。
右侧真实下沉到 $\mathbf P^1_B$。

这里的 $\mathcal H_S$ 不等于 R1567 的实际 Ω，也没有重选其 lift。
它是从原低 RC 来源得到的辅助有理函数，用于读取已存在的同一个有限部。

## 4. 为什么这个留数就是实际 meromorphic RC 有限部

先在非 CM SS 点，取原物理 Honda 参数 t、实际首系数 B1、L1。
在所需 <p 窗选择同一水平比较
$$
y_0(s)=1,\quad (dy_0/db)(s)=L_1/B_1,\qquad
t=\frac{h_b}{H_1y_0},\quad
h_b=r^kA,\quad H_1=h_b'(s)B_1.
$$
于是
$$
\frac{dt}{db}=\frac{C_W}{r y_0^2},\qquad C_W=r(s)/B_1.
\tag{1571.10}
$$
这没有将实际 opposite 或 L1 设零。
R1477 的实际 Hasse／KS 方程在次数 <p 中给相同有限解：
其中 L^p 的首个非恒项从 t^p 起、ΔH−1 从 t^{p+1} 起；
给定 B1、L1 后低阶递推的唯一共振 t² 已固定。
因此实际 B,L 与这个有限水平比较在所需窗一致。
允许 S 双极时，代入及一次微分至多损三阶；
首次 p−1 或更深的比较误差仍高于本篇 m−1 阶 RC 常数读取窗。

R1201 的完整 framing 式给
$$
\mathcal H_S=
-\kappa C_W^{m-1}(z y_0)^{-p}\mathcal T(K_t,E_t),
\qquad
E_t=r^{k+1}S y_0^3,\quad K_t=\lambda_1\,db/dt.
$$
同时
$$
\frac{\omega_0}{h^2}
=-\frac{\kappa z^p}{C_WH_1^2}\,\frac{dt}{t^2}.
$$
所以
$$
\operatorname{Res}_s\frac{\mathcal H_S\omega_0}{h^2}
=
\frac{\kappa^2C_W^{m-2}}{H_1^2}
 [t^0]\mathcal C_m(K_t,E_t).
\tag{1571.11}
$$
其理由包括全部极界：K_t 正则，E_t 至多双极，
$\mathcal T$ 至多 m 阶极；乘 dt/t² 后极阶至多 m+2<p。
因此 y0^{-p} 的任何非恒项都不能进入留数。
且 $\operatorname{Res}\mathcal T\,dt/t^2=[t^1]\mathcal T
=[t^0]\partial_t\mathcal T$。

同样可用局部 period primitive Z_s：
$dZ_s=\omega_0/h^2$，故
$\operatorname{Res}(Z_s\,d\mathcal H_S)
=-\operatorname{Res}(\mathcal H_S\omega_0/h^2)$。
任何局部常数乘 $d\mathcal H_S$ 的留数为零；
没有把全局 Zbd 的 regular 部分或它的 $\int U\omega_0$ carry 删除。
显式 (1571.7) 也排除了在此引入一个任意 p 次原函数尾。

将
$H_1=r(s)^kA'(s)B_1$ 代入 (1571.11)，其比例为
$$
\kappa^2\frac{r(s)^{k-3}}{A'(s)^2 B_1^m}.
$$
后一个因子正是 R1200／R1209 原 canonical phase 下的 RC 收缩因子。
故 (1571.11) 支付 R1567 中 T1 部分的实际 meromorphic RC，
不以“在 regular S 上相等”冒作有极输入上的证明。
B=0 时 S 正则，同一计算或直接相消 b^p/U^p 给同一结论。

## 5. 全 SS 求和与无穷界

记 $\Sigma_{\rm RC}(S)$ 为原 SS 来源在剥离共同
$-mc_m\nu$ 后的上述 meromorphic RC 部分。
当 S 在 SS 正则时，它正是 R1209.15 的
$$
\sum_{A(s)=0}\frac{\mathsf P_S(s^3)}
 {(1-s^3)^{k+1}A'(s)^2}.
$$
(1571.11) 已给其有极时的真实有限部。

每个 P(B) 根有三个原升点；B=0、1 则在 E0 上各为一个
分歧指数三的点。沿同一原三次投影计入这些重数，
(1571.9) 精确给
$$
\boxed{\quad
\Sigma_{\rm RC}(S)=\frac13
 \left(\operatorname{Res}_{B=0}+\sum_{P(\beta)=0}
                         \operatorname{Res}_{B=\beta}\right)
 \frac{J_S(B)}{(BX)^{2k+1}P(B)^2}\,dB .
\quad}
\tag{1571.12}
$$
为直接校准外系数，regular 情形在 P 根处 Jacobi 方程给
$$
\frac{P''}{P'}=-\frac43\frac{1-2B}{BX},
\qquad
\frac{d}{dB}\log(BX)^{2k+1}=
\frac43\frac{1-2B}{BX}.
$$
故 double-pole 分母的两导数项抵消，所余为
$J'_S/((BX)^{2k+1}P'^2)$；乘 1/3 正是三个 b 根的原权。
B=0 则 $J_S=B^{2k}\mathsf P_S(0)/(2k)+\cdots$，
$1/(2k)=3$，同样准确还原原 s=0 项。

有理输入的 ∞ 界也仍成立，不借多项式 exact quadrature：
$$
K_b^{(i)}=O(b^{-i-2}),\qquad
E_{S,b}^{(j)}=O(b^{p+1-j}).
$$
$i+j=m-2$ 给 $\mathcal T_b=O(b^{m+2})$，
从而 $J_S=O(b^{3p-3})=O(B^{p-1})$。
(1571.12) 的分母次数为 p+1，故该完整微分在 ∞ 是
$O(B^{-2})\,dB$，无留数。
其余有限极仅有 B=1，遂
$$
\boxed{\quad
\Sigma_{\rm RC}(S)=
-\frac13\operatorname{Res}_{B=1}
 \frac{J_S(B)}{(BX)^{2k+1}P(B)^2}\,dB .
\quad}
\tag{1571.13}
$$
全 SS 的 double／simple principal parts 均在同一有理函数中，
没有先假设它们消失。

## 6. 同一个 good CM 周期，允许真实 t^-1 项

沿 R1209 原 b=1 good 图，
$$
X=v^3,\ b=(1-v^3)^{1/3},\
f_0=F(v^3),\ f_1=vG(v^3),\
t=f_1/f_0,\quad dt=dv/(b^2F^2).
$$
保持实际
$$
K_1(t)=6bF^2/v=6/t+L_1'(t),\qquad
\widehat E_S=v^2F^3S(b^3).
\tag{1571.14}
$$
现在 S 的 CM simple pole 使 $\widehat E_S$ 至多 t^-1，
不再默许它从 t² 起。

在同一个 physical y0=q^-1F、q²=v 的帧中，C_W=−1，
且原 low RC 式化成
$$
J_S=3(bv/F)^p\mathcal T(K_1,\widehat E_S).
$$
逐项消去 b、v、G，在本留数所需的有限 Laurent 窗内得到
$$
\frac{J_S(B)}{(BX)^{2k+1}P(B)^2}\,dB
=-\frac9{A_1^2}F^{-p}
 \mathcal T(K_1,\widehat E_S)\frac{dt}{t^2}.
\tag{1571.15}
$
这里的等号只读取所需有限 Laurent 窗：$F,G$ 取 R1209.5–8 的原有限 Picard–Fuchs／Wronskian 解至次数 $m+2<p-1$ 即足。可任意补更高系数以书写形式级数；在至多 $m-2$ 次导数、真实 CM 简单极及 $dt/t^2$ 后，这些补项均不进入留数。未假设无限特征 $p$ 水平解，亦不要求任意延伸仍为水平解。
$\mathcal T$ 至多 m 阶极，而 $F^{-p}=1+O(t^{3p})$，
故所有未显示 p 次帧尾都严格超出留数窗。
B=1−v³ 再给 $\operatorname{Res}_B=\operatorname{Res}_t/3$。
结合 (1571.13) 的另一个 1/3，准确得到
$$
\boxed{\quad
\Sigma_{\rm RC}(S)=
\frac1{A_1^2}[t^0]\mathcal C_m(K_1,\widehat E_S).
\quad}
\tag{1571.16}
$$
这是真正的 meromorphic 版 R1209.25，不是把 regular quadrature
直接应用于带 SS 极的函数。

## 7. 新 CM 有限项与 actual critical 修正的区别

写
$$
\mathcal E_S=-\widehat E_S/A_1
=e_{-1}t^{-1}+\sum_{j\ge1}e_{j-1}t^{3j-1},
\qquad L_1=\sum_{j\ge1}\ell_jt^{3j}.
$$
R1209 的 singular 6/t 项及所有 positive E 项保持原值。
唯一新增的项来自 $e_{-1}t^{-1}$ 与
$(m+1)\ell_{n+1}t^m$。
有限 Vandermonde 给
$$
[t^0]\mathcal C_m((m+1)t^m,t^{-1})=4.
$$
因此原 SS RC 部分准确为
$$
\boxed{\begin{aligned}
\mathcal V_{\rm SS}^{\rm RC}(S)
={}&-\frac{16c_m\nu}{A_1}e_n
+\frac{2c_m\nu m!}{A_1}
 \sum_{\substack{j,k'\ge1\\j+k'=n+1}}
 \frac{(-1)^{k'-1}\ell_j e_{k'-1}}
 {(3j-1)!(3k'+1)!}\\
&+\frac{4m c_m\nu}{A_1}\ell_{n+1}e_{-1}.
\end{aligned}}
\tag{1571.17}
$$
最后一项是实际允许的 CM pole，不能以旧 regular 源为由删去。

但 (1571.17) 尚不是 R1567 的整个 actual SS block。
对 $E=e_{-2}t^{-2}+e_{-1}t^{-1}+\cdots$，同一 classical RC 的
两系数是 $4\lambda_{m+1}$、$-8\lambda_{m+2}$；
R1567 实际 pure critical 源的系数是 m 和 1。
因此还须逐实际节点保留
$$
9\left(\lambda_{m+2}e_{-2}
       -\frac12\lambda_{m+1}e_{-1}\right),
\tag{1571.18}
$$
乘原 R1567 的外部 ϑ、R_m/4 和 p。
这些负槽已由真实 Γp−1、Γp 确定，不是新的自由数；
本篇没有未经计算声称其在全节点总和中为零。

同样，κΔ／harmonic／高 Γ 的 forcing、literal H0 和
FP.10 的其余整共链块仍原样保留。
下一步必须将 (1571.17–18) 与原三个 CM 主化和 static node 两接口一起结算，
才能给 fixed-P 的总第一 p 行。

## 8. 原 whole-MW 范围

本篇可直接将 R1560 真实
$a=-d_\zeta(Q^2r+Qs)$、$(r,s)\in M^{\rm sat}$
所得 $S=(T_{1,a})^-$ 代入；其 Hecke 输入、固定参考系数和 p 位不变。
这是把原 SS 有限部移到原 CM 端的计算，未允许对 S 任加 V 或 V_M，
未把 $I/pI$ 嵌入 R/p，亦未从一个非零 residue 推出末列非包含。

来源：R1201 §§5–6、R1209 §§4–6 的同一 low RC 与有限 framing；
R1477 §§5–7 的实际 Hasse／KS 与有限 jet；
R1486 同一个 E0／physical h；
R1546、R1555 的实际 SS/CM/cusp 极界；
R1567 的真实 critical 与 same-reference 读取。
O1 已独核 (1571.8–9) 的全部源常数；O2 独核内部 p 次帧窗、
∞ 次数、good CM 的裸 −9、两次 1/3、及 (1571.18) 两号。
全文是纸面证明，没有运行数学程序。


**root 复核。** 逐式核对原 $E_0$ 的两个常数、SS 的 $p$ 次帧及极阶、$B=0$ 与三个升点的 $1/3$、真实无穷界、CM 裸 $-9$ 与第二个 $1/3$、新增 Vandermonde 系数 $4$ 和两个 actual critical 差；并将 (1571.15) 明确限定为足够有限窗。原 $\mathcal H_S$ 仅为 RC 的辅助原函数，不替换实际 $\Omega$，未将这个部分等式称作完整 fixed-P 行或原题排除。
