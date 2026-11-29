# R1423：原纯尖点临界 normal 的低极消去与下一 p 层 Abel 列

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；global_route / root / o2_gaussian_resume。

**已证明，原 $p=12g-1>37$ 行。** 在原纯尖点最高角色格中，CM 临界 normal $mp$ 虽有二维整 packet 角，其第二条低极线却不能来自纯 $V_m$。原 full-$p$ 拉回的真实 $W[G]$ 格模 $p$ 只能含 $W_{m-1}$ 和一维 $\det^m$；低极向量生成的实际 principal-series 商还含三维因子。

因此前一首共振札记中的 $\beta(T)$ 准确为零。对同一个原 PS 返回、同一个 source 圆盘，有
$$
\overline{\frac{[w^{n+1}]\mathcal H_{\Omega_T}}p}
=-3^{n+1}A_1C_{\rm CM}\bigl((\mathsf Q-1)T\bigr)(1).
\tag{1423.1}
$$
本文保留原自然评价的整体符号，并将此式放回真正的 $I/pI$。尚未证明该行非零、原共同根不存在，或最低一次行本原。下一 $p$ 层的 $1,\ldots,n$ 列仍待计算。

## 1. 原对象和临界两线

保持 R1193–R1214、R1374 的原模型：
$$
p=12g-1=6n+5,\quad n=2g-1,\quad m=3n+2,\quad
e_0=m(p+1),\quad a=m^2,\quad \pi_0^{e_0}=p,
$$
$$
r=1-b^3,\quad A(b)=bQ_{\rm Jac}(b^3),\quad
A_1=A(1)=-\binom mn,\quad \varepsilon=\pi_0^m.
$$
以下记 $k_0=n+1=(p+1)/6$、$q=(p+1)/3=2k_0$。整数 $q$ 不指纯型投影；实际 Lie/Cartier 算子一直记为 $\mathsf Q$。

两 natural deck 的原输入为
$$
\mathscr T=k[b^3]_{\le n}\oplus b^2k[b^3]_{<n},\qquad
\mathscr DT=rT''-4b^2T'-\frac94bT.
$$
由 R1204、R1214 的实际整返回，取
$$
\Omega_T=\pi_0^{-p}U_m\Psi_T,\qquad
U_m=p\,e_{V_m}e_N,\qquad S_T=-3\gamma^2\mathscr DT.
\tag{1423.2}
$$
$\Omega_T$ 确属原纯尖点格，泛纤维上满足 $e_{V_m}\Omega_T=\Omega_T$。原 $b=1$ 的 centre/frame 由 R1209、R1213 和 R1214 (1214.12)–(1214.19) 对两 deck 保持同一尺度；其它 CM 支仍按已付的各 $\xi$ 字符运输。

固定原 full CM 分支：
$$
U^2=V^{p+1}+A_t,\quad c=2\sqrt{A_t},\quad
\eta=dV/(2U),\quad \mathcal D V^p=U^p-c^{p-1}U.
$$
R1374 的原 canonical 相位给 $c\in\mathbf F_p^\times$。R1202 的临界完整模为
$$
M_p=\operatorname{Sym}^{p^2-3}(k^2)\otimes\det^{1-m}.
\tag{1423.3}
$$
其 $E_m$ 角准确二维。前一首共振札记 CP.11 已给原两条物理参考：
$$
\omega_0=\mathcal D V^{m-1}\eta,\qquad
\omega_1=c^{p-3}UV^m\eta,\qquad
\Omega_T^{[mp]}=\alpha(T)\omega_0+\beta(T)\omega_1.
\tag{1423.4}
$$
前一札记 CP.4–CP.13 已从同一 target 的有限 PD 比较、首 Gauss carry 和实际 Cartier 得
$$
[t_{\rm per}^{p+1}](T/A)=A_1((\mathsf Q-1)T)(1),\qquad
\boxed{\quad
\alpha(T)=\frac{3m\gamma^2}{A_1^2}((\mathsf Q-1)T)(1).
\quad}
\tag{1423.5}
$$
$\mathsf Q=\mathsf C\circ\sigma_{\rm coeff}$；$\mathsf C$ 是绝对 Cartier 的半线性系数算子，原有限矩阵在 $\mathbf F_p$ 中。本文不对外部 $T$ 再加一次 Frobenius。

## 2. 实际 full-G 格

取足够大的未分歧系数环 $W$，包含原剩余数据、tame 角色和 $V_m$ 的 character 系数。后者只需阶素于 $p$ 的根单位。为在原 full-$p$ 坐标中工作，可写
$$
R'=W[\varpi],\qquad \varpi^2=\pi_0,\qquad
e=p^2-1=2e_0,\qquad\varpi^e=p.
$$
算术 tame 作用为
$$
\sigma(\varpi)=\zeta\varpi,\qquad\sigma|_W=1,\qquad\zeta^e=1.
\tag{1423.6}
$$
这不是对剩余系数再施 arithmetic Frobenius。

把原 $\Omega_T$ 拉回同一个未固定 Weil pairing 的 full-$p$ 共同细盖，保留原六标记和 $\kappa_4$ 运输。这个拉回及 level 换基都来自原算术模问题；$\operatorname{GL}_2(\mathbf F_p)$ 的 level 作用与算术 $\sigma$ 交换。标量子群在原拉回上平凡，故其 $G=\operatorname{PGL}_2(\mathbf F_p)$ 轨道有定义。每条轨道微分仍整，并有同一个 $\sigma$ 角色 $\zeta^{2a}$；自然 deck 与 level 作用也交换。

只取实际小格
$$
L_T=W[G]\cdot\operatorname{pullback}(\Omega_T).
\tag{1423.7}
$$
它有限生成且无 $W$ 挠，故有限自由；不要求它在 full Hodge 格中饱和。原几何 corner 的身份给 $e_{V_m}L_T=L_T$ 于泛纤维，所以该泛纤维是 $V_m$-等型。

R1195 的 Brauer 分解、R1203 (1203.11) 给
$$
\overline{V_m}^{\,{\rm ss}}
=W_{\rm hi}\oplus\eta_{\det},\qquad
W_{\rm hi}=\operatorname{Sym}^{p-3}\otimes\det^{1-m},
\quad\eta_{\det}=\det^m.
\tag{1423.8}
$$
任意 $G$ 稳定 $W$ 格的半单约化由同一个 $p$-regular character 确定。因此 $L_T/pL_T$ 的每个组成因子只能是 $W_{\rm hi}$ 或 $\eta_{\det}$。没有把有理投影 $e_{V_m}$ 称作整个原 Hodge 格上的整幂等元。

## 3. 临界 normal 的真实 G 同态

R1021 §§1–3 采用同一个 framing 平均后的 level 参数 $x=\varpi\alpha,y=\varpi\beta$。在整个非约化基底 $R'/(p)$ 上，full affine 尾和所有 level 作用分别为
$$
1+c_0C^{p-1}=0,\qquad C=\alpha^p\beta-\alpha\beta^p
$$
及原 $\mathbf F_p$ 线性换基。$c_0\ne0$；全部非零 Weil 分支一起保留，其 $C$ 值为一个 $c_*\mathbf F_p^\times$。单独固定一支不能承载整个 $G$。

因为 $2mp<e=p^2-1$，在此常数化中抽取 $[\varpi^{2mp}]$ 给 $L_T/pL_T$ 的真正 $k$-线性读数。$W$ 加法的 carry 含 $p=\varpi^e$，在本次范围以外。level 作用固定 $\varpi$，模 $p$ 的整个作用常线性，因此读数与 $G$ 交换。

原 $\Omega_T$ 的完整 normal 已由 R1202 §4 的 pole、framing 和 norm 运输放入 $M_p$。每个 $g\Omega_T$ 由同一个线性换基运输此界，所以 $L_T$ 的全部读数均在这个模。无需给任意 full Hodge 微分另付极界。

这也不是任选 polynomial representative：完整分支 union 的定义方程次数为 $p^2-1$，而代表次数为 $p^2-3$；这个次数的 polynomial 若在全部分支为零，必为零。乘原非零分支上的 $c^{1-m}$ 及原 $\eta$ 不改注入性。故实际读取给
$$
\rho_{mp}:L_T/pL_T\longrightarrow M_p
\quad\text{一个 }k[G]\text{-同态}.
\tag{1423.9}
$$

## 4. 低极向量必带入三维因子

令 $V_d=\operatorname{Sym}^d(k^2)$，并记
$$
L_{\rm low}=V_{2p}\otimes\det^{m-1},\qquad
S_3=V_2\otimes\det^{m-1}.
$$
乘同一个 Dickson 多项式 $C^{p-3}$ 给 $G$-嵌入
$$
L_{\rm low}\hookrightarrow M_p.
\tag{1423.10}
$$
次数和 twist 准确为
$2p+(p-3)(p+1)=p^2-3$、
$1-m+(p-3)\equiv m-1\pmod{p-1}$。

在所有 $\mathbf F_p$ 有理直线上评价，给
$$
0\longrightarrow C V_{p-1}\otimes\det^{m-1}
\longrightarrow L_{\rm low}
\longrightarrow \mathcal I_2\otimes\det^{m-1}
\longrightarrow0.
\tag{1423.11}
$$
其中 $\mathcal I_2$ 是非零向量上满足
$F(\lambda v)=\lambda^2F(v)$ 的函数模，维数为 $p+1$。kernel 是全部有理直线乘积 $C$ 的倍数；维数也吻合。这个 kernel 为 $\operatorname{St}\otimes\det^m$，其原 $N$-固定为零。

quadratic functions 给 $\mathcal I_2$ 中的 $V_2$，商为
$V_{p-3}\otimes\det^2$。于是
$$
0\longrightarrow S_3
\longrightarrow \mathcal I_2\otimes\det^{m-1}
\longrightarrow W_{\rm hi}
\longrightarrow0.
\tag{1423.12}
$$
这条序列不分裂。以下给不依赖扩张分类的证明。

先剥共同 determinant twist，采用 polynomial substitution 的右作用
$F|g(v)=F(gv)$。上三角幺群的两条不变权线是 $Y^2$ 与
$X^2{\bf1}_{Y=0}$；对角 $\operatorname{diag}(a,d)$ 的角色分别为
$d^2$ 与 $a^2$。而 $V_{p-3}\otimes\det^2$ 的幺群固定线为
$Y^{p-3}\otimes\det^2$，角色是 $a^2$。两角色因 $p>3$ 不同。若有一个 $W_{\rm hi}$ 子模，其这条固定线必映到 $X^2{\bf1}_{Y=0}$。但该向量的全部 $G$ 平移是各有理直线上的 delta 函数，张满 $\mathcal I_2$，与子模维数 $p-2$ 矛盾。这证明 (1423.12) 非分裂；亦等价于保持同一 Borel convention 后的 Frobenius reciprocity/Hom 为零。

原 $\omega_1$ 在 (1423.10) 中由 $UV^m$ 表示，是非零 $N$-固定向量。因为 (1423.11) 的 kernel 没有 $N$-固定，它在 (1423.12) 中项的像非零。又 $S_3^N=0$，故其在商 $W_{\rm hi}$ 中也非零。其 $G$ 张成若不含 $S_3$，便给 (1423.12) 的一个分裂。因此
$$
G\cdot\omega_1\text{ 的一个商含有 }S_3
\text{ 作为组成因子}.
\tag{1423.13}
$$
这里只使用商 (1423.11)。不以 kernel 的 $N$-固定为零，擅自排除它在生成模中的扩张位置。

## 5. 原纯型迫使 β 等于零

Dickson $\mathcal D$ 是 $G$ invariant，因此
$$
W_0=\mathcal D\,V_{p-3}\otimes\det^{1-m}\subset M_p
$$
是一个真正的 simple $W_{\rm hi}$，由 $\omega_0$ 生成。

它与 (1423.10) 的低模交为零。低模被 $C$ 整除；$W_0$ 不被 $C$ 整除：在原 rational line $Y=0$，$\mathcal D$ 的值为 $X^{p^2-p}$，原 Cartan $V^{m-1}$ 的值为非零倍 $X^{p-3}$。所以 $\omega_0$ 的代表模 $C$ 非零。$W_0\cap(C)$ 是 simple 模的子模，故为零。

假设 $\beta(T)\ne0$。在
$W_0\oplus C^{p-3}L_{\rm low}$ 中，将
$G\cdot(\alpha\omega_0+\beta\omega_1)$ 投影到低模，再取 (1423.11) 的商。由 (1423.13)，其像含 $S_3$。前者是 (1423.9) 的像的子模，因此 $S_3$ 必是 $L_T/pL_T$ 的组成因子。但 (1423.8) 允许的两个因子维数分别是 $p-2$ 和 $1$，与 $S_3$ 的维数 $3$ 不同，矛盾。

于是
$$
\boxed{\qquad
\beta(T)=0,\qquad
\Omega_T^{[mp]}
=\frac{3m\gamma^2}{A_1^2}
 ((\mathsf Q-1)T)(1)\,\mathcal D V^{m-1}\eta.
\qquad}
\tag{1423.14}
$$
论证实际使用纯 $V_m$，不能扩大为任意 $E_m$ packet 微分。没有计算或假设 full affine 模 $p^2$ 的第一变形，也没有把越过共振的 $\Theta/p$ 当成原实际几何。

## 6. 第一 p 层 source 差的真实下降与精度

R1374 及下一 $p$ 层札记已付原 source 的严格 $\mu_3$、共同 CM 零截面和完整模 $p$ 精度。在 full affine 完成环内，
$$
z_{\rm CM}=-d^3\mathcal D^3/3+pR+\varepsilon^{3p}R_2,
\tag{1423.15}
$$
其中 $R,R_2$ 在所指 affine 图整。$d$ 是原 source 首单位的相容 $W$ 提升。

不能在这里将 raw $\mathcal D$ 的模 $p$ level invariance 扩成整 invariance。令 $\mathcal H_{\rm tame}$ 是原 CM 粗图实际使用的 tame quotient subgroup，包含所需正规化子和 prime-to-$p$ 六标记稳定子。它的阶为 $p$ 单位；其实际作用固定 source $z_{\rm CM}$。对 (1423.15) 取同一个实际 Reynolds 平均，定义
$$
z^*=-\frac{d^3}{3}\,
 \operatorname{Avg}_{\mathcal H_{\rm tame}}(\mathcal D^3).
\tag{1423.16}
$$
mod $p$ 的首式已经来自原 source，所以这个平均不改
$\bar z^*=-d^3\mathcal D^3/3$。平均后的 $pR$ 和
$\varepsilon^{3p}R_2$ 仍整，且 $z^*$ 真下降到原粗图。

在每个实际 CM 轨道点，source $u_{\rm src}$ 严格为零。R1021/R1374 的实际恒等式
$$
u_{\rm src}=\varepsilon^p(d_0\mathcal D+pR_{\rm src}),
\qquad d_0\in W^\times
$$
因此给 $\mathcal D({\rm CM})\in pR$。所以
$$
z^*({\rm CM})\in p^3R.
\tag{1423.17}
$$
这排除了 reference 的低阶常数污染，而不是只引用特殊纤维 CM 点固定。

在这个原 coarse affine 完成环内，$z_{\rm CM}$ 自身是一个整形式参数：它在实际 CM 截面为零，而其特殊纤维相对原 $t_D=V^3$ 的一次系数 $\lambda_0$ 为单位。因此可用 $z_{\rm CM}$ 展开 (1423.15) 经平均后的差。除 (1423.17) 的常数外，第一差含 $p z_{\rm CM}$；次数 $j\ge2$ 的差含 $p z_{\rm CM}^j$。没有负次幂。来自最后一项的裸估计已为
$$
v_{\pi_0}(\varepsilon^{3p}/\varepsilon^3)
=3m(p-1)=6m^2>2e_0.
\tag{1423.18}
$$

令 $w^*=z^*/\varepsilon^3$，仍保实际 $w=z_{\rm CM}/\varepsilon^3$。算术 $\sigma$ 固定原 $x,y,W$，并仅按 (1423.6) 缩放 $\varpi$。$\mathcal D$ 的总次数为 $p(p-1)$，故 $\mathcal D^3/\varepsilon^3$ 的算术角色是
$\zeta^{-3(p+1)(p-1)}=1$。实际 quotient 数据被 $\sigma$ 保持，Reynolds 平均与它交换。因此 $w^*$ 与 $w$ 一样在原盘上 $\sigma$ 不变，展开系数确落在 $W$。

将 $z_{\rm CM}=\varepsilon^3w$ 代入：

- 常数属于 $p^3R/\varepsilon^3$，其 $\pi_0$ 估值至少 $3e_0-3m>2e_0$；落在 $W$ 后至少含 $p^3$；
- 第一差的线性项给 $p\,a_1w$；
- 次数 $j\ge2$ 的第一差给 $p\varepsilon^{3(j-1)}a_jw^j$，其 $\pi_0$ 估值严格大于 $e_0$，与 $W$ 相交后至少含 $p^2$；
- (1423.18) 的项超过本次精度。

所以，沿同一个原 source 盘，
$$
\boxed{\qquad w^*=(1+pa_1)w\pmod{p^2W[[w]]},
\qquad a_1\in W.
\qquad}
\tag{1423.19}
$$
常数项的更高精度已包含在此式。这里没有要求 raw $V$ 在模 $p^2$ 上固定实际 CM 截面。

原 $\mathcal H_\Omega$ 整且模 $p$ 次数至多 $n$。因此 (1423.19) 只改变旧 $1,\ldots,n$ 列的下一 $p$ 位，不能改变次数 $k_0=n+1$ 的下一 $p$ 位。换 $\Omega$ 为 $\Omega+p\Omega'$ 亦不改它，因为原 $\overline{\mathcal H_{\Omega'}}$ 在该列为零。

最后，在模 $p$ 的固定 affine 模型中，
$$
\bar z^*=\lambda_0t_D+O(t_D^{q+1}),\qquad q=2k_0>k_0.
$$
其首非线性改变在归一盘上从 $p\,w^{q+1}$ 开始，因为
$\varepsilon^{3q}=p$，也不能进入第 $k_0$ 列。由此，该列准确由原 $\Omega^{[mp]}$ 和 source 一次项给出。所有高 $p$ 分母已经包含在前一下一 $p$ 层札记的完整尾界中；本次积分次数 $k_0<p$，没有新的分母返回。

## 7. 临界 Abel 系数与原全部常数

在原 $Q$ 处，
$$
[V^m dV]\omega_0=-c^{p-3}.
$$
直接积分 $V^m dV$，再用 $V^{m+1}=t_D^{n+1}$，没有另一个 ramification 三倍。normal 和 source 阶相加为
$$
mp+3mk_0-a=e_0.
$$
所以 (1423.14) 给
$$
\overline{\frac{[w^{k_0}]\mathcal H_{\Omega_T}}p}
=-\frac{\lambda_0^{-k_0}c^{p-3}}{m+1}
 \frac{3m\gamma^2}{A_1^2}((\mathsf Q-1)T)(1).
\tag{1423.20}
$$

保持 R1374 的原归一
$$
\beta_0=2c_1\sqrt{A_t},\quad
\theta=(\beta_0^3\lambda_0)^{-1}=3A_1^6,\quad
\tau=4A_1,\quad
C_{\rm CM}=-\frac{3\gamma^2\beta_0^{m+1}}{\tau A_t}.
$$
因为 $3k_0=m+1$，
$$
\lambda_0^{-k_0}=\beta_0^{m+1}\theta^{k_0},\quad
c^{p-3}=\frac1{4A_t},\quad
\theta^{k_0}=3^{k_0}A_1^2,\quad
\frac{m}{m+1}=-1.
$$
代入 (1423.20) 正好得到 (1423.1)。所有常数均是已付的原
$\mathbf F_p$ 单位，未加待选比较尺度。

## 8. 真正 I/pI 中的原 whole-MW 行

保持 R1268、R1273、R1307、R1374 的实际格、原 associative form 和状态：
$$
I=(x_0,y)\subset\mathcal R,\quad
\xi=[x_0],\quad\eta_I=[y]\in I/pI,\quad
\mathbb V=\mathsf Q\mathbb U,\quad
\mathsf Q\mathbb V=t_{\rm sp}\mathbb U,\quad t_{\rm sp}=q_{\rm H}^2,
$$
$$
\mathbb T=\eta_I\mathbb V-\xi\mathbb U.
$$
$q_{\rm H}$ 是 R1268 的实际奇 Hecke 元，不能与整数 $q$ 混同。这里将原模中的 $[y]$ 写成 $\eta_I$，避免与尾微分 $\eta$ 混淆。

对整个 ambient $\mathcal R^2$ 的原两组基应用 (1423.1)，再经原
$(M^{\rm sat})^*\simeq I$ 限制。因为每个 ambient 第 $k_0$ 行都含 $p$，所得准确是 $z_{k_0}\in pI$，不只是它在 $\mathcal R$ 中的像可除 $p$。自然评价的符号保持 R1374 (1374.26) 的 $\epsilon_{\rm pol}$、$\epsilon_\infty$：
$$
\boxed{\begin{aligned}
\left[\frac{z_{n+1}}p\right]
={}&-\,\epsilon_{\rm pol}\epsilon_\infty^{-1}
 3^{n+1}A_1C_{\rm CM}
 \bigl((\mathsf Q-1)\mathbb T\bigr)(1)\\
={}&-\,\epsilon_{\rm pol}\epsilon_\infty^{-1}
 3^{n+1}A_1C_{\rm CM}
 \left((t_{\rm sp}\eta_I+\xi)\mathbb U(1)
       -(\eta_I+\xi)\mathbb V(1)\right)
 \quad\text{于 }I/pI .
\end{aligned}}
\tag{1423.21}
$$
所有乘法都是原 $\mathcal R/p\mathcal R$ 对 $I/pI$ 的作用。
$\eta_I,\xi$ 没有被替换为 ambient 像；全部 inactive 因子保留。
不同的实际整 ambient 提升在该列只改 $p^2$，限制后只改 $p^2I$，故除 $p$ 的剩余类也有原格意义。

新行不是旧首 CM 行 $\mathscr D\mathbb T(1)$，也不由
$L_0(\mathbb T)=0$ 自动消失。它对应原
$t_{\rm per}^{p+1}$ 共振槽。本文没有证明 (1423.21) 非零，或它在原共同根处不落入一次 Hensel 导数线。

已发布的下一 $p$ 层上部、middle 消失及 $h=0$ 的整 $L_0$ 消去全部保持；实际仍未知的低列现在为 $1,\ldots,n$。目标仍是在同一个整 Abel 家族中排除真实共同根，不能用这条新公式替代最终非消失。

## 来源与独立核验范围

- R1195 §§2、7，R1203 (1203.11)：同一个几何 corner、character 系数及任意稳定格的 $W_{\rm hi}\oplus\eta_{\det}$ 半单约化。
- R1021 §§1–3：原算术 full-$p$ 问题、全部 Weil 分支、真实 tame eigenparameters、整个 $R'/(p)$ 的常数化和 level 常线性作用。
- R1202 §4：原完整 normal 的 pole、framing 与 determinant 运输；本篇只对原 $W[G]\Omega_T$ 使用。
- R1204、R1214、R1219：原实际 pure 返回、两 deck 的完整首 centre 及同一真实整格。
- [首共振札记](../notes/2026-11-29-original-first-resonant-period-and-critical-high-pole.md) CP.4–14：真正 target 有限 PD 比较、半线性 Cartier、$T=A$ 的 logarithmic carry、最高 pole 和两个局部槽。
- [下一 p 层上部系数札记](../notes/2026-11-29-original-Abel-next-p-upper-coefficients.md)：原 moving-point depth、有限 log、高分母排除、source 严格 $\mu_3$、mod $p$ 精度及中上各列。
- R1374 §§3–7：原 $t_D,\lambda_0,\theta,C_{\rm CM}$ 和真正 $I/pI$ 中的整自然评价。

root 独立亲读 full-G/算术 tame 原来源，核准窄格 $W[G]\Omega_T$、分支次数注入和 pure-JH 排除。O2 独核低 principal-series 非分裂及其三维因子，并亲读同一 full-G/算术字符来源；另独核 (1423.20) 的全部相位化为 (1423.1)。source 的 Reynolds 真下降、实际 CM 常数估值和 $W$ 交由 root/global 逐项核准。全文没有数学程序执行，没有重扫已登记素数窗口；不宣称原共同根或 Serre 主目标已完成。

root 全文独立终核：在原 substitution convention 下重证两条幺群权线和 delta 向量张成，低模仅用 principal-series 商；高模模 C 非零及全部非零分支 degree 注入逐项核。原 W[G]Ω 无需饱和，真实算术 σ 与 level 换基交换；模 p 前读取不带 carry。原粗图 Reynolds 平均保真实 CM 常数 p³，w* 的非线性项经 W 交至少 p²。临界积分与 C_CM 的符号、A₁ 两次幂、全部原 I/pI 限制均按 R1374 再核；仅余低 1…n 下一数字，不据此宣布共同根排除。
