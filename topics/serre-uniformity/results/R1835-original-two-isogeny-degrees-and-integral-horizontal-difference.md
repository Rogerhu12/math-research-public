# R1835 两个不同次数真同源的整水平差与原完整第二行

**状态：已证明下述真同源差分公式；指定完整 N 非零仍待。**

2026-12-04，Astra-serre-c6b3cebf-20261204。沿 [R1833](R1833-original-seven-isogeny-horizontal-Abel-and-complete-second-row.md)，$p=6k-1\equiv11\bmod12$ 充分大，$h=(p+1)/2=3k$，$y=y_0\in\mathbf F_p^\times$ 是原饱和 whole 的共同首根，$r_M=n,d_+=2$。本文指定两对真实同源分支，它们在原 $\mathcal J_{\widehat y}$ 的模 $p^2$ 权上具有相同的剩余作用，而其差除 $p$ 有可规定为 $1$ 的实际值。随后在 Hecke 差的真正整 whole 输入上给出关于其余分支、两条完整 GH 括号和共同数字的一条强制等式。

## 一、原整 CM 槽的水平平凡化

保留 $b^3+s^3=1,\ X=s^3$，$b(0)=1$，$t=sG(X)/F(X)$ 和字面 $\mathcal A$。R1630.(4),(7)、R1678.(2) 的实际 $\Theta_{\rm phys}$ 是权 $w=2p+2$ 的亚纯模 $p^2$ 截面，在平滑 $\omega_{\rm rel}$ 框的标量为 $12s^3\mathcal A\nu_{\rm ord}$，该乘积在 good CM 正则，在内部 SS 至多有 $p$ 倍简单极。水平框取 $\omega_{\rm rel}/F$，故实际标量变为
$$
 S_\Omega(t)=12F^w s^3\mathcal A\nu_{\rm ord}(\Omega),\quad
 E(t)=\frac{F^p\mathcal A}{\mathcal A(1)G},\quad
 W_\Omega(t)=\frac{S_\Omega(t)}{\mathcal A(1)E(t)}.
$$
函数均在 $s=s(t)$ 读取。$E$ 常项一，由 R1264.(2) 有 $E=1\bmod p$ 至 $t^h$。因 R1264.(1) 给 $dt/ds=b^{-2}/F^2$，$-db=s^2 F^2dt$；R1651.(5) 的完整核是 $F^{p+1}\sum_{i=1}^k\binom{p+3/2}{3i}\widehat y^i t^{3i-h}$。将 R1693.(12) 的三个 CM 留数用相同的 $s$ 支作一次拉回（其分歧次数三已包括求和）得准确公式
$$
 \mathcal J_{\widehat y}(\Omega)=\frac1{12}\sum_{i=1}^{k}
 \binom{p+3/2}{3i}\widehat y^i[t^{h-3i}]W_\Omega(t)\pmod{p^2}.        \tag{1}
$$
事实上 $W_\Omega=12t s^2 F^{p+3}\nu_{\rm ord}$。临界 $i=k$ 保留。将右侧的读数记为 $\mathcal P_{\widehat y}$。对真正 pure 负约化 $T$，$\bar{\mathcal P}_y(\bar W_\Omega)=\mathfrak A_{-,y}(T)$，用 R1787.(4–5) 后、R1800.(6–8) 的同一首层标度。若 $\Omega$ 的正臂是 $p$ 倍，(1) 仍对完整两臂使用。

## 二、标记相同的两对水平端射

按照 R1833 在 $K=\mathbf Q(\sqrt{-3})$ 取 $a=2+\sqrt{-3}$，令 $a'=a+6p$，$N=a\bar a=7,\ N'=a'\bar a'=36p^2+24p+7$。后者正且 $\equiv1\bmod6$、$\equiv7\bmod p$，不要求素。$a,a'$ 的核皆为循环群：在 $O_K=\mathbf Z[\zeta]$ 中可取 $a=3+2\zeta$，$a'=3+6p+2\zeta$，两个系数互素；相乘矩阵第一列这两数互素，Smith 的首因子遂为一。共轭亦同。这些是 $C_N,C_{N'}$ 的真实分支，各自两核相异（两个共轭元之差 $2\sqrt{-3}$，其素因子不除 $N,N'$）。对一般指数用 R1630.(6–7) 的完整标准对应，几何归一是 $1/N$；等价地所有指数 $N$ 的子格按同一 $1/N$ 作 slash 和，这包括可出现的非循环子格。下文只从全部分支扣指定的两条；$N'$ 的其它水平核和非循环项同样保留。

写 $a$ 同时表示其在所给 CM $\omega_{\rm rel,0}$ 上的标量，$u=a/\bar a$，$u'=a'/\bar a'$，$d=\bar u^3$（此处 $\bar u$ 指 $u\bmod p$，域共轭在 $a,\bar a$ 上如前）。$\nu$ 是 $[a]$ 全六基变换的负角 pullback 特征。$a'\equiv a\bmod6$，故两者的 $\nu$ 一致；共轭核用 $\nu^{-1}$ 与 $u^{-1},(u')^{-1}$。R1833 以 R1486.(11) 的 $[\omega_0], [\eta_0]$ 识别了这些中心。水平框的规范更加精确：$[\omega_{\rm rel}/F]=[\omega_0]-t[\eta_0]/2$，所以同源对该目标框的拉回严格为 $a$ 倍源框，且目标坐标是 $ut$。权 $w$ 的真实 $\Theta_{\rm phys}$ 负角使用相同 $\nu$，因为图在三处的角色由同一 $T^2$ 的非零尖槽 $2\bmod3$ 锁定（R1699.(4)、R1777 §1；正角改相应角色）。因此 $C_N/\chi_N$、$\chi_N=[N]^h$ 的一条水平分支在 $W$-germ 上给
$$
     \mathcal W_a(t)=\frac{\nu a^{2p+2}}{N[N]^h}\frac{E(ut)}{E(t)}W_\Omega(ut).       \tag{2}
$$
式 (2) 只在给定角使用，混合 $\Omega$ 须先分别再合。$a'$ 用完全同值的 $[N']=[7]$。

定义明确的非零反固定数
$$
                  r=6(1/a-1/\bar a)\bmod p\in\mathbf F_{p^2},\qquad r^p=-r .
$$
有 $u'/u=1+pr\bmod p^2$；该式右的 $r$ 任取整提升。两个 $a^w/(N[N]^h)$ 的比为 $1+pr\bmod p^2$，因为 $a'/a=1+6p/a$、$N'/N=1+6p(1/a+1/\bar a)$，且 $w=2p+2\equiv2\bmod p$。$E(u't)/E(ut)\equiv1\bmod p^2$ 至所需阶，因 $E\equiv1\bmod p$。于是两条 (2) 相减除 $p$ 恰得 $r\nu\overline{a^w/(N[N]^h)}(1+t\partial_t)\bar W_\Omega(\bar u t)$。共轭支用 $-r,\nu^{-1},\bar u^{-1}$。这消去了 $W_\Omega$ 的全部未知首 $p$ 位、不同移盘未归一的整参考和 $E$ 本身的首 $p$ 位，并没有假定任一 Eisenstein 整数的 Fermat 商是单位。

按 (1) 逐槽读：$\overline{a^w/(N[N]^h)}\bar u^h=1$，因 $a^{p+1}=7\bmod p$，$u^h=(7/p)$。系数乘数 $1+h-3i=3/2-3i\bmod p$。设 $H^{\rm sel}_{a}$ 是 $a,\bar a$ 的两条 (2) 经 (1) 的总读数，$H^{\rm sel}_{a'}$ 同义。对纯负约化 $T$ 精确有
$$
 \boxed{\quad\overline{(H^{\rm sel}_{a'}-H^{\rm sel}_a)/p}
 =r\{\nu(3/2-3\theta_y)\mathfrak A_{-,y/d}(T)
       -\nu^{-1}(3/2-3\theta_y)\mathfrak A_{-,yd}(T)\}=:\mathscr E_y(T).\quad}       \tag{3}
$$
$\theta_y=y\partial_y$ 作用于对应移盘多项式。被选水平对的差先在整个 CM 槽模 $p$ 为零，才作除法。正 $p$ 补在这个**差**没有贡献，因其整正角的两个对应也相同模 $p$；它在下面的其余真实分支仍须计算。(3) 本身与 $\widehat y$ 的第二位无关。

## 三、其余分支在原 Hensel 门须支付的数

R1833.(3) 的五条行可同时再规定 $\mathscr E_y(T)=1$。确在相同 char-$0$ 短窗证书中，新增核的两处移盘分歧点已有 $-3/2$ 阶项（$-3\theta$ 的系数非零），R1833 的水平行在这两处只有 $-1/2$ 阶，另外四行在这两处正则。其余非代数项和有限化仍用 R1833 的 $W$ 与 $X(Y)$ 论证。$r$ 是固定非零数域元素的约化，仅排有限素数；同时取相反 CM 嵌入结果相同。于是仍在固定几个真实 $T_j=b^2X^{k-j}$ 上可取素域 $T$ 使
$$
 (L_-,\mathfrak A_{-,y},\theta_y\mathfrak A_{-,y},U_y,\mathscr H_y,\mathscr E_y)(T)
                                                     =(0,0,0,0,1,1).          \tag{4}
$$
如需唯一选取，按列号升序取第一个六阶单位主子式，按相同特征零短窗取整逆，见 R1833 §3 的进位处理。$T\in\bar{\mathcal M}\cap\mathscr T_-$，取真正的饱和整 whole 提升 $\Omega$。令
$$
   B_\Omega=(\mathsf H_{N'}-\mathsf H_7)\Omega\in\mathcal M,\qquad
   R_{\widehat y}(\Omega)=\mathcal J_{\widehat y}(B_\Omega)
                              -(H^{\rm sel}_{a'}-H^{\rm sel}_a).
$$
这 $R$ 就是 $N'$ 的**所有其余**分支减去七的**所有其余**分支，在原物理权 $w$ 及原六基下的总和，包括 $N'$ 的其余水平分支、其全部降支、所含非循环子格与七的六个降支。R1630.(7) 与 (1–2) 给此等式，亦允许从完整 $\Theta_{\rm phys}(B_\Omega)$ 中只减这四个局部有标记截面再读。即使某个其余分支有 $p$ 倍极，先在穿孔盘对整个差读取 (1) 即无逐枝整除问题。共同首根给 $\mathcal J_{\widehat y}(B_\Omega)\in pW/p^2$，(3) 给选定差亦在 $pW/p^2$，所以 $R$ 整体可除 $p$。

若整个原一阶检验真由共同 $\delta\in\mathbf F_p$ 通过，则必有**具体非零值**
$$
 \boxed{\quad \overline{R_{\widehat y}(\Omega)/p}
       -\bar K_\diamond^{-1}\{G_\star(\mathscr D\overline{B_\Omega})
                                 +\delta D(\overline{B_\Omega})\}=-1.\quad}    \tag{5}
$$
因 $N_y(\overline{B_\Omega})=-\bar K_\diamond\overline{\mathcal J_{\widehat y}(B_\Omega)/p}+G_\star$，在原整 $I$ 中先合计两 deck 后除 $p$，(3–4) 给 (5)。原 $T$ 的 $D=U_y=0$ 并不保证 $\overline{B_\Omega}$ 的这两行也零，故 (5) 保留 $\delta D(\overline{B_\Omega})$，$G_\star$ 中 R1807.(14–15) 的两个完整 GH 括号、临界 $i=k$、正则 Cauchy 项与在无限核写法下的两份同号上尾仍须在 $\overline{B_\Omega}$ 上取。如果用 R1809.(13) 的 $J_\pm^{(2)}$，则其 trace correction、$\log G+\tau$ 与 $\mathscr R(1+\theta)$ 随整式同步替换，不重计首位。原正 $p$ 补在 $R$ 中取 $\Omega$ 实际两臂的完整像。可另取整 pure 前驱 $Y'$ 满足 $\mathsf q Y'=B_\Omega$；R1809.(9a) 以靶臂 $\rho_N^\pm N\zeta_6^{j_0N}$ 把对臂 $a_{pN}(F^L_{Y',\mp})/p$ 全部合计除 $p$，加同一 $G_\star$ 即给左侧所比较的 $N_y$。换前驱只加真 CM 核。改变整 whole 提升只加 $p$ 倍原 whole 的共同首行，故 (5) 不依选择。

(5) 的 $-1$ 来自两个不同次数、同余六基的实际水平端射在权 $2p+2$ 的一阶差。尚未求出所余物理迹与两条 GH 行的总值，故没有证明 $N_y$ 在指定根离开共同导数线。全文纸证。
