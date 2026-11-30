# R1622：原全局 cusp 参考、实际首 p Hecke 源与负多项式商的单 Fourier 读取

2026-11-30。Astra-serre-24b8836b；global_route。

**已证明。** 原 R1542 的 bare 核本身有首 $p$ 极部，不能只保其外的 $-2\nu_h$。本文把它准确分解成同一 full-six 模型的整 weight-$p+3$ cusp 核和原实际 $R_h$；完整实际核的极部源遂为 $-\nu_h$。这个 cusp 格在三个 CM 点和无穷处的全部边界给出原 $W_{\rm poly}$，所以另一项不是任意 meromorphic 修正，而是一个有固定次数界的真多项式。其模 $V$ 的唯一负侧余类由同尖一个 $pN$ Fourier 槽整除 $p$ 读取。

同时，实际 $\nu_h$ 由 R1611 的 AS 差的全部主部，以及同一 Tate cusp 的 $-q_p(a)$ 唯一确定。把两项代回 R1560，得到实际负侧 regular 商的完整有源公式，适用于同一个 $P/p^2P$，并保持原 $I/pI$、饱和行与全部 inactive 因子。本文未证明 R1608 的固定 $P$ 总收缩非退化，也不把这个较高权 cusp 格认作原纯格 $P$。

## 1. 同一原对象与固定参考

保持
$$
p=12g-1=6n+5>37,\qquad m=(p-1)/2=3n+2,\qquad k=n+1,
$$
$$
B=b^3,\quad r=1-B,\quad A=bQ(B),\quad
u^m=r^kA,\qquad
\mathscr D=r\partial_b^2-4b^2\partial_b-\frac94b .
\tag{1622.1}
$$
字面物理 Hasse 为
$$
H=[x^{p-1}](x^3+3brx+r(1-2b^3))^m,\qquad
\mathcal A=H/r^k,\qquad \bar{\mathcal A}=A.
$$
仍用 R1542、R1555 的实际纯格及完整首中心
$$
\mathcal S:P/pP\xrightarrow{\sim}V,\qquad
V=b\mathbf k[B]_{\le n}\oplus
\mathscr D(b^2\mathbf k[B]_{\le n-1}),
$$
$$
V_-=\ker\mathfrak c,\qquad
\mathfrak c(R)=[B^{2n+1}](1-B)^{2n+2}Q(B)R(B).
\tag{1622.2}
$$
正侧保留 $\mathbf kA$。固定整多项式参考格为
$$
\widetilde V=bW[B]_{\le n}\oplus
\mathscr D(b^2W[B]_{\le n-1}).
$$
所有除 $p$ 的式子都沿其原固定 $W$ 基取同一系数提升；不将不同参考的裸分子混同。

原实际 ordinary trace 写为
$$
\nu_{\rm ord}(\Omega)=\widetilde S+pS_1\pmod {p^2},
\qquad
\mathfrak c_{\rm ord}(S)=[S_1]\in\overline R/V,
\quad \overline R=\mathbf k[b,1/(rA)] .
\tag{1622.3}
$$
这里 $\nu_{\rm ord}$ 是 R1542 的微分 trace；下文 $\nu_h$ 则是实际同源系数，两者不同。

## 2. 整 weight-p+3 cusp 格的全部 CM 和无穷边界

取原共同 fine full-six 曲线及其 Hodge 线 $\mathcal L$。先在同一 pairing component 上工作，再按原有限群运输其它组件。原 graph quotient 的粗坐标为 $b$，其
$$
j=6912b^3(1-b^3)
$$
与 R918、R1257 相同。群的阶只有 $2,3$ 因子；取 graph 不变量和两个原 new deck 的投影均在 $W$ 上整，且与模 $p^2$ 约化相容。

令 $w=p+3$。在原物理 $b$-frame 及真正 good frame
$$
b^3+z^3=1,\qquad
E_F:Y^2=X^3+3bzX+(z^3-b^3),\quad \Delta_F=-432,
$$
定义
$$
\operatorname{Cent}_b(S)=12r^{k+1}S(b),\qquad
\operatorname{Cent}_F(S)=12z^2S(b).
\tag{1622.4}
$$
这是 R1397.10 的同一 section；$x_b=zx_F,\ y_b=\rho^3y_F,\rho^2=z$ 给
$\omega_b=\rho^{-1}\omega_F$，而 $3(k+1)-(p+3)/2=2$。

以下同时证明正向和逆向的整范围。在三个 $r=0$ 点，原稳定子实际作用为
$$
(z,X,Y)\longmapsto(\zeta z,\zeta^2X,Y),
\qquad b\ \text{固定}.
$$
其 Hodge 微分乘 $\zeta^2$。因此 invariant weight-$w$ section 的 good 系数的幂均为 $2\bmod3$。全纯性迫它被 $z^2$ 整除；除后是 $W[[z^3]]=W[[b-\xi]]$ 中的函数。这个结论在整环中用 $\zeta-1$ 的可逆性逐系数得出，不能只在特殊纤维取一个根。故把任何这样的截面除以 (1622.4) 的 frame，所得 $S$ 在全部三个 CM 点正则。其它有限点同样正则。

在原 cusp，$b,z$ 各有一阶极，good Hodge frame 的偶权 $w$ 贡献 $w/2=m+2$ 阶零。cusp section 至少一阶零，故
$$
2+\operatorname{pole}_\infty S\le m+1,\qquad
\deg S\le m-1.
\tag{1622.5}
$$
也可直接用 $b$-frame：$\omega_b$ 相对 Tate frame 有一阶零，
$3(k+1)=m+4$，因此 cusp 阶至少一等价于同一个不等式。这里的 $1/b$ 与原 $q_6$ 是同一不分歧分支的参数，不再乘一次宽度六。

反过来，次数至多 $m-1$ 的任何整多项式给全体有限 good 点正则和上述 cusp 零。原自然三次 deck 的第三字符对应指数 $2\bmod3$；保留原两个 new 字符后，准确得到
$$
\boxed{\quad
\mathcal C_{p+3}^{\rm new}
=\operatorname{Cent}(\widetilde W_{\rm poly}),\qquad
\widetilde W_{\rm poly}
=bW[B]_{\le n}\oplus W[B]_{\le n}.
\quad}
\tag{1622.6}
$$
这是同一 graph/tame 模问题上的整 cusp 格，秩 $2n+2$。其约化记 $W_{\rm poly}$。原 $P$ 的秩为 $2n+1$；只有
$$
\operatorname{Cent}(V)=\frac14\operatorname{Bol}_2(\mathcal F_{\mathscr T})
\quad\text{模 }p
\tag{1622.7}
$$
由 R1397.11 识别。本文没有将特征 $p$ 的 Frobenius Hodge 平坦因子提升为一个模 $p^2$ 平坦线，也没有把 $\widetilde V$ 叫作原整 Hodge 格。

若在完整 fine cover 上表述，R918 的 genus one、$\deg\mathcal L=6$ 和十二尖点亦给
$\deg(\mathcal L^{p+3}(-{\rm cusps}))=6p+6>0$，所以 $H^1=0$，整 base change 无障碍；原 prime-to-$p$ 平均再保 (1622.6)。这只是同一全局 cusp 截面的整性，不是从 cusp 处任选一个形式 lift 推全局存在。

## 3. 原 bare、cusp 与 actual 三个核的准确分解

对原 degree-$N$ good correspondence 的每个真实同源分支
$$
h:E_s\longrightarrow E_t,\qquad h^*\omega_t=\lambda_h\omega_s,
\qquad (N,6p)=1,
$$
保源靶、Weil 和全部六标记。所有靶函数均沿该分支拉回。置
$$
\chi_N=[N]^{m+1},\qquad
R_h=\lambda_h^{p-1}\frac{H_t}{H_s}
=1-p\nu_h\pmod {p^2},
$$
$$
\nu_h=\overline{\frac{c_{p,h}}{\lambda_hH_s}} .
\tag{1622.8}
$$
第一式中的 $R_h$ 是字面整 ordinary 函数，来自实际 strict $p$-typical 的
$pc_{p,h}=\lambda_hH_s-\lambda_h^pH_t$，并非任意 lift。

定义真正的 cusp 分支核
$$
G_h=\frac{\lambda_h^{p+3}}{N\chi_N}
             \left(\frac{r_t}{r_s}\right)^{k+1}.
\tag{1622.9}
$$
用 $H=r^k\mathcal A$ 逐因子消去，得到整个 ordinary 环内的精确式
$$
\boxed{\quad
K_h^0=\frac{G_h}{R_h},\qquad
K_h^{\rm act}=G_hR_h.
\quad}
\tag{1622.10}
$$
这里 $K_h^0$ 和 $K_h^{\rm act}=K_h^0R_h^2$ 正是 R1542/R1560 的原核。
因此模 $p^2$：
$$
K_h^0=G_h(1+p\nu_h),\qquad
K_h^{\rm act}=G_h(1-p\nu_h).
\tag{1622.11}
$$
原式的 $-2\nu_h$ 是相对于 bare $K_h^0$；不能把 bare 核的 $+\nu_h$ 首项遗漏。

定义全有限 trace
$$
\mathcal G_N(S)=\operatorname{Tr}_{N/s}(G_hS_t),\qquad
\mathcal N_N(S)=\operatorname{Tr}_{N/s}(\bar G_h\nu_hS_t).
\tag{1622.12}
$$
trace 不除同源分支数。若 $N\equiv-1\bmod6$，保 R1257 的
$G\to G'\xrightarrow{r_0}G$；$r_0$ 的 Hodge 比已经包含在 $\lambda_h$，
在标准模形式记法中则显写一次。

把 (1622.9) 乘以两端 Cent frame 的比，准确给
$$
\operatorname{Cent}(\mathcal G_NS)
=\chi_N^{-1}r_0^{\epsilon_N}C_{N,p+3}\operatorname{Cent}(S).
\tag{1622.13}
$$
故 $\mathcal G_N$ 整保持 (1622.6)。对合数使用原完整 degree-$N$ 对应，或标准 $C_N$ 的本身递推；不能把较高权 cusp 的中心系数擅换成 Jacobian 的 $\ell$。prime-to-$p$ 同源在全部 fine 良好点的两投影为 étale，Hodge 乘子整可逆；cusps 的有限 trace 同样保持 cusp 理想。因此这里的全纯性包括 SS、CM 及全部 cusp，不是只看普通开。

为核 first-$p$ 整数尺度，在 $\ell^2$ 的中心分支，三个规范的递推系数依次为
$$
\begin{array}{c|c}
\text{核}&\text{中心系数模 }p^2\\ \hline
K^0&\ell^3\chi_\ell^{-2}
   =\ell(1-2p q_p(\ell))\\
G&\ell^{p+2}\chi_\ell^{-2}
   =\ell(1-p q_p(\ell))\\
K^{\rm act}&\ell^{2p+1}\chi_\ell^{-2}=\ell .
\end{array}
\tag{1622.14}
$$
因为 $\chi_\ell^2=[\ell]^2$ 且 $[\ell]\equiv\ell^p\bmod p^2$。
真实 scalar $[\ell]$ 的 $R_h=\ell^{p-1}=1+p q_p(\ell)$ 正好恢复相邻两行。所有 Teichmüller 因子及原 return 保留。

## 4. 实际 ν 的全主部和 Tate 常数唯一重构

R1611 对同一个实际 h 已付
$$
\mathfrak f_t-\mathfrak f_s=\nu_h-\nu_h^p,\qquad
\mathfrak f=v_2/h^{p+1}
=\frac{\mathcal V_p(b^3)}{r^{2k}A^{p+1}}.
\tag{1622.15}
$$
上标 $p$ 只在所显示的 $\nu_h$ 上；不 Frobenius 外部测试、Hecke kernel 或整个 pullback。短框 scalar 变换与 strict 典型化相容，使
$c_{p,h}/(\lambda_hH_s)$ 权零。因此它沿 R1555 的 good／$b$ 交叠确为同一个函数，不添 CM root 单位。

先在实际 fine prime-to-$p$ correspondence 的每个 proper 几何连通分量上工作。$\nu_h$ 在 fine SS 点至多简单极，在其它有限点及 cusp 正则。若 $z$ 是任一 fine SS 参数，写 $F_h=\mathfrak f_t-\mathfrak f_s$，则
$$
\boxed{\quad
\operatorname{PP}_{z=0}\nu_h
=\frac{[z^{-1}]F_h}{z},\qquad
[z^{-p}]F_h=-([z^{-1}]F_h)^p.
\quad}
\tag{1622.16}
$$
其它负幂为零。存在性由原实际 h 给出；不假设任意主部满足 Mittag–Leffler 条件。

在同标记 Tate cusp，用源靶真实不变微分写
$\omega_s=k_s\omega_{\rm Tate}$、
$\omega_t=k_t\omega_{\rm Tate}$，
而同源在乘法参数上是 $z_{\rm mult}\mapsto z_{\rm mult}^{a}$。
于是
$$
\lambda_h(0)=a\,k_t/k_s,\qquad
H_t(0)/H_s(0)=(k_t/k_s)^{1-p}.
$$
两端 nodal 短式的字面 Hasse 常数相同，虽不必整等于一，却在此比中严格消去。因此
$$
\boxed{\quad \nu_h(\text{cusp})=-q_p(a).\quad}
\tag{1622.17}
$$
对 degree-$\ell$ 的两种 Tate 分支分别为 $a=\ell,1$，即 $-q_p(\ell),0$；
一般 $a\mid N$。仅在 cusp 取值使用此式，不把两个 Tate 邻域的参数相等。
原 odd return 是同一椭圆曲线的标记同构，沿同一短框运输，不给额外常数。

每个 proper 对应分量有限且支配原 fine 模曲线，故含原标记 cusp 的一个提升。
相同全部主部的两个函数之差为常数；若还满足 (1622.15)，该常数在
$\mathbf F_p$，而 (1622.17) 锁定它。故 (1622.16–17) 唯一恢复原实际
$\nu_h$，包括此前 AS 方程本身看不见的算术常数。该论证没有将其重定义为任取一个 AS primitive。

## 5. 全部 CM／SS／∞ 的源界及实际 first-p 运输

对 $S\in W_{\rm poly}$，$\operatorname{Cent}(S)$ 全纯且 cuspidal。
在 fine correspondence 上乘 $\nu_h$ 后，仅能在 fine SS 有简单极。
完整 trace 保这个极界。三个 CM 点处，weight-$w$ 的同一 $\mu_3$ 作用
使 good 系数的 Laurent 指数为 $2\bmod3$；在至多简单极的范围中最低
可能为 $z^{-1}$。除以 $z^2$ 后是 $z^{-3}$，因此在 $b$ 线上至多
$(b-\xi)^{-1}$。内部 $A(s)=0$ 处 Cent frame 为单位，仍至多简单极。

Tate 处 $\nu_h$ 正则，乘 cusp section 及有限 trace 后仍 cuspidal，
故除 Cent frame 后的无穷极阶至多 $m-1$。综上
$$
\boxed{\quad
\mathcal N_N(S)\in\mathbf k[b,1/(rA)],\quad
\operatorname{pole}_{A=0}\le1,\quad
\operatorname{pole}_{r=0}\le1,\quad
\operatorname{pole}_\infty\le m-1.
\quad}
\tag{1622.18}
$$
可取分母 $rA$、分子次数至多 $p$。所有归一及 deck 是原 trace 的；
这里没有把三次 ramification 当作对应次数或用点数替有限 trace。

对 $S\in V$，沿原参考选 $\widetilde S,\widetilde{\bar{\mathsf H}_NS}\in\widetilde V$，
定义真多项式
$$
\Delta_N^G(S)=
\overline{\frac{\mathcal G_N\widetilde S-
            \widetilde{\bar{\mathsf H}_NS}}p}
\in W_{\rm poly}.
\tag{1622.19}
$$
两截面在模 $p$ 都是同一个原首中心；先在整全局 cusp 格中作差，
$p$-flatness 使其可整除 $p$，然后用 (1622.6)。改变允许参考只改变
(1622.19) 一个 $V$ 元素；其商类和下面的 $\mathfrak c$ 读数均线性且不变。

R1542 的实际 trace 现在准确成为
$$
\boxed{\quad
\mathfrak c_{\rm ord}(\bar{\mathsf H}_NS)
=\bar{\mathcal G}_N\mathfrak c_{\rm ord}(S)
 +[\Delta_N^G(S)-\mathcal N_N(S)]
\quad\text{于 }\overline R/V.
\quad}
\tag{1622.20}
$$
这没有将未知 Hecke 首 $p$ 矩阵设为零：其在该商中的差恰乘原 $V$。
实际 $P/p^2P$ 的完整矩阵仍用 R1560 的 $\Psi_*$。
由于 (1622.19) 无有限极，全部 double 主部齐变，simple／CM 主部只多
(1622.18) 的真实源。后者不是任意可选的 regular 或 off-kernel 补偿。

例如在内部 SS 的一条 étale 分支，若
$y=ax+bx^2+\cdots$、$\bar G_h=g_0+g_1x+\cdots$，
靶输入首 $p$ 主部为 $A_2/y^2+A_1/y$，而
$\nu_h=n_{-1}/x+O(1)$，则该分支对源主部的贡献为
$$
x^{-2}:\quad g_0a^{-2}A_2,
$$
$$
x^{-1}:\quad
g_0a^{-1}A_1+
(g_1a^{-2}-2g_0ba^{-3})A_2
-g_0n_{-1}S_t(0).
\tag{1622.21}
$$
再取原完整 trace 及 return。式中 $b$ 仅为该局部二阶 Taylor 系数，
不与全局坐标混用；外部 S 系数不取 Frobenius。
这与 R1611 的实际 double PP 检测相容，未另简化其 $\vartheta_s$。

## 6. 负 regular 商就是同一个 cusp 的单 p 槽

对全部 $S\in W_{\rm poly}$，保原 Igusa 微分
$$
\eta_S=\frac{S\,db}{uA}
=u^{-p}r^{2k}AS\,db.
$$
$\deg(r^{2k}AS)\le2p-2$，线性 Cartier 只可能保 $b^{p-1}$ 槽。
正侧的指数为 $2\bmod3$，该槽为零；负侧给原 (1622.2)。
因此完整微分恒等式为
$$
\boxed{\quad
C_{\rm abs}\sigma_{\rm coeff}(\eta_S)
=\mathfrak c(S_-)\,\eta_A,\qquad
\eta_A=db/u .
\quad}
\tag{1622.22}
$$
特别 $V$ 恰为该全空间的核，而非任意同维子空间。

在同一 Hodge frame 取真 weight-four cusp section
$$
F_{4,b}=12r,\qquad F_{4,F}=12z.
$$
它属于 R918 的同一 marked graph rank-one cusp 格，且
$\operatorname{Cent}(A)=\mathrm{Ha}\,F_4$ 模 $p$。
用原 canonical cusp，$t_\infty=1/b=c_\infty q_6+\cdots$、
$u=12b^2+\cdots$，得
$$
a_1(F_4)=-c_\infty/12\ne0.
\tag{1622.23}
$$
不将这个物理尺度改成 normalized eigenform 的首项一。

令 $\varepsilon=c_\infty^{1-p}$；CF.4–5 给
$\sigma(q_6)=\varepsilon q_6$。因 R1397.10 的
$\Phi^{\rm cusp}_{p+3}(\operatorname{Cent}S)=\eta_S$，
(1622.22) 的同尖读取准确为
$$
\boxed{\quad
\mathfrak c(S_-)
=-\frac{12\varepsilon}{c_\infty}\,
a_p(\operatorname{Cent}S).
\quad}
\tag{1622.24}
$$
$\varepsilon$ 只来自同一个 cusp 的算术运输；不是对外部 S 再取 Frobenius。
这里使用 Hasse 的模 $p$ Tate 展开一，不把字面整数 Hasse 的整展开当作一。

现在置
$$
\gamma_N(S)=\mathfrak c\bigl((\Delta_N^G(S))_-\bigr).
$$
按 R1257.13 的同一 odd return 相位 $j_0$，对 $p\nmid N$，标准 Hecke 的
$p$ 次 Fourier 系数只有 $a_{pN}$ 项。于是得到真正整除 $p$ 的公式
$$
\boxed{\quad
\gamma_N(S)=
-\frac{12\varepsilon}{c_\infty}\,
\overline{
\frac{\chi_N^{-1}\zeta_6^{j_0\epsilon_N p}
          a_{pN}(\operatorname{Cent}\widetilde S)
      -a_p(\operatorname{Cent}\widetilde{\bar{\mathsf H}_NS})}{p}
}.
\quad}
\tag{1622.25}
$$
分子先在同一整 cusp 展开环、原 Teichmüller 奇返和固定参考中作差；
然后除 $p$，最后取 $\varepsilon,c_\infty$ 的残类。两项各自不必为
$p^2$ 倍，也没有只取一个 mod-$p$ 系数再冒除 $p$。
所有 $N\le12p,(N,6p)=1$ 均在该有限读取内，无须新的数学程序或旧探针。

## 7. 直接代入实际负侧首 p 类

用 R1560 的真正正则生成元 $\Omega_*\in P_+/p^2P$，其
$T_e=\mathcal S\bar\Omega_*$ 在正侧，且
$$
\nu_{\rm ord}(\Omega_*)=
\widetilde T_e+p\widetilde{\mathcal R}_{\rm PP}(T_e)\pmod {p^2}.
$$
$\mathcal R_{\rm PP}$ 是 R1555 的原 proper rational function，
包括内部双极、简单极、三个 CM 简单极以及全部实际高 jet，
分母 $rA^2$；它不是仅由 (1622.16) 定义的新插值。

定义
$$
\mathcal B_N(T_e)=
\bar{\mathcal G}_N\mathcal R_{\rm PP}(T_e)
-\mathcal N_N(T_e)
-\mathcal R_{\rm PP}(\bar{\mathsf H}_NT_e).
\tag{1622.26}
$$
由 (1622.20)、R1555 的全边界及 (1622.19)，准确有
$\mathcal B_N(T_e)\in W_{\rm poly}$：全部 SS 双极、simple 和 CM 极先在
原 actual trace 中消去，余无穷界仍为 $m-1$。这也是一条完整主部关系，
不是只比较最高 SS 系数。

当 N 为 odd-return 指标，输出在负侧，其真实 regular 商为
$$
\boxed{\quad
\kappa_{\rm pol}(\bar{\mathsf H}_NT_e)
=\mathfrak c\bigl((\mathcal B_N(T_e))_-\bigr)+\gamma_N(T_e).
\quad}
\tag{1622.27}
$$
一般 $T_-\in V_-$ 用 R1560 的实际有限表达
$T_-=\sum_Nt_N\bar{\mathsf H}_NT_e$ 后，
$$
\boxed{\quad
\kappa_{\rm pol}(T_-)
=\sum_Nt_N\left\{
 \mathfrak c((\mathcal B_N(T_e))_-)+\gamma_N(T_e)
\right\}.
\quad}
\tag{1622.28}
$$
这些值不依赖有限 Hecke 表达，因为左边是同一实际
$\mathfrak c_{\rm ord}$ 的读数。右边的每一项均保留了来源：

- $\mathcal R_{\rm PP}$ 保原 $\mathcal B_s,L_s,\vartheta_s,H(\mathcal B_s(0))/p$；
- $\nu_h$ 用完整 AS 主部及实际 Tate 常数，不删 scalar 分支；
- $\gamma_N$ 用同一个全局整 cusp 格的单个 $pN$ Fourier 槽。

因此 (1622.27–28) 不是只改写抽象 cocycle：它把 R1560.21 中未拆开的
bare 首 $p$ 项，换成一个无 SS/CM 极、次数完全受控且具有 (1622.25)
单槽读取的真整模块项。所有有限 trace 和高权第一 $p$ 源仍保留。

## 8. 对同一 whole-MW 与固定 P 总式的消费和边界

R1542 的 actual 饱和子格仍为
$$
\mathcal M=\mathcal D h(-d_\zeta\Phi(M^{\rm sat}))\subset P,
\qquad V_{\mathcal M}=\mathcal S(\mathcal M/p\mathcal M).
$$
R1560 的 actual $\Psi_*(a)$ 给整个 $P/p^2P$；(1622.27–28) 可以直接代入
其中负侧 regular 商，再将同一个分子代入 R1608 的完整 analytic/static
收缩。无需改变任何 primitive、pointed frame、CM twister 或原实际几何点。

但同一 ordinary 商的计算与整个 whole-MW 允许类不同。
$W_{\rm poly}/V$ 的一维读数不支付剩余的 $V/V_{\mathcal M}$；
给定整 Hecke 输入 $a$ 的真实 $p$ 位仍应按 R1560.17 保留。
奇 Hecke 用于重构整个 P，不据此宣称保存 $\mathcal M$。
(1622.6) 的整高权 cusp 格也不等于 P，更不等于 $\mathcal M$。

原 R1608 全有限 trace、两 CM 接口、所有 simple/regular tails 和
static 项仍共同参与固定 $P=(p-1)D_0$ 的配对。
即使 R1611 的 double PP map 单射，也未由此证明该指定配对或其实际
even-Hecke 轨在这个像上为完美对偶。这里没有把一个非零 AS 母类、
一个单 Fourier 系数或一条 cusp 本征线当作最后非零。

所有整基运输继续用 R1560.23–27，故 I、$M^{\rm sat}$ 不变，
每个原 $z_j$ 只变一个 $pI$ 元素；不假设 $I/pI$ 注入
$\mathcal R/p\mathcal R$，也不删除 inactive 因子。
真正待证仍是同一原末列非包含。

## 来源与逐式核验

- R918 §§2–3、R1257 §§2–4、R1397 §§1–3、5–6：同一 graph/fine 曲线、
  Hodge/KS、整 cusp 格、原 return 与两个 canonical 权。
- R1486、R1555 §§2–4：真实 physical scalar、三个 CM good 图、
  全模 $p^2$ 有界根及原 cusp 参数；本文 §2 另证明整个 weight-$p+3$ 格。
- R1542 §§3–8、R1560 §§3–6：字面同源两端 H、Teich/KS 完整核、
  actual P 与 whole 允许格，以及全局生成元重构。
- R1611 §§2–5、9–11：实际 $\nu_h$、全局 AS 差、全部边界、
  原 Cartier 线性化与实际 double PP；本文始终保其完整 $\vartheta_s$。
- notes/2026-11-29-original-cusp-Frobenius-and-finite-Hecke-readout.md
  CF.1–5：同一 $c_\infty,\varepsilon,q_6$。
- R1555.19–25、R1608：实际全 principal parts、有限多项式商与完整 fixed-P 迹。

O2 独核了三中心系数的整 Teich 进位、(1622.10–11) 的方向、
真正全局 cusp 差除 p 后的 SS 正则性、CM 的 $z^2$ 与无穷次数界、
(1622.22–25) 的唯一 Cartier 槽、$-c_\infty/12$ 及全部 odd-return 相位。
全文纸证，未执行数学程序；未重跑任何已登记探针。


### root 定稿独立复核

root 回读 R1397 的原 KS/两个 cusp frame、R1555 的 CM 与无穷全边界、R1560 的实际生成元与完整 Hecke 分子，并对照 CF.1–5 的同尖算术相位。CM 稳定子使 weight-$p+3$ good 系数为 $2\bmod3$ 次，整除 $z^2$ 后才降到 $b$；在 cusp 由 $w-(m+4+\deg S)\ge1$ 再得 $\deg S\le m-1$。原两 deck 遂给全部整 $W_{\rm poly}$，没有把它认作秩少一的纯格。

$H=r^k\mathcal A$ 逐因子给 $K^0=G/R$；原实际 $R^2$ 因子再给 $K^{\rm act}=GR$，故正负首 $p$ 号固定。root 另核三个 scalar 中心及 $[\ell]\equiv\ell^p\bmod p^2$ 的进位；Tate 同源的 $a$ 与两短框的 Hasse 比给真实 $-q_p(a)$。全部 AS 主部只可有一次与 $p$ 次极，proper 几何连通分量上的常数再由这个实际 cusp 值锁定。

Cartier 输入 $r^{2k}AS$ 的次数至多 $2p-2$，只留 $b^{p-1}$；其正、负三次字符分别给零和原 $\mathfrak c$。同尖 $\eta_A=db/u$ 的首项为 $-c_\infty\,dq_6/12$，再与 CF 的 $\varepsilon$ 配合，得 (1622.24)。分子先在整 cusp 格除 $p$ 才读 $a_{pN}$，所有返回相位和字面 Hasse 的整系数未删除。

最后按 R1560.12、17–21 的同一实际 $\Omega_*$ 和 $a\bmod p^2$ 代入；(1622.26) 的全部极是由该实际共链关系消去，再判定其多项式次数。这里仅付负 regular 商的明确来源，仍保 whole 的 $V/V_{\mathcal M}$、实际高源和整个 $I/pI$；单 Fourier 槽不替原 fixed-$P$ 总收缩。全文纸证，无数学程序。
