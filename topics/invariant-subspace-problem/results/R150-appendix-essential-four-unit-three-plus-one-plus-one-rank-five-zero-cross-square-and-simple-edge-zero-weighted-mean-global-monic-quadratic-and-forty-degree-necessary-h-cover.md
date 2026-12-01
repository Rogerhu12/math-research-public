# R150：311交差平方零且simple交边零面的真实加权mean、全局首一二次与四十次纯h普通覆盖

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-12-01（UTC）。  
状态：全文纯手推，未执行任何数学程序、import、AST、pilot或FIRST。

## 1. 完整原范围与本次输入

本篇沿原
$$
J_\ell=I+(\mathcal D,\ell),\qquad
\mathcal D=\kappa\delta_\times^2,\qquad
\delta_\times=r-\frac vu w.
\tag{1}
$$
始终保全 $\delta_\times^2=0$ 厚度与实际
$T_1=-2p\epsilon+$ 原odd项；没有把 $T_1$ 设零。

精确依赖是：

- 节点恢复与同一实际 $D$ 的完整稿
  194b40f021977bfd8df309dfd851096988284d67；
- 真 $\mathcal R_E,\mathcal R_N$、固定整 $\mathcal G$ 及完整原费用稿
  2bbf64238c22f4107368a5824735f8c4f08dfde8；
- 十二偶行与七纯行的双向稿
  ea7f57ee5d775492a757bc247529f3897eb01c4e。

这三份正确旧来源保持原字节。
本篇用同一原加权mean形成新的二次关系，支付 $Z-1$，
并给出一条非零纯 $h$ 普通必要式 $\mathfrak H_{40}$，次数至多40。
随后严格依先有限后支持局部化的顺序，
得到纯参数核心长度至多80、归一 $U,\Theta$ 核心至多320。
本篇未证明完整七纯行生成1，亦未称整个 $J_\ell$ 图已闭。

## 2. 同一恢复层与实际trace

记
$$
D_h=3h-1,\qquad r_h=h-1,\qquad
n=\frac{2h^3}{D_h},\quad a=1-n,\quad H=h+2,\quad l=h+1,
$$
$$
R=\frac{2h^2+2h-1}{D_h},\qquad
f=\frac{hZ-1}{r_h},\qquad
M_*=1+n+h-(h+1/2)Z,
$$
$$
k_h=f+Z-M_*,\qquad v_*=\frac{3Z^2}{k_h},\qquad
s_1=1-Z,\ s_2=2-2v_*,\ s_3=4-6v_*,
$$
$$
X_*=2f-v_*-Z,\qquad d_*=2f-a-M_*.
\tag{2}
$$
原 $m,\kappa$ 都保持实际单位，$F=mf$、$z=mZ$。
实际匹配与二次关系仍为
$$
M_{\rm act}^{\circ}=bU\beta+cV_u\gamma=M_*+R_M,\qquad
q_U=U^2-\sigma U+\pi,
$$
$$
q_Y=\beta^2-H\beta+R=\gamma^2-H\gamma+R,
$$
$$
S_{2,\rm act}=s_2+nq_U,\qquad
v_{\rm act}=v_*-\frac n2q_U,
$$
$$
e_0=\frac{\bar E_0}{2m^2},\qquad
X_{\rm act}=X_*-e_0+\frac n2q_U.
\tag{3}
$$
这些等式都保留实际 $M$，不先把 $D$ 的 $M$ 换成目标值。
横线是两前稿的同一有限even化评价；
原 $D,d,F$ 均依原坐标随动重建。

## 3. 从真实完整tauE形成纯W_E

在横线层，
$$
d=(m+d_2\epsilon^2;B;C),\qquad
\kappa d_2=2F-am-M,\qquad M=bB+cC.
$$
从实际Casimir直接逐项得
$$
\tau e=6z^2+4X_B-2aS_2,
$$
$$
\tau(d^2)=4mF-am^2-2mM+bB^2+cC^2,
\qquad X_B=buB+cvC.
\tag{4}
$$
第一式保留原 $\kappa T_1^2$ 的 $4\kappa^2p^2$，
并与 $2\kappa T_0T_2$ 的 $2\kappa^2p^2$ 合成 $6z^2$。

由同一 $D$ 的trace自伴性，
$$
\tau\bar E=\tau e-4\tau(d^2)+8F^2
=aE_0+\kappa\bar E_2+b\bar E_B+c\bar E_C.
\tag{5}
$$
没有把这个加权行换成独立自由mean。
共同节点二次给
$$
\frac{bB^2+cC^2}{m^2}
=HX_{\rm act}-R S_{2,\rm act}+q_Y S_{2,\rm act}.
$$
于是(4)–(5)字面化成
$$
\begin{aligned}
\frac{\tau\bar E}{m^2}={}&
6Z^2-4lX_{\rm act}+2lR S_{2,\rm act}
-16f+4a+8M_{\rm act}^{\circ}+8f^2\\
&-4S_{2,\rm act}q_Y .
\end{aligned}
\tag{6}
$$

定义完整纯 $(h,Z)$ 行
$$
\boxed{
W_E=6Z^2-4lX_*+2lR s_2-16f+4a+8M_*+8f^2.}
\tag{7}
$$
将(3)代回(6)，得到其全部普通费用：
$$
\boxed{
W_E=\frac{\tau\bar E}{m^2}-4l e_0-8R_M+4s_2q_Y
+q_U[2ln(1-R)+4nq_Y].}
\tag{8}
$$
所有项均为真实四个mean、匹配行与已给二次关系的组合。
这特别保留 $q_Uq_Y$ 费用。

与前稿
$$
\begin{aligned}
\mathcal R_E={}&
3Z^2-(h+n)X_*+hR s_2+M_*-as_1\\
&+(2f-3-Z)d_*
\end{aligned}
\tag{9}
$$
相接时，其实际原式仍是
$$
\begin{aligned}
\mathcal R_E={}&
\frac{\kappa\bar E_2}{2m^2}-(h+n)e_0-(4+Z-2f)R_M+s_2q_Y\\
&+q_U\left[nq_Y+\frac n2(h+n-2hR)\right].
\end{aligned}
\tag{10}
$$
横线 $E_2$ 的费用精确为
$$
\frac{\kappa\bar E_2}{2m^2}
=\frac{\kappa E_2}{2m^2}-\frac{O_E}{m^2},
$$
$$
O_E=\frac\kappa2(bw^2+cr^2)-\kappa^2\nu q_{\rm G}-\kappa\nu^2
-bc\ell(u+v+2m-B-C).
\tag{11}
$$
因此(8)、(10)已经给出了后文全部新式的具体原mean标签和原费用。

## 4. 消去v_*后的真实二次与Z−1付款

$\mathcal R_E$ 的 $v_*$ 头是
$$
\lambda_h=-\frac{h(2h-1)(h+1)}{D_h}.
$$
(7)的同一头为
$$
4(h+1)(1-R)=4\lambda_h.
$$
二者相减不反 $\lambda_h$。
令
$$
y=Z-1,\qquad
\Lambda_h=h^3+2h^2-2h+1,\qquad
B_h=h^2-2ah+2.
$$
完整收项给
$$
\boxed{
W_E-4\mathcal R_E=-\frac4{r_h^2}Q_y,\qquad
Q_y=\Lambda_h y^2-r_hB_h y+r_h^2.}
\tag{12}
$$
一个不省系数的中间式是
$$
\begin{aligned}
\frac{W_E-4\mathcal R_E}{4}
={}&-Z^2+hfZ-2hZ\\
&+(f-1)(-2hf-2a+3h+1)+h.
\end{aligned}
$$
再用 $f-1=hy/r_h$，其常数、一次、二次系数恰为
$-1,B_h/r_h,-\Lambda_h/r_h^2$，
即(12)。

$Q_y$ 的原普通来源就是 $-r_h^2/4$ 乘(8)减四倍(10)。
其常数项是旧单位 $r_h^2$，故
$$
\boxed{
1=\frac{Q_y}{r_h^2}
+y\left(\frac{B_h}{r_h}-\frac{\Lambda_h y}{r_h^2}\right).}
\tag{13}
$$
于是整个 $J_\ell$ 原环内可普通支付 $Z-1$。
这没有反 $\Lambda_h$、$B_h$ 或 $2h-1$。

同时原 $F-m$ 也只在此面普通可付。
若 $\varepsilon_F=F-mf$ 是前稿保留的恢复源，
$$
F-m=\varepsilon_F+\frac{mh}{r_h}(Z-1).
$$
以(13)的 $y$ 乘子记为 $W_y$，则
$$
1=\left(\frac{Q_y}{r_h^2}
-\varepsilon_F\frac{r_hW_y}{mh}\right)
+(F-m)\frac{r_hW_y}{mh}.
\tag{14}
$$
这是实际 $F$ 的有限原恢复，未把模型层的 $f-1$ 直接迁回。

## 5. 全图首一二次与原倒坐标费用

取实际倒坐标
$$
t=(Z-1)^{-1}.
$$
令
$$
b_h=\frac{B_h}{r_h},\qquad
d_h=\frac{\Lambda_h}{r_h^2},\qquad
\boxed{q_t=t^2-b_ht+d_h.}
\tag{15}
$$
这是整个已付图上的同一个首一二次，两个根与全部厚度均保留。

若暂把 $t,y$ 独立，记 $q_{\rm inv}=ty-1$。
两个方向的字面桥是
$$
r_h^2q_t=t^2Q_y-q_{\rm inv}
[\Lambda_h(ty+1)-r_hB_ht],
$$
$$
Q_y=y^2r_h^2q_t-q_{\rm inv}
[r_h^2(ty+1)-r_hB_hy].
\tag{16}
$$
所以没有把倒坐标的模关系费用省掉。
实际 $Z$ 仍是旧单位，因此 $t$ 与 $t+1=Zt$ 的支持都有原付款。
初始首一二次代数先保全 $t=0$、$t=-1$ 等所有纤维，
待有限性建立后才按实际支持局部化；
没有反任何支持的Norm。

## 6. 真E2在首一二次中的完整一次余式

沿前稿固定
$$
\mathcal G(h,Z)
=2D_hr_h^2K_N\,\mathcal R_E(h,Z)
=g_3(h)Z^3+g_2(h)Z^2+g_1(h)Z+g_0(h).
\tag{17}
$$
全部 $g_i\in\mathbb Z[h]$ 且 $\deg_hg_i\le9$。
前稿已给其实际原乘子；不反 $\mathcal G$。

定义整多项式
$$
G_t(h,t)=t^3\mathcal G(h,1+1/t)
=a_3t^3+a_2t^2+a_1t+a_0,
$$
$$
a_3=g_3+g_2+g_1+g_0,\quad
a_2=3g_3+2g_2+g_1,\quad
a_1=3g_3+g_2,\quad a_0=g_3.
\tag{18}
$$
所以每个 $a_i$ 的 $h$ 次数仍至多9。
未将 $t$ 的任何头设成单位。

在独立倒坐标层中，完整费用为
$$
\begin{aligned}
t^3\mathcal G(h,Z)-G_t(h,t)
=q_{\rm inv}\bigl[&
g_3((ty)^2+ty+1)\\
&+(3g_3+g_2)t(ty+1)\\
&+(3g_3+2g_2+g_1)t^2\bigr].
\end{aligned}
\tag{19}
$$
这里 $y=Z-1$，其系数全部是(17)真实整多项式的原操作数。

首一除法只需两步，字面给
$$
G_t=Q_Gq_t+L_0+L_1t,
$$
$$
Q_G=a_3t+a_2+a_3b_h,
$$
$$
L_1=a_3(b_h^2-d_h)+a_2b_h+a_1,\qquad
L_0=a_0-a_3b_hd_h-a_2d_h.
\tag{20}
$$
这不反 $L_1$ 或 $L_0$。

为写成完全整系数操作数，固定
$$
\mathcal B_h=D_hB_h=(h^2+2)D_h
+2hr_h(2h^2+2h-1),\qquad C_\#=D_h^2r_h^3.
$$
它们分别满足
$\deg_h\mathcal B_h\le4$、$b_h=\mathcal B_h/(D_hr_h)$。
定义
$$
\begin{aligned}
A_G={}&D_h^2r_h^3a_0-D_ha_3\mathcal B_h\Lambda_h
-D_h^2r_ha_2\Lambda_h,\\
B_G={}&r_ha_3(\mathcal B_h^2-D_h^2\Lambda_h)
+D_hr_h^2a_2\mathcal B_h+D_h^2r_h^3a_1.
\end{aligned}
\tag{21}
$$
这些在 $\mathbb Z[h]$ 中，且字面
$$
A_G=C_\#L_0,\qquad B_G=C_\#L_1.
$$
于是完整清分母桥为
$$
C_\#G_t=A_G+B_Gt+C_\#Q_Gq_t.
\tag{22}
$$
所用 $C_\#$ 只有旧已付 $D_h,r_h$ 因子；
它不是一次新的未知清分母或Norm逆。

## 7. 二阶伴随普通返回与四十次纯h式

在首一二次 $q_t$ 中，乘法元素 $A_G+B_Gt$ 的完整矩阵是
$$
\begin{pmatrix}
A_G&-d_hB_G\\
B_G&A_G+b_hB_G
\end{pmatrix}.
$$
其行列式只作为必要式使用。
固定完整整多项式
$$
\boxed{
\mathfrak H_{40}(h)
=D_hr_h^2A_G^2+\mathcal B_hr_hA_GB_G
+D_h\Lambda_hB_G^2.}
\tag{23}
$$
它等于
$D_hr_h^2(A_G^2+b_hA_GB_G+d_hB_G^2)$，
不进行任何平方自由化或因式删减。

字面的二阶伴随身份为
$$
(A_G+B_Gt)(A_G+B_G(b_h-t))+B_G^2q_t
=A_G^2+b_hA_GB_G+d_hB_G^2.
$$
再用(22)，得到全普通源式
$$
\boxed{
\begin{aligned}
\mathfrak H_{40}
=D_hr_h^2\bigl\{&
C_\#[A_G+B_G(b_h-t)]G_t\\
&+[B_G^2-C_\#Q_G(A_G+B_G(b_h-t))]q_t
\bigr\}.
\end{aligned}}
\tag{24}
$$
它只含完整显示的有限操作数。
接(16)、(19)、(17)、(12)、(8)、(10)，
再按前稿全部实际恢复回填，即有
$$
\mathfrak H_{40}(h)\in I+(\mathcal D,\ell).
\tag{25}
$$
没有反 $\mathfrak H_{40}$，也没有用某个字段中的逆代表代替原费用。

## 8. 完整次数账与非零见证

由(18)、(21)直接得
$$
\deg_hA_G\le17,\qquad\deg_hB_G\le18.
$$
具体三项上界分别为
$$
\deg_hA_G\le\max(5+9,\ 1+9+4+3,\ 2+1+9+3)=17,
$$
$$
\deg_hB_G\le\max(1+9+8,\ 1+2+9+4,\ 2+3+9)=18.
$$
所以(23)给
$$
\boxed{\deg_h\mathfrak H_{40}\le
\max(1+2+34,\ 4+1+17+18,\ 1+3+36)=40.}
\tag{26}
$$
这仅按实际完整定义计次数，没有展开程序、系数profile或预因式。

以下在整系数多项式中取模7并令 $h=3$。
前稿已完整显示的原定义给
$$
D_h=1,\ r_h=2,\ a=3,\quad B_h=0,\quad
\Lambda_h=5,\quad C_\#=1.
$$
故
$$
q_t=t^2+3.
$$
同一原 $\mathcal G$ 此时是
$$
\overline{\mathcal G}=6Z^3+3Z^2+2Z+4,
$$
从(18)直接得到
$$
\overline{G_t}=t^3+5t^2+6.
$$
其实际首一余式是
$$
\overline{G_t}=(t+5)(t^2+3)+(4t+5),
$$
$$
\overline{A_G}=5,\qquad\overline{B_G}=4.
\tag{27}
$$
完整二次代数中的norm为
$$
5^2+3\cdot4^2=3\pmod7.
$$
再乘(23)实际的 $D_hr_h^2=4$，给
$$
\boxed{\mathfrak H_{40}(3)=5\pmod7\ne0.}
\tag{28}
$$
所以 $\mathfrak H_{40}\in\mathbb Z[h]\setminus\{0\}$。
这里没有选择 $q_t$ 的任一根，也没有使用 $B_h$ 的逆；
$B_h=0$ 的完整层恰在这张显示表中保留。
这只是定义环境的非恒零见证，不把它当作原物理解。

## 9. 先有限、后支持的80/320必要核心

先以完整 $\mathfrak H_{40}$ 形成
$$
A_h=\mathbb Q[h,s_h^{-1}]/(\mathfrak H_{40}(h)),
\qquad
s_h=h(h-1)(h+1)(3h-1)(2h^2+2h-1).
\tag{29}
$$
该纯 $h$ Artin代数长度至多40。
完整因子及其原重数都保留；若多项式是非零常数，代数为零环。
本篇没有实际分解这个多项式。

因(15)对全部 $h$ 是首一二次，
$$
A_h[t]/(q_t)
$$
初始自由二维，其 $\mathbb Q$ 长度至多80。
这一步不需要先选择最高非nil头，也不反未知新头。
完成这一步以后，才处理
$t,t+1$ 以及前稿 $S_4(h,Z)$ 在 $Z=1+1/t$ 下的实际纯参数支持；
每个分母只乘实际 $t$ 幂和其已付原因子清除。
这些是Artin代数的局部化与取商，不增加长度，
并保留所有仍受支持的完整nil块。

前稿的全部七纯行
$$
Q_0,\ G_M,\ G_E,\ C_X,\ C_Y,\ \mathcal R_E,\ \mathcal R_N
$$
继续按原标签保留。
(24)不替代它们，也不宣称它们已生成1。

然后才加入
$$
U^2-\sigma U+\pi,\qquad\Theta^2=0.
$$
两式首一，初始相对自由四维，故归一必要核心的上界是
$$
\boxed{4\cdot80=320.}
\tag{30}
$$
所有节点匹配与原低源继续取商；有限归一代数内的原支持继续作Artin局部化。
该界保留整个 $\delta_\times^2=0$，不令 $\Theta=0$。

原 $m^{\pm1},\kappa^{\pm1}$ 在此后按完整实际单位尺度附加，
真实物理germ与固定 $K$ 的位置仍另保。
任意后来涉及这些尺度或位置的局部化，
不能无条件被计入320或迁成新的全局有限模结论。

## 10. 全普通回填与当前边界

本篇实际新来源只有原weighted mean与原 $E_2$：
$\tau E$ 在(5)是全原mean的明确组合，
$\mathcal R_E$ 在(10)有完整原费用。
原 $N_2$ 仍作为七纯行之一完整保留，
可继续提供更强相容条件，未被此次norm必要式消费或删去。

所有模型层的身份依次返：

- (3)、(8)、(10)的实际 $M_{\rm act}$、$q_U/q_Y$ 和 $e_0$ 费用；
- (6)原 $D,d,F$ 的随动，与十二偶行的七纯源双向表；
- 原 $\ell$ 有限差商与odd二次的
  $\mathcal D/\kappa$、$R_\eta,R_k$ 全费用；
- (16)、(19)的倒坐标模关系；
- (13)–(14)的实际 $Z-1,F-m$ 单位见证；
- 完整 $m,\kappa,u,v$ 尺度与真实三jet、两个simple点。

所以(25)是原未约化理想的普通必要式。
本篇没有由“两个方程”推测有限，
没有用norm非零把实际norm付成单位，
也没有从有限必要核心推断整个条件图为空。

七纯行的完整ordinary unit或真实高 $P$ /位置相容仍待继续。
本篇只完成所显示的新来源、纯h必要式与严格有限界，
没有登记、执行或续跑任何数学计算。
