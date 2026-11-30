# R1513　第二个完整 Cartier 正块、两条原 Gaussian 行与唯一规范的 Lamé 原函数

令 $p=6k-1\equiv11\bmod12,\ p>37,\ N=k-1,\ a=2k,\ n=a-1,\ m=3k-1,\ B=b^3,\ X=1-B,\ \theta=B\partial_B$。以下在 $\mathbf F_p$ 上写多项式。原首一 Jacobi $P$ 的次数为 $N$，$P(1-B)=-P(B),\ A_1=P(1)=-P(0)$。在原 Fermat 曲线取 $s^3=X,\ U=\gamma bs,\ V=v(2B-1),\ v^2=-108,\gamma^3=-4v^2,\ \kappa=\gamma/(2v)$。在其商 $E_0:V^2=U^3+v^2$ 取 $\omega=dU/(2V),\ D=d/\omega$，故 $Db=-s^2/\kappa,\ Ds=b^2/\kappa$。原 Hasse $h=bsP$ 满足 $(D^2+U/4)h=0$。$T_A$ 是原正 CM 线首项 $-B^N$ 的多项式，$\Phi_{T_A}=w(X),\ w'(X)=-X^aP(1-X)^2/3,\ w(0)=0$。保留 R1259、R1262 的 $G$ 和相对 Cartier 规范。用 $P_0=P(0),\ K_\beta=\beta(1-\beta)P'(\beta)$。R1512.6 给 $T_ZP_b=1\bmod BP,\ T_Z(\beta)=1/K_\beta,\ T_Z(0)=3/P_0$；包含额外标记 $B=0$。

## 一、高输入的完整正块

在 $I:u_I^m=X^k bP$ 上对每个 $\deg R\le N$ 取原微分 $\beta_{b^2P R}=u_I b R\,db/X$。各 $X=0$ 点有 ${\rm ord}(u_I,X,db)=(k,m,m-1)$，其余有限点也正则。在每个无穷分支 $u_I/b^2$ 是 $b^{-3}$ 的单位幂级数，常数记为 $\varepsilon$。这里 $m$ 为奇数且 $2m$ 是右端最高 $b$-次；原几何标记取相应 $m$ 次根。微分的 Laurent 次数皆为 $-2\bmod3$，最高极阶 $3\deg R+2\le m<p$。因此其 Cartier 像在无穷正则，包括达界的 $R$。

记像的正块为 $V_h(R)$。与 R1262 同一 $u_I^p=u_I X^a(bP)^2$ 取系数（$dB=3b^2db$）给
$$
 V_h(R)=\sum_{j=0}^N[B^{pj}]\{R X^{2a-2}P^{p-2}\}B^j,\qquad
 V_h(R)\frac{dB'}{B'P(B')}={\cal C}_{\rm rel}\!\left(
 \frac{R X^{2a-2}}{B P^2}\,dB\right).                         \tag{1}
$$
最高次数至多 $pN+m<p(N+1)$。相对 $B'$ 读法也可直接把右侧的 $P(B)^p$ 提出，且 $\mathcal C(B^{pj-1}dB)=B'^{j-1}dB'$。在 $\beta$ 内部根，$P$ 的 Jacobi 方程给
$$
 (X^{2a-2}/B)'/(X^{2a-2}/B)-P''/P'=a/B .
$$
双极处右侧原残数因此恰为 $X_\beta^{2a}((\theta+a)R)(\beta)/K_\beta^2$。相对 Cartier 将 $r_\alpha dB/(B-\alpha)$ 送到 $r_\alpha dB'/(B'-\alpha^p)$，二阶纯极项是 exact。各根属 $\mathbf F_{p^2}$，$X_\beta^a,K_\beta^2\in\mathbf F_p^\times$（R1258、R1478）。在点 $\beta$ 乘回 $\beta P'(\beta)$ 后，原输入来自 $\alpha=\beta^p$。在 0 比较简单极则得 $V_h(R)(0)=R(0)/P_0$。故
$$
 \boxed{\,V_h(R)=\operatorname{rem}_{BP}
   \big[X^{2a-1}T_Z\,((\theta+a)R)^p\big]\,}.                  \tag{2}
$$
在 0，$3a=1$ 验证同一式。算子 $\theta+a$ 在 $0,\ldots,N$ 全部对角单位；有限 étale $\mathbf F_p$-代数 $\mathbf F_p[B]/(BP)$ 的 Frobenius 可逆，另外两个乘子也为单位。由此 (1) 确为到全正块的同构。

## 二、回到原低负输入与无穷的整个泛函

对给定 $R$ 有唯一 $\deg H<N,\ \deg D_R\le N$ 满足
$$
 D_R=PR-3B\{XP H'+aP H-2X P'H\}.                              \tag{3}
$$
用 $H=B^j$ 的最高项消去 $PR$ 的 $B^{N+j+1}$ 项，括号连同 $3B$ 的系数 $3(a+2N-j)$ 于 $0\le j<N$ 全非零。对 $u_I b^2H$ 微分，利用 $m^{-1}=-2$ 得
$d(u_I b^2H)=\beta_{b^2(PR-D_R)}$，故 $V_h(R)=\widetilde B(D_R)$。低负输入扩充到 $N$ 时 R1262 的真实余核为
$$
 d_R=[B^N]D_R=-G(T_A,V_h(R))/(6m^2)
  =-3[B^N]\operatorname{rem}_{BP}\{((\theta+a)R) T_A\}.          \tag{4}
$$
核末式：R1259.5 的 $G/(6m^2)$ 是 0 处的值的积，加内部的 $3\sum\epsilon_\beta X_\beta^a V_h(R)(\beta)T_A(\beta)^p$，$\epsilon_\beta=K_\beta^{p-1}$。代 (2)，以 $X^{3a-1}=X^p$ 和 $\epsilon_\beta/K_\beta=1/K_\beta^p$，各内部项是 $3[X_\beta ((\theta+a)R)(\beta)T_A(\beta)/K_\beta]^p$。全根合求和可撤 Frobenius。附加 0 处恰 $3((\theta+a)R)(0)T_A(0)/P_0$。这正是首一 $BP$ 上 Lagrange 插值的最高次系数乘 3。特别 $R=1$ 有 $D_R=P,\ d_R=1$。读 $B^{-1}$ 留数，(4) 又给
$$
 J(t)=-3T_A(1/t)/P(1/t),\qquad d_{B^i}=(i+a)[t^i]J(t)
 \quad (0\le i\le N).                                            \tag{5}
$$

无穷帧也可直接从 (3) 给无 $T_A$ 的真实有限全部读数。令 $\widehat P=t^N P(1/t),\ f_c=(1-t)^k\widehat P$，常项均为 1。在无穷 $t=b^{-3}$ 有 $u_I/b^2=\varepsilon f_c^{-2}\bmod t^{N+1}$，因为右端开根的指数 $1/m=-2$ 在所取有限精度内成立。更准确地写 $u_I/b^2=\varepsilon g_c(t)$，则 $g_c=f_c^{-2}+O(t^{N+1})$。原 exact 式严格变为
$$
 d\{t^{-4/3}g_c H(1/t)\}
 =\frac{t^{-4/3}g_c}{3(1-t)}\{R(1/t)-D_R(1/t)/P(1/t)\}\,dt .
$$
右侧括号的低端最低 $-N$，$D_R/P=d_R+O(t)$。在 $t^{i-4/3}dt,\ -N\le i\le0$ 积分给分母 $i-1/3$，这些全部为单位；若低于该段的原函数有导数零的单项，其指数须为 $p$ 的倍数，但 $t^{-4/3}g_c H$ 在所用低端 $t^{-(N-1)-4/3}$ 到 $t^{-1/3}$ 没有该有界歧义。乘回 $g_c^{-1}$ 并读 $H(1/t)$ 的 $t^1$ 槽为零，得到
$$
 D_c(t)=\sum_{j=0}^N\frac{[t^j]f_c^2}{3j+1}\,t^j,\qquad
 d_{B^i}=[t^i]\frac{D_c}{(1-t)f_c^2}\quad(0\le i\le N).        \tag{6}
$$
具体地令积分中的 $i=-j$；需乘的系数是 $[t^j]g_c^{-1}$，分母 $-3j-1$，而 $D_R/P$ 的常项贡献 $+d_R$。所有截断误差只从 $t^1$ 及以上的被积系数起。

## 三、真实标记的强迫 Lamé 解及全部常数

由 R1483、R1484，$f_c$ 在 $t=0$ 的本有限段给出以常项 1 规范的物理周期
$$
 F(t)=(1-t)^{-1/6}{}_2F_1(1/6,1/2;1;t).
$$
在特征零形式邻域 $x^3=t$，(5–6) 的相同两次积分构造唯一 $Y_F=3x+O(x^4)$ 的 $x\mathbf Q[[t]]$ 解
$$
 \partial_t\!\left[t(1-t)F^2\partial_tY_F\right]
     =t^{-2/3}F^2/3 .
$$
于是 $\{\partial_t t(1-t)\partial_t+(8t-9)/(36(1-t))\}(FY_F)
=t^{-2/3}F/3$。其 $Y_F/x$ 到 $N$ 的约化正是 (5)。在同一物理标记 $t=1/B,\ x=1/b,\ g=\sqrt{s}/b,\ g^6=X/B^2$，R1486 的周期帧是 $gF$。因 $(Dt)^2/[t(1-t)]=9Ut$，其共轭方程的真实右端为 $3\gamma s\,gF$。等价地这是势 $\gamma s(b-12\nu)/4$ 在 $\nu=0$ 的一次响应；此处没有改变原标记。约化后 $gf_c=g^p h$（$k$ 偶，$t=1/B$），所除的正是该 $p$ 次帧。

有限域上存在全局规范解，公式为
$$
 Y=xJ(t)=-3T_A/(bP),\qquad
 Z_{\rm can}=-\kappa X^aT_A/h=-\kappa s^p T_A/(bP),\qquad
 D Z_{\rm can}= w(X)/h^2 .                                      \tag{7}
$$
确切导数来自 $D b=-s^2/\kappa,\ \Phi_{T_A}=X^{a+1}((bP)\partial_b T_A-T_A\partial_b(bP))$，取 $p+4=3(a+1)$。且 $Y=(6v/\gamma)s^{-p} Z_{\rm can}$，$Dw=\gamma^2 X^ah^2/(2v)$；代入即得 $D(h^2 DY)=3\gamma s h^2,\ (D^2+U/4)(hY)=3\gamma s h$。另一全有理检验是令 $V_{\rm old}(1-t)=w(X)t^p/A_1^2$ 为 R1478 的**整个**原函数（包括由端点锁定的 $p$ 次项），由 (7) 和 $Dx=x^2s^2/\kappa$ 得
$$
 (3t\partial_t+1)J =
 -\frac{3 A_1^2 V_{\rm old}(1-t)}
            {t^a(1-t) f_c(t)^2}.                                \tag{8}
$$
在 (6) 的有限段这给 $D_c\equiv -A_1^2 V_{\rm old}(1-t)/t^a\bmod t^{N+1}$。

在 $O$，$h$ 的极阶为 $2+3N=m$，$w$ 极阶 $3(2a-1)=2p-1$，故 $w/h^2$ 有 $p$ 阶极，而 (7) 中 $Z_{\rm can}$ 极阶恰 $p-1$。在上方 $s=-b(1-t)^{1/3}$ 这一无穷分支 $Y=3/b+O(b^{-4})$。在 $Q=(0,v),\ b=1$ 的支上 $[s^p]Z_{\rm can}=-\kappa T_A(1)/A_1$，低阶系数全为零；该项允许为零。在 $-Q$ 及 Jacobi 内部点只允许单极，其余有限点整。$Z_{\rm can}$ 已下降 $E_0$，在 $U\mapsto\zeta_3 U$ 下为权二；同导数、同角色及这些极界的函数彼此差一个 $p$ 次，而各极界均 $<p$，故差为常数，再由角色杀去。更具体的 $O$ 处补偿可由 R1497 的有界 $Z_0$ 表为
$$
 Z_{\rm can}=w\,\frac{Z_0}{A_1^2 f_1}
             +U^2 H_*(B)-\frac{2v}{\delta\gamma^{p+1}}U^p,\qquad
 f_1=h/A_1,\quad \deg H_*\le2a-3 .                               \tag{9}
$$
为核此式，$D(Z_0/(A_1^2 f_1))=h^{-2}-U/\delta$。在各有限 $h$-零点，$Z_{\rm can}$ 与 $wZ_0/(A_1^2 f_1)$ 各至多单极；导数差 $wU/\delta-(Dw)Z_0/(A_1^2 f_1)$ 正则（$Dw$ 含 $h^2$），故其差无有限极。由相同角色，此差是 $U^2$ 乘 $B$ 多项式。$w$ 在 $B$ 的最高项为 $-B^{2a-1}$，$Z_0/(A_1^2 f_1)$ 的最高项为 $-V/(\delta U)$，而 $U^{p+1}\sim\gamma^{p+1}B^{2a}$；两首项恰给所列 $U^p$ 补偿。约去最高项后，剩余的 $U^2B^j$ 有 $j\le2a-3$。其余系数已由 (7) 锁定。

## 四、原两条 Gaussian 行在同一正块的指定逆像

设 $z=1-1/B=-X/B,\ Q(z)=\widehat P(1-z)/A_1$。R1489 的两个第二分子记为 $F_-,F_+$，其分母皆为 $Q$，次数均 $\le N-1$。在 $Q$ 的根 $\alpha$，部分分式 $F_-/Q$ 为 $\lambda_\alpha/(\alpha-z)$ 求和，$F_+/Q$ 的对应权为 $\alpha^{-a}\lambda_\alpha$，其中 $\lambda_\alpha=Q(1)^2/(\alpha(1-\alpha)Q'(\alpha)^2)$。取
$$
 \Theta_\pm(B)=A_1 B^N F_\pm(1-1/B).
$$
它们在额外节点 0 都为 0。在每个内部 $\beta$，置 $\alpha=1-1/\beta$。因 $Q'(\alpha)=\beta^{2-N}P'(\beta)/A_1$，有
$\lambda_\alpha=-\beta^{2N-1}/(\beta X_\beta P'(\beta)^2)$。
故
$$
 \Theta_-(\beta)=\beta^n/K_\beta,\qquad
 \Theta_+(\beta)=\beta^{2a-1}X_\beta^{-a}/K_\beta .              \tag{10}
$$
原 R1495.5 的两个 $G_j$ 因而满足
$$
 A_1^2G_1=-G(T_A,\Theta_-)/(6m^2),\qquad
 A_1^2G_0=-G(T_A,\Theta_+)/(6m^2).                                \tag{11}
$$
可逐项在 R1259.4 以 $w(X_\beta)^p\Theta_\pm(\beta)/K_\beta$ 检查：Frobenius 在整根集置换，$K_\beta^2,\beta^a,X_\beta^a$ 均固定；余下 $\beta^{-1}$ 需随 Frobenius 一起运输，不能将 $\beta$ 单独当固定。等价地从 $z$ 的原 Lobatto 权变元到 $B$，$z^a=F_Q^{-2}$，两行保留各自的实 $1/\beta^p$。左端亦是同两测试：若 $\widehat R=A_1^3 B^{-(k+1)}R_{\rm phys}(X)$，则 $\beta(F_\pm\widehat R)=A_1^2[X^a]B^nR_{\rm phys}(X)\Theta_\pm(B)$，这里 $\beta(F)=[z^a](1-z)^{-a}F$。换元 $dz=-B^{-2}dX,\ z^{a+1}=-X^{a+1}/B^{a+1}$ 锁正号。

写 $[\,]_{\le d}$ 为 $B=0$ 处截断。给出两个整个正块中的显式逆像：
$$
 H_+=[1/P]_{\le n},\quad c=P(1)^{-1}-H_+(1),\quad
 S_+=\frac{1-P(H_++cB^a)}{B^n X},\qquad
 H_-=[X^n/P]_{\le2a-1},\quad
 S_-=\frac{X^n-PH_-}{B^{2a-1}} .                                \tag{12}
$$
分子在 0 各至少比相应分母多一阶，且第一分子在 1 为零，故两者是次数 $\le N$、常项 0 的多项式。取 $R_\pm=(\theta+a)^{-1}S_\pm$。各内点 $S_+(\beta)=\beta^{1-a}/X_\beta,\ S_-(\beta)=\beta^{1-2a}X_\beta^n$。在 (2) 代入，$\beta^p=\beta^{3a-1}, X_\beta^p=X_\beta^{3a-1}$ 且 $\beta^a,X_\beta^a$ 固定，立即恢复 (10)，两个外节点 0 也相符。遂有
$$
 \boxed{\quad V_h(R_\pm)=\Theta_\pm,\qquad
 A_1^2G_0=\sum_{i=0}^N [B^i]S_+\,[t^i]J,\qquad
 A_1^2G_1=\sum_{i=0}^N [B^i]S_-\,[t^i]J .\quad}                 \tag{13}
$$
R1262 给低扩充的完整同构，R1489/1495 给这两个 Gaussian 行；本篇给第二个实际高同构、完整 Hermite 转移、两行在其中的指定逆像及同一个规范的物理受迫解。四行判据还含原 P2 与无穷标记，也要求同一非零标量。本篇没有从 (4) 的单个单位推断四行不相容。

**来源。** R1229、R1259、R1262、R1275、R1447、R1478、R1483、R1484、R1486、R1489、R1495、R1497、R1512。


**root 核验。** 逐点核高输入的 $X=0$、全部有限点和无穷极界；无穷负槽的次数均为 $-2\bmod3$，在极阶 $<p$ 内无 Cartier 留数槽。双极残数以 Jacobi 方程精确为 $X^{2a}((\theta+a)R)/K^2$，relative Frobenius 按 $\alpha=\beta^p$ 运输，$B=0$ 的 $3a=1$ 亦给同一完整插值。三角消高端的 $3(a+2N-j)$ 全为单位；Lagrange 首系数与 $R=1$ 的 $d_R=1$ 校准 (4–6)。直接微分 (7) 核其真实 $w/h^2$，利用 $\gamma^3=-4v^2$ 核同一受迫 Lamé 右端与 (8) 的符号。$Q$ 是至少 $p$ 阶零的槽，其 $[s^p]$ 可消失；唯一性只使用其余极阶均 $<p$ 和角色，未把此槽称单位。两个 $F_\pm$ 的相同坐标变换、全部 $\beta^p$ 权及 (12) 的端点截断逐式给 (10–13)；原 $P2$、无穷行、合法比例和完整低段均保持。全文纸证，未执行数学程序。
