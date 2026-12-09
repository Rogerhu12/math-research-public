# 有界径源到正极盘真实边喷的定量估计

在[完整七阶及有限幅试验](R940-the-fifth-and-third-reflection-loads-vanish-numerically-on-one-physical-three-turn-meridian.md)中，正曲率盘的Darboux Dirichlet解目前用径向谱配点。下面给一个直接从连续残差到整盘误差的估计。它也给检验三转号经线五方程根所需的极盘端数据误差接口。

令 $s=r^2$、$0\le s\le S=a^2<1/3$，取共同度量 $(2/B)^2(1-s)^2|d\xi|^2$ 和旋转基态高度 $z_0=2((1-2s)^{3/2}-1)/(3B)$。Darboux算子的无量纲写法为
$$\mathcal D(z)={B^2\over16}\det(\nabla^2_g z)+{|Dz|^2\over(2/B)^2(1-s)^2}-1,$$
行列式在材料Cartesian坐标基中取，$D$为平面坐标梯度。基态的共变Hess在平面正交极架中的对角值为
$$A_r={-4(1-3s)\over B(1-s)\sqrt{1-2s}},\qquad A_\theta={-4(1-3s)\sqrt{1-2s}\over B(1-s)}.$$
第$n$个实角模式的线性化除以 $B^2 A_r/16$ 后为
$$ L_n y=(1-2r^2)y''+\left({1\over r}+{4r(2-3r^2)\over1-3r^2}\right)y'-{n^2\over r^2}y.$$
任意模的正则差写成 $y=r^n H(s)$。令 $\mathcal R=(1-3s)L_n y/r^n$，其原点值取正则极限。则
$$vH''+bH'+cH=\mathcal R,$$
$$A=4(1-2s)(1-3s),\quad v=sA,\quad b=4-12s^2+nA,\quad c=2n[5-9s-n(1-3s)].$$

若本阶的Dirichlet迹相同，$H(S)=0$。对 $H_*(s)=S-s$，有
$$b-c(S-s)\ge 4-12s^2+6n(s-1/3)^2\ge8/3.$$
确实 $c\le2n(5-9s)$、$S-s\le1/3-s$。原径算子在 $r>0$ 的零阶项非正，故把 $y$ 与 $\pm(3/8)\|\mathcal R\|_\infty r^n(S-s)$ 作比较，得到
$$|H(s)|\le {3\over8}\|\mathcal R\|_\infty(S-s).$$
$n>0$时两个比较函数在原点都为零，可在原点连续延拓后排除开区间的正极大；$n=0$时使用光滑径向盘方程的中心最大原理或直接积分。光滑径角输入在固定阶段的正则解取通常正则支，未引入奇解。

为控制输出的二基本形式，记 $\delta=\|\mathcal R\|_\infty$。原一阶积分因子立即给
$$\|H'\|_\infty\le {3\over8}(\delta+\|c\|_\infty\|H\|_\infty),\quad
\|sH''\|_\infty\le {\delta+\|b\|_\infty\|H'\|_\infty+\|c\|_\infty\|H\|_\infty\over A(S)}.$$
具体地若 $vG'+bG=f$，则正则解是 $\int_0^s e^{-\int_\tau^s b/v}f(\tau)d\tau/v(\tau)$。权重积分至多 $1/\min b$，因为以 $b(\tau)$ 相乘后的积分等于1。这里 $b\ge8/3$，$b/v$在原点有正的一阶极点。若 $H'$ 在某极小数值邻域看似不稳，仍可直接从此正核求有向界。

后续各阶所需的普通径导数也可估。对 $m\ge1$ 将方程求导 $m$ 次，则
$$v(H^{(m+1)})'+(b+mv')H^{(m+1)}=
\mathcal R^{(m)}-(\tbinom m2v''+mb'+c)H^{(m)}-(\tbinom m3v'''+\tbinom m2b''+mc')H^{(m-1)}.$$
右边记 $f_m$。多项式次数分别为3、2、1，故没有遗漏低阶项。积分核仅比上一正核多 $(v(\tau)/v(s))^m$。由 $v(\tau)/v(s)\le4/A(S)$ 得
$$\|H^{(m+1)}\|_\infty\le {3\over8}\left({4\over A(S)}\right)^m\|f_m\|_\infty.$$
分区使用真实 $v$ 比值可减小该保守常数。固定有限时阶时，先为低阶保留足够径导，再把已认证的共变Hess与梯度误差代入下一阶的二次强迫，可绕开对形式二导差的纯点估计。边高度误差若存在，应先用相应已知正则径函数作lifting，不能直接沿用零Dirichlet估计。

这个估计控制的是每个真实规则 $r^n$ 分量的**全连续**归一源 $\mathcal R$ 及所需导数。采样的单个MA峰不能替代它。近原点必须在复单项式 $u^p\bar u^q$ 或等价径基中先消掉 $r^n$ 再作有向运算。原始显式盘与后加高度的所有低阶误差、极边转为 $k,m$ 的非零垂直法分母、混环传输误差、最终同参根的有向包都仍要另付。此处没有把现有五根或七阶输出升级为存在定理。
