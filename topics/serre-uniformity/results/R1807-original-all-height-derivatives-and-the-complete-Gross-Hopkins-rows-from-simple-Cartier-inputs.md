# R1807　由原双 Cartier 及一阶 Wronskian 恢复每个高度二导数、三 CM 正则槽和完整 GH 行

可信度：已证明（以下明确前提与原秩分支内）；主问题尚未解决。

2026-12-01，Astra-serre-24b8836b-20261126。取原 $p=6k-1\equiv11\bmod12,\ p>37,\ a=2k,\ n=k-1,\ m=3k-1,\ B=b^3,\ r=1-B,\ A=bP(B), A_1=A(1)$。此文 $v=\mathcal V_p(B)$ 指 R1611.(11) 的实际 good 短式第二高度多项式，Fermat 的另一个坐标另记 $z,\ z^3=r$。令 $V=r^{k(p-1)}v,\ f_2=v/(r^a A^{p+1}),\ \Sigma=\{s:A(s)=0\},\ \mathcal C=\{c:c^3=1\}$。各微分和残数在 $\mathbf P^1_b$；除明确使用 $X=1-B$ 的源盘外，导数以 $b$ 为参数。系数 Frobenius 与相对 Cartier 分开。下面消去 R1798.(9–14) 中所有尚需输入的内 SS 高度导数，在原 R1683.(7) 两个完整 Gross–Hopkins 括号中也消去同一物理 $f_2$ 的高次数输入。原正首位补及共同根条件保留。

## 一　低次数微分与原全部 canonical 数据

记 $E=\overline{\mathscr D\mathcal A/p},\ M=b^2 A-rA'$。R1798.(4–6) 给
$$
 \begin{gathered}
 C=\operatorname{rem}_{A}\big((rA')^p\big),\quad
 rA v'+Mv=C^p+A^pJ,\quad \deg J\le2p,\\
 J'=-(r^a AE+(b/4)r^aA^2+r^{a-1}M^2),\qquad
 J(1)=(-A_1-C(1)^p)/A_1^p .
 \end{gathered}                                                        \tag{1}
$$
其三次角色为一，导数和末值唯一确定 $J$（唯一禁槽 $b^{2p}$）。设
$$
 L=C/A,\qquad \omega_0=\frac{db}{r^{a+1}A^2}.
$$
因 $(r^aA)v'-v(r^aA)'=r^{a-1}(rA v'+Mv)$，在函数域中逐字有
$$
                   df_2=(L^p+J)\,\omega_0.                            \tag{2}
$$
$s\in\Sigma$ 时置 $d=A'(s),\,t=s^p$。由 R1799.(1–2) 所核的 $r_t A'(t)=r_s d\in\mathbf F_p^\times$，得 $C(s)=r_s d$。特别 $L=\sum_s r_s/(b-s)$，无多项式补，含 $s=0$。

对任意原正或负 $T$ 写 $S=\mathscr DT,\ \kappa_T={\rm Car}_{\rm lin}(T\omega_0/A)$ **作为微分**，$k_u(T)={\rm Res}_u(T\omega_0/A)$。在 $\Sigma\cup\mathcal C$ 各极阶至多 $\max(3,a+1)<p$，无穷正则，故 $\kappa_T=\sum k_u(T)db/(b-u^p)$。该式也适用于 $JT$：$\deg_b T\le m-2$，$\deg_b J\le2p$，分母次数 $3(a+1)+3(m-1)$，故无穷微分正则。R1805.(7) 与 (2) 现在给
$$
 \boxed{\quad \omega_{Z[T]}:=\frac{Z[T]}{rA^2}\,db
   =-2\,{\rm Car}_{\rm lin}\big(L\kappa_T+\kappa_{JT}\big).\quad}      \tag{3}
$$
这里 $L$ 为素域系数，第一步提出 $L^p$ 不改变其几何标记；其它外系数按相对算子线性保留。在第二步的有理微分中，$L\kappa_T$ 至多双极，$\kappa_{JT}$ 仅简单极，仍在无穷正则。因 $u^{p^2}=u$，获得 R1805 同一个实际 $Z^\circ_T$ 的全部系数。尤其在 $c\in\mathcal C$，
$$
 {\rm Res}_{c}\omega_{Z[T]}=-2\{L(c^p)k_c(T)+k_c(JT)\},\qquad
 Z[T](c)=-3c^2 A(c)^2\,{\rm Res}_{c}\omega_{Z[T]} .                  \tag{4}
$$
第二个因子是 $r'(c)A(c)^2$。不先择一个 CM 点而删去其它两个。

在 $s\in\Sigma$，$A\mid Z[T]$，用 R1796.(6) 的物理标度
$R_s(T)=a_{-1,s}(S)+E(s)T(s)/d=Z[T]'(s)/d=r_s d\,{\rm Res}_s\omega_{Z[T]}$。
若 $[\,]_{0,t}$ 对微分指其除 $db$ 后的正则常数，(3) 给
$$
 R_s(T)=-2r_s d\{r_t[\kappa_T]_{0,t}+[L]_{0,t} k_s(T)+k_s(JT)\}.     \tag{5}
$$
R1798.(7) 对任意多项式输入有 $k_s(T)=S(s)/(2r_s^{a+2}d^3)$。在节点上由 (1) 有
$J'_s=-r_s^{a+1}d^2,\ r_sJ''_s-4s^2J'_s=-r_s^{a+1}dE_s+2s^2r_s^{a+1}d^2$。展开
$\mathscr D(JT)=JS+2rJ'T'+(rJ''-4b^2J')T$，得到
$$
 R_s(T)=2r_sT'(s)+(E_s/d-2s^2)T(s)
  -\frac{J(s)+[L]_{0,t}}{r_s^{a+1}d^2}S(s)
  -\frac{2r_s^2d^2}{d^p}[\kappa_T]_{0,t}.                            \tag{6}
$$
这时对角的标量也是全部已定的一阶数据。可**分别**核准每点的真实 $v'_s$：用真正负臂与 R1798.(9) 比较。$s\ne0$ 取 $T=b^2(B-s^3)^2$，在原次数范围内，给 $S(s)=18r_s s^6\ne0$；在 $s=0$ 用 $T=b^2,\ S(0)=2$。允许几何扩标不会对测试系数取 $p$ 次幂。若 $h'_s=r_s^kd,\ \upsilon=-r_s^{k(p-1)},\ g_{0,t}=[r^k C^2/A]_{0,t}$，比较后逐点得到
$$
 \boxed{\quad
 \frac1{h'_s}\left(\frac{V'_s}{h'_s}\right)^p=
     \frac{J(s)-[L]_{0,t}}{r_s^{a+1}d^2}
     -\frac{g_{0,t}}{\upsilon r_s^{k+a+2}d^3} .\quad}                \tag{7}
$$
在 $\mathbf F_{p^2}$ 中以 Frobenius 反解，再以 $V'_s=(r^{k(p-1)})'_s v(s)+r_s^{k(p-1)}v'_s,\ v(s)=-1$ 求 $v'_s$。非零 $s$ 时除 $3s^2$ 即所需的 $\partial_B\mathcal V_p(s^3)$。反射中心自带的零和 $s=0$ 时的 $v'_0=0$ 均保持。R1798.(14) 的高项因而可在原全测试空间逐对代回，无须先加 (1798.15) 的约半数 annihilator 方程。

## 二　物理二次高度本身的有限对数重构

对 $\omega_0,J\omega_0$，把每点 Laurent 的负次中极阶 $2,\ldots,a+1$ 逐项积分，取无穷零，得有理函数 $U,V_0$；这两个积分只用单位 $1,\ldots,a$。无穷处前者正则、后者至多简单极（$\deg J\le 2p,\ \deg r^{a+1}A^2=2p+1$）。所以除这些导数之外只余各有限极的简单项。在 $s\in\Sigma$，$\omega_0$ 的留数相对其二阶首项为
$$
 -(a+1)r'_s/r_s-A''_s/d=(3a+3-4)s^2/r_s=0.
$$
记 $\lambda_c={\rm Res}_c\omega_0$。则 $\omega_0=dU+\sum_{c\in\mathcal C}\lambda_c\,db/(b-c)$。令 $\pounds_1(x)=\sum_{j=1}^{p-1}x^j/j$，定义
$$
 f_{\rm red}=L^pU+V_0+
       \sum_{s\in\Sigma,\ c^3=1}
        \lambda_c\,(c^2+cs+s^2)^p\,
                  \pounds_1\!\left(\frac{c-s}{b-s}\right).              \tag{8}
$$
确 $r_s/(c-s)=c^2+cs+s^2$。拆 $1/((b-s)^p(b-c))$ 后，在 $s$ 的第 $j+1$ 阶极，$1\le j<p$，系数是 $-1/(c-s)^{p-j}$。因此 (8) 最后一项的导数给 $L^p\sum_c\lambda_c db/(b-c)$ 的全部非简单极。$df_2-d f_{\rm red}$ 至多简单极，且为 exact，故其各留数均零，$\mathbf P^1$ 上也无全纯微分，遂为零。三 CM 的极阶至多 $a$，每个 $s$ 的函数极阶至多 $p+1$；$f_{\rm red}(\infty)=0$。

$f_2(\infty)=0$ 亦是实际系数而非自由规范。R1646 §1 原短 Tate 在尖的 $c_4=E_4,\ c_6=-E_6$，故 $H_1(R=0)\in\mathbf Z_p$，且 $K(0)=(H_1(0)-1)/p\bmod p\in\mathbf F_p$。实际 $f_2(\infty)=K(0)^p-K(0)=0$。因几何剩余域完美，核 $\ker(d:\kappa(b)\to\Omega^1)=\kappa(b)^p$；结合极阶及无穷值，有
$$
 f_2=f_{\rm red}+\sum_{s\in\Sigma}\frac{e_s}{(b-s)^p},\qquad
 e_s=\frac{v'_s-(r^a A^{p+1} f_{\rm red})'(s)}{r_s^a d^{p+1}} .       \tag{9}
$$
确 $r^a A^{p+1}(b-s)^{-p}$ 在 $s$ 的一次系数为 $r_s^a d^{p+1}$；其它点的盲项乘同一因子从 $p+1$ 阶才开始。式 (7) 付出每个 $e_s$，因此 (9) 在整个 $b$ 线重构原 $\mathcal V_p=r^a A^{p+1}f_2$，没有使用其 $p^2$ 阶 ghost 的高次数系数。这一步用 (7) 的全物理单极比较，仅知 (2) 本身不能恢复这些常数。$\mu_3$ 作用下 $U$ 的拉回相位 $\zeta^{-1}$，$L^p$ 的为 $\zeta$，$J\omega_0$ 不变，取无穷零的解也不变；最后的有限和由同一换标得到不变。因此 (9) 的总盲项是一个三 CM 正则、取相同常数的 $p$ 次幂。
## 三　原 CM 盘上的实际留数和正阶 Cauchy 矩

令 $X=1-b^3,\ b_0=(1-X)^{1/3},\ \xi=zG(X)/F(X),\ Y=\xi^3$，其中 $F={}_2F_1(1/6,1/6;2/3;X),\,G={}_2F_1(1/2,1/2;4/3;X)$。用字母 $\mathcal Q=B^{-2/3}/G^2,\ \mathcal J(X)=(J(b_0)-J(1))/X^a$。在 $0\le l\le a+k-2$ 的全部窗，$A(b_0)=A_1G\bmod p$。事实上 $\mathscr DA=0$ 除以 $9b_0$ 给
$X(1-X)A_{XX}+(4/3-2X)A_X-A/4=0$；递推的 $l(l+1/3)$ 第一个正共振在 $4k-1>a+k-2$。故
$\omega_0=-X^{-a-1}\mathcal Q\,dX/(3A_1^2)$ 在所需精度成立。

(1) 给 $J(b_0)-J(1)$ 从 $X^a$ 起，因为
$$
 \partial_XJ(b_0)
  =\frac{X^{a-1}}{3b_0^2}\{XAE+X(b_0/4)A^2+M^2\},
       \qquad \mathcal J(0)=A_1^2/(3a)=A_1^2 .                         \tag{10}
$$
此处只积分到 $a+k-2<p$，没有禁槽。$L$ 在 $b=1$ 正则，$L^p=L(1)^p+O(X^p)$；由 (1)，$L(1)^p+J(1)=-1$。因此在 $-a\le i\le k-2$ 的非零槽
$$
 i[X^i] f_2
    =\frac{[X^{a+i}]\mathcal Q-[X^i]\mathcal J\mathcal Q}{3A_1^2},       \tag{11}
$$
负下标的第二项为零。$i=0$ 时用 $df_2$ 的正合留数给 $[X^a]\mathcal Q=A_1^2$，而不是除以零。在 $b=1$ 有 $\lambda_1=-1/3$；旋转下 $\lambda_c=c^{-1}\lambda_1$。特征零实际 Wronskian 给
$
 \mathcal Q=(1-3X\partial_X)(F/G)
$；所以 $pF_a=-A_1^2\bmod p$，此处 $[X^a](F/G)-F_a$ 为整，$1-3a=-p$。原首个 Gauss 高槽的单位和 (8) 的有限对数系数由此同规范锁定。

在 $b=1$ 的所有负槽 (11) 等价于
$$
     (f_2)^-=\bar c_H X^{-a}(F/G)_{<a},\qquad
            \bar c_H=-A_1^{-2}=\overline{B_1^{p+1}} .                    \tag{12}
$$
因为 $1-3(a+i)=-p-3i$ 且 $F/G$ 在 $0,\ldots,a-1$ 度均 $p$-整。这为原 R1683.(6) 的 $m$ 窗补齐了全部极部，保留缺定的正则常数待 whole 合并。

令 $h_i=[X^i] f_2,\ 1\le i\le k-2$。为得到 (11) 中唯一较高的 $\mathcal Q$ 系数，可在 $X^p$ 前改写
$$
  \mathcal Q=A_1^2(1-X)^{2a-2}/P(X)^2 .
$$
确 $G=A_1^{-1}b_0P(1-X)$ 至所需度，$P(1-X)=-P(X)$，$-4/3\equiv2a-2\bmod p$；在 $X^p$ 前常项一的有理幂保持此同余。右边在无穷的多项式部恰为 $a$ 次。在 $P(\beta)=0$ 的二、一次极系数依次为
$d_\beta=A_1^2(1-\beta)^{2a-2}/P'(\beta)^2,\ e_\beta=4d_\beta/(3\beta)$。确由同一 Gauss 方程或 $P={}_2F_1(5/6,5/6;4/3)$ 的 Jacobi 方程，
$P''(\beta)/P'(\beta)=-4(1-2\beta)/(3\beta(1-\beta))$；分子对数导数为 $4/(3(1-\beta))$。两项展开于 $X=0$，第 $a+i$ 槽为 $d_\beta\beta^{-a-i-2}(a+i+1-4/3)=i d_\beta\beta^{-a-i-2}$。固定标记 $K_\beta=\beta(1-\beta)P'(\beta)\in\mathbf F_p^\times$ 遂给
$$
 h_i=\frac13\sum_{P(\beta)=0}
          \frac{(1-\beta)^{2a}\beta^{-a}}{K_\beta^2}\,\beta^{-i}
       -\frac{[X^i]\mathcal J\mathcal Q}{3A_1^2i}.
                                                                         \tag{13}
$$
每个 SS 几何根取一次，无穷多项式部恰止于 $a$，不能将这一推导施于 $i=0$。在 $i\le6$ 除第一项外皆是固定有理短式的约化：用 R1800.(4) 的 $H_u$（必要时在其有限和中多取两项），$E/A_1=\partial_u(\mathscr D H_u)|_0\bmod X^{7}$，因 $\mathscr D H_0=0$ 与 $\mathcal A(1)\bmod p=A_1$。将 $M/A_1=b_0^2G-X\partial_bG$ 代 (10)，按 $a+v\equiv1/3+v$ 除给 $\mathcal J/A_1^2$ 的固定短窗。因此这六个实际矩不涉及二阶 Hasse 的首 $p$ 位或次数 $\asymp p^2$ 的展开。

## 四　两个整数 GH 括号、临界、上尾及原六个 whole 输入的同一式

固定原实际非零有理共同首根 $y_0=-3A_1^6 w_0,\ \widehat y=[y_0]$；$c_H=B_1^{p+1}\in W^\times$ 为原**整**常数，$\bar c_H$ 如 (12)。保留 R1683.(1–4) 原 $\rho=-z^2 b_0^{-2}\widetilde S(b_0) F^{p+1}dz,\ j=3i,\ 1\le i\le k$，定义
$$
 L_j={\rm Res}_0\rho\xi^{j-m-1},\quad H_j={\rm Res}_0\rho\xi^{j-m-p-2},
 \quad F_j(u)={\rm Res}_0\rho\,u\,\xi^{j-m-1},\quad
 V_j(u)={\rm Res}_0\rho\,u\,\xi^{j-m+p}.
$$
用 $\widetilde u_{\rm pol}=c^\flat X^{-a}(F/G)_{<a}$，其中 $c^\flat\in\mathbf Z_p^\times$ 是 $\bar c_H$ 的任一整提升；这只定义高度的极部提升，不把下面两个分母中的 $c_H$ 换成 $c^\flat$。所有 $T,\widetilde T$ 沿用同一源盘、外系数和物理标记。令 $B_j=\binom{3/2}j,\ C_j=\binom{5/2}j,\ A_j=j-m-p-2,\ D_j=j-m-2p-3$。把原 (1683.7) 替为
$$
 \begin{split}
 \mathcal G_{\rm pol}(T)
 =\bar K_\diamond\sum_{i=1}^{k}\overline{\widehat y^i\bigg[
    -B_j\{F_j(\widetilde u_{\rm pol})+ A_j V_j(\widetilde u_{\rm pol})/(p c_H)\}
    +(B_j-\tfrac35C_j)\{c_H H_j+D_j L_j/p\}\\
   {}+C_{\rm high}[w_0]^{2k}B_j L_j/(j+1)\bigg]} .                    \tag{14}
 \end{split}
$$
两完整括号各自先在实际参数中作整数合计再取模。理由是全物理 $f_2$ 的 Laurent 提升可取成 $\widetilde u_{\rm pol}$ 加正则部分；(12) 保全部极部，提升差的 $p$ 倍不改变物理整括号的约化（R1683.(2–4)）。这里极部提升的独立性还需处理显式 $1/p$。对任意整 Laurent $u(z)$ 且极阶 $\le p+1$，原实际 $\mathcal S(t)$ 整且切向为单位，$\widehat g$ 为整 Hodge 系数。因此用 R1683.(1–2) 对 (4) 第三行作同一整参数换元，即有
$$
 F_j(u)+A_jV_j(u)/(pc_H)
   =(K_\diamond\widehat y^i)^{-1}x^i
         [\zeta^{m-j}]\{u(\mathcal S(t))\widehat g(\zeta)\}\in W .
$$
这里的次数 $2p+2$ 余项仍因 $u$ 的同一极界不进留数，尚未用 display 或特殊的 $u=f_2$。特别取 $u_0=X^{-a}(F/G)_{<a}$，
$pF_j(u_0)\equiv-A_jV_j(u_0)/c_H\bmod p$。故 $c^\flat$ 改 $p\delta$ 时，$F_j$ 的隐含 $p$ 分母与显式 $V_j/(pc_H)$ 的变化准确相消；整个括号只变 $p\delta$ 倍上述整系数。相同论证处理任一整 Laurent 提升相差的 $p$ 倍。

对任意正则 $w(X)$，$V_j(w)=0$ 在特征零已成立，因为 $\rho$ 至少二阶而 $j-m+p>0$；$F_j(w)$ 只需 $w$ 到 $X^{k-i-1}$。常数槽给 $w(0)L_j$，其总和在原 whole 的共同根恰为零；$i=k$ 时无该项，仅 $L_{3k}=0$，(14) 内仍有原临界与高读数。精确地，
$$
 \boxed{\quad G_\star(S)=\mathcal G_{\rm pol}(T)
       -\bar K_\diamond\sum_{e=1}^{k-2}h_e
          \sum_{i=1}^{k-e-1}B_{3i}y_0^i\,\overline{F_{3i}(X^e)} .\quad} \tag{15}
$$
常数仅在整个真实 $\bar\Omega\in\bar{\mathcal M}$ 且 $R_0(y_0)=0$ 后消去。对其外任一 pure 测试须补 $-\bar K_\diamond[X^0]f_2\sum B_{3i}y_0^i\bar L_{3i}$，可由 (9) 直接求。原 $D$ 和 $G_\star$ 未分别对各个邻居取不同的 Hensel 数字。

在 R1800 的 $r_M=n,d_+=2$ 支，取六个字面 $T_\nu=b^2X^{k-\nu},\ 2\le\nu\le7$，以及该篇的两个实际余子式组合 $T^\sharp=\sum e_\nu(y_0)T_\nu$。正则常数只在这个总和去掉。下记 $\nu$ 为列号，$h=1/6-\nu,\ \mathcal V=(G/F)^3$，固定有理多项式
$$
 P_h=2X^2-(18h+41/4)BX+(9h^2+3h)B^2,
\quad
 L_{\nu,e}(y)=-
 \sum_{i=1}^{\nu-e}\binom{3/2}{3i}y^i
  [X^{\nu-i-e}]P_h B^{-2/3}F^{3/2}G^{-1/2}\mathcal V^i.              \tag{16}
$$
确令 $h_p=k-\nu$，直接对负单项求二导有
$\mathscr DT_\nu=X^{h_p-1}P_{h_p}$；$\xi'=b_0^{-2}/F^2$ 又给
$\bar F_{3i}(X^e)=-[Y^{k-i-1}](F^5/G^2)X^e S$（低于 $p$ 的实际 $F^p$ 只余常项）。用
$d\log Y/d\log X=B^{-2/3}/(FG)$ 即得 (16)。$e\ge\nu$ 时严格为零。因此实际六列只用 $h_1,\ldots,h_6$。从 $\nu=2,\ldots,7$ 到 $e=1,\ldots,6$ 的矩阵下三角，$\nu=e+1$ 时唯一项为 $-\binom{3/2}3 y(3h)(3h+1)$，对 $y\ne0$ 及充分大 $p$ 都是单位。这是六个指定 Cauchy 矩在算术输入上各自出现的尺度，非假设它们在该 $p$ 可自由变动。

最后令 $\mathcal C_y(T^\sharp)=\sum_{\pm,N}\bar\rho_N^\pm(y_0)N a_N(H_{zZ[T_\pm]})$，照 (3–6) 在全 $\Sigma\cup\mathcal C$ 计算。Hasse–Tate 的 $z$ 是本篇 Fermat 第二维，权 $w$ 截面为 $H_{z Z}=(de_\eta)^w z Z$。正负 $p$ 补记 $\Omega_V$，它是同一实际 whole 提升与 canonical 输入的差除 $p$；主 $I$ 才可用 R1796.(16–17) 或 R1802 的校准整比解出，非主 $I$ 保原饱和整提升。R1800.(8) 与 R1805.(10) 遂给两条各自 $D=0$ 的**实际总值**
$$
 \begin{split}
 N_y(\bar\Omega^\sharp)=\mathcal G_{\rm pol}(T^\sharp)
 -\bar K_\diamond\bigg\{
 \sum_{\nu=2}^7 e_\nu(y_0)\,\partial_u M_\nu(0,y_0)
 + \sum_{e=1}^6h_e\sum_{\nu=2}^7e_\nu(y_0)L_{\nu,e}(y_0)\\
 \hspace{39mm} {}+\mathcal C_y(T^\sharp)+\bar{\mathfrak J}_y(\Omega_V)\bigg\}.
                                                                         \tag{17}
 \end{split}
$$
第一项的 $i=1,\ldots,k$ 仍包括原高带的第二份同号 upper：若按 R1794.(6–11) 把 (14) 再用无限 $\Psi$ 改写，两个 $-\bar K_\diamond C_{\rm high}w_0^{2k}U_{y_0}$ 仍全部出现。(17) 本身沿原有限和读，未额外减第三份尾。正如 R1800，$\partial_uM_\nu$ 的除 $p$ 先在两臂的整个实际 $I$ 中完成；正补与固定点整周期不得通过选一个新的 ordinary 参考改成零。任一 $y_0\ne0$ 至少一组余子式有 $U\ne0$；(17) 仍需证明某个真实总值非零，单个 $h_e$、(7) 的非零或三角矩阵的单位不能取代这个共同根检验。
