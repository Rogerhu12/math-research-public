# R1421　原 Fourier 变换在完整 $(p-1)$ 挠点上的等变性、半点负相位与两个指定导数

设 $p=6k-1>37,\ n=p-1=2m$，几何底域为 $\overline{\mathbf F}_p$。沿 R1061 保留 $E:V^2=U^3+b,\ b=v^2=-108,\ v^p=-v,\ Q=(0,v),\ FQ=-Q$。记 $F$ 为该模型的 Frobenius，$F^2=[-p]$，$\omega=dU/(2V),\ D=d/\omega,\ D\Psi=\delta$。在 $\mathcal V=L(nO)$ 上取原线性相对 Cartier 变换 $\Phi$。对几何系数的有理函数或线性算子，$A^{(p)}$ 指对定义于 $\mathbf F_p$ 的坐标或函数基作**系数** $p$ 次共轭；在点上相应为 $A^{(p)}(FS)=A(S)^p$（函数情形）。这与线性 $\Phi$ 不同。R1061.46–59、.65 给 $\Phi(1)=1,\ \Phi^2=\iota^*$（$\iota S=-S$）及原刚化 $K(T,S)$：
$$
 \operatorname{div}_T K(T,S)=n[O]+[-FS]-p[F^{-1}S],\quad
 K(T,S)K(S,-T)=-1,\quad K(-T,-S)=K(T,S),
$$
在 $T=O$ 的一般首项为 $(-U/V)^n$；$\Phi(f)(S)\omega'=C_{\rm rel}(f(T)K(T,S)\omega_T)$。$F^{-1}$ 在此仅指几何点的唯一原像。本文用素于 $p$ 的 $E[n]$ 在整个 $\mathcal V$ 上作用。R886、R897、R1013 取六水平及 $p$-primary 的不同 theta 空间；R1395 的可分 Lang 核取阶 $p+1$ 的 $E(\mathbf F_p)$；R1419 的 $\pm Q$ 相邻行在平移前要减一个真实常数。R1326.1 已证明同一 $\Phi$ 对三个非零二挠的完整协变；本篇不重记该子群结果，新增的是整个 $E[p-1]$、半点固定相位及原两槽的完整有限读数。

## 1. 全部挠点的原 Miller 平移

对 $R\in E[n]\setminus\{O\}$，写 $g_R(T)=K(T,FR)$。因 $[p]R=R$，故 $\operatorname{div}g_R=n([O]-[R])$。于是
$$
 W_R f(T)=g_R(T+R) f(T+R)
$$
在 $\mathcal V$ 上可逆：它将截面零除子 $\operatorname{div}(f)+n[O]$ 平移 $-R$。记 $J=S-FR$，则
$$
 \boxed{\quad \Phi(W_R f)(J)=-\frac{\Phi(f)(J+FR)}{K(J,R)} .\quad} \tag{1421.1}
$$
事实上在源轴上，$g_R(T)K(T-R,J)/K(T,S)$ 的整个除子为零。$O,R$ 处的 $n$ 项相消；另一个简单零的位置是 $R-FJ=-FS$，因为 $F^2R=-R$；移动后的 $p$ 重极是 $R+F^{-1}J=F^{-1}S$。一般 $S$ 时在 $T=O$ 取刚化值 $K(-R,J)=-1/K(J,R)$。源作可分平移后相对 Cartier 可交换到目标平移，不变微分及标量输出不变，得 (1421.1)。有理等式随后延拓至有定义的各标记。$R=O$ 直接以恒等平移处理。

## 2. 半点零除子和离散 Fourier 基

选 $R\in E[n]$ 使 $R,FR$ 构成 $\mathbf Z/n$ 基。此选择总存在：每个奇 $\ell\mid n$ 的 $E[\ell]$ 上 $F$ 有迹零、行列式 $p=1\bmod\ell$，因而非标量。在 $E[2]$ 上，$U^3=-b$ 在 $\mathbf F_p$ 恰有一根，另两根被交换，$F$ 同样非标量。非标量的二维算子必有向量与其像无关（否则用两个基向量和其和即得标量）。分别提升各 $\ell$ 的基向量到相应 $\ell$-primary 分量，以中国剩余合并；各局部的对应行列式均为单位。

任取 $2R_2=R$，它有阶 $2n$：若 $nR_2=O$，则 $(n/2)R=O$ 与 $R$ 本原矛盾。$H=\langle R\rangle$，$R_2+H$ 中各点不在 $E[n]$，且在反演下配成 $m$ 对；$R_2+jR$ 的反点对应 $-j-1\bmod n$。定义首一偶函数
$$
 \vartheta_0=\prod_{j=0}^{m-1}\big(U-U(R_2+jR)\big).
$$
其截面零除子恰为 $R_2+H$，各点单；其函数极只在 $O$，阶 $n$。故 $W_R\vartheta_0$ 为它的常倍数，准确置
$$
 Xf(T)=\frac{\vartheta_0(T)}{\vartheta_0(T+R)}f(T+R)=\alpha W_Rf(T),\qquad
 \alpha=\frac{\vartheta_0(-Q)}{K(-Q+R,FR)\,\vartheta_0(-Q+R)}.
$$
$\alpha$ 在所列点取单位，因为非零三挠与 $E[2n]$ 不交。该定义立即给 $X^n=1,\ \iota^*X\iota^*=X^{-1}$。令
$$
 Y=\Phi X\Phi^{-1},\quad
 Yf(T)=-\alpha\,f(T+FR)/K(T,R),\quad
 \vartheta_j=Y^j\vartheta_0\quad(j\in\mathbf Z/n);
$$
于是 $Y^n=1,\ \iota^*Y\iota^*=Y^{-1},\ \iota^*\vartheta_j=\vartheta_{-j}$。第二式用 (1421.1)。由于 $X,Y$ 在截面零除子上只是两个可交换平移，它们的交换子是常标量（或直接比较两个平移后的乘数除子）；写 $XY=\zeta YX$。由 $X^n=1$ 知 $\zeta^n=1$。若 $Xf=f$，则 $f/\vartheta_0$ 对 $H$ 不变，只在 $R_2+H$ 可有各一个单极；它降到 étale 商椭圆 $E/H$ 的函数，至多一个单极，故为常数。于是 $X=1$ 的特征线恰是 $\langle\vartheta_0\rangle$。若 $\zeta^h=1$，则 $\vartheta_h$ 也在此线，而其零除子是 $R_2+H-hFR$，故 $hFR\in H$，即 $h=0\bmod n$。因此 $\zeta$ 为本原 $n$ 次单位根，属于 $\mathbf F_p$；$\vartheta_j$ 分别为不同 $X$-特征值 $\zeta^j$ 的非零向量，由 $\dim\mathcal V=n$ 知它们成基。

$\Phi\vartheta_0$ 被 $Y$ 固定，所以各 $\vartheta_i$ 坐标全等。又 $\Phi Y\Phi^{-1}=X^{-1}$，遂得
$$
 \Phi\vartheta_j=c\sum_{i=0}^{n-1}\zeta^{-ij}\vartheta_i,\qquad
 nc^2=1.                                                         \tag{1421.2}
$$
第二式由 $\Phi^2\vartheta_0=\vartheta_0$。这个 $c$ 的实际符号在 §4 由 $\Phi(1)=1$ 确定。

## 3. 固定负相位的来源

$T_2=mFR$ 是 $\langle R\rangle$ 之外的非零二挠。对每个 $r=R_2+jR+T_2$，在 $S=Fr$ 用原核有
$$
 \operatorname{div}_T(\vartheta_0(T)K(T,Fr))
     =\sum_{a\in R_2+H}[a]+[pr]-p[r].
$$
$r$ 不在 $R_2+H$，且 $pr-r=nr=mR\ne O$。实际极阶恰为 $p$。反射 $T\mapsto 2r-T$ 保持上述零除子和极除子：$2r=(1+2j)R$ 且 $2(pr-r)=0$。源函数在反射下被一常数所乘；反射固定 $r$ 且在切线上取负，其 $p$ 阶极迫此常数为 $-1$。源函数再乘 $\omega$ 后反而不变。可分反射与相对 Cartier 的相容性，给目标反射固定输出 $\Phi(\vartheta_0)(Fr)\omega'$；目标不变微分在反射下取负，所以此标量为零。随 $j$ 变给 $n$ 个不同的零，已达到非零截面可有的全部次数。因此
$$
 \operatorname{div}_0^{\rm section}(\Phi\vartheta_0)
       = FR_2+mR+\langle FR\rangle,
 \qquad
 \Phi\vartheta_0(Fr)\ne0\quad(r\in R_2+H).
                                                                    \tag{1421.3}
$$
这里实际使用 $F(mFR)=-mR=mR$，并且原及像的两个核运算均无额外相位。

另一方面 $\vartheta_0^{(p)}$ 的零除子为 $FR_2+\langle FR\rangle$，所以存在唯一 $B\ne0$ 使
$$
 \vartheta_0^{(p)}=B X^m\Phi\vartheta_0=B\Phi\vartheta_m.
$$
$Y X^m=\zeta^{-m}X^mY=-X^mY$，故 $Y\vartheta_0^{(p)}=-\vartheta_0^{(p)}$。$X^{(p)}\vartheta_0^{(p)}=\vartheta_0^{(p)}$，而 $X^{(p)}$ 与 $Y$ 在几何截面除子上都是平移 $-FR$，相差常标量。由此锁定
$$
 \boxed{\quad Y=-X^{(p)},\quad Y^{(p)}=-X^{-1},\qquad
     \vartheta_j^{(p)}=B(-1)^j\Phi\vartheta_{j+m}. \quad}             \tag{1421.4}
$$
第二式中 $F^2R_2=-pR_2=-R_2-mR\in R_2+H$，因此 $F^2$ 保持整个 $R_2+H$；反演也保持它。首一多项式给严格的 $\vartheta_0^{(p^2)}=\vartheta_0$。结合 $F^2R=-R$ 与 §2 的精确商式得 $X^{(p^2)}=X^{-1}$。最后对 $\vartheta_j=Y^j\vartheta_0$ 作共轭并用 $X^{-j}\Phi=\Phi Y^j$ 即得。又 $Y^{(p^2)}=Y^{-1}$，故 $\vartheta_j^{(p^2)}=\vartheta_{-j}$。定义
$$
 P_0=\vartheta_0,\quad P_m=\vartheta_m,\quad
 P_j=\vartheta_j+\vartheta_{-j}\ (0<j<m)
$$
时，$P_j$ 是 $\mathbf F_{p^2}[U]$ 中次数至多 $m$ 的一组基（偶子空间以 $1,U,\ldots,U^m$ 为基）。更换任意一个 $R_2$ 可能更换 $R_2+H$，上述论证对每个选择都适用。

## 4. 原数据的完整有限读数

对原 $\mathbf F_p$ 偶函数 $f\in\mathcal V$，写 $f=\sum_{j=0}^{n-1} t_j(f)\vartheta_j=\sum_{j=0}^m t_j(f)P_j$，其中 $t_{-j}=t_j$，且由上节 $t_j(f)\in\mathbf F_{p^2}$。固定**同一原点标记** $T_0=-Q$（此处是非零三挠，非椭圆单位元）。以 $X$ 的特征投影在 $T_0$ 取值：
$$
 t_j(f)=\frac{\vartheta_0(T_0)}{n\,\vartheta_j(T_0)}
      \sum_{l=0}^{n-1}\zeta^{-lj}
              \frac{f(T_0+lR)}{\vartheta_0(T_0+lR)}.                 \tag{1421.5}
$$
这里 $n$ 是单位；$T_0+lR$ 均不是 $E[2n]$，而各 $\vartheta_j$ 的零极都在 $E[2n]$。$Y$ 的实际有限表达还可用
$$
 \vartheta_j(T)=(-\alpha)^j\,
   \frac{\vartheta_0(T+jFR)}{\prod_{a=0}^{j-1} K(T+aFR,R)}
 \qquad(0\le j<n).
$$
在所用 $T_0$ 及其栅格点，$K$ 的零极亦只来自 $E[n]$，不需要移去任何无定义值。所有函数与算子坐标均可在 $\mathbf F_{p^4}$ 取值：$F^4$ 对任意 $R\in E[n]$ 和 $R_2\in E[2n]$ 固定，因为 $p^2=(n+1)^2\equiv1\bmod 2n$；$T_0$ 在 $\mathbf F_{p^2}$。上节还将实际偶基、偶源系数进一步降至 $\mathbf F_{p^2}$。

由 $f^{(p)}=f$，对其 $\vartheta$ 展开使用 (1421.4)，再作用 $\Phi$ 并用 $\Phi^2=\iota^*$、$t_{-j}=t_j$，得到
$$
            \Phi(f)=B\sum_{j=0}^m (-1)^j t_j(f)^p P_{m-j}(U).
                                                                     \tag{1421.6}
$$
标量、根及其符号都可由原刚化读取：$\zeta=(XY\vartheta_0)(T_0)/(Y\vartheta_0)(T_0)$；由 $\Phi(1)=1$ 在 (1421.2)、(1421.6) 中分别得
$$
 c^{-1}=\sum_{i,j=0}^{n-1}\zeta^{-ij}t_j(1)\vartheta_i(T_0),\qquad
 B^{-1}=\sum_{j=0}^m(-1)^j t_j(1)^p P_{m-j}(0).
$$
两分母非零由 (1421.2)、(1421.4) 所构造的 $c,B$ 本身非零及此单位读数保证。未另取任一平方根来替换它们。

最后将 (1421.5) 的 $f$ 取为 $U^m$，记
$$
 L_a=B\sum_{j=0}^m(-1)^j t_j(U^m)^p P_{m-j}^{(a)}(0)
 \qquad (a=1,4),
$$
其中右边撇号或上标 $(a)$ 表示一元多项式关于 $U$ 的普通导数。R1061.65–74 在原 $\omega$ 与 $T_0=-Q$ 上给 $D\Phi(U^m)=e,\ D^4\Phi(U^m)=16ve+4\delta^2K_4$。此处 $DU=-2v,\ D^2U=D^3U=0,\ D^4U=48b$，代入 (1421.6) 的链式求导恰有
$$
 \boxed{\quad e=-2v L_1,\qquad 16ve+4\delta^2K_4=48bL_1+16b^2L_4 .\quad} \tag{1421.7}
$$
例如 $f(Q)=0$ 只给 (1421.5) 中源点 $l=0$ 的那一个真零。$e=0$ 时 $K_4=4b^2 L_4/\delta^2$。两个指定读数是否同时为零，仍须对同一组 $t_j(U^m)$ 及两个 $P_{m-j}$ 导数作证。式 (1421.6) 中的系数共轭与移位均保持在式内。

全文纸证。原来源是 R1061 §§16–20 的刚化、互易、线性平方与指定 jet；本篇的阶 $p-1$ theta 交换、半点余类、相位及两有限和均在上述原椭圆上推导。

审计：o1_theta_resume 作原群推导和整库定向去重；root 全文独立纸核全部核除子、精确标量升、特征线和离散 Fourier 公式、反射的极阶与目标微分号、两次系数共轭及两个原导数的链式常数，并回读 R1326.1 和 R1061.74。未以有限域 Hermitian 形式作正定性，未运行数学程序。
