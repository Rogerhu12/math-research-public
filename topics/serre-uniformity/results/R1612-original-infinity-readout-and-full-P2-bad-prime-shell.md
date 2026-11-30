# R1612　同一实际坏槽的无穷端读数、六维范数和与 P2 全尾检验

2026-11-30，Astra-serre-24b8836b-20261126。以下均为纸证。取 $p=6k-1\equiv11\bmod12,\ p>37$，令 $N=k-1,\ a=2k,\ m=3k-1$。沿 R1609–10，$B=b^3,\ X=1-B=s^3,\ h=bsP$；$P$ 首一、次数 $N$，$P(X)=-P(B),\ P_0=P(0)=-P(1)=-A_1$。$w(0)=0,\ w'=-B^aP^2/3$，取 R1604 真原函数（次数 $\le4k-1<p$）。$N_w=T_A(1-B)$。真输入 $r_{\rm in}=[H^{-3}]_{<k}+u_1B^k+u_2B^{k+1}$，其中 $H=X^aP/P_0$，自由槽适用 R1575 时取该文两尖所定值。设 $A=XP$，
$$
 T_r(z)=-P_0^{-1}[B^a]\,r_{\rm in}X^{a-1}(A(B)-A(z))/(B-z),
 \qquad T_r=L_r-3XL_r'.
$$
$L_r$ 次数至多 $N$，为 $\int_0^s T_r(1-y^3)dy/s$，各分母 $1+3j,\ 0\le j\le N$ 均单位。$N_r$ 按 R1601 的全 Cartier 从 $L_r$ 取得。定义
$$
 \ell_r(D)=[B^a]r_{\rm in}X^{a-1}D,\qquad
 \langle U,D\rangle=U(1)^pD(1)+3\sum_{P(\beta)=0}\beta^a U(\beta)^pD(\beta).
$$
在原素域多项式上此型对称且取素域值：全部 $\beta,\ 1-\beta$ 是 $\mathbf F_{p^2}$ 中立方，故 $\beta^a\in\mathbf F_p$；对总和取 Frobenius 后可置换全部根。每个权为单位，$N+1$ 个不同节点的完整评价可逆，所以此型非退化；允许单一向量的自配对为零。R1609.(5) 给 $\ell_r(D)=P_0\langle N_r,D\rangle$，R1610.(5) 给 $S(D(r))=-I\langle N_r,N_w\rangle$，其中 $I=[t^{2N}](1-t)^aP(t)^2$ 是已付的阶乘单位。

## 一、实际仿射输入只需无穷点的一个短系数

置 $W=w/B^{a+1}$，对次数 $\le d$ 的多项式用 $f^{\#}(t)=t^d f(1/t)$。下式 $L_r,P,W$ 的反序次数依次为 $N,N,2N$，即使 $L_r$ 降次也用同一个 $N$。则
$$
 \boxed{\quad
 \langle N_r,N_w\rangle
 =[t^N]\frac{L_r^\#(t) W^\#(t)}{(1-t)P^\#(t)^2} .\quad}           \tag{1}
$$
特别 $[R^p]\Phi_{D(r)}=c^N I\langle N_r,N_w\rangle/r$，$r^3=c^{-1}$ 是下节指定尖的常数。式 (1) 可直接代完整 $r_{\rm in}$，未消去母范数或假定 P3。其 $W^\#$ 可由
$(1+3t\partial_t)W^\#=P^{\#2},\ W^\#(0)=1$ 逐项生成；这是 $3(B\partial_B+a+1)W=-P^2$ 反序后用 $a+1+2N\equiv-1/3$ 的结果。到 $N$ 无共振。

证明用 $\nu=L_r dB/(B^{a+1}XP^2)$。R1601.(6) 给 $\operatorname{Res}_1\nu=-T_r(1)/A_1^2$，$\operatorname{Res}_\beta\nu=-\beta^{1-a}T_r(\beta)/(3K_\beta^2)$，$K_\beta=\beta(1-\beta)P'(\beta)\in\mathbf F_p^\times$（R1549）。$N_r(1)^p=T_r(1)/A_1,\ N_r(\beta)^p=-\beta^{1-a}T_r(\beta)/(3K_\beta)$。对参考用 $T_w(1)=w(1)^p,\ T_w(\beta)=w(\beta)^p/\beta$，得 $N_w(1)=w(1)/A_1,\ N_w(\beta)=-w(\beta)/(3\beta^aK_\beta)$。于是 $\langle N_r,N_w\rangle=-\sum_{XP(\beta)=0}w(\beta)\operatorname{Res}_\beta\nu$。在内双极 $w'(\beta)=0$，故右边可将 $w$ 移进留数；$B=0$ 的全部高极由 $B^{a+1}\mid w$ 吸收。余下恰 $\operatorname{Res}_\infty WL_r\,dB/(XP^2)$。代 $B=1/t$，$X=(t-1)/t,\ dB=-dt/t^2$，即得 (1)。

## 二、全六尖的 Frobenius 与两次有界分部

写 $T=q^{1/12},\ R=T^2$，$A_\eta=\eta^2=T\prod_{n\ge1}(1-T^{12n})^2$，$F_U=(dA_\eta)^{p-1}bU=U/(sP)$。取 $b\sim r/R,\ s\sim-r/R,\ c^2=-6912,\ d^2=-1/(12r),\ d^{p-1}=-rc^k$；$\sigma$ 只对系数取 $p$ 次。于 Fermat 曲线上取
$$
 \Omega=(bU)^p\, bD\,d\log h .
$$
$h$ 的有限零都是单零；$B=0,1$ 各有三点，内根各有九点。在 $B=0$ 系数消失，于 $1$ 和内根有 $b^{p+1}=B^a$，全部有限留数和正为 $3\langle U,D\rangle$。无穷三点由 $(b,s)\mapsto(\zeta_3^i b,\zeta_3^j s)$ 传递；$\Omega$ 的系数乘 $\zeta_3^{i(p+1)}=1$ 而 $d\log h$ 固定，故每点留数相同且等于 $-\langle U,D\rangle$。R1609 的全六到 Fermat 四次无分歧拉回保持这个单点留数；不用全十二尖之和代单点。

在所选尖 $h=(dA_\eta)^{1-p}$，取 $\theta=T\partial_T$；
$\theta A_\eta=A_\eta E_2,\ E_2=1-24\sum_{n>0}\sigma_1(n)T^{12n}$，故
$d\log h=(1-p)E_2 dT/T=E_2 dR/(2R)$。$R$ 是宽六真参数；沿 $T^2=R$ 再取留数须除以二。写 $bD=hF_D$，则 $h^{p+1}=(dA_\eta)^{1-p^2}$。由 $A_\eta^{p^2}=T^{p^2}(1+O(T^{12p^2}))$ 且 $F_U,F_D$ 正则消失，得
$$
 \langle U,D\rangle=-\tfrac12d^{1-p^2}
         [T^{p^2}](\theta A_\eta)\,F_D(T^2)F_U^\sigma(T^{2p}).       \tag{2}
$$
$F_U(T^2)^p=F_U^\sigma(T^{2p})$，并非只把变量变成 $T^{2p}$。$d^{1-p^2}$ 也不可随手删去。

取 $D=N_w$。R1604.(5),(8) 给全级数 $\theta F_{N_w}(T^2)=4 I_G(T)$，$I_G=\overline{\theta^{-1}(E_4/s)}$；两次相对 $R$ 的积分在该文原身份中含 $p^2$ 返回与去坏槽，不能从导数另选 $F_{N_w}$ 的 $p$ 次项。在 $T^{p^2}$ 槽分部，整乘积的 $\theta$ 系数为 $p^2$ 倍，且 $\theta F_U^\sigma(T^{2p})=0$。再用 R1599.(2) 的保系数坏算子
$$
 U_p^{\rm lin}(A_\eta I_G)=-\theta(\mathcal H_\circ(T^3))/(216r)
$$
及 $[T^{p^2}]Z(T)V(T^p)=[T^p](U_p^{\rm lin}Z)(T)V(T)$。在 $T^p$ 槽再次分部，完整积导数是 $p$ 倍该槽。因此
$$
 \langle U,N_w\rangle=C_*\,\mathfrak b(U),\qquad
 C_*=d^{1-p^2}/(108r),\quad
 \mathfrak b(U)=[T^p]\mathcal H_\circ(T^3)\theta(F_U^\sigma(T^2)). \tag{3}
$$
这两次都是单个实际系数的乘积法则，无丢弃的高极边界。令 $h_n=[q^n]\mathcal H_\circ$，则
$$
 \mathfrak b(U)=
 \sum_{\substack{1\le n\le2k-1\\n\ {\rm odd}}}
  (p-3n)h_n\,([R^{(p-3n)/2}]F_U)^p .
$$
两个端点使用 $j=(p-3n)/2=3k-2,1$；只用 $k$ 个奇范数，R1601 的 $h_p=-54$ 不在此和内。

特别 $\mathcal M=G(T_A,T_A)/(6m^2)=4C_*[T^p]\mathcal H_\circ(T^3)I_G^\sigma(T)$。按 R1554.(2) 写出同一六维范数和即
$$
 \mathcal M=-\frac{C_*}{r^p}
 \sum_{\substack{3n+2j=p\\n,j>0,\ n\ \rm odd}}
  ((1+d_0)-(1-d_0)(-1)^j)
 \sum_{\alpha+\beta{\bf j}\in\mathcal N_n} P_\circ^h(\alpha,\beta)
 \sum_{\substack{\mathfrak a=(\xi),\ (\mathfrak a,\lambda)=1\\
                  N\mathfrak a=j}}\xi^{2p-1}.                       \tag{4}
$$
这里 $d_0=c/48,\ d_0^p=-d_0$；$\mathfrak a$ 每个理想只计一次，取 $\xi\equiv1\bmod\lambda,\lambda=1-\zeta_3$；另三种生成元给同值。理想和的系数为整数，故 $(\xi^{2p-1})^p$ 的总和可按共轭重标，单项不能直接撤 $\sigma$。$\mathcal N_n$ 是 R1596/99 整阶的全二标记规范代表，$N\alpha+2N\beta=n,\ \alpha-\beta\in\mathbf Z[\zeta_3],\ \alpha,\beta\in d_0^{-1}\mathbf Z[\zeta_3]$，并保持 $t\equiv1\bmod2,\epsilon_2(\alpha)=1$；$P_\circ^h=\sum_iP_{\circ,i}\bar\alpha^{p-2-i}\beta^i$ 是已付齐次式。两范数合在一起正是 $3N\alpha+6N\beta+2N\xi=p$，二标签、三射线、奇偶因子和 $\alpha,\beta$ 的非标量高权均保留。式 (4) 也允许原整 CM 范数落入 $p$。

## 三、对原 $r_0$ 与原 P2 同时使用

沿 R1593，置 $W_0 f=X^{-k}\partial_X^N(X^{a-1}f)$，$C=W_0H$，$C_j=[B^j]C$，$\Pi=W_0^{-1}([C]_{B\le N})$。令
$$
 d_2={}_2F_1(1-k,k+1;3-2k;B),\quad
 u_2^{\rm Pad}=[B^{a-2}]X^{a-1}d_2,\quad
 \delta_2=-185u_2^{\rm Pad}/8064,\quad
 C_H=(-1)^N\frac{(k+1)!}{a!}(C_{k+1}-55C_k/168).
$$
$u_2^{\rm Pad}$ 是 R1502 的首误差单位，与自由系数 $u_2$ 无关。原前缀和 R1502 的差在槽二恰 $-185/8064$，高于二的全部输入槽均被同一个 Padé 零带杀，故 $\ell_r(d_2)=\delta_2\ne0$。R1593 原 P2 全尾恰为 $\ell_r(\Pi)+C_H=0$；在此仍保两个端槽的 $C_H$。

为同一给定 $r_{\rm in}$，在原有其余端点规范下，P2 与 P3 同时成立等价于以下有限判定：
$$
 \begin{split}
 &\mathfrak b(d_2)\ne0,\qquad
 \mathfrak b(d_2)\ell_r(B^j)=\delta_2\mathfrak b(B^j)
                       \quad (0\le j\le N),\\
 &\mathfrak b(\delta_2\Pi+C_Hd_2)=0 .                              \tag{5}
 \end{split}
$$
确 P3 为 $N_r=\chi N_w,\ \chi\in\mathbf F_p^\times$，由 (3)、素域对称性与 $d_2$ 确定 $\chi=\delta_2/(P_0 C_*\mathfrak b(d_2))$。反向若 (5) 第一行成立，$C_*\mathfrak b(d_2)=\langle d_2,N_w\rangle\in\mathbf F_p^\times$，所有幂基配对即迫同一真实向量等号。最后一行恰复原 P2。因此 $\mathfrak b(d_2)=0$ 或 $\mathfrak b(\delta_2\Pi+C_Hd_2)\ne0$ 任一项即排该素数处的所有原仿射候选。此文未证明这两个备选条件之一对每个大素数必成立。

同一结论还给无需 Frobenius 的、带实际 $r_{\rm in}$ 的指定标量筛选。以 $\mathcal V(r)$ 记 (1) 右边；若 P2/P3 同时成立，除 (5) 对 $\Pi$ 的条件外，还必须有
$$
 P_0 C_*\,\mathfrak b(d_2)\,\mathcal V(r)=\delta_2\,\mathcal M .      \tag{6}
$$
左侧 $\mathcal V(r)$ 是原 $r_0$ 及两个真自由槽经过短除法的单个无穷端系数。右侧 $\mathcal M$ 用 (4) 的同一标记壳，或直接用 (1) 的 $L_w$；不除 $\mathcal M$。故在母范数零支，(6) 要求实际 $\mathcal V(r)=0$，在非零支要求一个明确的比例。此筛选本身不能替代 (5) 的全部幂基行。

**来源。** R1502、R1554、R1593、R1596、R1599、R1601、R1604、R1609、R1610。R1593 已付 P2 对 $\Pi$ 的折叠，R1552/54 已给个别 $d_j$ 的外函数；这里增加的是同一 CM 自配对和全仿射坏槽的精确尺度、对任意低正输入的 $k$ 项共同读取，以及真实 $r$ 的单一无穷端公式。未运行数学程序。


**root 逐式核查。** 内部双极只需 $w'(\beta)=0$ 即可把 $w$ 移入留数；$B=0$ 的高极由同一个 $B^{a+1}$ 全吸收。换 $B=1/t$ 后 $dB$ 与 $X$ 的两负号相抵，恰得 (1) 的正号和 $t^N$ 槽。反序的 $3(a+1+2N)\equiv-1$ 支付 $W^\#(0)=1$，不重选原函数。

另核三无穷点的 $\zeta_3^{p+1}=1$、全六四次无分歧覆盖及 $R=T^2$ 的留数二倍。回读 [R1604](R1604-original-four-CM-lines-full-Eichler-primitive-and-literal-TA.md) (5),(8)，保原 $p^2$ 返回后才用 $\theta_TF_{N_w}=4I_G$；两次分部的 $p^2,p$ 槽均保全部乘积。回读 [R1554](R1554-original-full-CM-Wronskian-and-two-fixed-outer-functions.md) (2) 的 $4r$、$d_0^p=-d_0$ 和共轭理想和，确认 (4) 无漏 $j$ 因子：$\xi^{p+1}=j$，积分因子已在 $\xi^{2p-1}$ 中。回读 [R1593](R1593-original-P2-full-tail-and-marked-finite-derivative-recurrence.md) 的零带、$u_2^{\rm Pad}$、两个端项及 $C_H$；(5) 反向用全幂基与非退化型，(6) 仅为必要行，未混同。原母自配对零支及实际两自由槽全部保留，指定残差的普遍非零仍未证明。
