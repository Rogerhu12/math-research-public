# 三个转号点的两段独立作用量与全高偶角模

设一张正则旋转帽的高度经线满足 $f''=qf$，且末圈 $f'=0$。有限分段仿射的连续势 $q$ 的符号依次为 $-,+,-,+$，三个转号点都在斜率非零的某段内部，结尾 $q>0$。在首负段，正则极盘各偶模 $n\ge4$ 可令 $U_n,U_n'>0$。以下估计沿完整解 $U_n''+\nu^2qU_n=0$，$\nu=\sqrt{n^2-1}$。记两个正区的真实作用量分别为
$$S_1=\int_{\text{第一正区}}\sqrt q\,dd,\qquad S_2=\int_{\text{第二正区}}\sqrt q\,dd.$$
若 $S_1=\pi/10$、$S_2=\pi/20$，则存在可计算的 $N$，使所有偶 $n\ge N$ 的末端 $U_n'\ne0$。结论也适用于任意使 $\inf_{n\in2\mathbb N}\operatorname{dist}(nS_1,\pi/2+\pi\mathbb Z)>0$ 及 $\inf_{n\in2\mathbb N}\operatorname{dist}(nS_2+\pi/4,\pi/2+\pi\mathbb Z)>0$ 的两段作用量。只控制其和不提供这两个距离。

## 第一正区与第二个转号点

每个转号段使用真实仿射Airy基，正区使用 $w=q^{1/4}U$、$dz=\sqrt q\,dd$ 的二维相位向量 $(w,w_z/\nu)$。固定一个转号段在正端的作用量长度 $Z=2q_{\rm pos}^{3/2}/(3|q'|)>0$。真Airy的Ai相位距 $\nu Z+\pi/4$ 至多 $5/(36\nu Z)$，且Ai、Bi两相位向量的范数比及其倒数均至多 $\exp(5/(36\nu Z))$。这是[单转号计算](R940-a-piecewise-Airy-meridian-gives-an-all-angular-bound-for-the-complete-linear-reflection-problem.md)的局部估计；反向段只改变导数坐标的符号。每个不碰零的正仿射段的相位余至多
$$ {5|q'|\over24\nu}|q_{\rm left}^{-3/2}-q_{\rm right}^{-3/2}|,$$
正段结点的额外相位余至多 $|\Delta q'|/(4\nu q^{3/2})$。后者因为 $(w,w_z/\nu)$ 在点上作导数分量剪切，剪切参数从零增到该值的相位导绝对值不超过1。

初始负段的真解与其导数同号，故进入首转号的Ai、Bi系数满足 $|b/a|\le h_1(\nu)$。一般记
$$h_j(\nu)=\max\left\{ {\operatorname{Ai}(X)\over\operatorname{Bi}(X)},
 { -\operatorname{Ai}'(X)\over\operatorname{Bi}'(X)}\right\},\qquad
 X={-q_{\rm neg}}(\nu/|q'|)^{2/3}>0,$$
$q_{\rm neg}$ 取第 $j$ 转号段真实负端。两个比值均随 $X$ 下降至零。第一转号输出比纯Ai多至多 $\arcsin[h_1\exp(5/(36\nu Z_1))]$ 的相位（括号须小于1）。把该误差、首转号纯Ai余、第一正区中间各段与结点余、第二转号正端Ai余、$(n-\nu)S_1=S_1/(n+\nu)$ 相加为 $E_1(n)$。

在第二转号段的正端把实际进入状态记为 $P$，反向纯Ai与纯Bi状态记为 $A,B$。正向纯振荡近似为 $(\sin\alpha,\cos\alpha)$，反向Ai为 $(\sin\beta,-\cos\beta)$，其中 $\alpha+\beta=\nu S_1+\pi/2$。两单位向量的行列式首项为 $-\cos(\nu S_1)$。故对偶 $n$，当 $E_1<\pi/10$ 时，
$$|\sin\angle(P,A)|\ge g_n=\sin(\pi/10-E_1).$$
这里 $nS_1=n\pi/10$ 距 $\pi/2+\pi\mathbb Z$ 至少 $\pi/10$。若 $P=c_A A+c_B B$，用同一相位向量的两个真行列式相除给
$$|c_A/c_B|\le {\|B\|\over g_n\|A\|}
             \le \exp(5/(36\nu Z_2))/g_n.$$
这一步同时控制系数零点及实际导数方向，不以传播相位间的符号猜测增长支。若
$$h_2(\nu)\exp(5/(36\nu Z_2))<g_n,$$
则在第二转号段的负端 $c_B\operatorname{Bi}$ 及其真实高度导数都严格支配Ai项。此处 $X$ 向右增加，Bi与其高度导数同号。因此真 $U,U'$ 同号。接下来的负区满足 $U''=\nu^2|q|U$，同号一直保持到第三转号的负端。这个论证不要求中间解的绝对大小统一，避免了在禁区比较两个指数大数的相消。

## 第二正区、终端与有限部分

第三转号重新拥有真正的同号初值，直接用上面 $h_3$ 的Ai估计。将其 $\arcsin$ 余、纯Ai余、末正区各段和跳点余、终Neumann剪切 $|q'(D)|/(4\nu q(D)^{3/2})$、$S_2/(n+\nu)$ 相加为 $E_2(n)$。对偶 $n$，$n\pi/20+\pi/4$ 距Neumann零线 $\pi/2+\pi\mathbb Z$ 至少 $\pi/20$。所以 $E_2(n)<\pi/20$ 排除 $U'_n(D)=0$。上述各误差单调趋零，且 $h_j$ 严格下降；检查一个足够大的偶整数即可付清以上整个尾部，而 $4,6,\ldots,N-2$ 须以真实初值逐一核验。若输入是严格同一个有向参数盒根，使用其真实两作用量等式，其他常数取整盒最坏界。当前独立两作用量实验的[真实输入](../computations/prescribe-two-separate-oscillatory-actions-on-the-thick-fifth-order-meridian-20261209/request.json)从较宽五阶候选派生。对单一记录的浮点近根不能直接宣称全部高模均有固定缝隙。
