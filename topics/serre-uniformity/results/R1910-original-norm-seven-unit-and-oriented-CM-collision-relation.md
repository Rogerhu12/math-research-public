# R1910 — 原七核单位、同范数 CM 整数与双碰撞的第三短窗

日期：2026-12-05。Astra-serre-c19f8e22-20261205；brauer_audit 推导，root 独立复核原 Hilbert 符号、七核定向、完整双碰撞恒等式及 Lucas 因子。

**状态：原同指标输入的两条新必要整数同余及第三个短窗已证。** 尚未证明这些同余与所有原零式不相容。

四行分别取自己的同一原素数。表中的正整数满足
$a=c^2-1$、$a^2-a+1=3d l_d^2$。

| $d$ | $c$ | $a$ | $l_d$ |
|---:|---:|---:|---:|
|19|3|8|1|
|43|9|80|7|
|67|21|440|31|
|163|231|53360|2413|

假设同指标 $B_p(G_d)=Z^p>1$、$p>37$、$p\equiv11\pmod{12}$ 及 R1882、R1896 的原惰性、定向和平方分支条件。下文明确排除有限集合
$
p\mid42a(a-2)(a^3+1)(7a^6-4a^3+16).
$
它包括所有所用固定 CM 整数的范数、判别式及支撑相撞素数。四行各有自己的这个固定集合；论证只声称在其外的原素数上成立。设 $K=\mathbf Q(\omega)$，$\omega^2+\omega+1=0$，$s=1+2\omega=\sqrt{-3}$，$\alpha=2+s=3+2\omega$。写 $E_0:y^2=x^3+1$，其不变微分为 $dx/(2y)$、对偶算子为 $D$、原加法参数为 $r$。取 $F=K(E_0[p])$ 中同一个非零 $p$ 分点 $T$。原未分歧当地域 $K_0=\mathbf Q_{p^2}$，$k=\mathbf F_{p^2}$；$\sigma$ 为未分歧共轭。对真未分歧单位 $v$ 定
$$
 \delta(v)=\overline{(v/[\bar v]-1)/p},\qquad
 \operatorname{Im}z=z-z^p,\qquad \operatorname{Tr}z=z+z^p.
$$
不在 $\operatorname{Im}$ 中除二。对范数一底数 $v$，$Q_p^-(v)=(v^{p+1}-1)/p\equiv\delta(v)$；对有理底数 $b$，$q_p(b)=(b^{p-1}-1)/p\equiv-\delta(b)$。原导数全程为
$$
 K_p(x)=(D^{p-1}x/(p-1)!-k_0)/p\bmod p,\qquad
 B=\binom{(p-1)/2}{(p-2)/3}\bmod p.
$$
沿 R1360 置 $C=T_0\bmod p=-B$，其中 $T_0$ 为 $D^{p-1}x$ 在 $O$ 的 Laurent 常数。对出现的非零横坐标 $z$ 记
$$
 U_z(S)=1-z/x(S),\qquad D_z=[r^{p+1}]\log U_z(r).
$$
先在特征零用 $\sigma$ 函数差的对数二阶导（这里仅此处的 $\sigma$ 函数指 Weierstrass 函数）。$x-z$ 的零为纵坐标取反的两点，$x$ 的零为 $x=0$ 的两点；导 $p-1$ 次、$p+1$ 偶，得 $D_z=-2((D^{p-1}x)(S_z)-(D^{p-1}x)(S_0))/(p+1)!$。原 R1870 的整除遂给
$$
 D_z=-2(K_p(z)-K_p(0))\quad\text{于剩余域}.
 \tag{1}
$$
常数 $k_0$ 同时消去，任一真实绝对值仍保其指定归一。

## 1. 真七核与全局单位

$N\alpha=7$。其非零核的六点为一 $\mu_6$ 轨。那些点的三个横坐标 $\rho$ 恰满足
$$
 \rho^3=t,\qquad t=(2+6s)/7=4\omega/\alpha,\qquad
 7t^2-4t+16=0. \tag{2}
$$
为固定选择的是哪个七素理想，先在任意 $S$ 置 $v=x(S)^3$。二倍公式、$s=\omega(1-\omega)$ 的加法及 $[s]^*(dx/(2y))=s\,dx/(2y)$ 给
$$
 x(2S)=x(v-8)/(4(v+1)),\qquad
 x(sS)=-(v+4)/(3x^2),\qquad y(sS)=-(v-8)y/(3sv).
$$
若 $[2+s]S=0$ 且 $S\ne O$，两个横坐标相同，故 $7v^2-4v+16=0$。在全域先对
$x(2S)-x(sS)=(7v^2-4v+16)/(12x^2(v+1))$ 施 $D$，再用 $2S=-sS$，得到 $y(14v-4)/(2(v+1))=-(4+2s)y(sS)$。以二次式消 $v^2$ 即 $12s=4(2+s)(v+1)$，给 (2)。另有 $2-\omega=-\omega\alpha$，所以 $[2]R=[\omega]R$ 于此核。

令
$$
 g(S)=1-t/x(S)^3,\qquad V=\alpha^2 g(T)^2/27.
 \tag{3}
$$
$V$ 在原 $F$ 为全局单位。逐位核验如下，均按 $v_\ell(\ell)=1$，可在良约化扩域计算后限制回去。

- 在 $\ell\nmid 2\cdot3\cdot7p$，$T$ 保 $p$ 阶，既不在 $x=0$ 的三挠，也不与七核在横坐标相遇，所以 $g(T)$ 为单位。
- 在 $p$ 唯一位，超奇特纤使 $T$ 位于形式群，$x(T)$ 负价，故 $g(T)$ 为主单位。
- 在七处 $T$ 保 $p$ 阶且 $x(T)$ 单位。于 $(\alpha)$，$v_7(t)=-1$，故 $v_7(g(T))=-1$，平方由 $\alpha^2$ 补偿。于 $(\bar\alpha)$，$t$ 是单位，每个非零七核点因横坐标单位而约化非 $O$、保阶七，不能与 $T$ 相遇。
- 在二处以 R1351 的 $u^3=2$, $x=u^2 x'$, $y=2y'+1$ 取好模型。$x'(T)=0$ 的剩余点为三挠，故 $v_2(x(T))=2/3$。每个七核点 $R$ 与 $T$ 在好模型上保阶七及 $p$，其 $x'$ 剩余值不同，所以三差 $x(T)-x(R)$ 各价 $2/3$。除以 $x(T)^3$ 后 $g(T)$ 价零。
- 在三处以 R1351 的 $u^4=3$, $x+1=u^2 x'$, $y=u^3y'$ 取好模型。$x(T)$ 单位，三差各价 $1/2$，仍因好模型上的两阶不同。因此 $v_3(g(T))=3/2$，恰由 (3) 的 $27$ 补足平方。

## 2. 七核符号及显式值

R1351 §1、R1360 (TW.2) 已为此同一 $F,T$ 支付 $u_a=U_a(T)^6/27$ 的每处理想赋值被 $p$ 整除。记 $[\ ,\ ]$ 为原 $p$ 位 Hilbert 指数，用同一 Artin 方向。其余有限位去掉 $p$ 次幂后两单位的符号为一，故 $[u_a,V]=0$。R1360 (TW.5–6) 给
$$
 [U_z(T),b]\quad\longleftrightarrow\quad
             \operatorname{Im}(D_z\delta(b))                 \tag{4}
$$
至同一可逆的 $\mathbf F_p$ 线性尺度，$b$ 为固定未分歧单位。这里仍是对乘积取反迹：原式为对 $D_z\delta(b)/\Gamma^p$ 取迹，而 $\Gamma^p$ 反实。对局部三根需临时添 $\rho^3=t$ 时，仅为未分歧度一或三；逐因子用临界公式后做相对迹，或直接用双线性和 corestriction，除回该素于 $p$ 的度。三根的 $D_\rho$ 都等于同一 $D_\alpha$（$6\mid p+1$）。底域两单位的符号平凡，因去掉 Teich 后深度均至少 $p^2-1$。

对三个 $\rho$ 分别以 Steinberg 式 (TW.5) 计算 $[U_a,U_\rho]$ 再加总。因此 $[U_a,g]$ 按 (4) 读作
$$
 \operatorname{Im}\{D_a\delta(1-t/a^3)-D_\alpha\delta(1-a^3/t)\}.
$$
全式是 $12[U_a,g]+6[U_a,\alpha^2/27]+2[g,27]=0$。因 $D_g=3D_\alpha$，令
$$
 h=\alpha a^3-4\omega,\qquad L=2\delta(2)+3\delta(3)/2,
 \qquad \eta_K=h/(4s^3).
$$
利用 $D_a\in\mathbf F_p$、$\alpha(1-t/a^3)=h/a^3$、$1-a^3/t=-h/(4\omega)$，得到两种等价写法
$$
 \operatorname{Im}\{(D_a-D_\alpha)\delta(h)+D_\alpha L\}=0,
 \qquad \operatorname{Im}\{(D_a-D_\alpha)\delta(\eta_K)\}=0.
 \tag{5}
$$
后一式使用 $\delta(4s^3)=L$。

把 $D_\alpha$ 付成普通除 $p$ 数字。记 $X_\alpha=(D^{p-1}x)(R)$ 为任一非零七核点的值，$X_3$ 为 $x=0$ 的值。对乘 $\alpha$、$s$ 的等基分布先在特征零导 $p-1$ 次再取 $O$ 的常数项，给
$$
 6X_\alpha=(\alpha^{p+1}-1)T_0,\qquad
 2X_3=(s^{p+1}-1)T_0 .
$$
第二式与 $T_0\equiv C$ 的整性亦见 (TW.8)。用 $D_\alpha=-2(X_\alpha-X_3)/(p+1)!$，以及 $(p+1)!/p\equiv-1$、$s^{p+1}\equiv3(1+p q_p(3)/2)\pmod{p^2}$，得
$$
 D_\alpha=\frac C3\left(\frac{\alpha^{p+1}-7}{p}
                          -\frac92 q_p(3)\right).              \tag{6}
$$
因 $\alpha^{p+1}/7=\alpha^p/\bar\alpha$，其主数字为 $-\sigma\delta(\alpha)$。故 $\operatorname{Tr}D_\alpha/2=C(7q_p(7)-9q_p(3))/6$，$\operatorname{Im}D_\alpha=(7C/3)\operatorname{Im}\delta(\alpha)$。(TW.7) 的原两个 $D_a-D_b$ 与 $Q_p^-(\theta_b)$ 的乘积零照旧，任一固定底数的数字非零时才可把 $D_a$ 换成相应 $D_b$。

## 3. 原四点的二倍比较

记 $F_a(x)=x^4-4ax^3-8x-4a$。用 R1896 的真实两对 $j=R,I$，以 $h_*=(z_R-z_I)/4$ 记有向平方根，$z_R+z_I=4c^2$，$h_*^2=a^2-a+1$。它们的特征零未分歧提升也按同一根取。置
$$
 F_j(x)=(x+1)^2-z_j(x+1)+3,\quad
 G_j=\prod_{F_j(\xi)=0}(1-t/\xi^3),\quad H_j=\operatorname{Im}\delta(G_j).
$$
在 $D_Q=0$ 分支，$D_\xi$ 在两对内分别同值 $D_R,D_I\in\mathbf F_p$；两类来源分别为真分裂对和 Frobenius 互换对。以同一全局单位 $V$ 与 $\sigma_2u_a=U_a(2T)^6/27$ 配对，再减去 §2 原式。由二倍式，
$$
 U_a(2S)=\prod_{F_a(\xi)=0}U_\xi(S)\Big/\prod_{\tau^3=8}U_\tau(S).
$$
逐个用同一 Steinberg 恒等式。在三个 $\rho^3=t$ 端，$D_\rho=D_\alpha$，且 $\prod_\rho U_a(2R_\rho)=\prod_\rho U_a(R_\rho)$，因为 $[2]=[\omega]$ 在七核上置换其横坐标。因此 $D_\alpha$ 端全消，来自 $u_a$ 中 $27$ 的两项也相同。$D_{U_a\circ[2]}=2^{p+1}D_a=4D_a$，故 $V$ 的复杂底域因子余下 $3D_aE$，$E=\operatorname{Im}\delta(\alpha)$。设 $H_2=\operatorname{Im}\delta(1-t/8)$、$H_a=\operatorname{Im}\delta(1-t/a^3)$。所得准确是
$$
 D_RH_R+D_IH_I-3D_2H_2-D_aH_a+3D_aE=0.                        \tag{7}
$$
$H_2=-E$，因 $\alpha-\omega/2=(3/2)(2+\omega)$ 的反共轭比为根单位。在七核上 $F_a(\rho)=(t-8)(\rho-\omega^2a)$，所以
$$
 G_RG_I=\prod_{\rho^3=t}F_a(\rho)/(-4a)^3
       =-8(1-t/a^3)(1-t/8)^3 .
$$
这给 $H_R+H_I=H_a+3H_2$，故 (7) 化为
$(D_R-D_a)H_R+(D_I-D_a)H_I+3D_2E=0$。
R1896(1) 的真实四点和为 $4K_p(a)+4Bq_p(2)$，以 (1) 即
$D_R+D_I=2D_a-4Bq_p(2)$；原 (TW.9) 给 $D_2=8Cq_p(2)/3=-8Bq_p(2)/3$。因此
$$
 0=\tfrac12(D_R-D_I)(H_R-H_I)-2Bq_p(2)(H_R+H_I+4E).
$$
末括号是 $H_a+E=\operatorname{Im}\delta(h)$，得到
$$
 (D_R-D_I)(H_R-H_I)=4Bq_p(2)\operatorname{Im}\delta(h).
 \tag{8}
$$

在非碰撞分支也可保留修正。按 R1896 的 $\epsilon$ 选 $\xi_{j,+},\xi_{j,-}$，使 $K_p(\xi_{j,+})-K_p(\xi_{j,-})=\lambda_j L_j$。写 $\mathcal D_j=(D_{\xi_{j,+}}+D_{\xi_{j,-}})/2\in\mathbf F_p$，$V_j=(1-t/\xi_{j,+}^3)/(1-t/\xi_{j,-}^3)$。每对的原源项为 $\mathcal D_j H_j-\operatorname{Im}(\lambda_j L_j\delta(V_j))$，且均值仍满足 $\mathcal D_R+\mathcal D_I=2D_a-4Bq_p(2)$。故全支式为
$$
 (\mathcal D_R-\mathcal D_I)(H_R-H_I)=4Bq_p(2)\operatorname{Im}\delta(h)
                  +2\sum_{j=R,I}\operatorname{Im}(\lambda_j L_j\delta(V_j)).
 \tag{9}
$$
翻一对的两个根时 $\lambda_j$ 和 $\delta(V_j)$ 同反号。原 R1896(8–9) 的三个条件仍完整保留。

## 4. 实际第二个 CM 域、同范数生成元及其支撑

在双二次域 $K(h_*)$ 记 $\iota$ 为固定实 $h_*$ 共轭 $\omega$ 的元，$\tau$ 为固定 $K$、交换两根的元。$C_7=(G_R/G_I)/\iota(G_R/G_I)$ 被 $\iota$、$\tau$ 各自取逆。因此 $C_7\in\mathbf Q(\sqrt{-d})$ 且范数一。原 $p$ 在实子域分裂，在两个虚二次子域惰，所选位的未分歧 Frobenius 在双二次域上是 $\iota$，故 $H_R-H_I=Q_p^-(C_7)$。

设 $m_j=4-z_j$，$Y_j=m_j^3G_j$。两根的和为 $2-m_j$，积为 $m_j$，所以
$$
 Y_j=m_j^3+(m_j^3-9m_j^2+18m_j-8)t+t^2.
$$
由 $m_Rm_I=-4a$ 和 §3 的积式，
$Y_RY_I=(a^3-t)(8-t)^3$。令
$$
 \eta_d=49Y_R\iota(Y_I)/432^2,\qquad M=(7a^6-4a^3+16)/432.
$$
$\iota\tau$ 固定 $\eta_d$，$C_7=\eta_d/\bar\eta_d$。用 $N_K(8-t)=432/7$、$a^3-t=h/\alpha$ 得
$$
 N_{K/\mathbf Q}(\eta_K)=N_{\mathbf Q(\sqrt{-d})/\mathbf Q}(\eta_d)=M .
$$
两个定向元素的闭式为
$$
 \eta_K=-\frac{a^3-2}{12}+\frac{(a^3+1)s}{18},\qquad
 \eta_d=-\frac{a(a^2+2a-2)}{12}
                  +\frac{s h_*(a-2)(a+1)}{18}.                  \tag{10}
$$
为核定第二式的号，利用 $7t^2=4t-16$ 写
$Y_j=f(m_j)+(f(m_j)-9g(m_j))t$，其中
$f(m)=m^3-16/7$，$g(m)=m^2-2m+4/7$。代 $m+n=u=4(1-a),mn=v=-4a$ 给
$$
 \frac{f(m)g(n)-g(m)f(n)}{m-n}
 =v^2-2uv+4(u^2-v)/7+16u/7-32/7=-48(a-2)(a+1)/7.
$$
于是 $\eta_d-\bar\eta_d=-s(m_R-m_I)(a-2)(a+1)/36=s h_*(a-2)(a+1)/9$。范数给迹的平方 $a^2(a^2+2a-2)^2/36$，这用
$7a^6-4a^3+16-4(a^2-a+1)(a-2)^2(a+1)^2=3a^2(a^2+2a-2)^2$。迹在实参数 $a>2$ 无零；当 $a\to+\infty$ 一根 $m\sim-4a$、另一根趋 $1$，对应 $Y\sim m^3(1+t)$、$Y\to(1+t)^2$，故实部为负（$\operatorname{Re}(1+t)>0$）。给 (10) 的负迹。交换标号时 $\eta_d$ 取共轭；所有含 $D_R-D_I$ 的等式同时变号。

两数是各自整数环中的代数整数。可直接用 (10) 的整迹、整范数：四行均 $8\mid a$、$a\equiv-1\pmod9$，故两条迹皆整数。$N=N_K(h)=7a^6-4a^3+16$ 有 $v_2(N)=4,v_3(N)=3$（$a^3=-1+27v$ 给 $N=27(1-18v+189v^2)$），故 $M$ 是正整数。还有 $7\nmid M$，因为 $a^3\bmod7\in\{0,1,-1\}$。首行具体是 $\eta_K=(-85+57\sqrt{-3})/2$、$\eta_d=-52\pm9\sqrt{-19}$，两范数皆为 $4243$；号按 $h_*$ 决定。

每行 $M>1$，其每个有理素因子 $l$ 同时在两个 CM 域分裂，且每个 $\eta$ 在相应的两素位恰选一边。确 $l\nmid a(a^2-a+1)(a^2+2a+4)$，因在这三种整除下 $a^3=0,-1,8$ 分别使 $N=16,27,432\bmod l$。由 $h=3a^3+(2a^3-4)\omega$，$l$ 不同时除 $h,\bar h$，故在 $K$ 分裂。于所选 $\lambda\mid h$ 有 $a^3=t$, $t\ne8$；三根 $\rho^3=t$ 中只有 $\rho=\omega^2a\in\mathbf F_l$ 使 $F_a(\rho)=0$。两个二次因子互素，因为其差是 $(z_I-z_R)(x+1)$、$h_*$ 单位且 $F_j(-1)=3$。若 $l$ 在 $\mathbf Q(h_*)$ 惰，Frobenius 交换这两因子却固定此唯一 $\rho$，矛盾；也就分裂在 $\mathbf Q(\sqrt{-d})$。因各根及 $4-z_j$ 在此均为单位，§3 积式给在指定双二次素位 $v(G_R/G_I)=\pm v_\lambda(h)$，其 $\iota$ 素位两者同为单位；故 $C_7$ 在其 CM 域两素位上的估值恰为 $\pm v_\lambda(h)$。特别 $C_7$ 非根单位；$h/\bar h,Nh$ 在 $K$ 的新支撑上分别给 $(e,-e),(e,e)$，与原 R1360 固定基以及 $2,7,\alpha$ 的支撑分离。这不蕴含某个指定 $p$ 的费马商非零。

## 5. 普通整数 Lucas 行及第三个原短窗

对整数 $T',N'$ 定 $U_0=0,U_1=1,U_j=T'U_{j-1}-N'U_{j-2}$。在本节每个对应 CM 整数 $\eta$，$T'=\operatorname{Tr}\eta$、$N'=N\eta$。由于 $p$ 惰且除去了固定判别式与 $N'$ 的坏因子，$p\mid U_{p+1}$；记 $u(T',N')=U_{p+1}/p\bmod p$。真实反范数数字满足
$$
 Q_p^-(\eta/\bar\eta)=\frac{\eta-\bar\eta}{N'}u(T',N'),          \tag{11}
$$
因为 $\bar\eta^{p+1}\equiv N'\bmod p$。令
$$
 u_K=u(-(a^3-2)/6,M),\quad
 u_d=u(-a(a^2+2a-2)/6,M),\quad u_\alpha=u(4,7).
$$
取 $X=Q_p^-(\eta_K/\bar\eta_K)$、$Y=Q_p^-(\eta_d/\bar\eta_d)$、$Z=\delta(M)=-q_p(M)$、$e=\operatorname{Tr}D_\alpha/2$、$E_7=\operatorname{Im}D_\alpha$。由 (5),(8)，
$$
 (D_a-e)X=E_7 Z/2,\qquad
 (D_R-D_I)Y=4Bq_p(2)X\quad(D_Q=0).                               \tag{12}
$$
第一式在全支成立。因 $\eta_K-\bar\eta_K=s(a^3+1)/9$, $E_7=2s C u_\alpha/3$，其普通整数版本为
$$
 (a^3+1)\left(D_a-\frac C6(7q_p(7)-9q_p(3))\right)u_K
             =-3MC\,u_\alpha q_p(M).                             \tag{13}
$$
$D_a=-2(\Pi_p(a^3)-\Pi_p(0))$，使用 R1907 的实际截断多项式。

写 $K_p\bmod F_a=k'_0+k_1x+k_2x^2+k_3x^3$。R1902 两个碰撞余数正是 $k_1+k_2+3k_3,k_2+(4a+1)k_3$。当它们均零时，
$k_2=-(4a+1)k_3,k_1=(4a-2)k_3$。由 $F_a(-1)=9$ 作多项式除法得
$$
 z=x+1+3/(x+1)\equiv(4a+12)/3-
             [x^3-(4a+1)x^2+(4a-2)x]/3\pmod{F_a}.
$$
故 $K_R-K_I=-12h_*k_3$，$D_R-D_I=24h_*k_3$。又 (10) 给
$(\eta_d-\bar\eta_d)/(\eta_K-\bar\eta_K)=(a-2)/h_*$。代 (11),(12)，真实方向消去，即
$$
                    6(a-2)k_3u_d=Bq_p(2)u_K.                    \tag{14}
$$
在 R1907 的记号 $k=(p+1)/6$, $P(U)=\sum_{j\ge0}\binom{-1/2}j U^j/(6j+1)$,
$\Phi_a^*(U)=(1-8U)^3-64a^3U(1+U)^3$ 下，(14) 中的 $k_3$ 是
$$
 k_3=[U^{k-1}]\frac{(1-8U)^2}{\Phi_a^*(U)P(U)}.                \tag{15}
$$
确 $k_3=\sum_{F_a(\xi)=0}K_p(\xi)/F_a'(\xi)$；在 R1907 三次反留数计算中取 $Q=1$，故 $N=(1-8U)^2$，常数由插值求和消去。原双碰撞除此前两个同分母短窗均零外，还须满足这第三个窗的指定 Lucas 目标。全程未除 $u_d$。

若 $q_p(2)E_7\ne0$ 且双碰撞中 $Y=0$，(12) 迫 $X=Z=0$，于是同范数两个 CM 整数均有 $\delta(\eta_K)=\delta(\eta_d)=0$。若 $q_p(2)u_\alpha q_p(M)\ne0$，则在同一分支 $u_K,u_d,k_3$ 全非零。尚未证明所有充分大的原 $p$ 都不能满足 (13),(14) 与其余原行。

## 范围及原始依据

若只以整个 primitive $\mathfrak n$ 核为一个 $\mu_6$ 轨来保证 $D_z$ 共同，$\mathbf Z[\omega]$ 为 PID，原始点为 $(\mathcal O/\mathfrak n)^\times$ 的 torsor，所以 $\varphi_K(\mathfrak n)\mid6$。从分、惰、岐素幂的 Euler 函数，除单位外仅有 $(s),(2),(s^2),(2s),(\alpha),(\bar\alpha)$；单位像阶分别为 $2,3,6,6,6,6$，均确实传递。相应 $x^3$ 值为 $0,-1,-4,8,t,\bar t$，其中三挠用 $\psi_3=3x(x^3+4)$。这只穷尽指定的单轨机制。R1001 的七同源为另一 Weierstrass 规范的 Poincaré/sigma 张量，无 (3),(5),(8) 的原分母全局单位和 Lucas 关系。

本稿的原输入为 [R1351](R1351-original-equal-inert-index-two-global-unit-characters.md) §1 (FC.3)，[R1360](R1360-original-equal-index-three-fixed-Wieferich-alternatives.md) §§1–3 (TW.2,5–9)，[R1870](R1870-original-central-Kronecker-window-and-remote-Hasse-traces.md) §3，R1882 与 [R1896](R1896-original-four-CM-oriented-collision-and-fixed-series-criterion.md) 的同一四点和定向，[R1902](R1902-original-four-CM-collision-Hecke-carrier-and-weighted-Cartier-boundary.md) 的两余数，及 [R1907](R1907-original-four-CM-short-window-and-complete-beta-tail.md) 的固定截断与原反留数。全篇为纸面推导，没有执行数学计算程序。


这里仍只处理每个 $d$ 自己的同指标 $r=p$、原三个必要零及原平方/惰性分支；未将不同列的素数合并，未处理独立 $(r,p)$，也未证明四列覆盖全部非 CM 曲线。新增固定底数的乘法独立性本身不保证任一所需 Fermat 或 Lucas 商非零，所有零分支均在 (12)–(14) 保留。
