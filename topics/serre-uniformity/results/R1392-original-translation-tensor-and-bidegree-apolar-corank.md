# R1392　原三挠 Miller 函数的全平移张量与一条光滑 (2,2) 曲线上的精确 apolar 余秩

2026-11-29，Astra-serre-24b8836b-20261126，o1_theta_resume。**已证明的是精确等价与余秩公式；核维上界及原两 jet 非零仍 OPEN。** 设 $p=6k-1=6N+5>37,\ m=(p-1)/2,\ k=N+1$，底域 $K=\overline{\mathbf F}_p$。取原
$$
 E:V^2=U^3+v^2,\quad v^2=-108,\quad Q=(0,v),\quad
 \omega=dU/(2V),\quad D=d/\omega,\quad D\Psi=\delta\in\mathbf F_p^\times .
$$
沿 [R1305](R1305-original-all-order-Fourier-Pade-Dixon-defect-and-first-coefficient.md)，令 $d$ 为原 $\mathsf Q,\mathsf P,q_N,r_N$ 的共同原点重数，$j=1+3d,\ L=p-1-j=p-2-3d$。这里沿 [R1382](R1382-original-off-diagonal-zeta-cover-and-marked-weighted-trace.md) 使用真实 $F_Q=z^k,\ z=(V+v)/(V-v)$。本文取 **任意椭圆平移参数** $T$，用同一三挠函数实现一张度数 $2p$ 的交替张量。其秩与余秩分别严格为
$$
 2p-2-6d,\qquad 2+6d.                                                   \tag{1392.1}
$$
以下给出完全不需要先求 $F_Q,\Psi$ 的系数矩阵。排除原两 jet 同零等价于该矩阵的核维不超过八。

## 1. 两个二次函数及整个平移恒等式

令 $a=(V-v)/U,\ b=(V+v)/U$，则 $ab=U,\ ab(b-a)=2v,\ z=b/a$。$a$ 的极除子为 $O+(-Q)$，在 $Q$ 二阶零；$b$ 的极除子为 $O+Q$，在 $-Q$ 二阶零。这由 $U^3=(V-v)(V+v)$ 及 $U,V$ 在 $O$ 的阶直接得出。因此 $(a,b)$ 给 $E\to\mathbf P^1\times\mathbf P^1$，以 $(s:u),(r:w)$ 作齐次坐标，$a=u/s,\ b=w/r$，其像满足
$$
 J=su w^2-u^2rw-2v s^2r^2=0 .                                       \tag{1392.2}
$$
在仿射环 $ab(b-a)=2v$ 上可用 $U=ab,\ 2V=ab(a+b)$ 反解，两条曲线在稠密开集互逆。边界上 $J$ 没有坐标直线因子；故整条 $(2,2)$ 除子就是此不可约闭像，生成理想为 $(J)$。它的算术亏格为 $(2-1)(2-1)=1$，归一化 $E$ 的亏格也是一，故闭像光滑且映射是同构。

取一般 $P,T$，记过它们和 $-(P+T)$ 的直线 $V=\ell U+n$。三个交点上 $V+v$ 的积为 $(n+v)^3$，$V-v$ 的积为 $(n-v)^3$：把 $V=\ell U+n$ 代进三次方程，再在 $U=-(n\pm v)/\ell$ 求值即得。又 $z(-S)=z(S)^{-1}$，而 $n-v,\ n+v$ 之比正是 $(a(P)-a(T))/(b(P)-b(T))$，因为两个分子分别是 $U(P)U(T)(a(T)-a(P)),\ U(P)U(T)(b(T)-b(P))$，公共分母是 $U(P)-U(T)$。从而
$$
 z(P+T)=z(P)z(T)
 \left(\frac{a(P)-a(T)}{b(P)-b(T)}\right)^3 .
$$
这是两变量函数域恒等式，因而也给切线及相遇位置的唯一有理延拓。由于 $3k=m+1,\ p-(m+1)=m$，得到**带原标度**的两种表示
$$
 \mathcal K(P,T)=F_Q(P)F_Q(T)(a(P)-a(T))^{m+1}(b(P)-b(T))^m
                =(b(P)-b(T))^p F_Q(P+T).                              \tag{1392.3}
$$
第一种表示在两轴的极界均为 $pO+pQ$：裸乘积的极界为 $pO+(m+1)(-Q)+mQ$，而 $\operatorname{div}F_Q=(m+1)((-Q)-Q)$。因此 $\mathcal K\in H\otimes H$，$H=L(pO+pQ)$；两轴交换使它取负。上述乘 $F_Q$ 分别是裸线束截面空间到 $H$ 的同构。

## 2. 两条真实长度 $p$ 的导数链与张量的精确秩

不变导数 $D$ 保持 $H$。在 $O,Q$ 用局部参数 $t$，$D$ 是单位乘 $\partial_t$；允许的 $t^{-p}$ 首项求导消失，余下各项导后极阶至多 $p$。其它点保持正则。亏格一的 Riemann–Roch 给 $\dim H=2p$。在 $K(E)$ 中 $u_0=\Psi/\delta$ 是 separating 变量，$Du_0=1$，$1,u_0,\ldots,u_0^{p-1}$ 是 $K(E)^p$ 基。因此 $D^p=0$ 且 $\ker D=K(E)^p$。限制到 $H$，其核为 $L(O+Q)^p=\langle 1,b^p\rangle_K$，因为 $K$ 完美、$b$ 有恰这两处简单极，而 $L(O+Q)$ 维二。故 $H$ 的幂零 Jordan 链恰两条，长度至多 $p$，总维 $2p$ 迫两条长度均为 $p$。特别 $\dim\ker(D^s|_H)=2s$，$0\le s\le p$。

这里原输入的最高导数有**常数**尺度，而不仅是某个函数的 $p$ 次幂。在 R1305 §1 的属四原盖上取 $h=\eta^{-1},\,h^{p+1}=F_Q$，取相同拉回导数 $D$。该篇 (1305.3–4) 已证明
$$
 D^L h=-(2v/\delta)^j H_{p,d}\,h^{-p},\qquad D^{L+1}h=0,\qquad
 H_{p,d}=[Y^d]H_p(Y)\ne0 .
$$
于是乘 $h^p$ 后，原 $E$ 上严格有
$$
 D^L F_Q=c,\quad D^{L+1}F_Q=0,\qquad c=-(2v/\delta)^jH_{p,d}\in K^\times. \tag{1392.4}
$$
椭圆不变导数与平移交换，而 (1392.3) 右边的首因子在两变量求导时都消失于导数，故
$$
 D_P\mathcal K=D_T\mathcal K,\quad
 D_P^{L+1}\mathcal K=0,\quad
 D_P^L\mathcal K=c(b(P)^p-b(T)^p).                                  \tag{1392.5}
$$
将 $\mathcal K$ 看作由第二轴收缩的 $\mathcal K^\#:H^*\to H$，记其像 $M_0$。第一式给 $D M_0\subset M_0$：把导数移到第二轴相当于预合成对偶泛函与 $D$。第二式给 $M_0\subset\ker D^{L+1}$。第三式的张量是底链上 $c(b^p\otimes 1-1\otimes b^p)$，故 $D^L M_0=\ker D|_H$。从 $M_0$ 取两原像 $v_1,v_2$，使 $D^L v_i$ 是底层基。$D^t v_i,\ 0\le t\le L,\ 1\le i\le2$ 全线性无关：若有非零关系，取非零系数的最小 $t$，再施 $D^{L-t}$ 就与底层两向量无关矛盾。于是 $M_0$ 至少 $2(L+1)$ 维，已等于其所在的 $\ker D^{L+1}$ 的维数，得 (1392.1)。

## 3. 一条三项式的实际有限 apolar 矩阵

写 $A=m+1,\ B=m$，以 $W_{a,b}=H^0(\mathbf P^1\times\mathbf P^1,\mathcal O(a,b))$ 表示齐次二元双式空间，$W=W_{A,B}, W'=W_{A-2,B-2}$。式 (1392.2) 的限制给满射
$$
 \rho: W\longrightarrow H^0(E,\mathcal O(A,B)|_E),
 \qquad \ker\rho=I=J W' .
$$
因为 $H^1(\mathbf P^1\times\mathbf P^1,\mathcal O(A-2,B-2))=0$。目标维 $2A+2B=2p$。在两轴再乘 $F_Q$ 按 §1 与 $H$ 同一。

在 $\operatorname{Sym}^n$ 的 $e_i=s^{n-i}u^i$ 基上取 apolar 配对
$$
 [e_i,e_j]_n={(-1)^i\over\binom ni}\,{\bf1}_{i+j=n}.
$$
对第二对变量同样取之，两配对作张量积 $B_W$，并在 $W'$ 上取相应 $B_{W'}$。全部单变量次数小于 $p$，所以分母全为单位，两个配对均非退化。$W$ 的逆配对张量准确是
$(u(P)s(T)-s(P)u(T))^A(w(P)r(T)-r(P)w(T))^B$，这是上述矩阵反对角逆逐项展开。限制到 $E\times E$ 后正是 (1392.3) 的裸张量。

所以其限制收缩映射是 $\rho\,B_W^{-1}\rho^\vee$。$\rho^\vee$ 将有限维目标的对偶认同为 $I$ 的零化子；由非退化性，$B_W^{-1}$ 将零化子同构到 $I^\perp$。最后 $\rho$ 在 $I^\perp$ 的核正是 $I\cap I^\perp$。因此此方阵的余秩等于 $\dim(I\cap I^\perp)$。乘法 $M_J:W'\to W$ 单射，其像为 $I$；取对上述两个配对的伴随 $M_J^\dagger:W\to W'$，有 $\ker M_J^\dagger=I^\perp$。故 $\dim(I\cap I^\perp)=\dim\ker(M_J^\dagger M_J)$。

明确写出该算子。以 $e_i$ 的配对逐单项核，乘二元式 $d(s,u)$ 的二阶伴随是 $d(\partial_u,-\partial_s)/(A(A-1))$；在 $r,w$ 上用 $(\partial_w,-\partial_r)/(B(B-1))$ 的相应二阶归一。于是固定的三项微分算子
$$
 \mathcal D_J=-\partial_s\partial_u\partial_r^2
            +\partial_s^2\partial_r\partial_w
            -2v\partial_u^2\partial_w^2
$$
满足 $\mathcal D_J=A(A-1)B(B-1) M_J^\dagger$，标量在此素域为单位。综上得
$$
 \boxed{\ \dim_K\ker\!\left[
 W'\longrightarrow W',\quad f\longmapsto\mathcal D_J(J f)\right]=2+6d.\ } \tag{1392.6}
$$
例如把 $P=Jf$ 在仿射单项式 $a^i b^j$ 上的系数写为 $\binom Ai\binom Bj c_{ij}$，则 $\mathcal D_J P=0$ 是整矩形上的准确三项式
$$
 c_{i,j+1}-c_{i+1,j}-2v c_{i+2,j+2}=0,\qquad
 0\le i\le A-2,\quad 0\le j\le B-2 .
$$
仍须保 $P$ 可被整个 $J$ 整除的约束。原 $e\ne0$、$e=0,\ K_4\ne0$、$e=K_4=0$ 三种情形，分别给 (1392.6) 的核维为二、八、至少十四。本文把实际门落在同一明确三项式的核维；是否总不超过八仍未证明。全文为纸面推导。
