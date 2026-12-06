# R2033：原半阶缺失的有效算术限制与素数零密度

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。对任意原商域和有理 $J$，固定有理 $B$ 时可计算阈值以上且 $\sum_{r\mid p+1}1/r\le B$ 的全部原点都实现半阶旋转。至少有一个原点缺半阶的素数，在全部素数中自然密度为零。这里判别的是同一原邻点轨的成分缺失；其余素数仍可能携带异常曲线，此结论并不是 Serre 一致性的完成。


取非 CM 原曲线 $E/\mathbf Q$、异常素数 $p>37$。令 $N=p+1$，$H$ 为原射影 $p$ 域，$C$ 为阶 $N$ 的实际非裂 Cartan 旋转群，$A_{J,p}$ 是 [原六层有理伴随和全局线标记](../notes/2026-12-07-the-true-half-order-neighbors-and-the-ordinary-logarithm.md)中的曲线。将“缺失”限定为同一原 $p$ 线邻点轨在 $A_{J,p}(H)\otimes\mathbf Q$ 中缺少精确阶 $N/2$ 的旋转成分。全程允许任意有理 $J$ 和原商 $K$，只按素数每次计一次。

**定理。** 对任意固定有理 $B>0$，有可计算的 $p_0(B)$，满足
$$
 p>p_0(B),\qquad \sum_{r\mid p+1,\ r\ {\rm prime}}\frac1r\le B
 \quad\Longrightarrow\quad
 \text{每个原点都实现精确阶 }(p+1)/2 .
 \tag{1}
$$
因此若一列趋于无穷的原素数各有一个缺失点，则 $\varphi(p+1)/(p+1)\to0$。所有至少有一个缺失点的素数在全部素数中自然密度零。在其余每个原素数上真半阶新增的至少 $\varphi((p+1)/2)$ 维秩和对每个精确阶特征的中央零均见前引文。原始秩或这类中央零本身未给出这样的素数上两维表示必满的结论。

## 一、有限多项式条件的特征零交

前引文已排除缺失点的两种堆栈余 $j$。它还给一个明确的整数（只需清 $2,3$ 的分母）微分多项式递推。写 $D x=2y,\ Dy=3x^2,\ Df=g,\ Dg=-xf/4$，令
$$
 P_k=(f^2D)^{k-1} f^2,\qquad f(0)=1,\qquad y^2=x^3-1/108 .
$$
对每个固定 $k$，只要 $p>k+5$，若原精确阶 $N/(N,k)$ 缺失，则该原点的 $P_k=0$ mod $p$。这里使用同一基点的 $\bar x_{\rm source}$ 与相同拉梅解，不能针对各 $k$ 改换 Möbius 参数。所需 KS 展开保至 $Y^{p-2}$、对数第 $p$ 项的纯频率相消及 Lagrange 反演均在前引文与[R2027](../notes/2026-12-07-three-original-neighbor-coefficients-and-the-fixed-lame-equation.md)逐阶证明，任一固定 $k$ 只需上述截断。$P_2=2f^3g$，故半阶缺失给 $g(0)=0$。

以下先证纯特征零引理。若 $\mathcal S$ 是任一满足 $\sum_{r\in\mathcal S}1/r<\infty$ 的素数集，称正整数 $n$ 为自由的，指没有 $\mathcal S$ 中的素因子。则
$$
 y^2=x^3-1/108,\quad xy\ne0,\quad P_{2n}(x,y,1,0)=0
 \quad(n\ \text{自由})
 \tag{2}
$$
在 $\mathbf C$ **无解**。引理不要求 $x,y$ 代数，且一个给定 $\mathcal S$ 中的素数可以有无穷多个。

## 二、复上同一截面的解析延拓

假设 $(x,y)$ 满足(2)。在六标记曲线之内部取 $\tau_0\in\mathfrak H$ 及其标记实现这一点。具体 $L=\lambda(1-\lambda), h^3=L,\ x=(1-L)/(9h^2),\ dZ=d\lambda/h^2,\ y=(dx/dZ)/2$；$j=1728\cdot108\,x^3$。在 $j\ne0,1728$ 的纤维，可用 $h\mapsto\zeta_3h$ 与 $\lambda\mapsto1-\lambda$ 选中所需的 $x,y$，故没有遗漏解析支。$Z$ 取基点值零。其微分拉回上半平面是非零常数乘 $\eta(\tau)^4\,d\tau$。例如，利用 $\lambda'(\tau)=\pi i\,\theta_3^4\lambda(1-\lambda)$、$\lambda=\theta_2^4/\theta_3^4,\ 1-\lambda=\theta_4^4/\theta_3^4,\ \theta_2\theta_3\theta_4=2\eta^3$ 即得。复 Legendre 周期方程 $v''+(L'/L)v'-v/(4L)=0$ 的两个独立周期的比是 $\tau$ 至一个常数 Möbius 变换；其 Schwarzian 由 R2027 的同一计算给 $\{\tau,Z\}=x/2$。这也可从 Legendre 微分对同一对整同调圈积分而得。

取 $\tau$ 的唯一 Möbius 参数 $T$ 使
$$ T(\tau_0)=0,\qquad dT/dZ(\tau_0)=1,\qquad d^2T/dZ^2(\tau_0)=0 .$$
于是 $f=(dT/dZ)^{-1/2}$ 的基点初值是 $(f,g)=(1,0)$，且 $f''=-xf/4$。逆函数记为 $Z(T)=\sum a_k T^k$，有 $k!a_k=P_k(x,y,1,0)$。$Z(T)$ 在 $T(\mathfrak H)$ 上单值全纯（若 $\infty$ 在此域则在那里取球面局参）。此域的边界是广义圆，而且**没有边界弧可解析延拓**。对每个有限有理尖 $a/c$，$\eta$ 的模变换给
$$ |\eta(a/c+iv)^4|\ll_c v^{-2}\exp(-c_1(c)/v),\qquad c_1(c)>0 .$$
若 Abel 原函数跨过此点解析，其非零导函数就会有无限阶零点，矛盾。稠密的这些有理尖也排除任何边界点处的解析延拓。

我们证明 $T(\partial\mathfrak H)$ 不是以原点为心的圆。若是，则所含原点的 $T(\mathfrak H)$ 是其内盘，必有 $T=C(\tau-\tau_0)/(\tau-\bar\tau_0)$。因 $T''_Z(\tau_0)=0$，链式法则给
$$
 \frac{i}{\Im\tau_0}=\frac{T''_\tau}{T'_\tau}(\tau_0)
  =\frac{Z''_\tau}{Z'_\tau}(\tau_0)
  =(\pi i/3)E_2(\tau_0).
$$
末式直接由 $\eta$ 乘积微分。因此 $E_2^*=E_2-3/(\pi\Im\tau)$ 在 $\tau_0$ 为零。模变换后只需看标准基本域 $|\Re\tau|\le1/2,\ |\tau|\ge1$。置 $\rho=e^{-2\pi v}$，$v=\Im\tau\ge\sqrt3/2$，$\rho<1/200$。因 $|\sin(n\theta)|\le n|\sin\theta|$ 且 $\sum_{n\ge2} n\sigma_1(n)\rho^{n-1}<1$（用 $\sigma_1(n)\le n^2$），$E_2^*$ 的虚部只可能在 $\Re\tau=0,\pm1/2$ 消失。在第一竖线上 $1-3/(\pi v)-24\sum\sigma_1(n)e^{-2\pi n v}$ 严格增。在后两线上其导数至少
$$\frac{3}{\pi v^2}-48\pi\sum_{n\ge1}n\sigma_1(n)e^{-2\pi n v}>0.$$
确切地 $v^2e^{-2\pi n v}$ 对所有 $n\ge1$ 均递减，且在 $v_0=\sqrt3/2$，用 $\rho<1/200$ 得 $16\pi^2v_0^2\sum n^3\rho^n<0.7$。$E_2^*$ 是权二实解析模形式，两个椭圆点 $i,e^{2\pi i/3}$ 都为零。单调性证明它们是全部零点。因 $xy\ne0$ 已排除这两纤维，得到矛盾。

因此 $Z(T)$ 的 Taylor 级数有有限正收敛半径，其收敛圆上**恰一个奇点**：非同心圆或直线有唯一离 $T=0$ 最近的边界点，余下各点都在该半平面的 Möbius 像内部。这里无需假设最近点本身是有理尖，它的任何开邻域都含不能延拓的有理尖。

## 三、支撑的最大密度与有效算术筛

用 Fabry–Pólya 的间隙定理。若最初半径归一为一的复幂级数支撑在整数集 $\Lambda$，且其最大密度 $D_2(\Lambda)<1$，则每段长度大于 $2\pi D_2(\Lambda)$ 的圆弧有一个奇点。所用密度是先固定 $h>0$ 取区间 $[t,(1+h)t]$ 的计数比例的上极限，再取 $h\downarrow0$。普通密度存在的集合，其该最大密度等于普通密度。此版本只要求 $\limsup |a_n|^{1/n}=1$，对复系数没有正性或系数正则变化的要求。见 Eremenko 的 [Densities in Fabry's theorem, pp. 1–3, Corollary 2 及其后等价刻画](https://www.math.purdue.edu/~eremenko/dvi/fabry4.pdf#page=2)，及 Pólya [Untersuchungen über Lücken und Singularitäten von Potenzreihen](https://doi.org/10.1007/BF01180553)。

自由 $n$ 的普通密度为 $b=\prod_{r\in\mathcal S}(1-1/r)>0$。对有限前段用 CRT，截掉的尾在 $[1,X]$ 的个数至多 $X\sum_{r>R,r\in\mathcal S}1/r$。故所有 $2n$（$n$ 自由）的补集有普通密度 $1-b/2<1$。(2) 将 $Z(T)$ 的整个 Taylor 支撑包含在此补集。间隙定理强迫每段充分长的弧都有奇点，与第二节的唯一奇点矛盾。引理得证。

给定有理 $B$，以下算法不需先知道任何复杂零点或素数。逐次增加 $L$，枚举不大于 $L$ 的素数的子集 $S$，使 $2\in S$、$\sum_{r\in S}1/r\le B$。对每个 $S$，在 $\mathbf Q[x,y,u]$ 上计算
$$
 (\,y^2-x^3+1/108,\ uxy-1,\ P_{2n}(x,y,1,0)\ (n\le L,\ (n,\prod_{r\in S}r)=1)\,).\tag{3}
$$
若所有理想均为单位理想，取其各自 Bézout 证书并清分母。把 $2L+5,37$ 和这些非零证书整数的素因子全部放入阈值。若始终不停止，由有限型集合的对角抽取，存在极限素数集 $\mathcal S$ 满足倒数和 $\le B$，且其全部有限子条件均生成真理想：有限个自由指标的素因子只依有限个标志，最终稳定。由 Hilbert 零点定理，全部条件在 $\mathbf C$ 有共同解（若 $1$ 在所生理想中，本来就有有限证书），反于第一至三节。因此算法必停。对超过阈值的原缺失点，取 $S=\{r\le L:r\mid p+1\}$，第一节使(3)的每个生成元在同一原有限域点为零，与清整证书矛盾。这证明(1)。又 $-\log(1-1/r)=1/r+O(1/r^2)$，即得上述 Euler 函数结论。算法给逐个 $B$ 的有效性，本稿未执行求具体阈值的计算。

最后说明素数密度，不把取极限后的可数并当成有限筛。若存在正素数上密度的缺失点见证素数集合，沿达到正上密度的子列取这些素数于有限个可逆剩余类的经验测度极限，再对一切模数对角抽取；模数的有限个素因子可忽略。由有限进程的素数定理，该非零极限测度受 $\widehat{\mathbf Z}^{\times}$ 的 Haar 测度支配（若归一成概率则支配常数为上密度的倒数）。Haar 测度下
$$ \int \sum_{r:\ a\equiv-1\bmod r}1/r\, da
        =\sum_r 1/(r(r-1))<\infty.$$
可在极限测度支撑取一个 $a$ 使其相应素数集有有限倒数和，并取见证素数 $p_j\to\infty$ 在每个固定模数的可逆剩余类上趋于 $a$。每个自由 $n$ 的素因子有限，故 $(p_j+1,n)=1$ 最终成立；第一节给(2)每个有限子族在无穷多特征有解。若其在 $\mathbf C$ 无解，清分母的有限 Bézout 证书会排除这些大特征。遂再得(2)的复解，矛盾。这个密度结论不要求逐素的倒数和在弱极限中连续。