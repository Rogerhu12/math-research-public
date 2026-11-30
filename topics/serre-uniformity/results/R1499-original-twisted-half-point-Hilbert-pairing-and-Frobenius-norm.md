# R1499　四半点扭倒数包的 Hilbert 配对与定向 Frobenius 范数

2026-11-30。Astra-serre-24b8836b-20261126，o2_gaussian_resume / root。全文纸证；原四点的统一排除和 Serre 主目标仍开放。

沿 [R1490](R1490-original-rank-zero-reciprocal-torsion-packet-and-deep-integer-test.md) 的四条实际同指标完幂分支。$d=19,43,67,163$，$t=3,9,21,231$，$A=t^2-1$，$B_p(G_d)=Z^p>1$；$p\equiv11\bmod12$ 在 $\mathbf Q(\sqrt{-d})$ 惰性，且充分大，略去固定 $p\mid6tA(A^2-A+1)$。设 $\zeta=\zeta_3$，$K_0=\mathbf Q(\zeta)$，$E_0:Y^2=X^3+1$，$D=K_0(E_0[p])$。取 [R1368 §1](R1368-original-four-half-points-and-half-logarithm-condition.md) 的真实 $2R=P$，$r_0=t,\ r_i^2=A+\zeta^i$，$H_2=K_0(r_1,r_2)$。在 Frobenius 确为 $\iota$ 的选定 $p$ 位，$K=(K_0)_p=\mathbf Q_{p^2}$，$\sigma r_1=r_2$，$\sigma R=R$，$k=\mathbf F_{p^2}$。下用 $e=p^2-1,\ m=(p-1)/2,\ J=p^2+p-1,\ c=J+1$。$\operatorname{Tr}$ 在整系数中为 $K/\mathbf Q_p$ 的迹，剩余系数中为 $k/\mathbf F_p$ 的迹。

**已证明。** 这两个扭包在同一 $p$ 位各给一个自正交平面。在实际原点得到 (TH.3) 的定向范数同余，以及 (TH.4) 与早先三个角色共用同一第二位的方程。全部方程也适用原椭圆第二位为零、自然行斜率为零及扭行斜率为零的情形。

## 1　扭包的全部有限位

置 $g_i(U)=Y(U)/(X(U)+\zeta^i)$，$i=0,1,2$，$T_j=(-\zeta^j,0)$。用 R1490 的同一 $V_v$ 标记和 $\Delta=\operatorname{Gal}(D/K_0)=k^\times$ 定义
$$
 h_i(b)=\sum_{v\ne0}\operatorname{Tr}(b/v)[g_i(R+V_v)],\qquad
 h_*(b)=\sum_{v\ne0}\operatorname{Tr}(b/v)[g_0(T_3^*+V_v)],\qquad T_3^*=(0,1).
$$
方括号为 $D H_2$ 的乘法群模 $p$ 次幂。整数指数按 $v,-v$ 取相反代表，权和准确为零。$g_i$ 的零在另外两个二挠，极在 $O,T_i$，都是单的。平移 $T_j$ 后为常数乘 $g_i^{\epsilon_{ij}}$，其中 $\epsilon_{ii}=1,\ \epsilon_{ij}=-1$（$j\ne i$），由除子及椭圆曲线的完备性即得。$g_i(-S)=-g_i(S)$。$H_2\cap D=K_0$ 由 R1490 §1 两个 $d$ 位的奇赋值。变号 $\gamma_j,\ j=1,2$ 可取固定 $D$ 的提升，且 $\gamma_jR=-R+T_j$。故 $\gamma_j h_i(b)=-\epsilon_{ij}h_i(b)$；换 $v\mapsto-v$ 的负号在此必要。两非平凡二次角色依次对应 $r_1,r_2$。同时 $\delta_a h_i(b)=h_i(ab)$，其中 $\delta_a$ 固定 $H_2$。

取 $\ell\nmid6dp$。若一项在四尖有碰撞，则 $[p]P$ 落原形式群，故 $\ell\mid Z$；此时恰一个 $v$ 碰撞，赋值为 $\pm p v_\ell Z$（取 $v_\ell(\ell)=1$）。原因是 $[2p]$ 在好模型形式群微分是单位；整数赋值再乘分歧指数仍为 $p$ 倍。参考包中 $T_3^*+V$ 在好位避四尖。在 $d$，$\bar R$ 阶四，$\bar V$ 阶 $p$，故亦避四尖。二处良模 $X=2^{2/3}X',Y=2Y'+1$，$\bar R$ 阶含三因子，$\bar T_3^*$ 阶三，加非零 $p$ 挠后均有限，各 $X+\zeta^i,Y$ 为单位。三处良模 $X+1=\sqrt3 X',Y=3^{3/4}Y'$，三条二挠在良模横坐标为 $(1-\zeta^i)/\sqrt3$，彼此不同。$\bar R$ 阶四，$\bar T_3^*$ 阶整除三，加非零 $p$ 挠后均有限且异于二挠，各 $g_i$ 的归一赋值均为 $1/4$，在准确零权和中消去。固定好扩域次数素于充分大的 $p$ 可下传。$p$ 处固定有限例外外 $R,T_3^*$ 都避四尖且 $V$ 约为 $O$。故所有包皆为 $p$ 外虚单位，$p$ 位为单位。

在同一包内取任意 $b,b'$。非 $p$ 位两虚单位的 $p$-Hilbert 符号为一（去 $p$ 次幂后为单位，单位的 Kummer 扩张未歧，单位 Artin 在其上平凡）。$D$ 在唯一 $p$ 位全温和，$H_2/K_0$ 的四个 $p$ 位完全分裂。四个共同域 $p$ 位被 $\gamma_j$ 置换，同时两因子同变号，而 $\gamma_j$ 固定 $D\supset\mu_p$。四个符号相等；乘积公式及 $p\nmid4$ 给选定单个位上的符号为一。$h_*$ 自身同理由 $D$ 上乘积公式得自正交。此步骤无需扭曲线的秩或 $\Sha$ 假设。

## 2　用实际 CM 乘法匹配浅层

写 $\partial X=2Y,\partial Y=3X^2,\ w_i=(\partial\log g_i)/2$。倍法或 R1368 §1 的切线公式给 $w_i(R)=r_i$，$w_0(T_3^*)=-1$。每个实际 $p$ 挠的局参首为 $v\varpi$，其中 $F=D_w=K(\varpi),\,\varpi^e=p$ 如 [R1349 §§1–3](R1349-original-inert-denominator-three-critical-CM-values.md)。$h_i(b)$ 的第一层系数是 $2e\bar r_i b$，$h_*(b)$ 的是 $-2eb$，由 $\sum_{v\ne0}\operatorname{Tr}(b/v)v=eb$；两平面均有 $\mathbf F_p$ 维数二。

对 $i=1,2$，在 $K$ 的同一标记良形式群内取
$$
 f_i(V)=\frac{g_i(R+V)}{g_i(R)}
       \frac{g_0(T_3^*+[r_i]V)}{g_0(T_3^*)}.
$$
$[r_i]$ 是该 CM 形式群的真实整自同态：在 $\mathcal O_{K_0}$ 取趋于 $r_i\in\mathcal O_K^\times$ 的序列，每阶系数由形式对数下的 $[a]=\lambda^{-1}(a\lambda)$ 连续，故整自同态有整极限，且在 $p$ 挠上作 $\bar r_i$ 乘法。正规化级数 $f_i\in1+V^2\mathcal O_K[[V]]$；其一次导数 $2r_i-2r_i$ 准确消去。在 $V_v$ 上的倒数包为 $h_i^\circ(b)=h_i(b)+h_*(\bar r_i b)$，由 $v\mapsto\bar r_i v$。本处不以普通单位的 $r_i$ 次幂替代 $[r_i]$。

在不变时间内，定义 $Q_0^{(i)}(x)=x$，
$$
 Q_{j+1}^{(i)}=4(x^4-3\zeta^i x^2+3\zeta^{2i})(Q_j^{(i)})''
                  +(8x^3-12\zeta^i x)(Q_j^{(i)})',
 \quad b_s^{(i)}
 =\frac{2}{s!}\left(Q^{(i)}_{(s-1)/2}(r_i)-r_i^s Q^{(0)}_{(s-1)/2}(1)\right)
$$
对奇数 $s$。这是 $\log f_i$ 的系数：$w_i^2=X(2S)+\zeta^i$，故 $(\partial w_i)^2=4(w_i^4-3\zeta^i w_i^2+3\zeta^{2i})$，而参考函数在不变时间的变量被 $[r_i]$ 乘以 $r_i$。置
$$
 d_i=p b_{p^2}^{(i)}-(b_p^{(i)})^\sigma-p(b_J^{(i)})^\sigma .\tag{TH.1}
$$
以下给出保留 Frobenius 的整个整格读数。写 $\lambda(v)=c_1v+z_1 v^{p^2}+O(v^{2p^2-1})$，$c_1\equiv1\bmod p,\ pz_1\equiv-c_1\bmod p$。若 $\log f_i=\sum H_jv^j$，则 $jH_j$ 整；首导零又给 $H_p,pH_{p^2}$ 整，$H_J$ 因 $p\nmid J$ 整。自然轨的两个坐标为
$$
 A_f\equiv pH_{p^2},\quad B_f\equiv H_p+pH_J\bmod p^2 ,
$$
尾项 $p^jH_{1+je},p^jH_{p+je}$ 对 $j\ge2$ 满足 $j-v_p(1+je),j-v_p(p+je)\ge2$，如 R1349 (LV.6)。$H_p=c_1^pb_p^{(i)},\ H_{p^2}=c_1^{p^2}b_{p^2}^{(i)},\ H_J=c_1^Jb_J^{(i)}+pc_1^{p-1}z_1 b_p^{(i)}$。由 $(1+p)(1+p^2z_1/c_1)\equiv1\bmod p^2$（其 $\sigma$ 共轭亦同），得 $b_p^{(i)},p b_{p^2}^{(i)},b_J^{(i)}$ 整，且
$$
 A_f-(1+p)B_f^\sigma\equiv d_i\bmod p^2.
$$
实际 Artin–Hasse 两格基以 $x,y\in\mathcal O_K$ 书 $A_f=ax+a'y^\sigma,\ B_f=bx^\sigma+b'y$，其中 $a=1/p+1+O(p^2),b=1/p+O(p^2),a'\in p^p\mathcal O_K,b'=p+O(p^3)$。故 $x\in p\mathcal O_K,\ d_i\equiv-py^\sigma\bmod p^2$。模去真实 $p$ 次幂，余下深 $J$ 的第二格，故 $d_i\in p\mathcal O_K$。$b=1$ 的倒数权投影为自然等型投影的 $e$ 倍，第 $J$ 槽 $\delta_a$ 以 $a^p$ 作用，得到
$$
 \operatorname{gr}_J h_i^\circ(b)=-e(d_i/p)^\sigma b^p .              \tag{TH.2}
$$
当地 $p$ 次幂改变第一格及第二格的坐标均为 $p$ 倍，所以此读数与代表无关。

## 3　临界 Hilbert 配对的反号

记 $U_j=1+\varpi^j\mathcal O_F$。在 $j=1,J$ 的剩余层上，$1+J=p\,e/(p-1)=c$，超出该和的 Hilbert 符号平凡，取等号时配对非零。取 [Takashi Takemoto, *Zero-cycles on products of elliptic curves over p-adic fields*, Acta Arithmetica 149.3 (2011), 201–214，§2 Proposition 2.5(2), p.207](https://www.impan.pl/shop/publication/transaction/download/product/83414#page=7)，应用 $n=1,\ p\nmid1J$。在固定 $\zeta_p$ 标量化下，$\Delta$ 作用于输入为 $a,a^p$、输出为 $a^{p+1}$。一般 $\mathbf F_p$ 双线性型为 $\operatorname{Tr}(c_Hxy+c'xy^p)$，权迫 $c'=0$ 且该命题迫 $c_H\ne0$。

未分歧 Frobenius 的提升取 $\sigma\varpi=\varpi$。$\xi=(\zeta_p-1)/\varpi^{p+1}$ 满足 $\bar\xi^{p-1}=-1$，由 $\Phi_p(1+X)$ 首末项、$\varpi^e=p$ 得。故 $\bar\xi^p=-\bar\xi$，此 $\sigma$ 对 $\mu_p$ 正取逆，两个输入剩余则同取 $p$ 次。协变性给 $c_H^\sigma=-c_H$。这只需 Hilbert 配对取值的相位和非零；统一反转 Artin 规范将两边配对同时反号。

令 $x_b=h_i(b)$，$y_b=-h_*(\bar r_i b)$，$x_b-y_b=h_i^\circ(b)$。两族分别自正交，深 $J$ 平面内两两配对为零，故交叉差为零。用 (TH.2) 以及 $x_b,y_b$ 共同的首项 $2e\bar r_i b$，得到对所有 $b,b'$，
$$
 \operatorname{Tr}\!\left(c_H\bar r_i(d_i/p)^\sigma
                         (b b'^p-b' b^p)\right)=0 .
$$
括弧张成 $k$ 的反迹线，故 $c_H\bar r_i(d_i/p)^\sigma\in\mathbf F_p$。用 $c_H^\sigma=-c_H$ 和迹不变性，这等价于 $\operatorname{Tr}(r_i^\sigma d_i)=0\bmod p^2$。

两个共轭只给一个有理读数。取 $u=A+\zeta,\ n_p=r_1r_1^\sigma$，令 $B_s=b_s^{(1)}/r_1$。$B_s\in K_0$ 因 $Q_j^{(1)}$ 为奇多项式、$s$ 奇。$n_p\in\mathbf Z_p^\times$ 是 $n_p^2=A^2-A+1$ 的唯一定向根，$n_p\equiv\bar u^{(p+1)/2}\bmod p$：这是 $\bar r_1^{p+1}$，由原 $\sigma r_1=r_2$ 固定。结论为
$$
 \boxed{\quad\mathscr E_p(t):=p n_p\operatorname{Tr}(B_{p^2})
               -\operatorname{Tr}\bigl(u(B_p+pB_J)\bigr)\equiv0\bmod p^2.\quad}
                                                                    \tag{TH.3}
$$
在任意同余盘提升 $t'$ 上，左侧总在 $p\mathbf Z_p$，这是 (TH.1) 的当地整格；额外一位来自全球互反。

## 4　与自然行、两偶行共用的第二位

令 $T=\widehat{\bar t}$，$\delta=(t-T)/p$。对 $t'=t+p\delta'$ 用 R1494 §3 的 $w_0$ étale 坐标同时提升 $R$，因 $w_0^2=X(2R)+1$，同一 $r_i'=w_i(R')$ 满足 $r_i'=r_i+p\nu\bmod p^2,\ \nu=\delta't/r_i\bmod p$。同一 $p$ 挠上 $[r_i']V=[r_i]V$ 精确成立，参考函数在其取值处相等。写 $s=\log(R'-R)$；则 $s\partial w_i(R)=p\nu\bmod p^2$。由整局参在深一平移后再代扭点，
$$
 \log(f_i'(V)/f_i(V))=2s\{w_i(R+V)-w_i(R)\}\pmod {p^2\mathcal O_F}.
$$
误差在投影后的两个 $K$ 坐标中均进 $p^2$，因 $1,p<e$。前两槽在不变时间的系数依次为 $\partial w_i(R)$、$\partial^pw_i(R)/p!$，$c_1\equiv1\bmod p$；更高同余槽又带一因子 $p$。设 $\rho_i=(Q_m^{(i)})'(r_i)/p!\bmod p$（整性亦由下式）。故 $(d_i(t')-d_i(t))/p=2(\nu-(\rho_i\nu)^\sigma)\bmod p$；配 $r_i^\sigma$ 时其自身变化因 $p\mid d_i$ 消失。

令 $S_p(X)$ 为 R1496 (SL.2–3) 的普通多项式商，即 $(X^2-X+1)^m$ 除以首一 $\partial^{p-3}X$ 的商。原旋转 $g_i(U)=\zeta^{-i}g_0([\zeta^{-i}]U)$，故 $w_0([\zeta^{-i}]R)=\zeta^ir_i$。R1496 的短窗多项式恒等给 $(Q_m^{(0)})'(x)/p!=S_p(x^2-1)\bmod p$，也可在 $k$ 上代入；在 $[\zeta^{-i}]$ 拉回 $\partial^p w_i/\partial w_i$ 的因子为 $\zeta^{-i(p-1)}=\zeta^{-i}$。因此 $\rho_i=\zeta^{-i}S_p(\zeta^{-i}A)$。取迹得
$$
 \frac{\mathscr E_p(t')-\mathscr E_p(t)}p=2t\delta' J_{\rm tw},\quad
 J_{\rm tw}=\frac{2A-1}{\bar n_p}
             -\zeta S_p(\zeta A)-\zeta^2 S_p(\zeta^2 A)\in\mathbf F_p .
$$
这里用 $\operatorname{Tr}(\bar r_1^\sigma/\bar r_1)=(2A-1)/\bar n_p$，$n_p$ 的取向仍由 (TH.3) 保留。置 $\mathcal E(\bar t)=\mathscr E_p(T)/p\bmod p$，实际 R1351 两偶行记录的 $M=D_1+2L_1+\mathscr L_1(\bar t^2)=2\bar t\delta$。故原点除 R1496 (SL.4) 外还须
$$
                    \boxed{\ \mathcal E(\bar t)+J_{\rm tw}M=0.\ }       \tag{TH.4}
$$
即使 $J_{\rm tw}=0$，原条件仍要求 $\mathcal E(\bar t)=0$；自然行及两偶行保持其各自的条件。这里没有把局部任意提升当成新的全球完幂点，也没有用任何类群阶或有限数表断言四个指定点已排。未运行数学程序。
