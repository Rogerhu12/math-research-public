# R1761　Gaussian 椭圆曲线的有理加性原函数、有限 Cartier–Kronecker 矩与第二个真实 CM 常数

2026-12-01。设 $p=4k+3>37$，$m=2k+1$，$e=p^2-1$。先用同一实际微分固定 $E:y^2=x^3+x,\ \omega=dx/(2y)$，$D=d/\omega$，$\beta=\binom m k\in\mathbf F_p^\times$。$z$ 指 R1071 的加性对数，$G_w$ 由 $x(z)=z^{-2}+\sum_{w\ge4}(w-1)G_wz^{w-2}$ 定义。$\sigma'(0)=1$，$\zeta=\sigma'/\sigma$，$\zeta'=-x$。本篇计算 $\chi=\omega_{\mathrm{cyc}}^{-4}$ 在原有理 Gaussian CM 中心的常数，且同时给之前两个斜率及中间系数的共同证明。R1756 的两个低导数可以各自为零。下文不假设它们为单位。

## 1　原加性参数的两部分

令 $v=x^{-1/2}=z+\cdots$，$y_v^2=1+v^4$，在原点选 $y_v=1+\cdots$。此时 $x=v^{-2},\ y=-y_v/v^3,\ \omega=dv/y_v$。在特纤设
$$
F(v)=\sum_{j=0}^m\binom mj\frac{v^{4j+1}}{4j+1},\qquad
P=\frac{F(v)-\beta^{-1}v^{-p}}{y_v^p}.
$$
分母 $4j+1$ 在此范围均为单位。$F'=(1+v^4)^m$，故 $dP=\omega$。$P$ 在 $(v,y_v)\mapsto(-v,-y_v)$ 下固定，因而属于原 $E$ 的函数域。为查看它的全部极，取任一 $\alpha^4=-1$。R1756 的有限 beta 身份给 $F(\alpha)=(-1)^{k+1}\alpha/\beta=\alpha^{-p}/\beta$，而 $F(v)-F(\alpha)$ 在 $v=\alpha$ 至少 $m+1$ 阶。$v^{-p}-\alpha^{-p}$ 至少 $p$ 阶。在双盖的分歧参数中分子至少 $2(m+1)>p$ 阶，消掉 $y_v^p$。在 $v=\infty$，$\deg F=2p-1$、$y_v$ 有二阶极，仍无极。仅 $O$ 有 $p$ 阶极，首项 $-v^{-p}/\beta$。

也有 $P=-D^{p-2}x/\beta$ 的内在式。事实上 $dP=\omega$ 使 $P$ 成为分离参数。按 $1,P,\ldots,P^{p-1}$ 在 $p$ 次子域上展开 $x$，由原 Cartier 恒等 $C(x\omega)=\beta\omega$ 得 $D^{p-1}x=-\beta^p=-\beta$。$D^{p-2}x$ 仅在 $O$ 有极，首项 $+v^{-p}$。于是 $P+D^{p-2}x/\beta$ 导数为零且至多有低于 $p$ 的极；作为 $p$ 次函数无极，因奇性而为零。

选择 $\Xi\in\mathbf F_p((v))$，其次数 $<p$ 的各槽等于原 $\zeta(z(v))$ 的真实整系数约化，即
$$
\zeta(z(v))=v^{-1}-\sum_{j\ge1}\binom{-1/2}j\frac{v^{4j-1}}{4j-1}.
$$
下一可能非整的槽是 $v^p$，不对无界 $\zeta$ 取剩余。作真正的特征 $p$ 局部坐标
$$
 Z=P+\beta^{-1}\Xi^p.
 \tag{1761.1}
$$
它满足 $dZ=\omega$。它也是原 $z(v)$ 到次数 $<p^2$ 的整约化。具体用 R1756 §§2–4 的两块，$t=v^4,\ b=(3p-1)/4,\ B(t)=(1+t)^{-1/2}$，$E(t)=\sum_{a<k}(2a+1)\binom{-1/2}{a}t^a/(4a+3)$。原系数 $\binom{-1/2}{j}/(4j+1)$ 在 $j<(p^2-1)/4$ 时，非例外 $p$ 块给 $F(v)/y_v^p$；例外 $j=ap+b$ 恰有 $a<k$。R1756 已付先除 $p$ 的一进位式及 $4b+1=3p$，给其总和 $(2/\beta)(v^3E(v^4))^p$。由 $v\zeta=B+2tE$ 在该低窗的实际微分积分，合为 (1)。故 $Z=v+\cdots$，且 $x$ 改以 $Z$ 展开的 Laurent 槽在次数 $<p^2-3$ 和原 $x(z)$ 一致。对下文输出 $n\le p-2$、$q\ge2$ 读取的 $p(n+1)-1-q$ 均严格低于该界。此处 $v$ 与 $Z$ 的逆代入损三阶只来自 $x=v^{-2}$，故上述界含整个 Cartier 输入。

## 2　极部与常数一起确定有限 Cartier 矩

定义 $\Theta(z,u)=\sigma(z+u)/(\sigma(z)\sigma(u))$，$K_q=q![u^{q-1}]\Theta$，含 $K_0=1,K_1=\zeta$。在特征零展开
$$
u\Theta e^{-u\zeta(z)}
=\frac{u}{\sigma(u)}
 \exp\left(-\sum_{r\ge2} D^{r-2}x\,u^r/r!\right).
$$
设其 $u^j$ 槽乘 $j!$ 为 $A_j^\Theta$，故 $K_q=\sum_{j=0}^q\binom qj\zeta^{q-j}A_j^\Theta$。对 $j\le6$，右上式给原椭圆函数，只在 $O$ 有极且次数至多 $j$，所用固定小分母对 $p>37$ 皆为单位。记 $K_q^*(\Xi)$ 为这同一个多项式以 $\Xi$ 代 $\zeta$、将各椭圆函数约化后的局部 Laurent 级数。

用绝对 Cartier 算子 $C$ 在原曲线上置
$$
 A_j=\beta^{j-1}\frac{C(P^j x\omega)}{\omega}.
$$
这些也都是仅 $O$ 可能有极的椭圆函数。由 (1) 和 $C(g^p\eta)=gC(\eta)$ 得
$$
 \beta^{q-1}\frac{C(Z^q x\omega)}{\omega}
 =\sum_{j=0}^q\binom qj\Xi^{q-j} A_j .
 \tag{1761.2}
$$
下面逐个证明 $A_j=A_j^\Theta,0\le j\le6$。$A_0=1$ 正是原 $C(x\omega)=\beta\omega$。$P x\omega$ 极阶为 $p+2$，Cartier 后极阶至多二。$A_1$ 是奇函数，$L(2O)$ 由 $1,x$ 张成，故 $A_1=0=A_1^\Theta$。

假设已核所有 $j<q$，$2\le q\le6$。(2) 与 $K_q^*(\Xi)$ 的差恰为原曲线上 $A_q-A_q^\Theta$。左端在 $O$ 正则，因为 $Z^q x\omega$ 已正则。右端也在 $O$ 正则。具体地，真 $K_q$ 在 $z=0$ 正则，因 $\Theta=z^{-1}+\zeta(u)+O(z)$，其唯一极只落在 $q=1$；$K_q^*(\Xi)$ 的极部及常数只需 $\zeta$ 的前 $q$ 个整槽。故差在整条光滑射影曲线上为常数。以局部参数 $Z$ 读取该常数，(2) 左为 $-q\beta^{q-1}G_{p+1-q}$，由原 $[z^{p-1}](z^qx)= -q G_{p+1-q}$ 及 $\mathbf F_p$ 参考得到。右为 $q![u^{q-1}]\zeta(u)=-q!G_q$；这里 $G_2=0$，奇权亦取零。奇 $q$ 时两边同时零，$q=2$ 时 Gaussian $p-1=2\bmod4$ 故两边皆零。$q=4,6$ 时 R1075 的完整 theta 恒等式在超奇点给 $G_{p+1-q}=(q-1)!G_q/\beta^{q-1}$。故常数差确为零，归纳完成。这一步须保第 $q$ 个完整常数，单靠极部不能作同一判定。

为用于输出直到 $n=p-2$，还须说明 $K_q^*(\Xi)$ 在这些槽等于 $K_q$ 的真实约化。先在特征零任取 $\Xi$ 的整系数提升，使其 $v^j,j<p$ 各槽字面等于原 $\zeta(z(v))$ 的整系数。这里 $\Xi-\zeta$ 以 $v$ 次数至少 $p$ 起始，不要求其高槽整。将上式的多项式作二项展开，每个修正为 $\binom ql(\Xi-\zeta)^l K_{q-l}$。$K_1$ 有一阶极，其余 $K_{q-l}$ 正则，所以全部修正以次数至少 $p-1$ 起始。另一方面，把 $A_j^\Theta$ 写在 $v,y_v$ 原模型内没有 $p$ 分母，所选 $\Xi$ 整，故这些低槽本身确整。用 (1) 将 $v$ 换回 $Z$ 不改变精度。于是 (2) 的每个低输出给同微分的实际系数恒等式
$$
G_{p(n+1)+1-q}=-(q-1)!\,\beta^{1-q}[z^nu^{q-1}]\Theta(z,u)
\qquad (2\le q\le6,\ 0\le n\le p-2)
\tag{1761.3}
$$
于此 $\mathbf F_p$ 标架；奇权取零。因 $Z^qx$ 的 Cartier 输入指数为 $p(n+1)-1$，其系数为 $-qG_{p(n+1)+1-q}$，(3) 没有阶乘 $p$ 或漏下的外 Frobenius。在扩域 Gaussian 方程 $y^2=x^3+ax$ 上按真实微分缩放，右边 $[z^nu^{q-1}]\Theta$ 要取 $p$ 次方，而 $\beta^{1-q}$ 仍取原标架的 Cartier 系数：权为 $(n+q)p-(q-1)(p+1)=p(n+1)+1-q$。只在 $a=1$ 的本参考去掉该 $p$ 次方。式 (3) 同时复得 R1756 的 $q=2,4$ 行。

## 3　原 $\chi=-4$ 常数与五次低导数

取 $q=6,n=p-5$，则左指标是 $N=(p-5)(p+1)=e-4p-4$。在 Gaussian 上
$$
720[u^5]\Theta=\sigma^{(6)}/\sigma-6a\sigma''/\sigma .
$$
$u/\sigma(u)$ 的 $u^4$ 系数是 $-a/60$，$b=0$ 的 $u^6$ 槽为零。以 $g=G_{p-9}$ 写 $B_0=g,B_1=\delta g$，其中 $\delta=6b\partial_a-4a^2\partial_b/3$。由 R1756 的线性 Kronecker 热方程 $\delta\Theta=\Theta_{zu}-azu\Theta/3$，依次有
$$
 B_{j+1}=\delta B_j+\frac{j(j-10)}3 aB_{j-1}\quad(1\le j\le4).
$$
此递推来自 $C_{r+j,j}$，$r=p-10$，$C_{ij}=[z^iu^j]\Theta$。准确 $B_j=-j!(r+1)\cdots(r+j)C_{r+j,j}$。先在完整环作用每次 $\delta$，最后才取 $b=0$。因 $\delta a=6b$、$\delta^2a=-8a^2$，得到
$$
 B_5\big|_{b=0}
 =\delta^5g-\tfrac{70}3 a\delta^3g+\tfrac{607}3a^2\delta g .
$$
$(r+1)\cdots(r+5)=-15120$。代入 (3) 得实际扩域式
$$
\boxed{\qquad
 G_{(p-5)(p+1)}=-\frac{(\delta^5g-(70/3)a\delta^3g+(607/3)a^2\delta g)^p}
                         {15120\,\beta^5}.
\qquad}                                                               \tag{1761.4}
$$

R1071.(20) 的原 bare 常数是 $-(p+1)\beta_0^N A_N/N$；R1071 §4.2 已排除一切 $i=0$ 的更高回返。此 $N<e$ 且 $N=-5\bmod p$，在同实际参数上 $A_N=(c^2-c^{-8})G_N$，所选 regularizer 因子为单位。$j=1728$ 的有理 CM 点在同标记的 $t=0$。若 $p\mid B_{p-5}$，R1756 §8 用已发表的 $K_8$ 及 Ribet 原定理得到这个实际 $p$-only 全局单位线在本位为零。故 (4) 的真分子为零。特别，若同一第二条裸多项式的二次、一次系数也都为零，即 $D_2=0,S_4=0$，R1756 已迫 $\delta g=\delta^3g=0$，现再迫 $\delta^5g=0$。$g$ 为齐次形式，每个 $b$ 次数至多配一个 $a$ 单项式。因 $g$ 对 $b$ 为奇，且 $\delta b=-4a^2/3$ 在 $b=0$ 是单位，这等价于 $b^7\mid g$。这是一条原全零支的新必要条件。

还能界其余的重数。由同一逐除数换元和同权 $q$ 原理，$\mathcal T^9\mathcal E_{p-9}=H^{10}\mathcal E_{10}-\mathcal E_{10}^p$，$\mathcal E_w=(w-1)!G_w/2$。在常判别式光滑盘选 $\delta^2 Q=aQ/3$、$Q(0)=\beta^{-1},\delta Q(0)=0$ 的偶解至所需有限次数；$\delta^2H=aH/3,\delta H(0)=\beta$，所以 $U=H/Q$ 满足 $H^2\delta=U^2\partial_U$ 到本段的低窗。也可直接用 $b$ 阶滤过，因 $H^2\delta$ 每次至少增一阶。真实算子 $\mathcal T_w f=H^{1-w}\delta(H^w f)$ 逐次给
$$
 (H^2\delta)^9(H^{-9}\mathcal E_{p-9})
       = H^{10}\mathcal E_{10}-\mathcal E_{10}^p .
$$
$\mathcal E_{10}$ 为 $a b$ 的非零常数倍，在 Gaussian 中心准确一阶。故右边准确十一阶。若 $b^{12}\mid g$，则左边有阶至少 $3+9=12$，矛盾。原 $b^7$ 零支上的重数只能是 $7,9,11$。本文未排除这三个重数，也没有从 $D_1=0$ 推出 $S_4=0$；保留 R1756 的原有理 quartic 下降及可能的非中心候选。

本文是实际 $E$ 上的纸证，未在本地运行数学程序。

## 主会话原对象消费

root 已逐式核有理P在分歧点的真实消极、v覆盖下降、Cartier基P的内在式，以及Z与原log至p²的窗口；Appell归纳中极部与常数分别保留，Ξ替ζ的首个非整槽未进入输出。五次Kronecker递推先在全a,b环作用，δ²a=−8a²确给607/3，分母15120与实际权一致。已回读R1071.(20)及§4.2的原CM常数，两个regularizer和全Frobenius标架保留。反向θ⁹只将三者全零支缩至7/9/11重数，不是对这三支的排除；原非中心粗余根与全部有理下降继续保持。
