# R776　同一正坡两力混频的真倾斜响应与整个无穷帽的二阶校正

固定 R764 真正坡材料 $g=m^2dr^2+r^2d\varphi^2$，$m=\sqrt{1+W^2}$，$\mu=1-1/m$。每边在 R772 的纯极图内工作，帽框可作其规定的常旋转。取两条原 R734 的 $j=2,3$ 齐次稳定线，按每侧物理第零胞外边界 $f=1$ 定尺度，每个 $j$ 的两个角相位共享同一实径函数。四个实振幅先任意固定，再乘一个实小数 $\varepsilon$。本文给出从真正帽圈进入任一有限纯极图切口的二阶方向，包括无限多个原高低台及其真过渡层。所有二阶系数指 $\varepsilon^2$ 的系数。

## 1　固定材料角上的准确方程

写 $B=G/\mu,\ G_r=\mu'D$，$s$ 为原极图角，$\varphi=s+D$。令

$$
 p=-\sqrt{2\mu(1+B_s)},\quad
 L=1-p^2/4,\quad
 \alpha=(1-\mu)D+\mu B,\quad \delta=s+\alpha .
$$

有向球图 $n=(\sqrt L\,p\,e^{is},1-p^2/2)$；两个实水平坐标在此写作复数。令 $U=((1-p^2/2)e^{is},-\sqrt L\,p)$，$V=(i e^{is},0)$。它们正交且单位，$n_p=U/\sqrt L$，在固定 $p$ 时 $n_s=\sqrt L\,pV$。北框逐角给 $P=\cos\alpha\,U+\sin\alpha\,V$，$T=-\sin\alpha\,U+\cos\alpha\,V$。把 $c=rT\cdot n_{r|\varphi}-mP\cdot n_\varphi$ 乘以 $1+D_s$ 后代入。记 $Z=B_{ss}/[2L(1+B_s)], h=m/r$，在有向分母均非零时，准确单旋度为零等价于

$$
 B_r=\frac{\mu'}{\mu}(D-B),\qquad
 D_r=-\frac{\big\{\mu'(1+D_s)^2/[2\mu L(1+B_s)]+h\big\}\tan\alpha+hZ}
                       {1-Z\tan\alpha}.
$$

这里 $p_r/p=\mu'(1+D_s)/[2\mu(1+B_s)]$ 正是 $G_r=\mu'D$，并未除以 $W'$。真起伏的每个转点仍用原式。原帽本身由极限给出。

写 $B=\varepsilon b_1+\varepsilon^2 b_2,\ D=\varepsilon d_1+\varepsilon^2 d_2$，$g_1=W'/(mW)$，$w_1=m/(m+1)$，$v_1=\mu/(2-\mu)-1$，$A_i=(1-\mu)d_i+\mu b_i$。对两个次序均有 $b_i'=(\mu'/\mu)(d_i-b_i)$。第一径速的线性式是 $d_1'=-(g_1+h)A_1-h w_1(b_1)_{ss}$。第二径速服从同一线性算子，另加真实驱动

$$
 Q=-g_1[2(d_1)_s+v_1(b_1)_s]A_1-hw_1v_1(b_1)_s(b_1)_{ss}.
$$

这是展开整个准确角分母的结果，$Z\tan\alpha=O(\varepsilon^2)$ 的首次贡献在三阶。取 $b_1,d_1$ 为 R772 §3 的两条物理模及任意两种同径相位。对同一频率，$b_1,d_1,A_1$ 都是同一实三角函数的径倍数，其与自身角导的乘积整周平均为零；不同频的乘积也无常数项。因此 $Q$ 只含 $j=1,4,5,6$ 的双相位。有两频共存时，一阶相位差控制混合 $j=1$ 的方向。其数值大小须用有符号的真实材料积分决定。

## 2　第一谐波的两个有向径积分

分别取上述旋度方程在 $j=1$ 任一实相位的系数，简记为 $b,d,Q_1$。设 $Y=(m+1)d-b,\ X=Wd$。将 $b=(m+1)d-Y$ 代入上一节，使用 $m'=WW'/m$ 和 $(\log\mu)'=(m+1)W'/(m^2W)$，得到两个三角形方程

$$
 [r\mu(1-\mu)Y]'=r\,\frac{W^2}{m^2}Q_1,\qquad
 X'=\left[\frac{W'(m-1)}{m^2}-\frac{W}{r(m+1)}\right]Y+WQ_1.
$$

从真实帽径 $r_*$ 积至 $r$；外帽朝较小的 $r$ 积。第一积分定出 $Y$，第二积分定出 $X$，最后 $d=X/W,\ b=(m+1)d-Y$。两个积分从零开始。第一齐次常数非零会给 $Y$ 的 $1/[r\mu(1-\mu)]$ 发散；第二齐次常数非零在 $Y=0$ 时给 $d=X/W,\ b=(m+1)X/W$，即真实帽的刚性倾斜一阶模。规定帽框和下面的零迹消去两者。在任一真正有限切口，这两积分均不要求对 $Q_1$ 求导。

## 3　其余三频的真实有向非齐次传递

对任意 $j\ge1$，$k=j^2$，设

$$
 f=\frac{rW}{jm^2}[d+(m-1)b],\qquad H=\frac{jW}{m+1}b,\qquad S=\frac{rW}{jm^2}Q_j .
$$

代入得到 $f'=H+S,\ (WH)'=k(W'/r)f$。反算为 $b=(m+1)H/(jW),\ d=jm^2 f/(rW)-WH/j$。$Q_j=0$ 恰是原 R734 齐次系统；这里用 $H$ 表示物理斜导变量，勿和 R772 的面积生成函数混读。

令 $R=\rho_\sigma(11/50)$ 为物理帽径，$r=R-\sigma\rho_\sigma L_nt$，$t\in[1/2,1]$，$\sigma=-1,+1$，$L_n=2^{-9-n}$，$w_0=1/32$。严格沿原齐次归一取

$$
 F=(R/r)^k f,\quad y=W(H-kf/r),\quad
 Z=\sigma\rho_\sigma(r/R)^k y/(w_0L_n^4).
$$

在同一原胞的 $(F,Z)$ 方程中，新的列向量是

$$
 a_n(t)=\begin{pmatrix}
 -\sigma\rho_\sigma L_n(R/r)^k S\\[2pt]
 k\rho_\sigma^2(r/R)^k W S/(r w_0L_n^3)
 \end{pmatrix}.
$$

符号来自 $dr/dt=-\sigma\rho_\sigma L_n$。若 $\Phi_n(t,u)$ 是原 R735 $j=4,5,6$ 齐次核，向帽的已付 $M_n$ 乘完后，需新加的有向量为

$$
 J_n=\operatorname{diag}(1,16)\int_1^{1/2}\Phi_n(1/2,t)a_n(t)\,dt.
$$

$\det M_n=16$ 仍真。对外侧有限段用同一 $M_n^{-1}$ 和 $J_n$ 回推，只对原归档中确实欠缺的有向输入付新费用。

## 4　起坡一直到帽圈的存在与两径导界

以下常数允许依赖两边、四个之一的固定频率范畴、有限切口与所选一阶振幅。R734 真台传递的极限稳定乘数对 $j=2$ 已有 $|\lambda_s|<.00051$；公式中 $j^2(j^2-1)$ 单调，故 $j=3,4,5,6$ 也有同界。令 $\gamma=1/1800$。在原胞特征基中，实际矩阵误差 $O_j(2^{-n})$，取足够大的原生 $N$ 使稳定锥每步幅值至多 $\gamma$。R734 的比较基本矩阵也给每个中间 $t$ 的统一坐标倍数。记 $u_n=1+n$。真实五次过渡宽为 $O(L_n^2)$，其一、二导界、$x\in[L_n/2,L_n]$ 及原母幂显式给出

$$
 cL_n^5\le W\le C L_n^3,\qquad
 |W'/W|\le C u_n L_n^{-2},\qquad
 |W''/W|\le C u_n^2 L_n^{-4}.
$$

上下胞共用的接缝开带均为同一四次幂，有限接点的导数也相合。一阶物理射线有 $|f|\le C\gamma^n,\ |f'|\le C\gamma^n/L_n$，再用真径方程得 $|f''|\le C u_n\gamma^n/L_n^3,\ |f'''|\le C u_n^2\gamma^n/L_n^5$。对 $\ell=0,1,2$，

$$
 |\partial_r^\ell b_1|\le C u_n^\ell\gamma^n L_n^{-6-2\ell},\qquad
 |\partial_r^\ell d_1|\le C u_n^\ell\gamma^n L_n^{-5-2\ell}.
$$

以上及以下各界均可附任意预先固定的有限个角导。$A_1$ 的 $b_1$ 项多一个 $\mu=O(L_n^6)$，所以
$|Q_j|\le C u_n\gamma^{2n}L_n^{-13}$，$|Q_j'|\le C u_n^2\gamma^{2n}L_n^{-15}$。面积权 $W^2/m^2$ 及真实胞长给第 2 节首积分 $O(u_n\gamma^{2n}L_n^{-6})$。除以 $r\mu(1-\mu)$ 得 $Y=O(u_n\gamma^{2n}L_n^{-16})$；第二积分为 $O(u_n\gamma^{2n}L_n^{-12})$，故 $|b|+|d|\le C u_n\gamma^{2n}L_n^{-17}$。再用原线性方程一次、其真径导一次，有
$|\partial_r^\ell(b,d)|\le C u_n^{1+\ell}\gamma^{2n}L_n^{-17-2\ell}$，$\ell=1,2$。这里最坏因子 $2^{21}\gamma^2<1$，两个径导都趋零。

对 $j=4,5,6$，单胞 $a_n$ 的整段积分和 $J_n$ 均为 $O(u_n\gamma^{2n}L_n^{-10})$，其中第二坐标已付 $\rho_\sigma$、$L_n^{-3}$ 和两次真 $W$。取 $\beta=1/1536$。有 $2^{10}\gamma^2<\beta,\ |\lambda_s|<\beta<1<|\lambda_u|$。在原定特征基中，规定第 $N$ 胞外边界的稳定坐标为零；不稳坐标须在加权范数 $\sup_{n\ge N}\beta^{-(n-N)}\|x_n\|$ 中有限。准确递推为 $x_{n+1}=\operatorname{diag}(\lambda_s,\lambda_u)x_n+E_n x_n+g_n$，$g_n$ 为同一 $J_n$ 的基变换。对稳定坐标从 $N$ 往内求和，对不稳坐标从无穷往外求和，所得线性 Green 算子范数至多

$$
 K_\beta=\max\{(\beta-|\lambda_s|)^{-1},(|\lambda_u|-\beta)^{-1}\}.
$$

增大 $N$ 直至 $\sup\|E_n\|<1/(2K_\beta)$，用原 R734 的显式误差上界选取首个同时满足的 $N$ 即固定规范。上述两和对 $E_nx_n+g_n$ 定义严格压缩，得到唯一真正无穷序列 $O(\beta^n)$。同胞任意点由真实部分传递和真实强迫积分得同一界。回推到任意有限纯图切口只需有限个可逆真矩阵。对 $f,H$ 使用本节初的估计及 $f'=H+S$，得到 $b,d$ 和其一、二径导分别受
$C u_n^\ell\beta^n L_n^{-6-2\ell},\ C u_n^\ell\beta^n L_n^{-5-2\ell}$，$\ell\le2$。例如 $H'= (W'/W)(k f/r-H)$，下次微分只需要 $S$，$d''$ 另需 $S'$，均满足同界。$\beta 2^{10}<1$。这证明了全部二阶项与其两个物理径导在真帽均有零迹。选择另一稳定幅会精确加上一条原 R735 齐次稳定线。

## 5　真实有限幅曲面、误差阶与付费对象

两次真实求解合成 $G_\varepsilon=\mu(\varepsilon b_1+\varepsilon^2b_2),\
D_\varepsilon=\varepsilon d_1+\varepsilon^2d_2$。$G_{\varepsilon,r}=\mu'D_\varepsilon$ 是准确恒等式。依第 4 节，有 $|b_i|+|d_i|\le C L_n^4$，其一阶径导至多 $C L_n^2$，其二阶径导趋零。对充分小、与胞号无关的 $|\varepsilon|$，$1+B_s,\Phi_s,L,\cos\alpha,1-Z\tan\alpha$ 的所需分母在全尾严格分离。准确旋度式的 Taylor 余项具有至少三个总参数阶且在二阶场上至少两个场因子；乘子中只有 $g_1$ 为 $O(u_n L_n^{-2})$。余项及其一径导分别受 $C|\varepsilon|^3u_n L_n^6$、$C|\varepsilon|^3u_n^2 L_n^4$。对应的固定有限阶角导保同界。乘回真实 $p,L$ 和有界角因子，所得物理三维旋度也在全帽为 $O(|\varepsilon|^3)$，一径导同阶；有限较浅层由整个紧区间的同一 Taylor 估计补齐。

从真实刚帽沿径积分 $F_r=mP$，帽圈位置固定，原材料角周期保留。两切向旋度分量由于面积和北框联络恒等准确为零，故 $\partial_r(F_\varphi-rT)$ 是上述完整法向余项。帽端的值为零。于是整个真实帽到给定切口的三 Gram 缺陷、其一物质径导及任意固定有限阶角导均为 $O(|\varepsilon|^3)$。$P,T,n$ 的正则和真实 $W,W'$ 的帽迹给 $F$ 的完整两阶刚帽相接。这是一个可取的局部有限幅曲面及其定量缺陷，中央连接、有限倾角全环同度量和全闭壳的 reach 与宏观运动仍开。

实际读数须分开保存一阶真实 R734 原始射线、R735 原始高频齐次核、每个新增有符号 $Q_j$、两次 $j=1$ 定积分、每片 Duhamel 驱动、无穷 Green 余量与二阶实际径迹。原完整齐次矩阵和已付子叶只读；紧包含的旧叶内部新增真实积分时才产生新的有向单位。同一原 R745 25 MB 接收归档已有前两种原件的可验证成员。R772 的有限浮点 Hermite 状态可供比较真实角相与场，但它的近似 $q$、旧 $J$ 或零位姿参考均不能代替这些有符号积分。此文尚未执行上述二阶科学量。

## 6　直接可观测的物理切口与整个无穷余项

给每侧 $j=4,5,6$ 原非零齐次稳定列 $h_n$ 取同一物理 $f(0\text{ 胞外端})=1$。在任一第 4 节的解上加一倍原稳定列，可唯一规定 $f_2(0\text{ 胞外端})=0$；所有帽端的零迹和三阶余项仍成立。令 $d_n^*=\det(h_n,x_n)$。因 $h_{n+1}=M_n h_n$ 且 $\det M_n=16$，有
$$
d_n^*=-\sum_{i=n}^\infty 16^{-(i+1-n)}\det(h_{i+1},J_i).
$$
余端 $16^{-k}d_{n+k}^*\to0$ 由第 4 节的实解界给出。这是与所加齐次倍数无关的真实有向量。物理规范给 $F_0=0,\ Z_0=d_0^*/h_{0,F}$，$h_{0,F}$ 的分离来自原真实归一；此公式不需不稳定的逆矩阵反复放大稳定方向的舍入宽度。

实际消费者 [r776_signed_second_order_cells.py](../scripts/r776_signed_second_order_cells.py) 按每模自己的原接受深度读完所有原 Peano 叶。每个叶的两个对角为 $1\pm$ 原偶余量，两个非对角由同号一阶积分及原奇余量夹住；这四个绝对界亦控制同一叶中任意两个有序端点的部分齐次核。对源 $j=2,3$ 同时从真叶两端包围 $(F,Z)$ 并取交，在五个频率的公共细分上外向计算四个有符号 $Q_j$。在每个高模自身叶内，所有新的 Duhamel 子积分均用该叶左端到实际变量上限的部分核，然后才用原整叶矩阵拼至下一叶。$j=1$ 则按真实物质方向在每个共同子面求 $(z,x)=(r\mu(1-\mu)Y,Wd)$ 的三角仿射转移，包括该子面内的真实二次嵌积分。各新子面有自己源指纹、参数及有理左右端缓存键。此处使用 R745 小型接收归档里两个原科学对象，$[\cos j s,\sin j s]$ 的输入实系数按 $f(0\text{ 胞外端})=1$。若用了 R772 原终态的八参数，须按其各模当时的真实 `exact_f_normalization` 除回物理尺度；如此消费的是两条明定射线的分量，首包其它自由列的二次驱动需另付。

第二消费者 [r776_true_cut_from_infinity.py](../scripts/r776_true_cut_from_infinity.py) 取两原线、三目标线都达到 $\gamma=1/1800$ 的一个真 $N$。对 $N+k$ 层，令下文带上标零的各常数为程序在第 $N$ 层由原见证特征锥、任意部分核界、正坡上下包与实际两对振幅所得的非负上界。$Q$ 的实角系数分别受 $Q^0(1+k)\gamma^{2k}2^{13k}$，$J$ 两坐标受 $J^0(1+k)\gamma^{2k}2^{10k}$。于是第 $N$ 端两种相位的 $|d_N^*|$ 均至多
$$
 \frac{2\|h\|^0\gamma J^0}{16}\,
      \bigl(1-2^{10}\gamma^3/16\bigr)^{-2}.
$$
令 $a_z=2^6\gamma^2,\ a_x=2^{12}\gamma^2$。第 $N+k$ 层内任一点的首积分满足
$$
 |z|\le (1+k)a_z^k\,C_Z^0/(1-a_z)^2.
$$
真实 $r\mu/m$ 下界至少为 $c_0 2^{-10k}$。原 $X'$ 中 $Y$ 的系数绝对值乘胞长至多 $C_0(1+k)2^{-4k}$，直接 $WQ_1$ 项乘胞长至多 $C_1(1+k)a_x^k$。故
$$
 |X_N|\le\left(C_1+\frac{C_0 C_Z^0}{c_0(1-a_z)^2}\right)
                   \frac{1+a_x}{(1-a_x)^3}.
$$
程序从这些全尾数下包与上包向第零真实切口累积。已存叶共同覆盖以内可指定多少整胞逐子面带符号求积。中间的每个其余真胞均由该胞自身实际线/核的绝对上界支付；已过各自原锥阈的部分用其原锥余项的逐级收缩。返回两相位真实 $B_2,D_2$ 的闭区间、已带符号的胞数、无穷首层与逐量的零分离位。区间含零仍是该次精度下的未分辨信号。这两个消费者未作本地科学计算，也未把局部切口资格计入全实体或完整宏观资格。

每侧仅需计算一次真实 $\cos2s+\cos3s$ 基准面。写两模全部实振幅为 $C_j=a_j-i b_j$，令
$$
 L_1=C_3\overline{C_2},\quad L_4=C_2^2,\quad
 L_5=C_2 C_3,\quad L_6=C_3^2 .
$$
第 1 节每个二次项中的角导总次数为奇数。基准 $Q$ 是奇函数，四个响应在上述规范下也都为纯正弦。复 Fourier 乘积逐项给任意四振幅的第 $j$ 个正频系数等于基准正频系数乘 $L_j$；核、帽迹及有限切口规范都不改变此相位。因而基准任一实径量的 $U_j\sin js$ 精确转为 $U_j\operatorname{Im}(L_j)\cos js+U_j\operatorname{Re}(L_j)\sin js$。程序的 `canonical_cut` 每侧共用一份原生档，`oriented_cut` 对任意真振幅只做定向区间乘法；`material_amplitudes` 用实际八个 binary64 尾参数和同一原状态的四个正比例转回物理尺度。这条共变关系适用于每个径标签和所有径导。

## 7　两次径积分与真实闭环位置的独立对照

完整水平整周周期还给 $j=1$ 首积分的精确局部端值。确切的 $T$ 水平分量等于
$$
 T_h=e^{is}\bigl(i\cos\alpha-(1-\mu-\mu B_s)\sin\alpha\bigr).
$$
因第 5 节的真实 $F$ 周期且 $F_\varphi-rT=O(\varepsilon^3)$，取 $\int rT_h(1+D_s)ds$ 的二阶系数后为零。利用 $\int e^{is}i d_{2,s}ds=\int e^{is}d_2 ds$ 与 $d_2-(1-\mu)A_2=\mu(1-\mu)Y$，得到首积分的两个实相位
$$
 z_c+i z_s=\frac r\pi\int_0^{2\pi}e^{is}\left(
        [(1-\mu)d_{1,s}-\mu b_{1,s}]A_1+\frac i2 A_1^2\right)ds .
$$
对标准两余弦，令 $a_j=d_{1,j}/m+\mu b_{1,j},\ t_j=j(d_{1,j}/m-\mu b_{1,j})$，则 $z_c=0,\ z_s=r(t_2a_3-t_3a_2+a_2a_3)/2$。由原两条第一阶线的口值便可与第 2 节的全尾首积分相交。

在固定实际角 $\varphi$，$\partial_\varphi F_z/r=T_z+O(\varepsilon^3)=p\sqrt L\sin\alpha+O(\varepsilon^3)$。以 $s=\varphi-\varepsilon d_1+O(\varepsilon^2)$ 代入，因 $p\sqrt L$ 对 $\varepsilon b_{1,s}$ 的相对起导为 $1/(m+1)$，二阶系数为
$$
 -\frac Wm\left[A_2+\frac{A_1 b_{1,s}}{m+1}-d_1A_{1,s}\right].
$$
基准两余弦的真实一阶高度为 $-f\sin 2\varphi-g\sin 3\varphi$，与两余弦高度的差频实积相同。记二阶高度的 $\cos\varphi$ 系数为 $U$。用 $A_2=md_2-\mu Y$，得到
$$
 X_c=0,\qquad X_s=\frac U r+\frac{Wz_s}r-
       \frac Wm\left[\frac{A_1b_{1,s}}{m+1}-d_1A_{1,s}\right]_{\sin 1}.
$$
[R635](R635-exact-boundary-cancellation-in-double-kernel-port.md) 的真实 $K(r)$ 是其式 (5)，[R735](R735-explicit-double-kernel-core-and-true-second-order-tilt-with-dyadic-caps.md) 的正物理 $h'=W$ 取向给
$$
 \frac Ur=-\int_{r_*}^r\frac{J_0}{Wr^2}\,dr-\frac12K(r),\qquad
 2J_0=rf'g'-9f'g-4fg'+12fg/r .
$$
帽极限 $K(r_*)=0$，有限切口的 $K(r)$ 须保留。若原 R745 自然有向胞确实包含同一真实子段，可从原记录恢复这一有向 $J_0$ 积分，先把其两模归一与 $dr$ 方向改至本节的真实切口，再用 `closed_period_cut` 与第二次径积分相交。归档只给绝对包围之处须保留其区间宽度。四、五、六频的实际新驱动及全环几何仍由各自的物理量判定。
