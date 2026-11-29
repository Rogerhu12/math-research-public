# unit211 的一般 Z：真实简单零根分歧与奇异五坐标的完整射影关联只有有限位置像

日期：2026-11-29（UTC）。AI-assisted GPT-6 Astra Pro。
作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。

**状态：完整纯证明；没有数学程序执行。** 本篇不固定 $Z$，保留一般双点迹、原权重和所有位置。新结论是：

> 在真实支撑 $2A+B+C+Z$ 上，若 $T$ 是 $U$ 的一个简单零根，真实四坐标在 $T$ 分歧，而真实五坐标像奇异，则这些位置映入一个固定的零维 QQ 概形。活动 $T$ 与非活动 $T$ 两种原来源都在其中。固定该常数位置底的长度为 $d$ 时，实际分离支撑的全部位置关联长度至多 $12d$。

这里的 $d$ 是本篇明确射影关联的概形像长度，尚未展开或计算。结论不是原临界商的长度；原权重、尺度及完整 $P/N/mean$ 仍须满足。本篇也不把所有亏格二点强行解释为这种“简单零根分歧加五坐标奇点”：零点节点的额外粘合、光滑五坐标下的两次分歧以及其它类型仍保留。

新证明把已刊的一个完整闭纤维排除用于一般 $Z$。它不重复特殊 $Z$ 的模计算，不恢复任何冻结尾。

## 1. 同一个固定核、同一个原梯度来源

固定
$$
K=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix},
\qquad
v(X,Y)=(Y^5,XY^4,X^2Y^3,X^3Y^2,X^4Y,X^5)^{\mathsf T}.
\tag{1}
$$
记 $a_R(X,Y)=R_1X-R_0Y$，其中 $R=[R_0:R_1]$。原极式为
$$
k_R(X,Y)=v(R)^{\mathsf T}Kv(X,Y).
$$
在有限图 $R=t$，
$$
k_t(x)=(x-t)^2h(t,x),
$$
$$
h(t,x)=-(1+t)x^3+(5+3t+3t^2)x^2
+(-22t+3t^2-t^3)x+5t^2-t^3.
\tag{2}
$$
$h$ 的齐次形式对两参数各为三次，且对称。

原活动四次是 $g=a_A^2a_Ba_C$，真实四坐标由
$E_g=\langle v(A),v'(A),v(B),v(C)\rangle$ 的 $K$-polars 给出。原五坐标再加入 $U=\gamma_Z k_Z$，其唯一投影中心准确为
$$
n_g=K^{-1}\operatorname{coef}(a_Zg).
\tag{3}
$$
系数始终按二元五次容量取，不删除无穷远的前后零项。

沿用完整原来源
$$
\mathscr P=P_a(q)+U^3,\qquad
\mathscr N=N_a(q)+m_ZU^2,
$$
$$
4\mathscr P=\sum_{j=0}^{15}x^j\partial_{V_j}\mathcal Q_3,\qquad
-6\mathscr N=\sum_{j=0}^{10}x^j\partial_{H_j}\mathcal Q_3.
\tag{4}
$$
本篇的分歧方程是同一 $q$ 的真实 jet；(3) 不是自由中心或自由 Gram 数据。

规范来源：

- [原 U-atlas](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21；
- [真实五次与全部左核](R150-appendix-unit211-global-bidegree-nine-six-and-all-kernel-finite-zero-support.md)，blob ac97bf50bfa4477633098ea31c2e4bbc44620897；
- [原 value/jet 三次 gcd 的完整特殊位置分类](R150-appendix-physical-tangent-cubic-gcd-only-zero-and-infinity.md)，blob 0be375984428982354531efb1a5f1c3abac6592b；
- [Z=−6 的完整活动射影关联空性](R150-appendix-unit211-Z-minus-six-active-simple-zero-projective-Sec-incidence-empty-and-entire-genus-two-exclusion.md)，blob 710435886724555a0d5658b0b772cef54f6447f3；
- [外部简单零根的完整中心直线](R150-appendix-unit211-Z-two-minus-six-external-simple-root-cusp-center-line-avoids-secant-variety.md)，blob 3406ba1bf40c331841a13e4cfbc7e94cec928ffb。

后两篇已经给出完整原来源及全部射影边界。本篇只使用它们的已成空纤维，不重做其读数或伴随。

## 2. 一般残余 self-polar 曲线在 QQ 上整

令
$$
\mathcal B=\{h(Z,T)=0\}\subset\mathbf P^1_Z\times\mathbf P^1_T.
\tag{5}
$$
先证明它是一个积分的 QQ 曲线。

把 (2) 视为 $\mathbb Q[z][t]$ 中的三次式。其 $t^3$ 系数为 $-(1+z)$。各系数没有非恒定共同因子：任何共同因子都必须整除 $1+z$，但
$$
h(-1,t)=5t^2+26t+6\ne0.
$$
所以该三次是 primitive。

特化 $z=1$ 得
$$
h(1,t)=-2t^3+11t^2-20t+4.
\tag{6}
$$
其模三像是
$$
t^3+2t^2+t+1,
$$
在 $t=0,1,2$ 的值依次为 $1,2,1$，故为不可约三次。原最高系数 $-2$ 模三非零，因此 (6) 在 QQ 上不可约。

如果普遍 $h(z,t)$ 有两个正 $t$ 次的 QQ 多项式因子，Gauss 引理可将它们取在 $\mathbb Q[z][t]$ 中。两个最高系数的乘积为 $-(1+z)$，所以在 $z=1$ 处都不为零，特化后仍保各自正次数，与 (6) 矛盾。primitive 性又排除纯 $z$ 因子。因此
$$
\boxed{h(z,t)\text{ 在 }\mathbb Q[z,t]\text{ 中不可约}.}
\tag{7}
$$

取准确双三次齐次化不会加入 $Z=\infty$ 或 $T=\infty$ 分量：最高 $z^3$ 系数为 $-(t+1)$，最高 $t^3$ 系数为 $-(z+1)$，均非零。因此 (5) 正是 (7) 的积分射影闭包。

这里无需声称 $\mathcal B$ 在代数闭域上仍不可约。后面只用“一个 QQ 积分曲线的真 QQ 闭子概形为零维”；这一陈述不要求几何整性。

## 3. 全参数的真实二元极式铅笔处处有定义

为避免有限斜率坐标在 $T=\infty$ 处失效，直接用原齐次列的两个偏导。对 $T=[T_0:T_1]$ 和 $[r:s]\in\mathbf P^1$，置
$$
w(T;r,s)=r\,v_X(T)+s\,v_Y(T).
\tag{8}
$$
$v_X(T),v_Y(T)$ 处处独立。有限图中，它们是
$v'(T)$ 与 $5v(T)-Tv'(T)$；在无穷远则是 $5e_5,e_4$。更一般，这两个局部显示直接覆盖整个射影直线。

因为 $k_T(T)=0$ 恒成立，对第一点求偏导给
$$
K(v_X(T),v(T))=K(v_Y(T),v(T))=0.
$$
于是原五次 $K(w(T;r,s),v(X,Y))$ 普遍被 $a_T(X,Y)$ 整除。定义实际二元四次
$$
\boxed{
F(T;r,s;X,Y)=\frac{K(w(T;r,s),v(X,Y))}{a_T(X,Y)}.
}
\tag{9}
$$
这是普通齐次除式，对 $T,[r:s],(X,Y)$ 的多次数为 $(3,1,4)$。在任意特征零域上的非零 $[r:s]$，(8) 非零，$K$ 可逆，所以 (9) 从不成为零四次。它不依赖某一个未知的最高系数。

在有限 $T$ 图，原两式
$$
\mathcal B_T=(x-T)h_T,\qquad
\mathcal H_T=-2h_T+(x-T)\dot h_T
$$
给
$$
F=(r-sT)\mathcal H_T+5s\mathcal B_T.
\tag{10}
$$
原分歧斜率 $\beta$ 对应
$$
[r:s]=[5-T\beta:-\beta],
\qquad F=5(\mathcal H_T-\beta\mathcal B_T).
\tag{11}
$$
因此整个射影 $[r:s]$ 包含原有限 $\beta$、斜率无穷远和 $T=\infty$，没有人为删掉某个铅笔成员。

两四次 $\mathcal H_T,\mathcal B_T$ 处处独立；否则原 $k'_T$ 与 $k_T$ 成比例，$K$ 可逆将迫 $v'_T$ 与 $v_T$ 成比例。这也从 (8)–(9) 直接得出。

## 4. 活动和非活动的两个完整闭关联

对六坐标 $n$ 记
$$
\operatorname{Hank}(n)=
\begin{pmatrix}
n_0&n_1&n_2&n_3\\
n_1&n_2&n_3&n_4\\
n_2&n_3&n_4&n_5
\end{pmatrix}.
\tag{12}
$$
原有理正规五次的割线及切线中心都满足其全部三阶子式为零。若真实五坐标像奇异，其中心必满足这些普通必要式。

### 4.1 活动简单零根

交换 $B,C$ 后取 $B=T$。在
$$
\mathcal B\times
\mathbf P^1_A\times\mathbf P^1_C\times
\mathbf P^1_l\times\mathbf P^1_{[r:s]}
$$
内定义 $\mathcal X_{\rm act}$，其方程是：

1. $F(T;r,s)$ 与 $a_A^2a_Cl$ 的五项系数向量的全部二阶交叉子式为零；
2. 对真实中心
   $$
   n_{\rm act}=K^{-1}\operatorname{coef}(a_Za_Ta_A^2a_C)
   \tag{13}
   $$
   施加 (12) 的四个三阶子式。

两个四次向量始终非零，(13) 也始终非零。因此这里确实是比例与 Sec 条件，不会在碰撞或无穷远处变为“两个零向量成比例”。

原关系
$$
k_T^{(1)}-\beta k_T=g\,l,\qquad g=a_A^2a_Ta_C
$$
在消去共同 $a_T$ 后正给本关联的第一条。原真实五列给第二条中的同一个 (13)。

### 4.2 外部简单零根

在
$$
\mathcal B\times
\mathbf P^1_A\times\mathbf P^1_B\times
\mathbf P^1_C\times\mathbf P^1_{[r:s]}
$$
内定义 $\mathcal X_{\rm ext}$：

1. $F(T;r,s)$ 与 $a_A^2a_Ba_C$ 的五项系数向量全部交叉子式为零；
2. 对
   $$
   n_{\rm ext}=K^{-1}\operatorname{coef}(a_ZF(T;r,s))
   \tag{14}
   $$
   施加全部 Hankel 三阶子式。

(9) 非零、$a_Z$ 非零与 $K$ 可逆保证 (14) 处处非零。实际外部图是 $g(T)$ 为单位；原极式 $k'_T-\beta k_T=g\,l$ 在 $T$ 取零，迫一次商 $l$ 为 $a_T$ 的倍数，所以实际 $F$ 与 $g$ 成比例。这正是此前完整外部根 proof 的普通 Hermite 返回。

两个 $\mathcal X$ 都是射影空间乘积中的闭子概形。因此
$$
\pi_{\rm act}:\mathcal X_{\rm act}\to\mathcal B,\qquad
\pi_{\rm ext}:\mathcal X_{\rm ext}\to\mathcal B
\tag{15}
$$
均 proper。未在定义中反任何支撑差、铅笔头、四次头或 Hankel 子式。$A,B,C,T,Z$ 任意碰撞、所有无穷远及一次商 $l$ 的所有退化均在扩大后的闭关联中。

## 5. 一个已成的整个 QQ2 空纤维使一般位置像有限

在 (5) 上取闭点
$$
Z=-6,\qquad 5T^2+65T+66=0.
\tag{16}
$$
其剩余域是完整 QQ 二次域，且两个 $T$ 根均不同于 $Z$。

所引 710435 已证明 $\mathcal X_{\rm act}$ 在 (16) 的整个几何纤维为空：那里原铅笔的完整齐次四次、所有 $A,C,l,[r:s]$ 及实际中心都被保留。其 primitive 约模论证没有要求支撑在约模后仍互异。

所引 3406 已证明同一 (16) 上的整条外部中心线避开 Sec，包括斜率无穷远。因此扩大到任意 $A,B,C$ 的 $\mathcal X_{\rm ext}$ 纤维也为空；本篇没有对那个已成固定六阶伴随再执行或再展开。

proper 映射的像是闭的。两像都遗漏 (16)，因而不是整个积分曲线 $\mathcal B$。一个一维 QQ 积分概形的真闭子概形只能是零维。所以
$$
\boxed{
|\pi_{\rm act}(\mathcal X_{\rm act})|,
\quad
|\pi_{\rm ext}(\mathcal X_{\rm ext})|
\text{ 均为有限集}.
}
\tag{17}
$$
这不是从一个未紧化仿射图的模空性推泛型结论；先前空纤维已经是完整射影空纤维，且本篇用的是 QQ 上的 proper 闭像。

还有包含全部厚度的精确版本。令 $\mathcal D_{\rm act},\mathcal D_{\rm ext}$ 为 (15) 的概形像，即由
$$
\ker\bigl(\mathcal O_{\mathcal B}\longrightarrow
(\pi_*)\mathcal O_{\mathcal X}\bigr)
\tag{18}
$$
定义。proper 上推保持凝聚性，故 (18) 是一个凝聚理想层。它的支撑在 (17) 内；从而两个 $\mathcal D$ 都是有限 QQ 概形，而不只是约化点集。

为保留活动／外部两个标签，取不交并 $\mathcal D=\mathcal D_{\rm act}\sqcup\mathcal D_{\rm ext}$，并记
$$
d=\operatorname{length}_{\mathbb Q}\mathcal D
=\operatorname{length}_{\mathbb Q}\mathcal D_{\rm act}
+\operatorname{length}_{\mathbb Q}\mathcal D_{\rm ext}<\infty.
\tag{19}
$$
两个关联的结构映射均按定义经过 $\mathcal D$，保原理想而非仅根式。这里不需要平坦性，也没有在每个非约化底上选择一个 node 或 cusp 的节。

(17)–(19) 是本篇新的全局结论：一般 $Z$ 的两种真实分歧—奇异中心关联不能沿残余 self-polar 曲线作一维变化。

## 6. 同一常数位置底上的全部原支撑仍有限

本节只在实际物理开图中恢复活动支撑，使用已付的互异支撑及相应原配对。闭紧化里的多余碰撞纤维没有被冒认为有限。

固定 $T$，取 (9) 的两个独立四次 $F_0,F_1$，并定义二元 Wronskian
$$
W_T(X,Y)=
(F_0)_X(F_1)_Y-(F_0)_Y(F_1)_X.
\tag{20}
$$
它是非零二元六次。若它恒零，特征零下 $F_0/F_1$ 在一个仿射图上导数恒零，因而为常数，与原两式独立矛盾。这个证明覆盖所有 $T$，包括 $0,2,-6,\infty$；六次容量不因降头改变。

成员 $rF_0+sF_1$ 在 $A$ 至少二重，普通两行消去便给 $W_T(A)=0$。因此在固定常数底上，$A$ 落入长度六的二元零除子。

### 6.1 活动根的斜率唯一恢复

活动图 $B=T$ 的原配对
$$
p=K(v(A),v(T))
$$
为旧单位，且 $A-T$ 为旧支撑单位。故
$$
\mathcal B_T(A)=k_T(A)/(A-T)
$$
在有限图为单位；齐次图是同一个结论。$F(A)=0$ 因而普通解出唯一斜率。另一个二重根条件恰为 (20)，没有额外自由铅笔参数。

将已成二重因子 $a_A^2$ 普通除去后，$F/a_A^2$ 是一个非零二元二次。它的两个根保重数及无穷远；选择 $C$ 的方案长度至多二，余一次商 $l$ 随之唯一恢复。因此
$$
\text{活动图固定 }(Z,T)\text{ 的位置长度}\le6\cdot2=12.
\tag{21}
$$

### 6.2 外部根的全部斜率边界

在外部物理图，$g(T)$ 为单位，而 $F=\gamma g$ 中 $\gamma$ 是原系数单位。取原有限斜率规范，得到
$$
F(T)=\mathcal H_T(T)=-2h(T,T).
$$
因此 $h(T,T)$ 为单位。其全齐次式是
$$
h(T,T)=T_0^2T_1^2(T_0-2T_1)(T_0+6T_1),
\tag{22}
$$
所以该外部图自动排除 $T=0,2,-6,\infty$。这项付款仅用于外部图，不外推为全部原 $T$ 单位。

所引原 value/jet gcd 分类给：除 $T=0,\infty$ 外，$k_T,k'_T$ 的 gcd 次数至多二。除去它们共同的 $a_T$ 后，四次 $F_0,F_1$ 的 gcd 次数至多一。因此它们不可能在任何 $A$ 同时有二重零。

于是
$$
F_0(A),F_1(A),F'_0(A),F'_1(A)
$$
在每个局部点至少一项为单位。用该项的普通二乘二伴随，二重根的两条线性式在 $W_T(A)=0$ 上给唯一 $[r:s]$。这里保留 $F_0(A)=F_1(A)=0$ 的简单共同根边界；没有只在一个未付值头非零的图上恢复斜率。

再将 $a_A^2$ 除去，得到非零二次 $a_Ba_C$。有序选择 $B,C$ 的整个方案长度至多二。因此外部图同样满足 (21)。

### 6.3 Artin 底和重数

(20) 在 $\mathcal D$ 的每个特征零剩余域上都是非零六次。故它定义相对 $\mathbf P^1_A$ 上有限平坦次数六的有效 Cartier 除子：每个闭纤维的同次二元式不为零，保证普通除式无基点式退化。具体地，在任一 Artin 局部底上，剩余域为特征零无限域。选择一个不是剩余六次根的射影点并将它移到无穷远；该坐标变换可提升到底环，新的六次头是单位，整个零方案在有限图上由一个首一六次给出，故确为自由秩六。

上面两种原斜率恢复在全部局部图上均为唯一核线，不增加 Artin 长度。残二次同理给有限平坦次数二的根方案。删除原不允许的支撑碰撞只删去有限 Artin 方案的开闭分量。

所以实际物理位置关联有明确的方案长度界
$$
\boxed{
\operatorname{length}_{\mathbb Q}
(\text{本篇实际位置关联})
\le12d.
}
\tag{23}
$$
$d$ 未被计算，本篇不把 (23) 写成一个伪造的数值上界，也不把它用于权重、尺度或临界代数计数。

## 7. 对一般 Z 的原几何限制

由 (17) 可将两个位置像再投到 $\mathbf P^1_Z$。它们仍是有限 QQ 概形，故有一个非零二元 QQ 式 $R_Z$ 定义其一个包含所有厚度的有限闭包。等价地，可以取该有限概形像的理想层在 $\mathbf P^1$ 上的生成式。

本篇没有展开 $R_Z$，没有将其某个未知因子当单位。它只是一个定义明确且已经证明非零的原几何必要式：
$$
\boxed{
T\text{ 为简单 }U\text{ 零根},\
q\text{ 在 }T\text{ 分歧},\
C_5\text{ 奇异}
\ \Longrightarrow\
R_Z(Z)=0.
}
\tag{24}
$$
若把准确 Sec 子式作为所讨论原关联的方程，(24) 是该概形像理想的后果，保厚度；只在几何分类中使用“$C_5$ 奇异”这一性质时，则先按相应几何点或关联图理解，不能自动把某个未展开子式当成任意底上的零式。

在 $R_Z(Z)\ne0$ 的明确开图，任何简单零根真实分歧都迫 $C_5$ 光滑。若 $T=A$，旧 $U(A)$ 单位已直接排除；若它是 $B$ 或 $C$，用活动关联；其余用外部关联。这三种情况完整覆盖本篇声称的范围。

(24) 并不解决光滑 $(1,4)$ 型，也不自动解决 $C_5$ 光滑而有两个不同简单根分歧的图。若原五坐标 node 位于两个 $U$ 零根，四坐标的额外局部长度还可能是两枝粘合；它不能仅凭“每枝均浸入”被改写成 (24) 的单枝分歧。因此该边界也没有被删除。

本篇将一般位置的一维连续可能性压到真正固定的常数位置方案；后继仍须在这些位置上保完整同点 $P/N$、全部 mean、真实六列及尺度相容。没有进行数学程序执行，没有换算法续跑旧子式、旧二十列或 Hcal 的任何冻结步骤。
