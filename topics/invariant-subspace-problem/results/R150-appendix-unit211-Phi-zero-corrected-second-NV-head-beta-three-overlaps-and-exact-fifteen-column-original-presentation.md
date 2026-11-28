# R150 补充：第二 NV 头的特殊 beta 三列核与七原商的完整十五列呈示

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 新结论及其使用范围

沿用[真 beta 三规则与两条完整原 lambda 五次](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-beta-three-rules-two-original-lambda-quintics.md)已经实际返回的正确第二 NV 头坐标与系数环。令
$$
R=A[\lambda],\qquad
A=\mathbb Q[u,Q,U^{-1}],
$$
其中 $U$ 是该篇明确列出的旧已付权乘积。当前应用仍限正确 $\Phi=0$、物理 $D\ne0$ 的第二完整 NV 头；代数构造本身不反演几何 $D,\beta,t,\lambda$，也不反演 $C_{37}$。

令七条完整原式为
$$
F=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}),\qquad
\mathcal B=R[\beta,t]/(F).                                      \tag{1}
$$
本篇给一个**精确**的 $R$ 模呈示
$$
\boxed{R^{15}\ \xrightarrow{\ \mathcal M\ }\ R^3\
       \longrightarrow\mathcal B\longrightarrow0,}              \tag{2}
$$
右端三个生成元为 $(1,\beta,t)$。前三列是显式的三条完整 overlap 核；余十二列是四个已成原余式及其真实 $\beta,t$ 倍。这里的三元模不预设自由，未遗漏不相容归约造成的原关系。

该结论是由已成三规则直接作普通代数展开的纸面证明，**没有执行新的矩阵生成、行列式、gcd 或有限理想门**。没有实际展开十五列的新系数载荷，也不把存在性和完整生成公式冒充已执行结果。它独立于两新五次是否生成全部标量消去理想。

## 2. 已成三规则的特殊形状

这次三规则有比一般两个变量三二次更强的结构：
$$
q_1=\beta^2-a_0-a_1\beta,\qquad
q_2=\beta t-b_0-b_1\beta,
$$
$$
q_3=t^2-c_0-c_1\beta-c_2t,\qquad a_i,b_i,c_i\in R.               \tag{3}
$$
具体地，$q_1$ 是原 $E_2$ 除旧权单位；$q_2$ 是
$N_1-2(u-1)E_1$ 减去其 $\beta^2$ 系数乘 $q_1$；$q_3$ 是真正 $E_1$ 除其旧权 $t^2$ 头后，再减去 $\beta^2,\beta t$ 项。

已成源逐项返回正反原身份，因而
$$
(q_1,q_2,q_3)=(E_2,E_1,N_1)
       \quad\hbox{于 }R[\beta,t].                               \tag{4}
$$
$q_1$ 不含 $t$，$q_2$ 除显示的 $\beta t$ 外不含 $t$，是本篇缩小完整核的关键。它们并不要求 $a_0,b_0$ 或其他系数非零。
系数次数上界为
$$
\deg_\lambda(a_0,b_0,c_0)\le2,\qquad
\deg_\lambda(a_1,b_1,c_1,c_2)\le1.                               \tag{5}
$$

记列向量
$$
a=(a_0,a_1,0)^t,\quad b=(b_0,b_1,0)^t,\quad
c=(c_0,c_1,c_2)^t.
$$
在形式三坐标上定义
$$
\mathsf B=[e_\beta,a,b]
 =\begin{pmatrix}0&a_0&b_0\\1&a_1&b_1\\0&0&0\end{pmatrix},
\quad
\mathsf T=[e_t,b,c]
 =\begin{pmatrix}0&b_0&c_0\\0&b_1&c_1\\1&0&c_2\end{pmatrix}.       \tag{6}
$$
此时它们只是依 (3) 写成的形式动作，尚未断言在自由三元模上交换。§4–5 将给出它们真正作用的准确商。

对列 $v=(v_0,v_\beta,v_t)^t$ 写
$$
\widehat v=v_0+v_\beta\beta+v_tt.
$$
直接普通展开有
$$
\beta\widehat v=\widehat{\mathsf Bv}+v_\beta q_1+v_tq_2,\qquad
t\widehat v=\widehat{\mathsf Tv}+v_\beta q_2+v_tq_3.               \tag{7}
$$
所有后续动作都使用 (7) 的原理想来源，不是把形式矩阵当成已经自由的结合代数。

## 3. 三个显式核向量及原式标签

定义
$$
r_1=\mathsf B b-\mathsf T a
 =\begin{pmatrix}a_0b_1-a_1b_0\\ b_0\\-a_0\end{pmatrix},
$$
$$
r_2=\mathsf B c-\mathsf T b
 =\begin{pmatrix}
 a_0c_1+b_0(c_2-b_1)\\
 c_0+a_1c_1+b_1(c_2-b_1)\\
 -b_0
 \end{pmatrix},
\qquad r_3=\mathsf B r_2.                                      \tag{8}
$$
记 $s_1=(r_2)_\beta=c_0+a_1c_1+b_1(c_2-b_1)$。
三条普通原恒等式为
$$
\widehat r_1=(t-b_1)q_1+(a_1-\beta)q_2,                         \tag{9}
$$
$$
\widehat r_2=-c_1q_1+(t-c_2+b_1)q_2-\beta q_3,                  \tag{10}
$$
$$
\widehat r_3=\beta\widehat r_2-s_1q_1+b_0q_2.                   \tag{11}
$$
例如 $tq_1-\beta q_2=\beta b-ta$，将其中 $\beta^2,\beta t$ 的两个原项按 (3) 移回，恰得 (9)；(10) 来自 $tq_2-\beta q_3$。式 (11) 是 (7) 应用于 $r_2$，并用 $(r_2)_t=-b_0$。

因此三向量都属于原前三式理想；再代入 (4) 的真实三角标签，就有 $E_2,E_1,N_1$ 的完整普通来源。没有除 $a_0,b_0,s_1$ 或任何新头。

## 4. 为什么恰三个核向量已经完整

这里先使用一个**确实自由的四元环境**，再证明三元商；两者不能混淆。

令
$$
\mathcal F=R[\beta,t]/(q_1,q_3).
$$
$q_1$ 对 $\beta$ 首一二次且不含 $t$，所以
$R[\beta]/(q_1)$ 自由于 $R$，基为 $(1,\beta)$。
接着 $q_3$ 对 $t$ 首一二次，系数在 $R[\beta]/(q_1)$ 中；即使这个中间环含零因子，首一除法仍唯一。故
$$
\mathcal F\cong R\oplus R\beta\oplus Rt\oplus R\beta t
\quad\hbox{作为 }R\hbox{ 模}.                                  \tag{12}
$$
$q_3$ 的常数系数含 $\beta$、一次 $t$ 系数允许非零，均不影响此顺次首一论证。

在 $\mathcal F$ 记 $\mathscr L=q_2=\beta t-b_0-b_1\beta$。
由于 (12) 是整个代数的 $R$ 基，完整理想 $(\mathscr L)$ 作为 $R$ 模恰由
$$
\mathscr L,\quad\beta\mathscr L,\quad
t\mathscr L,\quad\beta t\mathscr L                              \tag{13}
$$
生成，保所有重根和幂零方向。

$\mathscr L$ 的 $\beta t$ 坐标为一，故先商掉自由单列 $R\mathscr L$，得到准确三元投影
$$
\pi:\mathcal F\longrightarrow R^3,\qquad
\pi(\beta t)=b,\quad \pi(1)=e_0,\quad
\pi(\beta)=e_\beta,\quad\pi(t)=e_t,
$$
且 $\ker\pi=R\mathscr L$。
不需要 $\beta$ 或 $b_0,b_1$ 为单位。

由 (3)、(8) 在四元环境中逐项得到
$$
\pi(\beta\mathscr L)=-r_1,\qquad
\pi(t\mathscr L)=r_2,\qquad
\pi(\beta t\mathscr L)=r_3-(c_2-b_1)r_1.                         \tag{14}
$$
最后一式也可从
$t\mathscr L=\widehat r_2+(c_2-b_1)\mathscr L$ 乘 $\beta$ 并应用 (7) 得到。
因此 (13) 的全部像正是
$$
K=Rr_1+Rr_2+Rr_3.
$$
于是
$$
\boxed{R[\beta,t]/(q_1,q_2,q_3)\ \cong\ R^3/K}
\quad\hbox{作为 }R\hbox{ 模}.                                  \tag{15}
$$
这证明完整核，而不仅是三个必要关系。没有用三元自由性、generic rank 或归约 confluence。

## 5. 所有 beta/t 倍的显式闭合

以下恒等式在完整 $R^3$ 中成立：
$$
\begin{aligned}
\mathsf B r_1&=0,\\
\mathsf T r_1&=(c_2-b_1)r_1+a_1r_2-r_3,\\
\mathsf B r_2&=r_3,\\
\mathsf T r_2&=-c_1r_1+b_1r_2,\\
\mathsf B r_3&=-b_0r_1+a_0r_2+a_1r_3,\\
\mathsf T r_3&=-s_1r_1+b_0r_2+b_1r_3.
\end{aligned}                                                  \tag{16}
$$
故 $K$ 同时被 $\mathsf B,\mathsf T$ 保持。这是完整原 $\beta,t$ 倍闭合，不只是“已选三列看起来足够”。

更一般，直接矩阵展开给四个缺陷：
$$
\mathsf B^2-a_0I-a_1\mathsf B=r_1e_t^t,\qquad
\mathsf B\mathsf T-b_0I-b_1\mathsf B=r_2e_t^t,
$$
$$
\mathsf T\mathsf B-b_0I-b_1\mathsf B=-r_1e_\beta^t,\qquad
\mathsf T^2-c_0I-c_1\mathsf B-c_2\mathsf T=-r_2e_\beta^t.         \tag{17}
$$
所以交换子三列是 $(0,r_1,r_2)$，在 (15) 中确实消失；三个二次关系也在那里消失。它们与 (12)–(15) 的真正代数商完全相符。

这里所有恒等式都是 (3)、(6)、(8) 的有限纸面乘法，不是新数值或符号执行回执。

## 6. 加入四个完整原值，得到十五列

已成唯一输入对 $F_i$，$i=3,4,5,6$，给
$$
F_i=\widehat g_i+\sum_{k=0}^{6}\tau_{ik}F_k,\qquad
g_i\in R^3,                                                     \tag{18}
$$
其中实际标签只在前三原式位置可能非零。$g_3,g_4$ 是完整 $E_3,NV$ 余式，$g_5,g_6$ 是真均值偶、奇余式。因此在 (15) 的商中，四个完整原条件的像正是 $\widehat g_i$，没有少掉其中某个原值部分。

定义三行十五列矩阵
$$
\boxed{
\mathcal M=
[\,r_1,\ r_2,\ r_3,\
g_3,\mathsf Bg_3,\mathsf Tg_3,\
g_4,\mathsf Bg_4,\mathsf Tg_4,\
g_5,\mathsf Bg_5,\mathsf Tg_5,\
g_6,\mathsf Bg_6,\mathsf Tg_6\,].
}                                                               \tag{19}
$$
首先每列都有完整七原标签：$r_j$ 用 (9)–(11) 与 (4)；
$g_i$ 用 (18)；
其两动作使用
$$
\widehat{\mathsf Bg_i}
=\beta\widehat g_i-(g_i)_\beta q_1-(g_i)_tq_2,
$$
$$
\widehat{\mathsf Tg_i}
=t\widehat g_i-(g_i)_\beta q_2-(g_i)_tq_3.                        \tag{20}
$$
这些都是普通多项式恒等式，不把三坐标向量的等式代替真正原来源。

其次，(15) 的真实代数由 $(1,\beta,t)$ 作为 $R$ 模生成。故其中由一个 $\widehat g_i$ 生成的完整理想，恰由
$\widehat g_i,\beta\widehat g_i,t\widehat g_i$ 作为 $R$ 模生成。对四个 $i$ 求和，连同完整核 $K$，即得 (2)。

也可直接验证闭合。若 $v\in R^3$，由 (17)，
$$
\begin{aligned}
\mathsf B(\mathsf Bv)&=a_0v+a_1\mathsf Bv+v_tr_1,\\
\mathsf B(\mathsf Tv)&=b_0v+b_1\mathsf Bv+v_tr_2,\\
\mathsf T(\mathsf Bv)&=b_0v+b_1\mathsf Bv-v_\beta r_1,\\
\mathsf T(\mathsf Tv)&=c_0v+c_1\mathsf Bv+c_2\mathsf Tv-v_\beta r_2.
\end{aligned}                                                    \tag{21}
$$
结合 (16)，(19) 的像被全部 $\beta,t$ 乘法保持。所有更高倍数均在该像中；没有为遗漏的 overlap 留下未证明的无限闭包要求。

此处“十五列”是完整精确呈示公式，不声称十五列独立，也不声称已经逐列展开新系数。新的实际有限模型若使用它，仍应按 (9)–(11)、(18)、(20) 返回对应原标签。

## 7. 次数、同点支持与尚未执行的部分

基权为 $(0,1,1)$。由 (5)，$r_1,r_2$ 的坐标 $\lambda$ 次数分别至多 $(3,2,2)$，$r_3$ 至多 $(4,3,-1)$，最后的 $-1$ 表示恒零。

已成 $g_3,g_4$ 实际次数为 $(3,2,-1)$，$g_5,g_6$ 为 $(2,1,1)$。作用一次 $\mathsf B$ 或 $\mathsf T$ 使总加权次数至多增加一；所以 (19) 的每列加权次数至多四。这给其任一三阶 minor 的 $\lambda$ 次数上界 $4+4+4-(0+1+1)=10$。这里只给普遍上界，没有执行这些 minors；前篇实际两个五次只是其中选定三列对应的两个原必要式。

在任一固定复 $(u,Q,\lambda)$ 点、旧单位非零处，(2) 基变换后准确给七原 $\beta,t$ 商。因此其非零性等价于 (19) 的秩小于三，也等价于所有三阶 minors 同时为零。因为它是有限维非零复代数，这又等价于七原条件存在至少一个**同一点** $(\beta,t)$ 解；不是把多个各自范数零点任意拼接。所有非约化长度也在 (2) 中保留。

这个等价只针对 (1) 的七个必要原式，尚未添加其余 singleton $N/P$ 条件，也未施几何 $D$ 单位。不能据它把七原必要系统称为整个物理系统的充分条件。

若记 $\mathfrak J=\ker(R\to\mathcal B)$，$\mathfrak F=I_3(\mathcal M)$，则
$$
\mathfrak J^3\subseteq\mathfrak F\subseteq\mathfrak J.             \tag{22}
$$
第二个包含由每个三阶伴随恒等式得到：minor 杀全部三个生成元。反向取任意 $a,b,c\in\mathfrak J$；因 $\mathcal B$ 是代数，$a,b,c$ 分别杀整个模，故
$\operatorname{diag}(a,b,c)$ 的三列均在 $\operatorname{im}\mathcal M$。
写成 $\mathcal M P$ 后，Cauchy–Binet 给 $abc\in I_3(\mathcal M)$。这保原同点支持，但不将 Fitting 理想冒称为消去理想本身。

本篇没有算出 $\mathfrak J$ 或全部 $\mathfrak F$，没有进行新的 gcd、投影或排空。所有 $a_0,b_0,c_i$、$\beta$、$C_{37}$ 与前篇两五次首项的零面完整保留。已有八生成及其固定纤维长度结论保持原范围；(2) 解决的是后继计算所需的**完整原三坐标核**，没有新增自由性或全基几何局部化的有限性声明。

