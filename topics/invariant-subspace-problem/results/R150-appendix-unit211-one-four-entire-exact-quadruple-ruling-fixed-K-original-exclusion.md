# unit211 光滑 (1,4) 型的精确四重 ruling 整层排除：唯一 K16 实测、普通四源返回与五系数图合成

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

## 1. 已完成的结论与准确范围

在当前原 unit211 的 U-atlas 中，保留一般双点迹、真实一阶 germ、全部原尺度、原最高及第二梯度、全部实际活动点的 mean 条件。假设真实四坐标五次是光滑 $(1,4)$ 型，原单位点
$$
E=[\mathbf e],\qquad \mathbf e=(1,0,1,1)
$$
落在该曲线上；令 $R$ 为其唯一原像，过 $E$ 的四截 ruling 在 $R$ 具有**精确四重接触**。则这个完整原关联图为空，包括该精确接触图内的全部幂零厚度。

本篇的新增输入是固定原 $K$ 给出的四行五列矩阵、其五余子式以及活动四次的判别式。唯一预登记运行已完成全部三十二乘法列，并在普通 $\mathbb Q[z,r]$ 中实际验证
$$
\boxed{1=A_\Xi\Xi+A_hh+A_{h'}h'+A_{\mathcal D}\mathcal D.}
\tag{1}
$$
下面把 (1) 接回真实活动四次的全部五个系数图，最后给出不选择一个系数为单位的普通合成。

本结论只关闭此前接触分类中的 $e=4$。$e=1$、$e=2$ 以及 $Q(E)\ne0$ 的原图仍然保留。本篇没有把不同接触层之间的非平坦增厚拆成直和，也不声称整个 unit211 或 ISP 已完成。

原接触分类及四重层的准确来源是：

[外部单位点的 ruling 接触分类与完整 double-residual 位置核心](R150-appendix-unit211-one-four-external-unit-point-ruling-contact-classification-and-double-residual-position-core.md)。

该纯稿最终原 blob 为
$$
\texttt{4f4261aa4a1ffd99e6313e23381f521b56f47685},
$$
18,621 B，SHA256
$$
\texttt{3d427429e5c6f0de24b53af6113d2bef3face22c3a84bb0602492e24ad45ae70}.
$$
其 §7 的 nil 提升与 §8 的全部无穷远覆盖是本篇已经付清的原来源，不是本次重新运行的目标。

## 2. 唯一首次身份与全部实际 checkpoint

冻结源码：

- 文件：2026-11-30-unit211-one-four-quadruple-ruling-fixed-K-sixteen-dimensional-position-first-8542.py；
- Git blob：1bc9419bf52524896a3c3fa049b8f8d3543e737b；
- 20,522 B；
- SHA256：f57a1c3f7deb664dafed0344cd6ed2605fc9792ad2ee8d51f1ad45d4b92a9da1。

冻结输入：

- 同 stem 的 -input.md；
- Git blob：7866797012340a3d4e30c8fec981c189db2e1419；
- 14,906 B；
- SHA256：9436ce9f6700122803fff99e9c5cd8bae44ad10cad929f71ae79617bea70e8cb。

二者已于 commit
$$
\texttt{1fb3659faab622e5ecfe76471db14671228e94b4}
$$
登记到 main 后，才发生唯一实际运行：

| 字段 | 实际值 |
|---|---|
| Actions run / job / attempt | 46333349827 / 141567977009 / 1 |
| invocation | ISP-8542-20261130-unit211-four-contact-K16-3895-first |
| 真正执行前 pull | 2026-11-30 01:11:31.815139 UTC，同上 commit；两份 README 未变 |
| 开始 | 2026-11-30 01:11:32.144781 UTC |
| 结束 | 2026-11-30 01:11:35.365458 UTC |
| 驱动实测 elapsed | 3.220544996 秒 |
| source exit / 外部超时 | 0 / false |
| 最大 RSS | 38,200 KiB |
| stdout | 8,878 B，七条完整数学记录 |
| stderr | 0 B |
| Python / 已安装运行库 | 3.12.14 / python-flint 0.9.0 |
| 固定资源 | 源内单时钟 120 秒、地址空间 1 GiB、源外 135 秒 |

源码完全使用标准库，没有调用 flint。START 紧随 import time，alarm 和地址空间限制先于 Fraction 等其余导入；定义、矩阵、全部列及两次普通终端共用同一预算。驱动安装运行库发生在这一次源码预算之外，未改变源码算法。

stdout SHA256：
$$
\texttt{54a5a5efbc66e33269c477c092614bea37bcec411d0b9a36d0405c38cdfaf3bb}.
$$
空 stderr 的 SHA256 是标准空字节摘要
$$
\texttt{e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}.
$$

完整七条数学记录已从该 job 的现成日志只读核对：

| 源内时间，秒 | 已实际完成的记录 |
|---:|---|
| 0.012250741 | 整个 $\Xi/q_R$ 位置环境及 $q_R=J_0h'+\Xi Q_{\rm diff}$ |
| 0.101916785 | 固定 $K$、四行矩阵、五余子式、全部 Cramer 原身份与新 $\mathcal D$ |
| 1.880184132 | 两种子乘全部十六基的三十二列及每列普通余商，全部验证 |
| 1.956758440 | 全三十二列消元结束；实际 rank 16，目标 $1$ 是成员，商维数 0 |
| 2.588887531 | 普通 $\Xi,q_R,h,\mathcal D$ 四源实际返回 $1$ |
| 3.150321132 | 普通 $\Xi,h,h',\mathcal D$ 四源实际返回 $1$，即 (1) |
| 3.150392969 | 精确四重位置环为零；原五图运输声明与准确剩余范围 |

实际计数为：固定 $K$ 的十二条多项式 inverse 身份、四条 $Mc=0$ 身份、一百条 Cramer 标量身份、formedColumns 32、eliminatedColumns 32、normalForms 34、ordinaryEnvironmentReturns 1、ordinaryActualFourSourceReturns 1。

此前源码 a46c4d11d7001061d5f761e181e2c06887ff37d4 及其旧输入没有数学执行。首次之前，仅按已批准要求提前同一时钟并把计算系数输出改为 profile/hash/count；数学公式、三十二列顺序、唯一目标和消元算法没有改变。本次没有失败后重试，没有第二目标，没有旧计算尾的恢复。

可复现系数、完整乘子和矩阵只在本次进程内存中形成并逐系数验证，不提交其 payload。本文及同 stem 小元数据保存定义、源码身份、真实运行身份、次数/项数、计数和摘要。哈希用于标识已验证对象，不代替任何多项式恒等式验证。

## 3. 从完整原梯度到真正的 $h=h'=0$

准确的原代数及迹是
$$
\mathcal A=\mathbb Q[\epsilon]/(\epsilon^2)\oplus\mathbb Q\oplus\mathbb Q,
\qquad
\tau(x)=(1-b-c)x_0+x_1+bx_B+cx_C.
$$
其真实多项式为
$$
P(x)=\frac12\tau((x-\tau(x)\mathbf e)^3),
$$
$$
N(x)=\frac12\tau((d-f\mathbf e)x^2)-\tau(x)\tau(dx)
+f\tau(x)^2+\frac14\tau(xDx),
\qquad d=D\mathbf e,\quad 2f=\tau(d).
\tag{2}
$$
记真正第五截面为 $\mathcal U(s)=\gamma_Zk_Z(s)$。原完整两组系数给
$$
\mathscr P(s)=P(q(s))+\mathcal U(s)^3,\qquad
\mathscr N(s)=N(q(s))+m_Z\mathcal U(s)^2,
$$
$$
4\mathscr P(s)=\sum_{j=0}^{15}s^j\partial_{V_j}\mathcal Q_3,\qquad
-6\mathscr N(s)=\sum_{j=0}^{10}s^j\partial_{H_j}\mathcal Q_3.
\tag{3}
$$
本篇不在外部 $R$ 额外施加一个 mean。使用 (3) 的完整系数，是已刊原最高及第二梯度的普通来源。

在真实 Segre 图中写
$$
q=(XF,YF,XG,YG),\qquad R=[1:0],\quad F(R)\ne0.
$$
精确四重条件为 $G=g_4Y^4$。前篇已经由全部原 $P/N$ 证明：若
$\widehat U=\mathcal U/F=\sum u_i y^i$，则 $I=(u_0,u_1)$ 是幂零理想，$u_2$ 是单位；原第四、第五阶系数为
$$
\frac13
\binom{[y^4]\widehat U^3}{[y^5]\widehat U^3}
=(B+Q)\binom{u_0}{u_1},
$$
$$
B=\begin{pmatrix}u_2^2&0\\2u_2u_3&u_2^2\end{pmatrix},\qquad
Q=\begin{pmatrix}
2u_1u_3+u_0u_4&u_1u_2\\
u_0u_5+2u_1u_4&u_1u_3
\end{pmatrix}.
\tag{4}
$$
$B^{-1}Q$ 的项都属于 $I$，故有限几何级数给 $(B+Q)^{-1}$，准确推出 $u_0=u_1=0$。这一步保留再消去幂零项，不是只取约化支集。

外部条件 $R\ne Z$ 与原 $\gamma_Z$ 的单位性，接
$\mathcal U=\gamma_Za_Z^2h$ 的两次 Leibniz 展开，准确得到
$$
\boxed{h(Z,R)=\partial_Rh(Z,R)=0.}
\tag{5}
$$
所有来源均在同一原点、同一原尺度；真实第一 germ 的 value 加项仍保留。由 (4) 得到 (5) 的普通有限返回只用于精确四重图，未外推到横截或二重层。

## 4. 全部位置边界与固定十六元环境

在余下有限坐标 $z=Z,r=R$ 上，固定原残余三次是
$$
h(z,r)=Ar^3+Br^2+Cr+D_0,
$$
$$
A=-(z+1),\quad B=3z^2+3z+5,\quad
L=z^2-3z+22,\quad C=-zL,\quad D_0=-z^2(z-5).
\tag{6}
$$
以下 $\mathcal D(r)$ 专指新活动四次判别式，不能与 $D_0$ 混名。

前篇已用 (5) 覆盖全部端点。$Z=0$ 时 $h=r^2(5-r)$，外部 $r$ 是单位，而 $3h-rh'=5r^2$；$Z=\infty$ 时齐次残余式为 $-Y^2(X+Y)$，外部根的局部导数是 $-1$。$z=-1$ 时
$$
h=5r^2+26r+6,\qquad (h')^2-20h=556.
$$
若 $R=\infty$、$Z$ 有限，则值与一阶系数为 $A,B$，而
$B-3z(z+1)=5$。这些都是同一原双根面的普通单位身份，不遗漏无穷远或降头。

固定
$$
\begin{aligned}
\Xi(z)={}&B^2L^2-4z(z+1)L^3+4B^3(z-5)\\
&-27z^2(z+1)^2(z-5)^2
-18z(z+1)BL(z-5).
\end{aligned}
\tag{7}
$$
它的次数为八、最高系数为五，$\Xi(0)=9600,\Xi(-1)=13900$；普通 Sylvester 伴随返回
$$
\operatorname{Res}_r(h,h')=(z+1)z^2\Xi.
$$
刚支付的 $z,z+1$ 因此给 $\Xi=0$ 的原来源。这个来源不依赖本次矩阵的满秩。

令
$$
J_0=\frac{\Xi-13900}{41700(z+1)}\in\mathbb Q[z].
$$
分子字面被 $z+1$ 整除，且
$$
3AJ_0=1-\Xi/13900.
\tag{8}
$$
取 $q_b$、$q_c$ 为 $2J_0B$、$J_0C$ 按 $\Xi$ 的普通余式，并定义
$$
q_R=r^2+q_b r+q_c,\qquad
\mathcal B=\mathbb Q[z,r]/(\Xi,q_R).
\tag{9}
$$
全部除法都保实际商；准确有
$$
q_R=J_0h'+\Xi Q_{\rm diff}.
\tag{10}
$$
$\mathcal B$ 是自由十六维 QQ 环，固定基为
$$
1,z,\ldots,z^7,r,zr,\ldots,z^7r.
\tag{11}
$$
它没有被当成域，没有分解 $\Xi$，没有选择任一 $r$ 根，没有删原重数。所有矩阵运算在整个 (9) 上进行。

实际 $\Xi$ 为八次九项；$h,h',q_R$ 的 $(z\text{ 次},r\text{ 次},\text{总次},\text{项数})$ 分别为
$(3,3,4,10)$、$(3,2,3,8)$、$(7,2,8,17)$。这些是实际已完成记录，不是预算估计。

## 5. 新固定 $K$ 来源和真实活动四次

按系数顺序 $Y^5,XY^4,\ldots,X^5$，固定原核为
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
\tag{12}
$$
若 $Kn=f$，使用的普通常数 inverse 是
$$
\begin{aligned}
n_3&=(f_0-f_1)/32,& n_2&=f_4/5+f_5,\\
n_1&=-(f_3+4n_2+8n_3)/32,& n_0&=-f_5-n_1,\\
n_4&=(f_2-54n_2+4n_3)/5,& n_5&=5n_4-f_0.
\end{aligned}
\tag{13}
$$
没有未知多项式分母。

四重 ruling 给原四截面空间中的真实包含
$$
a_R^4H^0(\mathcal O(1))\subset W_4.
\tag{14}
$$
在前节已付有限 $r$ 图取
$$
f_Y=(X-rY)^4Y,\quad f_X=(X-rY)^4X,\quad
u=K^{-1}\operatorname{coef}(f_Y),\quad
v=K^{-1}\operatorname{coef}(f_X).
$$
真实活动四次是
$$
g=a_A^2a_Ba_C=\sum_{i=0}^4g_iX^iY^{4-i}.
\tag{15}
$$
其两个五次 $gY,gX$ 消灭真实四活动列。特别是在 double $A$ 列上，
$g(A)=g'(A)=0$ 同时消去 value 与 derivative，故完整
$\alpha_Av(A)+\beta_Av'(A)$ 原 germ 不被替换成一个自由或裸 derivative 列。

于是 (14) 在同一原六维系数空间内准确给
$$
M(r)g=0,\qquad
M=
\begin{pmatrix}
u_0&u_1&u_2&u_3&u_4\\
u_1&u_2&u_3&u_4&u_5\\
v_0&v_1&v_2&v_3&v_4\\
v_1&v_2&v_3&v_4&v_5
\end{pmatrix}.
\tag{16}
$$
它不是可自由指定的 Gram 矩阵。所有五个 $g_i$ 图都保留，包括 $B$ 或 $C$ 在无穷远和某个仿射最高次系数为零。

## 6. 全部 Cramer 关系与六次判别差商

令 $M_j$ 是删除第 $j$ 列后的 $4\times4$ 矩阵，
$$
c_j=(-1)^j\det M_j,\qquad 0\le j\le4.
\tag{17}
$$
若 $i\ne j$，令 $\ell(i,j)$ 为第 $i$ 列在 $M_j$ 中的实际位置，并置
$$
L_{ji}=(-1)^{j+1}\operatorname{row}_{\ell(i,j)}\operatorname{adj}(M_j),
\qquad L_{jj}=0.
$$
伴随恒等式准确给
$$
\boxed{c_i g_j-c_jg_i=L_{ji}(Mg).}
\tag{18}
$$
源码先完成所有五图、二十行和一百个标量系数身份的普通检查。没有反演 $c_j$，所以 $M$ 降秩、全部 cofactors 同时为零的情形也保留。

对一般二元四次的升幂系数 $t=(t_0,\ldots,t_4)$，定义
$$
I(t)=12t_0t_4-3t_1t_3+t_2^2,
$$
$$
J(t)=72t_0t_2t_4+9t_1t_2t_3
-27t_0t_3^2-27t_4t_1^2-2t_2^3,
$$
$$
\Delta_4(t)=4I(t)^3-J(t)^2=27\operatorname{disc}_{\rm binary\,quartic}(t).
\tag{19}
$$
新原必要多项式取
$$
\mathcal D(r)=\Delta_4(c_0(r),\ldots,c_4(r)).
\tag{20}
$$
实际完成结果为八十一次、六十八项，SHA256
$$
\texttt{6fe630f4c81935fcb7aa82d35810ddc206388d3d903bafbc429c9c21824a090b}.
$$
五个 cofactor 的实际次数依次 $14,14,14,13,12$，项数依次 $11,12,13,12,11$。矩阵 $M$ 实际最大 entry 次数为四、总项数六十。

为保普通原乘子，固定由坐标 $0$ 到 $4$ 的逐项替换，写
$$
F(x)-F(y)=\sum_{i=0}^4(x_i-y_i)\delta_iF(x,y).
$$
$\delta_iF$ 用 $(x_i^n-y_i^n)/(x_i-y_i)=\sum_{\ell=0}^{n-1}x_i^{n-1-\ell}y_i^\ell$ 的普通多项式定义，并不反演差值。于是
$$
\Gamma_i=
4(I_x^2+I_xI_y+I_y^2)\delta_iI-(J_x+J_y)\delta_iJ
$$
满足 $\Delta_4(x)-\Delta_4(y)=\sum_i(x_i-y_i)\Gamma_i$。代入
$x_i=g_jc_i,\ y_i=c_jg_i$，结合 (18)，完整得到
$$
\boxed{
g_j^6\mathcal D-c_j^6\Delta_4(g)
=\sum_{i=0}^4\Gamma_iL_{ji}(Mg),\quad j=0,\ldots,4.
}
\tag{21}
$$
实际活动 $g=a_A^2a_Ba_C$ 的 $\Delta_4(g)=0$ 是齐次普通恒等式，double $A$ 位于无穷远也成立。因此 (21) 给的是五条 $g_j^6\mathcal D$ 的真实原来源，不是假设某个 cofactor 或某个 $g_j$ 单位。

## 7. 三十二列及两次真实普通终端

源码先把 $h$、$\mathcal D$ 分别乘全部 (11) 的基；固定顺序为先十六条 $h$ 列，再十六条 $\mathcal D$ 列。每次普通降次保留
$$
F=F_{\rm nf}+Q_\Xi\Xi+Q_q q_R.
\tag{22}
$$
完整三十二列在目标测试以前已形成并逐条核验。它们的像恰是有限环 $\mathcal B$ 中的理想 $(h,\mathcal D)$，并没有用 Fitting 理想替代 annihilator。

实际矩阵是 $16\times32$，有 512 个非零 entry，profile SHA256
$$
\texttt{3c567940470f77b1395331b1b9de1fe2b793b41dcef47eb49f940e49062ce411}.
$$
实际秩为十六。唯一固定目标 $1$ 的三十二维回代向量有十六个非零 entry。尽管最后原 $h,\mathcal D$ 乘子只需 $z$ 的七次多项式，源码仍处理全部三十二列，未事后选择较小问题。

第一次完整普通终端是
$$
1=M_\Xi\Xi+M_q q_R+M_hh+M_{\mathcal D}\mathcal D.
\tag{23}
$$
它不是只在 normal form 中判零。全部四个普通乘子实际形成并回乘验证后，才用 (10) 得到
$$
\boxed{
1=(M_\Xi+M_qQ_{\rm diff})\Xi
+M_hh+(M_qJ_0)h'+M_{\mathcal D}\mathcal D.
}
\tag{24}
$$
程序再次在未取商的 $\mathbb Q[z,r]$ 中逐系数核 (24)。

(24) 的四个实际乘子依 $\Xi,h,h',\mathcal D$ 顺序：

| 原源 | $z$ 次数 | $r$ 次数 | 总次数 | 项数 | SHA256 |
|---|---:|---:|---:|---:|---|
| $\Xi$ | 16 | 81 | 94 | 1382 | 70d3638d11213f3c6307a263a442c2e17f4a241b68c8ddaa8197e713213e6f8a |
| $h$ | 7 | 0 | 7 | 8 | 10d763fa9cefefe0492fc2cb08c1acd11a897fba3c99f1fe755cbdd05b0cef42 |
| $h'$ | 21 | 79 | 99 | 1753 | a88186e0c68a259f83b9b051bb575282930d5d993f2d9d5e478e85780f77806b |
| $\mathcal D$ | 7 | 0 | 7 | 8 | abdc4485561f0590777ad71c12b36a4a70e698339c2cdbeb2e25a27d43637850 |

这些 profile 是实测；没有以它们臆造完整系数 payload。完整普通身份在该唯一进程中已形成并验证，源码定义和精确运行身份足以复现，本文不需要第二次执行。

## 8. 五个系数图的完整普通拼合

令 $\mathscr R$ 是当前原参数图在已付几何单位处的环，$\mathscr I$ 是同一精确四重图的完整原条件理想。所有位置的 $\mathbb P^1$ 因子先取通常的 primitive 齐次代表图；这只是对原线丛的局部平凡化，未要求某个 $g_j$ 非零。

在 $\mathscr R/\mathscr I$ 中，(5)、(7) 的原返回给
$h=h'=\Xi=0$，而 (16) 与实际 double $A$ 给 $Mg=0,\Delta_4(g)=0$。把实测 (24) 乘 $g_j^6$，使用完整 (21)，得到
$$
\boxed{g_j^6\in\mathscr I,\qquad j=0,\ldots,4.}
\tag{25}
$$
更明确地，若 $C_\Xi,C_h,C_{h'}$ 是前篇各自返回原条件的普通乘子向量，$\mathbf M_\ell$ 是 (16) 四行的原向量，则 (25) 由
$$
g_j^6(A_\Xi C_\Xi+A_hC_h+A_{h'}C_{h'})
+A_{\mathcal D}\sum_i\Gamma_i\sum_\ell (L_{ji})_\ell\mathbf M_\ell
$$
及 $A_{\mathcal D}c_j^6\Delta_4(g)$ 的零恒等式组成。所有分母仍只属于原已付单位，固定 $K$ 常数及前篇明确支付的位置头；没有引入 $g_j^{-1}$ 或 $c_j^{-1}$。

现在证明五个 $g_j$ 在每个 primitive 因子图上共同生成单位理想。对任意极大理想 $\mathfrak m\subset\mathscr R$，每个 $a_A,a_B,a_C$ 的两系数中至少一个模 $\mathfrak m$ 非零；因此它们都是剩余域上的非零线性形式。该域的多项式环是整环，所以
$$
a_A^2a_Ba_C\not\equiv0\pmod{\mathfrak m}.
$$
故五个 $g_j$ 不可能同时属于 $\mathfrak m$。若 $(g_0,\ldots,g_4)$ 是真理想，它必包含于某个极大理想，矛盾。因此
$$
(g_0,\ldots,g_4)=\mathscr R,\qquad
\sum_{j=0}^4\eta_jg_j=1
\tag{26}
$$
有环内的普通系数 $\eta_j$。这不是在剩余域选择一个 $g_j$ 取逆，也没有把 reduced 信息当作某一厚图的参数节。

由五个变量的鸽巢计数，总次数二十六的任何单项式至少有一个指数为六：
$$
1=\left(\sum_{j=0}^4\eta_jg_j\right)^{26}
\in(g_0^6,\ldots,g_4^6).
\tag{27}
$$
若要把 (27) 写成完全指定的组合，把每个多重指标
$|\alpha|=26$ 分配给最小的满足 $\alpha_j\ge6$ 的 $j=\iota(\alpha)$，并定义
$$
B_j=\sum_{\substack{|\alpha|=26\\\iota(\alpha)=j}}
\frac{26!}{\alpha_0!\cdots\alpha_4!}
\left(\prod_{i=0}^4\eta_i^{\alpha_i}\right)
g_j^{\alpha_j-6}\prod_{i\ne j}g_i^{\alpha_i}.
$$
准确有
$$
\sum_{j=0}^4B_jg_j^6=1.
\tag{28}
$$
把五条 (25) 代入即得到 $\boxed{1\in\mathscr I}$。在未局部化的普通参数环中清这些已经付费的原单位分母，只得到同一原单位的正幂；反向再用既刊单位来源即可。这是全部五图的普通原合成，不需要把 source 改成五次执行。

本段从未使用 $\Xi$ 可分、$M$ rank 恰四、某个 cofactor 非零、某一个 $g_j$ 恒为单位或选择一个代数根。因而所有原重数、rank 降落及精确四重图内部的幂零项都由同一个单位身份消去。

## 9. 完整范围与后续余图

本次已付的是
$$
\boxed{\text{原光滑 $(1,4)$、$E\in C_4$ 图的精确四重 ruling 层为空。}}
$$
其依据依次是完整原 $P/N$ 的 nil 提升、固定 $K$ 的真实活动包含、唯一十六元整环中的两个普通终端，以及五个六次图源的二十六次幂合成。这里没有借自由 Gram、任意参数 mean 或裸支集替代原临界理想。

此前已闭 $e=3$；本篇新增关闭 $e=4$。仍需保持横截 $e=1$ 的整个 étale 三次余根代数、$e=2$ 的完整二次余根与 primitive-cube 相容、全部权重与原尺度，以及 $Q(E)\ne0$ 的其余图。跨接触层的非平坦变形仍属于原完整关联，不能以本篇一个精确闭层的单位身份宣称全图已空。

本次唯一实际源码保持冻结，不再运行。没有未完成的 K16 子任务需要续算；下一实质工作来自上述未闭原图。
