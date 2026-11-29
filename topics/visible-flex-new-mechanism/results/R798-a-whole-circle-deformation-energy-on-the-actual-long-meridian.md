# R798　刚底硬位移在整周长 S 上强迫的变形能量

在 [R743 的同一整源](R743-an-early-long-reverse-meridian-and-all-forced-sleeve-chords.md) 与 [R750 的同一整盘末姿](R750-two-rigid-core-disks-and-all-prescribed-annulus-chords.md) 上，设正侧环带的源与末位之差为 $V=F-F_0$。若 $F$ 是具有课题要求法管的 $C^2$ 等距嵌入，则正侧长 S 必满足下文 (4) 的 $E_S>1.12$，从而 $\sup_S\max(|V_\ell|,|V_\sigma|/h)>.647$。若只给全环带连续算子范数度量误差 $\eta\le10^{-6}$ 和两规定开带的准确位置，仍有 $E_S>.82$。两条结论均容许 $V$ 随全周材料标变化，只约束此实际边值输入。本文只用纸面恒等式与原物理常数。

## 1　真实坐标和整周恒等式

取正侧，$\sigma$ 是原闭环 $\gamma$ 的原生单位弧长，周长 $P$，顺时针 $T=\gamma'$，$N$ 为环外法向，$T'=kN,\ N'=-kT$。从早置 S 的首恒角段末端 $a=.050069$ 至圆角真竖带内的 $d=.776-.174(.00025)$，中界 $b=.602$。这段处处只有同一子午函数 $x(\ell),u(\ell)$，
$$
 F_0=x e_x+\gamma-uN,\qquad
 x'=\cos\theta,\quad u'=\sin\theta,\quad h=1+ku>0,\qquad
 g_0=d\ell^2+h^2d\sigma^2.
$$
$[a,b]$ 的角沿 $0,-.16,+.16,0$ 三个单调腿变化，其中有真正的恒角端。弧长 $b-a<.552$，$|u|<.0440$，$P=4+2L_U<5.28$。两个 U 的源曲率均非正，各转动 $-\pi$。源主面四个平端坡的角增减各为 $.0052$，两张主面作反向周向登记。因此整个环
$$
 \int k=-2\pi,\qquad K_+:=\int k_+=.0208,\qquad
 K_-:=\int(-k)_+=2\pi+.0208,\qquad
 \int h=P-2\pi u<5.557.                                             \tag{1}
$$
积分未注明微分者均取 $d\sigma$。将实际位移写为 $V=A e_x+B T+C N$。定义 $I=\int kA$，$J=\int kC$。以 $e_{ij}=F_i\cdot F_j-(g_0)_{ij}$ 表示未归一的两个真实对角 Gram 差。逐点展开两个平方得
$$
 2(x'A_\ell-u'C_\ell)=e_{\ell\ell}-|V_\ell|^2,\qquad
 2h(B_\sigma-kC)=e_{\sigma\sigma}-|V_\sigma|^2 .
$$
三维位置和分量均在原 $\sigma$ 上周期。沿周积分 $B_\sigma$，并在第一式乘 $k$，得到
$$
 J=\tfrac12\int (|V_\sigma|^2-e_{\sigma\sigma})/h,\qquad
 x'I'-u'J'=\tfrac12\int k(e_{\ell\ell}-|V_\ell|^2).                 \tag{2}
$$
(2) 不要求 $F_\ell\cdot F_\sigma=0$。它因而同样适用于给定原坐标的实际近似位置；混合 Gram 残差仍属整壳资格。

## 2　两端和圆角共同支付的通量

在真刚底末竖带，R750 的转动绕 $e_x$，故对所有 $\sigma$ 都有 $A(d)=-.42\sqrt\lambda$，$I(d)=2\pi(.42)\sqrt\lambda$。在 $a$ 的 $w=0$ 标，真轴袖给 $A(a)=0$。余标完全位于两主面的源坡支持，总 $\int|k|\le8(.0052)$。从 $x=W$ 的真实规定边到 $a$ 沿同一材料标的路径长小于 $.05008$：原负领及其延拓上 $|b_\ell|<10^{-8}$，源径长元为 $\sqrt{1+b_\ell^2}$，到 $a$ 已是真水平平台。这里 $x_0(a)-W=a$。若 $\eta\le10^{-6}$，目标径长至多 $\sqrt{1+\eta}$ 倍原长。合并两端横分量即得 $|A(a)|<.1002$ 与 $|I(a)|<.0042$。这也包含准确等距情形。

对准确等距情形，从 $b$ 到 $d$ 每条固定 $\sigma$ 的原曲线都是真单位速测地线，因为 $g_{\ell\ell}=1,\ g_{\ell\sigma}=0$。R787 的两对实际相反侧原点给原直径 $D>2.75$，所求法管 $.03D$ 蕴含曲率算子范数 $<12.5$，故每一条目标曲线的单位切向角速度不超过 $M=12.5$。在 $d$ 的真末竖开带，$F_\ell\cdot e_x=0$。向前回走 $s$，有 $|F_\ell\cdot e_x|\le\sin(\min(Ms,\pi/2))$。积分长度不超过 $.174$，所以
$$
 |(F(d)-F(b))\cdot e_x|
 \le .174-(\pi/2-1)/12.5 < .1284 .
$$
该段的原横推进是完整圆角的 $u_b$，因为删去的末端已经恒竖。源角为 $\pi S(t)/2$，$|S(t)-t|<.002$，正弦和余弦均一阶 Lipschitz，故
$.174(2/\pi-.001\pi)<u_b<.174(2/\pi+.001\pi)$，特别 $.1102<u_b<.1114$。由 $A(d)-A(b)= (F(d)-F(b))\cdot e_x-u_b$ 分开 $k$ 的两符号，有
$$
 I(d)-I(b) \le K_-(.1284+.1114)+K_+(.1284-.1102)<1.513 .           \tag{3}
$$
近等距的坐标线则使用其真实长度上界 $m=.174\sqrt{1+\eta}$；在 (3) 以 $m$ 换 $.1284$ 得 $I(d)-I(b)<1.802$。这里不需要近等距坐标线也是目标测地线。

## 3　整段积分和实际梯度下界

在 S 上 $\cos\theta>0$，(2) 除以 $\cos\theta$。对 $\tan\theta\,J'$ 分部积分，$a,b$ 两端 $\tan\theta=0$。在等距时，保留对向内横移有正贡献的部分给 $I(b)-I(a)\le E_S$，其中
$$
 E_S=\frac12\int_a^b\sec\theta\int (-k)_+|V_\ell|^2\,d\sigma\,d\ell+
 \frac12\int_a^b[-(\tan\theta)']_+
               \int\frac{|V_\sigma|^2}{h}\,d\sigma\,d\ell .          \tag{4}
$$
因此在任何相位，若准确等距并有上述曲率预算，则
$E_S\ge2\pi(.42)\sqrt\lambda-1.513-.0042$。末相位严格大于 $1.12$。令 $M_V=\sup_{[a,b]\times S^1}\max(|V_\ell|,|V_\sigma|/h)$。三个角腿上 $\tan\theta$ 的负变差为 $2\tan(.16)$，故由 (1)
$$
 E_S\le\left\{\frac{.552 K_-}{2\cos(.16)}+5.557\tan(.16)\right\}M_V^2
 <2.67M_V^2,\qquad M_V>.647\quad(\lambda=1).                       \tag{5}
$$
(4) 给径变形在负源曲率周向区域的权重，也给周向变形在第一和第三条降角腿上的权重。仅沿一根子午线满足硬框，不能由此控制 (4) 的整周积分。

若 $\|g_0^{-1/2}(g_F-g_0)g_0^{-1/2}\|_{\mathrm{op}}\le\eta$，则 $|e_{\ell\ell}|\le\eta,\ |e_{\sigma\sigma}|\le\eta h^2$。在 (2) 中保留这两项；$\tan\theta$ 的总变差为 $4\tan(.16)$。由
$$
 I(b)-I(a)\le E_S+
 \left\{\frac{.552(K_-+K_+)}{2\cos(.16)}
                 +2(5.557)\tan(.16)\right\}\eta < E_S+3.6\eta
$$
和长度版 (3)，得到 $E_S\ge2\pi(.42)\sqrt\lambda-1.802-.0042-3.6\eta$。在 $\lambda=1,\eta\le10^{-6}$ 时仍大于 $.82$。有限网的残差峰需要另有胞内误差界才可作这个连续 $\eta$。反之即使整周能量达到上述值，三项 Gram、两规定带、嵌入、全域有序法球和连续相位仍分别需要验证。

[源与法管界](R787-positive-curvature-propagation-and-the-true-meridian-endpoint-budget.md)　[整环带同一位置接口](R796-a-whole-Cartesian-annulus-from-the-actual-Darboux-meridian.md)
