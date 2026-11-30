# R416. R414 同一完整闭嵌入的全时法管

在 [R414](R414-cooriented-exact-shoulders-and-closed-transverse-metric-wings.md) §5 的空间剪闭球族上，两个完整活动翼对所有材料点、所有相位满足 $|\kappa_i|<9.001$。对原中心 $o=(0,0,-h)$ 的外法向支撑大于 $.11163322$。原静壳的界分别是 $8.950406421$ 与 $.1139403454$。因此整闭族 $\operatorname{reach}\ge .1106$。沿用同一实体已经证明的 $D_0<1.105771121681389$，得到 $\operatorname{reach}/D_0>.10002$。同一族还有 $\delta_{\rm hold}/D_0>.0510038$、$\operatorname{diam}H/D_0>.20076469$ 及包括反射的 $\delta_{\rm E}>0$。

本结论的材料、原 R407 四十八相平均正定度量、物理位置及握持登记均与 R414 §5–7 相同。整腰横度量 $G=g_{yy}$ 准确，中央和外壳三个分量均准确。本证没有把 R414 的 744 个局部等距肩接成整翼。完整 $E,F$ 的目标容差和固定问题的持续精化仍待解决。

## 1. 同一闭图与原始数据

取 $W=.0097,\ T=.0406$，令 $\xi=y/W\in[-4,4]$，下文无单位积分均用 $d\xi$。$a(x)$ 是原 R407 纵向函数，$p=a'$，$u=a^2$，$v=p^2$。中央 $|x|\le.111$，正翼宽 $.309$，负翼空间反射。对于原横脉冲 $q=4p_0(1-p_0)$，十进有理七段积分给 $\int_{-4}^4 q<5.002$。原母图的四十八项记为 $\gamma_{l,y}=(1+b_lq)(\cos(a v_l),\sin(a v_l))$，$U_{l,y}=\gamma_{l,a}\cdot\gamma_{l,y}$。$v_l$ 包含 $T$、包角的有号系数与 $p_0$。固定材料横速度准确为
$$
 \rho=\sqrt{1+uR},\qquad
 R=2q\langle\beta\rangle+u q^2\langle\beta^2\rangle+v\langle J^2\rangle,\qquad
 \beta_l=b_l/u,\quad J_l=U_{l,y}/a .
$$
在零振幅处取解析延拓。此处及以下的平均始终是原四十八相。

给定 $c=\cos t$，R414 的同一整套二进整数模板的 SHA-256 为 `19948cf4d772ba5d71c2d745ef6d6ea7168c5093f6d2a398aac465f5c5ec5d42`。令 $f=\operatorname{sinc}(aTc)[(1-\tau)w_L+\tau w_H]$。两侧的两个实际模板各以唯一线性补偿 $eb$ 满足原竖矩。R414 的零振幅角 $f_0$ 确定全时间材料剪原语 $P(Y)$，定义见 R414 §5。写 $\ell=-apT^2,\ j=\sqrt{1+\ell^2(P')^2},\ z=aTf$，物理位置由
$$
 X=x+\ell P(Y),\qquad \int_{-4W}^{Y}j\,ds=\int_{-4W}^y\rho\sqrt{1-z^2}\,ds,\qquad
 Z=\int_{-4W}^y\rho z\,ds
$$
定义。$\tau$ 由 $Y(4W)=4W$ 唯一确定。所有相位成立的两端位置及二阶迹已经由 R414 证明。下文所有几何界同时作用于连续 $x,y,t$。

## 2. 原始四十八相与材料剪的整域导数输入

在每个包使用 1,024 个等宽闭区间，按其原七段的单调性包住 $p_0$，按有向累积积分包住
$$
 J_l(0,y)=\int_{-4W}^y(2\beta_l(0)q-v_l^2)\,ds+v_l(y)\int_{-4W}^y v_l\,ds .
$$
在此 $\beta_l(0)=T^2S_2m_2/(2B_q)$ 与 $l$ 无关，因为四包 $S_2=(1+.673^2)/4$，$m_2=\int_0^1p_0^2$，$B_q=\int_0^1q$。逐个原相按其真正弦、余弦槽，先平方再平均，得到 $\sup_y\langle J(0)^2\rangle<9.560\,10^{-12}$ 和 $\int\langle J(0)^2\rangle<1.118\,10^{-10}$。

为给出整个振幅及其两导数，以 $u$ 为复参数。$|u|\le400$ 时 $|aT|\le.812$，$\cosh(.812)<1.35,\ \sinh(.812)<.91,\ \sinh(.812)/.812<1.12$（正 Taylor 级数末项可用后项几何和）。余弦补偿分母绝对值至少为 $(2-\cosh(.812))B_q$。用 $\beta=b/u$ 的原商、$\gamma_{a}$ 的原积分和
$$
 J=(1+bq)[(\gamma_a^Y/a)\cos(a v_l)+\gamma_a^Z\sin(a v_l)/a]
$$
可得 $|\beta|<.00030611,\ |J|<.00032909$。闭合及左右对称容许从较近端积分，长至多 $.0388$。两个函数关于 $a$ 均为偶解析函数。$0\le u\le1$ 到复圆边的距离至少 399。Cauchy 给 $|J_u|<8.248\,10^{-7}, |J_{uu}|<4.136\,10^{-9}$ 及 $|\beta_{uu}|<3.847\,10^{-9}$。$\beta_u(0)$ 的两项异号，各自绝对值不超过 $\beta(0)T^2S_2/2$（分子四次余弦项另有 $\beta(0)T^2/12$ 的界）；剩余一阶导数级数总界为 $2.02\sup|\beta|/400^2$。故 $|\beta_u|<5.705\,10^{-8}$。由 $L^2$ 三角不等式，完整 $u$ 区间有
$$
 \sup_y\langle J^2\rangle<1.544\,10^{-11},\qquad
 \int\langle J^2\rangle<1.667\,10^{-10}.
$$

对实际 $\rho$、两条真实低/高模板记 $C=\int\rho w_L^2,\ B=\int\rho w_L(w_H-w_L),\ D=\int\rho(w_H-w_L)^2$。在相邻角参数节点之间三者均为二次 Bernstein 多项式；竖矩线性校正保留这个性质。各侧每个材料段细分 96 次，对四个实际基函数的十个乘积积分，时间段二分三层，故 $D<1.909$。把水平根的真能量下界代入 $(B+\tau D)^2=B^2+D[\int\rho w^2-C]$；再付从 $\sqrt{1-uT^2f^2}$ 和 sinc 得到的导数误差。原能量严格凸且在唯一根的导数为正，这一有向比较给
$$
 \partial_\tau\int \rho\, \frac{f^2}{1+\sqrt{1-uT^2 f^2}}>.26545290496 .
$$

另一次计算专用 $a=p=0$，这正是 $P$ 定义中的参考。以同一二次系数直接解 $\tau_0=(2E_0-C)/(B+\sqrt{B^2+D(2E_0-C)})$，在每个时间节点间细分 32 次、每个材料段细分 24 次，故共 1,024 个连续时间区间、每区间 13,104 个材料子片。直接积分 $Z_1=\int f_0\,dy,\ Y_2=\int(B_2q-f_0^2/2)\,dy$ 后再计算 $M=2Y_2+Z_1 f_0$ 与 R414 的有界剪斜率。恒等式 $M_Y=2B_2q+Z_1(f_0)_Y$ 保留对 $f_0^2$ 的消去。得到
$$
 |P|<.000094643,\quad |P'|<.004896,\quad |P''|<2.55364,\quad
 \int(P')^2d\xi<.000063682,\quad |Z_1-yf_0|<.031156 .
$$

## 3. 两个隐式变量的纵向导数

原 $a$ 有 12 个共同多项式跨度。在每跨以有理内部节点恢复 $p,p'$ 的精确 Bernstein 控，积分恢复 $a$、微分恢复 $p''$；每跨四次精确中点二分。192 片每一片同时保留 $a,p,p',p''$ 的区间。每个输出的 binary64 区间端点均转回精确有理数，与该片的每个实际 Bernstein 控再比较。

下面说明可执行式 `forms.pre,mom,full` 的逐项来源。分别对全材料的逐点上界及无单位 $L^1$ 上界计算 $R,R_x,R_{xx}$，用
$$
 R_x=R_u u_x+H v_x,\qquad
 R_{xx}=R_{uu}u_x^2+R_u u_{xx}+2H_u u_xv_x+H v_{xx},\quad H=\langle J^2\rangle .
$$
$|H_u|\le2\sqrt{H}\sup|J_u|$，其积分版再用 $\int\sqrt H\le\sqrt{8\int H}$。$H_{uu}$ 的两项分别用 $2|J_u|^2$ 与 $2\sqrt H\sup|J_{uu}|$。同理逐次乘法给 $\langle\beta^2\rangle$ 的两导。两次微分 $\rho^2=1+uR$ 给 $\rho_x,\rho_{xx}$ 的两套界，始终 $1\le\rho<1.001$。

能量目标及其规范化分母为
$$
 E_*=\int\frac{R}{T^2(1+\rho)}\,d\xi-vT^2\int\frac{(P')^2}{1+j}\,d\xi .
$$
对两项分别微分两次。$|j_x|\le|\ell\ell'|\sup(P')^2$，
$|j_{xx}|\le[(\ell')^2+|\ell\ell''|]\sup(P')^2$，第二式使用 $\partial_{\ell\ell}\sqrt{1+\ell^2h^2}=h^2/(1+\ell^2h^2)^{3/2}$。线性竖向补偿分母 $\int_d\rho b\ge8/15$，故
$$
 |e_x|\le1.4\|\rho_x\|_1/(8/15),\qquad
 |e_{xx}|\le[1.4\|\rho_{xx}\|_1+2|e_x|\|\rho_x\|_1]/(8/15).
$$
置 $A(u,f)=f^2/(1+\sqrt{1-uT^2f^2})$, $d=\sqrt{1-uT^2 f^2}$。则 $A_f=f/d,\ A_{ff}=d^{-3},\ A_u=T^2 f^4/[2d(1+d)^2],\ A_{uf}=T^2 f^3/(2d^3)$，并有 $|A_{uu}|\le T^4 |f|^6/(2d^5)$。将 $\int\rho A=E_*$ 微分两次，每次分离 $\tau$ 的最高导，并用上一节的正分母相除。第一次其余项取固定 $\tau$；第二次包含全部 $\tau_x$ 项，包括 $2\tau_x[(e_H)_x-(e_L)_x]b$。为保留相关性，以 $\rho d\xi$ 的 $L^2$ 范数处理 $\int\rho A_f f_x$ 等项。原真能量上界 $<.5361$ 给 $\|f\|_2,\|w\|_2<1.041$，$\|b\|_2<1.035$ 来自两侧合计 $\int\rho b<1.069$，$\|w_H-w_L\|_2<1.383$。所有链式项以实际 192 片内的 $a,p,p',p''$ 输入。

从较近横边积 $C=\int\rho d\,dy,\ Z=\int\rho z\,dy$，材料区间长至多 $4W$，空间 $Y$ 积分长至多 $4.01W$。可从右端起积是由于闭合恒等对 $x$ 也成立。对 $\mathcal B(x,Y)=C$，$\mathcal B_Y=j\ge1$，故
$$
 |Y_x|\le|C_x|+|\mathcal B_x|,\qquad
 |Y_{xx}|\le|C_{xx}|+|\mathcal B_{xx}|+2|\mathcal B_{xY}Y_x|+|\mathcal B_{YY}|Y_x^2 .
$$
对 $Z$ 同样积分两次真导；对 $X=x+\ell P(Y)$ 用完整二阶链式法则。由此得到位置的纵向两阶界。

## 4. 主曲率、支撑与法段

令材料两切向为 $V,U$，$\hat U=U/\rho$ 可写为 $(\sin\phi\cos\alpha,\cos\phi\cos\alpha,\sin\alpha)$，$\tan\phi=\ell P'(Y)$，$\sin\alpha=z$。两角导项正交。R414 原有向横斜率界 $8.999473$ 对整个低/高凸组合成立，因而
$$
 |N\cdot U_y|/G\le\sqrt{(a\,8.9995)^2+(\ell P'')^2},\qquad
 |N\cdot V_y|\le \rho\sqrt{\alpha_x^2+\phi_x^2}.
$$
这里 $\alpha_x=z_x/d$，$|\phi_x|\le|\ell' P'|+|\ell P''Y_x|$。第一式在 $\phi_y$ 中使用了 $Y_y=\rho d/j$。$|N\cdot V_x|\le |(X_{xx},Y_{xx},Z_{xx})|$。令 $\lambda=|V-(F/G)U|$；由 $\hat U$ 的第一坐标及 $|V-e_x|$ 得到 $\lambda>.99$。以 $\hat U,(V-(F/G)U)/\lambda$ 正交化，若三项绝对界依次为 $n,m,l$，真正得到
$$
 n<8.999501,\quad l<.138059,\quad (9.001-n)(9.001-l)-m^2>.01350091 .
$$
两个符号的第二基本形式均通过，给整个新活动图 $|\kappa_i|<9.001$。

支撑需要保持 $Z$ 与横斜率的相关性。比较同一相位的零振幅根 $\tau_0$ 与实际根。上述 $R$ 的积分和真实原语给 $\int(\rho-1)<.000886$；固定 $\tau_0$ 时两线性补偿差以其分母 $8/15$ 支付，sinc 差不超过 $T^2/6$。把所得 $L^2$ 差代入真能量，连同 $E_*(u,v)-E_*(0,0)$，该试根的残差 $<.004385814$。在实际根距离 $.03$ 内，二阶 $\tau$ 导不超过 $1.909/d^3$，此时根附近的能量对 $\tau$ 保持严格递增。为证明比较所用的两根处在同一段，可沿 $a_\lambda=\sqrt\lambda\,a,\ p_\lambda=\sqrt\lambda\,p$，$0\le\lambda\le1$ 比较两根。该段参数均在原整个 $\rho$／能量／模板包围盒中，随参数连续，起点根即 $\tau_0$。若首次到达距离 $.03$，整个连接此时两根的区段都距实际根至多 $.03$；直接积分前述导数便给 $.00623704$ 的矛盾。故 $|\tau-\tau_0|<.03$，进而 $\|f-f_0\|_\infty<.087$。这个连续路径论证无需任何额外低端余量。

写空间横斜率 $s_Y=j z/d$，物理纵坐标固定 $Y$ 时再转到真实 $(X,Y)$，图斜率为 $s_X=(Z_x-s_Y Y_x)/(1+\ell'P)$ 与 $s_Y-\ell P's_X$。最近端积分、$|P'|$ 及 $|Y-y|\le4W[\sup(\rho-1)+(1-d)+(j_{\max}-1)]$ 给
$$
 |Z-Ys_Y|\le aT\,[\,\sup|Z_1-yf_0|+4W(2\|f-f_0\|_\infty+1.4\sup(\rho-1)+1.4(j_{\max}/d-1))+1.4\sup|Y-y|\,] .
$$
方括号的有向值 $<.038079621$。$\sup|s_X|<.004508$。从 $h>.11394034$（取 R407 壳半高的**下端**）出发，在每一纵片内以其真正的 $x$ 上端计算
$$
 \frac{h+Z-Ys_Y-(X-Y\ell P')s_X}
 {\sqrt{1+s_X^2+(s_Y-\ell P's_X)^2}}>.11163322704 .
$$
最小下界出现在按零始编号的原跨 5、子片 15。负翼由刚性反射具同一界。中央从 $a=1,p=p'=p''=0$ 的常截面得到同样的曲率界；其支撑可取首片的界，因为此区 $s_X=0$ 且 $|x|\le.111$。静壳沿用 R407 自己的整片曲率与支撑收据。

对任意 $|s|\le r=.1106$，整闭球的偏置 $P+sN$ 非奇异，因为 $r\,9.001<1$；其相对 $o$ 的法向支撑仍严格正。故到单位球的径向投影处处局部微分同胚。紧连通闭球到单连通球面的此覆叠为一层，每个偏置均为单值径向图。固定方向 $\omega$ 时，径长对 $s$ 的导数为 $1/(N\cdot\omega)>0$，所以不同有号偏置亦互不相交。任一离表面小于 $r$ 的点均有最近点，最近点须在法线上；上述整个有向法管单射给最近点唯一。这个论证同时处理中央、活动翼、各缝与静壳间的异地法线。

## 5. 重放

运行 `node scripts/3f95_r262_spatial_wing_complete_geometry.cjs`。它先重算原横矩、补偿根、零振幅剪参考及四十八相导数，再作 192 片共同的曲率与支撑判别。核心区间求值每一步四则运算双向留出至少 $10^{-14}(1+|x|)$ 的端点距离；平方根端点另转为精确 dyadic 整数比较其平方。原系数与所有依赖字节设有硬门。以下为文件字节 SHA-256。

| 源文件 | SHA-256 |
| --- | --- |
| [四十八相原始矩](../scripts/3f95_r262_spatial_native_moments.cjs) | `38092ddd532219e15d28209f72415b5d380b534d6194a1494b9f55c509788f41` |
| [实际隐根与剪原语](../scripts/3f95_r262_spatial_implicit_moments.cjs) | `aeaf3b1f74cb256c03cc49fcdd52371ac4d9e1963df21da87db381ca3723f1be` |
| [原纵向有理 Bernstein 控](../scripts/3f95_r262_spatial_radial_controls.cjs) | `fccd65724e033fe42f51d72b9b59c838880df3513bfd8ff3c59f7d985282d7bb` |
| [整翼、两符号曲率与支撑](../scripts/3f95_r262_spatial_wing_complete_geometry.cjs) | `bf4cecbf4ca0164c0a6d634d7273c0428082d057ec26f5bc588b4bc727830fd4` |

[R414 解析六项导数的独立有限观察](../scripts/3f95_r262_spatial_wing_analytic_jets.cjs) 检查 $P,V,U,A,B,C$ 的数值计算；本结论的全域支付由上述连续区间和有理核完成。
## 6. 原固定度量的完整三分量粗上界

对同一 R414 闭球与固定 $g$，进一步有
$$
 \sup |I_{xx}-g_{xx}|<.000123277,\qquad
 \sup |I_{xy}-g_{xy}|<.000323444,\qquad I_{yy}=g_{yy},
 \qquad \sup\|g^{-1/2}(I-g)g^{-1/2}\|_{\mathrm{op}}<.000446400 .
$$
中央与静壳的误差均为零。这里两个上界是原 R407 材料坐标的绝对分量误差。该一致界大于题目 $10^{-6}$ 容差。

为在相同坐标中重取目标，记 $\mathcal U_l(y)=\int_{-4W}^y U_{l,y}\,dy$，$S_l=p'\mathcal U_l+p^2\partial_a\mathcal U_l$。原 R407 每一相的纵、横切向分别为 $(1-S_l,p\gamma_{l,a})$ 与 $(-pU_{l,y},\gamma_{l,y})$。因此
$$
 g_{xx}=\langle(1-S_l)^2+p^2|\gamma_{l,a}|^2\rangle,\qquad
 g_{xy}=\langle pU_{l,y}S_l\rangle .
$$
由原两个边上的闭合和横反射，$\mathcal U,\partial_a\mathcal U,\gamma_a$ 均可从较近端积分。于是 $|\mathcal U|\le4Wa\sup|J|$，$|\partial_a\mathcal U|\le4W(\sup|J|+2u\sup|J_u|)$。对 $\gamma_{l,y}$ 微分，得到
$|\gamma_{l,a}^Y|\le 4W(|b'_l|+1.001aT^2)$、
$|\gamma_{l,a}^Z|\le4W(|b'_l|aT+1.001T)$，其中 $|b'_l|\le2a(.000177+u\,5.705\,10^{-8})$。R416 的真实纵切向与横切向已有逐分量界，故分别以此与上述确定目标比较。$\rho^2\ge1$ 给 $\lambda_{\min}(g)\ge1-|g_{xx}-1|-|g_{xy}|$。在每个实际纵片中用对称残差的行和除以该正下界。最大出现在原跨度 5、子片 9。[完整三分量消费者](../scripts/3f95_r262_spatial_wing_whole_gram.cjs) 的 SHA-256 为 `857ecde3a2604ad8af82c19e1fbfc0b9fc8224e939920ce97c1b06ae6f468f7e`，直接运行即先重算第 5 节的整套几何输入，再对全部 192 片付本界。
