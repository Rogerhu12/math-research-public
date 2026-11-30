# R1454　原 Mordell 两个高范数矩的精确圆分系数与同尖定向

**状态：已证明的全球 Kummer 等式；未由全球比例排除指定局部全零。**

取 R1448、R1452 的 $E_0:Y^2=X^3+1,\ \mathcal O=\mathbf Z[\zeta_3],\ \pi=1+2\zeta_3$，充分大的 $p\equiv-1\bmod12$。固定一次复嵌入使 $\zeta_3=e^{2\pi i/3}$，$[\zeta_3]$ 表示 $(X,Y)\mapsto(\zeta_3X,Y)$。以下标量与同指标原点无关，可以在其所有 $w\mid Z$ 和 $p$ 上同时使用。选原全局高标记 $V_1$，$V_v=[v]V_1$；$\zeta\in\mu_p$ 和 R1448 的原 Tate 发生元相同。令 $\eta\in\mu_{3p}$ 为由 $\eta^3=\zeta,\ \eta^p=\zeta_3$ 唯一确定的原根，$\epsilon$ 为模三非平凡符号。用加法写 Kummer 类，定义
$$
 H_j=\sum_{v\in\mathbf F_{p^2}^\times} N(v)^j[Y(V_v)-1],\quad
 C^{(3)}_{-1}=\sum_{a\in(\mathbf Z/3p)^\times}\epsilon(a)a[1-\eta^a],
 \qquad C_{-2}=\sum_{a\in\mathbf F_p^\times}a^2[1-\zeta^a].
$$
取正定向 Weil 约定 $e_p(P,Q)=(-1)^p f_P(Q)/f_Q(P)$，其中 Miller 函数 $f_P$ 在 $O$ 的首项是共同切向参的 $-p$ 次幂。写
$\delta=\log_\zeta e_p(V_1,[\zeta_3]V_1)\in\mathbf F_p^\times$。则有真正全球等式
$$
            H_1=\frac{1}{2\delta}\,C^{(3)}_{-1},\qquad
            H_2=\frac{13}{9\delta^2}\,C_{-2}.                       \tag{EC.1}
$$
若用逆 Weil 配对记指数 $\delta'$，下文的 $\delta=-\delta'$，奇权应随约定反号。偶权的两种约定完全相同。下文先在特征零单位格求出系数，再约到 $p$；没有在任何指定处用调节子或圆分单位对数作分母。

## 1　Eisenstein 格的移位热核与 $X$ 除子

先取标准高标记。用 $\omega=dX/(2Y)$ 的复统一化，格为 $\Omega\mathcal O$：其完整乘子环为 $\mathcal O$，且 $\mathcal O$ 的理想类数为一。取 $V_*=\Omega/p$、$\zeta_*=e^{2\pi i/p}$、$\eta_*=e^{2\pi i/(3p)}$；$\Omega$ 的任一其它生成元只差范数一单位。将变量除 $\Omega$，在 $\mathbf C/\mathcal O$ 写
$$
 Z_z(s)=\sum_{\lambda\in\mathcal O}|\lambda+z|^{-2s}\quad(z\notin\mathcal O),\qquad K(z)=Z_z'(0).
$$
给出所用 Green 核的完整归一。令 $A$ 是格的实面积，$H_z(t)=\sum_\lambda e^{-\pi t|\lambda+z|^2}$。Gaussian 的傅里叶变换与格的 Poisson 求和给
$$
 H_z(t)=(At)^{-1}\sum_{\mu\in\mathcal O^\vee}
     e^{-\pi|\mu|^2/t} e^{2\pi i\langle\mu,z\rangle}.
$$
因此 $\pi^{-s}\Gamma(s)Z_z(s)=\int_0^\infty H_z(t)t^{s-1}\,dt$ 起初在 $\Re s>1$ 成立。在 $t<1$ 减去 $(At)^{-1}$ 留指数收敛，并补 $1/(A(s-1))$；在 $t\ge1$ 避开格点时仍指数收敛。这给 $Z_z(s)$ 在 $s=0$ 正则、在一处留数 $\pi/A$，各步可在远离格点的紧集对 $z$ 求导。在 $z=0$ 的小圆中先另剔 $\lambda=0$ 单项，同一论证给 $K(z)+2\log|z|$ 光滑：大 $t$ 余项一致指数收敛；小 $t$ 减掉的 $e^{-\pi t|z|^2}=1+O(t)$ 中常数造成的 $s=0$ 简极由 $1/\Gamma(s)$ 抵消。用平面正 Laplace 算子 $\Delta=\partial_x^2+\partial_y^2$，原求和域有 $\Delta Z_z(s)=4s^2 Z_z(s+1)$，延拓并在零求导得 $\Delta K=4\pi/A$（格点外）。

原 $X(\Omega z)$ 有除子 $[\pi]^*(O)-3[O]=[T]+[-T]-2[O]$。因 $|\pi|^2=3$，$K(\pi z)-3K(z)$ 在这些点外调和；其奇性由刚付的 $-2\log|z|$ 在三个实际位置确定。总差处处有界并调和，紧环面上只差常数，故
$$
             \log|X(\Omega z)|=-\tfrac12(K(\pi z)-3K(z))+\mathrm{const}.
                                                                    \tag{EC.2}
$$
这个常数包含原微分在 $\Omega$ 下的所有尺度，随后被非平凡高权的完整和杀掉。

## 2　同一有限特征的两个 Dirichlet 因子

令 $j=1,2$，在抽象系数环 $\mathbf Z[\mu_{p-1}]$ 取模 $p$ 的 Teichmüller 特征 $\theta=\widehat\omega^j$，固定上 $p$ 埋入使 $\widehat\omega(a)\equiv a\bmod p$；对复计算任选一个复埋入。对标准标记 $V_v=\Omega v/p$，半平面 $\Re s>1$ 的绝对收敛区有
$$
 \sum_{v\ne0}\theta(Nv)Z_{v/p}(s)
 =6p^{2s} L(s,\theta)L(s,\epsilon\theta).                       \tag{EC.3}
$$
左边先展开为 $p^{2s}\sum_{0\ne a\in\mathcal O,\ p\nmid a}\theta(Na)N(a)^{-s}$。$p$ 惰，故逐元剔去 $v=0$ 恰是删 $p$ 的 Euler 因子。取主理想时单位数为六，类数为一。对分裂素数右边有两个相同因子，惰素处为 $(1-\theta(\ell)^2\ell^{-2s})^{-1}$；三是分歧素数，只保 $(1-\theta(3)3^{-s})^{-1}$。这支付 (EC.3) 在每个素数的尺度，亦给延拓后的等式。$\theta,\epsilon\theta$ 一奇一偶；导子分别为 $p,3p$，因为 $\theta$ 非平凡且 $(3,p)=1$。令 $\theta_e,\theta_o$ 分别表示偶、奇者，并令 $f$ 为 $\theta_e$ 的原导子。

对非平凡 Dirichlet 特征 $\chi\bmod f$，从 Hurwitz 分解求值；当其为偶时将 $a,f-a$ 配对，Euler 的 Gamma 反射式给
$$
 L(0,\theta_e)=0,\qquad
 L'(0,\theta_e)=-\tfrac12\sum_{a\in(\mathbf Z/f)^\times}
                \theta_e(a)\log|1-e^{2\pi i a/f}|,\qquad
 L(0,\theta_o)=-\frac1{\mathrm{cond}(\theta_o)}
           \sum_a a\,\theta_o(a).
$$
这里只用 $L(s,\chi)=f^{-s}\sum_a\chi(a)\zeta(s,a/f)$，$\zeta(0,x)=1/2-x,\ \zeta'(0,x)=\log\Gamma(x)-\tfrac12\log(2\pi)$ 和 $\Gamma(x)\Gamma(1-x)=\pi/\sin\pi x$；$f^{-s}$ 的导数因偶 $L(0)=0$ 消失。原式见 [NIST DLMF 25.15.3](https://dlmf.nist.gov/25.15.E3)、[25.11.13](https://dlmf.nist.gov/25.11.E13)、[25.11.18](https://dlmf.nist.gov/25.11.E18) 与 [5.5.3](https://dlmf.nist.gov/5.5.E3)。

令 $X_\theta=\sum_v\theta(Nv)[X(V_v)]$，此节方括号先在乘法群与系数环之张量中读。将 (EC.2) 乘 $\theta(Nv)$ 后求和。换 $v\mapsto\pi v$ 将第一项乘 $\theta(3)^{-1}$，而 (EC.3) 的导数仅留 $6L'(0,\theta_e)L(0,\theta_o)$。因而 $X_\theta$ 在此复嵌入的对数等于
$-\frac32(3-\theta(3)^{-1})L(0,\theta_o)\sum_a\theta_e(a)\log|1-e^{2\pi i a/f}|$。
由 $g(V)=Y(V)-1$ 及 $g(V)g(-V)=-X(V)^3$，得 $2H_\theta=3X_\theta$（常数符号由总权和零消去），所以对 $H_\theta$ 的比例为
$$
                b_\theta=-\frac94(3-\theta(3)^{-1})L(0,\theta_o).     \tag{EC.4}
$$

## 3　从全部无穷位回到整数单位格

取容纳 $E_0[p]$ 与 $\mu_{3p}$ 的正规域 $D$，次数与大 $p$ 互素；外部系数域单独张量，不随点共轭。$X_\theta$ 的每个有限赋值都为零：R1361 §1 的每个 $X(V_v)$ 在好 $\ell\nmid6p$ 为单位，在 $2,3,p$ 的共同赋值为 $2/3,0,-2/(p^2-1)$（在完成域乘相应分歧指数），而 $\sum_v\theta(Nv)=0$ 精确成立。$H_\theta$ 由两两配对同样在单位格中，亦可逐位读 $Y(V_v)-1$。圆分和在原导子 $p$ 时各 $p$ 值共同、总权和零，导子 $3p$ 时 $1-\eta_*^a$ 本身已是单位。所以真实投影都在 $D$ 的单位张量。上述论证若需除以二，只在 $p$ 上的局部化中做。

任意数域嵌入的共轭可由 $g\in\mathrm{Gal}(D/\mathbf Q)$ 给出。它在 $v$ 上作用为 $t v$ 或 $t v^p$，$N(t)=\epsilon(g)\omega(g)$；$Y$ 在有理数上定义。故 $H_\theta$ 按 $\theta(\omega(g))^{-1}\epsilon(g)^j$ 作用，此处 $\omega(g)$ 取 $\mathbf F_p^\times$ 输入 $\theta$。这正是 $\theta_e(g)^{-1}$，亦即原偶圆单位和的作用。故上一节的等式在 **全部** 复单位对数坐标都成立，且同样适用于任一外部系数复嵌入。Dirichlet 单位定理使模根单位的整单位格之实对数映射在张实数后仍单射，再张复数亦然。由此得到代数系数域中的单位张量等式，比例 (EC.4)。以下有限和直接证明 $b_\theta$ 在所选系数 $p$ 位整；去除根单位后的整格局部化是自由无扭模，故其分式域中的等式为整数局部等式。$D$ 的 $p$ 根单位至多 $\mu_p$（$p^2$ 次根的有理域次数含 $p$），作用为 $\omega$，与这两个 $\theta_e^{-1}$ 不同。群阶可逆的字符投影杀去这项；其余根单位在 $p$ 完成本已为零。这才得到模 $p$ 的全球 Kummer 等式；只比较某个指定处的 $p$ 进对数不够。

## 4　两个常数和 Weil 方向

当 $j=2$，奇特征为 $\epsilon\theta$。将导子 $3p$ 的和按 $a=r+kp$，$1\le r<p,\ 0\le k\le2$ 分组。因 $p\equiv-1\bmod3$，$\sum_k\epsilon(r-k)=0$，$\sum k\epsilon(r-k)$ 在 $r\equiv1\bmod3$ 为 $-2$，其余为一。故
$$
 L(0,\epsilon\theta)=\sum_{1\le r<p,\ r\equiv1(3)}\theta(r)
       \equiv\sum_{i=0}^{(p-2)/3}(3i+1)^2=-2/9 \pmod p .
$$
末等号在 $\mathbf F_p$ 读：令 $m=(p-2)/3$，用 $(m+1)((3/2)m(2m+1)+3m+1)$。于是 (EC.4) 在标准标记的剩余类是 $13/9$。

当 $j=1$，奇者为 $\theta$。写 $S=\sum_{a=1}^{p-1}a\theta(a)$，$\varepsilon_a=\mathbf1_{a>p/2}$。置换 $b=2a-p\varepsilon_a$ 给
$(2\theta(2)-1)S=p\theta(2)\sum_{a>p/2}\theta(a)$。分母在大 $p$ 模 $p$ 为三，且 $\sum_{a>p/2}a=1/8\bmod p$，所以 $S/p=1/12\bmod p$，$L(0,\theta)=-1/12\bmod p$。此时 (EC.4) 剩余类为 $1/2$。两个算式都未用未知的广义 Bernoulli 单位性。

最后 $V_1=[b]V_*$（$b\in\mathbf F_{p^2}^\times$），$\zeta=\zeta_*^a$。重标令 $H_j$ 乘 $N(b)^{-j}$。圆单位和因 $a$ 重标乘 $a^{-j}$：当 $j=1$，将模 $3p$ 的重标取成模 $p$ 为 $a$、模三为一，保原 $\eta^p=\zeta_3$ 和 $\epsilon$。故通用比例乘 $(a/N(b))^j$。正定向 Weil 配对给 $\delta=N(b)/a$。为固定这个奇权符号，设 $\omega_1=\Omega,\omega_2=\Omega\zeta_3$ 为正定向周期，$\eta_{\omega_i}$ 为相应准周期。用已核 R1412 的 sigma 准周期和首项，标准 Miller 函数可取
$$
 f_P(z)=e^{\eta_{pP}z}
   \left(\frac{\sigma(z-P)}{\sigma(z)\sigma(-P)}\right)^p.
$$
对 $pP\in\Lambda$ 这是周期函数、首项 $z^{-p}$，且上定向的配对为 $\exp(\eta_{pP}Q-\eta_{pQ}P)$。Legendre 关系
$\eta_{\omega_1}\omega_2-\eta_{\omega_2}\omega_1=2\pi i$ 给
$e_p(V_*,[\zeta_3]V_*)=\zeta_*$；乘 $b$ 在二维上行列式 $N(b)$。从而证 (EC.1)。共轭整个嵌入时，$\eta,\zeta,\zeta_3$ 及三线符号须同时运输；没有将奇圆分和认作只在 $\mathbf Q(\mu_p)$ 的类。

特别在 R1448 (QM.3) 的同一个 $w\mid Z$，前两条连通行现在成为
$$
 3M_{p-2;cj}=-\delta^{-1}C^{(3)}_{-1}+8n[2],\qquad
 3M_{p-3;cj}=-\frac{26}{9\delta^2}C_{-2}
                   -\frac{4n}{\delta}C^{(3)}_{-1}+8n^2[2].
$$
R1452 (SX.5) 中的 $\rho_p$ 也可直接换为 $13/(9\delta^2)$。所有真分母与 $p$ 位共用这组常数；若真实局部单位类同时为零，上式不会由非零全球比例自动排除该情形。全文为纸证。

### 外部公式出处

NIST, *Digital Library of Mathematical Functions*，§25.15 (25.15.3)、§25.11 (25.11.13), (25.11.18)、§5.5 (5.5.3)，以上各式链接在§2，2026-11-30亲读。移位热核的Poisson/Mellin规范和单位格运输已在本文给出完整论证；原曲线与Weil方向沿R1361、R1412、R1448。
