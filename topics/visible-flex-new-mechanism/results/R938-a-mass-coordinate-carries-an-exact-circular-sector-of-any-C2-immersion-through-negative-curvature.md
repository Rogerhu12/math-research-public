# Continuous second forms carry a forced circular sector through a strictly negative annulus

**已证明（给定开硬扇的局部与延拓必要条件）。** Let $ds^2+p(s)^2du^2$ be the specified metric and put $q=(p''/p)^{1/2}>0$ on an open interval. Assume $p$ is $C^2$ and $q$ is locally Lipschitz there. The finite log-linear clock has this regularity on every compact subinterval with $q>0$, including its finitely many knots. Fix $k=1/\varrho$, and assume $|p'|<k$. Suppose the complete $C^2$ immersion agrees with the registered rotation of an open circular waist arc on an open rectangle reaching a fixed $s_0$ in this negative interval. Its extent there contains the open angular interval $|u-u_*|<a$.

For $s\ge s_0$ in the same negative interval define
$$
 J(s)=\int_{s_0}^{s}\frac{q(\sigma)}{\sqrt{k^2-p'(\sigma)^2}}\,d\sigma .
$$
As long as $J(s)<a$ and the prescribed denominators stay positive, the same immersion agrees with the same circular solution on $|u-u_*|<a-J(s)$. In this fan the absolute meridional normal curvature is
$$
 |n|=\frac{p''}{\sqrt{k^2-p'^2}} .
$$
In particular, if $D_w$ is a lower bound from two retained waist points and $D_w p''>10\sqrt{k^2-p'^2}$ at any such station, no complete closed $C^2$ isometric carrier with the stipulated patch can have reach at least its diameter divided by ten.

## A weak equation in a local mass coordinate

Use the oriented normal for which the circular sector has $L=p\ell=\sqrt{k^2-p'^2}>0$. Write $M=p^2 m$ and $Q=pn$. The distributional Gauss–Codazzi equations for a $C^2$ immersion are
$$
 M_s=Q_u,\qquad L_s=(M/p^2)_u+p'n,\qquad LQ=M^2/p^2-pp'' .
$$
Work on a rectangle with $L>0$, assured locally by continuity around a known circular point. First integrate the continuous closed form $M\,du+Q\,ds$ to a $C^1$ function $F$. Put $y(s,u)=\int_{u_b}^u L(s,w)dw$. The second identity gives
$$
 y_s=M/p^2+a,\quad
 a=-M(s,u_b)/p^2+p'\int_{u_b}^u n(s,w)dw .
$$
These equalities follow by weak integration with the fixed base label (or first mollifying in $u$ and then taking uniform limits of the continuous coefficients). In particular $y$ is $C^1$ with a $C^1$ local inverse $(s,y)\mapsto(s,u)$. Regarding $a$ as a function of $(s,y)$, it is continuous and continuously differentiable in $y$. Let $\omega=1/L$ and $z=M/L$. The two $C^1$ potentials in the new coordinates satisfy
$$
 u_y=\omega,\quad u_s=-z/p^2-a\omega,\quad
 (F\circ u)_y=z,\quad (F\circ u)_s=-pp''\omega-az .
$$
Here $F\circ u$ means $F(s,u(s,y))$. Commuting the weak derivatives gives
$$
 \omega_s+(a\omega+z/p^2)_y=0,\qquad z_s+(az+pp''\omega)_y=0,
 \qquad a_y=p'\bigl(z^2/p^3-p''\omega^2\bigr).
$$
No differentiability of the second form was used.

With $c=p^2q$, the variables $D_\pm=z\pm c\omega$ obey
$$
 (D_\pm)_s+(a\pm q)(D_\pm)_y=-a_y D_\pm\pm c'\omega.
$$
For a compact rectangle the characteristic flow of $a\pm q$ is continuously differentiable in $y$ with positive Jacobian $\exp\int a_y ds$. The weak conservation identity pulled back by this flow gives the ordinary integral equation along its characteristics: test in a moving interval between two flow lines, then differentiate with respect to the starting label using continuity. This works with $c'$ essentially bounded and time-measurable. The values themselves remain continuous.

## The causal domain in the original material

The circular comparison state is $\omega_c=(k^2-p'^2)^{-1/2}$, $z_c=0$. It is independent of $y$, so there is no difference of transport speeds multiplying a comparison derivative. The right sides differ by at most a uniform constant times $\max |D_\pm-D_{\pm,c}|$ on a compact neighborhood with $L,q>0$: use the displayed algebraic formula for $a_y$ and the bounded $c',1/c$. Grönwall on any backwards characteristic subdomain with circular bottom data therefore gives exact equality.

For clarity about the boundary, from a compact interval of bottom data launch the two inward characteristics of the actual continuous solution in the mass coordinate, stopping while the sides are distinct and $L$ remains positive. Both speeds have the common Lipschitz term $a$, and their ordering is strict. The region between these curves has its backward characteristics on the bottom or inside, by uniqueness of each of the two flows and the ordering of their speeds. The comparison just proved holds up to the sides by continuity. Back in material labels their speeds are $(\pm q-M/p^2)/L$, hence exactly $\pm q/\sqrt{k^2-p'^2}$ on these sides. If needed, continue from an intermediate horizontal slice using fresh mass charts. On any compact interval where $J<a$ and $k^2-p'^2,q>0$, the known comparison gives positive uniform $L$ through the closure of every slightly narrower fan; continuity of the competing shape gives local positivity in a neighborhood at its next slice. Extension and compactness therefore give the stated full open fan. Integrating the same continuous frame and position equations from the identical bottom curves fixes the spatial pose. If $q$ reaches zero, $L$ tends to zero, or the two sides meet, this argument stops.

For the released clock, write $v=-p_s$, $d=s_x/p$, so that $q^2=-v_x/(p^2d)$. The angular payment and the curvature can be checked directly on original material labels:
$$
 J=\int\sqrt{\frac{-v_x d}{k^2-v^2}}\,dx,\qquad
 |n|=\frac{-v_x}{pd\sqrt{k^2-v^2}} .
$$
If the exact hard interval reaches all sufficiently small $s>0$, using the integral from zero is a conservative upper bound for the payment from any of those positive starting slices. This avoids a singular Cauchy assumption at the waist. A test which finds no contradiction gives no cap construction, and a strict exact-isometry obstruction by itself gives no numerical lower bound on a prescribed finite Gram tolerance or compactness theorem for a merely $C^{1,1}$ limit.

[Actual fixed waist and its hard spatial sector](../notes/R938-the-first-single-static-spindle-bridge-with-an-exactly-transported-waist-patch.md) · [Single static spindle criterion](R938-a-single-thick-spindle-bridge-with-a-quarter-turn-hairpin-waist-suffices-at-every-phase.md)

The C² characteristic-wedge uniqueness argument by three independent height functions and partial Legendre transforms is also available in the linked propagation proof. The mass-coordinate argument above yields the same sharp characteristic speeds directly from the two continuous Codazzi fields of this frozen meridian.

[Propagation to a specified real point, R918](../../visible-flex-larger-amplitude/results/R918-a-rigid-shoulder-characteristic-wedge-forces-an-overlong-terminal-cap-chord.md)

## 原冻结脊线度量的严格厚度排除

**已证明。** 对前述单静态构造所选的原固定 $C^2$ 度量和缩放转角平台腰，任意保留该四分之一相位真旋转扇的完整 $C^2$ 等距嵌入，在一个正宽子午区间上必有
$$
 D\,|\kappa_{\rm rad}|>10.11913 .
$$
因此其 reach 与直径的比值严格小于 $1/10.11913<1/10$。这条上界只用了真硬扇内的法曲率和同一个腰上的一对对径点，独立于后段桥、极帽和摆位。将保留硬扇的子午宽度缩到任意正值，只要仍含四分之一相位扫过的角区间，同一矛盾仍成立。本段陈述针对精确等距的 $C^2$ 载体；把它转为有限 Gram 误差的量化下界另需稳定性定理。

令 $x$ 为固定钟的原标，$R=2.56/\pi$，$P=.21$，$v=-p_s$，$d=s_x/p=D_0\exp(zv\phi)$，$\phi=[4x(1-x)]^2$。$D_0$ 是已冻结取样的分段对数线性插值。唯一 $z$ 由 $\int_0^1 v D_0\exp(zv\phi)\,dx=\log(R/P)$ 决定。两真腰端点给
$$
 D\ge D_w=2R\big[.36+.32\pi(1-.12^2/2)\big]>2.21331230 .
$$
因为额外转角密度全部位于距横轴 $.12$ 内，质量归一且 $\cos\delta\ge1-.12^2/2$，这是原轴支撑积分的严格下界。$k=(.36+.64\pi/.21)^{-1}$ 取自同一圆弧。

第一轮有向计算以归档的二进有理控制和实际节点恢复每个五次 B 样条的有理多项式，在所有样条、平滑步、对数钟端点以及 $1/4096$ 规则格切分并包围整个归一积分。单调性来自其导数 $\int v^2\phi D_0\exp(zv\phi)>0$。代码只有在已取得左右严格异号的真括号后才会进入实物长度检验；所有可能返回的括号均包含在 $[-4,4]$。原选 $x=31/4096$ 的已存物理长度检验失败。后继任务校验该源与唯一异常的原始回执，沿用此严格根包，只重新包围需要的前半段。其外向 144 位 Arb 区间同时保留了钟的径向积分、原点负曲率的可去因子及特征消费。尺度和圆弧的 $\pi$ 全程按真常数包围。

首层实际有 2525 个半域子格，48 个正顶点满足 $2s(x)<s(1/64)$ 且 $2s(x)$ 小于实档保存的止高 $6200486311080935/288230376151711744$。所取最后一站为 $x=15/2048$。从该站到 $x=125/2048$，全程 $v_x<0$、$k^2-v^2>0$；特征耗角在末端落入 $[.11002748,.11132522]$。圆扇的已知半宽为 $.81$，用较小的 $.8099$ 后仍余 $.69857$ 以上。对子格
$$
       249/4096\le x\le125/2048
$$
的**每一个**子午点，$|\kappa_{\rm rad}|\in[4.57194036,4.65612257]$、$D_w|\kappa_{\rm rad}|\in[10.11913184,10.30545336]$。在原点附近写 $b'=x^2B(x)$，并用 $v'=\operatorname{sech}^2(b)b'$；$B<0$ 给出的原点附加耗角不超过 $.00285455$。故从任意更短正旋转袖开始，总耗角仍小于 $.11417976<\pi/4$；同宽整扫片中部仍受强制。一次有向覆盖已经得到见证，第二档 16384 未执行。

| 官方计算 | 源 Git blob | 实际产物和成本 |
|---|---|---|
| 首次归一与硬片读数，47209333069 / 144622183968 | 90b02856b331ad915875a4b8ecc7ea0359659c5c | summary 1153 B，SHA256 79b89161f43e9532f7581c3f09a38fb9b70b29172f016b833287ac796c2b31b6。artifact 15774933094，1338 B，ZIP SHA256 022007043b37d4aa89610595b78c1497724c98f7ab1c457e65f3f9591eadd27a。外 472610455 ns，含内 201628414 ns。 |
| 有向硬片恢复及全格见证，47210764951 / 144627226602 | f1c815e9f9176a33c57faf9e19e3016e82369c93 | summary 4489 B，SHA256 6fd8e9d6272455fe73dc4ebc581c1c5699b6c4c787841d25fcbe679092f2d9bc。artifact 15777012652，1937 B，ZIP SHA256 178531d245f812476ae83305ae5d003453f24a762f14ce9fe685009793e45d55。外 324906190 ns，含内 123666112 ns。 |

三组原件分别是 458217 B 的原子午控制 882e79b570d8c920fd326712caebe8f87494ddd2473bd21b087ea2b8fe004ebc、38406 B 的原钟 c49b27739340ea5b92dec95a5903e124b47215a76ff6a5c44636732f4a4321e8、136092 B 的原单静态硬片定义 5e48079b320b5dea6f96444fd35e64ec9b208afd171c31094a735d18679db11b。此次未解极盘或桥优化。先前九步的有限位置场已另有实物反证；本次针对保持真硬片的所有精确完成。

[初次运行](https://github.com/Rogerhu12/math-research-public/actions/runs/47209333069) · [有向恢复运行](https://github.com/Rogerhu12/math-research-public/actions/runs/47210764951)
