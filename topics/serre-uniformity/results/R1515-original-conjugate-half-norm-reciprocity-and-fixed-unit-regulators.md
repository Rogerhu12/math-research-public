# R1515　共轭半点逆范数与固定单位的主互反式

2026-11-30。会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。

在 R1499、R1508、R1510、R1514 的四个同指标原分支，$K_0=\mathbf Q(\zeta)$、$\zeta^2+\zeta+1=0$，$E_0:Y^2=X^3+1$。$p\equiv-1\bmod12$ 惰于 $\mathbf Q(\sqrt{-d})$ 且充分大，$B_p(G_d)=Z^p>1$；沿用所引稿件的固定有限例外。采用原标记
$$
 [2]R=P,\quad X(P)=A=t^2-1,\quad a=t,\quad b^2=A+\zeta,\quad
 c^2=A+\zeta^2,\quad abc=Y(P),\qquad \sigma b=c,\quad \sigma R=R.
$$
$H_2=K_0(b,c)$，固定 $p$ 位的完成为 $K_{0,p}$，剩余域 $k=\mathbf F_{p^2}$，$\sigma$ 为未分歧 Frobenius；其余 $p$ 位以 $\operatorname{Gal}(H_2/K_0)$ 从此位运输。$D=K_0(E_0[p])$，$e=p^2-1$。$r_1=b,r_2=c$；$g_i=Y/(X+\zeta^i),\ w_i=\partial\log(g_i)/2$，$v_i=\partial w_i(R)=2Y(P)/r_i$。令
$$
 \rho_i=\frac{\partial^p w_i(R)}{p!v_i}
       =\zeta^{-i}S_p(\zeta^{-i}A)\pmod p,\qquad \rho_2=\rho_1^\sigma .
$$
采用 R1496、R1508 的 $M=2\bar t(t-\widehat{\bar t})/p=D_1+2L_1+\mathscr L_1(\bar t^2)$，以及 R1514 原 $[-p]$ 仿射读数 $\Xi(\bar A)$。以下在模 $p$ 等式内省去固定整单位上的余值横线。

**已证明。** 置 $S=(A+\zeta)/t^2$、$m=(p-1)/2$、$\Phi(S)=\sum_{j=1}^m S^j/j$、$C=\partial^{p-1}X$，及 $K_\Lambda=2(\Lambda(8)-\Lambda(-1))/(3C)$。两个共轭逆范数类与 $H_2$ 的真单位给
$$
   \boxed{\quad
      \rho_1\{\Phi(S)+K_\Lambda+M/t^2\}
       =\rho_2\{\Phi(S)^p+K_\Lambda+M/t^2\}.\quad}                     \tag{UR.1}
$$
此式无需假设椭圆第二位 $\tau$ 非零。在 $\rho_1\ne\rho_2$ 支，原先的半点行迫 $\tau=0$，而新式仍可独立解 $M$，且与同一点的 $\Xi$ 结合。两个共轭系数都零时保留 R1514 及其它未除标量的原条件。尚未得到对四个指定 $A$ 的统一排除。

## 1　两个逆范数类与全部有限位

令 $\mathcal M=H_2D$。$H_2\cap D=K_0$：$d$ 在 $K_0$ 分裂，$(A+\zeta)(A+\zeta^2)=3d l^2$，两因子在所有 $d$ 位互素，因为它们之差只支撑 $3$。在 $d$ 上两素理想处，$A+\zeta$ 有且仅有一处为奇赋值，$A+\zeta^2$ 恰互换。故 $b,c,bc$ 的三个二次子域均在 $d$ 分歧，而 $D/K_0$ 在 $d\ne p$ 处由好约化未分歧。$V_4=\operatorname{Gal}(H_2/K_0)$ 的每个非平凡商有二次商，故交域如断言。于是四个 $p$ 位之间能运输半点同时固定 $D$ 中的 $V_1,\zeta_p$。R1346、R1437 的实际 CM 满像给 $\operatorname{Gal}(\mathcal M/H_2)=k^\times$，各 $p$ 位全分歧 $e$。

以 $V_v=[v]V_1$ 记真非零 $p$ 挠，选仅依 $N(v)=v^{p+1}$ 的整数 $h_v\equiv N(v)^{-1}\bmod p$，$\sum_{v\ne0}h_v\equiv0\bmod p$。逐一取
$$
                   Z_i=\prod_{v\in k^\times}g_i(R+V_v)^{h_v},\qquad i=1,2 .
$$
各值非零且非无穷，因为 $R$ 非挠。R1499 §1 的三个 $g_i$ 有相同的四个二挠零极支撑，次数各为一（有符号）。在 $\ell\nmid6dp$ 好约化时，碰撞仅 $\ell\mid Z$，且单因子的赋值为 $\pm p\,v_\ell(Z)$，按 $v_\ell(\ell)=1$ 归一；这是因为 $[2p]$ 在该形式盘的导数为单位，而 $[2p](R+V_v)=[p]P$。不碰撞则为零赋值。在 $d$ 处 $\bar R$ 阶四，不会加非零 $p$ 挠到二挠。在 $2$ 处用 R1368 的好模型 $X=2^{2/3}x',Y=1+2y'$；$\bar R$ 倍二为非零三挠，$\bar R+\bar V_v$ 有限，故分子分母都为单位。在 $3$ 处用 $X+1=\sqrt3 x',Y=3^{3/4}y'$，$\bar R$ 阶四；三条二挠在好模型互异。由于 $\bar R+\bar V_v$ 非原点且非二挠，$y'$ 及 $x'+(\zeta^i-1)/\sqrt3$ 都为单位。每个 $g_i$ 的赋值是同一个 $1/4$；乘权后整数化的总赋值被 $p$ 整除，所过固定良扩张的次数素于充分大的 $p$。在 $p$ 处 $V_v$ 全约至原点，$\bar R$ 避四个二挠。因此 $Z_i$ 在每个非 $p$ 位的赋值被 $p$ 整除，在每个 $p$ 位是单位。

对 $\gamma\in\operatorname{Gal}(\mathcal M/H_2)$，若 $\gamma V_v=V_{uv}$，则 $[\gamma Z_i]=N(u)[Z_i]=\omega(\gamma)[Z_i]$；此处已在 $K_0$ 上，$\det=N(u)$。以固定 $\zeta_p$ 给 $G_{\mathcal M}$ 的 Kummer 角色由此为商群不变，经素于 $p$ 的有限商的 inflation–restriction（$H^1,H^2$ 均零）唯一下降为加性角色 $\chi_i:G_{H_2}\to\mathbf F_p$。在 $\mathcal M$ 的每个非 $p$ 位，去掉赋值的 $p$ 次幂后所得单位给未分歧 Kummer 扩张；$\mathcal M/H_2$ 的局部次数素于 $p$，故 $\chi_i$ 在 $H_2$ 的非 $p$ 位也未分歧。

## 2　四个 p 位的主互反和

R1368 (HU.2) 的真全局单位记为 $U_i$，与 $Z_i$ 区分。其赋值为零的证明见 R1368 §2；亦可直接由 $(r_j+r_b)(r_j-r_b)=\zeta^j-\zeta^b$（按三标记运输）及该节在 $3$ 处的整好模型核验。实际在本位
$$
 U_1=-((a+c)/(a-c))^2,\qquad U_2=-((a+b)/(a-b))^2 .
$$
直接核真单位性亦可如下：$(a+c)(a-c)=1-\zeta^2$，$(a+b)(a-b)=1-\zeta$；两因子整，故在非三处各为单位。在三处 $v_3(a)\ge1$，$v_3(b)=v_3(c)=1/4$，因而分子分母赋值相等，两个比都为单位。这不需要假单位的 $p$ 对数非零。

设 $\gamma_j$ 是单独反转 $r_j$ 的 $V_4$ 生成元。它将 $R$ 送往 $-R+T_j$，$T_j=(-\zeta^j,0)$；两者之积送往 $R+T_0$。$g_i(Q+T_j)=k_{ij}g_i(Q)^{\epsilon_{ij}}$，其中 $j=i$ 时 $\epsilon_{ij}=1$，另一个 $j$ 则为 $-1$；由两个除子相同得固定非零常数。$g_i(-Q)=-g_i(Q)$、$h_v=h_{-v}$ 以及 $\sum h_v=0\bmod p$ 消去这些常数和反向标号。因此 $\gamma_j[Z_i]=\epsilon_{ij}[Z_i]$。由上述 $U_i$ 的实式，$\gamma_j[U_i]=\epsilon_{ij}[U_i]$ 亦成立（对 $U_i$ 是准确的取逆或不变）。相应两个非平凡 $V_4$ 符号各不相同；$V_4$ 在此固定 $\zeta_p$，故 $\chi_i(\gamma_j g\gamma_j^{-1})=\epsilon_{ij}\chi_i(g)$。

记 $\ell(u)=\overline{\log(u)/p}$ 为 $H_{2,w}=K_{0,p}$ 的单位读数，杀全部 Teichmüller 单位。固定 R1437、R1510 的 $\Gamma=\overline{(\zeta_p-1)/\varpi^{p+1}}$，$\Gamma^p=-\Gamma$。在 $R$ 处对 $v,-v$ 配对，并对四个 $S\in E[2]$ 用有符号 $n_{iS}=\operatorname{ord}_S(g_i)$。与 R1510 §2 同一除子恒等
$$
 \frac{g_i(R+V)g_i(R-V)}{g_i(R)^2}
       =\prod_{S\in E[2]}(1-X(R+S)/X(V))^{n_{iS}} .
$$
R1437 的逆范数权首层和 R1508 (HS.3–4) 对每个 $i$ 都给 $Z_i$ 在 $\varpi^{p+1}$ 的单位系数 $2e\rho_i v_i$（系数可以零），此前各槽均可由当地 $p$ 次幂去掉。由 R1510 (RA.2) 证明中的临界 Hilbert 配对，及当地范数将 $H_{2,w}$ 的单位 $u$ 送回为其 $e$ 次幂，故
$$
    \chi_i(\operatorname{Art}_{H_{2,w}}u)
       =2e\,\operatorname{Tr}_{k/\mathbf F_p}
                        (\rho_i v_i\,\ell(u)/\Gamma^p).
$$
沿用该文算术 Artin 和第二 Hilbert 变量的规范。根单位部分阶素于 $p$，不能贡献。在其它 $p$ 位，$\gamma\in V_4$ 同时对 $\chi_i$ 和 $U_i$ 施同一符号，故 $\chi_i(\operatorname{Art}_{H_{2,w'}} U_i)$ 的四个值准确相同。由前节非 $p$ 处未分歧、$U_i$ 为真单位、所有无穷位为复位，全局主互反给四倍此值为零。$8e\ne0\bmod p$，遂
$$
              \operatorname{Tr}_{k/\mathbf F_p}
                     (\rho_i v_i\ell(U_i)/\Gamma^p)=0 .
$$
因 $\Gamma^p=-\Gamma$，上述核对应分子属于 $\mathbf F_p$。而 $\sigma$ 交换 $r_1,r_2$ 和 $U_1,U_2$，固定 $Y(P)$，故恰有
$$
             \rho_1\ell(U_1)/b=\rho_2\ell(U_2)/c .                    \tag{UR.2}
$$
这一步没有假设任一单位调节子非零，也没有从局部读数零反推出射线全局非零。

## 3　同时消去固定单位的 p 对数与椭圆第二位

写 $s=b/t$，$S=s^2$；$s^\sigma=c/t$。设 $L=\ell((1-\zeta)/t^2)$。因为 $1-\zeta$ 与共轭相差根单位，$L\in\mathbf F_p$。重复 R1368 §4 的原有限二项式，而不使用其 $\tau\ne0$ 的假设。$1\pm s$ 为单位；由 $\ell(1+s)+\ell(1-s)=L$ 和 $u^p\equiv(\sigma u)(1-p\ell(u)^p)\bmod p^2$，
$$
 \Phi(S)=\sigma\{L+s(\ell(1+s)-\ell(1-s))\}.
$$
这里 $((1+s)^p+(1-s)^p-2)/p\equiv-\Phi(S)$，因为 $2\binom p{2j}/p\equiv-1/j$。用 $U_2=-((1+s)/(1-s))^2$ 并取共轭，得到
$$
        \ell(U_1)/b=\frac{2t}{bc}(\Phi(S)-L),\qquad
        \ell(U_2)/c=\frac{2t}{bc}(\Phi(S)^p-L).
$$
又 $L=\ell(3)/2-2\ell(t)=-q_p(3)/2-M/t^2$，而 R1508 §3 给 $q_p(3)/2=K_\Lambda$。把这两个等式代 (UR.2) 即得 (UR.1)。特别 $\ell(U_1)=\ell(U_2)=0$ 当且仅当 $\Phi(S)=\Phi(S)^p=-K_\Lambda-M/t^2$；在这支 (UR.1) 自动，仍须保留这两条固定单位读数本身及其它原条件。

最后，R1508 (HS.6) 在原完幂点给 $\tau(\rho_1-\rho_2)=0$。若 $\rho_1\ne\rho_2$，它迫 $\tau=0$，R1514 (XF.3) 因而给 $M=\Xi(A)+\mathscr L_1(t^2)$。此时 (UR.1) 同时给出以下完全只含余值与定向标记的短式：
$$
  \boxed{\quad
    \Xi(A)+\mathscr L_1(t^2)=
      -t^2\left(K_\Lambda+
        \frac{\rho_1\Phi(S)-\rho_2\Phi(S)^p}{\rho_1-\rho_2}\right).
         \quad}                                                       \tag{UR.3}
$$
该分式被 $\sigma$ 固定；$\rho_0=S_p(A)=0$ 不妨碍使用它。若 $\rho_1=\rho_2\ne0$，则 (UR.1) 给 $\Phi(S)=\Phi(S)^p$，对 $\tau=0$ 也成立；若两者都零，(UR.1) 本身不施加多余限制，原 (XF.3–4) 及三个深行仍须同时成立。没有假设任何既定分支的已知小素数数值能推广到所有 $p$。

**root 核验。** 四个固定 $d$ 的两个 $d$ 位奇赋值与 $D/K_0$ 的好约化未歧排掉全部三个二次交域；当地平方根在原四个 $p$ 位的选取仍沿 R1499。回读 R1368 §2 的原 $U_j$，并用 $1-\zeta^i$ 的乘积直接支付其全部有限位。两个 Kummer 类在每个坏位的共同标度乘 $\sum h_v$ 都是 $p$ 倍；素于 $p$ 的下降不能隐藏非 $p$ 分歧。四个 $p$ 位同时固定 $V_1,\zeta_p$，角色及固定单位各贡献同一符号，所以主互反是四倍而非抵消。临界迹除去 Norm $e$ 后与 R1510 完全一致；$\Gamma$ 反共轭使零迹等价分子在 $\mathbf F_p$。有限偶二项和、$u^p=(\sigma u)(1-p\ell(u)^p)$、$L=-q_p(3)/2-M/t^2$ 的号及 $K_\Lambda$ 逐式相符。只在 $\rho_1\ne\rho_2$ 的已明分支使用分式；其余两分支和调节子双零原样保留。全文纸证，未执行数学程序。
