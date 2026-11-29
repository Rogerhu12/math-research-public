# R1286：原 Fourier 两个 jet 的第二椭圆商、分离留数与同一二项式向量

日期：2026-11-29。**已证明。** 取 $p=6k-1=6N+5>37$、$N=k-1$、$m=3k-1$、$L=m+N+1=4N+3<p$。沿用 R1061、R1137、R1278 的 $E:V^2=U^3+v^2$、$v^2=-108$、$v^p=-v$、$Q=(0,v)$、$\omega=dU/(2V)$、$\Psi=UV S(U^3)$、$d\Psi=\delta\omega$、$a_0=S(0)=\delta/(2v^2)$。$S$ 与 $\delta$ 在 $\mathbf F_p$，$\deg S=N$。完全保留原相对 Cartier 的 base 线性、$F_Q=((V+v)/(V-v))^k$ 及原 $e,K_4$。

## 1. 原有限原函数的完整倒数式

写 $G(x)=S(-v^2x)/a_0$、$F(x)=\sqrt{1-x}\,G(x)$。R1137(T47) 给 $3xF'+F=(1-x)^{-1/2}$。置 $Y(x)=(1-x)^{m+1}G(x)$，则 $Y/F=(\sqrt{1-x})^p=1+O(x^p)$，且
$$
 3xY'+Y=(1-x)^m .
$$
因此 $Z(b)=b^L Y(1/b)=(b-1)^{m+1}b^N G(1/b)$ 为首一 $L$ 次多项式。$3L=2p-1$ 给
$$
 Z'=-b^N(b-1)^m/3,\qquad Z(1)=0.
$$
R1278 的指定 $P(V)=\tfrac13\int_{-v}^V(t+v)^m(t-v)^Ndt$ 满足
$$
 \boxed{\quad P(v(1-2b))=(2v)^L Z(b).\quad}                    \tag{1286.1}
$$
两边对 $b$ 求导一致，这里 $m+N$ 为偶数；在 $b=1$ 两边都零，且度数小于 $p$。因此没有不见于导数的 $p$ 次幂。这个 $Z$ 给 degree $L$ 的可分三点覆盖。两个有限分歧点 $0,1$ 的指数依次为 $N+1,m+1$，无穷远指数为 $L$。两有限分支值不同，因为 $Z(0)=(-1)^{m+1}[x^N]G\ne0$，$Z(1)=0$。此处 $G$ 首项单位来自原 $S$，所有指数均小于 $p$。

## 2. 同一 genus 四曲线上到同一个 E 的第二个商

用原 Dixon 笔记 (J.2–5) 的 $Y_4:y^3=c(1-\eta^6)$、$c=-4/v$。到第一份 $E$ 的 degree 六映射及真实导子是
$$
 U=4\eta^2/y^2,\qquad V=v(1+\eta^6)/(1-\eta^6),\qquad
 h=\omega|_{Y_4},\quad D=d/h,\quad D\eta=vy^2/(4\eta),\quad Dy=2\eta^4.
$$
取唯一 $\alpha\in\mathbf F_p^\times$ 使 $\alpha^3=-1/4$，置 $d=v\alpha$，则 $d^3=v^2/c$。另置
$$
 U_2=d y/\eta^2,\qquad V_2=v/\eta^3,\qquad w=V_2/v=\eta^{-3}.
$$
直接代入得 $V_2^2=U_2^3+v^2$。在几何函数域添加 $\eta$ 即恢复 $y=U_2\eta^2/d$，且三个 $(\eta,y)\mapsto(\zeta\eta,\zeta^2y)$（$\zeta^3=1$）固定 $U_2,V_2$。故它们确给 degree 三可分映射到第二份 $E_2=E$，在光滑完备模型上延拓。$DU_2=2d\eta^{-4}$、$\omega_2=dU_2/(2V_2)=\alpha\eta^{-1}h$，因而
$$
 \Psi_2=U_2V_2 S(U_2^3),\qquad d\Psi_2=\delta\omega_2
$$
为同一个原固定 primitive 的实际拉回。它和第一份 $\Psi$ 属于不同函数，以下分别保留。

在 (1286.1) 代 $b=(v-V)/(2v)=-c\eta^6/y^3$。这时 $b-1=-c/y^3$、$1/b=1-\eta^{-6}=-U_2^3/v^2$。利用 $6N=p-5$、$3L=2p-1$，得到
$$
 P(V)=\frac{8^L}{a_0 d v}\left(\frac\eta{y^2}\right)^p\Psi_2 .
$$
$U=4\eta^2/y^2$ 和 $2\cdot8^L=4^p$ 遂给出 R1061 的指定第一原函数的完整身份
$$
 \boxed{\quad H_+=P(V)/U^p=(\delta\alpha)^{-1}\eta^{-p}\Psi_2,
                 \qquad dH_+=F_Q h .\quad}                         \tag{1286.2}
$$
最后一式亦可从 $F_Q=\eta^{-(p+1)}$ 及 $d\Psi_2$ 核对。这里已逐函数确定第一式，并非只因两边微分相等而选择一个 primitive。

## 3. 两个指定值下降到第二椭圆并分离其极点

以 $w'$ 表示第二商的相对 Frobenius twist 坐标，$F_{\rm rel}^* w'=w^p$；因为 $w=V_2/v$，在原 $\mathbf F_p$ 模型坐标上 $w'=V_2'/v^p=-V_2'/v$。令 $q=2k$，并置
$$
 M(z)=\frac{4v^5z(z+1)^3}{(z-1)^5}
   S\!\left(\frac{4v^2z}{(z-1)^2}\right)^3 .
$$
第一份 $E$ 的 $V=v(w^2+1)/(w^2-1)$、$U^3=4v^2 w^2/(w^2-1)^2$，故其 $\Psi^3=M(w^2)$ 精确下降到第二商。两条原行在 $E_2$ 上为
$$
\boxed{\begin{aligned}
 C_{\rm rel}(w^{-q}\Psi_2\omega_2)&=-\alpha e\,\omega_2'/w',\\
 C_{\rm rel}(w^{-q}M(w^2)\Psi_2\omega_2)
 &=-\alpha\left\{2v e\frac{w'}{w'^2-1}
                   +\delta^2K_4\frac1{w'}\right\}\omega_2'.
\end{aligned}}                                                        \tag{1286.3}
$$
确实，原 R1061 §§19、21 给 $C_{\rm rel}(F_Q\Psi h)=e h'$ 和
$C_{\rm rel}(F_Q\Psi^4 h)=4\{(v-V')e+\delta^2K_4\}h'$。代 (1286.2)，分别对 $d(H_+\Psi)$ 和 $d(H_+\Psi^4)$ 施 Cartier。因 $d\Psi=\delta h$，得到
$$
 C_{\rm rel}(\Psi_2 h)=-\alpha e\eta' h',\quad
 C_{\rm rel}(\Psi_2\Psi^3 h)=-\alpha\eta'\{(v-V')e+\delta^2K_4\}h'.
$$
乘进去 $\eta^p$，用 $h=\alpha^{-1}\eta\omega_2$、$\eta^{p+1}=w^{-q}$、$\eta'^3=1/w'$、$h'=\alpha^{-1}\eta'\omega_2'$。第一份曲线的目标 $V'=v^p(w'^2+1)/(w'^2-1)$，故 $v-V'=2v w'^2/(w'^2-1)$。两个源均来自 $E_2$，可分拉回与相对 Cartier 相容且对有理微分单射，得 (1286.3)。

在每个 $w'=0$ 的二挠点，第二行的 $e$ 项正则，$K_4$ 项为简单极或零。在两个 $w'=\pm1$ 的三挠点，$w'^2-1=U_2'^3/v^2$ 有三阶零，所以第二行在这些点的三级极系数只来自 $e$；$K_4$ 项正则。在无穷远 $1/w'$、$w'/(w'^2-1)$ 均正则。这是原两个 jet 在第二商上的留数分离。

## 4. 同一二项式向量的对角及非对角和

取唯一 $u_*\in\mathbf F_p^\times$ 使 $u_*^3=-v^2$。在 $E_2$ 的有理二挠点 $(u_*,0)$，$w$ 为参数、$U_2=u_*(1-w^2)^{1/3}$、$\omega_2=v\,dw/(3U_2^2)$。定义
$$
 H(z)=(1-z)^{-1/3} S(-v^2(1-z)).
$$
实际第一源 $w^{-q}\Psi_2\omega_2$ 的展开为
$\{v^2/(3u_*)\} w^{1-q} H(w^2)dw$，第二源另乘 $M(w^2)$，$M$ 在 $0$ 恰一阶零。在该有理点相对 Cartier 逐项保留数；目标上 $\omega_2'= -v\,dw'/(3u_*^2)+O(w'^2)dw'$。比较 (1286.3) 的两条留数，得
$$
\boxed{\quad e=\frac{v u_*}{\alpha}[z^N]H(z),\qquad
 K_4=\frac{v u_*}{\alpha\delta^2}[z^N]H(z)M(z).\quad}              \tag{1286.4}
$$
无需在第二式添加第一端。为将核写回原 R1076 的 $\mathscr T$，由该文 $\Psi^3=-\delta^3\mathscr T(b)/(2v)$，此处 $b=1/(1-z)$，可先逐函数得 $M(z)=-\delta^3\mathscr T(1/(1-z))/(2v)$。在一份原 $E$ 上取 $z=(v-V)/(2v)$ 作分支函数。原三挠平移 $\tau_Q$ 使 $z\mapsto1/(1-z)$：由 $Q$ 的加法斜率 $(V-v)/U$ 直接算得 $V(T+Q)=v(V-3v)/(V+v)$。R1061 §11 给 $\tau_Q^*\Psi=\Psi+((V-v)/U)^p$。在 $Q$ 以 $U$ 作参数，$z$ 有三阶零、$\Psi$ 有一阶零、斜率有二阶零，故
$$
 \mathscr T(1/(1-z))-\mathscr T(z)=O(z^{(2p+2)/3}).
$$
所示整数 $(2p+2)/3>N$，所以 (1286.4) 在实际读数内可用 $M(z)=-\delta^3\mathscr T(z)/(2v)$。该替换仅用于所述截断。

最后令 $b_j=(-N)_j/(3/2)_j$、$c_i=(1/3)_i/i!=(-1)^i\binom Li$，$0\le i,j\le N$。R1137 的 $6x(1-x)G'+(2-5x)G=2$ 在 $x=1-z$ 给 $S(-v^2(1-z))=S(-v^2)\sum_{j=0}^N b_j z^j$；初值 $S(-v^2)=-\delta/(3v^2)$。递推分母 $6j+3$ 对 $1\le j\le N$ 均为单位。逐因子反序 $b_{N-i}=b_N c_i$，因为 $-N-1/2=1/3$。于是对 $0\le r\le N$，有
$$
 [z^{N-r}]H=S(-v^2)b_N\sum_{i=0}^{N-r}c_i c_{i+r}.
$$
置 $C=v u_* S(-v^2)b_N/\alpha\ne0$，得到
$$
\boxed{\begin{aligned}
 e&=C\sum_{i=0}^N\binom Li^2,\\
 K_4&=-\frac{C\delta}{2v}\sum_{r=1}^{N}[z^r]\mathscr T(z)
                         \sum_{i=0}^{N-r}c_i c_{i+r}.
\end{aligned}}                                                        \tag{1286.5}
$$
这里 $\mathscr T(0)=0$、$[z]\mathscr T=1$；第一式给同一个明确向量的平方和，第二式保留所有不同位移及其权。它们不由有限域正性得非同时零。

旧 genus 四 Raynaud 笔记 (G4.8–12) 已有第一椭圆商和第一阶交叉读数，(G4.49) 在另一商的 $114$ 项反序使用 $G$；R1076 已定标 $\mathscr T$ 及原双障碍。此处 (1286.1–5) 使用 R1278 实际 Fourier 原函数在第二个 degree 三椭圆商上的无补偿式，把原第四端与第一端的极点分开，并给两者共同的二项式向量。全文为纸面证明。
