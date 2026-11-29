# unit211 完整原第二梯度的几何六次支持式：四个特殊零点上的真正位置约束

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，没有数学程序执行。** 本篇在已刊真实物理六列模型中提取一个只依赖支撑位置的新必要式。完整原第二梯度迫孤立零点 polar 的平方属于四个活动 polar 的十个二次乘积空间。用固定原核构造的普通系数行列式，除去已知支撑因子后，得到零点位置次数至多六的多项式。

这个几何式在 $Z=0,2,-6,\infty$ 的每个整位置纤维上都不是恒零：本篇给出三个可直接手核的整数核模 $7$ 见证。因此，四个特殊零点的完整原临界支撑，各自必须落在其三维活动位置空间的一个真正闭子集内。本篇不排除这四个整纤维，也不声称新式与已有节点条件代数独立。所有活动乘积降秩及六次式整式为零的纤维均保留。

## 1. 原物理范围与已付单位

使用[真实物理 Hermite 余式稿](R150-appendix-unit211-physical-curve-Hermite-remainders-and-seventeen-complete-gradient-quotient-coefficients.md)、[完整均值梯度稿](R150-appendix-unit211-physical-complete-mean-gradient-and-seventeen-Hermite-quotient-ideal.md)及[真实六列与八个零点 jets](R150-appendix-unit211-isolated-zero-physical-six-frame-eight-gradient-jets-and-nine-coefficient-model.md)。其原支撑是
$$
2A+B+C+Z,
$$
四个几何点互异，活动 $L$ 值及双点 jet 规范为单位，孤立约化点 $Z$ 上 $L=0$。固定原曲线及核为
$$
v(x)=(1,x,x^2,x^3,x^4,x^5)^{\mathsf T},\qquad
K=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{1}
$$
这是[原六模立方 Schur 稿](R150-appendix-six-mode-cubic-bell-third-moment-schur-reduction.md)中的同一个 $K$，$\det K=-25600$。

在一张全有限 chart 中记
$$
k_s(x)=v(s)^{\mathsf T}Kv(x),\qquad
k'_A(x)=\left.\frac{\partial}{\partial s}k_s(x)\right|_{s=A}.
$$
活动原向量 $w_0,w_1,w_B,w_C$ 是 $v(A),v'(A),v(B),v(C)$ 的已付可逆三角变换；没有把它们改成自由 Gram 向量。

保留原 U-atlas 的同一个尺度
$$
U(x)=\gamma_Z k_Z(x),\quad
\gamma_Z^3=\nu_Z/2,\quad
m_Z=U_0\lambda.
\tag{2}
$$
[原 U-value atlas](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21，§1 明确已在当前图排除零点 mean $m_Z=0$，并保 $U_0\ne0$、$\lambda\ne0$。因此
$$
c_Z:=m_Z\gamma_Z^2
\tag{3}
$$
是本物理图的单位。这里不借用 W 分支的 1009 赋值单位。若不作这一局部化，下文的普通恒等式仍成立，但保留左端 $c_Z$，不取消其零支。

已刊完整原恒等式为
$$
\mathscr N(x)=N(g(x))+c_Zk_Z(x)^2,\qquad
-6\mathscr N(x)=\sum_{j=0}^{10}x^j\partial_{H_j}\mathcal Q_3,
\tag{4}
$$
其中 $g_i(x)=w_i^{\mathsf T}Kv(x)$，$N$ 是完整活动二次式，含两个原 $f$ 项。整个第二式是在原物理变量上先求偏导、再作支撑恢复，绝非支撑参数梯度。

## 2. 普通十乘积矩阵与原梯度标签

对四个五次式
$$
p=(k_A,k'_A,k_B,k_C)
$$
按 $0\le i\le j\le3$ 的字典序排列十个乘积。令 $C(p)$ 为它们在 $1,x,\ldots,x^{10}$ 下的 $11\times10$ 系数矩阵。定义
$$
D(A,B,C;Z)=\det[\,C(p)\mid \operatorname{coef}(k_Z^2)\,].
\tag{5}
$$
令 $r(p)=(r_0,\ldots,r_{10})$ 是该十一阶行列式最后一列的余子式行，即
$$
r_j=(-1)^{j+10}\det C(p)_{\widehat j}.
$$
于是以下都是普遍多项式身份：
$$
r(p)C(p)=0,\qquad
D=r(p)\operatorname{coef}(k_Z^2).
\tag{6}
$$
没有假定十列满秩；其秩下降时所有相应余子式照常保留。

因活动 $w$ 只是这四个原向量的已付线性变换，$N(g(x))$ 在上述十个乘积的张成空间内。故 (4) 与 (6) 直接给出
$$
\boxed{
6c_ZD(A,B,C;Z)
=-\sum_{j=0}^{10}r_j(p)\,\partial_{H_j}\mathcal Q_3.
}
\tag{7}
$$
这是完整十一原第二梯度的普通线性组合。反射支、最高梯度、三个 mean 和任意新头均未用于构造 (7)。

特别，在完整原临界商中有
$$
k_Z^2\in\operatorname{span}\{p_ip_j:0\le i\le j\le3\},
\qquad D=0.
\tag{8}
$$
(8) 的空间成员关系来自实际二次式 (4)，不是从行列式为零反推；即使十列降秩也不丢失原要求。本文只提取其必要行列式后果。

## 3. 一次构造的普通四维支撑基

记活动首一四次式
$$
g_4(s)=(s-A)^2(s-B)(s-C)
=s^4+g_3s^3+g_2s^2+g_1s+g_0.
$$
定义 $6\times4$ 的普通矩阵
$$
V_g=
\begin{pmatrix}
1&0&0&0\\
0&1&0&0\\
0&0&1&0\\
0&0&0&1\\
-g_0&-g_1&-g_2&-g_3\\
g_3g_0&g_3g_1-g_0&g_3g_2-g_1&g_3^2-g_2
\end{pmatrix}.
\tag{9}
$$
它的列准确构成
$$
E_g=\ker
\begin{pmatrix}
g_0&g_1&g_2&g_3&1&0\\
0&g_0&g_1&g_2&g_3&1
\end{pmatrix}
$$
的一组自由基；前四行就是单位阵，解最后两坐标不需要任何新分母。

设 $a(s)=(1,s,s^2,s^3)^{\mathsf T}$，则逐坐标有
$$
\boxed{
v(s)=V_ga(s)+g_4(s)\bigl(e_4+(s-g_3)e_5\bigr).
}
\tag{10}
$$
这里 $e_i$ 按零起始编号。第五坐标是普通四次式除法，第六坐标使用
$$
s^5-(g_3g_0+(g_3g_1-g_0)s+(g_3g_2-g_1)s^2+(g_3^2-g_2)s^3)
=(s-g_3)g_4(s).
$$
因此 (10) 在任意非约化系数环中也是精确身份。

写 $V_g$ 四列的 polars 为 $\pi_0,\ldots,\pi_3$，并令
$$
\pi(s,x)=\sum_{i=0}^3s^i\pi_i(x),\qquad
r_s(x)=\bigl(e_4+(s-g_3)e_5\bigr)^{\mathsf T}Kv(x).
$$
由 (10)，
$$
k_s(x)=\pi(s,x)+g_4(s)r_s(x).
\tag{11}
$$
令 $\rho_g$ 为十个 $\pi_i\pi_j$ 的系数矩阵最后一列余子式行，定义
$$
\boxed{
\mathcal E_g(s)=
\rho_g\,\operatorname{coef}_x
\left(2\pi(s,x)r_s(x)+g_4(s)r_s(x)^2\right).
}
\tag{12}
$$
这是完全普通的定义，未除任何行列式。因为 $\pi$ 对 $s$ 至多三次、$r_s$ 对 $s$ 至多一次，得到
$$
\deg_s\mathcal E_g\le6.
\tag{13}
$$

将 (11) 平方，$\pi(s,x)^2$ 的系数被 $\rho_g$ 消去，故
$$
\boxed{
\det[\,C(\pi)\mid\operatorname{coef}(k_s^2)\,]
=g_4(s)\mathcal E_g(s).
}
\tag{14}
$$
这样，已知四次支撑因子的消去本身就有显式普通来源，而不只是稠密开图上的根数论证。

## 4. 完整原六次式身份与位置次数

活动向量属于 $E_g$，所以也可直接把 (4) 写成 $\pi_i\pi_j$ 的组合。于是 (7) 的规范版本是
$$
\boxed{
6c_Zg_4(Z)\mathcal E_g(Z)
=-\sum_{j=0}^{10}(\rho_g)_j\,\partial_{H_j}\mathcal Q_3.
}
\tag{15}
$$
当前物理图上 $c_Z$ 和
$$
g_4(Z)=(Z-A)^2(Z-B)(Z-C)
$$
都是已付单位。故完整原临界商满足新的纯位置必要式
$$
\boxed{\mathcal E_g(Z)=0.}
\tag{16}
$$
在未作这些局部化的普通环中，(15) 原样保留全部左端因子；没有凭稠密性去掉任何零纤维。

还可准确记录活动位置次数。设
$$
W=(v(A),v'(A),v(B),v(C)),\qquad W_{[0,3]}
$$
为它的前四行。由 (9) 的唯一恢复，
$$
W=V_gW_{[0,3]},\qquad
d_{\rm act}:=\det W_{[0,3]}=(B-A)^2(C-A)^2(C-B).
$$
四基变换 $T$ 在十个二次乘积上诱导的行列式为 $(\det T)^5$。这是普遍的 $\det(\operatorname{Sym}^2T)=(\det T)^{4+1}$ 身份：对对角矩阵直接成立，基本幺模变换保持两边，继而是矩阵条目的多项式身份。因此
$$
\boxed{
D=d_{\rm act}^{\,5}g_4(Z)\mathcal E_g(Z).
}
\tag{17}
$$

原 $D$ 对 $B$、$C$ 各至多二十五次：三个交叉乘积各贡献五次、一个平方贡献十次。除 (17) 中对应的十五次活动差因子与一个 $g_4(Z)$ 因子，得
$$
\deg_B\mathcal E_g,\ \deg_C\mathcal E_g\le9.
$$
对于双点 $A$，普通粗计数可改为精确射影 jet 计数：在 $A=1/a$ 图，
$$
v(A)=A^5v_{\rm rev}(a),\qquad
v'(A)=5A^4v_{\rm rev}(a)-A^3v_{\rm rev}'(a).
$$
这两列变换行列式是 $-A^8$，十乘积变换给 $-A^{40}$。因此 $\deg_AD\le40$；再除二十次活动差与二次 $g_4(Z)$，得到
$$
\boxed{
(\deg_A,\deg_B,\deg_C,\deg_Z)\mathcal E
\le(18,9,9,6).
}
\tag{18}
$$
这些是上界，实际降头不删除。无穷远 chart 使用真正同一曲线的值与一阶 jet；(17) 的尺度变换只乘已付非零 chart 因子，不改变所定义的零集合。

对固定活动支撑，若 $\mathcal E_g$ 不是零多项式，则允许的孤立零点在射影直线上至多六个，按重数计。若它的全部系数为零，保留整条零点直线，继续原条件。特别，不能把十乘积满秩偷换成 $\mathcal E_g$ 自动非零，也不能把 (16) 当成充分条件。

## 5. 四个特殊零点上都不是恒零

旧[物理 tangent polars 稿](R150-appendix-original-physical-tangent-polars-never-square-divide.md)已分类原 self 零阶：$0,\infty$ 为四阶，$2,-6$ 为三阶。这里不重新登记该分类，也不重复平方整除否定。下面只证明新式 (16) 在这四个固定 $Z$ 的活动位置空间上各有真正限制。

以下计算全部是显示整数多项式的手工线性代数；没有启动数学源。模 $7$ 仅用于证明某个整数行列式不为零，绝不从有限域空性推断复数图为空。

对三组活动支撑，使用下表的四个等价 polar 基。允许的基变换在模 $7$ 下都可逆。行向量 $h=(h_0,\ldots,h_{10})$ 作用于普通 $x$ 系数。

| 活动支撑 | 四个乘积基所用的五次式 |
|---|---|
| I：$A=\infty,B=0,C=-1$ | $1+x,\ x^2,\ 5x^4-x^5,\ 32x+36x^3+5x^4$ |
| II：$A=\infty,B=1,C=-1$ | $1+x,\ x^2,\ 4x^3-10x^4+x^5,\ 32x+36x^3+5x^4$ |
| III：$A=0,B=1,C=5$ | 模 $7$ 下 $x^3,\ 5x^4-x^5,\ 4+6x^2+5x^4,\ 4x+6x^2+6x^4$ |

其中原值 polars 为
$$
\begin{aligned}
k_0&=5x^4-x^5,&
k'_0&=-32x^3+5x^4-x^5,\\
k_\infty&=-(1+x),&
k'_\infty&=5(1+x+x^2),\\
k_{-1}&=6+38x+63x^2+36x^3+5x^4,\\
k_1&=4-28x+55x^2-44x^3+15x^4-2x^5,\\
k_5&=-4000x+3975x^2-1260x^3+155x^4-6x^5.
\end{aligned}
\tag{19}
$$
这里 $k'_\infty$ 是 reciprocal 局部坐标的真实一阶 polar，未误用有限坐标导数。

将每行四基的十个乘积逐项配对，全部解恰为一维。令自由量 $h_5=1$，所得完整左核分别为
$$
\begin{aligned}
h^{\rm I}&=(6,4,0,0,0,1,4,6,2,1,2),\\
h^{\rm II}&=(5,2,5,2,0,1,1,6,2,0,3),\\
h^{\rm III}&=(2,1,6,6,4,1,0,1,5,4,6)
\qquad\text{在 }\mathbb F_7.
\end{aligned}
\tag{20}
$$
为使秩结论也可直接核查，而不是只展示一个左核，前两行的十个乘积方程可顺次解出
$$
h_4,\ h_3,\ h_6,\ h_7,\ h_2,\ h_1,\ h_0,\ h_8,\ h_9,\ h_{10}
$$
为 $h_5$ 的上述倍数。第三行先由 $x^6$ 得 $h_6=0$，由
$5x^7+6x^8$ 得 $h_8=5h_7$；接着两条与第四基的交叉乘积及其余方程给
$$
(h_5,h_4,h_3,h_9,h_{10},h_2,h_0,h_1)
=(1,4,6,4,6,6,2,1)h_7.
$$
因此三组十列都恰为秩十，而非仅证明了秩至多十。

另外
$$
k_2=48-208x+264x^2-144x^3+35x^4-3x^5.
$$
直接把平方代入 (20)，得到四个非零读数：
$$
\begin{array}{c|c|c}
Z&\text{所用活动支撑}&h(k_Z^2)\pmod7\\ \hline
0&{\rm II}&4\\
2&{\rm I}&5\\
-6&{\rm I}&2\\
\infty&{\rm III}&3
\end{array}
\tag{21}
$$
在第三行，$-6\equiv1\pmod7$，可直接使用 (19) 的 $k_1$。
例如第一行只用
$k_0^2=25x^8-10x^9+x^{10}$，读数是
$4\cdot2-3\cdot0+3=4$；
末行只用 $(1+x)^2$，读数是 $2+2+6=3$。

每组活动四列的原 Gram 也非退化。按真实向量
$(e_5,e_4,v(0),v(-1))$、
$(e_5,e_4,v(1),v(-1))$、
$(e_0,e_1,v(1),v(5))$，
上左二阶块为零，交叉二阶块的行列式分别为
$-5,-10,-16000$。故四阶 Gram 行列式模 $7$ 分别为 $4,2,4$。

所有支撑点在模 $7$ 下仍互异，且 (21) 的零点不在活动支撑内。十列秩十与读数非零，迫完整十一阶行列式非零。因原数据为整数，原特征零行列式也非零。由 (17) 及相应射影 chart，规范六次式在这些点不为零。

某些显示见证位于旧 U-atlas 的活动配对边界，例如 $k_\infty(-1)=0$。它们在此只用于证明整位置多项式不恒零，不被冒充为已满足所有 U-atlas 条件的候选解。非零多项式在不可约活动位置空间的任何非空稠密开图上仍不恒零；因此该非恒零性也适用于当前真正的已付活动配对开图。它不证明新增式在全部旧节点理想模掉后仍代数独立。

结论是：对每一个固定
$$
Z\in\{0,2,-6,\infty\},
$$
完整原临界点的活动位置 $(A,B,C)$ 必落在一个非恒零多项式的零集合内。其位置空间维数至多二；这只计算三维活动位置空间中的支持约束，不是原全部临界点或规范代数的长度界。

## 6. 与当前八 jets、九个剩余系数的精确连接

在[八 jets 稿](R150-appendix-unit211-isolated-zero-physical-six-frame-eight-gradient-jets-and-nine-coefficient-model.md)的同一个原环中，令
$$
J_{\rm jet}=I_{12}+(p_1,\ldots,p_5,n_1,n_2,n_3).
$$
已证明
$$
\mathscr N(x)\equiv
g_4(x)(x-Z)^4S_N(x)\pmod{J_{\rm jet}[x]},
\qquad\deg S_N\le2.
$$
故 (15) 进一步有普通来源
$$
c_Zg_4(Z)\mathcal E_g(Z)\equiv
\sum_{i=0}^2
\rho_g\operatorname{coef}_x\!\left(g_4(x)(x-Z)^4x^i\right)
[S_N]_i
\pmod{J_{\rm jet}}.
\tag{22}
$$
右端剩余的 $J_{\rm jet}$ 标签正是前篇首一 Hermite 除法与零点三角递推所得标签。因此 (16) 使用的确是当前尚需支付的完整原第二梯度信息，具有原十一梯度的 (15) 和现九系数模型的 (22) 两种准确来源。

这里不把 $S_N$ 当成三个自由参数，也不从 (22) 中任选一个未知系数作单位。完整六列、全部二十一 Gram 配对、同一活动迹、原全部最高梯度和原均值梯度始终同时保留。

## 7. 与旧四点 quadric 条件的区别

旧[长度四支撑的二次投影矩阵](R150-appendix-quartic-support-quadric-pencil-and-codimension-two.md)，blob d8522cc9be07ec72a2d9dde008f0bd92a84c4415，处理四个活动 polars 自身是否有非零二次关系，即十乘积列是否降秩。本篇即使在十列满秩处仍要求额外的 $k_Z^2$ 属于它们的张成空间，因而是不同的原必要条件。

本篇未重算旧十二乘十矩阵、旧两个最大子式或任何冻结模尾，也未把六次式的零集合当成原方程的充分解集。下一步必须在真实支持零集合上保留完整原 $P/N/mean$，或者寻找其新的普通原后果；整 unit211 分支及全局不变子空间目标仍未由本篇关闭。
