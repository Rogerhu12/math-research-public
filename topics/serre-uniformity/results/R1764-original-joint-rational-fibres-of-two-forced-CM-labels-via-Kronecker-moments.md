# R1764　两个原 forced 角色在四个固定 CM 盘的完整高次系数与同一有理参数的联合纤维

2026-12-01。沿 R1742/R1763 的四个 $A_d$，$d=19,43,67,163$，$p\equiv11\bmod12$ 惰于 $K_d$，只排固定有限素数。令 $m=(p-1)/2$。在同一标记、相同 source 参数 $t$ 及相同 $\beta_0,\lambda$ 上，取 R1064/R1070 原来两个 forced 角色
$$
 R_j=m+2j+1,\quad \chi_j=\omega_{\rm cyc}^{R_j},\quad
 w_j=4j+2,\quad L_j=p-R_j=m-2j,\qquad j=1,2 .
$$
它们实际是旧 $\omega_{\rm cyc}^{-2h}$ 列表中 $h=(m-2j-1)/2$ 的两项，均在 $1\le h\le\lfloor p/4\rfloor-1$。$\mathcal P_j$ 取 R1071.(20) 的原未除圆单位多项式。结果对任意目标值成立，不要求两个角色 Bernoulli-good。对一个阈值函数写 $\omega(1)$ 仅表示对本篇所述 $p\to\infty$ 趋无穷，且在目标值上统一。

## 1　真整行而非两个独立缩放

令 $\Lambda$ 是当前曲线和已给微分的复周期格，$U=U_d$ 为 R1763 的固定有理数。对二商用其自己的 $U=2U_d-e_c$。这些值均等于 $-A_\Lambda$，其中 $\eta_\Lambda(\lambda)=A_\Lambda\lambda+\bar\lambda/\mathcal A$，$\mathcal A=\operatorname{area}(\Lambda)/\pi$。二商的结论也可直接从 R1763.(8) 取 $\Lambda$ 的周期：归一商的周期格包含 $\Lambda$，面积减半，故新的 $A_\Lambda$ 满足与 (9) 相反号的运输。固定代数数
$$
 M_{w,s}=s![z^{s+w-1}u^s]\exp(Uzu)
             \frac{\sigma(z+u)}{\sigma(z)\sigma(u)},\qquad M_{w,0}=-G_w. \tag{1}
$$
这些数由同一短式的有理 Hurwitz 展开和 $U$ 得出，全部在固定数域；每个固定槽只有有限分母。$G_6=-b/35$，$G_{10}$ 为 $ab$ 的非零有理常数倍（由 $\wp''=6\wp^2+2a$ 或 R1075 常数一 $E_{10}=E_4E_6$）；四源的 $a,b$ 皆非零。三个靶的 $a_c=-4a-15e_c^2,\ b_c=-22e_c^3-8ae_c=14ae_c+22b$，亦因 $e_c$ 次数三而非零。故可同时使 $\bar M_{w,0}\ne0$。记 $P_j(t)=\mathcal P_j(t)/\operatorname{lc}(\mathcal P_j)$，下面同时证明原首系确是单位。

从 R1071.(20),(46) 取 $i=L_j-s,\ 0\le s\le L_j$。原 $d_i=(p+1)R_j-(p-1)i$ 恰为 $p(s+w_j)-s$。对 $1\le s\le L_j$，R1763.(6) 用 $q=s+1,n=s+w_j-1$ 给
$$
 \bar G_{d_i}= -\beta^{-s} \bar M_{w_j,s}^{\,p}.
$$
其中 $q\le p-2,n\le p-2$ 对两个 $j$ 全窗成立。$s=0$ 的顶部 $d_i=pw_j$ 由原 $d\log$ 的 Cartier 固定性给 $\bar A_{pw_j}=\bar A_{w_j}^p$。全部其余 $\bar A_{d_i}=(c^2-c^{w_j})\bar G_{d_i}$，来自同一 CM eigen-$T$ 与真对数满足 $z_{\rm add}(T)=T+O(T^{p^2})$（R1071.(32),(52)）；$d_i<p^2-1$。$c^2-c^{w_j}$ 与顶项中的正是同一原 regularizer 单位。故原首系确非零。

写 $L=L_j$。当 $i>0$，原二项因子与顶部之比为
$$
 \frac{\binom{d_i-1}{i-1}/i}{(-1)^{L-1}/L}
 =(-1)^s\frac{L}{L-s}\binom{L-1}{s}=(-1)^s\binom Ls\bmod p .
$$
$i=0$ 要直接用 $1/((p+1)R_j)$，贡献比仍为 $(-1)^L$。$d_i-pw_j=(p-1)s$，所以有完整首一逆多项式
$$
 t^{-L_j}P_j(t)=\sum_{s=0}^{L_j}\binom{L_j}{s}
      \left(\frac{\bar M_{w_j,s}}{\bar M_{w_j,0}}\right)^p
      (b_p/t)^s,\qquad b_p=-\frac{\bar\beta_0^{p-1}}{\bar\lambda\beta}\ne0 .
                                                                           \tag{2}
$$
$b_p$ 对两个角色**相同**。全局 Weil 和圆单位外标度已各自只除原非零首系；相减目标值允许作同一缩放。$p$ 次方未删。对固定 $s$ 被映到同一 $b_p/t$ 坐标的特征零系数为
$$
 f_{w,s}=\binom{-(w-1)/2}{s}M_{w,s}/M_{w,0} ,
$$
因为 $L_j=-(w_j-1)/2\bmod p$。任意目标只改变 $s=L_j$ 的末槽，所以此前任何固定顶窗最终与目标无关。

特别，旧首 $6p$ 之后的 $7p-1$ 在四源及十二靶仍为单位。R1763.(6) 取 $q=2,n=6$，由 $G_4=-a/15,\ G_6=-b/35,\ G_8=a^2/525$ 得
$$
 \bar G_{7p-1}=(2a^2-9bU)^p/(315\beta).                               \tag{3}
$$
确因 $2[u]e^{Uzu}\Theta=\zeta^2-x+2Uz\zeta+U^2z^2$。源曲线的 $2a^2-9bU$ 等于 $2\pi^8/(9\Omega^8)$ 乘 $E_4(\tau)^2-E_6(\tau)E_2^*(\tau)$。其非零可全用显式界：$|q|=e^{-\pi\sqrt d}<10^{-5}$，$3/(\pi\Im\tau)>1/8$。由常数一 Eisenstein 的除数和，$\sum n^j x^n\le x/(1-2^j x)$（$n\le 2^{n-1}$），故 $|E_4-1|<1/300,\ |E_6-1|<1/150,\ |E_2-1|<1/3000$；即有 $E_4^2\ne E_6 E_2^*$。各靶的特征零分子代入 Vélu 系数与 $U_c=2U_d-e_c$，以 $e_c^3=-ae_c-b$ 降幂恰得
$$
 32a^2-396bU_d-252(b+aU_d)e_c-84ae_c^2 ,
$$
二次首系非零，不能在三次根上消失。仅再排这些固定非零数的分子素因子。这里与下文的原 $\mathbf Q_p$ 标签直接用于四有理源及各自 Frobenius 固定的二商；其余成对共轭的二商保其未歧标架及 (1)–(3) 的系数归约，不将其说成两个 $\mathbf Q_p$ 有理中心。
## 2　同一固定数域里的首窗与无穷多个边界点

Bannai–Kobayashi, *Algebraic theta functions and the $p$-adic interpolation of Eisenstein–Kronecker numbers*, Duke Math. J. **153** (2010), Example 1.9–1.10、Theorem 1.17，见[作者全文](https://arxiv.org/pdf/math/0610163)。其 $\theta(z)=e^{-A_\Lambda z^2/2}\sigma(z)$，故其 reduced Kronecker 函数严格为 (1) 的 $\exp(Uzu)\Theta$。原 Th.1.17 取两个平移皆零、$a=s,b=s+w$；因 $w=6,10$，$b>a+2$，此处 Eisenstein–Kronecker 数就是绝对收敛的格和。全符号 $(-1)^{a+b-1}=-1$，得到
$$
 M_{w,s}=-\mathcal A^{-s}\sum_{\ell\in\Lambda\setminus0}
                  \ell^{-w}(\bar\ell/\ell)^s .
$$
其原 §4 Fig.1 亦给出同四个 $d$ 的 $A_\Lambda$：按表内 $g_2=c_2u^2,g_3=c_3u^3$ 确定缩放 $u$，值依次为 $2u,12u,38u,724u$；在 (1) 中用它们的**负**值。本证明不需使用该表代替 R1763 的独立非零证据。

在 $|X|<\mathcal A$，
$$
 F_w(X)=\sum_{s\ge0}f_{w,s}X^s
 =\frac{1}{\sum_{\ell\ne0}\ell^{-w}}
   \sum_{\ell\ne0}\ell^{-w}
       \left(1+X\bar\ell/(\mathcal A\ell)\right)^{-(w-1)/2}.           \tag{4}
$$
取在零点值一的幂分支。固定任一原始格向量 $v$，$X_v=-\mathcal A v/\bar v$。沿 $X=h X_v,\ h\to1^-$，每个格向量项乘 $(1-h)^{(w-1)/2}$ 后的绝对值至多 $|\ell|^{-w}$。只有同一直线上的 $\ell$ 给非零极限，整条直线为 $\mathbf Z v$。因此
$$
 \lim_{h\to1^-}(1-h)^{(w-1)/2} F_w(hX_v)
    =\frac{2\zeta_{\rm Riem}(w)v^{-w}}{\sum_{\ell\ne0}\ell^{-w}}\ne0.  \tag{5}
$$
不同无向原始格线给无穷多个不同 $X_v$。$F_w$ 与 $F_6F_{10}$ 因而不是有理函数；对后一个，两个非零首值在**同一** $X_v$ 相乘，极限阶为 $7$。$F_6/F_{10}$ 在每个 $X_v$ 的径向极限为零（内盘上只取其为亚纯函数）；它在 $0$ 取一，所以也非有理。最后 $F'_w/F_w$ 亦非有理，否则其一阶微分方程在圆周除有限个点外皆常解析；沿到任一普通点的末段解可解析延拓，不可能有 (5) 的发散。

以下把这些**固定**级数返回每个实际素位。有限系数列若来自至多 $k_0$ 个指数序列之和，其 Hankel 矩阵的任意 $(k_0+1)$ 阶子式均零。若无穷多剩余特征下同一长度趋无穷的首窗具有这样的有界秩，则每个固定子式都是固定数域中在无穷多不同素位为零的代数数，故其特征零值为零。外 Frobenius 只把整个子式取 $p$ 次方；项 $s$ 乘 $b_p^s$ 只对行列各乘非零数，不影响归零。有限 Hankel 秩等价于系数满足常系数线性递推，即生成级数有理：在无限序列空间内所有后移组成的有限维空间上，对后移算子用特征多项式。若每个窗先是有界分子、分母次数的有理函数的截断，同理其 Hankel 秩在全窗界内一致有界。此论证只在每个**固定**子式大小和指标下约化，未要求无穷多系数同时乘同一分母。

## 3　两个 prescribed label 在同一个 $\mathbf F_p$ 参数上的限制

取任意 $c_1,c_2$（允许依 $p$ 变，亦允许在剩余扩域），$H_p(t)=(P_1(t)-c_1)(P_2(t)-c_2)$。$P_j$ 为 (2) 中的首一式，任意原目标只需同步换算。$D=\deg H_p=L_1+L_2=p-7<p-1$。若 $H_p$ 在 $\mathbf F_p^\times$ 只在 $k_0$ 个参数非零，完整 Fourier 反演给
$$
 [t^{D-s}]H_p=\frac1{p-1}\sum_{\substack{u\in\mathbf F_p^\times\\H_p(u)\ne0}}
                        H_p(u)\,u^{-D+s},\qquad 0\le s\le D .          \tag{6}
$$
故其逆系数列是至多 $k_0$ 个指数序列。由 (2)，所有固定逆槽在同一 $b_p$ 缩放下是 $F_6F_{10}$ 的真实剩余；只有当 $s\ge\min(L_1,L_2)$ 后才会看到两个目标的末项。若有界 $k_0$ 沿无穷多 $p$ 出现便与 (5) 矛盾。因此
$$
 \min_{c_1,c_2}\#\{t\in\mathbf F_p^\times:
                P_1(t)\ne c_1,\ P_2(t)\ne c_2\}\longrightarrow\infty . \tag{7}
$$
这比仅用次数得到的固定 $6$ 个有理参数强；两个不等式是**同一个** $t$，没有分别挑选。对每一个单行，在任一二次剩余子群的陪集 $\mathscr C\subset\mathbf F_p^\times$ 上也有 $\min_c\#\{t\in\mathscr C:P_j(t)\ne c\}\to\infty$：其阶 $m>L_j$，将 (6) 换成同一陪集的 $m$ 项正交，应用 $F_{w_j}$ 非有理即可。

此外在代数闭包计重数的共同纤维满足
$$
 \max_{c_1,c_2}\deg\gcd(P_1-c_1,P_2-c_2)\le m-4-\omega(1).           \tag{8}
$$
否则沿无穷多 $p$，约去 gcd 的两个商次数均一致有界，因为 $L_1-L_2=2$。取两首一逆多项式的比再用同一个 $b_p$ 变换，任何固定首窗都给 $F_6/F_{10}$ 的约化，且有界次数比的分母零槽为一。由 §2 得特征零比值有理，矛盾。对每个单行，每个几何纤维的不同根数也一致趋无穷：若只有 $k_0$ 个不同根，取首一逆式的对数导数，它是至多 $k_0$ 个分式 $-m_a a/(1-aX)$ 之和，$t=0$ 的根不贡献该分式。换回 $X=b_p/t$ 后固定窗极限是 $F'_w/F_w$，再用 (5) 排除有界秩。几何结论和 (7) 的 $\mathbf F_p$ 结论各用自己的证明。

## 4　同参数还可同时避开预定的有限低角色

固定 $a_0\ge1$，取 $\omega_{\rm cyc}^{-2a}$，$1\le a\le a_0$，$p$ 足够大。这些都是原 forced 行。R1071.(46–49) 给次数至多 $2a+1$；若 $G_{4a+2}$ 在参考上非零，实际次数恰为 $2a+1$。确因顶部先读 $A_{pK}=A_K^p$、$K=p-1-4a$，且 R1075 的同权 theta 身份起自固定 $w=4a+2$ 后给 $G_K^p=(w-1)!\beta^{p-w}G_w$；regularizer 及 Lucas 数为单位。

四个固定源上 $G_w=\sum_{\ell\ne0}\ell^{-w}\ne0$ 对**每个**偶 $w\ge6$ 成立。写 $\Lambda=\Omega(\mathbf Z+\tau\mathbf Z)$。实轴归一后的贡献是 $2\zeta(w)>2$，其余的绝对和严格小于 $2$。例如 $\Im\tau>2$，对 $y\ge2$ 和任意平移实部有
$$
 \sum_{n\in\mathbf Z}((n+x)^2+y^2)^{-3}
 \le y^{-6}+\int_{\mathbf R}(u^2+y^2)^{-3}du
 =y^{-6}+\tfrac{3\pi}{8}y^{-5}.
$$
此界用层蛋糕表示，每一超平集是区间，其格点数至多区间长度加一。对非实层 $y\ge 2h$、$\pm h$ 求和即足。三个二商以当前全周期归一后的格基分别可用 $2\tau,\tau/2,(\tau+1)/2$。前者同证，后两者 $Y\ge\sqrt{19}/4>1$、$|\Re\tau'|=1/4\bmod\mathbf Z$（取与整数的距离）。$h=1$ 层绝对和至多
$$
 (5/4)^{-3}+(7/4)^{-3}+(11/4)^{-3}
       +2(8/7)^6\sum_{n\ge2}n^{-6}<0.84;
$$
$n\ge2$ 用 $n-1/4\ge7n/8$，并以 $2^{-6}+3^{-6}+3^{-5}/5$ 上界所余六次和。其余 $h\ge2$ 用上一积分界及 $Y>1$，两侧合计小于 $0.2$（例如 $\sum_{h\ge2}h^{-s}\le2^{-s}+2^{1-s}/(s-1)$），故亦严格小于 $2$。各非实项模大于一，$w\ge6$ 可共用六次界。于是对任何固定 $a_0$，仅排固定有限额外素数即可令这些低行全部非恒定。各行的任一目标在真 $\mathbf F_p$ 只占至多 $2a+1$ 个参数。从 (7) 的同一集合删去这有限总数，仍有趋无穷多个 $t$ **同时**避开两个高角色及全部这些低角色的各指定目标。

这组量词只限制原局部行的可能联合纤维，未判定一个给定的 $t$ 必与目标不相容。它没有从几何纤维的不同根数推出所有这些根在 $\mathbf F_p$，亦未判定 R1742 的 $D_0,D_+,D_-$ 在给定中心必有一个非零。本篇未运行数学程序。