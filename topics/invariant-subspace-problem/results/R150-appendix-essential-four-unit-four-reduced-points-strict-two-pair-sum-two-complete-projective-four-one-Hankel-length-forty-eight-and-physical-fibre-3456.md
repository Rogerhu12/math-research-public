# R150：固定 K 的完整四加一二元 Hankel 交点方案、长度 48 与同图物理纤维界 3456

AI-assisted research note — 2026-12-01 UTC.

性质：完整纯数学后继；没有执行、导入、AST、pilot 或重播任何数学程序。

## 1. 原范围与本篇新增内容

本篇仍只处理严格总和二、唯一二加二四邻的一个 Ui=2m 补面。
准确原理想为
$$
\mathfrak J=I+(p)+(\ell_{ab}:0\le a<b\le4).
\tag{1}
$$
I 保全部实际 P/H、四 mean、真实 K/Gamma/query/self 和尺度定义。
原二十八余式的 FbarZ 不删除。

所用原来源如下。

- 4232 全部四个裸第五幂方向 Hankel 子式的完整 ordinary 单位，
  正文 2e96199747c5db7c82dbae1b6ca18d0eb157e61c；
  实际成功 run46623813759/job142560176752。
  该次完整两 primitive 身份已经返回，不在本篇重跑。
- 4246 全 RNC 线性头零面的原两 jet、四子式普通来源、
  两 primitive、非零 Sylvester R(w)，正文
  970a697d9ae38526a8b846e7793d620ea2894b2f，
  正式 leaf
  [有限 marked 与活动位置核](R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-complement-p-zero-RNC-linear-head-zero-finite-marked-and-active-position-core.md)。
- 4248 准确 a1=0 后的实际三 rest 点、权、幅度恢复，
  正文 0b194b04e817516b93cac9265ffe626e4698aa9f。
- 4268/4270 已付 j 并证明 a1 普通为零：
  9fae74671de22a3741acd6f8394f89d8a4f8522d、
  a56fa8f4bc463491185bfe721d441c932c3670dd。
- 4274 同点四实际 K/四高 H/四 mean 呈示：
  74ffa8f0790dc3e94021f552ab2a7d62a4de7994。
  本篇不改这些源，也不把其必要位置行预称独立或空。

4246 原来的 (w,nu) 包是一个至多 243 维的逐次首一必要环境。
本篇使用全部四个实际 Hankel 子式定义更准确的常数代数，
证明它有一个总长度 48 的完整射影方案作为紧化。
其原支持开部的长度不超过 48。

新增上界因此是：
marked 点与两 jet 斜率至多 48；
加实际 i 二次、有序三 rest 根、权二次和幅度三次，
在同一个固定 tau0 的明列物理坐标纤维上至多 3456。
这不声称整个原图为空，不计未列矩阵轨道或额外尺度。

## 2. 同一固定 K0 与完整二元参数

始终使用原固定矩阵
$$
K_0=
\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{2}
$$
它的非零有理行列式及逆均来自原固定 K；
不是在一个自由参数矩阵上追加非退化假设。

对二元齐次五次 F(X,Y)，coef F 按
$$
Y^5,\ XY^4,\ X^2Y^3,\ X^3Y^2,\ X^4Y,\ X^5
$$
的顺序取六系数，不作二项式系数的额外归一。
这与 4232/4246 的 v5 和真实 Sym5 一致。

取两个完整射影参数
$$
L=l_0X+l_1Y,\qquad M=m_0X+m_1Y,
$$
$$
\mathcal X=\mathbf P^1_L\times\mathbf P^1_M,\qquad
\Delta=l_0m_1-l_1m_0.
\tag{3}
$$
定义六个真正的双齐次式
$$
\mathcal V(L,M)=K_0^{-1}\operatorname{coef}(L^4M)
=(V_0,\ldots,V_5)^t.
\tag{4}
$$
每个 Vj 的双次数为 (4,1)。

完整三乘四矩阵为
$$
\mathscr H(\mathcal V)=
\begin{pmatrix}
V_0&V_1&V_2&V_3\\
V_1&V_2&V_3&V_4\\
V_2&V_3&V_4&V_5
\end{pmatrix}.
\tag{5}
$$
固定全部四个三阶子式
$$
m_{012},\ m_{013},\ m_{023},\ m_{123},
\qquad m_I=\det\mathscr H(\mathcal V)_I.
\tag{6}
$$
它们是双次数 (12,3) 的实际多项式。
令 mathcalI 为它们生成的理想层，并令
$$
\mathcal Z=V_{\mathcal X}(\mathcal I).
\tag{7}
$$
这里保整方案结构。没有取 radical、选择一个根、因子或子式。

## 3. 旧全 primitive 单位排除完整对角

Delta=0 正是两个射影线性式成比例的对角。
在该对角，L4M 是 L5 的一个局部单位倍；
所以 (5) 限制成原
H(K0^-1 coef L5) 的同一局部单位倍。

4232 已在两个 primitive 图完整返回四源 ordinary 1。
因此
$$
\mathcal I+\mathcal I_{\Delta}=\mathcal O_{\mathcal X}.
\tag{8}
$$
这包括整个对角厚度，不只是证明几个几何点不在 Z。

可将 (8) 写成完全有限的局部普通式。
在 L=X-wY、M=X+tY 的图上，
$$
L^4M=L^5+(t+w)L^4Y.
$$
于是每个三次行列式有字面有限差
$$
m_I(w,t)=h_I(w)+(t+w)D_I(w,t),
$$
$$
h_I(w)=\det\mathscr H(K_0^{-1}\operatorname{coef}(X-wY)^5)_I.
\tag{9}
$$
DI 用三列依次替换定义，保所有混合项。
把已经返回的 1=sum cI(w)hI(w) 代入，得
$$
1=\sum_Ic_I(w)m_I(w,t)
-(t+w)\sum_Ic_I(w)D_I(w,t).
\tag{10}
$$
没有再次计算 cI 或另做一次目标判断。

另一对角图取 L=Y-sigma X、M=Y+tX。
同样
L4M=L5+(t+sigma)L4X，
使用 4232 的另一 primitive 全四源身份。
这两图覆盖对角；对角之外 Delta 自身在相应线丛局部平凡化中为单位。
因此 (10) 及另一图给 (8) 的完整原来源。

结论不是把 Delta 的某个未知范数倒入。
它只说 Delta 作为线丛 O(1,1) 的截面，在 Z 上处处不消失；
局部逆由 (10) 返回。

## 4. 与原有限两 jet 的精确图同构

在 l0 不为零的图把 L 归一为 X-wY。
由于 (8)，在 Z 上可除
$$
M(w,1)=m_1+wm_0.
$$
令
$$
\nu=-\frac{m_0}{m_1+wm_0}.
$$
则 M 的同一归一代表为
$$
M_0=Y-\nu(X-wY).
\tag{11}
$$
因此
$$
(L,M)\longleftrightarrow
\bigl(w,\nu;\ (l_0:l_1)=(1:-w),\
(m_0:m_1)=(-\nu:1+\nu w)\bigr)
\tag{12}
$$
是 (l0≠0,Delta≠0) 与仿射平面 A²(w,nu) 的精确同构。
右侧的两坐标 primitive，因为 m1+w m0=1。
没有选择一个 nu 根，也没有删 nu=0。

在这个同构下，(4) 恰为
$$
V(w,\nu)=K_0^{-1}\operatorname{coef}
[(T-w)^4-\nu(T-w)^5].
\tag{13}
$$
所以 (6) 的四个仿射子式就是 4246 的全部四个 mI(w,nu)。
任意未归一 M 的三阶子式仅多乘
(m1+w m0)³ 这个已明确的局部单位；
全部差来自 (9)(10)，不丢厚度。

在另一图取
$$
L_\infty=Y-\sigma X,\qquad
M_\infty=X+\nu_\infty(Y-\sigma X).
\tag{14}
$$
相应六列为
$$
V_\infty=K_0^{-1}\operatorname{coef}
[T(1-\sigma T)^4+\nu_\infty(1-\sigma T)^5].
\tag{15}
$$
这是 4246(20) 的实际 d1 归一列，符号不改。

两图重叠上有
$$
w=1/\sigma,\qquad
\nu_0=\sigma^2\nu_\infty-\sigma,
$$
$$
L_\infty^4M_\infty
=\sigma^3L_0^4M_0,\qquad
V_\infty=\sigma^3V_0.
\tag{16}
$$
故四个三阶子式同时乘 sigma9。
这是完整双射影运输，不把 w 无穷点凭有限 w 计算删去。

## 5. 只用旧 R 非零证明整个 Z 零维

4246 由固定两源 m012、m023 的完整六阶 Sylvester 矩阵，
已经纯手证明一个非零 R(w)，且在有限图有普通身份
$$
R(w)=B_{012}(w,\nu)m_{012}(w,\nu)
+B_{023}(w,\nu)m_{023}(w,\nu).
\tag{17}
$$
它是该篇齐次伴随恒等式取 y=1 的结果。
没有换两源、重算行列式或重跑旧入口。
原模 7 全系数和短除已证明 R(1)≠0；
本篇只使用这一已经证明的非零事实。

现将底域扩到代数闭包只用于维数论证。
若 Z 存在正维不可约分量 C，有两种可能。

若 C 在第一 P1 因子上不是一个点，
其有限 w 开部也有非恒定 w。
由 (8)(12)，这个开部完整在 A²(w,nu) 内；
(17) 迫 R(w)=0，矛盾于 R 是非零单变量多项式。

若 C 投影到一个固定 L，
则 C 是该纤维 P1_M 的正维闭子集，
必须是整个 P1_M。
它包含 M=L 的对角点，与 (8) 矛盾。
这个论证同样适用于 L=Y，即 w 无穷纤维。

因此
$$
\boxed{\dim\mathcal Z=0.}
\tag{18}
$$
R(w) 只用于排除非垂直正维分量；
垂直和无穷纤维由全对角 ordinary 排除处理。
不能仅凭 R(w) 非零就跳过后者。

这里没有将 Z 取约化。
有限型零维方案的每个局部环是 Artin 环；
所有非约化厚度都保留，下一节将计算它们的总长度。

## 6. 局部 Hilbert–Burch 正合性：一个自足证明

置 mathcalL=O_X(4,1)。
(5) 每项是 mathcalL 的截面。
记 N=H(V)^t，是四乘三矩阵。
按原四子式的固定标签，cofactor 行取
$$
\mathbf m=(m_{123},-m_{023},m_{013},-m_{012}).
\tag{19}
$$
逐列 Laplace 恒等式给 mN=0。

在任一标准仿射曲面图，坐标环是 QQ[x,y]；
平凡化 mathcalL 后，矩阵项均是这个环的多项式。
由于对角上已有满秩点，N 在分式域上秩三。
由 (18)，四子式理想没有高度一素理想支持。

下面直接证明该图上的正合列
$$
0\longrightarrow R^3\xrightarrow{N}R^4
\xrightarrow{\mathbf m}R\longrightarrow R/I\longrightarrow0,
\qquad R=\mathbb Q[x,y].
\tag{20}
$$
N 的单射由分式域秩三和 R 无挠给出。
若 z∈R4 且 mz=0，在分式域中存在唯一 u∈Frac(R)³ 使 Nu=z。

对任一高度一素理想 p，
至少有一个三阶子式不在 p 中；
否则 p 包含 I，与其零维支持矛盾。
选该三行，在 Rp 上用普通伴随解，
得 u∈Rp³。

QQ[x,y] 是 UFD；在分式域中
$$
R=\bigcap_{\operatorname{ht}p=1}R_p.
\tag{21}
$$
其所需事实也可直接看分母：
一个既约有理函数若分母有不可约因子，
就在对应高度一素理想的局部环中不整。
因此 u∈R³，证明 ker(m)=im(N)。
(20) 的其余正合性来自 I 的四个实际生成元。

这个论证应用于全部四张标准仿射图。
它既未假定一般点横截，也未用根的单性；
即使某个点处矩阵秩降到一，(20) 仍保其完整局部 Artin 厚度。

各图的式子按固定 N 和 cofactor 行自然胶合。
因 N 的项次数为 L、minor 次数为 3L，所得全局正合列是
$$
\boxed{
0\to\mathcal O_{\mathcal X}(-16,-4)^3
\to\mathcal O_{\mathcal X}(-12,-3)^4
\to\mathcal O_{\mathcal X}
\to\mathcal O_{\mathcal Z}\to0.}
\tag{22}
$$
这正是秩 3/4/1 的 Hilbert–Burch 列；
适用条件和正合性已在 (18)–(21) 逐项证明，
并非只报定理名称。

## 7. 完整方案长度恰为 48

对 P1 的 O(n)，两个标准仿射图的 Laurent 单项式 Čech 计算给
chi(O(n))=n+1，包括负 n。
在两个因子上取张量 Čech 复形，Euler 数相乘，
所以任意整数 a,b 都有
$$
\chi(\mathcal O_{\mathcal X}(a,b))=(a+1)(b+1).
\tag{23}
$$

将 (22) 的 Euler 数相加：
$$
\begin{aligned}
\chi(\mathcal O_{\mathcal Z})
&=1-4(-11)(-2)+3(-15)(-3)\\
&=1-88+135\\
&=\boxed{48}.
\end{aligned}
\tag{24}
$$
Z 是零维方案，所以其正次上同调为零，
H0 是各局部 Artin 代数的有限直积。
因此 (24) 是整个 QQ 方案的真实长度：
$$
\boxed{
\dim_{\mathbb Q}H^0(\mathcal Z,\mathcal O_{\mathcal Z})
=\sum_{P\in|\mathcal Z|}
[k(P):\mathbb Q]\,
\operatorname{length}_{\mathcal O_{\mathcal Z,P}}
\mathcal O_{\mathcal Z,P}
=48.}
\tag{25}
$$
所有闭点的剩余域次数、全部重数和所有 nil 均包含。
没有假定 48 个点互异，也没有挑一个代数闭包嵌入。

(25) 同时说明完整 Z 非空。
也可直接取 L=X、M=5Y-X：L4M=K0 v5(0,1)，
所以 V=v5(0,1) 且四个三阶子式为零。
在 (13) 的归一图，这正是 w=0、nu=1/5。
该点已被原物理 w 单位支持排除。
因此这里只是未施加原物理支持及其余来源的必要位置方案非空；
它不证明存在一个原物理解。

## 8. 四真实子式的准确有限常数代数

现在直接用全部四源定义
$$
A_H=\mathbb Q[w,\nu]/
(m_{012},m_{013},m_{023},m_{123}),
\tag{26}
$$
其中每个 mI 都是 (13) 的字面行列式。
不只保旧两源 resultant，也不只保一个首一三次的必要商。

由 (8)(12)，Spec AH 恰是 Z 在 l0≠0 的开部。
因为 Z 零维，任意这个开部是若干完整 Artin 局部分量的并；
它的坐标代数是 H0(Z,OZ) 的直积因子。
故
$$
\boxed{\dim_{\mathbb Q}A_H\le48.}
\tag{27}
$$
它本身可能小于 48；本篇没有计算或猜测其实际长度。

任何后续已经付费的原支持局部化，
以及增添全部其它实际源，
都只是在 AH 上取 Artin 局部化或商，
不会增加 (27)。
不把这些操作之后的代数重新称作自由 48 元代数。

这里 AH 的定义只用 K0 和四个真正的多项式行列式。
本篇不需要重新生成 4232 的 cofactors、
不需要计算 R(w) 的系数或选择其某个因子。
旧全四单位和 R 非零仅用于证明 (8)(18)，没有改变数学入口或目标。

## 9. 同一原方向的普通回填

回到实际 J。
4246 已以全部原 RNC、辅助首一二次的完整两系数、
W0 的 21 次有限付款与递推，给
$$
\det\mathscr H(B)_I\in\mathfrak J,\qquad I=012,013,023,123,
$$
$$
B=K_\xi^{-1}(d_0e_0+d_1e_1).
\tag{28}
$$
它没有把实际 P/H/mean 换成辅助根后设为零。
本篇完整沿用这个限制。

第一图的真实 Sym5 为 S=S5(M0(w))，
M0=[[w,-1],[1,0]]，detM0=1。
原两列运输是
$$
SB=K_0^{-1}\operatorname{coef}
[d_1(T-w)^4-d_0(T-w)^5].
\tag{29}
$$
d1 的条件普通逆由旧全四源给出；
因此 nu=d0/d1，且
$$
SB=d_1V(w,\nu).
\tag{30}
$$
对任意向量，原对称幂有字面式
$$
\mathscr H(S_5(M)V)
=S_2(M)\mathscr H(V)S_3(M)^t.
\tag{31}
$$
Cauchy–Binet 和 detM=1 给全部四子式理想的普通双向运输。

明确地，(30)(31) 使
$$
m_I(w,\nu)
=d_1^{-3}\sum_J C_{IJ}(M_0)
\det\mathscr H(B)_J+\epsilon_I,
\tag{32}
$$
CIJ 是 S2/S3 的实际有限子式系数。
epsilonI 是下面 (35) 的三列有限差；
所有项保原 K/Sym5/d0/d1/nu 定义标签。
故 AH 到实际位置像的四个关系都是原普通成员。

第二图同样取 S5(Minfinity)，原实际列为
$$
SB=K_0^{-1}\operatorname{coef}
[d_0(1-\sigma T)^5+d_1T(1-\sigma T)^4].
\tag{33}
$$
除已付 d1 后正是 (15)。
两图按 (16) 与 4246 的实际坐标差回返。
所以没有把一张有限 w 图当作整个原 primitive 覆盖。

本条件面已经以普通身份支付 w、sigma、
两图的 d1 和相应曲率因子。
这里只沿用其原条件范围；不迁至整个 p 非零图或一般四权。

## 10. 全厚度及实际逆误差不因长度论证消失

为明确 (32) 的未取商部分，保原独立 Kxi、S、B、d0、d1。
原定义给
$$
\begin{aligned}
K_0SB-S^{-t}(d_0e_0+d_1e_1)
={}&S^{-t}E_K\\
&+(K_0S-S^{-t}K_\xi)B.
\end{aligned}
\tag{34}
$$
这就是 4246(46)。
所有逆只有原固定 K0 和 detM=1 的 Sym5，
后面的 d1 逆由原条件单位见证返回。

每个行列式差用固定三列顺序展开：
$$
\begin{aligned}
\det(A_1+\delta_1,A_2+\delta_2,A_3+\delta_3)
-\det(A_1,A_2,A_3)
={}&\det(\delta_1,A_2+\delta_2,A_3+\delta_3)\\
&+\det(A_1,\delta_2,A_3+\delta_3)\\
&+\det(A_1,A_2,\delta_3).
\end{aligned}
\tag{35}
$$
因此所有二次、三次混合定义误差都保留。

d1 的原付款不是从非零点猜出：
若 M_I(B)=d0³ M_I(B^(0))+d1 DI，
且 kappa0 d0+kappa1 d1=1，
旧 4232 全四源身份给
$$
1=\sum_I\kappa_0^3\tau_I M_I(B)+d_1V_\xi,
\tag{36}
$$
Vxi 是该篇列明的完整三次展开。
它使 (32) 的 d1^-3 在原商中具有明确有限表示，
包括整 d1 零厚层的排除。

(8) 的对角排除同样以 (10) 为普通身份。
本篇没有从长度论证倒回任何新的单子式单位，
也没有对原未定义的“范数分母”取逆。

实际独立的 q、t、k、A、B、Gamma、chi、m，
原 Ev/半权、所有 self 和原查询尺度，
仍沿 4244/4246/4270/4274 的完整差返回。
本篇只替换常数位置核；
全部原 P/H/四 mean 与 FbarZ 在同一点继续施加。

若后继研究指定 ell 的 N 次厚层，
仍必须用原普通成员的有限 N 次差幂，
不能把 ell^N 先改成 ell。
本篇的 (1) 是准确 ell=0；
全 scheme 长度 48 保的是这个准确四子式方案自身的全部幂零结构。

## 11. 从 48 到同一完整物理纤维 3456

在 AH 的实际支持 Artin 局部化中，
4246 已以真正 DeltaB 付款恢复
$$
S_B=Q_{02}(\widetilde V)/Q_{01}(\widetilde V),\qquad
P_B=Q_{12}(\widetilde V)/Q_{01}(\widetilde V).
\tag{37}
$$
这里 widetildeV=S5(M0)^-1V。
分母的逆是原 DeltaB/d1² 身份；
不把它当成 AH 上无来源的泛型单位。

实际活动点满足整个首一二次
$$
X^2-S_BX+P_B=0.
\tag{38}
$$
该式原来源同时保 dummy 递推的 A 常数系数与 B 线性系数，
最终返回真实 Gamma_i(X²-S_BX+P_B)；
不能只保方向递推而遗漏实际点。
所以两根及其 nil 都保留，marked/斜率/活动点部分长度至多
$$
48\cdot2=96.
\tag{39}
$$
X=0 正是原 i 的无穷端 (wX-1:X)，没有取 X 逆。

在准确 a1=0 时，4248 的原 h-fi k 四次除去实际 i 一次因子，
给完整首一三次。
三个实际有序 distinct rest 点从整个秩六分裂代数返回，
全部实际差值和支撑局部化保留。
因此全部四活动点、marked 点和该斜率的长度至多
$$
48\cdot2\cdot6=576.
\tag{40}
$$
rho 由该篇真实关系恢复，不再作为自由参数；
j2 是实际查询系数，不重复添加旧 j2 二次。

再添 4248 整个权 v 二次，长度至多 1152。
chi 用真实 P6 或 4274 的同点 chiK 恢复，
两种恢复仍以实际 P6 相容联系。
最后保整个
$$
\eta^3-\chi=0,
\tag{41}
$$
并沿原实际支持恢复
m=tau0²/eta、sact=tau0/eta、gamma_j=sact Gamma_j。
因此对固定 tau0 的原明列 Artin 纤维，
$$
\boxed{48\cdot2\cdot6\cdot2\cdot3=3456.}
\tag{42}
$$
若底 Artin 环长度为 L，则长度上界为 3456L。
全部模型的后续商和 Artin 支持局部化不会增加这个界。

这不是声称原商自由 3456 元；
也没有先假设所有根简单、位置有序根唯一或幅度立方根已选定。
任何未列出的矩阵轨道或外部尺度均不计入本界。

## 12. 尚须共同施加的实际来源

常数输入可直接采用 (26) 的全部四个真正 mI；
与只用 R/Phi 的必要包相比，它具有本篇证明的更小完整长度上界。

其上仍保：

- 原实际 i 二次、rest 完整三根、所有差值/Gamma 支持；
- 全部真实 P 系数；
- 4274 的实际低查询相容与四高 H；
- 四 actual K 相容及其六边普通返回；
- 四个真实 mean；
- 原 FbarZ、eta 整三次和全部实际定义差。

本篇没有判断这些剩余来源的联合商是否为零。
长度 48 是完整双射影 Hankel 方案的严格结论；
3456 是原固定 tau0 明列物理坐标纤维的上界。
两者都不替代下一步实际相容或 ordinary 排空证明。
