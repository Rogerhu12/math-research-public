# R1729：原 p 同源域、首退出的 Frobenius 读数与两条相反的理想类

日期：2026-12-01。会话：Astra-serre-24b8836b-20261126。

**状态：已证明的原全曲线必要条件和实际类群读数；未证明 Serre 一致性。** 本文承接 [R1724](R1724-original-first-integral-Cartan-exit-and-projective-class-group.md)，把其中的实际二维类读回同一条曲线的 $a_q(E)$，并把一个反射固定域识别为原 $p$ 次同源靶的最小定义域。最后的密度没有被用作统一小素数界。

## 1. 对象与适用范围

设 $E/\mathbb Q$ 非 CM，$p>37$，且原剩余像是完整的非分裂 Cartan 正规化子。记

$$
M=\mathbb Q(\mathbb P E[p]),\qquad
\Delta=\operatorname{Gal}(M/\mathbb Q)
 =\langle r,s:r^{p+1}=s^2=1,\ srs=r^{-1}\rangle.
\tag{1729.1}
$$

这里 $M$ 是射影除点域，$K=M^{\langle r\rangle}$ 是原虚二次商域。令 $n\ge1$ 是 R1724 的最大整 Cartan 深度，即原 $T_pE$ 在整换基后模 $p^n$ 落入固定非分裂 Cartan 正规化子，而模 $p^{n+1}$ 已不能如此。

沿 R1724 的同一最优整换基，保留实际矩阵的主轴而定义 $d(g)$，于是

$$
\rho(g)=(1+p^n c(g))d(g)\pmod {p^{n+1}},\qquad
c(g)\in W,\qquad
W=\{x\mapsto b x^p:b\in\mathbb F_{p^2}\}.
\tag{1729.2}
$$

$d$ 是模 $p^{n+1}$ 的真实单项式表示；$c$ 是非零上同调类，并且 $c|_{G_M}$ 满射到 $W$。$\Delta$ 在 $W$ 上的作用为原共轭作用，不改其基或局部 Artin 方向。

本篇 §2 及 §§4–6 的 cocycle、整数迹、最小深度与密度结论只用上述原全局剩余像与非 CM 条件，不要求在 $p$ 处至多二次扭后好。§§4、6 将其称为 R1724 的普通或不含 $p$ 的射线类群读数时，另要求 R1724 的 $p$ 处局部零假设；涉及普通类群的 §§3、7，还要求实际射线支撑 $S_n$ 为空。特别是 $j(E)\in\mathbb Z$ 时，后一要求自动成立，而 $p$ 局部条件仍须单独满足。

## 2. 反射固定域就是原同源靶的 j 域

固定真实循环子群 $C\subset E[p]$，记 $E_C=E/C$。不同 $C$ 的 $j(E_C)$ 两两不同。

确实，若 $u:E_{C_1}\simeq E_{C_2}$，令 $\phi_i:E\to E_{C_i}$ 为原商同源，则

$$
\phi_2^\vee u\phi_1\in\operatorname{End}_{\overline{\mathbb Q}}E=\mathbb Z
$$

的次数是 $p^2$，故等于 $\pm[p]$。于是
$\phi_2^\vee(u\phi_1\mp\phi_2)=0$；从连通椭圆曲线到有限核的群同态为零，故 $u\phi_1=\pm\phi_2$，从而 $C_1=C_2$。

因此 $j(E_C)$ 的 Galois 稳定子正是 $C$ 的稳定子。$\Delta$ 在 $\mathbb P^1(\mathbb F_p)$ 上传递，每个稳定子的阶为二。它是具有两条 $\mathbb F_p$ 定线的反射，属于实际复共轭所在的反射类。记相应反射为 $s_0$，则

$$
F_0=M^{\langle s_0\rangle}
    =\mathbb Q(j(E_C)),\qquad [F_0:\mathbb Q]=p+1.
\tag{1729.3}
$$

该结论没有把 $E_C$ 本身的一个任意模型当作最小定义域；它只识别其字面的 $j$ 域。所有 $C$ 得到的是彼此共轭的同一个抽象数域。

由 R1724 的反射计数，$F_0$ 的签名为

$$
(r_1,r_2)=\left(2,\frac{p-1}{2}\right).
\tag{1729.4}
$$

另一反射类的固定域 $F_1$ 是全虚的，签名为 $(0,(p+1)/2)$。不能把 $F_1$ 也认作上述循环 $p$ 同源靶的 $j$ 域。

## 3. 原同源域在 p 的行为与普通类群

本节用 R1724 的 $p$ 局部假设。在 $M$ 中 $p$ 只有一个上位，其分解群为整个 $\Delta$，惯性为 $\langle r\rangle$，所以 $e(M/\mathbb Q;p)=p+1$、$f(M/\mathbb Q;p)=2$。对任一反射固定域 $F_i$，惯性与 $\langle s_i\rangle$ 相交平凡，故

$$
p\text{ 在 }F_i\text{ 中只有一个上位},\qquad
e(F_i/\mathbb Q;p)=p+1,\qquad f(F_i/\mathbb Q;p)=1.
\tag{1729.5}
$$

特别是它是全驯分歧；$M/F_i$ 的该局部二次扩张未分歧。

再假设 $S_n=\varnothing$。令

$$
\Phi:\operatorname{Cl}(M)/p\twoheadrightarrow W
\tag{1729.6}
$$

为 R1724 构造的实际上同调类所给的类群商，统一采用算术 Frobenius 的 Artin 约定。扩理想映射 $j_i$ 与范数满足 $N_i j_i=2$、$j_iN_i=1+s_i$。因此

$$
\Phi_i:=\Phi\circ j_i:
 \operatorname{Cl}(F_i)/p\twoheadrightarrow W^{s_i}
\tag{1729.7}
$$

是满射到一维空间。这里可以先在有限 $p$ 主类群上取不变量，再模 $p$；二的可逆性保证取不变量与约化交换。于是

$$
p\mid h(F_0),\quad p\mid h(F_1),\quad p^2\mid h(M).
\tag{1729.8}
$$

(1729.3) 使第一条成为对同一条 $E$ 的每一个原循环 $p$ 同源靶的 $j$ 域的必要条件。

## 4. 原 Frobenius 的准确首位

取 $q\nmid pN_E$，且 $q$ 在 $K$ 中惰性。令 $g$ 为与一个实际上位相容的算术 $\operatorname{Fr}_q$，$s=\mathbb P\bar\rho(g)\in\Delta$，并写

$$
D=\bar\rho(g)\in W,\qquad D^2=-\bar q\,1,\qquad
W^s=\mathbb F_p D.
\tag{1729.9}
$$

因为主轴 $d(g)$ 是反对角的，$\operatorname{Tr}d(g)=0$，故 $p^n\mid a_q(E)$。两个弃项均含 $p^n$，行列式误差含 $p^{2n}$，所以

$$
d(g)^2=-q\,1\pmod {p^{n+1}}.
\tag{1729.10}
$$

一方面，由实际 cocycle 关系，

$$
\rho(g)^2=(-q)\bigl(1+p^n(1+s)c(g)\bigr)
              \pmod {p^{n+1}}.
$$

另一方面，原 Cayley–Hamilton 恒等式是
$\rho(g)^2-a_q(E)\rho(g)+q\,1=0$。两式比较给

$$
\boxed{\quad
c(g^2)=(1+s)c(g)
  =-\overline{\frac{a_q(E)}{q p^n}}\,D.
\quad}
\tag{1729.11}
$$

右边先在 $\mathbb Z_p$ 中除 $p^n$，再约化。式子中的外部 $D$ 是同一个实际 Frobenius 矩阵，不另作系数 Frobenius，也不选择其任意本征向量。

$q$ 在 $M$ 的每个上位 $\mathfrak Q$ 的剩余次数为二，故 $g^2$ 正是该上位的算术 Frobenius。若另满足 R1724 的 $p$ 处局部零假设（特别是至多二次扭后好超奇异），则在 $S_n$ 不为空时，(1729.11) 给其原射线类群商在 $[\mathfrak Q]$ 上的值；在该局部假设下且 $S_n$ 为空时，则

$$
\Phi([\mathfrak Q])
 =-\overline{\frac{a_q(E)}{q p^n}}\,D.
\tag{1729.12}
$$

所以该实际理想类像非零，当且仅当 $v_p(a_q(E))=n$；约定 $v_p(0)=+\infty$。

## 5. 最大整深度是实际惰性迹的最小深度

由 (1729.2)，映射

$$
G_{\mathbb Q}\longrightarrow W\rtimes\Delta,\qquad
g\longmapsto(c(g),\mathbb P\bar\rho(g))
\tag{1729.13}
$$

是群同态。其在 $G_M$ 上的像为全部 $W$，且投影到 $\Delta$ 满射，故像恰是全部 $W\rtimes\Delta$。这是原 $c$ 切出的同一个有限扩张，不另造一个具有相同抽象群的扩张。

对固定反射 $s$，全部 $p^2$ 个 $(w,s)$ 的平方是

$$
(w,s)^2=((1+s)w,1).
\tag{1729.14}
$$

$1+s$ 的核、像均为一维，故恰有 $p$ 个平方为零，恰有 $p^2-p$ 个平方非零。这一性质在整个半直积中共轭不变。对原有限扩张用 Chebotarev，即得

$$
\boxed{\quad
n=\min_{\substack{q\nmid pN_E\\q\ {\rm inert\ in}\ K}}
            v_p(a_q(E)).
\quad}
\tag{1729.15}
$$

而且达到最小值的素数集合有自然密度

$$
\delta\{q\nmid pN_E:q\ {\rm inert\ in}\ K,\ v_p(a_q(E))=n\}
 =\frac{p-1}{2p}.
\tag{1729.16}
$$

每一类反射有 $(p+1)/2$ 个元素。对各个符号 $\epsilon=\pm1$，

$$
\delta\left\{q\nmid pN_E:
 q\ {\rm inert\ in}\ K,\
 \left(\frac{-q}{p}\right)=\epsilon,\
 v_p(a_q(E))=n\right\}
 =\frac{p-1}{4p}.
\tag{1729.17}
$$

这里反射有 $\mathbb F_p$ 定线，当且仅当其特征多项式 $X^2+q$ 在 $\mathbb F_p$ 分裂，所以符号 $+1$ 正是复共轭的反射类。

## 6. Hasse 窗内的消失是同一类的真实消失

若上述好惰性素数满足 $q<p^{2n}/4$，则 Hasse 界和 $p^n\mid a_q(E)$ 强迫 $a_q(E)=0$。因此

$$
q<p^{2n}/4\quad\Longrightarrow\quad
c(\operatorname{Fr}_{\mathfrak Q})=0.
\tag{1729.18}
$$

在 R1724 的 $p$ 处局部零假设下，这是真实普通或不含 $p$ 的射线类群行在这些原素理想上的消失。没有该附加局部假设时，(1729.18) 仍是同一原 cocycle 的严格零读数，而不删除其可能的 $p$ 分歧。它不说明这些素理想已经生成所需的 $W$ 商。密度 (1729.16)–(1729.17) 也不提供首个非零素数的统一大小界；本文没有把 Chebotarev 密度改写成这一未付的结论。

## 7. 两个范数 q 的实际理想读数互为相反数

本节重新假设 §3 的普通类群条件。固定 $F_0=M^{\langle s_0\rangle}$，并取满足

$$
q\nmid pN_E,\qquad q\text{ 在 }K\text{ 惰性},\qquad
\left(\frac{-q}{p}\right)=1
\tag{1729.19}
$$

的素数。反射在 $\Delta/\langle s_0\rangle$ 上恰有两个定点，因此 $F_0$ 中恰有两个范数为 $q$ 的素理想，记为 $\mathfrak q_+$、$\mathfrak q_-$；其余上位的剩余次数均为二。

选 $\mathfrak Q_+\mid\mathfrak q_+$ 使其分解群为 $\langle s_0\rangle$。$M/F_0$ 在这里未分歧且剩余次数为二，故扩理想是

$$
\mathfrak q_+\mathcal O_M=\mathfrak Q_+,
\tag{1729.20}
$$

而不是 $\mathfrak Q_+^2$；范数才是
$N_{M/F_0}(\mathfrak Q_+)=\mathfrak q_+^2$。
沿 §4 的同一个 $g$，得到

$$
\Phi_0([\mathfrak q_+])
 =-\overline{\frac{a_q(E)}{q p^n}}\,\bar\rho(g)
 \quad\text{于 }W^{s_0}.
\tag{1729.21}
$$

中心旋转 $z=r^{(p+1)/2}$ 交换两个定点，因而交换这两个原素理想。它在 $W$ 上为 $-1$，所以

$$
\boxed{\quad
\Phi_0([\mathfrak q_-])
 =-\Phi_0([\mathfrak q_+]).
\quad}
\tag{1729.22}
$$

若 $v_p(a_q(E))=n$，两者均非零。于是两条原范数 $q$ 素理想的类的阶均被 $p$ 整除，且它们在同一个实际一维商中互逆。满足这一条件的有理素数有密度 $(p-1)/(4p)$。

这里没有为每个 $q$ 任选一个类群泛函；所有 $q$ 共用 (1729.6) 的原 $c$ 和 (1729.7) 的原扩理想映射。只有将固定的一维值空间写成 $\mathbb F_p$ 时可能需要一次整体选基，非零性与相反号不依赖这次选择。

## 8. 来源与边界

- R1724 §§1–7：实际最大整深度、主轴表示和 cocycle、$p$ 处局部零、完整射线支撑、普通类群商及反射范数下降。
- 原 [R5](R5-quadratic-self-twist-and-inertness.md)：虚二次商域与惰性 Frobenius 迹；本篇把其模 $p$ 行推进到同一真实首退出层。
- J. S. Milne，*Class Field Theory*，[作者课程全文](https://www.jmilne.org/math/CourseNotes/CFT.pdf)：Chapter V 的算术 Artin 映射、范数/扩理想相容，VIII Theorem 7.4 的 Chebotarev，以及 VI Remark 4.2(a) 的自然密度说明。本文所需有限群计数与全部倍数已在 §§4–7 直接证明。
- Hasse 界仅用于 (1729.18)。没有以密度或非零类群推出足够小的读出素数。

对所有非 CM 曲线的全局门仍在：必须继续消费这个**原实际** $W$ 类群/射线类群商，或证明相应原单位关系与 Frobenius 行无法同时成立。本文没有假定移动的二次域或同源域类数与 $p$ 互素。


## 9. 全文复核

冻结稿 e448c76213be014e9ac4ba6e9201626b21ebea11 已由 O2 全文独审、root 全文终核。root 核对不同同源核的 $j$ 分离、两反射类与定线、真主轴行列式的 $p^{2n}$ 误差、Cayley–Hamilton 的负号及 $q$ 因子、原 $W\rtimes\Delta$ 的满像计数，以及扩理想指数一和范数指数二的区别；另亲读 Milne 的上述定理。正式稿将 $p$ 局部零条件在 (1729.12)、(1729.18) 使用处再次写出。全文纸证，没有运行数学探针。
