# R1323　原移动分支 Fourier 核的双参数闭方程、真实终止与末系数

2026-11-29。**已证明。** 保持 R1061 和 R1322 的同一 $E:V^2=U^3+v^2,\ p=6k-1,\ m=3k-1,\ N=k-1$。$R$ 为实际相对 Picard 参数，$T$ 为源点，$Z=FT$ 为相对 Cartier 目标，$\mu$ 为真实分支函数 $U-\mu$ 的外部标量。这里 $\Phi$ 仍是原 $t_f=\mathscr T_F(f)$ 的线性相对延拓，外部 $\mu$ 不取 $p$ 次根。定义
$
 G(\mu,R)=\Phi((U-\mu)^m)(R),\quad
 P=U(R)^p,\quad V_a=-V(R)^p,\quad \psi=\Psi(R).
$$
取 $\partial=\partial_\mu$，设
$$
 \mathcal M=4(\mu^3+v^2)\partial^3+24\mu^2\partial^2+25\mu\partial+2 .
$$
则整族满足不含任何额外未知源的方程
$$
 \boxed{\quad
 (P-\mu)\mathcal M G+
     \{2\psi V_a-(P-\mu)(P+\psi^2)\}\partial G+\psi^2 G=0.
 \quad} \tag{1323.1}
$$
这个 $\mu$ 并非把短谱变量改名；$G(0,R)$ 是目标 $\Phi(U^m)(R)$，而每个 $\mu$ 系数对应一个实际合法输入。下文从同一 Miller 核支付 (1323.1)，再推出原标记全部有限递推、已定终止余项及 Legendre 零参数层。

## 1. 完整两次分部与额外源的消去

写 $f=(U(T)-\mu)^m,\ K=K(T,R)$，$D=d/\omega_T$。有 $Df=-2V\partial f$，且
$$
 D^2f=\mathcal L f,\qquad
 \mathcal L=4(\mu^3+v^2)\partial^2+12\mu^2\partial+3\mu .
$$
确实 $D^2 f=4(U^3+v^2)\partial^2 f-6U^2\partial f$。展开 $U=\mu+(U-\mu)$，用 $(U-\mu)\partial^j f=-(m-j+1)\partial^{j-1}f$（$j=1,2$）；最后 $(U-\mu)f$ 的系数 $2m(2m+1)=0$，余项即所示。记 $\langle b\rangle=C_{T,\mathrm{rel}}(bK\omega_T)/\omega_Z$，即使 $b$ 超过原 Fourier 输入极界，也只取该完整有理 Cartier，不假它是原 Fourier 标量。置
$$
 B=\langle Df\rangle,\quad S=\langle(U-\mu)f\rangle,\quad L=\langle Vf\rangle .
$$
于是 $B=-2\partial L,\ \partial S=-(m+1)G=-G/2$。

原 R1061.65 给 $D\log K=H+\psi,\ H=(V(T)+V_a)/(U(T)-P)$；Riccati 式为 $DH+H^2=2U(T)+P$。Cartier 杀恰当微分，故
$$
 \langle fH\rangle=-B-\psi G,\qquad
 \mathcal L G=2\mu G+2S+(P-\psi^2)G-2\psi B .
$$
第二式由两次分部 $\langle D^2f\rangle=C(fD^2K\omega_T)/\omega_Z$，保留 $U(T)f$ 超原界的完整贡献。对 $\mu$ 求导，用 $\partial S=-G/2$ 后为
$$
 \mathcal M G-(P-\psi^2)\partial G=-2\psi\,\partial B . \tag{1323.2}
$$

还须以同一个核消去 $\partial B$。由 $D((U-\mu)f)=Vf$ 及 $(U-\mu)H=V+V_a+(P-\mu)H$，一次分部给
$$
 2L=-V_a G+(P-\mu)(B+\psi G)-\psi S .
$$
再次对 $\mu$ 求导，使用 $2\partial L=-B$，得
$$
 (P-\mu)\partial B=
       \{V_a-(P-\mu)\psi\}\partial G+\frac{\psi}{2}G . \tag{1323.3}
$$
联立 (1323.2–3) 正给 (1323.1)，没有在 $\mu=P$ 处取消一个未证单位。恒等式先在一般 $T,R$ 的函数域成立；最后 $G$ 对 $\mu$ 为多项式，故全多项式成立。在对角线的确有 $2V_a\,\partial G(P,R)+\psi G(P,R)=0$，由 (1323.1) 先对一般 $R$ 取消 $\psi$，再作函数域延拓。

## 2. 原两条移动分支行的一般解

令 $R_0=-Q$、$T_\mu=G(\mu,R_0)$、$E_\mu=(D_RG)(\mu,R_0)$。此时 $P=0,V_a=-v,\psi=0,\ D_RP=D_RV_a=0,\ D_R\psi=\delta$。因此
$$
 \mathcal M T_\mu=0,\qquad
 \mathcal M E_\mu=-2\delta v\,\frac{\partial T_\mu}{\mu}. \tag{1323.4}
$$
第二式的右边是多项式。R1322.5、8 已实际给 $T_\mu\in\mu^2\,\overline{\mathbf F}_p[\mu^3]$，其 $\mu^2$ 系数为 $d_0/(4v^2)$；$E_\mu\in\overline{\mathbf F}_p[\mu^3],\ E_0=e$。$\mathcal M$ 在 $\mu^j$ 上的两项为
$$
 4v^2j(j-1)(j-2)\mu^{j-3}+(j+2)(2j+1)^2\mu^j .
$$
所以 $T_\mu$ 的相邻非零槽在 $j=3i+2$ 时比值为
$-(i+5/6)^2/(v^2(i+1)(i+5/3))$，整行准确为
$$
 \boxed{\quad
 T_\mu=\frac{d_0}{4v^2}\mu^2
   \sum_{i=0}^{N}
     \frac{(5/6)_i^2}{(5/3)_i\,i!}
              (-\mu^3/v^2)^i .
 \quad} \tag{1323.5}
$$
$5/6=-N\bmod p$ 在下一层终止；$(5/3)_i$ 在所用段无零因子，因 $3j+5<p$ 对 $0\le j<N$ 成立。$E_\mu$ 的同余类由 (1323.4) 在每个下一项只除 $4v^2(3i+3)(3i+2)(3i+1)$，到所需次数 $\le m$ 都是单位，故由单个 $e$ 和上述已知 $T_\mu$ 完全确定。在常项即 $24v^2[\mu^3]E_\mu+2e=-\delta d_0/v$，与 R1322.8 的独立原列校准一致。

## 3. 保持原序的有限递推

在原 $R_0$ 处取 $\tau=\Psi(R)/\delta$ 作局部参数；这是 $D_R\tau=1$ 的真实参数，仅在 $<p$ 的 Taylor 次数中可逐阶用带阶乘导数。$U(R_0)=0$，故 $P=0\bmod\tau^p$；$V_a=-v\bmod\tau^p$。所以 (1323.1) 在原局部环模 $\tau^p$ 给
$$
 \mu\mathcal M G+(2v\psi-\mu\psi^2)\partial G-\psi^2G=0,\qquad \psi=\delta\tau.
$$
写 $G=\sum_{n=0}^{m}c_n\mu^n$。有 $c_n=(-1)^n\binom mn\Phi(U^{m-n})(R)$，故
$c_m=(-1)^m\Phi(1)=(-1)^m$ 是实际整源的常数，$c_0=\Phi(U^m)$。设范围外的 $c$ 为零，则
$$
 \boxed{\quad 4v^2n(n+2)c_{n+2}+2v\psi c_{n+1}
              -\psi^2c_n+(2n-1)^2 c_{n-1}=0,\quad 0\le n\le m .
 \quad} \tag{1323.6}
$$
比较 $\mu^n$ 时共因子为 $n+1$，在此皆为单位；最高 $\mu^{m+1}$ 方程的 $(2m+1)^2$ 原本即零。$n=0$ 特别是 $\psi(2v c_1-\psi c_0)=0\bmod\tau^p$，不能在这个有幂零元的环内直接除 $\psi$ 后保持原模数。

取 $\psi$ 为独立多项式变量，定义 $d_{-2}=d_{-1}=0,\ d_0^{\rm rev}=1$。本节以下的 $d_i^{\rm rev}$ 专指下面的反序多项式，区别于源的 normal 单位 $d_0$。对 $0\le i<m$ 递推
$$
 4(i+1)^2 d_{i+1}^{\rm rev}
   =\psi^2 d_i^{\rm rev}-2v\psi d_{i-1}^{\rm rev}
     -4v^2(i+1/2)(i-3/2)d_{i-2}^{\rm rev}.
 \tag{1323.7}
$$
由 (1323.6) 的 $n=m-i\ge1$，对此范围有
$d_i^{\rm rev}(\delta\tau)=(-1)^m c_{m-i}\bmod\tau^p$，直至 $i=m$。每步的分母均非零。归纳得每个 $d_i^{\rm rev}$ 的 $\psi$ 次数恰 $2i$，首系数 $1/(4^i(i!)^2)$，所有指数均 $\equiv 2i\bmod3$。令 $L_m=1/(4^m(m!)^2)=(-1)^{m+1}$，末式用 Wilson。$n=0$ 现在给完整多项式恒等
$$
 \boxed{\quad \psi d_m^{\rm rev}-2v d_{m-1}^{\rm rev}=L_m\psi^p.\quad} \tag{1323.8}
$$
左边次数 $p$、指数均 $\equiv2\bmod3$，且 (1323.6) 只先给它在 $\psi=0$ 至少 $p-1$ 阶零。因 $p-1\equiv1\bmod3$，这一层确实不存在，剩余最高项即显示值。没有从原局部模数外推未知项。

## 4. 准确的二阶多项式方程

置 $\mathscr D(z,\psi)=\sum_{i=0}^{m} d_i^{\rm rev}(\psi) z^i$。则在整个多项式环中
$$
 \boxed{\quad
 4\partial_z\!\left(z(1+v^2z^3)\partial_z\mathscr D\right)
 +(5v^2z^2+2v\psi z-\psi^2)\mathscr D
       = L_m\psi^p z^m(2v z-\psi).
 \quad} \tag{1323.9}
$$
每个内部 $z^i$ 系数是 (1323.7)；$z^m$ 系数为 $-\psi(\psi d_m^{\rm rev}-2v d_{m-1}^{\rm rev})$，$z^{m+1}$ 系数为 $2v(\psi d_m^{\rm rev}-2v d_{m-1}^{\rm rev})$。$z^{m+2}$ 的 $(2m+1)(2m+5)$ 因子為零。故 (1323.8) 恰给所写的完整末端余项。

在 $\psi=0$，仅 $3\mid i$ 的项保留，(1323.7) 的相邻比直接给
$$
 \mathscr D(z,0)=
 \sum_{j=0}^{N}\frac{(1/6)_j(5/6)_j}{(j!)^2}(-v^2 z^3)^j
 =P_N(1+2v^2z^3),
$$
其中 $P_N$ 是 $P_N(1)=1$ 的 Legendre 多项式，因 $\{1/6,5/6\}=\{N+1,-N\}$ 于底域。真正原两 jet 位于同一个最高 $z^m$ 系数 $d_m^{\rm rev}(\psi)$。由 (1323.6–7)、$D_R=\partial_\tau$ 及 R1061.74，
$$
 [\psi]d_m^{\rm rev}=(-1)^m e/\delta,\qquad
 [\psi^4]d_m^{\rm rev}
     =(-1)^m(16ve+4\delta^2 K_4)/(24\delta^4).
$$
这些系数及其单位判据不以 $d_{m-1}^{\rm rev}$ 或 Legendre 多项式的非零首项替代。(1323.9) 给同一物理列的精确二阶方程及纯 $p$ 次末端余项，尚未证明两个指定谱系数不能同零。全篇为纸面证明。
