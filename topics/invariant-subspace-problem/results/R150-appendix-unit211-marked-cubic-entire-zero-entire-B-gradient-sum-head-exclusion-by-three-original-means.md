# unit211：三个真实 mean 普通排除整个 B 梯度和头零面

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行次数为 0。** 本篇继续同一固定 K、general-trace、exact-e2、HB、整 $\Phi_R\equiv0$ 原图。设真实 B 行
$$
g_B=(p,s_g;0,l),\qquad x=\tau(g_B),\qquad
\Sigma=2p+l-2x.
$$
新增结论为
$$
\boxed{\mathcal I+(\Sigma)=(1).}
$$
所以 $\Sigma$ 在整个当前原商中为单位；并非只在 $\kappa\ne0$ 的某个 Y 图中付款。

证明只在 $\Sigma$ 商内调用前篇已完整给出的 p/l 条件逆和原 B 梯度恢复，再使用两个真实 value mean 与真实三 mean 的加权组合。所有未知多项式头均保留；最后五个显示恒等式返回常数 $26624$。本篇不宣布整个临界图为空。

这个单位给一个实际后果：三个内部 Gram 可由真实 B 行与迹唯一恢复，分母仅用新 $\Sigma$、旧 $H_g,c,d$。不需要反 p、l、$s_g$ 或 $p-l$，也不需要把 $J(Y)$ 暂作自由变量。

## 1. 同一来源、原式与条件逆

使用完整来源：

- [原 B 梯度两个仿射头的共同零面与位置覆盖](R150-appendix-unit211-marked-cubic-entire-zero-B-gradient-two-affine-heads-joint-exclusion-and-actual-position-cover.md)，完整证明 blob **e837df81f7bbcb270676d98ffec7f283eec01f28**，特别是 §2、§5–6；本篇不改该文本；
- [原 B 节点支付 rest 总均值及二次因子](R150-appendix-unit211-marked-cubic-entire-zero-original-B-node-rest-total-mean-and-quadratic-factor-units.md)，blob **8bfd42686d6fdc9b8e7b9830ab40e42fcf1e24b5**，§3–7；
- [实际 Y 混合矩、内部 Gram 与三 mean](R150-appendix-unit211-marked-cubic-entire-zero-actual-Y-mixed-moment-units-and-internal-Gram-affine-recovery.md)，canonical **edc24d85f3771ccf9ff97a903f4db20d8c9e141b**；
- [真实 Z 与完整 B 梯度特化](R150-appendix-unit211-marked-cubic-entire-zero-true-Z-self-polar-second-moment-and-B-value-twice-mean.md)，blob **4ea378b02b8e66b43c14c2886008b45602d3b34a**，§6。

原迹、Gram 与 rest 量仍为
$$
\tau=(a,d;b,c),\quad a+b+c=1,\qquad
G=\begin{pmatrix}
0&0&p&q\\
0&r&s_g&t\\
p&s_g&0&l\\
q&t&l&0
\end{pmatrix},
$$
$$
n=1-b,\quad u=\tfrac12-b,\quad w=ds_g,\quad
x=ap+w+cl,\quad s_C=aq+dt,
$$
$$
\Lambda=d^2r+2cs_C,\qquad f=\Lambda/2+bx,\qquad
H_g=2x\Sigma-p(p+2l).
\tag{1}
$$
$d,b,c,n,u,x,\rho,U_B,H_g,\Lambda$ 是同图已付单位；a 不预付。

原梯度行
$$
G_0=cq\Sigma-p\{\Lambda+2u(p-2x)\},
$$
$$
G_C=wq+(\Sigma+l-p)s_C-l\{\Lambda+2u(l-2x)\}
\tag{2}
$$
来自 4ea378 的完整四坐标梯度，含原 $U_B-2m,E_B,J_B$ 费用。前篇的第三行 $G_1$ 仍保：
$$
aG_0+G_1+cG_C=6J_B-(b+1)Q_g,\qquad Q_g=E_B+4J_B.
$$

现在在整个普通商 $\mathscr R/(\mathcal I,\Sigma)$ 中工作。前篇 §5 先由 $H_g=-p(p+2l)$ 支付 p，再用原 $J(g_C)$ 的完整 (20)–(21) 支付 l。两逆都保 ordinary 误差，不借旧 p/q 几何排除。

令
$$
\theta=2n+1=3-2b,\quad
E_l=l+\theta p/2,\quad
E_c=c(\theta+2)-u,\quad
E_w=w+up.
$$
前篇 (22)–(25) 完整证明
$$
E_l,\ E_c,\ E_w,\ \Lambda+2u^2p
\in\mathcal I+(\Sigma).
\tag{3}
$$
尤其 $E_c$ 用的是原 A1 与 C 梯度组合，不能仅从 $Q_g$ 删除一个未付的 $2n+3$ 因子。

这里立即有三个条件逆：
$$
1=\theta\left(-\frac{p}{2l}\right)+\frac{E_l}{l},
\qquad
1=(\theta+2)\frac{c}{u}-\frac{E_c}{u},
\qquad
\theta-3=-2b.
\tag{4}
$$
因此 $\theta,\theta+2,\theta-3$ 在当前 $\Sigma$ 商都是单位。这一步不反 $\theta-4$、$p-l$ 或任何消元多项式。

## 2. 真实归一矩阵及全部替换误差

以下归一仅是原单位坐标运输及整式同次性，不选平方根。令
$$
T_d=\operatorname{diag}(1,d,1,1),\qquad
\overline G=T_dGT_d/p.
$$
新迹为 $\bar\tau=(a,1;b,c)$；原算子准确满足
$$
\overline D=T_dDT_d^{-1}/p.
$$
所以 value mean 除以 $p^2$，A first-germ mean 乘 $d/p^2$。这仍是同一实际 K/列的 ordinary 运输，不是另选自由 Gram。

定义一个新的归一变量
$$
\zeta=\frac{q}{p(\theta+2)}.
$$
它没有被取逆。由 (3)：
$$
b=\frac{3-\theta}{2},\quad
n=\frac{\theta-1}{2},\quad
u=\frac{\theta-2}{2},\quad
\widehat c=\frac{u}{\theta+2},\quad
\widehat a=\frac{\theta^2}{2(\theta+2)}.
\tag{5}
$$
$a-\widehat a=-(c-\widehat c)$，且
$c-\widehat c=E_c/(\theta+2)$。

还需原 $s_C$ 的恢复，不能凭一个自由矩阵表直接代入。置
$$
x^\sharp=\frac{(4-\theta)p}{4},\quad
l^\sharp=-\theta p/2,\quad
w^\sharp=-up,\quad
\Lambda^\sharp=-2u^2p.
$$
四个差准确为
$$
x-x^\sharp=(E_l-\Sigma)/2,\quad
l-l^\sharp=E_l,\quad w-w^\sharp=E_w,\quad
\Lambda-\Lambda^\sharp=\Lambda+2u^2p.
\tag{6}
$$
在原多项式 $G_C$ 中仅作这四个替换，q 与 $s_C$ 不动，所得
$$
\boxed{
G_C^\sharp=-\frac{p(\theta+2)}2
\left\{s_C+u\theta p+\frac{2u q}{\theta+2}\right\}.
}
\tag{7}
$$
$G_C-G_C^\sharp$ 是 (6) 四差的固定有限差商组合。因此
$$
s_C-s_C^\sharp=-\frac{2G_C^\sharp}{p(\theta+2)}
\in\mathcal I+(\Sigma),\qquad
s_C^\sharp=-u\theta p-\frac{2u q}{\theta+2}.
\tag{8}
$$

为使所有后续费用完全确定，有限差商一律使用次序
$(x,l,w,\Lambda,c,s_C)$。对一个多项式 F，将前 k 个变量依序换成其显示恢复值，记为 $F^{[k]}$，则
$$
F-F^\sharp=\sum_k(z_k-z_k^\sharp)
\frac{F^{[k-1]}-F^{[k]}}{z_k-z_k^\sharp}.
\tag{9}
$$
每个商是真多项式；对此前已付单位的有限负幂用差幂身份。只有 (4) 与旧单位的分母，没有隐藏新头。

使用 $dt=s_C-aq$、$d^2r=\Lambda-2cs_C$，(3)、(6)、(8) 给实际归一矩阵
$$
\widehat G=
\begin{pmatrix}
0&0&1&(\theta+2)\zeta\\
0&4\widehat c u(\zeta-1)&-u&
-u\theta-\frac{\theta^2+2\theta-4}{2}\zeta\\
1&-u&0&-\theta/2\\
(\theta+2)\zeta&
-u\theta-\frac{\theta^2+2\theta-4}{2}\zeta&
-\theta/2&0
\end{pmatrix}.
\tag{10}
$$
$\overline G-\widehat G$ 的每一项都有刚列原误差。以后 (10) 的等式均通过 (9) 乘回这些误差；不会把 (10) 的任意解声称为实际位置解。

## 3. 两个真实 value mean

本节暂将 $\widehat a,\widehat c$ 写成 a、c；b,n,u 仍按 (5)。从 (10) 的实际 $\widehat D=\widehat G H_{\bar\tau}$ 直接得到
$$
\begin{aligned}
\widehat d_{A0}&=b+u\zeta,\\
\widehat d_{A1}&=-\frac{u}{2(\theta+2)}
\{(\theta^2-2\theta+4)\zeta+3\theta-2\},\\
\widehat d_B&=(4-\theta)/4,\\
\widehat d_C&=-n\theta/2-2u\zeta,\\
\widehat f&=(-\theta^2+\theta+4)/8.
\end{aligned}
\tag{11}
$$
这里 $\widehat d_{A1}$ 是真实 dual 一次坐标，没有删去内部 r 项。

令
$$
\widehat q=(\theta+2)\zeta,\quad
\widehat l=-\theta/2,\quad
\widehat j=-u\theta-(\theta^2+2\theta-4)\zeta/2.
$$
原 A value 行为 $(0,0;1,\widehat q)$，C 行为
$(\widehat q,\widehat j;\widehat l,0)$。所以
$$
\begin{aligned}
\widehat E_{A0}
={}&b+c\widehat q^2
-2b\widehat d_B-2c\widehat q\,\widehat d_C
-2\widehat d_{A0}^2+4\widehat f\,\widehat d_{A0},\\
\widehat E_C
={}&a\widehat q^2+2\widehat q\,\widehat j+b\widehat l^2\\
&-2\{\widehat d_{A0}(a\widehat q+\widehat j)
+\widehat d_{A1}\widehat q+b\widehat d_B\widehat l\}
-2\widehat d_C^2+4\widehat f\,\widehat d_C.
\end{aligned}
\tag{12}
$$
逐项代 (5)、(11) 得
$$
\boxed{
\widehat E_{A0}=2u A_2,\qquad
A_2=\theta\zeta^2+2u\zeta-bu,
}
$$
$$
\boxed{
\widehat E_C=-2\theta C_2,\qquad
C_2=(3\theta-4)\zeta^2+u(\theta+2)\zeta+nu.
}
\tag{13}
$$
因此 A2、C2 是完整原 $E_{A0},E_C$ 除已付单位，再加 (9) 的显示误差；不是只给必要自由参数模型。

## 4. 第三个源是原三 mean 的真实加权组合

4102/8bfd426 §7 给了未取商身份
$$
\mathcal M_\circ
=\operatorname{tr}(D_\circ^2)-4\tau_\circ(s_\circ^2)+2\Lambda^2
=aE_{A0}+dE_{A1}+cE_C-b(1+4b)E_B+8b(1-2b)J_B.
\tag{14}
$$
这是原 mean 的组合，不是在 rest 上增设另一组临界条件。

在 (10) 的归一矩阵中，三个 rest 坐标为
$$
\widehat s_A=u\zeta,\qquad
\widehat s_C=-u(\theta+2\zeta),
$$
$$
\widehat s_{A1}
=-\frac c2\{(\theta^2-2\theta+4)\zeta+2u(\theta+4)\},
\qquad \widehat\Lambda=-2u^2.
$$
完整两项可直接核为
$$
\operatorname{tr}(\widehat D_\circ^2)
=-u(\theta^2+4\theta-8)\zeta^2-4u^2\theta\zeta,
$$
$$
\tau_\circ(\widehat s_\circ^2)
=-\frac{u^2(\theta-4)^2}{2(\theta+2)}\zeta^2
+2cu^2(\theta-4)\zeta+cu^2\theta^2.
\tag{15}
$$
因此
$$
\boxed{
\widehat{\mathcal M}_\circ
=-\frac{8u}{\theta+2}M_2,\quad
M_2=2(\theta-1)^2\zeta^2
+u(\theta^2-2\theta+4)\zeta+2u^2.
}
\tag{16}
$$
M2 也由 (14)、原 $E_B,J_B$、p 的齐次因子及 (9) 普通回原。使用了三个真实 mean；没有把参数曲线上任意位置的 mean 设为零。

## 5. 完整低次 ordinary 返回：不反任何多项式头

定义
$$
D=\theta^2-4\theta+8,\quad
N=\theta^2-6\theta+6,
$$
$$
D_3=\theta^3-6\theta^2+12\theta-4,\quad
N_3=\theta^3-6\theta^2+9\theta-3,
$$
$$
J_1=D\zeta-N,\qquad J_2=D_3\zeta-N_3.
$$
直接乘法得到
$$
\boxed{
\theta C_2-(3\theta-4)A_2=uJ_1,\qquad
\theta M_2-2(\theta-1)^2A_2=uJ_2.
}
\tag{17}
$$
u 已付。因此两条线性式是原三 mean 的普通组合，尚未把 D 或 D3 取逆。

令
$$
Q_\theta=2\theta^2-7\theta+4.
$$
接着字面
$$
\boxed{
D J_2-D_3J_1=-\theta(\theta-3)Q_\theta.
}
\tag{18}
$$
只用 (4) 的 $\theta,\theta-3$，即可支付 $Q_\theta$ 为原源；不取该二次的一个根。

令
$$
d'=12-\theta,\quad n'=8-5\theta,\qquad
J'=d'\zeta-n'=2J_1-Q_\theta(\zeta-1).
$$
定义真实多项式
$$
E=\theta n'^2+(\theta-2)n'd'-bu\,d'^2.
$$
有完整差幂身份
$$
\boxed{
E=d'^2 A_2-J'\{\theta(d'\zeta+n')+(\theta-2)d'\}.
}
\tag{19}
$$
所以完全不必反演 $d'$。实际展开
$$
4E=\theta^4+91\theta^3-362\theta^2+320\theta+96.
$$
置 $L=9\theta+100$，两条最后普通恒等式为
$$
\boxed{
32E=(4\theta^2+378\theta-133)Q_\theta+13L,
}
$$
$$
\boxed{
81Q_\theta-(2L-463)L=26624.
}
\tag{20}
$$
于是 $26624$ 属于 $\mathcal I+(\Sigma)$。除固定非零有理常数并用 §1–2 的条件逆误差乘回，得到
$$
\boxed{\mathcal I+(\Sigma)=(1).}
\tag{21}
$$
保留全部幂零厚度，不以支集覆盖代替原理想。$D,D_3,d',n',\zeta$ 从未取逆。

独立局部手核只覆盖 (17)–(20) 的显示多项式恒等式；实际 Gram、迹和 mean 的来源由 §1–4 完整给定。没有执行任何数学程序。

## 6. 整个当前图中的三个内部 Gram 唯一恢复

现在 (21) 已支付 $\Sigma$，本节回到完整原图；不继续使用 $\Sigma=0$ 的任何特殊权重或 p/l 条件逆。

由原 B 节点恒等式，记
$$
R_\Lambda=\Lambda H_g-4uP_B\in\mathcal I,\qquad
\Lambda_*=\frac{4uP_B}{H_g},\qquad
\delta_\Lambda=\Lambda-\Lambda_*=R_\Lambda/H_g.
$$
$P_B$ 在这里只是同一真实 B 行的原三次：
$$
P_B=\frac{ap^3+3dp^2s_g+cl^3}{2}
-\frac{3x(ap^2+2dps_g+cl^2)}2+x^3.
$$
定义
$$
\boxed{
q_*=\frac{p\{\Lambda_*+2u(p-2x)\}}{c\Sigma},
}
$$
$$
\boxed{
s_{C*}=
\frac{cl\{\Lambda_*+2u(l-2x)\}-\Lambda_*(x-p)}
{c\Sigma},
}
$$
$$
\boxed{
t_*=(s_{C*}-aq_*)/d,\qquad
r_*=(\Lambda_*-2cs_{C*})/d^2.
}
\tag{22}
$$
这些式子不反 p、l、$s_g$、$p-l$、$\kappa$ 或实际 Y 的其它新头。

第一行由 (2) 立即给准确差
$$
\boxed{
q-q_*=\frac{G_0+p\delta_\Lambda}{c\Sigma}.
}
\tag{23}
$$
又有实际字面
$$
\tau_\circ(s_\circ g)
=\Lambda p+c\{wq+(l-p)s_C\},
$$
而原 JB 给
$$
c\{wq+(l-p)s_C\}=\Lambda(x-p)+2J_B-bQ_g.
$$
代 C 梯度，得到
$$
\boxed{
s_C-s_{C*}
=\frac{cG_C-2J_B+bQ_g+(cl-x+p)\delta_\Lambda}
{c\Sigma}.
}
\tag{24}
$$
r、t 两差分别用 (22) 的同一线性公式返回；没有遗漏 $d^2r$ 的双点项。

反向也完全普通：(23) 返回 $G_0$，(24) 与原 JB/Qg 返回 $G_C$，再用 §1 所列 $aG_0+G_1+cG_C=6J_B-(b+1)Q_g$ 返回整个 B 梯度。其它原条件仍必须保留。因此 (22) 是同一实际原图的唯一内部 Gram 恢复，不是把真实 Gram 任意参数化后取一个解。

## 7. 与真实 Y、J 和固定 K 的后续相容

令 $s_{\circ *}$ 由 (22) 的同一实际内部 kernel 给出，定义
$$
L_*=\tau_\circ(Xs_{\circ *}),\qquad
J_{\rm row}=\frac{L_*+b\mathcal T-\Lambda_*/2}{2}.
$$
它不含待选择的 J。旧精确 J 身份给
$$
\boxed{
J_{\rm geom}(Y)-J_{\rm row}
=\frac{(L-L_*)-\delta_\Lambda/2}{2}
-f\epsilon_1-e_J,
}
\tag{25}
$$
其中 $e_J=J(Y)-J_{\rm geom}(Y)$ 是已刊真实 K/除子误差；
$L-L_*$ 是 (23)–(24) 的同一线性组合。故 (25) 是新的实际位置相容式，而不是将 $J_{\rm geom}$ 当自由量。

所有剩余原 N、P、三个 mean、A² 和 K 条件都可在 (22) 代入。作为四维评估向量的二次型，完整 N 的系数对内部 Gram 线性，mean 为二次；真实节点再代入的额外费用仍保同一有限差商。因此费用由 (23)–(24) 直接给出；不需要运行任何新列或消元程序。它也不撤销此前 33 源或其它完整呈示，只提供更低的实际恢复。

同时保
$$
p=K(w_A,w_B),\quad
s_g=K(w_{A1},w_B),\quad
l=K(w_C,w_B),
$$
以及 (22) 的 q/r/t 必须等于同一 K 的实际 value/germ 配对。无穷远时同步运输 $K_M$、全部 primitive 列及 A 的 first-germ/value 项；原 $d,p$ 的归一只是 §2 的可逆代数坐标与同次缩放，不把固定数值 K 端点结论搬到一般位置。

本篇只支付 $\Sigma$ 并给 (22)、(25) 的普通恢复。没有支付独立 $\kappa$，没有删除其它原方程，没有宣布整个当前临界图已空。所有数学程序执行次数仍为 0。
