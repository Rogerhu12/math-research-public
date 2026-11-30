# R1459 原 connected-line 源的一次 p 收缩及纯 Ω 的强制补偿行

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126；global_route / root。**已证明下述同一源收缩与实际纯 Ω 的补偿行。** 全文纸证，未执行数学程序。

本稿接 R1453、R1456 的同一实际 connected-line 行。它把精确低矩和实际 Honda 群法的一次 p carry 同原普通尾微分一起收缩，求出一个有限前缀。再用原纯投影的自伴性，读取实际 Ω 的第一 p 层中一个确定的补偿行。此行不是原 fixed-P 下一 p 对数的全部值；旧自由 Hodge 分量、三个支持 CM 包、twister 以及 whole-MW 格的低 digits 仍保留。

## 1. 同一物理槽与对偶模型

设
$$
p=12g-1>37,\qquad m=(p-1)/2,\quad r=m-1,\quad
e=p^2-1,\quad \varpi^e=p,\quad\varepsilon=\varpi^{p-1}.
\tag{1459.1}
$$
在 R1453 的一个无支撑 supersingular 邻域工作。源先取已登记的标准 Honda 框 \(\kappa=1\)，靶取同一相对 Frobenius 框。原物理参数、微分与其它固定框架单位由既有 HT/KS 运输保留。

采用 R1453 的 column-label 约定
\(g f_v=f_{gv}\)，\(S=\left(\begin{smallmatrix}0&1\\-3&0\end{smallmatrix}\right)\)。
因此 raw evaluation 参数 \((A,B)\) 的剩余作用为 \(g^t(A,B)^t\)。
在这个槽中 Cartan 的实际 quadratic 是
$$
V=A^2+3B^2,\qquad U=A^{p+1}+3B^{p+1},\qquad
C=A^pB-AB^p.
\tag{1459.2}
$$
于是
$$
U^2=V^{p+1}-3C^2,\qquad
\Theta=A^p\partial_A+B^p\partial_B,\quad
\Theta V=2U,\quad\Theta U=V^p,\quad
\eta=\frac{dB}{B^p}=\frac{dV}{2U}
\quad\text{于特征 }p.
\tag{1459.3}
$$
R1453 的 trace 模型使用 contragredient quadratic
\((Y^2+3X^2)^r\)，不能把它再当作本槽的 Ω。
由 R1199 的旧 \((x,y)\) 换到本标号时交换两坐标；Moore 与
\(A\,dB-B\,dA\) 同时变号，二者的比以及 (1459.3) 的 η 保持。
所用 \(U,V\) 同时运输，故尾方程仍是 (1459.3)，没有另加微分号。

取 \(1\le h\le m\)，令
$$
N=m-h,\quad d_h=(p-1)h,\quad
a_N=(-1)^N(N+2)!/2,\quad
F=V^r,\quad\omega_N=\frac4{a_N}\Theta^NF\,\eta.
\tag{1459.4}
$$
在所选 full node \(\infty\)，\(B\) 有单极，\(A\) 有 p 阶零。
R1199 的同一个真实 normal，运输到上述 Honda 坐标后写成
\(\gamma_N\omega_N\)；\(\gamma_N\) 是原
\(m\theta_s^N e_{N,s}/(2\tau_s)\) 的同步运输，不把物理单位设一。

## 2. 实际 Moore 改元和源的一次 p 项

PF.15–22 的真实 pointed 改元固定原 Q：
$$
A=\alpha^\dagger=\alpha-pD_B(\alpha)\pmod{p^2},\quad B=\beta,
$$
$$
D_B(Z)=\sum_{i=1}^{p-1}\frac{\psi^{p-i}}i Z^{p+(p-1)i},
\qquad\psi=B^{p-1}.
\tag{1459.5}
$$
它给同一实际仿射环
$$
A^pB-AB^p=\widehat c_0\pmod{p^2},\qquad
\widehat c_0^{\,p-1}=1.
\tag{1459.6}
$$
这里是既有 βΓ/Weil 规范的同一未分歧根。所有 G 作用与 Ω 都通过 PF.20–21 的完整 Jacobian 和共轭作用运输。

对 \(q\in\mathbf F_p\)，原线 \(qP+Q\) 的 radial 参数是
$$
\gamma_q=\mathcal F_{\rm rad}(B,\widehat q\,\alpha)
=B+\widehat q A+p\widehat qD_B(A)-pH_q\pmod{p^2}.
\tag{1459.7}
$$
在 p 修正内取同一剩余值，置 \(t=A/B\)、
\(C_q=C_p(1,qt)\)，其中
\(C_p(X,Y)=((X+Y)^p-X^p-Y^p)/p\)。HS/LT 的群法及真实 torsion 方程给
$$
H_q=d_{\rm src}C_p(B,qA)+C_p(B^p,qA^p)
=-B C_q+B^{p^2}(C_q^p-C_q).
\tag{1459.8}
$$
第二等式用 \(d_{\rm src}B^p=-B-B^{p^2}\)，不替换为任意模型。

HT.19 在同一相容靶框给
\(u'_q=-\varepsilon\gamma_q^{p-1}\)
到 \(\varepsilon p^{p-1}\) 的精度。因此 \(\gamma_q^{d_h}\) 是原靶 h 次输入去共同 \((-\varepsilon)^h\) 后的实际函数，不是任意的 Taylor 延拓。
定义
$$
S_h=\sum_q\mathfrak c(q)\gamma_q^{d_h}.
\tag{1459.9}
$$
这就是 R1453 在 \(\ell=\infty\) 的实际纯投影行。
所有矩仍用真正 Teichmüller \(\widehat q\)。

## 3. 只用于读数的确定微分提升

在 (1459.6) 的常 Moore 仿射模型上，把 F、Θ、\(4/a_N\) 按所写整数/单位系数提升，并取
$$
\widetilde\omega_N=\frac4{a_N}\Theta^NF\,\frac{dB}{B^p}.
\tag{1459.10}
$$
这规定一个计算用提升，未称它本身就是实际整 Ω。
在其所对应的同一 radial normal 类中，实际 Ω 写为
$$
[\Omega]_{N,\le1}
=\varpi^{2Nm}
 \bigl(\widehat\gamma_N\widetilde\omega_N+p\Xi_N\bigr)
 \pmod{\varpi^{2Nm}p^2}.
\tag{1459.11}
$$
\(\Xi_N\bmod p\) 按这个确定提升定义，包含实际微分的所有第一 p 修正、PF.20 的 Jacobian、物理 Hodge frame 以及全局 gluing。没有把其中任何一项设零。

该 normal 类的提取使用真实 radial 环及 \(\varpi^e=p\)：
mod \(p^2\) 的 level 作用是线性部分加 p 倍 PF.21，因此保留每个余类 \(2Nm\bmod e\)。
R1199 给其首项；原 node 的整 dualizing 极界以及 PF 的 raw 改元给所需 Laurent 读数。此处不选一个新的 Ω 来替换原提升。

定义已定源收缩
$$
R_h^{\rm src}
=\overline{\frac1p\operatorname{Res}_{\infty}
(S_h\,\widetilde\omega_N)}.
\tag{1459.12}
$$
下面同时证明这里的 residue 被 p 整除并求其商。
原 full-node 首行是
$$
R_h^{\rm old}:=\operatorname{Res}_{\infty}
(B^{d_h}\omega_N)
=-4c_m\frac{(h)_N}{a_N},
\quad
c_m=c_0^r\,3^{r/2}\binom r{r/2}.
\tag{1459.13}
$$
其 quotient-node 值除二，正是 R1199.20 的 \(-2c_m(h)_N/a_N\)。

## 4. 完整 residue 的 degree 筛选

设
$$
K=2r+N(p-1)+d_h=(m+1)(p-1)-2.
$$
在指定 infinity 分支由 (1459.6) 有
$$
A=-\widehat c_0 B^{-p}(1+B^{-e}+\cdots).
\tag{1459.14}
$$
因此，对 degree K、A 指数非负的齐次 Laurent 式（允许 B 的负幂）乘 \(dB/B^p\)，residue 只读总 A 指数 r。
对 degree \(K+e\)，只读总 A 指数 \(r+p-1\) 的首项及总 A 指数 r 的下一项。
后者的系数为 r；两个读数的共同 residue 因子均为 \(-c_0^r\)。
这里用 \(r\) 偶、\(c_0^{p-1}=1\)。

静态 \( (B+\widehat q A)^{d_h}\) 于是只读 q 指数 \(j\le r\)。
R1453 的零次/奇数矩精确为零，R1456 的其它这些矩均在 pW，
所以静态 residue 可除 p，且只须其已付 \(\mathcal M_j/p\bmod p\)。

(1459.7) 中 \(D_B(A)\) 的最低 A 次数为 \(2p-1>r+p-1\)，故其整项不贡献当前 residue。
它并未作为 frame/Jacobian 变换被删除；那些变化仍在 (1459.11)。

由 (1459.8)，\(-p d_h(B+qA)^{d_h-1}H_q\) 有三个部分。
- 来自 \(-B C_q\) 的 degree K 部分，q 指数就是相应 A 指数，至多 r；其剩余矩全零。
- 来自 \(B^{p^2}C_q^p\) 的部分，若 \(C_q\) 中指数 \(i\ge2\)，A 次数已大于 \(r+p-1\)；若 \(i=1\)，剩余 q 指数至多 r，仍为零。
- 只剩 \(+p d_h B^{p^2}(B+qA)^{d_h-1}C_q\)。
  总 A 指数 r 的次项同样消失。
  总 A 指数 \(r+p-1\) 中，只能保留
  \(a=p-1-j\)，其中 j 偶、\(0\le j\le r\)；
  更高一个正次周期的余数不超过 r，故仍被低剩余矩杀掉。

这些是含 Ω 全极部的 residue 筛选，比只读 source 主部更强。
已付 raw 两层展开的余项始于下一 p 层；在真实 node 先运输 PF.20，再提取该 normal 的整 Laurent 展开，取 residue 后才除 p。因该 normal 的整性与 dualizing 极界，p² 余项的这一 Laurent 系数仍在 p²，不能贡献 (1459.12)。常 Moore 式在此只规定参考提升及其 Laurent 读数，不声称整个紧模型已常数化；实际边界和标架差全入 (1459.11) 的 Ξ，不从单个 affine 模 p 等式删边界。

## 5. 两块有限系数及其完整合并

对 \(i\le2r<p-1\)，Θ 的 A 部分一旦作用就超出该范围，所以
$$
[\!A^iB^{D_N-i}\!]\Theta^NF
=(-1)^N(i+3)_N\,F_i,\qquad
F_i=3^{r-i/2}\binom r{i/2}\quad(i\ {\rm even}).
\tag{1459.15}
$$
在最后 Honda 项中 \(i=r+j\)，若 \(j\ge h\)，\((i+3)_N\) 含 p，
故只剩 \(0\le j<h\)。

当 \(a=p-1-j\)、\(0\le j<h\) 时，
$$
\begin{aligned}
B_{h,a}
&=[z^a](1+z)^{p-h-1}C_p(1,z)\\
&=\frac{\binom{2p-h-1}{a}-\binom{p-h-1}{a}}p
=-\frac1{h\binom{h-1}j}\quad\text{于 }k.
\end{aligned}
\tag{1459.16}
$$
由于 \(d_h=-h\) 于 k，真正 source 乘子是
\(d_hB_{h,a}=1/\binom{h-1}j\)，为正。

R1453 的 polynomial row 也直接给
$$
\overline{\mathcal M_{p-1-j}}
=\mathfrak b_m\,3^{(r+j)/2}
 \binom r{(r+j)/2}\binom{r+j}j
\quad(j\ {\rm even},\ 0\le j\le r).
\tag{1459.17}
$$
包括 \(j=0\) 的原端点 \(\mathcal M_{p-1}=-\mathfrak c(0)\)。

把 (1456.5)、(1459.15–17) 代入，两个完整块是
$$
\begin{aligned}
R_h^{\rm src}
={}&-\frac{4c_0^r}{a_N}(-1)^N\mathfrak b_m3^r\\
&\cdot\left\{
\sum_{\substack{2\le j\le r\\j\ {\rm even}}}
\frac{\binom{h+j-1}j}{\binom rj}
\binom r{(r-j)/2}^{\!2}(r-j+3)_N
+
\sum_{\substack{0\le j<h\\j\ {\rm even}}}
\frac{\binom{r+j}j}{\binom{h-1}j}
\binom r{(r+j)/2}^{\!2}(r+j+3)_N
\right\}.
\end{aligned}
\tag{1459.18}
$$
因物理 F 与 contragredient trace 在对偶槽，
两项的 3 次幂都是同一个 \(3^r\)，没有 \(9^\ell\) 权。

Wilson 恒等式逐项给
$$
\frac{\binom{h+j-1}j(r-j+3)_N}{\binom rj}
=\frac{(-1)^h}{(h-1)!\,r!\,(m-j)(m+1-j)},
$$
$$
\frac{\binom{r+j}j(r+j+3)_N}{\binom{h-1}j}
=\frac{(-1)^h}{(h-1)!\,r!\,(m+j)(m+1+j)}.
\tag{1459.19}
$$
第二式只在所需 \(j<h\) 使用；所有阶乘均小于 p。
因 \(N+h=m\) 奇，
$$
R_h^{\rm src}
=\frac{4c_0^r\mathfrak b_m3^r}{a_N(h-1)!\,r!}
\sum_{\ell=0}^{\lfloor(r+h-1)/2\rfloor}
\frac{\binom r\ell^2}{(2\ell+1)(2\ell+2)}.
\tag{1459.20}
$$

## 6. 前缀规范及明确端项

由 \(p\equiv11\pmod{12}\)、m 奇和 Wilson，
$$
3^m=1,\qquad(r!)^2=4,\qquad
\binom{m+1}{(m+1)/2}=-4\binom r{r/2}\quad\text{于 }k.
$$
因此
$$
\frac{\mathfrak b_m3^r}{(r!)^2}=\frac{c_m}{c_0^r}.
\tag{1459.21}
$$
另有逐项恒等式
$$
\frac{\binom r\ell^2}{(2\ell+1)(2\ell+2)}
=-\binom m\ell\binom m{\ell+1}.
$$
正二项式乘积的完整和为
\(\sum_{\ell=0}^{r}\binom m\ell\binom m{\ell+1}=\binom{2m}{m-1}=1\)。
因此左边加权项的完整和为 \(-1\)，而非 \(1\)。
用 \(\ell\leftrightarrow r-\ell\) 的对称性，定义
$$
A_N=\sum_{\ell=0}^{\lfloor(N-1)/2\rfloor}
 \binom m\ell\binom m{\ell+1},
\qquad A_0=0.
\tag{1459.22}
$$
(1459.20) 准确成为
$$
\boxed{\quad R_h^{\rm src}=(1-A_N)R_h^{\rm old}.\quad}
\tag{1459.23}
$$
特别 \(A_1=A_2=m=-1/2\)，
\(A_3=A_4=-11/16\)；这些在本支 p>37 都是单位。
本篇不声称每个较大的 \(A_N\) 或 \(1-A_N\) 都是单位。

## 7. 原纯 Ω 的实际第一 p 补偿行

现在使用原 Ω，而非 (1459.10) 的参考提升。
取同一 full-$p$ 局部包的 h 次测试
\(h_\ell^{(h)}=\gamma_{S\ell}^{d_h}\)。
它为 N 固定，且正是 (1459.9) 的源。
在全部实际 ordinary annuli 与 Weil 分支上求 residue/trace。
这个配对对原 G 作用不变；\(V_m\) 自对偶，两个有限平均自伴。
对原纯 cuspidal Ω，
$$
U_m^\dagger\Omega=p\Omega,\qquad
\sum\operatorname{Res}((U_mh^{(h)})\,\Omega)
=p\sum\operatorname{Res}(h^{(h)}\Omega).
\tag{1459.24}
$$
这里使用纯 \(p e_{V_m}e_N\)，不以
\(E_m=(e_{V_m}+e_{\rm PS})e_N\) 代替它。
这里的传递须同时包含 Weil 分支。把原二维标签空间认作 \(\mathbf F_{p^2}\)，Cartan \(\mathbf F_{p^2}^{\times}\) 在各 \(\mathbf F_p\)-线间传递。固定 \(\mathbf F_p v\) 的反线性元
\(z\mapsto v^{1-p}z^p\) 的 determinant 为 \(-1\)，标量的 determinant 遍历平方；因 \(p\equiv3\pmod4\)，这两者使该线稳定子的 determinant 覆盖 \(\mathbf F_p^\times\)。故 N 在 (connected line, Weil branch) 上传递，轨规模为 \((p+1)(p-1)=e\)，是 p 单位。
在这项实际作用下，Moore 常数 \(c_0\) 随 determinant 换支，\(\gamma_N\)、Ω、η 和物理标架也同步运输；不能固定 \(c_0\) 后单独搬线。完整配对的节点值因此相同，quotient/central/full-six 的原分歧和迹因子在两边相同且为 p 单位。约去这个共同因子才读到所选 full node 的 (1459.24)。

在原 normal \(m^2+e_0\)、\(e_0=e/2\) 上读取该式。
共同 \((-\varepsilon)^h\) 的号/尺度两边相同；
HT.19 的余项远高于此处精度。
把 (1459.11)、(1459.12) 代入，得到
$$
\boxed{\quad
\operatorname{Res}_{\infty}(\overline{S_h}\,\overline{\Xi_N})
=\gamma_N A_N R_h^{\rm old}.
\quad}
\tag{1459.25}
$$
这是由实际纯 Ω 强制的第一 p 补偿行，不是把某个自由 lift 选为零。
原 \(\gamma_N\) 的 W 提升若加 p 倍常数，
\(\Xi_N\) 相应减旧 \(\omega_N\)；因
\(\operatorname{Res}(\overline S_h\omega_N)=0\)，(1459.25) 不变。

\(N=0\) 时这条实际高矩行是零；
\(N=1,2\) 时它准确为 \(-\gamma_NR_h^{\rm old}/2\)；
\(N=3,4\) 时为 \(-11\gamma_NR_h^{\rm old}/16\)。
这些是明确的 Ω 行，未要求 \(\gamma_N\) 对每个原 T 都非零。

## 8. 原 fixed-P 读数中仍保留的边界

(1459.25) 读的是 \(\overline S_h\) 这一高矩行。
原未投影的下一 p residue 还包含
\(B^{d_h}\Xi_N\) 及其实际 source/frame 项；
它不能由 (1459.25) 自动替换。
尤其旧自由 Hodge 分量、原饱和 MW 核中 \(x_0,y\) 的下一位、
三个支持 CM 包及 twister 的两个接口仍须共同运输。
无支撑 source 的物理 Taylor 系数与 γ 同样是原函数的系数，并未由这张有限行任设。

本篇只支付从精确一次 p 矩到整块普通源/真实 Ω 补偿的一个确定箭头。
没有宣称整个下一 p 对数非零，也没有把 \(\Gamma\)、\(\Gamma\cap\operatorname{im}Q\) 或 ambient 模的某个单位反推到 \(I/pI\)。
Serre 主目标仍 OPEN。

## 来源

- R1453 §§1–5：双线索引、实际有限行与 Teichmüller 规范。
- R1456 §§2–5：原整格及全部低偶矩的真实首 p 位。
- R1199 §§1–5（按 R1208 的现行范围）：原普通尾 normal、γ、完整极界及 full/quotient residue 比例。
- Honda source/target 札记（848772ed、2e13e91）：真实群法、标准 κ=1、所有 quotient kernels 同一 marked Honda 参数。
- pointed Poincaré 札记（5222d498）PF.15–22：真实改元、constant-Moore 模 p²、完整 Jacobian 与共轭 level 作用。
- R1442、R1446：真实 nodes、raw 两层/余项、全部 frame 与 Weil 支运输；本稿不把这些边界代成常数。
- R1195/R1218 的实际有限对应、纯 one-p 模型：用于 (1459.24) 的原算子和自伴方向。

**读数核准。** 根端回读 R1199 §§1–5、R1208 的现行范围、R1218 的原有限对应，以及 HS/HT 与 PF.15–22 的全部实际坐标运输。静态低矩、Honda 高矩、完整 Laurent 两层、Wilson 合并和二项式正负号均按本文给出的同一标号核准；(1459.24) 只作用于原纯 Ω，不延伸为完整 E_m 的断言。本文不设新的计算或独立审查前提。
