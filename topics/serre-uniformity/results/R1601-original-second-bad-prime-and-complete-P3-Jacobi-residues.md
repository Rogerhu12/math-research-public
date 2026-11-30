# R1601　第二次坏素数在原四元数系数上的精确降权与 P3 的完整 Jacobi 留数读取

2026-11-30，Astra-serre-24b8836b-20261126，o1_theta_resume / root。全文纸证。

取 $p=6k-1\equiv11\bmod12,\ p>37,\ a=2k,\ N=k-1,\ X=1-B$。采用 R1596–99 的原二标记与 Tate 尖，$d_0=\zeta-\zeta^2=c/48,\ c^2=-6912,\ r^3=1/c,\ T=q^{1/12},R=T^2$。$A_\eta=\eta^2=T(1+O(T^{12}))$，$\sigma$ 只将系数取 $p$ 次。$P(B)$ 首一、次数 $N$，$A_1=P(1)=-P(0)\ne0$。设 $A=XP,\ H=X^aP/P(0)$。以下把原 $r_{\rm in}=[H^{-3}]_{<k}+u_1B^k+u_2B^{k+1}$ 完整代入
$$
 T_r(z)=-P(0)^{-1}[B^a]r_{\rm in}(B) X^{a-1}(A(B)-A(z))/(B-z).
$$
沿 R1599 记 $T_w(B)=S(w)(B)/B$，$S(\beta)=w(\beta)^p$ 于 $BXP=0$，$w(0)=0,\ w'=-B^aP^2/3$。$T_w,T_r$ 均有次数 $\le N$。P3 的完整标量等式是 $T_r=\chi T_w,\ \chi\in\mathbf F_p^\times$。原前缀、P2、$M(1)=1$ 和适用 R1575 时的两个已定自由槽全照原式。

## 1. 全圆第二个坏算子

记 $e=p-2$，令 $\mathcal C=\{s:s^{p+1}=-1/2\}$。R1596 在判别式二整阶 $\mathscr H$ 使用规范 $t=\alpha+\beta{\bf j}\in\mathcal N_n$，左或右单位轨均取 $t\equiv1\bmod2,\epsilon_2(\alpha)=1$。对 $Nt=p$，$s_t=\beta/\bar\alpha$ 遍历 $\mathcal C$，$t^\#=-\operatorname{adj}t=-\bar\alpha+\beta{\bf j}$，$c_t(x)=\bar\alpha-2\bar\beta x=\bar\alpha(1-x/s_{t^\#})$。对于任一 $\mu_3$ 不变的 $F$，其第一坏输出 $P_F$ 是 $\deg\le e$ 的 $x^3$ 多项式，$P_F(s_{t^\#})=(\alpha^2/\bar\alpha)F(s_t)$。记 $F_{\rm int}$ 为同次数范围的插值多项式；$y=x^3$ 在圆上恰有 $a$ 个值，满足 $y^a=-1/2$。则
$$
 T_p^{(e)}P_F(x)=-(1+x\partial_x)F_{\rm int}(x).                    \tag{1}
$$
事实上范数 $p$ 矩阵为秩一，故作用是 $P_F(s_t)c_t^e$ 的和，连 $c_t=0$ 处由齐次整式解释。$\bar\alpha^e W_{t^\#}=-1$，换成 $s=s_{t^\#}$ 即得 $-\sum_{s\in\mathcal C}F(s)(1-x/s)^e$。$\binom ej(-1)^j=j+1$，而 $0\le h,j\le e<p+1$ 时 $\sum_s s^{h-j}$ 仅 $h=j$ 非零、其值为 $p+1=1$。这也证明 (1) 于整空间可逆。

原 $R_1=81/(1+y)-9/y$，所以
$$
 I(y)=54\sum_{i=0}^{a-1}(-y)^i+18y^{a-1},\qquad
 Q(x)=T_p^{(e)}P_{R_1}=-(1+3y\partial_y)I(y).                     \tag{2}
$$
因 $a$ 偶、$y^a=-1/2$，$I=R_1$ 于全圆。R1599.(1) 的权 $p$ 形式记 $\mathcal H_\circ=\sum h_n q^n$。用 (2) 的 $Q$ 做同一标量格 theta 得 $\mathcal H_Q$，且
$$
 h_{pn}=[q^n]\mathcal H_Q
       =\sum_{u\in\mathcal N_n}\bar\alpha_u^e Q(\beta_u/\bar\alpha_u)
 \quad(n\ \text{奇}),\qquad h_{pn}=0\quad(n\ \text{偶}).          \tag{3}
$$
解释右边为齐次多项式。模 $p$ 非零的每个规范范数 $pn$ 元由其像线唯一选左范数 $p$ 因子；在二处可逆，另一因子的规范由乘积决定。零矩阵的每种分解对齐次正次数读数都给零。故将两因子的和按 $u$ 重排正是 (1) 在 $u$ 上的齐次求值（R1596 §2–3、R1599 §1 的同一乘法次序）。该证含 $p\mid n$ 的槽。

对奇 $n<p$，还可把 (3) 算成一个不随 $p$ 变的规范格有理和。非轴项设 $y=(\beta/\bar\alpha)^3,\ v=N\beta/N\alpha$。齐次值为 $\alpha/\bar\alpha^2$ 乘
$$
 -54\{(1-v)(1-2y)-v(1+y)\}/(1+y)^2+18v/y.
$$
在 (2) 的整多项式中先求导，再用 $3a=1$ 及 $y^a=v$ 即得。轴 $\beta=0$ 用 $Q(0)=-54$。$n<p$ 保非零坐标模 $p$ 非零（分母至多三且 $9n<p^2$）。若 $1+y=0$，则 $\beta+\xi\bar\alpha=0\bmod p$ 对某 $\xi^3=1$；$|3(\beta+\xi\bar\alpha)|^2\le27n/2<p^2$ 迫实际为零，而规范元的 $\beta$ 偶、$\alpha$ 为二单位。没有遗漏有限窗口中分母退化的项。特别
$$
 h_p=-54,\qquad h_{3p}=-27d_0.                                      \tag{4}
$$
$\mathcal N_1=\{1\}$。R1596 的四个范数三代表是 $-d_0,\ (d_0/3)(1-2\xi{\bf j}),\ \xi^3=1$；第一权 $\bar\alpha^e=d_0/3$，后三个均为 $-d_0$。后三个 $y=8,\ v=4$ 时 $Q=3$，故 (4)。包括 $h_p$ 的这些槽都可能被 $\theta_q$ 消掉，读回原门须下一步。

## 2. 原 Fermat–Tate 函数的全 Cartier

对 $\deg T_0\le N$，以真有限原函数写
$$
 J=\mathcal J(T_0;s)=\int_0^s T_0(1-v^3)dv=sL(B),\quad s^3=X,\ b^3=B,\quad
 T_0=L-3XL'.
$$
映射是双射，因为在 $X$ 幂基的对角 $1+3i$、$0\le i\le N$ 全单位。置 $C_H=d^{1-p}=-1/(rc^k)$，$d^2=-1/(12r)$，$K_C=C_H^{2/p}r^{1/p-1}$。则
$$
 \mathcal U_R(J)=K_C B s^2 M_L(B),\qquad
 M_L(B)\,dB=\mathcal C_{\mathbf P^1}\left(
               \frac{L(B)\,dB}{B^{a+1}XP(B)^2}\right).              \tag{5}
$$
$\mathcal U_R$ 对 $R^{pi}$ 槽取逆 Frobenius；记录的是绝对 Cartier。证明：$\omega=\eta^4 dR/R=-r\,db/s^2=r\,ds/b^2$，来自 R1599 §2 的原尖。令 $u=\eta^4$；R1562 真 Hasse 模形式的 Tate 值给 $u^{p-1}=C_H^2/(bsP)^2$。所以
$$
 J\,dR/R=u^{-p} C_H^2\,J\omega/(bsP)^2,\qquad
 J\omega/(bsP)^2=-r b^p L\,dB/(3B^{a+1}XP^2).
$$
后式用 $p+4=3(a+1)$。抽出 $p$ 次幂，再用 $dB/\omega=-3b^2s^2/r$ 即得 (5)，无需选择 $B$ 的 Frobenius 升。Fermat 到 $B$ 是可分映射，故普通 Cartier 与拉回相容。

给 $\varpi=L\,dB/(B^{a+1}XP^2)$。在 $B=0,1$ 和 $P$ 根处的极阶依次至多 $a+1,1,2$，均 $<p$，无穷正则。令 $e_\beta=\mathrm{Res}_\beta\varpi$，则
$$
 M_L=\sum_{\beta: BXP=0}\frac{e_\beta^{1/p}}{B-\beta}
     =\sum_{j\ge1}m_j B^{-j-1},\qquad
 m_j^p=-\frac{T_0(1)}{A_1^2}
        -\frac13\sum_{P(\beta)=0}\frac{\beta^{jp+1-a}T_0(\beta)}{K_\beta^2},
 \quad K_\beta=\beta(1-\beta)P'(\beta).                             \tag{6}
$$
局部 Cartier 仅留单极，射影直线上无全纯一形式。零次矩 $\sum e_\beta=0$；端 $0$ 的原留数是 $[B^a]L/(XP^2)$，从 $j\ge1$ 的矩才消。端 $1$ 的原留数是 $-L(1)/A_1^2=-T_0(1)/A_1^2$。在内根用
$BXP''+(1+a)(1-2B)P'=N^2P$，$f=B^{-a-1}/X$。则
$(f'/f-P''/P')(\beta)=-a/X_\beta$，双极的留数是
$f(\beta)(L'-aL/X)(\beta)/P'(\beta)^2=-\beta^{1-a}T_0(\beta)/(3K_\beta^2)$。
这给全部 $j$；没有将 $\beta^p$ 换成 $\beta$。

对原仿射等式先用 R1599.(5) 全函数，再作 $\mathcal U_T$。$(\mathcal H_\circ^{\sigma^{-1}}(T^3))$ 的 $p$ 倍系数化为 $\mathcal H_Q^{\sigma^{-2}}(T^3)$；$\mathcal U_T(J)(T)=\mathcal U_R(J)(T^2)$。于是 P3 推出
$$
 \chi\,\mathcal H_Q^{\sigma^{-2}}(T^3)
   =\kappa_\circ^{1/p} K_C A_\eta(T) B s^2 M_L(B),\quad
 T_0=T_r,\quad\kappa_\circ=-108r(r/C_p)^{1/p}.                     \tag{7}
$$
反向也成立。事实上 $M_L=0$ 在全部内根及 $1$ 的留数即迫 $T_0$ 在 $k$ 个互异点都为零，所以 $T_0=0$。用 (7) 减去本就成立的 $T_0=\chi T_w$ 版本，(5) 的系数逆 Frobenius在 $\chi\in\mathbf F_p$ 上固定，故得到原 P3。该步锁回被 $\theta_q$ 消去的真实槽，不要求取任一未定 $p$ 次原函数。

## 3. 两真实读数与有限段充分性

原尖 $B=c^{-1}R^{-3}+1/2+O(R^3),\ s\sim-r R^{-1}$ 给
$$
 s^2/B=c r^2 R(1-5cR^3/6+O(R^6)),\qquad s^2/B^2=c^2r^2 R^4(1+O(R^3)).
$$
(4) 均在 $\mathbf F_{p^2}$，故在 (7) 中 $\sigma^{-2}$ 固定两值。$A_\eta=T(1+O(T^{12}))$，所以首项 $T^3$ 和次项 $T^9$ 的比准确给
$$
 -54\chi=\kappa_\circ^{1/p} K_C c r^2 m_1,\quad
 m_1\ne0,\quad m_2/m_1=5/6+d_0/(2c)=27/32 .                       \tag{8}
$$
第一式也可全部取 $p$ 次，仍为 $-54\chi$。取 $32m_2^p-27m_1^p$，用 $p=3a-1$，得到无 $\chi$ 的实际仿射必要行
$$
 \boxed{\frac{5T_r(1)}{A_1^2}
   +\frac13\sum_{P(\beta)=0}(32\beta^p-27)
                    \frac{\beta^{2a}T_r(\beta)}{K_\beta^2}=0.}       \tag{9}
$$
$K_\beta,\beta^a$ 的残数域固定性已有 R1549、R1478 的有向与立方升点证明。这里仍有 $\beta^p$ 的实际置换；$T_r$ 是整个偏置而非所选任一自由列。

更一般，(7) 只需比较首 $k$ 个奇槽 $[T^{3(2j-1)}],\ 1\le j\le k$；其左边全由 (3) 的不含范数 $p$ 邻居的有理格和给出，因 $2k-1<p$。确 $M_L$ 分母整除 $BXP$、分子次数至多 $k-1$，故 $m_1,\ldots,m_k$ 决定它；左侧亦有 $T_w$ 所给同分母形式。$B^{-j-1} B s^2 A_\eta$ 的起始次数为 $6j-3$ 且首系数单位，故首 $k$ 槽构成逐级可逆的确切矩字典。此前 R1478/1487 的固定 Gaussian 行读另一组原测试；本篇的 (7) 从原完整 theta 的**第二**坏算子给出全组外权及真端点，(9) 只是其中的一个消元。

尚未证明 (9) 与原 P2/全部固定前缀一般不相容；在 (4) 中得到的单位系数属于完整降权形式，不说明原 $\mathcal H_\circ$ 的 $q$ 首系数非零。

**root 核对。** 逐式手核第二坏算子的齐次秩一/秩零分解、全圆二项式插值与两个规范高系数；独核绝对 Cartier 的 $r,C_H$ 相位、全部双极留数及端点、$\beta^p$ 置换、两首槽的 $27/32$、全 $k$ 槽充分性。没有用 $\theta$ 消失槽替代原 P3。无数学程序。
