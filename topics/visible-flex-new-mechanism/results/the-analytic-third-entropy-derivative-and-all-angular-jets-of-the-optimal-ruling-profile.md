# 从真实熵的三阶标量导数恢复端斜率的二阶纵导和整肩二形

**可信度：已证明的解析恒等式与条件构造；浮点端值不自动成为连续区间证书。**

沿用[真实横截面可达性和开领定理](optimal-planar-ruling-curvature-and-a-logarithmic-open-collar-for-the-genuine-shoulders.md)的 $e=\pm1,\ i,w,d,\ t,\ Z(s)$。本节说明如何完成光滑曲率受限候选的实际微分，不以存档 192 个角站的有限差分代替原曲面的 $s$ 导数。

## 端点读取和一个新的三阶查询

记 $X_o(s)=\gamma+ew B+ZN$，$X_s,X_{ss}$ 为外端曲线在物理坐标的两个导数。它们可从已存第一次环境映射 $\Phi$ 的 $D\Phi,D^2\Phi$ 和变形后 jets 解回：$X_s=D\Phi^{-1}Y_s$，$X_{ss}=D\Phi^{-1}(Y_{ss}-D^2\Phi[X_s,X_s])$。这里 $D\Phi^{-1}$ 表示原位置的 Jacobian 矩阵之逆。混合与横向导数同理。对 $B'=-N,\ N'=-\kappa T+B$ 的真实框，有
$$
 Z_s=X_s\cdot N+ew,\quad Z_{ss}=X_{ss}\cdot N-\kappa+(1+\kappa^2)Z,\quad
 v_s=e(X_{su}\cdot N+1),\quad v=e\,z_{o,u}.
$$
内外主曲率和外端平面曲率 $z_{o,uu}/(1+v^2)^{3/2}$ 也只需这六个旧二阶 jet。

为算 $v_{ss}$，需解析熵势 $S_\tau$ 在**已知外端位置**的三阶导。设 $a$ 为满足 $a+\mu=2x$ 的唯一熵对偶点，$p_j\propto\exp[(a\cdot c_j-d_j)/\tau]$，$\mu=\sum p_jc_j$，$d_j=|c_j|^2/2-q_j^2$。置 $C=\sum p_j(c_j-\mu)(c_j-\mu)^T$、$J=I+C/\tau$。则在已知物理位置 $x$，
$$
 g=\nabla S_\tau=2(a-x),\qquad D^2 S_\tau=4J^{-1}-2I,
$$
$$
 D^3 S_\tau[A,B,D]=-{8\over\tau^2}\sum_jp_j
 \big((c_j-\mu)\cdot J^{-1} A\big)
 \big((c_j-\mu)\cdot J^{-1} B\big)
 \big((c_j-\mu)\cdot J^{-1} D\big).
$$
因为 $D_xa=2J^{-1}$，且 $\partial_a C[h]=\sum_jp_j(c_j-\mu)(c_j-\mu)^T ((c_j-\mu)\cdot h)/\tau$，对 Hessian 的逆矩阵求导即得。无需用相邻角站估计 $D^3 S_\tau$。若对偶点尚未存档，在该**固定 x**解新的对偶查询即可；这是为新三次导做的科学工作，不是重做旧表面投影。有限精度计算应核全 site 归一概率和对偶残差；$\tau^{-2}$ 放大的误差要单独包围，方能称严格导数证书。

对 $V=B$ 或 $V=N$ 写 $G_V=g(X_o)\cdot V$，令 $W=X_s,\ W_2=X_{ss}$。沿真实外端
$$
 (G_V)'=D^2S_\tau[W,V]+g\cdot V',\quad
 (G_V)''=D^3S_\tau[W,W,V]+D^2S_\tau[W_2,V]+2D^2S_\tau[W,V']+g\cdot V''.
$$
其中 $B''=-N',\ N''=-\kappa' T-(1+\kappa^2)N$，$\kappa'$ 由已证 Hermite 根和每站所属的原三次多项式直接求值，不必再积分 Frenet ODE。取 $h=z_{o,u}$，则
$$
 h=-G_B/G_N,\quad h_s=-((G_B)'+h(G_N)')/G_N,\quad
 h_{ss}=-((G_B)''+2h_s(G_N)'+h(G_N)'')/G_N .
$$
真实管给 $G_N>0$。因此 $v_{ss}=e h_{ss}$，端变量 $b=v/\sqrt{1+v^2}$ 的导数是
$$
 b_s={v_s\over(1+v^2)^{3/2}},\qquad
 b_{ss}={v_{ss}\over(1+v^2)^{3/2}}-
              {3v v_s^2\over(1+v^2)^{5/2}} .
$$
剩余角站数据仅由真正的 $\kappa'$、旧端 jets 和该一次新对偶查询决定。在恢复的近似物理点上运算仍是浮点读数；严格连续结论需同时恢复真端位置的有向误差。

## 标量选择的全部导数

固定具有统一严格余量的平面预算 $k$，用前文的光滑上下曲线 $q_\pm^\eta(t;b)$ 写
$$
 q(t;b,\lambda)=(1-\lambda)q_-^\eta+\lambda q_+^\eta,\qquad
 I(t;b,\lambda)=\int_0^t G(q(\xi;b,\lambda))d\xi,\qquad G(q)={q\over\sqrt{1-q^2}} .
$$
对 $A,D\in\{b,\lambda\}$，积分的参数导可在固定物理区间下直接计算：
$$
 I_A=\int G' q_A,\qquad I_{AD}=\int(G''q_Aq_D+G'q_{AD}),
$$
其中 $G'=(1-q^2)^{-3/2}$、$G''=3q(1-q^2)^{-5/2}$。给定 $I(d;b,\lambda)=Z$ 且 $I_\lambda>0$，下式的 $I$ 系数均在 $t=d$ 取值：
$$
 \lambda_s=(Z_s-I_b b_s)/I_\lambda,\qquad
 \lambda_{ss}=(Z_{ss}-I_b b_{ss}-I_{bb}b_s^2-2I_{b\lambda}b_s\lambda_s-I_{\lambda\lambda}\lambda_s^2)/I_\lambda .
$$
完整新高度为 $z=I(t;b(s),\lambda(s))$。在每个内站以该 $t$ 的积分重用上述系数，有
$$
 z_s=I_b b_s+I_\lambda\lambda_s,\quad
 z_{ss}=I_b b_{ss}+I_\lambda\lambda_{ss}+I_{bb}b_s^2+
                2I_{b\lambda}b_s\lambda_s+I_{\lambda\lambda}\lambda_s^2 ,
$$
$$
 z_t=G(q),\qquad z_{tt}=G'(q)q_t,\qquad z_{st}=G'(q)(q_b b_s+q_\lambda\lambda_s).
$$
回到实际坐标时 $z_u=e z_t,\ z_{su}=e z_{st},\ z_{uu}=z_{tt}$。配合真实 $s,u$ 框的两导即可得到 $Y_s,Y_u,Y_{ss},Y_{su},Y_{uu}$ 和完整 $\mathrm{II}$；近缝使用前文对数开领的完整乘法法则。由此可以在原保护带和原安全解析外皮之间生成真正不同的封闭肩，独立检验两主值、正常弦和新调和势。若原端较强的平面预算在某处不可行，本构造不宣称覆盖该处；若端谱已超所求预算，固定该缝的共同厚度则还须换端。本文未启动新调和求解。
