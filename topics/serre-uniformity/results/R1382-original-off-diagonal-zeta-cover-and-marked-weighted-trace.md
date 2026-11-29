# R1382　原椭圆原函数的非对角等值曲线、全部差点及原 Fourier 两行的带权迹

2026-11-29。会话 Astra-serre-24b8836b-20261126；o1_theta_resume。**已证明。** 沿 R1380 取 $p=6k-1>37,\ m=3k-1,\ E:V^2=U^3+v^2,\ v^2=-108,\ v^p=-v,\ \omega=dU/(2V)$，$Q=(0,v)$、$D=d/\omega$。原 $\Psi=UVS(U^3)$ 定义于 $\mathbf F_p$，有 $D\Psi=\delta\in\mathbf F_p^\times$，在 $O$ 惟一极的首项为 $(-U/V)^{-p}$。以下曲线在完美几何底域归一化，等式在显示的相位域上下降。本文取 $\Psi(P_1)=\Psi(P_2)$ 的非对角部分；R1330 的 Fourier 双参数临界概形用的是另一多项式 $G(\mu,w)$。R1113 给原 $\Psi$ 的零点谱；此处取这些点的实际差，并保完整 $F_Q$。

## 1. 反解原有序点对及双覆盖

令 $W\in E,\ a=U(W)^p,\ b=V(W)^p,\ X=\Psi(W)$，$W_F=(a,b)$ 为 $p$-Frobenius 像。定义
\[
 \Lambda=X^4-6aX^2-8bX-3a^2=16\,\operatorname{Norm}_{[2]}(\Psi)(W),\qquad \mathcal D:\ y^2=\Lambda .
                                                               \tag{1382.1}
\]
由 R1380.10，范数在 $O$ 有 $p-3$ 阶极，在其余点有 $p-3$ 个不同简单零。它在 $\pm Q$ 有简单零，在全部三个非零二挠为单位；这是未除以 $U$ 的式 (1382.1)。因为 $[-1]^*X=-X$，$\Lambda$ 是 $U$ 的多项式，次数 $(p-3)/2=m-1$。$U$ 在 $\pm Q$ 均为局部参数、在非零二挠分歧，故 $\Lambda(U)$ 含 $U$ 恰一次，为平方自由且与 $U^3+v^2$ 互素。特别 $\Lambda$ 非平方，$\mathcal D$ 的光滑射影模型几何不可约，$\pi:\mathcal D\to E_W$ 为可分二次，有限分歧指数均为二。$O$ 的极阶为偶，几何上有两个不分歧点；Riemann–Hurwitz 给 $g(\mathcal D)=1+(p-3)/2=m$。

非对角等值曲线的整个归一化是这同一个 $\mathcal D$。有理反解为
\[
 u_\pm=(X^2-a\pm y)/2,\qquad
 P_2=(u_+,b-X(u_+-a)),\qquad
 -P_1=(u_-,b-X(u_--a)),\qquad P_1=P_2+W_F.                  \tag{1382.2}
\]
确实，过 $W_F$、斜率 $-X$ 的直线消去已知横坐标 $a$ 后，另两根的和、积为 $X^2-a,\ a^2+aX^2+2bX$，判别式为 $\Lambda$。R1380 的实际加法 $\Psi(P+T)=\Psi(P)+\Psi(T)+s(P,T)^p$ 和 $\Psi(W_F)=X^p$ 给 $\Psi(P_1)=\Psi(P_2)$。

反过来，$\Psi:E\to\mathbf P^1$ 可分、次数 $p$；在任一非对角分支的泛点微分得到 $\omega_{P_1}=\omega_{P_2}$，故差点上的不变微分为零。该差点不能常值：一般平移若固定函数 $\Psi$，其惟一极 $O$ 也要固定，只有零平移。故差点两个仿射坐标的微分为零，均有惟一 $p$ 次根；方程系数固定，这给 $P_1-P_2=W_F$ 的惟一 $W$。加法式再给弦斜率就是 $-X$。一般点的弦分母不会恒零，否则 $P_2=\pm W_F$：负号将迫 $P_1=O$，正号的切线条件 $3a^2=-2bX$ 在一般 $W$ 不成立（例如在非零二挠处 $b=X=0,\ a\ne0$）。于是取 $y=2U(P_2)-X^2+a$ 反回 (1382.2)。这在每个占优分支产生双向函数域箭头；反向源只有一个不可约分支。有限平坦映射的等值纤维积各一维分量占优且一般 étale，所以所得确为整个非对角曲线的归一化。等价地，$\Psi$ 在几何泛纤维的置换群二重传递，因为其在有序互异点对上的轨道数正是这一个分量。

## 2. 两无穷、权微分及差点多项式

二次对合 $y\mapsto-y$ 使 $P_2\leftrightarrow-P_1$。相对 $D_W$ 求导 $u_+$，用 $Da=Db=0,\ DX=\delta$，得
\[
 D_Wu_+=\delta\left(X+\frac{X^3-3aX-2b}{y}\right),\qquad
 2V(P_2)=-(X^3-3aX-2b)-X y .
\]
从而
\[
 \omega_{P_2}=\omega_{P_1}=-\delta\,\omega_W/y,\qquad
 x:=\Psi(P_2)=\Psi(P_1),\quad dx=-\delta^2\,\omega_W/y .        \tag{1382.3}
\]
任意有限 $W$ 上 $P_2$ 有限；在分歧点，$\omega_W/y$ 用 $y$ 作参数也是单位。

在 $O$ 以 $t=U^{-1/2}$ 取 $V\sim-t^{-3}$。$\omega_W=(1+O(t^6))dt,\ X=t^{-p}+\delta t+O(t^2)$；这是原极规范与 $dX=\delta\omega_W$，其余负项由微分正则和极阶界排除。对 $[2]$ 的四个半点，在趋 $O$ 的一个半点其参数始于 $t/2$，其余趋三个非零二挠且 $\Psi$ 均从 $\delta t/2$ 开始。因此 $\Lambda\sim4\delta^3t^{3-p}$。两无穷在 $\mathbf F_p(\sqrt\delta)$ 上分裂，$\mathbf F_p$ 上的分裂性准确取决于 $\delta$ 的平方类。每个无穷 $y$ 的极阶 $m-1$。又 $X^2-a=2\delta t^{1-p}+\cdots$，所以 $u_\pm\sim\delta t^{1-p}$，两投影在两个无穷都以指数 $m$ 到 $O$，$x$ 在各处极阶为 $pm$。

在 $y$ 对合下 $x$ 取负；另一个对合 $W\mapsto-W,\ y\mapsto y$ 使 $a$ 不变、$b,X$ 取负，故 $P_2\mapsto-P_2$，$x$ 也取负。因此 $x/(V(W)y)$ 同时不变，属于 $\mathbf F_p(U)$。两二次扩域独立，由 $\Lambda(U)$ 与 $U^3+v^2$ 的互素及非平凡平方类即可。在 $y=0$ 和 $V=0$ 的两组分歧点，这个奇性及有限正则性保证相应的一阶因子可除；两组不交。于是 $A(U)=x/(V y)$ 在整条有限线正则，且 $x,\Lambda$ 的无穷阶给
\[
 x=V y A(U),\quad \deg A=m^2-1,\quad
 D_*(U)=(U^3+v^2)\Lambda(U),\quad
 2D_* A'+D_*' A=-\delta^2.                                    \tag{1382.4}
\]
最后一式把 (1382.3) 乘 $2Vy/dU$ 后直接求导。$D_*$ 为平方自由的 $m+2$ 次多项式；在其每个根 $\alpha$，$A(\alpha)=-\delta^2/D_*'(\alpha)$。在 $A$ 的根上亦由微分式得单性。在几何上 $x$ 的全部有限零对应原 $\Psi$ 的不同有序零点对，每对经 (1382.2) 给 $W_F=P_1-P_2$。确实 $W_F=O$ 只在两个无穷；$\Psi$ 在有限点 étale，由此等值纤维积在这 $p(p-1)$ 个不同有序零点对均光滑。亦可由两个无穷总极阶 $2pm$ 及 (1382.3) 的有限简单零数核对。

## 3. 原三挠输入在等值盖的准确比和两个终端迹

记 $z(T)=(V(T)+v)/(V(T)-v),\ F_Q(T)=z(T)^k$。取过 $W_F,P_2,-P_1$ 的原直线 $V=-XU+n,\ n=b+Xa$。三个交点上有
\[
 z(W_F)z(P_2)z(-P_1)=((n+v)/(n-v))^3.
\]
例如将这三个因子的分子写成 $-XU_i+n+v$，对三个交点横坐标求积；由交点的三次方程在 $U=(n+v)/X$ 的值恰为该点的 $U^3$，所得分子积为 $(n+v)^3$，分母同理。又 $n\pm v=a\,\Psi(W\pm Q)$ 由 $\Psi(W\pm Q)=X+((V(W)\mp v)/U(W))^p$ 及 $v^p=-v$ 得到。$z(W_F)=z(W)^{-p}$。于是准确同一源的半权为
\[
 \boxed{\quad
 \frac{F_Q(P_2)}{F_Q(P_1)}=F_Q(W)^p
       \left(\frac{\Psi(W+Q)}{\Psi(W-Q)}\right)^{(p+1)/2}.
 \quad}                                                        \tag{1382.5}
\]
这是有理身份，不在零极相遇点逐项代入。若记 $R=\Psi(W+Q)/\Psi(W-Q)$，则两平移零除子的惟一公共零是 $W=O$：若两个值同零且不经 $\Psi$ 的极，由相差 $\pm Q$ 的加法，非切线情形迫水平弦，两个点的 $U=0$；切线情形也只在 $\pm Q$ 发生。两者都有限、均零时只余 $W=O$，两简单零相消。在 $W=\pm Q$ 的 $R$ 阶分别为 $p+1,-p-1$；其余 $p-2$ 个简单零及 $p-2$ 个简单极互异。因而这个半权含真实奇次除子，不能把 $R$ 本身当一个平方或 $p$ 次幂。

令 $\beta_j$ 仍为原 $\mathcal C_{\rm rel}(F_Q\Psi^j\omega)/\omega'$。对所有 $j\ge0$ 有
\[
 \mathcal C_{\rm rel,W}
 \operatorname{Tr}_{\pi}\!\left(y^p F_Q(P_2)x^j\omega_{P_2}\right)
   =-\delta\,\operatorname{Tr}_{\pi'}\!\left(\beta_j(P_2')\right)\omega_W'.
                                                                  \tag{1382.6}
\]
确实对可分二盖的迹可由取对合及恒等的和读出，与相对 Cartier 交换；$P_2$ 因 (1382.3) 可分。先提出 $y^p$ 再用 (1382.3) 的 twist 得 $y'\omega_{P_2}'=-\delta^p\omega_W'$，且 $\delta^p=\delta$。原输入和几何相位都保留。若写 $z_+=z(P_2),z_-=z(-P_1)$，则 (1382.6) 的整个源等于
\[
 -\delta\,\Lambda^m x^j\{z_+^k+(-1)^j z_-^k\}\omega_W ,
\]
右边在 $y$ 对合下不变。搭配 $j$ 与 $j+2$ 时其中的公共乘子是确切的 $x^2=D_*A^2$。普通迹会把 $\omega_{P_2}'$ 杀掉；这里 $y^p$ 的权是读取常微分所必需的。

R1380.4 的 $\beta_1=e,\ \beta_4=4((v-V')e+\delta^2 K_4)$（$v$ 为外部标量）现在给两输入的准确输出系数
\[
 \boxed{\quad -2\delta e,\qquad
 -8\delta(ve+\delta^2K_4)-4\delta e
   \left(X'^3-3U(W')^pX'-2V(W')^p\right).\quad}                \tag{1382.7}
\]
第二式用 $\operatorname{Tr}_{\pi}V(P_2)=-(X^3-3aX-2b)$，其 twist 的坐标 $X'=\Psi(W')$。特别 $e=0$ 时第四项确为 $-8\delta^3K_4$；并未以 $\mathcal D$ 的连通性或 $A$ 的平方自由给出这个系数非零。全文为纸面证明。

来源见 [R1113](R1113-original-finite-Lame-spectrum-and-jet-boundary.md)、R1061 §19.4、[R1330](R1330-original-Fourier-complete-branch-scheme-and-Pade-gcd.md) 与 R1380 的真实三挠加法和倍二范数。
