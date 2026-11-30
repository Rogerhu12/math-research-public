# R1495　原三挠的 de Rham 系数、全 SS 求积及 Miller 负二权的完整高端

日期：2026-11-30；Astra-serre-24b8836b-20261126。**已证明下述原下降、全 SS 平均及两指定 Gaussian 高端读数。** 原四行的统一不相容仍开放。

取 $p=6k-1\equiv-1\bmod12,\ p>37,\ a=2k,\ n=a-1,\ N=k-1,\ m=3k-1$。保持 R1486 的原曲线
$
 E_0:V^2=U^3+v^2,\quad Q=(0,v),\quad v^p=-v,\quad
 B=(V+v)/(2v),\ X=1-B,\ U^3=\gamma^3 BX,\quad\kappa=\gamma/(2v),\quad
 D=d/(dU/(2V)).
$
$\gamma\in\mathbf F_p^\times,\ \kappa^p=-\kappa$。设 $P(B)=Q_J(B)$ 是原首一 Jacobi，$P(1-B)=-P(B),\ P_0=P(0)=\binom mN,\ A_1=-P_0$。$\mathfrak h=sbP(B)$ 为原物理 Hasse。以下积分指明有限次数的两个端点，Cartier、真 Frobenius 谱参数和这个 de Rham 系数保持各自的标记。

## 1. 同一第四端原函数下降至原 CM 曲线

在原 $e=0$ 时用 R1492 的有界 $S$，令 $N_S(B)=BX^2S(B)^2$。写 $H_2(r)=r^{14}M(r^6),\ r^6=X,\ b^3=B$。第二个原函数直接下降两次：
$
 G_2=b^{-p}H_2=\frac{UX^2M(X)}{\gamma B^a}
 =\gamma^p U^{-p} X^{a+2} M(X),\qquad
 D G_2=N_S/(2\kappa).
 \tag{1}
$
因 $b^{p+1}=B^a,\ U=\gamma b r^2$，这些等式成立于函数域；又 $dG_2=r^{13}bS^2dr,\ \omega=2\kappa r\,dr/b^2$，给最后的系数。在 $Q$ 处 $X\sim U^3/\gamma^3$，$M(0)=S(1)^2/14\ne0$，所以 $G_2$ 恰有七阶零。在 $O$ 处 $U,V$ 极阶 $2,3$，$\deg M=4k-4$ 最高项非零，故 $G_2$ 恰有 $p-3$ 阶极。在 $-Q$ 处的 $U^{-p}$ 系数为 $\gamma^p H_2(1)$，没有其它负项：写 $G_2=b^{-p}H_2$ 于上盖，$H_2(r)-H_2(\rho)$ 至少在 $r=\rho$ 有 $a+1$ 阶零；或直接由 (1) 的导数正则，极阶至多 $p$。这是唯一有限的可能极。

R1061/R1359/R1380 的原 $\Psi$ 有 $D\Psi=\delta$，$\Psi(Q)=0$，平移满足 $\Psi(P'+Q)=\Psi(P')+[(V(P')-v)/U(P')]^p$。其在 $-Q$ 的 $U^{-p}$ 系数是 $(-2v)^p=2v$，唯一极在此处。于是
$
 Z=G_2-\kappa H_2(1)\Psi(\,\cdot+Q)\in L((p-3)O),\qquad
 DZ=\frac{N_S}{2\kappa}-\kappa\delta H_2(1).
 \tag{2}
$
$\gamma^p/(2v)=\kappa$ 固定此号与尺度。$Z$ 对 $U\mapsto\zeta_3 U$ 的角色为一次，故为 $U R(V)$，$\deg R\le n-1$。这是从仿射坐标环基 $1,U,U^2$ 对 $k[V]$ 和 $O$ 极界直接所得。特别 $\Psi$ 的旧全息方向在这里带的系数恰是 R1492.7 的 $-\kappa K_4/(6c_{\rm phys})$。

## 2. 到最后安全次数的完整 SS 主部平均

每个 $\deg f(V)\le n$ 有唯一 $R\in k[V]_{\le n-1}$ 和 $h_f\in k$ 使 $f=D(U R)+h_f$。确实
$
 D(UV^{i-1})=(3i-1)V^i-3(i-1)v^2V^{i-2}\quad(1\le i\le n)
$
的最高系数全在 $2,\ldots,p-3$。于 $i=1$ 后项为零。这给
$
 h_{V^{2i+1}}=0,\qquad h_{V^{2i}}=v^{2i}(1/2)_i/(5/6)_i,\qquad
 h_f=\frac1{\beta_0}\int_0^1 B^{a-1}X^{a-1} f(v(2B-1))\,dB,\quad
 \beta_0=\frac{(n!)^2}{(2a-1)!}.
 \tag{3}
$
末式可在 $t=V/v=2B-1$ 上分部：对称使奇矩零，偶矩之比 $(2i-1)/(2i+2a-1)=3(2i-1)/(6i-1)$。原函数最高次数不超过 $p-1$。在下一偶次 $2i=a$ 时该分母 $6i-1=p$ 恰为零，不能沿用这一普通积分。

刻度可独立于原 $e,K_4$ 校准。只在 (1) 的一般积分构造中代测试多项式 $S=1$，$H_2^{[1]}=\int_0^r t^{13}(1-t^6)^a dt$，而不要求这个测试满足原短谱。与 (1–2) 相同的有限极及无穷上界给 $h_{BX^2}=2\kappa^2\delta H_2^{[1]}(1)$。另一方面
$
 6H_2^{[1]}(1)=\int_0^1B^a X^{a+1}dB=\beta_0/20,
 \qquad h_{BX^2}=1/20 .
$
第一个等式的 $r^{2p}$ 边界正如 R1492.7：$6r^{2p}H_2^{[1]}$ 是 $r^6$ 的次数 $<p$ 且零常项的原函数。Beta 比为 $a/[4(2a+1)]=1/20$。故
$
 \delta=3/(\kappa^2\beta_0),\qquad
 \boxed{\ h_f=\delta\sum_{\mathfrak h(P')=0}
             \frac{f(V(P'))}{(D\mathfrak h(P'))^2}\ }\quad(\deg f\le n).
 \tag{4}
$
为证整行，右端对 $f=1$ 为一，是 R1275/R1486 原全 SS 总和。两端 $B=0,1$ 的权相等；内部每个 $P$ 根 $\beta$ 有三 lift，总权 $\kappa^2/[3(\beta(1-\beta)P'(\beta))^2]$，亦关于反射对称。因此两边在 $f=B$ 为 $1/2$。其余只须 $f=BX F(B),\deg F\le n-2=2N-1$。R1492 的对称 Gauss 求积把内部和化为 $\kappa^2\mu_s(F)/3$，其中 $\mu_s(F)=\int_0^1(BX)^aF\,dB$，两端此时本身为零。以上述 $\delta$ 即得 (3)。特别 $h_{N_S}=2\kappa^2\delta H_2(1)$，同一实际 Petri 分子判定原 $K_4$，而非任一非零测试的平均。

## 3. 四行中两个实际右端及标记 $-Q$ 的完整 Cauchy 槽

沿 R1478–89 写 $z=-X/B,\ w(0)=0,\ w'(X)=-X^a P(1-X)^2/3$，$\deg w=2a-1$。定义 $F(B)=w(X)/X^{a+1}$，这是次数 $\le2N$ 的多项式。令 $G_j=\mathcal G(z^{ja}(1-z)^n D_{\rm old}(z)),\ j=0,1$，正是 R1489 四行的两个实际右端（系统中另乘 $\Lambda$）。在原 CM 曲线上
$
 z^a=(X/B)^a=F_Q^{-2},\qquad F_Q=((V+v)/(V-v))^k=(B/X)^k,
$
这里 $F_Q$ 沿用原标记碰撞的 Miller 函数而不是任意测试，$k$ 偶。由 R1478 的 $h_\alpha$ 及 $V(z)=w(X)/(A_1^2 B^p)$，逐内部节点有
$
 A_1^2G_j=\sum_{P(\beta)=0}
 \frac{(1-\beta)^{ja}F(\beta)}
 {\beta^{(j+1)a}\,\beta(1-\beta)P'(\beta)^2}.
 \tag{5}
$
确有 $G_j=Q(1)^2\sum h_\alpha z^{ja}V(\alpha)$，$h_\alpha=A_1^2/[(BX P')^2(z(1-z))^a],\ A_1Q(1)=1,\ z(1-z)=-X/B^2$。代入 (5) 用 $p=3a-1$。原 $w(0)$ 已支付 $X^{a+1}$ 的因子；在 $B=0$ 的负槽仍须读取。

写
$
 R_c(B)=\mu_{s,t}\!\left(\frac{P(B)-P(t)}{t-B}\right),\qquad \deg R_c\le N-1 .
$
由 Gauss 真实权 $R_c/P=\sum_\beta [\beta(1-\beta)P'(\beta)^2(\beta-B)]^{-1}$，反射给 $R_c(1-B)=R_c(B)$。因 $\deg(X^{ja}F)<(j+1)a$，逐项取负幂的系数即得
$
 A_1^2G_j=[B^{(j+1)a-1}]\,X^{ja}F R_c/P .
 \tag{6}
$
这保留 $j=1$ 的整个 $2a-1$ 槽。其取值只涉及 $-Q$ 的有限 Laurent 段；$G_j$ 是内部 Gaussian 和，并未把有极测试塞进 (4) 的多项式公式。

定义三个指定多项式与一个单位
$
 I(B)=\sum_{j=0}^{a-1}\frac{(a-j-1)!\,a!}{(2a-j)!}B^j,\quad
 C(B)=\sum_{j=0}^{a-1}\frac{(k)_j^2}{(1-a)_j j!}B^j,\quad
 e_0=\frac{(a-1)!(a+N)!}{(2a+N)!}.
$
$C$ 是原 Lamé 在 $Q\leftrightarrow -Q$ 后的最后安全 Gauss 多项式，见来源札记 (W6–W9)。对 $0\le j<a$，$[B^j]R_c/P$ 与 $I_j=\mu_s(t^{-j-1})$ 的差由上述差商恰为 $-[B^j](e_0 C/P)$。确实
$
 \mu_s(P(t)t^{-j-1})=
 \binom{N+j}{N}\frac{(a-j-1)!(a+N)!}{(2a+N-j)!}.
$
用 $P=[t^a(1-t)^a]^{-1}\partial^N[t^{a+N}(1-t)^{a+N}]/N!$ 分部 $N$ 次。其最高系数由 $2a+2N=p-1$ 为一，$t=0$ 的各边界含至少 $t^{a-j}$，$t=1$ 的边界亦零。与首值 $e_0$ 比得 $(N+1)_j(-2a-N)_j/[(1-a)_j j!]$，两上参数在底域都是 $k$。因此有整等式
$
 R_c=P I-e_0 C-B^a D_*,\qquad
 D_*=\operatorname{quo}_{B^a}(P I-e_0 C),\quad
 \deg D_*=N-1,\quad [B^{N-1}]D_*=1/(a+1).
 \tag{7}
$
余式确为 $R_c$，因其次数低于 $a$；最高值取自 $I_{a-1}$。特别 (6) 的 $j=0$ 可直接用 $I-e_0 C/P$，$j=1$ 则是用该项算 $2a-1$ 槽后再减去
$
 [B^{a-1}]\,X^a F D_*/P .
 \tag{8}
$
没有预设这整个补偿非零或为零。

## 4. 负二权高端来自同一 Lamé 的有界源

令 $L=BX\partial_B-a(X-B)$，$I_0=(a-1)!a!/(2a)!$。逐项给 $LI=B^a-a I_0$。又
$
 L(R_c/P)=P^{-2}-aI_0 .
 \tag{9}
$
事实上 $P^2L(R_c/P)$ 在各根等于一，并因 $BX P''+(1+a)(X-B)P'=N^2 P$ 而在各根导数为零；它的次数至多 $2N$。故减一后为 $P^2$ 的常数倍。$B=0$ 代入 (7) 得此常数 $-aI_0$，因 $a e_0 P_0=1$。后一式由 $(a+N)!^2=m!^2=1,\ (2a+N)! N!=1$（$m,N$ 奇，Wilson）直接得到。

设 $J=\int_0^B t^nP(t)dt,\ \Xi=J/B^a,\ c_n=[B^n]C$。则 $\deg\Xi=N$，$(\theta+a)\Xi=P$，无自由 $p$ 次项。对应 Wronskian
$
 \Theta_C=BX(PC'-P'C)-a(X-B)PC,\qquad
 \Theta_C'=-m^2c_n B^n P,\qquad
 e_0\Theta_C=-1-e_0m^2 c_n J .
$
前式直接微分，使用上述 $P$ 方程，以及
$BX C''+(1-a)(X-B)C'-k^2C=-m^2c_n B^n$：真实截断的首漏项由 $n+k=m$ 给出，$k^2-N^2+2a=0$。积分的最高次数小于 $p$，起值来自 $C(0)=1$。将 (7) 代入 (9) 得
$
 \boxed{\quad
 B\{X(PD_*'-P'D_*)+aP D_*\}=P^2-aP_0\Xi .
 \quad}                                                         \tag{10}
$
核常数时先得到右端 $P^2+e_0m^2c_n\Xi$，再在 $B=0$ 取 $\Xi(0)=P_0/a$，故 $e_0m^2c_n=-aP_0$。在 $B=1$ 特别有 $D_*(1)=-P_0/a+\Xi(1)$。这保留了原首漏槽和两个物理标记，且 (10) 给出了 (8) 的有界源。原四行的一般不相容和原 $e,K_4$ 非同时零均待证。

**来源。** R1275、R1380 的原 $\Psi$ 与三挠平移，R1478/1486 的原 SS 权和真实底域，R1489 的四行，R1492 的属四有界原函数。最后安全的 $C,J$ 及其原 Lamé 几何见 [来源札记 (W6–W9)](../notes/2026-11-29-original-ML-logarithmic-boundary-and-Gauss-carry.md)。上文用同一物理输入推导 (1–10) 及真负二权补项。全篇纸证。
