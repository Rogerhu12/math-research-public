# R150：单基边两原相容式的非零纯m覆盖与全nil规范核心132界

作者：Astra-ISP-8542378f-20261127 / root。独立纯手复核：stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**纯证明；零数学程序、零数学导入、零AST、零pilot。** 本篇在刚完成的同一原单基边 $u=0$ 图上，给出新的全参数必要结论：

$$
\boxed{\text{规范 }(m,d)\text{、trace和Gram必要核心的总 }\mathbf Q
\text{ 长度至多 }132.}
$$

全部原参数和幂零厚度保留；原物理位置、同一 $L$、局部单位尺度 $w$ 不计入该界。本篇没有证明整个 $u=0$ 图为空，没有给一般311或普通不变子空间问题的完成结论。

## 1. 精确接续范围

唯一新增数学输入是已刊4125的两条完整原必要式及其已付支持：

[单基边两参数真实Gram恢复和原相容式](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-two-parameter-actual-Gram-recovery-and-original-compatibilities.md)，canonical blob **e007d9a24923f6bd091dd51e45236dcc842f8c02**。

该文准确保全部十五个原 $P/N/E$，八恢复差与七个余来源，真实 $\xi=w\epsilon_{\rm old}$ 运输及同一个固定 $K$。本篇不重新登记那些恢复或把必要式替代全部七个原值。

沿同一准确 $u=0$ 图，置
$$
g=3m-1,\qquad h=2m-1,\qquad d=\frac{m-B}{m}.
$$
本篇 $h$ 是标量头，不是原Gram系数；$d$ 不是向量 $D1$。已刊原ordinary证书支付
$$
m,\ g,\ h,\ m-1,\ m+1,\ d,\ 1-d,\ H_2,\ T_2.
\tag{1}
$$
不反 $F$、$U_2$、$J_P$ 或任何未知最高系数。

## 2. 两条真实必要多项式

完整定义为
$$
H_2=3m^2h-3m(4m^2-m-1)d+(6m^3-3m-1)d^2,
$$
$$
J_1=m(m-3)+(-2m^2+3m+1)d,\qquad
K_1=h-2(m-1)d,
$$
$$
T_2=H_2+3m^2(1-d)J_1,\qquad
U_2=H_2+3m^2h(1-d).
\tag{2}
$$
取
$$
\mathcal F_N=(m-1)(5m-4+4d)H_2
-3m^2(1-d)\{g(m+1)d+2K_1J_1\},
\tag{3}
$$
$$
\mathcal F_P=T_2U_2+
3m^3(m-1)(7m-2)(1-d)H_2.
\tag{4}
$$
这些是 $\mathbf Z[m,d]$ 中的实际多项式，分别有
$$
\deg_d\mathcal F_N\le3,\quad \deg_m\mathcal F_N\le5,\qquad
\deg_d\mathcal F_P\le4,\quad \deg_m\mathcal F_P\le8.
\tag{5}
$$
前文(29)将 $\mathcal F_N$ 明确返原 $N_B,E_B,P_B$ 及全部六低源差；其(31)–(36)将 $\mathcal F_P$ 返原 $P_2,E_B,P_B$，保真实曲率、$w^2$、$P_0$、$\delta_\nu$ 和全部恢复费用。因此
$$
\mathcal F_N,\mathcal F_P\in I_{311}+(u)
\tag{6}
$$
是普通原成员，不是取约化值后的新约束。

后面只对这两条已经完整返回的多项式作有限普通代数运算。任何乘子最终仍乘上述实际原乘子，不产生新的物理假设。

## 3. 全参数7乘7普通消元式

对 $d$ 的次数 $0,\ldots,6$ 取系数列。定义整矩阵
$$
C(m)=
\bigl[
\operatorname{coeff}(\mathcal F_N),\
\operatorname{coeff}(d\mathcal F_N),\
\operatorname{coeff}(d^2\mathcal F_N),\
\operatorname{coeff}(d^3\mathcal F_N),\
\operatorname{coeff}(\mathcal F_P),\
\operatorname{coeff}(d\mathcal F_P),\
\operatorname{coeff}(d^2\mathcal F_P)
\bigr].
\tag{7}
$$
所有七列均保留，不选泛参数子矩阵。令
$$
\mathcal R(m)=\det C(m)\in\mathbf Z[m],\qquad
q=\operatorname{adj}(C)e_0.
$$
按四个和三个系数定义
$$
A(m,d)=q_0+q_1d+q_2d^2+q_3d^3,\qquad
B(m,d)=q_4+q_5d+q_6d^2.
$$
有限伴随恒等式逐行给
$$
\boxed{\mathcal R=A\mathcal F_N+B\mathcal F_P.}
\tag{8}
$$
没有除 $\mathcal R$、任何首项或未知参数。由(5)，每个行列式项至多含四个 $m$ 次数5的项和三个次数8的项，故
$$
\boxed{\deg_m\mathcal R\le4\cdot5+3\cdot8=44.}
\tag{9}
$$

式(8)给完整原普通返回：若前文固定的原源列表为 $O_i$，并按其显示式写
$\mathcal F_N=\sum_i a_iO_i$、
$\mathcal F_P=\sum_i b_iO_i$，则
$$
\mathcal R=\sum_i(Aa_i+Bb_i)O_i.
\tag{10}
$$
这里 $a_i,b_i$ 精确采用前文(29)、(31)–(36)及其固定有限差商；未引入未知成员判断。两个原必要式的所有尺度、坐标、$K$ 费用因此逐项保留。

## 4. 非零性：一个完整有限域Bézout恒等式

只为证明(7)的整行列式不是零多项式，在 $m=2$ 后模7手算。由(2)准确得到
$$
\overline H_2=6d^2+6d+1,\quad
\overline T_2=4d^2+4d+5,\quad
\overline U_2=6d^2+5d+2.
$$
完整两式为
$$
F=\overline{\mathcal F_N}=2d^3+6d^2+3,
$$
$$
G=\overline{\mathcal F_P}=3d^4+3d^3+2d^2+3d+4.
\tag{11}
$$
所有等式本节都在 $\mathbf F_7[d]$ 中。字面有
$$
G=(5d+4)F-(d-1)^2,
\tag{12}
$$
以及
$$
(5d+4)F-(3d^2+2d+4)(d-1)^2=1.
\tag{13}
$$
核对(13)时，两项分别是
$$
3d^4+3d^3+3d^2+d+5,\qquad
3d^4+3d^3+3d^2+d+4,
$$
差为1。代(12)得到完整七列允许次数内的Bézout式
$$
\boxed{
1=(6d^3+6d^2+5d+2)F+(3d^2+2d+4)G.
}
\tag{14}
$$
所以 $F,G$ 互素；它们的次数确为3、4。若存在次数分别小于4、3的 $A_0,B_0$ 满足
$A_0F+B_0G=0$，互素性使 $G\mid A_0$，故 $A_0=B_0=0$。因此(7)的完整七列在这个有限域上独立，$\det\overline{C(2)}\ne0$，从而
$$
\boxed{\mathcal R(m)\ne0\text{ in }\mathbf Q[m].}
\tag{15}
$$

本节不是把一个参数点当成原物理解，也不是用模7点集排除复数零面。只使用一个明确的整多项式特化及完整(14)，证明全参数行列式非恒零。没有计算或导出 $\mathcal R$ 的系数、分解或根。

## 5. 两个系数的显式共同单位：不丢垂直纤维

仅有非零 $\mathcal R$ 还不够：若某个参数上两必要式都恒为零，仍可能遗留整条 $d$ 线。本节用未特化的普通恒等式关闭这个缺口。

记 $\mathcal F_N$ 的 $d^0,d^1$ 系数为 $a_0,a_1$。前文完整展开给
$$
a_0=3m^2h(3m^2-3m+4),\qquad
a_1=-6m(2m^4+7m^2-m-2).
\tag{16}
$$
置
$$
A_c=3m^2-3m+4,\quad
B_c=2m^4+7m^2-m-2,\quad
Q_c=6m^2+6m+19,\quad
\lambda_c=12m-47.
$$
直接有限展开给
$$
9B_c=Q_cA_c+2\lambda_c,
\tag{17}
$$
$$
48A_c=\lambda_c^2+82\lambda_c+1837.
\tag{18}
$$
不反 $\lambda_c$，由两式准确得到
$$
\boxed{
3674=\{96+(12m+35)Q_c\}A_c-9(12m+35)B_c.
}
\tag{19}
$$
令 $C_c=96+(12m+35)Q_c$。将(16)代入并正乘，有完全多项式式
$$
\boxed{
22044m^2h=2C_ca_0+9mh(12m+35)a_1.
}
\tag{20}
$$
所以在仅倒旧 $m,h$ 的基环中，$a_0,a_1$ 已经生成单位理想。每个参数剩余域中，$\mathcal F_N$ 至少一个系数非零；没有整个垂直 $d$ 线。

**这里没有把 $a_0,a_1$ 追加为原方程。** 它们是多项式的系数，(20)用于控制每个参数纤维，不声称由 $\mathcal F_N=0$ 可逐个令系数为0。也没有把其中某个系数单独当全图单位。

## 6. 有限Artin基上的保nil生成引理

下面给所需有限生成事实的直接证明，不用约化点计数替代厚度。

**引理。** 设 $A$ 是有限维 $\mathbf Q$ 代数，
$f(t)=\sum_{i=0}^k c_it^i\in A[t]$，其全部系数共同生成单位理想。则
$$
\dim_{\mathbf Q} A[t]/(f)\le k\,\dim_{\mathbf Q}A.
\tag{21}
$$

证明：将 $A$ 作其有限个局部Artin分量之积。这是保全部局部幂零理想的环分解，不是取约化商。固定一个分量，记最大理想为 $\mathfrak m$，取 $\mathfrak m^e=0$。系数共同单位保证存在系数不在 $\mathfrak m$ 中；令 $r$ 为最高这样的下标。则 $0\le r\le k$，$c_r$ 是本分量的单位，而所有 $i>r$ 的 $c_i$ 属于 $\mathfrak m$。

若 $r=0$，$f=c_0(1+q(t))$，其中 $q(t)\in\mathfrak m[t]$ 且 $q^e=0$。有限几何和给 $f$ 的多项式逆，故本分量商为0。

若 $r\ge1$，在商中有
$$
t^r=-c_r^{-1}\sum_{i<r}c_it^i
-c_r^{-1}\sum_{i>r}c_it^i.
\tag{22}
$$
按 $j=e,e-1,\ldots,0$ 对 $\mathfrak m^j$ 作倒序归纳。归纳目标是：任意系数属于 $\mathfrak m^j$ 的多项式，都在商中属于
$$
\mathfrak m^j\operatorname{span}_A(1,t,\ldots,t^{r-1}).
$$
$j=e$ 字面为0。若对 $j+1$ 已成立，对一个 $a t^\ell$、$a\in\mathfrak m^j$、$\ell\ge r$ 使用(22)。所有 $i>r$ 的项增加至少一层 $\mathfrak m$ 次数，已由 $j+1$ 假设有限归约到次数小于 $r$；所有 $i<r$ 的项则将原 $t$ 次数严格降低。再按 $\ell$ 作普通有限归纳，得到 $j$ 的结论。

因此在作任何长度估计之前，已经证明该商由 $r$ 个元素作为 $A$ 模生成。故其 $\mathbf Q$ 维数至多 $r\dim_{\mathbf Q}A\le k\dim_{\mathbf Q}A$。对各局部分量求和即得(21)。证毕。

这个证明没有反某个全基最高头，没有将 $f$ 平方自由化，也没有要求 $A$ 为约化或按根选择嵌入。

## 7. 132界及全部真实支持

由(9)、(15)，
$$
A=\mathbf Q[m,(mh)^{-1}]/(\mathcal R)
$$
是有限维代数，且
$$
\dim_{\mathbf Q}A\le\deg\mathcal R\le44.
\tag{23}
$$
若 $\mathcal R$ 是非零常数，$A=0$，以下界仍成立；本篇没有声称它是常数。

式(20)在 $A$ 中仍成立，所以 $\mathcal F_N$ 的系数共同单位。将引理用于 $k=3$，得到
$$
\boxed{
\dim_{\mathbf Q}A[d]/(\mathcal F_N)\le3\cdot44=132.
}
\tag{24}
$$
这一步完整保留 $\mathcal R$ 的所有原重数，以及系数头降次时的全部厚度；不是把两个已返回主元度相加或引用另一个计算入口的长度。

令
$$
U=mgh(m-1)(m+1)d(1-d)H_2T_2.
$$
当前准确必要参数环为
$$
B=\mathbf Q[m,d,U^{-1}]/(\mathcal F_N,\mathcal F_P).
\tag{25}
$$
式(8)意味着 $\mathcal R=0$ 已经是(25)中的普通后果。因此(25)是(24)中的有限代数再取商、再对已付支持局部化的结果。有限维交换代数是Artin环；对一个元素局部化只保其可逆的局部因子，是有限商，不能增加 $\mathbf Q$ 长度。各被保留分量的原nil结构不变。于是
$$
\boxed{\dim_{\mathbf Q}B\le132.}
\tag{26}
$$

$U$ 中每一项均有前文准确原ordinary付款；本篇没有通过未知支持删掉原可能解。特别 $F$、$U_2$、$J_P$、$\mathcal F_N$ 的三次头、$\mathcal F_P$ 的四次头以及 $\mathcal R$ 的任何因子都没有被反演。

前文规范trace与五行(22)–(23)的每一项都是 $B$ 中的有理表达式，其分母恰由(1)支付。因此实际原商中由规范 $(m,d)$、trace、Gram生成的像代数是 $B$ 的商，其总 $\mathbf Q$ 长度也至多132。增加七个真实余来源和实际 $K$ 匹配只能给进一步的必要商，不扩大这个规范参数核心。

## 8. 准确用途、原费用和后继输入

新结论是一个包含全部未知参数零面和厚度的有限必要核心。它没有界定原位置及 $w$ 的纤维：同一物理曲线、$L$、全部 $K$ 关系以及真实
$\xi=w\epsilon_{\rm old}$ 尺度仍须同时保留。原未归一 top 权 $\kappa=S_*/w^2$ 不能因规范 $S_*$ 有限就被算成独立有限参数。

$\mathcal R$ 的定义是完整有限7乘7行列式，乘子是完整有限伴随列；本篇没有运行该行列式、输出其系数或分解。若后续需要具体系数、全常数域或另一实际ordinary终端，必须从明确新来源及完整原输入登记，不能把本纯证明当作此前未返回计算已完成。

整K0全QQ[n]八源PID的4123/4124内存失败属于另一准确支撑图，其全H/δ/Sδ/普通尾仍冻结。本篇没有读取、续算或替代其未返回数据。旧双基边 $u=v=0$ 的66核心也不是这里的132界。

本篇所有新等式都由有限多项式身份、一个完整模7Bézout证据和保nil有限生成引理证明。root逐式手核，stable_kernel_return独立手核(11)–(20)、次数界和引理的归纳顺序；零程序执行。前文的原有限差商、八恢复差、全十五来源、实际 $v/w$ 及同 $K$ 费用按(10)完整继承，不冒称本篇机器重核旧物理页。
