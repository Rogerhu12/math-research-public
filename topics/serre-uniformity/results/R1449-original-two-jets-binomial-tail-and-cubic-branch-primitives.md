# R1449　原两个删行的对角平方型、中央二项式相关与同一椭圆对数的两次原函数

**状态：已证明的原读数恒等式；两指定值同时为零尚未排除。**

设 $p=6k-1>37,\ a=2k,\ n=a-1,\ N=k-1,\ m=3k-1$。故在底域 $a=1/3,k=1/6$。原相对 Fourier 和常数 $v,t,\delta,\Gamma=(2v)^{2k},a_D=-\delta/\Gamma$ 按 R1440、R1444。置 $z=(y+y^{-1}-2)/4$，$\beta=\operatorname{CT}_y$，$P$ 保留频率 $|j|<k$，$T=Pz,J=Pz^a$ 均限制到偶 Laurent 窗。令
$$a_j=[y^j]z^a,\quad b_j=[y^j]z^{a-1},\quad A_\partial=(J1)(0),\quad B=A_\partial/\pi_*,\quad\pi_*=2/4^k.$$
$B$ 为单位，$(0)$ 是 $z=0$。$C=(\delta/t)M_{\rm old}$，$v_*=C1$；$v_0,v_1$ 指这列在旧奇窗 $0,\ldots,n-1$ 从左端编号的前两格。$C,J,T$ 均对 $\langle u,w\rangle=\beta(uw)$ 自伴。R1440 给 $CTC=JT^{-1}J,\ C^{-2}=-J$。R1444 给 $e=-t\Gamma v_0/(2v)$ 及 $e=0$ 时 $K_4=3\delta t\Gamma v_1/(2a_D^3v^2)$。

## 1. 斜 Pearson 边界给指定格的平方矩

在 $0,\ldots,n-1$ 上令 $K_{ij}=\operatorname{sgn}(j-i)a_{i-j}$，$X=\operatorname{diag}(0,\ldots,n-1)$，$S$ 为补零下移。设 $d_i=a_{n-i},d_i^\#=(a+n-i)a_{n-i}$；$b'_0=0,b'_i=a_{n-i}$ ($i\ge1$)，$c_j=a_{j+1}$ ($j<n-1$)，$c_{n-1}=0$。由 $(h+1+a)a_{h+1}=(h-a)a_h$ 和 $h=-1,0$ 两个符号跳跃，逐格有
$$
 ([K,X]+aK)S-([K,X]-aK)=aa_0(S-I)-d^\# e_{n-1}^{\mathsf t},
 \qquad [K,S]=e_0c^{\mathsf t}-b'e_{n-1}^{\mathsf t}.
$$
右端末列外项用 $h+1=n-i$；$d^\#+Xb'=(n+a)d$。R1309、R1444 给 $Kv_*=0$、$v_*$ 回文，$d^{\mathsf t}v_*=B$。记首非零格为 $d_0$，$M_j=v_*^{\mathsf t}S^j v_*$。若 $d_0>0$，$c^{\mathsf t}v_*=B$，因反序后的缺项是 $a_n v_0=0$。对 $0\le j\le d_0$ 将首式右乘 $S^jv_*$，左乘 $v_*^{\mathsf t}$。当 $j<d_0$，$KS^jv_*$ 支在前 $j$ 格，$KS^{j+1}v_*$ 支在前 $j+1$ 格，全部受测项零。$j=d_0>0$ 时 $KS^{d_0+1}v_*$ 除完整 $-b'v_{d_0}$ 外，第 $d_0$ 格有早先 $e_0c^{\mathsf t}v_*$ 移来的 $B$，其余前 $d_0$ 格都不贡献。$d_0=0$ 时直接用 $KSv_*=e_0c^{\mathsf t}v_*-b'v_0$ 且 $Xe_0=0$，无需 $c^{\mathsf t}v_*=B$。所得
$$ M_0=\cdots=M_{d_0},\qquad aa_0(M_{d_0+1}-M_{d_0})=-(a+d_0)Bv_{d_0} .$$
$0\le d_0\le N$。$\beta(z^r v_*^2)$ 按 $4^{-r}y^{-r}(y-1)^{2r}$ 的权收缩这些自相关，权总和为零；故对 $1\le r\le d_0$ 它为零，$r=d_0+1$ 时为 $-2(a+d_0)Bv_{d_0}/(4^{d_0+1}aa_0)$。这段的高接触与 R1137(T48) 同源：$v_*$ 是 $z^N\mathsf Q(-1/z)$ 的固定倍数，而 $3xF'+F=(1-x)^{-1/2}$ 使 $(1-x)^{-1/2}\mathsf Q^2$ 在 $2N$ 次以上由 $(3x\mathcal E'+\mathcal E)\mathsf Q-3x\mathcal E\mathsf Q'$ 给出，$\mathcal E=F\mathsf Q-\mathsf P$。

令 $f=T^{-1}J1,g=Jf$。无论 $d_0=0$ 与否，$2a_0\beta(zv_*^2)=-Bv_0$；$e=0$ 时 $2a_0\beta(z^2v_*^2)=-Bv_1$（若 $d_0>1$ 两方同零）。首个矩用 $CTC$；第二个在 $e=0$ 时 $Tv_*=zv_*$，所以 $CT^2 C=(CTC)C^{-2}(CTC)=-JT^{-1}J^3T^{-1}J$。遂有
$$ 2a_0\,\langle J1,f\rangle=-Bv_0,\qquad e=0\Longrightarrow 2a_0\langle g,Jg\rangle=Bv_1.\tag{1} $$
由 R1440.4 的单项式矩，$\langle g,Jg\rangle=[z^N](1+z)^m g(z)^2$，该槽可把 $(1+z)^m$ 换成 $(1+z)^{-1/2}$。

## 2. 中央平方尾、相关及其全谱多项式

$f_j=b_j-b_k$ 于 $|j|<k$，两端 $f_{\pm k}=0$，由 $Tf=J1$ 的二阶差分或 R1440 §2。二项式比给 $b_j=2(1-j^2/a^2)a_j,\ b_k=3a_k/2=-A_\partial$；后一个等式由 $\sum_{|j|<k}a_j=2(-1)^{k-1}4^{-a}\binom{2a-1}{a+k-1}$ 核定。置 $S_0=\sum_{|j|<k}a_j^2$。正向差分满足
$$ \Delta[(j+a)^2(j-1/2)a_j^2]=(a^2-a j^2)a_j^2 .$$
因 $1-4a=-a$，右式无奇项。区间的两端是 $\pm(k+a)^2(k-1/2)a_k^2$，由此 $\langle J1,f\rangle=-4S_0-27a_k^2/4$。$\operatorname{CT}z^{2a}=0$，因 $m<2a<p$ 且 $\operatorname{CT}z^h=\binom mh$ 在此范围合法。故 $S_0=-2\sum_{j=k}^a a_j^2$。由 $a_{k+h}/a_k=(-k)_h/(3/2)_h$ 得完整首格
$$ v_0=-\frac{16a_0a_k^2}{B}\left\{\sum_{h=0}^k\frac{(-k)_h^2}{(3/2)_h^2}-\frac{27}{32}\right\}.\tag{2} $$

记 $G_l=[y^l](z^a f)$（完整乘积），$g_l=G_l$ 只在 $|l|<k$，并置 $D_j=(a+j)(a+j+k)a_j a_{j+k}$。对 $|l|<a$，
$$ b_lG_l=\frac{b_k}{a^2}\sum_{j=l-k+1}^l D_j.\tag{3} $$
取 $X_y=y\partial_y$，$f_{\pm k}=0$ 给 $[(y-1)X_y-(a-1)(y+1)]f=(2a-1)b_k\sum_{1-k}^k y^j$。乘 $z^a$ 后左端把 $a-1$ 换为 $2a-1$。右端系数的短和为 $\sum_{h=l-k}^{l+k-1}a_h=((a+l-k)a_{l-k}-(a+l+k)a_{l+k})/(2a)$，由 Pascal 两端得到。因 $2a-1=-a$、$b_l/(l-a)=-2(a+l)a_l/a^2$，逐项得到 $b_lG_l-b_{l-1}G_{l-1}=b_k(D_l-D_{l-k})/a^2$。起点 $l=-a$ 两端皆零。

$D_j=0$ 除 $1-a\le j\le k$，且 $D_j=D_{1-k-j}$，这是 $D_j=(2a)^2(-1)^k4^{-2a}\binom{2a-1}{a+j-1}\binom{2a-1}{a+j+k-1}$ 的反序。移 $h=j+a-1$ 得
$$ \sum_j D_j y^{j+a-1}=D_{1-a}(1-y)^a\,{}_2F_1(1-k,4k;1+k;y).\tag{4} $$
移项后的比先给 $\vphantom{F}{}_2F_1(a,-m;1+k;y)$；Euler 变换导出上式。亦可代入 Gauss 方程并用常项和至 $m$ 的系数递推唯一性，$(1+k)_m,m!$ 均为单位，两边次数同为 $m$。余因子度 $N$，在 $1$ 值为 $(1-3k)_N/(1+k)_N\ne0$。所以全 $\sum D_j=0$；(3) 的全 Laurent 生成式是 (4) 再乘 $b_k(1-y^k)/(a^2(1-y))$，两侧的 Laurent 移位均为 $a-1$，且 $|l|\ge a$ 的项均零。令 $D_0=a(a+k)a_0a_k$，$D_k=(a+k)(2a)a_k4^{-a}$，则 $b_0G_0=-2b_k\sum_{j=1}^kD_j/a^2$。$G_0=\langle J1,f\rangle$ 是 (1) 的首读数。特别 $e=0$ 时
$$ G_k=0,\quad G_N=a_k(a_0/2-4^{-a}),\quad G_1=-b_k a_0a_k/b_1\ne0.\tag{5} $$
末式由 $D_1-D_0=-2ak a_0a_k$。三式分别读 (3) 的 $l=k,N,1$；$b_N=3b_k$。原两 jet 非同时零尚不能从此邻格读出。

## 3. 真实第三分支和同一第四行的两次原函数

以下 $e=0$。置 $\mathcal A(y)=\sum_{j=0}^a(a_j/a_0)y^j$、$c=(y^k+y^{-k})/2$、$g^\circ=g/(a_0 b_k)$。从上一节对 $z^a f$ 的一阶式乘 $1+y^{-1}$，得全左算子 $(y-y^{-1})X_y-(2a-1)(y+y^{-1}+2)$。在中央 $|j|<k$，用 $G_{\pm k}=0$，可换为作用在 $g$ 上。除去 $a_0b_k$ 后，右端在这些行恰是 $y^{-k}(X_y\mathcal A)(y)+y^k(X_y\mathcal A)(1/y)$：确实 $(1+y^{-1})\sum_{1-k}^k y^j=2\sum_{|j|<k}y^j+(y^k+y^{-k})$，与 $z^a$ 卷积后由上述 Pascal 端式及 $2a-1=-a$ 得所称值。两侧最高频率均至多 $k$。原未归一左端在 $k$ 的系数为 $(k-2a)G_N$，上述右端乘回 $a_0b_k$ 后为 $ab_k4^{-a}$；由 (5) 其差为 $-k a_0 b_k$，反序端相同。因此回到 $z$ 有整式
$$4(1+z)(\theta+a)g^\circ=y^{-k}\big((X_y\mathcal A)(y)-k\big)+y^k\big((X_y\mathcal A)(1/y)-k\big),\qquad \theta=z\partial_z. \tag{6}$$

R1309.1（完整多项式可由 $j=a+1$ 的零上因子核）给 $L=2\mathcal A-1$ 满足 $3X_yL+(1+y)L/(1-y)=1$。故 $X_y\mathcal A-k=-k(1+y)L/(1-y)$。设 $s=(y-1)/(y+1)$、$u=s^2=z/(1+z)$。$L_o=(L(y)-L(1/y))/2$ 仍满足此非齐次式，偶部为 $z^a/a_0$。写 $L_o=2sE(u)$，直接代得 $6u(1-u)E'+(1-3u)E=1$，故到 $N$ 阶 $E(u)=\sum_{j\le N}(1/2)_j u^j/(7/6)_j+O(u^{N+1})$。偶部在 (6) 只乘 $(y^{-k}-y^k)/s$，于 $y=1$ 正则，故不入所需阶。又
$$E(z/(1+z))=\sqrt{1+z}\,F_0(z),\qquad
 F_0(z)=\sum_{j=0}^N\frac{(-1)^j(1/2)_j}{j!(6j+1)}z^j\bmod z^{N+1}.$$
此式可代入两边的一阶方程 $(6\theta+1)F_0=(1+z)^{-1/2}$ 核对，正为 R1137(T50) 的原无穷远椭圆对数。因此令 $R_*(z)=2g^\circ(z)$，
$$
(\theta+a)R_*=c\,(\theta+a)F_0^2
      =a\,c\,F_0/\sqrt{1+z}\pmod{z^{N+1}} .\tag{7}
$$
$R_*(0)=1$，所以原 $e=0$ 同时给 $g(0)=a_0b_k/2\ne0$ 与 Laurent 常项 $G_0=0$。

在 $z=\frac{27}{4}w/(1-w)^3$ 附近选平方根常数一。$4c^3-3c=\sqrt{1+z}\bmod z^{N+1}$，因为左端为 $(y^{3k}+y^{-3k})/2$，$6k=p+1$，$y^{p/2}=1+O((y-1)^p)$ 在标记支成立，$p>2N+2$。代入三次且在常数一的根处导数 $9$ 为单位，得
$$c=\frac{\sqrt{1-w/4}}{\sqrt{1-w}},\qquad
\sqrt{1+z}=\frac{(1+2w)\sqrt{1-w/4}}{(1-w)^{3/2}} .$$
因 $\theta_z=(1-w)\theta_w/(1+2w)$，原 $F_0$ 的一阶方程相容地给 $F_0(z(w))=(1-w)^{1/2}F_0(-w/4)$。令 $R_*(z(w))=(1-w)R_1(w)$；(7) 化为
$$ (3\theta_w+1)R_1=\frac{F_0(-w/4)}{\sqrt{1-w}}\pmod{w^{N+1}} .\tag{8} $$
$3j+1,6j+1$ 在 $0\le j\le N$ 均为单位，故从常数至末项均唯一。由残数换元，
$$[z^N]\frac{R_*^2}{\sqrt{1+z}}=(4/27)^N[w^N]\frac{R_1^2}{\sqrt{1-w/4}};$$
所有 $1+2w$ 精确相消，留下的因子 $(1-w)^{3N+5/2}=(1-w)^{p/2}$ 在此槽只给常数。最后设 $w=x^6$，记
$$ T_1=xF_0(-x^6/4),\qquad W=x^2R_1(x^6),\qquad
 y_1^2=1-x^6/4,\quad y_2^2=1-x^6,\quad y_1(0)=y_2(0)=1 .$$
$T_1$ 是 $dx/y_1$ 的无常数短原函数，$dW=2T_1dx/y_2$ 至所需阶；具体地 $T_1,W$ 已确定至次数 $6N+1=p-4,\ 6N+2=p-3$，下一可能次数分别为 $p+2,p+3$。由 (1) 锁回原归一得
$$\boxed{\ e=0\quad\Longrightarrow\quad
 K_4=s_4\operatorname{Res}_{x=0}x^{-p}W^2\,dx/y_1,\qquad
 s_4=\frac{3\delta t\Gamma a_0}{a_D^3v^2B}\left(\frac{a_0 b_k}{2}\right)^2(4/27)^N\ne0 .\ }\tag{9}$$
这里 $p-1=6N+4$，故 (8) 的所有项已足够。首平方尾 (2) 与第二原函数平方 (9) 的同时零仍未排除；邻格或常项的单位没有代替 (9) 的指定留数。全文为纸面证明。
