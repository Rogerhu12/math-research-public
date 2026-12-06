# 真实二挠–射影旋转三商曲线的对数 Runge 高度与显式绝对界

设 $p>37,\ 3\mid p+1$。在真实 $2p$ 图上，$N_p$ 的射影 $S_3$ 商等于原曲线在三个非零二挠点上的 $S_3$。每条 $p$ 对偶线 $z$ 的稳定反射在三个非零二标中固定唯一一个，记作 $\ell(z)=(e_1(z),e_2(z))$。轨是
$$\mathcal O=\{\,\ell([v])/2+v/p:0\ne v\in\mathbf F_p^2\,\}.$$
取 $U=\prod_{a\in\mathcal O}g_a^{24p}$。每个 $a$ 的真阶是 $2p$；Bilu–Parent《Runge's method and modular curves》§4.1 双向整性中 $1-\zeta_{2p}$ 是单位。故 $U$、$U^{-1}$ 整于 $\mathbf Z[j]$，且 $U$ 在图上有理。有理整点满足 $U=\pm1$。以下只用此等式与实际的轨，前置的有限处整性依赖真实二图的分母证明。

令 $q=e^{2\pi i\tau}$，$\tau$ 在标准基本域，$L=-\log|q|\ge\pi\sqrt3>5$。各尖标的三种颜色各有 $(p+1)/3$ 条射影线。$x=0$ 处颜色第一坐标为零称为匹配。每个固定 $x\ne0$ 见全部非竖直线各一次；第一二坐标零的条数在匹配与不匹配时分别为 $(p-2)/3,(p+1)/3$。Bernoulli 分布关系给
$$\sum_{x\ne0} B_2(x/p)=-(p-1)/(6p),\qquad
\sum_{x\ne0} B_2(\{x/p+1/2\})=(p-1)/(12p).$$
加入竖直线，$\sum_{a\in\mathcal O}B_2(a_1)$ 分别为 $(p^2-1)/(6p),-(p^2-1)/(12p)$。除去共同指数 $24p$ 后，两种情况的 Siegel 首因子对数实部绝对值均至少为 $(p^2-1)L/(24p)$。

## 固定射影斜率后求和

令 $z=y/x\in\mathbf F_p$，取其整数代表 $0\le z<p$。两位颜色 $(e_1,e_2)$ 均不随 $x$ 改变。每项有
$$r=\{x/p+e_1/2\},\qquad s=xz/p+e_2/2\pmod1.$$
$x\ne0$ 时，$0<r<1$。在 Siegel 乘积第一半中把 $\log(1-q^{n+r}e^{2\pi i s})$ 按幂 $m$ 展开，先求 $n\ge0$。令
$$Q=q^m,\qquad R_z=q^{m/p} e^{2\pi i m z/p},\qquad R_z^p=Q.$$
所有有理 $q$ 幂均以同一 $\tau$ 定义。另一半在 $(x,y)\mapsto(-x,-y)$ 下给同一个总和。先略去公共实号 $(-1)^{me_2}$ 及 $-1/m$，第一半在固定斜率求全部 $x$ 后精确等于
$$Z_{0,z}=\frac1{1-R_z}-\frac1{1-Q}\ (e_1=0),\qquad
Z_{1,z}=(-1)^{mz}\frac{\sqrt{R_z}}{1-R_z}-\frac{q^{m/2}}{1-Q}\ (e_1=1).$$
第一式是 $\sum_{x=1}^{p-1}R_z^x/(1-Q)$。第二式先补 $x=0$，用 $x\equiv x'+(p+1)/2\bmod p$，于是 $r=(x'+1/2)/p$ 对 $0\le x'\le p-1$；再减补入的项。式中 $\sqrt{R_z}=q^{m/(2p)}e^{\pi i m z/p}$。实二色相位保留实部的 Poisson 核抵消。

对 $|R|=s<1$ 写 $\mathcal P(R)=(1-s^2)/|1-R|^2$。有
$$2\operatorname{Re}(1-R)^{-1}=1+\mathcal P(R),\qquad
|\operatorname{Re}(\sqrt R/(1-R))|
=\frac{\sqrt s(1-s)|\cos(\arg R/2)|}{|1-R|^2}\le\mathcal P(R)/2.$$
因 $|Q|<e^{-5}$，亦有 $|Q|^{1/2}/(1-|Q|)<\mathcal P(Q)/2$。故两色皆满足
$$|\operatorname{Re} Z_{e_1,z}|\le [\mathcal P(R_z)+\mathcal P(Q)]/2.$$
设 $X=p/L$。当 $m\le X$，$p\nmid m$，$mz$ 遍历 $\mathbf F_p$；由 Poisson 核的 Fourier 展开，
$$\sum_z\mathcal P(R_z)=p\mathcal P(Q).$$
故计两半、全部斜率、各自实号的第 $m$ 项（尚未乘 $1/m$）绝对值至多 $2p(1+e^{-5})/(1-e^{-5})<2.04p$。

当 $m>X$ 时 $s=|R_z|<e^{-1}$。上述精确两式分别给
$$|Z_{0,z}|\le\frac{s+s^p}{(1-s)(1-s^p)},\qquad
 |Z_{1,z}|\le\frac{\sqrt s}{1-s}+\frac{s^{p/2}}{1-s^p},$$
均小于 $1.61\sqrt s$。所有 $m=kp$ 项也在此范围。任意 $X>0$ 有 $\sum_{m>X}e^{-m/(2X)}/m<2$。若 $X<1$，用 $-\log(1-e^{-1/2})<1$；若 $X\ge1$，用首项 $e^{-1/2}$ 加积分 $\int_1^\infty e^{-u/2}du/u\le2e^{-1/2}$。故两半尾和合计至多 $6.44p$。

匹配竖直线的 $r=0$ 常数绝对值乘积为 $\prod_{y=1}^{p-1}|1+\zeta_p^y|=1$，其余实对数绝对和小于 $2pe^{-L}/(1-e^{-L})^2$；不匹配时 $r=1/2$，上界是 $2pe^{-L/2}/((1-e^{-L/2})(1-e^{-L}))$。两者皆小于 $0.19p$。以上幂级数在固定 $p,\tau$ 绝对收敛。

由 $U=\pm1$，
$$ \frac{p^2-1}{24p}L <p\{2.04(1+\log^+X)+6.44+0.19\}.$$
$p\ge41$，遂得
$$L<220+52\log^+(p/L),\qquad h(j)\le\max(\log3500,L+\log2)\ll1+\log p. \tag{1}$$
第二式由 Furio–Lombardo Theorem 2.6 与 $j$ 为整数。

## 无条件的显式上界

Furio–Lombardo Theorems 2.9(2)、4.1(2) 对同一非 CM $E/\mathbf Q$、原非裂正规化子素数和 $j\in\mathbf Z$ 给
$$h_F<L/12,\qquad p<2908\{L/12+2\log p+(3/2)\log^+(L/(2\pi))+2\}.$$
前式的修正 $-\tfrac12\log L-\tfrac12\log2+\pi^2/(3L)$ 对 $L>5$ 为负。若 $p\ge230000$ 且 $L\le500$，以 $500$ 替换 $L$，右边在 $p=230000$ 处小于 $220000$，右边除以 $p$ 此后递减。若 $L>500$，由 (1) 以 $A(p)=220+52\log(p/500)$ 替换。$A(230000)<539$，相应右边小于 $229000$，右边除以 $p$ 此后递减，因 $pA'=52<A$ 且 $p(\log A)'=52/A<\log A$。故
$$p<230000.$$
这一上界没有枚举其下素数或曲线。解析来源：Bilu–Parent https://arxiv.org/pdf/0907.3306 ；Furio–Lombardo https://arxiv.org/pdf/2305.17780 。