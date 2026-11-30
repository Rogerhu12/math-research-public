# R1599　原第一次坏素数的级十六权 $p$ 球谐 theta、Fermat 全原函数与仿射 P3 双向判据

2026-11-30，会话 Astra-serre-24b8836b-20261126，o1_theta_resume / root。全文纸证。

取 $p=6k-1\equiv11\bmod12,\ p>37$，$N=k-1$。用 R1596 的整阶 $\mathscr H\subset K+K\mathbf j$，$K=\mathbf Q(\zeta_3)$，$N(a+b\mathbf j)=Na+2Nb$。$A_\eta(T)=\eta(\tau)^2,\ T=e^{2\pi i\tau/12}$；$\Phi=G I_A$ 仅在 R1552/54 所核安全槽可替换为 $-A_\eta I_G$。以下全展开一律用整的 $A_\eta I_G$。令 $d=2p-1,\ e=p-2,\ D_c(x)=1+2x^{p+1}$。在 R1596 全圆 $\mathcal C=\{x:x^{p+1}=-1/2\}$ 上用原 $R_1(x)=72(1+x^3)^{p-1}$，$P_\circ=P_{R_1}=V_{R_1}/D_c$。$P_\circ$ 次数 $\le e$，是 $x^3$ 的多项式；$P_\circ(s_{t^\#})=(a_t^2/\bar a_t)R_1(s_t)$ 全部是单位。$\sigma$ 表示对系数取 $p$ 次而固定形式参数。

## 一、满二标签的低权形式及所有坏倍数

置
$$
 L=\{a+b\mathbf j\in\mathscr H:b\equiv0\bmod2\},\quad
 L'=\{a+b\mathbf j\in L:a\equiv0\bmod4\},\quad
 P_\circ^h(a,b)=\sum_{j=0}^{e}P_{\circ,j}\bar a^{e-j}b^j.
$$
次数 $>0$，非零项有 $3\mid j$。以下有理整性均指 $p$ 处。以整数环中的任意 $p$ 整提升替换这些 $\mathbf F_{p^2}$ 系数即可在特征零定义输出并约化，保持 $3\mid j$ 的支撑。用实际 $\epsilon_2$（非二单位处为零）定义
$$
 \mathcal H_\circ(q)=\frac16\sum_{a+b\mathbf j\in L}\epsilon_2(a)
                    P_\circ^h(a,b)\,q^{Na+2Nb}.                    \tag{1}
$$
这是级 $16$、权 $p$、角色 $\chi_{-4}$ 的尖形式的约化。为核级数及角色，用四元数范数的极化内积 $[(a,b),(u,v)]=\operatorname{Tr}(a\bar u+2b\bar v)$。奇处 $L'$ 同 $\mathscr H$，其 Gram 判别式是二的幂（共轭的 Gram 与 R1596 的迹配对判别式绝对值相同），故奇处自对偶。二处 $O_{K,2}$ 不分歧、其迹对偶为自身；$L'_2=4O_{K,2}\oplus2O_{K,2}\mathbf j$，对偶为 $(O_{K,2}\oplus O_{K,2}\mathbf j)/4$。因此 $4(L')^\vee=\mathscr H$，级为十六（对偶可取 $a=1/4$），$\det L'=(2\cdot64)^2$，因为 $[\mathscr H:L']=4\cdot16$。$L/L'$ 的类都各向同性，指数按原 $a\bmod4$ 标定。$P^h$ 中每个单项仅含 $\bar a,b$，故 Euclidean Laplacian 为零；这是真的球谐而非任意高次 theta。正定偶格的带球谐各陪集 theta 给权 $2+e=p$ 的 Weil 表示尖形式，见 [M. Müller 原文 Th. 1.6.2, p.37](https://mkhmueller.de/thesis_mmueller.pdf)。对 $\Gamma_0(16)$，各向同性类的作用只是乘矩阵右下角（对偶/逆约定至多取逆）及判别模的二次角色，见 [Scheithauer 原文 Prop. 4.5, p.14](https://www2.mathematik.tu-darmstadt.de/~scheithauer/papers/weil.pdf)。四维正定、判别式为平方，格角色 $(\det L'/d')=1$ 于奇数 $d'$；这也由该文 Prop. 4.2 前的 $\chi_{L'^\vee/L'}$ 公式直接见：群阶为平方，只有二部，oddity 模八等于签名四，因而 odd $d'$ 给指数一。所用各向同性陪集的相位为一。$\epsilon_2(d'a)=\chi_{-4}(d')\epsilon_2(a)$ 给 (1) 的角色。所有 cusp 的整性可由陪集变换得，有限 Fourier 分母及阶均为二的幂。偶 $q$ 槽为零，因 $b$ 偶且 $a$ 要是二单位。对奇 $n$，每个 $L$ 元素的同规范 (1) 用左 $\mu_6$ 单位恰出现六次，$\epsilon_2(v)=v^3$，而 $P^h(va,vb)$ 的乘子是 $v^{2j-e}=v^3$。于是 $h_n=[q^n]\mathcal H_\circ=\sum_{\mathcal N_n}P^h_\circ(a,b)$。

对**所有**正整数 $n$ 有
$$
 [T^{3pn}](A_\eta I_G)=-\frac{n}{72r}\,h_n,\qquad
 U^{\rm lin}_p(A_\eta I_G)=-\frac1{216r}\,\theta_T\mathcal H_\circ(T^3). \tag{2}
$$
先取 $n$ 奇，沿 R1596.(2) 取升格的三进配对，这一步不需 $3n<p$。把单位输入改回字面齐次多项式
$F_h(x)=\sum_{Nz=1}E(x_0,y_0)(y_0+x_0x)^d$
（$x_0+y_0\mathbf j=(1+\mathbf j)z$），它在 $\mathcal C$ 与 $R_1$ 完全一致。若 $v$ 为范数 $pn$ 的规范元，模 $p$ 非零时秩一，左右范数 $p$ 因子依像/核线唯一；若是零矩阵，则所有原 $y^d$ 及用齐次矩阵给出的读数都为零，多重分解也只产生零。故原和是 $-1/(72r)$ 乘 $T_n^{(d)} V_{R_1}(0)$，包括 $p\mid n$（对非规范 $v$ 先分左单位轨；右乘规范元给相同的二标记）。对任何范数 $n$ 的规范矩阵 $u$ 有 R1596 的齐次整式
$U_u^{(d)}(D_c P_\circ)=n D_c U_u^{(e)}P_\circ$，
即使 $n=0\bmod p$ 或某个坐标为零也成立，因为
$c_u^{p+1}+2(\alpha x+\beta)^{p+1}=nD_c(x)$，可用齐次两变量先相乘。$x=0$ 给 $nP_\circ^h(\alpha,\beta)$。$n$ 偶时两侧都零。原 $p i$ 非 $3\bmod6$ 的槽仍全零（R1556 原 $\lambda$/二单位的支撑）；$\theta_T=T\partial_T$ 引入的因子为 $3n$。特别两次 $U^{\rm lin}_p$ 的所有槽为零，但此零亦从下节简单多项式原函数看出。


## 二、同一 Fermat 标记上的刚性原函数

令 $B=b^3,\ 1-B=s^3$，取 R1552 的原标记 $b\sim rT^{-2},\ s\sim-rT^{-2}$。沿 R1551/52，$S=S(w)$ 是次数 $\le k$ 的唯一算子输出，在全部 $B(1-B)P(B)=0$ 处 $S(\beta)=w(\beta)^p$；特别 $S(0)=0$。置 $T_w(B)=S(B)/B$，次数 $\le N$。对任何 $\deg T_0\le N$ 的多项式定义
$$
 \mathcal J(T_0;s)=\int_0^s T_0(1-v^3)\,dv,\qquad
 \kappa_\circ=-108r\,(r/C_p)^{1/p}. 
$$
这是实际有限多项式：幂只有 $3j+1,\ 0\le j\le N$，最大 $3k-2<p$，全分母单位。得到整条模形式恒等
$$
 \boxed{\quad\mathcal H_\circ^{\sigma^{-1}}(T^3)
     =\kappa_\circ A_\eta(T)^p\,\mathcal J(T_w;s).\quad}            \tag{3}
$$
系数逆 Frobenius 只作用在 $q$ 系数而不改变 $T$，这是绝对 Cartier 所需的相位。

证明。R1552.(1–2) 与 R1554.(3) 给 $\Delta^g w=A_\eta(b/A_\eta)^p C_p I_G$（$p=12g-1$），且绝对 $\mathcal U(\Delta^g w)=\Delta^g S$。所以
$\mathcal U(A_\eta I_G)=C_p^{-1/p}A_\eta\Delta^g S/b$。
对 (2) 取系数逆 Frobenius，用 $A_\eta\Delta^g=A_\eta^p\eta^4$ 以及 $d A_\eta^p=0$，得
$$
 d(\mathcal H_\circ^{\sigma^{-1}}(T^3)/A_\eta^p)
       =-216(r/C_p)^{1/p} S\,\eta^4\,dT/(Tb).
$$
$\eta^4dT/T$ 是满六曲线上的不变全纯微分，与 Fermat 标记微分 $db/s^2$ 的拉回成常数（R1554 §2 的同一个无歧四盖）；所取尖 $db/s^2\sim-2T\,dT/r$ 与 $\eta^4\sim T^2$ 给常数 $-r/2$。$db/(b s^2)=-ds/B$ 于是给 $\kappa_\circ T_w(1-s^3)\,ds$。

为固定 $p$ 次项，两边去 $A_\eta^p$ 后都是真正 $X(12)$ 上的几何函数。确 $\Gamma(12)$ 元素 $(a,b;c',d')$ 在 $z=\tau/4$ 上成为 $(a,b/4;4c',d')\in\Gamma_0(16)$，$d'\equiv1\bmod4$ 使 (1) 的角色平凡。$\eta(\tau)^2=\eta(12z')^2$ 在 $z'=\tau/12$ 时用 R1556 的级 $144$、角色 $\chi_{-4}$，同样平凡。$\mathcal H_\circ^{\sigma^{-1}}$ 也可选共轭系数的特征零提升，故这一结论在同一好层几何特殊纤维成立。$\eta^2$ 无仿射零而在每个宽十二的尖阶一（十二次方 $\Delta$）。(1) 的尖性及好约化说明左商在每尖极至多 $p-1$，且无他极。Fermat $s$ 在各尖极阶二，因原宽六曲线为无歧四盖，再宽六至十二指数二；于是右边 $\mathcal J$ 各尖至多 $2(3k-2)=p-3$ 阶极。相同微分的差是几何函数域中 $p$ 次幂，所有极阶 $<p$ 故为常数。所取尖，左商的指数全 $3-p=4\bmod6$（(1) 只有奇槽，$A_\eta=T(1+O(T^{12}))$）。$s\in-rT^{-2}(1+T^6\overline{\mathbf F}_p[[T^6]])$，右边所有幂 $3j+1$ 也只有 $4\bmod6$ 指数。没有常数槽，得 (3)。另 $\mathcal U^2(A_\eta I_G)=0$ 可由上面整微分的多项式原函数直接得到；未将此旧次数后果当成额外排除。

## 三、指定 $\chi$ 与原仿射偏置的双向判据

为区别尖的固定常数 $r$，把 R1589 的仿射输入多项式记为 $r_{\rm in}$。记 $a_0=2k,\ X=1-B,\ A=(1-B)P,\ G=-2(2B-1)P+6BXP',\ P_0=P(0)$。定义整多项式
$$
 T_{r_{\rm in}}(z)=-\frac1{P_0}[B^{a_0}]\,r_{\rm in}(B)X^{a_0-1}
                       \frac{A(B)-A(z)}{B-z},\qquad \deg_z T_{r_{\rm in}}\le N.
                                                                    \tag{4}
$$
被除数与 $B-z$ 在普通多项式环内整除。对每个 $A(\beta)=0$，R1589.(1–2) 的原两变量 Bézout 核准确给 $T_{r_{\rm in}}(\beta)=D(r_{\rm in})(\beta)/G(\beta)$，因其节点读数为 $-X^{a_0-1}A(B)G(\beta)/(6P_0(B-\beta))$。所有 $G(\beta)$ 单位；端 $\beta=1$ 也在内。记 $D_*=\operatorname{rem}_A(Gw^p/B)$。真 $D(r_{\rm in})=\chi D_*$ 在固定同一 $\chi\ne0$ 下，当且仅当
$$
 T_{r_{\rm in}}=\chi T_w
 \quad\Longleftrightarrow\quad
 \boxed{\ \chi\mathcal H_\circ^{\sigma^{-1}}(T^3)
   =\kappa_\circ A_\eta^p\,\mathcal J(T_{r_{\rm in}};s).\ }         \tag{5}
$$
第一等价因有 $k=N+1$ 个互异节点，且两多项式次数 $\le N$（$S(\beta)=w(\beta)^p$）。第二等价用 (3) 和 $\mathcal J$ 的单射；形式微分给出逆且 $s$ 非常数。这里仍按原处方保留 $M(1)=1$、$r_0=1,r_1=-9/16$ 以及 $r_i=[B^i]H^{-3}$ 的全 $i<k$ 槽和原整除。若两尖已用 R1575 固定自由槽，就在 (4) 用该同一完整 $r_{\rm in}$。P2 是另一个真实泛函；未把它并入 (5) 的一条节点或反向从 P2 推出 (5)。

(1) 的 $q$ 首槽是 $P_\circ(0)$（$\mathcal N_1=\{1\}$），与 R1596 的第一物理端一致。(5) 可从整个指定 $T_{r_{\rm in}}$ 读回这个首槽，但 R1596 的互素是对 $1+2x^{p+1}$ 的根集，不能拿其中任一单位替代 $P_\circ(0)$ 或原 P2 的失配。这里全程没有把含非整高槽的 $\Phi=GI_A$ 延出 R1554 的合法窗口。

**来源。** R1551/52/54（原有界算子、Fermat/Tate 帧、整 $I_G$），R1556（有限角色），R1575/87/89/93（原偏置和全 P2），R1596（规范判别式二整阶和坏 $p$ 全节点）。 

**root 核对。** 亲读 Müller Th.1.6.2 及 Scheithauer Prop.4.2 前角色式、Prop.4.5；手核二处对偶、平方判别式/oddity、全部坏倍数的秩零项、同层各尖极界、Fermat 微分常数及 R1589 原核的双向节点式。无数学程序。原 P2 与指定前缀失配、O0–O6 仍待。
