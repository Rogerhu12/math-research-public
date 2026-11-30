# R1444　原 Fourier 奇窗的相邻偶窗具有常判别式和唯一整长幂零链

**状态：已证明（原相邻偶窗的完整矩阵恒等式；两指定 jet 及主目标仍 OPEN）。**

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126。全文为纸证。

设 $p=6k-1>37,\ N=k-1,\ m=3k-1,\ a=2k,\ n=a-1=2N+1$，故 $p=3a-1$。在原几何底域上使用相对线性矩阵。原椭圆常数 $v^2=-108,\ t^3=v^2,\ t\in\mathbf F_p^\times$，$\delta$ 是原 $D\Psi$ 的单位。置
$$z=(y+y^{-1}-2)/4,\qquad a_j=[y^j]z^a=(-1)^j4^{-a}\binom{2a}{a+j},\qquad a_0=4^{-a}\binom{2a}{a}\ne0.$$
$a$ 为偶数，越界二项式取零。沿 [R1309.1–9](R1309-original-reverse-Fourier-block-Toeplitz-cosquare-and-Pfaffian-gates.md) 的上三角方向，在 $0,\ldots,n-1$ 的原奇窗记
$$J_{ij}=a_{i-j},\qquad K_{ij}=\operatorname{sgn}(j-i)a_{i-j}.$$
在相邻的 $0,\ldots,n$ 上用完全相同的两式定义 $J_e,K_e$，对角的 $\operatorname{sgn}(0)=0$。本篇证明整多项式
$$\boxed{\det(K_e-\lambda J_e)=a_0^{\,a}.}\tag{1}$$
于是 $K_e^{-1}J_e$ 恰为一个长 $a=2k$ 的幂零块。末节给出原两个指定 jet 在 $K_e^{-1}$ 上的准确坐标。

## 1. 真 Fourier 奇窗与所添的边列

用 $i$ 号坐标表示 Laurent 频率 $i-N$。记 $X=\operatorname{diag}(i-N)$，$R$ 反序。取 [R1440](R1440-original-Miller-simple-spectrum-and-exact-character-square-root.md) 的整 Laurent 算子 $C=(\delta/t)M_{\rm old}$；这是 R1308 的实际对称 Gram，保反序。原相对 $\Phi$ 在奇角色使用的另一个反序因子已包含在 R1308–1309 的源恒等式中。R1309.5 和 R1440.10–12 在此给
$$C^{\mathsf t}=C,\qquad CR=RC,\qquad J^{-1}K=C(6X)C^{-1},
\qquad J=-R C^{-2}.\tag{2}$$
最后一式在整窗保 $R$，只有在偶子空间才可令 $R=1$。因而原奇窗 $J$ 可逆，$K$ 核为 $C e_N$ 一线。

记所添列 $d_i=a_{n-i}$，$0\le i<n$。设
$$h^e_j=(-1)^j\binom n j,\quad 0\le j\le n,\qquad h=(h^e_0,\ldots,h^e_{n-1})^{\mathsf t}.$$
$(J_e h^e)_i=(-1)^i4^{-a}\binom{2a+n}{a+i}=0$，因为 $2a+n=p$ 且 $0<a+i<p$。又 $h^e_n=-1$，故 $Jh=d$。由 $J$ 可逆，$J_e$ 的整个核恰为 $k_{\rm geom}h^e$。更明确，逐格有
$$ (K_e h^e)_i=-\frac{a\,a_0}{a+i}\,h^e_i\ne0\qquad(0\le i\le n).\tag{3}$$
固定 $r=a+i$，令 $w_j=\binom n j\binom{2a}{r-j}$。则
$$ (n-j)(r-j)w_j-(n-j+1)(r-j+1)w_{j-1}=(nr-pj)w_j=nr\,w_j,$$
其中第二乘积等于 $j(2a-r+j)w_j$。所以 $\sum_{j\le i}w_j=(n-i)a w_i/(nr)$，全和为零。$K_e$ 的该行取全和减两倍此前缀再加本项，乘 $(-1)^i4^{-a}$ 后恰为 (3)，化简用 $n+2a=p$。这也包括 $i=n$ 的末格。

## 2. 边列在原简单谱上的每个权

记 $c_j=(y^j+y^{-j})/2,\ s_j=(y^j-y^{-j})/2,\ \pi_* =2/4^k$，
$$r_0=\sum_{|j|<k}y^j,\qquad b=c_k-z^k/\pi_*.$$
R1440.13 给 $C b=r_0/\pi_*$。$y\partial_y$ 对应前述 $X$。直接从二项式窗得到
$$
h(y)=y^{-N}(1-y)^n+y^k=4^N z^N(1-y)+y^k=b+Xb/k .
$$
确实其偶部是 $c_k-2\cdot4^Nz^k=b$，奇部是 $s_k-4^N z^N s_1=Xb/k$。由 (2) 取转置，$C^{-1}XC=-KJ^{-1}/6$。又 $C^{-1}b=-Jr_0/\pi_*$，且 $6k=1$ 于底域。于是
$$q:=C^{-1}h=(K-J)r_0/\pi_*,
\qquad q_i=-\frac{2(-1)^i4^{-a}}{\pi_*}\binom{2a-1}{a+i}
\quad(0\le i<n).\tag{4}$$
第一式的矩阵严格下方为 $-2a_{i-j}$、对角为 $-a_0$、上方为零。第二式使用 $a_0+2\sum_{j=1}^i a_j=2(-1)^i4^{-a}\binom{2a-1}{a+i}$，可从 $i=0$ 和 Pascal 相邻差验证。$a+i\le2a-2<p$，所以每一项确为单位。

由 $d=Jh$、$Cd=-Rq$，(2) 给出整个有理读数
$$
d^{\mathsf t}(K-\lambda J)^{-1}d
=-4^{-a}\sum_{j=1}^{a-1}\frac{W_j}{6(j-k)-\lambda},
\qquad W_j=\binom{2a-1}{j}\binom{2a-1}{a-j}.
\tag{5}
$$
这里从 $i$ 换至 $j=i+1$，谱值 $6(i-N)=6(j-k)$。实际 $q_i q_{n-1-i}$ 的号为正，因为 $n-1=2N$ 偶；其因子 $4^{1-2a}/\pi_*^2=4^{-a}$。原边列的负号来自 $Cd=-Rq$。

## 3. 两端、整行列式和整长幂零

$K_e-\lambda J_e$ 的右上、左下和右下分别为 $(1-\lambda)d,-(1+\lambda)d^{\mathsf t},-\lambda a_0$。在函数域先除以原奇窗行列式，所得 Schur 因子是
$$ -\lambda a_0+(1-\lambda^2)d^{\mathsf t}(K-\lambda J)^{-1}d
  =-4^{-a}(1-\lambda^2)\sum_{j=0}^{a}\frac{W_j}{6(j-k)-\lambda}.\tag{6}$$
两端 $6(0-k)=-1,\ 6(a-k)=1$，$W_0=W_a=\binom{2a-1}{a}=4^a a_0/2$。故两项合起来恰是 $-\lambda a_0$，不是另有一个常数。因 $2a-1\equiv-a$，
$$
\frac{W_{j+1}}{W_j}
=\frac{(2a-1-j)(a-j)}{(j+1)(a+j)}
=-\frac{a-j}{j+1}\qquad(0\le j<a).
$$
分母均非零，给 $W_j=W_0(-1)^j\binom a j$。有限部分分式恒等式
$$ \sum_{j=0}^a\frac{(-1)^j\binom a j}{x+j}=\frac{a!}{\prod_{j=0}^a(x+j)} $$
可由全部简单极的留数及无穷远衰减验证，$a<p$ 排除节点重合。取 $x=-k-\lambda/6$，(6) 的和变为
$$ \frac{W_0\,6^a a!}{\prod_{j=0}^a(6(j-k)-\lambda)} .$$
原奇窗的准确行列式为 $\det J\cdot\prod_{j=1}^{a-1}(6(j-k)-\lambda)$。乘回去后中间因子全消，两端之积 $(-1-\lambda)(1-\lambda)=-(1-\lambda^2)$ 再消 (6) 的负号。故整行列式是常数 $4^{-a}\det J\,W_0\,6^a a!$，此处是多项式恒等式。在 $\lambda=1$，原矩阵为下三角、对角 $-a_0$；在 $\lambda=-1$，原矩阵为上三角、对角 $+a_0$。因 $a$ 偶，两端的整式值都为 $a_0^a$，证明 (1)，亦给 $\det J=2a_0^{a-1}/(6^a a!)$。这样没有在有理 Schur 因子的极上分别代值。

在 $\lambda=0$ 得 $K_e$ 可逆，$\det(I-\lambda K_e^{-1}J_e)=1$，故其特征多项式为 $x^a$。其核就是 (3) 前得到的一线；故仅一个 Jordan 块，长为 $a$。若 $z_\partial=K_e^{-1}e_n$，则 $\operatorname{im}(K_e^{-1}J_e)=\{x:(h^e)^{\mathsf t}K_ex=0\}$，而 $(h^e)^{\mathsf t}K_e z_\partial=-1$。因此 $z_\partial$ 是这个实际幂零块的循环向量。

## 4. 两个删行与原 jet 的全尺度

令 $v_*=C e_N$，把它的旧窗坐标仍标成 $0,\ldots,n-1$；$A_\partial=(J1)(0)=2(-1)^N4^{-a}\binom{2a-1}{3k-1}\ne0$，此处 $1=e_N$ 是 Laurent 常数，$(0)$ 在 Chebyshev 坐标 $z$ 上取值。由 R1440.14，
$$d^{\mathsf t}v_*=[y^k](z^a v_*)=A_\partial/\pi_*.$$
所以新循环列有准确归一
$$ z_\partial= -\frac{\pi_*}{A_\partial}(v_*,0)^{\mathsf t}.\tag{7}$$
令 $\Gamma=(2v)^{2k},\ a_D=-\delta/\Gamma$ 保持原 Dixon 标量。由 R1309.7 及其原 jet 的尺度，$v_*=(\delta/t)M_{\rm old}e_N$ 给
$$
e=\frac{t\Gamma A_\partial}{2v\pi_*}(K_e^{-1})_{0n},\qquad
e=0\ \Longrightarrow\
K_4=-\frac{3\delta t\Gamma A_\partial}{2a_D^3v^2\pi_*}(K_e^{-1})_{1n}.
\tag{8}
$$
两者仍是这个特定逆矩阵的第零及第一行。对自然次序，$(K_e^{-1})_{in}=(-1)^{i+n}\operatorname{Pf}(K_e)_{\widehat i,\widehat n}/\operatorname{Pf}(K_e)$，$i<n$；这里分子的 Pfaffian 取删除两坐标后的有序主块。特别 $e=K_4=0$ 迫首两个这样的 Pfaffian 为零。若记 $\mathfrak p_j$ 为长度 $2j$ 的连续主窗 Pfaffian，则 $\mathfrak p_k^2=a_0^{2k}$。在四个坐标 $0,1,n-1,n$ 作 Pfaffian Plücker 恒等式，左边为 $\mathfrak p_k\mathfrak p_{k-2}$。右边三项依次含删除 $0,1$ 的连续 $\mathfrak p_{k-1}$（同删除 $0,n$）、删除 $1,n$ 的主块、删除 $0,n$ 的主块。故共同零还迫 $\mathfrak p_{k-2}=0$。没有证这个更小的主块必为单位；整长幂零和 (1) 只控制整窗。全文为纸面证明。
