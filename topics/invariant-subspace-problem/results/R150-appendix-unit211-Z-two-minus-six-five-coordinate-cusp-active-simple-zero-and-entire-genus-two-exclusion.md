# unit211 的 Z=2、−6：五坐标 cusp 与活动简单零根不相容，及亏格二 cusp 整支排除

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。
日期：2026-11-29（UTC）。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明；没有数学程序执行。** 本文先证明一个原位置排除：$Z=2$ 或 $-6$ 时，若真实五坐标像的 cusp 位于一个简单活动点 $r$，且原 $U$ 的一条简单零根 $T$ 是另一个简单活动点，则该整个原关联图为空。

证明从同一点的原 cusp polar 出发：两个真实配对值给一个固定三次 $W_T(r)$；完整五次极式的真实二次余商必须有 $A$ 的二重因子，其判别式也必须为零。两个条件在整个三次代数中以普通伴随返回单位。$A=\infty$、二次降头、三次全部根及原重数均保留。

随后结合完整原 $P/N$、已刊整 $A$ 分歧排除以及外部简单根的中心直线证明，排除
$$
\boxed{Z=2\text{ 或 }-6,\quad p_a(C_4)=2,\quad C_5\text{ 为 cusp 型}.}
\tag{1}
$$
本文不假设双点迹系数 $a_{\rm tr}=0$，不把旧 $a=h=0$ 模型迁到新的二次常数域，也不宣布五坐标节点在 $U\ne0$ 的剩余活动根图为空。

## 1. 原图、固定核与两个整二次代数

沿用真实原支撑 $2A+B+C+Z$、U-atlas 及完整原梯度。准确来源包括：

- [原 U 值坐标层](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21；
- [全左核与真实五次图](R150-appendix-unit211-global-bidegree-nine-six-and-all-kernel-finite-zero-support.md)，blob ac97bf50bfa4477633098ea31c2e4bbc44620897；
- [完整原 P/N 碰撞来源](R150-appendix-unit211-complete-original-PN-two-collision-and-triple-fiber-exclusion.md)；
- [整双活动分歧的原梯度排除](R150-appendix-unit211-entire-double-activity-ramification-original-gradient-exclusion.md)，当前完整强版 blob b6ad573b8b1a15baae57965943bd6079eb170d16；
- [Z=2、−6 外部简单根的实际中心直线](R150-appendix-unit211-Z-two-minus-six-external-simple-root-cusp-center-line-avoids-secant-variety.md)，完整稿 blob 3406ba1bf40c331841a13e4cfbc7e94cec928ffb。

固定
$$
K=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix},\qquad
v(x)=(1,x,\ldots,x^5)^{\mathsf T},
$$
$$
k_t(x)=v(t)^{\mathsf T}Kv(x),\quad
g(x)=(x-A)^2(x-B)(x-C),\quad
q(x)=V_g^{\mathsf T}Kv(x),\quad U(x)=\gamma_Zk_Z(x).
\tag{2}
$$
齐次容量分别为四、五。原支撑差、$\gamma_Z,m_Z,U(A)$ 及真实基变换尺度为单位，$A,B,C=\infty$ 按齐次列保留。

完整原最高及第二梯度是
$$
\mathscr P=P_a(q)+U^3,\qquad \mathscr N=N_a(q)+m_ZU^2,
$$
$$
4\mathscr P=\sum_{j=0}^{15}x^j\partial_{V_j}\mathcal Q_3,\qquad
-6\mathscr N=\sum_{j=0}^{10}x^j\partial_{H_j}\mathcal Q_3.
\tag{3}
$$
几何覆盖使用 (3) 的全部系数；不取代为自由 Gram 或节点参数的形式梯度。

两个原极式为
$$
k_2(x)=(x-2)^3(-3x^2+17x-6),\qquad
k_{-6}(x)=(x+6)^3(5x^2+65x+66).
$$
定义整二次域
$$
\begin{array}{c|c|c|c}
Z&q_Z(T)&S&\ell_Z\\ \hline
2&3T^2-17T+6&17/3-T&-3\\
-6&5T^2+65T+66&-13-T&5
\end{array}
$$
$$
\mathcal K_Z=\mathbb Q[T]/(q_Z),\qquad
U_Z(x):=k_Z(x)=\ell_Z(x-Z)^3(x-T)(x-S).
\tag{4}
$$
判别式 $217,2905$ 均非平方，故 $\mathcal K_Z$ 确为域。$T-S,T-Z,S-Z$ 是该整个代数中的单位。原 $U$ 与 $U_Z$ 仅差旧单位 $\gamma_Z$。

## 2. cusp 中心尺度的真实单位来源

先考虑本篇要直接排除的精确关联图：
$$
\{B,C\}=\{r,T\},\qquad
C_5\text{ 在 }r\text{ 有 cusp},\qquad U_Z(r)\in R^\times.
\tag{5}
$$
因此 $r-T,r-Z,r-S$ 均为原位置单位，且 $A,r,T,Z$ 仍保持真实支撑互异。$r$ 的参数不预先选根。

在有限 $r$ 图，五坐标实际分歧给同一点斜率 $\beta$：
$$
(q'(r),U'(r))=\beta(q(r),U(r)).
$$
相应原极式
$$
F_r(x)=k_r^{(1)}(x)-\beta k_r(x)
$$
消掉原五行；真实核恰由 $(x-Z)g$ 生成，故
$$
\boxed{
F_r(x)=\theta(x-Z)(x-r)(x-T)a_A(x)^2.
}
\tag{6}
$$
其中 $a_A$ 为 $A$ 的齐次一次式。$\theta$ 是实际原关联单位，不是未经支付的中心系数：$K$ 可逆，且
$$
(1-\beta r)-r(-\beta)=1
$$
给 $F_r$ 的六个系数生成单位理想；由 (6) 它们都含因子 $\theta$，所以立即有普通逆。

也可从投影中心的切向表示解释归一化：若中心先写为 $\alpha v(r)+\delta v'(r)$，原五坐标在 $r$ 无基点。选一个真实非零坐标后，消掉 $\alpha$；中心代表的系数单位理想随即支付 $\delta$，才能归一到 $v'(r)-\beta v(r)$。本文始终使用这个真实来源，而不预设某个自由切向系数可逆。

若 $r=\infty$，(5) 的支撑互异使 $A,T,Z$ 都有限。真实局部 cusp polar 为
$$
K(v'_\infty-\beta v_\infty,v(x))
=5(1+x+x^2)+\beta(1+x),
$$
按齐次五次容量在 $\infty$ 至少三重消失。可是 (6) 右端在 $\infty$ 只有来自简单活动点 $r$ 的一次因子，另外三点与它分离且 $\theta$ 单位。比较齐次首个非零系数直接返回单位。故本精确图的 $r=\infty$ 面为空；后文的有限 $r$ 坐标没有遗漏它。

## 3. 原两个配对值给一个固定三次

普遍写
$$
k_t(x)=(x-t)^2h_t(x),
$$
$$
h_t(x)=-(1+t)x^3+(5+3t+3t^2)x^2
+(-22t+3t^2-t^3)x+5t^2-t^3.
\tag{7}
$$
因为 $k_T(Z)=0$ 且 $T-Z$ 单位，普通首一除法给
$$
h_T(x)=(x-Z)J_T(x),\qquad
A_T(x)=(x-T)J_T(x).
\tag{8}
$$
$J_T$ 的容量为二次，$A_T$ 为三次；所有降头保留。定义
$$
\boxed{
W_T(r)=(r-Z)(r-S)A'_T(r)
-(3r-2S-Z)A_T(r).
}
\tag{9}
$$
三次头以上的项普遍相消，所以 $\deg_r W_T\le3$。

从原 $Z$ 配对
$$
F_r(Z)=U_Z'(r)-\beta U_Z(r)
$$
得到 $\beta_*:=U_Z'(r)/U_Z(r)$ 及普通差
$$
\beta-\beta_*=-F_r(Z)/U_Z(r).
\tag{10}
$$
又有准确恒等
$$
\frac{k_T(r)}{U_Z(r)}
=\frac{A_T(r)}{\ell_Z(r-Z)^2(r-S)}.
$$
对这一原有理式求 $r$ 导数，普通正乘后给
$$
\boxed{
(r-T)W_T(r)
=(r-S)\left\{F_r(T)-\frac{k_T(r)}{U_Z(r)}F_r(Z)\right\}.
}
\tag{11}
$$
所有分母都是 (5) 已付的同点单位；乘回正幂即可得到普通多项式原标签。没有把一次只在零点成立的条件非法求导：所求导的是前一条普遍原核恒等式。

所以本原关联商确有 $W_T(r)=0$。下文会从显示约模读数证明 (9) 的三次头在 $\mathcal K_Z$ 中非零，故为这个常数域的单位；没有反一个依赖物理变量的新头。

## 4. 完整五次 polar 的二次余商及 A 二重因子

定义普遍四次式
$$
\mathcal B_r(x)=(x-r)h_r(x),\qquad
\mathcal H_r(x)=-2h_r(x)+(x-r)\dot h_r(x).
$$
其准确系数为
$$
\begin{aligned}
\mathcal H_r(x)={}&-x^4+(5+9r)x^3
+(-32-3r-15r^2)x^2\\
&+r(76-15r+5r^2)x+5r^2(r-4),\\
\mathcal B_r(x)={}&-(1+r)x^4+(5+4r+4r^2)x^3
+(-27r-4r^3)x^2\\
&+r^2(r^2-4r+27)x+r^3(r-5).
\end{aligned}
\tag{12}
$$
这里仍是先对普遍 $h_t$ 求导，再代 $t=r$。

先正乘 $U_Z(r)$，定义没有 $r$ 分母的式子
$$
\widetilde P_r(x)=U_Z(r)\mathcal H_r(x)
-U_Z'(r)\mathcal B_r(x).
\tag{13}
$$
它有原误差身份
$$
\widetilde P_r
=U_Z(r)\frac{F_r}{x-r}-F_r(Z)\mathcal B_r.
\tag{14}
$$
除以 $x-r$ 是普遍显示因子的普通除法，不是反演 $x-r$。

对固定首一二次 $(x-Z)(x-T)$ 作普通长除，写真实二次商为
$$
\widetilde Q_r(x)=\widetilde a(r)x^2+\widetilde b(r)x+\widetilde c(r).
$$
由 (8)–(11) 可核出完整余式
$$
\boxed{
\widetilde P_r
=(x-Z)(x-T)\widetilde Q_r
-\frac{U_Z(r)}{(r-S)(T-Z)}W_T(r)(x-Z).
}
\tag{15}
$$
这里 $U_Z(r)/(r-S)$ 本来就是普通多项式，$T-Z$ 只是常数域单位，所以 (15) 没有隐藏的可变分母。

为了逐项核对商，令 $\Sigma=Z+T,\Pi=ZT$，并暂记
$a=\widetilde a/U_Z(r)$、$b=\widetilde b/U_Z(r)$、$c=\widetilde c/U_Z(r)$。则
$$
\begin{aligned}
a&=-1+(1+r)\beta_*,\\
b&=5+9r-\beta_*(5+4r+4r^2)+\Sigma a,\\
c&=-32-3r-15r^2+\beta_*(27r+4r^3)
+\Sigma b-\Pi a.
\end{aligned}
\tag{16}
$$
这只是商的显示公式；最终原对象始终是正乘后的 $\widetilde Q_r$。

原 (6)、(14)–(15) 精确给
$$
\widetilde Q_r=U_Z(r)\theta\,a_A^2
\quad\text{模同一原关联理想}.
$$
因此
$$
\boxed{
\widetilde D_T(r):=\widetilde b(r)^2
-4\widetilde a(r)\widetilde c(r)=0
}
\tag{17}
$$
有完整普通来源。判别式的差按二次式的三个系数误差直接展开，故并未用几何“有一个重根”代替原理想标签。

特别，$A=\infty$ 时 $a_A=Y$，(17) 仍是同一个普通零式；二次头为零的图没有被删去。后续也不反 $a,b,c$ 的任一个系数。

## 5. 两个小的整三次代数中的纸面非零检验

本节只用模十七的准确代数验证定义的常数非零。实际原变量仍在整个 $\mathcal K_Z$ 及完整三次商中；不选一个特征零根。

### 5.1 Z=2 的一个合法约模因子 T=7

在模十七中，$q_2$ 的根为 $7,10$。取该整数阶的一个剩余映射 $T\mapsto7$ 来检验一个代数数非零；其余根不会从 QQ 模型删除。此时 $S=10$，原式为
$$
J_T(r)=9r^2+4r+15,\qquad
A_T(r)=9r^3+9r^2+4r+14,
$$
$$
W_T(r)=r^3+4r^2+r+14=:Q_1(r).
\tag{18}
$$
三次头为 $1$。在完整三次商中
$$
r^3=13r^2+16r+3,\qquad r^4=15r^2+7r+5.
$$
$U_Z(r)$ 在此三次商中为单位，因为
$$
Q_1(2)=6,\qquad Q_1(7)=16,\qquad Q_1(10)=13
$$
全非零，且 $U_Z=-3(r-2)^3(r-7)(r-10)$。

由普通线性因子的逆或直接乘回，有
$$
\beta_*=\frac3{r-2}+\frac1{r-7}+\frac1{r-10}
\equiv9+3r+5r^2\pmod{Q_1}.
$$
代入 (16) 得
$$
\begin{aligned}
a&=6+7r+5r^2,\\
b&=5+15r+4r^2,\\
c&=8+7r+15r^2,
\end{aligned}
\qquad
b^2-4ac\equiv12r+7r^2.
\tag{19}
$$
右端只含两个一次因子；$Q_1(0)=14$、$Q_1(8)=8$，均非零，而 $8$ 是 $12+7r$ 的唯一根。因此这个判别式在完整模十七三次代数中为单位。正乘因子 $U_Z(r)^2$ 也为单位，所以原 $\widetilde D_T$ 的乘法矩阵在该整个三次商中可逆。

### 5.2 Z=−6 的一个合法约模因子 T=1

模十七时，$q_{-6}$ 的两根为 $1,3$。取剩余映射 $T\mapsto1$，此时 $S=3,Z=11$。原式是
$$
J_T(r)=15r^2+6r+12,\qquad
A_T(r)=15r^3+8r^2+6r+5,
$$
$$
W_T(r)=8Q_2(r),\qquad
Q_2(r)=r^3+r^2+9r+12.
\tag{20}
$$
三次头 $8$ 非零。完整商中
$$
r^3=16r^2+8r+5,\qquad r^4=9r^2+14r+12.
$$
同样
$$
Q_2(11)=16,\qquad Q_2(1)=6,\qquad Q_2(3)=7,
$$
故 $U_Z(r)$ 是该商的单位。原导数比为
$$
\beta_*=\frac3{r-11}+\frac1{r-1}+\frac1{r-3}
\equiv13+10r+12r^2\pmod{Q_2}.
$$
式 (16) 准确给
$$
a=4+10r^2,\qquad
b=9+10r+15r^2,\qquad
c=13+10r+5r^2,
$$
$$
b^2-4ac\equiv13+12r+10r^2.
\tag{21}
$$
除去非零常数 $10$ 后，后式是
$q=r^2+8r+3$。普通短除为
$$
Q_2\equiv11r+16\pmod q,\qquad q(14)=5\ne0.
\tag{22}
$$
因此判别式及 $\widetilde D_T=U_Z(r)^2(b^2-4ac)$ 在整个模十七三次代数中为单位。

(19)、(21) 只需二次多项式乘法与显示三次关系核对；(18)、(20) 直接来自原 (8)–(9)。没有进行 gcd、结式、因式或矩阵程序执行。

## 6. 为什么一个约模因子足以支付整个 QQ 二次域

这里必须区分“检验代数数非零”与“只保一个原根”。

首先，(18)、(20) 证明 $W_T$ 的三次头是 $\mathcal K_Z$ 中的非零元素。由于 (4) 在 QQ 上不可约，$\mathcal K_Z$ 是域，故该头在整个域内为单位。按此头正规化为首一三次 $\widehat W_T$，定义真正自由秩三的完整代数
$$
\mathcal A_Z=\mathcal K_Z[r]/(\widehat W_T).
\tag{23}
$$
这里没有把 $\widehat W_T$ 因式分解、取根或取平方自由部分。

令 $M_{\widetilde D}$ 是在基 $1,r,r^2$ 上乘 $\widetilde D_T$ 的三阶矩阵，$\Delta(T)=\det M_{\widetilde D}\in\mathcal K_Z$。第 5 节在一个有定义的剩余映射下把这个矩阵约化为可逆矩阵。因此 $\Delta(T)$ 在 $\mathcal K_Z$ 中不是零；若它在 QQ 二次商中等于零，所有已定义的约模像必为零，矛盾。

因为 $\mathcal K_Z$ 是域，非零 $\Delta(T)$ 在整个二次代数上可逆。乘 $\Delta$ 的二阶 QQ 矩阵也可逆，其行列式为非零有理常数。取这两个实际乘法矩阵的伴随并作首一余商，就得到普通身份
$$
A(T,r)\widetilde D_T(r)+B(T,r)W_T(r)=\Delta(T),
$$
$$
a(T)\Delta(T)+b(T)q_Z(T)=c,\qquad c\in\mathbb Q^\times.
\tag{24}
$$
第二式中的 $c$ 不声称模十七仍非零；它非零来自不可约 QQ 二次域中非零元素的乘法单射。这正是本节与逐个约模根挑选的差别。

将 (24) 合并并除去非零有理常数 $c$，得到整个原 QQ 二次域、整个三次商的普通 $1$。所有 $T$ 的共轭根、所有 $r$ 的根及三次的重数全部同时被覆盖。约模只是固定代数数的非零检测，绝未将原特征零模型替换为一个有限域根。

再把 (11)、(14)–(17) 逐层代回，所有乘子回到相同原 cusp polar 的六个系数、原两个配对值、旧支撑单位与实际二重 $A$ 条件。没有反判别式或未付物理头。于是
$$
\boxed{\text{精确原图 (5) 的关联理想为单位理想}.}
\tag{25}
$$
由于每一步都是普通理想身份，(25) 保全部二重活动和临界厚度。

## 7. 从原曲线分类覆盖整个亏格二 cusp 图

现回到完整原 $p_a(C_4)=2,Z=2,-6$ 图，假设真实 $C_5$ 有 cusp。

有理正规五次的一点投影若有 cusp，其正规化参数 $r$ 的实际完成局部环为 ordinary cusp 环；真实二、三阶列独立给 $u^2,u^3$，没有隐藏第二分支。同一 confluent Vandermonde 独立性排除另一个节点或 cusp。因此 $p_a(C_5)=1$。

由 (3)，在非零 $q_i$ 图上
$$
u=U/q_i,\qquad u^2=-N_a/m_Z,\qquad u^3=-P_a.
\tag{26}
$$
故 $C_5\to C_4$ 有限、双有理、逐几何点双射，且在 $U\ne0$ 处同构。

cusp 参数 $r$ 不可能是简单零根 $T,S$：真实五坐标的导数比例在 $U=0$ 时要求 $U'=0$，而简单零根的 $U'$ 是旧单位。它也不可能是 $Z$：原 $k_Z^{(1)}-\beta k_Z$ 在 $Z$ 二重消失，而若 $q$ 在 $Z$ 分歧，它等于 $g$ 乘一次式；$g(Z)$ 单位后两 jet 迫一次式全零，与 polar 的系数单位理想矛盾。因此
$$
U(r)\ne0.
\tag{27}
$$
所以 $C_4,C_5$ 在这个 cusp 点局部环相同，实际亏格贡献恰一。

在 $Z$，同一原两 jet 给浸入，且 $C_5$ 在此光滑，所以不增加局部长度。两个简单根处 $C_5$ 光滑，(26) 使四坐标完成局部环夹在
$\overline{\mathbb Q}[[u^2,u^3]]$ 与 $\overline{\mathbb Q}[[u]]$ 之间，每处额外长度至多一。完整有限双有理长度公式
$p_a(C_4)-p_a(C_5)=1$ 因而迫其中一根真实分歧；交换 $T,S$ 后记为 $T$。

若这根 $T$ 不活动，外部中心直线证明（来源末项）迫 $C_5$ 光滑，矛盾。故 $T$ 活动，且 $U(A)$ 单位排除 $T=A$，所以它是 $B$ 或 $C$。

最后，实际 cusp 中心满足
$$
k_r^{(1)}-\beta k_r=\theta(x-Z)g.
$$
在有限 $r$ 自值为零，故 $\theta(r-Z)g(r)=0$。$\theta$ 已由第 2 节的系数单位身份支付，且 $r\ne Z$，所以 $r$ 活动。若 $r=A$，调用上列 b6ad573b 的完整整 $A$ 分歧原梯度单位，而不是较弱的旧位置分类。若 $r=\infty$，同一齐次自值与第 2 节首项论证处理。于是剩下的 $r$ 必为另一个简单活动点；它与 $T$ 不同，因为 (27) 与 $U(T)=0$。

每个假想几何点遂落入已经由 (25) 排空的精确图 (5)。因此 (1) 无代数闭特征零几何点。原图是有限生成 QQ 代数加有限个旧单位局部化；若它非零，极大理想和 Zariski 引理给这样的几何点，矛盾。所以整个对应原图为零环，全部幂零厚度随之消失。不需要在任意非平坦底上先选 cusp 节。

## 8. 尚开类型与本次新增的准确范围

本篇完成了原活动 $T$ 与五坐标 cusp 的普通不相容，以及其对 $Z=2,-6$ 亏格二全部 cusp 型的下降。

结合已经分别证明的“$C_5$ 光滑”“节点经过 $Z$”“节点配对两简单根”排除后，仍需保留的亏格二类型是：五坐标节点在 $U\ne0$ 处，额外的简单根分歧落在活动 $B$ 或 $C$。本篇不以外部开图排除替代这个活动边界的全部厚度，也不把本文三次位置代数的维数冒充临界概形长度。

光滑 $(1,4)$ 型、非特殊 $Z$ 和主 ISP 的整体结论仍然开放。本篇所有来源均为真实固定 $K$、原五列中心、完整原 $P/N$、普通 Hermite 余商和固定伴随；没有数学程序执行，也没有重启任何冻结尾。
