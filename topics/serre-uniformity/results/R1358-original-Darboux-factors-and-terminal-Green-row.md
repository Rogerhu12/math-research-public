# R1358　原两条 Fourier 读数的 Darboux 因式、指定强迫乘积和有限 Green 行

2026-11-29。**已证明。** 取 $p=6N+5=6k-1>37,\ k=N+1,\ a=5/6=-N,\ c=1/3,\ b_0=1/6,\ x=s^2,\ s_*=1/4$。置 $P_j^u=(u+s)_j(u-s)_j$。采用 R1294.6 的原 $g_j,H_j$ 及 R1296 的 $M_j=P_j^a/[(7/6)_j j!(2j+1)]$，$G=\sum g_jM_j,\ H=\sum H_jM_j$。原 $R$ 的四参数为 $(c,1/2,a,2/3)$，$\lambda=N(N+4/3)=-5/12$。记 $D_cP=(P(s+1/2)-P(s-1/2))/(2s)$，$A_G=G(c)=(5/6)_N^2/[(4/3)_N(1/3)_N]\ne0$。由 R1296，
$$
 (R-\lambda)G=0,\qquad (R-\lambda)H=F=-D_cG/(12A_G),\qquad
 F=\frac1{28}\sum_{r=0}^{N-1}
               \frac{(3/2)_r P_r^a}{(2)_r(13/6)_r r!}.
$$
沿用 R1294.7 的原标量，
$$
 \xi=\frac{vu_*a_0 4^N(2N+1)}{\alpha g_N},\qquad
 \eta=-\frac{6vu_*a_0\kappa 4^Ng_N(2N+1)}{\alpha\delta^2}.
$$
这两者均为单位；原 $e=\xi G(s_*)$，而在 $e=0$ 时原 $K_4=\eta H(s_*)$。

## 1. 同一个 Newton 换基上的两个一阶因子

对偶多项式定义
$$
 A_{u,v}P(s)=
 \frac{(s+u)(s+v)P(s+1/2)-(s-u)(s-v)P(s-1/2)}{2s}.
$$
分子奇，故即使 $s=0$ 也按多项式取值。此处置 $C=A_{c,b_0},\ D=A_{c,1/2}$。有
$$
 R-\lambda=DC,\qquad
 CP_j^a=(j+1/2)P_j^c,\qquad DP_j^a=(j-N)P_j^c.                 \tag{1358.1}
$$
确实 $DC$ 的 $+1$ 移系数为 $(s+c)(s+1/2)(s+1/2+c)(s+1/2+b_0)/[2s(2s+1)]$，这正是原 $R$ 的前移；后移由反射给出。差只有乘法项，于常数一上 $DC$ 为 $(5/6)(1/2)=5/12=-\lambda$。又 $a=c+1/2$，所以 $P_j^a(s\pm1/2)=P_j^c(s)(c\pm s+j)/(c\pm s)$。代入 $A_{c,v}$ 即为 $(j+c+v)P_j^c$，包括消极后的端点。

$C$ 在次数 $\le N$ 的多项式空间可逆，因所有 $j+1/2$ 单位。$D$ 的核恰为 $P_N^a$ 的直线。记 $g_{\rm top}=[x^N]G\ne0$，$g_{\rm top}=(-1)^Ng_N/[(7/6)_N N!(2N+1)]$。于是
$$
 \Omega(s):=CG(s)=L_\Omega\prod_{i=1}^N(x-i^2)
              =\gamma P_N^a(s),\quad
 L_\Omega=(N+1/2)g_{\rm top},\quad\gamma=(-1)^N L_\Omega.       \tag{1358.2}
$$
这是原第一输入的一阶像，所有根正好是 R1356 有限求积的 $N$ 个双节点，各为单根。在 $s_*$，反射给 $P(s_*-1/2)=P(s_*)$，所以对任意偶 $P$ 有
$$
 CP(s_*)=(35/144)D_cP(s_*)+P(s_*)/2,\qquad
 e=0\quad\Longrightarrow\quad
 F(s_*)=-12\,\Omega(s_*)/(35A_G)\ne0.                           \tag{1358.3}
$$
在 $\mathbf F_p$ 内 $\pm1/4$ 的最小绝对整数代表严格大于 $N$（$p=6N+5$），因而乘积没有零因子。R1296.6 原已证明该强迫为单位，此处给其指定尺度及完整乘积。若 $\mathcal M=(T_{1/2}+T_{-1/2})/2$，则 $A_{u,v}=(x+uv)D_c+(u+v)\mathcal M$，亦有
$$
 24 A_G(x-c^2)D(CH)=3DG-5\Omega .
$$
该式不需在 $x=c^2$ 作除法。

## 2. 唯一的降次规范及原第四行

置
$$
 T_{rj}=\binom rj(1/2)_{r-j}(7/6+j)_{r-j},\qquad
 f_j=\frac1{28}\sum_{r=j}^{N-1}
           \frac{(3/2)_r}{(2)_r(13/6)_r r!}\ T_{rj}.
$$
换基 $P_r^a=\sum_{j=0}^r T_{rj}P_j^c$ 来自一般式
$\binom rj(a-c)_{r-j}(a+c+j)_{r-j}$。直接归纳即可：乘 $(r+a)^2-x$ 时，$P_j^c$ 的同阶项乘 $(r+a)^2-(j+c)^2$，并生一份 $P_{j+1}^c$，两者相加给上述下一行。故 $F=\sum_{j<N} f_jP_j^c$，$r=N$ 的额外项不存在。令 $\widehat H=H-hG$，其中 $h$ 唯一使 $Y=C\widehat H$ 在 $x$ 中次数 $<N$；这是合法的原齐次自由度，因为 (1358.2) 的最高系数非零。则 (1358.1) 给
$$
 Y=\sum_{j=0}^{N-1}\frac{f_j}{j-N}P_j^a,\qquad
 p_j=(C^{-1}P_j^a)(s_*)=\sum_{i=0}^j T_{ji}\frac{P_i^a(s_*)}{i+1/2}.
$$
因此准确的两条原行是
$$
 \boxed{\quad e=\xi\gamma p_N,\qquad
 e=0\quad\Longrightarrow\quad
 K_4=\eta\sum_{j=0}^{N-1}\frac{f_jp_j}{j-N}.\quad}              \tag{1358.4}
$$
归一 $\widehat H$ 仅在使用 $G(s_*)=0$ 后才给原 $H(s_*)=\widehat H(s_*)$。和中所有 $j-N$ 为单位，没有把核行 $j=N$ 乘以形式极。

## 3. 全部终端读数的同一个有限多项式

定义 $I_N(t)=\sum_{i=0}^N \binom Ni t^i/(2i+1)$。式 (1358.4) 中的全段有
$$
 \frac{p_j}{j!(7/6)_j}
 =2\,4^{-j}[t^j](1+t)^{2j+1}I_N(t)
 =2\,4^{-j}\binom{2j+1}j
 {}_3F_2\!\left(\begin{matrix}-j,-N,1/2\\ j+2,3/2\end{matrix};1\right),
 \qquad 0\le j\le N.                                             \tag{1358.5}
$$
证明时先在特征零形式幂级数中保持 $a,c$ 的有理数值，仅取最终阶数 $\le N$。由 $(13/12)_i(7/12)_i=4^{-i}(7/6)_{2i}$ 及换基式，$p_j/[j!(7/6)_j]$ 的普通生成级数是
$$
 (1-z)^{-1/2}\sum_{i\ge0}\binom{2i+1/6}{i}\frac{(z/4)^i}{i+1/2}.
$$
取 $z=4t/(1+t)^2$。不带 $1/(i+1/2)$ 的和在此代换下为 $(1+t)^{1/6}(1+t)/(1-t)$：系数取留数时 $dz/z=(1-t)dt/[t(1+t)]$，剩下第 $i$ 项即 $4^{-i}\binom{2i+1/6}{i}$。补回分母的运算是 $z^{-1/2}\int_0^z u^{-1/2}(\cdot)\,du$。同一变量代换后成为 $2(1+t)\sum_{i\ge0}\binom{-5/6}{i}t^i/(2i+1)$。再乘外方根逆 $(1+t)/(1-t)$，最后一次系数留数给 $2\,4^{-j}[t^j](1+t)^{2j+1}\sum\binom{-5/6}{i}t^i/(2i+1)$。至 $N$ 阶所有分母均为 $p$ 单位，且 $-5/6=N$。最后的终止超几何式只用两个二项系数与 $1/(2i+1)=(1/2)_i/(3/2)_i$；其 $(j+2)_i$ 最高到 $2N+1<p$。特别 $p_N$ 仅需该族的 $j=N$，而原第二行读取 $j<N$ 的完整段。

## 4. 第一积分在整数臂上的精确增量和两个边界

令 $s_i=i+1/2,\ x_i=s_i^2,\ 0\le i\le N$，$\Delta(X)=\prod_{i=0}^N(X-x_i)$。这些点互异，并均与 $\Omega$ 的零点分离；两边的因子之和、差的整数代表或其两倍均不会在显示范围内达到 $p$。因 $D\Omega=0,\ DY=F$，直接相除给
$$
 \frac{Y(s_n)}{\Omega(s_n)}-\frac{Y(s_{n-1})}{\Omega(s_{n-1})}
 =t_n:=\frac{2nF(n)}{(n+c)(n+1/2)\Omega(s_n)},\qquad 1\le n\le N.
                                                                    \tag{1358.6}
$$
各增量均为单位。具体取 $j=N-n$，R1296.3 给 $F(n)=(2/3)_j(1/2)_j/[28(2)_j(13/6)_j]$，这个 $j$ 始终 $<N$。在 $1\le n<N$，
$$
 \frac{F(n+1)}{F(n)}=\frac{(n-1/6)(n-1/3)}{(n+7/6)(n+4/3)},\quad
 \frac{\Omega(s_{n+1})}{\Omega(s_n)}
 =\frac{(n+1/2)(n+2/3)}{(n+4/3)(n+3/2)}.
$$
第二式亦由 $D\Omega$ 在 $n+1$ 的两项得到。于是全段
$$
 t_n=\frac{t_1}{v_1}\,v_n,\qquad
 v_n=\frac{n}{n^2-1/9}\frac{(-1/6)_n}{(7/6)_n}.
$$
这来自其相邻比
$(n+1)(n-1/6)(n-1/3)(n+1/3)/[n(n+7/6)(n+4/3)(n+2/3)]$。$F(0)$ 不用该终止式。

原规范的首值由 $\deg Y<N$ 完整决定。令 $s^{\rm sum}_i=\sum_{n=1}^i t_n$，$s^{\rm sum}_0=0$。Lagrange 最高系数在原 $N+1$ 点给
$$
 \frac{Y(1/2)}{\Omega(1/2)}
 =-\frac{1}{L_\Omega}\sum_{i=0}^N\frac{\Omega(s_i)}{\Delta'(x_i)}s^{\rm sum}_i,\qquad
 \Delta'(x_i)=(-1)^{N-i}i!(N-i)!\frac{(i+1)_{N+1}}{2i+1}.
$$
因为 $\sum\Omega(s_i)/\Delta'(x_i)=L_\Omega$，分母正是 (1358.2) 的单位。故 $Y(s_i)/\Omega(s_i)$ 是此首值加 $s^{\rm sum}_i$。第二个端点由 $C\widehat H=Y$ 在 $s_i$ 的真实行给出：
$$
 (2i+1)Y(s_i)=(i+5/6)(i+2/3)\widehat H(i+1)
                 -(i+1/6)(i+1/3)\widehat H(i).
$$
$i=N$ 的前项为零，后系数 $(-2/3)(-1/2)$ 为单位；故从该行固定 $\widehat H(N)$ 后，可一直反推至 $\widehat H(0)$，没有 $\widehat H(N+1)$ 未付边界。它们是同一多项式的整臂值，原指定的 $s_*=1/4$ 须经 (1358.4) 或完整插值读取。每个增量和 (1358.3) 的单位均不单独控制该指定和。当 $p_N=0$ 时，(1358.4) 的加权和非零仍待证明。全文为纸面证明。

## 原来源与独立核验

原输入与绝对标量见 [R1294.6–7](R1294-original-two-Fourier-jets-on-one-Catalan-row.md)，完整原 R/G/H/F 及 A_G 见 [R1296](R1296-original-Racah-half-step-derivative-and-forcing-at-the-marked-zero.md)。root 已亲读对应源式并独核：DC 的两移项和常数、C/D 的同 Newton 对角、原指定 35/144 与 −12/35 比例、全部 kernel 行及 H 模 G 的唯一降次均无未定尺度。

全 j 读数的生成级数由换基直接相消归一分母，Joukowski 代换的平方根与两次留数给准确 2·4^(−j) 因子；有限截断所有分母均为 p 单位。整数臂 Saalschütz 只在 j=N−n<N 使用，增量相邻比、Lagrange 首值及 i=N 的消失前项/单位后项分别重算。global 对全文及原 R1294/96 的独立纸核也通过。本文没有以任一增量单位或端点乘积单位证明 (1358.4) 的实际加权和非零；该门与总体目标仍 OPEN。
