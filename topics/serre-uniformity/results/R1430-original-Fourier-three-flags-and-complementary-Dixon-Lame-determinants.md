# R1430　原 Fourier 全幂行的三旗 Wronskian、互补 Dixon–Lamé 行与完整归一

2026-11-29。**已证明。** 取 $p=6k-1=2m+1>37$，几何底域 $K=\overline{\mathbf F}_p$。保持 R1061、R1137(T38–52)、R1407、R1428 的实际 $E:V^2=U^3+v^2,\ v^2=-108,\ Q=(0,v),\ D=d/\omega,\ \omega=dU/(2V)$，故 $DU=2V,\ DV=3U^2$。以下用原物理坐标 $\tau=\Psi/\delta,\ D\tau=1$；R1401 的 $\tau$ 与之相差非零常数，因 $U=cu,\ V=vt,\ c^3=-v^2$ 及 $G_N(0)=1$，两者同为常数乘 $utG_N(u^3)$。两种行列式使用各自的导数及坐标，各整阶权只改变常数，最后的准确归一全部用这里的物理坐标。原 $\Phi$ 为线性相对 Fourier，$\Phi(1)=1,\ \Phi^2=[-1]^*$。写 $\phi_n=\Phi(U^n)$，$0\le n\le m$。对一列函数，$\operatorname{Wr}$ 均以 $D^i$ 为第 $i$ 行，$i$ 从零开始。

## 1. 固定三次盖与两条实际 Lamé 解

取 $z=(V+v)/(V-v)$，在实际三次盖上取 $\theta^3=z,\ \eta^3=1-\theta^3$。固定 $\gamma^3=4v^2$ 和相容的根，使 $U=\gamma\theta/\eta^2$。的确 $z/(1-z)^2=U^3/(4v^2)$，由 $\eta^2=\gamma\theta/U$ 和 $\eta^3=1-z$ 随即可在 $K(E)(\theta)$ 中恢复 $\eta$。这给光滑平面 Fermat 曲线 $\theta^3+\eta^3=1$；三次 deck 为 $(\theta,\eta)\mapsto(\zeta\theta,\zeta^{-1}\eta)$，作用自由，商为 $E$。设
$$
 f_+=1/\eta,\qquad f_-=\theta/\eta,\qquad f_+f_-=U/\gamma .
$$
二者唯一的极在三个 $\eta=0$ 点，各至多一阶，这三点在 $E$ 上同映 $O$；射影无穷处两商都正则。由 $D\log\theta=-2v/U$ 与 $D\log\eta=-(V+v)/U$，有
$$
 \frac{Df_\pm}{f_\pm}=\frac{V\pm v}{U},\qquad
 (D^2-2U)f_\pm=0,\qquad
 (D^3-3UD-3V)f_\pm=\mp v f_\pm,\qquad
 \operatorname{Wr}(f_+,f_-)=-2v/\gamma .                           \tag{1}
$$
二阶式直接对对数导数求导并加平方，三阶式由 $D(2U)=4V$ 代入。这两个算子可交换：对 $D^2-2U$ 和 $D^3-3UD-3V$ 取交换子，二阶及一阶分别用 $DU=2V,\ D^2U=6U^2$ 抵消，常项用 $D^3U=12U\,DU$。这里是 Lamé 次数一在谱参数零的两条真实解。

R1428 用的两个 Miller 函数按 $K(T,\pm Q)$ 标定为
$$
 g_+=U/(V+v)^{2k},\qquad g_-=U/(V-v)^{2k}.
$$
$6k=1$ 于 $K$ 给 $D\log g_\pm=(V\pm v)/U$。故 $g_\pm/f_\pm$ 是三盖函数域的非零 $p$ 次幂；分式中全部根的选择只给非零常数。因此可在导子常数域上以 $f_\pm$ 代 $g_\pm$，但在曲线上的全局极计算必须保留 $f_\pm$ 的三个简单极。

## 2. 反对角配对下的完整互补行

写 $\mathbb L=K(E)^p,\ \mathbb K=K(E)$，$U_i=\langle1,\tau,\ldots,\tau^i\rangle_{\mathbb L}$，$U_{-1}=0$。设 $\lambda$ 为 $\tau^{p-1}$ 坐标；$\lambda(ab)$ 是非退化配对。对任一 $h$ 维子空间 $S$ 的基及其正交补的任一基，
$$
 \operatorname{Wr}(S)\ \doteq\ \operatorname{Wr}(S^\perp),           \tag{2}
$$
其中 $\doteq$ 为相差非零导子常数。证明时将标量由 $\mathbb L$ 延拓至 $\mathbb K$，用 $x=T-\tau$ 把 $\mathbb K\otimes_{\mathbb L}\mathbb K$ 写为 $\mathbb K[x]/(x^p)$，由 $T^i$ 换至 $x^i$ 的行列式为一。函数的第 $j$ 个系数是 $D^j/j!$，积的原最高坐标仍是 $x^{p-1}$ 项。配对矩阵于是为常数反对角一。两个正交子空间的互补 Plücker 坐标在一开始的 $T^i$ 坐标中相差同一个 $\mathbb L^\times$；行列式一的平移保持这个比例及配对（在 $T$ 坐标中同样只有 $i+j=p-1$ 贡献）。选 $S$ 的首 $h$ 行后，其补指标再经反序，正是 $S^\perp$ 的首 $p-h$ 行。两侧各行阶乘均非零，证得 (2)。$S^\perp=0$ 时取空行列式一。有限可分三盖上可照此延拓，原函数域与扩大的 $p$ 次常数域线性无交于原常数域（等价地 $\tau$ 在盖上仍为 $p$ 基）。

令 $\phi=\phi_m,\ Y$ 为 R1428 原 $u\mathsf P/\mathsf Q$，$S_\ell=U_\ell+Y U_{\ell-1}$，$0\le\ell\le m,\ r=m-\ell$。R1428 的 $H_\phi$、$H$、$a,b$ 给
$$
             (\phi S_\ell)^\perp=g_+U_{r-1}\oplus g_-U_{r-1}.        \tag{3}
$$
$\ell=0$ 就是其第一核。$\ell\ge1$ 时，$h,\tau h,\ldots,\tau^{\ell-1}h$ 全在 $H$，由 R1428 的完整两旗截尾得 $h\in a U_r\oplus b U_{r-1}$。额外的 $\tau^\ell h\in H_\phi$ 恰再消去 $a$ 旗最高项，因为 $\tau^ma\notin H_\phi$ 而 $\tau^{m-1}b\in H_\phi$。两旗等长即可换回 $g_\pm$。反向由同一两旗直接验证。于是 $S_\ell^\perp=\phi(\phi S_\ell)^\perp$，(1)–(3) 与 Leibniz 三角行变换给
$$
 W_\ell\doteq \phi^{2r} B_r,\qquad
 B_r=\operatorname{Wr}\big((\tau^i f_+)_{0\le i<r},
                           (\tau^i f_-)_{0\le i<r}\big),\quad B_0=1. \tag{4}
$$
等价的 Dixon 量为 $\operatorname{Wr}((\tau^i)_{i<r},(\theta\tau^i)_{i<r})/(D\theta)^r$，与 $B_r$ 的比例**准确**是前式等于 $(-2v/\gamma)^{-r}B_r$，由 $f_+^2D\theta=-2v/\gamma$ 即得。该 Dixon 量对 $\theta$ 的常系数分式线性变换不变，因为分母的一阶变换和全部 $2r$ 列的公共乘子及常系数行列式同阶抵消。

每个 $B_r$ 下降到 $E$ 且属于 $K[U]_{\le r}$。在每一点可把 $\tau$ 减局部导子常数使之正则（R1401 §3）；在三个真实极处将全列乘同一参数后整，故极阶至多 $2r$。deck 在每对 $f_\pm$ 上的乘积角色为一。反演可升为 $(\theta,\eta)\mapsto(1/\theta,-\eta/\theta)$，交换 $f_+,f_-$ 且都乘负号，$\tau,D$ 变号；交换群组的 $(-1)^{r^2}$ 与导数行的 $(-1)^{r(2r-1)}$ 抵消，两个幂旗的总号为一。因此下降后的偶函数只有 $O$ 极，给所述次数。在 $q=1+3d\le\ell$ 的 R1428 归一区间，$W_\ell/\phi^{2r}\doteq\Pi_r$，因 $\phi=c u^q Q_0(u^3)$ 且 $b_\ell-2rq=p(\ell-q)$。$\Pi_r$、$B_r$ 均非零且次数至多 $r<p$，商为 $p$ 次幂遂为真常数：有限点零极阶之差绝对值至多 $r$，无穷亦同。

两个原标记在全部另一段有准确式
$$
          \operatorname{ord}_{Q}B_{m-j}
        = \operatorname{ord}_{-Q}B_{m-j}=(j+1)(q-j),
                       \qquad 0\le j\le q.                           \tag{5}
$$
对 $j\ge1$，R1401.5 给 $\operatorname{ord}W_j=j(p-q-j-1)$，所以 (4) 给两边在模 $p$ 意义相等；对于 $j=0$ 由 $W_0=1$ 与 $\operatorname{ord}\phi=q$ 同理。$B_{m-j}$ 是非零多项式，在这两个非分歧 $U=0$ 点的零阶在 $[0,m-j]$；R1403.1 去掉非负的其余极项恰给 $(j+1)(q-j)\le m-j$（$j=0$ 原有 $q<m$）。故是整数相等，包括 $j=q$ 的两个单位。此处实际阶数随未知 $d$ 变化。

## 3. 所有原 Fourier 幂行的三旗与固定尺度

记 $j=m-n$。对 R1428 的 $C_{\phi_n}:F_*L\to L'$，源截面非零，局部阶至多 $p-1$ 故满。其相对直线评价的穿孔参数函数是 $\Phi(\phi_n)=U^n$：在 $\pm Q$ 各长 $n$，在 $O$ 补全总度 $p-1$，长 $2j$。R1407、R1428 的丛核分类及乘子像唯一性可逐块直接用，所有可能长度至多 $p-1$。$R=O$ 时，$L\otimes F^*T_O=L$ 的唯一截面取 $1$，作为截面在 $O$ 有唯一简单零，故 R1428 的同一 $\mathcal U_i$ 乘子证明也适用。于是全核一般纤维恰为
$$
 \ker\lambda(\phi_n\,\cdot)=U_{2j-1}\ \oplus\
              g_+U_{n-1}\ \oplus\ g_-U_{n-1}.                        \tag{6}
$$
该式包括 $n=0,m$ 的空旗。取此 $p-1$ 维子空间与其正交线的 (2)，得
$$
 \mathcal B_n=\operatorname{Wr}\big((\tau^i)_{0\le i<2j},
      (\tau^i f_+)_{0\le i<n},(\tau^i f_-)_{0\le i<n}\big)
             \doteq\phi_n .
$$
全列长度始终 $p-1$；在三个极点各列至多简单极（先去 $\tau$ 的局部常数），故 $\mathcal B_n$ 每点极阶至多 $p-1$。deck 两带权旗等长使其下降；射影后只有 $O$ 极。$\phi_n$ 同属 $L((p-1)O)$。因此其非零商是**几何常数**：两个函数在有限点的非负零阶皆不超过 $p-1$，在 $O$ 则都是极或非零常数值，除子之差不可能有非零 $p$ 倍。三盖上得到的 $p$ 次幂亦可在 $E$ 判定，因为拉回 étale、或因 $D$ 在 $E$ 上的核即 $K(E)^p$。特别 $B_m=\mathcal B_m$，前述 $\phi$ 和单一固定 Dixon 函数的 $m$ 阶平衡 Hankel 行列式成几何常比。

现固定比例。以 $S$ 为一般 Picard 参数，$A=-FS=(P,V_A),\ P=U(S)^p,\ V_A=-V(S)^p,\ \psi=\Psi(S)$，$K_S=K(T,S)$。它作为 $\mathcal M=\mathcal O(F^*[S]-p[O])$ 的亚纯截面的除子是 $[A]-[O]$。这条度零线束从 $E'$ 拉回，使用局部 $p$ 次帧作 $T$ 向微分。设 $\mathcal D=D_T-\psi$。在 $O$ 的参数 $t=-U/V$ 有 $D_Tt(O)=1$ 及 $U\sim t^{-2}$；$K_S$ 在平坦帧中的首部是 $\kappa t^{-1}$，其中 $\kappa\ne0$。故 $\mathcal D^iK_S$ 的首极是 $\kappa(-1)^i i!t^{-1-i}$，在其它点无极。对 $0\le i\le 2n\le p-1$ 各阶乘均为单位。这 $2n+1$ 项是 $H^0(\mathcal M((2n+1)O))$ 的基，因为极阶互异，维数由属一 Riemann–Roch 为 $2n+1$。所以
$$
 U(T)^n K_S=\sum_{i=0}^{2n} a_i\,\mathcal D^i K_S,\qquad
                        a_{2n}=1/(2n)! .                             \tag{7}
$$
由 R1137(T39) 前的原 $D_T\log K_S=h_A+\psi,\ h_A=(V(T)+V_A)/(U(T)-P)$，各 $\mathcal D^iK_S/K_S=(D_T+h_A)^i1$ 都仅依赖 $P,V_A$ 及源 $T$。在 $K(P,V_A)$ 上用这组有理函数的独立性解系数，故 $a_i\in K(P,V_A)\subset K(E_S)^p$；可在无极的一般源点取一组可逆评价，或直接扩域不改线性方程秩。最高系数由两边 $t^{-1-2n}$ 首项比较得到。对 (7) 取原相对 Cartier，$D_T^i K_S\,\omega_T$ 在 $i>0$ 时为恰当有理微分而被杀掉，$\Phi(1)=1$ 给
$$
 \phi_n(S)=\sum_{i=0}^{2n}a_i(-\psi)^i,\qquad
 D_S^{2n}\phi_n=\delta^{2n},\qquad
 \boxed{\quad \phi_n=\frac{\delta^{2n}}{D^{2n}\mathcal B_n}\,
                                     \mathcal B_n .\quad}            \tag{8}
$$
$D^{2n}\mathcal B_n$ 是真几何常数单位，由几何常比和前一准确等式得出，无需选择任一可能消失的三挠点值作除数。此归一包括 $n=m$ 的 $(p-1)!$ 与 $n=0$。由 (1)、(4)、(6)–(8)，不同的 $n$ 使用同一固定的费马三次、同一对 Lamé 解与同一原输出，$p$ 次函数带来的不定因子已消除。式 (5) 仍允许 $q\ge7$，原 $e,K_4$ 非同时零有待判定。全篇为纸证。


**root 核验。** 已回读 [R1061 §§16–18](R1061-actual-genus-two-etale-cover-and-original-three-torsion-Petri-point.md)、[R1137 §1.3、T39 与 T47–49](R1137-original-Lame-conjugation-with-complete-boundaries.md)、[R1403](R1403-original-all-pole-Wronskian-and-wrapped-jet-defect-bound.md)、[R1407](R1407-original-Cartier-kernel-Atiyah-lengths-and-etale-towers.md) 及 [R1428](R1428-original-Cartier-polynomial-flags-and-all-Wronskians-nonzero.md)。独核三次盖的实际商及根恢复、两个对数导数、Lamé 交换子和固定 Wronskian 常数；补配对中 $T^p\in\mathbb L$ 的高项不会再触及 $p-1$ 槽，平移保持反对角型和行列式一。两旗截尾给全部互补，三盖的 deck、反演和极界消去 $p$ 次函数歧义；原两端的模 $p$ 阶与 R1403 整界给准确整数。再核所有三旗的 $O$ 块、平坦线束上的完整 RR 基、系数在 $K(P,V_A)$ 的唯一下降及相对 Cartier 的线性规范，最高阶 $p-1$ 也没有零阶乘。本文完整确定整族及其尺度，仍未排 $q\ge7$，不以最高导数单位代原两个最低系数。
