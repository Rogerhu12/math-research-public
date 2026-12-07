# R2062：原混合六分点平面的绝对异常素数界

日期：2026-12-07（台北 UTC+8）。状态：**本定理的整个原混合分支已证明绝对有界；Serre 一致性总问题仍未完成。**

## 主定理与原输入

设 $E/\mathbf Q$ 非 CM，$p>37$ 是其实际非裂 Cartan 正规化子异常素数，$J=j(E)\in\mathbf Q$。设原商二次域与原二挠号域均为
$$
 K=k(E[2])=M=\mathbf Q(\sqrt{-3}).
$$
记
$$
 H_2=\mathbf Q(E[2]),\qquad
 H_J=M(\sqrt[3]J),
$$
并记 $H_R$ 为原模 $p$ 表示的最低旋转三商连同反射所得的真正 $S_3$ 扩张。假设 $H_2,H_J$ 是两个不同的 $S_3$ 域，且
$$
 H_R\subset H_2H_J,\qquad H_R\ne H_2,\ H_R\ne H_J.
 \tag{2062.1}
$$
等价地，在同一个 $G_M$ 上校准原三个三角后，
$\theta_R=\theta_2^a\theta_J^b$，$a,b\in\{1,-1\}$。所有字段和角都属于同一条原曲线；仅有相同支撑不满足此假设。

**存在可有效计算的绝对常数 $C_{\rm mixed}$，使每个这样的原异常素数满足 $p<C_{\rm mixed}$。** 这里不预设 $J$ 整，不限制 $J$ 的符号、立方自由代表的支撑、第四三次域的导子，不区分 $3\parallel p+1$ 与 $9\mid p+1$，也不要求 $(p-1)/2$ 有固定小因子。

具体地，[R2058](R2058-integrality-and-four-residual-families-on-the-original-mixed-six-division-plane.md) 先对同一原点给 $p>500\Rightarrow J\in\mathbf Z$。在其真实 $6p$ 混合标记曲线 $X_G$ 上，本文证明
$$
 h(J)\ll p^{9/5}\bigl(\log(2p)\bigr)^2.
 \tag{2062.2}
$$
另一方面 [R2061](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md) 的同一原 $E$ 与固定 CM 曲线的真实图给
$$
 p^2\ll1+h(J).
 \tag{2062.3}
$$
两式在大 $p$ 时不相容。因而 R2058 的 $C=2,p,p^2$ 三个剩余族在其原混合假设下全部得到绝对界，系数4早已由该结果排除。

本证明的高度上界不用模二新旧微分子格的饱和性。它先在原源 Jacobian 上构造有理整 Hecke 算子，再以原满尖域的六倍挠等式控制一个完整整周期。关键数量是每个指定 $p$ 型内的真实秩零本征系统数，而不是某个本征系统在满层上的重复次数。

## 证明

令 $N=6p$。下列第一至三节保留一个独立的 $p^4\log p$ 粗界；第四、五节逐步缩短它所用的整数对应，第六、七节完成严格低于二次幂的 (2062.2)。粗界不是主定理的额外假设。

## 一、源 Jacobian 的周期及真实 Hecke 投影

记 $X=X_G$、$B_X=\operatorname{Jac}(X)$、$g=g(X)$、$D=\deg(j:X\to\mathbf P^1)$。$p$ 处非裂 Cartan 正规化子在全群中指数为 $O(p^2)$，而其余有限商的阶有界，故 $D,g\ll N^2$。以 $j/1728$ 为 Belyi 映射，Javanpeykar 定理 1.1.1 给 $B_X$ 的稳定 Faltings 高 $h_F(B_X)\ll gD^5+g$，其中不同归一化的固定度量修正是 $O(g)$。Autissier 推论 1.4 取 $\varepsilon=1/2$，在源的典范主极化和基域 $\mathbf Q$ 上给
$$\rho(B_X)\gg (1+gD^5)^{-1/2}\gg N^{-6},$$
其中 $\rho$ 是最短非零整周期，度量与全纯微分 $\frac i2\int_X\omega\wedge\bar\omega$ 的对偶度量至多相差固定因子。这里不在一个等源商上擅用主极化。[Javanpeykar](https://arxiv.org/pdf/1403.6404#page=1)；[Autissier](https://www.math.u-bordeaux.fr/~pautissi/Matrix2.pdf#page=2)。

R2058 给原 $X$ 上一份实际权二 Hecke 本征系统 $s$，其所有系数共轭组成的有理等源分量秩零，$3$ 处为深零尖点型，$p$ 处为 $\alpha,\alpha^{-1}$ 的主系且 $\alpha^2\ne1$。全体本原系统都具有平凡中心特征，因为 $G$ 含全部标量。它们的水平整除 $N^2$。解释后一界，在 $r\mid N$ 处有模 $r$ 主同余不变量。取其中一个 $\mathrm{GL}_2(\mathbf F_r)$ 不可约组成；在平凡中心下，非一维的有限主系、Steinberg 及尖点型均有分裂对角 torus 不变量，分别可看开轨、射影线模型与有限 Kirillov 模型。故有一向量被模 $r$ 对角的满逆像固定；该群经 $\operatorname{diag}(r,1)$ 或其逆共轭后包含 $K_0(r^2)$。若出现的是一维 $\chi\circ\det$，$\chi^2=1$ 且导指数至多一；去掉该扭得到球形，而球形主系的此扭导指数至多二。

对各本原形式，删去所有与 $N$ 不互素的系数。三个素处均可通过次数至多二的逆 Euler 多项式作用于 $V_r:f(z)\mapsto f(rz)$ 完成，故均得到 $\Gamma_0(N^4)$ 上的形式，其指数是 $O(N^4)$。Sturm 界及强重数一说明 $(n,N)=1$、$n\le B$、$B\ll N^4$ 的真正 $T_n$ 能分开所有不同系统。取整数 $0\le c_n\le g^2$ 使 $S=\sum c_n T_n$ 在各不同系统上特征值互异。至多 $\binom g2$ 条非平等值超平面，每条在该整数盒的点数不超过总数除以 $g^2+1$。真 good Hecke 在源上是自伴整对应，$\|S\|\le N^{C_1}$。此处用 Deligne 的权二特征值界即可，也可用好 Hecke 两端的度。令 $Q_s$ 为其余所有不同特征值的首一乘积，保留的是 $s$ 的整个伽罗瓦轨。代数整性及该集合的伽罗瓦稳定性给 $Q_s\in\mathbf Z[T]$、$\deg Q_s\le g$。故
$$T=Q_s(S)\in\operatorname{End}_{\mathbf Q}(B_X),\qquad
0<\|T\|\le\exp(C_2N^2\log(2N)).$$
其像只含 $s$ 的有理等源分量，含该系统的全部重数。

每个几何尖 $c$ 均在 $K_N=\mathbf Q(\zeta_N)$ 上有理。在前稿所证尖域挠引理中，$I_{K_N,3}$ 在素于三 Tate 模上含 $-1$，且绝对驯分歧指数四的好化上可将三初挠点送入形式核并以一次乘三消去。因此 $6(TB_X)(K_N)_{\mathrm{tors}}=0$。用一个有理尖除子（如 $j^*(\infty)$）、Manin–Drinfeld 以及 $T B_X(\mathbf Q)$ 秩零，得到源上的真实等式
$$[6]T([P]-[c])=0.$$
该等式适用于每个尖；没有选择一次标架后即把其余尖视为有理。

## 二、各尖上的整数微分及系数界

在固定 Weil 配对的满层分量上，以同一常数归一化权一 Eisenstein 形式 $E_v$，$0\ne v\in(\mathbf Z/N)^2$。Mascot 定理 4.2.2 的零次项为 $\frac12-a/N$ 或 $(1+\zeta_N^b)/(2(1-\zeta_N^b))$，其正次项为带号单位根除数和。$N/(1-\zeta_N^b)$ 为代数整数，故 $2N E_v$ 的全部 $q_N$ 系数在 $\mathbf Z[\zeta_N]$ 中，且所有共轭的模均为 $O(N^2(1+n))$。在其他满标尖上同样成立，因 $\mathrm{SL}_2$ 仅置换 $v$。Khuri–Makdisi 的权二生成定理说明所有 $(2N)^2 E_v E_{v'}$ 张满权二空间。对 $G\cap\mathrm{SL}_2$ 的有限像取未除其阶的轨和，所得至多 $N^4$ 个 $U_i$ 张满 $X$ 的几何权二形式。其全尖 $n$ 次系数的共轭绝对值至多 $N^{C_3}(1+n)^3$。[Khuri–Makdisi](https://arxiv.org/abs/0903.1439)；[Mascot 定理 4.1.2、4.2.2 与式 4.4.1](https://link.springer.com/article/10.1007/s40993-022-00329-6)。

置每个几何尖的常数项为零，得到至多 $D$ 条 $K_N$ 线性方程。以一个最大非零子式及替换一列的子式求其核的生成向量。所有子式是代数整数；Hadamard 给每一共轭的绝对值至多 $\exp(CD\log(2N))$。所以有一组张满全部尖形式的 $u$，其每一满尖的全部 $q_N$ 系数均为代数整数，所有共轭的模至多 $A(1+n)^3$，其中 $\log A\ll N^2\log(2N)$。选 $u$ 使 $f=T^*u\ne0$。这项 $u$ 不必有理，因为选定实际有理谱的是源 Jacobian 上的 $T$。

说明好 Hecke 对每个满尖的作用。记 $\Gamma$ 为 $G\cap\mathrm{SL}_2$ 的整逆像。对 $(b,N)=1$ 取全部行列式 $b$ 的整矩阵中模 $N$ 落在 $G$ 的集合 $\Delta_b$，即通常的 $T_b$（包括素数幂时的所有子格）。选 $\delta_b\in G$ 使 $\det\delta_b\equiv b\bmod N$。在固定真实尖代表 $\gamma\in\mathrm{SL}_2(\mathbf Z)$，取 $ad=b$, $0\le j<d$ 和
$$
 H_{a,j,d}=\begin{pmatrix}a&Nj\\0&d\end{pmatrix}.
$$
因 $(N,d)=1$，这是所有指数 $b$ 的行格的完整 Hermite 代表。取 $L_{a,d}\in\mathrm{SL}_2(\mathbf Z)$ 提升 $\delta_b\gamma\operatorname{diag}(a,d)^{-1}\bmod N$。这些 $L_{a,d}H_{a,j,d}$ 正好是 $\Gamma\backslash\Delta_b\gamma$ 的完整代表：其模 $N$ 落在同一指定陪集中；任一同一行格的代表与之相差的左整特殊线性矩阵模 $N$ 在 $G$ 中。特地取 $Nj$ 使目标尖 $L_{a,d}$ 与 $j$ 无关。重量二因子为 $b/d^2=a/d$；旧 $q_N$ 的 $k$ 次项附上 $\exp(2\pi i k j/d)$。加总 $j$ 恰消掉 $d\nmid k$ 的项，其余乘 $d$。新 $n$ 次系数于是按 $ad=b$、$a\mid n$，取目标尖的旧指标 $dn/a$，并乘整数 $a$ 加总。由此 $T_b$ 保持每个满尖的代数整性，并将上面的系数常数至多扩大 $b^6$。这段按标架计算，无需对非有理 $u$ 的系数作半线性替换。

一次 $S$ 把系数常数至多扩大 $N^{C_4}$。迭代至多 $g$ 次，且 $Q_s$ 的整数系数绝对值之和至多 $\exp(C_5g\log(2N))$，所以 $f$ 在全部尖亦有
$$a_n(f)\in\mathbf Z[\zeta_N],\qquad
\max_\sigma|\sigma a_n(f)|\le A'(1+n)^3,\qquad
\log A'\ll N^2\log(2N).$$

在任意尖以真实宽 $w_c\mid N$ 和 $z=q_{w_c}$ 写展开。其 $m$ 次系数由 $q_N$ 的第 $mN/w_c$ 项读取。改变尖代表可附单位根，不影响估计。令 $m$ 是首个非零指标。$m\le2g-1$，因为全纯微分 $f(\tau)d\tau$ 在该尖的零阶为 $m-1$。非零代数整数的范数绝对值至少一，$[K_N:\mathbf Q]\le N$；故在所用的固定复嵌入
$$|a_m|\ge \exp(-C_6 N^3\log(2N)).$$
对 $0<|z|<\exp(-C_7N^3\log(2N))$，积分级数首项 $a_m z^m/m$ 严格支配其余项，因为将尾项除以 $|z|^{m+1}$ 之后，其和至多是 $A'N^3(1+m)^3$ 的绝对常数倍。因此 $\int_c^P f(\tau)d\tau\ne0$。

## 三、同一个尖的复周期比较

取 $J$ 在标准基本域的参数 $\tau$ 及真实满标尖 $c$。若 $\Im\tau\le1$，则 $|J|$ 已有绝对上界。若 $\Im\tau>1$，对应尖圆盘注入 $X$，其 $z$ 半径 $e^{-2\pi/w_c}\ge e^{-2\pi}$。对 $L^2$ 范数一的任一全纯微分，在此盘上的系数函数用平均值不等式估计，在 $|z|<e^{-2\pi}/2$ 处的绝对值由一普适常数控制。因此径向 Abel 积分 $v=\int_c^P$ 作为 $\operatorname{Lie}B_X$ 中的向量满足 $\|v\|\ll |z|$。由有理秩零与尖域挠所得的等式说明 $6Tv$ 是**源**主极化的整周期。若 $|z|<\exp(-C_7N^3\log(2N))$，则 $\|6Tv\|<\rho(B_X)$，从而 $Tv=0$。以 $u$ 配对此向量，得到 $\int_c^P f=0$，与上节矛盾。由此 $2\pi\Im\tau\ll w_cN^3\log(2N)\ll N^4\log(2N)$，标准 $j$ 展开和 R2058 的整性给出定理。

对同一 $E$ 的全部异常最大深度之积 $P_T$，R1838 的实际周期界给 $P_T\ll d_T(h(J)+\log d_T+1)$，其中 $d_T\le2^{\omega(P_T)}=P_T^{o(1)}$。因而 $P_T\le p^{4+o(1)}$，取对数并用深度为整数即给前述 $\sum_{\ell\ge p}b_\ell\le4$。该推论亦不能排除首层 $b_p=1$。

## 四、在真混合图上改进为三次方高度

上述不使用真尖首槽的论证给 $p^4\log(2p)$。在本题真实的混合图上还能统一得到
$$h(J)\ll p^3\log(2p),\qquad
\sum_{\ell\ge p}b_\ell\le3\quad(p\text{ 充分大}).$$
以下按同一复尖选择一份 $s$；第一节的 Hecke 谱分离、范数及六倍等式对选择的一切 $s$ 一致。

每个几何尖宽都是 $N$。其幺幂的幂要在 $p$ 落入 Cartan 正规化子必先为 $p$ 的倍数；在 $2$ 非平幺幂给换位而 $3$ 标记的行列式号平，故还必为偶数。此时 $2,p$ 两旋转均平；在 $3$ 的幺幂非平时是分拆的三转而违图关系，故再须被三整除。将该尖满标固定，R2058 证明 A §二给一枚非平方 $\delta=\tau_0^2\in\mathbf F_p$、固定非零加性频率及一个固定三次角 $\kappa$（或其逆），对所有 $\alpha$ 同时生效。写 $\zeta$ 为相应本原 $p$ 次单位，
$$ F(v)=\sum_{x^2=\delta+v}\kappa([x+\tau_0])\zeta^x,\qquad
 S_\alpha=\sum_{v\in\mathbf F_p^\times}\alpha(v)^{-1}F(v).$$
$F(-\delta)=1$。可取 $v_0\ne0$ 使 $\left(\frac{v_0}p\right)=\left(\frac{-\delta}p\right)$ 且 $\delta+v_0$ 为非平方：两个二次号的指定组合有 $p/4+O(1)$ 个解，因为两条线性非平和为零，乘积的二次和为 $-1$。故 $F(v_0)=0$。将 $F(-\delta)-F(v_0)$ 作 Fourier 反演，平凡角与二次角的项都消，其余每个角的差的绝对值至多二。因此
$$\max_{\alpha^2\ne1}|S_\alpha|\ge\tfrac12.$$
取达到此界的一枚 $\alpha$，由 R2058 取对应的一份 $L(g,1)\ne0$ 的规范本原形式。其水平 $L=18p^2$。把它平移为满层的 $g_0(z)=g(z/N)$，使标准尖首次 $q_N$ 系数为一；若按权二 slash 规范，乘回固定因子 $N$ 即是此约定。共轭 $\Gamma(N)$ 可直接检查它在满层有定义。其有限型是 $\mathrm{St}_2\otimes V_3\otimes V_\alpha$。以下陈述的是原 $g$ 在完整算术有限群中的向量，选择实际 $G$ 不变线后再限制到复分量。

先说明 $g_0$ 的 Petersson 范数以 $N$ 的绝对固定次幂为界。Deligne 给 $|a_n(g)|\le d(n)\sqrt n\le2n$（坏素本原 Euler 因子也满足），故上半平面全域有 $|g(z)|\ll(\Im z)^{-2}$。取 $\Gamma_0(L)\backslash\mathrm{SL}_2(\mathbf Z)$ 代表，其底行 $(c,d)$ 可取 $|d|\le L$, $|c|\le L^2+L$：从模 $L$ 的本原底行出发，取非零的 $d$；在 $\ell\mid d,\ell\nmid L$ 的素数上改变 $c$ 一个 $L$ 的倍数使其为一，所需 CRT 模数不超过 $|d|$。于是对 $\Im z=y\ge\sqrt3/2$, $|\Re z|\le L+1$，有
$$ |(g|_2\gamma)(z)|\ll |cz+d|^2/y^2\ll L^{C_8}.$$
在 $y=1$ 对宽 $w\le L$ 的整条周期作 Fourier 积分，配合该尖无常数项，在 $y>L+1$ 得 $\ll L^{C_9}\exp(-2\pi(y-1)/w)$。逐个标准基本域积分即得 $\|g\|_{\Gamma_0(L)}\ll L^{C_{10}}$。$z\mapsto z/N$ 是向同余子群的拉回；相应覆盖次数至多 $N^{C_{11}}$（该共轭群至少包含 $\Gamma(N^2)$）。满层各 Weil 分量可用行列式单位对角元辨认：规范球面新向量与其对角平移都固定该对角单位群。故在全标空间的自然不变内积、或在固定复分量的 Petersson 内积中，$\|g_0\|\ll p^{C_{12}}$。

在各有限型内用标准酉模型。$g_0$ 对应张量 $v_0$ 的 $p$ 分量是分裂对角的固定线；以射影线模型归一，它在 $\mathbf F_p^\times$ 上的值为 $\alpha(x)^{\pm1}$，在 $0,\infty$ 为零。其范数为 $\sqrt{p-1}$，其标准非平加性的 Whittaker 求和值的模为 $\sqrt p$。所求的 $G$ 不变张量 $w_G$ 是 R2058 中两组相反三角向量的反射不变和；两条 $p$ 环面角的坐标均为单位，范数为 $\sqrt{p+1}$。$2,3$ 有限群及其标准型固定。因此 $\|w_G\|/\|v_0\|\ll1$。同一不可约有限酉表示内的内积在固定归一后只差标量；也可由 Schur 正交在 $g_0$ 的全标平移中显式合成 $w_G$，令群代数系数的绝对值之和至多 $\dim(V)\|w_G\|/\|v_0\|\ll p$。故其对应的原曲线微分 $f_G\,dz$ 满足 $\|f_G\,dz\|\ll p^{C_{13}}$。

固定 $g_0$ 在标准尖的首系数一，Whittaker 函子在各端的公用标量遂消于比值。在选定的实际尖，$3$ 处非平幺幂泛函只选 $w_G$ 的一项；两处固定有限型的首值比均有绝对正下界。$p$ 处的首值与标准值之比是 $S_\alpha$ 除以上述 Gauss 和，至多差绝对值一的基变换相位。这正是 R2058 证明 A §二所用的物理首槽，此处在复数中取其绝对值。于是这个首系数的模至少 $c/\sqrt p$。在 $z=q_N$ 参数中，微分本身另有常因子 $N/(2\pi i)$，仍给下界 $p^{-C_{14}}$。

限制到上一节的固定半径尖盘。由 $\|f_G\,dz\|\ll p^{C_{13}}$、平均值不等式及 Cauchy 估计，积分的高次项在 $|z|<e^{-2\pi}/4$ 为 $O(p^{C_{15}}|z|^2)$。首项不为零且模至少 $p^{-C_{14}}|z|$，故在 $0<|z|<p^{-C_{16}}$ 时该积分非零。另一方面 $|z|<\exp(-C_{17}p^2\log(2p))$ 给 $6\|T\|\|\int_c^P\|<\rho(B_X)$，从而 $T\int_c^P=0$。$f_G$ 属于 $T^*$ 的像，故其积分须为零，矛盾。尖宽 $N=6p$ 给 $\log^+|J|\ll p^3\log(2p)$。原点整性与 R1838 随即给所述三层上界。

本节未推出 $h(J)=o(p)$，也未使用模二新旧余同调格的饱和性。


## 五、按精确的 $p$ 主系列缩短有理 Hecke 投影

保留前三节与第四节的两个独立估计。以下假设 $\alpha$ 已按第四节在原点的同一个复尖选定。令 $n$ 为其阶，$F=\mathbf Q(\zeta_n+\zeta_n^{-1})$，$d=[F:\mathbf Q]$。用真正的 $G_p=\mathrm{GL}_2(\mathbf F_p)$ 表示 $V_\alpha=\operatorname{Ind}_B^{G_p}(\alpha\otimes\alpha^{-1})$，其中 $\alpha^2\ne1$。它在特征零不可约，其精确特征值域为 $F$，两份这种表示同构当且仅当无序角色对相同。

在具有全部 Weil 配对分量的满层曲线 $\widetilde X$ 上，$G_p$ 按 CRT 在 $2,3$ 两端取恒等重标。该重标在 $\mathbf Q$ 上定义，行列式可以交换分量。记 $u:\widetilde X\to X$ 并取整对应
$$
 E_\alpha=u_*\left(\sum_{b\in G_p}\operatorname{tr}V_\alpha(b^{-1})[b]\right)u^*.
$$
其系数在 $\mathcal O_F$。Schur 正交说明它在有限 $p$ 型 $V_\alpha$ 上作用为非零正标量 $\deg(u)|G_p|/\dim(V_\alpha)$，在其余各型上为零。所有共轭的算子范数为 $p^{O(1)}$，因为拉回和迹的范数各至多 $\sqrt{\deg(u)}$，$\deg(u)$ 和 $|G_p|$ 都是 $p$ 的固定次幂量级。复共轭交换的特征 $\alpha^{\pm1}$ 在此已只计一次。

设 $m$ 是源上出现此 $p$ 型的不同本原系统数。每个系统在 $p$ 的 Weil 型为 $\alpha\oplus\alpha^{-1}$，两真正诱导角色可带未分歧因子。以模 $p$ 的全局 Dirichlet 角色 $\alpha^{-1}$ 扭转，在 $p$ 的两惯性角色变为 $1,\alpha^{-2}$，故导指数恰一。其他素数的导指数不变。所有这些互异的扭形式落在固定 Nebentypus $\alpha^{-2}$ 的 $S_2(\Gamma_0(36p),\alpha^{-2})$，或在该空间的降级空间中。其维数为 $O(p)$：例如将任一非零线性组合提升至 $\Gamma_1(36p)$，以 valence 公式除去 $\Gamma_0/\Gamma_1$ 的次数，所得 $\infty$ 处单个非零形式的零阶至多 $2[\mathrm{SL}_2(\mathbf Z):\Gamma_0(36p)]/12$。等价地用带特征的 Sturm 界。因此 $m\ll p$。

先在此型内取第四节的一份 $s$。以第一节中不同系统上两两异值的 $S$，把该型内除 $s$ 的 $F$-系数轨之外所有 $S$ 特征值的首一乘积记为 $Q_{\alpha,s}$。其次数 $\le m$，系数属于 $\mathcal O_F$，各共轭特征值的模均为 $p^{O(1)}$。故
$$
 T=\operatorname{Tr}_{F/\mathbf Q}\big(E_\alpha Q_{\alpha,s}(S)\big)
$$
在源上是有理整对应且 $\log(2+\|T\|)\ll p\log(2p)$。精确实值域的不同嵌入给互异的 $p$ 型；在原 $s$ 上迹中恰恒等嵌入有非零作用，故 $T$ 不会相消。其像只含 $s$ 的有理系数轨，沿第四节得 $h(J)\ll p^2\log(2p)$。以下以多份实际秩零系统再改进此式。

## 六、同一 $p$ 型内的多份真实秩零系统

用 R2058 的真定四元数模型。$B$ 在 $2,\infty$ 分歧，$\mathcal O$ 为类数一的 Hurwitz 极大阶。$H=\mathcal O^\times/\{\pm1\}$ 为 $A_4$。取 $\mu=i+j+3k$，$M'=\mathbf Q(\mu)$，$\mu^2=-11$，其在 $\mathcal O$ 中的嵌入为最优；$H$ 与 $M'$ 的射影正规化子交仅为恒等（Hurwitz 单位诱导有向四面体坐标置换，只有恒等能保直线 $(1,1,3)$）。取 $M'$ 真 toric 线，在 $3$ 处于固定深零尖点型的有限模型中取单位向量 $w_3$，在 $p$ 的 $V_\alpha$ 内取单位向量 $w_p$。两处分裂时均取与平凡环面角色相应的真实线。$M'$ 类数一，R2058 中平凡 toric 周期的 Riesz 向量即
$$ w=\sum_{h\in H} h(w_3\otimes w_p) $$
至一个与 $h$ 无关的非零因子。其本征支撑中的每份系统 $g$ 皆满足 $L(g,1)L(g\chi_{-11},1)\ne0$。这是 toric 线性泛函自身在该系统上的非零投影，故由真实 Waldspurger 公式可逐件断言。特别其对应的有理等源因子秩零，所有这些系统有第一节所用的同一 $2,3$ 型，且在原 $X_G$ 上有第四节所用的真不变线。

取 $X_0=p^{1/5}$，在区间 $[X_0/2,X_0]$ 选所有惰于 $M'$ 且不除 $6p$ 的素数 $r$。对充分大 $p$，固定判别式的算术级数素数定理给其数 $k_0\gg X_0/\log(2X_0)$，常数有效。固定一个 Hecke 行动惯例后，由类数一和 $\mathcal O_r\simeq M_2(\mathbf Z_r)$，$T_rw$ 正比于
$$
 \sum_{b\in\mathcal O,\ \operatorname{Nrd}b=r\; /\{\pm1\}}
           \pi_3(b)w_3\otimes\pi_p(b)w_p .
$$
更精确地，范数 $r$ 的主右理想数为 $r+1$，其生成元的全部选择是一份 $\mathcal O^\times$ 轨；对 $H$ 的无除法求和还原上述每一项一次。换取逆的惯例只把每个 $b$ 换成 $\bar b$；在各真表示中有理标量作用平凡。每个和含 $12(r+1)$ 个单位向量。标记其 $p$ 环面轴为 $b\mu\bar b/r$ 的无向轴。

这些无向轴在有理四元数代数内全部不同。若 $b,c$ 产生同一轴，则 $\bar c b$ 在 $M'$ 的正规化子中。$r\ne s=\operatorname{Nrd}c$ 时，$\operatorname{Nrd}(\bar c b)=rs$ 在 $r$ 为奇赋值；在未分歧二次 $M'_r$ 的正规化子中，所有元素的行列式赋值都是偶数，矛盾。具体地，$M'_r$ 的单位正固定 $\mathrm{PGL}_2(\mathbf Q_r)$ 树的唯一顶点，此点正对应 $\mathcal O_r$；正规化子属于 $\mathbf Q_r^\times\mathrm{GL}_2(\mathbf Z_r)$。$r=s$ 时同一论证给 $\bar c b/r\in\mathcal O_r^\times$，它在其他各处亦整，故属于 $\mathcal O^\times\cap N(M')=\{\pm1\}$，从而 $b=\pm c$。

在 $\overline{\mathbf F}_p$ 中，两条轴甚至不共享一条特征线。对不同的 $b,c$，整四元数 $[\ b\mu\bar b,\ c\mu\bar c\ ]$ 非零，因为定四元数中非标量元素的中央化子恰为二次域。有共同特征线将令两个矩阵同时上三角，其交换子行列式为零。因此 $p$ 整除该非零整四元数的正范数。另一方面该范数至多 $4\cdot 11^2 r^2s^2\le 484X_0^4<p$（充分大 $p$），矛盾。

$\pi_p(b)w_p,\pi_p(c)w_p$ 的内积绝对值至多 $2\sqrt p/(p-1)$。这可直接在 $\mathbf P^1(\mathbf F_p)$ 的诱导模型中验证：每条轴给一个具有其两个特征线为零点的平方自由齐次二次式 $Q_b$；单位归一后的内积是 $\alpha(Q_b/Q_c)$ 的和除以轨长 $p-1$ 或 $p+1$，至多差一个模一因子。分裂轴的两个零点从长轨中删去，非裂轴没有有理零点。四个几何零极点互异；在其每一处 Kummer 层的局部单值均非平，紧支撑一阶上同调维数二，零阶和二阶上同调均消失，故得上述 Weil 界。$3$ 处向量之间的内积模至多一。所有上述分项的总数 $\ll X_0^2/\log(2X_0)$，乘该非对角上界趋零。其酉 Gram 矩阵严格对角占优，故全部分项复线性独立。各 $T_rw$ 有非空且两两不交的支撑，所以这些 Hecke 平移亦独立。由于每个 good $T_r$ 在单一系统的全部重数上按同一标量作用，$w$ 在固定型内至少支撑 $k_0$ 个不同系统。此处所得是不同系统数，而非同一本征系统在全标中的表示维数。

## 七、小的整秩零算子与原点的绝对素数界

在所选 $\alpha$ 的 $m$ 份系统中，把上节 Riesz 支撑及其整个有理系数轨的成员列为“好”。其数 $k\ge k_0$；对原型的每个域共轭，坏系统数都是 $m-k$。其余全列作坏，即使其中某件秩零也不借用。好系统的全部 $3$ 型都是原来的深零尖点型，故第一节对尖域挠的 $6$ 倍控制同时适用。

在 $(t,N)=1,\ t\le B\ll N^4$ 的真 Hecke 中选出 $T_{t_1},\ldots,T_{t_m}$ 使对这 $m$ 份系统的评价矩阵可逆。理由是对本原形式的任意复线性组合，逐坏处去 Euler 系数后落在第一节的同一层；若全部 $t\le B$ 的好系数为零，Sturm 界把全部好系数送零。各系统在全部好 $T_t$ 上的线性泛函独立：好 Hecke 的乘积按真 Hecke 关系仍是好 $T_t$ 的线性组合，而互不相同的系统在此代数中可用第一节的 $S$ 插值分离。因此可取所说的非零子式。

令 $\beta_i=\zeta_n^i+\zeta_n^{-i}$，$0\le i<d$。它们为 $F/\mathbf Q$ 的一组基（用 $\zeta_n+\zeta_n^{-1}$ 的次数与首一递推，首项 $\beta_0=2$）；全体共轭模均至多二。考虑 $md$ 个真正整对应
$$ Z_{ij}=\operatorname{Tr}_{F/\mathbf Q}(\beta_iE_\alpha T_{t_j})\in\operatorname{End}_{\mathbf Q}(B_X).$$
对此等式展开字符中心和，系数逐项是有理整数。它们的范数全为 $p^{O(1)}$。在所选 $\alpha$ 的系统上迹中只有恒等嵌入有贡献。由可逆评价矩阵及 $\{\beta_i\}$ 的有理线性无关性，$Z_{ij}$ 有理线性独立；其支撑全在 $d$ 个共轭有限型上。

在这 $md$ 个对应上取 $0,\dots,M$ 的整系数。坏系统所有共轭上的 $d(m-k)$ 个特征值都是真实代数整数且模为 $O(p^{C}mdM)$。任两不同坏评价向量的最大距离至少一：在它们相异的某一坐标取差，所得非零代数整数的全体共轭仍为同一差向量中的坐标；由范数即可。分割各实坐标为长 $1/2$ 的区间，最多得到 $(1+C p^C mdM)^{d(m-k)}$ 个不同坏评价向量。取
$$ \log(2+M)\le C'(m/k)\log(2p) $$
且使 $(M+1)^{md}>(1+C p^C mdM)^{d(m-k)}$；例如把常数 $C'$ 取得足够大后向上取整。两组系数的差给非零整对应 $T$，它消去全部坏系统，并满足
$$ \log(2+\|T\|)\ll (p/k)\log(2p).$$
它在原 $\alpha$ 内亦非零，否则其余所有共轭有限型也零。故其真像里有第四节所用的至少一份微分，且同一个 $|S_\alpha|\ge1/2$ 对该型内的全部好系统均有效。

在原实嵌入的同一几何尖上，第一及四节分别给 $6T\int_c^P$ 为源整周期、以及在 $0<|q_N|<p^{-C}$ 有真正非零的像微分积分。故
$$
 h(J)\ll p(1+p/k)\log(2p)\ll p^{9/5}(\log(2p))^2 .
$$
此式不区分 $9$ 是否整除 $p+1$，不限制原 $J$ 的符号、非零立方代表的素支撑或第四三次域。全程只用 R2058 的同一真混合线和原整点。

最后在 $K=\mathbf Q(\sqrt{-3})$ 上，R21 真 CM 比较给一个绝对有界次扩域，使 $E[p]$ 与固定有 $j=0$ 的 $A_0[p]$ 同构。选该域上的线性同构再乘 $\mathbf F_{p^2}^\times$，在指定复嵌入把两条标准最短周期的 $p$ 等分点彼此配准。对 $B=(E\times A_0)/\operatorname{graph}(\phi)$，在 $[p]$ 的余因子 $\psi:B\to E\times A_0$ 上取极化 $\psi^*(nL_E\boxtimes L_{A_0})$、$n\asymp \Im\tau_E$。由 $E$ 非 CM，这条提升周期在 $B$ 中生成整个阿贝尔子簇；其范数平方 $n/\Im\tau_E+1/\Im\tau_{A_0}$ 有绝对上、下界。极化度为 $2np^2$，且 $h_F(B)\le h_F(E)+h_F(A_0)+\log p$。Gaudron–Rémond 定理 1.3 以及 $h_F(E)\ll 1+h(J)$，给
$$ p\sqrt{1+h(J)}\ll 1+h(J)+\log p, \qquad p^2\ll 1+h(J) $$
（若 $h(J)\ll \log p$，第一式先直接限制 $p$）。这使用整 $J$，故 $\Im\tau_E\asymp 1+h(J)$。与上式冲突即给绝对有效的 $p$ 界。这一结论针对原 $6p$ 图中真正混合的两条三次线；单一、未混合的三次线以及原 $K\ne\mathbf Q(\sqrt{-3})$ 的线性比较属于别的量词。[Gaudron–Rémond，定理 1.3](https://ems.press/content/serial-article-files/43351#page=4)。


## 八、量词边界与逐项核验

本结果完全消费 (2062.1)，不会从“同一个虚二次域”直接推出该关系。特别地，若 $H_R$ 不在 $H_2,H_J$ 的平面内，或者 $k(E[2])\ne M$，或者原 $K\ne M$，不属于本定理。R2054 的同原三商、R2056 的真二挠同商与本定理是互补的已证分支；它们的并仍未覆盖全部 $E/\mathbf Q$。

源稿为 [原混合曲线高度全文](../notes/2026-12-07-polynomial-heights-in-the-original-mixed-six-division-plane.md)，2127539a4fe41be57b751c32afd134a31de237c7（冻结全文25327字节）。root 完整独核七节，global 独核全部短四元数轴、正规化子局部范数与单周期比较，kummer 独核固定型扭后系统计数和整个有理整数格。R2061 的平方级下界已独立登记，未用本结果作输入。

以下接口均在正文中实际支付：

- 所有满层 Weil 配对分量一起给 $\mathbf Q$ 上的常群重标；只在一个辛分量上操作行列式不是这里的对应。
- 固定型计数包括所有 $2$ 处旧系统。它们被列入坏谱，并未因含有限 Steinberg 型就当作新系统。
- 真实 $\mathcal O_F$ 系数中心和取全域迹后，逐项系数为有理整数，形成原 Jacobian 的真同态。
- 坏谱的全体代数共轭都进入实评价向量，故非零代数整数的范数确实给最大距离至少一；未把复维误作实维。
- 短向量在原指定 $\alpha$ 型内必非零，而同一个尖的物理 Whittaker 首槽对该型内每份好系统通用。
- 每个好系统来自同一个 $-11$ toric Riesz 泛函的 Hecke 支撑，确有其自身的 $L(g,1)\ne0$；未由平均非零替换所有系统。
- 使用源 Jacobian 的典范主极化与完整周期向量，避免为一个商假设主极化，或由单个微分积分小就断言整周期为零。

外部高度与系数输入已由 root 直接核原文：[Javanpeykar 定理1.1.1及§2.3](https://arxiv.org/pdf/1403.6404)、[Autissier 推论1.4](https://www.math.u-bordeaux.fr/~pautissi/Matrix2.pdf#page=2)、[Mascot 定理4.1.2、4.2.2及§4.4](https://link.springer.com/article/10.1007/s40993-022-00329-6)、[Gaudron–Rémond 定理1.3和§6.10.2](https://ems.press/content/serial-article-files/43351#page=4)。真正满尖域上的六倍控制另见[已证整数挠引理](../notes/2026-12-07-rational-cm-points-in-the-surviving-mixed-cubic-families.md)，907a66b1a652fc236abb3dbc4322974eb82ca99e。原有 toric 周期、Kato 秩零和真图首槽均按 R2058 的已付范围使用，不扩张它们的量词。
