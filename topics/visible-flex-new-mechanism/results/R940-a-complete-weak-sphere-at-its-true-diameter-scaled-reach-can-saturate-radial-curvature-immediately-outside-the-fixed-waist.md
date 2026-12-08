# 真初径的十分之一可在弱极限的腰缘紧邻处立即成为活动焦距

这一闭球给出前一[腰缘局部极小判据](R940-the-fixed-material-waist-has-a-strict-free-annular-neighborhood-even-when-the-distant-tube-constraints-are-active.md)中 $C^2$ 假设的实际边界。用相同名义闭凸腰线 $\Gamma$、半高 $h=1.08$ 和周长 $P=18.8810519738\ldots$。其曲率半径处处大于 $.95868$。对 $0\le r\le .9$，设 $K_r$ 是原二维区域的内平行凸体，满足 $\partial(K_r+B_r^2)=\Gamma$。取

$$
C_r=K_r\times[-h,h],\qquad \Omega_r=C_r+B_r^3 .
$$

当 $r>0$ 时，$\partial\Omega_r$ 是闭、嵌入且 $C^{1,1}$ 的球面。整个竖直腰带字面为 $\Gamma\times[-h,h]$。每个边界点 $p$ 具有唯一外法向 $N$，且 $p-rN\in C_r$。凸性使 $N\cdot(q-p)\le0$，内切球给 $N\cdot(p-q)\le|p-q|^2/(2r)$。两号支撑推出 $\operatorname{reach}(\partial\Omega_r)\ge r$。取 $A=I,O=0$，内平行支撑为 $N\cdot(p-rN)=h_{C_r}(N)>0$。这里 $C_r$ 含以原点为中心的正半径球。

令 $n(s)$ 是二维腰线外法向，$s$ 是真弧长。顶端接圆角的参数为

$$
F(s,t)=\Gamma(s)-r(1-\cos(t/r))n(s)+(h+r\sin(t/r))e_y,
\qquad 0<t<\tfrac{\pi r}{2}.
$$

单位速 $t$ 线是曲面测地线，外法向为 $N=\cos(t/r)n+\sin(t/r)e_y$。其横主曲率恒为 $k_t=-1/r$，角主曲率的绝对值为 $\kappa_\Gamma\cos(t/r)/[1-r\kappa_\Gamma(1-\cos(t/r))]$，不超过 $\kappa_\Gamma<1/r$。因此表面 reach 亦不超过 $r$。曲率从硬腰一侧的零跳到整个圆角的 $-1/r$，这与 $C^{1,1}$ 正则性相容。

该球的真直径满足 $D(r)=2\max_{C_r}|x|+2r$，随 $r$ 连续。$D(0)>0$；另一方面，$\operatorname{per}(K_r)=P-2\pi r$，中心对称给 $\max_{K_r}|x|\le\operatorname{per}(K_r)/4$，故 $D(.9)\le2\sqrt{(P/4-.9\pi/2)^2+h^2}+1.8<8.757$。由介值定理，某个 $r_*\in(0,.9)$ 实现 $D(r_*)=10r_*$。这里的活动半径按整个实际初面的直径定义。

再考虑以此弱球为基面、固定腰带、保持**同一**半径 $r_*$ 的一条双向可微物理形变。设首速在缝上为 $C^1$ 并与固定硬带匹配，在开圆角条上可微至通常主曲率变分公式所需的阶数。活动主曲率在整条上是单根，其对双向形变的一阶导数只能为零。写法速为 $f$，沿上述单位测地线取 $t$ 导数，则标准公式给 $f_{tt}+r_*^{-2}f=0$；切向首速的输运项为零，因为原主曲率在该开条上为常数。腰缝上 $f=f_t=0$，故该条上 $f=0$。这直接阻止把两侧高频法变分移植到任意弱极限。若让候选的半径随真实直径变化，焦约束会多出半径的一阶导；本论断针对固定工作半径，前面的整球本身满足 $r_*=D_0/10$。

这里的终端为平顶盘。没有给它指定 Enneper 极盘、推断该物为正缺陷极小元，或排除越过此条的单侧变形。远区可能提供额外控制。要把先前 $C^2$ 达成定理用于弱极小序列，仍需实际正则性或对活动焦条件有效的单侧下降论证。

## 保留真腰的光滑近似

弱球也可由满足同一实际比例门的光滑圆角球逼近。取一个单调的光滑角函数 $\theta:[0,1]\to[0,\pi/2]$，在两端对合相应常数至全部阶，在开区间内 $\theta'>0$。把中心体 $C_r$ 的顶边先作宽 $\epsilon$ 的凸圆角，保留原竖壁直到 $y=h$。第 $s$ 条子午线从 $k_r(s)=\Gamma(s)-rn(s)$ 起，过渡时的支撑曲线和高度分别为

$$
k_r(s)-\epsilon n(s)\int_0^u\sin\theta(q)\,dq,\qquad
h+\epsilon\int_0^u\cos\theta(q)\,dq,qquad 0\le u\le1 .
$$

上端以水平凸盘填闭，下端镜射。$r+\epsilon<.95868$ 时每个横向内平行曲线都正则。水平截面依次为内平行凸体，其退入距离对高度是凸函数（导数为 $\tan\theta$）；等价地，中心体是各个水平法向上的支撑半空间与相应凸经线约束的交。因此所得 $C_r^\epsilon$ 为凸体，保留硬腰，且对 $r\in[0,.9]$ 一致地以 $O(\epsilon)$ 的 Hausdorff 距离趋近 $C_r$。平滑程度另受给定 $\Gamma$ 限制，此处至少 $C^2$。取 $\Omega_r^\epsilon=C_r^\epsilon+B_r^3$。外平行体仍保留原腰，reach 至少为 $r$，真径为 $\operatorname{diam}C_r^\epsilon+2r$。

函数 $D(r)-10r=\operatorname{diam}C_r-8r$ 严格递减，因为中心体随 $r$ 单调包含。故前述根唯一。对充分小 $\epsilon$，用真径的连续性和两端的严格符号选 $r_\epsilon$ 使 $\operatorname{diam}\Omega_{r_\epsilon}^\epsilon=10r_\epsilon$。一致 Hausdorff 收敛和根唯一给 $r_\epsilon\to r_*$。在任给腰缘宽度内选固定的小正角 $\theta(u_0)$，令 $r_*\theta(u_0)$ 小于该宽度的一半。光滑外平行面从腰缘到该处的子午弧长为 $\epsilon u_0+r_\epsilon\theta(u_0)$，横主曲率绝对值为

$$
\frac{\theta'(u_0)/\epsilon}{1+r_\epsilon\theta'(u_0)/\epsilon}\longrightarrow 1/r_* .
$$

所以在这些逐个可行、保同一真实腰的 $C^2$ 球面上，任一固定宽邻领都没有统一的严格焦余量。逼近改变的是中心体的圆角；其顶端依旧是平盘。