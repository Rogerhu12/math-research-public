# R150：三邻非零矩整图的三对相对零活动边闭面为空

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（Asia/Taipei）。

**状态：已证明。** 在 essential-four 的四个约化单位活动点及一个孤立零点的原分支中，若零点恰邻 $A,B,C$ 且 $m\ne0$，则三个闭面

$$
(G_{AB},G_{CD})=(0,0),\qquad
(G_{AC},G_{BD})=(0,0),\qquad
(G_{BC},G_{AD})=(0,0)
\tag{1}
$$

的完整原理想都是单位理想。本证明只用四个原普通节点偏导、原 $E_w$，以及已经支付的邻值差单位。没有对另外四条活动边作非零假设，没有删除半权厚度，也没有运行任何数学程序。

## 1. 原分支与已支付的单位

采用[三邻非零矩完整碰撞面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-equal-neighbor-face-is-empty.md)的同一原模型：

$$
U_A,U_B,U_C,m,a,b,c,d\ \text{为单位},\qquad U_D=0,
\qquad a+b+c+d=1.
\tag{2}
$$

其中 $U_i=K(u_i,w)$，$G_{ij}=K(u_i,u_j)$，原自配对 $G_{ii}=0$。该文结合[六次差与原插值](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-interpolation-and-sixth-power-collision.md)已经在整个原商中支付

$$
U_A-U_B,\quad U_A-U_C,\quad U_B-U_C
\quad\text{均为单位}.
\tag{3}
$$

这里使用真实的商中单位来源，不再次添加一个未证明覆盖原分支的开图。

原五列和 $K$ 不变。原普通节点偏导的来源是[完整五点梯度字典第 3 节](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)：先在十五个独立普通节点矩 $(A_i,B_i,C_i)$ 上取偏导，再代入

$$
(A_i,B_i,C_i)=
\bigl(a_i,\beta(a_i),\gamma(a_i)\bigr),\qquad
\beta(z)=z(z-\tfrac12),\quad
\gamma(z)=z(z-\tfrac12)(z-1)
\tag{4}
$$

于活动点，以及 $(A_w,B_w,C_w)=(0,0,1)$ 于零点。原 cumulant 到普通矩的三角坐标变换对角为 $(1,-2,4)$，因此以下四个普通偏导都是原完整梯度的必要条件，不是沿已受约束权关系取导。

## 2. 两对零边上的完整原势

只需处理第一对闭面

$$
G_{AB}=G_{CD}=0.
\tag{5}
$$

其余两对由交换 $A,B,C$ 得到。下文不反演另外四条边。

用 $x_A,x_B,x_C,x_D,x_w$ 表示形式节点变量；它们不是物理支撑位置。置

$$
L=G_{AC}x_A+G_{BC}x_B,\qquad
T=G_{AD}x_A+G_{BD}x_B,
$$

$$
W=U_Ax_A+U_Bx_B,\qquad u=U_C.
\tag{6}
$$

活动原二次式恰为 $x_CL+x_DT$，全部零点边恰为 $x_w(W+ux_C)$。$u$ 是旧单位，但 $L,T$ 的任一系数都不预设非零。

令 $\Lambda_{AB}$ 是两节点原矩泛函，按 (4) 取矩，并定义对线性式的对称三线性形式

$$
\mathcal P(P,Q,R)=\Lambda_{AB}(PQR),\qquad
\mu=\Lambda_{AB}(W)=aU_A+bU_B,
$$

$$
\sigma=\Lambda_{AB}(W^2)
=\mu^2-\frac12p_2,\qquad
p_2=aU_A^2+bU_B^2.
\tag{7}
$$

将零点普通矩代为 $(0,0,1)$ 后，完整势是

$$
Q_{\rm node}=
\Lambda_{\rm act}\bigl((x_CL+x_DT)^3\bigr)
+\Lambda_{\rm act}\bigl((W+ux_C)^3\bigr).
\tag{8}
$$

本处随后只对 $C,D$ 节点的独立普通矩求导，所以先代零点矩合法。保持 $A_C,B_C,C_C,A_D,B_D,C_D$ 独立，(8) 完整展开为

$$
\begin{aligned}
Q_{\rm node}={}&
C_C\mathcal P(L,L,L)
+3B_CA_D\mathcal P(L,L,T)\\
&+3A_CB_D\mathcal P(L,T,T)
+C_D\mathcal P(T,T,T)\\
&+\mathcal P(W,W,W)+3A_Cu\sigma
+3B_Cu^2\mu+C_Cu^3.
\end{aligned}
\tag{9}
$$

没有删除任一零点三次贡献，也没有用任意自由 Gram 模型替代原物理图。

## 3. 四个原普通偏导及半权差的平方零来源

取 (9) 的四个真实普通偏导，除以数值常数 $3$，最后代 (4)。记所得原方程为

$$
\begin{aligned}
J_{D,A}&=\beta(c)\mathcal P(L,L,T),\\
J_{D,B}&=c\,\mathcal P(L,T,T),\\
J_{C,A}&=\beta(d)\mathcal P(L,T,T)+u\sigma,\\
J_{C,B}&=d\,\mathcal P(L,L,T)+u^2\mu.
\end{aligned}
\tag{10}
$$

四式均为零。所用的两个三次极化量相同，方向和系数全部保留；这里不取 $c-1/2$ 或 $d-1/2$ 的逆。

第一条消去是

$$
\sigma=\frac1u
\left(J_{C,A}-\frac{\beta(d)}cJ_{D,B}\right),
\tag{11}
$$

只用旧单位 $c,u$。第二条是

$$
\beta(c)u^2\mu
=\beta(c)J_{C,B}-dJ_{D,A}.
\tag{12}
$$

令 $r=1-2c$。由于 $\beta(c)=-cr/2$，(12) 支付 $r\mu=0$，没有把半权差作为单位。

原零点 mean 是

$$
E_w=p_2+cu^2-2(\mu+cu)^2.
$$

结合 (7)，准确恒等为

$$
E_w+2\sigma=cu(ru-4\mu).
\tag{13}
$$

因此 $H:=ru-4\mu$ 也是原理想成员。接着有显示普通组合

$$
4\mu^2=u(r\mu)-\mu H,\qquad
ur^2=rH+4r\mu.
\tag{14}
$$

由 (11)–(14)，完整原商满足

$$
\boxed{\sigma=0,\qquad \mu^2=0,\qquad r^2=0,\qquad p_2=0.}
\tag{15}
$$

其中 $p_2=2\mu^2-2\sigma$。只得 $r^2=0$，没有在此把 $c$ 改成 $1/2$，也没有删除可能的 $\mu$ 一次厚度。

## 4. 已支付邻值差的平方零矛盾

两个原邻值有恒等式

$$
q_0:=bU_B(U_B-U_A)=p_2-U_A\mu.
\tag{16}
$$

这里必须使用 $p_2$；$\sigma$ 与 $p_2$ 之间的 $1/2$ 已在 (7) 中明确保留。

由 (15)，(16) 的平方给普通理想成员

$$
q_0^2=p_2^2-2U_A\mu p_2+U_A^2\mu^2=0.
\tag{17}
$$

另一方面，$b,U_B$ 是旧单位，而 $U_B-U_A$ 由 (3) 已在整个原商中成为单位。因此 $q_0^2$ 也是已付单位，(17) 直接给 $1=0$。

这证明 (5) 的完整原闭面为空。它不只排除其约化点，不需要把 $r^2$ 替成 $r$，也没有对 $L,T$ 或任一另外活动边取逆。交换 $A,B,C$，得到 (1) 的另外两面。

等价地，在完整三邻非零矩分支的原商中，三个二生成元理想满足

$$
\boxed{
(G_{AB},G_{CD})=(1),\quad
(G_{AC},G_{BD})=(1),\quad
(G_{BC},G_{AD})=(1).
}
\tag{18}
$$

(18) 来自对原闭面取商后显示的单位证书。返还未取商环时，只需把计算中由 (5) 消失的项保留为 $G_{AB},G_{CD}$ 的倍数；所以这是真普通理想结论，不是声称各个边因子都已分别可逆。

## 5. 约化复点上余下的活动图范围

本节只记录图的点集推论，不另声称最优度数的组合证书。另用已刊[原活动点无叶与连通性](R150-appendix-essential-four-unit-four-reduced-points-no-active-leaves-and-connected-Gram.md)及[原三角覆盖](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)。

必须区别活动四点子图与完整五点图：$A,B,C$ 各自已经与 $w$ 相邻，$D$ 与 $w$ 不相邻。无叶结论约束的是完整五点图中的活动顶点总度，不能把它误作活动子图中每个顶点度至少二。

由 (18)，活动子图的任意两条缺边必须相邻。若至少有三条缺边，三个两两相交的边只可能组成一颗星或一个三角：

- 缺边为星：其中心在活动子图中度为零；中心若在 $A,B,C$，完整五点图中为叶，中心若为 $D$，完整图中孤立，均被既刊结论排除。
- 缺边为含 $D$ 的三角：$D$ 仅有一个活动邻点，也没有 $w$ 边，成为完整图中的叶。
- 缺边为 $AB,AC,BC$：完整图恰为两部分 $\{D,w\}$ 与 $\{A,B,C\}$ 之间的图，因而无三角，被既刊原三角覆盖排除。

所以活动图至多缺两条边。若恰缺两条，它们的共同顶点不能是 $D$，否则 $D$ 仍为完整图中的叶。因此准确余下的活动图型只有

$$
K_4,\qquad K_4\setminus\{\text{一条边}\},\qquad
K_4\setminus\{\text{两条相邻边，共同顶点属于 }A,B,C\}.
\tag{19}
$$

第三种图没有在本篇被排除。例如缺边为 $AB,AC$ 时，$A$ 仍可能同时邻接 $D,w$，并不是完整五点图的叶。

## 6. 未付范围

本篇新增的是三对相对零活动边闭面的完整原排除、(18) 的普通单位理想及 (19) 的准确图限制。所有其他 mean、节点偏导、完整 $H$／最高多项式、原支撑位置及秩条件继续保留。

本篇没有排除 (19) 的三个剩余图型，没有处理三邻 $m=0$ 的相等值图，也没有证明一般 Hilbert 不变子空间定理。证明全为原式的有限纸面组合；没有执行新的数学计算或续接任何冻结输入。
