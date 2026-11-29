# R150：kappa 零支的原非仿射 Cramer 单位与完整参数多项式来源

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**结论范围。** 本篇在三邻、原 $m\ne0$、完整活动 $K_4$ 的 $n=0,\kappa=0$ 恢复商中，把已经由整仿射面排除支付的原二次列系数 $\gamma$，运输为一个新的、只使用原 $\mathcal N,\mathcal P$ 六个系数的显式普通单位。该式不需要重新求 $\mathcal N$ 的代数逆，不选三个点中的某个根，不使用新的泛型假设。

本篇给出全部原参数与有限乘法表达式，以及带原 $C_i-2v_iH_i$ 标签的完整误差。它没有执行数学程序，没有重跑 C51 的冻结资源尾，也没有断言新单位已排除 C41 的任何因子。

## 1. 原对象与已付单位

使用[更正后的 kappa 零支全 mean 双参数恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-two-parameter-curve-and-original-node-input.md)。原四个活动点仍为 $A,B,C,D$，孤立零点仍为 $w$，其原第五个三次矩没有删除。在
$$
n=1-d=0,\qquad\kappa=0
$$
上，原 $\mu Q$ 已付单位，故可用同一齐次缩放取 $\mu=1$。

原三邻值为
$$
v_i=\frac{U_i}{2m},\qquad i=A,B,C.
$$
它们及彼此之差都是既刊原单位；原 D 值 $T_i=G_{iD}$ 的彼此之差也已在 kappa 零恢复中完整支付。因此下面所有评价基都在同一个原商中真正可逆，不是只在稠密泛型点上成立。

原 D 列在邻值基中的定义为
$$
T=\alpha+\beta v+\gamma(v^2-v).
\tag{1}
$$
[整个仿射 D 列排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-entire-affine-nonneighbor-column-is-empty-and-quadratic-coefficient-unit.md)已经给出
$$
1\in(I_{\rm original},\gamma),
\tag{2}
$$
所以 $\gamma$ 是普通单位。本文只使用这个已成结论，不重做其数学调用或更改其历史。

区别两个系数符号：本篇 $\gamma$ 始终是 (1) 的真实原列系数；下面的 $b=3c(1-c)$ 是 kappa 恢复的形状参数，不是 lambda 分支中的 $\mu/k$，也不是原活动权。

## 2. 完整原参数和真三点代数

置
$$
s=1-r,\quad R=-r^2-4t,\quad
A_0=(r+t)(r^2+t),\quad
H_0=4A_0-Rs^2,\quad G_0=3A_0-Rs^2.
\tag{3}
$$
原恢复已经支付
$$
sR H_0G_0(3-R)r
\tag{4}
$$
为普通单位；$t,r+t,r^2+t$ 未被宣布为单位。

沿用
$$
c=\frac{4G_0}{3H_0},\quad
1-c=\frac{Rs^2}{3H_0},\quad
a=2-3c,\quad b=3c(1-c),
$$
$$
\lambda=\frac r s,\qquad h=\frac{t}{cs},\qquad
\omega=\frac{3c^2(1-c)}R,\qquad
p=(2c-1)\lambda+\frac c2.
\tag{5}
$$
这些式子还给出不用 $R^{-1}$ 的直接写法
$$
\boxed{
\begin{aligned}
a&=\frac{2H_0-4G_0}{H_0},&
b&=\frac{4G_0Rs^2}{3H_0^2},&
\omega&=\frac{16G_0^2s^2}{9H_0^3},\\
h&=\frac{3H_0t}{4G_0s},&
p&=\frac{(8G_0-3H_0)r+2G_0s}{3H_0s}.
\end{aligned}}
\tag{6}
$$
故所有下面的有理分母均由真正旧单位支持。

实际三点代数的基为 $(1,x,e)$，其中
$$
T=x+c,\qquad
x^3-ax^2-bx-\omega=0,\qquad
e=x^2-ax-b.
\tag{7}
$$
完整乘法为
$$
x^2=b+ax+e,\qquad xe=\omega,\qquad
e^2=-a\omega+\omega x-be.
\tag{8}
$$
若 $u=(u_0,u_1,u_2)$、$z=(z_0,z_1,z_2)$ 是此基的系数，则
$$
\boxed{\begin{aligned}
(u\star z)_0={}&u_0z_0+b u_1z_1
+\omega(u_1z_2+u_2z_1-a u_2z_2),\\
(u\star z)_1={}&u_0z_1+u_1z_0+a u_1z_1+\omega u_2z_2,\\
(u\star z)_2={}&u_0z_2+u_2z_0+u_1z_1-b u_2z_2.
\end{aligned}}
\tag{9}
$$
这给出了后文全部系数的固定有限有理表达式，没有以形式独立变量替代真实三个点。

## 3. 六个系数必须来自同一个完整四点原 N/P

原内部算子和完整四点算子仍为
$$
\mathsf A=
\begin{pmatrix}
p&-ap-(a^2+b)\lambda-2\omega h&-bp-(\omega+ab)\lambda/2\\
\lambda&p+a\lambda&\omega h\\
h&ah-bp/\omega-(\omega+ab)\lambda/(2\omega)&-2p-a\lambda
\end{pmatrix},
$$
$$
\mathsf D=
\begin{pmatrix}\mathsf A&(c,1,0)^{\mathsf T}\\
(1,a+c,0)&0\end{pmatrix}.
\tag{10}
$$
完整四点函数在 $(1,x,e,D)$ 的坐标为 $(z_0,z_1,z_2,z_D)$；前三坐标用 (9)，第四坐标逐项相乘。其真正 $\tau$ 是
$$
\tau z=z_1+z_D,\qquad
\mathbf 1=(1,0,0,1),
$$
$$
d=\mathsf D\mathbf1=(p+c,\lambda+1,h,1),\qquad
F=1+\lambda/2.
\tag{11}
$$

记
$$
U=-2ap-(a^2+b)\lambda-2\omega h,\quad
V=-\frac{bp+(\omega+ab)\lambda/2}{\omega},\quad
J=-\frac{2p+a\lambda}{\omega}.
$$
实际三角节点行是
$$
\boxed{\mathsf R_x=(U+px+Ve,\ p+\lambda x+he,\ V+hx+Je,\ x+c).}
\tag{12}
$$
在这个完整四点函数上使用原定义
$$
N(X)=\frac12\tau((d-F\mathbf1)X^2)
-(\tau X)\tau(dX)+F(\tau X)^2+\frac14\tau(X\mathsf DX),
$$
$$
P(X)=\frac12\tau X^3-\frac32(\tau X)\tau X^2+(\tau X)^3.
\tag{13}
$$
把 (12) 代入 (13)，再按 (9) 唯一约简，定义
$$
\mathcal N=N(\mathsf R_x)=n_0+n_1x+n_2e,\qquad
\mathcal P=P(\mathsf R_x)=p_0+p_1x+p_2e.
\tag{14}
$$

(3)、(6)、(9)--(14) 是六个系数的完整原参数表达：只有固定的有限加、乘及已付分母，没有求根、矩阵拟逆或额外插值。尤其 (10)--(13) 包含全部第四点交叉项；不能改成内部三点形式来形成 (14)。

原节点记为
$$
H_i=N_i+4m^3v_i^2,\qquad
C_i=P_i+8m^3v_i^3.
$$
故同一个原邻值严格满足
$$
\mathcal E:=\mathcal P-2\mathcal N v
=C-2vH.
\tag{15}
$$
右边三个节点值经真正评价基回到 (7)，给出三个普通原标签。其误差只用已经支付的 D 值差作分母。

## 4. 不重新求逆的明确 Cramer 多项式

在基 $(1,x,e)$ 上乘以 $\mathcal N$ 的真实矩阵为
$$
\boxed{
M_{\mathcal N}=
\begin{pmatrix}
n_0&bn_1+\omega n_2&\omega(n_1-a n_2)\\
n_1&n_0+a n_1&\omega n_2\\
n_2&n_1&n_0-bn_2
\end{pmatrix}.}
\tag{16}
$$
置 $\Delta_N=\det M_{\mathcal N}$。其伴随矩阵第三行逐项为
$$
\begin{aligned}
L_0&=n_1^2-n_0n_2-a n_1n_2,\\
L_1&=-n_0n_1+b n_1n_2+\omega n_2^2,\\
L_2&=n_0^2+a n_0n_1-b n_1^2-\omega n_1n_2.
\end{aligned}
\tag{17}
$$
这些只是实际 $3\times3$ 矩阵的三个余子式，不进行任何新的代数逆运算。定义
$$
\boxed{\begin{aligned}
\mathcal G_\gamma={}&
p_2(n_0^2+a n_0n_1-b n_1^2-\omega n_1n_2)\\
&-p_1(n_0n_1-b n_1n_2-\omega n_2^2)\\
&+p_0(n_1^2-n_0n_2-a n_1n_2).
\end{aligned}}
\tag{18}
$$
写实际 $v=v_0+v_1x+v_2e$，并令 $\mathcal E_j$ 为 (15) 的三个系数。由
$\operatorname{adj}(M_{\mathcal N})M_{\mathcal N}=\Delta_N I$，
有完整、未取商的误差
$$
\boxed{\mathcal G_\gamma-2\Delta_Nv_2
=L_0\mathcal E_0+L_1\mathcal E_1+L_2\mathcal E_2.}
\tag{19}
$$
这说明 (18) 只依赖六个原系数；即使尚未计算 $v=\mathcal P/(2\mathcal N)$，(19) 仍是带原标签的明确恒等式。

原 $N_i=-4m^3v_i^2$，而 $m,v_i$ 均为旧单位，故
$$
\Delta_N=\prod_{i=A,B,C}N_i
$$
是普通原单位。这与旧输入中 $\det M_{\mathcal N}$ 的付款完全一致，不增加未付范数分母。

## 5. 真评价基将原 gamma 单位运输到 Ggamma

固定原三个点的同一顺序，记
$$
\Delta_x=\prod_{i<j}(x_j-x_i),\qquad
\Delta_v=\prod_{i<j}(v_j-v_i).
\tag{20}
$$
由于 $e=x^2-ax-b$，$(1,x,e)$ 的评价行列式恰为 $\Delta_x$；$(1,v,v^2)$ 的评价行列式为 $\Delta_v$。二者都是已付的原单位，没有加入碰撞之外的任何新开图。

在系数基 $(1,x,e)$ 中，由 $T=x+c$ 得
$$
\det[1,v,T]=
\det\begin{pmatrix}1&v_0&c\\0&v_1&1\\0&v_2&0\end{pmatrix}
=-v_2.
$$
另一方面，原 (1) 给
$$
\det[1,v,T]=\gamma\det[1,v,v^2]
=\gamma\frac{\Delta_v}{\Delta_x}.
$$
因此准确的原坐标恒等式为
$$
\boxed{-\Delta_x v_2=\gamma\Delta_v.}
\tag{21}
$$
将 (21) 代入 (19)，得到本篇的完整普通来源：
$$
\boxed{
\Delta_x\mathcal G_\gamma+2\Delta_N\gamma\Delta_v
=\Delta_x\sum_{j=0}^2L_j\mathcal E_j.}
\tag{22}
$$
右边是原三个 $C_i-2v_iH_i$ 的明确有界次数线性组合，评价回填只除旧 $\Delta_x$。左边第二项是原单位。

具体地，在原旧单位的局部环内，令
$$
B_\gamma=-\frac{\Delta_x}{2\Delta_N\gamma\Delta_v}.
$$
则 (22) 给
$$
\boxed{
B_\gamma\mathcal G_\gamma
=1-\frac{\Delta_x}{2\Delta_N\gamma\Delta_v}
 \sum_{j=0}^2L_j\mathcal E_j.}
\tag{23}
$$
故 $\mathcal G_\gamma$ 是完整原商中的普通单位。所有分母都已有原单位恒等式，代入其普通逆并清分母即可返回原理想；没有使用根理想、集合上的不为零或选择某个代数嵌入。

原恢复中使用的 mean 商同样保留普通误差：每个有限有理替换只除 (4) 已付单位，其差由有限差幂式回到原恢复等式。因而 (22)--(23) 不会把恢复商中的身份错误地提升为无来源的原断言。

## 6. 原参数多项式及不涉及新执行的清分母界

(18) 在 (3)--(14) 的固定表达下是唯一的有理函数
$$
\mathcal G_\gamma(r,t)\in\mathbb Q(r,t).
$$
所有其分母只由 $s,H_0,G_0$ 支持。为给出一个完全事前固定的多项式，而不依赖任何约分或程序输出，可置
$$
B=sH_0G_0,\qquad
\boxed{\Gamma_{84}(r,t)=B^{84}\mathcal G_\gamma(r,t).}
\tag{24}
$$
下面的保守次数账说明 $\Gamma_{84}\in\mathbb Q[r,t]$。

说一个有理表达式的分母阶至多 $j$，是指乘 $B^j$ 后属于 $\mathbb Q[r,t]$。由 (6) 可直接核对：

- (9) 每个乘法结构常数的分母阶至多 $4$，其中 $a\omega$ 是所需最大项。
- (10)、(12) 每个矩阵或节点行系数的分母阶至多 $4$；(11) 中 $d,F$ 的分母阶至多 $2$。
- 两个三点代数元相乘，分母阶至多为两者阶之和加 $4$。完整四点乘法的系数本身也是三点代数元时，内层与外层各贡献至多 $4$，故至多再加 $8$。
- 由 (13)，$\mathcal N$ 的三个系数阶至多 $26$，$\mathcal P$ 的三个系数阶至多 $28$。例如 $\tau((d-F)X^2)$ 的阶至多 $2+(4+4+8)+8=26$，$\tau X^3$ 的阶至多 $(4+4+8)+4+8=28$；其余项不超过这些界。
- (17) 的阶至多 $2\cdot26+4=56$，所以 (18) 的阶至多 $56+28=84$。

这里没有执行展开。定义 (24) 已经是一个固定有限多项式表达式；不需要保存其展开系数，也不要求后续程序真的展开这个过大的保守公共分母。由 $B$ 与 $\mathcal G_\gamma$ 的原单位性，$\Gamma_{84}$ 也是普通原单位。

若后续为了新的目标形成 (18) 的实际约简分子 $g_\gamma$ 和分母 $d_\gamma$，必须真实验证
$$
d_\gamma\mathcal G_\gamma=g_\gamma
$$
并把 $d_\gamma$ 的每个因子归入上述旧支持。那时 $g_\gamma$ 可作为新的准确单位支持；不能凭一个未经形成的“Cramer 头”预先删掉参数域。此处没有声称已经完成这些新的数学返回。

## 7. 与旧 C51 资源尾的精确区别

旧完整十四来源输入的固定支持是
$$
r\,sRH_0G_0(3-R)\operatorname{num}(\det M_{\mathcal N}).
\tag{25}
$$
静态读取该源确认其中没有 (18) 的分子或 (24)，也没有把原 $\gamma$ 通过真评价基运输为参数多项式。本文新增的正是 (22) 这个来自整仿射排除和原两种节点的普通来源。

既成 C51 全因子程序只完整关闭前三域，第四个二次三重域仅返回域内 gcd 为一，普通模数／重数／总合成没有返回；三十五次域没有进入。这个资源尾仍冻结。必要 C41 保留全部剩余原重数。

本文没有改变那些完成边界，没有为取因子系数而重跑旧目标，没有以新的存储方式重做冻结合成。新的 $\mathcal G_\gamma$ 是一个可用于后继真实输入的已付原单位，但它是否排除 C41 的任何部分，仍须新的完整普通证明。整个 kappa 零支、一般三邻 K4 及普通不变子空间问题均不由本文宣布完成。
