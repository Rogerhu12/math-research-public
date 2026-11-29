# R1347　原三挠 CM 迹把两条指定 Fourier jet 同时降至同一 N 阶 Clausen 卷积

2026-11-29。**已证明。** 取 $p=6N+5>37,\ m=(p-1)/2$，沿用 [R1137](R1137-original-Lame-conjugation-with-complete-boundaries.md) 的原椭圆 $E:V^2=U^3+v^2$，$v^2=-108,\ v^p=-v,\ Q=(0,v),\ \omega=dU/(2V),\ D=d/\omega$。$\Phi$ 是原刚化、底域线性的相对傅里叶变换。令
$$
 F_0(z)=\sum_{i=0}^{N}\frac{(-1)^i(1/2)_i}{i!(6i+1)}z^i\pmod {z^{N+1}},
 \qquad Y(z)=F_0(z)^2\pmod {z^{N+1}},\quad W(z)=(1+4z)^{m-1}.
$$
$F_0$ 是 R1137(T50) 在原点无穷远的椭圆对数所给级数，参数前的负号依照该文。保持原 $e,\delta,K_4$ 全部尺度，则
$$
\boxed{\begin{aligned}
 \frac{2\delta e}{v}
 &=D^2\Phi(U^{m-1})(Q)=-9\delta^2(v^2)^N[z^N]W Y,\\
 16ve+4\delta^2K_4
 &=D^4\Phi(U^m)(Q)=-9\delta^4(v^2)^N[z^N]W(1+4z)Y^2 .
\end{aligned}}                                                     \tag{1347.1}
$$
两行同阶、同 $W$、同一个确定输入 $Y$。在 $0\le i\le N$，
$$
 [z^i]Y=(-1)^i\frac{(1/3)_i(2/3)_i}{(4/3)_i(7/6)_i}
$$
由 R1137(T50–51) 的有限 Clausen 递推，逐项为单位。(1347.1) 给出 [R1315](R1315-original-three-isogeny-Frobenius-correction-full-fourth-row-and-modular-slope.md)(1315.9) 整个第四行的新 $N$ 次读法，包含一般 $e$ 时的 $16ve$；R1315 的原第四偶槽为 $2N$。没有断言两个显示卷积不同时零。

## 1. 原三挠迹及纯极坐标

在几何系数域取 $\beta^2=-3$。因 $p\equiv2\bmod3$，非平凡三次单位根不属 $\mathbf F_p$，故 $\beta^p=-\beta,\ \beta^{p+1}=3$。取原三挠商再以 $(\beta^2,\beta^3)$ 消去扭的实际自同态
$$
 U(LT)=\beta^{-2}(U+4v^2/U^2),\qquad
 V(LT)=\beta^{-3}V(1-8v^2/U^3).
$$
直接代入得 $V(LT)^2=U(LT)^3+v^2$ 以及 $L^*\omega=\beta\omega$。它送 $O$ 到 $O$ 因而是群同态；$U(LT)$ 在 $O,\pm Q$ 各有二阶极，故 $L$ 可分三次且核恰为这三点。令 $\mathcal T f(S)=\sum_{LT=S} f(T)$，在原函数域有
$$
 \mathcal T(1)=3,\qquad \mathcal T(U)=\beta^2 U,\qquad
 \mathcal T(D f)=\beta D(\mathcal T f).                           \tag{1347.2}
$$
中式来自三支 $U(T)$ 的方程 $X^3-\beta^2U(S)X^2+4v^2=0$，右式由拉回不变微分，不用选取逆同态。

令 $t$ 为 R1137 的安全 additive 参数，$G_s=0$ 除非 $6\mid s$，$U(t)=t^{-2}+\sum(s-1)G_st^{s-2}$。该文 §0 的纯极基 $q_s=(-1)^sD^{s-2}U/(s-1)!-(-1)^sG_s=t^{-s}+O(t)$，$2\le s\le p-1$，满足
$$
 \Phi(q_s)=a_s q_{p+1-s}-G_s,\qquad
 a_s=\delta^{s-1}/(s-1)!,\qquad
 a_sG_{p+1-s}=-G_s.                                                \tag{1347.3}
$$
第二式由 Wilson，末式由 $\Phi^2=[-1]^*$ 的常坐标。由 (1347.2) 逐项得到 $\mathcal T q_s=\beta^s q_s+(\beta^s-3)G_s$，因非零 $G_s$ 的 $s$ 偶。这也给出原两非平凡 $\mu_3$ 角色上的整算子恒等 $\mathcal T\Phi\mathcal T=3\Phi$，因 $s+(p+1-s)=p+1$，两边在这些槽没有常项。未把这个椭圆自同态迹认作其他模曲线上的 Hecke 对应。

对于偶 $s\le p-2$，在 $\mathcal T q_s(LT)=q_s(T)+q_s(T+Q)+q_s(T-Q)$ 的 $T=O$ 取常项。在真正平移后的两个点，因 $q_s$ 偶，常项之和为 $2q_s(Q)$。在左边 $t(LT)=\beta t+O(t^p)$，因为在低于 $p$ 的次数 additive 参数由 $\omega$ 的归一积分确定且 $L^*\omega=\beta\omega$。这里 $s\le p-2$，误差在逆 $s$ 次幂的常项之前不起作用。因此
$$
 2q_s(Q)=(\beta^s-3)G_s.                                         \tag{1347.4}
$$
以下只用 $s$ 为 $6$ 的正倍数且 $s\le p-5$ 的式子。

## 2. 傅里叶两列共用的偶阶分布式

分别取 $(j,f)=(2,U^{m-1}),(4,U^m)$，写 $f=\sum_s c_s q_s$。其纯极索引分别为 $s\equiv2,4\bmod6$，故 $j\le s\le p-1$，常坐标为零。令 $r=p+1-s$。若 $s>j$，则 $2\le r+j\le p-5$，$6\mid r+j$。R1137(T33) 的导数或纯极定义直接给
$$
 D^j q_r=(r)_j(q_{r+j}+G_{r+j}),\qquad
 2D^j q_r(Q)=(r)_j(\beta^{r+j}-1)G_{r+j}.
$$
此处 $(r)_j=r(r+1)\cdots(r+j-1)$。由 (1347.3)，$a_{s-j}G_{r+j}=-G_{s-j}$ 及 $(r)_j a_s/a_{s-j}=\delta^j$（$j$ 偶，$r\equiv1-s$），故该 $s$ 对 $2\delta^{-j}D^j\Phi(f)(Q)$ 的贡献准确是 $-c_s(\beta^{p+1+j-s}-1)G_{s-j}$。

若 $s=j$，对 $j=2$ 用 $r=p-1,\ Dq_{p-1}=\Psi,\ D\Psi=\delta$，得到 $a_2D^2q_{p-1}=\delta^2$。对 $j=4$ 是 $r=p-3$；先取两导有 $(p-3)(p-2)q_{p-1}=6q_{p-1}$，其余常 $G_{p-1}=0$，再两导得 $D^4q_{p-3}=6\delta$，乘 $a_4=\delta^3/6$ 得 $\delta^4$。因此边界贡献都是 $2c_j$。定义足够短的 Laurent 原函数 $\zeta(t)=t^{-1}-\sum G_i t^{i-1}$，即 $\zeta'=-U$ 的无常数规范，仅需 $i\le p-1-j$。两类项合并成单式
$$
 2\delta^{-j}D^j\Phi(f)(Q)=
 [t^{-j-1}]\,f(t)\{\beta^p\zeta(t/\beta)-\zeta(t)\}.             \tag{1347.5}
$$
负幂 $t^{-1}$ 在括号内的系数为 $\beta^{p+1}-1=2$。在此读取中 $f$ 的正幂部分没有贡献，原全局输入没有被另选的形式向量替换。

## 3. 三挠倍乘消去 zeta 并回到原纯极参数

令 $t=\beta s$。在所需的全部幂上有
$$
 \beta\zeta(\beta s)=3\zeta(s)+2V(s)/U(s).                       \tag{1347.6}
$$
确实 $D(V/U)=U-2v^2/U^2$，故对两端微分恰为 $\beta^2U(LT)=U+4v^2/U^2$ 所给的相同式。两边均奇、首项均为 $1/s$。更明确地，$t(LT)=\beta s+O(s^p)$ 使 $U(LT)-U(\beta s)=O(s^{p-3})$；因此 (1347.6) 至少在次数 $<p-2$ 成立，积分到这里不遇 $p$ 分母。最高所需正幂为 $s^{\,2\deg_U f-j-1}=s^{p-6}$，完全在界内。由 $\beta^{p+1}=3$ 有 $\beta\{\beta^p\zeta(s)-\zeta(\beta s)\}=-2V(s)/U(s)$。

写 $f=U^a$，两组均有 $2a-j=p-5$。将上一式代入 (1347.5)，换 $t=\beta s$ 并用真正的 $U(\beta s)=\beta^{-2}(U+4v^2/U^2)+O(s^{p-3})$，得到
$$
 D^j\Phi(U^a)(Q)=-\delta^j\beta^{j-2a}
  [s^{-j-1}](U+4v^2/U^2)^a\, V/U.                               \tag{1347.7}
$$
后一替换相对于首项有 $O(s^{p-1})$ 的误差；连同 $V/U$ 的简单极，总极阶至多 $2a+1\le p$，故误差阶至少 $-1$，在这里 $j=2,4$ 的槽均不贡献。两个 $j-2a=5-p$ 相同，$\beta^{5-p}=\beta^4/\beta^{p-1}=-9$。

在 $O$ 取 $y=U^{-1/2}\sim s$，于是 $V=-y^{-3}\sqrt{1+v^2y^6}$，$\omega=dy/\sqrt{1+v^2y^6}$，$s=yF_0(v^2y^6)$ 在所需安全次数成立。以留数提取 (1347.7) 内的系数时 $s^j\omega$ 给原 $s^jds$ 的同槽；即使采用只到 $O(s^{p-1})$ 的短参数导数，原极阶 $\le p$ 且另乘 $s^j$，误差无留数。由于 $(V/U)\omega=-dy/y$，
$$
 [s^{-j-1}](U+4v^2/U^2)^a V/U
   =-(v^2)^N[z^N](1+4z)^a F_0(z)^j .
$$
这里 $2a-j=6N$，$6N+1=p-4$，所有 $F_0$ 分母都可逆。代回即得 (1347.1) 中两个含 $-9$ 的等式。

最后 $\Phi(U^{m-1})=-a_0U^2\mathsf P(-U^3/v^2)$，$2v^2 a_0=\delta$，且 R1137(T48–49) 给 $\mathsf P(0)=\mathsf Q(0)=-e/(2v)$。故其在 $Q$ 的二阶导数为 $-8v^2 a_0\mathsf P(0)=2\delta e/v$。$\Phi(U^m)$ 偶，第四导数在 $Q,-Q$ 相同；[R1061](R1061-actual-genus-two-etale-cover-and-original-three-torsion-Petri-point.md) §19.4 已锁定 $16ve+4\delta^2K_4$。这两项完成原始标记及尺度的回接。全文为纸面证明。