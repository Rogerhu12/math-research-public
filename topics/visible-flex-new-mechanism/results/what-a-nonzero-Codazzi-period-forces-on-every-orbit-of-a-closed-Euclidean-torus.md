# 欧氏闭环面上的非零 Codazzi 周期强制外在平均曲率沿叶变化

设 $F$ 是连通闭定向环面在 $\mathbb R^3$ 中的 $C^2$ 浸入，给定自由有效的内在等距圆作用。用其正交横向弧长 $u$ 和固定周期 $s\pmod P$，有 $g=du^2+a(u)^2ds^2$，$a>0$。允许横向一圈带常数角扭转。取 $e_1=F_s/a,e_2=F_u,n=e_1\times e_2$，记 $L=h_{ss},M=h_{su}$。此前已证 $\mathcal J=a\int_0^P M\,ds$ 不随 $u$ 改变。本文给它在真实欧氏闭合下需要的外在振幅；结论对嵌入也成立。 [弱 Codazzi 与非分离通量](R935-Codazzi-flux-and-transverse-closing-of-constant-torsion-binormal-ribbons.md)

## 空间转动场和每圈约束

当材料场 $W=F_s$ 作用时，其瞬时转动场是
$$
 Y=M e_1-(L/a)e_2-a'n .
$$
直接由 $F_{ss}=-aa'e_2+Ln,\ F_{su}=a'e_1+Mn$ 得 $dW=Y\times dF$。沿每一闭轨的两个周期公式分别为
$$
 \oint Y\times dF=0,\qquad \oint Y\cdot dF=\mathcal J .
$$
第一个是 $W$ 的三分量首尾相同，第二个是另一标量积分。真常挠率窄带已在每条物理闭轨上同时实现前者为零、后者非零。若材料运动为欧氏 Killing 运动，则 $Y$ 为常向量 $\omega$，真实 $\mathbb R^3$ 闭轨 $\oint dF=0$ 强制 $\mathcal J=0$。

以 $\overline{v}=P^{-1}\int v\,ds$ 表示一圈均值。对任意固定向量 $\omega$，从 $\mathcal J=\int (Y-\omega)\cdot F_s\,ds$ 得
$$
 \inf_\omega\left(P^{-1}\int |Y-\omega|^2\,ds\right)^{1/2}\ge {|\mathcal J|\over Pa}.
$$
真实常挠率核有 $P=L_{\rm curve}$、$|\mathcal J|=|\tau|P$。因此每条回程轨都必须保有至少 $|\tau|/a$ 的上述振幅。

## 全闭平均曲率的定量必要条件

定义真实平均曲率 $H_m=\operatorname{tr}_g h/2$，取 $dy=du/a$，其横向总周期为 $T=\oint du/a$。以下所有 $L^2$ 范数的测度是一个扭周期基本域上的 $ds\,dy$。令
$$
 B=\sup\sqrt{2a'^2+(L/a)^2+M^2}.
$$
若 $|\kappa_1|,|\kappa_2|\le k$，则 $B^2\le\sup(2a'^2+a^2k^2)$，因为 $(L/a,M)$ 是 $aSe_1$ 的两个坐标。完整定量结论为
$$
 {2\pi|\mathcal J|\sqrt T\over P^{3/2}}\ \le\
 B\left(2\|a^2\|_\infty+{P\over2\pi}\|(a^2)_y\|_\infty\right)
 \|H_m-\overline{H_m}\|_{L^2(ds\,dy)} . \tag{1}
$$
它只需 $C^2$ 浸入的一阶度量正则和弱 Codazzi，不要求平均曲率可微。

先将转动场里的两个二阶系数取均值，令 $Y_*=\overline M e_1-(\overline L/a)e_2-a'n$。仍有 $\int Y_*\cdot F_s\,ds=\mathcal J$。沿 $s$ 对 $Y_*$ 求导不必微分 $h$，因为它的两个系数是该圈的常数。利用 $e_{1,s}=-a'e_2+(L/a)n,\ e_{2,s}=a'e_1+Mn,\ n_s=-(L/a)e_1-Me_2$，得到
$$
 (Y_*)_s=-(M-\overline M)e_{1,s}+((L-\overline L)/a)e_{2,s}.
$$
由 $\oint dF=0$、Cauchy–Schwarz 及周期 $P$ 的 Wirtinger 不等式，
$$
 |\mathcal J|\le a\sqrt P\,\|Y_*-\overline{Y_*}\|_{L^2(ds)}
 \le {P^{3/2}B\over2\pi}
 \|(h_{sy}-\overline{h_{sy}},h_{ss}-\overline{h_{ss}})\|_{L^2(ds)}.
$$
这里 $h_{sy}=aM$。对横向一圈取平方积分即给 (1) 所需的第一半。

在 $z=s+iy$ 中写 $Q=h_{zz}=(h_{ss}-h_{yy}-2i h_{sy})/4$。弱 Codazzi 的两实式正是 $\partial_{\bar z}Q=a^2\partial_z H_m/2$。该式也可把光滑公式中的一阶导改为分布导来验证，乘数 $a^2$ 是 $C^1$，其余系数连续。角均值和两个分布导可交换。令 $f=H_m-\overline{H_m},\ U=Q-\overline Q$，则
$$
 \partial_{\bar z}U=\tfrac12\{\partial_z(a^2f)-(\partial_z a^2)f\}.
$$
在所有非零 $s$ 模上，平坦扭格 $(P,0),(\alpha,T)$ 的 Fourier 波矢第一分量为 $2\pi m/P$，$m\ne0$。因此 $\|\partial_{\bar z}^{-1}\partial_z\|_{2\to2}=1,\ \|\partial_{\bar z}^{-1}\|_{2\to2}\le P/\pi$。两右项都只有这种角模；平移扭转不改变估计。故
$$
 2\|U\|_2\le\left(\|a^2\|_\infty+{P\over2\pi}\|(a^2)_y\|_\infty\right)\|f\|_2 .
$$
由 $h_{ss}-\overline{h_{ss}}=a^2 f+2\Re U$ 与 $h_{sy}-\overline{h_{sy}}=-2\Im U$ 得 (1)。

若 $H_m$ 沿每条轨道恒定，$U=0$，进而 $h$ 与 $g$ 都不随 $s$ 改变。由曲面基本定理的唯一性，每个角平移在连通浸入的通用覆盖上由单一 proper 欧氏刚体实现；选定一处的有向标架确定这些刚体，首尾周期使它们构成圆作用并下降到曲面。特别地 $\mathcal J=0$。本结论也可与附平均曲率保持假设的 Einstein 边界对称延拓定理对照。真核在 $u=0$ 有 $H_m=\pm\kappa(s)/2$，确有角向变化。调和凝聚势和这里的外在平均曲率是不同函数。 [Anderson 原论文 Theorem 1.1](https://arxiv.org/abs/0704.3373)

## 哪些闭合条件单独不够

取平直三维流形 $\mathbb R^2\times(\mathbb R/2\pi p\mathbb Z)$，$p>0$，$R>r>0,\ 2r<2\pi p$。下式给出其中真正紧嵌入的环面：
$$
 F(s,v)=((R+r\cos v)\cos s,(R+r\cos v)\sin s,\ r\sin v+ps\pmod{2\pi p}),
 \qquad s,v\pmod{2\pi}.
$$
前两坐标因径向距离正而确定 $s$ 和 $r\cos v$；同一 $s$ 下第三坐标差的绝对值至多 $2r<2\pi p$，故也确定 $r\sin v$。两导线性无关，因为 $F_s$ 有非零周向分量，而 $F_v=-r\sin v\,e_r+r\cos v\,e_z$ 始终非零。$v=0$ 处两法曲率的乘积正、$v=\pi$ 处负，且混合第二项在两处为零。材料的 $s$ 平移是自由螺旋作用，转动场 $Y=e_z$。取正交横向参数不改变沿该轨的积分，在欧氏提升内算得 $|\mathcal J|=|\oint e_z\cdot dF|=2\pi p$。这里提升一圈发生真实平移 $2\pi p\,e_z$。因而完整双周期的 Gauss–Codazzi 张量、紧环面拓扑、正负曲率以及在平直商空间中的嵌入都未强制该周期为零。这个例子没有欧氏 $\mathbb R^3$ 闭合。

文献中的 CMC 力和力矩使用环境 Killing 场，守恒量还含以常平均曲率加权的 cap 积分。它们的守恒假设和被积量都异于本题的 $\mathcal J$。Han–Lin 的欧氏环面判据还假设总正曲率 $4\pi$ 和两条 clean 零曲率曲线。本次核查没有得到对一般非凸欧氏嵌入环面强制 $\mathcal J=0$ 的定理，也没有得到在 $\mathbb R^3$ 中 $\mathcal J\ne0$ 的闭环面实例。非零真核的闭合应继续保留 Euclidean 两方向位置、标架与基本形式的周期门。 [Edelen–Solomon Theorem 3.5](https://arxiv.org/pdf/1302.3149) [Cartier 的变分力矩](https://arxiv.org/pdf/1303.6391) [Han–Lin Theorem 1.2](https://intlpress.com/site/pub/files/_fulltext/journals/maa/2008/0015/0002/MAA-2008-0015-0002-a006.pdf)
