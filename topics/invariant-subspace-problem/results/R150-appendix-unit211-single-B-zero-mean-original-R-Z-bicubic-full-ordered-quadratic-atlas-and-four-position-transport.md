# unit211 单 B 零均值图的原 R/Z 双三次：完整有序二次图、四个无提升点与四位置普通运输

日期：2026-11-30（UTC）。作者：Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；没有数学程序执行。** 本篇继续同一固定原 $K$、光滑 $(1,4)$、准确 $e=2$、$H(B)=0$ 且 $\tau(g_B)=0$ 的图。使用已刊的真 B 一阶/二阶 jet、另一标记余根 $S$，以及真三次恢复 $A,C$ 的普通来源。保留全部原 $P/N$ 系数、活动节点/confluent mean、真实尺度、所有旧单位和幂零厚度。

本篇把已经实际取得的 $k(R,Z)=0$ 写成一个完整有序位置模型。它在三变量中只有一个二次定义式和一个对其中两变量线性的原式；两个线性头有明确的单位理想。相应六次平方模型有四个不能提升回原位置图的几何点，本文给出全部逆图而不选择任何代数根。随后把四位置模型整体运到此原曲线，保留变换后的真实 $K$ 和全部原梯度。没有由此宣称当前临界图有限或为空。

## 1. 固定核、准确符号与已刊来源

始终使用
$$
v(X:Y)=(Y^5,XY^4,X^2Y^3,X^3Y^2,X^4Y,X^5)^{\mathsf T},
\qquad v(t)=v(t:1),
$$
以及原六模式矩阵
$$
K=
\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{1}
$$
记 $k(R,Z)=v(R)^{\mathsf T}Kv(Z)$，括号
$$
[R,Z]=R_0Z_1-Z_0R_1.
$$
准确分解为
$$
k(R,Z)=[R,Z]^2\widehat h(Z;R),
\tag{2}
$$
其中
$$
\begin{aligned}
\widehat h(Z;R)={}&-(Z_0+Z_1)Z_1^2R_0^3\\
&+(3Z_0^2+3Z_0Z_1+5Z_1^2)Z_1R_0^2R_1\\
&-Z_0(Z_0^2-3Z_0Z_1+22Z_1^2)R_0R_1^2\\
&-Z_0^2(Z_0-5Z_1)R_1^3.
\end{aligned}
\tag{3}
$$
有限图的同一式为
$$
h(z,t)=-(z+1)t^3+(3z^2+3z+5)t^2
-z(z^2-3z+22)t-z^2(z-5).
\tag{4}
$$
原早期文献写成 $k=-(z-t)^2q(z,t)$，所以本篇的 $h=-q$。例如 $h(0,1)=4$；下文的线性式在该点取 $16$，其比例不是换了一个物理核。

准确来源与去重范围如下。

- [三个不同物理支撑点的完整分类](R150-appendix-three-distinct-physical-support-complete-critical-classification.md)，blob cc0ba6bc282bb63e6d1234e63d5cd7e2f946f09c，§2 已给原 $q$、三次极化矩阵和非对角光滑性。
- [原切向极式的平方整除排除](R150-appendix-original-physical-tangent-polars-never-square-divide.md)，blob 62090a39bf1dc2b4420614d9c35928685bc687e4，§2–4 已给同一核、三次判别式及全部无穷远图。
- 原矩阵 (1) 也逐字出现在 [原两物理极式源](../notes/2026-11-26-r150-two-physical-polar-cubic-divisibility-verify.py)，blob 4f18bb0401ca0082f45467c96f976611e5ca7f11 的第 7 行起；本篇只静读该来源，没有执行。
- [同根三次与完整 $P/N$ 模型](R150-appendix-unit211-one-four-double-contact-same-root-cubic-and-complete-PN-quintic-model.md)，blob 3da43c8664ddb71b8362c3e689d868a55fec0ae6，§5 式 (12) 正是 (3)。
- [原外部单位值点与准确二重接触](R150-appendix-unit211-one-four-external-unit-point-ruling-contact-classification-and-double-residual-position-core.md)，blob 4f4261aa4a1ffd99e6313e23381f521b56f47685，§2、§5 已支付本图的 $R-Z$ 差和原简单 $U$-jet。
- [真 B 一阶 jet 与另一余根的原极式](R150-appendix-unit211-single-B-zero-mean-original-first-jet-two-position-equations-and-marked-S-polar-model.md)，blob 378c4f3b783767d417447091d25bb8c29ba2afe1；
- [真三次的双活动恢复与四位置模型](R150-appendix-unit211-single-B-zero-mean-true-cubic-double-activity-recovery-and-four-position-original-model.md)，blob ff2d4fc57858419e68e2ccc890ff1ad204869e8a。

当前去重使用 results 树 0e7300957ca3557568355bc9ecc81781376fc292 的 2446 项和 notes 树 89780bc4ccd6c8038ef83feb74b39a6804e3ba63，并精读上述原核论文及旧 conic/cuspidal 伴随论证。这里不重记原双三次核和非对角光滑性；新增的是下述保两种有序角色的普通双向图及其对真实 HB 四位置模型的运输。

## 2. 整个有序非对角位置图的三变量坐标

在原图 $[R,Z]$ 为单位。置
$$
\delta=[R,Z],\qquad
\mathfrak a=\frac{R_0Z_0}{\delta},\qquad
u=\frac{R_0Z_1+Z_0R_1}{\delta},\qquad
v=\frac{R_1Z_1}{\delta}.
\tag{5}
$$
$\mathfrak a$ 是位置变量，与原双点迹权 $a_{\rm tr}$ 无关。三个比值在分别更换 $R,Z$ 的非零代表时不变，因而是有序非对角图上的正则函数。其准确定义关系为
$$
Q=u^2-4\mathfrak a v-1=0.
\tag{6}
$$
反向恢复也在任意交换 $\mathbb Q$-底环上成立。令
$$
p=\frac{u+1}{2},\qquad q=\frac{u-1}{2};
\qquad p-q=1,\quad \mathfrak a v=pq.
\tag{7}
$$
两个开图 $D(p),D(q)$ 覆盖整个 (6)。在它们上分别取
$$
\begin{array}{c|c|c|c}
 &R&Z&[R,Z]\\ \hline
D(p)&[p:v]&[\mathfrak a:p]&p\\
D(q)&[\mathfrak a:q]&[q:v]&q .
\end{array}
\tag{8}
$$
每列代表都是 primitive；表中最后一列为单位。直接代回 (5) 返回原 $\mathfrak a,u,v$。重叠时 $\mathfrak a,v$ 也都是单位，两组代表只相差各自的单位倍，所以恢复同一个有序点对。

这证明
$$
(\mathbb P^1\times\mathbb P^1)\setminus\mathrm{Diagonal}
\ \simeq\
\operatorname{Spec}\mathbb Q[\mathfrak a,u,v]/(Q).
\tag{9}
$$
证明是显示的两个逆图，不依赖逐点选根，故保任意非约化底环。

也可用矩阵
$$
\begin{pmatrix}p&\mathfrak a\\ v&q\end{pmatrix}
=\frac1\delta
\begin{pmatrix}R_0\\R_1\end{pmatrix}
\begin{pmatrix}Z_1&Z_0\end{pmatrix}
\tag{10}
$$
理解其唯一秩一分解；这里 $p-q=1$ 提供整图覆盖，不能把 $p$ 或 $q$ 单独付款。

## 3. 原双三次精确降成一条线性式

为避免与活动点 $A,B,C$ 混名，定义三个仅依赖 $u$ 的多项式
$$
A_u=u^2-5,\qquad B_u=8-3u^2,\qquad C_u=2u(u^2-3).
\tag{11}
$$
令
$$
L=A_u\mathfrak a+C_u+4B_uv.
\tag{12}
$$
对称三次直接给
$$
\frac{\widehat h}{\delta^3}
=5\mathfrak a^2v-\mathfrak a u^2
+6\mathfrak a uv-32\mathfrak a v^2+5u^2v-u^3.
$$
完整未取商身份是
$$
\boxed{
4\frac{\widehat h}{\delta^3}
=L+(-5\mathfrak a-6u+32v)Q.
}
\tag{13}
$$
因而同一实际原图上的 $k(R,Z)=0$ 与 $L=0$ 双向等价，准确普通来源为
$$
L=\frac{4k(R,Z)}{\delta^5}
-(-5\mathfrak a-6u+32v)Q.
\tag{14}
$$
分母只是原 $R-Z$ 差；$Q$ 是定义关系。没有除去任何新的参数头。

两个线性头满足
$$
\boxed{3A_u+B_u=-7.}
\tag{15}
$$
故 $D(A_u)\cup D(B_u)$ 是完整开覆盖，两个头均可能为零。相应的全部二次式为
$$
Q_v=16B_uv^2+4C_uv+A_u(u^2-1)
=A_uQ+4vL,
\tag{16}
$$
$$
Q_{\mathfrak a}=A_u\mathfrak a^2+C_u\mathfrak a+B_u(u^2-1)
=B_uQ+\mathfrak a L.
\tag{17}
$$
在 $D(A_u)$ 用 $L$ 恢复 $\mathfrak a$ 后，(16) 等价于 $Q$；在 $D(B_u)$ 恢复 $v$ 后，(17) 等价于 $Q$。这些是普通理想的双向替换。另一二次头为零时仍保整个方程，不丢掉降次纤维。

## 4. 六次平方环境及完整误差

置
$$
Y=\frac{A_u\mathfrak a-4B_uv}{4},\qquad
c_u=u(u^2-3),
$$
$$
P_6(u)=u^6-8u^4+18u^2-10,\qquad
H=Y^2-P_6(u).
\tag{18}
$$
完整身份为
$$
\boxed{16H=L(L-2C_u)+4A_uB_uQ.}
\tag{19}
$$
故原曲线有一个到
$$
\mathscr H=\operatorname{Spec}\mathbb Q[u,Y]/(H)
\tag{20}
$$
的真实态射。环境 (20) 对 $\mathbb Q[u]$ 自由秩二，基为 $1,Y$。以下不把它整体当作原有序极曲线。

定义
$$
N_A=2Y-c_u,\qquad N_V=-2Y-c_u.
\tag{21}
$$
有
$$
N_AN_V=A_uB_u(u^2-1)-4H.
\tag{22}
$$
从 (18) 的真实定义出发还有完整两式
$$
N_A=A_u\mathfrak a-\frac L2,\qquad
N_V=4B_uv-\frac L2.
\tag{23}
$$
它们与 (19) 一起显示全部普通误差；没有先把 $H$ 的根约化或选一个共轭。

## 5. 恰四个无提升点与三个完整逆图

在 (20) 中考察三个开图
$$
D(A_uB_u),\qquad D(B_uN_V),\qquad D(A_uN_A).
\tag{24}
$$
其逆公式分别为
$$
\begin{array}{c|c|c}
\text{图}&\mathfrak a&v\\ \hline
D(A_uB_u)&N_A/A_u&N_V/(4B_u)\\
D(B_uN_V)&B_u(u^2-1)/N_V&N_V/(4B_u)\\
D(A_uN_A)&N_A/A_u&A_u(u^2-1)/(4N_A).
\end{array}
\tag{25}
$$
为证明它们保厚度，可以在尚未置 $H=0$ 前直接检查：第一行 $L=0$、$Q=4H/(A_uB_u)$，且恢复的 $Y$ 正是原 $Y$；第二行 $Q=0$、$L=4H/N_V$、恢复的 $Y$ 减原值为 $H/N_V$；第三行 $Q=0$、$L=4H/N_A$、该差为 $-H/N_A$。因此它们都是普通有余项的双向变换。

(24) 在原 $(Q,L)$ 图上确实全覆盖。除了 (15)，可用
$$
5=B_u+12\mathfrak a v+3Q,\qquad
4=4\mathfrak a v-A_u+Q.
\tag{26}
$$
在 $D(A_u)$，第一式与 (23) 支付 $(B_u,N_A)$ 的单位理想；在 $D(B_u)$，第二式支付 $(A_u,N_V)$。所以这些逆图没有漏掉跨头零面的幂零增厚。

现在精确说明 (24) 的补集。若 $A_u=0$，则
$$
u^2=5,\quad B_u=-7,\quad C_u=4u.
$$
原图上必须
$$
v=\frac u7,\qquad \mathfrak a=\frac7u,\qquad Y=u.
\tag{27}
$$
平方环境却还有 $Y=-u$，这一整个二次共轭点集不能提升。若 $B_u=0$，则
$$
u^2=\frac83,\quad A_u=-\frac73,\quad C_u=-\frac{2u}{3},
$$
原图必须
$$
\mathfrak a=-\frac{2u}{7},\qquad
v=-\frac{35}{24u},\qquad Y=\frac u6.
\tag{28}
$$
另外的 $Y=-u/6$ 同样不能提升。

所以准确结论是
$$
\boxed{
\operatorname{Spec}\mathbb Q[\mathfrak a,u,v]/(Q,L)
\simeq
\mathscr H\setminus
\bigl(V(A_u,Y+u)\cup V(B_u,6Y+u)\bigr).
}
\tag{29}
$$
右侧删去的是四个几何点，按两个完整二次代数保留其共轭说明；不是任意去掉不方便的原位置。反号点本来没有原 $(R,Z)$，(25) 给出准确像和全部厚度。特别不把整 (20) 代替 (29)，也不由 (20) 的秩二断言原开曲线仍对整个 $\mathbb Q[u]$ 有限自由。

## 6. 无穷远、零位置与有序角色

模型 (5) 不要求原 $R$ 或 $Z$ 有限。为明确全部边界，(6)、(12) 直接给
$$
\begin{array}{c|ccc|c|c}
&u&\mathfrak a&v&R&Z\\ \hline
v=0&1&-1&0&\infty&-1\\
v=0&-1&1&0&-1&\infty\\
\mathfrak a=0&1&0&1/5&5&0\\
\mathfrak a=0&-1&0&-1/5&0&5.
\end{array}
\tag{30}
$$
$u^2-1$ 的两个简单因子在特征零互素，所以表也给这些准确闭面的普通分解。原临界模型已有的特殊面排除仍须连其真实来源保留；本篇的底层位置模型先完整保留表中四行。

交换有序角色 $R,Z$ 将
$$
(\mathfrak a,u,v,Y)\longmapsto(-\mathfrak a,-u,-v,-Y).
\tag{31}
$$
这与固定 $u$ 的平方共轭 $Y\mapsto-Y$ 不是同一个变换。原 $R$ 是外部单位值点，$Z$ 是原零点，不能仅用核对称性交换它们在完整梯度中的职责。

旧核论文已证明非对角曲线光滑；本文不重复该结论。标记导数单位始终取原 $e=2$ 所付的那个实际局部导数，不额外倒 $Y$、$P_6'(u)$ 或两平方分支的差。

## 7. 把真实四位置模型整体移到此底环

在 (8) 的两个图取
$$
M_+=\begin{pmatrix}p&\mathfrak a\\v&p\end{pmatrix},
\qquad
M_-=\begin{pmatrix}\mathfrak a&q\\q&v\end{pmatrix}.
\tag{32}
$$
在 $Q=0$ 商中，行列式分别为 $p,q$，均是相应图的单位。它们的第一列代表原 $R$，第二列代表原 $Z$。所以新参数坐标中
$$
R=[1:0],\qquad Z=[0:1].
$$
令 $C_d(M)$ 由
$$
v_d(M\mathbf T)=C_d(M)v_d(\mathbf T)
$$
定义，$v_d$ 仍按升幂齐次顺序。真正的变换核是
$$
\boxed{K_M=C_5(M)^{\mathsf T}KC_5(M).}
\tag{33}
$$
这保留了同一个固定物理 $K$ 的全部位置依赖。不能在 (32) 后继续把数值矩阵 (1) 当成新坐标下的核。

对任一原真实点 $P$，定义
$$
t_P=\frac{[P,Z]}{[R,P]},\qquad
\lambda_P=\frac{[R,P]}{[R,Z]}.
\tag{34}
$$
于是原代表精确满足
$$
P=\lambda_P M(t_P,1)^{\mathsf T},\qquad
v(P)=\lambda_P^5C_5(M)v(t_P).
\tag{35}
$$
本图中 $A,B,C,S$ 都与 $R,Z$ 分离，故 $\lambda_P,t_P$ 均为原差单位。它们在新参数中都是有限非零点，即使其原坐标为无穷远也由同式覆盖。各个原活动尺度只再乘 $\lambda_P^5$；没有新增未知单位假设。

在真实双点的局部参数下，写 $M^{-1}P(\epsilon)=(\xi(\epsilon),\eta(\epsilon))$、$t=\xi/\eta$。有
$$
\frac{d}{d\epsilon}v(P)
=5\eta^4\eta' C_5(M)v(t)
+\eta^5t'C_5(M)v'(t),
$$
$$
t'=-\frac{[P,P']}{\det(M)\eta^2}.
\tag{36}
$$
原 germ 横截性、$\det(M)$ 与 $\eta$ 都已付，故这是保原 value 加项的可逆三角 jet 变换。不能删去 (36) 的第一项。

所有这些变换在曲线变量中把 $M$ 视为固定矩阵；它可以依赖底环中的实际 $R,Z$。完整最高十六系数、第二梯度十一系数分别通过可逆 $C_{15}(M)^{\mathsf T}$、$C_{10}(M)^{\mathsf T}$ 运输。原活动/confluent mean 通过 (35)、(36) 的可逆列变换运输。因而是原生成理想的双向变换，不是仅原节点必要值。

新的矩阵坐标直接保留标记导数：$e_5^{\mathsf T}K_Me_0$ 是原 $k(R,Z)$ 的实际代表；在 $R$ 的局部参数 $w=Y/X$ 下，
$$
\left.\frac{d}{dw}k_M((1:w),(0:1))\right|_{w=0}
=e_4^{\mathsf T}K_Me_0.
\tag{37}
$$
准确 $e=2$ 的原简单 $\mathcal U$-jet 使 (37) 成为单位。这是旧实际导数的像，未倒新的消去范数。

## 8. B/S 两参数与原三次 A/C 恢复仍在同一点

下面在每个 (32) 图中，均使用 (33) 的 $K_M$，并把新有限位置仍记为 $A,B,C,S$。原 $R=\infty,Z=0$。所有活动/标记差、$B,S$、以及前文已付的真交叉配对保留。

用 $k_X(T)=v(X)^{\mathsf T}K_Mv(T)$、$k_R(T)=e_5^{\mathsf T}K_Mv(T)$，定义同一原极式
$$
V(T)=k_{BZ}k_{RB}k_S(T)
-k_{SZ}k_{RB}k_B(T)
-k_{SB}k_{BZ}k_R(T).
\tag{38}
$$
实际原条件给 $V=\zeta f_5$，其中 $\zeta$ 由已刊 Lagrange 原式支付，而不是自由比例。保留尚未置零的 $k_{RZ}$ 时，正确的字面修正是
$$
\widehat V(T)=V(T)
-\frac{k_{SB}k_{BZ}k_{RZ}}B(T-B).
\tag{39}
$$
它在 $T=B,0$ 都字面为零。因此
$$
C_3(T)=\frac{\widehat V(T)}{T(T-B)}
\tag{40}
$$
是完整三次多项式，不涉及除以未知系数。在原条件商中
$$
C_3(T)=\zeta(T-A)^2(T-C).
\tag{41}
$$
(39) 的误差始终是同一个原 $k_{RZ}$ 源，再由 (14) 回到 $L$。

写
$$
C_3/\zeta=T^3+\beta_1T^2+\beta_2T+\beta_3,\qquad
\Delta_3=\beta_1^2-3\beta_2.
$$
已刊真三次恢复在整个原商中给
$$
\Delta_3=(A-C)^2\ \text{为单位},\qquad
A=\frac{9\beta_3-\beta_1\beta_2}{2\Delta_3},
\qquad C=-\beta_1-2A.
\tag{42}
$$
其完整三差商、判别式误差和反向因式均按前引 ff2d4fc §3–6 运输，没有选择某个重根，也保留所有原非零/分离因子。三次判别式必须为零，且后续全部原式仍在同一个恢复的 $A,C$ 上评价。

真 B 一阶条件也一并保留。令
$$
\mathcal J_B(T)=
k_{BZ}\,\partial_Bk_B(T)
-(\partial_Bk_{BZ})\,k_B(T).
$$
两个已刊位置式是
$$
E_A^{\rm pos}=
k_{RA}\mathcal J_B'(A)-k_R'(A)\mathcal J_B(A),
$$
$$
E_C^{\rm pos}=
k_{RA}\mathcal J_B(C)-k_{RC}\mathcal J_B(A).
\tag{43}
$$
所有导数均在固定底环 $M$ 后对真实曲线参数取导；普通回乘矩阵是前引 378c4f3 §2–3 的实际可逆矩阵，再复合 (35)、(36)。保留其原尺度和余项，不把 (43) 作为自由 Gram 方程。

于是本图的四位置部分可用：

1. 整个原 $(Q,L)$ 位置底环，或准确开图 (29)；
2. 同一底环上的两个实际有限非零参数 $B,S$；
3. (38)–(42) 的原三次定义、$\zeta,\Delta_3$ 及全部旧单位；
4. (43)、原三次判别式以及全部完整 $P/N$、活动/confluent mean 和真实尺度

来描述。这是对已有原图的完整坐标运输。它给一个三参数位置接口，但不以参数数目断言临界概形维数或长度。

## 9. 普通返回、重叠图与准确边界

所有定义和消去都已有明确的普通误差：

- (13)–(14) 把新线性式直接回原 $k(R,Z)$ 和定义 $Q$；
- (16)–(17) 是保另一头零面的二次返回；
- (19)、(23)、(25) 给六次平方模型及三个逆图的全部余项；
- (35)–(37) 是原物理向量、真实 jet 和固定核的可逆运输；
- (39) 的修正保留原 $k_{RZ}$，(42) 的完整差商和判别式返回沿用已刊原三次来源。

两个 $p/q$ 图以及三个平方逆图的重叠中，恢复的有序 $R,Z$ 是同一点。原物理代表只差显示的单位倍，完整 $P/N$ 的系数变换可逆，jet 变换为 (36)。因此相应原理想精确拼合，不把跨图的幂零厚度拆成约化分量。

若需要把任一后续多项式式子回乘到旧坐标，使用固定次序的有限差商
$$
F(x_1,\ldots,x_n)-F(y_1,\ldots,y_n)
=\sum_i(x_i-y_i)\,
\frac{F(y_1,\ldots,y_{i-1},x_i,\ldots,x_n)
-F(y_1,\ldots,y_i,x_{i+1},\ldots,x_n)}
{x_i-y_i};
\tag{44}
$$
每个显示商都是多项式，已付分母只乘回其实际幂。由此 (14)、(19)、(23)、(35)–(43) 的全部原来源自动相接，不加入新的谱头逆。

仍须继续施加同一原点的完整条件。本文没有支付 $A_u$ 或 $B_u$ 单头、$Y$、$P_6'$、任何未知判别式范数，未添加外部 $R/S$ 的 mean，也没有把原双次核的对称性升级为完整物理图的角色交换。既有数学首算及其冻结尾均未调用；本篇只包含普通恒等式和显示的可逆坐标图。
