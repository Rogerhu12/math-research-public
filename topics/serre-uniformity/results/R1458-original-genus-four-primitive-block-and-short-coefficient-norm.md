# R1458　同一属四曲线的三维原函数配对与原第四行的短平方和

2026-11-30。**已证明：实际三维 Cartier 配对、短多项式与原第四行的准确等价；平方和非零仍未证明。**

设 $p=6k-1>37,\ a=2k,\ n=2k-1,\ N=k-1$；取 R1455 的 $e=0$ 分支与同一 $B(t)=\beta t^a C(t)$、$J_\pm$ 及比例 $\rho,c_*$。$\delta$ 是原 R1364、R1451 中的实物尺度。设 $J_0=B^2/2$；它在物理曲线上给第三个内在原函数。本文将在底域的素域模型上作相对 Cartier，标量线性延拓，原 $p$ 次幂系数最后写在 twist 上。本篇所有证明均为纸面。

## 1. 第三个输入的完整两条交叉读数

仍记 $\langle S,T\rangle=\mathcal C(ST\,dB)$。R1455 给两外平方为零及其跨臂配对。另 $\langle J_0,J_0\rangle=0$ 因 $B^4dB$ 为恰当微分。由 R1313.10，若 $d=1$ 则在 $r=5$ 的两条权分别为
$$I_{t^{k-1}}^{(5)}=c\,H(t'),\qquad I_{t^{5k-2}}^{(5)}=-c\,t'H(t'),\qquad H(t')=t'(1-t'),$$
其中 $c\ne0$ 为该式的原单位。若 $d\ge2$ 则两行均零，此时记 $c=0$。因 $e=0$ 已有 $d\ge1$，涵盖了整个分支。保留第二臂的 $t^{-p}$ 后，分部给
$$
 \mathcal C(t^{\pm k}B^4 dB)=-\frac{k c}{5}H(t')dt',
 \qquad \langle J_0,J_\pm\rangle
   =-\frac16\mathcal C(t^{\pm k} B^4 dB)=\frac{kc}{30}H(t')dt'.\tag{1}
$$
第二个等号使用 $dJ_\pm=t^{\pm k} B\,dB$ 与 $J_0=B^2/2$。

独立锁定 (1) 中 $kc$ 与原 $K_4$ 的比例。用 R1451 的同一 $A,B_1,B_2,h,G_1,\omega_1$，有 $G_1^2h\omega_1=R^{6p}A^2B_2\,dA$，$R^{-5}\omega_1=dx/162$；后式由 $x=V/R^3,\ V^2=R^6-108$ 直接求导。将 R1451 末式的整个相对像乘回，及先后对 $A^3B_2,A^4B_1$ 分部，得
$$
 \mathcal C(A^4\mathsf T_a\,dA)
 =12\mathcal C(A^2B_2\,dA)
 =\frac{32K_4}{81\delta^2}dx'. \tag{2}
$$
现在 $x=(u+u^{-1})/2,\ t=u^2$，R1455.2 给 $A=\rho(u^{-p}B-1)$，且 $\mathsf T_a=(t^k+t^{-k})/2$。展开 (2) 左端，$B^i$ 的 $0\le i\le3$ 由 R1313 的 $r=1,\ldots,4$ 全零；只留 (1) 的两条相同输出，得到 $-\rho^5kc\,H(t')dt'/(5u'^5)=4\rho^5kc\,dx'/5$。因此
$$
 kc=\frac{40K_4}{81\delta^2\rho^5}.                                   \tag{3}
$$
这里两条高臂的反射相位并未预先相消。

## 2. 属四源上的实际三维块与可变测试

取同一三标记的可分覆盖
$$
 w^3=1-q^6,\qquad t=q^6,\qquad \eta=dq/w^2 .
$$
三次 Kummer 覆盖在六个单位根全分歧，在无穷不分歧（最高次数为六，首系数几何上有三次根）；由 Riemann–Hurwitz 得属四。三个微分 $\eta,q\eta,q^2\eta$ 均全纯：在分歧点以 $w$ 为参数，$dq$ 有二阶零；三条无穷支 $w$ 有二阶极，三者零阶分别为 $2,1,0$。它们线性无关。令
$$
 f=\frac{B}{(q^2w)^p},\qquad
 j_-=\frac{J_-}{(q^3w^2)^p},\quad j_0=f^2/2,\quad
 j_+=\frac{J_+}{(q^5w^2)^p},\qquad c_0=6a\beta .
$$
由 $6n=2p-4,\ 6k=p+1$ 直接在函数域中得
$$
 df=c_0q\eta,\qquad
 dj_-=c_0 f\eta,\qquad dj_0=c_0 f q\eta,\qquad dj_+=c_0 f q^2\eta.\tag{4}
$$
特别 $dj_-\,dj_+=(dj_0)^2$ 是实际二次微分等式；三输入连同 $1$ 在函数域 $p$ 次幂子域上线性无关，因为 $1,q,q^2$ 对该子域独立（$q$ 分离、$p>2$），对关系求导即得。

在 $(j_-,j_0,j_+)$ 次序下，$\mathcal C(j_i j_j\,df)$ 的完整矩阵是
$$
 \boxed{
 \begin{pmatrix}
 0&Uq'^2&Vq'\\
 Uq'^2&0&U\\
 Vq'&U&0
 \end{pmatrix}\eta',\qquad
 U=\frac{8K_4}{81\delta^2\rho^5},\qquad
 V=-\frac{6K_4}{81c_*\rho^5}.}                                         \tag{5}
$$
例如左中项须提出 $q'^{-9}w'^{-5}$，故 $H(t')dt'$ 变为 $6q'^2\eta'$；右中项须提出 $q'^{-11}w'^{-5}$，故是 $6\eta'$。跨两臂须提出 $q'^{-10}w'^{-5}$，此时 R1455.3 的 $t'(t'-1)dt'$ 给 $-6q'\eta'$。所有都是同一个 $df$ 的配对。函数域上把 $\eta'$ 作为帧，行列式为 $2U^2 Vq'^3$。故在 $e=0$ 时，实际秩只能为 $0$ 或 $3$，分别等价于 $K_4=0$ 或 $K_4\ne0$。

任意 $p$ 次幂系数 $\lambda$ 给真实可变输入 $\Theta_\lambda=j_+-2\lambda j_0+\lambda^2 j_-$。若 $\lambda$ 为靶函数 $\lambda'$ 的相对 Frobenius 拉回，(4) 与 (5) 在两边分别给
$$
 d\Theta_\lambda=c_0 f(q-\lambda)^2\eta,\qquad
 \mathcal C(\Theta_\lambda^2 df)=
   \big[-4U\lambda'(1+\lambda'^2q'^2)+2V\lambda'^2q'\big]\eta'.       \tag{6}
$$
尤其 $\lambda=q^p$ 时每个有限原 $q\in\mathbf F_p$ 上都有因子 $(q-q^p)^2$；在非分歧且 $f$ 正则处，微分确至少有二阶零。分歧点仍保完整 $f$：未声称在那里忽略 $p$ 阶极后仍有相同零阶。由 (6) 单独不能将这些零变成 $K_4\ne0$。

## 3. 一条短多项式的普通系数平方与准确断臂

直接从 R1455 的同一 $J_-$ 在 $0,1$ 的恰好 $3k,a$ 阶零及次数 $7k-2$ 得
$$
 J_-=t^{3k}(1-t)^a T(t),\qquad
 J_+=t^{5k}(1-t)^a T^*(t),\qquad
 T^*(t)=t^{a-2}T(1/t),\quad \deg T=a-2=2N .
$$
因 $a$ 偶，反序没有另一个负号；$T(0),T(1)$ 和其最高系数均非零。于是
$$
 J_- J_+\,dB = a\beta\,t^{10k-1}(1-t)^p\,T(t)T^*(t)\,dt .
$$
提出 $(1-t')$，其余次数范围为 $[10k-1,14k-5]$，唯一 Cartier 槽是 $2p-1$，读数正为 $[t^{a-2}]TT^*=\sum_{j=0}^{a-2}T_j^2$。对照 R1455.3 的 $t'(t'-1)$ 便得
$$
 \boxed{\quad K_4=-81c_*\rho^5 a\beta \sum_{j=0}^{a-2}T_j^2.\quad}    \tag{7}
$$
进一步从 $dJ_-=t^{-k}B\,dB$ 逐项消去 $t^{3k-1}(1-t)^{a-1}$ 得
$$
 t(1-t)T'+(3k-5kt)T=a\beta^2 C(t).
$$
写 $C_j=[t^j]C$，则原矩阵仅有两条对角线：
$$
 (j+3k)T_j-(j-k)T_{j-1}=a\beta^2 C_j,\qquad
 0\le j\le n,\quad T_{-1}=T_n=0.                                     \tag{8}
$$
次对角来自整数 $j-1+5k\equiv j-k$，所以 $j=k$ 的两臂确实分开。所有 $j+3k$ 在这个范围均非零。$C_j=(-1)^j\binom n j a/(a+j)$ 逐项满足 $C_j=C_{n-j}$，利用 $2a+n=p$ 与 $n$ 奇即可。端点例如 $T_0=2\beta^2/3,\ T(1)=-\beta$，后一式由 $J_-(1+h)=-\beta h^a+\cdots$。反向若 (8) 有所列短多项式解，$t^{3k}(1-t)^aT$ 给 $t^{-k}B\,dB$ 的有界原函数；分部即 $I_{t^{5k-2}}^{(2)}=0$，由 R1313.10 在 $d=0$ 的非零首行推出 $d\ge1$。所以首 jet 的消失也由 (8) 的末条件准确检测。第二 jet 是 (7) 对这个特定解的系数平方和。有限域上的这个和仍可能各向同性；(5) 的秩为零或三的两种可能及 (8) 的唯一性均还没有排除该可能。
