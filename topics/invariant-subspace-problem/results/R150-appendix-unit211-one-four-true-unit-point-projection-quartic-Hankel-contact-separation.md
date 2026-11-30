# unit211 光滑 (1,4) 的真实单位点投影：横截层的 Hankel 单位、二重层的普通核与整余二次

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**纯证明；本篇没有数学程序执行。** 它处理精确四重 ruling 已闭之后仍然开放的 $e=1,2$ 两层。这里的三阶行列式由固定原 $K$、真实五列及真实单位点 $R$ 定义，不使用旧 Hcal、二十列或 K16 的计算尾。

主要结论是同一固定位置多项式在两个准确接触层中的不同原行为：
$$
e=1:\quad \Theta_R\text{ 是原条件环的单位};
\qquad
e=2:\quad \Theta_R=0,\quad I_2(\mathcal H_R)=(1).
\tag{1}
$$
第二式保留余二次的全部重根和幂零厚度。第一式保留原 $\mathcal U(R)$ 的平方零误差，不先假设它精确为零。两式并未把跨接触层的非平坦增厚拆成直和，也不宣布任何一个剩余层排空。

## 1. 原范围、五列和一个完全确定的 Hankel 多项式

沿用已刊：

- [外部单位点的接触分类及完整原返回](R150-appendix-unit211-one-four-external-unit-point-ruling-contact-classification-and-double-residual-position-core.md)，最终原 blob 4f4261aa4a1ffd99e6313e23381f521b56f47685；
- [三条半权 ruling 原排除](R150-appendix-unit211-one-four-three-half-weight-rulings-original-mean-exclusion.md)，原 blob 1ffbc7eaf52c3b4fc355ebe7af8d3b693c2c44a1；
- [精确四重层的固定 K 原排除](R150-appendix-unit211-one-four-entire-exact-quadruple-ruling-fixed-K-original-exclusion.md)，原 blob 2b2b3ed61f44dc66b8dd5625e1f71b23d463a618。

原四坐标曲线是光滑 $(1,4)$ 五次，$E=[(1,0,1,1)]$ 位于其上，唯一原像 $R$ 满足
$$
R\notin\{A,B,C,Z\},\qquad q(R)=\kappa\mathbf e,\quad \kappa\text{ 为单位}.
\tag{2}
$$
原五列包括真实 double $A$ 的 value 与完整 first germ、两个 simple 活动列及零点列。相应五截面空间为
$$
W_5=\operatorname{span}(q_0,q_1,q_B,q_C,\mathcal U)
\subset H^0(\mathbb P^1,\mathcal O(5)).
$$
完整 first germ 的 derivative 系数是原单位；value 加项没有删除。

取各位置的 primitive 齐次线性形式 $a_T$，令
$$
f_5=a_A^2a_Ba_Ca_Z,\qquad
n=K^{-1}\operatorname{coef}(f_5).
\tag{3}
$$
这里 $K$ 就是前篇的固定原六阶核，系数顺序是 $Y^5,XY^4,\ldots,X^5$。因为 $f_5$ 在 $A$ 有二重零点，它同时消灭 $v(A)$ 和任何真实
$\alpha_Av(A)+\beta_Av'(A)$。在 $B,C,Z$ 的值也为零。因此
$$
W_5=\ker\bigl(F\longmapsto n\cdot\operatorname{coef}F\bigr).
\tag{4}
$$
这个等式来自真实 confluent 五列，不是把一个自由超平面另加给物理模型。

$f_5$ 的系数共同生成单位理想：模任意极大理想，五个 primitive 线性因子的乘积仍是非零多项式。固定 $K$ 可逆，故 $n_0,\ldots,n_5$ 也共同生成单位理想。

定义真实投影函数
$$
\ell_R(T)=n\cdot\operatorname{coef}(a_RT),
\qquad T\in H^0(\mathbb P^1,\mathcal O(4)).
\tag{5}
$$
它的对称双线性配对作用在二次形式上：
$$
\mathcal H_R(U,V)=\ell_R(UV),\qquad
U,V\in H^0(\mathbb P^1,\mathcal O(2)).
\tag{6}
$$
在固定有限 $R=[r:1]$ 图，取 $a_R=X-rY$，则
$$
m_i=n_{i+1}-rn_i,\quad 0\le i\le4,
$$
$$
\boxed{
\mathcal H_R=
\begin{pmatrix}
m_0&m_1&m_2\\
m_1&m_2&m_3\\
m_2&m_3&m_4
\end{pmatrix},\qquad
\Theta_R=\det\mathcal H_R.
}
\tag{7}
$$
在 $R=\infty=[1:0]$ 的相应图，$a_R=Y$，所以 $m_i=n_i$。这两式都是原 $K^{-1}f_5$ 的确定普通式，不计算旧位置投影。齐次地，(7) 是位置多次数 $(6,3,3,3,3)$ 的截面，依次对应 $(A,B,C,Z,R)$；此处只是其定义次数，不预报展开后非零项或因子。

## 2. 真实单位点投影及其平方零修正

在真实 Segre 图内、对参数作一个可逆坐标变换，把 $R$ 写为 $[1:0]$，并将四个 $q$ 坐标写成
$$
q=(XF,YF,XG,YG),\qquad F(R)=F_0\text{ 为单位},\quad G(R)=0.
\tag{8}
$$
这是同一实际四截面空间的基变换，所有 $P,N$ 及其标签随之运输。$F,G$ 是基点自由的四次 pencil；没有新增自由系数曲线。

真实单位点在这些四坐标中为第一坐标方向。设
$$
\rho=\mathcal U(R)/F_0.
$$
由于原 $N(\mathbf e)=0$，完整第二梯度在 $R$ 给
$$
m_Z\mathcal U(R)^2=0,\qquad \boxed{\rho^2=0}.
\tag{9}
$$
这不允许先置 $\rho=0$。

为得到真的四次截面，必须先减去实际 value：
$$
V=\frac{\mathcal U-\rho XF}{Y}.
\tag{10}
$$
分子在 $R$ 精确为零，故 (10) 是普通齐次四次，不含 $Y^{-1}$ 的新局部化。真实投影后的四次线性系为
$$
W'_4=\{T:YT\in W_5\}
=\operatorname{span}\bigl(F,\ XG/Y,\ G,\ V\bigr)
=\ker\ell_R.
\tag{11}
$$
原 $q_0(R)=F_0$ 的单位还准确保证 $\ell_R$ 是 primitive 函数。确切地，对任意五次 $H$，
$$
H-\frac{H(R)}{F_0}XF
$$
被 $Y$ 整除，而 $\ell_n(XF)=0$。因此 $\ell_n$ 的像等于 $\ell_R$ 的像；由 (3) 的 primitive 性，
$$
\ell_R(H^0(\mathcal O(4)))=\mathscr R.
\tag{12}
$$
这里 $\mathscr R$ 是相应原参数图的环，仍含其幂零项。没有在一个剩余域中选择中心后再假装得到环内函数。

原最高及第二完整身份仍为
$$
\mathscr P=P(q)+\mathcal U^3,\qquad
\mathscr N=N(q)+m_Z\mathcal U^2,
$$
$$
4\mathscr P=\sum s^j\partial_{V_j}\mathcal Q_3,\qquad
-6\mathscr N=\sum s^j\partial_{H_j}\mathcal Q_3.
\tag{13}
$$
下文只用这些完整系数及其原余式。没有在外部 $R$ 施加一个未登记的 mean。

令 $m=m_Z$。在四截 ruling $q_2=q_3=0$ 上，记真实限制为
$$
P|_L=\pi q_1^3,\qquad N|_L=q_1(\alpha q_0+\beta q_1).
\tag{14}
$$
$\alpha,\beta,\pi$ 是同一原 $P,N$ 的系数。前篇对各接触层已经分别付清所需单位；下文不会跨层迁移它们。

## 3. 残余有限代数中的 $F$ 为什么为单位

在精确接触 $e$ 图写
$$
G=Y^eH_{4-e},\qquad H_{4-e}(R)\text{ 为单位}.
$$
因此 $H_{4-e}$ 的仿射最高系数是单位，所有残余根都保在同一个首一有限代数中，且 $Y$ 在其上是单位。

$F$ 与 $G$ 在任意原几何纤维上没有共同零点，否则 (8) 的四个实际截面同时为零，与当前光滑 $(1,4)$ 的基点自由原图矛盾。故它们的普遍 Sylvester resultant 在该图的任何极大理想模下非零，因而是该原条件环的单位。这不是删除一个未知 resultant 零面；该零面已由本图的基点自由定义排除。

普遍伴随身份于是给 $F$ 在整余代数
$$
\mathscr R[z]/(H_{4-e}(z,1))
$$
中的普通 inverse。所有根和原重数同时保留。以下使用 $F$ 的整代数范数时，只用其乘法矩阵及这个已说明的 inverse；不反演一个未经支付的 norm。

## 4. 横截 $e=1$：完整三次代数和原 $\rho$ 误差

现取 $G=YH_3$。前篇已在该整层证明
$$
\alpha,\pi,m\text{ 均为单位}.
$$
在余三次上置
$$
z=X/Y,\qquad u=\mathcal U/(YF).
$$
(13) 的原余式精确给
$$
u^3+\pi=0,\qquad mu^2+\alpha z+\beta=0.
\tag{15}
$$
并且完整余代数双向为
$$
\mathscr K_3=\mathscr R[u]/(u^3+\pi),\qquad
z=-\frac{mu^2+\beta}{\alpha},\qquad
u=-\frac{(\alpha z+\beta)^2}{m^2\pi}.
\tag{16}
$$
它是整个 étale 三次代数，不选择一个根，不预加一个三次单位根。

因为 (11) 包含 $XH_3,YH_3$，$\ell_R$ 因子化为 $\mathscr K_3$ 上的函数 $\ell$。它仍 primitive，且
$$
\ell(F)=0,\qquad \ell(V)=0.
$$
由 (10) 的**真** value 修正，在 $\mathscr K_3$ 中有
$$
V/F=u-\rho z.
\tag{17}
$$
定义
$$
\psi(T)=\ell(FT),\qquad
\Lambda=\psi(u^2),\qquad \eta=\rho m/\alpha.
$$
由于 $F$ 是整代数单位，$\psi$ 仍 primitive。(16)–(17) 逐项给
$$
\psi(1)=0,\qquad
\psi(u)+\eta\psi(u^2)=0,\qquad \eta^2=0.
$$
因此
$$
(\psi(1),\psi(u),\psi(u^2))=\Lambda(0,-\eta,1).
\tag{18}
$$
primitive 性在环内直接付 $\Lambda$ 单位，未把它作为新的头假设。

在基 $(1,u,u^2)$ 中，配对 $\psi(UV)$ 的完整矩阵是
$$
B_\psi=\Lambda
\begin{pmatrix}
0&-\eta&1\\
-\eta&1&0\\
1&0&\pi\eta
\end{pmatrix}.
$$
其普通行列式为
$$
\boxed{\det B_\psi=-\Lambda^3(1+\pi\eta^3)=-\Lambda^3.}
\tag{19}
$$
最后等号使用原 (9)，不是把 $\rho$ 擅自删掉。原误差即使非零，也完整留在矩阵里并确切相消。

从二次基 $(1,z,z^2)$ 到 $(1,u,u^2)$ 的矩阵为
$$
C=
\begin{pmatrix}
1&-\beta/\alpha&\beta^2/\alpha^2\\
0&0&-m^2\pi/\alpha^2\\
0&-m/\alpha&2\beta m/\alpha^2
\end{pmatrix},
\qquad
\det C=-m^3\pi/\alpha^3.
\tag{20}
$$
若 $M_F$ 是 $\mathscr K_3$ 中乘 $F$ 的矩阵，则
$B_\psi=B_\ell M_F$；而 $\mathcal H_R=C^{\mathsf T}B_\ell C$。不作任何未知逆，取这两个普通矩阵身份的行列式，得
$$
\boxed{
\alpha^6\operatorname{Norm}_{\mathscr K_3/\mathscr R}(F)\,
\Theta_R=-\Lambda^3m^6\pi^2.
}
\tag{21}
$$
右端每个因子已准确为单位，故
$$
\boxed{\Theta_R\text{ 在完整横截原图中为单位。}}
\tag{22}
$$
(21) 同时提供普通乘法返回；它不只是说每个几何点上的行列式不为零。

所有矩阵都是至多三维的普遍公式。本篇没有实际计算 $F$ 的 norm、展开固定位置 $\Theta_R$、运行新的行列式程序或调用任一冻结尾。

## 5. 横截投影四次的几何，及其准确使用范围

在约化几何纤维上 $\rho=0$。利用 (15)，
$$
(\alpha X+\beta Y)V-m\pi YF
$$
被 $H_3$ 整除。设其负商为二次 $Q_2$。对实际四次坐标
$$
(x_0,x_1,x_2,x_3)=(F,XH_3,YH_3,V)
$$
得到
$$
(\alpha x_1+\beta x_2)x_3-m\pi x_0x_2+Q_2(x_1,x_2)=0.
\tag{23}
$$
这个 quadric 的两个交叉头为 $\alpha$ 与 $-m\pi$；对称矩阵行列式为 $(m\pi\alpha)^2/16$，所以它光滑。

这里也可直接证明投影曲线光滑，不用一个未经说明的亏格论证。在 $H_3\ne0$ 处，$(x_1:x_2)=(X:Y)$ 恢复原参数并给非零导数。在三个 $H_3$ 根处，(16) 给三个不同的 $u$ 值，所以 $(F:V)=(1:u)$ 将它们分开；$H_3$ 的简单零又给非零横向导数。故这条真实投影四次没有节点、尖点或隐藏第二支；其在光滑 quadric 上的类型为 $(1,3)$。

本段的几何描述仅用于纤维。厚度中的实际结论由 (18)–(21) 给出，不能用 $\rho=0$ 的几何图替代它。

## 6. 精确二重 $e=2$：三条普通递推令 $\Theta_R$ 为零

现取 $G=Y^2H_2$。前篇已由完整原 $P/N$ 精确证明
$$
\mathcal U(R)=0,\qquad
\pi,\beta\text{ 为单位},\qquad
u_*=\frac{m\pi}{\beta}\text{ 为单位}.
$$
并且在 $R$ 的一阶斜率满足
$$
\frac{\mathcal U/Y}{F}(R)=\zeta u_*,
\qquad
\zeta^2+\zeta+1=0,\quad \zeta-1\text{ 为单位}.
\tag{24}
$$
故本层 (10) 中 $\rho=0$ 精确成立，$V=\mathcal U/Y$ 是普通四次。

模 $H_2$，两原余式为 $\pi F^3+V^3$ 和 $\beta F^2+mV^2$。完整普通组合
$$
V(\beta F^2+mV^2)-m(\pi F^3+V^3)
=F^2(\beta V-m\pi F)
\tag{25}
$$
以及前节已付的 $F,\beta$ 给
$$
V-u_*F=H_2L_2.
\tag{26}
$$
(25) 明确保留最高及第二原源。其整除商按实际首一 $H_2$ 定义，所有误差仍是原余式与 $H_2$ 的普通组合。

由 (24)，
$$
H_2(R)L_2(R)=(\zeta-1)u_*F_0
$$
为单位。因此二次形式 $XY,Y^2,L_2$ 的换基行列式是单位。真实投影四次系 (11) 准确变为
$$
\boxed{
W'_4=\operatorname{span}\bigl(F,\ H_2X^2,\ H_2XY,\ H_2Y^2\bigr).
}
\tag{27}
$$
没有自由化后面三个乘积，也不要求 $H_2$ 有两个不同根。

将 $H_2$ 除以其单位最高系数，写
$$
H_2(z,1)=z^2+s z+t.
$$
由 (27)，$\ell_R$ 消灭 $H_2$ 乘全部二次，故
$$
\mathcal H_R
\begin{pmatrix}t\\s\\1\end{pmatrix}=0.
\tag{28}
$$
具体就是
$$
m_{i+2}+sm_{i+1}+tm_i=0,\qquad i=0,1,2.
$$
这三条完整普通递推给
$$
\boxed{\Theta_R=0}
\tag{29}
$$
于原二重图本身。用伴随矩阵乘 (28)，因核向量最后一项为一，已直接得到 (29)，不需要约化、域分解或选根。

## 7. 二重层的 rank 恰二与全部重根

更强地，(28) 使 $\ell_R$ 因子化为
$$
\mathscr K_2=\mathscr R[z]/(z^2+s z+t)
$$
上的 primitive 函数 $\ell$。令
$$
\psi_2(T)=\ell(FT),\qquad \Lambda_2=\psi_2(z).
$$
$F$ 仍为整个 $\mathscr K_2$ 的单位，且 $\psi_2(1)=\ell(F)=0$。primitive 性准确付 $\Lambda_2$ 单位。于是
$$
B_{\psi_2}=
\begin{pmatrix}
0&\Lambda_2\\
\Lambda_2&-s\Lambda_2
\end{pmatrix},
\qquad \det B_{\psi_2}=-\Lambda_2^2.
$$
与乘 $F$ 的普通矩阵相乘，得到
$$
\boxed{
\operatorname{Norm}_{\mathscr K_2/\mathscr R}(F)\,
(m_0m_2-m_1^2)=-\Lambda_2^2.
}
\tag{30}
$$
所以这个适配坐标中的二阶子式为单位，$\mathcal H_R$ 在整个原环上的秩准确为二；其核就是 (28) 的 primitive 二次行，未遗漏降头或根重数。

特别地，$s^2-4t=0$ 时也不退化为 rank 一：$B_{\psi_2}$ 的行列式仍是单位。它用的是真实双点函数，不能以两个相异点的 Vandermonde 分母替代。

几何纤维中，(27) 给投影四次
$$
[F:H_2X^2:H_2XY:H_2Y^2]
$$
位于 rank 三 quadric cone 上。在 $H_2\ne0$ 处，后三坐标的二次 Veronese 恢复参数。两个不同残余根都映到顶点，给两条不同切线，是 ordinary node；一个二重残余根则给 $t^2$ 和 $t^3$ 的独立首项，是 ordinary cusp。$F$ 在残余代数为单位，保证顶点没有额外基点。这个纤维分类没有把整个二次代数拆开，(28)–(30) 才是保厚度的实际代数结论。

## 8. 全部无穷远、固定 $K$ 与原标签运输

(5)–(6) 是二元形式的内在定义，所以不依赖把 $R$ 放到无穷远的临时坐标。任意可逆二元坐标变换对二次基给可逆矩阵 $C_2$；若 primitive 代表 $a_R$ 或 $n$ 改乘单位 $\upsilon$，则配对矩阵按
$$
\mathcal H'_R=\upsilon\,C_2^{\mathsf T}\mathcal H_R C_2
$$
运输。因此
$$
\det\mathcal H'_R=\upsilon^3(\det C_2)^2\det\mathcal H_R,
\tag{31}
$$
单位性、零恒等式及二阶子式理想单位性都保持。

在每个 $\mathbb P^1_R$ 的通常 affine 图，存在行列式为单位的二元变换将真实 $R$ 送至 $[1:0]$；参数变换、四个实际 Segre 坐标变换及原尺度都同时保留。$A,B,C,Z$ 的任一个位置在原无穷远也不影响 (3) 的 primitive 乘积。故 (7) 的固定原 $K$ 多项式与 (21)、(28)、(30) 是同一个原条件的不同普通基表示，没有把固定 $K$ 换成另一个计算问题。

全部新来源分为三个明确层次：

1. $n=K^{-1}\operatorname{coef}(a_A^2a_Ba_Ca_Z)$ 来自真实六维系数配对与完整 first germ；
2. (9)、(15)、(24)、(25) 来自完整原 $P/N$、前篇已付接触头及 ordinary 余式；
3. (19)–(21)、(28)–(30) 是在这些真实有限代数中的普遍矩阵恒等式。

涉及逆元时仅用原尺度、精确接触头、基点自由 resultant 的已说明支付，以及 primitive 函数的普通单位关系。没有使用任意参数上的 mean，也没有调用旧冻结目标的系数 payload、投影、gcd 或因子。

## 9. 新约束的含义与尚未支付的范围

固定原位置 $(A,B,C,Z,R)$ 现在有明确的新 Hankel 约束：整个横截层满足 (21) 的普通单位身份；精确二重层满足三条 (28) 的普通递推、(29) 的零恒等式及 (30) 的非退化二次配对。原余三次、余二次和幂零 $\rho$ 都在同一参数环中处理。

这为两个剩余接触层提供不同的完整位置输入，尚未排除它们的全部权重、尺度和原节点条件。特别是本篇不把 $\Theta_R=0$ 的任意厚化直接等同于“精确 $e=2$”，也不把横截层与二重层作方案直和。精确四重已闭的实测不被复用为本篇的计算证书；本篇所有论证均为纯普通代数。
