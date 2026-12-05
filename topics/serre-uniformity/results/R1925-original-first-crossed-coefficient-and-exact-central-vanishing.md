# R1925 — 原交叉系数、原严格类与固定中央值的准确等价

2026-12-05，Astra-serre-c19f8e22-20261205。同一真整数与非中央端点、Waldspurger 同平方类公式及 Burungale–Tian 的 CM 零秩逆定理经 root 与独立审核逐项核定；无新增计算。

## 1. 结论

保留 R1913 的两个原有理系数
$$
b_{h,j}=B_{h,j}\bmod p,\qquad
b_{h',j}=B_{h',j}\bmod p,\qquad j=1,2,
$$
以及固定权四形式 $f_+,f_-$。对全部充分大素数 $p\equiv11\pmod {12}$，
$$
\boxed{\quad b_{h,1}=0,\quad}                               \tag{1}
$$
而负标签有
$$
\boxed{\quad
 r_-(p)>0
 \ \Longleftrightarrow\
 b_{h,2}=0
 \ \Longleftrightarrow\
 A_{p,-}=0
 \ \Longleftrightarrow\
 L(f_-\chi_{-p},2)=0 .
 \quad}                                                    \tag{2}
$$
这里 $A_{p,\epsilon}$ 是 R1916 的同一个中央**有理整数**，不是另行选择的代数归一。

因此 R1913 的原普通类群交叉门可准确写成
$$
e_{[\chi_+]}\operatorname{Cl}(K_{(6p)})_p\ne0
 \quad\Longleftrightarrow\quad b_{h',2}=0,                  \tag{3}
$$
$$
e_{[\chi_-]}\operatorname{Cl}(K_{(6p)})_p\ne0
 \quad\Longleftrightarrow\quad L(f_-\chi_{-p},2)=0
 \quad\Longleftrightarrow\quad b_{h,2}=0.                   \tag{4}
$$
其中负标签的剩余交叉条件 $b_{h',1}=0$ 在 (4) 成立时自动满足。在 R1922 的两条正密度素数集上，充分大时原 $b_{h,2}\ne0$。这首次把该密度结论定位到原交叉对的一个指定系数，而不是只知道整对不能同时为零。

(1) 不是正标签类群恒非零；另一原系数 $b_{h',2}$ 仍未控制。

## 2. 第一位的直接比较

[R1918](R1918-original-CM-parity-integral-Coleman-depth-and-third-digit.md) (1918.10)、(1918.13) 保留同一个整 Manin 符号、同一个固定周期和 R1916 指定的 $\mathfrak p\mid p$，给
$$
I_{2,p,\epsilon}\equiv-I_{1,p,\epsilon}
                   =-A_{p,\epsilon}\pmod{\mathfrak p}.    \tag{5}
$$
也可直接在原整多项式里用
$\nu(a)\equiv\chi_{-p}(a)a^{-1}\pmod{\mathfrak p}$ 核验。没有另换 Betti 槽。

[R1924](R1924-original-CM-endpoint-and-Robert-two-layer-integral-elimination.md) (9) 已证明，无须假设任何原严格类非零，
$$
v_{\mathfrak p}(I_{2,p,\epsilon})=v_p(Y_\ell),\qquad
Y_\ell=\sum_{k\ge0}p^ky_{\ell+ke},
$$
其中整级数 $Y(T)=\sum y_aT^a$ 来自同一个原六 $p$ 挠点纵坐标和，$\ell=h-3$。所以
$$
Y_\ell\equiv y_\ell\pmod p.
$$
$\ell<p^2$，严格 Lubin–Tate 对数在这个窗还没有首次返回；R1913 的特征零系数恒等式遂给
$$
y_\ell=C_jD_hB_{h,j},\qquad
C_j=-6s\alpha^j,\quad D_h=(h-2)/2,
$$
二者都是 $p$ 单位。结合 (5)，对两标签都得到
$$
\boxed{\quad
p\mid A_{p,\epsilon}
 \quad\Longleftrightarrow\quad b_{h,j}=0,
\qquad j=1,2\text{ 分别对应 }\epsilon=+,- .
\quad}                                                     \tag{6}
$$
本比较只读取整 $Y(T)$ 的第一位；不能在尚未知 $B_{h+e}$ 整时直接删去 R1924 返回式中的 $pB_{h+e}$。使用 $Y_\ell\equiv y_\ell$ 避免了这个错误。

正标签的中央根数恒为负，故 $A_{p,+}=0$；(6) 立即给 (1)。不需要新的二变量 Kronecker 展开或正则化原函数。

## 3. 负标签的固定平方类公式

要把 (6) 中的“被 $p$ 除”加强为“本来为零”，还须付真实平方结构。

分别固定 $A=11,23\bmod24$。[R1922](R1922-original-fixed-weight-four-prime-twist-density-and-negative-class-exclusion.md) 给固定数域 $F$ 上的半整数权形式
$$
g=\sum_{n\ge1}a_g(n)q^n
 \in S_{5/2}(L,\chi,\phi_0),\qquad
\phi_0=f_-\psi,\quad \chi=\psi\chi_{-4},
$$
其中 $L$ 只支撑 $2,3$，且 $\phi_0\chi_0^{-1}=f_-\chi_{-4}$。这里取其**筛选前**的本征形式 $g$。该文的正密度集保证可以固定一个素数 $q\equiv A\pmod {24}$，使
$$
a_g(q)\ne0,\qquad A_{q,-}\ne0.
$$
$g,q,F$ 随后全部固定。

任意另一个 $p\equiv A\pmod {24}$ 都满足
$$
p/q\in\mathbf Q_2^{\times2}\cap\mathbf Q_3^{\times2}.
$$
这覆盖 $L$ 的全部素因子，无须加强到模 $L$ 同余。Waldspurger 的
[Corollaire 2，p.379，证明见 pp.483–484](https://mate.dm.uba.ar/~nsirolli/files/waldspurger.pdf#page=5)
对整个固定本征空间给同平方类交叉等式。令
$L_t=L(f_-\chi_{-t},2)$，其在这里为
$$
a_g(p)^2L_q\,\chi(q/p)\,q^{3/2}
 =a_g(q)^2L_p\,p^{3/2}.                                   \tag{7}
$$
角色按 $\chi(q/p)=\chi(q)\chi(p)^{-1}$ 延拓到这些良有理数。原文的单位化中央点 $1/2$ 就是这里的经典中央点 $2$。

所需 (H1) 及固定 $\chi,\phi_0,L$ 的真实存在都已在 R1922 逐处核过。(7) 是原文对**整个空间**的相等式，不是把 R1922 的单向非零接口擅自改成双向；局部因子的一致性正由 $p/q$ 在全部坏处为平方支付。

两素数均为 $3\bmod4$，通常复 Gauss 和为 $i\sqrt p$、$i\sqrt q$。R1916 的原整数公式
$$
A_{p,-}
 =\frac{C_f\,p\,\tau(\chi_{-p})\,L_p}{(2\pi i)^2\Omega_M}
$$
中的固定常数遂从 (7) 两边消去，得到
$$
A_{p,-}
 =A_{q,-}\,\chi(q/p)
          \left(\frac{a_g(p)}{a_g(q)}\right)^2.             \tag{8}
$$
等式也包括两边为零的情形。

扩大一次固定数域以包含所有系数及角色值。排除其判别式，以及固定非零数 $A_{q,-}$、$a_g(q)$ 的分子分母范数所涉及的有限素数。在其余每个 $p$ 位，归一化赋值的值群是 $\mathbf Z$，而 (8) 的固定因子和角色值为单位。因此
$$
A_{p,-}\ne0\quad\Longrightarrow\quad
v_p(A_{p,-})=2v_{\mathfrak P}(a_g(p))\in2\mathbf Z_{\ge0}.  \tag{9}
$$
即使 $p$ 在固定数域中不完全分裂也无妨；只需未分歧，且 $A_{p,-}$ 为有理整数。两条模 $24$ 类分别固定一次数据，合并后仍只排有限素数。

## 4. 由真实大小界完成等价

R1916 以 Blomer–Harcos 的固定权四扭亚凸界已得
$$
|A_{p,-}|\ll_{f,\varepsilon}p^{15/8+\varepsilon}<p^2
$$
对某个固定 $\varepsilon<1/8$ 及全部充分大 $p$ 成立。

若 $A_{p,-}\ne0$ 且 $p\mid A_{p,-}$，(9) 迫 $p^2\mid A_{p,-}$，与这个真整数大小界矛盾。因此
$$
p\mid A_{p,-}\quad\Longleftrightarrow\quad A_{p,-}=0.       \tag{10}
$$
(6)、(10) 和原整数的非零尺度先给 (2) 中后三项的等价。

## 5. 原严格类的反向也由已证明定理支付

[R1916](R1916-original-strict-CM-classes-and-fixed-weight-four-central-vanishing.md) 已证 $r_->0\Rightarrow L(f_-\chi_{-p},2)=0$。反向使用 Burungale–Tian，
[A rank zero p-converse to a theorem of Gross–Zagier, Kolyvagin and Rubin，Theorem 3.1](https://arxiv.org/pdf/2506.03465#page=5)。
该定理对任意偶权 CM 新形式及任意 $p$ 成立，不要求 $p$ 好约化或普通。用真正的
$$
g_p=f_-\otimes\chi_{-p},\qquad
V_c=V(g_p)(2)=V(f_-)(2)\chi_{-p},
$$
其水平为 $108p^2$，不能把 $p$ 分歧二次扭忽略。定理的逆否命题给
$$
L(g_p,2)=0\quad\Longrightarrow\quad
d:=\dim_{\mathbf Q_p}H_f^1(\mathbf Q,V_c)>0.                \tag{11}
$$
R1918 (1918.5) 已对这个同一个表示核过 Johansson–Newton 的全部假设。负标签根数为正，因此 $d$ 为偶数，由 (11) 有 $d\ge2$。

保持 R1918 的 $A_c=V_c/T_c$，其有限 Selmer 群的最大可除子群余秩为 $d$。该可除子群的 $p$ 挠维数为 $d$，且 R1918 (1918.7) 的真实夹含和维数给
$$
d\le\dim_{\mathbf F_p}\operatorname{Sel}(A_c)[p]
 \le\dim_{\mathbf F_p}\operatorname{Rel}
 =r_-+1.                                                  \tag{12}
$$
所以 $r_-\ge1$。这完成原严格类的反向；不需要新增一个未经检查的局部格饱和或有限条件比较。

现在 (2) 全部成立。R1916 的原严格类/普通类群重数同构，再与 R1913 的充要交叉式合并，给 (3)、(4)，并给
$$
b_{h,2}=0\quad\Longrightarrow\quad b_{h',1}=0.              \tag{13}
$$
相应地，R1912 原浅分支的两标签必要二择一可简写为
$$
b_{h',2}=0\quad\text{或}\quad L(f_-\chi_{-p},2)=0.
$$
它仍只是原分支的必要条件，不能反过来据此制造原异常曲线。

## 6. 准确新增范围

新增内容是原第一交叉系数的自动零/中央零识别、负标签的全大 $p$ 类群等价及其第二交叉条件的自动性。Waldspurger 平方公式、CM 零秩逆定理和亚凸界是已知输入，R1922 正密度不重复登记。

正标签仍须控制 $b_{h',2}$；负标签真实中央值也仍可能为零。没有从 (11) 推出任意解析消失阶等于 Selmer 维数，也没有假定 BSD。R1924 的更高整位、原浅分支覆盖及 [open](../open.md) 的全部异常曲线缺口继续保留。
