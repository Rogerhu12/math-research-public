

# R1078：惰性水平双矩、全物理标记与Brandt读数

**状态：本卷逐项几何恒等式与明确列出的强迫结论已证明；主目标未完成，原指定双矩的独立非零尚缺。** 承[前卷](R1078-e89-full-primitive-divisors-and-global-frobenius-readers.md)§§27–28，固定两条原曲线，编号连续。

## 29. 原物理单位的一般同源Fourier与两惰性水平素

取 $K=\mathbf Q(\omega)$，$\delta=1+2\omega$，$f=n\delta$，正支 $n=178$、负支 $n=356$。在同一物理周期 $\Lambda=\Pi\mathcal O$ 上写 $T_t=t\Pi/f$，$V=m^{-1}\sum_t\varepsilon(t)\psi_{T_t,m}$，$m=1068$，$G=D\log V$。这里和只取原全部本原标记。$\varepsilon(\bar t)^{-1}=\varepsilon(t)$ 由物理曲线定义在 $\mathbf Q$ 得到。固定 $\omega_E$ 与 $D$ 配对为一。$G$ 的每个留数是原 $\varepsilon(t)$，在 $O$ 正则且 $G(O)=0$，由原正秩的 CW 一次底类消失。以下是关于这同一个 $G$ 的特征零等式，故可在任何好处先整化再约化。

### 29.1. 一般同源Fourier

对 $d\in\mathcal O$ 非零且与 $f$ 互素，用核 $E[d]$ 与 $E[\bar d]$ 的完美相位
$$
 e^{[d]}(U,B)=\exp((d z_U\bar z_B-z_B\overline{d z_U})/A_\Lambda),
 \qquad A_\Lambda=\mathrm{area}(\mathbf C/\Lambda)/\pi.
$$
它逐格周期。若对所有 $U$ 平凡则 $z_B\in\Lambda$，两侧同阶给完美性。有精确自对偶式
$$
 \sum_{U\in E[d]} e^{[d]}(U,B)G(U)
      =d\,\varepsilon(d)^{-1}G([f^{-1}] B).                         \tag{AF1}
$$
标记 $[f^{-1}]$ 是 $E[\bar d]$ 上的真逆映射。$d=\ell$ 有理时使用 $e_\ell$，不是在 $E[\ell]$ 上退化的 $e_{\ell^2}$。

为证之，用 reduced theta 的 $K(z,w)=\exp(-z\bar w/A_\Lambda)\Theta(z,w)$ 与 $K^*(z,w)=\exp(-w\bar z/A_\Lambda)\Theta(z,w)$，$\Theta(z,w)=\theta(z+w)/(\theta(z)\theta(w))$，$\theta'(0)=1$。$K$ 在 $w$ 周期，$K^*$ 在 $z$ 周期，两个另一变量的平移乘子由上式与 reduced theta 周期即得。令 $X(z)=\theta'(z)/\theta(z)-\bar z/A_\Lambda$。$G(z)=\sum_t\varepsilon(t)X(z-T_t)$：右侧因总权零成为椭圆亚纯函数，和左侧同留数；$[a]_*X=aX\circ[a]$（在这里左方指枚举 $E[a]$ 平移而不换变量）由全部极、实解析的反全纯一次项与奇性，且 $G$ 同样有 $[a]$ 的真实 Miller 范数律。取 $a\equiv1\bmod f$ 的充分大正整数，常数差满足 $a^2c=ac$ 而为零。对 $B\ne O$，
$$
 \sum_U e^{[d]}(U,B)G(P+U)=d\sum_t\varepsilon(t)K(d(P-T_t),B).
$$
两侧每个 $T_t-U$ 留数相同，差正则且有非平凡的 $E[d]$ 本征，故为零。选 $B$ 的代表使 $\bar d z_B\in f\Lambda$，可行因 $(\bar d,f)=1$（$f$ 与其共轭同理想）。在 $P=O$ 右边可换 $K^*$，相位 $\exp((z_T\overline{\bar d z_B}-(\bar d z_B)\bar z_T)/A_\Lambda)=1$。重标 $t\mapsto dt$ 后剩 $d\varepsilon(d)^{-1}\mathcal F([f^{-1}]B)$，其中 $\mathcal F(Z)=\sum_t\varepsilon(t)K^*(-T_t,fZ)$ 确为椭圆函数。在 $T_b$ 的留数是 $f^{-1}\sum_t\varepsilon(t)e^{[f]}(T_b,T_t)$。本原 $b$ 时为 $f^{-1}g_f\varepsilon(b)$，非本原 $b$ 时原角色在丢失的最后一层非平凡，有限和为零。$g_f=\sum_t\varepsilon(t)e^{[f]}(T_1,T_t)$。在 $O$ 所有 $1/(fz)$ 由总权零相消，余常数为 $\sum_t\varepsilon(t)X(-T_t)=G(O)=0$。遂 $\mathcal F=(g_f/f)G$。$B=O$ 的式由全 $[d]$ 范数在 $O$ 直接得。

为定准整体物理号，写 $\Lambda=\Pi\mathcal O$。直接代入 $\mathrm{area}(\mathcal O)=\sqrt 3/2$ 给 $e^{[f]}(T_1,T_t)=\exp(2\pi i\,\mathrm{Tr}(t)/(3n))$。在 $\delta$ 处的加法分量为 $\exp(2\pi i\,n^{-1}\mathrm{Tr}(t)/3)$，原角色为 $\mathbf F_3^\times$ 的符号。因 $\mathrm{Tr}(t)\equiv2t\bmod3$，其 Gauss 和在 $n=178,356$ 分别为 $-\delta,+\delta$。在惰性 $89$ 处加法为某非零有理标量的迹，原本原六次角 $\chi$ 在 $\mathbf F_{89}^\times$ 平凡，且 $\chi(\delta)=-1$（$\delta^{88}=-1$，$90/6=15$ 为奇数）。故迹零的非零线质量为 $-88$，每个非零迹纤维的质量共同为 $1$，Gauss 和是 $-89$。在正支二处 $\mathbf F_4^\times$ 的真三次角与 $\exp(\pi i\mathrm{Tr}(t))$ 的和是 $2$。在负支四处写 $t=r(1+2z)$，$r=1,\omega,\omega^2$，$z\in\mathbf F_4$；权 $r(-1)^{\mathrm{Tr}z}$。CRT 的加法为 $\exp(-2\pi i\,\mathrm{Tr}(t)/4)$，$z$ 和只有 $r=1$ 非零，给 $-4$。所以两支皆 $g_f=f$，得到 (AF1) 的全号。若在两物理支间运输，仍须原 $2^{-1}[g_2]^{-1}$、父标负号和各自微分，不由此识别两支。

### 29.2. 两个惰性水平素

取研究素 $p>1069$，水平有理素 $\ell_i$ 互异，在 $K$ 惰性，$\ell_i\equiv-1\bmod p^b$；可附加 $\ell_i\equiv-1\bmod 3n$，使 $l_i=-\ell_i\equiv1\bmod f$。$E[\ell_i]$ 为 $\mathbf F_{\ell_i^2}$ 一维。原射线离散对数 $L_i:(\mathcal O/\ell_i)^\times\to\mathbf Z/p^b$ 在 $\mathbf F_{\ell_i}^\times$ 平凡，因 $p\nmid\ell_i-1$。亦有 $L_i(\delta)=0$，因 $\delta^2=-3$。故以原 CRT 本原点作原点标尺时，$L_i(C)$ 在每条 $\mathbf F_{\ell_i}$ 线上对非零点恒定。选取每一 $L_i$ 的生成元只改变单位。$\sum_C L_i(C)=0\bmod p^b$，因各值等重数且 $p$ 奇。因此 §28 原混合和精确等于
$$
 \sum_{C_1,C_2} L_1(C_1)L_2(C_2)\,
       \sum_{U\in C_1+C_2}G(U)\pmod {p^b}.                         \tag{AF2}
$$
添加两条坐标轴及 $O$ 也精确由前述总质量消失。

在交替 $e_{\ell_i}$ 下每条线正交补为自身。$\varepsilon(\ell_i)=-1$ 由物理 Frobenius $(\ell_i)$ 为 $[-\ell_i]$（或由选定的 $-\ell_i\equiv1\bmod f$）。离散 Poisson 与 (AF1) 逐线给
$$
 \sum_{U\in C}G(U)=-\sum_{U\in\delta C}G(U).                       \tag{AF3}
$$
此处 $f^{-1}$ 到射影线的作用等同 $\delta$，因 $f=n\delta$ 且 $\delta^2$ 有理。因此任何 $\delta$ 不变的单边权在 $O$ 读零，包含全部该射线的纯 $p$ 幂字符。两素则对 $d=\ell_1\ell_2$ 用同一 Poisson，$C_1+C_2$ 自正交且 $\varepsilon(d)=1$，故全表 $S(C_1,C_2)=\sum_{C_1+C_2}G$ 满足 $S(C_1,C_2)=S(\delta C_1,\delta C_2)$。写两对合为 $J_1,J_2$，二者乘积固定全表，原 (AF2) 只测 $(1+J_1)(1+J_2)/4$ 的 $(+,+)$ 分量；另有 $(-,-)$ 分量，不能把同时固定当作分开固定。

### 29.3. 惰性研究素上的带级结构有限模

再令研究 $p$ 对 $K$ 惰性。物理曲线 $E/\mathbf F_p$ 有 $a_p=0$、$\mathrm{Fr}_{p^2}=[-p]$。所以每个上述 $C_1+C_2$ 在 $\mathbf F_{p^2}$ 上都是子群概形，即使个别标记不在那里有理。对其商同源 $\phi:E\to E'$ 取唯一的 $\omega'$ 使 $\phi^*\omega'=\omega_E$，将全部原 $f$ 标记及权经 $\phi$ 运输。给带标记与微分的顶点定义
$$
 \mathscr E(E',T',\omega')=
   \left.\frac{d\log(m^{-1}\sum_t\varepsilon(t)\psi_{T'_t,m})}{\omega'}\right|_O .
$$
Miller 函数各自 $O$ 首项规范，所得导比不受乘法常数影响。对 $\phi$ 的函数域范数，其除子是 $\sum_t\varepsilon(t)[\phi T_t]$；取全原 $\phi$-迹并对 $\omega'$ 微分，故 $\mathscr E(E',\phi T,\omega')=\sum_{U\in\ker\phi}G(U)$。微分缩放 $a$ 时值乘 $a^{-1}$，共同 O-标签 $t\mapsto ct$ 重标乘 $\varepsilon(c)^{-1}$。把原标记基固定在能容纳 $E[m]$ 的 $\mathbf F_{p^{2t}}$，$t=\mathrm{ord}_m(-p)$；全部 $\phi$ 与微分在 $\mathbf F_{p^2}$ 定义，故顶点有限。对任意这类顶点的未归一 $\ell$-邻接和为
$$
 \sum_{C\subset E'[\ell]} \mathscr E(E'/C,\phi_C T',\omega'_C)
 =\ell\big(1+\varepsilon(\ell)^{-1}\big)\mathscr E(E',T',\omega').
$$
左边的非零 $\ell$ 挠点各计一次，$O$ 多计 $\ell$ 次。全 $[\ell]$ Miller 函数范数在标签上就是 $\varepsilon(\ell)^{-1}$，其导数因子为 $\ell$，证明公式。对这里的惰性 $\ell$ 该相邻和处处为零。$(+,+)$ 有权相邻并非此未加权算子。$L_i$ 依原 CM 标尺，跨过第一条同源后第二素处的标尺须同步运输。有限图、既知单边零和原函数的极均不能自行推出 (AF2) 非零。以上几何事实独立于有限层 Selmer 强迫。

[Bannai–Kobayashi，reduced theta 与 Eisenstein–Kronecker 核](https://arxiv.org/abs/math/0610163)。
