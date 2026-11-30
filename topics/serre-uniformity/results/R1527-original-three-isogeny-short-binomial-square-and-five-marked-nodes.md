# R1527　原三同源迹的短二项式平方、两个实际 Frobenius 对换点与五节点判据

设 $p=6k-1\equiv11\bmod12,\ p>37,\ a=2k,\ n=a-1,\ N=k-1$。本篇继续 R1525 的同一 $B=b(s)=(s-1)(s+3)^3/(16s^3),\ B_t=b(1/s)$，其两个物理 $j$ 值按 $6912B(1-B)$；以及 $W(B)=w(1-B),\ W'=X^aP^2/3,\ X=1-B,\ W(1)=0$。下述单一短 Laurent 原函数读出 R1525 的两处 CM 值并同时读出另外一对真正由 Frobenius 对换的值。最后六条基域标量行直接检验同一 $M,\chi$ 的原候选。所有系数读数均在有限域中。

## 一、原 Hasse 的二项式平方和

定义
$$
 J(s)=(s^2-9)s^{3N}P(b(s)),\qquad J_0=-9(-27/16)^N,\qquad
 Z(t)=\sum_{h=0}^n\binom nh^2 t^h .
$$
有完整多项式等式
$$
                     J(s)=J_0 Z(s^2).                            \tag{1}
$$
$P$ 首一，故 $s=0$ 的常数为 $J_0$，$\deg J=4N+2=2n$。由 $b(-s)=1-b(s), P(1-B)=-P(B)$ 及 $N$ 奇知 $J$ 为偶函数。直接核 (1) 的微分来源如下。原 Gauss 方程是
$$
 BX P''+(1+a)(1-2B)P'-N^2P=0 .
$$
在 $s$ 线上写其标准系数 $P_1=(1+a)(\log(b(1-b)))'-(\log b')'$，$Q_1=-N^2 b'^2/(b(1-b))$。用
$$
 b(1-b)=-{(s^2-1)(s^2-9)^3\over256s^6},\qquad
 b'={(s^2-9)^2\over16s^4},\qquad
 l={2s\over s^2-9}+{3N\over s},
$$
可得 $P_1=8s/(3(s^2-1))+4s/(s^2-9)-4/s$，
$Q_1=N^2(s^2-9)/(s^2(s^2-1))$。对 $J$ 的两系数为 $P_1-2l$ 和 $Q_1-P_1l+l^2-l'$，分别化为
$$
 J''+\left\{1/s+8s/[3(s^2-1)]\right\}J'+{16J\over9(s^2-1)}=0.
$$
从而 $t=s^2$ 的方程为 $t(1-t)Z''+(1-7t/3)Z'-4Z/9=0$。从 $t^0$ 到 $t^n$ 的系数递推对角 $h^2$ 全为单位，而 $2/3=-n$ 于 $\mathbf F_p$，给出 (1)。特别 $Z$ 是次数 $n$ 的回文多项式，$n$ 奇，故 $Z(-1)=0$。

给出在商参数上的对应校准，亦固定这个零的简单性。置
$$
 z=-4s^2/(1-s^2)^2,\qquad
 G(z)=\sum_{h=0}^N{(-N)_h(-n)_h\over(h!)^2}z^h.
$$
则
$$
 Z(s^2)=(1+s^2)(1-s^2)^{2N}G(z),\quad
 G(1)=\binom{n+N}{N},\quad G(-9/16)=0,\quad
 G'(-9/16)={32\cdot3^{3N}A_1\over25\cdot8^{2N}J_0}.            \tag{2}
$$
第一式也能不借任何解析变换证明。对不定元 $t$，
$\sum_h\binom nh^2t^h=[x^n](x+t)^n(1+x)^n$。从
$(x+t)(1+x)=x(1+t)+(x^2+t)$ 作多项式展开，得
$Z(t)=\sum_{i\le N}\binom n{2i}\binom{2i}i t^i(1+t)^{n-2i}$。
为得 (2) 的另一形式，改作
$(x+t)(1+x)=(x+t)^2+(1-t)(x+t)$，或用以下直接 Gauss 核对：$G$ 满足
$z(1-z)G''+(1-\tfrac52z)G'-\tfrac59G=0$，因 $-N=5/6,-n=2/3$。将 $z=-4t/(1-t)^2$ 以及乘子 $u=(1+t)(1-t)^{2N}$ 代入，使用
$z'=-4(1+t)/(1-t)^3,\ 1-z=(1+t)^2/(1-t)^2,\ u'/u=(1+t)^{-1}-2N/(1-t)$，所得 $uG$ 方程即 $t(1-t)\partial^2+(1-7t/3)\partial-4/9$。它是次数 $\le n$ 且常数一的多项式，故与 (1) 相同。$G(1)$ 用有限 Vandermonde，即 $\sum_h\binom Nh\binom nh=\binom{n+N}N$，阶乘全小于 $p$。在 $s=3,\ b(3)=1$，$J$ 的导数为 $6\cdot3^{3N} A_1$，$z'(3)=15/32$，给 (2) 末两式。此校准不用推断一般 Hasse 根皆为有理点。

## 二、全 $p,2p$ 槽降为一个两边均短于 $p$ 的 Laurent 原函数

记
$$
 D(s)={W(b(1/s))\over(3s-1)^p},\qquad
 L(s)=(1+s)^a Z(s^2)^2,\qquad K=-{J_0^2\over3\cdot16^{a+1}} .
$$
$D$ 仅在 $0,\infty$ 可能有极，其 Laurent 支撑为
$[-(2a-1),p-1]$。事实上 $B_t$ 在 $0$ 一阶极，在 $\infty$ 三阶极，$\deg W=2a-1$。在 $s=1/3$，$X_t=(s+1)(3s-1)^3/(16s)$，故分子零阶恰 $3(a+1)=p+4$（$P(1)\ne0$），除掉后还剩四阶零。在 $s=-1$ 有 $D(-1)=0$。R1525.1 连同 $b'$ 和 (1) 给同一个完整导数
$$
       D'=K\,s^{-2a}(3s-1)L(s),\qquad
       (s^pD(1/s))'=K(s-3)L(s).                                  \tag{3}
$$
例如 $dW(b(s))=(s-3)^{p+1}(1+s)^aJ(s)^2ds/
(3\cdot16^{a+1}s^{2p})$，再将 R1525.1 的 $\alpha=(s-3)/(3s-1)$ 与 $s^{4a-2}$ 代入即得第一式。第二式用 $L(1/s)=s^{-(5a-4)}L(s)$；$s^pD(1/s)$ 的 $s^p$ 槽须由第一式的常数一起传送。

令 $L_j=[s^j]L(s)$，越界项为零。每个 $L_j$ 显式为
$$
  L_j=\sum_{h,t=0}^n \binom nh^2\binom nt^2
                              \binom a{j-2h-2t}.
$$
真实的唯一留数约束为 $L_{2a-1}=3L_{2a-2}$。对
$-(2a-1)\le j\le p-1,\ j\ne0$，置
$$
            d_j={K\over j}(3L_{j+2a-2}-L_{j+2a-1}).
$$
从 (3) 与 $D(-1)=0$ 得
$$
             D(s)=\sum_{j\ne0} d_j\{s^j-(-1)^j\}.                \tag{4}
$$
所有 $j$ 均为单位；支撑内唯一的 $p$ 次歧义是常数，已在真正原标记锁定。没有将原 $W$ 的积分未知常数搬到另一个端点。

具体地，(4) 还可将 R1525.4 的整 $p$ 槽一次读尽。记 $D_+(s)=[D(s)]_{\ge0}$ 含常数（即 (4) 中的 $d_0=-\sum_{j\ne0}d_j(-1)^j$）。$F={\rm Tr}\{(s-3)^pD(s)\}$，则
$$
 [u^p]F(1+u)=16\{3D_+(3)+D_+(-1)-3D_+(0)\},\qquad u=B-1.       \tag{5}
$$
在 $B=\infty$ 通过迹取 $-\mathrm{Res}\{((s-3)/(b-1))^pD\,db/(b-1)\}$。在 $s=0$ 因 $3p>2a-1$ 没有槽。在 $\infty$，$((s-3)/(b-1))^p=16+O(s^{-p})$，而 $D$ 最高次数 $p-1$。所以只剩 $16\,[s^0]_\infty ((s+3)^2/((s-3)(s+1)))D$。乘子为 $1+9/(s-3)-1/(s+1)$，用 $D_+$ 即得 (5)。这与 R1525.4 完整三歧常数 $9W(\beta_-)/128$ 及其余 $p,2p$ 槽相等；这里的缩短来自真实零的 $p$ 阶因子和两处 pole 界。

## 三、两个共轭点与同一原候选的五个读数

取 $i^2=-1$，则 $i^p=-i$。令
$$
 \beta_-=-125/3,\quad\beta_+=128/3,\quad
 \eta_-=b(i)=(2-11i)/4,\qquad \eta_+=b(-i)=(2+11i)/4.
$$
除 R1376 已付的 $\beta_\pm$ 外，(1–2) 直接在 $s=\pm i$ 给 $P(\eta_\pm)=0$。这两个物理点有 $j=6912\eta_-\eta_+=54000$，且在所有本篇素数有别于前三个有理点 $0,\beta_-,\beta_+$。原内部权的规范也完全确定：
$$
 K_{\eta_-}=K_{\eta_+}
 =-{1\over4}i^{1-3N}2^{2N}J_0\binom{n+N}{N}\ne0 .
$$
确有 $b'(i)=25/4,\ \eta_-\eta_+=125/16$；在 (1–2) 对 $s$ 取一次导数，惟 $1+s^2$ 的导数留下，反射 $P'(1-B)=P'(B)$ 给另一点。

按顺序 $0,\beta_-,\beta_+,\eta_-,\eta_+$，原 P3 的右端（除去同一 $\chi$）严格为
$$
 \boldsymbol y=(2D(1),\ 8D(3),\ -10D(-3),\
                         (-3i-1)D(i),\ (3i-1)D(-i)).             \tag{6}
$$
这是 $W(\beta)^p$；用 $D(s)(3s-1)^p=W(b(1/s))$ 检查，$\eta_-$ 条须读 $W(\eta_+)$，$\eta_+$ 条须读 $W(\eta_-)$。所以最后两槽是在 $\mathbf F_{p^2}$ 内真正共轭的一对，将它们视为基域上的一实一虚两行。

为给直接使用的无根判据，仍在 $X=1-B$ 坐标取原有限截断。令 $A_0=[A_1^2/(BP^3)]_{X<k},\ A_\rho=X^k,\ A_\sigma=X^{k+1}$。对三个标号 $i=0,\rho,\sigma$ 置
$$
 M_i=[B^aP A_i]_{X\le a},\quad C_i=[X^a]B^n M_i,\quad
 (\boldsymbol v_i)_\beta=M_i(\beta)/(1-\beta)^a
 \quad(\beta=0,\beta_\pm,\eta_\pm).
$$
因此原 $A=r/A_1=A_0+\rho A_\rho+\sigma A_\sigma$ 自动保留固定前缀与准确的截断可整除要求；左列均仅须低于 $p$ 的 Jacobi 系数 $P(1-X)/A_1=\sum_{h=0}^N(-N)_h^2X^h/((a+1)_hh!)$。原 P2 恰是 $C_0+\rho C_\rho+\sigma C_\sigma=0$。$(C_\rho,C_\sigma)\ne(0,0)$ 因两者是 $[X^k],[X^{k-1}]$ 的 $B^{2a-1}P$，至这两槽与 R1447(P13) 的 $B^{-1/3}P$ 相同，那里已给向下递推至非零常项的证明。令 $\mathbf F_p^5$ 代表上述五槽在基域的坐标，最后一对取在基 $1,i$ 上的两个分量。任选一个基域解 $(\rho_*,\sigma_*)$ 满足 P2，设
$$
 \boldsymbol v=\boldsymbol v_0+\rho_*\boldsymbol v_\rho+
                      \sigma_*\boldsymbol v_\sigma,\qquad
 \boldsymbol h=C_\sigma\boldsymbol v_\rho-C_\rho\boldsymbol v_\sigma .
$$
则 P2 与**这五个原 P3 节点**有公共合法解，当且仅当在
$\mathbf F_p^5/\langle\boldsymbol h\rangle$ 中，
$\bar{\boldsymbol v},\bar{\boldsymbol y}$ 同为零，或均非零且成比例。这由剩余等式 $\boldsymbol v+t\boldsymbol h=\chi\boldsymbol y,\ \chi\ne0$ 直接给出，亦涵盖 $\boldsymbol h=0$。特别任一 $\boldsymbol v,\boldsymbol h,\boldsymbol y$ 的三阶非零子式都足以排除原完整条件。这是对同一原 $M,\chi$ 的有限子系统，和 R1489 的两个全 SS Gaussian 行不同。没有证明这些子式对每个 $p$ 至少一个非零。

**来源。** R1376、R1447、R1486、R1500、R1504、R1525。这里给出原三同源平方的全短二项式积分及其原五节点判据；固定 CM 判别式本身不作新增结论。

