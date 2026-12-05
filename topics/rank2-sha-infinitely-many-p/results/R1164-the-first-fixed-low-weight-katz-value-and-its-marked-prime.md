# R1164 — 首个固定低权的实际反圆分 Katz 值与指定素位的两位判据

设 $K=\mathbf Q(i)$、$E=E_{137}$ 或 $E_{219}$，其中 $E_d:y^2=x^3-d^2x$，$\psi=\psi_E$ 为其 Hecke 字符，$\mathfrak f=\operatorname{cond}(\psi)$。两曲线在 $\mathbf Q$ 上的秩均为二，根数均为 $+1$（无平方因子正 $d=137,219$ 分别为 $1,3\bmod8$，即 congruent-number twist 的正号类）。略去固定的坏素数，令 $p\equiv1\bmod4$，选取标记素位 $\mathfrak p\mid p$ 和相应的代数数嵌入。按[原反圆分分支 R40，(2)–(3)](R40-anticyclotomic-second-coefficient-and-full-selmer.md)，记 $F^-_{E,p}(T)$ 为先以 $\psi_{\mathfrak p}$ 扭转再投至反圆分 $\mathbf Z_p$-扩张的整 Katz 测度，取 $\langle\psi_\mathfrak p/\psi_{\bar{\mathfrak p}}\rangle(\gamma)=1+p$。这是从实际通常 Selmer 中心出发的坐标。

**结论。** 在分裂素数中相对密度一的同一集合上，两条曲线均满足
$$
 F^-_{E,p}\big((1+p)^2-1\big)\ne0. \tag{1}
$$
对 $n=(p-1)/2$，同一集合上每个阶恰为 $n$ 的 $p$-环类字符 $\chi$ 都满足 $L(\psi^5\chi,3)\ne0$。指定的 principal 分支在权二位移对应一个确定的 $\chi=\xi_p$。其 Katz 插值的分歧 Gauss 因子具有赋值 $2+2/(p-1)$。设
$$
 A_{E,p}=\frac{\pi_{\rm circ}^{\,2}}{\Omega_\infty^5}L(\psi^5\xi_p,3),\qquad
 D_{E,p}=\tau_{\mathfrak p}(\omega^{-2})\,A_{E,p}, \tag{2}
$$
其中 $\Omega_\infty$ 是良好积分 CM 模型所定的 Katz 周期，$\pi_{\rm circ}=3.14159\ldots$，$\omega$ 为 Teichmüller 字符。下文详定 Gauss 和。对充分大的普通 $p$，
$$
 v_p\big(F^-_{E,p}((1+p)^2-1)\big)=2+v_{\mathfrak p}(D_{E,p}). \tag{3}
$$
式 (1) 使 (3) 之右端在一个密度一集合上有穷。若 $v_{\mathfrak p}(D_{E,p})<2$，通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。本文未证这一严格不等式有无穷多解。

## 一、低权、导子与每个忠实字符的符号

令 $\delta=(\psi/\psi^c)^2$，其中 $\psi^c(\mathfrak a)=\psi(\bar{\mathfrak a})=\overline{\psi(\mathfrak a)}$。由于 $\psi((a))=\epsilon(a)a$、$\epsilon(a)\in\mu_4$，有
$\delta((a))=(a/\bar a)^2$，故 $\delta$ 可延为所有分式理想上的无限型 $(2,-2)$ 字符。以所选素位的 Teichmüller 提升定义
$$
 \xi_p((a))=\omega_{\mathfrak p}(a/\bar a)^{-2},\qquad (a,p)=1.
$$
这与生成元的选择无关。由 $K$ 类数一及分裂素数处的环类正合列，
$H_p=\mathrm{Pic}(\mathbf Z+p\mathbf Z[i])\simeq\mathbf F_p^\times/\{\pm1\}$：用 $(x,y)\mapsto x/y$ 除去对角 $\mathbf F_p^\times$，再除去 $\mathbf Z[i]^\times$ 的像 $\{\pm1\}$。平方后得到阶恰为 $n$ 的字符。其局部有限部在两个素位都非平凡，两处导子指数各为一。

令 $\varepsilon=\psi\delta\xi_p=\psi^5N^{-2}\xi_p$。它的型为 $(3,-2)$，$p$-进化身恰为 $\psi_\mathfrak p\langle\psi_\mathfrak p/\psi_{\bar{\mathfrak p}}\rangle^2$。因而其插值点为 (1) 的同一点。Agboola–Howard 的 Theorem 2.1.1 给 $\varepsilon^{-1}$ 在零处的临界值。由 $\psi\bar\psi=N$ 及共轭换理想，该值为 $L(\psi^5\xi_p,3)$。$\psi^5$ 与 $\psi$ 在有限单位群上的字符相同，故 $\psi^5\chi$ 的导子为 $\mathfrak f(p)$，对阶 $n$ 的每个 $\chi$ 相同。其 theta 新形式权六，级别为 $4N(\mathfrak f)p^2$，中心在三。

这里各 $\chi=\xi_p^u,\ (u,n)=1$ 均具有正号。比较 $\psi/N^{1/2}$ 与 $(\psi/N^{1/2})\delta\chi$ 的酉 Hecke 根数。无限位角权从一升至五，局部比为 $i^4=1$。在 $p$ 的两个素位，规范加性字符相同，酉乘性字符互逆；两处归一化局部根数的乘积是其在 $-1$ 的值，为一（在有限单位上的指数是 $\pm2u$）。原不分歧对的乘积也为一。其余有限位的扭转不分歧，局部 epsilon 因子的乘积比是 $\delta\chi$ 在 $\mathfrak f\mathfrak D_K$ 上的值或其逆。这是共轭不变的理想，形为有理理想乘 $(1+i)^e$。在有理理想上两因子都为一，在 $1+i$ 上 $\delta=-1,\chi=(-1)^u=-1$，因 $n$ 为偶数而 $u$ 奇。故正号保留。此处也核对了 $2$ 处的分歧不同理想，并未将单个字符在 $1+i$ 上的值略去。

## 二、固定权的忠实环类首矩

写 $\lambda(\mathfrak a)=\psi(\mathfrak a)^5/(N\mathfrak a)^{5/2}$，绝对值一。自对偶、根数正与权六 Mellin 公式给精确等式
$$
 L(\psi^5\chi,3)=2\sum_{(\mathfrak a,\mathfrak fp)=1}
 \frac{\lambda(\mathfrak a)\chi(\mathfrak a)}{\sqrt{N\mathfrak a}}\,
 V\!\left(\frac{N\mathfrak a}{c_E p}\right),\qquad
 V(x)=e^{-x}(1+x+x^2/2),\quad c_E=\frac{\sqrt{4N\mathfrak f}}{2\pi}. \tag{4}
$$
确实，将新形式的中心 Mellin 积分在 Fricke 不动点 $1/\sqrt{4N\mathfrak f\,p^2}$ 分割，正号使两半相等，不完全 $\Gamma(3,x)/\Gamma(3)$ 即上式 $V$。

取 Gaussian 生成元模 $\mu_4$，每个非零理想唯一写成 $(rz)$，其中 $r\ge1,\ z$ 为 primitive Gaussian 整数模单位，亦即实虚坐标互素。对 $r$ 与旧坏素数及 $p$ 互素，有 $\lambda((r))=\chi_{-4}(r)$。可在每个良好有理素数处核对：在分裂处两 Frobenius 的乘积为该素数，在惰性处 $\psi((\ell))=-\ell$。$\chi((r))=1$。令 $f_0$ 为 $\mathfrak f$ 下方有理素数的乘积。由于 $b(r)=\chi_{-4}(r)1_{(r,f_0)=1}$ 为有界部分和的固定周期序列，分部求和给
$$
 \left|\sum_{(r,p)=1}\frac{b(r)}r V(r^2 x)\right|\ll_E V(x)\quad(x>0).
 \tag{5}
$$
去掉 $p$ 倍数只再减去 $b(p)/p$ 倍的相同和，旧坏素数固定。由同一分部求和，$z=1$ 的贡献（暂不乘二）随 $p\to\infty$ 趋于
$$
 L^{(f_0)}(1,\chi_{-4})=
 L(1,\chi_{-4})\prod_{\ell\mid f_0}(1-\chi_{-4}(\ell)/\ell)>0.
 \tag{6}
$$
可先把 $r$ 截断在固定 $R$，尾一致为 $O_E(1/R)$。对角线上的 primitive $z$ 只给 $1+i$ 的单位倍，已被 $\mathfrak f$ 上方的坏位二排除。

对 $d\mid n$，阶整除 $d$ 的群 $H_p[d]$ 对应 $2d$ 个非各向同性斜率 $\ell\subset\mathbf F_p^2$，每斜率原像是行列式 $p$ 的平面整格。写 $\lambda_\ell$ 为该格中最短合格 primitive 非轴向量的长度，空集合取 $\infty$。每格半径 $R$ 内 primitive 向量 $\ll1+R^2/p$。证明可取最短基向量 $v$，其他格点分布在间距 $p/|v|$ 的平行线上。若只有中央线，它只含至多两个 primitive 倍数；若有其他线，则 $R\ge p/|v|$，且 $|v|\ll\sqrt p$，逐行计数给同一界。由此在 $\lambda_\ell$ 起按倍长区间，结合 (5) 及 $V$ 的指数尾，得到
$$
 \sum_{\substack{z\text{ 合格非轴 primitive}\\z\bmod p\in\ell}}
 \frac1{|z|}V(|z|^2/(c_Ep))\ll_E\lambda_\ell^{-1}+p^{-1/2}.
$$
把各斜率的最短向量各取一个，互异，且全平面长 $\le R$ 的整向量 $\ll R^2$，故 $\sum_{\ell}\lambda_\ell^{-1}\ll\sqrt d$。另有逐个的下界。若 $z$ 在这些斜率中，则 $(z/\bar z)^{2d}\equiv1\bmod\mathfrak p$，故 $p\mid\mathrm{Im}(z^{2d})$。它非零：否则 $z/\bar z$ 是 $K$ 中的单位根，只可能落在已去掉的轴或对角线上。因此 $|z|\ge p^{1/(2d)}$。综上，按 $H_p[d]$ 汇集的全部非轴贡献绝对值除以 $d$ 后至多
$$
 C_E\left(p^{-1/2}+\min(d^{-1/2},p^{-1/(2d)})\right). \tag{7}
$$
对所有忠实字符的平均核，在 $g\in H_p$ 上是
$$
 \frac n{\varphi(n)}\sum_{\substack{d\mid n\\g\in H_p[d]}}\frac{\mu(d)}d.
 \tag{8}
$$
在 $p\equiv5\bmod8$ 时，$K\cap\mathbf Q(\mu_n)=\mathbf Q$，这是固定 $K$ 的完整 Galois 轨。若 $p\equiv1\bmod8$，则 $4\mid n$，固定 $K$ 后两个轨按 faithful 指数 $u\equiv1,3\bmod4$ 区分。按轨平均，即在全平均中再插入 $1\pm\chi_{-4}(u)$。为控制附加核，对 $(u,n)=1$ 用 Möbius 展开后只余奇数 $d\mid n$；写 $N'=n/d$，内和是
$\chi_{-4}(d)\sum_{v\bmod N'}\chi_{-4}(v)e(rv/N')$，其中 $r$ 是 $g$ 的循环对数，$e(x)=\exp(2\pi i x)$。按 $v\bmod4$ 分组，内和仅在 $r=(N'/4)s,\ s$ 为奇数时非零，绝对值为 $N'/2$。故仅需 $H_p[4d]$ 中的斜率，取实际 $\gcd(4d,n)$ 可知 (7) 对这项仍适用，只将 $p^{-1/(2d)}$ 换为 $p^{-1/(8d)}$ 并修改固定常数。附加核在 $g=1$ 为零。

最后取 dyadic $X<p\le2X$，分别在素数 $p\equiv1,5\bmod8$ 中平均 (7) 在 (8) 中给出的绝对误差。令 $D=\sqrt{\log X}$。$d\le D$ 的和至多 $D\exp(-\sqrt{\log X}/8)$。$D<d\le\sqrt X$ 时，$d\mid n$ 蕴含 $p\equiv1\bmod 2d$；Brun–Titchmarsh 不等式及固定进程 PNT 给此事的相对频率 $\ll1/\varphi(d)$，故此段误差
$\ll\sum_{d>D}d^{-1/2}/\varphi(d)\ll D^{-7/16}$，用 $\varphi(d)\gg d^{15/16}$。$d>\sqrt X$ 时按整数倍数计数给总误差 $\ll\log X\sum_{d>\sqrt X}d^{-3/2}$。$p^{-1/2}\tau(n)=o(1)$，且外因子 $n/\varphi(n)\ll\log\log(3X)$ 仍保总误差趋零。于是每一轨的首矩在密度一意义下趋于 $2L^{(f_0)}(1,\chi_{-4})$。特别是每轨中至少有一个非零中心值。将倍长区间从给定上界向下求和，并将固定小素数单独计入，即得自然相对密度。

对固定 $K$ 的每个自同构 $\sigma$，theta 新形式的 Fourier 系数公式直接给 $f_{\psi^5\chi}^\sigma=f_{\psi^5\chi^\sigma}$。Shimura 的临界值 Galois 等变性（此处平凡 Dirichlet twist、权六、$m=3$）给零与否在每轨恒定。故每个 faithful 值皆非零；对两个固定 $E$ 取密度一集合之交即可。这里用 Galois 等变性传递的是零与非零，未传递标记素位的赋值。

## 三、分歧 Gauss 和及原第四位

用 Hida–Tilouine 的 idelic 约定写 $\lambda_{\rm HT}=\varepsilon^{-1}$，从而插值一侧的复 $L$ 函数为 $L(0,\lambda_{\rm HT})$；选取与 $\mathfrak p$ 相应的 ordinary CM 型。原文 (0.8)、(0.10) 及 Theorem II 给分歧因子
$$
 W_{\mathfrak p}=p^{-1}\lambda_{{\rm HT},\mathfrak p}(p^{-1})
 \sum_{x\in\mathbf F_p^\times}\lambda_{{\rm HT},\mathfrak p}(x)\zeta_p^{cx}.
 \tag{9}
$$
$c\in\mathbf F_p^\times$ 由所用 different 与加性字符给出，更换只乘单位。环类 $\xi_p$ 在理想 $(a)$ 上取 $\omega(a/\bar a)^{-2}$，相应分歧局部乘性字符在 idelic 单位 $(x,1)$ 上取其逆 $\omega(x)^2$；故 (9) 用 $\omega(x)^{-2}$。另 $v_{\mathfrak p}(\lambda_{{\rm HT},\mathfrak p}(p^{-1}))=3$：$\psi((\varpi))$ 是 $\varpi$ 的单位倍，$\psi^c((\varpi))$ 是 $\bar\varpi$ 的单位倍，对 $\mathfrak p=(\varpi)$，$\psi^3(\psi^c)^{-2}$ 的斜率为三。用有理局部均匀元 $p$ 替换 $\varpi$ 及乘有限字符的所有因子均为局部单位。

设 $\tau_{\mathfrak p}(\omega^{-2})=\sum_{x=1}^{p-1}\omega(x)^{-2}\zeta_p^{cx}$。直接令 $h=\zeta_p-1$ 展开 $\zeta_p^y=(1+h)^{[y]_p}$：在次数 $a=0,1$，系数模 $p$ 分别为 $\sum x^{-2}$、$\sum x^{-2}cx$，皆零；在 $a=2$ 为 $(c^2/2)\sum1\ne0\bmod p$。$p\ge5$ 时低两阶的 $p$ 因子赋值超过 $2/(p-1)$，高阶亦如此。故 $v_p(\tau_{\mathfrak p})=2/(p-1)$。因 $\bar{\mathfrak p}$ 的导子也非平凡，两处删去的 Euler 因子都为一；Katz CM 型的局部 Gauss 乘积只取 $\mathfrak p$。上述 $W_{\mathfrak p}$ 总赋值恰为 $2+2/(p-1)$。

在 Hida–Tilouine Theorem II 取 $(a,b)=(3,-2)$，内含 $\Gamma(3)$、$K$ 的不同理想、$w_K$ 及 $2$ 的固定因子，全为充分大 $p$ 的单位；$p$-进 Katz 周期 $\Omega_p$ 对良好积分 CM 模型是单位。剩下的超越因子正是 (2) 的 $\pi_{\rm circ}^2/\Omega_\infty^5$。这给 (3)，且 $D_{E,p}$ 的标记赋值是整数。若所用积分模型改变固定代数周期，须将同一改变用于 $\Omega_p$，在其有限例外以外不改赋值。

说明通常群判据。Agboola–Howard 的正号情形及 Rubin 主猜想给实际反圆分分支为通常单 CM 分量 Selmer 对偶的特征元。由[原完整 Selmer 维数及主项 R40，§§2–3](R40-anticyclotomic-second-coefficient-and-full-selmer.md) 的同一一般比较，
$\operatorname{ord}_{T=0} F^-_{E,p}\ge\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)$；该不等式只用 $E/\mathbf Q$ 为 $K$ 的全整环 CM、$p$ 良好普通非异常及正号，与 R40 特定点的高度非零还无关。具体地，$[K:\mathbf Q]=2$ 及复共轭交换两个 CM 分量，把底域全通常 Selmer 在有理化后识为 $K$ 上一个 CM 分量；反圆分限制给基域在无穷层不变元中的嵌入，核按无全局 $p$ 挠点或控制定理有穷。对偶模在增广高度一素理想上是 DVR 上的有限长模，其长度至少为模 $T$ 后的维数，得上述界。普通非异常来自有理二挠点与 Hasse 界。Dokchitser–Dokchitser 的 $\mathbf Q$ 上 $p$-parity 定理及 $w(E)=+1$ 使该余秩为偶数。若通常 $\Sha[p^\infty]$ 无限，余秩至少四，整分支遂被 $T^4$ 整除。代入 $t=(1+p)^2-1$ 有 $v_p(t)=1$，故 (3) 强迫 $v_\mathfrak p(D_{E,p})\ge2$。同理秩二本身给 $v_\mathfrak p(D_{E,p})\ge0$。

对固定 $p$，$p\equiv1\bmod n$ 在 $\mathbf Q(\mu_n)$ 完全分裂。若更换系数嵌入而保持原低权 principal 取值，校准字符 $\xi_p$ 同时改变；分别共轭字符和指定素位只返回同一个赋值。即使各忠实中心值都非零，本文亦没有把一个标记素位的 $p^2$ 整除计入其他 $p$ 位。

## 原文

- Agboola–Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves*, Ann. Inst. Fourier 56 (2006), §§0, 2.1 and Theorem 2.1.1. [作者全文](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf)
- Hida–Tilouine, *Anti-cyclotomic Katz p-adic L-functions and congruence modules*, Ann. Sci. ÉNS 26 (1993), pp. 192–193, (0.8), (0.10), Theorem II. [原文扫描](https://numdam.org/item/10.24033/asens.1671.pdf)
- Raghuram–Tanabe, *Notes on the arithmetic of Hilbert modular forms*, Theorem 1.1, 另证 Shimura 的临界值等变公式。 [作者全文](https://repository.ias.ac.in/106021/1/hilbert_arithmetic.pdf)
- Dokchitser–Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Ann. of Math. 172 (2010), Theorem 1.4. [原文](https://annals.math.princeton.edu/2010/172-1/p11)

