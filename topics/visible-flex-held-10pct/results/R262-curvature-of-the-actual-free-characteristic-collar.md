# R262 新共同 988d 的准确双窗等距嵌入满足当前 reach 路线的曲率预算

2026-12-03，已证明。固定 R256 的 **988d-K24 自身**物理赤道。其准确、未投影的等距嵌入在整个 $|\ell|\le p/k=0.28569279820409\ldots$ 上满足
$$
 \max(|\kappa_1|,|\kappa_2|)<3.078729 .
$$
因此这片准确曲面的曲率满足当前全局 reach 证明所选的 $3.33$ 充分预算。其整圆嵌入与正径向支撑由 R256 同一条曲线给出。整体 reach 还涉及全曲面的几何及可能的非局部近接。剩余肩、真实外接缝和整闭面不在此曲率定理的范围内。[R256 准确嵌入](R256-full-second-turn-of-three-actual-equators.md) · [本曲线左端字](../scripts/resume_980f70e5/parameters/keep-shared-shoulder/free-equator-988d-k24.json)

## 由真实原残差控制准确曲面

原固定物理坐标为 $(\ell,u)$，$a=\sqrt q$、$q=rr''$、$\lambda=r'/r$。在两个开窗内 $q>0$。以
$$X=-(M/a+1)/N,\qquad Y=(M/a-1)/N$$
记归一的两条特征量。此节的 $X,Y$ 是标量。R256 的真实空间图由相应正交框给出。初始 $M=M_\ell=0$，$X(0)=Y(0)=\rho$，$\rho$ 是实际 988d 的曲率半径。R256 方程逐项除以 $a$ 得
$$
 (\partial_\ell-aY\partial_u)X=-\lambda X+c(Y-X)+rr'qX^2Y,\qquad
 (\partial_\ell+aX\partial_u)Y=-\lambda Y+c(X-Y)+rr'qXY^2,\qquad
 c=\lambda/2+q'/(4q).
$$
第一窗有 $4c=3\lambda+1/\ell-\theta'\tan\theta\ge0$，因为 $\ell_1k\tan\theta_1<.0021$。第二窗 $4c=3\lambda-k\tan\theta\ge0$ 由 R256 已证。故两分量的最大绝对误差中，$c$ 项始终耗散。在 $\ell\downarrow0$ 处它可无界，其符号仍然适用。

取真实 K24/300 原方程回代所得 307 节点场作为试场。帽与肩共用的整个原曲线字为 `988d24cabff99e833bb21c13587717870cfa550e5e0aa07bce9caf83c18ba278`。在原参考角 $\xi$ 中，$\hat M,\hat N$ 对径向为三次 Hermite，对角向为至多 48 频的有号三角多项式。端点斜率来自原投影方程，作为试场定义使用。$\hat N$ 加上该实际左端的均值修正。记 $u=\xi+\eta(\ell)q_0(\xi)$，$J=u_\xi>0,\ V=u_\ell$，其中 $q_0$ 为真实 c434 参考角函数，$\eta=1-10t^3+15t^4-6t^5,\ t=\ell/.8$ 于本段。物理导数为 $D_u=J^{-1}\partial_\xi,\ D_\ell=\partial_\ell|_\xi-V D_u$。

试场的两条物理原方程残差定义为
$$
 f=D_\ell\hat M-D_u\{(\hat M^2-q)/\hat N\}+\lambda\hat M,\qquad
 k_0=D_\ell\hat N-D_u\hat M-rr'(\hat M^2-q)/\hat N-\lambda\hat N .
$$
给试场作同一归一变换。其标量传输方程的附加项分别为 $-f/(a\hat N)-\hat Xk_0/\hat N$ 和 $f/(a\hat N)-\hat Yk_0/\hat N$。令 $e=\max(\|X-\hat X\|_\infty,\|Y-\hat Y\|_\infty)$。在任一实际子跨内先设 $e\le b=.025$。用该跨的实际包围量 $H\ge\max(|\hat X|,|\hat Y|)$、$m\le|\hat N|$ 和
$$
 g\ge a\max(|D_u\hat X|,|D_u\hat Y|)
 =\frac{|\hat N\hat M_\xi-\hat M\hat N_\xi|+a|\hat N_\xi|}{J\hat N^2}
$$
控制速度差。沿真实特征比较误差，在最大绝对值处用 $c\ge0$、$\lambda\ge0$。从三次项的导数行和得到
$$
 D^+e\le \big(g+3rr'q(H+b)^2\big)e+|f|/(am)+H|k_0|/m.
$$
第一窗 $a\ge\sqrt{60\ell}$，故每个子跨 $[s,t]$ 的 $\int d\ell/a$ 至多 $2(t-s)/[\sqrt{60}(\sqrt t+\sqrt s)]$；第二窗用自己的正 $a$ 下界。第一跨 $\hat M(0)=\hat M_\ell(0)=0$，且准确解来自 R251。因此在 $\epsilon>0$ 写上述估计再令 $\epsilon\downarrow0$，起始误差由两个完整赤道 $N$ 及准确物理均值的差控制。一次子跨取粗增长上界 $G$、长度 $h$、积分非齐次项上界 $I$；因 $hG<1$，末端及内部皆可用 $(e_{\rm in}+I)/(1-hG)$。每一跨的新界都小于 $b$，闭合连续性假设。

## 有限试场的全角全径包围

验证程序从原小参数、整条物理曲线的 SHA、完整原回代场、独立冻结的左端曲率字读入。粗细场末位有差时，程序实际计算左端全部非恒项的 $\ell^1$ 差，常项差由同一 $J$ 的物理均值行控制。下面的数对应原冻结 988d-K24 场。每跨将实际 Fourier 系数及端点导数组成三次 Bernstein 控制点，并含全部相邻真节点。用 $t_j=j/320$ 的单位圆有理参数 $((1-t_j^2)/(1+t_j^2),2t_j/(1+t_j^2))$ 覆盖第一象限；两轴对称给其余全圆。每个角距最近点至多 $1/320$。控制点凸包及完整 Fourier 系数的导数绝对和给各角小区间的 $J,\hat M,\hat N,\hat M_\xi,\hat N_\xi$ 的连续包围。$a$ 在第一跨为零时，以 $\hat M(0)=0$ 对实际 $|\hat M_\ell|$ 积分来包 $\hat M/a$。

原残差中的抵消在两个有号分子内保留。令 $B=\hat M^2-q$、下标 $s$ 表示固定 $\xi$ 的径导，则
$$
\begin{aligned}
 rJ\hat N^2 f={}&r\hat N^2(J\hat M_s-V\hat M_\xi)
 +r'J\hat N^2\hat M-2r\hat M\hat N\hat M_\xi+rB\hat N_\xi,\\
 rJ\hat N k_0={}&r\hat N(J\hat N_s-V\hat N_\xi)
 -r'J\hat N^2-r\hat N\hat M_\xi-Jr^2r'B .
\end{aligned}
$$
径向在谱图中取 $\ell=(s+t)/2-(t-s)\cos\zeta/2$。第一窗与第二窗分别按准确物理分界截断；原二进制节点与准确分界即使只相差末位也各自得到覆盖。对应每个原跨 $h<.008$，真实转角相对跨首变化小于 $.017$。把 $\sin\theta,\cos\theta$ 关于跨首相对转角展至六次，所得角度多项式与真函数的余项各小于 $2(.017)^7/7!$。积分得 $r$ 的径向多项式，乘 $\theta'$ 得 $r''$ 的多项式。对应的径向次数分别至多 $13,12,13$（依次 $r,r',r''$），故 $q$ 至多 26 次。上列两分子的角次数至多 $6K+64=208$，径向次数均至多 69。程序逐跨检测原场和导数的绝对界；代入时上述剖面替换在两分子中的统一误差各小于 $10^{-10}$。实际采样使用真剖面，包括首窗半径的带余项原积分、第二窗的余弦原函数。所有采样数都是双端向外包围。

若实三角多项式次数至多 $d$，原最大点距最近采样点 $\le h$，则由该点一阶导数为零及 Bernstein 不等式 $\|P''\|_\infty\le d^2\|P\|_\infty$ 得 $\|P\|_\infty\le\max|P_{\rm sample}|/(1-d^2h^2/2)$。径向余弦多项式在端点也有关于 $\zeta$ 的零导数。对两个方向依次应用，角距用 $1/320$、径相距用 $1/72$，再把剖面余项加回。所得整域分子界除以原 $r,J,|\hat N|$ 的正下界，即是所用的全格 $f,k_0$ 界。它们没有依赖原离散配点行恰好很小这一假设。

## 准确曲率

式 $L=2qXY/(X+Y),\,M=a(X-Y)/(X+Y),\,N=-2/(X+Y)$ 中，设真、试线段上 $X+Y\ge w>0$，则实际差依次不超过 $2qe,\,2ae/w,\,4e/w^2$。$w=2(\min(\hat X,\hat Y)-.025)$ 由每一跨自己取。试形算子的谱范数直接取
$$
 \left|\frac{\hat L+\hat N/r^2}{2}\right|
 +\sqrt{\left(\frac{\hat L-\hat N/r^2}{2}\right)^2+(\hat M/r)^2}.
$$
以上三差在正交材料框中组合，给准确算子相对试算子的偏差。程序每跨使用同跨的误差和曲率，最后取最大。58 段全域验证有 $\sup|f|<1.10\,10^{-4}$、$\sup|k_0|<1.25\,10^{-4}$、$\min(\hat X,\hat Y)>.5190$；全域归一特征误差 $<6.973\,10^{-5}$，试场谱范数 $<3.078299$，准确曲率 $<3.078729$。R256 的镜面反射保持主曲率绝对值。

复算先用 `shared_raw_shoulder.cjs` 的 `--equator free --order 24 --radial 300 --joint parameters/keep-shared-shoulder/joint-cbb-free-equator-axes.json --field field.json` 及同一组四个实际输入生成原三次场，也可直接取其已验证工件中的有绑定场文件。在 `scripts/resume_980f70e5` 下运行

```sh
p=parameters/keep-shared-shoulder
node verify_free_characteristic_curvature.cjs --field field.json \
  --support "$p/equator-support.json" --raw parameters/keep-shared-cap/raw-100.json \
  --fixed parameters/keep-shoulder/fixed-target.json --physical parameters/keep-shoulder/physical.json \
  --joint "$p/joint-cbb-free-equator-axes.json" --equator "$p/free-equator-988d-k24.json"
```

[连续区间验证程序](../scripts/resume_980f70e5/free_characteristic_curvature.cjs) · [原物理输入及三次场绑定](../scripts/resume_980f70e5/verify_free_characteristic_curvature.cjs)

本次原冻结场 SHA256 为 `aa524525b56cababe4792a30f4e1a7eda85698fb96670d5eb1e5ca7e743c2df8`，58 个有号子跨回执合并字 SHA256 为 `24ae2c378b8f90462629a6dff999110b955006aa27608426fe2ddd6fd9bf47c2`，完整小回执 SHA256 为 `42f0e8162c13287f7b1e81f9c514862eca3c3132afc66b85ab4cd30993b4e9a9`。同一原形状重新求解时，试场末位、行回执及文件 SHA 可随实际原解而变；曲率验证直接读取传入的试场及冻结赤道字。
