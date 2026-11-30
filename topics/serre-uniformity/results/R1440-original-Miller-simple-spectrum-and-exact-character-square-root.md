# R1440　原三挠 Miller 值锁定的完整简单谱、对称相似核与三个偶字符的六次关系

2026-11-30。会话 Astra-serre-24b8836b-20261126；o1_theta_resume。**已证明下列原算子恒等式；两指定低读数不能同零仍 OPEN。**

沿用[中段来源札记](../notes/2026-11-30-original-Miller-middle-interpolation-and-nilpotent-binomial-block.md)。$p=6k-1=2m+1>37$，$m=3k-1,N=k-1$，$E:V^2=U^3+v^2$，$v^2=-108,\ v^p=-v$，$t^3=v^2,\ t\in\mathbf F_p^\times$。记 $u=U(T_E)/t,\ w=U(R)/t,\ Y=V/v$。以下 $T$ 是压缩乘法算子，$T_E$ 才是源点。$K$ 为几何系数域，$\langle f,g\rangle=\beta(fg)$ 是双线性型。

## 1. 中段的余下一行与实际三挠谱

札记的 $P(u,w)$ 是 $t^{-m-1}J_{\rm old}$ 的偶偶分量，$J_{\rm old}=(U(T_E)^p-U(R))K_{\rm Miller}(T_E,R)$。$P$ 对称且双首一。按 $u$ 次数模三取札记 (6) 的各列，即 $h_0=(p_0,\ldots,p_{k-1})^{\mathsf t}$、$x=(p_1,\ldots,p_k)^{\mathsf t}$、$p_k=1$（$p_j$ 是 $u^{3j}$ 项）。其余两列为 $p^{(1)},p^{(2)}$。回忆
$$
 A_{ij}=\binom m{k+i-j},\quad B_{ij}=\binom m{k-1+i-j},\quad C_{ij}=\binom m{j-i},\quad d_i=\binom mi,\quad 0\le i,j<k.
$$
越界取零。$A,B,C$ 都可逆。$S$ 左移并在末行补零，$e_*=e_{k-1}$。置
$$
 g=A^{-1}d,\quad x_*=e_*-Sg,\quad L=e_0^{\mathsf t}CA^{-1}C,\quad
 M=B^{-1}C B^{-1}C A^{-1}C.
$$
原幂零块 $\mathcal N=SA^{-1}C B^{-1}C A^{-1}C$ 满足
$$
 B=A S^{\mathsf t}+d e_*^{\mathsf t},\qquad
 \mathcal N=(I-x_*e_*^{\mathsf t})M.
\tag{1}
$$
第一式逐列核，第二式用 $S A^{-1}B=I-x_*e_*^{\mathsf t}$。$e_0^{\mathsf t} A^{-1}B=g_0 e_*^{\mathsf t}$ 给 $g_0\ne0$、$e_*^{\mathsf t} B^{-1}=g_0^{-1}e_0^{\mathsf t}A^{-1}$。札记 (6)–(7) 给 $x=(I+w^3\mathcal N)^{-1}x_*$，$h_0=-g-w^3 A^{-1}C B^{-1}C A^{-1}C x$。取 $h_0$ 首行，$p_0=P(0,w)$；对 (1) 用秩一扰动行列式及 $\det(I+w^3\mathcal N)=1$，得
$$
 \det(I+w^3M)=1+w^3e_*^{\mathsf t}Mx=-p_0/g_0,\qquad
 (I+w^3M)x=x_*\,\det(I+w^3M).
\tag{2}
$$

在 R1061.10–13 的 $R=-Q$，$U^m K_{\rm Miller}(T_E,-Q)=((Y+1)/(Y-1))^k$。$p-m=m+1=3k$，故 $t^{-m-1}J_{\rm old}(T_E,-Q)=u^{3k}((Y+1)/(Y-1))^k=(Y+1)^{2k}$。取偶部并用对称性：
$$
 p_0=P(w,0)=\tfrac12\big\{(\sqrt{1+w^3}+1)^{2k}+(\sqrt{1+w^3}-1)^{2k}\big\},\qquad p_{00}:=P(0,0)=2^{2k-1}=-g_0 .
$$
用 $4z=y+y^{-1}-2$ 定义首一 Chebyshev 多项式
$$ \pi_k(z)=4^{-k}(y^k+y^{-k}),\qquad \pi_*:=\pi_k(0)=2/4^k . $$
因 $t^{2m}=1$ 且原 $U^m$ 已消去，此处没有立方相位。$p_{00}\pi_*=(2^{2k-1})(2/4^k)=1$。在 (2) 置 $w^3=1/z$ 再乘 $z^k$，$\sqrt{1+z}+\sqrt z$ 与 $\sqrt{1+z}-\sqrt z$ 互逆，其平方为 $y^{\pm1}$。故
$$ \det(zI+M)=\pi_k(z). \tag{3} $$
$y^{2k}=-1$ 在 $p\nmid4k$ 时给 $2k$ 个不同根，均非 $\pm1$，取逆两两配对，故 (3) 的 $k$ 个根全简单非零。

## 2. 三个 Hankel 型和两条原低读数

以 $R_k$ 表示 $k$ 个坐标的反序，把列 $R_k x$ 按升幂识别为 $W=K[z]_{\le N}$。定义 $\beta(f)=\operatorname{CT}_y f((y+y^{-1}-2)/4)$。对于 $0\le i<p$，$\beta(z^i)=(-1)^i\binom{2i}{i}/4^i=\binom mi$ 于 $K$；$m<i<p$ 时两端同零。$H_B=BR_k,\ H_A=AR_k,\ H_C=CR_k$ 在单项基上的矩分别是
$$ \beta(z^j),\qquad \beta(z^{j+1}),\qquad \binom m{N-j}=\binom m{2k+j}=\beta(z^{2k+j}),\quad 0\le j\le2N . $$
这里 $2k+2N<p$。$W$ 是偶 Laurent 次数 $\le N$ 的全空间，$\beta$ 的正交投影 $\operatorname{pr}$ 保留 $|j|<k$ 的项。于是
$$ T=\operatorname{pr}\,z=H_B^{-1}H_A,\qquad J=\operatorname{pr}\,z^{2k}=H_B^{-1}H_C,\qquad M_W:=R_k M R_k=J^2T^{-1}J. \tag{4} $$
$T,J$ 对 $\beta$ 自伴可逆。$\pi_k$ 与 $W$ 正交，故 $T$ 是商 $K[z]/(\pi_k)$ 的乘 $z$。置 $d_k=(y^k+y^{-k})/2=\pi_k(z)/\pi_*$。记 $b=R_k x_*$。反序 $S A^{-1}B=I-x_*e_*^{\mathsf t}$，即 $S^{\mathsf t}T^{-1}=I-b\,\mathrm{ev}_0$。$S^{\mathsf t}$ 是单项基的截断升移。作用于 $T e_N=z^k-\pi_k(z)$ 后，左端 $S^{\mathsf t}e_N=0$，故
$$ b=(\pi_k-z^k)/\pi_*,\qquad j_\partial:=Jb=\operatorname{pr}(z^{2k}d_k). $$
最后一步用 $z^{3k}=4^{-3k}y^{-3k}(y-1)^{p+1}$ 的四个频率全在 $W$ 外，即 $|j|=3k,3k-1$。

置 $f=T^{-1}J1,\ h=T^{-1}j_\partial$。札记的 $Lx_*=\langle J1,h\rangle$：$L=e_0^{\mathsf t}C A^{-1}C$ 反序为 $1^{\mathsf t} H_C H_A^{-1}H_C$，即 $\beta$ 下 $JT^{-1}J$ 的常源行。同理 $LMx_*=\langle f,J^3 h\rangle$。由 (2) 的一次项，$e_*^{\mathsf t}Mx_*=\operatorname{tr}M=k/2$；(3) 的根关于 $-1/2$ 对称，来自 $y\mapsto-y$。所以
$$ \boxed{\ e=2v t^{m-1}\langle J1,h\rangle,\qquad
 \delta^2K_4+14ve=96v^4 t^{m-4}\langle f,J^3 h\rangle. \ } \tag{5} $$
确实札记 (8) 与 R1061.74 给 $10ve+\delta^2K_4=96v^4 t^{m-4}L\mathcal N x_*$。从 (1) 用 $L\mathcal N x_*=LMx_*-(k/2)Lx_*$，且 $24k v^3/t^3=24kv=4v$。

若 $b_j=[y^j]z^{2k-1}$，上述两向量的中央系数为
$$ f_j=b_j-b_k,\qquad h_j=(b_{j-k}+b_{j+k}-b_0)/2,\qquad |j|<k . $$
$T$ 是补 $f_{\pm k}=h_{\pm k}=0$ 的二阶差分 $(E+E^{-1}-2)/4$；减去各自的 $k$ 项不改变差分，$b_{2k}=0$，两式即从已知 $Tf,Th$ 唯一解出。

## 3. 对称相似器与完整边界项

取 $P_0(s,r)$ 为 $P(u,w)$ 中两个指数均被三整除的部分，变量 $s=u^3,\ r=w^3$。事实上 $[u^{3i}]P$ 只含 $w^{3j}$，也可从 (6) 的 $h_0$ 和 $x$ 只依 $w^3$ 直接看出。$P_0$ 双首一且对称。置
$$ \mathscr K(z,\sigma)=(z\sigma)^kP_0(1/z,1/\sigma)-p_{00}\pi_k(z)\pi_k(\sigma). \tag{6} $$
在 $z^k$ 的系数为 $\sigma^kP_0(0,1/\sigma)-p_{00}\pi_k(\sigma)=0$，由 (2)–(3)；另一轴同。故两个次数均 $<k$，且 $\mathscr K(z,0)=z^k-\pi_k(z)=-\pi_* b(z)$。定义
$$ H f(z)=\beta_\sigma\big(\mathscr K(z,\sigma) f(\sigma)\big). $$
对称性给 $H$ 对 $\beta$ 自伴。对每个 $\pi_k(\sigma)=0$，(6) 为 $\sigma^k R_kx$ 对应的多项式，此处 $w^3=1/\sigma$，$p_0=0$，而 $p_k=1$。故它非零，(2) 给 $M_W\mathscr K(\,\cdot\,,\sigma)=-\sigma\mathscr K(\,\cdot\,,\sigma)$。次数 $<2k$ 的多项式的 $\beta$ 等于对 $y^{2k}=-1$ 的平均（除常数外无 $2k$ 倍频），即对 $\pi_k(\sigma)=0$ 每根取 $1/k$ 权。于是 $H$ 将每个 Lagrange 特征多项式送到 $\mathscr K(\,\cdot\,,\sigma)/k$。各特征值互异，故 $H$ 可逆且
$$                  M_W H=-H T .\tag{7} $$

在三个原偶字符上统一记
$$
 \Phi(u^a s^N f(1/s))=u^{a'}s^N (F_a f)(1/s),\qquad a=0,1,2,\quad a'\equiv-a\bmod3,\quad0\le a'\le2 .
$$
这些各是 $L((p-1)O)$ 的整个偶 $\mu_3$ 字符块，由偶单项式 $u^{3i+a}$、$0\le i<k$ 给出。坐标 $1/s$ 的反序是双向线性同构。R1061.59–64 在实际偶部给 $F_0^2=I$、$F_2F_1=F_1F_2=I$。

现在实际确定 $F_0$。原 R1061.81、83 的最高 Cartier 型在 $s^i,s^j$ 上为 $(v^2)^{-k}\binom m{i+j-k}$（负下标取零），因为 $(U/t)^{3i}=U^{3i}/(v^2)^i$。张量 (1)（见来源札记）的外标量 $t^{m+1}=(v^2)^k$ 消去它。奇分量及非零模三类在此不贡献。因此对 $0\le i<k$，用 $r=w^3$ 记输出变量，
$$ \Phi(s^i)=\sum_{j=0}^k\binom m{i+j-k}\,[s^j]P_0(s,r). $$
最高可能下标 $\le k-1<p$，二项式 $\binom{-1/2}{i+j-k}$ 确可换成 $\binom m{i+j-k}$。取 $i=N-l,\,0\le l<k$，代 $r=1/z$，还原 $zF_0(z^l)=z^k\Phi(s^{N-l})$。若以 $\sigma^{k-j}$ 读 (6) 中的第 $j$ 项，上式权正是 $\binom m{N-l-(k-j)}$，故在 $W$ 上的收缩是 $H_C$，即 $H J$。对减去的最高项，权收缩为 $p_{00}\pi_k(z)[\sigma^N](1+\sigma)^m\pi_k(\sigma)\sigma^l$。相同矩比较对最高 $\sigma^k$ 项也成立（两边同零）；$p_{00}\pi_*=1$。逐列得到完整式
$$ z F_0 f= H J f+\pi_k(z)\langle j_\partial,f\rangle,\qquad T F_0=H J .\tag{8} $$
这里第二式取正交投影；第一式保留最高次的原边界。

$F_0^2=I$ 给 $(HJ)T^{-1}(HJ)=T$。取 $\beta$ 伴随，$(JH)T^{-1}(JH)=T$，故 $T^{-1}JH=(JH)^{-1}T$。在 (7) 代入 $M_W=J^2T^{-1}J$，约去可逆的 $T$，得 $J^2 H^{-1}J^{-1}=-H$。所以
$$ \boxed{\quad H J H=-J^2,\qquad (T F_0)^2=(HJ)^2=-J^3. \quad} \tag{9} $$

## 4. 原反向 Fourier 块的全部尺度

保留 R1308.6、R1309.1–5 的完整 $2N+1$ 维矩阵 $M_{\rm old}$、上三角 $T_{\rm old}$、反序 $R_{\rm old}$、$D_b=\operatorname{diag}(3i+2)$、$c_0=4v^2/\delta^3$。记 $a_0=[y^0]z^{2k}=4^{-2k}\binom{4k}{2k}\ne0$，此 $a_0$ 只为中央二项式。在完整 Laurent 窗 $-N,\ldots,N$ 上，卷积矩阵元 $a_{i-j}=[y^{i-j}]z^{2k}$。因 $2k=1/3\bmod p$，$a_h/a_0=(-2k)_{|h|}/(1+2k)_{|h|}$。R1309.1 的对角是 $1$，上方系数为这一比值的两倍；故 $J_{\rm all}=(a_0/2)(T_{\rm old}+T_{\rm old}^{\mathsf t})$，其偶限制才是 (4) 的 $J$。R1309.3–4 在同一相对模型给
$$
 M_{\rm old}D_b^{-1}M_{\rm old}=c_0 T_{\rm old}^{-\mathsf t}R_{\rm old},\qquad
 I+T_{\rm old}^{-\mathsf t}T_{\rm old}=-M_{\rm old}D_b^{-1}M_{\rm old}^{-1}.
$$
在 $J_{\rm all}$ 中提出左因子 $T_{\rm old}^{\mathsf t}$ 并取逆即得
$$ J_{\rm all}^{-1}=-2M_{\rm old}^2R_{\rm old}/(a_0c_0). $$
这一步没有取特征值的平方根。

为付两个角色的标量，取 R1308 的 $y=(V+v)/(V-v)$，于是 $z=(y+y^{-1}-2)/4=v^2/U^3=1/s$。R1308 的 $f_n=U^m y^{N-n}$，$g_n=U^{m-1} y^{N-n}$，并有 $\Phi f_n=\delta\sum_i(M_{\rm old})_{ni}g_{2N-i}$。原额外源 $f_\infty=2\gamma(V+v)^{2k-1}$（$\gamma^3=-v/4$）并非上述三类偶块中的新坐标，本篇使用的整块及其外因子正是已含该源校准的 R1308.6。相对系数不施 Frobenius。偶 Laurent 系数上反序为一，$M_{\rm old}$ 对称，且把 $U^m$ 换为 $u^m$、$U^{m-1}$ 换为 $u^{m-1}$ 只余 $t^{-1}$，所以
$$
 F_2=(\delta/t)M_{\rm old}|_{\rm even},\qquad F_1=F_2^{-1},\qquad
 J=\chi F_2^{-2},\qquad \chi=-2a_0t/\delta.
\tag{10}
$$
其中 $\chi=-(a_0c_0/2)(\delta/t)^2$，用了 $v^2=t^3$。(5)、(9)、(10) 把同一原第四读数接到
$$ (T F_0)^2=-\chi^3 F_2^{-6}. $$
以下用另两个原字符的混合 Cartier 型锁定 $H$ 本身。

## 5. 两个混合 Cartier 型锁定三个算子的全部符号

对 $a=0,1,2$，写 $I_a(f)=u^a s^N f(1/s)$，仍用 (8) 的 $F_a$。为免与矩阵 $A,B$ 混淆，此节用 $A_{\rm car},B_{\rm car}$ 记 R1061.79 的一次、常数两项，亦即
$$
 C_{\rm rel}(L\omega)/\omega'= A_{\rm car}(L)\, U'+B_{\rm car}(L)
$$
在原有界乘积上所定义的两个系数。对单项 $L=u^j$，以 $1/V=v^{p-1}(1+u^3)^m/V^p$、$U=t u$、$v^{p-1}=-1$ 直接读出
$$
 B_{\rm car}(u^j)=-[u^{p-1-j}](1+u^3)^m,\qquad
 A_{\rm car}(u^j)=-t^{-1}[u^{2p-1-j}](1+u^3)^m .
\tag{11}
$$
$A_{\rm car}$ 的额外 $t^{-1}$ 来自目标坐标 $U'=t u'$；所有外部系数保留。R1061.84 的真实混合型是 $B_{\rm car}(a\,\Phi c)=-A_{\rm car}(c\,U\Phi a)$。

先取 $a=I_1(f),c=I_0(g)$。在两个多项式自变量的单项度数之和 $h=i+j$ 上，左端读 $u s^{2N}z^h$ 的常数槽，由 (11) 给 $-\binom m{1+h}$。右端 $c\,U\Phi a$ 读 $t s^{2N+1}z^h$ 的一次槽，给 $-\binom m{2k+h}$。这里及下式的 $z=1/s$；$t$ 与 (11) 的 $t^{-1}$ 精确消去。因此
$$ -\langle T f,F_0g\rangle=\langle Jg,F_1 f\rangle,\qquad T F_0=-F_1^\dagger J . $$
再取 $a=I_2(f),c=I_1(g)$。左端读 $u^4 s^{2N}z^h$ 的常数槽，给 $-\binom m h$；右端仍是 $t s^{2N+1}z^h$ 的一次槽。因此
$$ -\langle f,F_1g\rangle=\langle Jg,F_2f\rangle . $$
$\beta$ 在偶 Laurent 坐标正是恒等卷积配对的限制，(10) 的 $M_{\rm old}$ 对称并保偶部。所以 $F_2^\dagger=F_2$，亦有 $F_1^\dagger=F_1$。与 (8) 比较，用 $J$ 可逆，所付的精确符号为
$$
 \boxed{H=-F_1,\qquad F_1=-JF_2,\qquad F_1^2=-J,\qquad T F_0=F_1^3.}
\tag{12}
$$
从而 $F_2^2=-J^{-1}$，且在 (10) 原标量中 $\chi=-1$，即 $\delta=2a_0 t$。此处 $H,J$ 可交换是 (11) 两个混合型的结论。

## 6. 原第一外槽及循环输入的唯一归一

$I_0(z^N)=1$、$\Phi1=1$，故 $F_0 z^N=z^N$。由 (12)，$F_1^3 z^N=T z^N=-\pi_* b$；乘 $F_2$ 给 $\pi_* F_2 b=J z^N$. Laurent 中 $z^{2k+N}=z^m=4^{-m}y^{-m}(y-1)^{p-1}$，$4^m=1$，此范围内所有系数为 $1$。因此
$$
 \pi_* F_2 b=r_0,\qquad r_0=\sum_{|i|<k}y^i,\qquad
 \langle j_\partial,F_2 f\rangle=\pi_*^{-1}(J f)(0).
\tag{13}
$$
最后一步用了 $F_2J=JF_2$ 和 $\langle r_0,g\rangle=g(0)$（$y=1$ 给 $z=0$）。取 $f=1$，$v_*=F_2 1$ 是原 $u^m$ 的目标列。$j_\partial=\operatorname{pr}(z^{2k}d_k)$，$d_k=(y^k+y^{-k})/2$，故
$$
 [y^k]\{z^{2k}v_*\}=\langle j_\partial,v_*\rangle
 =\frac{2(-1)^N}{4^{2k}\pi_*}\binom{4k-1}{3k-1}\ne0 .
\tag{14}
$$
确实 $(J1)(0)=4^{-2k}\sum_{l=k+1}^{3k-1}(-1)^l\binom{4k}{l}$，应用 Pascal 望远镜式后两端分别是同一个单位的一份。$4k-1<p$。此式精确读 $z^{2k}v_*$ 的第一个截窗外系数。

又因 $T$ 为模 $\pi_k$ 的乘 $z$，$b\equiv-z^k/\pi_*$ 给 $b=-T^k1/\pi_*$。$T$ 可逆且 $1,T1,\ldots,T^{k-1}1$ 是单项基，故 $b$ 对 $T$ 循环。由 $T F_0=F_1^3,\ F_0^2=1$ 有 $F_1^3 T^{-1}F_1^3=T$，于是
$$ F_2 T F_2=J T^{-1}J,\qquad \mathsf A:=F_2 T F_2^{-1}=-J T^{-1}J^2. $$
(13) 和循环性给出全部输入的唯一原归一：
$$
 F_2 f=-f(\mathsf A)\mathsf A^{-k}J z^N,\qquad
 v_*=(-1)^{k+1}(J^{-2}T J^{-1})^k J z^N.
\tag{15}
$$
这是由 $f=f(T)1$、$F_2 1=-\mathsf A^{-k}J z^N$ 逐式得出，无须在单特征线上另择平方根。

为明确所用平方在原单项基上的每个元素，置 $P_c=J^{-1}=H_C^{-1}H_B$。固定列 $0\le r<k$，置 $a=2k-r$。由 $H_C P_c=H_B$ 的逐行卷积，
$$
 \sum_{i<k}(P_c)_{ir}x^i\equiv (1+x)^{-m}Y_r(x)\pmod{x^k},\quad
 Y_r(x)=\sum_{i\ge0}\binom m{a+i}x^i .
$$
因 $m-a=N+r$，第 $N-i$ 行准确给左边卷积的 $x^i$ 系数。相邻二项式恒等式给 $x(1+x)Y_r'+\{a-(m-a)x\}Y_r=a\binom ma$。故对 $P_r=(1+x)^{-m}Y_r$ 有
$$
 (x\partial_x+a)P_r=a\binom ma (1+x)^{-m-1},\qquad
 (F_2^2)_{ir}=-\frac{m\binom mi\binom{m-1}{2k-r-1}}{2k+i-r}.
\tag{16}
$$
最后用 $-m-1\equiv m\bmod p$ 且 $i<k<p$。全部分母在 $k+1,\ldots,3k-1$；各行列因子也全是单位。Cauchy 行列式中不同所选行、不同所选列之差都非零，所以 (16) 的每个方子式都是单位。

(5) 的两条原指定读数仍各有具体配对。(14) 位于截窗外，其单位性与 R1137 的原首 Padé 误差同源，不另作独立障碍；(16) 是原算子的平方，两式均未证明 (5) 不能同时为零。全文为纸面证明。
