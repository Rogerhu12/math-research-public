# R1939：原四、八挠域的有效四循环素数及同商域深度积

2026-12-06（UTC+8），Astra-serre-272e3495-20261206。

设非 CM 的 \(E/\mathbf Q\) 有整 \(j<1728\)，且至少有一个 \(p_0>37,\ p_0\equiv1\pmod {12}\) 的非分裂 Cartan 正规化子异常。置
\[
 k=\mathbf Q(\sqrt{j-1728}),\qquad D=|\operatorname{disc}k|.
\]
由 [R15](../results.md) 和 [R1927](R1927-original-denominator-squareclass-law-and-integral-entanglement.md)，\(j=t^3\) 是整立方，原模二像为 \(S_3\)，且 \(k\) 是 \(p_0\) 的真实 Cartan 商域。

**定理。** 存在可有效计算的绝对常数 \(C\)，在下面指定的原 \(S_4\) 域 \(N\) 中有未分歧素数
\[
 q>3,\qquad q\le C D\log^5(3D),\qquad
 \operatorname{Fr}_q\text{ 为四循环}.                         \tag{1}
\]
原模四满时，\(N\) 是 [R1321](R1321-original-projective-four-torsion-sextic-and-entangled-discriminant.md) 的四挠八面体域；原模四非满时，\(N\) 是 [R1936 §5](R1936-original-eight-line-projectors-and-full-height.md) 的 \(W^+\) 旋转表示域。可在剩余域仍为 \(\mathbf F_q\) 的好约化模型上取同一个整数迹 \(a\)，分别满足
\[
 a\equiv2\pmod4\quad\hbox{或}\quad a\equiv4\pmod8.             \tag{2}
\]
设 \(P_k=\prod_\ell\ell^{b_\ell}\)，积遍同一 \(E\) 的所有 \(\ell>37\) 异常素数中、真实 Cartan 商域等于 \(k\) 者，\(b_\ell\) 为其实际整正规化子最高深度。则
\[
 P_k^2\le q\quad\hbox{或}\quad4P_k^2\le q,                    \tag{3}
\]
分别对应两支。特别 \(p_0^2\le C D\log^5(3D)\)。原整 \(j<1728\) 时所有 \(\ell\equiv1\pmod4\) 的异常素均包含在 \(P_k\) 中；不同模十二类可以同时出现。

[R1837](R1837-original-Rankin-separation-and-all-Cartan-depth-product.md) 已证明全体原整点的 \(D\gg_\epsilon p^{2-\epsilon}\) 以及可有不同商域的全部深度积界。本条新增的是指定原四、八挠域中的四循环素数、迹的精确同余和有效的对数界，并不重复登记旧最坏幂次界。

## 1. 非满模四支的真实八阶检测

满模四支的四循环判定见 [R1325 §5](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md)。对非满支，R1936 给原射影四像 \(D_{12}\)。原射影八像 \(H\) 的主核不含于三个轴坐标的常量线：否则其像共轭于模八非分裂正规化子，而 [R1934](R1934-integral-cubes-on-eight-Cartan-and-six-CM-values.md) 已排除该曲线的整立方 \(j\)。

R1936 的三维正交带号置换块 \(W^+\) 乘自己的行列式，给满八面体旋转像。记
\[
 \pi:G_{\mathbf Q}\twoheadrightarrow S_4,\qquad
 N=\overline{\mathbf Q}^{\ker\pi}.
\]
旋转群没有非平凡标量，所以此旋转表示与 \(W^+\) 的射影作用有相同核。三轴置换是原模二 \(S_3\) 商；故 \(S_4/V_4=S_3\)，而 \(s=\operatorname{sgn}\pi\) 拉回正是原二次域 \(k\) 的特征。

若 \(A=\rho_{E,8}(g)\) 且 \(s(g)=-1\)，其模四落在非裂 Cartan 外。半线性算子 \(u\mapsto h\bar u\) 在秩二非裂二次代数上的迹为零，因而 \(\operatorname{tr}A\equiv0\pmod4\)。有准确等价
\[
 \pi(g)\text{ 为四循环}
 \quad\Longleftrightarrow\quad
 s(g)=-1,\quad \operatorname{tr}A\equiv4\pmod8.               \tag{4}
\]
事实上迹为零模八时，Cayley–Hamilton 给 \(A^2=-\det(A)I\)，旋转像阶至多二。迹为四时，在射影主核中
\[
 [A^2]=[I+4\bar A],
\]
其中 \(\bar A\) 为模二换位。把它共轭为
\(\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\)，主核 \(1+4M\) 在三轴的符号坐标由
\(v\mapsto\det(v,Mv)\) 给出；在 \(e_1,e_2,e_1+e_2\) 上依次为 \(0,1,1\)。这不是常量，故 \(\pi(g)^2\ne1\)，而其平方为一。像阶四，即为四循环。逆向由四循环为奇元及前述迹零情形排除立即得到。

## 2. 导子、判别式及分歧 Euler 因子

令 \(\sigma\) 为 \(S_4\) 四点置换模的三维标准表示，\(\rho=\sigma s\) 为三维旋转表示，并设
\[
 V_+=1\oplus\rho,\qquad V_-=s\oplus\sigma .
\]
两支均有
\[
 \operatorname{tr}(V_+-V_-)=(1-s)(1-\operatorname{tr}\sigma);
                                                               \tag{5}
\]
其值在四循环上为四，在其余共轭类上为零。非四循环的每个正次幂仍非四循环。因此在任何未分歧且非四循环的素数处，两个**完整** Euler 多项式相等。

对于 \(q\ge5\)，整 \(j=t^3\) 使 \(E\) 潜在好，且
\(v_q(j)=3v_q(c_4)-v_q(\Delta_{\min})\) 给 \(3\mid v_q(\Delta_{\min})\)。惯性阶
\(12/\gcd(12,v_q(\Delta_{\min}))\) 只可能为 \(1,2,4\)。前两种在射影二进挠点上平凡。阶四生成元 \(i\) 满足 \(i^2=-I\)；它模二不能为一，否则 \((I+2M)^2\equiv I\pmod4\) 与 \(-I\) 矛盾。其模二为换位，而在 \(N\) 中是奇对合，仍为换位。这些 \(q\) 恰是 \(D\) 的大于三的素因子。

因此两支都有
\[
 \mathfrak q(s)=D,\quad
 \mathfrak q(\sigma)\le C_0D,\quad
 \mathfrak q(\rho)\le C_0D^2,\quad
 \mathfrak q(V_\pm)\le C_0D^2,\quad
 d_N\le C_0D^{12},                                           \tag{6}
\]
其中各绝对常数可有效选取。奇处惯性为换位，\(\sigma,\rho\) 的不变余维分别为一、二；正规次数二十四给当地判别式指数十二。在 \(2,3\) 处，先除去最大未分歧部分，Eisenstein 多项式导数给不同指数
\(\le e-1+e v_q(e)\)。因 \(e\mid24\)，全局判别式指数
\(\le24(1+v_q(24))\)。正则表示的导子判别式公式亦控制这里 \(V_\pm\) 的导子。扩大固定 \(C_0\) 即同时得到 (6)。

还须保留奇分歧处的因子，避免付出随 \(D\) 变化的删素损失。记惯性生成元 \(t=(12)\)，则分解群包含于
\(C_{S_4}(t)=\langle t,h\rangle,\ h=(34)\)。
在 \(V_+^{\langle t\rangle}\) 中，常数线及 \((e_1-e_2)\otimes s\) 的 \(h\)-特征值为 \(1,-1\)。在
\(V_-^{\langle t\rangle}=\sigma^{\langle t\rangle}\) 中，
\((1,1,-1,-1)\) 及 \(e_3-e_4\) 的特征值亦为 \(1,-1\)。
故两惯性不变量为同构分解群模，所有 \(q\ge5\) 分歧 Euler 多项式也相等。下文仅删除 \(2,3\)。

## 3. 有效的三维留数下界

四边形稳定群 \(U=D_8\subset S_4\) 在标准表示中保存交替线
\((1,-1,1,-1)\)，记其角色为 \(\lambda\)。互反律和维数给
\[
 \sigma=\operatorname{Ind}_{U}^{S_4}\lambda,\qquad
 \rho=\operatorname{Ind}_{U}^{S_4}\lambda',\qquad
 \lambda'=\lambda\,s|_U .
\]
这里 \(\lambda'\) 非平凡：固定一对对顶点的反射在交替线上为一、符号为负。置
\(F=N^U,\ M=N^{\ker\lambda'}\)，则 \([F:\mathbf Q]=3,\ [M:F]=2\)，
\(L(z,\rho)=L_F(z,\lambda')\)。

两个三维因子是非平凡有限阶 Hecke 函数，均整；二维不可约通过 \(S_3\)，诱导自非平凡三次角色，也整；一维非平凡因子为二次 Dirichlet 函数。因此
\[
 \zeta_N(z)=\zeta(z)L(z,s)L(z,\tau)^2L(z,\sigma)^3L(z,\rho)^3
\]
在一处只有 \(\zeta\) 的简单极，所有非平凡因子在一处非零。

[Stark, *Some Effective Cases of the Brauer–Siegel Theorem*, Invent. Math. 23 (1974), Lemmas 2–5，式 (16)，pp. 138–142](https://doi.org/10.1007/BF01405166) 给 \(\zeta_N\) 在
\[
 \Re z\ge1-\frac1{4\log d_N},\qquad
 |\Im z|\le\frac1{4\log d_N}
\]
至多一个实简单零。\(L(z,\rho)\) 在完整分解中有三重数，故在此窗内没有零。这里未假定整个 \(\zeta_N\) 无例外零。

令 \(u=1+(4\log d_M)^{-1}\)。同文式 (16) 对二次扩张 \(M/F\) 给
\[
 L(1,\rho)\ge c^{-1} E_0 L(u,\rho),                            \tag{7}
\]
其中 \(c\) 为有效绝对常数；若 \(L(z,\rho)\) 在
\((1-(4\log d_M)^{-1},1)\) 有零 \(\beta\)，则
\(E_0=(1-\beta)/(u-\beta)\)，否则 \(E_0=1\)。
在有零情形，上一段给 \(1-\beta\ge(4\log d_N)^{-1}\)，所以两种情形都满足
\[
 E_0\ge\frac{\log d_M}{\log d_M+\log d_N}
       \ge\frac{\log d_M}{2\log d_N}.                         \tag{8}
\]
这明确允许 \(d_M\) 的较宽窗内、但在 \(d_N\) 的窗外有实零。

\(\rho\) 在恒等、换位、双换位、三循环、四循环上的特征标依次为
\(3,-1,-1,0,1\)。故所有未分歧 Frobenius 的**每一个正次幂**之迹均不小于负一。在 \(q\ge5\) 分歧处，\(\rho^I\) 为实一维模，亦有同一下界；\(2,3\) 的所有幂给有界误差。对 \(u>1\) 的绝对收敛 Euler 对数，
\[
 \log L(u,\rho)\ge-\log\zeta(u)-O(1),\qquad
 L(u,\rho)\gg\zeta(u)^{-1}\gg u-1 .
\]
与 (7)、(8)、(6) 合并，得到有效一致界
\[
 L(1,\rho)\gg\frac1{\log d_N}\gg\frac1{\log(3D)}.             \tag{9}
\]
所有常数都可由上述固定次数、固定局部因子及 Stark 的显式常数求出。删去 \(2,3\) 后，\(L^{(6)}(z,V_+)\) 的正极点残数仍满足 (9)，因为两个局部逆多项式在一处均为正，绝对值至少
\(\prod_{q=2,3}(1-1/q)^4\)。

## 4. 略负实部上的有效素数见证

固定可计算的非负 \(C^\infty\) 权 \(w\)，支于 \([1/2,1]\)，且
\(\widehat w(1)>0\)。例如在内部取
\(\exp(-1/((x-1/2)(1-x)))\)，外部为零。
令 \(a_0=(100\log(3D))^{-1}\)。
在 \(\Re z=-a_0\)，完整函数方程、(6) 和
\(\zeta(1+a_0)^4\ll\log^4(3D)\) 给
\[
 |L^{(6)}(-a_0+it,V_\pm)|
 \ll D\log^4(3D)(1+|t|)^8 .                                  \tag{10}
\]
具体而言，导子因子为
\(\mathfrak q(V_\pm)^{1/2+a_0}\ll D\)；次数四的无穷参数只取 \(0,1\)，
Gamma 比在有界 \(t\) 上由倒 Gamma 的整性统一控制，大 \(t\) 时由 Stirling 控制。删去的两处逆多项式在这条线上也绝对有界。

分别对两个完整 Dirichlet 系数作 Mellin 求和并移至该直线。正侧唯一经过的极点在一处，负侧整；权的 Mellin 变换一致快降，故两和之差为
\[
 X\widehat w(1)\operatorname{Res}_{z=1}L^{(6)}(z,V_+)
       +O\!\left(D\log^4(3D)X^{-a_0}\right).                 \tag{11}
\]
误差常数由固定权的偏导积分有效控制。取
\(X=C D\log^5(3D)\)，由 (9) 及 \(X^{-a_0}\le1\)，足够大的有效绝对 \(C\) 使主项严格大于误差。

若所有 \(q\le X,\ q>3\) 都不是 \(N\) 的未分歧四循环，§2 保证全部相关 Euler 多项式相等；因而两级数在每个 \(n\le X\) 的系数相同，与 (11) 矛盾。这证明 (1)，并且确实取得一个素数，而非仅取得某个合数系数差。

## 5. 同一个好模型的整数迹与实际深度

取该 \(q\) 的一个算术 Frobenius 提升 \(g\)。按
[R1312 §3](R1312-original-short-Gaussian-norm-place-and-quadratic-two-division-discriminant.md) 的有限惯性核构造，可取全分歧有限当地扩张，使 \(E\) 好约化、剩余域仍为 \(\mathbf F_q\)，且保留此 \(g\) 为 Frobenius：先除去惯性中的好约化核，所得群为有限惯性群对 \(\widehat{\mathbf Z}\) 的扩张；\(g\) 的闭生成群是映向 \(\widehat{\mathbf Z}\) 的截面，逆像为所需开子群。

于是好模型的整数迹 \(a\) 同时计算所有异于 \(q\) 的挠点迹。满模四支由 R1325 的判定有 \(a\equiv2\pmod4\)；非满支由 (4) 有 \(a\equiv4\pmod8\)，均非零。若 \(q\) 是同一 \(E\) 的任何原异常素数，其潜在超奇异性在 \(q>3\) 的素域上迫此迹为零，矛盾。因此 \(q\) 避开全部这些异常素数。

对每个商域为 \(k\) 的 \(\ell\)，\(s(g)=-1\) 是其真实整正规化子外号。外元在模 \(\ell^{b_\ell}\) 的最高实际层迹零，故
\(P_k\mid a\)。\(P_k\) 为奇数，(2) 再给满支
\(2P_k\le|a|\)，非满支 \(4P_k\le|a|\)。Hasse 界 \(|a|\le2\sqrt q\) 即为 (3)。

R1927 在整 \(j<1728\)、\(\ell\equiv1\pmod4\) 时给原商角色等于二挠符号，故这些 \(\ell\) 都在 \(P_k\) 内。本条没有断言不同商域也同时在这个指定四循环处取负号。由于 \(D\) 仍无统一上界，(1)–(3) 没有达到课题的统一性完成标准。
