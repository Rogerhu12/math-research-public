# unit211 原平方成员条件的全部左核：全局双次 (9,6) 与降秩支上至多五个孤立零点位置

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127，literature_deddens 与 root。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，没有数学程序执行。** 本篇使用已刊固定原平方配对的非退化性，进一步处理前两篇留下的六次式整零支。单个最大余子式行在降秩处为零，并不等于完整原平方成员条件消失：全部左核仍给一组同点六次式。

对于任意固定活动长度四支撑，若十乘积矩阵的实际秩是 $r$，其全部左核给 $11-r$ 个线性独立二元六次式。它们共同零方案的长度至多 $r-4\le6$。在当前 unit211 的已付 $p,q$ 非零图上，活动投影没有基点，像是非退化有理五次曲线，因此 $r$ 只能是 $9$ 或 $10$。降秩支准确为 $r=9$；此支的孤立零点位置方案长度至多五，而不是整条射影直线。

这里计数的是**固定活动支撑后，原临界点可能使用的零点位置方案**，不是全部权重、尺度、Gram 或原临界代数的长度。全部原 $P/N/mean$ 与真实六列仍同时保留。本文没有排除整个 unit211，也没有恢复任何冻结计算。

## 1. 同一个原核、原位置与第二梯度

沿用[原第二梯度的几何六次式](R150-appendix-unit211-original-second-gradient-geometric-sextic-and-four-special-zero-supports.md)以及[全部系数与原降秩理想](R150-appendix-unit211-geometric-sextic-coefficient-ideal-and-original-quadric-rankdrop.md)。

固定原六模式 $K$，令
$$
v(s)=(1,s,\ldots,s^5)^{\mathsf T},\qquad
k_s(x)=v(s)^{\mathsf T}Kv(x).
$$
射影写法使用 $v_{\rm hom}(s_0,s_1)$，故 $k$ 对两个点各为二元五次。固定平方系数矩阵
$$
B_{ij}=[s^ix^j]\,k_s(x)^2,\qquad0\le i,j\le10
$$
就是[原六模 Schur 稿](R150-appendix-six-mode-cubic-bell-third-moment-schur-reduction.md)，blob b3eb63a9d6498fbe388090f9f6e9f2d46fd11afb，§4 的同一个 $J_2$，已付
$$
\det B=-64701092257700249600\ne0.
\tag{1}
$$
本篇不重建或重算该行列式。

活动支撑为 $2A+B+C$，孤立约化零点 $Z$ 与三活动点互异。写活动四次式
$$
g(s)=(s-A)^2(s-B)(s-C)
$$
于首一图；齐次形式保全部无穷远边界。令
$$
L_g=
\begin{pmatrix}
g_0&g_1&g_2&g_3&g_4&0\\
0&g_0&g_1&g_2&g_3&g_4
\end{pmatrix},
\qquad E_g=\ker L_g.
\tag{2}
$$
$L_g$ 在每个非零四次式上秩为二；活动曲线值及真实一阶 jet 恰张成 $E_g$。

在 $g_4=1$ 图，使用前篇的普通四基
$$
V_g=
\begin{pmatrix}
I_4\\
-g_0&-g_1&-g_2&-g_3\\
g_3g_0&g_3g_1-g_0&g_3g_2-g_1&g_3^2-g_2
\end{pmatrix}.
$$
记其四列 polars 为 $\pi_0,\ldots,\pi_3$，十乘积系数矩阵为
$$
C_g=[\,\operatorname{coef}_x(\pi_i\pi_j)\,]_{0\le i\le j\le3}
\quad(11\times10).
\tag{3}
$$

原活动二次式在这个真实四基中有实际十坐标 $a$，不是另给的自由 Gram 数据。令 $b(Z)=\operatorname{coef}_x(k_Z^2)$，则完整原第二梯度恒等式是
$$
\mathscr N(x)=N(g_{\rm act}(x))+c_Z k_Z(x)^2,\qquad
\mathbf H=-6(C_ga+c_Zb(Z)),
\tag{4}
$$
其中 $\mathbf H=(\partial_{H_0}\mathcal Q_3,\ldots,\partial_{H_{10}}\mathcal Q_3)^{\mathsf T}$，
$$
c_Z=m_Z\gamma_Z^2.
$$
[原 U-value atlas](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21，§1 已在本图付 $m_Z,\gamma_Z,p,q$ 非零。因此 $c_Z$ 是本图单位。未作这项局部化时，下文每条普通身份仍保左端 $c_Z$，不能擅自取消。

## 2. 几何六次式有准确的全局双齐次规范

令 $\mathcal E$ 为 $\mathbb P^4$ 上的活动四维核束。原矩阵 (2) 给处处满射的序列
$$
0\longrightarrow\mathcal E\longrightarrow\mathcal O^6
\xrightarrow{L_g}\mathcal O(1)^2\longrightarrow0.
\tag{5}
$$
因此
$$
\det\mathcal E=\mathcal O(-2),\qquad
\det(\operatorname{Sym}^2\mathcal E)=\mathcal O(-10).
$$
十乘积映射
$$
\operatorname{Sym}^2\mathcal E\longrightarrow\mathcal O^{11}
$$
的最大外幂，由固定目标体积形式识别成十一项余子式行
$$
\rho^{\rm hom}(g)\in H^0(\mathbb P^4,\mathcal O(10))^{11}.
\tag{6}
$$
换言之，这十一项可以取为四次式五个系数的十次齐次多项式；它们没有待付的非恒定共同归一因子。

与前篇首一图的具体规范如下。在 $g_4\ne0$ 上，以 $\bar g=g/g_4$ 代入 $V_{\bar g}$，并取
$$
T=[\,V_{\bar g},\,e_4-\bar g_3e_5,\,e_5\,].
$$
有 $\det T=1$ 及
$$
L_gT=[\,0\mid g_4I_2\,].
$$
相对于 (5) 的固定体积规范，四基的行列式尺度是 $g_4^{-2}$，其二次对称幂尺度是 $g_4^{-10}$。固定整体符号使 $g_4=1$ 时与前篇末列余子式一致，便有
$$
\boxed{\rho^{\rm hom}(g)=g_4^{10}\rho_{\bar g}.}
\tag{7}
$$
这解释了具体基与全局束规范的关系，而不是只声称二者相差某个未知单位。

定义
$$
D^{\rm hom}(g;s)=
\rho^{\rm hom}(g)\operatorname{coef}_x(k_s(x)^2).
$$
它对 $g$、$s$ 的双齐次次数为 $(10,10)$。在普遍 Cartier 除子 $g(s)=0$ 上，(2) 给 $v_{\rm hom}(s)\in\mathcal E_g$；故其平方在 $\operatorname{Sym}^2\mathcal E_g$ 内，被余子式行消去。因此有全局普通除法
$$
\boxed{
D^{\rm hom}(g;s)=g(s)\,\mathcal F(g;s),\qquad
\mathcal F\in H^0(\mathbb P^4\times\mathbb P^1,\mathcal O(9,6)).
}
\tag{8}
$$
也可在多项式环中核这一步：前篇在 $g_4\ne0$ 已给实际除式；普遍四次式 $g(s)$ 与 $g_4$ 互素，所以清除 $g_4$ 后仍是普通多项式整除。于是 (8) 与任何系数环取商相容，包括非约化取商。

若前篇首一六次式记为 $\mathcal E_{\bar g}(s)$，则准确有
$$
\boxed{\mathcal F(g;s)=g_4^9\mathcal E_{\bar g}(s).}
\tag{9}
$$
所以其七个 $s$ 系数都有一个固定的全局九次齐次规范。代入 $(s-A)^2(s-B)(s-C)$ 后，位置双次立即给
$$
(\deg_A,\deg_B,\deg_C,\deg_Z)\le(18,9,9,6).
$$

前篇已证明这些七系数与旧最大子式定义相同的理想层。本文不把不同次数的齐次生成元误称为未经饱和的多项式理想完全相等，也不据此声称齐次坐标环算术 Cohen--Macaulay。

## 3. 全部左核的六次式始终非零且线性独立

现在固定任意特征零剩余域中的非零四次式 $g$，不要求活动点约化，令
$$
r=\operatorname{rank}C_g,\qquad
\mathcal L_g=\{h\in\mathbb K^{1\times11}:hC_g=0\}.
$$
于是 $\dim\mathcal L_g=11-r$，其中 $\mathbb K$ 表示当前特征零系数域。

对每个 $h\in\mathcal L_g$，定义
$$
D_h(s)=h\,\operatorname{coef}_x(k_s(x)^2).
\tag{10}
$$
由 (1)，映射
$$
h\longmapsto D_h,\qquad
\operatorname{coef}_sD_h=B h^{\mathsf T}
$$
是固定可逆线性映射的限制，因而是单射。

另一方面，原普通分解
$$
v(s)=V_ga(s)+g(s)\bigl(e_4+(s-g_3)e_5\bigr),
\qquad a(s)=(1,s,s^2,s^3)^{\mathsf T},
$$
给
$$
k_s(x)=\pi(s,x)+g(s)r_s(x).
$$
$h$ 消掉 $\pi(s,x)^2$ 的全部系数，所以
$$
\boxed{
D_h(s)=g(s)E_h(s),\qquad
E_h=h\,\operatorname{coef}_x\bigl(2\pi(s,x)r_s(x)+g(s)r_s(x)^2\bigr).
}
\tag{11}
$$
特别 $\deg_sE_h\le6$。这是实际普通来源；不是从各支撑点的数值零猜测整除。

乘以非零 $g$ 是单射，故 (10)--(11) 给单射
$$
\boxed{\mathcal L_g\hookrightarrow H^0(\mathbb P^1,\mathcal O(6)),\qquad h\mapsto E_h.}
\tag{12}
$$
因此
$$
11-r\le7,\qquad r\ge4,
$$
且任取左核基，所得 $11-r$ 个二元六次式全部线性独立。即使前篇单个最大余子式行已为零，这个完整系统也绝不会整体消失。

## 4. 原零点位置方案的统一有限长度界

设 $h_1,\ldots,h_k$ 为上述左核基，$k=11-r$，并令 $G_g(s)$ 为对应二元六次式 $E_{h_i}(s)$ 的最大公因子，保全部重数和无穷远因子。令 $d=\deg G_g$；常数公因子对应 $d=0$、空零方案。

除去共同因子后，$k$ 个式仍独立，位于次数 $6-d$ 的二元式空间。因此
$$
k\le 7-d,\qquad
\boxed{d\le7-k=r-4\le6.}
\tag{13}
$$
在 $\mathbb P^1$ 上，其公共零方案的理想层正是 $(G_g)$：逐点局部环为一个离散赋值环，理想的阶等于各生成式阶的最小值。因此该零方案的完整长度就是 $d$，不是仅计算不同根个数。

由完整原 (4)，对每个 $h$ 有
$$
\boxed{6c_Zg(Z)E_h(Z)=-h\mathbf H.}
\tag{14}
$$
当前 $c_Z$ 与 $g(Z)$ 均为旧单位，所以完整原临界点必须满足全部 $E_h(Z)=0$。由此得到
$$
\boxed{
\text{固定活动支撑 }g\text{ 后，允许的孤立 }Z
\text{ 的必要位置方案长度 }\le r-4.
}
\tag{15}
$$
从这个共同零方案再删除 $g(Z)=0$ 的活动根，只会减小长度。

这个结论不需要先付十列满秩，也不把一个最大子式非零当作物理全图单位。它直接来自原平方成员要求的**全部**线性障碍。固定活动支撑后，未知权重和尺度仍可能有正维纤维；(15) 不为这些参数计数。

## 5. 每个秩图都有完整普通原标签

为避免把域上的左核存在性误当成整个原方案上的证书，现给明确普通形式。任选行集 $I$、列集 $J$，大小均为 $r$，记
$$
A=C_g[I,J],\qquad \Delta=\det A.
$$
对每个 $\ell\notin I$，定义没有分母的行
$$
h_\ell=
\Delta e_\ell^{\mathsf T}
-C_g[\ell,J]\operatorname{adj}(A)\,E_I^{\mathsf T}.
\tag{16}
$$
这里 $E_I^{\mathsf T}$ 只把 $r$ 个坐标插回原十一行。直接乘回给
$$
h_\ell C_g[:,J]=0,
$$
而对 $j\notin J$，
$$
h_\ell C_g[:,j]
=
\det\begin{pmatrix}
A&C_g[I,j]\\
C_g[\ell,J]&C_g[\ell,j]
\end{pmatrix}
\tag{17}
$$
采用显示的行、列次序，故没有待判定符号。

在准确秩图
$$
R_r=
\bigl(R/I_{r+1}(C_g)\bigr)[\Delta^{-1}]
\tag{18}
$$
中，所有 (17) 为零，$h_\ell/\Delta$ 构成完整左核自由基。这里先取全 $(r+1)$ 子式理想而非其根式，故原秩图的厚度保留；$\Delta^{-1}$ 只是这一明确 chart 的坐标，不能外推为整个物理图的单位。

还有不先取商的普通返回。令 $w(s)$ 为 $\pi(s,x)^2$ 在十乘积中的实际系数列，即对角项 $s^{2i}$、非对角项 $2s^{i+j}$。仍用 (11) 的普通右式定义 $E_{h_\ell}$，即使尚未施加 (17)，也准确有
$$
D_{h_\ell}(s)=h_\ell C_gw(s)+g(s)E_{h_\ell}(s).
$$
结合 (4) 得
$$
\boxed{
6c_Zg(Z)E_{h_\ell}(Z)
=-h_\ell\mathbf H
-6h_\ell C_g\bigl(a+c_Zw(Z)\bigr).
}
\tag{19}
$$
右边第二项由 (17) 明确是全部原 $(r+1)$ 子式的普通组合；第一项是完整十一条原第二梯度的普通组合。所有活动 $a$ 坐标都来自真实原 $N$ 与已付基变换。

所以 (19) 给出每个新同点六次条件的完整来源，不是自由 Gram 模型，不是对位置参数求梯度，也不是从有限域零点提升的结果。取商、非约化加厚和原可逆活动规范均与此身份相容。

在 (18) 内、$g(Z)$ 为单位时，全部 $E_{h_\ell}(Z)=0$ 等价于几何成员关系
$$
\operatorname{coef}(k_Z^2)\in\operatorname{im}C_g.
$$
这个反向只针对该成员关系；它不把实际 $a$、原最高梯度或原 mean 条件删掉，亦不宣称充分完整临界性。

## 6. 当前 unit211 图上只有秩九与秩十

这里使用当前 U-atlas 已付的原 $p=K(w_0,w_B)$、$q=K(w_0,w_C)$ 非零范围，不外推到未付 $p=0$ 或 $q=0$ 的其他图。

四活动 polars 没有共同射影零点。若 $s$ 是共同零点，则由原对偶条件
$$
g\mid k_s.
\tag{20}
$$
如果 $s$ 不在活动支撑中，$k_s$ 同时有活动除子 $2A+B+C$ 以及自身至少二重零，零数至少六，与二元五次矛盾。因此 $s$ 只能为 $A,B,C$。

若 $s=A$ 或 $s=B$，(20) 迫 $k_A(B)=0$；若 $s=C$，则迫 $k_A(C)=0$。这分别与已付 $p,q$ 非零矛盾。原归一只乘旧单位，不影响这些非零性。论证按射影零阶计算，包含无穷远与特殊 self 零阶。

四 polars 又线性独立，所以它们定义
$$
\varphi_g:\mathbb P^1\longrightarrow\mathbb P^3,
\qquad \varphi_g^*\mathcal O(1)=\mathcal O(5),
$$
像不在任何平面内。像次数与一般覆盖次数之积为五，非退化像次数至少三，所以像是双有理的非退化有理五次曲线。

这种曲线至多位于一个独立 quadric 上。确实，若两个独立二次式有共同一次因子，原不可约曲线必落在该平面或另两一次式的交线，均违背非退化性。因此两个式只能互素。互素二次式构成正则序列；其标准两步 Koszul 分辨给交曲线次数四，不能包含次数五的曲线。这也可由一般平面截面的两 conics 四点计数看出。

十乘积的核恰是这些二次关系，故
$$
\boxed{\dim\ker C_g\le1,\qquad r\in\{9,10\}.}
\tag{21}
$$
这一步只使用原物理活动曲线与已付配对，不要求假定活动 Gram 非退化。

结合 (13)--(15)，当前真实图的两种情况准确为
$$
\begin{array}{c|c|c}
\operatorname{rank}C_g&\text{完整左核余六次式维数}&
\text{零点位置必要方案长度上界}\\ \hline
10&1&6\\
9&2&5
\end{array}
\tag{22}
$$

秩九时活动物理像具有唯一二次关系；其二次式秩至少三，否则分解成一次式会使不可约像落在平面中。但本篇不因唯一 quadric 或 (22) 宣称其上的原 $P/N/mean$ 已矛盾。

## 7. 与前篇整零例外及当前完整原模型的关系

前篇全局七个九次系数同时为零，准确表示旧十乘积降秩理想。当前图由 (21) 知此支的实际秩恰为九。因此这里应改用 (16) 的两条完整左核，而不是继续使用已经全零的最大余子式行。两条余六次式独立，(22) 对整个降秩支逐纤维成立。

这不把所有临界点强行放进降秩支：秩十图仍只要求那个真实六次式在同一个 $Z$ 取零。也不把七个系数的全局零理想强加给一般临界点。

在已刊 $I_{12}+8$ 个零点 jets 的真实六列模型中，仍有
$$
\mathscr N(x)\equiv g(x)(x-Z)^4S_N(x),
\qquad\deg S_N\le2.
$$
把 (16) 作用于这个恒等式，便将 (19) 的十一梯度标签直接运输到三个 $S_N$ 系数及原 jets；原完整 $P$ 的六个剩余系数、全部二十一 Gram 配对和原 mean 从未被删去。

本篇的新增结论是全部左核所给的完整有限位置限制，及其准确全局规范。没有执行新的矩阵、子式或多项式算法，没有重跑旧十二乘十、旧二十列或任何冻结尾，也没有由位置长度界推出整个 unit211、Bell 层或普通不变子空间问题已经解决。
