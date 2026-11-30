# unit211：原 J 支付 B 行值及三个真实 mean 排除整相等行值面

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序、数学 import、AST 执行次数均为 0。**

本篇始终在同一固定 K、general-trace、exact-e2、HB、整 $\Phi_R\equiv0$ 原图内。原 B 行为
$$
g_B=(p,s_g;0,l),\qquad x=\tau(g_B),\qquad
n=1-b,\quad u=\tfrac12-b .
$$
新的完整结论是
$$
\boxed{\Lambda-2ux,\quad p,\quad l,\quad l-p
\quad\text{均为当前完整原商中的单位}.}
\tag{1}
$$
这里 $\Lambda$ 是删去 B 后的实际内部总均值。首先用真实剪切基中的 $J(e_B)$ 支付 $\Lambda-2ux$，再由已刊原 B 节点伴随式支付 $p^2l$。之后才作真实 $p=d=1$ 归一，保全部普通误差，以三个实际 mean 排除整个 $l=p$ 面。

末端没有选 $z^2+1$ 的一个根，也没有反未知消元头：三条 mean 给 $z^2+1$、两个线性于 c 的式子，最后返回常数 10。所有条件逆都按显示误差回升，因此结论保留 nil 厚度。完整原 P/N、真实 K 和 A 的二重支撑一直保留；本篇不宣布整个临界图为空。

## 1. 已刊来源、原环与准确范围

使用下列完整普通来源：

- [真实 pencil 剪切及权重头](R150-appendix-unit211-marked-cubic-entire-zero-real-pencil-shear-reciprocal-coefficients-and-weight-head-units.md)，blob **08eb76e9fa76eca36be2ddeeff47796ede055e06**，特别是 §5(11)–(12) 的真实隔离 B 基向量。
- [唯一原 N、J 除子与三个剩余 mean](R150-appendix-unit211-marked-cubic-entire-zero-unique-original-N-J-double-root-divisor-and-three-remaining-mean-position-rows.md)，blob **6314110f8ffded624ca087f1fced6c1fbbd9ecdd**，§4(12) 的 $a^\sharp$ 单位与 §6(19) 的完整 J 误差。
- [原 B 节点支付 rest 总均值与二次因子](R150-appendix-unit211-marked-cubic-entire-zero-original-B-node-rest-total-mean-and-quadratic-factor-units.md)，blob **8bfd42686d6fdc9b8e7b9830ab40e42fcf1e24b5**，§3–7。
- [B 梯度两个仿射头的共同零面](R150-appendix-unit211-marked-cubic-entire-zero-B-gradient-two-affine-heads-joint-exclusion-and-actual-position-cover.md)，blob **e837df81f7bbcb270676d98ffec7f283eec01f28**，§2 的完整四坐标梯度来源。
- [三个真实 mean 排除整个梯度和头零面](R150-appendix-unit211-marked-cubic-entire-zero-entire-B-gradient-sum-head-exclusion-by-three-original-means.md)，blob **3592270c38a0a4e02689b777fb8de70a03c6e3ab**，特别是全球 $\Sigma$ 单位与 §6 的实际内部 Gram 恢复。
- [真实 Z、B 值二倍 mean 与完整梯度](R150-appendix-unit211-marked-cubic-entire-zero-true-Z-self-polar-second-moment-and-B-value-twice-mean.md)，blob **4ea378b02b8e66b43c14c2886008b45602d3b34a**。
- [完整原 N、六 Gram 和所有 mean](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，发表 blob **a5be88d5ad766175a70d02ef6157b602a98308e7**。

记完整原理想为 $\mathcal I$；其中包括真实 P/N 全系数、实际活动节点与 first-germ 的 mean、固定 K/value/germ 定义，以及上述已付普通来源。原迹、Gram 和算子为
$$
\tau=(a,d;b,c),\qquad a+b+c=1,\qquad
G=\begin{pmatrix}
0&0&p&q\\
0&r&s_g&t\\
p&s_g&0&l\\
q&t&l&0
\end{pmatrix},
$$
$$
H_\tau=\begin{pmatrix}a&d&0&0\\d&0&0&0\\0&0&b&0\\0&0&0&c\end{pmatrix},
\qquad D=GH_\tau,\qquad
\mathbf d=D\mathbf1,\qquad f=\tau(\mathbf d)/2 .
\tag{2}
$$
沿用同图已付的
$$
d,b,c,n,u,x,\rho,U_B,\Lambda,H_g,\Sigma
$$
及旧几何基的单位。a 不预付。特别地
$$
\Sigma=2p+l-2x,\qquad
H_g=2x\Sigma-p(p+2l),\qquad
f=\Lambda/2+bx.
$$
本篇不调用 $\Sigma=0$ 面中的特殊权或条件 p/l 逆；$\Sigma$ 的全球付款只来自 3592270 的完整原排除。

完整物理三次、二次及线性形式使用
$$
P(X)=\tfrac12\tau(X^3)-\tfrac32\tau(X)\tau(X^2)+\tau(X)^3,
$$
$$
N(X)=\tfrac12\tau((\mathbf d-f)X^2)
-\tau(X)\tau(\mathbf dX)+f\tau(X)^2+\tfrac14\tau(XDX),
$$
$$
J(X)=DN(\mathbf1)[X]
=\frac{\tau(\mathbf dX)-2f\tau(X)}2.
\tag{3}
$$
全单位满足 $J(\mathbf1)=0$，而 $e_B$ 是实际 B 幂等元。

## 2. 真实旧剪切基直接支付 J(eB)

这里仅准确使用既刊实际基，不引入新的自由向量。08eb §5 给
$$
v_0=\lambda_{\rm bas}\mathbf1,\qquad
v_3^*=\gamma e_B+\beta_s\mathbf1+E_v,
\tag{4}
$$
其中 $\lambda_{\rm bas},\gamma$ 是已付单位，$\beta_s$ 不取逆。
更精确地，旧实际 A²CZ 隔离尺度为 $\zeta$，并有
$$
\gamma=\zeta/w_0,\qquad
E_v=-\frac{F_V^*v_1+\ell_V(E_Q)}{w_0},\qquad
\tau_0F_V^*=-\ell_2q_{\rm pen}-\ell_V(E_U).
\tag{5}
$$
$q_{\rm pen}$ 是旧 pencil 误差，不是 (2) 的配对 q。故 $E_v$ 的全部四个物理坐标由完整原来源返回；V 始终是隔离 B 的真实中心。

631 §6(19) 在同一基中给
$$
J(v)=\frac{a^\sharp}{\lambda_{\rm bas}}(X_2-SX_3)
+\frac{\alpha_NX_1+a_2X_2+\epsilon_\eta X_3}
 {\lambda_{\rm bas}},
$$
所以准确
$$
\lambda_{\rm bas}J(v_3^*)=-a^\sharp S+\epsilon_\eta .
\tag{6}
$$
$a^\sharp,S$ 都是该篇原单位；$\epsilon_\eta$ 是其已列完整二次系数误差。S 的付款不依赖本篇配对：旧 $H_B=k-BS$ 与 k 的普通逆给
$1-i_kBS=(1-i_kk)+i_kH_B$。

由 (2)–(3) 字面
$$
J(e_B)=\frac b2(x-2f)=-\frac b2D_B,\qquad
D_B:=\Lambda-2ux .
$$
对 (4) 施 J，并用 $J(\mathbf1)=0$、(6)，得到完整未取商身份
$$
\boxed{
c_DD_B=K_J+E_J,\qquad
c_D=\frac{b\lambda_{\rm bas}\gamma}{2},\quad
K_J=a^\sharp S,\quad
E_J=-\epsilon_\eta+\lambda_{\rm bas}J(E_v).
}
\tag{7}
$$
$E_J$ 的最后一项是 (5) 四坐标误差的实际线性组合；没有把 J 或 $E_v$ 换成自由数据。
$c_D,K_J$ 都是旧单位，因此
$$
\boxed{1-\frac{c_D}{K_J}D_B=-\frac{E_J}{K_J}\in\mathcal I.}
\tag{8}
$$
这支付全球 $D_B$，与 $\Sigma=0$ 条件付款无关。

## 3. 同一原节点伴随式支付 p²l

设
$$
Q_g=\tau(g_B^2)-2x^2=E_B+4J_B,\qquad
\sigma_g=2p+l,
$$
$$
R_\Lambda=
2(2N_B-P_B)-4(\sigma_g-2x)J_B
+\{\Lambda+2b(\sigma_g-2x)\}Q_g-R_g .
\tag{9}
$$
4102 的真实 rest kernel 恒等式给
$$
R_\Lambda=\Lambda H_g-4uP_B.
$$
$R_g$ 是该篇显示的实际对角/kernel 定义误差；在 (2) 的定义环字面为零。在更大的呈示中仍按原 (6) 保留。

完整节点源准确满足
$$
2N_B-P_B=2F_{NB}-F_{PB}+\rho U_B^2(U_B-2m).
$$
故 (9) 属于 $\mathcal I$。由同一 rest 特征三次
$(T-p)^2(T-l)$，既刊普通伴随式为
$$
D_BH_g-2un p^2l=E_{15},\qquad
E_{15}=R_\Lambda+2u(\sigma_g-3x)Q_g .
\tag{10}
$$
将 (7) 乘 $H_g$，与 (10) 合成，得到
$$
\boxed{
1=p^2l\,\frac{2un c_D}{K_JH_g}
+\frac{c_DE_{15}-E_JH_g}{K_JH_g}.
}
\tag{11}
$$
所有分母均已付；第二项完整回原。因此 p 和 l 全球为单位，逆分别由 (11) 的首系数乘 $pl$ 与 $p^2$ 给出。这里不反 $p-l$、$s_g$ 或任何新头。

(7) 与 (11) 是本篇新增 ordinary 付款；没有以旧 p/q 零面几何排除替代这些原乘子。

## 4. 合法的实际归一与完整 B 梯度

现在 p 已由 (11) 支付。作
$$
T_d=\operatorname{diag}(1,d,1,1),\qquad
\overline G=T_dGT_d/p,\qquad
\bar\tau=(a,1;b,c).
\tag{12}
$$
准确 $\overline D=T_dDT_d^{-1}/p$。原 value mean 乘 $p^{-2}$，A first-germ mean 乘 $d/p^2$；$Q,U,m$ 分别按 $T_dQ/p,U/p,m/p$ 运输，完整 P/N 源乘 $p^{-3}$。不选 p 的平方根。

实际固定 K 条件仍为
$p\overline G=T_dG_{\rm physical}T_d$，且保原全部列、尺度和 first-germ/value 加项；(12) 不是自由 Gram 参数化。

下文暂省横线，写
$$
G=\begin{pmatrix}0&0&1&q\\0&r&w&t\\1&w&0&l\\q&t&l&0\end{pmatrix},
\quad
z=2x-1,\quad R_b=1-2b=2u,\quad
s=aq+t,\quad\Lambda=r+2cs,
$$
$$
x=a+w+cl,\quad
\Sigma=1+l-z,\quad H_g=l(z-1)-z^2.
\tag{13}
$$
z 只是当前 B 行 trace 的归一 scalar，绝不是原参数零点 Z 或几何中心坐标。

保完整 B 梯度来源。令 $\lambda_m=2m/U_B$，$W_B$ 为此前原两个完整梯度组合的 Frobenius 代表，则
$$
\begin{aligned}
R_B={}&Dg_B+2(\mathbf d-f)g_B-2x\mathbf d-g_B^2+2xg_B\\
={}&W_B-\lambda_m E_B\mathbf1
-(4\lambda_m-4)J_B\mathbf1
-\frac{U_B-2m}{U_B}(g_B^2-2xg_B).
\end{aligned}
\tag{14}
$$
这正是 4ea378/e837 的完整原费用。它的 A value 与 C value 坐标分别为
$$
\boxed{
G_0=cq\Sigma-\Lambda+R_bz,\qquad
G_C=wq+(2l-z)s-l\{\Lambda+R_b(l-z-1)\}.
}
\tag{15}
$$
因此 $G_0,G_C\in\mathcal I$，不是新增自由方程。原 A first-germ 行还保
$aG_0+G_1+cG_C=6J_B-(b+1)Q_g$。

## 5. 三个实际 mean 的低次完整表达式

从 (13) 的同一个真实算子直接得到
$$
\mathbf d=(b+cq,\ \Lambda-cs-acq+bw;\ x,\ s+bl),
\qquad 2f=\Lambda+2bx.
\tag{16}
$$
A value 行为 $(0,0;1,q)$，C 行为 $(q,t;l,0)$。相应真实二阶量是
$$
\tau(g_A^2)=b+cq^2,\qquad
\tau(\mathbf d g_A)=bx+cq(s+bl),
$$
$$
\tau(g_C^2)=2qs-aq^2+bl^2,\qquad
\tau(\mathbf d g_C)=\Lambda q+bwq+bs-acq^2+bxl.
\tag{17}
$$
将它们代原
$E_i=\tau(g_i^2)-2\tau(\mathbf d g_i)-2\mathbf d_i^2+4f\mathbf d_i$，
不取任何 mean 商，得到
$$
\boxed{
F_A:=E_A+2bG_0
=bR_bz+cq\{2(\Lambda-s)+(1-2c)q\},
}
$$
$$
\boxed{
F_C:=E_C+2bG_C
=-a(1-2c)q^2+2(s-q)(\Lambda-s)
-bR_b l(l-z-1).
}
\tag{18}
$$

第三源是 4102 §7 的实际三 mean 加权组合
$$
M:=\mathcal M_\circ
=aE_A+E_{A1}+cE_C-b(1+4b)E_B+8b(1-2b)J_B.
\tag{19}
$$
这不是在 rest 上另设临界条件。实际内部 kernel 给
$$
\operatorname{tr}(D_\circ^2)=4cqs-2acq^2,
$$
$$
\tau_\circ(s_\circ^2)=2cq\Lambda-ac^2q^2-2c^2qs+cs^2.
$$
因此完整
$$
\boxed{
M=2\Lambda^2-8cq\Lambda-4cs^2
+4c(1+2c)qs+2ac(2c-1)q^2.
}
\tag{20}
$$
(18)–(20) 都是原来源的 ordinary 组合；真实 A first-germ 的 $r$ 项没有被删去。

## 6. 在整个 l=1 面上的恢复，逐项保留误差

本节在 $\mathcal J=\mathcal I+(l-1)$ 中作普通推导。令
$$
\delta=l-1,\quad
b_0=(1+z^2)/2,\quad n_0=(1-z^2)/2,\quad
u_0=-z^2/2,\quad R_0=-z^2,
$$
$$
\mathcal H=-z^2+z-1,\qquad \mathcal S=2-z,\qquad
w_0=z(z+1)/2.
$$
实际 $Q_g$ 精确给
$$
\boxed{
\epsilon_b:=b-b_0=Q_g-c\delta^2,\qquad
w-w_0=\epsilon_b-c\delta,
}
$$
$$
H_g=\mathcal H+\delta(z-1),\qquad
\Sigma=\mathcal S+\delta .
\tag{21}
$$

只有以下条件逆被使用，而且误差完全明确：
$$
z^2=-R_b-2\epsilon_b,\qquad
(z-1)(z+1)=-2n-2\epsilon_b.
$$
故 $i_z=-z/R_b$、$i_{z-1}=-(z+1)/(2n)$ 满足
$$
1-zi_z=-2\epsilon_b/R_b,\qquad
1-(z-1)i_{z-1}=-\epsilon_b/n.
\tag{22}
$$
旧 $H_g,\Sigma$ 的逆分别给 $\mathcal H,\mathcal S$ 的逆，误差追加
$\delta(z-1)i_{H_g}$ 和 $\delta i_\Sigma$。
$z+1=2x$ 本来就是旧单位。没有取逆 $z^2+1$、$1+7z$ 或 c 的任何新多项式。

定义
$$
P_0=-z^2x/2,\qquad
\Lambda_0=\frac{z^4x}{\mathcal H},\qquad
\omega=\frac{z^3(z-1)}{2\mathcal H},
$$
$$
q_0=\omega/c,\qquad
\alpha=\frac{z(z+1)}{2\mathcal S},\qquad
\beta=\frac{z(z+1)}{z-1},\qquad
s_0=\omega(1-\alpha/c).
\tag{23}
$$
$\omega$ 只用 (22) 和旧单位而为条件单位；$\alpha,\beta$ 从不取逆。
字面 $\Lambda_0=\omega\beta$、$\omega\mathcal S=\Lambda_0+z^3$。

以下不是只在面上给一个模型，而是实际恢复差。由旧特征三次式
$2P_B=xH_g+nl+(2+l-3x)Q_g$ 得
$$
\delta_P:=P_B-P_0
=\frac{\{x(z-1)+n\}\delta-\epsilon_b+(2+l-3x)Q_g}{2}.
$$
进而
$$
\boxed{
\delta_\Lambda:=\Lambda-\Lambda_0
=\frac{R_\Lambda-4\epsilon_bP_B+4u_0\delta_P
-\Lambda(z-1)\delta}{\mathcal H},
}
$$
$$
\boxed{
\delta_q:=q-q_0
=\frac{G_0+\delta_\Lambda+2z\epsilon_b-cq\delta}
 {c\mathcal S},
}
$$
$$
\boxed{
\delta_s:=s-s_0
=\frac{G_C-(w-w_0)q-w_0\delta_q+\delta_\Lambda
+2z\epsilon_b-\delta\{2s-\Lambda-R_b(l-z)\}}
 {\mathcal S}.
}
\tag{24}
$$
这些式子由 (9)、(15)、(21) 直接展开；每个右端都属于 $\mathcal J$ 的已显示普通局部化。

若需恢复全部内部 Gram，令 $a_0=n_0-c$，
$r_0=\Lambda_0-2cs_0$、$t_0=s_0-a_0q_0$。准确
$$
r-r_0=\delta_\Lambda-2c\delta_s,\qquad
t-t_0=\delta_s-a\delta_q+\epsilon_bq_0.
\tag{25}
$$
这保留原 r/t 的全部费用。

## 7. 固定有限差商回原，不把恢复表当自由数据

对 (18)、(20) 的三个实际多项式，固定替换顺序
$$
(b,l,\Lambda,q,s)\longmapsto(b_0,1,\Lambda_0,q_0,s_0);
\quad a=1-b-c
$$
始终按定义消去，z、c 不变。若 $F^{[j]}$ 表示前 j 项已替换，则
$$
F-\widehat F
=\sum_j(X_j-X_j^*)\,\operatorname{DD}_jF,\qquad
\operatorname{DD}_jF=
\frac{F^{[j-1]}-F^{[j]}}{X_j-X_j^*}.
\tag{26}
$$
这是多项式差商；单项式的商固定为
$\sum_{r=0}^{m-1}X^{m-1-r}(X^*)^r$，没有除一个未知差。
费用 $X_j-X_j^*$ 全部由 (21)、(24) 返回。故
$\widehat F_A,\widehat F_C,\widehat M\in\mathcal J$。

在该恢复值上两个 $G_0,G_C$ 字面为零，所以把前两式记为
$\widehat E_A,\widehat E_C$ 不会丢掉原梯度费用。置
$$
A_0=b_0R_0z+2\omega\Lambda_0-4\omega^2,
$$
$$
\mathfrak A=\alpha+1+n_0-(\alpha+1)\beta,\qquad
\mathfrak B=2\alpha(\alpha+1)+n_0.
$$
直接代 (18)、(20)，得到
$$
\boxed{\widehat E_A=A_0+(1+2\alpha)\omega^2/c,}
$$
$$
\boxed{\widehat E_C-\widehat E_A
=\frac{\omega^2}{c^2}(2c\mathfrak A-\mathfrak B),}
$$
$$
\boxed{\widehat M
=2\omega^2\{\beta^2-4\beta+3+2n_0-\mathfrak B/c\}.}
\tag{27}
$$
这些是同一真实 Gram 的三 mean 替换值，不是另设三个方程。

消去 $\mathfrak B$ 后的完整组合为
$$
\widehat M-2c(\widehat E_C-\widehat E_A)
=2\omega^2(\beta-1)(\beta+2\alpha-1).
$$
而
$$
\beta-1=\frac{z^2+1}{z-1},\qquad
\beta+2\alpha-1=-\frac{2\mathcal H}{(z-1)\mathcal S}.
$$
于是整二次
$$
\boxed{
F:=z^2+1
=-\frac{\mathcal H\mathcal S}{z^6}
\{\widehat M-2c(\widehat E_C-\widehat E_A)\}
\in\mathcal J.
}
\tag{28}
$$
没有选择复根或删去二次的增厚。

## 8. 两个保留头的 mean 返回与常数 10

定义真实多项式
$$
M_0=\mathcal H^2+z^2,\qquad P_z=z^3+2z^2-2z+3.
$$
(27) 的两条正乘恒等式为
$$
\boxed{
A_{\rm pol}:=\frac{4c\mathcal H^2\mathcal S}{z^3}\widehat E_A
=-2c\mathcal S M_0+z^3(z-1)^2(z^2+2),
}
$$
$$
\boxed{
B_{\rm pol}:=-\frac{c^2\mathcal S^2(z-1)}{2\omega^2}
(\widehat E_C-\widehat E_A)
=cP_z\mathcal S+(z-1)(z^3+1).
}
\tag{29}
$$
这里 $M_0,P_z$ 没有取逆。第二个系数也可字面写成
$-2c^2\mathcal H^2\mathcal S^2/[z^6(z-1)]$，只用已显示条件逆。

置
$$
A_1=2c\mathcal S-1,\qquad
B_1=c(1+7z)-2z.
$$
固定普通余商为
$$
M_0+2=F(F-2z+2),
$$
$$
A_F=-2c\mathcal S(F-2z+2)+2-z-2z^2F+zF^2,\qquad
B_F=c(7-z^2)+z^2-z-1.
$$
逐项乘法准确给
$$
\boxed{
A_{\rm pol}=2A_1+FA_F,\qquad
B_{\rm pol}=-B_1+FB_F.
}
\tag{30}
$$
故 $A_1,B_1$ 也由原三 mean 返回；并未倒 $1+7z$ 或 $\mathcal S$ 以外的新线性头。

最后两条完整普通恒等式是
$$
\boxed{z+3=4F-2\mathcal S B_1+(1+7z)A_1,}
$$
$$
\boxed{10=F-(z-3)(z+3).}
\tag{31}
$$
因此在保 (24)、(26) 的全部原费用后，常数 10 已由实际三 mean 返回。

## 9. 条件逆的有限 ordinary 回升与整个厚面

为避免仅写“局部化后为空”，这里给固定有限回升。记
$$
U=z(z-1)\mathcal H\mathcal S .
$$
(22) 及旧 $H_g,\Sigma$ 的逆误差给一个明确 $i_U$：
取四个显示逆的乘积，用固定次序
$(z,z-1,\mathcal H,\mathcal S)$ 的乘积差商，即得
$1-i_UU\in\mathcal J$。

(21)–(31) 的分母可统一清除，无需求一个未知次数：

- $\Lambda_0,q_0,s_0$ 的分母均整除旧单位乘 U；
- $\delta_\Lambda,\delta_q,\delta_s$ 的各原源乘子的分母均整除旧单位乘 $U^2$；
- (18)、(20) 在替换变量中次数至多 4，故 (26) 的差商次数至多 3；因此三条 hatted mean 的原返回乘子分母整除旧单位乘 $U^5$；
- (28)、(29) 的额外分母最多是 $z^6(z-1)$，所以 (28)–(31) 全部原返回乘子的分母整除旧单位乘 $U^{11}$。

因此固定正乘 $U^{12}$ 已足够。把 (31) 除有理常数 10，并按 (9)、(14)–(26) 的固定 DAG 逐层代回，得到
$$
U^{12}\in\mathcal J
$$
的完整普通乘子；所有旧单位的逆费用沿引用的原证书保留。最后字面
$$
\boxed{
1=(1-i_UU)\sum_{j=0}^{11}(i_UU)^j+i_U^{12}U^{12}
}
\tag{32}
$$
回到未对 U 局部化的原环。因而
$$
\boxed{\mathcal I+(l-1)=(1)}
\tag{33}
$$
在归一图完整成立。恢复 (12) 后 $l_{\rm norm}-1=(l_{\rm old}-p_{\rm old})/p_{\rm old}$，p 已由 (11) 全球支付，所以
$$
\boxed{\mathcal I+(l-p)=(1)}
$$
是原物理图的 ordinary 身份。没有以支集空性替代全厚度，也没有拆成若干 reduced 分支。

## 10. 回到整图后的真实较低参数接口

本节只给由新单位可使用的实际恢复，不宣布余图为空。回到整个 $p=1$ 图，置 $h=l-1$。现在 h 为全图单位；保原 $Q_g$ 有
$$
\boxed{
2Q_g=-R_b+2ch^2-z^2,\qquad
w-\{z(z+1)/2-clh\}=Q_g.
}
\tag{34}
$$
因此可在完整原模型中消去一个权变量，例如
$$
c_*=\frac{z^2+R_b}{2h^2},\qquad
c-c_*=\frac{Q_g}{h^2}.
\tag{35}
$$
这保留所有 $Q_g$ 误差，不从 $l=p$ 面迁特殊权。z 在全图并未付款；(22) 的 z 逆仅用于已排除的那个厚面。

保同一实际
$$
H_g=l(z-1)-z^2,\qquad\Sigma=l+1-z,\qquad
V=l(z^2+R_b)-z^2(z+1).
$$
原特征三次准确给
$$
4P_B-V=2(l+2-3x)Q_g.
$$
所以 V 由真实 $P_B=-\rho U_B^3+F_{PB}$ 支付。又
$$
\Lambda-\frac{R_bV}{2H_g}
=\frac{R_\Lambda+R_b(l+2-3x)Q_g}{H_g}.
\tag{36}
$$
q、s、r、t 继续按 3592270 §6 的完整 (22)–(24) 返回；此处不反 q、$s_g$ 或任何新参数头。

故可以用实际 $(b,z,l)$ 保留一个较低的 shape 输入；原 p、d 尺度、全部剩余 P/N、三个 mean、真实 $J_{\rm geom}$、A² 与固定 K 配对仍必须同时满足。所有配对仍是同一组实际列的 K 值；这不是自由三参数族的整闭或有限性结论。

## 11. 去重、无穷远与结论边界

定向查阅旧
[R150-appendix-essential-four-unit-two-plus-one-plus-one-equal-base-pairings-complete-exclusion.md](R150-appendix-essential-four-unit-two-plus-one-plus-one-equal-base-pairings-complete-exclusion.md)，当前 blob **25b3edb52b70c5e271105d12550761c4d182fd3f**，
其相等面是 $G_{AB}=G_{AC}$，即当前 p=q，并非本篇 $G_{BC}=G_{AB}$ 的 l=p。

旧 HBx0 的 q0 稿，blob **671832adf19e39cc920a992dbfcfc94c7e70fba2**，§2 的 l−p 付款只在 x=0 面。该面已闭，不能迁到当前 x 单位图。本篇以 (7)、(18)–(32) 给同一 general-trace/整 $\Phi_R$ 图的完整普通来源。

(4)–(7) 的旧基已经保原固定 K、真实隔离 B 中心、primitive 代表和 A first-germ/value 加项。任一既刊合法坐标图中都按同一实际 $K_M$ 和 $\mathrm{Sym}^5$ 运输；(2)–(36) 是物理代数身份，因此保所有真实无穷远支撑，不把某个常数 Möbius 图当成全部位置。新归一 (12) 只用已付 p,d，不挑根。

新增结论准确为 (1)，以及保全部原误差的实际归一、三 mean 和 (34)–(36) 余图接口。非整零 marked 三次、e1 和其它支撑类型不在本篇新增范围；整个当前临界图仍须继续联立剩余原条件。没有运行数学程序。

