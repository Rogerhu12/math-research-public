# R1474　三原像的真实准周期乘积、每一 p 位的二秩单位读数与唯一小跳中心

2026-11-30，Astra-serre-24b8836b-20261126，o2_gaussian_resume。**已证明（全文纸证；仅以下结构与分歧结论，未排原算术分支）。**

取 [R1472](R1472-original-divided-point-Heisenberg-and-exact-ramification-breaks.md) 的四个固定 $d=19,43,67,163$、充分大的 $p\equiv-1\bmod12$，$(-d/p)=-1$，以及同指标 $B_p(G_d)=Z^p>1$。在 $E_0:Y^2=X^3+1$ 上写 $P=(A,Y)$，$A=8,80,440,53360$ 分别对应四个 $d$，$P$ 是原 Mordell 生成元的扭像。取 $K_0=\mathbf Q(\sqrt{-3}),\ \pi=\sqrt{-3},\ k_*=K_0(\sqrt{3d})$，并取使 $[\pi]^*\omega=\pi\omega$ 的同源标记，$\omega=dX/(2Y)$。$H=\mathbf Q(A_d[2])$ 为 [R1366 §1](R1366-original-three-isogeny-preimage-units-and-elliptic-second-digit.md) 的固定 $S_3$ 域。记 $[\pi]Q_i=P,\ Q_i=(a_i,v_i)\in E_0(H)$。每个 $a_i$ 在 $H$ 的一个固定三次子域中。对每个 $p$ 位 $w$，$H_w=F=\mathbf Q_{p^2}$，剩余域 $k=\mathbf F_{p^2}$。$p$ 在 $\mathbf Q(\sqrt{3d})$ 分裂，因此 $\bar P\in E_0(\mathbf F_p)$。固定 $\pi,\sqrt{3d}$ 的一个 $p$ 进标号并将各 $w$ 相容嵌入；改变 $\sqrt{3d}$ 的符号同时反转 $P$ 与其原像。

记 $D$ 为 $\omega$ 的对偶，$W=D^{p-2}X,\ C=D^{p-1}X\in\mathbf F_p^\times,\ V=W(\bar P)$。每处以 $0,+,-$ 标记固定横坐标及两个互换横坐标。两个**指定非固定原像**的 $W(\bar Q_+),W(\bar Q_-)$ 总非零。若 $\tau_P=p^{-1}\log_{E_0}([p+1]P)\bmod p\ne0$，三个指定单位在每一个 $w$ 的对数满秩二。此时原除点及三个原像给同一局部除点域上的三维中心 Kummer 空间。在每个 $w$，它有唯一一条小跳线；其余所有非零线的中心循环跳均为 $p^3+1$。一个固定 $H$ 的虚 $p$ 单位能够将原中心在全部三个 $w$ 同时调至小跳，当且仅当 $V=0$。下面保留 $\tau_P=0$ 和 $c=1$ 的范围。

## 1　两个真正同源纤维的乘积

对 $Q_i$ 写 $h_i=2v_i/(\pi a_i)$。R1366 §1 的同源坐标给
$$
 a_i^3+3Aa_i^2+4=0,\qquad
 Y=\pi^{-3}v_i(1-8/a_i^3),\qquad
 h_i^2=A-a_i,\quad h_i^3-3Ah_i=2Y .                                      \tag{MR.1}
$$
后二式用 $1/a_i^2=-(a_i+3A)/4$ 及 $\pi^2=-3$ 消元即得。故三个 $h_i$ 正是立方 $h^3-3Ah-2Y$ 的三根。$h_i=w_i/\sqrt{3d}$，其中 $w_i$ 是 R1366 §1 固定的真实二挠横坐标的六倍；这由那里 $w_i=c_0v_i/a_i,\ c_0\pi=2\sqrt{3d}$ 得出。约化后三根仍互异，其判别式为 $-108$；各非零只需排 $p\mid 2Y$ 的固定有限例外。以下同一符号在剩余式中指约化。

在 $E_0/\mathbf F_{p^2}$ 上有两个函数恒等式
$$
 W([\pi]U)=\pi W(U)+\big(2Y(U)/(\pi X(U))\big)^p,\qquad
 W([2]U)=2W(U)+\big(3X(U)^2/(2Y(U))\big)^p .                              \tag{MR.2}
$$
第一式是 [R1445 (C2)](R1445-fixed-rational-CM-quasiperiod-slope-and-Frey-self-reciprocity.md) 的同一主部论证，此核为 $O,(0,\pm1)$。第二式的核为全部二挠，不能直接取奇次数核和：以 $H_2=3X^2/(2Y)$，则 $H_2\omega$ 在每个非零二挠处的留数为 $1/2$（$dY=3X^2\omega$），在 $O$ 为 $-3/2$。$W=u^{-p}+O(u)$ 对原不变微分的一阶参数成立。因此两侧在每点的唯一负次项吻合，包括 $O$ 处的 $(2^{-1}-2)^p$。第一式的非零核点留数为 $1/\pi$，在 $O$ 为 $-2/\pi=\pi^{-1}-\bar\pi$。相减后都是无极奇函数，因而为零。

对 $[2]U=\bar P$ 记切斜 $l=H_2(U)$。倍点公式给 $X(U)=(l^2-A)/2,\ Y(U)=l(X(U)-A)-Y$，故
$$
 l^4-6Al^2-8Yl-3A^2=0 .
$$
$\bar P$ 非零，原像不是二挠；从 $l$ 已恢复 $U$，所以四个原像给四个不同的根。分别在 (MR.2) 两个纤维相乘，并消费 [R1357 (FW.2–3)](R1357-original-fixed-complementary-weights-at-four-Mordell-points.md) 的同一原点、同一微分和 $Y=\wp'/2$，得到
$$
\begin{split}
 \pi^3\prod_i W(\bar Q_i)&=V^3-3A^pV-2Y^p=6C^2D^{p-4}X(\bar P),\\
 16\!\!\prod_{[2]U=\bar P} W(U)&=V^4-6A^pV^2-8Y^pV-3A^{2p}
                         =24C^3D^{p-5}X(\bar P).
\end{split}                                                                 \tag{MR.3}
$$
$A,Y$ 在本位均属 $\mathbf F_p$。横坐标 $a_\pm$ 非有理剩余类，$h_\pm^p=h_\mp$，$h_0\in\mathbf F_p^\times$。由 $\pi W(\bar Q_i)=V-h_i^p$，只有 $i=0$ 可能为零，并且它为零恰在 $V=h_0$。此外令 $f_2=V^2-A$, $f_3,f_4$ 为上面两首一式。$f_2=f_3=0$ 会迫 $Y^2=A^3$；$f_4\bmod f_3=-3f_2^2$，而 $f_4\bmod f_2=-8(A^2+YV)$。由于 $A\ne0,\ Y^2=A^3+1$，三式两两不能同时为零。因此 R1357 的三个低阶种子至少两个非零；这没有假定进一步施以 R1469 较高 $B$ 幂后的两个指定值非零。

## 2　同时取全部三标记的 p 对数

令 $u_i=-a_i^3/4$，原固定单位的乘积是一。写 $\lambda_i=(1+v_i)/2,\ z_i=\bar\lambda_i,\ \ell_w(u)=p^{-1}\log(u)\bmod p$，对当地单位杀 Teichmüller 部分。R1366 §§2–4 付清 $u_i=\lambda_i(1-\lambda_i)$ 是实际单位，$z_i(1-z_i)\ne0$，以及三个 $\Phi(Q_i)$ 的全部有限赋值被 $p$ 整除；$\Phi=\Psi_p/\Psi_p(2)$。同一全局标量 $b$ 满足 $[\Phi(Q_i)]=b[u_i]$，$c=-9b$；(TU.5) 的两式对每一 $i$ 成立。因为 $3\mid(p+1)$，三个 $[p+1]Q_i$ 真相等，其形式对数除 $p$ 给 $\tau=\pi^{-1}\tau_P$。依 $[p]Q_i=-Q_i+[p+1]Q_i$ 在 $-Q_i$ 展开，$\kappa_i=3\bar a_i^2/2$，即得
$$
 (c-1)(1-z_i)\ell_w(1-\lambda_i)=\kappa_i\tau,\qquad
 (c-1)z_i\ell_w(\lambda_i)=-\kappa_i\tau .
$$
只对固定标记可用 $1-\lambda_0=\sigma\lambda_0$。直接相加两条对数（先除真正的单位 $z_i,1-z_i$）得到
$$
 (1-c)\ell_w(u_i)=6\tau\,v_i/a_i=3\tau_P h_i .                            \tag{MR.4}
$$
这里 $\tau_P\in\mathbf F_p$。该式对任意 $w$ 和三条 $i$ 同时成立，并允许两边同零。若 $\tau_P\ne0$ 则 $c\ne1$，$h_0$ 是非零有理剩余类而 $h_\pm\notin\mathbf F_p$，故读数在这一**单个** $w$ 已张成 $k$。R1366 §3 的 $e_i\mapsto u_i$ 是固定有限指数的标准秩二格；排除该指数和固定根单位的素因子，得到
$$
 \mathcal O_H^\times/(\mathcal O_H^\times)^p
       \ \xrightarrow[\ \ell_w\ ]{\ \sim\ }\ k\quad\text{在每个 } w\mid p .
$$
若 $c\ne1,\ \tau_P=0$，三个 $\ell_w(u_i)$ 在每个 $w$ 全零。若 $c=1$，则 $\tau_P=0$，此式不指定单位秩。

## 3　同一个除点域上的三个中心类

取 $[p]Q=P$，令 $E=k_*(H,E_0[p]),\ L=E(Q)$。对每个 $i$ 唯一取 $[p]R_i=Q_i,\ [\pi]R_i=Q$：对任意第一个方程的解添唯一 $p$ 挠点可调第二个，因 $[\pi]$ 在 $E_0[p]$ 上可逆。该唯一性给 $R_i\in E(Q)$，反过来 $Q=[\pi]R_i$；三者完全使用同一个 $L$。在其 Kummer 空间写
$$
 \sigma_i=[\Phi(R_i)/\Phi(Q_i)],\qquad s_P=[\Phi(Q)].
$$
标准归一 $\Psi_\pi=\pi X$ 由其核除子及原点首项确定。两交换自同源的除多项式复合恒等由相同除子、相同原点首项付清，给
$\Psi_p([\pi]R_i)\Psi_\pi(R_i)^{p^2}=\Psi_\pi([p]R_i)\Psi_p(R_i)^3$。
用 R1366 §2 的 $c_p=\Psi_p(2)=\pm2^{(p^2-1)/3}3^{(p^2-1)/4}$、$\pi^2=-3$，便有 $[\pi a_i]+2[c_p]=[u_i]/3$。从而
$$
 3\sigma_i=s_P-\frac{1-c}{3}[u_i],\qquad \sum_i\sigma_i=s_P .              \tag{MR.5}
$$
$p$ 外这些类均为虚 $p$ 单位，由 R1472 §1、R1366 §2 和 (MR.5) 直接传递；在所有原 $Z$ 位也包括在内。若 $\tau_P=0$，在 $F$ 上存在所选 $[p]R_i^0=Q_i$，因为 $[p+1]Q_i$ 的形式对数属于 $p^2\mathcal O_F$，可取 $R_i^0=-Q_i$ 加一个深度一的形式点。故 $X(R_i^0)\equiv X(Q_i)\bmod p$，R1361 的 $\Phi\equiv1\bmod p$ 为多项式恒等，于是 $\Phi(R_i^0)/\Phi(Q_i)\in1+p^2\mathcal O_F$ 为 $p$ 次幂。R1457 (ET.2) 在所有其余 $p$ 除点保持该类。因此在此分支每个 $\sigma_i$ 的中心在每个 $p$ 位分裂。下节只取 $\tau_P\ne0$。

## 4　每一 p 位的唯一小跳线

在 $w$ 完备，$\widehat E/F$、$\widehat L/\widehat E$ 与 R1472 完全相同，分别是阶 $e=p^2-1$ 的全温和扩张和唯一跳一的全分歧 $p^2$ 平移扩张；所加 $H_w=F$。记 $t$ 为 $Q+P$ 的原形式参数，$v_p(t)=1/p^2$，$v_{\widehat L}(p)=p^2 e$。各 $R_i+Q_i$ 的参数是 $[\pi]^{-1}(t)$，此为整形式幂级数，首项 $\pi^{-1}t$。对 $k_i\in\mathbf F_p$ 取整数提升，构造 $\sum_i k_i\sigma_i$ 的乘积代表。由于 $\Phi$ 偶且模 $p$ 恒一，在 $-Q_i$ 先整展开、再代入同一 $t$，乘积写成 $1+p S(t)$ 且 $S(0)=0$。以原不变微分在 $t$ 盘求导，由 $D K_p=-W^p$、$W$ 为奇和同源微分尺度，得到
$$
 d\bar S(t)\ \equiv\
       \pi^{-1}\Big(\sum_i k_i W(\bar Q_i)^p\Big)\omega(t)
                     \pmod {t^p\,dt}.
$$
例如平移到 $-\bar Q_i$ 后，$-W(-\bar Q_i+[\pi]^{-1}t)^p$ 的常数为 $W(\bar Q_i)^p$，其余从 $t^p$ 开始。若和非零，实际深度为 $p^2e+e$，素于 $p$，是 Kummer 最大深度，中心扩张 $\widehat L$ 之上的唯一跳正为 $p^3+1$。若和为零，则 $t^1,\ldots,t^{p-1}$ 的系数全被 $p$ 整除，实际深度至少 $p^2e+pe$，未删掉 $t^p$ 项。这些阈值及混合特征单位过滤均取 R1472 §3 同一整数赋值。

由 (MR.2)，零条件恰为 $\sum_i k_i(V-h_i)=0$。在 $\sum k_i=0$ 平面上只有零解，因 $h_+-h_-$ 非零且反 Frobenius，$h_++h_--2h_0=-3h_0\in\mathbf F_p^\times$。故核是一条线，可唯一规范为 $\sum k_i=1$。设 $\nu=V/h_0$，则 $k_+=k_-=(1-\nu)/3,\ k_0=(1+2\nu)/3$。由 (MR.5) 它的三倍是
$$
                   s_P-\frac{(1-c)V}{3h_0}[u_0].                            \tag{MR.6}
$$
这个类仍有 R1472 的非退化 Weil 交换子：原 $s_P$ 在两个平移上的交换子为 $e_p(S,T)^{-1}$，底域单位的限制具有平凡 transgression。故该线局部非零，给全分歧 Heisenberg 群（惯性满射到全分歧平面，非退化交换子迫其包含中心）。它在 $F$ 上正规，因为 $P$ 与底单位都在 $F$，对根的温和共轭仍是 $\omega$。由 R1472 §3 的下编号制约，末跳 $s>0$ 满足 $s\equiv p+1\bmod e$；该单位深度界给 $s\le p^2+p$，而 $p\mid s$ 不可能，故 $s=p+1$。因此三个 $\sigma_i$ 已在同一 $\widehat L^\times/\widehat L^{\times p}$ 中独立，恰得结论所述两类中心跳。对某一 $\sigma_i$ 本身，$i=+,-$ 强制大跳，$i=0$ 恰在 $V=h_0$ 给小跳。若考察相对 $F$ 的 Heisenberg 全扩张，两种正上跳仍是 R1472 (HB.1) 的两行。

最后，(MR.4) 把 (MR.6) 中减去的底单位的读数准确化为 $\tau_P V\in\mathbf F_p$。在 $F$ 上，$\ell_w$ 将单位模 $p$ 次幂同构到 $k$；这由 $1+p\mathcal O_F$ 上的对数及 Teichmüller 群阶素于 $p$ 即得。所有底单位类都能由 $u_i$ 表示，且在 $\widehat L$ 仍独立，因为 (MR.5) 的差对应 $\sum k_i=0$，此平面每个非零元均已证有大跳。故对任何 $F$ 的单位 $v$，$s_P-[v]$ 的中心取小跳当且仅当 $\ell_w(v)=\tau_P V$。

若取同一个 $H$ 的虚 $p$ 单位，排除固定类数的素因子可由同一全局单位 $v$ 表示。$N_{H/\mathbf Q}v=\pm1$ 给 $\sum_{w\mid p}\mathrm{Tr}_{k/\mathbf F_p}\ell_w(v)=0$。三个位置所需的读数均是 $\tau_P V$，其对 $P$ 同时变号不变；总迹为 $6\tau_P V$。所以 $\tau_P\ne0,\ V\ne0$ 时不能将全部位置同时调至小跳。若 $V=0$，$v=1$ 即可。此全局判据针对固定域虚单位的底扭；它保留 $\tau_P,V$ 各自为零的原算术分支，也没有把较高 $B$ 导数的指定值认作这里已算的种子。
