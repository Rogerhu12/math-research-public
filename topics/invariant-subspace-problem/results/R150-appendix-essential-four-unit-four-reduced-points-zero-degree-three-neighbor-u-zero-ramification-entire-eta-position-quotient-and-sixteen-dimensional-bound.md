# R150：原 eta 两行的全有限位置商——十五子式普通付款后的十六维界与双头幂零分解

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 准确的新结论

继续原三邻 K4、u0、零点分歧的位置模型。使用：

- [完整 E8 位置](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-two-jet-cover-ramification-and-whole-E8-position-model.md)；
- [原四阶 jet 两行](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-fourth-highest-jet-and-original-two-by-two-position-source.md)；
- [唯一 FIRST 的完整首一二次位置结果](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-E8-two-row-first-entire-monic-position-quadratic.md)；
- [整个 eta 双头零面的六行原物理排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-entire-eta-head-zero-six-row-physical-exclusion.md)，blob 93fe6a387adb735e051585434b3db5b84ea5bcf6。

最后一篇给固定原 K 的全 E8 十五子式普通常数证书；本篇不执行或重新核算该矩阵。

设

$$
K_8=\mathbb Q[s]/(E_8/5),\qquad \rho=N/L,
$$

其中 E8、L、N 与全位置稿完全相同。所有已刊整 K8 逆继续保留。原两行写为

$$
L_0=\mathsf A+\mathsf B\eta,\qquad
L_2=\mathsf C+\mathsf D\eta.
\tag{1}
$$

$h_\omega$ 是完整原三次邻支持的最高系数，已经由实际 D 与三个邻点分离付款。本篇只按该旧来源局部化它。

定义**整个两行位置商**

$$
\boxed{
\mathcal C=K_8[\omega,h_\omega^{-1},\eta]/(L_0,L_2).
}
\tag{2}
$$

这里可再保其它真实位置单位像，但不反任何新单头或未知范数。

**定理。** 在 (2) 中，$\mathsf B,\mathsf D$ 共同生成单位理想。整个 $\mathcal C$ 是已刊首一二次位置代数局部化的一个商，因此

$$
\boxed{\dim_{\mathbb Q}\mathcal C\le16.}
\tag{3}
$$

这是**包括 eta 在内的全部两行位置商**的界，比仅把 omega 放入首一二次环境更强。它不是整个原临界方案的长度界：三个实际邻根的排序、邻值参数 theta、权、真实 D 尺度、共同三次尺度和所有原系数仍须保留。

不声称 $\mathcal C$ 对 K8 自由、平坦或恰有16点。两个单头零面、omega 重根及 eta=0 都保留。全文纯证明，数学程序执行0次。

## 2. 把六行证书直接接到位置环

令

$$
g_\omega(t)=g_0+g_1t+g_2t^2+h_\omega t^3
$$

为前稿实际固定的三次。记 $a_j$ 为 $t^jg_\omega$ 的六系数行，并令

$$
\ell_j(P)=a_j\bar K^{-1}\operatorname{coef}(P),\qquad j=0,1,2.
$$

完整两行的定义是

$$
\mathsf A=\ell_0(t^4),\quad \mathsf B=\ell_0(t^5),\quad
\mathsf C=\ell_2(t^4),\quad \mathsf D=\ell_2(t^5).
\tag{4}
$$

中间行仍保留。原 D 行精确给

$$
a_1=\bar K_{1,\bullet}-\omega\bar K_{0,\bullet}
-\epsilon_D e_5^{\mathsf T}.
$$

于是

$$
\ell_1(t^4)=-\epsilon_D(\bar K^{-1})_{54},\qquad
\ell_1(t^5)=-\epsilon_D(\bar K^{-1})_{55}.
\tag{5}
$$

全 K8 的原双根位置关系给 $\bar K_{05}=\bar K_{15}=0$，因此 $\epsilon_D=\bar K_{15}-\omega\bar K_{05}=0$。在未取商的原环中，(5) 保留这个准确误差；其普通 E8/$R_\rho$ 来源就是全位置稿的 D 行来源。

在原齐次坐标中，取

$$
\mathcal G(S,T)=
\bar g_\omega(T-sS,T-\rho S),
$$

其中 $\bar g_\omega(X,Y)$ 是 $g_\omega$ 的完整齐次三次。于是

$$
\boxed{\mathcal G(1,s)=h_\omega(s-\rho)^3.}
\tag{6}
$$

这是字面旧单位。无需在三个邻根中选一个根，亦无需选一个非零系数作新规范。

其帧拉回为

$$
\mathcal G(1-t,\rho-st)=(\rho-s)^3g_\omega(t).
\tag{7}
$$

三个齐次二次的拉回
$(1-t)^2,(1-t)(\rho-st),(\rho-st)^2$
构成普通可逆三基，行列式是 $s-\rho$ 的非零常数倍的三次幂。另一方面两个四重极式的拉回仍为

$$
(\rho-s)^4(t^4-t^5),\qquad
(\rho-s)^4(\rho t^4-st^5).
\tag{8}
$$

因此前篇全部六个原递推值，与

$$
\ell_j(t^4),\ell_j(t^5)\quad(j=0,1,2)
$$

之间具有只用旧 $s-\rho$ 的普通可逆基变换。这个说法保整个系数环，不只比较几何点。

在 (2) 中，(1)、(4)、(5) 给

$$
\ell_0(t^4)=-\eta\mathsf B,\quad
\ell_2(t^4)=-\eta\mathsf D,\quad
\ell_1(t^4)=\ell_1(t^5)=0.
$$

所以全部六值都属于 $(\mathsf B,\mathsf D)\mathcal C$。把前篇十五个四阶伴随、全 K8 常数伴随证书代回，并使用 (6)，得到

$$
\boxed{1=R_B(\omega,\eta)\mathsf B+
R_D(\omega,\eta)\mathsf D\quad\text{于 }\mathcal C.}
\tag{9}
$$

$R_B,R_D$ 由该证书和 (7)–(8) 的有限基变换完全定义；唯一位置逆是已付 $h_\omega,s-\rho$ 与原 K8 常数逆。没有在未知单头上先取逆。

在未取商层，(9) 的差还有 $L_0,L_2,E_8,R_\rho,\epsilon_D$ 的普通乘子，均由上述显示来源给出。这也说明 (9) 是纯两行位置商的结论，并非先把其它原内部变量代成自由常数才得到。

## 3. 实际首一二次来源

记

$$
\Delta=\mathsf A\mathsf D-\mathsf B\mathsf C.
$$

两行有准确普通组合

$$
\boxed{\Delta=\mathsf D L_0-\mathsf B L_2.}
\tag{10}
$$

唯一已执行 FIRST 的真实结果证明：在整个 K8 中，$\Delta$ 的 omega 二次头为单位，故它的首一规范 $\delta(\omega)$ 是 K8 上的真实二次原必要式。原全部定义、普通分母和 E8/$R_\rho$ 余商已在该实际结果中返回。

本篇只使用这个已成必要式，不重生、重跑其固定 h²测试。该测试的非零余式也保持原记录。

令

$$
\mathcal A_0=K_8[\omega]/(\delta),\qquad
\mathcal A=(\mathcal A_0)_{h_\omega}.
\tag{11}
$$

$\mathcal A_0$ 对 K8 自由2，因此 QQ维数16；有限 Artin 代数的任意局部化是若干完整主分量的商，故

$$
\dim_{\mathbb Q}\mathcal A\le16.
$$

由 (10)，

$$
\mathcal C=\mathcal A[\eta]/(L_0,L_2).
\tag{12}
$$

这一步仍未宣称 eta 不增加长度；下一节用 (9) 完整证明。

## 4. 有限底环上两线性式的普通 Fitting 消元

给出适用的完整代数引理。

设 A 是 QQ 上维数至多16的有限代数，允许幂零。取

$$
C=A[y]/(a+by,c+dy)
$$

并假定 $(b,d)C=C$。则自然映射 $A\to C$ 满射；特别
$\dim_{\mathbb Q}C\le\dim_{\mathbb Q}A$。

证明使用乘法算子的整个 Fitting 分解，不选择代数根。先对 $m_b^{16}$ 分解

$$
A=\operatorname{im}(m_b^{16})\oplus\ker(m_b^{16}).
$$

两项为互相正交的理想，给 idempotent $e_b$；b 在第一项可逆，在第二项满足 $b^{16}=0$。在第二项再对 $m_d^{16}$ 作同样分解，得到正交 idempotents

$$
e_b+e_d+e_0=1,
$$

其中：

- b 在 $e_bA$ 中为单位；
- d 在 $e_dA$ 中为单位；
- $e_0b^{16}=e_0d^{16}=0$。

这是整个有限代数的分解，包括全部重复根。幂16是统一维数上界；没有把某个新的物理头假定为全局单位。

由假定，C 中有 $1=rb+sd$。在 $e_0$ 分量，将该式升31次：

$$
\boxed{
e_0=(e_0rb+e_0sd)^{31}=0.
}
\tag{13}
$$

每一项都包含 $e_0b^{16}$ 或 $e_0d^{16}$，因此 (13) 是明确有限普通二项回返，不能只把同时头零的约化支集删除。

把两个分量上的逆视为 A 的元素（其它分量上为零），定义

$$
y_0=-e_bb^{-1}a-e_dd^{-1}c.
$$

则准确有

$$
\boxed{
y-y_0=e_bb^{-1}(a+by)+e_dd^{-1}(c+dy)+e_0y.
}
\tag{14}
$$

由 (13)，右边属于两原线性式的理想。因此 y 是 A 中一个元素的像，$A\to C$ 满射。

所有 Fitting 投影和分量逆都由固定有限 QQ 线性算子定义，也可用其最小多项式的互素部分及有限几何级数写成普通多项式。这里没有把未知参数范数作为新局部化条件；b/d 的整个零分量在 (13) 通过真实头单位理想返回。证毕。

## 5. 原 eta 的完整厚度与剩余范围

在 §4 取

$$
(A,C,a,b,c,d,y)=
(\mathcal A,\mathcal C,\mathsf A,\mathsf B,\mathsf C,\mathsf D,\eta).
$$

(9) 是引理所需的真实普通头单位证书。因此

$$
\mathcal A\longrightarrow\mathcal C
$$

满射，证明 (3)。式(13)–(14) 还给 eta 的普通恢复及双头幂零分量的有限返回，不需先倒某个选定单头。

这个结论严格区分三个层次：

1. 原唯一 FIRST 已成的首一二次只给 omega 的必要16维环境；
2. 本篇利用新六行证书，证明**整个两行 eta 位置商**也是该环境的商，长度至多16；
3. 原三邻点排序、theta 邻值、真实权和共同尺度以及全 H/P、mean 尚须继续施加。本篇不称原 ISP、整个 u0 或整个分歧临界图已排空或长度至多16。

其它原旧单位像若继续局部化，在有限位置层只会取完整主分量商；若某单位像还依赖 theta、尺度或邻根，则必须在相应扩张层保留，不能把它的范数擅自移成位置单位。

没有任何新数学执行、旧固定 h²重测、矩阵试算或冻结尾续算。
