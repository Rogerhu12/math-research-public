# unit211：原 B 梯度两个仿射头的共同零面普通排除与真实位置双图覆盖

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行次数为 0。** 本篇仍在同一固定 K、general-trace、exact-e2、HB、整 $\Phi_R\equiv0$ 原图内。使用已成真实 Y 与内部 Gram 仿射恢复，原 B 完整梯度留下两个关于实际 $J(Y)$ 的仿射式。本篇证明其两个头在完整原商中生成单位理想。

核心新结论为
$$
\boxed{(1)=\mathcal I+(\kappa,\Sigma),\qquad
\kappa=2y+v-1,\quad \Sigma=2p+l-2x.}
\tag{1}
$$
这里 $Y=(y,\eta;1,v)$ 是真实零行归一，$g=g_B=(p,s_g;0,l)$，$x=\tau(g)$。$\kappa$ 与 $\Sigma$ 均未被单独取逆。共同零面上的原矩与原 N 给两个低次多项式，其普通组合返回非零有理常数 $1080288$。

随后证明两个实际仿射头的理想准确等于 $(\kappa,\Sigma)$，因此它们给整个当前临界图的两个开图。每图可由一条原梯度恢复 $J(Y)$，另一条成为显示的位置相容式。没有把其它 P/N、三个 mean、真实 A² 或固定 K 条件删掉；本篇不宣布整个当前图为空或有限。

## 1. 已刊来源、符号与旧单位

使用以下同图完整来源：

- [真实 Z 与 B 值二倍 mean](R150-appendix-unit211-marked-cubic-entire-zero-true-Z-self-polar-second-moment-and-B-value-twice-mean.md)，blob **4ea378b02b8e66b43c14c2886008b45602d3b34a**，§6(23)–(25) 的完整 B 梯度；
- [实际 Y 生成元与三矩](R150-appendix-unit211-marked-cubic-entire-zero-two-zero-value-thick-face-exclusions-and-actual-zero-row-generator.md)，blob **9352372dd6ac6d3bb409293b3b4d4c5b855fb270**，§6–7(24)–(29)；
- [实际 Y 混合矩、三个内部 Gram 仿射恢复](R150-appendix-unit211-marked-cubic-entire-zero-actual-Y-mixed-moment-units-and-internal-Gram-affine-recovery.md)，canonical **edc24d85f3771ccf9ff97a903f4db20d8c9e141b**，完整 $R_N$、三恢复误差与反向理想；
- [原 B 节点支付 rest 总均值与二次因子](R150-appendix-unit211-marked-cubic-entire-zero-original-B-node-rest-total-mean-and-quadratic-factor-units.md)，blob **8bfd42686d6fdc9b8e7b9830ab40e42fcf1e24b5**，§3–5(9)–(15)；
- [唯一原 N 与真实 J 除子](R150-appendix-unit211-marked-cubic-entire-zero-unique-original-N-J-double-root-divisor-and-three-remaining-mean-position-rows.md)，blob **6314110f8ffded624ca087f1fced6c1fbbd9ecdd**，§7(22)–(24) 的实际 $J(g_C)$ 单位。

原迹与 Gram 为
$$
\tau=(a,d;b,c),\quad a+b+c=1,\qquad
G=\begin{pmatrix}
0&0&p&q\\
0&r&s_g&t\\
p&s_g&0&l\\
q&t&l&0
\end{pmatrix}.
$$
删去 B 后写
$$
D_\circ=
\begin{pmatrix}
0&0&cq\\
dr&0&ct\\
aq+dt&dq&0
\end{pmatrix},\qquad
s_\circ=D_\circ\mathbf1_\circ,\qquad
s_C=aq+dt.
$$
置
$$
n=1-b,\quad u=\tfrac12-b,\quad
w=ds_g,\quad x=ap+w+cl,
$$
$$
\Lambda=\tau_\circ s_\circ=d^2r+2cs_C,\qquad
f=\Lambda/2+bx.
\tag{2}
$$
这里 f 是真实总 mean，不是五次截面的系数。

Y 的旧单位是
$$
y,\ v,\ \eta,\ y-1,\ v-1,\ v-y.
$$
另外 $d,b,c,n,u,x,\rho,U_B$ 都已支付。定义
$$
D_y=v-y,\quad \xi=d\eta,\quad z_3=y^2v,\quad
\sigma_1=2y+v,\quad \sigma_2=y^2+2yv,\quad
\kappa=\sigma_1-1.
$$
实际 rest 插值
$$
g=A_g\mathbf1_\circ+B_gX+C_gX^2,\qquad X=Y-e_B,
$$
$$
C_g=\frac{l-p-D_y s_g/\eta}{D_y^2},\qquad
B_g=s_g/\eta-2yC_g,\qquad
A_g=p-ys_g/\eta+y^2C_g
\tag{3}
$$
的 $C_g$ 已由真实四列行列式支付。记 $\beta_g=B_g+C_g$。

原三矩为 $\epsilon_j=\tau(Y^j)-1/2$，$j=1,2,3$，并有
$$
\epsilon_p=\epsilon_3-\sigma_1\epsilon_2+\sigma_2\epsilon_1,\qquad
u(\sigma_2-\kappa)=nz_3-\epsilon_p.
\tag{4}
$$
本篇 $\mathcal I$ 始终是完整原理想，含上述三矩的原返回、全部 P/N、活动与 confluent mean、真实 K/尺度定义、HB 与整 $\Phi_R$ 条件。所有条件逆均沿已刊普通逆回升，不用逐几何点的 radical 推断。

## 2. 完整 B 梯度的三条实际 rest 行

记
$$
\delta_m=U_B-2m,\qquad \lambda_m=2m/U_B.
$$
旧完整泛函 $\mathcal L_B=3U_BDN(g)-2mDP(g)$ 及原 Frobenius 逆给四坐标向量 $\mathcal W_B$。未取商身份是
$$
\begin{aligned}
&Dg+2(\mathbf d-f)g-2x\mathbf d-g^2+2xg\\
&\quad=\mathcal W_B-\lambda_m E_B\mathbf1
-(4\lambda_m-4)J_B\mathbf1
-\frac{\delta_m}{U_B}(g^2-2xg).
\end{aligned}
\tag{5}
$$
右侧每项有已刊原标签。因此令左侧为 $\mathcal R_B$，其所有坐标在 $\mathcal I$。

其 rest 部分准确为
$$
D_\circ g+2(g-x)s_\circ-\Lambda g-2u\,g(g-2x).
$$
定义 $G_0=(\mathcal R_B)_{A0}$、$G_C=(\mathcal R_B)_C$ 和 $G_1=d(\mathcal R_B)_{A1}$，得到
$$
\boxed{
G_0=cq\Sigma-p\{\Lambda+2u(p-2x)\},
}
$$
$$
\boxed{
G_C=wq+(\Sigma+l-p)s_C-l\{\Lambda+2u(l-2x)\},
}
$$
$$
\boxed{
G_1=d^2r(3p-2x)+c(dt)\Sigma+2cqw
-\Lambda w-4u(p-x)w.
}
\tag{6}
$$
三式都保完整真实 first-germ 来源；没有将双点分裂。

此外，设
$$
Q_g=\tau(g^2)-2x^2=E_B+4J_B.
$$
实际加权和给
$$
\boxed{aG_0+G_1+cG_C=6J_B-(b+1)Q_g.}
\tag{7}
$$
因此在原 $E_B,J_B$ 下，(6) 的 A0、C 两行与整个 B 梯度等价；A1 行不是额外自由条件。

原二次因子
$$
H_g=2(2p+l)x-(p^2+2pl)-4x^2
=2x\Sigma-p(p+2l)
\tag{8}
$$
和 $\Lambda$ 已由 8bfd426 的原节点普通身份支付。本篇不引用旧 p/q 几何排除来反 p 或 l。

## 3. 两个关于实际 J 的仿射式

这里只用一个形式符号 $\iota$ 记录已经给定的仿射函数；它不是另一个物理参数。置
$$
K_0=\frac{4u}{nz_3},\qquad
\mathcal T=\tau(Yg),
$$
$$
\Lambda(\iota)=K_0\kappa\,\iota+
\frac{u}{nz_3}\{2b(1-\kappa)\mathcal T-bz_3C_g\},
$$
$$
L(\iota)=2\iota-b\mathcal T+\Lambda(\iota)/2,\qquad
E(\iota)=
\frac{(x-A_g)\Lambda(\iota)-\beta_g L(\iota)}{C_g}.
\tag{9}
$$
使用已刊实际双点逆，定义
$$
s_C(\iota)=
\frac{E(\iota)-(2y-1)L(\iota)+y^2\Lambda(\iota)}
{cD_y^2},
$$
$$
s_A(\iota)=
\frac{L(\iota)-y\Lambda(\iota)-cD_y s_C(\iota)}{\xi},
\qquad q(\iota)=s_A(\iota)/c.
\tag{10}
$$
另外 $d^2r(\iota)=\Lambda(\iota)-2cs_C(\iota)$、
$dt(\iota)=s_C(\iota)-a q(\iota)$。

令 $\mathcal J_*=J_{\rm geom}(Y)$ 为 6314110、edc24 已给的真实 K/位置/尺度函数。edc24 的三恢复差保证
$\Lambda-\Lambda(\mathcal J_*)$、$q-q(\mathcal J_*)$、$s_C-s_C(\mathcal J_*)$ 都有完整原标签。定义
$$
\begin{aligned}
\mathfrak G_A(\iota)
&=c\Sigma q(\iota)
-p\{\Lambda(\iota)+2u(p-2x)\}
=\alpha_A\iota+\beta_A,\\
\mathfrak G_C(\iota)
&=w q(\iota)+(\Sigma+l-p)s_C(\iota)
-l\{\Lambda(\iota)+2u(l-2x)\}
=\alpha_C\iota+\beta_C.
\end{aligned}
\tag{11}
$$
这就明示了两头和两常数的全部定义；例如
$\beta_A=\mathfrak G_A(0)$、
$\alpha_A=\mathfrak G_A(1)-\mathfrak G_A(0)$，无需生成任何系数 payload。

完整回原差仅是
$$
\begin{aligned}
G_0-\mathfrak G_A(\mathcal J_*)
&=c\Sigma\{q-q(\mathcal J_*)\}
-p\{\Lambda-\Lambda(\mathcal J_*)\},\\
G_C-\mathfrak G_C(\mathcal J_*)
&=w\{q-q(\mathcal J_*)\}
+(\Sigma+l-p)\{s_C-s_C(\mathcal J_*)\}\\
&\quad-l\{\Lambda-\Lambda(\mathcal J_*)\}.
\end{aligned}
\tag{12}
$$
因此两个 $\mathfrak G(\mathcal J_*)$ 都属于完整原理想，不借新 mean，也不把 $\mathcal J_*$ 换成自由 J。

## 4. 两头理想准确等于 $(\kappa,\Sigma)$

令 $\dot D_\circ$ 为 (9)–(10) 关于形式 $\iota$ 的系数。它仍是实际同型的对称双点 kernel，三个矩分别为
$$
\dot\Lambda=K_0\kappa,\qquad
\dot L=2+K_0\kappa/2,\qquad
\dot E=\{(x-A_g)\dot\Lambda-\beta_g\dot L\}/C_g.
$$
所以 $\tau_\circ(g\dot s)=x\dot\Lambda$ 字面成立。定义
$$
\mathcal W=\dot D_\circ g+2(g-x)\dot s-\dot\Lambda\,g.
$$
其 A0、C 坐标就是 $\alpha_A,\alpha_C$，且 $\tau_\circ\mathcal W=0$。

实际 kernel 的 $p_g(T)=(T-p)^2(T-l)$ 差商恒等式，正是 8bfd426 §2 的逐 dual 块证明，给
$$
\tau_\circ(g\mathcal W)=(H_g-Q_g)\dot\Lambda.
$$
由于 $\tau_\circ\mathcal W=0$，左端也等于
$w\alpha_A+c(l-p)\alpha_C$。因此完整身份为
$$
\boxed{
w\alpha_A+c(l-p)\alpha_C=(H_g-Q_g)K_0\kappa.
}
\tag{13}
$$
特别只用已付 $K_0,H_g$ 和原 $Q_g$，即可把 $\kappa$ 普通返回两个头。

为得到反方向与 $\Sigma$，置
$$
\Omega=c\xi C_gD_y^2.
$$
它是旧单位，且 (3) 给字面
$$
\Omega=c\{\xi(l-p)-D_yw\}.
\tag{14}
$$
定义一个真实 kernel 类型的线性变分 $D^{(0)}_\circ$：
$$
q^{(0)}=\frac{2(l-p)}{\Omega},\qquad
s_C^{(0)}=-\frac{2w}{\Omega},\qquad
d^2r^{(0)}=\frac{4cw}{\Omega},\qquad
dt^{(0)}=s_C^{(0)}-a q^{(0)}.
$$
其三个矩准确为
$$
(\Lambda^{(0)},L^{(0)},E^{(0)})=(0,2,-2\beta_g/C_g).
$$
例如 $L^{(0)}=\xi\,c q^{(0)}+cD_y s_C^{(0)}=2$，直接用 (14)。

另定义 $D^{(1)}_\circ$ 为同一实际线性逆作用于矩
$$
\left(K_0,\frac{K_0}{2},
\frac{K_0\{x-A_g-\beta_g/2\}}{C_g}\right).
$$
没有除以 $\kappa$，而是字面
$$
\dot D_\circ=D^{(0)}_\circ+\kappa D^{(1)}_\circ.
$$
记 $D^{(1)}_\circ$ 对上述 $\mathcal W$ 线性算子的 A0、C 分量为 $\zeta_A,\zeta_C$。直接在 (6) 的齐次部分代入 $D^{(0)}$，得
$$
\boxed{
\alpha_A=\frac{2c(l-p)}{\Omega}\Sigma+\kappa\zeta_A,\qquad
\alpha_C=-\frac{2w}{\Omega}\Sigma+\kappa\zeta_C.
}
$$
故
$$
\boxed{
2\Sigma=\xi\alpha_A+cD_y\alpha_C
-\kappa(\xi\zeta_A+cD_y\zeta_C).
}
\tag{15}
$$
(13)、(15) 保全部 $Q_g$ 费用，普通给
$$
\boxed{
\mathcal I+(\alpha_A,\alpha_C)=\mathcal I+(\kappa,\Sigma).
}
\tag{16}
$$
这里只是理想等式，尚未假定两头中某一个为单位。下一节到第八节排除整个共同零面。

## 5. 在整个 $\Sigma=0$ 商中先支付 p、l

所有本节计算都在普通商 $\mathscr R/(\mathcal I,\Sigma)$ 中进行，并同时列出提升所需未取商误差。没有只取 reduced 支集。

由 (8) 及 $H_g$ 原单位，p 的条件逆为
$-(p+2l)/H_g$；其完整逆差是 $2x\Sigma/H_g$。随后定义
$$
e_\Lambda=\Lambda-2u(p+l)
=\frac{(cq-2up)\Sigma-G_0}{p}.
\tag{17}
$$
这里和以下的 p 逆仅在已支付的 $\Sigma$ 商使用。

令
$$
x_0=p+l/2,\quad
w_0=p-ap+(1/2-c)l,\quad
\Lambda_0=2u(p+l),
$$
$$
Q^S=Q_g-(p+l)\Sigma+\Sigma^2/2
=-ap^2-(1+2c)pl+(c-1/2)l^2.
$$
置
$$
\bar a=-\frac{1+2c}{p}+\frac{(c-1/2)l}{p^2},\qquad
e_a=a-l\bar a=-Q^S/p^2.
\tag{18}
$$
真 C 梯度的相应普通余式为
$$
F_C^S=G_C-\Sigma(s_C-q/2-2ul)+le_\Lambda
=w_0q+(l-p)(s_C-2ul).
$$
定义
$$
R_q=\bar a q-\frac{(1/2-c)q+s_C+2up-2ul}{p}.
$$
则字面
$$
\boxed{
e_q:=q-s_C-lR_q=F_C^S/p+qe_a.
}
\tag{19}
$$

现在使用旧实际 $\mathcal J_C=J(g_C)$ 单位。这个单位准确来自 6314110 §7(24)，其中同图 $H(C)$、$C-S$、真实 $r_C$ 与尺度都已付款，不是 HBx0 的某个单位。

直接按 (2) 的完整实际 D 展开 $J(g_C)$ 得
$$
\begin{aligned}
2\mathcal J_C={}&[b(p-2x)-\Lambda]s_C+\Lambda q-acq^2+bwq\\
&\quad+2buxl-b\Lambda l.
\end{aligned}
$$
以 $\Sigma,e_\Lambda$ 整理成未取商式：
$$
\begin{aligned}
2\mathcal J_C={}&np(q-s_C)-a q(bp+cq)\\
&+l\{-ns_C+[2u+b(1/2-c)]q-bul\}\\
&+b\Sigma(s_C-q/2-ul)+e_\Lambda(q-s_C-bl).
\end{aligned}
\tag{20}
$$
所以若
$$
R_J=npR_q-\bar a q(bp+cq)
-ns_C+[2u+b(1/2-c)]q-bul,
$$
准确
$$
\boxed{
\begin{aligned}
2\mathcal J_C-lR_J={}&np e_q-q(bp+cq)e_a\\
&+b\Sigma(s_C-q/2-ul)+e_\Lambda(q-s_C-bl).
\end{aligned}}
\tag{21}
$$
右端在 $\mathcal I+(\Sigma)$，而 $2\mathcal J_C$ 是旧单位。故 l 在整个 $\Sigma=0$ 商为单位，其普通逆为 $R_J/(2\mathcal J_C)$。

这不是重报旧 p/q 零面几何排除；(17)–(21) 是当前新共同头论证中的具体条件逆，保全部厚度。

## 6. $\Sigma$ 商中的三条完整恢复误差

写
$$
\theta=2n+1,\quad
E_l=l+\theta p/2,\quad
E_c=c(\theta+2)-u,\quad
E_w=w+up.
$$
8bfd426 §5(15) 给
$$
R_{15}:=(\Lambda-2ux)H_g-2un p^2l
=R_\Lambda+2u(2p+l-3x)Q_g\in\mathcal I.
$$
利用 (8)、(17)，字面
$$
\boxed{
2upl\,E_l=-R_{15}+(e_\Lambda+u\Sigma)H_g+2ulx\Sigma.
}
\tag{22}
$$
因 p、l 已按 §5 付款，$E_l\in\mathcal I+(\Sigma)$。

为保 A1 的全部误差，置 $j=dt=s_C-aq$、$h_0=\Lambda_0-2cs_C$，并定义
$$
\begin{aligned}
F_1^S={}&G_1
-\Sigma(h_0+cj-cq+up-2uw_0)\\
&-e_\Lambda(p-l-w_0+3\Sigma/2)-u\Sigma^2 .
\end{aligned}
$$
直接展开 (6) 给
$$
F_1^S=h_0(p-l)+2cqw_0-2upw_0.
$$
于是完整多项式身份
$$
\boxed{
F_1^S-2cF_C^S+2uQ^S
=3ul\{(2c-1)l-(2c+1)p\}
}
\tag{23}
$$
没有除以 $l-p$ 或 w。令右花括号为 $R_c$，则
$$
\boxed{
E_c=\frac{(2c-1)E_l-R_c}{p},\qquad
E_w=\frac{pE_c}{2}+(1/2-c)E_l-\frac{\Sigma}{2}.
}
\tag{24}
$$
故 $E_c,E_w$ 也在 $\mathcal I+(\Sigma)$。同时
$$
\boxed{\Lambda+2u^2p=e_\Lambda+2uE_l.}
\tag{25}
$$
这些恢复没有反 $\theta$、$\theta+2$ 或 a。

为了后续不省略三矩，沿 935237 记
$$
R_C=2cD_y^2(v-1)+y^2,\qquad
R_\eta=2\xi(y-1)(y-v)+yv.
$$
二者都由三个 $\epsilon_j$ 的显示线性组合得到。实际插值 (3) 与
$\tau_\circ X=u+\epsilon_1$ 给
$$
\boxed{
\mathcal T-\frac{up}{2}
=-\frac{up\kappa}{2}-\frac{pvE_c}{2}
+yE_w+cvE_l+p\epsilon_1.
}
\tag{26}
$$
以及
$$
\boxed{
\begin{aligned}
C_g+2np={}&
\frac{pu\kappa(\kappa-1)}{z_3}
+\frac{2p\epsilon_p}{z_3}
-\frac{puR_C}{2cD_y^2y^2}
+\frac{puR_\eta}{\xi D_y yv}\\
&-\frac{pE_c}{2cD_y^2}
+\frac{E_l}{D_y^2}
-\frac{E_w}{\xi D_y}.
\end{aligned}}
\tag{27}
$$
例如 (27) 先用
$C_gD_y^2=l-p-D_yw/\xi$，再以 $R_C,R_\eta$ 替换两个相应倒数，最后仅用 (4)。这里保 $\kappa$ 和 $\epsilon_p$，不提前令它们为零。

## 7. 共同面上的两个单变量原式与全部矩费用

现在加入 $\kappa=0$，仍是整个普通商。置
$$
j_y=1-y,\qquad D_0=1-3y,\qquad v_0=1-2y.
$$
$D_y=D_0+\kappa$，所以 $D_0$ 在该商中的逆由旧 $D_y^{-1}$ 支付，逆差为 $\kappa/D_y$。没有新选择根。

定义
$$
\widehat n=\frac{2-3y}{4j_y^2},\qquad
\widehat u=\widehat n-\frac12=\frac{y(1-2y)}{4j_y^2},
\qquad
\widehat c=\frac{y}{4D_0^2}.
$$
(4) 给精确差
$$
\boxed{
e_n:=n-\widehat n
=-\frac{\epsilon_p+\kappa\{u(2y-1)-ny^2\}}
{2y j_y^2}.
}
\tag{28}
$$
另一方面令
$$
K_C=2D_0^2-8yD_0+(4D_0-4y)\kappa+2\kappa^2.
$$
由
$2D_y^2(v-1)=-4yD_0^2+\kappa K_C$，得到
$$
\boxed{
e_c:=c-\widehat c
=\frac{R_C-\kappa cK_C}{-4yD_0^2}.
}
\tag{29}
$$
故 (24) 的 $E_c$ 普通返回
$$
\boxed{
F_3(y):=36y^3-36y^2+y+6
=\frac{8j_y^2D_0^2}{y}
\{E_c-(2n+3)e_c+(1-2\widehat c)e_n\}.
}
\tag{30}
$$
这给 $F_3\in\mathcal I+(\Sigma,\kappa)$，不是只在某个复根上成立。

第二式使用完整原 $N(Y)$，而不是新增 Z mean。edc24 的准确身份是
$$
4N(Y)=4\kappa J(Y)+2b(1-\kappa)\mathcal T-bz_3C_g
-\frac{nz_3}{u}\Lambda+R_N,
$$
$$
R_N=R_{\rm diag}+\frac{\epsilon_p}{u}\Lambda
+4\epsilon_1(\kappa f-2J(Y))
-4f\epsilon_1^2-2f\epsilon_2+2bE_{gE}.
\tag{31}
$$
$E_{gE}$ 是实际 $\tau[g(X^2-X)]+z_3C_g/2$ 的三矩误差；$R_{\rm diag}$ 是原对角/first-germ 费用，两者已在 edc24 全列。真实原
$N(Y)=r_{\rm row}^{-2}(F_N(Z)-\rho mU(Z)^2)$，只有旧行尺度逆。

令
$$
e_T=\mathcal T-up/2,\quad e_G=C_g+2np,\quad
e_{\Lambda,2}=\Lambda+2u^2p.
$$
由 (31) 得未取商恒等式
$$
\boxed{
\begin{aligned}
p(nz_3+bu)={}&4N(Y)-R_N-4\kappa J(Y)+bup\kappa\\
&-2b(1-\kappa)e_T+bz_3e_G
+\frac{nz_3}{u}e_{\Lambda,2}.
\end{aligned}}
\tag{32}
$$
右端全部由 (25)–(27) 及原源回到
$\mathcal I+(\Sigma,\kappa)$，p 已在 §5 条件付款。

最后 (4) 与 (28) 给
$$
\boxed{
\begin{aligned}
F_4(y)&:=12y^4-32y^3+24y^2-3y-2\\
&=-4j_y^2
\left\{\frac{nz_3+bu-\epsilon_p}{u}
+(1-2y)\kappa+e_n\right\}.
\end{aligned}}
\tag{33}
$$
特别保留 $(1-2y)\kappa$；未取商时不能把这里的项误写成 $-2y\kappa$。
所以 $F_4$ 也有同一完整原标签。

## 8. 三个显示恒等式返回普通 1

令
$$
Q_2=33y^2-40y+12,\qquad L=343y-390.
$$
纯多项式乘法给
$$
\boxed{Q_2=9F_4+(5-3y)F_3,}
$$
$$
\boxed{121F_3-(132y+28)Q_2=-L,}
$$
$$
\boxed{343^2Q_2-(33L+12020)L=1080288.}
\tag{34}
$$
因此 $1080288\in\mathcal I+(\Sigma,\kappa)$。基环含 $\mathbb Q$，除该固定非零常数即得 (1)。

这是一条明确的普通有限运算链。新用的 p、l、$D_0$ 逆均已有 §5、§7 的原 inverse-with-error；把每个有限负幂改成其显示条件逆的幂，并用
$$
1-(ri)^N=(1-ri)\sum_{k=0}^{N-1}(ri)^k
$$
返还所有误差，就得到未局部化原呈示中 (1) 的普通乘子。没有以几何点空性替代 nil 厚度，也没有反演未知多项式头。

独立局部手核仅覆盖 (34) 三条显示多项式恒等式；原来源及前面所有误差均按本篇逐式列明。没有执行数学程序。

## 9. 两个真实位置开图与较小的完整输入

由 (16)、(1)，
$$
\boxed{\mathcal I+(\alpha_A,\alpha_C)=(1).}
\tag{35}
$$
故当前实际临界概形由 $D(\alpha_A)$、$D(\alpha_C)$ 覆盖。不能把 (35) 改成任意一个单头全局为单位，也不声称在未加原方程的裸位置环上两个头已经生成 1。

在 $\alpha_A$ 图，
$$
\mathcal J_*=-\beta_A/\alpha_A
+\mathfrak G_A(\mathcal J_*)/\alpha_A.
$$
另一行的完整消去是
$$
\boxed{
\alpha_A\mathfrak G_C-\alpha_C\mathfrak G_A
=\alpha_A\beta_C-\alpha_C\beta_A.
}
\tag{36}
$$
所以该图的两原梯度等价于
$$
\alpha_A\mathcal J_*+\beta_A=0,\qquad
\alpha_A\beta_C-\alpha_C\beta_A=0.
$$
在 $\alpha_C$ 图同理，交换 A/C 两个行标签。这里的交换只交换两条原标量式，不把双点 A 换成 simple C。

将 (9)–(10) 中的 $\iota$ 取上述恢复值，即得到该图三个内部实际 Gram 的位置函数；真实 $\mathcal J_*$ 的 K 值仍必须满足第一条位置式。任何原剩余条件 $F$ 的代入误差由有限差商
$$
F(\mathcal J_*)-F(-\beta_A/\alpha_A)
=(\mathcal J_*+\beta_A/\alpha_A)
\,\operatorname{DD}_{\iota}F
$$
返回原梯度；条件分母只用该图的 $\alpha_A$ 及此前旧单位。另一图相同。

因此这是原低行给出的更小完整位置输入：两个 head 图内各保一个线性 J 值条件、一个显示相容式，和原来所有其它 P/N、三 mean、A²、ordered R/Z 与尺度条件的真实代入。没有把 33 源或完整系数条件换成仅两个必要式。

## 10. 固定 K、无穷远与准确边界

(2)–(3) 的所有量仍是同一实际列所给。例如
$p=K(w_A,w_B)$、$s_g=K(w_{A1},w_B)$、$l=K(w_C,w_B)$；
Y 是原零行除 $U_B$，其 y/v/eta 在 935237 中有真实 K 比值及 first-germ 差商。$\mathcal J_*$ 是 6314110 的实际 J 除子值，不是自由曲率。

原位置无穷远时，继续同步运输 $K_M=\operatorname{Sym}^5(M)^{\mathsf T}K\operatorname{Sym}^5(M)$、primitive 列和真实 A germ/value 项。这里的 Y/g 代数标量及 Gram/迹身份按同一原变换运输；没有把固定数值 K 的某个端点排除 Möbius 搬到一般位置，也没有遗失某个 ordered R/Z 图。

本篇新增范围仅为共同 $\kappa=\Sigma=0$ 面普通排除与两条实际 B 梯度的共同头覆盖。整个 $\Phi_R\equiv0$ 图、非整零 marked 三次、e1、所有其余支撑仍按各自原记录保留。特别保 $p-l$、$s_g$、a、$2y-1$ 的零面；没有对其中任何一个付全局逆。数学程序执行次数始终为 0。
