# R605 — 固定度量的真两脚 mean：把径向 Hessian 项准确并入 raw Gauss 残差

在同一实际 R596 物理环带，固定径向度量和两真实 turning 时间，允许任意 scalar trial 及两个独立端点标签。采用[任意共轭余差下的完整 mean 恒等式](2026-12-08-e68bc6c3-R596-two-foot-mean-residual.md)的物理角、脚点、\(G_\pm,e_\pm\) 和
\[
 {\cal M}={1\over6\pi}\langle H_S'(e_+-e_-)\rangle .
\]
本页给一个精确的方程行变换。它不把 trial 当作 Gauss 零或已锁相位，也不省略完整边界或共轭余差项。metric 方向及 moving-root mixed 仍由 R605 原完整联合式保留。

## 1. 主体一形式中的径二阶消元

用 \(S=v_{\tau\tau}/w^2-up/w^2-1\)，以及
\[
 F=SC-M^2-KW,\qquad t=\sqrt{-KW},\qquad
 c_\sigma=(-M+\sigma t)/C.
\]
原 mean 一形式的三个系数是
\[
 b_\sigma=\left({\sigma t\over WC},
 {-c_\sigma u-\sigma tp/W\over w^2C},
 {-uS/C-\sigma tc_\sigma p/W\over w^2C}\right).
\]
定义 \(b_\sigma^0\) 只把第三槽中的 S 换成
\[
 Y={M^2+KW\over C}.
\]
由于 \(S=Y+F/C\)，有精确关系
\[
 b_\sigma-b_\sigma^0=(0,0,-uF/(w^2C^3)).
\tag{1}
\]
因此 \(b^0\) 只依赖 \(v,p,a,v_{\tau\theta},v_{\theta\theta}\) 及固定 metric，不依赖自由径二阶。这里没有设 F=0。

令正 shooting raw Gauss 密度为
\[
 R_{\rm raw}=w^2F/W^{3/2},
\]
配对在 \(d\tau\) 和完整物理角平均下进行。记
\[
 A_p[h]=\sum_{\sigma=\pm}\sigma\int_S^N
       \langle G_{\sigma,\theta}^{\,2}\,b_\sigma^0\cdot J^1h\rangle\,d\tau ,
\]
\[
 a_p(\tau,\theta)=
 {uW^{3/2}\over w^4C^3}
       (G_{+,\theta}^{\,2}-G_{-,\theta}^{\,2}),\qquad
 T_p[h]=a_p h_\theta .
\]
原完整一阶公式恰成为
\[
 6\pi D{\cal M}_p[h,k]
 =A_p[h]-\int_S^N\langle R_{\rm raw}T_p[h]\rangle\,d\tau
       +{\cal E}_p(e;h,k),
\tag{2}
\]
其中 \({\cal E}_p\) 是原文的全部标签、两端和体积共轭余差项。它对当前两个 e 线性，而其系数保留当前真脚、标签和完整原 F。式 (2) 与原式完全相等；幂、符号和两脚之差均保留。

## 2. 用完整 weak Gauss 行配对，不能留下人工边界跳跃

在北根 \(G_{+,\theta}=G_{-,\theta}=H_N'\)，所以 \(T_p[h](N)=0\)，对任意 trial 都成立。在南根
\[
 G_{\sigma,\theta}(S)=H_S'+e_\sigma',\qquad
 T_p[h](S)=L_p[h]\,(e_+-e_-)',
\]
\[
 L_p[h]=
 {u_SW_S^{3/2}\over w_S^4C_S^3}
 [G_{+,\theta}(S)+G_{-,\theta}(S)]\,h_\theta(S).
\tag{3}
\]
未锁相位时南 trace 一般不为零，不能直接向零延伸后声称是全环带 \(H^1\) test。

选实际南根前的短正领 \(S-\ell\le\tau\le S\)，例如 \(\ell=.00008\)，其外仍远离两个原 polar cuts。令
\(\psi(\tau)=(\tau-S+\ell)/\ell\)，定义 \(\mathscr T_p[h]\)：在负带等于 \(T_p[h]\)，在该短正领等于 \(\psi T_p[h](S)\)，其余为零。它是连续 \(H^1\) test，在两个原 polar cuts 的 trace 都为零，所以完整 raw weak Gauss 行对它的作用正是体密度配对；两个原 cap primitive 不产生额外外 cut 项。

设
\[
 I_p(\theta)=\int_{S-\ell}^S\psi(\tau)R_{\rm raw}(\tau,\theta)\,d\tau .
\]
由 (3) 及一次周期分部，
\[
 \int_{S-\ell}^S\langle R_{\rm raw}\mathscr T_p[h]\rangle d\tau
 =-\langle(e_+-e_-)\,\partial_\theta(L_p[h]I_p)\rangle .
\]
所以 (2) 等价于完整弱式
\[
 \boxed{\quad
 6\pi D{\cal M}_p[h,k]
 =A_p[h]-{\cal R}^{\rm raw}_p(\mathscr T_p[h])
       +\widetilde{\cal E}_p(e;h,k),\quad}
\tag{4}
\]
\[
 \widetilde{\cal E}_p
 ={\cal E}_p-\langle(e_+-e_-)\partial_\theta(L_p[h]I_p)\rangle .
\]
新增正领项仍准确含当前共轭余差；其原 raw F 和角导费用不删除。若相位已经精确匹配，则 \(T(S)=0\)，整个延伸正领项消失。若计算系统的体行是 \(R_{\rm raw}-\kappa b\)，在 (4) 中必须补回 \(\kappa\langle b,\mathscr T\rangle\)；没有由符号约定自动把κ置零。

此延伸还有直接可用的范数式：
\[
 \|\mathscr T\|_{H^1(S-\ell,S)}^2
 =(\ell/3+\ell^{-1})\|T(S)\|_{L^2_\theta}^2
       +(\ell/3)\|\partial_\theta T(S)\|_{L^2_\theta}^2.
\tag{5}
\]
在负带，若 \(B_0=\|a_p\|_\infty\)，
\(B_1=(\|a_{p,\tau}\|_\infty^2+\|a_{p,\theta}\|_\infty^2)^{1/2}\)，则
\[
 \|T_p[h]\|_{H^1}
 \le B_0(\|h_\theta\|_2^2+
            \|h_{\tau\theta}\|_2^2+\|h_{\theta\theta}\|_2^2)^{1/2}
          +B_1\|h_\theta\|_2 .
\tag{6}
\]
常数依赖当前场及标签；不能拿旧基场数值替换未计算的新场导数。(5)、(6)表明这确为完整 weak 行允许的 test，保留强二阶和标签 trace 的真实费用。

## 3. 完整 scalar–label 二阶恒等式

对固定 metric 的两条仿射方向 \(i=(h_i,k_i)\)、\(j=(h_j,k_j)\)，记 \(e_i=D_ie\)。由 (4)，
\[
 \begin{aligned}
 6\pi D^2{\cal M}_p[i,j]={}&D_iA_p[h_j]
 -(D_i{\cal R}^{\rm raw}_p)(\mathscr T_p[h_j])
 -{\cal R}^{\rm raw}_p(D_i\mathscr T_p[h_j])\\
 &+\widetilde{\cal E}_p(e_i;h_j,k_j)
 +(D_i^{\rm coeff}\widetilde{\cal E}_p)(e;h_j,k_j).
 \end{aligned}
\tag{7}
\]
上标 coeff 表示只变系数，e 作为该线性槽的输入保持不动。没有在不完整 trial 上丢掉最后一项。

主项可准确写成
\[
 \begin{aligned}
 D_i A_p[h_j]
 =\sum_\sigma\sigma\int_S^N\Big\langle
 -2G_{\sigma,i}\,
       \partial_\theta(G_{\sigma,\theta}b_\sigma^0\cdot J^1h_j)
 +G_{\sigma,\theta}^{\,2}
       (D_ib_\sigma^0)\cdot J^1h_j\Big\rangle d\tau .
 \end{aligned}
\tag{8}
\]
这是对 \(2G_\theta(G_i)_\theta\) 的一次物理角分部。方向 \(h_j\) 在此只出现 \(h_j,h_{j,\tau},h_{j,\theta},h_{j,\tau\theta},h_{j,\theta\theta}\)，方向 \(h_i\) 在 \(D_ib^0\) 中也只出现这些量。所需状态角导可从已有解析带收取；没有未知纯径三阶，也没有从一阶相位价格自动删除两个 Gi 交叉响应。

(7)特别将原主一形式中的 \(h_{i,\tau\tau}\) 贡献准确放入完整 raw Gauss 线性行及 residual 产品，而不是使用一个全域 \(H_{ss}\) 最大值粗估。若某实际修正满足 \(D{\cal R}^{\rm raw}_p[i]=-\mathcal R^{\rm raw}_p+r_i\)，第二项应按这条真实方程配对 (5)、(6)，保留已知缺陷 \(r_i\)。相位线性缺陷 \(e_i\) 同样原样保留。不能仅因称该方向为 Newton 修正就令这些量为零。

在一条真实可容许线段 \(p+s\,i\) 上也可直接积分 (4)；raw 乘积项同时保留该线段上真实的 \(\mathcal R^{\rm raw}\) 和 \(\mathscr T\)。若另外已证明该段 Gauss Taylor 界，则使用
\(\mathcal R^{\rm raw}_{p+si}=(1-s)\mathcal R^{\rm raw}_p+s r_i+Q_s\)
代入，所有 \(Q_s\) 与相位余差仍付。这是与完整 Gauss 消元兼容的 mean 估计，尚不构成单独的收缩证明。

本页是精确恒等式及明确 weak-test 延伸，没有新数值观察。原R605给共同真实流域和完整metric/标签Hessian；[七jet补充](2026-12-08-e68bc6c3-R605-seven-acoustic-jets.md)解释声学速度的实际分量。下一数值消费者必须代入真正完整Newton场、raw Gauss线性缺陷和两脚共轭余差，不以八波span或投影Gauss零代替。
