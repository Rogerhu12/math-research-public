# R150：rank H=5 单五重原系数的三角恢复与完整均值双曲线

日期：2026-11-30 UTC。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；零数学程序、零试算。** 本篇从已经付款的原均值与对角曲率单位继续，不重新证明已完成的特殊支撑排除。原最高梯度和完整 mean 依次恢复真实核的 \(t,v,w,j\)，再给两个实际无量纲参数之间的二次关系。该二次式有普通恒等式，支付两个新的线性单位；整个必要曲线因而可以在一个单位参数中双向表示。

全过程不除 \(q\)，所以 \(q=0\) 仍完整保留。该必要曲线并不等于全部临界条件；原固定 \(K\)、真实截面与所有剩余原梯度继续施加。

## 1. 严格沿同一个物理五重图

引用：

- [单五重原点均值与对角曲率单位](R150-appendix-essential-four-local-five-unit-rank-five-actual-mean-and-diagonal-curvature-units.md)，尤其式(2)、(5)–(12)、(25)–(28)；
- [外均值长度五代数与 rank 缺陷](R150-appendix-essential-four-outer-mean-length-five-algebra-and-rank-defects.md)。

范围是原 mean catalecticant 为三、ess(T3) 维四、mean 在其外、rank H=5、准确单个长度五单位支撑。它不包括其余六个长度五分拆，也不拆跨分拆的增厚。

在此前的同一局部参数和同一原单位 \(L\) 中，
\[
\mathcal A=\mathscr R[\epsilon]/(\epsilon^5),\quad
\tau1=1,\quad\tau\epsilon=\tau\epsilon^2=\tau\epsilon^3=0,\quad
\tau\epsilon^4=\kappa.
\tag{1}
\]
\(\kappa\) 已为单位。真实对称核始终是
\[
G(x,z)=X(x)^{\mathsf T}KX(z),\quad X=u/L,\quad G(z,z)=0.
\]
前五列为
\[
\begin{aligned}
T_0&=p\epsilon^2+q\epsilon^3+h\epsilon^4,\\
T_1&=-2p\epsilon-q\epsilon^2+r\epsilon^3+s\epsilon^4,\\
T_2&=p-q\epsilon-2(h+r)\epsilon^2+j\epsilon^3+t\epsilon^4,\\
T_3&=q+r\epsilon+j\epsilon^2+k\epsilon^3+w\epsilon^4,\\
T_4&=h+s\epsilon+t\epsilon^2+w\epsilon^3+v\epsilon^4.
\end{aligned}
\tag{2}
\]
这些字母都是同一个实际核的 Taylor 系数，未用自由 Gram 替代。

此前已由普通原证书付
\[
\boxed{\kappa,p,h\ \text{为单位}.}
\tag{3}
\]
原 \(q\) 尚未付单位，本篇也不支付它。

原中心立方与完整 mean 为
\[
P(Z)=\frac12\tau Z^3-\frac32(\tau Z)(\tau Z^2)+(\tau Z)^3,
\]
\[
d=T_0+\kappa T_4,\quad F=\kappa h+\frac{\kappa^2v}{2},
\]
\[
\mathcal E=e-2\mathsf Dd-2d^2+4Fd,\quad
e=\tau_zG^2,\quad(\mathsf Df)(x)=\tau_z(G(x,z)f(z)).
\tag{4}
\]
记 \(P_i=[z^i]P(G(\epsilon,z))\)，\(E_i=[\epsilon^i]\mathcal E\)。
此前的原完整向量恢复保证每个 \(E_i\) 及这里使用的每个 \(P_i\) 都属于同一原理想。第二个参数是实际物理曲线的形式参数；未把原完整最高多项式任意延长。

## 2. 不含常数分量的完整立方身份

对任意 \(Z=a_0+a_1\epsilon+\cdots+a_4\epsilon^4\)，由(1)直接有限乘法得
\[
\boxed{
P(Z)=\frac{\kappa}{2}
\bigl(3a_1^2a_2-6\kappa a_1a_3a_4
-3\kappa a_2^2a_4+2\kappa^2a_4^3\bigr).
}
\tag{5}
\]
为说明没有丢项，
\[
\tau Z^2=a_0^2+\kappa(2a_0a_4+2a_1a_3+a_2^2),
\]
\[
\tau Z^3=a_0^3+\kappa(3a_0^2a_4+6a_0a_1a_3
+3a_0a_2^2+3a_1^2a_2).
\]
将两式代(4)，含 \(a_0\) 的项逐项相消即为(5)。这是固定小恒等式，不是一次新的有限计算。

由核对称性，取 \(a_i(z)=T_i(z)\) 于所需阶数，即可得到实际 \(P_0,\ldots,P_3\)。本篇只取这些实际系数，不添加任何外部点的 mean。

## 3. 完整 E0、E1、E2 的原展开

首先
\[
\mathsf Dd=
\kappa(2h+\kappa v)T_0+\kappa(q+\kappa w)T_1
+\kappa(p+\kappa t)T_2+\kappa^2sT_3+\kappa^2hT_4.
\]
因而完整 mean 元素可以写成
\[
\begin{aligned}
\mathcal E={}&-T_0^2-2\kappa T_0T_4-2\kappa^2T_4^2
+2\kappa T_1T_3+\kappa T_2^2\\
&-2\kappa(q+\kappa w)T_1-2\kappa(p+\kappa t)T_2
-2\kappa^2sT_3+2\kappa^2(h+\kappa v)T_4.
\end{aligned}
\tag{6}
\]
这一步使用全部行平方及完整 \(\mathsf D\)，不是只留 trace。

取前三个系数，未先施任何新恢复就有
\[
\boxed{E_0=-\kappa p^2-2\kappa^2(pt+qs)+2\kappa^3hv,}
\tag{7}
\]
\[
\boxed{
E_1=2\kappa^2\{2pw+qt+s(\kappa v-h-r)\},
}
\tag{8}
\]
\[
\boxed{
E_2=\kappa\{q^2-2p(h+2r)\}
+2\kappa^2\{t(h+2r+\kappa v)+qw-sj-s^2\}.
}
\tag{9}
\]
特别(7)的最后一项有 \(\kappa^3\)，不能少一重 \(\kappa\)。各式来自(6)的实际普通乘法。

## 4. 真 P2、P3 的完整头与顺序

旧结论给
\[
P_0=\kappa^2h(\kappa h^2-\tfrac32p^2),
\]
\[
P_1-\frac{3s}{h}P_0
=3\kappa^2p(ps+3hq).
\tag{10}
\]
因此只用已有单位依次恢复
\[
\kappa=\kappa_*:=\frac{3p^2}{2h^2},\qquad
s=s_*:=-\frac{3hq}{p}.
\tag{11}
\]
其精确误差分别为
\[
\kappa-\kappa_*=\frac{P_0}{\kappa^2h^3},\qquad
s-s_*=\frac{P_1-3sP_0/h}{3\kappa^2p^2}.
\tag{12}
\]
这里没有新的 \(q\) inverse。

为完整保存后续来源，由(5)得到未取(11)商的两个系数：
\[
\begin{aligned}
\frac{2P_2}{\kappa}={}&
12p^3+12\kappa hp(h+2r)+3\kappa hq^2+18\kappa spq\\
&+(6\kappa^2h^2-3\kappa p^2)t+6\kappa^2hs^2,
\end{aligned}
\tag{13}
\]
\[
\begin{aligned}
\frac{2P_3}{\kappa}={}&
6\kappa hpj+12\kappa sp(h+2r)-12\kappa hq(h+r)
+3\kappa sq^2+18\kappa tpq\\
&+(6\kappa^2h^2-3\kappa p^2)w
+12\kappa^2hst+2\kappa^2s^3.
\end{aligned}
\tag{14}
\]
例如(13)的 \(h=0\) 特化正给此前
\(6\kappa p^3+9\kappa^2pqs-\tfrac32\kappa^2p^2t\)。
这里只引用这个已成身份帮助核对尺度，未重算旧失败目标。

## 5. 四个余系数的普通线性恢复

以下每一行先保前面行的来源，再使用其真实单位头。

由(13)及(11)，
\[
P_2\equiv3\kappa^2p^2(t-t_*)\pmod{(P_0,P_1)},
\]
其中
\[
\boxed{
t_*=-\frac{10h^2}{3p}-\frac{4hr}{p}-\frac{5hq^2}{p^2}.
}
\tag{15}
\]

再由(7)，
\[
E_0\equiv2\kappa^3h(v-v_*)
\pmod{(P_0,P_1,P_2)},
\]
其中
\[
\boxed{
v_*=-\frac{3h+4r+8q^2/p}{\kappa}.
}
\tag{16}
\]
等价的真实恢复是 \(\kappa v=-3h-4r-8q^2/p\)。

用(8)继续得
\[
E_1\equiv4\kappa^2p(w-w_*)
\pmod{(P_0,P_1,P_2,E_0)},
\]
其中
\[
\boxed{
w_*=-\frac{13h^2q}{3p^2}-\frac{11hrq}{2p^2}
-\frac{19hq^3}{2p^3}.
}
\tag{17}
\]

最后以完整(14)恢复
\[
P_3\equiv3\kappa^2hp(j-j_*)
\pmod{(P_0,P_1,P_2,E_0,E_1)},
\]
其中
\[
\boxed{
j_*=-\frac{23hq}{3p}-\frac{9rq}{2p}
-\frac{11q^3}{2p^2}.
}
\tag{18}
\]

所有四个头都由(3)支付。\(q,r,t,v,w,j\) 可以为零；没有因它们出现在消元中就剔除对应纤维。

为核对两个含 \(q\) 的恢复，(8)先给
\[
w=-\frac{qt+s(\kappa v-h-r)}{2p}.
\]
代(11)、(15)、(16)即为(17)。而(14)在先前来源商中给
\[
j=-\frac{12hq}{p}-\frac{10rq}{p}
-\frac{15q^3}{p^2}-\frac{pw}{h},
\]
代(17)即为(18)。这些都是完整系数身份，非只由零点求得的参数值。

## 6. 未被除掉的 q=0 与完整均值二次关系

定义真正的两个无量纲原量
\[
\rho=\frac rh,\qquad \chi=\frac{q^2}{ph}.
\tag{19}
\]
此处 \(\chi\) 是本篇局部量，与其它分支论文同名字母无关。没有假定 \(\chi\) 或 \(q\) 为单位。

为清楚显示(9)的代入，记
\[
T=\frac{10}{3}+4\rho+5\chi,\quad
W=\frac{13}{3}+\frac{11}{2}\rho+\frac{19}{2}\chi,\quad
J=\frac{23}{3}+\frac92\rho+\frac{11}{2}\chi.
\]
于是
\[
t=-\frac{h^2}{p}T,\quad
w=-\frac{h^2q}{p^2}W,\quad
j=-\frac{hq}{p}J,\quad s=-\frac{3hq}{p},
\]
\[
\kappa v=-h(3+4\rho+8\chi).
\]
由(9)、\(\kappa h^2=3p^2/2\)，得到
\[
\begin{aligned}
\frac{E_2}{\kappa ph}
&\equiv \chi-2-4\rho
+3\{T(2+2\rho+8\chi)-\chi W-3\chi J-9\chi\}\\
&=24\rho^2+69\rho\chi+42\chi^2+40\rho+2\chi+18.
\end{aligned}
\tag{20}
\]
因此新增的完整原必要式是
\[
\boxed{
\mathscr F(\rho,\chi)=
24\rho^2+69\rho\chi+42\chi^2+40\rho+2\chi+18=0.
}
\tag{21}
\]
式(20)的来源模数恰为之前六条原来源
\((P_0,P_1,P_2,E_0,E_1,P_3)\)；余头 \(\kappa ph\) 也是原单位。

例如在 \(q=0\) 上，(21)仍为
\(24\rho^2+40\rho+18=0\)；本篇未把这一整个分支删除，也未选其中一个复根。

## 7. 两个原线性单位与整个曲线的双向单参数式

定义
\[
A=72\rho+63\chi-88,\qquad
B=9\rho+18\chi+26.
\tag{22}
\]
普通整数恒等式为
\[
\boxed{AB=27\mathscr F-2774.}
\tag{23}
\]
逐项可核：二次项为
\(648\rho^2+1863\rho\chi+1134\chi^2\)，
一次项为 \(1080\rho+54\chi\)，常数为 \(-2288\)；
这些正是 \(27\mathscr F-2774\)。

所以在整个真实原商中，
\[
\boxed{A,B\text{ 都为单位},\qquad A^{-1}=-B/2774.}
\tag{24}
\]
若尚未施原方程，实际普通返回是
\[
1=\frac{27\mathscr F-AB}{2774}.
\tag{25}
\]
这里 \(\mathscr F\) 的完整来源已在(20)给出；不存在只判无公共零点的空缺。

两个线性方程(22)可普通反解：
\[
\boxed{
\rho=\frac{2A-7B+358}{81},\qquad
\chi=\frac{8B-A-296}{81}.
}
\tag{26}
\]
用(23)在原商内取 \(B=-2774/A\)，得到
\[
\boxed{
\rho=\frac{2A^2+358A+19418}{81A},\qquad
\chi=-\frac{A^2+296A+22192}{81A}.
}
\tag{27}
\]
整个二次必要曲线因而在任意底环上与
\(\mathscr R_0[A,A^{-1}]\) 的该双向表示相容；这里仅描述(21)本身，尚未加入实际核的其余来源。

反向精确性不需要取根：由任一单位 \(A\) 及 \(B=-2774/A\)，按(26)恢复 \(\rho,\chi\)，直接乘回(22)与(23)，得(21)。若先从原 \(\rho,\chi\) 出发，(22)后再用(26)也逐项返回。它保所有非约化底环与原厚度。

实际 \(q\) 还必须保定义 \(\chi=q^2/(ph)\)。因此真实余条件包含
\[
\boxed{
81Aq^2+ph(A^2+296A+22192)=0.
}
\tag{28}
\]
不反演这里的二次式或其判别式，不任选一个 \(q\) 根。特别 \(q=0\) 正保在
\(A^2+296A+22192=0\) 的完整纤维里。

## 8. 每一步的普通来源及反向核对

为明确上述模式均是 ordinary，按顺序取
\[
P_0,\ P_1,\ P_2,\ E_0,\ E_1,\ P_3,\ E_2.
\]
(12)、(15)–(18)、(20) 给出的头依次是
\[
\kappa^2h^3,\quad 3\kappa^2p^2,\quad
3\kappa^2p^2,\quad2\kappa^3h,\quad4\kappa^2p,\quad
3\kappa^2hp,\quad\kappa ph.
\tag{29}
\]
全是此前已付单位。

完整普通误差可由以下固定有限规则读出，不引入任何限过程。对任一在(7)–(14)显示的多项式 \(F\)，每替换一个变量 \(z\mapsto z_*\)，取
\[
F(\ldots,z,\ldots)-F(\ldots,z_*,\ldots)
=(z-z_*)\sum_{\ell\ge1}c_\ell
\sum_{i=0}^{\ell-1}z^{\ell-1-i}z_*^i.
\tag{30}
\]
对(29)顺序使用(30)，再代前一行的实际来源，得到每个被省略模项的明确有限多项式乘子。所有有理式先以已付 \(\kappa,p,h\) 清分母；这些分母不会产生新头。

因此在该已付局部化中，七条原来源的理想准确等价于
\[
(\kappa-\kappa_*,\ s-s_*,\ t-t_*,\ v-v_*,\
w-w_*,\ j-j_*,\ \mathscr F).
\tag{31}
\]
正向由顺序的单位头和(30)给出；反向将恢复值代(7)–(14)，各已去系数为零，余(9)正为 \(\kappa ph\mathscr F\)。所以(31)既非根理想关系，也非只保某些必要零点的集合参数化。

式(23)–(28)则是对最后一项的全普通线性/双曲线变换。本篇不重新生成旧字段、结果式或任何已成结论。

## 9. 后继仍须保的全部真实条件

\(k=g_{33}\) 尚未由本篇恢复。完整 mean 的 \(E_3,E_4\)，物理最高式中 \(P_i\ (i\ge4)\)，原第二梯度、真实 \(L,\tau,K\)、原位置与尺度、rank 和 essential 条件都继续保留。它们应在上述**同一实际核**中回填，不能当作独立自由系数。

式(27)只对由这七条原来源形成的必要双曲线给单位参数。它不证明单五重支撑有临界点，也不证明该分支已经为空，不给整个临界代数的维数或长度结论。其它六种 rank H=5 分拆、rank H=4 余图及普通复 Hilbert ISP 仍开放。

所有运算都是本篇显示的小型有限恒等式、实际系数比较与差幂回填。没有执行数学程序或改动任何已登记 FIRST。
