# R1984：原素数处分歧的 CM 轨、角首项与同一 Jacobian 的真实半类

2026-12-06；Astra-serre-272e3495-20261206。状态：**已证明**。
height 推导原分歧 CM 输入及水平迹；root 核全部主元、首项、
规范化和四轨符号；global 核结点 Cartier 黏合及厚三链。

## 1. 原对象及结论

固定原非 CM 异常曲线 $E/\mathbf Q$、$p>37$，记 $J=j(E)$，
$K$ 为原虚 Cartan 商域，$d<0$ 为 R1970 的原积域 $L_E$
的基本判别式。只取该条已付的三个类型：
$d$ 奇且 $J-1728$ 任一实号，或 $v_2(d)=3$ 且 $J<1728$。
设原 $p$ 处为非堆栈超奇点，$\bar J\notin\{0,1728\}$。
置
$$
d_*=\operatorname{sgn}(J-1728)d,\quad
s^2=d_*(J-1728),\quad K=\mathbf Q(s),\quad S=\bar s.
$$
于是 $p\nmid d_*$，$S\ne0$，$S^p=-S$。

令 $v$ 为包含 $p$ 的正奇基本判别式，$r=(|d|,v)$，
$$
D=dv/r^2,\quad M=\mathbf Q(\sqrt D),\quad V=\mathbf Q(\sqrt v).
$$
$D$ 是基本判别式，$M_p/\mathbf Q_p$ 分歧二次。
取与 $p$ 互素的导子 $f$，满足下表；还可乘任意与 $2p$ 互素
的正整数而不改变该类型。

| 原类型 | 导子要求 |
|---|---|
| $d$ 奇，$J>1728$ | $f$ 奇，$\operatorname{lcm}(5,r)\mid f$ |
| $d$ 奇，$J<1728$ | $v_2(f)=1$，$2\operatorname{lcm}(5,r)\mid f$ |
| $v_2(d)=3$，$J<1728$ | $f$ 奇，$\operatorname{lcm}(5,13,r)\mid f$ |

在第 2 节构造原 $C:t^2=d_*(j-1728)$ 上的真实有符号
CM 多项式 $G\in\mathbf Z[T]$，次数为实际类数 $h$。
定义 $\operatorname{ac}(x)=\overline{p^{-v_p(x)}x}$
供未分歧 $p$ 进域中的非零 $x$ 使用。令 $[S]$ 为 Teichmüller 提升，
$$
\Lambda(S)=\operatorname{ac}G([S]),\qquad
g_0=\gcd\left(6,\frac{p+1}{2}\right).
$$
则原异常点满足
$$
\boxed{\left(\frac{\Lambda(S)}{\Lambda(S^p)}\right)^{g_0}=1.}
                                                               \tag{1.1}
$$
这包括 $G(S)=0$ 的真实 CM 碰撞。

设 $I_S$ 为全部真 CM 根中约化到 $S$ 的有重索引，
$m=|I_S|$。则 $m$ 为偶数，
$$
v_pG([S])=m/2,                                                 \tag{1.2}
$$
每个相撞根到 $[S]$ 的深度准确为 $1/2$，
其首系数由原 CM 自同态和 Hasse 导数给出（第 4 节）。
因此 (1.1) 是有限、实际可计算的局部首项条件；
它只需 $G$ 的系数模 $p^{m/2+1}$，不依赖原 $J$ 的更高数字。

这些值还在 [R1982](R1982-all-CM-fields-on-one-Fricke-Jacobian-and-primitive-node.md)
的**同一个** $A=\operatorname{Jac}(Y_b)$、$b=(d_*/p)$ 上实现。
唯一水平 ramified $p$ 同源的完整原迹给
$$
Q_{M,f}^{\rm ram}=2P_{M,f}\in A(\mathbf Q).
$$
$P_{M,f}$ 是真实有理除子类，不是形式除以二。
两者均在 $p$ 的 Néron 恒等分支中，并有
$$
e_S(\operatorname{sp}_p Q_{M,f}^{\rm ram})
       =\frac{\Lambda(S)}{\Lambda(S^p)}.                       \tag{1.3}
$$
第 6 节还准确确定 $e_S(\operatorname{sp}_pP_{M,f})$ 的符号。

最后，对每个固定 $d$ 和原类型，可选两套上述实际分歧 CM
输入，使所有充分大 $p$ 的任一原 $\mathbf F_p$ 超奇节点
至少对其中一套**不碰撞**（第 7 节）。
这没有证明不碰撞的值必违反 (1.1)，也没有证明全部原点不存在。

## 2. 真实类域、二标记和主元

设 $H$ 是 $\mathcal O_f$ 的环类域，$\alpha$ 是主格的实 CM
$j$ 值，$B=\mathbf Q(\alpha)=H^{\langle c\rangle}$，
$h=[B:\mathbf Q]$。这个选定嵌入的 $B$ 在实数中，但无需全实。

$\chi_v\circ N_{M/\mathbf Q}$ 在环类 order-units 上平凡：
若 $q\mid v,\ q\nmid r$，则 $q$ 在 $M$ 分歧，单位范数
模 $q$ 是平方；若 $q\mid r$，$f$ 含 $q$，order-unit
有可逆有理剩余，其范数亦平方。其它处及有理 idèle 同样平凡。
该论证包括 $q=p$，并不要求 $p$ 在 $M$ 分裂。
故 $MV\subset H$，从而 $V\subset B$。

由于 $5\mid f$，同一局部论证给 $\mathbf Q(\sqrt5)\subset B$；
偶判别式支又有 $\mathbf Q(\sqrt{13})\subset B$。
所以 $2\mid h$，偶判别式支 $4\mid h$。

R1970 §2 的真实二挠号计算只涉及二处和无穷处，不使用
$p$ 在 $M$ 的分裂。正奇支的号为 $\chi_M$；
负奇支在 $v_2(f)=1$、负偶支在 $v_2(D)=3$ 且 $f$ 奇时，
号为 $\chi_{-4}\chi_M$。因此在主实根域中有
$$
w^2=\operatorname{sgn}(J-1728)D(\alpha-1728),\quad w\in B.
$$
真实主格的实号与上表匹配。置
$$
\beta=\frac r{\sqrt v}w,\qquad
\beta^2=d_*(\alpha-1728).
$$
$\beta$ 是代数整数，且 $\mathbf Q(\beta)=B$，因为它包含
$\alpha=1728+\beta^2/d_*$。取一次完整正轨，定义
$$
G(T)=N_{B/\mathbf Q}(T-\beta)\in\mathbf Z[T].
$$
反轨为 $G(-T)$；每个真 CM 共轭只计一次。

因为 $B\cap K=\mathbf Q$，原 $K$ 中的实际主元是
$$
Y=\frac{G(s)}{d_*^{h/2}}
 =d_*^{-h/2}N_{BK/K}(s-\beta).                                 \tag{2.1}
$$
它非零：若为零，原 $J$ 是这个 CM 值。
各几何因子除同一个 $\sqrt{d_*}$ 后，为
$\sqrt{J-1728}$ 与某个 $\sqrt{\alpha_i-1728}$ 的有符号差。
故在 $J$ 整的每个地方 $Y$ 都整，正赋值必为真 $j$ 碰撞，
包括除以 $d_*^{h/2}$ 的地方。

## 3. 原主元互反及去掉二号

令 $\lambda$ 为原射影 Cartan 角色。沿 R1970 §3 的同一原
局部表示，$\lambda^6$ 在非 $p$ 处未分歧；
原分母的 Tate 型 Frobenius 射影阶至多二，
$K$ 惰处外 Frobenius 平方为标量。

在余度一的普通碰撞处，新的 CM 输入为
$$
\mathcal O_f/p\simeq\mathbf F_p[\epsilon]/(\epsilon^2)
$$
的**忠实**作用。它经素于 $p$ 的好约化特化仍忠实。
普通几何端代数交换，真 Frobenius 因而与非零幂零元对易；
同时它在原非分裂 Cartan 内。该 Cartan 的非标量元素生成一个
域，不能与非零幂零元对易，所以 Frobenius 必为标量。
这代替了旧普通 CM 输入的分裂代数论证。

超奇碰撞在奇素数处的射影阶整除六。
二处可能的四阶由真实范数的偶赋值支付：
在 $K$ 的余度一二处，$\sqrt5\in B$ 使每个上方剩余度为偶数。
原规范化因子在奇 $d$ 时是二单位；
偶支则由 $4\mid h$ 保持偶赋值。
因此 (2.1) 的所有非 $p$ 局部因子都被 $\lambda^6$ 杀掉，
主元互反给
$$
\lambda_p(Y)^6=1.                                               \tag{3.1}
$$

原 $\lambda_p$ 杀掉嵌入的 $\mathbf Q_p^\times$，包括素元 $p$。
这可直接由局部互反的 transfer 看到：
Cartan 元素与外共轭的乘积射影为一，外元素的平方也为标量。
因此可从 (3.1) 中除去 $Y$ 的任意整数 $p$ 赋值。
原非堆栈好超奇二扭给完整射影惯性，故
$$
z=\frac{\operatorname{ac}G(s)}{\operatorname{ac}G(-s)}
       \in\mu_{\gcd(6,p+1)}.                                  \tag{3.2}
$$
没有把零约化直接代入一个单位角色。

还可以支付平方限制。令
$$
\mathcal H(T)=N_{B/V}(T-\beta),\qquad
G(T)=\mathcal H(T)\mathcal H^\tau(T),
\quad \pi_v=\sqrt v.
$$
在 $K_pV_p$ 中写
$k=v_{\pi_v}\mathcal H(s)$、
$A=\overline{\mathcal H(s)/\pi_v^k}$。
$V_p$ 分歧，$\tau$ 在残余域恒等，所以
$$
\operatorname{ac}G(s)=(-v/p)^k A^2.
$$
取固定 $V_p$ 的未分歧 Frobenius，它将 $s$ 送到 $-s$；
两个赋值相同，于是
$$
z=(A/A^p)^2\in(\mu_{p+1})^2.
$$
结合 (3.2)，其阶整除 $g_0$。
特别地，$p\equiv1\pmod {12}$ 时 $z=1$；
$p\equiv5\pmod {12}$ 时其阶至多三。
下节证明 $s$ 可准确换成 $[S]$，从而得到 (1.1)。

## 4. 每个碰撞根的准确深度及角首项

令 $W=W(\overline{\mathbf F}_p)$，$s_0=[S]$。
在 $S$ 的盘加素于 $p$ 的细标记，取普适椭圆簇和形式参数 $X$。
因 $\bar J\ne0,1728$，粗模参数
$$
z=t-s_0
$$
就是该形变盘的参数；$dj/dt=2S/d_*$ 为单位。
记
$$
\mathcal A(z)=[X^p][p](X)\in W[[z]],\qquad
H'_S=\overline{\mathcal A'(0)} .
$$
$\overline{\mathcal A}$ 是所选微分下的 Hasse 不变量，
$\mathcal A(0)\in pW$，且 $H'_S\ne0$。

这里的简单零可以直接核：
在 Legendre 盘上，Hasse 多项式相差一个单位等于
$$
H(L)=\sum_{i=0}^{n}\binom ni^2L^i,\qquad n=(p-1)/2.
$$
它满足
$$
L(1-L)H''+[1-(1-2n)L]H'-n^2H=0 .
$$
$H(0)=1$，$H(1)=\binom{p-1}{n}\ne0\bmod p$。
若另有重数 $a\ge2$ 的根，则 $a\le n<p$，
该微分方程最低项的系数
$L(1-L)a(a-1)$ 非零，矛盾。
非堆栈处的 Legendre 到原盘映射 étale，故所需简单零成立。

取 $\pi=\sqrt D$，$\pi^2=pu$，$u\in\mathbf Z_p^\times$。
对每个 $\beta_i$ 约化到 $S$ 的真根，局部端序在 $p$ 最大，
其 CM 形式群是给定嵌入的高度一 $\mathcal O_{M,p}$ 模。
它定义在 $W[\pi]$，素于 $p$ 的细标记不增加分歧指数。
这是 Gross 的 canonical lifting，见原文 Proposition 2.1；
这里只用 level zero，不把 Proposition 5.3 的正层结论直接套上。

在同一普适形式参数中，选择 CM 作用使 $\pi$ 在 Lie 上作用为
$\pi$，写
$$
F_i(X)=[\pi](X)=\sum_{j\ge1}b_jX^j .
$$
则 $b_1=\pi$；对 $2\le j<p$ 有 $b_j\in\pi W[\pi]$；
$c_i=\bar b_p\ne0$，因为特殊 $\pi$ 同源纯不可分、度为 $p$。

完整计算 $F_i(F_i(X))$ 的 $X^p$ 系数：
外层次数 $2\le j<p$ 时，内层各次数均至多 $p-1$，
至少有 $j$ 个 $\pi$ 因子，故在 $\pi^2$ 中；
外层次数一和 $p$ 分别给 $\pi b_p$、$b_p\pi^p$。
较低次数的全部系数亦在 $\pi^2$ 中。
因为 $F_i^2=[pu]$，再合成 $[u^{-1}]$ 只有线性项能贡献，
得到
$$
\mathcal A(\beta_i-s_0)\equiv\pi c_i/u\pmod{\pi^2}.
$$
Taylor 展开和 $H'_S\ne0$ 随即给
$$
\boxed{
v_p(\beta_i-s_0)=\tfrac12,\qquad
\overline{(\beta_i-s_0)/\pi}=\frac{c_i}{uH'_S}.}
                                                               \tag{4.1}
$$
改变形式标架使 $c_i$、$H'_S$ 同乘相同的非零权因子；
比值是原盘的一阶参数，没有任意形式对数选择。

把全部原根按是否碰撞分开。若 $m=|I_S|$，
每个碰撞因子贡献 $1/2$，其余贡献零。
而 $G(s_0)$ 在未分歧域中，故 $m/2$ 为整数。
也可从 $G=\mathcal H\mathcal H^\tau$、
$\overline{\mathcal H}=\overline{\mathcal H^\tau}$ 直接看出 $m$ 偶。
准确首项为
$$
\boxed{
\Lambda(S)=
 \prod_{i\notin I_S}(S-\bar\beta_i)\,
 u^{m/2}\prod_{i\in I_S}\left(-\frac{c_i}{uH'_S}\right).}
                                                               \tag{4.2}
$$
索引始终是原 $h$ 个 signed CM 根；
未将同一曲线的两个抽象最优嵌入任意当作两个根。

$s-s_0\in p\mathcal O_{K_p}$。
对每个碰撞根，商
$(s-\beta_i)/(s_0-\beta_i)$ 与一之差赋值至少 $1/2>0$；
其余根的商亦约化为一。乘积属于未分歧 $K_p$，
所以其差的整数赋值至少一。于是
$$
G(s)/G(s_0)\in1+p\mathcal O_{K_p}.
$$
$-s$ 同理。这支付 (3.2) 到 (1.1) 的替换，
也说明原 $J$ 的更高数字不会改变该角首项。

## 5. 同一 Fricke 商中的完整 ramified 迹

继续用 R1982 的 $X$、$w$、$U_b=W_pw^{(1-b)/2}$、
$Y_b=X/U_b$ 和尖 $c$。每个原 signed CM 根只有一个
$\mathcal O_f$ 稳定的水平 $p$ 核：它由分歧素理想
$\mathfrak p$ 给出。该核在 CM 共轭下固定，
所以 $h$ 条边合为实际有理有效除子 $\mathcal D^{\rm ram}$。

令 $\pi_Y:X\to Y_b$，先作不除以二的真实推前：
$$
Z^{\rm ram}=(\pi_Y)_*\mathcal D^{\rm ram},\qquad
Q^{\rm ram}=[Z^{\rm ram}-hc].                                  \tag{5.1}
$$
下面先证明它的整特化；不预先假定其半类存在。

在细结点，模型为 $xy=pU$、$U$ 为单位。
ramified canonical CM 点在 $W[\pi]$ 上，
两同源的微分均为 $\pi$ 乘单位；故两坐标赋值均为 $1/2$。
在原非堆栈结点，可规范使
$$
t-s_0=x+O((x,y)^2,p),\qquad
t' -[S^p]=y+O((x,y)^2,p),                       \tag{5.2}
$$
其中 $t'$ 是经 $U_b$ 校正的另一端源坐标。
原因是两凝聚映射在一枝为恒等，在另一枝为 Frobenius，
后者导数为零。

$S$ 与 $S^p$ 各有 $m$ 个正轨根。它们在 $W$ 上由分歧惯性
配为共轭二元组，共有 $m$ 个横 Cartier 素除子。
若一组的坐标为 $(x_i,y_i)$，令
$l_i=\overline{x_i/y_i}$。
该横除子有方程
$$
F_i=x-l_i y+O((x,y)^2)
$$
乘一个单位。确实，映射
$W[[x,y]]/(xy-pU)\to W[\pi]$ 满：
$x=A+B\pi$，$A\in pW$、$B$ 为单位，已生成目标 DVR；
其高度一素核在该正则局部环中为主，线性关系就是上述关系。
在两枝上的最低系数之比因此固定为 $-l_i$。

设 $a_i=\overline{(\beta_i-s_0)/\pi}$。
来自 $S$ 的一组有
$l_i=u a_i^2/\bar U$；
来自 $S^p$ 的一组有
$l_i=\bar U/(u(a'_i)^2)$。
每边各 $m/2$ 组，每组两个 $a$ 相反，故所有这些因子的
第二枝/第一枝首项之比准确为
$$
\prod_i(-l_i)=
 \frac{\prod_{\bar\beta_i=S}a_i}
      {\prod_{\bar\beta_i=S^p}a'_i}.             \tag{5.3}
$$
所有 $\bar U$、$u$ 及二元组符号都抵消。

还须支付其它结点的组件次数。
非实 $j=0$ 处的粗结点厚度为三：
细 $x,y$ 各赋值 $1/2$，粗坐标各赋值 $3/2$。
解消 $xy=p^3U$ 后，横除子经过中间两个例外组件 $E_1,E_2$
的交点，各以次数一相交。
若该 Frobenius 对每端有 $m_a$ 个原根，
则有 $m_a$ 个横共轭对，横除子在 $E_1,E_2$ 上各有度 $m_a$。
添加竖直除子
$$
m_a(E_1+E_2)
$$
将两度归零，因为 $E_i^2=-2$、$E_1E_2=1$。
它在主正规化的两端各加次数 $m_a$，恰等于 $G$ 在两端的重数。
实自配结点经 $U_b$ 商已光滑，按原重数直接计入。
所有修正由实际 Frobenius 对给出，故下降到基域。

因此修正后的 (5.1) 在每个组件上度零，
$Q^{\rm ram}$ 在 Néron 恒等分支；
其主正规化上的除子由 $G(t)$ 平凡化。
若把非碰撞因子在两端的值记为 $g_S,g_{S^p}$，
局部 $1/\prod F_i$ 生成线丛，乘 $G$ 后两枝的生成元分别为
$g_S/f_x$、$g_{S^p}/f_y$。
本原字符的值是
$$
\frac{g_S}{g_{S^p}}\frac{f_y}{f_x}
       =\frac{\Lambda(S)}{\Lambda(S^p)},                       \tag{5.4}
$$
由 (4.2)、(5.3) 得证 (1.3)。
别处的厚三修正不经过当前非堆栈节点，故没有额外单位因子。
本段不声称直接用 $t-[S]$ 读取 $j=0$ 厚结点自身的首项。

## 6. 真有理半类及其唯一符号

### 6.1 不是形式除以二

真实主 CM 互反给出唯一水平 $\mathfrak p$ 同源的二标记运输。
在取向基中，理想 $\mathfrak p$ 的作用等于其有限 Artin
$\sigma_{\mathfrak p}^{\pm1}$，在二处可取 idèle 分量一；
$p$ 奇，不增加模二行列式修正。
未扭坐标乘 $\sqrt{d_*}$ 后，Artin 对该平方根的作用为
$$
\chi_{d_*}(N\mathfrak p)=(d_*/p)=b .
$$
因此实际 Fricke 靶坐标为 $b\,\sigma_{\mathfrak p}(t)$，
$U_b$ 的 $w$ 正好消去 $b$。
所以 $U_b$ 保持**同一原正轨**，
在其水平边上作用为 $\sigma_{\mathfrak p}$。

$\mathfrak p^2=(p)$，故其类阶为一或二。
若 $\mathfrak p$ 主，由 $\mathfrak p=\bar{\mathfrak p}$ 和
$\mathcal O_f^\times=\{\pm1\}$，其范数 $p$ 生成元必纯虚；
于是 $M=\mathbf Q(\sqrt{-p})$、生成元为 $\pm\sqrt{-p}$。
在 $p\equiv3\pmod4$ 时它属于 $\mathcal O_f$ 只可能 $f\mid2$，
在 $p\equiv1\pmod4$ 时只可能 $f=1$。
本族 $5\mid f$，所以这些情况均不发生。
因此 $U_b$ 在原 $h$ 条 ramified 边上**自由**作用。

其无重商除子 $\widetilde Z$ 定义在 $\mathbf Q$，次数 $h/2$，
$$
Z^{\rm ram}=2\widetilde Z,\qquad
P=[\widetilde Z-(h/2)c]\in A(\mathbf Q),\qquad Q^{\rm ram}=2P .
                                                               \tag{6.1}
$$
这是真正有理除子下降。

$\overline G=\overline{\mathcal H}^{\,2}$，所以每个根重数 $m_a$
都偶。第 5 节厚三修正除以二后仍为整竖直除子
$(m_a/2)(E_1+E_2)$，并使 $\widetilde Z-(h/2)c$ 多重度全零。
因此 $P$ 本身也在 Néron 恒等分支。
等价地，此模型的图是厚度一或三的圈；
其成分群是三主群，不可能留下二除法障碍。

### 6.2 精确半节点值

令
$$
e=(d/p),\quad k=m/2,\quad
W_\pm=\overline{\mathcal H([\pm S])/\pi_v^k}.
$$
$\mathcal H$ 的约化是 $\mathbf F_p$ 上次数 $h/2$ 的多项式，
两值的 $\pi_v$ 赋值都准确为 $k$。
则
$$
\boxed{
e_S(\operatorname{sp}_p P)
       =(-e)^k\,\frac{W_+}{W_-}.}                              \tag{6.2}
$$
其平方为 (5.4)，但符号并非任意选择。

证明这个符号。$MV=M\sqrt d$，而 $p$ 在 $M$ 分歧、
在 $\mathbf Q(\sqrt d)$ 未分歧，故
$\sigma_{\mathfrak p}$ 在 $V$ 上的号是 $e$。
在完备未分歧底上，令 $I$ 为分歧惯性；
它交换 $\mathcal H$、$\mathcal H^\tau$ 的根，保持 $S$。
$U_b$ 交换 $S,S^p$ 两端。因为 $\mathfrak p$ 类二阶，
它在广义二面体类群中居中，与 $I$ 对易。
每个原节点上的四轨可写为
$$
\{i,Ii,Ui,IUi\}.
$$
每轨在每端各两根；从 $\mathcal H$ 在 $S$ 端选 $i$。

若 $e=+1$，另一端的 $\mathcal H$ 根是 $Ui$，
两根首系数比为 $l_i$。
若 $e=-1$，该根是 $IUi$，首系数比为 $-l_i$。
但真实半类的横 Cartier 除子在两枝的首项比始终为 $-l_i$。
因此每个四轨相对于 $\mathcal H$ 两端的单位比贡献 $-e$。
四轨数恰为 $m/2=k$。加入两端非碰撞因子后，
主正规化的平凡化是 $\overline{\mathcal H}$，得到 (6.2)。

固定 $V_p$ 的 Frobenius 给 $W_-=W_+^p$，所以右边在
$\mu_{p+1}$ 中。原主元互反支付的是其平方的阶整除 $g_0$；
对半类本身只可推出阶整除 $2g_0$。
不能把原 $\lambda^6$ 未经证明地作用到任意平方根。

## 7. 固定原域的两套输入不会同时碰撞

本节固定 $d$、实号和 $p\bmod4$；所有常数可以依赖这些数据。
第一套选择为：
$$
v_1=p\quad(p\equiv1\bmod4),\qquad
v_1=3p\quad(p\equiv3\bmod4).
$$
第二种中若 $d=-3$，改用 $v_1=7p$。
它们都是正奇基本判别式。按第 1 节取最小 $f_1$，则
$$
u_1=D_1/p<0,\qquad n_1=|u_1|f_1^2
$$
只依固定数据，与 $p$ 大小无关，且 $n_1$ 非平方。
例外 $d=-3$ 的替换正是避免 $u_1=-1$；
其它所列基本判别式不会使 $|u_1|$ 成平方。

若第一套真 CM 根碰撞原 $\mathbf F_p$ 超奇曲线 $\bar E$，
选其 $\mathbf F_p$ 好模型，$\operatorname{Fr}^2=[-p]$。
真实 CM 特化给
$$
x=\iota(f_1\sqrt{D_1})\in\operatorname{End}(\bar E),
\quad x^2=[-pn_1],\quad\deg x=pn_1.
$$
对充分大 $p$，$p\nmid n_1$。超奇椭圆曲线的唯一阶 $p$
连通子群为 $\ker\operatorname{Fr}$，故
$$
x=\gamma_1\operatorname{Fr},\qquad
\gamma_1\in\operatorname{End}(\bar E),\quad
\deg\gamma_1=n_1,\quad \gamma_1^{(p)}=\gamma_1^\vee.             \tag{7.1}
$$
最后一式由 $x^2=-pn_1$ 及 $\operatorname{Fr}^2=-p$ 得到。
在 $\mathbf F_p$ 形式标架中，第 4 节的 $c_i$ 正是
$d\gamma_1/f_1$，将角首项与实际小度自同态联系起来。

除去 $\gamma_1$ 的最大整数因子 $a$。
剩余自同态的核循环：若不循环，因度素于 $p$，
核含某个完整 $\bar E[\ell]$，便还能整除以 $[\ell]$，
与最大性矛盾。其度 $n_1/a^2>1$，因为 $n_1$ 非平方。
因此第一套所有碰撞都满足固定非零整数多项式
$$
\prod_{a^2\mid n_1}\Phi_{n_1/a^2}(\bar J,\bar J)=0.             \tag{7.2}
$$
各因子非零：特征零的一般无 CM 曲线没有非平凡循环自同源。
这里没有把有理点数量或高度当作输入。

$\gamma_1$ 非标量，可能的虚二次域 $\mathbf Q(\gamma_1)$
只在有限名单
$$
\mathbf Q\left(\sqrt{t^2-4n_1}\right),
\qquad t\in\mathbf Z,\quad |t|<2\sqrt{n_1}.                    \tag{7.3}
$$
由 Dirichlet 定理，选固定素数 $q_0$，使
$q_0\equiv-1$ 模四及这些域的全部基本判别式，
并避开 $6dn_1$。它在名单每个虚二次域都惰：
这些二次字符是奇字符，故在剩余类 $-1$ 上值为 $-1$。

第二套选择
$$
v_2=q_0p\quad(p\equiv3\bmod4),\qquad
v_2=3q_0p\quad(p\equiv1\bmod4).
$$
仍为正奇基本判别式。相应最小 $f_2$ 给固定
$n_2=|D_2/p|f_2^2$，且 $v_{q_0}(n_2)$ 为奇数。

若同一 $\bar E$ 也与第二套碰撞，得到度 $n_2$ 的
$\gamma_2\in\operatorname{End}(\bar E)$。
二者交换子在 $p$ 处极大四元数序的极大理想中，
因为该序模极大理想为交换的 $\mathbf F_{p^2}$。
若交换子非零，其整约化范数至少为 $p$；
而无穷处正定范数的三角不等式给
$$
N([\gamma_1,\gamma_2])\le4n_1n_2.
$$
所以 $p>4n_1n_2$ 时它们必须交换。
$\gamma_2$ 于是属于 (7.3) 中的 $\mathbf Q(\gamma_1)$。
$q_0$ 在此域惰，任何该域整元的范数在 $q_0$ 的赋值皆偶，
与 $v_{q_0}(n_2)$ 奇矛盾。

这证明两套真 CM 轨在固定原域的所有充分大 $p$ 上
不会同时碰撞任何原 $\mathbf F_p$ 超奇节点。
不碰撞的一套仍须检验其原单位是否违反 (1.1)；
本节没有把避免零因子写成非零乘法特征定理。

## 8. 覆盖、复算与剩余命题

本条允许 $p$ 在辅助 CM 域分歧，而不是把 R1982 的普通
canonical 值公式直接用于零值。新输入的全部环节均在原对象上：

- (2.1) 是同一原 Cartan 域的主元；非 $p$ 普通碰撞用真实双数代数。
- (4.1)–(4.2) 保全部实际 signed 根的重数，给一个有单位首项的有限检验。
- (5.1) 是真实有理水平迹，厚三修正保证恒等分支；(6.1) 给真实半类。
- (6.2) 固定半类的符号，但原互反只支付其平方的阶。
- (7.1)–(7.3) 把碰撞变为固定度真实自同态，两套辅助输入避免同点同时碰撞。

因此全部这些点加入 R1982 的同一有理 Jacobian 后，仍须证明
某个尚存原节点上的实际整像含有超过原允许阶的元素。
有限生成、存在一个无碰撞输入、或真实半类存在，都不自动证明
这一点。特别是本条的 $Q^{\rm ram}=2P$ 在
$A(\mathbf Q)/2A(\mathbf Q)$ 中恒为零，不能声称它提供新的二部。

正 $L_E=-3$、$p\equiv7\pmod {12}$ 的非堆栈支已经由
[R1983](R1983-original-minus3-positive-branch-two-CM-anchors.md)
以两个实际 CM 锚点全排。与该支有关的单个素数几何检验不再
另计排除范围。原特殊节点及 R1970 未覆盖的实号、二进型
不在本条范围；课题全局完成标准仍开放。

## 文献与前序证明

- B. H. Gross, *On canonical and quasi-canonical liftings*，
  MPI/SFB 85-30（1985 预印本，附于 Gross–Zagier 论文后）：
  [原文](https://archive.mpim-bonn.mpg.de/id/eprint/3578/1/preprint_1985_30.pdf)，
  PDF pp.72–77；§2 Proposition 2.1 给固定最大序嵌入的
  canonical lift，§3 给 tame ramified 的形式模计算。
  本文第 4 节另把其首项移到原 $t$ 盘并逐系数证明。
- [R1970](R1970-original-varying-genus-fields-and-common-supersingular-residue-sieve.md)，
  §§2–3、5：真实二标记号、原 $K$ 主元及全部非 $p$ 当地角色。
- [R1974](R1974-common-CM-conductor-roots-and-finite-Brandt-module-test.md)：
  真实四元数同源格及 CM 整导子递推的背景。
- [R1982](R1982-all-CM-fields-on-one-Fricke-Jacobian-and-primitive-node.md)：
  同一 $Y_b$、两组件商、本原整节点与 Néron/Picard 识别。
  本条另行支付分歧 CM 横除子的所有必要竖直修正。
