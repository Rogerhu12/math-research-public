# unit211：单 B 余根零均值图的原梯度头单位与真实 B 切向恢复

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯手证明；数学程序执行 0 次。** 本篇在同一固定原 K、真实 $2A+B+C$、光滑 $(1,4)$、单位点在曲线上、精确二重 ruling 的原图中工作，只施加 $H_B=0$ 与 $x=\tau(g_B)=0$。全部位置、尺度、原最高/二阶梯度和活动/confluent mean 仍保留。

新的结论是该图上的原梯度头
$$
\Lambda=lz(z+3)w+(z+2+bl)t
$$
为单位。证明使用完整三 mean、**全双和的 $S_3/2$** 加权迹及真实 C 节点的 P/N 三次组合。它不使用此前未刊工作笔记中把全双和误记为 $S_3$ 的候选尾；该候选从未执行或发表，本文不调用其任何消元结果。随后未刊 blob 27651 的(27)中又有 $2916-729$ 的手算抄值错误，根审查发现后已撤回该三次和十二列尾；本修订只保准确的(27)、直接原 C 节点定义(29)–(31)及二十二列证书(35)。两个错误工作尾都没有数学执行或发表。

付款后，B 点的真实原一阶 jets 给
$$
\tau(g_Bg'_B)=0.
$$
这恢复一个实际切线方向，但不宣称整个 HB0 或 x0 图已空。

## 1. 已刊原来源与同一点规范

使用以下已刊同范围结果：

- [一般 R 的完整原 N/mean、六 Gram 逆与十三个线性相容](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，最终 blob a5be88d5ad766175a70d02ef6157b602a98308e7。
- [单 B 余根零均值的 q0 原排除](R150-appendix-unit211-single-B-residual-zero-mean-zero-A-C-pairing-original-immersion-and-dual-jet-exclusion.md)，blob 671832adf19e39cc920a992dbfcfc94c7e70fba2，4013。
- [同图完整三 mean 付总标量 f 单位](R150-appendix-unit211-single-B-residual-zero-mean-complete-three-means-original-total-scalar-unit.md)，blob b1f1743b6e2242862a9e40d7a052d9e249749e1b，4014。
- [整个单 A 余根原排除](R150-appendix-unit211-entire-single-A-residual-original-jet-quadratic-core-and-full-node-trace-unit-exclusion.md)，blob 0d2b7a18a8df149fcda46248199bfeadc5c898d6；仅引用其中§5的普遍原加权迹来源，不把其 HA0 单位搬到本图。
- [A-B/A-C 真实余根交面原排除](R150-appendix-unit211-exact-double-ruling-active-residual-A-B-A-C-original-collision-exclusion.md)，blob 8b0328b6863636c22d7c389dbd661994699b132d；其§2–3给 HB0 上 $U_B$ 单位和 $J_B$ 的原来源。

原活动代数的迹是
$$
\tau=(a,d;b,c),\qquad a+b+c=1,\quad d,b,c\in R^\times.
$$
前两篇已用实际普通来源支付 $p=G(A,B)$，并按旧单位归一 $p=d=1$。记
$$
G=\begin{pmatrix}
0&0&1&q\\
0&r&s&t_G\\
1&s&0&l\\
q&t_G&l&0
\end{pmatrix},\qquad D=G\,\tau,\qquad
\mathbf d=D1=(u,v,x,y),\quad 2f=\tau\mathbf d.
\tag{1}
$$
$D=G\,\tau$ 表示真实 Frobenius 核算子，不是逐项乘法。以下 $t$ 与矩阵项 $t_G$ 不同。

在原 $H_B=x=0$ 商上，前两篇的全部普通恢复为
$$
\begin{gathered}
z=l-1,\quad l=z+1,\quad
a=c(z^2-1),\quad b=1-cz^2,\quad s=-czl,\\
w=cq,\quad u=b+w,\quad t=\frac{2f}{cz},\\
y=lu-t,\quad v=cl(t-zu),\\
t_G=l(2-z)w-t,\qquad r=c[(z+2)t-2lw].
\end{gathered}
\tag{2}
$$
本图已付
$$
b,c,z,l,q,w,t,f\in R^\times.
\tag{3}
$$
$a,r,t_G$ 及本篇所有新头都没有先取逆。恢复前的各式保前篇完整 $E_B,J_B,x$ 和参数定义误差；任何下文替换都用有限差幂返回这些误差。

原两多项式固定为
$$
P(h)=\frac12\tau h^3-\frac32\tau h\,\tau h^2+(\tau h)^3,
$$
$$
N(h)=\frac12\tau((\mathbf d-f)h^2)
-\tau h\,\tau(\mathbf d h)+f(\tau h)^2+\frac14\tau(hDh).
\tag{4}
$$
原源是 $F_P(h)=P(h)+\rho U_h^3$、$F_N(h)=N(h)+\rho mU_h^2$ 的真实值及真实参数 jets；$m=\tau U$。$U_B$、$\rho$、$m$ 都是当前原物理图中的单位。

## 2. 三 mean 的完整二次与新头

前篇已逐项返回真实三式
$$
E_A=b(1-2b)-2b(z+3)w+
\left(\frac1c-2(z+2)\right)w^2
+2[(1+cz)w+czb]t,
\tag{5}
$$
$$
\begin{aligned}
E_C={}&l^2b(1-2b)-2bl(z+3)w
+l\left(\frac{3-z}{c}-4\right)w^2\\
&+2b(2z+3+czl)t
+2\left(-\frac1c+z+2+czl\right)wt
-2(1+cz)t^2,
\end{aligned}
\tag{6}
$$
$$
W:=\frac{aE_A+E_1+cE_C}{2}
=l(3-z)w^2-2wt-c(1+b)t^2.
\tag{7}
$$
定义
$$
\Lambda=lz(z+3)w+(z+2+bl)t
\tag{8}
$$
以及
$$
\begin{aligned}
Q_m={}&l\left(\frac{1-z}{c}+z(z+3)\right)w^2\\
&+\left(1-\frac1c-l^2+bl\right)wt-(1+cz)t^2 .
\end{aligned}
$$
完整未取商关系为
$$
E_C-l^2E_A=2b\Lambda+2Q_m.
\tag{9}
$$

记
$$
\alpha=lz(z+3),\qquad h_0=z+2+bl=l(1+b)+1.
$$
使用仅有的 $cz^2=1-b$，逐项展开给
$$
l(3-z)h_0^2+2h_0\alpha-c(1+b)\alpha^2
=l^2(2z+3)(2b+1)^2.
$$
因此完整普通身份是
$$
\boxed{
h_0^2W+2w[h_0-c(1+b)\alpha]\Lambda
+c(1+b)\Lambda^2
=l^2(2z+3)(2b+1)^2w^2.
}
\tag{10}
$$
证明 $\Lambda$ 单位时，右边只先给一个乘积关系。本文不把它拆成约化支集，也不取 $h_0,\alpha,2z+3,2b+1$ 的未付逆。

## 3. 精确 $2z+3=0$ 面的真实恢复

在待排理想 $(I,\Lambda,2z+3)$ 中，(2) 给
$$
z=-\frac32,\quad l=-\frac12,\quad
a=\frac{5c}{4},\quad b=1-\frac{9c}{4}.
$$
此时 $h_0=(1-b)/2=9c/8$ 为旧单位，所以 (8)普通恢复
$$
t=-q,\qquad
f=\frac{3cq}{4},\quad u=b+cq,\quad
y=q-\frac u2,\quad v=\frac{cq}{2}-\frac{3cu}{4},
$$
$$
s=-\frac{3c}{4},\quad
t_G=q\left(1-\frac{7c}{4}\right),\quad
r=cq\left(c-\frac12\right).
\tag{11}
$$
完整三个 mean 的剩余式可取
$$
\boxed{E=c(2c-1)q^2-b(2b-1).}
\tag{12}
$$
这里 $E=E_A$。其它源仍保，而非把只有这一式当作完整临界条件。

$2c-1$ 现在由 (12) 支付：在 $c=1/2$，$b=-1/8$，$E=-5/32$。更明确，$E+5/32$ 被 $2c-1$ 普通整除，给其逆的原标签。随后
$$
b(2b-1)=c(2c-1)q^2-E
$$
以旧 $b,c,q$ 和刚付的 $2c-1$ 支付 $2b-1$。所以只在本精确面上可用
$$
2c-1,\ 2b-1\in R^\times.
\tag{13}
$$

## 4. 全双和、真实加权迹与其完整 mean 误差

本篇明确使用
$$
S_3=\tau_S\tau_T(G(S,T)^3),\quad
C_3=\operatorname{tr}D^3,\quad
A_2=\tau\mathbf d^2,\quad A_3=\tau\mathbf d^3,\quad
A_D=\tau(\mathbf dD\mathbf d).
$$
**$S_3$ 是全双和，不是无序对半和。** 因而准确的压缩迹为
$$
T_0=\frac{S_3}{2}-3A_D-4A_3+12fA_2-8f^3-\frac{C_3}{2}.
\tag{14}
$$
直接从 (4)求真实活动迹，保 dual 一次项，有
$$
\boxed{
\tau(P(g))-2\tau(N(g))
=T_0+\tau((f-\tfrac52\mathbf d)E_{\rm act}).
}
\tag{15}
$$
这里 $E_{\rm act}=(E_A,E_1,E_B,E_C)$。例如
$$
\tau(\mathbf dE_{\rm act})=(au+v)E_A+uE_1+cyE_C
$$
在 $x=0$ 时成立。

另一方面，真实零列和实际 Z mean 给
$$
\boxed{
\tau(P(g))-2\tau(N(g))
=\tau(F_P)-2\tau(F_N)-2\rho P(U)-\rho mE_Z .
}
\tag{16}
$$
$E_Z=\tau U^2-2m^2$，且
$\tau U^3-2m\tau U^2=2P(U)+mE_Z$。
这只使用实际 Z，不在外部 R 添加 mean。式 (15)–(16)给 $T_0$ 的完整原标签。

在 (11) 的同一真实 G 上，全部五迹为
$$
\begin{aligned}
S_3&=-\frac94bc+2c(3-4c)q^3,\\
C_3&=\frac32c^2(2c-1)q^3+\frac94bc(3c-2)q,\\
A_2&=cq^2,\\
A_3&=c\left(-\frac98u^3+\frac94u^2q-\frac32uq^2+q^3\right),\\
A_D&=cq\left[\left(\frac{9c}{4}-\frac32\right)u^2
 +(2-3c)uq+cq^2\right].
\end{aligned}
\tag{17}
$$
为核尺度，$S_3$ 的 AB、AC、BC 三对贡献分别是
$2b(a+3s)$、$2c(aq^3+3q^2t_G)$、$2bcl^3$；
$C_3$ 则是
$3br+3crq^2+6bcl(aq+t_G+qs)$。
$A_D$ 直接由
$r u^2+2c y[q(au+v)+t_Gu]$ 得到。双点项均在这些式中。

代 $u=b+cq$ 后，(14)准确收为
$$
\boxed{
T_0=\frac98bc(4b^2-1)
+\frac98bc(3c-2)(2b-1)q
+\frac c8(-8+22c-3c^2-18c^3)q^3.
}
\tag{18}
$$
记 $D_c=-8+22c-3c^2-18c^3$、
$k=3c-2$、$J=4kq-27c$。不丢掉 (12)余式，精确有
$$
\boxed{
16T_0-b(2b-1)kJ=\frac{2D_cq}{2c-1}\,E.
}
\tag{19}
$$
因此 $kJ$ 为完整原必要式。它仍是乘积，$k$ 尚未取逆。

## 5. 真 C 节点及不倒 $N_C/P_C$ 的原组合

真实 $g_C=(q,t_G,-1/2,0)$。由 (11)直接得
$$
\tau g_C=y,\quad
e_C:=\tau g_C^2=(1+b)q^2+\frac b4,\quad
\tau g_C^3=(3-4c)q^3-\frac b8,
$$
$$
\tau(\mathbf d g_C^2)=(2-3c)bq^2+c\left(\frac52-3c\right)q^3,
$$
$$
\tau(g_C Dg_C)=b\left(\frac{5c}{4}-1\right)q+
c\left(c-\frac12\right)q^3.
\tag{20}
$$
保 $E_C=e_C-2\tau(\mathbf d g_C)-2y^2+4fy$，原 P/N 是
$$
\begin{aligned}
P_C={}&\frac{-8+22c-15c^2-2c^3}{16}q^3
-\frac{3bc(1+2c)}{16}q^2\\
&+\frac{3b(1-c/2)(2b-1)}8q
+\frac{b(1-b)(2b-1)}{16},
\end{aligned}
$$
$$
\begin{aligned}
N_C={}&-\frac{c(8-17c+10c^2)}{32}q^3
+\frac{3bc(1-4c)}{16}q^2\\
&+\frac{3b(4-3c)(2b-1)}{32}q
-\frac{b^2(2b-1)}{16}+\frac y2E_C .
\end{aligned}
\tag{21}
$$
$P_C$ 是字面式；$N_C$ 明留完整 $yE_C/2$ 误差。

本面还有
$$
P_B=-\frac{9c}{16},\qquad N_B=bP_B.
\tag{22}
$$
这也可从
$\tau(\mathbf d g_B^2)=clz(zu-t)$、
$\tau(g_BDg_B)=-czt-2clz^2w$
和 (4)直接返回。

因 $P_B$ 为旧单位，
$$
P_B(m-bU_B)=mF_{P,B}-U_BF_{N,B}
\tag{23}
$$
支付 $m-bU_B$。对 C 节点不反 $U_C,N_C,P_C$。定义
$$
\boxed{R_C=N_C^3-b^3P_BP_C^2.}
\tag{24}
$$
它的完整原来源可以逐项显示。置 $A_C=\rho mU_C^2$，则
$$
N_C^3+\rho m^3P_C^2
=(N_C^2-A_CN_C+A_C^2)F_{N,C}
+\rho m^3(P_C-\rho U_C^3)F_{P,C}.
$$
再用
$$
\rho m^3+b^3P_B
=\rho(m-bU_B)(m^2+bmU_B+b^2U_B^2)+b^3F_{P,B}
$$
并减去该式乘 $P_C^2$，便得到 (24)。所以它是真 C/B 原节点组合，不是任意幂投影。

## 6. 先完整关闭 $k=0$，再恢复 q

在 (11)–(24)再施 $k=0$ 时，
$$
c=\frac23,\quad b=-\frac12,\quad
E_2:=2q^2-9=9E,\quad P_B=-\frac38 .
$$
用 (21)和 (12)普通短除，保实际余商，得
$$
P_C\equiv\frac{q+9}{12},\qquad
N_C\equiv\frac{q+6}{12}\pmod{(E_2,E_C)}.
$$
因此 $R_C$ 模这些源等于
$$
\overline R_C=\frac{(q+6)^3}{1728}-\frac{(q+9)^2}{3072}.
$$
令 $L=364q+885$。字面恒等式为
$$
27648\overline R_C=(8q+279/2)E_2+(9/2)L,
$$
$$
\boxed{2L(885-364q)+364^2E_2=373986.}
\tag{25}
$$
所有常数是非零有理数。立方/平方差把
$R_C-\overline R_C$ 返回真实 (21)余式，故本面是完整普通单位理想。

于是 $k$ 在原商 (11)–(24) 中为单位，现在才由 (19)恢复
$$
\boxed{q_*=\frac{27c}{4k},\qquad q-q_*=\frac{J}{4k}.}
\tag{26}
$$
这一步保原 $k=0$ 的全部厚度，不是选择其余根。

## 7. mean 的准确三次与完整 C 节点的十九次定义

置
$$
\boxed{F=2187c^3-2088c^2+624c-64.}
$$
未取商的普通身份准确是
$$
\boxed{
16k^2E-c(2c-1)J(4kq+27c)=F.
}
\tag{27}
$$
直接消去 q 后，左边的常数部分为
$$
729c^3(2c-1)-16k^2b(2b-1)
=2187c^3-2088c^2+624c-64.
$$
其中 $2916-729=2187$；这里没有把该式误写成另一三次的二倍。

本节直接使用 (21)的全部真实节点多项式。令 $P_{\rm pol}(c,q)$ 是 (21)的完整 $P_C$，令 $N_{\rm pol}(c,q)$ 是同式的四项多项式部分，因此
$$
N_C=N_{\rm pol}+\frac y2E_C.
$$
定义
$$
R_{\rm pol}(c,q)=N_{\rm pol}^3-b^3P_BP_{\rm pol}^2.
$$
它在 q 的次数至多9，且原误差精确是
$$
R_C-R_{\rm pol}
=\frac y2E_C\left(N_C^2+N_CN_{\rm pol}+N_{\rm pol}^2\right).
\tag{28}
$$
所以未用未知 $N_C/P_C$ 逆，也没有因清分母丢掉原节点。

用刚已付款的 (26)，定义真正多项式
$$
\boxed{
\mathsf P(c)=(4k)^3P_{\rm pol}(c,q_*),\qquad
\mathsf N(c)=(4k)^3N_{\rm pol}(c,q_*).
}
\tag{29}
$$
$P_{\rm pol},N_{\rm pol}$ 的 q 次数不超过3，其第 j 个 q 系数在 c 的次数不超过3。因此每一项清分母后次数不超过6，故
$$
\deg_c\mathsf P,\deg_c\mathsf N\le6.
$$
所有系数只含2的幂分母，没有未付参数分母。现定义
$$
\boxed{
\mathsf H(c)=\mathsf N(c)^3-b^3P_B(4k)^3\mathsf P(c)^2.
}
\tag{30}
$$
因为 $\deg b^3P_B=4$，可直接得到
$$
\deg_c\mathsf H\le19.
$$
这是完整原 $R_C$ 的字面同点代入定义，不用此前工作稿的压缩九次。

普通差商也完全确定。若
$R_{\rm pol}(c,q)=\sum_{j=0}^9 r_j(c)q^j$，令
$$
Q_{\rm node}=
\sum_{j=1}^9r_j(c)
\sum_{i=0}^{j-1}
(4k)^{8-i}q^{j-1-i}(27c)^i.
$$
所有指数 $8-i$ 非负。于是
$$
\boxed{
\mathsf H=(4k)^9R_{\rm pol}(c,q)-JQ_{\rm node}.
}
\tag{31}
$$
结合 (24)、(28)，(31)完整返回 B/C 原节点、真实 mean 和 trace；其中没有新的 k 分母。

## 8. 整个 mod5 三重商与固定二十二列普通证书

本节没有运行多项式程序。把 $b=1-9c/4$ 代入后，F 与 $\mathsf H$ 的所有系数在 $\mathbb Z_{(5)}$。F 的3次头2187模5为2，并且
$$
\boxed{\overline F=2(c-3)^3.}
\tag{32}
$$
所以模5是一个完整三重常数商，不能套用旧工作稿的另一首一三次或其短除链。

只需在 $c=3$ 计算 (29)–(30)的剩余常数。所有数值都在 $\mathbb F_5$，取自同一原恢复：
$$
b=3,\quad k=2,\quad 4k=3,\quad q_*=2,\quad
P_B=3,\quad b^3P_B=1.
$$
真实活动数据为
$$
a=0,\quad f=2,\quad
\mathbf d=(4,4,0,0),\qquad g_C=(2,4,2,0),
$$
$$
G=
\begin{pmatrix}
0&0&1&2\\
0&0&4&4\\
1&4&0&2\\
2&4&2&0
\end{pmatrix},
\qquad \tau=(0,1;3,3).
$$
这并未要求 a 为单位；其零面原来就保留。由真实乘法直接得
$$
\tau g_C=0,\quad \tau g_C^2=3,\quad
\tau g_C^3=2,\quad
\tau(\mathbf d g_C^2)=0,\quad
\tau(g_C Dg_C)=4,\quad E_C=0.
$$
代 (4)即得
$$
P_{\rm pol}(3,2)=P_C=1,\qquad
N_{\rm pol}(3,2)=N_C=3.
$$
因为 $(4k)^3=2$，所以
$$
\boxed{
\overline{\mathsf P}(3)=2,\quad
\overline{\mathsf N}(3)=1,\quad
\overline{\mathsf H}(3)=1-1\cdot2\cdot2^2=3.
}
\tag{33}
$$

(33)支付整个 $\mathbb F_5[c]/((c-3)^3)$ 中的 $\overline{\mathsf H}$ 单位，保三重厚度。例如令
$$
B(c)=\frac{\overline{\mathsf H}(c)-3}{c-3},
$$
则在该完整商中，其明确 inverse 是
$$
\frac13\left[
1-\frac{(c-3)B(c)}3+\frac{(c-3)^2B(c)^2}{9}
\right].
\tag{34}
$$
没有只按支集把三重根删掉。

固定二十二列
$$
F,cF,\ldots,c^{18}F,\quad
\mathsf H,c\mathsf H,c^2\mathsf H
\tag{35}
$$
在升幂基 $(1,c,\ldots,c^{21})$ 中形成确定
$22\times22$ 有理矩阵 $\mathsf S$。
若其模5列有关系 $AF+B\mathsf H=0$，
其中 $\deg A<19,\deg B<3$，由 (32)–(34)有
$(c-3)^3\mid B$，所以 B=0，继而 A=0。
这里 F 的3次头确实保持；$\mathsf H$ 只需次数不超过19。
因此
$$
\Delta=\det\mathsf S\in\mathbb Q^\times.
$$
取固定向量
$$
v=\operatorname{adj}(\mathsf S)(1,0,\ldots,0)^T.
$$
按 (35)分组便得到确定普通多项式 $\mathcal A,\mathcal B$，满足
$$
\boxed{\mathcal A F+\mathcal B\mathsf H=\Delta.}
\tag{36}
$$
(36)是有理常数 adjugate 证书的完整定义，未运行或保存系数 payload。
除 $\Delta$ 只是除一个已由 (32)–(34)证明非零的有理常数，不是反演未知参数头。
结合 (27)、(28)、(31)，它完整返回原 mean、加权 trace 与 B/C 节点。

至此整个精确 $2z+3=0$ 面普通为空。

## 9. $2b+1=0$ 面与所有 nil 厚度的回升

仍在 $(I,\Lambda)$ 中，另施 $2b+1=0$。则
$$
b=-\frac12,\quad c=\frac{3}{2z^2},\qquad
\Lambda=(z+3)(lzw+t/2).
\tag{37}
$$
先检查 $z+3=0$：此时 $l=-2,c=1/6$。记 $h=t+12w$，由 (7)、(9)
$$
W=-h^2/12,\qquad Q_m=-24w^2+4wh-h^2/2.
$$
因此
$$
Q_m-6W=4w(h-6w),
$$
$$
\boxed{
36w^2=-12W-\frac{(Q_m-6W)(h+6w)}{4w}.
}
\tag{38}
$$
$w$ 是 (3)的已刊原单位，所以 (38)普通关闭这一交面，支付 $z+3$，不把 $h^2=0$ 的厚度删除。

现在才由 (37)恢复 $t=-2lzw$。将它代入完整 (9)的 $Q_m$，保有限差商，得到
$$
Q_m=-\frac23l^2z(2z+3)w^2.
\tag{39}
$$
所有系数前因子已付，故 $2z+3$ 为原理想元素；§3–8已给该精确面的普通1，故整个 $2b+1=0$ 面也普通为空。

为明确跨分量厚度，令 $\mathcal I=(I,\Lambda)$。
§3–8、§9分别给普通表示
$$
1-I_Q=A_Q(2z+3),\qquad
1-I_B=A_B(2b+1),\qquad I_Q,I_B\in\mathcal I.
$$
另一方面 (10)以旧 $l,w$ 付款给
$(2z+3)(2b+1)^2\in\mathcal I$。
字面身份
$$
\begin{aligned}
1-A_QA_B^2(2z+3)(2b+1)^2
={}&I_Q\\
&+A_Q(2z+3)I_B[1+A_B(2b+1)]
\end{aligned}
\tag{40}
$$
遂普通返回 $1\in\mathcal I$。没有用逐点秩、radical 分解或只看支集代替此厚度步骤。

结论为
$$
\boxed{(I,H_B,x,\Lambda)=(1),\quad
\Lambda\in (R/(I,H_B,x))^\times.}
\tag{41}
$$
本文中的 I 始终包含完整原物理源，不是只有三 mean 的自由 Gram 理想。

## 10. 新单位接回真实 B 一阶 jets

对同一恢复后的活动向量 $h$，定义
$$
K_B(h)=3P_B\,DN(g_B)[h]-2N_B\,DP(g_B)[h].
$$
在原 $x=e_B=J_B=E_B=0$ 商上，$K_B$ 消去
$1,g_B,e_B^{\rm id}$ 三方向；这里 $e_B^{\rm id}$ 是简单点幂等元，区别于二矩 $e_B=\tau g_B^2$。
消去 $1$ 用 $J_B$ 与 P 的平移不变；消去 $g_B$ 用齐次 Euler；
消去 $e_B^{\rm id}$ 用真实
$D^2N(e_B^{\rm id},g_B)=bE_B/2$ 及 (4)的 P 微分。

四方向 $(1,g_B,e_B^{\rm id},n_A)$ 是实际基，其行列式为 $z$ 的单位倍。对
$h=(h_0,h_1,h_B,h_C)$，其普通分解是
$$
h=\alpha_0 1+\beta_0g_B+(h_B-\alpha_0)e_B^{\rm id}
+\delta_0n_A,
$$
$$
\beta_0=\frac{h_C-h_0}{z},\qquad
\alpha_0=\frac{lh_0-h_C}{z},\qquad
\delta_0=h_1-s\beta_0=\tau(g_Bh).
\tag{42}
$$
所以所有被消去方向的误差都有同一普通基逆，未只给逐点比例。

直接在 $n_A$ 上按 (4)计算
$$
DN(g_B)[n_A]=u-f+lw/2,\qquad
DP(g_B)[n_A]=3/2,
$$
$$
P_B=\frac{clz^2}{2},\qquad
N_B=bP_B-\frac{cz(2z+3)t}{4}.
$$
因此
$$
\boxed{
K_B(h)=\frac{3P_B}{2lz}\Lambda\,\tau(g_Bh)
}
\tag{43}
$$
模上述完整原恢复误差成立；(42)给其逐方向普通回返。

现在取 $h=g'_B$，这是实际原参数在 B 处的导数，不能替成自由向量。完整最高、二阶系数梯度允许评价其一阶 jets。字面消源式为
$$
\boxed{
K_B(g'_B)=3P_BF'_{N,B}-2N_BF'_{P,B}
-6\rho U_BU'_B(mF_{P,B}-U_BF_{N,B}).
}
\tag{44}
$$
于是 (41)、(43)和旧 $P_B,l,z$ 单位支付
$$
\boxed{\tau(g_Bg'_B)=0.}
\tag{45}
$$
这是真固定 K 的切向条件；没有在 B 之外添加 mean。

实际自极 $k(B,B)=\partial_1k(B,B)=0$ 给 $(g'_B)_B=0。
所以 (42)、(45)进一步给
$$
g'_B=\beta_0g_B+\alpha_0(1-e_B^{\rm id}).
\tag{46}
$$
所有列和导数尺度按原普通规范运输；若加入实际无分歧的原楔积单位，则因 $z$ 单位，(46)还支付 $\alpha_0$。本篇不以 (46)单独宣称矛盾，后续仍须接全部固定位置和二阶 jets。

## 11. 作用范围

本篇关闭的是同图的整 $\Lambda=0$，并由完整原一阶 jets 得到 (45)–(46)。已刊 q0/f0 只在这个 HB0/x0 图使用；HA0、旧 W 或其它归一图的单头没有迁入。

所有新计算都是纸面有限代数。唯一的矩阵步骤 (35)–(36)是固定二十二阶有理常数矩阵的定义与完整 mod5 三重商单位证明，未运行数学程序。真实 C 节点的全部原误差、加权迹的全双和 $S_3/2$、c=2/3 面和三 mean 乘积的 nil 厚度回升均已列出。整个 HB0/x0、一般 R 位置及主问题仍未完成。
