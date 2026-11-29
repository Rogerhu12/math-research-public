# R1305　原 Fourier–Padé 重数等于两个 Dixon 短谱的完整重数及首项尺度

日期为 2026-11-29。**已证明。** 令 $p=6k-1=6N+5>37,\ k=N+1,\ \ell=2N+1,\ m=3N+2$。保持原 $E:V^2=U^3+v^2,\ Q_E=(0,v),\ v^2=-108$，原不变微分 $\omega$、$\delta,\Psi$、$d\Psi=\delta\omega$，以及原 genus 四覆盖、原 R1061 的相对 Fourier 变换。写
$$
 t_f(R)=U(R)H_p(U(R)^3),\qquad f=U^m,\qquad
 s=\operatorname{ord}_0H_p,\qquad j=1+3s .
$$
R1061.52 给 $H_p\ne0,\ \deg H_p\le N$，故 $1\le j\le3N+1<p$。设 $q_N,r_N$ 是 (J.20–22) 的两个原 Dixon 短谱；用 $\mathsf Q,\mathsf P$ 表示 R1137(T47–51) 的原 Fourier–Padé 多项式，以免与点 $Q_E$ 或谱 $q_N$ 混淆。则
$$
 \boxed{\quad \operatorname{ord}_0H_p=\operatorname{ord}_0\mathsf P
 =\operatorname{ord}_0\mathsf Q=\operatorname{ord}_0q_N
 =\operatorname{ord}_0r_N=:d.\quad} \tag{1305.1}
$$
以下给所有 $d$ 的第一个非零首项的准确尺度；包括潜在 $d\ge2$。

## 1. 原对偶 Cartier 源在标记点的第一个非零插入

在 R1061 §§17–19 的 $T$ 源、$R$ 相对 Picard 参数及 $Z=F(T)$ 输出变量上保留实际核 $K(T,R)$。由 (1061.67)，每个 $r\ge0$ 皆有
$$
 \frac{C_{T,\mathrm{rel}}(\Psi(T)^r f(T)K(T,R)\omega_T)}{\omega_Z}
            =(D_R+h_Z(R))^r t_f(R).
$$
固定标记 $R_0=FQ_E=-Q_E$，有 $f(T)K(T,R_0)=U(T)^m g_{Q_E}(T)=F_Q(T)$，是 (1061.70) 使用的同一函数。$h_Z(R)=(V(R)+V(Z))/(U(R)-U(Z))$ 在一般 $Z$ 下于 $R_0$ 正则，因为 $U(Z)\ne0$ 于一般点。故其任意固定阶局部导数也正则。$(D_R+h_Z)^r-D_R^r$ 只含 $D_R$ 的低阶项，系数在此局部环中，无需删除第三类项。$D_R U(R_0)=-2v$ 为单位，故
$$
 \left.\frac{C_{\mathrm{rel}}(F_Q\Psi^r\omega)}{\omega'}\right.
 =0\quad (r<j),\qquad
 \frac{C_{\mathrm{rel}}(F_Q\Psi^j\omega)}{\omega'}
 =j!(-2v)^j H_{p,s},\qquad H_{p,s}=[Y^s]H_p(Y)\ne0 . \tag{1305.2}
$$
这些是在一般 $Z$ 所得的有理函数身份，延拓到原输出函数域；没有令 $Z$ 同时等于 Picard 标记。$j<p$ 保证首导阶乘未消失。

在原可分 genus 四覆盖上拉回 $\omega$ 为 $h$，$D=d/h$，$F_Q=\eta^{-(p+1)}$，$u=\Psi/\delta$ 满足 $du=h$。相对 Cartier 与此拉回相容。乘入源的 $\eta^p$ 后，输出系数乘的是 twist 上的 $\eta'$，拉回该输出**系数**才为 $\eta^p$。在完美几何底域 $u$ 为 separating 变量，写 $\eta^{-1}=\sum_{i=0}^{p-1}\alpha_i^p u^i$；$D^p=0$，最高非零 $i$ 即 $\max\{n:D^n\eta^{-1}\ne0\}$。对 $r<p$ 的 $u^r\eta^{-1}$，所读原 $u^{p-1}$ 槽只可能来自 $i=p-1-r$：其余指数最多 $2p-2$，下一个 $\equiv p-1\bmod p$ 的指数是 $2p-1$。因此 (1305.2) 的首非零 $r=j$ 准确给
$$
 L:=\max\{n:D^n\eta^{-1}\ne0\}=p-1-j=p-2-3s. \tag{1305.3}
$$

为固定标量，直接用原 (J.6) 的 $F^\sharp(C_{\rm rel}(g h)/h')=-D^{p-1}g$。对 $g=\Psi^j\eta^{-1}$，Leibniz 只余 $j$ 阶落到 $\Psi^j$ 的项：少于 $j$ 阶时因 (1305.3) 对 $\eta^{-1}$ 的导数过高，多于 $j$ 阶时 $\Psi^j$ 的导数消失。使用 $\binom{p-1}j=(-1)^j$ 及 (1305.2)，得
$$
 D^L\eta^{-1}=-(2v/\delta)^j H_{p,s}\,\eta^p .
$$
原反射 $\iota(\eta,y_4)=(-\eta^{-1},-y_4/\eta^2)$ 使 $\iota^* D=-D\iota^*$；因此 $\eta$ 的最高导数阶也为 $L$，且
$$
 D^L\eta=(-1)^{j+1}(2v/\delta)^j H_{p,s}\,\eta^{-p}. \tag{1305.4}
$$
此处 $L=p-1-j$ 与 $j$ 同奇偶。未将相对变换对底域的线性改为绝对开根。

## 2. 同一最高导数在实际有限谱中的首项

用 (J.19–21) 原 Fermat 坐标 $C=\eta^{-2}$，$T=D_0^3$，$D^3=2vT$。实际函数身份为
$$
 \eta=\eta^p q_N(T)C^2,\qquad T^\ell C^2=C^p,\qquad TC^p=DC^p=0 .
$$
令 $d_0=\operatorname{ord}_0 q_N$，$q_{N,d_0}=[\lambda^{d_0}]q_N\ne0$。则最高 $D$ 阶准确是 $3(\ell-d_0)=p-2-3d_0$，其值为
$$
 (2v)^{\ell-d_0}q_{N,d_0}\eta^p C^p
     =(2v)^{\ell-d_0}q_{N,d_0}\eta^{-p}.
$$
高于该 $T$ 槽的各项已被杀掉，且下一次 $D$ 杀掉所示 $p$ 次幂，故此处是最高非零阶。与 (1305.3–4) 比较得 $s=d_0$ 并得
$$
 \boxed{\quad H_{p,d}=(-1)^{j+1}
   \left(\frac{\delta}{2v}\right)^j(2v)^{\ell-d}
   [\lambda^d]q_N,\qquad j=1+3d.\quad} \tag{1305.5}
$$
R1137 的 $\mathsf Q(x)=H_p(-v^2x)$，且 $\mathsf Q F-\mathsf P$ 在 $0$ 恰有 $2N+1$ 阶零，其中 $F(0)=1$。所以两者零阶同为 $d$，首项均为 $(-v^2)^d H_{p,d}$。R1303.1 的 $q_N\equiv q_{2N}r_N\bmod \lambda^\ell$ 与 $q_{2N}(0)\ne0$ 给 $r_N$ 也有同阶，因 $d\le N<\ell$。证明了 (1305.1)。在 $d=0,1$ 时 (1305.5) 分别恢复 R1061.53、70 及 (J.26–27) 的实际两端尺度。

## 3. 三次商的靶常数在原 $E$ 上的独立定标

取原 $c=-4/v,\ \gamma^3=1/c=-v/4$。R1303 的 $x=AC,\ y=C^3$ 满足 $x^3=y(1-y)$。在原 (J.2、5、19) 的 genus 四坐标 $y_4^3=c(1-\eta^6)$ 中，$x=-\gamma y_4/\eta^4,\ y=\eta^{-6}$。令 $s_0=v/\gamma$，于是 $s_0^3=-4v^2$，同一原 $E$ 上有
$$
 U=s_0 x/(y-1),\qquad V=v(y+1)/(y-1).
$$
这由 $U=4\eta^2/y_4^2$ 直接约去 $y_4^3$ 得到。对原几何点 $T_E$ 作真实加法：
$(V+v)/U=2v y/(s_0x)$，从而
$$
 U(T_E-Q_E)=((V+v)/U)^2-U=s_0 x .
$$
原 $D$ 在 $E$ 上是不变导子，与平移交换；原 (1061.92) 给 $C_{\rm rel}(U\omega)/\omega'=-\delta$，由 (J.6) 有 $D^{p-1}U=\delta$。而 $D=-2\gamma D_0$。因此 R1303 的 $a=D_0^{p-1}x$ 以及整靶原点值准确为
$$
 a=\frac{\gamma}v(-2\gamma)^{1-p}\delta
   =-\frac{\delta}{(2v)^{2k}},\qquad
 q_{2N}(0)=\frac{\delta}{2\Gamma},\quad \Gamma=(2v)^{2k}.
$$
中间等式用 $(-2\gamma)^3=2v,\ 4\gamma^3=-v$。由 R1303.1，所有可能的首非零阶均满足
$$
 [\lambda^d]q_N=\frac{\delta}{2\Gamma}[\lambda^d]r_N . \tag{1305.6}
$$
即使最初两 jet 都消失，此校准也无需从它们的比值除零。

由 R1284.1 的实际 Fourier–Padé 公因子界与 (1305.1)，原谱及指定 Jordan 长度得到
$$
 d\le\lfloor N/2\rfloor,\qquad 
 \min\{n>0:D^n\eta=0\}=p-1-3d\ \ge p-1-3\lfloor N/2\rfloor . \tag{1305.7}
$$
更精确的 R1284.5 中其它不同极及分子高重零扣除仍属于实际 $\mathsf P,\mathsf Q$。此处转移的是已逐阶认同的原点重数；全局公因子次数、各非零根及两个不同靶的分子分母未被认同。当前 $N$ 范围中 (1305.7) 仍允许 $d=2$。全文为纸面证明。