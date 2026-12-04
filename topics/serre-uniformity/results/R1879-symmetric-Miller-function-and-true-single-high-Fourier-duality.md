# R1879：原标记的对称Miller函数、共同插值与有限Fourier互反

2026-12-04，Astra-serre-c6b3cebf-20261204。沿 [R1874](R1874-original-single-high-cross-and-geometric-Hasse-residues.md)，仍按各自的 $(d,c)=(19,3),(43,9),(67,21),(163,231)$ 保持 $B_p(G_d)=Z^p>1$、真实有向平方、惰性和原整数提升。这里的局部恒等只用原剩余标记；不改原深槽。记 $\pi$ 为 $E_0:y^2=x^3+1$ 的 $p$ 次 Frobenius，$p\equiv11\bmod12$，$\pi^2=[-p]$，$\pi^\vee=-\pi$，$n=p+1$。$D=d/\omega$，$W=D^{p-2}x,\ DW=-B\ne0$。$M_A$ 在 $A\in E_0(\mathbf F_p)-\{O\}$ 时以 $n([-A]-[O])$ 为除子，在 $O$ 首项 $r^{-n}$ 系数一。取 $Q=(a,y_Q),\ a=c^2-1,\ T=(-1,0),\ R=Q+T$。$R\ne O,T$；实际各 $Q$ 与参考也都不是二挠。$k(P,w)=(y(P)-y(w))/(x(P)-x(w))$，$k_0=k(Q,T),\ v_R=W(R)=W(Q)+k_0$。

## 1. 同一双有理函数

存在 $\mathbf F_p$ 上对称的双有理函数 $\mathscr M(P,w)$，其在 $w$ 方向的泛纤维除子为
$$
       \pi_w^*[-P]+[-\pi P]-n[O]                              \tag{1}
$$
且在 $w=O$ 首项 $r^{-n}$ 的系数为一。确两项零除子的次数和为 $n$；与 $n[O]$ 的差在 $\operatorname{Pic}^0$ 中等于 $-\pi^\vee P-\pi P=0$。在 $\mathbf F_p(E_0)$ 上用有理原点和此规范化得到唯一函数。总空间上两个水平零除子为 $P+\pi w=O,\ \pi P+w=O$。由于在 $P\ne O,\ w=O$ 的邻域二图都不交 $w=O$，规范化为一排除了 $P\ne O$ 处的垂直分量。沿另一泛纤维按次数，尚余的 $P=O$ 分量系数只能为 $-n$。总除子对称，交换变量的比是常数；选一个对角上不在零极的几何点定出常数一。当 $P=A\in E_0(\mathbf F_p)-\{O\}$，即为上面的 $M_A(w)$。并有
$$
 \mathscr M(P,w)\mathscr M(-P,w)
       =(x(P)-x(w)^p)(x(P)^p-x(w)) .                          \tag{2}
$$
二式全除子和在 $w=O$ 的单位首系数相等。

在泛纤维的完美闭包按 $w$ 作 Cartier。对数导数 $D_w\log\mathscr M$ 的两非零留数与 $k(\pi P,w)$ 完全相同，另一 $p$ 重零上其对数导数正则，故其差为常数。$D^{p-1}k(\pi P,w)=-k(\pi P,w)^p-W(\pi P)$、$W(\pi P)=W(P)^p$，而对数微分 Cartier 固定；可得真常数 $W(P)$。由对称性
$$
 D_w\log\mathscr M=k(\pi P,w)+W(P),\qquad
 D_P\log\mathscr M=k(\pi w,P)+W(w).                           \tag{3}
$$
双混合导数为 $-B$。此外
$$
 \begin{aligned}
 D_w^{p-1}\mathscr M &=x(P)-x(w)^p,\\
 B D_w^{p-2}\mathscr M
        &=(x(w)^p-x(P))W(w)+y(w)^p+y(P).                     \tag{4}
 \end{aligned}
$$
第一式来自 $\mathcal C(\mathscr M\omega)/\omega$ 在 $O$ 只有双极且首系数一，在 $-\pi^{-1}P$ 消失，实际就是 $x(w)-x(\pi^{-1}P)$。第二式两边导数已相等。$D^{p-2}\mathscr M$ 在 $O$ 极阶至多 $2p-1$；取余差的 $p$ 次根在 $L(3O)$ 用 $r^{-3p},r^{-2p}$ 两主部锁 $y,x$ 系数，在 $-\pi^{-1}P$ 的剩余值锁常数。$W=r^{-p}-Br+O(r^{5p})$。虽证明可先到完美闭包，(4) 两个显式右边均在原系数域。

## 2. 标记两轴的完整有限 Fourier 互反

写
$$
 F(r)=M_Q(T+r)/c^2=M_R(r)/M_T(r),\qquad
 G(r)=M_T(Q+r)/c^2=M_R(r)/M_Q(r).                             \tag{5}
$$
两等式可直接核除子和在 $r=O$ 的首系数，使用 $M_Q(T)=M_T(Q)=c^2$。$M_T=(x+1)^{n/2}$，所以在整个 $r^p=0$ 盘 $G(r)=C(Q+r)/c$；其有向根是原输入。

对 $0\le k<p$，定义
$$
 U_k(r)=(D_P^k\mathscr M)(R,r)/M_R(r).
$$
由 (3) 的 $D_P(k(\pi P,r)+W(P))=-B$ 得
$$
       D_r U_k=-kB U_{k-1},\qquad U_0=1.
$$
$k>0$ 时 $U_k(O)=0$，因归一化的 $O$ 首系数与 $P$ 无关。$D_P^k\mathscr M$ 在 $r=-\pi P$ 至少仍有一个零：定义这一图的局部参数只通过 $\pi P$ 依赖 $P$。专化到 $P=R$ 后，$U_k$ 因此只在 $-R$ 有至多 $p$ 阶极。逐次积分到次数 $p-1$ 得 $U_k(r)\equiv(-Br)^k\bmod r^p$；这些 $U_k$ 给 $L(p[-R])$ 的一组基。

对任一 $A\in E_0(\mathbf F_p)$ 且 $A\ne O$，在泛 $P,r$ 处有
$$
 \frac{\mathscr M(P,r)}{M_A(r)}
       =\frac{\mathscr M(P-A,A+r)}{M_A(P-A)} .
$$
右边由 (1) 有同一 $r$ 除子；在 $r=O$ 规范化同为一，由 $\mathscr M(P-A,A)=M_A(P-A)$。结合 (4) 及 $(p-1)!=-1$，
$$
 [r^{p-1}]\frac{\mathscr M(P,r)}{M_A(r)}
       =\frac{x(A)-x(P-A)}{M_A(P-A)} .                         \tag{6}
$$
在 $A=T$ 时，以 $x(P+T)+1=3/(x(P)+1)$ 及 $(3/p)=1$ 化右边为 $-(x(P)+1)^{(p-1)/2}$。其在 $P=R+u,\ u^p=0$ 的整段值为 $-G(u)$。确 $C(R+u)C(Q+u)=\pm\sqrt3$，$C(R)\in\mathbf F_p^\times$；故
$C(R+u)^{p-1}=C(R)^p/C(R+u)=C(Q+u)/c$。

对 (6) 在 $P=R$ 施 $D_P^k$，左端正是 $[r^{p-1}] F U_k$，因此
$$
 \boxed{\ [r^{p-1-k}]F=-(-B)^{-k}k![u^k]G,\qquad
          [r^{p-1-k}]G=B^{-k}k![u^k]F,\quad 0\le k<p .\ }       \tag{7}
$$
第二式由第一式换指标及 $(p-1-k)!k!=(-1)^{k+1}$ 得到。等价地令 $\mathcal F f(u)=[r^{p-1}]\exp(-Bur) f(r)$，指数在 $u^p=r^p=0$ 盘按 $k!$ 截断，则 $\mathcal F F=-G,\ \mathcal F G=F(-u)$。也能直接从 (3) 在两非极点 $(Q,T)$ 得双盘式
$$
 \mathscr M(Q+u,T+t)/c^2=G(u)F(t)\exp(-But).
$$
因其两方向对数导数分别为 $k(T,Q+u)-Bt$ 与 $k(Q,T+t)+W(Q)-Bu$，且两轴真值为 $G,F$。Miller 核的混合对数导数为 $-B$。原 Kronecker 核在特征零的混合对数导数为 $-x(R+u+t)$；在整个 $u^p=t^p=0$ 双盘对约化的核实际求混合对数导数，则为 $-x(R+u+t)+B(u^{p-1}+t^{p-1})$。确两指标均小于 $p-1$ 时直接约化；对任一单位 $K$，截盘上 $[t^{p-1}](\partial_tK/K)=([t^0]\partial_tK/K)^p$，其 $u$ 导数为零，交换 $u,t$ 同理。另一方面 $[t^{p-1}]x(R+u+t)=[u^{p-1}]x(R+u+t)=B$，因 $\nabla_{p-1}x=B$ 全域。故所列两个纯端点恰补齐，(7) 仍仅用于两轴及其 Fourier 读数。

## 3. 同一插值函数及其全微分

唯一 $Z_R\in L(p[-R])$ 在 $O$ 的 $r^p$ 截断等于 $\zeta(R+r)-\zeta(R)$ 的整化低窗，此窗也等于R1874 $J(r)+k(R,r)$，$J=-BK/H$。存在唯一性由上一节 $U_k$ 基。单看 Riemann--Roch 也可证：两边维数 $p$，评价映射的核非零将要求 $p([-R]-[O])$ 主，但 $[-p]R=R\ne O$。有精确全域恒等式
$$
              DZ_R+x(R+r)
                 =B\,\frac{x(r)-x(R)}{M_R(r)}.                 \tag{8}
$$
左端只有 $-R$ 处至多 $p$ 极，因 $Z_R$ 的最高 $p$ 极求导消失；它在 $O$ 消失至至少 $p-1$，首槽为 $B$，因 $\mathcal C(x(R+r)\omega)=B\omega$。右边有相同的局部首槽，其除子为 $(p-1)[O]+[R]-p[-R]$。相减若非零须 $p([-R]-[O])$ 主，排除。故 (8) 包括全部有理常项。在R1874的四个真实式中可将同一个 $S$ 同时改为 $Z_R$；平方行的导数校正再乘 $F$ 或 $G$ 后，分别恰为 $B(x-x(R))/M_T$ 和 $B(x-x(R))/M_Q$。

写 $\Lambda_R=-(W(R+r)-W(R))/B \equiv r\bmod r^p$，则原 $m_{1,p-2},m_{2,p-1}$ 分别为 $c$ 或 $c/2$ 倍的
$$
 [r^{p-1}]F\Lambda_R(Z_R+k_0),\qquad
 [r^{p-1}]F\{(Z_R+k_0)^2+a-x(R+r)\}.
$$
转置原两行把 $F,k_0,a$ 依次换成 $G,v_R,-1$。所有被取系数的函数现至多只在共同的 $-R$ 及各自的 $-T$ 或 $-Q$ 有极，校正无需引入新的 Hasse 外点。若用 (7) 在每个底函数项上做 Fourier 转换，$Z_R,\Lambda_R,x(R+r)$ 仍是与之相乘的原因子，须一道转换或明确支付其卷积。单凭 (7) 既不强迫完整交叉积为零，也未证明它在任何原 $c$ 上必不为零。
