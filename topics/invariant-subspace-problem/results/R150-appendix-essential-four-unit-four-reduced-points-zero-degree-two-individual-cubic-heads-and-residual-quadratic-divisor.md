# R150：degree2 两个真实三次头单位及物理剩余二次零除子

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。本文为完整原条件的纯证明，没有数学程序执行。

## 1. 原分支与本篇增量

保留 essential-four、四个约化单位活动点 $A,B,C,D$ 和孤立零点 $w$ 的同一物理五列，五点两两不同、五列独立。零点恰邻 $A,B$，且已经由原 degree2 权分量及半权分量排除得到

$$
(a_A,a_B,a_C,a_D)=(a,-a,c,d),\qquad c+d=1,
$$

$$
K(w,u_A)=K(w,u_B)=g,\qquad
K(w,u_C)=K(w,u_D)=0.
\tag{1}
$$

这里 $a,c,d,g$ 均为单位。引用以下原结果：

- [degree2 精确权分量](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-weight-components-and-Gram-restrictions.md)；
- [邻点边非零](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-zero-sum-neighbor-edge-nonzero.md)；
- [非邻点边非零](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-nonneighbor-edge-nonzero.md)；
- [原物理三阶接触](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-triple-contact-polar.md)；
- [完整四均值呈示](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-four-mean-and-zero-node-presentation.md)。

令 $s=K(u_A,u_B)$。它以及 $K(u_C,u_D)$、$\delta=d-c$ 已由完整原条件支付为单位。以 $s$ 归一化活动 Gram 项：

$$
G_{AB}=1,\quad G_{CD}=Z,\quad
G_{AC}=p,\ G_{AD}=q,\ G_{BC}=r,\ G_{BD}=t.
$$

设

$$
\alpha=a^2,\qquad \pi=cd,\qquad h=4\alpha-1,\qquad
X=\frac{p+r-q-t}{2},
$$

$$
M=\frac{c(p+r)+d(q+t)}2,\quad
T=a(p-r-q+t),\quad
\mathscr L=X-T-\delta Z,\quad
\mathscr K=M-3\alpha-2\pi Z.
\tag{2}
$$

本篇给出两个新的完整原单位、一个真实二次有限环境及其精确例外：

1. 两个单独的外围三次头 $a(p-r)$、$a(q-t)$ 都为单位。
2. $\mathcal D=q_A-q_B$ 的准确三重零点 $w$ 之外的整个二次零除子，避开所有五个原支撑点；其重根和无穷远全部保留。
3. 在该二次除子上，原最高式给出同点三次关系 $R^3+(\pi\delta/2)V^3=0$。
4. 不能据此将 $V$ 付为全局单位。其非单位例外在每个固定几何纤维中至多为一个约化点，且该点映到活动极式的共同平移点。

这不排除整个 degree2 分支，也不删除任何其余原节点偏导、mean、$H$ 系数或最高系数。

## 2. 真正外围三次偏导给出的普通单位证书

原 $N(w)=0$ 给出

$$
c(p-r)+d(q-t)=3a.
$$

所以两个真实行差为

$$
w_C=3\alpha+dT=a(p-r),\qquad
w_D=3\alpha-cT=a(q-t).
\tag{3}
$$

[原 $\mathscr L=0$ 整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-edge-mean-L-nonzero.md)
第 3 节已经从普通三次矩完整展开两个外围节点偏导，得到整个图 (1) 上的原身份

$$
\begin{aligned}
\mathcal C_C={}&
\frac32w_C[(\mathscr K+d\mathscr L)^2-\pi Z^2]
-\frac{h}{8\alpha}w_C^3-\frac{\pi\delta}{2}Z^3,\\
\mathcal C_D={}&
\frac32w_D[(\mathscr K-c\mathscr L)^2-\pi Z^2]
-\frac{h}{8\alpha}w_D^3+\frac{\pi\delta}{2}Z^3.
\end{aligned}
\tag{4}
$$

这两个式子分别是原普通矩
$\Lambda[(pX_A+rX_B+ZX_D)^3]$ 和
$\Lambda[(qX_A+tX_B+ZX_C)^3]$。
由于 $w$ 不邻 $C,D$，这里没有漏去零点贡献。与未归一的原节点偏导只相差旧单位 $s^3$。

定义

$$
\Theta_C=\frac32[(\mathscr K+d\mathscr L)^2-\pi Z^2]
-\frac{h w_C^2}{8\alpha},
$$

$$
\Theta_D=\frac32[(\mathscr K-c\mathscr L)^2-\pi Z^2]
-\frac{h w_D^2}{8\alpha}.
\tag{5}
$$

不作任何新除法，式 (4) 就是

$$
w_C\Theta_C=\mathcal C_C+\frac{\pi\delta Z^3}{2},\qquad
w_D\Theta_D=\mathcal C_D-\frac{\pi\delta Z^3}{2}.
\tag{6}
$$

因此在完整原商中

$$
\boxed{
w_C^{-1}=\frac{2\Theta_C}{\pi\delta Z^3},\qquad
w_D^{-1}=-\frac{2\Theta_D}{\pi\delta Z^3}.
}
\tag{7}
$$

同样 $\Theta_C,\Theta_D$ 也为单位，其逆由 (6) 直接给出。所有分母仅使用 $\alpha,\pi,\delta,Z$ 和有理常数；没有使用 $w_C,w_D$ 的预设非零性，也没有先反演 $T,\mathscr L,\mathscr K$ 或 $h$。

这是真正原理想中的普通乘法证书，覆盖零面全部厚度。因此也付清

$$
p-r,\qquad q-t
\tag{8}
$$

两个边差。这里的 $r,t$ 是归一化 Gram 项，不是物理曲线参数。

## 3. 保留真实代表的二次零除子

以下回到原物理代表；极式没有随 Gram 归一化而改动。设

$$
q_i(z)=K(u_i,v_{\rm hom}(z)),\qquad
R(z)=K(w,v_{\rm hom}(z)),
$$

$$
\mathcal D=q_A-q_B,\quad
U=\frac{q_A+q_B}{2},\quad
W=cq_C+dq_D,\quad V=q_C-q_D.
\tag{9}
$$

写 $u_i=\gamma_i v_{\rm hom}(i)$ 及 $w=\gamma_w v_{\rm hom}(w)$，其中全部 $\gamma_i,\gamma_w$ 是原代表的非零尺度。以下不把这些尺度任意设为一。这些极式都是原二元五次式。已刊三阶接触定理给出

$$
\operatorname{ord}_w\mathcal D=3,\qquad
\operatorname{ord}_wV=1.
\tag{10}
$$

因而若 $\ell_w$ 是 $w$ 的一次齐次零式，则

$$
\mathcal D=\ell_w^3D_2
\tag{11}
$$

定义一个非零的二元二次式，且 $D_2(w)\ne0$。对家族而言，这个陈述在原点、原帧的标准局部图上成立；更换局部帧只改变单位因子。

其余四点的值直接由原 Gram 给出：

$$
\mathcal D(A)=-s/\gamma_A,\quad
\mathcal D(B)=s/\gamma_B,\quad
\mathcal D(C)=s(p-r)/\gamma_C,\quad
\mathcal D(D)=s(q-t)/\gamma_D.
\tag{12}
$$

式 (7)–(8) 与原 $s$ 单位，使 (12) 全为单位。原五点两两不同，所以 $\ell_w$ 在四活动点也是单位。于是

$$
\boxed{D_2(A),D_2(B),D_2(C),D_2(D),D_2(w)
\text{ 均非零。}}
\tag{13}
$$

在相应标记点及帧的局部坐标环中，(13) 均是已付单位，而非只在一个示例点检验。

因此剩余零除子

$$
\mathscr Z=V(D_2)\subset\mathbb P^1
\tag{14}
$$

是完整的二次除子，避开全部五个原支撑点。它可以是两个不同点，也可以是一个二重点；如果原坐标的无穷远不属于五支撑点，它也可以包含无穷远。本篇不取任一根。

更具体地，局部选择把 $w$ 放到无穷远的射影坐标。因 $D_2(w)$ 为单位，$D_2$ 在其补图上成为真正首一二次式。故在每个这样的原参数图上，(14) 的坐标代数对原系数环是自由二元环境。这个首一头来自已付接触系数；不反演一个未知二次首项，也不把整个临界商称为自由二元。

## 4. 原最高式在同一个二次环境中的运输

令

$$
Y=U-W-a\mathcal D.
$$

零和两活动权的完整原三次型展开为

$$
P=\frac{3a}{2}\mathcal D Y^2
+\frac{a(1-4\alpha)}8\mathcal D^3
-\frac{3a\pi}{2}\mathcal D V^2
+\frac{\pi\delta}{2}V^3.
\tag{15}
$$

原十六最高系数给出的真实二元恒等式是 $P(q)+R^3=0$。因此

$$
R^3+\frac{\pi\delta}{2}V^3
=-\mathcal D\left[
\frac{3a}{2}Y^2+\frac{a(1-4\alpha)}8\mathcal D^2
-\frac{3a\pi}{2}V^2
\right].
\tag{16}
$$

结合 (11)，式 (16) 以显式普通商返回 $D_2$。在整个二次代数中，准确得到

$$
\boxed{R^3+\frac{\pi\delta}{2}V^3=0.}
\tag{17}
$$

这里没有分别给两根选择三次根，也没有先删除 $V=0$。尤其 (17) 本身只使 $R,V$ 具有相同的约化零支撑，不能把二者之比无条件写进原环。

只有在 $V$ 已可逆的条件图上，才可设 $\eta=R/V$，得到

$$
\eta^3=-\pi\delta/2.
\tag{18}
$$

右端是原单位，故这个条件图上的三次关系可分。若进一步在原系数底空间选择 $\operatorname{Norm}_{\mathscr Z}(V)$ 非零的开图，则整个首一二次代数仍自由二元，$V$ 的逆可由其真实乘法矩阵伴随给出。这个 norm 的零面没有被付清，应完整保留；它不是新增旧单位。

## 5. 非单位例外的真实几何位置

固定任意满足全部原条件的代数闭特征零几何纤维。若 $z\in\mathscr Z$ 且 $V(z)=0$，则

$$
\mathcal D(z)=V(z)=0,\qquad R(z)=0
\tag{19}
$$

由 (17) 成立。这里 $z$ 不在原五支撑点中。

原二次式在 $\mathcal D=V=0$ 上恰为

$$
N=\frac{\alpha}{2}W(U-W).
\tag{20}
$$

这由完整原 $N$ 直接代入；其完整展开见
[唯一光滑原像及平面四次模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-unique-smooth-projection-and-original-plane-quartic.md)
第 3 节。由于 $m=0$，原十一 $H$ 系数确给 $N(q)=0$。

先排 $W(z)=0$。此时 $q_C(z)=q_D(z)=0$，且四极式无公共基点使 $q_A(z)=q_B(z)\ne0$。于是由 (19)，
$\{w,z,C\}$ 与 $\{w,z,D\}$ 是共享两个点的两个不同全等向三点支撑。

[完整长度三全等向分类](R150-appendix-classification-of-isotropic-length-three-curve-jets.md)，完整 blob
$303ee02c675847995792a0c174d2312b88bd181c$，
证明全部此类支撑只有以下两个互不相交的三根集：

$$
P_+(x)=x^3-5x^2+\frac{32}{5}x-\frac85,\qquad
P_-(x)=x^3+27x^2+\frac{864}{5}x+\frac{864}{5}.
\tag{21}
$$

该分类包含无穷远和非约化长度三的所有排除。此处使用的是三个不同点的特例。两个三根集不相交，故上述共享两点的情形不可能。

由 (20) 只剩 $U(z)=W(z)\ne0$。因此每个可能的例外点准确满足

$$
\boxed{q_A(z)=q_B(z)=q_C(z)=q_D(z)\ne0.}
\tag{22}
$$

它映到四活动极式空间的共同平移点 $[1:1:1:1]$，并不是已经排除第二原像的点 $[1:1:0:0]$。

## 6. 例外至多一个，且交方案约化

原非零五次极式 $R$ 已在 $w$ 至少二重，在 $C,D$ 各至少一重。三个点不同，且所有计数是齐次计数。因此它在这三个点以外至多还有一个零点，计重数为一。

任何第 5 节的例外 $z$ 避开全部五支撑点，又满足 $R(z)=0$，所以若它存在，就唯一且

$$
\operatorname{ord}_zR=1.
\tag{23}
$$

还须排除 $\mathscr Z$ 与 $V=0$ 的非约化交，而不能仅停在点集计数。假设两者在 $z$ 的公共零重数至少二，则

$$
\operatorname{ord}_zD_2\ge2,\qquad
\operatorname{ord}_zV\ge2.
$$

因为 $\ell_w(z)\ne0$，第一式等价于
$\operatorname{ord}_z\mathcal D\ge2$。由 (22)，
$Y(z)=U(z)-W(z)-a\mathcal D(z)=0$，所以 $\operatorname{ord}_zY\ge1$。

在完整原式 (15) 中，各项的阶数于是满足

$$
\operatorname{ord}_z(\mathcal D Y^2)\ge4,\quad
\operatorname{ord}_z\mathcal D^3\ge6,\quad
\operatorname{ord}_z(\mathcal D V^2)\ge6,\quad
\operatorname{ord}_zV^3\ge6.
$$

从而 $\operatorname{ord}_zP\ge4$。但 (23) 给
$\operatorname{ord}_zR^3=3$，与原恒等 $P+R^3=0$ 矛盾。因此

$$
\boxed{
\operatorname{length}_{z}
\mathcal O_{\mathbb P^1,z}/(D_2,V)=1
}
\tag{24}
$$

且这样的点至多一个。若不存在例外，整个二次纤维上的 $V$ 可逆。

这证明的是每个固定几何纤维中的完整交方案，包含 $D_2$ 自身为二重根的情况。若底参数环含幂零，不据此声称总家族约化，也不删去对应参数零面。

## 7. 已得范围与仍开放的物理约束

式 (6) 给的是完整普通原单位证书，式 (16) 给的是最高二元恒等在同一二次除子中的普通商。它们使一个原位置问题成为保全部根和重数的真实二次环境。

在 $V$ 可逆的开图，(18) 必须与二次环境同点成立；在它的补图，第 5–6 节给出至多一个约化交点及共同平移像，仍未排除该例外。原四 mean、四活动 $\mathcal C_i$、其余原节点偏导、全部 $H$ 与最高系数均继续保留。

本篇不将几何纤维唯一性误称为某个全局线性头可逆，也不将二次环境的有限自由性移给未取完原条件的整个 R150 问题。没有任何旧消元、冻结尾或程序目标被重新执行。
