# R1535　真实第四 Pearson 强迫的整数格伴随、少一节点的全读数及正 Cartier 块中的双输入

2026-11-30。**已证明：完整第四强迫的整数格伴随与两条原正块输入；未排共同零。**

设 $p=6k-1\equiv11\bmod12,\ p>37,\ N=k-1,\ a=2k,\ n=2k-1,\ c=1/3,\ X=1-B$。在底域 $k=1/6,\ a=c$。承 R1533，$s_j=j+1/2,\ y_j=j(j+1),\ P_i^b(s)=(b+s)_i(b-s)_i$。$G,H$、$A_G=G(c)$、$g=\mathcal UG,\ u=\mathcal UH$、$Z_w,v_N$ 保持原文归一。将原 R1533.6 的 $G(s)u(s)$ 在 $s_j^2$ 上的次数 $\le N$ 插值记作 $W(s^2)$。将旧变量 $y=s^2-1/4$ 平移到 $s^2$ 不改变最高系数。于是
$$
 \mathcal L_o(H)=\frac{v_Nn!}{A_GZ_w}[Y^N]W(Y).
 \tag{1}
$$
同一 $v(s^2)$ 插值 $v_j$，$e=0$ 等价于 $\deg v<N$。在 $e=0$ 下，原 $K_4=0$ 等价于 (1) 为零。首、次原归一乘子详 R1352、R1533 首段。

## 一、全强迫的实际中格行

对任意多项式 $D$ 定义
$$
 (\mathcal E D)(t^2)=(t+k)^2(t+c)D((t+1/2)^2)
                    -(t-k)^2(t-c)D((t-1/2)^2).
$$
它由偶性确为 $t^2$ 多项式。令
$$
 \begin{split}
 \Pi(Y)&=\prod_{j=1}^{N}(Y-j^2),\\
 G_m(t^2)&=\tfrac12\{(t+k)(t+c)G(t+1/2)+(t-k)(t-c)G(t-1/2)\},\\
 \Phi(t^2)&=\sum_{i=0}^{N-1}\frac{F'_i}{N-i}P_i^{5/6}(t),
 \qquad F'_i=\frac{2k(1+k)_i^2}{(1-k)_i(3/2)_i}\,f_i,\qquad
 f_i=\frac{\sum_{r=i+1}^N(5/6)_r(2/3)_r/[(4/3)_r(7/6)_r(2r+1)]}
             {8A_G\,i!(5/3)_i}.
 \end{split}
$$
$F'_i$ 是 R1533.8 指定源的系数，未换齐次解。对整个 $t=1,\ldots,N$ 有
$$
             (\mathcal EW)(t^2)=-2G_m(t^2)\Phi(t^2).
 \tag{2}
$$
为逐项验证，置 $t=j+1,\ r=N-j$，并写 $g_j=g(s_j)$。R1533.5 的两个相邻比直接给
$$
 \frac{g_{j+1}}{g_j}=\frac{t-k}{t+k},\qquad
 \frac{G(s_{j+1})}{G(s_j)}=\frac{(t-k)(t-c)}{(t+k)(t+c)} .
$$
所有中格上的除数单位。因此 $G_m(t^2)$ 在该格恰等于 $(t-k)(t-c)G(t-1/2)$。作为整式，左右两项的**差**精确为
$$
 (t+k)(t+c)G(t+1/2)-(t-k)(t-c)G(t-1/2)
        =n\,[s^{2N}]G(s)\;t\Pi(t^2).
 \tag{3}
$$
左边为奇多项式，已在 $0,\pm1,\ldots,\pm N$ 消失；最高可能项 $t^{2N+1}$ 的系数为 $(2N+2k+2c)[s^{2N}]G=n[s^{2N}]G$。特别在未收入中格的 $t=k$ 可从 (3) 确定 $G(k+1/2)$ 的单位值，不能将 (2) 延至该点。

R1533.9 的通量右边对每个原 Newton 分量有
$$
 \sum_{l=0}^{j}(2l+1)g_lP_i^c(s_l)
  =(j+1)g_j\,\frac{N-j-i}{N-i}P_i^c(s_j),\qquad 0\le i<N.
 \tag{4}
$$
$j=0$ 直接成立。在第 $j$ 行减第 $j-1$ 行，可用
$P_i^c(s_j)=(j-N)_i(-k-j)_i$ 及 $g_{j-1}/g_j=-(k+j)/(N-j+1)$ 消去相邻阶乘。具体地，令 $r=N-j$，对 $i\le r$ 有
$g_{j-1}P_i^c(s_{j-1})/(g_jP_i^c(s_j))=-(k+j-i)/(r+1-i)$；
第 $j-1$ 行的乘子正含 $r+1-i$，于是相减的系数为
$((j+1)(r-i)+j(k+j-i))/(N-i)=2j+1$。在 $i=r+1$ 时第 $j-1$ 行的乘子为零、第 $j$ 行的 $P_i^c$ 为零；$i>r+1$ 时二者均零。未在末零处约除。把 (4) 代 R1533.9，通量分母是 $(N-j)^2(j+1)g_j^2/2$。$\mathcal E W$ 在 $t=j+1$ 恰为 $(t-k)^2(t-c)G(s_j)g_j\Delta(u/g)_j$。此处 $(t-k)^2=r^2$，且
$(r-i)P_i^c(s_j)=-(t-k)P_i^{5/6}(t)$，故得 (2)。在 $t=0$ 则实际为 $(\mathcal E W)(0)=W(1/4)/54$，不按 (2) 替换。

## 二、严格少一个节点的伴随及末端补偿

对 $Y=t^2$ 的 $\deg\le N+1$ 多项式定义线性泛函
$$
 \mathfrak W(P_i^k)=\frac{(k)_i(2k)_i(3k)_i}{(4k)_i}.
$$
这些分母的整数代表至多 $5k-1<p$。对 $\deg D\le N$ 有 $\mathfrak W(\mathcal E D)=0$，因为逐因式相乘给
$$
 \mathcal E(P_i^{2/3})
   =2(i+k)(i+2k)(i+3k)P_i^k-2(i+4k)P_{i+1}^k .
 \tag{5}
$$
例如 $P_i^{2/3}(t+1/2)=(k+t+i)P_i^k(t)/(k+t)$，另一式以 $t\mapsto-t$ 得；剩下偶二次因子再以 $P_{i+1}^k/P_i^k=(i+k)^2-t^2$ 展开。以上为多项式恒等。对任意 $i\le N+1$ 还有
$$
 \mathfrak W(P_i^0)=\frac{(k)_i^2(a)_i}{(4k)_i},\qquad
 \mathfrak W(P_i^1)=(i!)^2\sum_{j=0}^i z_j,\quad
 z_j=\frac{(k)_j^2(a)_j}{(4k)_j(j!)^2}.
 \tag{6}
$$
第一式用 Newton 换基
$P_i^0=\sum_{j=0}^i\binom ij(-k)_{i-j}(k+j)_{i-j}P_j^k$（以基递推归纳即得）。取 $\mathfrak W$ 后，以一般参数先提出 $(k)_i(-k)_i$，余下终止 Saalschütz 和的上下参数为 $-i,2k,3k;\,4k,1+k-i$。原和等于 $(k)_i^2(2k)_i/(4k)_i$；先作有理恒等再特化；实际 $i\le k$ 时 $(-k)_i$ 及 $(1+k-i)_i$ 本身均为单位。第二式由 $P_j^0=-t^2P_{j-1}^1$、$P_j^1=(j^2-t^2)P_{j-1}^1$ 望远镜。

在 $e=0$，R1533.11 的原密度给 $\mathcal Ev=(-1)^N\Pi/(54(N!)^2)$。所以 $\mathfrak W(\Pi)=0$，亦即 $\sum_{j=0}^N z_j=0$。反推也成立：对一般 $\deg v\le N$，其 $\mathcal Ev$ 在 $1,\ldots,N$ 为零，故可写 $(b+c_1Y)\Pi$，其中 $c_1=2(N+4k)[Y^N]v$。若 $\mathfrak W(\Pi)=0$，则
$$
        \mathfrak W(Y\Pi)=(-1)^{N+1}(k!)^2 z_k\ne0                      \tag{7}
$$
由 $\Pi(Y)=(-1)^NP_N^1(t)$、$Y\Pi=k^2\Pi-(-1)^NP_{N+1}^1$ 和 (6) 的相邻两总和得。
将 (7) 用在 $\mathfrak W(\mathcal E v)=0$ 迫 $c_1=0$；$N+4k=5k-1\ne0$，故 $e=0$。这个独立端点保留 $z_k$ 全部因子，且不要求 $\sum_{j=0}^N z_j$ 本身为单位。

真实 $\mathcal E W+2\operatorname{rem}_\Pi(G_m\Phi)$ 在全 $N$ 点上为零，次数最多 $N+1$，故等于 $(b_2+2(N+4k)[Y^N]W\,Y)\Pi$。这里 $b_2$ 由完整 $t=0$ 行和余式的值给定；在 $e=0$ 取 $\mathfrak W$ 时仅因 $\mathfrak W(\Pi)=0$ 失去其贡献。于是
$$
 \boxed{\quad \mathfrak W(\operatorname{rem}_\Pi(G_m\Phi))
   =(N+4k)(-1)^{N+1}(k!)^2 z_k\,
       \frac{A_G Z_w}{v_N n!}\,\mathcal L_o(H).\quad}               \tag{8}
$$
(8) 的整值只用 $N$ 个整数平方，保实际 $F'_i$ 的完整右尾。在原 $e=0$ 下它读出真实第四行；(7) 的非零只校准该读数的乘子。

## 三、两条原 Jacobi 测试在同一正块的实际输入

用 R1530、R1532 原 $H T_1=J_n,\ HT_2=Z$、$\bar T_i(X)=X^{n-1}T_i(1/X)$。置
$$
 I_i(X)=\int_0^X t^k(1-t)^aP(1-t)\bar T_i(t)\,dt,\qquad
 H_i(X)=a B^{-2a}I_i(X).
$$
所有积分幂次至多 $p-2$；$\deg I_i=4k+\deg\bar T_i\le p-1$，因首项不零且其分母是 $<p$ 的整数。R1532.1 反序的原积分和 $P(1-t)=-P(t)$ 给 $I_i(1)=\langle J_N,T_i\rangle$。在 $X=0$ 有 $X^{k+1}\mid I_i$；任一原读数为零时，还准确有 $B^{a+1}\mid I_i$（此指整除，端零可更高）。理由是其导数在该点有 $a$ 阶零，且所有积分槽均低于 $p$。这样 $H_i$ 在 $B=0$ 原本至多 $2a$ 的极界降为 $a-1$；两种情况均保 $\infty$ 极界 $\deg\bar T_i$。这两个真实端与两个原 $\langle J_N,T_i\rangle$ 各自相配。

保 R1517/19 实候选 $A,M=\mathcal DE$，$\mathcal D=1-(BX/a)\partial_X$，$\deg E\le n$。对 $[X^a]$ 配对的伴随为 $\mathcal D^\top H=XB^a\partial_X(H/B^n)/a$；对单项式逐槽验证，亦可形式留数分部。因为 $-2a-n=-p$，全局精确有
$$
 \mathcal D^\top H_i=X^{k+1}B^{-n}P\bar T_i,\qquad
 [X^a]M H_i=-A_1\langle J_N,T_i\rangle/e_0,\qquad e_0=-3/A_1.
 \tag{9}
$$
导数中 $H_i/B^n=a B^{-p}I_i$；不得全局把 $B^{-p}$ 改成一。第二式用真实前缀 $PE/(A_1B^n)=C(X)+O(X^k)$（R1519.3），及 $a-k-1=N$。

取 $D_i=a[B^{1-2a}P I_i/X^{k+1}]_{X\le N}$，按 $B$ 线上原全部标记做通常多项式除法
$$
             X^{k+1}D_i=V_i+BP L_i,\qquad \deg V_i\le N,\quad\deg L_i\le k .
$$
左边是 $[BP H_i]_{X\le a}$，故在原 P3 的**额外**假设下，R1517.3 给
$$
       -A_1\langle J_N,T_i\rangle/e_0=\chi\,d(V_i)+[X^a]M L_i,
       \qquad \chi=\Lambda/A_1^2\ne0 .                             \tag{10}
$$
的确 $[X^a]M V_i/(BP)=[X^a]B^n A V_i$；在 $X=0$ 分母 $BP$ 为单位。$V_i$ 在标记 $B=0$ 亦按该除法取值，不是仅在 $P$ 根插值。右边保留整个商 $L_i$。

这两条 $V_i$ 在**同一个**原正块线性独立。从 $[\bar T_i]_{\le N}$ 到 $D_i$ 的三角变换对角为 $aA_1^2/(k+1+j)$，在 $j=0,\ldots,N$ 全为单位；从 $D_i$ 到 $V_i$ 则是在 $\mathbf F_p[B]/(BP)$ 乘单位 $X^{k+1}$ 后取唯一低代表。R1532.2 的反序 $H$ 对角为 $4(j+1/2)(j+1)$。令 $Z^\vee=X^n Z(1/X)$，R1530 原 $RZ=S$ 反序后是
$$
 4\{\theta^2-X(n-\theta)^2\}Z^\vee=c_S X^{n-N}\sum_{i=0}^N
                     (a)_i X^{-i}/i!,\qquad c_S=a N!(a-1)!/(a+N)! .
$$
右边首项为 $c_S(a)_N X/N!$，$J_n$ 是同算子的齐次解，且常数一。故 $\bar T_1(0)=1/2$，$\bar T_2-Z^\vee(0)\bar T_1$ 的常数零、一次项为 $c_S(a)_N/(48N!)\ne0$。这以真实两个最低槽支付了上述独立性；(10) 同时有两个一般不消的商项。整个正块 P3、$\Lambda\ne0$ 和 O1 两读数不能同时消失的普遍判定仍未由这两个单位推出。

**来源。** R1370、R1481/83、R1517/19、R1530/32/33。全文纸证。
