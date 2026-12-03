# 原终端圆的两轴角向后验

本条是 R297 后续端口消费者的局部论证。它不改变原有限 $M,N$、真实物理 meridian 或原曲面，不重新积分整肩。输入是已付同场终端 packet，保留全部 384 个最高物理频率以内的 body 字；只允许把作为验证对象的有限 Cartesian 迹作明确的反射投影或截取。所得误差都是 $C^0$ 误差，不授权对误差半径微分。

源码为 `certify_terminal_angular_bvp.cjs`，SHA256
`7f88ae453886dbf056b8f568c968273d1425a222c0a8e38c69ce002a4cf51a9b`。
它同时报告直接残差积分和准确有限原函数积分两种有效上界，使用较小者。

## 1. 原问题给出的两个准确切向轴

在固定真终点 $\ell_m$，原 chart 已不活跃，故 $u=\xi$。写真实框架

$$
F=(A,T,n),\qquad F^TF=I,\qquad\det F=-1.
$$

原反射使 $M(\ell,0)=M(\ell,\pi/2)=0$。沿这两条物理径线，原径向式 $T_\ell=(M/r)n$ 因而保持初始切向量；R288 的自由赤道给出

$$
T(0)=e_y,\qquad T(\pi/2)=-e_x.
$$

原 Cartesian 反射是：$X,A,n$ 的 $x,z$ 分量关于 $u=0$ 为偶，$y$ 分量为奇；$T$ 的相应符号相反。半周旋转使 $x,y$ 分量反号，$z$ 分量不变。因此有限验证迹的 $x,y$ 只保留奇频、$z$ 只保留偶频，与其原 cos/sin 类型相配。删去的每一个准确有限系数都按绝对值收费；这不是假定原浮点数组已经精确满足这些对称。

设验证框架为 $\widehat F$，它与原已付有限迹之间的完整 Frobenius 统一差界为 $\Psi$。R297 给出的旧统一框架误差 $E_{\rm old}$ 只在以下乘子中使用：

$$
\|\widehat F\|_{\rm op}\leq 1+E_{\rm old}+\Psi=:H.
$$

它不作为本条新初值误差线性加入。

## 2. 角向反对称方程与全部 body 字

真实角向框架方程为

$$
F_u=F\Omega,\qquad
\Omega=
\begin{pmatrix}
0&-\alpha&-\beta\\
\alpha&0&-\gamma\\
\beta&\gamma&0
\end{pmatrix},
$$

$$
\alpha=r_\ell+c,\qquad
\beta=M-b,\qquad
\gamma=N/r+a.
$$

这里 $(a,b,c)$ 是 R250/R286 的真实 body 三体，$r,r_\ell$ 是 R277 真 meridian 在同一真终点的准确区间，$r_{\ell\ell}=0$。全部有限 $\widehat a,\widehat b,\widehat c$ 保留，不作组合 Taylor。$\widehat\Omega$ 仅把 body 三体换成已付有限迹；其余原 $M,N,r,r_\ell$ 不变。

已付 $A_m$ 是三体的 Euclidean 统一误差，所以

$$
\|\Omega-\widehat\Omega\|_F\leq\sqrt2 A_m,\qquad
\|\Omega-\widehat\Omega\|_{\rm op}\leq A_m.
$$

计算完整有限残差

$$
\rho=\widehat F_u-\widehat F\widehat\Omega.
$$

256 频验证框架乘完整 384 频 body 时，残差最高到 640。所有导数均先对准确有限字求导，然后转换为 $2^{-240}$ 包围；没有微分任何统一余项。这里只需常数半径倒数，不需要 $N$ 或 $J$ 的全角最小分母。

取 $L=11/7>\pi/2$。设 $R_\rho$ 为 $\rho$ 的完整 Frobenius 统一上界，$\omega_\star$ 为真实 $\|\Omega\|_{\rm op}$ 上界。直接残差费用为 $L R_\rho$。

## 3. 残差原函数与第二种费用

若残差的一个分量以一个有限 Laurent 中心及统一余项表示，对每个非零频准确除以 $ik$，并选择原函数在 $u=0$ 为零。零频项准确保留为该常数乘 $u$；原统一余项的积分只收费 $L$ 倍，绝不当成零均值。

这给出

$$
I_\star\geq
\sup_{0\leq u\leq\pi/2}
\left\|\int_0^u\rho(v)\,dv\right\|_F.
$$

对误差方程先减去这个原函数，再用反对称输运的范数守恒，得到另一个残差费用

$$
(1+L\omega_\star)I_\star.
$$

因此可取

$$
C_\rho=\min\{LR_\rho,\ (1+L\omega_\star)I_\star\}.
$$

这个最小值是同一验证迹的两种独立有效估计。它能保留高频微分误差的可积结构；不是从有限角点推断抵消。

## 4. 用两个切向轴固定初始旋转

在 $u=0$，反射投影后的 $\widehat A$ 位于 $xz$ 平面。把它准确归一化为 $A_\star$，令

$$
T_\star=e_y,\qquad n_\star=e_y\times A_\star,\qquad
F_\star=(A_\star,T_\star,n_\star).
$$

准确付 $\eta_0\geq\|F_\star-\widehat F(0)\|_F$。源码用

$$
\big||\widehat A(0)|-1\big|
=\frac{\big||\widehat A(0)|^2-1\big|}{|\widehat A(0)|+1}
$$

及有向平方根下界，不引入未付的归一化误差。

真实 $F(0)$ 与 $F_\star$ 具有相同第二列和行列式，所以唯一相差一个绕 $y$ 轴的旋转 $R$。置 $G=R^{-1}F$。它与 $F$ 满足相同右侧角方程，且 $G(0)=F_\star$。反对称传播及第 3 节给出

$$
\sup_{[0,\pi/2]}\|G-\widehat F\|_F
\leq D:=\eta_0+C_\rho+LH\sqrt2 A_m.
$$

再设

$$
\eta_q\geq|\widehat T(\pi/2)+e_x|.
$$

由准确终轴 $T(\pi/2)=-e_x$，

$$
\|R-I\|_{\rm op}
=|R^{-1}e_x-e_x|
\leq D+\eta_q=:C_R.
$$

故在四分圈上

$$
\|F-\widehat F\|_{\rm op}\leq D+C_R,\qquad
\|F-\widehat F\|_F\leq D+\sqrt2 C_R.
$$

真实和验证反射把这些界延伸至整圆，左右乘的反射矩阵均正交。返回原有限迹时，再加入各列的已付删除量；整矩阵加入 $\Psi$。所有角向高导继续由原方程和已付 body 后验显式构造，不能从这些 $C^0$ 界取导数。

## 5. 位置与竖直均值

记有限 body 位置三体为

$$
\widehat v=(\widehat P,r+\widehat Q,\widehat S)^T.
$$

由原真实式 $X_u=Fv$、同场 Euclidean body 误差 $|v-\widehat v|\leq B_m$，以及完整有限位置残差

$$
\rho_X=\widehat X_u-\widehat F\widehat v,
$$

可取

$$
\Gamma\geq
\|\rho_X\|_\infty+(D+C_R)\|\widehat v\|_\infty+B_m
$$

作为整圈 $|(X-\widehat X)_u|$ 的统一上界。真实框架正交使最后一项正好收费 $B_m$。

原反射固定 $X_y(0)=0$、$X_x(\pi/2)=0$。验证位置具有相同准确零值，故分别从相应轴积分得到水平误差

$$
|(X-\widehat X)_{xy}|\leq L\Gamma.
$$

竖直位置不能由角向方程确定一个常数。设两者各自减去真实物理角 $u$ 的均值。反射使均值等于四分圈平均；对任意零均值 Lipschitz 函数 $f$，

$$
|f(u)|\leq
\frac1{\pi/2}\int_0^{\pi/2}|f(u)-f(v)|\,dv
\leq\frac{\pi}{4}\|f_u\|_\infty.
$$

因此竖直居中后的误差至多 $L\Gamma/2$。返回原有限位置迹时，再加准确删除量。源码明确返回 `position_has_an_unfixed_vertical_mean:true`，不把这个结果说成原二进制竖移下的绝对位置界。

若原有限竖直常数项为 $\widehat\mu_z$，R297 的旧位置界仍给出

$$
\mu_z^{\rm true}\in
[\widehat\mu_z-Z_{\rm old},\widehat\mu_z+Z_{\rm old}].
$$

它可用于另行定义完整帽/锥的放置区间。改变竖移定义必须明确登记；角向本条本身没有改变已有放置。

## 6. 独立准确核验与实际消费约束

`verify_terminal_angular_bvp.cjs` 已在实际 V8 数学环境通过 63 项独立核验，包括：

- 有理圆锥圆上的全部有限框架及位置残差；
- 另加竖直常数只改变均值、不改变居中误差；
- 被截去的真实非零高频必须进入返回原迹的费用；
- 有理绕 $y$ 轴旋转及 17 个有理单位圆点上的原框架误差包围；
- 31 组准确三体的反对称矩阵 Frobenius 恒等式；
- 非零残差原函数及其零频积分费用；
- 6 类不合法语义输入拒绝。

这些核验验证公式实现，不代替原 bf5e 的实际消费。原消费者必须守卫原 packet SHA、同场 field/curve/joint/meridian、两份父清单及准确算术源。它只比较两个明确有限验证框架（全 256 频和截取 128 频），全部原 body 字在两者中都保留。数组仍只在工件；没有新增原方程返回层，也没有据此宣布肩锥桥或完整闭族完成。

## 7. bf5e 同一已付端口的实际完整返回

实际 run 47067945608、job 144119670542 成功。它只消费原 run 47063193927 的 artifact 15698861674 内 `terminal-packet.json`，packet SHA256 为
`7d1b961ce1f08d5494f16c961d19121a7f1e15a074b183ac360c8676fbbdc0cc`。
没有再次提取原大数组、重做 18/30 次组合、重求原场或积分整肩。

新 artifact 为 15700676337，ZIP SHA256
`ec6b4a4ed28777f550f4745f545fc5a2f9a9da6a422255b2a758fff34effcaf3`；
`terminal-angular-bvp.json` SHA256 为
`52fea863030f1de94da83a2f9b9f17bdf5e8e309f5ed27670c40d10125d84dbf`。

两份验证的 body 最高物理频率都是 384，全部保留。表中为完整向上十进制界：

| 项目 | 256 频验证框架 | 128 频验证框架 |
| --- | --- | --- |
| $\|\rho\|_F$ | $7.765071483480\times10^{-12}$ | $1.759565895040\times10^{-12}$ |
| 直接残差积分费用 | $1.2202255188325\times10^{-11}$ | $2.765032120777\times10^{-12}$ |
| 原函数加反对称输运费用 | $7.12163110616\times10^{-13}$ | $6.75376828791\times10^{-13}$ |
| 返回原完整迹的框架 operator 误差 | $4.779681375726\times10^{-12}$ | $4.736305899105\times10^{-12}$ |
| 返回原完整迹的框架 Frobenius 误差 | $5.767392053187\times10^{-12}$ | $5.708170809633\times10^{-12}$ |
| 去真实竖直均值后的水平位置误差 | $1.5610364483275\times10^{-11}$ | $1.5532581029684\times10^{-11}$ |
| 去真实竖直均值后的竖直位置误差 | $7.804522619759\times10^{-12}$ | $7.765630892964\times10^{-12}$ |

128 是新的有限验证截取，不是新的原方程精化层。它把返回原迹所需的完整删除费用一起计算；没有把截去字默认为零。

本次框架残差的原函数估计明显收紧直接绝对值累积。body 统一 $A_m$ 费用仍保留。位置表尚使用第 5 节的直接残差积分；其有限位置残差约 $6.09\times10^{-12}$，这部分还可另按准确有限原函数消费，不把该表当作真实接缝位差下界。

该 run 也只读补核了原首版提取 packet 的全部依赖：`certify_signed_polynomial_trial.cjs`、`certified_signed_polynomial.cjs`、reader、准确 Q 及 canonical 源均存在且逐字相同。原提取器 SHA 保持 `b8415fdf94b401886306970a83862622c5872e752b2b4d5139ddc6b05ee06463`，没有冒称它当时已经含后来增加的守卫。独立补核文件 SHA256 为
`eaf280759245db4c3b7d9b142218d698335c3d96092a0b65e6bb1bdd00e46e50`。

真实 `git pull` 及双规则核对于 2026-12-03 08:36:01 UTC 读到
`13cabd9e4cd932725a4cbf79e14dacd8094aae7b`，双 README 相对已读基线无变化。完整闭族和肩锥桥仍未在本条中宣布完成。

## 8. 只收 operator 费用，以及位置残差的准确原函数

后继 `refine_terminal_angular_bvp.cjs` 的 SHA256 为
`142850ac958dc8cc414414d69c26975edbbaf7e2ce7b5583265b52ea0f7380a4`。
它冻结并消费第 7 节已有 $\rho$ 和 $I_\star$，没有重算框架残差。

矩阵 operator 范数同样在左右正交输运下保持。因而只要求该范数时，第 4 节可独立改为

$$
D_{\rm op}=\eta_0+C_\rho+LH A_m,
\qquad
C_{R,{\rm op}}=D_{\rm op}+\eta_q,
$$

$$
\|F-\widehat F\|_{\rm op}
\leq D_{\rm op}+C_{R,{\rm op}}.
$$

这里原来的 Frobenius 残差和原函数上界仍可作为 operator 上界使用，初始 $\eta_0$ 也保留原有效上界；只有 body 误差项使用准确 $\|\Omega-\widehat\Omega\|_{\rm op}\leq A_m$。这不把新的 operator 界标成 Frobenius 界。第 7 节的旧 Frobenius 结论保持原样。

对第 5 节的每个位置残差，写准确有限 Laurent 中心 $\rho_{X,0}$ 与统一运算余项 $\varepsilon_X$。反射强制中心零均值；逐频准确积分得到 $K=(K_x,K_y,K_z)$，常数选为

$$
K_x(\pi/2)=0,\qquad K_y(0)=0,\qquad
\operatorname{mean}_u K_z=0.
$$

奇频 cos、奇频 sin、偶频零均值 cos 分别自动给出这三个准确条件。消费者显式检查频率、奇偶和零频，不把未知常数丢掉。

设 $E_{\rm op}$ 是相对于当前有限验证框架的 operator 误差，令

$$
\Gamma_0
=E_{\rm op}\|\widehat v\|_\infty+B_m+\varepsilon_X.
$$

把 $K$ 从位置误差中剥离后，剩余项才按轴或均值条件积分。因此

$$
|(\Delta X)_{xy}|
\leq\|K_{xy}\|_\infty+L\Gamma_0,
$$

$$
|\Delta X_z-\operatorname{mean}_u\Delta X_z|
\leq\|K_z\|_\infty+\frac L2\Gamma_0.
$$

这里 $\Delta X=X-\widehat X$，并非仅对真实 $X$ 去均值。返回原 packet 完整 256 频位置时仍逐项加入删除费用。所有 body 字保持到 384，原物理半径、三体和真实图均不变。

11 项独立准确核验已通过：真圆、分别在 $x,y,z$ 加一个已知频率的显式原函数（其误差按振幅而不是频率计）、operator body 费用缩小、非零积分常数拒绝，以及原已付位置残差身份改变的拒绝。真实 bf5e 消费另外核对输入 packet 和原 BVP 报告的完整 SHA；这次收紧没有重新提取或组合原迹。

## 9. 同场 operator／位置原函数的实际回执

run 47069528444、job 144125066209 完整成功；artifact 15700107683 的 ZIP SHA256 为
`affe74824cd46d8baaab48631dee74181c959b99db49ea878e97ee7969de2deb`。
`terminal-operator-primitive.json` SHA256 为
`2a673e4d171414c06e227b4bade02d6ac1be01f26455cbad0494383c981e37e7`。

结果均已经加删除费用返回原 packet 的完整 256 频有限迹：

| 项目 | 256 频验证框架 | 128 频验证框架 |
| --- | --- | --- |
| 原框架 operator 统一误差 | $3.804002062348\times10^{-12}$ | $3.760626585727\times10^{-12}$ |
| 去真竖直均值后的水平误差 | $5.163940432402\times10^{-12}$ | $5.092376802089\times10^{-12}$ |
| 去真竖直均值后的竖直误差 | $2.599396911115\times10^{-12}$ | $2.563625440951\times10^{-12}$ |
| 去真竖直均值后的三维 Euclidean 误差 | $5.781275386185\times10^{-12}$ | $5.701269761724\times10^{-12}$ |

128 版本的已知有限位置残差原函数费用只有水平 $6.5334339058\times10^{-14}$、竖直 $5.0763831313\times10^{-14}$。剩余主要费用是 $E_{\rm op}\|\widehat v\|+B_m$；不能把这些统一上界视为真实位置缺陷或不可继续收紧的下界。

这里的竖直误差准确是

$$
(X_z-\widehat X_z)
-\operatorname{mean}_u(X_z-\widehat X_z).
$$

原有限迹的准确竖直均值为
$674243811189517/562949953421312$。
水平结果也已付全部删除费，不需要消费者再把 128 当成新原曲面。若最终选择
$d_*=\operatorname{mean}_u(X_z-C_z)$，
应把名义有限差 $\,\widehat X_z-C_z\,$ 也按同一个真实物理角均值中心化，再加本条误差；在原目标参数 $\theta$ 中，这个均值积分必须含 $du/d\theta=1+\psi_\theta$。本条不声称原二进制显示竖移就是 $d_*$。

原框架残差和其原函数没有重算，全部 384 频 body 字继续保留。原 1182 格肩几何、原帽证和原场身份均不变。实际 `git pull` 于 2026-12-03 08:46:27 UTC 读到
`f93d340dc0cdf70caf3c66e848ffc14cb9d330fb`，
双规则相对已读基线无变化。所有误差仍是 $C^0$ 或明确的 operator 范数界，完整闭族完成标志继续为 false。


## 10. 空间反对称误差、两个真轴以及方向保持的位置传播

本节新核 certify_terminal_spatial_skew.cjs 的 SHA256 为
fb1c228afee6aca90d01627eb27e49329e9d162b4947c4a1338370c9fdd0bcb4。
它消费原 packet 及第 7、9 节两份已付回执。下面的 $E$ 是第 9 节相对于当前有限验证框架的有效 operator 界，不是返回原完整迹后又重复收费的界。设 $E<1$、$H=1+E$、$\Delta=F-\widehat F$，定义

$$
D=F\widehat F^{\mathsf T},\qquad
[w]_\times=\operatorname{skew}D,\qquad
G=\widehat F\widehat F^{\mathsf T}-I.
$$

真实 $F$ 为正交框架，原定向为 $\det F=-1$。有限 $\widehat F$ 不必正交；下面始终保留其 Gram 缺陷。所有 body 仍保留到原 384 频，所有未知统一误差只使用 $C^0$ 语义。

### 10.1 完整空间恒等式与有限轴缺陷

写 $\Omega-\widehat\Omega=[\delta e]_\times$，则 $|\delta e|\leq A_m$。对原有限残差
$\rho=\widehat F_u-\widehat F\widehat\Omega$，准确有

$$
D_u
=\widehat F[\delta e]_\times\widehat F^{\mathsf T}
 +\widehat F\rho^{\mathsf T}
 +\Delta\bigl([\delta e]_\times\widehat F^{\mathsf T}
                  +\rho^{\mathsf T}\bigr).
$$

第一项是反对称矩阵，且
$B[v]_\times B^{\mathsf T}=[\operatorname{cof}(B)v]_\times$；
因此该项的 axial 向量范数至多 $H^2A_m$。定义准确有限已知中心

$$
k=\operatorname{axial}
       \operatorname{skew}(\widehat F\rho^{\mathsf T}).
$$

程序中的有向 Laurent 运算将其包为中心 $k_0$ 加统一向量余项
$\varepsilon_k$。于是

$$
w_u=k_0+\xi,\qquad
|\xi|\leq b
 :=H^2A_m+E(HA_m+\|\rho\|_F)+\varepsilon_k.
$$

这里 $\varepsilon_k$ 已含准确半径区间及有限乘法全部余项；没有把这些余项微分。

有限迹依原反射精确投影。于 $u=0$，
真实 $T=e_y$ 而有限 $\widehat T=t_y e_y$，$t_y$ 不必等于 $1$；
真实及有限 $A,n$ 都在 $xz$ 平面。故 $D$ 的第 $y$ 行、列都为
$t_y e_y$，直接推出

$$
w_x(0)=w_z(0)=0.
$$

于 $\ell=\pi/2$，真实 $T=-e_x$、有限 $\widehat T=t_x e_x$，
相应第 $x$ 行、列都为 $-t_x e_x$，故

$$
w_y(\ell)=w_z(\ell)=0.
$$

这四个准确条件没有假定有限轴向量单位化。实际输出另保
$|t_y-1|$、$|t_x+1|$，其影响计入 $G$。真实曲面和真实框架均未旋转。

### 10.2 零频相容性与不丢方向的四分圈界

反射使 $w_x,w_y,w_z$ 分别具有奇频 sin、奇频 cos、偶频 sin 类型。
于是 $k_{0,x},k_{0,y},k_{0,z}$ 分别是奇频 cos、奇频 sin、偶频 cos。
对全部非零频准确积分，得到 $K$，其条件为

$$
K_x(0)=0,\qquad K_y(\ell)=0,\qquad
K_z(0)=K_z(\ell)=0.
$$

$k_{0,z}$ 的零频不能无条件丢掉。设其值为 $a_0$，由两个真实端轴，

$$
a_0\ell+\int_0^\ell\xi_z\,du=0.
$$

因此 $|a_0|\leq b$，程序也显式核查。只有使用该准确相容式后，才有

$$
w_z(u)-K_z(u)
=\int_0^u\xi_z\,dt-\frac u\ell\int_0^\ell\xi_z\,dt.
$$

令 $t=u/\ell$，逐分量得到

$$
|w_x-K_x|\leq t\ell b,\quad
|w_y-K_y|\leq(1-t)\ell b,\quad
|w_z-K_z|\leq2t(1-t)\ell b.
$$

准确多项式不等式
$t^2+(1-t)^2+4t^2(1-t)^2\leq1$
给出向量界 $|w-K|\leq\ell b\leq Lb$。故可取

$$
W=\|K\|_\infty+Lb.
$$

有限向量范数同时用逐分量上界及先合平方多项式的上界，取两者较小值。
反射将这组界扩展到完整闭角圈。

### 10.3 返回真实框架的准确对称部分

利用真实 $FF^{\mathsf T}=I$，准确恒等式为

$$
\Delta\widehat F^{\mathsf T}
=[w]_\times-\frac12(G+\Delta\Delta^{\mathsf T}).
$$

若 $g\geq\|G\|_{\rm op}$，则

$$
E_{\rm skew}
=\frac{W+(g+E^2)/2}{1-E}
$$

是当前有限验证框架的新 operator 界。$g$ 在本核中由完整九分量
Frobenius 上界给出。分母来自旧界给出的
$\|\widehat F^{-1}\|_{\rm op}\leq(1-E)^{-1}$；
二次项也只使用旧已付 $E$，不存在用尚待证明的新界反推自身。
可与旧 $E$ 取最小值，再加入原 128 截取／反射投影的全部删除费用，
返回原 packet 的完整 256 频框架。

### 10.4 位置保留空间方向，竖直只减同一真物理均值

令
$\widehat v=(P,r+Q,S)$、$U=\widehat F\widehat v$，
$\rho_X=\widehat X_u-U$。准确有
$X_u=F(\widehat v+\delta v)$、$|\delta v|\leq B_m$。
若 $V=\widehat F^{-\mathsf T}\widehat v$，则
$V-U=-GV$。将上节恒等式代入得

$$
\Delta\widehat v=[w]_\times U+\eta,\qquad
|\eta|
 \leq C_g
 :=\frac{Wg+(g+E^2)/2}{1-E}\|\widehat v\|_\infty.
$$

已知有限导数为 $h=K\times U-\rho_X$。全部非零频准确积分得到 $J_X$，
选 $(J_X)_x(\ell)=0$、$(J_X)_y(0)=0$、
$\operatorname{mean}_u(J_X)_z=0$；其有限运算余项记 $\varepsilon_h$。
设 $V_{xy}\geq|U_{xy}|$、$V_z\geq|U_z|$，并令
$R=B_m+C_g+\varepsilon_h$。

对未知 $e=w-K$，前节分量界保留了方向。水平导数满足

$$
|(e\times U)_{xy}|
 \leq b\left[2u(1-u/\ell)V_{xy}+\ell V_z\right].
$$

从相反轴分别积分 $x,y$，两分量合范数不超过此向量上界在整四分圈
的积分，因此

$$
|(\Delta X)_{xy}|
 \leq\|(J_X)_{xy}\|_\infty
 +L^2b(V_{xy}/3+V_z)+LR.
$$

竖直导数满足
$|(e\times U)_z|\leq\ell bV_{xy}$。同一真实物理角的零均值原函数
至多收 $\ell/2$ 倍导数界，因此

$$
|\Delta X_z-\operatorname{mean}_u\Delta X_z|
 \leq\|(J_X)_z\|_\infty
 +\frac{L^2}2bV_{xy}+\frac L2R.
$$

有限 $J_X$ 的误差与未知强迫误差分别收费，未把有限空间 skew 近似当成
真实 skew。上述位置界最后同样加原完整 packet 的删除费用。
$\Delta X=X-\widehat X$；均值是两者之差的真物理 $u$ 均值。
它可以供 $d_*=\operatorname{mean}_u(X_z-C_z)$ 放置使用，但不把
$\operatorname{mean}_uX_z$ 本身误当成 $d_*$。

### 10.5 独立准确核验及消费范围

verify_terminal_spatial_skew.cjs 的 SHA256 为
7f72db1ded857e8c2f1188ba9dfcc25886ab43c565e481eafc543e335358f338。
345 项独立准确核验在 V8 完整通过，包括：

- 真有理圆、非单位的两个有限轴切向量及有限 frame 扰动；
- 17 个有理单位圆点上准确矩阵恒等式和六个有理单位向量的实际作用；
- 非正交有理矩阵的 cofactor 恒等式，以及同时两轴分量包围式；
- 三个具有已知位置原函数的非零频扰动、128 返回原完整迹的删除费；
- 不同验证阶及原残差身份改变的拒绝。

这些是对新数学公式及实现的独立核验，不是原 bf5e 字段的替代证书。
实际消费将另绑定原 packet、第 7 节和第 9 节回执的完整 SHA，
并逐字复核本次重建的有限 $\rho,\rho_X$ 上界仍等于已付值。
原 1182 格、原字段、原 30 次组合均不重跑；只有终端有限多项式的
空间 skew 和准确原函数新增运算。完整闭族标记仍为 false。


## 11. 同场空间 skew 的完整实际回执

run 47073288762、job 144137919451 完整成功；artifact 15703380238
为 7249 bytes，其 ZIP SHA256 为
12c049b609e176bafc1f9a972dfb1cab7c2a1fac3b530913805698c3396e2514。
terminal-spatial-skew.json 的 SHA256 为
b407df7bad9722ab62b942c9f3a59bff95779747ca3cbf6f4624f741a3bdcd99。
Node 24 实际运行了全部 345 项独立准确核验，并消费原 packet 和两份
已付后验回执。两验证阶重建的原 $\rho,\rho_X$ 上界均逐字等于第 7 节。

以下均为有向上界，且已经返回原 packet 的完整 256 频有限迹：

| 项目 | 256 频验证框架 | 128 频验证框架 |
| --- | --- | --- |
| 原框架 operator 误差 | $1.381212346942\times10^{-12}$ | $1.383234722677\times10^{-12}$ |
| 居中水平位置误差 | $1.924643344032\times10^{-12}$ | $1.898762799979\times10^{-12}$ |
| 居中竖直位置误差 | $1.356782599516\times10^{-12}$ | $1.343844228699\times10^{-12}$ |
| 居中三维位置误差 | $2.354805941915\times10^{-12}$ | $2.326202373310\times10^{-12}$ |
| 有限框架 Gram 的 Frobenius 上界 | $9.4382106256\times10^{-14}$ | $4.0882888823\times10^{-14}$ |
| 已知空间 skew 原函数向量界 | $1.42816885260\times10^{-13}$ | $1.41010561092\times10^{-13}$ |

同一原 packet 可对不同有效范数分别取两列较小值；不能把这些
operator 误差标为 Frobenius 误差。有限两个轴的单位长度缺陷并不为零：
256 阶分别至多 $1.849958898\times10^{-15}$、
$2.862944236\times10^{-15}$；
128 阶分别至多 $3.94723978\times10^{-16}$、
$3.06598639\times10^{-16}$。第 10 节的真轴零条件对这些非单位有限迹仍成立，
完整 Gram 费用也实际保留。

128 阶的未知空间 skew 强迫至多
$7.49476709546\times10^{-13}$，水平和竖直方向积分费分别至多
$4.05330473978\times10^{-13}$、
$5.69677075193\times10^{-13}$。
已知有限位置原函数只收
$4.2015264495\times10^{-14}$ 与 $4.9118244632\times10^{-14}$。
$B_m$ 的水平 $LB_m$ 费用仍约 $1.42\times10^{-12}$；
本条保留这一有效统一收费，不声称它是真实位差或不可收紧的下界。
均值、同图、原姿态和完整字语义仍严格沿用第 9、10 节。

实际 git pull 于 2026-12-03 09:10:01 UTC 读到
3b2e0ea2f25b302bf79bfd6756fbfc9a3d13839d，
双 README 相对已读基线均未变化。此次未重求原场、未重跑 1182 格，
也未重做原 30 次坐标组合；所有原肩、帽及几何证书保持。
本条仅为真实终端后验收紧，完整肩锥桥和闭族完成标志仍为 false。


## 12. 真径向单位 Gram 与角切向的空间方向费用

新接口 certify_terminal_tangent_skew.cjs（SHA256
1e8ae29172b96986b1cd6f99d308458914ed7a85ec74024c35589676f56d9f1b）
只在冻结第 10 节源码中加入一个只读 capture 点；移除此点必须逐字恢复
原源码，重新形成的标量回执也必须与第 11 节逐字段完全相同。
它不修改原核、原图、原组合或原有限验证框架。

设当前有限验证框架的前两列为 $\widehat A,\widehat T$，并令
$V=\widehat A\times\widehat T$。第 10 节对任意体向量的准确变换给出

$$
A-\widehat A=w\times\widehat A+\eta_A,\qquad
|\eta_A|\leq C_A
 :=\frac{Wg+(g+E^2)/2}{1-E}.
$$

因而

$$
\widehat T\cdot(A-\widehat A)
=K\cdot V+(w-K)\cdot V+\widehat T\cdot\eta_A.
$$

已知 $K\cdot V$ 先按完整有向 Laurent 多项式相乘再取上界，不将其当成
未知强迫。设 $v_h\geq|V_{xy}|$、$v_z\geq|V_z|$，第 10.2 节在
$t=u/\ell$ 的同时分量包围给出

$$
|(w-K)\cdot V|
\leq Lb\left[
 v_h\sqrt{t^2+(1-t)^2}+2t(1-t)v_z
 \right].
$$

写 $x=2t(1-t)\in[0,1/2]$。若 $2v_z^2\geq v_h^2$，函数
$v_h\sqrt{1-x}+v_zx$ 在该区间单调不减，因此统一上界为

$$
\mathcal E=v_h/\sqrt2+v_z/2.
$$

否则使用仍有效的 $v_h+v_z/2$。所有平方根都准确向上取整；程序没有
用角采样证明这一步。于是当前有限切向作用界为

$$
J=\|K\cdot V\|_\infty+Lb\mathcal E
   +\|\widehat T\|_\infty C_A.
$$

令 $R_A,R_T$ 是返回原 packet 完整 256 频 $A,T$ 的全部删除费用，
$E_A$ 为当前验证框架中 $A$ 的有效误差，可用第 11 节 operator 界。
对任一精确单位目标锥角切向 $t_C$，若已有纯有限界

$$
\tau\geq\|t_C-\widehat T_{\rm original\,256}\|_\infty,
$$

则

$$
|t_C\cdot(A-\widehat A_{\rm original\,256})|
\leq C_{\rm ang}+\tau E_A,\qquad
C_{\rm ang}=J+R_TE_A+R_A.
$$

新报告输出 $C_{\rm ang}$、$E_A$ 及原 $A$ 的向量误差 $E_A+R_A$；
$\tau$ 的实际目标消费须另由原目标锥与已付有限组合给出，本接口不假定
它为零，也不预先声称已付这个目标差。

真正肩图的 $X_\ell=A$ 是单位向量。R295 的原精确锥度量给
$|C_\ell|=1$ 且 $C_\ell\perp t_C$。故

$$
C_\ell\cdot(A-C_\ell)=-\frac12|A-C_\ell|^2.
$$

若 $\beta\geq|t_C\cdot(\widehat A_{\rm original\,256}-C_\ell)|$、
$a\geq|\widehat A_{\rm original\,256}-C_\ell|$，便有实际两维切向界

$$
\left|\Pi_{T_C}(A-C_\ell)\right|
\leq
\sqrt{
 \left[\frac12(a+E_A+R_A)^2\right]^2+
 \left[\beta+C_{\rm ang}+\tau E_A\right]^2
}.
$$

这只改善零阶角导的径向一 jet；它没有把单位 Gram 恒等式冒充
$\partial_u$ 或 $\partial_u^2$ 的未知误差界。其他 jet 继续使用各自
已付公式。

verify_terminal_tangent_skew.cjs（SHA256
87f63d3d8ad346eef8a591322de1042d21592029bd39c0bc7ca21674990754bc）
的 140 项独立准确核验已通过：有限非单位切向扰动、真实角向作用、
17 个有理单位圆点的不同单位锥径向 Gram 恒等式、128 返回原 256 的
删除费、准确方向包围多项式和只读回执身份拒绝。
实际 bf5e 的目标 $\tau,\beta,a$ 及肩锥桥仍须由其自身数据消费；
本条不宣称完整闭族已完成。


## 13. 同场角切向方向费用的实际回执

run 47074968983、job 144143716664 完整成功；artifact 15704405365
为 6245 bytes，ZIP SHA256 为
b25fdcdc127602fdc3a7db1833d7e419d5fd63e6d432f15c2f366dfe725d0ba5。
terminal-tangent-skew.json 的 SHA256 为
b05d0053b33e84a47c63af64da00209a27851c30a7ac9988dc000bdfd479679b。
冻结源码 capture 后第 11 节标量回执逐字段完全相同，Node 24 的
140 项独立准确核验实际全过。

| 原完整 256 频参照的费用 | 256 阶验证 | 128 阶验证 |
| --- | --- | --- |
| $C_{\rm ang}$ | $7.33095493204\times10^{-13}$ | $7.18771062899\times10^{-13}$ |
| $\tau$ 的系数 $E_A$ | $1.367757053437\times10^{-12}$ | $1.339201120516\times10^{-12}$ |
| 原 $A$ 的向量误差 $E_A+R_A$ | $1.376172037589\times10^{-12}$ | $1.368105241795\times10^{-12}$ |
| 已知空间 skew 角投影 | $2.1637837166\times10^{-14}$ | $1.3573878470\times10^{-14}$ |
| 未知空间 skew 角投影 | $6.55851618752\times10^{-13}$ | $6.55851618731\times10^{-13}$ |

128 验证中，完整有限 $V=\widehat A\times\widehat T$ 的水平范数至多
$0.081382996311905745086392$，竖直绝对值至多
$0.998644463097060624226663$，
准确方向系数 $\mathcal E\leq0.556868700113958651987086$。
Gram／二次项费用为
$2.0441444419\times10^{-14}$，返回原 $A$ 的删除费为
$2.8904121280\times10^{-14}$，原 $T$ 的删除费也完整包含在
$R_TE_A$ 中。有限轴非单位和实际方向误差均没有被省掉。

这份回执已经支付第 12 节的常数和系数，但并未替目标锥支付
$\tau,\beta,a$。当同目标有限组合提供这三项后，才能据准确单位 Gram
得到实际 $\delta_1$ 的切平面范数；不能单独把 $C_{\rm ang}$ 当作完整
肩锥接缝或其所有角导的界。

实际 git pull 于 2026-12-03 09:20:15 UTC 读到
115a1c5549dc30343edd5c51b4fe57d111ee06a6，
双 README 相对已读基线均未变化。此项仍只收紧同原真实图的终端后验，
没有添加原场精化、重求或完整闭族完成声明。


## 14. 外部同试场端点 $A/B$ 的纯标量重价接口

reprice_terminal_paid_moments.cjs 的 SHA256 为
ac4740582c162bd5a25a922d898993fdf1fe4ce3861ba4463813a78f119b179b。
它为后继已证明的更紧 $A_m,B_m$ 提供接口，未在本节宣称已有新的
全域端点 $A/B$ 证书。原 packet、原 30 次组合及其有限体字均保持。

全部新计算仅消费第 7、9、11、13 节回执里的整数标量。
已知 $\rho,K,G,J_X$、空间速度上界、角切向方向系数、返回原 256 的
删除费都不重算。程序逐项反查冻结输出中的准确整数等式。
例如第 10 节输出的 forcing 是三个非负向上整数项的准确相加，所以可从
该总数减去两个已知、按原固定顺序重建的整数项，准确恢复
$\varepsilon_k$。这里反解的是固定源码实际写出的整数求和式，
并非从两个未知函数的上界相减来推导误差。

若旧报告的 $C_A>0$ 且原有限速度收费为
$G_X=\lceil C_A V_{\rm old}\rceil_{240}$，
则有 $V_{\rm old}\leq G_X/C_A$；独立也有

$$
|\widehat v|
\leq\frac{\sqrt{U_{xy,\max}^2+U_{z,\max}^2}}{1-E_{\rm prior}}.
$$

程序取这两个向上界较小值；$C_A=0$ 时仍有第二个界。
因此不需要重新形成有限 $\widehat v$ 或任何矩阵多项式。
有限 $\widehat T$ 的范数可用 $1+E_{\rm prior}$；此前已付的空间 frame 界
可作为新的独立先验，二次项不依赖未证明的新结论。

外部 $A',B'$ 必须针对同一原有限体试场、同一原均值和真物理端点。
有效输入后取 $A=\min(A_m,A')$、$B=\min(B_m,B')$，
重新代入第 10、12 节的同一证明；仍检查两真轴的零频相容条件。
原 $A_u,B_u$ 不替换，显式保留于输出。不会把新的 $A/B$ 改写进原 packet。

CLI 顺序为：

    PACKET BVP REFINED SKEW TANGENT ENDPOINT BINDING OUT

前五个文件的 SHA256 在源码中固定为已经付过的原回执。
ENDPOINT 沿用原 R296 全域回执字段，必须满足：

- complete_original_domain 为 true，completed_cells 为原 1182，
  scale_bits 为 240；三格 probe 或前缀无法通过；
- physical_end、covered_end 均逐字等于 packet 的准确真 cut；
- initial.exact_mean_shift 与 packet 原均值逐字相同；
- identity 中 field_sha256、trial_sha256、partition_sha256 分别等于
  原 6955 字段、ba43 体试场、c8e7 真闭格分段；
- parent_metric_sha256、parent_rows_sha256、certificate_manifest_sha256
  分别逐字等于原 packet 已付 metric.json、metric.json.rows.jsonl 和 metric manifest 的 SHA256；
- frame_error_upper、body_error_upper 是非负的 $2^{-240}$ 整数。

BINDING 的 kind 必须为 HELD10-SAME-TRIAL-ENDPOINT-BODY-BINDING-v1；
它准确绑定 original_packet_sha256、endpoint_sha256 和完整
endpoint_source_sha256。最后一项必须逐字段等于端点回执的
identity.source_sha256。后继实际 workflow 还须核对该证书的原 Actions
run、artifact 和源码身份，不能用未完成 probe 的标签替代全域证明。

59 项准确核验验证了标量重价随更紧 $A/B$ 单调、原输入完全不改、
较松外部界只采用旧有效界，并拒绝前缀、不同 cut／均值／原试场／分段／
源码或错误尺度。核验源 verify_terminal_paid_moment_repricing.cjs 的
SHA256 为
f1c42fb81b3df96fa9c3d8b32dd7524c86f7b5ea6057d892a15b72b644951573。
另对实际已付标量以原 $A_m,B_m$ 做了整数核回，所有固定求和式均相符；
这不是新端点证书，也没有重新形成原有限矩阵。

最终输出保留原 identity、packet_sha256 和四个 paid_* 父回执 SHA256，
并另存 external_endpoint_sha256、external_binding_sha256、完整
external_endpoint_identity、当前 source_sha256 和完整公式 sources。
external_body_proof_binding_verified 与 complete_external_body_endpoint
只有通过上述全部检查才为 true。

results 按 frame_order 给出 256 和 128 两个验证框架，但每一项
original_* 都已包含返回原 packet 256 频迹的完整费用。
root 的有向消费者直接读取 original_frame_operator_bound、
original_centered_horizontal_position_bound、original_centered_vertical_position_bound、
original_A_error、angular_target_gap_constant 和 angular_target_gap_coefficient。
每一界均是 {integer, scale_bits:240, decimal_upper}；只有前两字段定义准确值。
不得把 128 验证框架误作新原曲面或省掉返回 256 的费用。

selected 可分别取两个有效验证的最小 frame／水平位置／竖直位置上界，
再以准确向上平方根合成位置范数；角切向候选仍需用同一候选的
常数和系数，加上目标端独立已付的 tau 后比较。
posterior 中只替换 A、B、frame、position，采用明确分母 $2^{240}$ 的
有理字符串，原 Au、Bu 及其它字段逐字继承；original_Au、original_Bu
另行保留。它是供新消费者使用的后验对象，不改写原 packet。
mean/cut、已付有限矩阵矩与 18+12 次组合均不重算；
original_paid_moments_reused_exactly 表示复用这些原有限量，
不表示新的标量输出与旧标量回执逐字相同。

在新完整 ENDPOINT 证明实际返回前，本接口不启动实际重价消费者，
也不因此声称肩锥桥或完整闭族已完成。


## 15. 原 Frenet 可展面的非零径向法向速率

本节保留原 R295 的真正 Frenet 表示和随 $s$ 变化的材料相位。
内在 $r_s$ 常数不意味着 $n_s=0$；固定物理 $u$ 时原 $\theta$ 一般会变。
这里给出的只是同一原表示的准确速率公式，可在必要时收紧一般曲面的
法向输运收费，不把原可展面替换成直母线的材料参数化。

按 R295 的记号，

$$
c_s=\frac{R+t}{r},\qquad s_n=\frac{bt}{r},\qquad
u_0=c_s+bs_n,\qquad v_0=bc_s-s_n,
$$

且 $c_s^2+s_n^2=1$。因此准确有

$$
v_0=\frac{bR}{r},\qquad u_0^2+v_0^2=1+b^2.
$$

使用原正分支 $r,J,u_0>0$，原真二形系数为

$$
L=\frac{Cv_0^2}{rJu_0},\qquad
m=\frac{Cv_0}{J},\qquad
n=\frac{Cru_0}{J}.
$$

在准确正交单位基 $(X_s,X_u/r)$ 中，shape 矩阵是

$$
\begin{pmatrix}
L&m/r\\
m/r&n/r^2
\end{pmatrix}.
$$

其行列式准确为零，唯一可能非零的主曲率为

$$
\kappa=L+n/r^2=\frac{C(1+b^2)}{rJu_0}.
$$

沿固定真实物理角，Weingarten 公式因此给

$$
\|n_s\|
=\sqrt{L^2+(m/r)^2}
=|\kappa|\frac{|v_0|}{\sqrt{1+b^2}}
=|\kappa|\frac{R|b|}{r\sqrt{1+b^2}}.
$$

这通常为非零值；没有删除 $v_0$ 或冻结材料相位。
如果同一原可展带已有 $|\kappa|\leq K$、$|b|\leq B$、
$r\geq r_{\min}>0$，则由 $x/\sqrt{1+x^2}$ 的单调性，

$$
\|n_s\|\leq
K\,\min\!\left\{1,\frac{RB}{r_{\min}\sqrt{1+B^2}}\right\}.
$$

因而在法向修补仍使用 cut 处原法向 $n(s_m,u)$ 时，

$$
|n(s,u)-n(s_m,u)|
\leq |s-s_m|\sup_{[s_m,s]}\|n_s\|.
$$

一般桥界中用 $K|s-s_m|$ 支付的切平面泄漏，可以按此更小且仍非零的
速率支付。原曲率 $K$ 自身、修补的完整一二阶导、平方 Gram 项及所有
几何费用仍要保持；这条式子不许可将法向输运项设为零。
若按每个桥子格使用 $r_{\min}$，它必须覆盖从 cut 到该子格的整段，
不是只覆盖子格局部。

developable_radial_normal_rate.cjs 的 SHA256 为
bab875fa88b69562afc35db08b91476370ab978dbf825d726053d3a7a7b4d960。
其接口 radialNormalRate({curvature,bound_b,R,radius_lower})
仅作准确有理数和 $2^{-240}$ 向上平方根运算。输入 $K,B,R,r_{\min}$
仍须由同一个实际原可展带的证书提供。
原 target cache 已保存 $b$ 的完整有向有限表示，可复用它的全角范数；
不需要重新组合肩部或改变原场。

verify_developable_radial_normal_rate.cjs（SHA256
edb6af25e932dc2548023fe87e2ac183cb7751a8e7079288f49126d4588a4477）
的 261 项独立准确核验通过，包括 32 组非零 $b$ 的有理
$c_s,s_n,R,r,t,u_0,v_0$，准确 rank-one 恒等式、速率平方恒等式和上界，
以及 $b=0$ 分支及非法正分支输入拒绝。
本节没有重算实际候选或产生新的实际桥预算；后继消费者若采用，
须记录其自己的完整输入与费用。

## 16. 完整原端点新 $A/B$ 的实际纯标量消费

本节是真实返回，不再是第 14 节的接口准备。它消费同一原
6955 试场的完整端点证明，仍针对原 bf5e 真实 ODE 曲面、原物理 cut、
原均值和原 packet 256 频迹。原 R297 肩部几何、原帽、原真实两 jet
和 R298 的准确桥定义都不替换。

父证明是 [run 47080837798](https://github.com/Rogerhu12/math-research-public/actions/runs/47080837798)，
其中 exact_endpoint_merge 的 job 为 144175506064。
四个独立分片和准确合并全部 success，覆盖原 1182 闭格；
1176 格采用更紧的 $A$ 增量，1049 格采用更紧的局部 $B$ 积分，
6 个真实型变包围带保留原有效行，4 个已有原格有限包直接复用。
其 endpoint.json 的 SHA256 为
674a4da4888ba76dbdeac1a2a1155404b8bddd0d9482a6f1a3feb5f5ffd7bab8，
endpoint-rows.jsonl 为
970decd8f8bdf1abbf3da993b469382252638355adf6305d7ea790134e29e99f。
完整父工件 15706718722 的 ZIP SHA256 为
432f767dd6f98654568e4a6d2e2dab5080c7cad7e89e3740ca078726b268bf0d。
父证明的材料原函数、完整角盒、传输项和两种独立最小值费用均保留；
本节不重复其 1182 格运算。

唯一后继是
[run 47084194820](https://github.com/Rogerhu12/math-research-public/actions/runs/47084194820)，
job 144175738009，事件头
3d50bc3d0c7aee8e3776f5e4cab4001fabd52fac。
workflow held10-bf5e-terminal-paid-moment-repricing.yml 由
40955f06dd4004d571f323c20b7275154cb14f94 发布，只接受上述唯一父 run
成功事件；计算源码冻结于
9bf63467693727d24b5fb18490c8a53646e439ae，消费核仍为第 14 节
ac4740582c162bd5a25a922d898993fdf1fe4ce3861ba4463813a78f119b179b。

父 run／原事件头／实际工件摘要、父证明的全部九个冻结源码 SHA256、
原 packet 的 metric／rows／manifest，以及同一真 cut 与均值的检查全部通过。
59 项独立核验也在实际 Node 运行中通过。
原 cut 仍准确为

$$
\ell_m=\frac{7182982917234425}{4503599627370496}.
$$

新的端点向量界以同一个分母 $2^{240}$ 保存：

$$
A_m\leq
\frac{138675676486536970987111646754985261626704384860840893776116}{2^{240}},
\qquad
B_m\leq
\frac{63574518523518170299248995714272046815876386070800133815151}{2^{240}}.
$$

因此向上十进制写为 $A_m\leq7.8487651394\times10^{-14}$、
$B_m\leq3.5981902334\times10^{-14}$。
这里的 $A_m$ 是原 $e=(a,b,c)$ 的体向量误差，不是 Cartesian 框架误差；
$B_m$ 是原 $(P,Q,S_b)$ 向量误差。二者沿用原准确初值与均值，
不是新求出的场。

实际消费第 10、12、14 节的同一证明后得到：

| 原 packet 256 上的全角量 | 256 验证框架的向上界 | 128 验证框架的向上界 |
| --- | --- | --- |
| 全框架 operator 误差 | $3.26800969816\times10^{-13}$ | $3.28823345574\times10^{-13}$ |
| 水平位置误差 | $1.97865197610\times10^{-13}$ | $1.71984653565\times10^{-13}$ |
| 去真实物理均值后的竖直位置误差 | $1.64816367715\times10^{-13}$ | $1.51877996910\times10^{-13}$ |
| 原径向单位列 $A$ 的误差 | $3.21760660463\times10^{-13}$ | $3.13693864693\times10^{-13}$ |
| 角切向常数 $C_{\rm ang}$ | $1.45926800238\times10^{-13}$ | $1.31602369946\times10^{-13}$ |
| 目标方向差 $\tau$ 的系数 $C_\tau$ | $3.13345676311\times10^{-13}$ | $2.84789743413\times10^{-13}$ |

这里每列的 original_* 均已支付返回原 256 频迹的删除费。
选择不同有效验证的最小全框架／水平／竖直界仍针对同一个原有限迹；
位置合成范数不超过 $2.29446392448\times10^{-13}$。
角切向项须按每列自己的 $C_{\rm ang}+\tau C_\tau$ 组合后再比较，
不能把验证框架改成原曲面。

竖直位置界仍准确指

$$
(X_z-\widehat X_z)-\operatorname{mean}_u(X_z-\widehat X_z).
$$

它与有限名义差的 physical-$u$ 均值结合，才用于既定
$d_*=\operatorname{mean}_u(X_z-C_z)$ 放置。
原有限 mean、旧有效真 mean 区间以及 $A_u,B_u$ 都保持；
没有把去均值后的误差冒作未定竖移的误差。

唯一输出 terminal-repricing.json 的 SHA256 为
1d03834e816aeabff387f1e4411838faa2014488ce0aae00577f9bdf823276f4；
显式 endpoint-binding.json 为
b6b877d4eba78f07f3aa67128eaf6bb812d63be961ab4ee2e5d8251ced42b58c。
工件 [15706374485](https://github.com/Rogerhu12/math-research-public/actions/runs/47084194820/artifacts/15706374485)
为 12528 字节，ZIP SHA256 为
e52f58430da87c1df4c81c415cf90d024b221ee1d4101951bcb4cbc4f8cf3fbc。
回执保存全部准确整数与完整父链，不将这些展示小数作为输入。

此次实际 git pull 于 2026-12-03 10:15:37 UTC 到
3d50bc3d0c7aee8e3776f5e4cab4001fabd52fac；
根和课题 README 分别仍为 b9484a599d60e395cafa7258690df32bca330fc2、
97184886944bc839ebc52d95162523125f9608c8，差异为空。
原 18+12 次组合、有限矩阵多项式、原场和全肩度量均没有重算。
本节只完成同图端口后验；最终准确桥与整图误差由其后继消费单列。
