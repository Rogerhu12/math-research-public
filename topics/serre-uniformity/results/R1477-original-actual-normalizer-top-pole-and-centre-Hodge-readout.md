# R1477　原 actual-N 参考的最高 p 极及实际第一中心给出的 top 系数

日期：2026-11-30。Astra-serre-24b8836b-20261126；global_route。**以下最高极、原中心高 jet 与两维核的实际第二系数已证明；原 old 系数、完整 fixed-P 共链和 I/pI 非零仍 OPEN。** 全文纸证，未执行数学程序。

本篇承接 R1467 的同一 actual-N 参考，先计算其尚未读出的最高 p 极，再用原实际第一中心微分固定 R1467 的 top 系数。所得关系不同于 R1473 的 ordinary residue：它读取最高极，因而不含 old 方向。保留原物理 Honda map 与 Hodge 单位的完整高系数，不把其首个共振自由度选成零。

## 1. 同一个参考、分支及 normal

沿 R1467，置
$$
p=12g-1=6n+5>37,\qquad m=(p-1)/2,\qquad r=m-1,\qquad
e=p^2-1,\quad e_0=e/2,\quad \varpi^e=p,\quad \pi_0=\varpi^2.
\tag{1477.1}
$$
本篇 normal 索引记为 $0\le N\le m-1$，不与正规化子 $\mathcal N$ 混用。

仍使用固定第一 level 点的真实 PF 参数
$$
A=\alpha,\qquad B=\beta-pD_\alpha(\beta)\pmod{p^2},\qquad
C=A^pB-AB^p=\widehat c_0\pmod{p^2}.
$$
未改的商核坐标依然是 $\beta=B+pD_A(B)$。本篇不改变 R1473 的这一约定。记
$$
\eta_d=\frac{dd}{p-1},\qquad \mathscr D=(p-1)\partial_d,\qquad
F=(A^2+3B^2)^r,\qquad a_N=(-1)^N(N+2)!/2,
$$
$$
\xi_0=C^{-r}A^rB^r\eta_d,\qquad
R_0=\frac4{\widehat b_m}e_{\mathcal N}^{\rm actual}\xi_0,\qquad
\Omega_N^{\rm ref}=E_m^{\rm actual}a_N^{-1}\mathscr D^N R_0.
\tag{1477.2}
$$
这些是 R1467 已构造的同一参考，不是另选 raw 代表。$E_m,U_m$ 逐群元素整，$\mathscr D$ 与实际 level 作用交换，且
$$
E_m\Omega_N^{\rm ref}=\Omega_N^{\rm ref},\qquad
U_m\Omega_N^{\rm ref}\equiv p\Omega_N^{\rm ref}\pmod{p^2}.
$$

在同一 full node 取未改 $A$ 为无穷方向；$B\sim c_0A^{-p}$。若原 ordinary 接口使用另一条 connected line，先用 R1459 的完整 $\mathcal N$ 轨运输该接口、靶标记、Weil 分支及微分。以下 $W=\pi_0A^2$ 是这一接口的 centre 参数。不是仍固定原 $Q$-商却在其 connected 方向误用 Verschiebung 参数。全部常数和第一中心数据都与接口一起运输。

## 2. 最高 p 极的完整 g/E 筛选

未改 $A$ 上的强 Honda 式给
$$
\eta_d=(1-pA^e)\frac{dA}{A^p},\qquad
\mathscr DA=A^p(1+pA^e)\pmod{p^2}.
\tag{1477.3}
$$
这里使用 R1467 的完整同-normal Laurent 运输：原 raw 余项、PF Jacobian 和节点 dualizing 界先保持模 $p^2$，然后才读取最高项。不能把任意 affine 同余直接当作整个紧模型的等式。

取任意 $g\in G$。用 Teichmüller 系数写其物理转置矩阵为
$\left(\begin{smallmatrix}a&b\\c&d_1\end{smallmatrix}\right)$。R1467 (1467.5) 的实际作用为
$$
\begin{aligned}
A_g&=aA+bB+p\{bD_A(B)+F_1\},\\
B_g&=cA+d_1B+
 p\{d_1D_A(B)+F_2-D_{aA+bB}(cA+d_1B)\}.
\end{aligned}
\tag{1477.4}
$$
$F_i$ 是原 Honda 加法的 $-d\,C_p-C_p(\,\cdot\,^p,\,\cdot\,^p)$，不是另选线性作用。并且 $gC=\widehat{\det g}C$，$\eta_d$ 精确不变。

要在 $A_g^rB_g^r$ 中产生最高 p degree $2r+e$，唯一可能是某一个线性 $A$ 因子被 degree $p^2$ 的纯 $A$ 项替换。逐项排除如下。

* $D_A(B)$ 的第 $i$ 项在此节点的 $A$ 次数为 $-p-ei$，不能贡献。
* Honda 加法的每个非零交叉项至少含一个 $B$。由于 $d$ 的最高 $A$ 次数为 $p^2-p$，$dC_p$ 的最高可能次数为 $p^2-p-1$；$C_p(A^p,B^p)$ 更低。
* 若 $a,c\ne0$，最后一项的纯最高系数是
  $$
  [A^{p^2}]D_{aA}(cA)
  =c\sum_{i=1}^{p-1}\frac1i=0\quad\text{于 }k.
  \tag{1477.5}
  $$
  Teichmüller 权在此全部消去。其余项至少以一个 $B$ 替换 $A$，次数下降 $p+1$。
* 若 $a=0$ 或 $c=0$，种子相应的整个 $r$ 次因子本身从 $B^r$ 开始。须把这一事实与一次改元一起计入；即使最后 $D$ 项在 $a=0$ 时达到 $A^1$，乘剩余种子因子后也远低于 $2r+e$。

因此此结论对全部 $g\in G$ 成立，不只对 $\mathcal N$。群环系数或矩阵常数的一次 p 位只改变旧的低次数部分。由 $E_m$ 的逐项整性，可在真正的 $E_me_{\mathcal N}$ 和中使用上述筛，未遗漏 $E_m$ 自身的一阶作用。

所以最高 p 项仅来自 (1477.3) 的 $-pA^e$。R1467 的旧平均已经固定
$\overline\Omega_0^{\rm ref}=4C^{-r}F\eta$；故
$$
\Omega_0^{\rm ref}
=4c_0^{-r}\{A^{-3}-pA^{e-3}\}\,dA
+\text{不触及这两个最高槽的项},
$$
从而
$$
\boxed{\mathfrak t_0=-1.}
\tag{1477.6}
$$
这里的 $\mathfrak t_0$ 是最高 p 极与旧最高系数之比，绝不是 R1473 尚未计算的 ordinary 常数 $\kappa_0$。

## 3. 最高极递推及闭式

令 $k_N=N(p-1)-3$。以旧最高系数 $4c_0^{-r}$ 归一，记参考的首个 p 最高槽为
$p\mathfrak t_N A^{k_N+e}dA$。对一维微分，真实 Lie 作用为
$$
\mathscr D(g(A)dA)=\bigl(A^p(1+pA^e)g(A)\bigr)'dA.
\tag{1477.7}
$$
旧指数 $k_N$ 给因子 $k_N+p$，其模 p 为 $-N-3$；高指数多 $e$ 后给 $-N-4$。旧最高系数自身的 p 位只留在旧次数，不进入这里。再除
$a_{N+1}/a_N=-(N+3)$，准确得到
$$
\mathfrak t_{N+1}=\frac{N+4}{N+3}(\mathfrak t_N+1).
$$
记 $\mathsf H_j=\sum_{a=1}^j1/a$。所有分母小于 p，所以
$$
\boxed{\quad
\mathfrak t_N=(N+3)\left(\mathsf H_{N+2}-\frac{11}{6}\right),
\qquad 0\le N\le m-1.
\quad}
\tag{1477.8}
$$
例如 $\mathfrak t_1=0,\ \mathfrak t_2=5/4$。这些是纸面递推核对，不是新计算探针。

## 4. 原实际 Honda 靶参数在 centre 的高精度

以下只在原 characteristic-p centre 读数；所用靶参数仍须先来自真实整环。

令 $t$ 是相容 Honda 标记下的实际靶形变参数，$y$ 是所选 ordinary 接口中非零的真实 level 参数。HT.5、HT.7 给 $t\in R_{\rm full}$，HT.19 在完整 radial chart 给
$$
t+y^{p-1}\in \varpi^{p-1}p^{p-1}\mathscr R.
$$
标准 $\kappa=1$ 下的负号在全部已运输 Weil 分支相同。把 RN §2 的原 associated-graded 论证直接用于这个 raw 元素：若最低非零齐次初式在完整 $C=c_0$ 分支恒零，缩放便使它在 $C\ne0$ 稠密开恒零，矛盾。因此
$$
t+y^{p-1}\in\mathfrak m^{\,p^2(p-1)}.
\tag{1477.9}
$$
无需先除 $y$，也没有从个别挠点的值推出整环同余。

在 centre 上 $W=y^2$，所以标准标记给
$t=-W^m+O(W^{mp^2})$。一般已同步运输的常数写为
$$
t=\vartheta_sW^m+O(W^{mp^2}),\qquad \vartheta_s\in k^\times .
\tag{1477.10}
$$
因 $N+p+1\le p+m<p^2$，该误差严格深于本篇全部读数。它不把另一个物理参数自动认成 Honda 参数。

## 5. 同一 Hasse–Hodge–KS 的完整高 jet

记
$$
R(b)=1-b^3,\qquad h(b)=R(b)^{n+1}A_p(b),
\qquad h'(s)\ne0,\quad R_s=R(s)\ne0
$$
为 R1199 的原 Igusa/Hasse 多项式及所选 supersingular 点。用 $R(b)$ 避免与表示整数 $r=m-1$ 混淆。原第一中心微分是
$$
\eta_T=\frac{T(b)}{u_I A_p(b)}\,db,\qquad u_I^m=h(b).
\tag{1477.11}
$$
$T$ 保持原 packet/deck 的已付范围；若同时取两 natural deck，以下线性式按各原实际第一中心分量应用，绝不增加新全局 Ω。

写实际靶标记与物理微分为
$$
b=\mathcal B_s(t),\qquad
\omega_{\rm phys}=\Lambda_s(t)\omega_H,\qquad
L_s(t)=\Lambda_s(t)/\Lambda_s(0),\quad B_{1,s}=\mathcal B_s'(0).
$$
所有函数来自原 Serre–Tate 同构；本篇取其模 p 后的完整级数。其特征零常数项仍是原实际 CM lift，未改成任意 Teichmüller lift。

Honda 对数的一次 p 项给 $[p](X)$ 的 $X^p$ 系数
$t(1-p^{p-1})\equiv t$。因物理 Hodge 框为 $\Lambda_s\omega_H$，Hasse 按 $\Lambda_s^{1-p}$ 变换。与 (1477.11) 的固定 Hasse 比例在初值处消去，得到整条 characteristic-p formal identity
$$
h(\mathcal B_s(t))
=c_s\,t\,L_s(t)^{1-p},\qquad
c_s=h'(s)B_{1,s}.
\tag{1477.12}
$$
结合 $2m=p-1$，并以同一原 Igusa 首项选择单位根，
$$
u_I=\tau_s W L_s(t)^{-2},\qquad
\tau_s^m=c_s\vartheta_s.
\tag{1477.13}
$$

原 KS 札记 KH.8 在这个同一 frame 中给
$$
\mathcal B_s'(t)=
B_{1,s}\frac{R(\mathcal B_s(t))}{R_s}
\Delta_H(t)L_s(t)^2,
\qquad
\Delta_H(t)=1-t^{p+1}+O(t^{2p+2}).
\tag{1477.14}
$$
因此由 (1477.11) 直接代入
$$
\boxed{\quad
\eta_T=\frac m{\tau_s}W^{-2}
\mathcal E_s^H(T;\vartheta_sW^m)\,dW,
\quad
\mathcal E_s^H(T;t)=
\frac{R(\mathcal B_s(t))^{n+2}T(\mathcal B_s(t))}
 {h'(s)R_s}
\Delta_H(t)L_s(t)^{p+3}.
\quad}
\tag{1477.15}
$$
号为正，没有遗漏 $\vartheta_s$：它在 $dt=m\vartheta_sW^{m-1}dW$ 与 Hasse 分母中消去。

这里尤其不能用旧的短 Gauss $f_0^3$ 直接替换高系数。若
$$
J_s(T;t)=
\frac{R(\mathcal B_s(t))^{n+2}T(\mathcal B_s(t))}
 {h'(s)R_s}L_s(t)^3,\qquad \ell_{1,s}=[t]L_s,
$$
则在本篇窗口准确有
$$
[t^{N+p+1}]\mathcal E_s^H
=[t^{N+p+1}]J_s
+\ell_{1,s}^{\,p}[t^{N+1}]J_s-[t^N]J_s.
\tag{1477.16}
$$
这里 $\ell_{1,s}^{\,p}$ 是同一固定 Hodge 系数的 p 次幂；不对 $T$ 的外部系数附加 Frobenius。

定义实际高行
$$
\Gamma_{j,s}(T)=
\frac{m\vartheta_s^j}{2\tau_s}
[t^j]\mathcal E_s^H(T;t).
\tag{1477.17}
$$
对于 $j=N\le m-1$，它就是 R1199 原 $\gamma_{N,s}$；这里须用完整低 jet，而非只比较首导数。R1198 §2.1 的 (1198.6) 已在同一 target framing、同一实际 opposite 本征线下证明
$
\xi_s(\overline B_s^{\rm old}(T)-s)
=(B_s^{\rm old})'(0)\,T\pmod{T^{m+1}}.
$
HT §5 (HT.22) 给同一标记的新旧本征参数
$u'_{\rm old}=F_s(t)=a_st+b_st^{p+2}+\cdots$。两者严格有同一个阶 $p+1$ 的 framing character，并以同一 CM lift 为零，所以这个有限精度内没有 $t^2,\ldots,t^{m}$ 项。由于实际
$\mathcal B_s=B_s^{\rm old}\circ F_s$，遂有
$
\xi_s(\mathcal B_s(t)-s)=B_{1,s}t\pmod{t^{m+1}}.
\tag{1477.17a}
$
这没有改动原 opposite，也未将物理 $\mathcal B_s$ 或 $L_s$ 的二次／一次系数设零。

再由 (1477.12) 及 (1477.17a)，R1199 的
$K_s=(h/(h'\xi_s))^{1/m}$ 满足
$K_s(\mathcal B_s(t)-s)=L_s(t)^{-2}\pmod{t^m}$。
对 (1477.17a) 微分，并逐项代回 R1199 (1199.4)，得到
$
\mathcal E_{s,T}\bigl(J_s(B_{1,s}t)\bigr)
=\mathcal E_s^H(T;t)\pmod{t^m}.
\tag{1477.17b}
$
因而旧 $\theta_s=B_{1,s}\vartheta_s$，且
$[t^N]\mathcal E_s^H=B_{1,s}^N e_{N,s}$。
这些低阶因子准确相消；不能把 $B_{1,s}^{N+p+1}$ 无证从高行抽走。

## 6. 最高 pole 的唯一来源及实际 v_N

原 R1199 的节点论证可在这里的完整 normal 重用。若在 centre 侧
$$
\Omega=\pi_0\eta_T+\pi_0^2\eta_2+\cdots,
$$
则 normal $n_*=Nm+e_0$ 的最高允许 pole 只能来自第一项。第二及更高 centre 层的额外 $\pi_0$ 至少降低一阶 pole；含正 tail 参数的混合项也降低 pole。这个判断是对整 dualizing 的实际节点展开作的，不是只比较 affine meromorphic forms。

更具体，在选定 full node $W=\varpi^2 A^2$，将
$\eta_T=(m/\tau_s)\sum_j \vartheta_s^j
[t^j]\mathcal E_s^H\,W^{jm-2}dW$
乘 $\pi_0$。$j=N+p+1$ 的项准确为
$$
4\Gamma_{N+p+1,s}(T)\,
\varpi^{N(p-1)+e}
A^{N(p-1)+e-3}dA.
\tag{1477.18}
$$
全部指数与常数二来自 $dW=2\varpi^2A\,dA$。

另一方面 R1467 的同一实际比较为
$$
[\Omega]_{N,\le1}
=\varpi^{N(p-1)}
\{\widehat{\widetilde\gamma}_N\Omega_N^{\rm ref}
+p\Xi_N^{\rm ref}\},
$$
$$
\overline\Xi_N^{\rm ref}
=\frac4{a_N}C^{-r}(u_N f_0+v_N f_2)\eta,\qquad
f_0=C^{p-1}H_N,\quad f_2=\Delta_2H_N.
\tag{1477.19}
$$
在固定分支上
$\gamma_{N,s}=\widetilde\gamma_Nc_0^{-r}$。
$f_0$ 只有旧的低 pole；$f_2$ 在所选 projective 代表处的最高系数为
$D_Na_N$，其中 $D_N=(N+1)(p-1)-2\equiv-N-3$。
因此 (1477.8)、(1477.18–19) 的同一最高槽给
$$
c_0^r\Gamma_{N+p+1,s}(T)
=\widetilde\gamma_N\mathfrak t_N+D_Nv_N.
$$
即
$$
\boxed{\quad
v_N=
\widetilde\gamma_N\left(\mathsf H_{N+2}-\frac{11}{6}\right)
-\frac{c_0^r}{N+3}\Gamma_{N+p+1,s}(T).
\quad}
\tag{1477.20}
$$
这是对实际 top 系数的独立读取。它不含 $u_N$，也不含 R1473 的 $\kappa_0$。改变 $\widehat{\widetilde\gamma}_N$ 的整提升只改变旧的低次数，不能改此式。

若两个实际纯整 Ω 有同一第一中心 $T\bmod p$，R1214/R1219 的实际第一中心同构使它们的差在同一纯格中属于 $pP$。在当前 normal，$p\Omega'$ 只给旧方向，亦可直接从第一中心的额外 $p$ 和上述最高 pole 界看出。因此 (1477.20) 确实不依赖任意选择一个 actual p-lift；但它仍保留原固定几何的高 Hodge 数据。

## 7. 高 Hodge 共振只是一条固定标量，不能选零

这一段解释如果仅使用低 Hodge 数据，尚有何种自由度；不是赋予原实际 $\mathcal B_s,L_s$ 任意更改的权利。

设两对级数满足同一 (1477.12–14)，有相同 $B_{1,s},[t]L_s$ 和同一 $\Delta_H$。在 $t^{p+m+1}$ 以下，它们的首差只能从
$\delta\mathcal B=t^{p+2}(\cdots)$ 开始：最低差为 $t^j$ 时，方程的首因子是 $j-2$；$j=2$ 的自由度已由 $[t]L_s$ 固定，下一共振是 $j=p+2$。

二次差已越出本窗口。线性化给
$$
\frac{\delta L}{L}=\frac{h'}h\delta\mathcal B,\qquad
(\delta\mathcal B)'=
\left(\frac{R'}R+\frac{2h'}h\right)
\mathcal B'\delta\mathcal B.
$$
故仅余
$$
\delta\mathcal B=c_*t^pR(\mathcal B)h(\mathcal B)^2
$$
至所需阶。代入 (1477.15)，令
$\chi_s=c_*R_sc_s^2/B_{1,s}$，得到
$$
[t^{N+p+1}]\delta\mathcal E_s^H
=\chi_s(N+3)[t^N]\mathcal E_s^H,
$$
$$
\delta\Gamma_{N+p+1,s}
=\chi_s(N+3)\vartheta_s^{p+1}\gamma_{N,s},
\qquad
\delta v_N=-\chi_s\vartheta_s^{p+1}\widetilde\gamma_N.
\tag{1477.21}
$$
所以这不是逐个 N 可独立设置的自由项；它由同一 Hodge 共振标量控制。原实际 Honda–物理 map 已经决定该标量，本篇不把它选零，也不把 (1477.21) 当作 whole-MW 的非消失证明。

## 8. 对原剩余门的准确推进

R1473 的真实未改 $\beta$ ordinary reader 仍含
$u_N+9v_N/4$，其参考部分仍有固定但尚未求值的 $\kappa_0$。
本篇用真正第一中心将其中的 $v_N$ 改为 (1477.20)；这是最高 pole 的新约束。$u_N$ 仍须由全图 holomorphic/gluing 条件与原 fixed-P 总共链决定，不能把 ambient old 方向任意减去后声称仍在 whole-MW 饱和核。

原 CM 支撑、twister、两个节点接口、inactive 部分及全部 $\lambda\in\mathbf F_p^\times$ 继续保留。没有把 $I/pI$ 嵌入 $R/p$，没有从参考顶系数或一条 Hodge 约束推出共同根已排。

### 来源与独立核验

- R1467 §§2–9：原 actual-N 参考、完整 g 作用、逐项整 $E_m$、三个 normal 向量和同一节点界。
- R1473：原未改 $\beta$ 的 ordinary reader；其 $\kappa_0$ 与本篇 $\mathfrak t_N$ 明确不同。
- R1198 §2.1 (1198.6)、HT §5 (HT.22)：原同 framing 的完整低 jet 与新旧严格本征参数；实际 opposite 未更换。
- R1199 §§1–5、R1208 的现行更正：第一中心、原节点和最高 pole 来源；不使用 R1199 旧 §6 的已撤回 CM 零断言。
- R1214/R1219：同一个实际纯格及第一中心同构，不将 ambient 饱和格当 Néron 格。
- 原 Honda 靶札记 HT.5、7、19，raw/node RN §2，R1442 §2.1：同一整靶参数、径向到 raw 齐次初式及全部 Weil 分支。
- 原物理 Hodge–Honda KS 札记 KH.2、8–10：实际 $\mathcal B_s,\Lambda_s$、Wronskian 与 $\Delta_H$，特别保留真实 CM lift 的常数。
- O2 已逐式独核：完整 g 的最高项筛、$E_m$ 整平均范围、$\mathfrak t_0=-1$ 及递推；raw 靶阶、Hasse–KS 的 $p+3$ 幂与正号；(1477.18–20) 的 node 指数、两个常数二、$D_N=-N-3$；以及 (1477.21) 的共振标量。以上未扩大为对 $u_N$ 或共同根的求值。
