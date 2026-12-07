# 原二挠符号微分和完整旋转乘裸三分划角

设 $E/\mathbf Q$ 非 CM，$p>37$ 是原非裂 Cartan 正规化子异常素数，原正规化子二次商域 $K=M=\mathbf Q(\sqrt{-3})$。另设 $k=\mathbf Q(\sqrt{J-1728})$ 是原二挠符号域，$J=j(E)$。容许 $k=\mathbf Q$。取 $L=3^{v_3(p+1)}$，用真实射影 Cartan $C$ 到 $\mu_L$ 的满商 $\rho$，以及原三挠四线的三种二二分划在 $G_M$ 上的真角 $\chi_J$。对 $b,j\in\{1,-1\}$ 置
$$
 \Omega=\chi_J^b\rho^j,\qquad H=\overline{\mathbf Q}^{\ker(\Omega|_{G_M})}.
$$
取非平 $\Omega$，于是其阶恰 $L$。当 $L>3$ 这是由 $\rho$ 满自动得到的。以 $\varepsilon$ 表 $k$ 的二次角，在 $k=\mathbf Q$ 时取一，置
$$
 \Theta=\Omega(\varepsilon\circ N_{M/\mathbf Q}),\qquad
 F=\operatorname{cond}^{(3p)}_{\rm ring}(\Theta).
$$
各角在有理 idèle 上平凡；$\Omega$ 是奇阶角，$\varepsilon\circ N$ 是二次角，因而在任一处后两者的导子取最小公倍数。若 $k=M$，则 $\Theta=\Omega$。原条件 $K=M$ 与二挠符号条件分别施加。

**定理。** 假设 $2$ 在 $k$ 未歧，且 $\Omega_2$ 非平，$\Omega_3$ 在 $\mathcal O_{M,3}^{\times}$ 上非平。对任意固定 $\delta>0$，充分大的原素数满足
$$
\begin{aligned}
 F\le p^{3/4-\delta}&\ \Longrightarrow\ J\in\mathbf Z,\\
 F\le p^{1-\delta}&\ \Longrightarrow\
 \log^+|J|\ll_\delta p^{2-\delta/4}(\log p)^2 .
\end{aligned}                                                    \tag{1}
$$
结合原 $K=M$ 的比较极化高度下界，任意分母有 $F\ge p^{3/4-o(1)}$，整点有 $F\ge p^{1-o(1)}$。这里的 $F$ 不需要分别控制 $\chi_J$ 与 $\rho$ 的远端导子。一个实际读数是，$k=M$ 且两小处如上时，在 $q\ge5,\ q\ne p$ 处留下非平 $\chi_J^b\rho^j$ 的素数之积，不得小于上述两窗。这些素数处因 $M$ 未歧、原潜好几何惯性三部分至多三，或潜乘时原旋转投影在惯性为一，均只贡献一次素数。$\Omega_2$ 恰付一次 $2$。

## 1. 原标记与二次下降

在 $M$ 上的真有向群为
$$ G^0=A_{3,2}\times\ker\left[A_{3,3}\times C\longrightarrow\mu_L,\quad
                  (z,t)\longmapsto z^b\rho(t)^j\right].             \tag{2} $$
二处取 $\operatorname{GL}_2(\mathbf F_2)=S_3$；三处取 $\operatorname{GL}_2(\mathbf F_3)$ 的实际三分划商，因而在满标中保留其核；$p$ 处保留标量。三处分量的行列式给 $M$，$p$ 的正射影群中 $\ker\rho$ 仍有非平方行列式（$L$ 奇，取生成元的 $L$ 次幂），故按全算术 Weil 分量下降。记 $u$ 为 $p$ 端真 $L$ 阶剩余平移，$w$ 为二端余换位。$w$ 是有理中心对合，$u$ 在 $M$ 上定义，$u^c=u^{-1}$。在原分量上有 $P\in Y(Hk)$。若 $k\not\subset M$，因 $H/\mathbf Q$ 为奇旋转二面体且唯一二次域是 $M$，$H\cap k=\mathbf Q$。于是
$$     \sigma P=uP,\qquad \tau P=wP,$$
其中 $\sigma$ 沿 $H/M$ 的指定生成元提升而固定 $k$，$\tau$ 沿 $Hk/H$ 的非平元。取 $D=j^*(\infty)$、$Z=[(\deg D)P-D]$。$Z^-=(1-w)Z$ 在 $\tau$ 下反号。对任一个二端 **sign** 的 Eichler–Shimura 微分，可把 $Z^-$ 送入 $A_g^{\varepsilon}(H)$，随后取 $\Omega^{\pm1}$ 的联合嵌入。具体在有理张量后用 $A_g(Hk)^{\tau=-1}=A_g^{\varepsilon}(H)$，含有限挠时同样可清二。$k\subset M$ 时 $\varepsilon|_{G_M}=1$，仍可取 $1-w$，它在 sign 上为二。原有向点的真图中只有 $b$ 次三分划和 $j$ 次旋转；此处二端仅提供二号。这与用非平二挠三角作图上的一项是不同的对应。

任何尖的宽为 $6p$。二端换位只有偶次幂返回，$p$ 端非平幺幂未入 Cartan，独余三端幺幂则以非平三转作用。在原极点 $q$，Tate 条件给 $q>p+1$、$p\mid v_q(\operatorname{den}J)$ 及 $\rho|_{I_q}=1$。若 $F<p$，则两互素阶的 $\Omega,\varepsilon\circ N$ 在 $q$ 均未歧。$q\ne3$ 时 $M/\mathbf Q$ 在 $q$ 未歧，故 $\varepsilon$ 在 $q$ 未歧，于是 $v_q(J-1728)=v_qJ$ 为偶；若 $k=\mathbf Q$ 亦然。$\chi_J$ 未歧又给三整除该赋值。故真参数深度 $s=v_q(\operatorname{den}J)/(6p)\ge1$。此论证容许平方类变动及极点剩余次数变动。

## 2. 二处除代数角与三处测试

取判别式二、无穷处定的 Hamilton 代数及 Hurwitz 极大阶 $\mathcal O$。它的单侧理想类数为一，最优嵌入真实 $M$。$M_2/\mathbf Q_2$ 是未歧二次域。$\Omega_2$ 在有理均匀子 $2$ 上为一，其在惯性上的三部分至多三，在主单位上平；由假设它是 $\mathbf F_4^\times$ 的忠实三次角 $\beta$。这里 $\rho_2$ 取自原潜好特纤维自同构的三部分，潜乘的旋转惯性平；$\chi_{J,2}$ 阶至多三。$\varepsilon$ 未歧，拉回 $M_2$ 后平凡。记 $D_2$ 为四元数除代数，$\mathfrak P$ 为其极大理想。取
$$
   V_2=\operatorname{Ind}_{\,M_2^\times(1+\mathfrak P)}^{D_2^\times}\beta .
$$
其中 $\beta(2)=1$，延拓于 $1+\mathfrak P$ 平凡。诱导指数二，除代数均匀子以 $x\mapsto x^2$ 互换两条互异的单位角线 $\beta,\beta^{-1}$。该表示中心平凡；在 $M_2^\times$ 上选择 $\Theta_2$（或固定逆约定）的单位向量 $v_2$。深零局部 Jacquet–Langlands 在分裂端给未歧二次域正则角色的深零 cuspidal；其模二满标不变量是 $\operatorname{GL}_2(\mathbf F_2)$ 唯一的一维 cuspidal，即 sign。也可直接辨认：三个不可约类型 $1,\mathrm{Std},\mathrm{sign}$ 中，幺幂子群 $U_2=C_2$ 无固定向量者惟有 sign。可能的未歧二扭不改这个有限型或中心。因 sign 在 $A_{3,2}$ 平凡，它在 (2) 上出现，并在真二端换位上给 $-1$。[深零局部对应与有限型可参 Mieda，定义 5.2、定理 5.3 与注 5.4（含 $(n,q)=(2,2)$）](https://arxiv.org/pdf/1605.00511#page=36)。

在三端取真深零 cuspidal $W_3$（有限三分划的 $\mathrm{Std}$）。$M_3/\mathbf Q_3$ 分歧，单位的范数模三为平方，所以 $\varepsilon\circ N$ 在单位上平凡，即使 $\varepsilon$ 在三分歧。$\Theta_3$ 的非平单位角是 $\Omega_3$ 的三角，其环类导指数 $c=1,2$：$1+9\mathcal O_{M,3}$ 是立方，三处原潜好惯性的三部分至多三。局部顶点取 $\mathbf Z_3+3^{c-1}\mathcal O_{M,3}$，其单位满射剩余幺幂群 $U_3$，核正是下一级单位乘 $\mathbf Z_3^\times$。选 $W_3$ 中匹配的非平 $U_3$ 向量 $v_3$。在紧诱导模型以该顶点为支撑，则三端环面矩阵积分仅由稳定顶点的 $\mathbf Q_3^\times\mathcal O_{c-1}^\times$ 贡献，值为正的该群体积；奇赋值的 $\sqrt{-3}$ 移开支撑，因此容许 $\Theta_3(\sqrt{-3})=-1$。[三端测试与真局部环面轨的证明](2026-12-07-the-hurwitz-toric-period-for-ramified-low-division-comparisons.md)。

$p$ 在 $M$ 惰，$p$ 端测 $\upsilon=\Theta_p|_C$，对每个 $\alpha^2\ne1$ 的有限主系列 $V_\alpha$ 均有唯一测试线，因为 $C$ 自由传递于 $\mathbf P^1(\mathbf F_p)$。真正物理投影在另一条 $\kappa=\rho^{\pm j}$ 线上。这两条线无需相等。远处选 $\Theta$ 的实际乘子阶，母导子为 $3^{c-1}F/2$，除以二正因 $D_2$ 局部向量已承担全部二端角。单位 $\zeta_3$ 对环类质量的作用由全局 $\prod_v\Theta_v(\zeta_3)=1$ 消除；二端的 $\beta(\bar\zeta_3)$ 必须保留。

## 3. 同一个环类向量与同一个极点

在 Hurwitz 算术商上取 $\Theta$ 的环类和。其每项是有向 CM 轴的有限标记 $v_{2,i}\otimes v_{3,i}\otimes\pi_\alpha(g_i)v_\upsilon$ 乘环类权。母理想以及远素 $T_r$ 的理想代表可选在二处为单位，Hurwitz 类数一的全局平凡化在二端仍是整单位框架。在二除代数的剩余域 $\mathcal O_2/\mathfrak P=\mathbf F_4$ 中，每个框架单位的共轭都是恒等，不能把 $\bar\zeta_3$ 换成 $\bar\zeta_3^2$。因此有理反向的同轴没有另一份相消项；判向用 $\zeta_3$，因 $\sqrt{-3}$ 在模二为标量。正向同轴项按真实单位稳子并轨，其相位由全局角相容，给绝对正常数倍的列质量。每一异轴系数乘上
$$         \langle v_{2,i},v_{2,j}\rangle\langle v_{3,i},v_{3,j}\rangle .$$
两因子模均至多一，独立于 $\alpha$。所以全部异轴仍是同一个有限群代数 $e_\upsilon X e_\upsilon$ 的矩阵系数。它不要求不同轴的三端或二端向量相等。固定 Hurwitz 迹零三元格的 ELMV 配对界和有限 $\operatorname{PGL}_2(\mathbf F_p)$ Plancherel 与 R2070 §八逐项相同。具体在单列有
$$ \#\{\alpha:\alpha^2\ne1,\ w_\Theta^\alpha=0\}
                 \ll p^{o(1)}(1+F^2/p).                              \tag{3} $$
在 $R/2<r<R$ 的惰辅助素数列中，$\Theta_r$ 未歧且在有理均匀子平，故 $T_r$ 真给 $\mathcal O_{3^{c-1}Fr/2}$ 的下行列。对准确阶 $D=p-1$ 或 $(p-1)/2$ 的同一 $\alpha$ 均值，每一归一 Gram 元的方差为 $p^{o(1)}(p^{-1}+F^2R^2/p^2)$。这两个估计使用的同轴排除为 $12(3F R)^2<p^2$；其余异轴双陪集大小 $\gg p^2$。取 $F\le p^{1-\delta}, R=p^{\delta/4}$，在同一 $\alpha$ 的真实 $\Theta$ 周期谱上有 $\gg_\delta R/\log p$ 个不同系统；非零向量由 Waldspurger 公式给 $L(g_M,\Theta,1)\ne0$。[ELMV，Proposition 3.4](https://ems.press/content/serial-article-files/44237#page=22)；[固定格完整估计](2026-12-07-the-second-moment-of-the-toric-gram-matrix-and-the-two-thirds-cubic-conductor-window.md)。

有 $L((g\otimes\varepsilon)_M,\Omega,1)=L(g_M,\Theta,1)$。$g$ 在惰 $p$ 为两条互异惯性角色的主系列，不能是 $M$ 的 CM 形式；二次扭保持 CM 域。$H$ 的唯一二次域是 $M$。因此 Nekovář Theorem A′ 可对 $g\otimes\varepsilon$ 和 $\Omega,\Omega^{-1}$ 的两个对应嵌入使用。结论正是 §1 所需的 $A_g^\varepsilon(H)^{\Omega^{\pm1}}$ 的指定相对槽为零；无需把单个 $g$ 的全部本原角一起置零。[Nekovář，Theorem A′ 及 §0.12](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4)。

在一个固定原极点对 $Z^-$ 及其所有 $\sigma^t Z^-=u^t Z^-$ 取上述相对对数。满标归一化可用新形式 $g(z/(6p))$；其二处导指数二，有限标记空间正是一维 sign。该局部线在二端非平幺幂上为负，故真展开仅在奇指标出现，首一频总可见，没有二旧 $n/4$ 支。任意原尖的二标变换在这个线上的作用仅是 $\pm1$。三端两个非平幺幂频中对应一条配对首项可见，必要时全部角同时取逆。于是除 $q$ 单位外，$p$ 端物理首项为
$$ S_\alpha=\sum_x\alpha^{-1}(x^2-d)\kappa([x+t])\zeta_p^{hx},
               \qquad t^2=d,\quad (d/p)=-1,\quad h\ne0 .$$
所有型同用一个原尖、一个 $\zeta_p$ 和一个 $\kappa$。真正整投影仅除 $p(p^2-1)$、$L$ 与固定小整数。深度 $s\ge1$ 使零积分给 $S_\alpha=0\bmod q$。R2071 的两矩阵 Hadamard 对角恒等式给这个有限 Fourier 函数的支撑数 $\gg\sqrt p$，和 (3) 在 $F\le p^{3/4-\delta}$ 冲突，完成整性断言。

## 4. 整原点、复尖界和去重

用 R2076 §5 的固定 $(\alpha,\{\kappa,\kappa^{-1}\})$ 联合整格。源只多二阶符号，施整数 $1-w$；$g$ 的谱仍是未扭 $g$ 的小算子谱，先施这些算子再在 $Hk$ 上投到相对反号即可。秩零由 $g\otimes\varepsilon$ 给出，积分与 Sturm 分离全在原固定三六小层上的 $g$，因而没有把 $D_k^2$ 加在 Hodge 维数上。中心角 $\alpha^{-1}$ 扭下 $p$ 导指数降一，仍用固定 nebentype 的 $S_2(\Gamma_0(36p),\alpha^{-2})$ 给每型 $m\ll p$。坏槽和未知数的系数域同为 $\mathbf Q(\zeta_D)^+\mathbf Q(\zeta_L)^+$；$k$ 的角色值只有 $\pm1$。两枚 $-1\bmod 6p$ 的不同 Linnik 素数上，任取 Frobenius 提升在 $H$ 的像是反射，在 $k$ 的像阶至多二，故平方在 $Hk\mathbf Q(\zeta_{6p})$ 平。两算子 $T_r^2-(r+1)^2$ 消掉真点及尖涉及的有理挠，谱上绝对非零并且只付 $O(\log p)$。在源全真 Weil 分量上先做对应，平方后在指定分量返回。

因母列下界 $\gg R/\log p$、源的 Belyi 次数仍 $\ll p^3$，短整对应的高度、源最短周期、同一个可见奇首槽及剩余指数尾分别沿 R2076 §5；这给 (1) 第二行的 $\delta/4$ 指数。原比较极化对 $K=M$ 的整 $J$ 给 $p^2\ll1+h(J)$，故得到两种原导子下界。[原高阶联合格与周期](2026-12-07-the-full-three-primary-rotation-in-the-two-low-division-comparisons.md)。

最后，$j=0$ 若解释为删掉 $\rho$，便不属于本定理需登记的新增范围。R2040 已给 $p^2\ll AB\log^5(3AB)$，$A=\prod_{q\ge5,\,3\nmid v_qJ}q$，$B=\prod_{q\ge5,\,v_q(J-1728)>0\ {\rm odd}}q$。$k=M$ 时 $B=1$。即使 $k$ 变动，$q\mid B$ 且 $q\ne p$ 时 $k$ 在 $q$ 分歧、$M$ 未歧，故 $\varepsilon\circ N$ 在环类导子里真分歧，而 $\chi_J$ 在该处平；$q\mid A,q\ne p$ 的三次惯性也不能被二次角消掉。$A,B$ 互素，遂 $AB\le p\operatorname{cond}^{(3p)}_{\rm ring}(\chi_J^b(\varepsilon\circ N))$。裸角同窗为旧结论。本稿所取 $j=\pm1$ 时，$A$ 的任意多素可以在 $\chi_J^b\rho^j$ 内抵消；实际限制落在这个单一相对角色及原二次符号的导子上。它不假设单独 $\rho$ 与 $\chi_J$ 等域，也不处理 $K\ne M$。