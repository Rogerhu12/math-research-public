# R1412　原 Mordell 曲线非零 p 挠的最小次数范数相位、精确除法迹与逐分母高度

**已证明：最优相位插值、精确迹恒等式、绝对高度与原各分母的精确深度。模侧高度排除仍待。**

2026-11-29。固定 $d=19,43,67,163$ 之一，取 R1335–1337 的原模型 $M=M_d:y^2=x^3+27d^3$ 与整非挠生成元 $G=G_d=\pm P_0$，取原复乘域 $K_0=\mathbf Q(s)$，$s=i\sqrt3$，$\mathcal O=\mathbf Z[(1+s)/2]$。以 $dx/(2y)$ 为微分。对素数 $p>3$，在 $M$ 上有 $K_0$ 定义的两个有理函数 $f,g$，在全部 $M[p]\setminus\{O\}$ 上给同一二次范数相位。$f$ 的次数为 $(p^2-1)/4$，其余插值函数的最小次数为 $3(p^2-1)/4$，由 $g$ 达到。在同一个原 $G$ 取值，按绝对对数 Weil 高度有
$$
 h(f(G))=\frac{p^2+3}{4}\widehat h(G)+O_d(1),\qquad
 h(g(G))=\frac{3p^2+1}{4}\widehat h(G)+O_d(1).                     \tag{NP.1}
$$
若 $p$ 充分大且 $B_p(G)=Z^p>1$ 是 R1336 的原完幂，两个值在**每个** $q\mid B_p$ 都达到该相位模 $q^{v_q(B_p)}$ 的精度，且 $v_q(g(G)-f(G))=v_q(B_p)$。具体记法见 §4。两者之差还给原 $\psi_p$ 的一个精确二次迹恒等式。相位只读取 R1411 原尖标记中的 $M[p]$ 分量；另外的 $A_d[p]$ 分量仍需独立读出。

## 1　相位及两种实现

取 $\Lambda=\Omega\mathcal O$ 为上述实际微分的周期格（满乘子环 $\mathcal O$ 为主理想环），$x(z)=\wp_\Lambda(z)$，$y(z)=\wp'_\Lambda(z)/2$。对 $u\in\mathcal O\setminus\{0\}$、奇范数 $N=u\bar u$，定
$$
 \psi_u(z)=\frac{\sigma(uz)}{\sigma(z)^N}
          =u\prod_{S\in(\ker[u]\setminus\{O\})/\{\pm1\}}
                         (x(z)-x(S)).                                \tag{NP.2}
$$
为核等式，写 $A_\Lambda=|\Omega|^2\sqrt3/2$、$\omega=\Omega t\in\Lambda$。完整周期公式是
$$
 \sigma(z+\omega)=(-1)^{N(t)}
       \exp(\eta(\omega)(z+\omega/2))\sigma(z),\qquad
 \eta(\omega)=\pi\bar\omega/A_\Lambda .
$$
事实上一般符号在 $2\Lambda$ 上为正、另外三类为负，恰为 $(-1)^{N(t)}$，因 $2$ 在 $\mathcal O$ 惰性。$\sigma(\xi z)=\xi\sigma(z)$ 对 $\xi\in\mu_6$ 由归一乘积换序给出，因而准周期在 $\xi$ 下乘 $\bar\xi$；其在格上实线性延拓的复线性部分为零。正向基上的 Legendre 关系给 $\eta(\omega_1)\omega_2-\eta(\omega_2)\omega_1=2\pi i$，从而系数为 $\pi/A_\Lambda$。故 (NP.2) 左比的指数和两符号在平移周期下完全消去，确是椭圆函数。它在每个非零核点有单零，在 $O$ 唯一极的首项为 $u z^{1-N}$，因 $\sigma'(0)=1$。右积有相同除子及首项，且核在 $K_0$ 上 Galois 稳定，于是证明 (NP.2) 与其定义域。$[u]$ 的复微分为 $u$，共轭送 $\psi_u$ 到 $\psi_{\bar u}$。整数 $u=p$ 与通常奇除法多项式 $\psi_p$ 的首项相同。[DLMF (23.2.6)、(23.2.14)–(23.2.17)](https://dlmf.nist.gov/23.2)；[Silverman，*p-adic properties of division polynomials and elliptic divisibility sequences*，§1 Definition 1、§2 Lemma 7，原稿第5–6页](https://arxiv.org/pdf/math/0404412#page=5)。

现在取
$$
 a=(p+s)/2,\quad b=(-1+ps)/2,\quad n=N(a)=(p^2+3)/4,\quad
 n'=N(b)=(3p^2+1)/4,\qquad f=-\psi_a/\psi_{\bar a},\quad
 g=\psi_b/\psi_{\bar b}.                                               \tag{NP.3}
$$
两范数均奇，$n'=3n-2$ 故二者互素。$a,\bar a$ 的公因子整除 $p$ 与 $s$，故互素；$b+\bar b=-1$ 亦给 $b,\bar b$ 互素。特别 $p$ 分别与 $n,n'$ 互素。两个比在 $O$ 处延拓为 $-a/\bar a$、$b/\bar b$；其在曲线上的极次数分别为 $n-1,n'-1$。

固定 $\zeta=\exp(2\pi i/p)$。若 $w=\Omega t/p\bmod\Lambda\ne O$，则
$$
              f(w)=g(w)=\zeta^{(p+1)N(t)/2}.                         \tag{NP.4}
$$
证明时同时写 $u+v=p\gamma,\ u-v=\delta$。对第一比取 $(u,v,\gamma,\delta)=(a,\bar a,1,s)$，对第二比取 $(b,-\bar b,s,-1)$。第二组 $\psi_{-\bar b}=-\psi_{\bar b}$，故两个比均为 $-\sigma(uz)/\sigma(vz)$。在 $z=\Omega t/p$ 将 $uz=\Omega\gamma t-vz$ 代入周期公式；$\sigma$ 的奇性消去显式负号。两组的 $N(\gamma)$ 都奇、$\bar\gamma\delta=s$，结果是
$$
 (-1)^{N(t)}\exp\!\left(\frac{\pi|\Omega|^2N(t)\bar\gamma\delta}
                                      {2pA_\Lambda}\right)
             =(-1)^{N(t)}e^{\pi i N(t)/p}.
$$
这就是 (NP.4)，与 $\Omega$ 的六种单位选择无关。在分裂 $p$ 的两条非零各向同性线上值确为一；在惰性 $p$ 每个非零值都是本原 $p$ 次根。$O$ 处要用 (NP.3) 的延拓值，不将 (NP.4) 代到 $t=0$。

## 2　最优性及原迹因式

设 $h$ 是在全部非零 $p$ 挠点给 (NP.4) 的任一 $\overline{\mathbf Q}$ 有理函数。若 $h\ne f$，则 $h-f$ 在这些 $p^2-1$ 个不同点都有零，极次数至多 $\deg h+\deg f$，所以 $\deg h\ge p^2-1-(n-1)=3(p^2-1)/4$。$g$ 的次数恰等右边。由此 $f$ 同时是惟一最小次数插值，且严格给出下一个可实现次数。因 (NP.2) 在 $\mu_6$ 单位下变为 $\xi^{1-N}\psi_u$，两个比均经 $M/\mu_6$ 分解。可取原坐标 $J=(-4x/d)^3$，$J(G)=j(A_d)$，故相应有理分式在 $J$ 上的次数各除以六，不改原点值。在 $K_0(M)$ 共轭下有 $\bar f=f^{-1}$、$\bar g=g^{-1}$；因此 $\;s(f(G)+1)/(f(G)-1)\;$ 在有定义时为有理数，且该固定线性分式只改绝对高度 $O(1)$。

以 (NP.2) 在两边相乘清分母，得精确恒等
$$
             \psi_p=\psi_b\psi_{\bar a}+\psi_a\psi_{\bar b}
                    =\operatorname{Tr}_{K_0(M)/\mathbf Q(M)}
                                      (\psi_b\psi_{\bar a}).          \tag{NP.5}
$$
右边只可能在 $O$ 有极，阶至多 $n+n'-2=p^2-1$；由 (NP.4) 它消于全部非零 $p$ 挠点。其 $z^{1-p^2}$ 系数为 $b\bar a+a\bar b=p$，故不为零且比例恰为一。这在特征零的原模型成立，不借模 $p$ 的函数等值提升。

## 3　在整生成元处的绝对高度

取 $K_0$ 各处通常的绝对值 $|\cdot|_v$（复处取模），$d_v=[(K_0)_v:\mathbf Q_v]/2$，按 $\sum_v d_v\lambda_v(P)=\widehat h(P)$ 归一 Néron 函数，使 $\widehat h=\tfrac12h(x)+O_d(1)$。在所选固定 Weierstrass 模型
$$
 \lambda_v([2]P)=4\lambda_v(P)-\log|\psi_2(P)|_v+C_v
$$
中 $C_v$ 只依模型和位，$\psi_2$ 的整体号不影响绝对值。在好模型好约化位 $\lambda_v(P)=\tfrac12\log^+|x(P)|_v$；一般 $\lambda_v$ 仅在 $O$ 有形如 $-\log|z|_v+O_v(1)$ 的奇性、在其余点连续且处处有常数下界。[Silverman，*Advanced topics in the arithmetic of elliptic curves*，VI Theorems 1.1、4.1](https://doi.org/10.1007/978-1-4612-0851-8)；[Bartosz Naskręcki、Matteo Verzobio，*Common valuations of division polynomials*（2024 在线，Proc. RSE A 155 (2025), 1646–1660），Lemmas 3.2、3.3，公式 (3.2) 及其 $n=2$ 的来源](https://doi.org/10.1017/prm.2024.7)。

对 $(u,\bar u)=(a,\bar a)$ 或 $(b,\bar b)$ 写 $r=\psi_u/\psi_{\bar u}$。由 $\sigma$ 商约去中间项有 $r(2P)/r(P)^4=\psi_2([u]P)/\psi_2([\bar u]P)$，两边的 $\psi_2$ 用同一规范。故
$$
 L_v(P)=\log|r(P)|_v+\lambda_v([u]P)-\lambda_v([\bar u]P)
 \quad\text{满足}\quad L_v(2P)=4L_v(P).
$$
各核点附近由简单零极和当地参数看出两对数奇性相消，$O$ 处两拉回的奇性也相消；$L_v$ 在紧群 $M((K_0)_v)$ 上有界（该界此时可依赖 $u$）。对非挠 $G$ 取 $2^jG$ 后除 $4^j$，得 $L_v(G)=0$。因而有无隐含常数的恒等
$$
 h(r(G))=N(u)\widehat h(G)
          -\sum_v d_v\min\{\lambda_v([u]G),\lambda_v([\bar u]G)\}.   \tag{NP.6}
$$
确实 $\log^+|r(G)|_v=\lambda_v([\bar u]G)-\min(\lambda_v([u]G),\lambda_v([\bar u]G))$，并用 $\widehat h([\bar u]G)=N(u)\widehat h(G)$（极化 $(O)$ 拉回在数值等价中乘以次数，或用 Rosati 范数）。

每个 $q\nmid 6d$ 是该模型好位，$G$ 整故约化非 $O$。若 $[u]G,[\bar u]G$ 同约为 $O$，由 $\mathcal O$ 中的 Bézout 关系与好模型上各自延拓的自同态，$G$ 也必约为 $O$。该论证包括 $q\mid N(u)$；不依赖两个核在这些位的可分性。因此 (NP.6) 的最小值在所有此类位恰为零。其余有限位与复位共有固定有限个。对 $u=a$ 两点之差恒为 $[s]G\ne O$；对 $u=b$ 两点之和恒为 $-G\ne O$。在各紧局部群取 $O$ 的小邻域，使两点同时在其内不可能有这个固定非零差（或和）。邻域外 $\lambda_v$ 有固定上界，整群上有固定下界，所以每个最小值的绝对值都由 $d$ 与该位控制，**与 $p$ 无关**。这同样支付无穷位；复共轭还使两点的复处局部高度相等。代回 (NP.6) 即得 (NP.1)，无需对随 $p$ 改变的系数给朴素多项式高度上界，也无需取扩域范数。由 $\widehat h(G)>0$，充分大 $p$ 的 $f(G),g(G)$ 均非根单位，前节有理线性分式遂有定义。

## 4　同一原分母素数的完整深度

R1335 (ME.1)–(ME.2)、R1336 §2 给出充分大同指标原点的每一个 $q\mid B_p$ 均为 $q\nmid6d$ 的好素数，$q\equiv\pm1\bmod p,\ q\ge2p-1$；特别 $q\ne p$。因 $G$ 是该模型的整非挠生成元，其约化非 $O$，阶又整除 $p$，所以恰为 $p$。在 $q$ 上固定一个几何位并沿同一嵌入运送 (NP.4) 的 $M[p]$ 与 $\zeta$，令 $w$ 为该约化点唯一的 $p$ 挠提升（素于 $q$ 挠的约化是同构）。取 $v(q)=1$。在光滑无穷远盘以 $t=-x/y$ 为参数，$[p]$ 的线性系数 $p$ 为 $q$ 单位，所有高项均整；因此
$$
 v(t(G-w))=v(t([p](G-w)))=v(t([p]G))=v_q(B_p)=e_q.
$$

这些 $q$ 均与 $nn'$ 互素。若 $q\mid n$，写 $k=n/q$，则 $4k\equiv\pm3\bmod p$、$0<4k\le(p^2+3)/(2p-1)<p-3$（$p$ 充分大），其中正余数三也不可能为四的倍数，故不可能。若 $q\mid n'$，则 $k=n'/q$ 给 $4k\equiv\pm1\bmod p$ 与 $0<4k<(2p-1)$，故作为四的倍数只能是 $p-1$ 或 $p+1$；二者须整除 $3p^2+1$，但该整数模二者均余四。故 (NP.2) 所用核及 $M[p]$ 在此好位全 étale。非零核点有整横坐标，前系数均为单位，且 $w$ 不落两种核的任何零点或极点的约化，因其阶为 $p$。于是 $f,g$ 在 $w$ 的整局部环内可逆，得
$$
 f(G)\equiv g(G)\equiv f(w)=\zeta^{(p+1)N(t_w)/2}\pmod{q^{e_q}},
 \qquad w=\Omega t_w/p\bmod\Lambda
$$
（右端沿所选代数嵌入作运输）。再由 (NP.5)，$g-f=\psi_p/(\psi_{\bar a}\psi_{\bar b})$。在 $w$，分母为单位；$\psi_p$ 的约化有单零，因为核在好纤维为 étale，且奇阶核点不是二挠，$x-x(w)$ 是局部参数，(NP.2) 中其它横坐标因子为单位。于是 $v(g(G)-f(G))=e_q$，在两个同余中至少一个恰达此深度。原 $e_q=pv_q(Z)$，所以整个精度随原完幂保留；没有把若干个只在模 $q$ 相等的相位拼成深同余。

§2 还说明纯 $M$ 侧同相位的另一读取恰好需要其余四分之三的次数。(NP.1) 两个主项之和为 $(p^2+1)\widehat h(G)$，在主阶上已用尽同一分母的 $p^2\widehat h(G)$ 尺度。若要将 R1411 的两种 CM 标记合用，仍须控制真正模侧函数的同一原点值、系数高度和各个 $q$ 的共同精度。全文纸证，无数学程序。