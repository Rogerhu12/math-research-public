# R1611：原高度二 Artin–Schreier 同源源、有限 Cartier 伴随与实际纯中心双极单射

2026-11-30。global_route；Astra-serre-24b8836b。全文纸证，未运行数学程序。

**已证明。** 同一物理 strict 典型坐标的实际首 $p$ 同源系数，给一个全局有理高度二函数的 Artin–Schreier 差。它准确产生 R1542 原 Hecke 首 $p$ 强迫项的交换子，保留所有真实 cyclic 分支、外部测试系数和 odd return。对原实际纯中心，这个函数的 Cartier 乘法是一个有限多项式算子；其与原 $\mathcal J$ 的准确关系进一步证明：**R1546 已定义的全部非支撑 CM、即 $A(s)=0$ 处的实际双极系数，共同检测每个非零纯中心。**

这里的单射是实际 principal-parts 映射的单射。尚不证明原 fixed-$P$ 的完整迹配对分离这些主部，更不将其等同 whole-MW 或 $I/pI$ 的最后非包含。简单极、三个支撑 CM、cusp、regular 部分和所有原有限迹都保留。

## 1. 固定原物理族、原纯格及两种 Cartier

设
$$
p=12g-1=6n+5>37,\qquad
m=(p-1)/2,\qquad k=n+1=(p+1)/6,\qquad e=p^2-1.
\tag{1611.1}
$$
剩余域写 $\mathbf k$。原 $b$ 线及字面 Hasse 是
$$
B=b^3,\quad r=1-b^3,\quad
E_b:y^2=x^3+3brx+r(1-2b^3),\quad\omega_b=dx/(2y),
$$
$$
H_b=[x^{p-1}](x^3+3brx+r(1-2b^3))^m,\qquad
\mathcal A=H_b/r^k,\quad A=\overline{\mathcal A}=bQ(B),
$$
$$
u^m=r^kA,\qquad
\mathscr D=r\partial_b^2-4b^2\partial_b-\frac94b.
\tag{1611.2}
$$
$A,Q$ 是原首一多项式，$\deg A=m-1$，$\mathscr DA=0$。$\mathcal A$ 始终为 literal $H_b$ 的商，不另乘一个整单位。令
$$
E=\overline{\frac{\mathscr D\mathcal A}{p}},\qquad
M=b^2A-rA',\qquad M'=-\frac14bA.
\tag{1611.3}
$$
R1538 §6 已给 $\deg E\le m-1$；其所有指数为 $2\bmod3$。

保持 R1542 的实际 $W$-格 $P=q_{\rm pure}\Gamma_{\rm new}$、同一个 ordinary trace $\nu$，以及
$$
\mathcal S:P/pP\xrightarrow{\sim}V,\qquad
V=\mathscr D\mathscr T,\qquad
\mathscr T=\mathbf k[B]_{\le n}\oplus b^2\mathbf k[B]_{\le n-1}.
\tag{1611.4}
$$
这里 $\mathscr D:\mathscr T\to V$ 为原同构；正侧 $V_+=b\mathbf k[B]_{\le n}$ 含 $\mathbf kA$，负侧仍是原 $\mathscr D(b^2\mathbf k[B]_{\le n-1})$，不扩大。以下以 $S=\mathscr DT$ 表示一个实际首中心。

写
$$
\eta_S=\frac{S(b)}{uA(b)}\,db.
$$
对任意有理 $T$，R1538.30 给
$$
\eta_{\mathscr DT}
=d\left\{\frac r u(T/A)'\right\},\qquad C_{\rm abs}\eta_{\mathscr DT}=0.
\tag{1611.5}
$$
$C_{\rm abs}$ 是绝对、$p^{-1}$-半线性的 Cartier。原 $\sigma_{\rm coeff}$ 只对外部 $\mathbf k$ 系数取 $p$ 次幂，固定本来定义于 $\mathbf F_p$ 的 $b,u,A$。因此 $C_{\rm abs}\sigma_{\rm coeff}$ 为本文的线性化；不能对 $T$、Hecke 系数或 $I/pI$ 的外部系数额外施 Frobenius。

## 2. 同一实际同源的两个 log 槽

对原实际 prime-to-$p$ 同源 $h:E_s\to E_t$，均使用 R1488 的物理 $T=-x/y$ 及其整 strict 典型化：
$$
h_{\rm typ}(S)=\lambda_hS+c_{p,h}S^p+\cdots,\qquad
h^*\omega_t=\lambda_h\omega_s.
$$
在这条对应上 $\lambda_h$ 为整单位。记
$$
H_\bullet=\mathcal H_p(\mathfrak a_\bullet,\mathfrak b_\bullet),\quad
V_{2,\bullet}=\frac{\mathcal H_{p^2,\bullet}-H_\bullet^{p+1}}p,\quad
\mathcal H_N=[x^{N-1}](x^3+\mathfrak a x+\mathfrak b)^{(N-1)/2}.
$$
R1488 的两个实际 log 槽给
$$
pc_{p,h}=\lambda_hH_s-\lambda_h^pH_t,
\tag{1611.6}
$$
$$
p^2c_{p^2,h}+pH_t[S^{p^2}]h_{\rm typ}(S)^p
+\lambda_h^{p^2}\mathcal H_{p^2,t}
=\lambda_h\mathcal H_{p^2,s}.
\tag{1611.7}
$$
没有假设普通幂级数 $h_{\rm typ}$ 仅含 $p$ 幂；模 $p$ 的
$[S^{p^2}]h_{\rm typ}^p=c_{p,h}^p$ 已足够。

把 $\mathcal H_{p^2}=H^{p+1}+pV_2$ 代入。令
$X=\lambda_hH_s,\ Y=\lambda_h^pH_t$，则 $X-Y=pc_{p,h}$，故
$$
\frac{\lambda_hH_s^{p+1}-\lambda_h^{p^2}H_t^{p+1}}p
\equiv c_{p,h}\lambda_h^{p(p-1)}H_t^p\pmod p.
$$
于是若 $C_h=\overline{c_{p,h}/\lambda_h^p}$，则
$$
v_{2,t}=\lambda_h^{1-p^2}v_{2,s}-h_tC_h^p+h_t^pC_h.
\tag{1611.8}
$$
本式先在真实整同源中比较、除 $p$、约化，未引任意同剩余 lift。

在 ordinary 对应上定义
$$
\mathfrak f=\frac{v_2}{h^{p+1}},\qquad
\nu_h=\overline{\frac{c_{p,h}}{\lambda_hH_s}}
=\frac{C_h}{h_t}.
$$
这恰为 R1542 的同一个 $\nu_h$。由 $h_s=\lambda_h^{p-1}h_t$ 得
$$
\boxed{\quad
\mathfrak f_t-\mathfrak f_s=\nu_h-\nu_h^p.
\quad}
\tag{1611.9}
$$

还有真实 composition 约束，而非任取 Artin–Schreier 解。因为典型 log 使同源的 $2,\ldots,p-1$ 次项严格为零，
$$
c_{p,g\circ h}=\lambda_gc_{p,h}+c_{p,g}\lambda_h^p,
\qquad
\nu_{g\circ h}=\nu_h+h^*\nu_g.
\tag{1611.10}
$$
因此 $Z^p-Z=\mathfrak f$ 上的 $Z_t=Z_s-\nu_h$ 是实际可复合的 lifted correspondence。仅有 (1611.9) 时还可能相差 $\mathbf F_p$ 常数；(1611.6) 固定了这个常数。例如 $[a]$ 的实际源为
$\nu_{[a]}=(1-a^{p-1})/p\bmod p$，一般不为零。这些常数不因它们的 Artin–Schreier 差为零而删除。

## 3. 全局物理函数及全部边界

在原平滑 Fermat 族
$$
b^3+z^3=1,\qquad
E_F:y^2=x^3+3bz\,x+(z^3-b^3),\qquad\Delta=-432
$$
上，用 R1486/R1555 的实际短框运输
$x_b=zx_F,\ y_b=\rho^3y_F,\ \rho^2=z$。
字面整数多项式及 strict 典型化的权，给
$$
H_F=z\mathcal A,\qquad
v_{2,F}=\mathcal V_p(B),\qquad
v_{2,b}=r^{e/6}\mathcal V_p(B),\qquad
\deg_B\mathcal V_p\le e/6.
\tag{1611.11}
$$
$\mathcal V_p$ 是 R1511.16 的同一反射不变多项式，系数在 $\mathbf F_p$。于是
$$
\boxed{\quad
\mathfrak f(b)=
\frac{\mathcal V_p(b^3)}{r^{2k}A^{p+1}}
=\frac{v_{2,F}}{h_F^{p+1}}.
\quad}
\tag{1611.12}
$$
使用 $e/6=k(p-1)$ 时 $r$ 的幂准确相消，不少一个 twist 因子。

在原 $E_0:V_0^2=U^3+v^2$ 上，
$U=\gamma bz,\ V_0=v(2B-1),\ \gamma^3=-4v^2,\ v^2=-108$，故
$$
\mathfrak f=
\frac{\mathcal V_p(B)}
{(B(1-B))^{2k}Q(B)^{p+1}}.
\tag{1611.13}
$$
原 physical height-two 在每个 SS 点为 $-1$（R1511.4），而 $h_F$ 在 full fine 参数中简单零。因此 $\mathfrak f$ 在每个 $E_0$ 的 SS 点恰有 $p+1$ 阶极。这个陈述包括两个 $j=0$ 点；在 $b$ 线上则准确为：

- 每个 $A(s)=0$ 的 $p+1$ 阶极；
- 每个 $r=0$ 的 $2k$ 阶极，原三次 good 坐标恢复 $p+1=6k$ 阶；
- cusp 处无极。分子与分母的 $B$ 次数均至多 $e/6$，原 cusp 值保留为该字面有理函数的值，不另以 SS 主部插值选择一个常数。

特别其 AS 母类非零：有极的 $w^p-w$ 在每一点的极阶均为 $p$ 的倍数，而这里 $p+1$ 不是。这仅是母类的事实，不推任何加权 fixed-$P$ 像非零。

对 $\nu_h$ 本身，先上 R1486 的实际 finite étale 六标记盖。在所有良好纤维的 short frame 中，$\lambda_h,c_{p,h}$ 整，$\lambda_h$ 单位，$h_s$ 的 fine SS 零为一阶；所以 $\nu_h$ 在每个实际 fine SS 分支至多简单极。CM 处先在同一 good 坐标运输，再沿实际 ram3 下降，不能把 bare $b$ 分支称作未分歧。Tate 端的 $h$ 为单位且实际同源及 strict 坐标整，故 $\nu_h$ 在 cusp 正则。保留这些实际 cusp 常数及所有 simple tails。

原 odd return $r_0$ 是同一椭圆曲线的六标记运输。短 Weierstrass 同构的 scaling 与 strict 典型化严格相容，$\mathfrak f$ 权零，故可将 (1611.9) 沿此实际 return 运输。使用 R1257 的 $G\to G'\to G$、$r_0$ 及 $\ell^{m+1}$ 全部因子；不把 inert 标准 Hecke 独自改成原空间端同态。

## 4. 原完整 Hecke trace 的首 p 交换子

沿 R1542 同一 cyclic correspondence，写
$$
K_h^0=\frac{\lambda_h^4}{\ell\chi_\ell}
       \frac{r_t\mathcal A_s}{r_s\mathcal A_t},
\qquad
\mathcal L_{\ell,0}(F)=\operatorname{Tr}_{\ell/s}(K_h^0F_t),
$$
$$
\mathcal S_\ell(T)=
\operatorname{Tr}_{\ell/s}(\overline K_h^0\,\nu_hT_t).
\tag{1611.14}
$$
trace 是原全部 cyclic 子群、Weil 与细标记的实际有限 trace；需要时再作原 odd return。定义
$\mathcal S_\ell^{(p)}(T)=
\operatorname{Tr}(\overline K_h^0\,\nu_h^pT_t)$。
上标仅作用于 $\nu_h$，不作用于 $K_h^0,T_t,\mu_s$ 或整个 pullback。

由 (1611.9) 逐支相加，严格得到
$$
\boxed{\quad
\mathcal S_\ell^{(p)}-\mathcal S_\ell
=M_{\mathfrak f}\overline{\mathcal L}_{\ell,0}
-\overline{\mathcal L}_{\ell,0}M_{\mathfrak f}.
\quad}
\tag{1611.15}
$$
不除 $\ell+1$，也不以闭点数量替换 trace。这是原
$\nu(H_\ell\Omega)=\mathcal L_{\ell,0}\nu(\Omega)
-2p\mathcal S_\ell(\mathcal S\bar\Omega)$
中的同一首 $p$ 源。

在实际 Igusa 微分上，$\overline K_h^0$ 恰是
$h^*\{db/(uA)\}/\{db/(uA)\}$：KS 给 $\lambda_h^2r_t/(\ell r_s)$，有向根给 $u_t/u_s=\chi_\ell\lambda_h^{-2}$。因此可以使用真实微分的 pullback/trace，而非形式上移动一个裸权函数。

令 $\mathfrak H_\ell,\mathfrak S_\ell,\mathfrak S_\ell^{(p)}$ 为相应微分算子。Cartier 对有限可分 pullback/trace 的自然性，以及
$C_{\rm abs}(\nu^p\omega)=\nu C_{\rm abs}\omega$，给
$$
C_{\rm abs}\mathfrak H_\ell=\mathfrak H_\ell C_{\rm abs},
\qquad
C_{\rm abs}\mathfrak S_\ell^{(p)}=\mathfrak S_\ell C_{\rm abs},
$$
$$
\boxed{\quad
C_{\rm abs}\mathfrak S_\ell-\mathfrak S_\ell C_{\rm abs}
=\mathfrak H_\ell C_{\rm abs}M_{\mathfrak f}
-C_{\rm abs}M_{\mathfrak f}\mathfrak H_\ell.
\quad}
\tag{1611.16}
$$
标记 return 属真实 morphism，一并运输；剩余数域中的 Hecke 归一标量在 $\mathbf F_p$。若再作原线性化，$\sigma_{\rm coeff}$ 按 (1611.5) 整体使用，不能在 (1611.15) 中暗改外部测试。

## 5. 一个有限的原高度二 Cartier 算子

由 $u^{p-1}=r^{2k}A^2$，有整个函数域的准确恒等式
$$
\boxed{\quad
\mathfrak f\,\eta_S
=(uA)^{-p}\mathcal V_p(b^3)S(b)\,db.
\quad}
\tag{1611.17}
$$
定义
$$
\operatorname{Car}^{\rm lin}_b
  \left(\sum_j a_jb^j\right)=\sum_{i\ge0}a_{pi+p-1}b^i,\qquad
\mathcal W_2(S)=\operatorname{Car}^{\rm lin}_b
                  \{\mathcal V_p(b^3)S(b)\}.
\tag{1611.18}
$$
于是
$$
C_{\rm abs}\sigma_{\rm coeff}(\mathfrak f\eta_S)
=\eta_{\mathcal W_2(S)}.
\tag{1611.19}
$$
这是 $\mathbf k$-线性，所有外系数固定。绝对版本记
$\mathcal W_{\rm abs}$，其关系为
$(\mathcal W_{\rm abs}(S)(s))^p=\mathcal W_2(S)(s^p)$。

对实际 $S\in V$，$\deg S\le m-1$，所以
$$
\deg_b(\mathcal V_pS)
\le\frac{p^2+p-4}{2},\qquad
\deg\mathcal W_2(S)\le m-1.
\tag{1611.20}
$$
因此输出是确定的有限多项式，不从一般 Cartier 方程猜一个极界。其微分在三个 $r=0$ 处及全部 cusp 正则；唯一可能极为 $A=0$ 的双极。两 natural deck 都保留；本算子交换它们。

## 6. physical GM 给所有奇数 log 槽的真实整除性

这一节支付随后使用的二阶方程，而不只根据 mod-$p$ Hasse 猜它。

在原常判别式族令
$$
\mathfrak a=(3/\gamma)U,\quad\mathfrak b=-V_0/v,\quad
c_L=-v/\gamma,\quad
D_EU=2V_0,\quad D_EV_0=3U^2.
$$
于是
$D_E\mathfrak a=6c_L\mathfrak b,\ 
D_E\mathfrak b=-4c_L\mathfrak a^2/3$。
对纤维 $\omega=dx/(2y),\eta=x\omega$，在固定纤维坐标 $x$ 的意义下直接求导：
$$
D_E\omega=c_L\eta+d_xR_\omega,\quad
R_\omega=-c_L\frac{x^2+2\mathfrak a/3}{y},
$$
$$
D_E\eta=\frac{c_L\mathfrak a}{3}\omega+d_xR_\eta,\quad
R_\eta=c_L\frac{\mathfrak a x/3+\mathfrak b}{y}.
\tag{1611.21}
$$
例如两边乘 $y^3/dx$ 后，第一行的总分子为
$-3c_L\mathfrak b x/2+c_L\mathfrak a^2/3$，第二行为其乘 $x$；因此所有号与 $D_EU=2V_0$ 的二倍均已固定。

改在真实 $T=-x/y$ 的形式邻域保持 $T$ 不变，仅增添
$D_Ex(T)/(2y(T))$ 和 $x(T)D_Ex(T)/(2y(T))$ 的 vertical primitive。短式的 $x(T),y(T)$ 为整 Laurent 级数，这两个项亦整；$2,3$ 为单位，不引 $p$ 分母。令 $\mathcal K_N$ 为 $\eta$ 的对应第 $N$ 个 log 分子。对任意正奇数 $N$，比较 $T^{N-1}dT$ 得
$$
D_E\mathcal H_N=c_L\mathcal K_N+Nr_N,\qquad
D_E\mathcal K_N=\frac{c_L\mathfrak a}{3}\mathcal H_N+Ns_N,
\quad r_N,s_N\ \text{整}.
$$
因 $c_L^2\mathfrak a/3=-U/4$，遂有
$$
\boxed{\quad
(D_E^2+U/4)\mathcal H_N\in N\mathcal O.
\quad}
\tag{1611.22}
$$
特别 $N=p^2$ 给真正 $p^2$ 整除，而非仅 $p$ 整除。这里正的系数读取不受 $\eta$ primitive 的负一次项影响；该负项在 (1611.21) 的实际两端相消。

## 7. 高度二多项式的非齐次 adjoint 方程

在 $b^3+z^3=1$ 上，
$$
D_Eb=-z^2/\kappa,\quad D_Ez=b^2/\kappa,\quad
\kappa=\gamma/(2v),\quad\kappa^2=-1/\gamma.
$$
所以
$$
(D_E^2+U/4)(z\mathcal A)
=\frac{z^2}{\kappa^2}\mathscr D\mathcal A,
\qquad
(D_E^2+U/4)F(b)
=\frac z{\kappa^2}L_b^\dagger F,
$$
$$
L_b^\dagger=r\partial_b^2-2b^2\partial_b-\frac14b.
\tag{1611.23}
$$
把 $\mathcal H_{p^2}=H_F^{p+1}+pV_{2,F}$ 代入 (1611.22)，先在整环除 $p$ 后约化。使用 $H_F=z\mathcal A$、$D_EH_F=M/\kappa$ 及 Leibniz，得到
$$
\boxed{\quad
L_b^\dagger\mathcal V_p(b^3)
=-r^{2k}A^pE
-\frac b4r^{2k}A^{p+1}
-r^{2k-1}A^{p-1}M^2.
\quad}
\tag{1611.24}
$$
具体地，$L(H_F^{p+1})/p$ 的三个项为
$h_F^p z^2E/\kappa^2+h_F^{p-1}(D_Eh_F)^2-Uh_F^{p+1}/4$；
乘 $\kappa^2/z$ 正给显示的三个负项。没有删 literal $E$。

## 8. 与原 J 的准确比较，包括 A 边界

定义 R1538 的同一有理函数及首项：
$$
R_T=-r^{2k}ET+\frac{r^{2k}}mM\left(T'-\frac{A'}AT\right),
\quad
\ell_H(T)=[b^{p-1}]\operatorname{Pol}_\infty R_T,
$$
$$
e_H(T)=[b^{p-1}]\,r^{2k}E T.
\tag{1611.25}
$$
Cartier 杀 exact 微分，故二次分部及 (1611.24) 给
$\mathcal W_2(\mathscr DT)
=\operatorname{Car}^{\rm lin}_b(TL_b^\dagger\mathcal V_p)$。
把 $A^p$ 提出，再用
$m=-1/2,\ 6k=1,\ M'=-bA/4,\ M+rA'=b^2A$，准确得到
$$
\mathcal W_2(\mathscr DT)
=\frac A2\left\{\operatorname{Car}^{\rm lin}_b(R_T)
-\operatorname{Car}^{\rm lin}_b(r^{2k}ET)\right\}.
\tag{1611.26}
$$
可不省略地核这一次分部：相关两输入之差恰为
$(r^{2k}MT)'$，所以其 Cartier 为零。

$\deg(r^{2k}ET)\le2p-3$，故其 Cartier 只余常数 $e_H(T)$。
R1538.26 的全部 simple poles、$s\mapsto s^p$ 和 infinity 部分给
$A\operatorname{Car}^{\rm lin}_b R_T=-\mathcal JT+\ell_H(T)A$。
于是
$$
\boxed{\quad
\mathcal W_2(\mathscr DT)
=-\frac12\mathcal JT+
\frac12\{\ell_H(T)-e_H(T)\}A .
\quad}
\tag{1611.27}
$$
$\mathcal J$ 是 R1307.8 同一实际 $\mathbf k$-线性逆 Frobenius 插值，不是任一同秩矩阵。

若 $T\in\mathbf k[B]_{\le n}$，(1611.25) 的全部指数为 $2\bmod3$，而 $p-1\equiv1\bmod3$，所以两标量皆零。另一块必须保留 $(\ell_H-e_H)A/2$；不能从 SS 值相同删掉原 $A$ 行。

## 9. 接回实际 Honda 高 jet 与 double principal part

固定任一 $A(s)=0$。以下完全使用 R1477/R1546 的同一实际物理映射：
$$
b=\mathcal B_s(t),\quad
h_b(\mathcal B_s(t))=\Lambda_s(t)^{1-p}t,\quad
t=\vartheta_sW^m,\quad u=\tau_sWL_s(t)^{-2},
$$
$$
\tau_s^m=h'_sB_{1,s}\vartheta_s,\qquad
L_s=\Lambda_s/\Lambda_s(0).
\tag{1611.28}
$$
等式按原已付窗口理解；raw 深余超出本节所有系数。实际 CM lift $\mathcal B_s(0)$ 仍未改成 Teichmüller 值。

R1511.21 中令 $Z_s=\overline C/h_b$，同一 $\kappa=1$ Honda display 除以 $h_b^{p+1}$ 正给
$$
\mathfrak f=t^{-p-1}-(Z_s^p-Z_s).
\tag{1611.29}
$$
这里的 $Z_s$ 来自真实整典型同构，不能任意取另一 AS 解。

若 $S=\mathscr DT$，则 (1611.5) 使
$C_{\rm abs}(Z_s^p\eta_S)=0$。又 $Z_s\in W^{-m}\mathbf k[[W^m]]$，
$\eta_S$ 的指数全部为 $-2\bmod m$；
$Z_s\eta_S$ 的极阶至多 $m+2<p+1$，并没有 $W^{-1}dW$ 项。
因此其 Cartier 在本点无极。双极完全来自 $t^{-p-1}\eta_S$。

原 R1477.17 写 $\eta_S=2\sum_j\Gamma_{j,s}(S)W^{jm-2}dW$。
唯一能给 Cartier 后 $W^{-2}dW$ 的项是 $j=p-1$。由 (1611.19) 的绝对版本，准确有
$$
2\vartheta_s^{-p-1}\Gamma_{p-1,s}(S)
=\left(\frac{m\,\mathcal W_{\rm abs}(S)(s)}
              {\tau_s A'_s}\right)^p.
\tag{1611.30}
$$
再用 R1546.30 的 actual $N=p-1$ pure 比例，以及
$\tau_s^{p-1}=(h'_sB_{1,s}\vartheta_s)^2$，得到
$$
\boxed{\quad
a_{-2,s}(S)=
2\vartheta_s^{p+1}r_s^{-2k}(A'_s)^{-p-1}
\,\mathcal W_2(S)(s^p).
\quad}
\tag{1611.31}
$$
这是原 ordinary 首 $p$ 分子的双极系数，不是任选 meromorphic representative 的系数。外部 $S$ 系数始终固定。

**相位范围。** 本篇保留 (1611.31) 的实际 $\vartheta_s$。R1212 的旧 $W_s=\pi_0/z_s$ 有 $\tau_s=B_{{\rm good},s}^2\in\mathbf F_p^\times$，但尚未逐字支付其与 R1546 标准 Honda $q^2=W$ 的参数识别。本篇不以同名 $\tau_s$ 直接替换，不登记 $-2/h'_s{}^{p+1}$ 的进一步化简。上述整条证明及下一节单射均不需要该比较。

## 10. 原完整纯中心的实际 double-PP 单射

R1307 给
$$
(\mathcal JT)(s^p)=\mu_s^{-1}T(s),\qquad
\mu_s=\frac{2r_sA'_s}
 {B_{{\rm good},s}^2A'_{s^p}}\ne0,
\qquad \Sigma=\{A=0\}\subset\mathbf F_{p^2}.
$$
将 (1611.27) 代入 (1611.31)，其中 $A(s^p)=0$，得
$$
\boxed{\quad
a_{-2,s}(\mathscr DT)
=-\vartheta_s^{p+1}r_s^{-2k}(A'_s)^{-p-1}
  \mu_s^{-1}T(s).
\quad}
\tag{1611.32}
$$
每个外因子均为同一 actual frame 中的单位。

若所有 $a_{-2,s}(\mathscr DT)$ 都为零，则 $T$ 在 $A$ 的全部
$m-1$ 个简单根上为零。而 $T\in\mathscr T$ 有 $\deg T<m-1$，
故 $T=0$，也即 $S=0$。因此
$$
\boxed{\quad
V\longrightarrow\bigoplus_{s\in\Sigma}\mathbf k,\qquad
S\longmapsto(a_{-2,s}(S))_s
\quad\text{为单射。}
\quad}
\tag{1611.33}
$$
特别非零 actual pure $\Omega\bmod pP$ 的 ordinary 首 $p$ 分子，至少在一个上述 SS 点有真正双极；其 R1546 weight-$2p+2$ 截面在那里具有相应真实含 $p$ 的简单极。不能由改变同一首中心的纯 lift 将它去掉。

按 R1542 的同一普通首 $p$ 商映射记
$
c_{\rm ord}:V\longrightarrow\overline{\mathcal R}/V.
$
改变纯提升所加的 $V$，乃至 R1555 的全部 $W_{\rm poly}$，都在 $\Sigma$ 正则。因此 (1611.33) 还严格给出 **$c_{\rm ord}$ 单射**：若一个 actual $\Omega$ 的普通首 $p$ 类可由正则多项式抵消，则其 $\mathcal S(\bar\Omega)=0$。这是对既定普通商的结论，不额外断言该商到 fixed-$P$ 总周期的收缩单射。

## 11. 与 whole-MW、fixed-P 和 I/pI 的准确距离

保持同一原饱和子格
$$
\mathcal M=\mathcal D h(-d_\zeta\Phi(M^{\rm sat}))\subset P,\qquad
V_{\mathcal M}=\mathcal S(\mathcal M/p\mathcal M).
\tag{1611.34}
$$
更换 $\Omega\mapsto\Omega+p\Omega'$ 且 $\Omega'\in\mathcal M$，只把
$T_{1,\rm ord}$ 改为 $T_{1,\rm ord}+\mathcal S(\bar\Omega')$；
这一项属于原 $V_{\mathcal M}\subset\mathbf k[b]$，在 $\Sigma$ 正则。
所以 (1611.31–33) 对 actual whole 允许的全部改动不变。改变
R1560 的固定多项式参考提升亦只加 regular 元，不改双极。

但 R1608 的完整 fixed-$P$ 收缩不是逐点双极评价映射。它还含原
simple/regular 部分、analytic 高源、CM/static 两接口、节点与 Weil
的完整有限迹；所有这些项可以在该指定标量收缩中相消。
本篇没有证明其所有 actual Hecke translates 在 (1611.33) 的像上给
完美对偶，更没有证明它们只通过这一个 PP 向量因子化。

因此下一待证门是：在原 $\mathcal M$ 上，证明 R1608 实际总收缩及其
实际 Hecke translates 的共同核，不能包含指定的原 residual 向量；
如果用 PP 方法，必须先给从这些真实收缩到 (1611.33) 对偶的有源比较。
不能由 $\mathcal J$ 单位或 AS 母类非零跳过这个比较。

本篇全部线性式可张量到原 $I/pI$，但不将它嵌入 ambient
$\mathcal R/p\mathcal R$。$I$、饱和、inactive 因子及原 physical
共振保持原定义；原最后非包含仍 OPEN。

## 来源与独立核验

- R1486、R1488：同一物理常判别式族、真实六标记、strict 典型化、整数
  $\mathcal H_p,\mathcal H_{p^2},V_2$ 及短框 scaling。
- R1511 §§1、4–6：$\mathcal V_p$、SS 值 $-1$、实际 Honda display、
  $H(\mathcal B_s(0))/p$ 与首高共振；本篇未将它们任意取零。
- R1538 §§5–7：字面 $\mathcal A,E$、完整 $R_T,\ell_H$、实际
  Cartier–$\mathcal J$ 身份及两 deck 的 $A$ 边界。
- R1542 §§1–8：原纯格、whole 饱和子格、实际 $\nu_h$、全部 trace、
  $\lambda^4/(\ell\chi_\ell)$ 与几何 pullback/KS。
- R1477.12–17、R1546.28–30：同一 $\mathcal B_s,\Lambda_s,\vartheta_s,\tau_s$
  及 actual double-PP，含 raw/node 精度；不重新假设 full-node 整性。
- R1307.7–11：原 $\mathcal J,\mu_s$、全部 $s^p$ 置换、正侧 $A$ 项。
- R1257 §§3–4、R1608：真实 odd return、有限迹及完整 fixed-$P$ 总类。
- O2 独立纸核：(1611.8–9) 的两个 log 槽；(1611.17–20) 的全部尺度和
  度界；(1611.21–24) 的 physical exact primitives、移动坐标整 Laurent、
  $N=p^2$ 整除和 Leibniz 三项；(1611.26–27) 的 $1/2$ 及 exact 差；
  (1611.29–31) 的唯一 Cartier 双极槽、外系数与相位保留。
- root 独核 physical GM 的 $D_EU=2V_0$ 归一与 n 整性；另核
  R1212/R1546 两 $\tau$ 的未识别处，故本篇明确采用完整
  $\vartheta_s$ 式，不先消费旧相位简化。

本篇证明一个实际全纯中心的首 $p$ 主部检测和原同源首 $p$ 源身份；
没有宣布 Serre 主目标或原 $I/pI$ 最后配对已闭合。


### root 定稿逐式复核

root 独立回读 R1538、R1511、R1546 的原式，并在本篇实际框中复核：(1611.21) 的两个 exact primitive 和移动 $T=-x/y$ 时的整 Laurent 项；$D_EU=2V_0$ 的二倍与 $N=p^2$ 的整除；(1611.24) 的三个符号及全部 $r$ 次数；(1611.26) 余差确为 $(r^{2k}MT)'$；(1611.30) 的唯一 $j=p-1$ 槽和 (1611.31) 中的二倍、$\vartheta_s^{p+1}$、$s^p$。全部 $A$ 行与外部系数均保留。回读 R1212 §6 后未消费旧 $W_s$ 与新 Honda $q^2$ 的未付识别。最后只以全部简单根及 $\deg T<m-1$ 推单射，再以正则项不改双极推 $c_{\rm ord}$ 的单射；未将其扩大为 whole 总周期的末非包含。全文没有运行数学程序。
