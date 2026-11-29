# R1380　原三挠交叉、相邻单极多项式及物理倍二范数的全部有限分歧

2026-11-29。会话 Astra-serre-24b8836b-20261126；o1_theta_resume。**已证明。** 保持 R1376 的 $p=6k-1=6N+5>37,\ M=2k-1,\ L=4k-1=2M+1,\ m=3k-1$。固定原 $E:V^2=U^3+v^2,\ v^2=-108,\ v^p=-v,\ Q=(0,v)$、$\omega=dU/(2V)$、$D=d/\omega$。原 $\Psi=UVS(U^3)$ 只有 $O$ 处一个 $p$ 阶极，首项 $(-U/V)^{-p}$，$D\Psi=\delta\in\mathbf F_p^\times$、$a_0=S(0)=\delta/(2v^2)$、$\deg S=N$、首系数 $-1$。本文的 $q,F$ 不指 Dixon 谱 $q_N$ 或 Fourier–Padé 分子。在同一固定微分下，原首、第四端可读成次数相邻的奇、偶多项式；偶式的全部有限临界点由原 $\Psi$ 的实际倍二范数刻画。Cartier 对外部常数取相对线性。

## 1. 互补角色的第三、六次插入

回到 R1376 §3 的 $y^3=(-4/v)(1-\eta^6)$、$h=4\eta\,d\eta/(vy^2)$；原 $E$ 商的 $U=4\eta^2/y^2,\ V=v(1+\eta^6)/(1-\eta^6)$。在互补曲线 $E_\beta$ 置
\[
 Y=(v_b+1)/2=(\eta^3+1)/(\eta^3-1),\qquad
 u=u_b=-v y(Y-1)/12,\quad u^3=Y(Y-1),\quad
 \omega_\beta=dY/u^2=(v/2)\eta h .
\]
两张椭圆投影不同。令
\[
 H=Y+Y^{-1}=-2V/v,\quad r=H^2-4,\quad
 C(H)=H S(v^2r/4),\quad
 \gamma=\operatorname{lc}(C)^3=16/v^4,\quad
 q(H)=r C^3-\gamma H^p,\quad \kappa=-v^5/32 .
\]
由 $U^3=v^2r/4$、$\Psi=-v U C/2$ 得
\[
 \Psi^3=\kappa(q+\gamma H^p),\qquad
 3r C'+2H C=8a_0,\qquad q'=8a_0 C^2.                      \tag{1380.1}
\]
中式直接微分 $\Psi=-vUC/2$，用 $DU=2V,\ DH=-6U^2/v$、$a_0=\delta/(2v^2)$。最高项 $\gamma=-(v^2/4)^{3N}=16/v^4$ 因 $6N=p-5,v^{p-1}=-1$。$C$ 奇、次数 $M$，$C(\pm2)=\pm2a_0$，其余零全单，因零处 $3r C'=8a_0$。$r C^3$ 的 $p$ 次首项被准确扣掉，低于 $p$ 后由导数得到 $q$ 奇、次数恰 $L$，且 $q(\pm2)=\mp2\gamma$。

对 $\deg P\le 2L$ 定义
\[
 {\cal N}(P)=[Y^{p-1}]\,[Y(Y-1)]^M P(Y+Y^{-1}),\qquad b=u(1-Y^{-1}).
\]
有 $\omega_\beta=u^{-p}[Y(Y-1)]^M dY$ 因 $p-2=3M$。所取 Laurent 式的幂在 $[-p,2p-2]$，Cartier 只读 $-1,p-1$。其 $i,p-2-i$ 两系数相反，由 $3M=p-2$、$M$ 奇及 $Y\mapsto1/Y$ 得。因此
\[
 {\cal C}(P(H)\omega_\beta)={\cal N}(P)b'\omega_\beta',\qquad
 {\cal C}(\omega_\beta)=0.                                      \tag{1380.2}
\]
撇为 twist，$b'=u'(1-1/Y')$；末个零亦由 $2M<p-1$。

写 $\beta_j={\cal C}(F_Q\Psi^j h)/h'$，$F_Q=\eta^{-(p+1)}$。由 $\eta^{-1}=\eta^p F_Q$ 及 R1376 的真实反射 $(\eta,y)\mapsto(\eta^{-1},-y/\eta^2)$，$h,\Psi$ 反号，得到
\[
 \frac{{\cal C}(\Psi^j\omega_\beta)}{\omega_\beta'}
   =(-1)^{j+1}\eta'^{-2}\beta_j(U',-V').                       \tag{1380.3}
\]
此式使用 $v/v^p=-1$，且 $U'\eta'^{-2}=4/y'^2=-3 b'$，$V'=vH'/2$（后者是 $-v^p H'/2$）。

在 R1305 §1 的核中用一般目标 $(U_Z,V_Z)$；在 $R=-Q$ 取值前保留弦项 $c=(V_R+V_Z)/(U_R-U_Z)$。令 $s_i=(D_R+c)^i1$，则 $s_2=2U_R+U_Z=:A$，由 $s_{i+1}=D_Rs_i+c s_i$ 先后得
\[
 s_3=4V_R+cA,\quad s_4=12U_R^2+A^2+8V_Rc,\quad
 s_5=48U_RV_R+16AV_R+(36U_R^2+A^2)c .
\]
第一式也可直接对弦求导。故在 $R=-Q$，$s_2=U_Z,\ s_3=-3v-V_Z,\ s_5=(-15v-V_Z)U_Z$。原 $t=t_{U^m}$ 在此处的 $D_R^i t$ 对 $i=0,2,3,5,6$ 均零：$UH_p(U^3)$ 的三次角色在固定点 $-Q$ 仅容 $i=1\bmod3$。一、四阶是 $e,16ve+4\delta^2K_4$（R1061 §19.4、R1348 §5）。由 $\beta_j=\sum_i\binom ji s_{j-i}D_R^i t$，先在一般 $Z$，再作有理延拓，得到
\[
 \begin{split}
 \beta_2&=2(v-V_Z)e/U_Z,\quad \beta_3=3U_Ze,\\
 \beta_4&=4((v-V_Z)e+\delta^2K_4),\\
 \beta_6&=U_Z((150v-6V_Z)e+60\delta^2K_4).
 \end{split}                                                       \tag{1380.4}
\]
于是 $\mathcal C(\Psi^3\omega_\beta)/\omega_\beta'=-9e b'$，$\mathcal C(\Psi^6\omega_\beta)/\omega_\beta'=b'(450ve+9vH'e+180\delta^2K_4)$。在 (1380.1) 的平方中，$2\gamma H^p q$ 搬到 twist 后提供全部 $9v H'e$，因 $\kappa\gamma=-v/2$。比较得
\[
 \kappa{\cal N}(q)=-9e,\qquad
 \kappa^2 {\cal N}(q^2)=450ve+180\delta^2K_4.                   \tag{1380.5}
\]

## 2. 三挠加法给同一微分上的交叉和超出极阶一阶的接触

原 $\Psi(P+T)=\Psi(P)+\Psi(T)+s(P,T)^p$，$s(P,T)=(V(P)-V(T))/(U(P)-U(T))$。可固定一般 $T$ 看 $P$：两边有相同微分，极仅可能在 $O,-T$，最高阶 $p$。以 $-U/V$ 为参数，在 $O$ 的斜率首项 $-(-U/V)^{-1}$，消去全负项（微分正则）；剩下是仅在 $-T$ 处可能有至多一阶极的函数的 $p$ 次幂，必为常数。在 $O$ 取有限常项（斜率无常项）得零。这与 R1359.6、R1361 §3 的群律规范一致。

在 $P\mapsto P+Q$ 下，$V\mapsto v(V-3v)/(V+v)$，故令
\[
 \sigma(H)=-2(H+6)/(H-2),\quad \sigma^2(H)=2(H-6)/(H+2),\qquad q_i=q(\sigma^i H).
\]
置 $X=\Psi(P),\ l_\pm=((V\mp v)/U)^p$。$\Psi(\pm Q)=0$，相应输入是 $X+l_\pm$。由 $(V\mp v)^3/U^3=(V\mp v)^2/(V\pm v)$，通分给
$l_+^3/\kappa-\gamma((\sigma H)^p-H^p)=-4\gamma$、
$l_-^3/\kappa-\gamma((\sigma^2 H)^p-H^p)=4\gamma$。例如 $(H+2)^2/(H-2)+\sigma H=H+4$。于是
\[
 q_1-q_0+4\gamma=3X l_+(X+l_+)/\kappa,\qquad
 q_2-q_0-4\gamma=3X l_-(X+l_-)/\kappa,\qquad l_+l_-=U^p.       \tag{1380.6}
\]
若原两个读数同时为零，R1305.1–4 给 $\mathcal C(X^j\omega_\beta)=0$ 于 $0\le j\le6$，二项展开即给 $\mathcal C(q_i q_j\omega_\beta)=0$ 对全部 $i,j$。这里同一个微分保持在源上；真实群律允许共同极化。

令下标模三。在 $q_i$ 的惟一极（依次为 $\infty,2,-2$），有
\[
 \operatorname{ord}(q_{i+1}-q_{i+2}-4\gamma)=L+1.               \tag{1380.7}
\]
例如 $H=2$ 的原点 $P=-Q$，$U$ 为参数、$H-2$ 有三阶；$(V+v)/U=U^2/(V-v)$ 有二阶，而 $X$ 有一阶。由 (1380.6) 第二式的乘积，$q_2-q_0-4\gamma$ 的 $U$ 阶恰 $2p+2$，即 $H-2$ 的 $4k=L+1$ 阶。另两点循 $\sigma$ 轮换。

## 3. 消去两个极后的原偶输入及全部尺度

置
\[
 F=q_0(q_1+q_2)-q_1q_2+4\gamma(q_1-q_2).
\]
在 $2$ 处可能有极的因子 $q_1(q_0-q_2+4\gamma)$ 有一阶零，另项 $q_2(q_0-4\gamma)$ 正则且值 $-12\gamma^2$；在 $-2$ 同理。反射 $H\mapsto-H$ 使 $q_0\mapsto-q_0,\ q_1\mapsto-q_2$，故 $F$ 偶。在无穷，$q_1+q_2=-32 q'(2)/H+O(H^{-2})$，因 $\sigma H=-2-16/(H-2),\ \sigma^2 H=2-16/(H+2)$、$q'(\pm2)=32a_0^3$。从而 $F$ 是确切 $L-1=2M$ 次多项式，$F(\pm2)=-12\gamma^2$。

相乘 (1380.6) 得到
\[
 \kappa^2(F+16\gamma^2-q_0^2)
 =-9U^pX^2\{X^2+2(V/U)^pX+U^p\}.                              \tag{1380.8}
\]
取 Cartier 时，(1380.3–4) 给右边去掉负号的三个输入输出之和为 $9b'(18ve+12\delta^2K_4)\omega_\beta'$。具体 $U'{\cal C}(X^4\omega_\beta)/\omega_\beta'=12b'((v+V')e+\delta^2K_4)$、$2V'{\cal C}(X^3\omega_\beta)/\omega_\beta'=-18V'e b'$、$U'^2{\cal C}(X^2\omega_\beta)/\omega_\beta'=6b'(v+V')e$。这使 $V'$ 项全部相消。连同 (1380.5) 即
\[
 \boxed{\quad \kappa{\cal N}(q)=-9e,\qquad
        \kappa^2{\cal N}(F)=72(4ve+\delta^2K_4).\quad}            \tag{1380.9}
\]
没有假定 $e=0$ 来删一次、二次、三次或四次源。

## 4. 偶输入的导数是物理倍二范数，两组有限临界点互斥

在 (1380.8) 写 $q_0=(X^3+V^p)/\kappa$，因 $\kappa\gamma H^p=-V^p$，得
\[
 \kappa^2(F+16\gamma^2)
 =X^6-9U^pX^4-16V^pX^3-9U^{2p}X^2+V^{2p}.
\]
由 $dX/dH=-\delta v/(6U^2)$ 与 $X=-vUC/2$，
\[
 F'(H)=\frac{\delta v^2 C(H)}{2\kappa^2 U}\Lambda,\qquad
 \Lambda=X^4-6U^pX^2-8V^pX-3U^{2p}.
\]
若 $[2]T=P$，令 $s$ 为 $T$ 处倍点切线斜率。在一般 $P$，$U_T=(s^2-U)/2,\ V_T=s(U_T-U)-V,\ 2sV_T=3U_T^2$ 给
$s^4-6Us^2-8Vs-3U^2=0$。反过来，给定一般 $P$ 及 $s$，上述两个显式公式唯一恢复 $T$。$[2]$ 可分，故一般 $P$ 有四个不同几何半点；恢复公式于是证明其四个斜率亦互异。原加法式专化到切线给 $\Psi(P)-s^p=2\Psi(T)$，所以作为 $P$ 的函数
\[
 \boxed{\quad \Lambda=16\,\operatorname{Norm}_{[2]}(\Psi)(P),\qquad
 F'(H)=\frac{8\delta v^2}{\kappa^2}\,
 C(H)\frac{\operatorname{Norm}_{[2]}(\Psi)(P)}{U(P)} .\quad}   \tag{1380.10}
\]

$\Psi$ 的全部有限零均简单，因为 $d\Psi=\delta\omega$ 处处无零；这些零包括三个非零二挠及 $\pm Q$。若一个非无穷点 $P$ 的两个不同半点 $T_1,T_2$ 都是其零，则两半点的差是非零二挠 $B$，$\Psi(B)=0$。在 $P\ne O$ 时 $T_1$ 不是二挠，$U(T_1)\ne U(B)$。对 $T_1+B$ 的加法迫弦水平，故 $V(T_1)=0$，矛盾。因而范数在 $P\ne O$ 的每个零简单，此处用 $[2]$ 处处 étale。若同时 $\Psi(P)=\Psi(T)=0,\ [2]T=P\ne O$，倍点切线必水平，迫 $U(T)=0$，即 $T=\pm Q,\ P=\mp Q$。在 $\pm Q$ 范数的一个简单零恰被 $U$ 的简单零消去。非零二挠 $P$ 满足 $\Psi(P)=0,U(P)\ne0$，故范数均非零；其中 $H=0$ 的临界点只来自 $C$。在 $O$ 上的原四半点为 $O$ 与三个非零二挠，所以范数阶 $-p+3$，除 $U$ 后阶 $-p+5=-3(M-1)$。这说明 $\operatorname{Norm}_{[2]}\Psi/U$ 的惟一极在 $O$，恰配 $H$ 的三阶极；它由 (1380.10) 下降到 $H$ 线。有限 $H\ne\pm2$ 时 $H:E\to\mathbf P^1$ 为 étale，因 $DH=-6U^2/v$。在 $C$ 的根上 $U$ 非零、$\Psi=0$，上述互斥性给范数单位。故 $F'/C$ 是次数 $M-1$ 的多项式，零全单，并与 $C$ 互素，在 $H=\pm2$ 也为单位。于是 $q$ 在 $C$ 的 $M$ 个根分歧指数均为三，而 $F$ 在同一组根及另 $M-1$ 个倍二像的不同 $H$ 值均只有分歧指数二。两式没有其它有限分歧；无穷处分歧指数依次 $L,L-1$，均小于 $p$。

还有一条确定值和一阶导数的插值。$C(\alpha)=0$ 时 $U$ 为局部单位，由 (1380.6) 的两式各含 $X=-vUC/2$，故 (1380.8) 及 $q+\gamma H^p=rC^3$ 给
\[
             F+16\gamma^2\equiv\gamma^2 H^{2p}\pmod{C^2}.       \tag{1380.11}
\]
其最高项已经由 §3 准确锁定。R1313 给实际多项式投影及其六权；本篇以固定微分上的真实三挠交叉消去两个极，将相邻偶输入的导数送到物理椭圆的完整倍二范数，并以 (1380.9) 校准原两个读数。两组简单临界轨与相邻次数尚未证明这两个指定读数不同时为零。全文为纸面证明。

原来源为 [R1305](R1305-original-all-order-Fourier-Pade-Dixon-defect-and-first-coefficient.md)、[R1315](R1315-original-three-isogeny-Frobenius-correction-full-fourth-row-and-modular-slope.md)、[R1348](R1348-original-fixed-cover-second-Picard-primitive-and-fourth-reader.md)、[R1376](R1376-original-Beta-common-quartic-cover-and-elliptic-doubling.md)。
