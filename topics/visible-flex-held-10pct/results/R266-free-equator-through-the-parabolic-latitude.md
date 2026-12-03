# R266 实际 988d 赤道的全角精确等距嵌入达到第三转窗的抛物终纬

2026-12-03，已证明。R256 的 988d-K24 自由赤道在固定 $g_*$ 上的准确双侧 $C^2$ 等距嵌入延伸到
$$
 |\ell|\le\ell_3=\frac{p}{k(1-\beta)}=0.31743644244899\ldots .
$$
其中 $p,k$ 是原首转峰与首转率帽，$\beta$ 是原 binary64 $0.1$。第三窗上 $-3.628180<N<-.2925919$，涵盖 $q=rr''=0$ 的终纬。整片支撑 $X\cdot n>.05215276$，赤道材料半弦差仍为 $.29956687<G<.29985497$。第三窗的本次主曲率绝对值上界为 $19.237$，前两窗有 R262 的 $3.078729$。终纬以后的正曲率肩、真实空间外端接合及全闭面 reach 仍待证明。[R256](R256-full-second-turn-of-three-actual-equators.md) · [R262](R262-curvature-of-the-actual-free-characteristic-collar.md)

## 真赤道到第二窗末的梯度

记 $\lambda=r'/r,\ a=\sqrt q$，$u$ 为物理材料角。对 R256 的真解置 $x=-(M/a+1)/N,\ y=(M/a-1)/N$。它们满足
$$
 D_{ay}x=F(x,y),\quad D_{-ax}y=F(y,x),\qquad
 D_b=\partial_\ell-b\partial_u,\quad F(x,y)=-\lambda x+c(y-x)+rr'q x^2y .
$$
前两窗 $c=\lambda/2+q'/(4q)\ge0$ 见 R262，且 $x,y>0$。初值 $x=y=\rho=-1/N(0,u)$ 取 R251 的光滑极限。以 $\rho_-\le\rho\le\rho_+$ 作上下标量比较：在较小分量处源不低于 $-\lambda\min(x,y)$，在较大分量处至多 $-\lambda Z+rr'qZ^3$。积分给
$$
 z=\rho_-/r\le x,y\le Z=\{r\sqrt{\rho_+^{-2}-(r')^2}\}^{-1}.
$$
令 $w=x+y,\ A=wx_u,\ B=wy_u$。角微分方程后乘 $w$，速度导数产生的 $a x_u y_u$ 与 $D w$ 的对应项抵消。第一行对角系数是 $(F(x,y)+F(y,x))/w+F_x$，交叉系数 $F_y=c+rr'qx^2\ge0$，第二行交换 $x,y$。两行的绝对最大增长率均至多 $-2\lambda+4rr'qZ^2$。因此
$$
 \max(|A|,|B|)\le\frac{H_0}{r^2(1-\rho_+^2(r')^2)^2},\qquad H_0=\sup|2\rho\rho_u|.
$$
这里用 $q=rr''$ 积分，初始 $r=1,r'=0$；可从 $\epsilon>0$ 开始再用 R251 的初始解析解令 $\epsilon\downarrow0$。$L=2qxy/w$、$M=a(x-y)/w$ 给 $0\le L\le qZ,\ |M|/r\le a(Z-z)/(r(Z+z))$。

## 第三窗的耗散符号与非零法曲率

记 $\ell_1=\beta p/[k(1-\beta)],\ \ell_2=p/k,\ \ell_3=\ell_2+\ell_1$。本窗转率 $\kappa=k(\ell_3-\ell)/\ell_1$，$r'=\sin\theta,\ r''=\kappa\cos\theta$。在 $\ell_2\le\ell<\ell_3$ 设
$$
 S=(M+a)/N,\quad T=(M-a)/N,\quad d=-\lambda/2-q'/(4q)
 =\big((\ell_3-\ell)^{-1}-3\lambda+\kappa\tan\theta\big)/4 .
$$
$\ell_1^{-1}>3,\ 0\le\lambda\le1$ 给 $d>0$。由 $M_\ell=L_u-\lambda M,\ N_\ell=M_u+rr'L+\lambda N,\ L=(M^2-q)/N$ 逐项代入得
$$
 D_T S=-2\lambda S+d(T-S)-rr'S^2T,\qquad
 D_S T=-2\lambda T+d(S-T)-rr'ST^2 .
$$
在窗首 $S=-ax,\ T=ay$。以 $U,H$ 分别记两量及其一阶角导的整圈最大绝对值。$d$ 的行在绝对最大处分量耗散，角微分不产生 $d_u$。速度微分产生至多 $H^2$，其余立方项微分至多 $3rr'U^2H$。故
$$
 D^+U\le -2\lambda U+rr'U^3,\qquad
 D^+H\le H^2+(-2\lambda+3rr'U^2)H .
$$
初界取 $U\le aZ,\ H\le a\max(|A|,|B|)/(2z)$。置 $W=(S-T)/a=2/N$，两式相减得
$$
 D_T\log|W|=-\lambda-rr'ST-T_u .
$$
故 $W$ 的符号不变且具有全窗双边界。另记 $v=M/N=(S+T)/2$。直接用原方程得
$$
 D_v v=-qWW_u/4-2\lambda v-rr'v(v^2-qW^2/4).
$$
因 $aW_u=S_u-T_u$，首项绝对值至多 $a|W|H/2$。对 $|v|$ 的上界保留 $-rr'v^3$ 的有利符号。初值取 $|v|\le a(Z-z)/2$，从而分开得到
$$
 L\le q|W|/2,\quad (-L)_+\le2v^2/|W|,\quad |M|/r=2|v|/(r|W|).
$$

每个原物理窗各分 512 个径段。在第三窗的单段长度 $h$ 上令 $b\ge rr'$；先由 $U_1=U_0/\sqrt{1-2hbU_0^2}$ 包整段。取 $C\ge\max(0,-2\lambda+3bU_1^2)$，$H_0'/(1-h(C+H_0'))$ 包段内梯度，$H_0'$ 指段首界。此式由 $H'=CH+H^2$ 的原函数及 $\exp(Ch)\le(1-Ch)^{-1}$ 得到。若 $c_0\ge\lambda+bU_1^2+H$，则 $|W|$ 的边界分别乘 $1-hc_0$ 及其倒数；初始 $2z\le |W|\le2Z$。$|v|$ 的线性正增长系数用 $(-2\lambda+rr'qW^2/4)_+$，非齐次项用 $a|W|H/2$，同时 $|v|\le U$。各分母均严格正。得到第三窗完整真界
$$
 U<2.91229,\quad H<20.94004,\quad .5512406<|W|<6.835459,\quad
 .2925919<|N|<3.628180 .
$$

## 到准确抛物纬的二阶延拓

在每个 $\ell<\ell_3$ 的紧子窗，两条对角实特征的短时经典解由 R256 的特征迭代产生。上述一致一阶界排除梯度爆破。对每个有限 $j\ge2$ 作 $j$ 次角微分，可能无界的 $d$ 仍只乘同一耗散两分量差；速度导数中最高阶项乘已界第一导，其余由低阶界控制。由最大值原理及有限时 Gronwall 逐阶归纳得 $S,T$ 的所有有限角导在整个开窗有界。对 $\log|W|$ 的输运式同样归纳，用 $T$ 的高一阶已界角导，得 $W$ 的所有有限角导有界。各角导的径导在 $S,T$ 方程中至多含 $d\,\partial_u^j(S-T)=da\,\partial_u^j W$，而 $da=O((\ell_3-\ell)^{-1/2})$ 可积。$W$ 的径向导数及其角导由本身输运式有界。故 $S,T,W$ 及其每一有限角导在终纬有一致单侧极限。$|W|$ 有正下界，$N=2/W,\ M=Nv,\ L=(M^2-q)/N$ 延至终纬。两条原 Codazzi 式给 $M_\ell,N_\ell$ 的连续单侧极限；准确满足 $LN=M^2$，不要求 $M=0$。连续的原二形和延续自 R256 的相容 Cartan 空间框给 $C^2$ 等距浸入到 $q=0$。

## 全圈嵌入与原参数

写 $A_0=X_\ell,\ T_0=X_u/r,\ n=T_0\times A_0$，初始水平单位基为 $\nu,t$。由上面每子跨的真界，有
$$
 I_L=\int |L|<.992860,\quad I_T=\int |M|/r<.299402,\quad
 I_n=\int\sqrt{L^2+(M/r)^2}<1.045951,\quad I_-=\int_{\ell_2}^{\ell_3}(-L)_+<.190305 .
$$
由 $n_\ell=-LA_0-(M/r)T_0,\ (T_0)_\ell=(M/r)n$，各径点 $n_h\cdot\nu\ge\cos I_n,\ |n_h\cdot t|\le I_T$；同一材料角的任两水平法向点积至少 $\cos^2 I_n-I_T^2>.1614395$。由 $X_h=\gamma+\int_0^\ell(\ell-s)L(s)n_h(s)\,ds$，负 $L$ 只出现在末窗，对 $X_h\cdot n_h$ 或 $X_h\cdot\nu$ 的损失至多 $\ell_1 I_-$。取 R256 自身赤道的 $h_{\min}\le\gamma\cdot\nu,\ |\gamma\cdot t|\le h'_* $。于是
$$
 X_h\cdot n_h\ge h_{\min}\cos I_n-h'_*I_T-\ell_1 I_->.3268626,
$$
$$
 (X_h\times(T_0)_h)_z\ge(h_{\min}-\ell_1 I_-)\cos I_T-
 (h'_*+\ell_3 I_L I_T)I_T>.6842698 .
$$
每条纬圈按水平极角严格递增，由正分子及初始一次绕行保持度一。固定水平极角的高度对 $\ell$ 严格递增，其符号由 $X_h\cdot n_h$ 决定，故整片嵌入。因 $A_{0,z}\ge\cos I_L>0$ 上半领在赤道以上；R251 的赤道二阶匹配使对称反射给完整双侧嵌入。再用 $|n_z|\le\sin I_n,\ |X_z|\le\ell_3$ 得题首支撑。

[原参数区间程序](../scripts/resume_980f70e5/free_equator_parabolic_turn.cjs) 从 R251 的整数积准确确定 $[JN]_0=-1$，其中 $J=du/d\xi$。用 $t=j/4096$ 的有理单位圆参数覆盖第一象限，角距最近点至多 $1/4096$；四分对称、完整系数导数绝对和给 $J,N,N_\xi$ 的全圈包围。$\rho=-1/N$，$H_0=\sup 2|N_\xi/(J N^3)|$。真实字给 $.53000560<\rho<1.4224544,\ H_0<1.896618$。径剖面按各自原转率计算 $\theta$，$\sin,\cos$ 用带余项 Taylor 区间，第三窗 $r$ 用 $r'=\sin\theta$ 的子区间积分，各步向外舍入。在 `scripts/resume_980f70e5` 运行

```sh
node free_equator_parabolic_turn.cjs \
  parameters/keep-shared-shoulder/equator-support.json \
  parameters/keep-shared-shoulder/free-equator-988d-k24.json \
  parameters/keep-shoulder/fixed-target.json
```

原程序 SHA256 为 `5feaf2e928c142bfc920f7feb1a7d056f9d967ca732a64a600d4e776c5bd0347`；三原输入依次为 `a0551daba6345e4594edaac454987025e4817c9e89a8f469fb6708daed6ab626`、`71960b1740f8a5a4196a2702561108ae633a3050eb557190cf8371fbc92691bb`、`8653df55c241b30f7bab14d0441816e6e0b60a20d4eb296ec9ea8e80c5a1b77b`；完整小回执 SHA256 为 `ffbedc83e73d0d3dd4ccc5c097d6614de827ba993edbc79f7a7d5a345c4f6954`。
