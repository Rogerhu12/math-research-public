# R1433：原同指标完幂排除共轭两半点标量为零

2026-11-30。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume 推导，root 全文独核。**已证明。**

沿 R1336、R1337、R1368 的四个固定 $d=19,43,67,163$ 与原整非挠生成元 $G$。保 R1368 的充分大素数 $p\equiv5\bmod6$、$(-d/p)=-1$、同一原分母 $B_p(G)=Z^p>1$ 及固定二面体域 $H_2$ 中的同一半点。则 R1368 §3 的共轭标量满足
$$
                               c_{12}\ne0.                         \tag{SZ.1}
$$
$c_0$ 任意，三同源标量及全部单位、椭圆 $p$ 进对数均无需假设。R1431 已在两个标量均零时用两个全局根的 Fermat 商及所占直线数得到排除。本篇只用一个全局根；关键是它减一在好位的正、负赋值均由**同一个** $pG$ 的分母控制，二者的精确深度相差一个 $p$。在复位，用固定椭圆对数压住该差的绝对值的两端。

## 1　一个有三条指定纤维的全局根

在 R1368 的 $E_0:Y^2=X^3+1$ 写 $e_0=-1,e_1=-\zeta_3,e_2=-\zeta_3^2$，$T_i=(e_i,0)$，固定 $R\in E_0(H_2)$，$[2]R=P$ 为原 $G$ 的固定扭像。令 $x=X([p]R)$，$\alpha=-\zeta_3,\ \beta=-\zeta_3^2$。由 $\alpha+\beta=1,\alpha e_0+\beta e_1=e_2$，有
$$
        y=\beta\frac{x-e_1}{x-e_2},\qquad
        1-y=\alpha\frac{x-e_0}{x-e_2}.                              \tag{SZ.2}
$$
$[p]R$ 非挠，两式各项有穷非零。反设 $c_{12}=0$；R1368 §3 给 $U_1([p]R),U_2([p]R)$ 都属于 $H_2^{\times p}$。按该篇定义，
$U_2/U_1=(v_1/v_2)^2=((x-e_1)/(x-e_2))^4(e_2/e_1)^4$。固定六次单位根都是 $H_2$ 中的 $p$ 次幂，$p$ 与四互素，故存在 $v\in H_2^\times$ 使 $v^p=y$。$p-1>8=[H_2:\mathbf Q]$ 令此根在 $H_2$ 唯一。$v\ne1$ 由 (SZ.2)。绝对对数高度满足
$$
 h(1-v)\le h(v)+\log 2=\frac{2p^2\widehat h(R)+O_d(1)}p+\log2
                 \ll_d p,                                            \tag{SZ.3}
$$
因为 (SZ.2) 用固定可逆一次分式，而 $h(x)=2p^2\widehat h(R)+O_d(1)$。

## 2　所有有限正赋值及原分母的负质量

先排 $2,3,d,p$，并把 $H_2$ 和原扭同构的其余固定坏、分歧素数列入固定集。任一其外 $\ell$ 及 $w\mid\ell$，二挠截面与 $O$ 互异；$y$ 在 $T_0,T_1,T_2,O$ 的值依次为 $1,0,\infty,\beta$，前三纤维各为相应二挠点，重数二。若 $\operatorname{ord}_w(1-v)>0$，则 $\bar v=1$，$\bar y=1$。因而 $[p]R$ 约在 $T_0$，且 $[p]P$ 约在 $O$，必有 $\ell\mid Z$。写 $n_\ell=v_\ell Z\ge1$；这里 $\ell$ 在 $H_2$ 未分歧，取整数赋值 $\operatorname{ord}_w(\ell)=1$。$[p]R-T_0$ 的二倍等于 $[p]P$，而 $[2]$ 和固定扭在形式群上的微分都是单位，故前者的深度为 $p n_\ell$。$\operatorname{ord}_w(x-e_0)=2pn_\ell$，因为在好奇特征 $X-e_0$ 在 $T_0$ 有二阶零且局部首系数为单位（亦可从 $Y^2=(X-e_0)(X-e_1)(X-e_2)$ 读出）。$\ell\ne p$ 及 $\bar v=1$ 给
$$
              \operatorname{ord}_w(1-v)=\operatorname{ord}_w(1-y)
                                          =2p n_\ell .                 \tag{SZ.4}
$$
该正赋值对 $[H_2:\mathbf Q]h(1-v)$ 的贡献至少为 $2pn_\ell\log\ell$，这里用等高 $h((1-v)^{-1})=h(1-v)$。所以 (SZ.3) 迫 $\log\ell\le C_d$。对任一固定有限集及所有充分大素数 $p$，$B_p$ 与该集互素。在好位，因 $G$ 为整点且非 $O$，$\ell\mid B_p$ 迫其模 $\ell$ 阶恰为 $p$，故任何固定 $\ell$ 都仅能出现一次；固定坏位用 R1336 §2 的固定非形式点之有限商阶，或以下逐处好模型。故 (SZ.4) 的正赋值对全部充分大 $p$ 都不存在。

固定集的其余位也逐项控制。在 $2$ 的好模型 $X=2^{2/3}X',\,Y=2Y'+1$ 上，$\bar P$ 非零三挠；$\bar R$ 有限、其阶整除六且有三因子，故 $\overline{[p]R}$ 有限，$[p]R$ 的原 $x$ 有正赋值，三个 $x-e_i$ 各为单位。在 $3$ 的好模型 $X+1=3^{1/2}X',\,Y=3^{3/4}Y'$ 上，$\bar P$ 为非零二挠，$\bar R$ 阶四，$p$ 奇故 $\overline{[p]R}$ 仍阶四，有限且异于三条二挠；每个 $x-e_i$ 的 $3$ 进赋值均为 $1/2$。这两处均由 (SZ.2) 得 $y,1-y$ 为单位，所以 $1-v$ 亦为单位。在 $d$ 处，$E_0$ 有好约化、$\bar P$ 非零二挠，$\overline{[p]R}$ 阶四，同样成立。以上约化与尺度是 R1368 §2 的原好模型；证明可先添其固定好域，单位性即下传。在不属于 $2,3,d$ 的任何其余固定坏位，可以先过固定好域，随着 $p$ 充分大 $\overline{[p]R}$ 不会成为二挠或 $O$：$\bar P$ 是固定有限非零点，$\overline{[p]P}=O$ 只可能于有限个素数 $p$；在这里 $E_0$ 已好且 $P$ 原横坐标为固定整数。所有 $p$ 位，$H_2$ 未分歧且剩余次数二；$E_0$ 的平方 Frobenius 为 $[-p]$，故 $\overline{[p]R}=-\bar R$。$P$ 的固定整横坐标为 $A$，所以在这些好位约化有限非零；由 $[2]\bar R=\bar P$，$\bar R$ 有限且异于三个二挠。因此 $\overline{[p]P}=-\bar P\ne O$，直接给 $p\nmid B_p$，并由 (SZ.2) 给全部 $p$ 位的 $y,1-y,1-v$ 都是单位。这里 $E_0/\mathbf F_p$ 的迹为零也可由 $p\equiv2\bmod3$ 时立方映射置换 $\mathbf F_p$ 直接求出，故所用平方 Frobenius 确为 $[-p]$。

反过来，对每个 $\ell\mid Z$，固定坏位和 $p$ 已在上段直接排除。取任一位，此处四个 $[p](R+T_i)$（包括 $T=O$）约成 $E_0[2]$ 的四个互异点。R1368 §1 的两个单变号固定 $\zeta_3$，在横坐标上给独立的二挠平移，故它们保持 $e_2$ 的标号；移动该位可令固定 $[p]R$ 约在 $T_2$。记所选位为 $w_\ell$，在此同一倍法/二阶局参给 $\operatorname{ord}_{w_\ell}(x-e_2)=2pn_\ell$。$x-e_1$ 是单位，故
$$
        \operatorname{ord}_{w_\ell}(1-v)=
             \operatorname{ord}_{w_\ell}(v)=-2n_\ell.                \tag{SZ.5}
$$
不要求其他位重复分配，也不要求 $H_2$ 全分裂。每个整数赋值的有限权重是 $f_w\log\ell$，$f_w\ge1$。综上所有有限位上 $\operatorname{ord}_w(1-v)\le0$，它们的负赋值质量至少 $2\log Z$。

## 3　复位的两端与乘积公式

每个复嵌入 $\sigma$ 给固定非挠 $R^\sigma$，$O,T_0^\sigma,T_1^\sigma,T_2^\sigma$ 均为固定挠点。对这些挠点的椭圆距离，David，*Minorations de formes linéaires de logarithmes elliptiques* (1995)，Théorème 2.1，印刷 p.10，给 $[p]R^\sigma$ 到每个点的距离至少 $\exp(-C_d(\log(2p))^{C_d})$。具体给固定格的椭圆对数取最近周期，两个周期系数为 $O_d(p)$，平移二挠后可乘二清分母；所用线性形式不为零由 $R^\sigma$ 非挠。一切模型、对数与周期固定，David 的 $V_i,E$ 可固定，$\log B=O_d(\log(2p))$。这是 R1378 §3、R1396 §4 的同一已用估计。[David 原文 p.10](https://smf.emath.fr/system/files/filepdf/MSMF_1995_2_62__1_0.pdf)

(SZ.2) 的两个固定函数的全部零极点就在上述固定挠点；局部零极阶至多二，远离这些点由复环面的紧性有界。所以对所有 $\sigma$，
$$
   |\log|\sigma(y)||+|\log|1-\sigma(y)||\ll_d(\log(2p))^{C_d}.
$$
现由 $1-y=(1-v)(1+v+\cdots+v^{p-1})$，
$$
 |1-\sigma(v)|\ge
       \frac{|1-\sigma(y)|}{p\,\max(1,|\sigma(y)|)},\qquad
 |1-\sigma(v)|\le 1+\max(1,|\sigma(y)|^{1/p}).
$$
给 $|\log|1-\sigma(v)||\ll_d(\log(2p))^{C_d}$；此处下界保留了 $v$ 在复位接近一的情形。对 $1-v\ne0$ 作乘积公式，复位按全部复嵌入各计一次，有限位如 §2，则
$$
      2\log Z\le
       -\sum_{w\nmid\infty}f_w \operatorname{ord}_w(1-v)\log\ell_w
       =-\sum_{\sigma:H_2\hookrightarrow\mathbf C}\log|1-\sigma(v)|
         \ll_d(\log(2p))^{C_d}.
$$
但 R1396 §4 对同一 $G$ 给 $\log B_p=p^2\widehat h(G)+O_d((\log(2p))^{C_d})$，$\widehat h(G)>0$；除以 $p$ 迫 $\log Z=p\widehat h(G)+o(1)$，矛盾。故 (SZ.1) 成立。论证并未从仅一个单位近一的条件得到 $p+1$ 条 Fermat 商直线，也不需要一般椭圆 Wieferich 素数的有限性。数学全程纸证。

本结论严格加强 R1431 的双零排除；它只处理四个固定 $M_d$ 的原同指标完幂。一般非零 $c_{12}$、不同指标及全部非 CM 椭圆曲线的一致性仍未解决。未将固定域的结论外推至一般 O0。
