# 固定 CM 曲线 78400v1：真实双二次角色与旧伴随直线

本节给出一个新的固定秩至少二输入、它在同一物理曲线上的完整函数，以及一个独立非零的旧伴随上同调直线。**没有证明该曲线对无穷个p的通常全Sha有限**：原坏Sha条件到完整两槽母式为零的比较仍须另证。不能把本节的非零旧直线当成该比较。

## 1. 固定曲线及秩至少二的手证

令K=Q(√−7)，O=O_K，κ=√−7，A=X₀(49)：

\[
 A:\quad y^2+xy=x^3-x^2-2x-1.
\]

其CM为O；A(Q)只有两个有理点。这些数据及方程见Coates–Li–Tian–Zhai（下列来源1）§1。取固定B=A^(5)、E=A^(10)=B^(2)。5≡1 mod4且在K惰；该文Th1.2适用R=5，给L(B,1)≠0以及B的通常全Sha有限。

E的有理模型为

\[
 E:\quad Y^2=X^3-3500X-98000.
\]

作者Cremona的原allgens文件在blob
\`50c88f0dda625c624274b84e0a85e67f10f930ba\`
给78400v1、秩2和下述两个点。但本节只需以下独立下降证明，不用解析Sha数值。令x=X−70，则

\[
 y^2=x(x^2+210x+11200),\qquad
 P=(50,1100),\quad Q=(14,448),\quad T=(0,0).
\]

代入即验P,Q,T为有理点。标准二同源φ:E→E′及其对偶满足

\[
 E':y^2=x^3-420x^2-700x,\qquad \widehat\phi\phi=[2].
\]

连接映射E(Q)/\widehatφE′(Q)→Q×/Q×²由非零横坐标给出，T映至11200的平方类7。因此P,Q,T分别映至2、14、7，三个F₂系数中唯一尚可能属于2E(Q)的非零组合是R=P+Q+T。

P+Q的斜率为163/9，横坐标4375/81；与T相加使横坐标变成11200/(4375/81)=5184/25=(72/5)²。对这个R，\widehatφ的原像横坐标必须满足

\[
 4x=x'-420-\frac{700}{x'},\qquad
 x'=2x+210\pm2\sqrt{x^2+210x+11200}.
\]

平方根是7816/25，因此两种x′为1250和−14/25，平方类分别为2和−14，均非平方。另一方面φE(Q)中的非零横坐标是平方。这排除R∈\widehatφφE(Q)=2E(Q)。故P,Q,T在E(Q)/2E(Q)中线性独立。

另外两个二挠横坐标的判别式为−700，故有理二挠维数恰1。由Mordell–Weil分解，rank E(Q)≥3−1=2。这个下界已经足够满足主问题的秩输入。

## 2. 真实有限CM角色及全部标签

Gross的K上A角色取模κ为平方的生成元。用ε₇表示F₇×的二次角色，可写

\[
 \psi_A((z))=z\epsilon_7(z).
\]

χ₅、χ₈分别为判别式5、8的有理二次角色。于是B和E的有限角色为

\[
 \epsilon_B=\epsilon_7(\chi_5\circ N),\quad
 \mathfrak f_B=5\kappa,\qquad
 \epsilon_E=\epsilon_B\vartheta,\quad
 \vartheta=\chi_8\circ N,\quad
 \mathfrak f_E=8\mathfrak f_B.
\]

导子在5处确为5O：5惰性而剩余范数F₂₅×→F₅×满射。在2的两个分裂素τ、\barτ处，χ₈分别原始到τ³、\barτ³。所有有限系数均在{±1}，ε_B(−1)=−1、ϑ(−1)=1。

在K(√2)上真扭同构E→B，在对应短方程上是(X,Y)↦(X/2,Y/(2√2))。后续所有函数均放在**同一个B**上，CM两个p方向各保其真实Tate角色；不因为有限系数实就把两个野角色识别。

取B[f_B]的原始点T_*，令T_t=tT_*遍所有本原标签。取B[τ³]、B[\barτ³]生成元C_+、C_-，设

\[
 S_{ij}=iC_++jC_-,\qquad i,j\in(\mathbb Z/8)^\times,\qquad
 \theta_{ij}=\chi_8(i)\chi_8(j).
\]

改变生成元时同时运输角色。定义V、F、U的除子：

\[
\begin{aligned}
 \operatorname{div}V&=\sum_t\epsilon_B(t)[T_t],\\
 \operatorname{div}F&=\sum_{i,j}\theta_{ij}[S_{ij}],\\
 \operatorname{div}U&=\sum_{t,i,j}\epsilon_B(t)\theta_{ij}[T_t+S_{ij}].
\end{aligned}
\]

全部度数为0，全部Abel–Jacobi和也为0：首式的5、κ两个CRT坐标各由另一非平凡角色的总质量零消去；第二式将S与−S配对；第三式由前两式及CRT得到。因此它们是真主除子。在标签拆分域取唯一的O值为1的函数。O不在三个除子的支持上。

由ε_B奇、ϑ偶，V(−P)=V(P)⁻¹而F(−P)=F(P)。以t_SV(P)=V(P+S)记平移，在乘法群张量用加法记号，有完整恒等式

\[
 U=\sum_{i,j}\theta_{ij}\,t_{S_{ij}}V.
 \tag{1}
\]

除子中T_t−S可重标为T_t+S；在O处，V(S)V(−S)=1使乘法常数严格为1。这在取任何局部jet之前成立，没有丢掉一半标签。其16平移算子可写为

\[
 (1-t_{4C_+})(1-t_{4C_-})
 (t_{C_+}+t_{-C_+})(t_{C_-}+t_{-C_-}),
\]

每一方向的1,3,5,7系数为+1,−1,−1,+1。4C_±为K上的真实二挠点。

若g由理想a的Artin作用给出，物理B的CM乘子z=ψ_B(a)满足ε_B(z)=1，且ϑ(z)=χ₈(Na)。由除子及O规范，

\[
 gV=V,\qquad gF=F^{\vartheta(g)},\qquad gU=U^{\vartheta(g)}.
 \tag{2}
\]

这里没有把B与E的不同有限角色混作同一个函数。

## 3. 固定二阶系数的独立非零

用B的不变微分规定复加法坐标z，D=d/dz，设

\[
 c=D^2\log F(O)
   =-\sum_{i,j}\theta_{ij}\wp(S_{ij}).
 \tag{3}
\]

c是固定代数数。B的周期格为ΩO；把8标签按CRT识别为Ωa/8，a遍(O/8)×。ϑ的总质量为0使Weierstrass展开的所有常数扣项消去。为严格处理条件收敛，先以|a|^{2−2s}正规化，按模8格块分组。每块的首项总质量零，余项为O(|a|^(−2Re(s)−1))，故在Re(s)>1/2正常收敛；其在s=1就是式(3)的Weierstrass块和。

定义单位型Hecke角色

\[
 \eta((a))=\vartheta(a)(a/|a|)^{-2}
\]

（K类数1、单位仅±1，故定义无歧义）。逐±a合并给

\[
 c=-2(8/\Omega)^2 L^{(2)}(1,\eta),
 \tag{4}
\]

其中上标表示去掉2处因子。ϑ或CRT原点的允许重标只乘固定非零符号。

η及η²均有非平凡无穷型，其L函数在1全纯。对实s>1，逐Euler因子使用

\[
 3+4\cos t+\cos2t=2(1+\cos t)^2\ge0
\]

得到

\[
 \zeta_K^{(2)}(s)^3
 |L^{(2)}(s,\eta)|^4
 |L^{(2)}(s,\eta^2)|\ge1.
\]

若L^(2)(1,η)=0，左端在s→1⁺时趋0（ζ的极点阶3，小于该零的四倍阶），矛盾。因此c≠0。该证明不假设E的Sha，也不把复绝对值非零冒作随p变化的p进高阶单位：此处c是一个**固定**代数数，因而只需排它的有限个坏素。

## 4. 原β-Kummer类及其真实系数

取足够大的p在K分裂，χ₈(p)=1，排固定坏素与c的分母/分子素。也可缩到射线模8f_B完全分裂的正密度集合。记B[p]两真实角色d_B,e_B，使d_Be_B=\barχ_cyc；选β侧形式方向的原p分点B₁。以b⁻²在F_p中的权，在乘法Kummer群定义

\[
 W=\sum_{b\in\mathbb F_p^\times} b^{-2}F(bB_1).
\]

任何整数提升的差都是p倍，故Kummer类与提升无关。F偶且F(O)=1；在真LT坐标（或前二阶严格形式群坐标）展开，二次分次项为

\[
 \frac{p-1}{2}\,c
\]

乘一个微分单位的平方。取p>3，β初层的绝对分歧为p−1；主单位的p次幂在深度至少p，不能含该非零gr²项。有限的旧驯标签只给固定阶非分歧扩张（剔除固定坏素后），不改变此结论。因此W的实际局部Kummer类非零。

G_K对W的乘法特征为e_B²ϑ；Kummer另带μ_p的真实Tate作用，故下降后的系数是

\[
 L=\bar\chi_{\rm cyc}(e_B^2\vartheta)^{-1}
   =(d_B/e_B)\vartheta,
 \qquad
 0\ne w\in H^1(G_{K,\Sigma},L),
 \tag{5}
\]

其中Σ包含2,5,7,p及无穷位。外面的单位性来自良约化处不同素阶的原除子不相交及F(O)=1。全部原标签拆分扩张及B[p]扩张在K上的次数对充分大p为p单位，因此特征下降及局部非零没有另付p除法。

## 5. Weston给同一旧H¹恰一维

取固定有限Hecke角色ν，只在τ³一支等于χ₈，另一支平凡。因χ₈(−1)=1，类数一保证定义；有ν/ν^c=ϑ。固定权二CM newform对应ψ_Bν，其伴随非对角部分正是Ind_K^Q L（两共轭取向交换得到同一诱导表示）。

对上述p，ν(π)=ν(\barπ)，所以

\[
 a_p(\theta(\psi_B\nu))=\pm a_p(B),\qquad
 \omega_{\theta}(p)=1.
\]

B有有理二挠，故a_p(B)为偶数；对充分大p，Hasse界|a_p(B)|≤2√p<p−1，遂a_p(B)不可能模p为±1。CM剩余表示在分裂p的惯性上两线不同，复共轭交换它们，故在Q上绝对不可约。

Weston原文Th5.5的证明（联合Prop2.2、Th5.4证明）对固定旧Σ₀={2,5,7,∞}适用；其唯一额外权二条件a_p²≠ω(p) modp已逐项核实。该定理不要求non-CM。于是除有限个上述p，

\[
 H^2(G_{\mathbb Q,\Sigma},\operatorname{ad}\bar\rho)=0,
 \quad
 H^2(G_{K,\Sigma},L)=0.
\]

第二式由真实伴随直和与Shapiro得到。L无不动元；K只有一对复嵌入，全局Euler特征于是给

\[
 \dim_{\mathbb F_p}H^1(G_{K,\Sigma},L)=1,\qquad
 H^1(G_{K,\Sigma},L)=\mathbb F_p w.
 \tag{6}
\]

这里Σ仍是上述固定旧坏素加p，**没有**把后来检测所用λ任意加入后仍冒用同一维数结论。

## 6. 到主目标仍须支付的原比较

式(1)保全原E函数的16标签；式(5)–(6)给独立非零的旧伴随读者。若假设E的usual p∞-Sha无限，现有Selmer/Euler约束作用于指定原U。尚须证明它使同一完整两槽相关（包括β平移、Miller两边、Tate/Weil常数及所有原有限角）为零，才能用上述旧读者导出矛盾。

因此本节的“秩至少二”“固定c非零”“w生成旧直线”均为无条件结论，而“无穷p的Sha有限”没有由本节自动得出。继续研究的对象是这条具体缺失的包含关系。

## 原始来源与核验

1. [Coates–Li–Tian–Zhai, Quadratic twists of elliptic curves](https://arxiv.org/pdf/1312.3884)，§1、Th1.2（R=5），原A方程、CM域及B的rank-zero输入。
2. [Cremona原ecdata](https://github.com/JohnCremona/ecdata)，allgens.70000-79999，blob \`50c88f0dda625c624274b84e0a85e67f10f930ba\`；根实际取原blob并核78400v1行。本节另给独立二下降，不使用表内浮点L值或解析Sha。
3. [Coates–Li, Non-vanishing theorems for central L-values of some elliptic curves with complex multiplication](https://arxiv.org/pdf/1811.07595)，§4、§9与Gross的原平方生成元规范；物理角色的二次扭曲和导子在本节逐处展开。
4. [Weston, Unobstructed modular deformation problems](https://arxiv.org/pdf/math/0212091)，Prop2.2、Th5.4的证明、Th5.5及原文关于算术Frobenius规范的说明。

本节为纯手证及原始文本核验，未在本地执行数学计算。
