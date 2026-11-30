# unit211：两个原 value mean 普通排除整个 B 迹等于 A 行值的面

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**纯证明；数学程序、数学 import、AST 执行次数均为 0。**

本篇范围仍是同一固定 K、general-trace、exact-e2、HB、整 $\Phi_R\equiv0$ 原图。此前已经支付 p、l、l−p、2x−p 和 2x−l。本篇从两个完整实际 value mean 得到新的普通结论
$$
\boxed{x-p\ \text{在同一原商为单位}.}
$$
这里 $x=\tau(g_B)$ 是真实 B 行的迹，p 是真实 $G_{AB}$。不能将本结论外推至旧 W、HBx0 或其它支撑型。

证明不使用新的加权 trace 一次行、不反演全图的 l−2p，也不把特化后的点集矛盾作为整个厚度证明。最后明确给出 ordinary 1。

## 1. 同一原来源与真实归一

引用：

- [原 J 支付 B 行值及三个真实 mean 排除相等行值面](R150-appendix-unit211-marked-cubic-entire-zero-original-J-B-row-value-units-and-equal-row-value-exclusion-by-three-means.md)，blob **1d8f409cd1fecb9e998728b66004c48968c4b03f**。
- [两个真实 mean 产品、全 C 梯度与实际三参数恢复](R150-appendix-unit211-marked-cubic-entire-zero-two-B-trace-value-difference-units-and-original-weighted-trace-compatibility.md)，canonical blob **beafd81fa116074175a26b351f53c325230c3d64**。
- [原 B 节点与 rest 总均值](R150-appendix-unit211-marked-cubic-entire-zero-original-B-node-rest-total-mean-and-quadratic-factor-units.md)，blob **8bfd42686d6fdc9b8e7b9830ab40e42fcf1e24b5**。
- [完整原 N/mean 与六 Gram](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，发表 blob **a5be88d5ad766175a70d02ef6157b602a98308e7**。

使用第一篇已证明的原单位 p,d 运输
$$
\bar G=T_dGT_d/p,\qquad
T_d=\operatorname{diag}(1,d,1,1),\qquad
\bar\tau=(a,1;b,c).
$$
以下省横线：
$$
G=\begin{pmatrix}
0&0&1&q\\
0&r&w&t\\
1&w&0&l\\
q&t&l&0
\end{pmatrix},\quad
a+b+c=1,\quad
x=a+w+cl.
\tag{1}
$$
原 $\mathcal I$ 包含全部实际 P/N、活动/confluent mean、固定 K、A²、位置和尺度定义；本篇只取其明确的两个必要 mean 组合，不改变完整图。

记
$$
\begin{gathered}
R_b=1-2b,\quad n=1-b,\quad z=2x-1,\quad
h=l-1,\quad v=l-z-1,\quad \Sigma=l+1-z,\\
s=aq+t,\quad \omega=cq,\quad
\Lambda=r+2cs,\quad H_g=l(z-1)-z^2.
\end{gathered}
\tag{2}
$$
此图 $b,c,n,R_b,l,h,v,\Sigma,H_g,\Lambda$ 已有普通单位来源。这里不需要先反 z−1，也不反全图 l−2。

真实两 value mean 及完整 B 梯度给
$$
\boxed{
F_A=E_A+2bG_0
=bR_bz+cq\{2(\Lambda-s)+(1-2c)q\},
}
\tag{3}
$$
$$
\boxed{
F_C=E_C+2bG_C
=-(n-c)(1-2c)q^2+2(s-q)(\Lambda-s)-bR_bl v.
}
\tag{4}
$$
前篇已从完整 $\mathbf d,D,E$ 逐项证明它们，包含实际 dual A 块。

同时
$$
Q_g=E_B+4J_B
=ch^2-\frac{z^2+R_b}{2},\qquad
G_0=\Sigma\omega-\Lambda+R_bz.
\tag{5}
$$
令
$$
R_\Lambda=\Lambda H_g-2R_bP_B,\qquad
E_\Lambda=R_\Lambda+R_b(l+2-3x)Q_g,\qquad
E_J=2J_B-bQ_g.
$$
旧完整 P/N、$U_B-2m$、B 梯度和 mean 来源给 $R_\Lambda,Q_g,G_0,E_J\in\mathcal I$。其实际恢复身份是
$$
\Lambda H_g-\frac{R_bV}{2}=E_\Lambda,\quad
V=l(z^2+R_b)-z^2(z+1),
\tag{6}
$$
$$
ch\,s-\{\Lambda(x-1)-w\omega\}=E_J.
\tag{7}
$$
这些未取商身份是后续全部特化费用的来源。

## 2. z=1 的原恢复模型

设
$$
e=z-1,\qquad v_0=l-2,\qquad
V_0=2nl-2.
$$
在 e=0 上，由实际恢复定义得到
$$
\begin{gathered}
c_0=\frac{n}{h^2},\qquad a_0=n-c_0=c_0l(l-2),\\
\Lambda_0=R_b(1-nl)=-\frac{R_bV_0}{2},\qquad
\omega_0=-R_bn,\qquad q_0=-R_bh^2,\\
w_0=b-\frac nh,\qquad s_0=R_b(bl-1).
\end{gathered}
\tag{8}
$$
这不是选取一个复数解，而是整原 e 商中的有限有理定义。分母仅为旧 h，$c_0=n/h^2$ 也是旧单位。$a_0$ 没有被取逆。

即便 e=0，也始终可以使用原 v 的逆；其像是 $l-2$。在尚未取 e 商的完整环中不将 $l-2$ 当单位。

如需写回全部 Gram，继续定义
$$
r_0=\Lambda_0-2c_0s_0,\qquad t_0=s_0-a_0q_0.
$$
所有真实 K 方程仍对 actual G 施加，不把 (8) 当作自由可实现 Gram。

## 3. 六个恢复差的完整普通分解

以下公式全部在未取 e 商的原环成立。记
$$
D_V=(z+1)l-z^2-2z-2.
$$
字面有
$$
H_g+1=ev,\qquad V-V_0=eD_V.
\tag{9}
$$
写每个实际恢复差为
$$
\delta u=e\,u_e+u_I.
$$
完整定义如下：
$$
\begin{aligned}
c-c_0&=e\,c_e+c_I,&
c_e&=\frac{z+1}{2h^2},&
c_I&=\frac{Q_g}{h^2},\\
\Lambda-\Lambda_0&=e\,L_e+L_I,&
L_e&=\frac{R_b(D_V+vV_0)}{2H_g},&
L_I&=\frac{E_\Lambda}{H_g},\\
\omega-\omega_0&=e\,W_e+W_I,&
W_e&=\frac{L_e-R_b(n+1)}{\Sigma},&
W_I&=\frac{G_0+L_I}{\Sigma},\\
q-q_0&=e\,q_e+q_I,&
q_e&=\frac{W_e-q_0c_e}{c},&
q_I&=\frac{W_I-q_0c_I}{c},\\
w-w_0&=e\,w_e+w_I,&
w_e&=\frac12-hc_e,&
w_I&=-hc_I.
\end{aligned}
\tag{10}
$$
这些等式分别来自 (5)、(6)、G0 及 $\omega=cq$、$w=(z-R_b)/2-ch$。例如
$$
H_g(\Lambda-\Lambda_0)=E_\Lambda
+\frac{eR_b}{2}(D_V+vV_0),
$$
且
$$
\Sigma\omega_0-\Lambda_0+R_bz=eR_b(n+1),
$$
所以 (10) 的每个符号均是完整原差。

最后 (7) 给
$$
s-s_0=e\,s_e+s_I,
\tag{11}
$$
$$
\begin{aligned}
s_e&=\frac{\Lambda/2-w_e\omega-w_0W_e-hc_es_0}{ch},\\
s_I&=\frac{E_J-w_I\omega-w_0W_I-hc_Is_0}{ch}.
\end{aligned}
\tag{12}
$$
这里使用了字面 $c_0hs_0=-w_0\omega_0$。系数 $\Lambda,\omega$ 仍取实际值，故没有丢弃 e 与 source 的交叉乘积。

每个 $u_I$ 都是 $Q_g,E_\Lambda,G_0,E_J$ 的明确 ordinary 组合。分母仅为已付 $c,h,H_g,\Sigma$。若继续全部 Gram，$a-a_0=-(c-c_0)$，并且
$$
\begin{aligned}
r-r_0&=(\Lambda-\Lambda_0)-2c(s-s_0)-2s_0(c-c_0),\\
t-t_0&=(s-s_0)-a(q-q_0)+q_0(c-c_0).
\end{aligned}
\tag{13}
$$

## 4. 两个真实 mean 的整面常数乘积

把 (8) 代入 (3)、(4)，只记结果为 $F_{A0},F_{C0}$。令
$$
E_0=b+R_bn(l^2-3-2n).
$$
直接普通展开得
$$
\boxed{F_{A0}=R_bE_0,}
\tag{14}
$$
$$
\boxed{F_{C0}=-R_bl(l-2)\{E_0+2bR_bh\}.}
\tag{15}
$$
为使这两式自足，所需中间值是
$$
\Lambda_0-s_0=-R_b(l-2),\quad
c_0q_0=-R_bn,\quad
(1-2c_0)q_0=-R_b(h^2-2n),
$$
$$
s_0-q_0=R_bl(l-n-1),\qquad
a_0=c_0l(l-2).
$$
于是 (14) 的括号为 $l^2-3-2n$。而 (15) 的括号与 $E_0$ 的差是
$$
R_b\{n(h^2-l^2)+2l+n-2\}=2bR_bh.
$$
没有反 $E_0$、$a_0$ 或其它新头。

因此
$$
\boxed{
F_{C0}+l(l-2)F_{A0}=-2bR_b^2l(l-2)h.
}
\tag{16}
$$
在 e 商中右端的各因子都是旧单位。这已经给整 e 商的 ordinary 空性；下面直接在未取商环显示全厚度返回。

## 5. 固定有限差商与完整 ordinary 1

在 (3)、(4) 中始终置 $a=n-c$，把它们看作
$$
F(c,q,\Lambda,s,z)
$$
的多项式，b 和 l 保原参数。固定变量次序
$$
(c,q,\Lambda,s,z)
$$
及基点 $(c_0,q_0,\Lambda_0,s_0,1)$。定义固定有限差商 $\mathfrak D_cF,\ldots,\mathfrak D_zF$：逐个把基点变量换成实际变量，每一步用
$$
\frac{X^j-Y^j}{X-Y}=\sum_{i=0}^{j-1}X^{j-1-i}Y^i.
$$
故无需任何变量差的逆，且
$$
F-F_0=\mathfrak D_cF(c-c_0)+\mathfrak D_qF(q-q_0)
+\mathfrak D_\Lambda F(\Lambda-\Lambda_0)
+\mathfrak D_sF(s-s_0)+e\mathfrak D_zF.
\tag{17}
$$
按 (10)–(12) 明确定义
$$
\begin{aligned}
F_e={}&\mathfrak D_zF+c_e\mathfrak D_cF+q_e\mathfrak D_qF
 +L_e\mathfrak D_\Lambda F+s_e\mathfrak D_sF,\\
F_I={}&c_I\mathfrak D_cF+q_I\mathfrak D_qF
 +L_I\mathfrak D_\Lambda F+s_I\mathfrak D_sF.
\end{aligned}
\tag{18}
$$
于是 $F-F_0=eF_e+F_I$，且 $F_I$ 的原标签已由 (10)–(12) 给定。

在完整原环中使用的单位目标是
$$
\kappa=2bR_b^2lhv,\qquad v=l-z-1,
$$
而不是尚未支付的 $2bR_b^2lh(l-2)$。两者差精确为
$$
\kappa-2bR_b^2lh(l-2)=-2bR_b^2lh\,e.
\tag{19}
$$
将 (17)、(18) 及 (19) 代入 (16)，得到最终未取商恒等式
$$
\boxed{
\begin{aligned}
1={}&e\,\frac{
 (F_C)_e+lv(F_A)_e-lF_{A0}-2bR_b^2lh}{\kappa}\\
&+\frac{(F_C)_I+lv(F_A)_I-F_C-lvF_A}{\kappa}.
\end{aligned}
}
\tag{20}
$$
第二行是完整原 $\mathcal I$ 的 ordinary 组合；所有分母只有已付支持。第一行的系数由固定差商 (17)、(18) 定义，没有未知成员存在性或未展开的除头步骤。

所以 $(\mathcal I,e)=(1)$，并且 (20) 直接给 e 在原商的逆。它覆盖非约化环的任意厚度，不需要在 nil 分层选点，也不需要有限幂提升或运行。

## 6. 原物理范围与后继

归一中 $e=z-1=2(x-1)$；原未归一变量满足
$$
e=\frac{2(x_{\rm old}-p_{\rm old})}{p_{\rm old}}.
$$
因此原 $x-p$ 由同一 ordinary 1 支付。p、d 的真实运输及所有 K/value/germ/尺度费用完全沿第一篇保留。

本篇只排除这个完整面。其它 P/N、真实三 mean、同 K 的 A²与全部实际位置条件继续联立；没有宣称当前整 $\Phi_R\equiv0$ 图已空或有限，也没有迁移其它分支的单位。

