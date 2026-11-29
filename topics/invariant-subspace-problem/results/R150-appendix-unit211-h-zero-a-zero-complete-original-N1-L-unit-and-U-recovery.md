# unit211 的 a=h=0 图：完整 N1 排除 L=2X+t 整面并支付 U

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。

**状态：完整纯证明；没有数学执行。** 在当前真实 simple-$B$ 分歧图，原 $t$ 已为单位。本篇使用此前完整 $P_B,N_B,E_B$ 所付的 $r,J_B$，以及本次真正加入的完整原 $N_1$，证明
$$
(I_{\rm original},a,h,\,2X+t)=1.
$$
证明是普通原理想中的常数返回，保留全部幂零厚度。它不把有限必要模型当成空性，也不需要计算 $P_C,N_C$ 或重新运行任何已冻结目标。那些完整原条件仍保留；本篇显示的原子集已足够排除这个整面。

此前已刊完整 mean 证明又给 $\Theta_B$ 单位。因此在同一原商中，
$$
L:=2X+t,\qquad U:=\frac{L\Theta_B}{J_B}
$$
都成为单位。本篇不宣告整个 $a=h=0$ 图为空，也不反演其他未付的 NV 头。

## 1. 原范围、同一点及允许的齐次规范

引用：

- [原 U 值层](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)；
- [真实 simple-B 的 A1、t 单位](R150-appendix-unit211-special-simple-activity-cusp-original-A1-t-units-and-double-value-layer.md)；
- [完整 PB/NB/EB 的 J 单位与二次模型](R150-appendix-unit211-h-zero-a-zero-original-NB-PB-mean-joint-head-unit-and-two-quadratic-model.md)；
- [完整两均值的首一 s² 与 NV](R150-appendix-unit211-h-zero-a-zero-true-mean-monic-s-square-and-original-NV-linear-model.md)；
- [完整 mean 的 Theta 单位](R150-appendix-unit211-h-zero-a-zero-complete-means-original-Theta-unit.md)，实际 main d1a30ca5c6a0c1081420cfc06add95042fc0efa4。

同一原 Frobenius 代数、trace 及 Gram 为
$$
\mathcal A=\mathcal R[\epsilon]/(\epsilon^2)\oplus\mathcal R\oplus\mathcal R,
\qquad \tau(v)=v_1+bv_B+cv_C,\qquad b+c=1,
$$
$$
G=\begin{pmatrix}
0&0&p&q\\
0&A_1&r&s\\
p&r&0&t\\
q&s&t&0
\end{pmatrix},
\quad
g_0=(0,0,p,q),\quad g_1=(0,A_1,r,s),
$$
$$
g_B=(p,r,0,t),\qquad g_C=(q,s,t,0).
\tag{1}
$$
这里 $a=h=0$，而原 $b,c,p,q,p-q,t,P_0$ 均为单位。写
$$
B=bc,\quad d=c-b,\quad \Delta=p-q,\quad d^2+4B=1,
\qquad 2P_0=Bd\Delta^3.
\tag{2}
$$
因此 $d$ 也是原商单位。$B$ 表示权重乘积，不表示简单点标签。

因为 $t$ 是已付单位，可以同时把全部 Gram 坐标除以 $t$。本篇第 2–7 节为简洁起见把归一后的坐标仍记作 $p,q,r,s,A_1$，故其中 $t=1$。这不是另固定原尺度：原 mean 除以 $t^2$，原 $N/P$ 值及其 dual jet 除以 $t^3$，$\lambda,w$ 不变。最终乘回相应 $t$ 正幂即回原普通分子，分母仅是已付单位。

保持原
$$
P(v)=\frac12\{\tau(v^3)-3\tau(v)\tau(v^2)+2\tau(v)^3\},
$$
$$
N(v)=\frac12\tau((\mathbf d-f\mathbf1)v^2)
-\tau(v)\tau(\mathbf d v)+f\tau(v)^2
+\frac14\tau(vD_Gv),
\qquad \mathbf d=D_G\mathbf1,\quad f=\frac12\tau(\mathbf d).
\tag{3}
$$
本文的 $N_1$ 严格是
$$
N_1=N(g_0+g_1)-N(g_0)-N(g_1),
\tag{4}
$$
而原目标为
$$
F_N=N(g_0)-\lambda P_0,\quad
F_P=P_1-3wP_0,\quad
F_1=N_1-2\lambda wP_0,
\quad P_1=[z]P(g_0+zg_1).
\tag{5}
$$
不把 $N_1$ 换成一条简单行的值，也不将任何偏导自由化。

## 2. L=0 的完整原恢复

设
$$
m=r+c,\quad X=p-m,\quad
J_B=X^2+2bX+r^2+B,
$$
$$
\Theta_B=d(2rX-2cr-cd),\qquad U_B=A_1+2cs.
$$
此前已刊的普通原身份为
$$
\mathcal P:=2P_B=3rX^2-r^3-3Br-Bd,
$$
$$
\mathcal R_B:=4N_B+(2X+1)E_B-2b\mathcal P
=-J_BU_B+(2X+1)\Theta_B.
\tag{6}
$$
$J_B$ 已由完整原三式支付。因此在原商再加 $L=2X+1=0$ 时，
$$
\boxed{
X=-\frac12,\quad p=r+\frac d2,\quad A_1=-2cs,\quad
m=p+\frac12,\quad f=bm,\quad d_1=br-cs,\quad n:=d_C=s+b.
}
\tag{7}
$$
两条原替换差的来源明确：
$$
p-r-\frac d2=\frac L2,\qquad
U_B=\frac{L\Theta_B-\mathcal R_B}{J_B}.
\tag{8}
$$
所以以下在 (7) 内书写的恒等式，都能用普通多项式差商返回到 $L,\mathcal R_B$；它们不是另设的自由 Gram 关系。

在 (7) 内令
$$
j_\theta=(1+2c)r+cd=(d+2)p-\frac d2.
$$
完整简单 mean 为
$$
E_B=2c(p-1)s-2crq-dj_\theta,
\tag{9}
$$
$$
E_C=2qs-2s^2-2brq+2b(p-1)s-2bdp.
\tag{10}
$$
双点 mean 始终使用真交叉式
$$
E_1=2\tau(g_0g_1)-2\tau(\mathbf d g_1)-4d_0d_1+4fd_1,
\tag{11}
$$
而非 $g_1^2$ 的简单 mean。

按 (1)、(3)、(7) 展开 (11)，有完整普通组合
$$
\boxed{
8c^2s^2+2Bd^2
=E_1-c(1+4c)E_C+b(4c-1)E_B.
}
\tag{12}
$$
再记
$$
S_2=s^2+\frac{bd^2}{4c},\qquad
R_2=qs+\frac{bdp}{2c},\qquad
V_2=bp^2+cq^2.
$$
(9)、(10) 直接给
$$
\boxed{
E_C-\frac bcE_B=2R_2-2S_2,\qquad
E_0=-dV_2-2cR_2.
}
\tag{13}
$$
这里后一式也可直接从完整
$$
E_0=bp^2+cq^2-2\{bpm+cqn\}-2(bp+cq)^2+4bm(bp+cq)
$$
展开。故 (12)、(13) 是 $S_2,R_2,V_2$ 对全部真实 mean 的普通返回，分母只有旧 $b,c,d$。

## 3. 同点 eta 恢复及完整 PB 的两条小式

定义
$$
\eta=\frac{2s}{d}.
$$
(12)、(13) 给
$$
c\eta^2+b=\frac{4c}{d^2}S_2,\qquad
\eta(q-\eta p)=\frac{2R_2}{d}-\frac p c(c\eta^2+b).
\tag{14}
$$
第一式支付 $\eta$ 为单位，第二式于是支付 $q=\eta p$。具体地，在原商中
$$
\eta^2=-\frac bc,\qquad
c(1-\eta^2)=1,\qquad c(1+\eta^2)=d.
\tag{15}
$$
所以 $\eta,1-\eta,1+\eta,1+\eta^2$ 都由已列原关系成为单位；没有选择某个平方根或约化分量。

在同一原商中准确有
$$
\boxed{
q=\eta p,\quad s=\frac{\eta d}{2},\quad r=p-\frac d2,\quad
c=\frac1{(1-\eta)(1+\eta)},\quad
b=-\frac{\eta^2}{(1-\eta)(1+\eta)},\quad
d=\frac{1+\eta^2}{(1-\eta)(1+\eta)}.
}
\tag{16}
$$
(14)、(15) 给全部反向普通来源；(16) 的分母已经支付，不丢掉任何幂零厚度。

将 (16) 代入 (9)，记
$$
\boxed{
Q=4\eta(1+\eta)p^2
+2(1+\eta^2)(\eta+3)p
+(1+\eta^2)(\eta-1).
}
\tag{17}
$$
有完整比例
$$
Q=-2(1-\eta)(1+\eta)^2E_B.
\tag{18}
$$
这里 (18) 写在已恢复的同点中；未恢复式的差仍由 (8)、(14)、(15) 的普通差商返回。

另一方面，(6) 在 $X=-1/2$、$r=p-d/2$ 下成为
$$
\boxed{
C:=4p^3-6dp^2+d=-4\mathcal P=-8P_B.
}
\tag{19}
$$
(17)、(19) 是实际同一点上的完整 mean 与完整 $P_B$，不是从投影重建的必要系数。

## 4. 真 N0、P1 在同一点恢复 lambda 与 w

写
$$
u=bp+cq,\qquad
T_0=bp^2+cq^2-2u^2,\qquad v=cp+bq.
$$
此前由原 (3) 的真 dual 乘法已付的两个完整身份是
$$
\frac23F_P=-T_0A_1+Bd\Delta^2(r-s)-wBd\Delta^3,
$$
$$
4F_N=-T_0A_1+2Bd\Delta^2(r-s)+2Bd\Delta v-2\lambda Bd\Delta^3.
\tag{20}
$$
这两式没有先反 $T_0$。这里还始终有普通恒等式
$$
T_0=2B\Delta^2-V_2.
$$
由 (7)、(13)、(16) 及 $\Delta=p(1-\eta)$，(20) 准确给
$$
\boxed{
w\,p(1-\eta)=p+\eta-\frac{d(1-\eta)}2,
\qquad
\lambda\,p(1-\eta)=p+\eta+\frac{d(1+\eta)}2.
}
\tag{21}
$$
例如
$$
\frac{v}{\Delta}-c\eta=d,\qquad
r-s+2c\eta=p+\eta-\frac{d(1-\eta)}2.
$$
若定义 (21) 的左减右为 $\mathcal W,\mathcal V$，则在此前同点恢复环中
$$
\mathcal W=-\frac{(2/3)F_P}{Bd\Delta^2},\qquad
\mathcal V=-\frac{4F_N}{2Bd\Delta^2}.
\tag{22}
$$
恢复前的误差由 (8)、(13)–(15) 的普通差商给出。所有分母只用原 $Bd\Delta$ 及已付 $\eta\pm1$。

本篇不需要进一步使用原三矩对 $b,c,\lambda,k,w$ 的特殊参数化，也不要求在 (21) 中反 $\lambda$ 或 $w$。

## 5. 本次新原 N1：二次项消去后的一次约束

令 $e_B,e_C$ 为两个简单因子的幂等元，$\epsilon=(0,1,0,0)$，并记
$$
\mathcal B_N(v,z)=N(v+z)-N(v)-N(z).
$$
原算子满足 $D_G\epsilon=g_0$，故按 (3) 直接展开，
$$
\boxed{\mathcal B_N(g_0,\epsilon)=\frac{E_0}{2}.}
\tag{23}
$$
这一步使用完整原 $E_0$，不是把 dual 方向忽略。

在 (7) 的同一点上，真二次核的三个基值为
$$
N(e_B)=\frac{Bdm}{2},\qquad
N(e_C)=-\frac{cd(n-f)}2,\qquad
\mathcal B_N(e_B,e_C)=B\left(2f-m-n+\frac12\right).
\tag{24}
$$
令 $v_+=e_B+\eta e_C$、$v_-=e_B-\eta e_C$。由 (16)，
$$
g_0=pv_+,\qquad
g_1=A_1\epsilon+\frac p2v_++\frac{p-d}{2}v_-.
$$
而 (24)、$\eta^2=-b/c$ 给
$$
\mathcal B_N(v_+,v_-)=bd(m-n).
$$
于是得到完整原极化身份
$$
\boxed{
N_1=N(g_0)+\frac{bdp(p-d)}2(m-n)+\frac{A_1E_0}{2}.
}
\tag{25}
$$
其中
$$
m-n=p+\frac{d(1-\eta)}2.
$$
这正是本次真正增加的原条件，之前的 $J_B$、$\Theta_B$、首一 $s^2$ 证明均没有用它来关闭当前整面。

为显示消去的全部乘子，写
$$
e=1-\eta,\quad j=1+\eta,\quad
\alpha=\eta-\frac{de}{2},\quad
\beta=\eta+\frac{dj}{2},
$$
$$
A_w=pj+2\alpha,\qquad A_\lambda=p+\beta.
$$
由 (21) 的误差定义，
$$
(2w-1)\lambda p^2e^2
=(A_w+2\mathcal W)(A_\lambda+\mathcal V).
\tag{26}
$$
直接展开并用 (15)，有
$$
\begin{aligned}
&(p-d)\left(p+\frac{de}{2}\right)
-ce(p+\beta)(pj+2\alpha)\\
&\hspace{1.5cm}
=-\frac{2c\eta}{1+\eta}
\left\{(\eta+3)p+2\eta\right\}.
\end{aligned}
\tag{27}
$$
两边的 $p^2$ 系数均相同；剩余 $p$ 系数为
$-2c\eta(\eta+3)/(1+\eta)$，常数为
$-4c\eta^2/(1+\eta)$，所以这里没有遗漏二次余项。

结合 (5)、(25)、(26)，准确得到
$$
\boxed{
\begin{aligned}
F_1={}&F_N+\frac{A_1E_0}{2}
-\frac{Bd\eta p}{1+\eta}\,\mathcal L\\
&-\frac{Bdpe}{2}
\left\{(A_w+2\mathcal W)\mathcal V
+2A_\lambda\mathcal W\right\},
\\
\mathcal L={}&(\eta+3)p+2\eta.
\end{aligned}}
\tag{28}
$$
这是在此前已付普通恢复环中的精确身份。其前因子
$Bd\eta p/(1+\eta)$ 全为已付单位；(22) 给最后两误差的真实 $N_0/P_1$ 来源。因此
$$
\boxed{\mathcal L\in I_{\rm original}+(L).}
\tag{29}
$$
无需先反 $\eta+3$。下节也完全用正幂差商，不反这个新头。

## 6. 不反新头的普通消元及一个整数常数

为减少下标，本节写 $x=\eta$，并置
$$
j=1+x,\quad e=1-x,\quad A=1+x^2,\quad h=x+3,\quad
R=hp+2x=\mathcal L.
$$
定义两个整数多项式
$$
F=3x^5+3x^4+20x^3+28x^2+33x+9,
$$
$$
G=9x^5-63x^4-28x^3-36x^2+27x+27.
\tag{30}
$$
(17)、(19) 与 $d=A/(ej)$ 给以下完整普通身份：
$$
\boxed{
F=R\{4xj(hp-2x)+2Ah^2\}-h^2Q,
}
\tag{31}
$$
$$
\boxed{
\begin{aligned}
G={}&h^3ej\,C\\
&-R\{4ej((hp)^2-2xhp+4x^2)-6Ah(hp-2x)\}.
\end{aligned}}
\tag{32}
$$
故 $F,G$ 都是原条件的普通组合，且 (31)、(32) 保留 $h=0$ 的全部厚度，没有借泛域代入 $p=-2x/h$。

令
$$
H=9x^3+11x^2+15x+9,\qquad
K=206x^2+222x-207,\qquad
J=659x+300.
$$
纯整数乘法给
$$
\boxed{3F-G=8xH,}
\tag{33}
$$
$$
\boxed{243F-(81x^2-18x+427)H=8K,}
\tag{34}
$$
$$
\boxed{21218H-(927x+134)K=729J,}
\tag{35}
$$
$$
\boxed{434281K-(135754x+84498)J=-115245567.}
\tag{36}
$$
(33) 只需已经支付的 $x=\eta$ 单位；(34)–(36) 的分母只可能是非零有理数。最后的常数严格非零，故在特征零的原单位环中返回 $1$。

这里全部系数与身份均为纸面展开。没有调用 Gröbner、resultant、gcd、因式分解或任何数学执行；也没有把模素数的空性提升成特征零结论。

## 7. 原理想、厚度及新的单位结论

由 (6)、(8)，首先把 $A_1$ 和 $r$ 的代入差回到
$P_B,N_B,E_B,L$。然后按顺序：

1. (12)、(13) 把 $S_2,R_2,V_2$ 回到真实 $E_0,E_1,E_B,E_C$；
2. (14)、(15) 支付 $\eta,\eta\pm1$ 的条件逆并恢复 $q=\eta p$；
3. (18)、(19) 把 $Q,C$ 回到完整 $E_B,P_B$；
4. (20)–(22) 把 $\mathcal W,\mathcal V$ 回到原 $F_P,F_N$；
5. (23)–(29) 把新的 $\mathcal L$ 回到完整原 $F_1$；
6. (31)–(36) 返回非零有理常数。

每一步都是普通多项式恒等式及已付单位的乘法。需要写回未代入坐标时，使用
$$
F(z)-F(z_0)=(z-z_0)\sum_{i\ge1}f_i
\sum_{j=0}^{i-1}z^{i-1-j}z_0^j
$$
的普通差商，依照上列顺序逐个变量代回即可。这个显示的有限 DAG 确定了最终原乘子；不需要另外求解任何未知 gcd 或选择几何根。

特别地，整个证明保留了 $Q$ 或 $C$ 的重根、$\eta+3=0$ 头、以及跨各恢复步骤的幂零增厚。常数 (36) 属于完整原理想加 $(L)$，所以
$$
\boxed{(I_{\rm original},a,h,L)=1.}
\tag{37}
$$
恢复原尺度后，
$$
L=2X+t,\qquad
\eta=\frac{2s}{dt},\qquad
p_{\rm 本文}=\frac{p_{\rm 原}}t.
$$
(28) 的新必要关系因而是
$$
(\eta+3)p_{\rm 原}+2\eta t=0
$$
在当前 $L=0$ 面上的真实原 $N_1$ 后果。乘回所有 $t$ 正幂后，(37) 仍是原分子环中仅用已付单位的 ordinary 返回。

最后，引用已刊完整 mean 的 $\Theta_B$ 单位及原 $J_B$ 单位，由
$$
U=\frac{(2X+t)\Theta_B}{J_B}
$$
得到
$$
\boxed{2X+t\ \text{与}\ U=A_1+2cs\ \text{均为原商单位}.}
\tag{38}
$$
此处 $U=A_1+2cs$ 是在原 $P_B,N_B,E_B$ 商中的完整恢复值，不是另一个独立参数。

本篇没有使用 $N(V)$、$P_C-k^3P_0$、$N_C-\lambda k^2P_0$ 来取代原条件。它们继续在同一点保留，所有真实物理位置、原 $U_0$ 尺度和完整最高／二阶梯度也继续保留。新结论是 (37)、(38) 的整面排除与单位；当前剩余 $a=h=0$ 图尚未由本篇关闭。
