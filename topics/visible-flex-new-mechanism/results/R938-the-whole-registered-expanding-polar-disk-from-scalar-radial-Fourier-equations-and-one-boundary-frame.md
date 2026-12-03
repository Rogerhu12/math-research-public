# 第四个真扩张极盘的全位置、法向与配准直径可由标量径向方程恢复

取[已验证的完整极盘及其法管](R938-the-true-fourth-expanding-positive-polar-disk-and-its-complete-signed-normal-strip.md)中的第 4 个盘。设材料缘半径为 $P$，保持[正极盘](a-complete-even-polar-disk-can-receive-any-expanding-rim-and-both-small-curvature-signs.md)原有的极半径 $s\in[0,S]$ 与经度 $u\in\mathbb R/(2\pi\mathbb Z)$。$N$ 为向外法向，$c>0$，$dN$ 在曲面上的两个特征值为 $c(1\pm e^{-w})$。坐标的原点与三条坐标轴由同一个物理刚体配准确定。下文中的复向量系数采用 $f(s,u)=\sum_{k\in\mathbb Z}f_k(s)e^{iku}$。所有非零模及对称像均依同一个原始 $u$。

## 两个径向线性算子

$g=e^w(ds^2+s^2du^2)/(4c^2)$。欧氏极坐标拉普拉斯算子记为 $\Delta_0$。完整正则极盘满足
$$
 \Delta_0 N+\cosh(w)N=0,\qquad
 \Delta_0 X=-\frac{e^w}{2c}N.                                             \tag{1}
$$
的确，在一点取正交测地标架，按 $dN=dX\,S_X$ 定义正形算子。对 $\nabla N$ 再取散度，切分量为 $dX\,\mathrm{div}\, S_X=2dX\,\nabla c=0$，法分量为 $-|S_X|^2N$。对 $X$ 取散度得 $-2cN$。乘上共形因子，利用 $|S_X|^2=2c^2(1+e^{-2w})$ 即得 (1)。中心用光滑平面坐标延拓。

令 $B=-s w'(s)$、$J=s^2\sinh w$、$\Lambda=s^2\cosh w$。在本盘的全径向区间，
$$
                       0\le \Lambda(s)<16/5 .                             \tag{2}
$$
已证 $W=w(0)<2.224$、$cP<1$、$\tau=w(S)>.29-10^{-6}$、$B(S)=2(1+V)<2.30$。在 $s>0$，$\Lambda'=s\cosh w(2-B\tanh w)$。$B\le2$ 时该导数为正。对 $B\ge2$，$J_B=2-B\coth w\le2-B$，于是
$$
 J\le2B-B^2/2,\qquad
 w(B)\le W+2\log(1-B/4)\le W-2\log2<.85 .
$$
因此 $B\tanh w<2.30\cdot.85<2$，导数仍正。边界有 $\Lambda(S)=2(cP)^2(1+e^{-2\tau})<16/5$，例如 $2\tau>.57$ 且 $1+.57+.57^2/2>5/3$。这些不等式使用第 4 盘自身的严格回执。

对 $m=|k|\ge2$，记 $f_m$ 为方程
$$
  (s f_m')'=(m^2-\Lambda)f_m/s,\qquad f_m(s)=s^m(1+O(s^2))
$$
的正规实解。正规解可写为 $s^m b_m(s)$，其中 $b_m(0)=1$ 且 $(s^{2m+1}b_m')'=-s^{2m+1}\cosh(w)b_m$。两次积分给中心唯一 Volterra 解，随后在 $s>0$ 常规延拓。因 $m^2-\Lambda>0$，从中心出发 $f_m$ 与 $f_m'$ 均严格为正。$D=s\partial_s$ 和 $\alpha_m=\sqrt{m^2-16/5}$ 满足
$$
 \alpha_m\le Df_m/f_m\le m,\qquad
 0<f_m(s)/f_m(S)\le (s/S)^{\alpha_m}\quad(0<s\le S).                   \tag{3}
$$
对 $D f_m/f_m$ 的 Riccati 右端为 $m^2-\Lambda-(Df_m/f_m)^2$。在下界为正、在上界非正；中心展式 $f_m=s^m(1-\cosh(W)s^2/[4(m+1)]+O(s^4))$ 使比值从上界之下出发。由此得 (3) 和高模无 Dirichlet 共振。傅里叶投影后的 $N_k$ 是同阶正规解，故
$$
 N_k(s)=\frac{f_m(s)}{f_m(S)}N_k(S).
$$

低模分别有精确定标。将 $w''+w'/s=-\sinh w$ 对 $s$ 求导得一阶角模的径方程，且 $w'(s)<0$ 于 $0<s\le S$。故 $N_{\pm1}(s)=w'(s)N_{\pm1}(S)/w'(S)$。对中心参数 $W$ 求偏导，保持自变量 $s$ 固定，得到零模正规解 $j_0=\partial_Ww$，初值 $j_0(0)=1,\ j_0'(0)=0$。固定 $s$ 的参数导数由中心积分方程及常规延拓得到，毋须微分随 $W$ 移动的边缘。于是 $N_0(s)=j_0(s)N(0)$，即使 $j_0(S)$ 为零也保持有效。此处 $N(0)$ 是已配准的真正极点法向。

## 完整位置与可和余项

令 $r=s/S$、$a(s)=e^{w(s)}/(2c)$、$a_* =e^W/(2c)$。零模为
$$
 X_0(s)=X(0)-\int_0^s t\log(s/t)a(t)N_0(t)\,dt.
$$
对 $m=|k|\ge1$，取边缘标架的正向单位纬切向 $E$。由 $X_u(S,u)=PE(u)$ 得 $X_k(S)=P E_k/(ik)$。径向非齐次解为
$$
 X_k(s)=r^m X_k(S)+\int_0^S G_m(s,t)a(t)N_k(t)t\,dt,\quad
 G_m(s,t)=\frac{(\min(s,t)/\max(s,t))^m-(st/S^2)^m}{2m}.               \tag{4}
$$
该正核由两齐次解 $s^m,s^{-m}$ 的 Wronskian 得到，在 $S$ 为零，在源点满足 $-[s\,\partial_sG]_{t^-}^{t^+}=1$。中心以连续极限解释。由 (1) 与正规边值的唯一性，(4) 和上述零模恢复每个真实 $X_k$。$X(0),N(0)$ 和单一缘框就已锁定整个物理姿态。

边缘标架矩阵在实轴正交，并满足整个复平面的周期线性框方程。其生成矢量可写为 $\omega=(-\gamma\sin2u,-cP-\gamma\cos2u,-V)$，$\gamma=cP e^{-\tau}$。每个固定坐标轴的叉乘算子范数为一，故在 $|\operatorname{Im}u|\le\sigma$ 上沿竖线积分给
$$
 \|R(u)\|_{\rm op}\le M_\sigma
 =\exp\big((cP+|V|)\sigma+|\gamma|\sinh(2\sigma)\big).
$$
由实轴正交性及周期性，复延拓单值且周期相同。对正、负模分别向相反方向移线，任取 $\sigma>0$ 有
$$
              |E_k|,\ |N_k(S)|\le M_\sigma e^{-\sigma |k|}.
$$
采用复向量的欧氏范数。刚体旋转反射只改变相应正交坐标，法向符号可按原配准指定。平移只进入 $X_0$。

记 $M_m=M_\sigma e^{-\sigma m}$，$\delta_m=(\alpha_m+2)^2-m^2>0$（$m\ge2$）。对于 $k\ne0$ 的任一高模，
$$
 \begin{split}
  |N_k(s)|&\le M_m r^{\alpha_m},\\
  |X_k(s)|&\le M_m\!\left[\frac Pm r^m+
    a_*S^2\,\frac{r^m-r^{\alpha_m+2}}{\delta_m}\right],\\
  |X_k(s)|&\le M_m\left(\frac Pm+\frac{a_*S^2}{m^2}\right).
 \end{split}                                                              \tag{5}
$$
第一条由 (3)；第二条将正核作用于 $(t/S)^{\alpha_m}$，所得解正是括号中第二项的径向因子。第三条可用常数 $S^2/m^2$ 作 $-\Delta_m$ 的上屏障，其右端为 $S^2/s^2\ge1$。验证向量上界用正核与三角不等式，不要求各分量同号。

这些估计也可控制原始正则 Cartesian 极图的二阶导数。令 $C_m=M_m(P/m+a_*S^2/\delta_m)$、$L_m=a_*S^2M_m$。写 $Q_k=(D-m)X_k$。由 $(D+m)Q_k=-s^2 a(s)N_k$ 与中心正规性，
$$
 \begin{split}
  |Q_k|&\le L_m r^{\alpha_m+2}/(m+\alpha_m+2),\\
  |DX_k|&\le m C_m r^m+L_m r^{\alpha_m+2}/(m+\alpha_m+2),\\
  |D^2X_k|&\le m^2 C_m r^m+L_m r^{\alpha_m+2}.
 \end{split}
$$
此外 $|DN_k|\le m M_m r^{\alpha_m}$，$|D^2N_k|\le m^2M_m r^{\alpha_m}$。在极平面坐标下，一阶偏导是 $s^{-1}$ 乘 $D,\partial_u$ 的有界三角线性组合。再求一次微分只添 $s^{-2}$ 和至二阶的 $D,\partial_u$；$\partial_u$ 对第 $k$ 模乘 $ik$。截断于 $m\ge4$ 时 $\alpha_m>2$，上述小 $r$ 因子吸收所有表观的极点分母。低模在中央用正规级数。于是上述余项给 $N,X$ 及其两阶物理位置导数的绝对可和全盘尾，在极点以连续极限取值。

## 与肩和桥的配准

只需位置及平行盘时，对截断 $|k|\le K$、$K\ge2$，任意 $|d|\le R_*$ 的 $X+dN$ 余量在整个盘上至多
$$
 2M_\sigma\,\frac{e^{-(K+1)\sigma}}{1-e^{-\sigma}}
 \left(\frac{P}{K+1}+\frac{a_*S^2}{(K+1)^2}+R_*\right).
$$
截断前缀中的缘框 Fourier 积分与各标量径向方程仍须以同一原盘有向包围。现有法管回执固定了正解、标架符号与边界绕数，没有给出这些未计算的低模系数。对任意共同刚配准，不等式给每个方向支撑值同样的误差上界。将已配准盘与肩、桥的支撑值取最大，可用于同一实体的直径 $\sup_{|\omega|=1}(h(\omega)+h(-\omega))$；若低模和其余各片的支撑误差均不超过 $\epsilon$，直径误差至多 $2\epsilon$。刚体配准自身的不确定度、接缝和不同片的法向交叉仍须分别控制。以上是全盘连续重建与截断定理。本次没有另运行二维盘或新的径向计算。
