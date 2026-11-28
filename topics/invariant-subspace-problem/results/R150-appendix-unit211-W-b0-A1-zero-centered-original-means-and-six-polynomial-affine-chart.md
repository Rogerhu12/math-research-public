# R150：W/b0 的整个 A1 零剩余图与不除新头的六原一变量恢复

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**状态：下述代数身份及原子系统的双向恢复已证明。** 本文研究当前正确 W/b0 的剩余特征1009图。若原整坐标 $A_1$ 有正赋值，剩余点就在本文的 $A_1=0$ 图上。本文不宣称这个图已排空，也不使用 $\mu$ 或 $G_{36}$ 的1009单位性。

## 1. 原范围与完整 Gram

沿[完整归一化 Gram 整性](R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)及[整个 t 正阶排除](R150-appendix-unit211-W-b0-entire-t-positive-exclusion-and-original-t-1009-unit.md)，使用已付的原权单位和 $t$ 单位。权定义固定为
$$
e=u-1,\quad Q=ek,\quad \delta=1-Q,\quad \overline V=uk+2,
$$
$$
\ell=\frac{u((k+2)^2-2ek)}{k\overline V},\quad
a=1-\ell,\quad m=u-\ell,\quad M=\delta\ell^2-m^2,\quad bc=\frac{M}{4\delta},
$$
$$
\theta=u-\ell Q,\quad r_0=e+aQ=\theta-\delta,
$$
$$
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,
$$
$$
\Phi=T_0+4u-4+Q,\quad
P_{02}=(2-3u)V_2-Qu+2u^3,\quad
\kappa=\frac{uQ\ell}{A_*}.
\tag{1}
$$
取旧纯权单位局部化 $A$。下文实际除数只有已付的 $2,m,bc,P_{02},\Phi,A_*$ 及定义(1)的旧分母；不除 $\theta,r_0,a$ 或任何新多项式。

在完整二次代数 $\rho^2=\delta$ 内令
$$
p=1+\rho,\quad q=1-\rho,\quad
b=\frac{\ell}{2}+\frac{m\rho}{2\delta},\quad c=\bar b,\quad
X=x+\rho y,\quad Y=x-\rho y.
$$
用完整原四行
$$
g_0=(0,0,p,q),\quad g_1=(0,A_1,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad g_C=(q,r_C,t,0),
$$
$$
r_B=X-ap-ct,\quad r_C=Y-aq-bt,\quad
V=bX+cY,\quad W_1=bpX+cqY,
$$
$$
A_1=2f-2V+2bct,\qquad d=(u,d_1,X,Y),\qquad d_1=2f-V-au .
\tag{2}
$$
原 germ 乘法为
$$
zz'=(z_0z'_0,\ z_0z'_1+z_1z'_0,\ z_Bz'_B,\ z_Cz'_C),
\quad \tau(z)=az_0+z_1+bz_B+cz_C .
$$
令 $\mathbf1=(1,0,1,1)$、$DK(z)_j=\tau(g_jz)$，则 $d=DK(\mathbf1)$、
$F_2=\tau(d)=2f$。原均值的第二坐标用 $2\tau(g_0g_1)$，其余用 $\tau(g_j^2)$，再减 $2DK(d)_j+2(d^2)_j$、加 $2F_2d_j$。特别 $(d^2)_1=2ud_1$。本文一直保留真实 germ 平方。

## 2. 原 A1=0 强制的 x 坐标

写 $E_W=bE_B+cE_C$。完整原展开为
$$
E_0=V_2-2W_1-2u^2+4uf=T_0-2W_1+4uf,
$$
$$
\begin{aligned}
E_1={}&2(1+a)W_1-2aV_2-4bct-2uA_1\\
&-2(bX^2+cY^2)+2bct(X+Y)+4(f-u)d_1,
\end{aligned}
$$
$$
\begin{aligned}
E_W={}&-aV_2+2W_1+2(2f-u)V-2(bX^2+cY^2)-2ud_1\\
&+2bct^2-2bct(X+Y+2-2u).
\end{aligned}
$$
逐项相减并用(2)，得到普通多项式身份
$$
\boxed{E_1-E_W+aE_0=4(f-u)A_1+2bct(4x-4f-t).}
\tag{3}
$$
在原 $A_1=0$、全部均值为零、已付 $bc,t$ 非零的图上，
$$
\boxed{x=f+\frac t4.}
\tag{4}
$$
这一推导不要求 $f-u$ 非零。反向在(4)、$A_1=0$ 上，
$E_0=E_B=E_C=0$ 由(3)推出 $E_1=0$，故没有漏掉真正二重点均值。

## 3. 不除 theta 的完整中心方程

在整个(4)图上置
$$
\eta=f-u,\qquad v=t-2,\qquad \xi=y-\frac12 .
$$
此时(2)直接给
$$
\frac{A_1}{2}
=u\left(\frac12-\ell\right)+2bc+a\eta
+\left(bc-\frac{\ell}{4}\right)v-m\xi.
\tag{5}
$$
三条原均值的准确中心形式是
$$
\boxed{E_0=-\frac12(4\theta\xi+uv-4u\eta),}
\tag{6}
$$
$$
\boxed{
E_{B,e}=r_0-\frac Q2+\frac{2\ell-1}{8}v^2
-mv\xi-2\delta\xi^2+2e\eta+2\eta^2-\ell v\eta,
}
\tag{7}
$$
$$
\boxed{
\delta E_{B,o}=r_0-a\delta v\xi-\frac m4v^2
+\eta\{m(v+2)-2a\delta\}.
}
\tag{8}
$$
这里 $E_B=E_{B,e}+\rho E_{B,o}$、$E_C=E_{B,e}-\rho E_{B,o}$。

为明确(7)、(8)的原来源，由(2)直接有
$$
E_B=-ap^2+2(p-u+2f)X-2X^2-2pd_1
+c\{t^2-2t(Y+p-u)\}.
\tag{9}
$$
将 $x=u+\eta+1/2+v/4$、$y=\xi+1/2$ 代入。括号的偶部为
$(v^2-4)/2-2(v+2)\eta$，奇部为 $-2(v+2)(1-y)$。
(9)的奇部合并后常数为 $m-a\delta=r_0$、混合项为
$-a\delta v\xi+\eta[m(v+2)-2a\delta]$，给(8)。
偶部的 $v$ 一次项和 $\xi$ 一次项分别消去，余下二次项恰为(7)。
(6)由 $W_1=ux+\theta y$、$T_0=u+\theta-2u^2$ 直接得到。
因此三个公式在 $\theta=0$、$a=0$、$r_0=0$ 都保留，不是只在一个泛型开集成立。

在 $\eta=0$ 时，(6)–(8)退回[完整 fu 真均值中心](R150-appendix-unit211-W-b0-fu-residue-complete-mean-units-and-same-v-monic-two-environment.md)；本文没有再次运行该分支的任何数学目标。

## 4. 原 N0、Pjet、b0 与 A1 的全图仿射恢复

沿[自由 f,t 的完整原低 weighted N/P 身份](R150-appendix-unit211-unrestricted-f-and-t-original-low-weighted-NP-identities.md)，在 $E_0=0$ 上，
$$
\lambda P_{02}-(1-u)T_0=Jf-QV+bcQt.
\tag{10}
$$
$A_1=0$ 等价于 $V=f+bct$，所以原 $N_0$ 准确恢复为
$$
\boxed{\lambda(f)=\frac{(J-Q)f+(1-u)T_0}{P_{02}}.}
\tag{11}
$$
不需要反演 $J-Q$。真实第一 jet 身份是
$$
TP_{02}=\frac{T_0A_1}{2}-\ell P_{02}-bct\Phi.
\tag{12}
$$
原 $b_0$ 为
$$
b_0=2mA_*[T-\kappa(2\lambda-3)].
$$
于是整个命名图上可以依次定义
$$
\boxed{
T(f)=\kappa(2\lambda(f)-3),\qquad
t(f)=-\frac{P_{02}(T(f)+\ell)}{bc\Phi},\qquad v(f)=t(f)-2 .
}
\tag{13}
$$
这没有反演 $\mu=2\lambda-3$、$T+\ell$、$t$ 的仿射头或任何新系数。实际图保留原 $t(f)$ 非零的几何开集。

最后由已付 $m$，(5)中的 $A_1=0$ 精确给
$$
\boxed{
\xi(f)=
\frac{af-u/2+2bc+(bc-\ell/4)v(f)}{m},\qquad
x(f)=f+t(f)/4,\quad y(f)=1/2+\xi(f).
}
\tag{14}
$$
全部坐标 $\lambda,T,t,x,y,X,Y$ 因而是同一个 $f$ 的仿射函数，只用旧权分母。剩余原 $E_0$ 必须继续作为方程保留；不能因为已作恢复就将它丢掉。

双向性如下。每个原 $A_1=0$ 点由(3)、(10)、(12)、$b_0$ 依次满足(11)–(14)。反向按(11)–(14)构造，$A_1=0$、$b_0=0$ 恒成立；再施加 $E_0=0$，(10)、(12)恢复原 $N_0/P_{\rm jet}$；施加 $E_{B,e}=E_{B,o}=0$ 后，(3)恢复原 $E_1$。每一步只有旧单位线性消元，在 $t$ 非零的实际图上给所述原子系统的准确双向表示。

## 5. 六条同 f 原式与未付的线性头

将完整
$$
N_4(z)=2\tau(dz^2)-F_2\tau(z^2)-4\tau(z)\tau(dz)
+2F_2\tau(z)^2+\tau(zDK(z)),
\quad
P_2(z)=\tau((z-\tau(z)\mathbf1)^3)
$$
按(11)–(14)构造。设
$$
A_\lambda=2\lambda^2-2\lambda+1,\quad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1,\quad w=\lambda-1-T,
$$
$$
N_1=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)-4\lambda wP_{02},
$$
$$
NS=bN_4(g_B)+cN_4(g_C)-2\lambda P_{02}(\ell+2T+A_\lambda),
$$
$$
PS=bP_2(g_B)+cP_2(g_C)-P_{02}(\ell+3T+3A_\lambda+B_\lambda).
$$
这给同一点的六条完整纯权系数一变量多项式
$$
(E_0,E_{B,e},E_{B,o},N_1,NS,PS)\in A[f]^6,
\qquad
\deg_f\le(1,2,2,2,3,3).
\tag{15}
$$
$N_1$ 的极化使两个含 $g_1^2$ 的项相消，故次数至多二；两个 weighted 行保留全部三次项。它们没有被各自的 norm 零点代替。

还有一个精确的未付头公式。记
$$
a_c=u(1/2-\ell)+2bc,\qquad Z=ue+a\ell Q .
$$
用(5)消去 $\xi$ 后，(6)恰为
$$
\boxed{E_0=\frac2m\{Z\eta-\theta a_c-bc\,r_0v\}.}
\tag{16}
$$
其中恒等式 $\ell\theta-um=M$ 保证全部 $v$ 系数合并为 $-bc\,r_0$。
由(11)、(13)，$v$ 的 $f$ 系数为
$-2\kappa(J-Q)/(bc\Phi)$。因此(15)第一式的 $f$ 头是
$$
\boxed{
[f]E_0=\frac{2}{m\Phi}\mathcal K_A,\qquad
\mathcal K_A=\Phi Z+2\kappa r_0(J-Q).
}
\tag{17}
$$
本文没有证明 $\mathcal K_A$ 是全图单位。其零面、连同第一式常数也为零的交集，都保留在(15)中。不能只在 $\mathcal K_A\ne0$ 解出 $f$ 后把其余原点删去。

本文新得到的是整个 $A_1=0$ 剩余图上的旧单位仿射恢复和六条同 $f$ 原来源，含 $\theta=0$ 等全部头零。没有执行新的投影、因式分解或有限域计算，也没有将次数上界说成全权自由模或全支空性。完整物理矩条件、个别原 N/P/NV 可继续加入；当前原子系统的必要性不被扩写成全部 ISP 的充分条件。
