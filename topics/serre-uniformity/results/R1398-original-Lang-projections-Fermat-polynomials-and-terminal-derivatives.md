# R1398　原 Miller 函数的两个 Lang 角色投影在固定 Fermat 三次上的全式、两端相位与真实末导数

2026-11-29。会话 Astra-serre-24b8836b-20261126；o1_theta_resume。**已证明。** 沿 R1395 的 $p=6k-1>37,\ m=3k-1,\ E:V^2=U^3+v^2,\ v^2=-108,\ v^p=-v,\ Q=(0,v),\ \omega=dU/(2V),\ D=d/\omega$。原 $F_Q=((V+v)/(V-v))^k$，$D\Psi=\delta$，$\Psi$ 在 $O$ 唯一极、阶 $p$、以 $t=-U/V$ 的首项 $t^{-p}$ 归一。$\pi=1-F:E\to E$，$G_0=\ker\pi=E(\mathbf F_p)$，$\chi(R)=((V_R+v)/(V_R-v))^{2k},\ \chi(O)=1$。对角色 $\rho$ 置 $T_\rho f(P)=\sum_{R\in G_0}\rho(R) f(P+R)$。

## 1. 将整条平移投影降到一张固定三次

写 $\Gamma=(2v)^{2k},\ \gamma=v/\Gamma$，则 $\Gamma^p=\Gamma,\ \Gamma^3=-4v^2,\ \gamma^3=-v/4$。取 R1395.4 的真有理函数
$$
 \alpha=H_+=\frac{(V+v)^p+U^{p-1}(V+v)}
 {(U^{p-1}-1)(V+v)^{2k}},\qquad \beta=U(\pi P)/\alpha .
$$
于是
$$
 \alpha^3=V(\pi P)-v,\quad\beta^3=V(\pi P)+v,\quad
 \beta^3-\alpha^3=2v,\qquad D\alpha=\beta^2,\quad D\beta=\alpha^2.       \tag{1398.1}
$$
$D$ 在 $\pi$ 下不变，故微分前三次关系即得导数。在 $R\in G_0$ 下 $\alpha,\beta$ 各按 $\chi,\chi^{-1}$ 平移。在 $O$ 二者首项均为 $-1/t$；第二式用 $U(\pi P)\sim t^{-2}$。覆盖函数域 $K(E)^{\ker\chi}=K(\alpha,\beta)$：右边含 $U(\pi P),V(\pi P)$，加 $\alpha$ 的次数恰为三，因为 $G_0$ 的平移在 $\alpha$ 上满射 $\mu_3$。射影补全是上述光滑固定 Fermat 三次，至原 $E$ 的三同源无分歧，$U=\alpha\beta,V=\alpha^3+v$ 为目标坐标。以下所有插值在同一 $\pi$ 的纤维上。

令 $C_v=(-1/(2v))^k,\ X=\alpha^3,\ Y=\beta/\alpha$。对 $j=1,2$，则作为源 $E$ 上的全局有理函数，
$$
 \boxed{\quad f_j(P):=(T_{\chi^{-j}}F_Q)(P+Q)
       =C_v Y^j\sum_{r=1}^k\binom{-j/3}{k-r}(2v)^{k-r}X^r .\quad}       \tag{1398.2}
$$
显示式是 $\alpha,\beta$ 的真多项式，因为 $3r-j\ge1$。故极只可能位于 $G_0$。在 $O$ 有 $Y\to1$，且 $Y^3=1+2v/X$。以 $X^{-1}$ 作展开，截取 $(1+2v/X)^{-j/3}$ 到 $X^{1-k}$ 给右式除 $C_v$ 与 $X^k$ 的差正则，所用阶乘全 $<p$。原三挠平移给 $F_Q(P+Q)=C_v(V(P)-v)^k$。形式群律给 $\pi^*t=t+O(t^p)$，而 $(V-v)^k$ 极阶 $3k<p-1$，所以 $(V(\pi P)-v)^k$ 与 $(V(P)-v)^k$ 的主部完全相同。$T$ 的和在 $O$ 只有 $R=O$ 贡献极。两边同带 $\chi^j$ 角色，所以在整个 $G_0$ 所有主部相同；差无极且角色非平凡故为零。对平凡角色同理有
$$
 (T_1 F_Q)(P+Q)=C_v(V(\pi P)-v)^k.                                 \tag{1398.3}
$$
此时无极差须核常数。在 $P=-Q$，$\pi P=Q$，右边零；左边是 $\sum_{\zeta\in\mu_{p+1}}\zeta^k=0$。这里未将 $\pi$ 在所有正则项上换成恒等。

## 2. 两个原三挠位置的全部首项与两个规范原函数

在 $P=\pm Q$ 的每个局部式中，用原不变微分归一的局部一阶参数 $s$，即 $\omega/ds=1$ 在该点。$P=Q$ 时原分式直接给 $\alpha(Q)=2\gamma$、$\beta(Q)=0$，$\beta=(2\gamma)^2s+O(s^2)$。在 $-Q$，$V+v=U^3/(V-v)\sim-U^3/(2v)$；(1398.1) 前的有理式给 $\alpha\sim(2v)^{2k-1}U\sim-\Gamma s$。$\beta^3(-Q)=2v,\ \beta^2(-Q)=-\Gamma$，故 $\beta(-Q)=-2\gamma$。由 (1398.2) 的 $r=1$ 项及在 $P=Q$ 的交错二项和，得
$$
 \begin{aligned}
 f_j(-Q+s)&=\frac{(-1)^k}{2v}\binom{-j/3}{k-1}(-2\gamma)^{6-j}
                  s^{3-j}+O(s^{4-j}),\\
 f_j(Q+s)&=(-1)^{k-1}\binom{-j/3-1}{k-1}(2\gamma)^j s^j+O(s^{j+1}).
 \end{aligned}                                                        \tag{1398.4}
$$
第二式用 $\sum_{h=0}^{k-1}(-1)^h\binom{-j/3}{h}=(-1)^{k-1}\binom{-j/3-1}{k-1}$。$\mathbf F_p$ 中 $-1/3=4k-1,\ -2/3=2k-1$，两式二项全单位。原输入的两个点 $P+Q=O,-Q$ 分别给阶 $3-j,j$；$j=2$ 的一阶也可直接由 R1395.6 的有限有理点幂和读取。

若置 $I_j(Y)=Y^j\sum_{h=0}^{k-1}\binom{-j/3}{h}(Y^3-1)^h$，则 $f_j=C_v\alpha^{3k}I_j(Y)$，且
$$
 I_j(1)=1,\quad I_j(0)=0,\quad
 I'_j(Y)=a_jY^{j-1}(Y^3-1)^{k-1},\qquad
 a_j=(3k-3+j)\binom{-j/3}{k-1}\ne0.                               \tag{1398.5}
$$
在每个 $\zeta^3=1$，$I_j(Y)-\zeta^j$ 有至少 $k$ 阶零，因在 $1$ 处为截断的 $(Y^3)^{-j/3}$ 乘 $Y^j$、再作三次旋转。导数在 $0$ 至少 $j-1$ 阶，核次数与最高系数即得 (1398.5)。因此 $D Y=-2v/\alpha^2$ 和 $\alpha^{m+3k}=\alpha^p$ 给真正一阶源
$$
 D(\alpha^m f_1)=(-1)^{k+1}a_1\alpha^{3k},\qquad
 D(\alpha^m f_2)=(-1)^{k+1}a_2\alpha^{3k-1}\beta .                \tag{1398.6}
$$
两个原函数由上式与整个 (1398.2) 的端点共同固定。

## 3. 两个非平凡角色的末一非零导数都读回原 Fourier–Padé 重数

令 $d$ 为 R1305.1 的原共同重数，$h=p-2-3d$，且
$$
 c_*=-\left(2v/\delta\right)^{1+3d} H_{p,d}\ne0 .
$$
R1305.3–4、或 R1392 §2 在同一原 $F_Q$ 上给 $D^h F_Q=c_*$。原 $F_Q(P+Q)$ 只在 $O$ 有极，阶 $3k$。因此 $g=D^{h-1}F_Q(P+Q)$ 也只在 $O$ 有极，阶至多 $3k+h-1<2p$，且 $Dg=c_*$。$g-(c_*/\delta)\Psi$ 的导数零，故是 $p$ 次幂，在 $O$ 极阶 $<2p$，其 $p$ 次根至多一个简单极，只能常数。对 $\sigma(U,V)=(\zeta U,V),\zeta^3=1$，原 $F_Q(P+Q)=C_v(V-v)^k$ 不变，而 $\sigma^*D^iF_Q(P+Q)=\zeta^{-i}D^iF_Q(P+Q)$，因 $\sigma^*\omega=\zeta\omega$。$h-1\equiv2\bmod3,\ \sigma^*\Psi=\zeta\Psi$，故该常数也为零。

在任意 $R\in G_0$，$T_{\chi}\Psi$ 仅有一个 $p$ 阶负项，系数 $\chi(-R)$，与 $-\alpha^p$ 的极项相同。R1395.4 的相位对 $\beta=U(\pi P)/\alpha$ 同给 $T_{\chi^{-1}}\Psi=-\beta^p$：两者在 $O$ 极首系数一，其余由角色传递，且 $\beta$ 只有所列简单极（$\beta^3=V(\pi P)+v$）。差无极且角色非平凡。综上
$$
 \boxed{\quad D^{h-1} f_1=-(c_*/\delta)\beta^p,\qquad
 D^{h-1} f_2=-(c_*/\delta)\alpha^p,\qquad D^h f_1=D^h f_2=0.\quad} \tag{1398.7}
$$
平凡迹在同一阶满足 $D^h(T_1 F_Q)(P+Q)=|G_0|c_*=c_*$。这严格给出两个具体 Fermat 多项式的最高导阶 $p-3-3d$ 以及其整函数值。它们在两个标记点的 $1,2$ 阶简单分布与这个最高导阶在不同位置取值；现有等式尚未给 $d\le1$。全文为纸面证明。

原来源为 [R1305](R1305-original-all-order-Fourier-Pade-Dixon-defect-and-first-coefficient.md)、[R1392](R1392-original-translation-tensor-and-bidegree-apolar-corank.md) 与 R1395 §§1、4–5。
