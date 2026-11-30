# R1545　原第四读数的 Lamé 临界除子、全标记 Cauchy 变换与两平方

2026-11-30。Astra-serre-24b8836b-20261126；o1_theta_resume / root。**已证明：同一 Lamé 导数的真实临界除子、两指定平方的共同权，以及保留额外标记的完整 P3 变换；原排零仍开放。**

设 $p=6k-1\equiv11\bmod12,\ p>37,\ N=k-1,\ a=2k,\ n=a-1,\ m=3k-1$。以下在剩余域有 $a=1/3,\ m=-1/2$。R1544 的 $\Pi$ 是 $W=\mathbf F_p[y]_{\le N}$ 上对 $\mu(f)=\int_0^1 f(y)dy$ 的普通正交投影。写 $T=\Pi y^n,\ S=\Pi y^a,\ L=\mathsf P_N(1-2y),\ U=TL,\ V=SU$。原标记曲线则写 $V_E^2=U_E^3+v^2,\ v^2=-108,\ B=(1+V_E/v)/2,\ X=1-B,\ Z=BX$，$D_E=d/(dU_E/(2V_E))$。$P(B)$ 是 R1486 首一 Hasse Jacobi，$A_1=P(1)=-P(0)$，$P(1-B)=-P(B)$。原 $f_1=U_EP/(\gamma A_1)$，其中 $\gamma^3=-4v^2$。本篇求得同时承载两个指定读数的另一个真实除子，并将完整原 P3 连同其额外标记送到该除子。

## 一、相邻两个投影给出 Lamé 导数的全部根

$T^{-1}S$ 是对 $y^n dy$ 而言的乘 $y$ 到 $W$ 的正交压缩：对任意 $f,g\in W$，$\mu(y^n f T^{-1}Sg)=\mu(y^{n+1}fg)$。该配对的 Gram 是 R1544 的可逆 $H_n$。设
$$
 J_k(y)=\frac{y^{1-a}}{(a)_k}\partial_y^k[y^{a+k-1}(1-y)^k]
       ={}_2F_1(-k,a+k;a;y).
$$
它零端值一，次数 $k$ 且首系数非零。分部 $k$ 次表明它对此权与 $W$ 正交；相应积分次数至多 $n+k+N=4k-2<p-1$。因此 $T^{-1}S$ 就是乘 $y$ 后对 $J_k$ 取余，特征多项式是 $J_k$ 的首一化。R1478 的 $Q(y)={}_2F_1(-N,-m;a+1;y)$ 为同样规范的 $y^a$ 权次数 $N$ 多项式。写 $g=y^{a+k-1}(1-y)^{k-1}$，则 $\partial^{k-1}g=(a+1)_N y^a Q$。用 $\partial^k[(1-y)g]=(1-y)\partial^k g-k\partial^{k-1}g$ 给
$$
 aJ_k=[a-(a+k)y]Q+y(1-y)Q'.
$$
代实际 $y=1-1/B,\ P=A_1 B^N Q(y)$，由 $-n=2a,\ 4k-1=-a$ 在剩余域，得到整式
$$
 \boxed{\quad H(B)=A_1B^k J_k(1-1/B)
       =(2B-1)P(B)-3ZP'(B)=\frac{D_E(U_EP)}{2v},\qquad H'=-P/12 .\quad} \tag{1}
$$
其中 $D_E U_E=2V_E,\ D_E B=3U_E^2/(2v),\ U_E^3=-4v^2Z$。末式从 R1275.3 的 $D_E^2(U_EP)=-U_E^2P/4$ 得，因 $2vD_EH=3U_E^2 H'$。故这 $k$ 个节点就是原 $Df_1$ 的 $B$ 坐标。$H$ 为偶反射，首系数 $2+3N=m$，$H(0)=-P(0),H(1)=P(1)$。在 $P$ 的每根 $\beta$，$H(\beta)=-3K_\beta$，$K_\beta=\beta(1-\beta)P'(\beta)\ne0$；故 $H$ 与 $BXP$ 互素，由 $H'=-P/12$ 知其根全单，且中央 $B=1/2$ 不在其中。每个 $H$ 根在原 $E$ 上升为三个不同点，因为 $U_E^3=-4v^2Z\ne0$。总零阶 $3k=m+1$ 与 $Df_1$ 在 $O$ 的极阶相合。这里只取几何分裂域，不需 $H$ 的根都在 $\mathbf F_{p^2}$。

为给这两个互素多项式的真实互逆尺度，取 R1495.9 的有界 $R_c$、$I_0=(a-1)!a!/(2a)!$。将其 $[Z\partial_B-a(1-2B)](R_c/P)=P^{-2}-aI_0$ 清母，完整得到
$$
1=aI_0 P^2+ZP R_c'+aH R_c .                         \tag{2}
$$
因而在 $H$ 的根 $h$ 有 $P(h)^{-1}=aI_0P(h)+h(1-h)R_c'(h)$，在 $P$ 的根有 $aH(\beta)R_c(\beta)=1$。这是原有界源的多项式归一。

## 二、同一临界除子上，第四行及其 Padé 伴随行共用权

$\lambda_\zeta=J_k(1)^2/[\zeta(1-\zeta)J'_k(\zeta)^2]$ 是 $k$ 点、$y^n dy$ 的精确求积权，精度 $2k-1$。为核常数，Rodrigues 分部给 $\int y^n J_k^2=J_k(1)^2/(n+2k+1)$，其中 $J_k(1)=(-1)^k k!/(a)_k=m/A_1$（后者也由 (1) 的最高项）。对 $G=J_k/(y-\zeta)$ 分部 $\partial_y[y^{n+1}(1-y)J_k^2/(y-\zeta)]$，用 $\int y^n J_k G=0$、$yG-J_k$ 和 $yJ'_k-kJ_k$ 均为低次数，得 $\zeta(1-\zeta)\int y^n G^2=J_k(1)^2$。又 $G^2-J'_k(\zeta)G$ 是 $J_k$ 乘低次式。将一般被积式除 $J_k$ 后做 Lagrange 插值即为所述。最高原函数次数至多 $n+2k+1=4k<p$。

每个 $\zeta=1-1/h,\ H(h)=0$ 由 (1) 满足
$$
 \lambda_\zeta\,\zeta
   =144m^2 h^{a-3}/P(h)^2=36h^{a-3}/P(h)^2.                       \tag{3}
$$
当 $e=0$，原 $U,V$ 均次数 $\le N-1$（R1544.3），置 $\widehat U(B)=B^{N-1}U(1-1/B)$，$\widehat V$ 同样定义。由 $V=\Pi y^aU$ 的投影以及 (3) 有
$$
 \begin{split}
 \mu(V^2)&=\mu(y^{n+1}UV)
   =36\sum_{H(h)=0}\frac{h\,\widehat U(h)\widehat V(h)}{P(h)^2},\\
 \mu(y^aV^2)&=36\sum_{H(h)=0}\frac{h\,\widehat V(h)^2}{P(h)^2}.
 \end{split}                                                       \tag{4}
$$
被积的 $yUV,\ yV^2$ 次数至多 $2N-1$。第一式乘 R1541.1 的原单位即 $K_4$；第二式是 R1544.9 保留的第二条 Padé 行，$d\ge2$ 时也为零。$R_c$ 的 (2) 在两式的同一分母均可使用。

这两个输入亦可直接在原 R1326 的物理 Sturm 行上核查。令 $y=-v^2z^3,\ A=2v^3/(c\delta),\ B_*=-4v^4/(c^2\delta^2),\ c=(v^2)^{2k}$。原 $\mathscr D(z,\psi)=(-1)^m z^mG(1/z,w(\psi))\bmod\psi^p$ 的 $\psi^0,\psi^1,\psi^2$ 系数依次是
$$
L(y),\qquad Az^2U(y),\qquad B_*z V(y).             \tag{5}
$$
具体地 R1544.1 的 $j$ 分量在反序时额外乘 $(-1)^m z^{2-j}\rho^{-(3N+j)}$，$\rho^3=-v^2$；并且 $x=O(\psi^3),\ w=(-2v/\delta)\psi+O(\psi^4)$。以常数层 $L$ 定标后，一次系数为 $-\rho^2(2v\rho/(c\delta))$，二次系数为 $\rho(2v\rho/(c\delta))^2$，即 (5)。将 R1326.5 的 $4\partial_z[z(1+v^2z^3)\partial_z]+5v^2z^2$ 作用于 $z^bF(y)$，恰为 $z^{b-1}\mathcal A_bF$，其中
$$
 \mathcal A_b=36[(\theta+b/3)^2-y(\theta+b/3+1/6)(\theta+b/3+5/6)],\quad
 \mathcal A_2U=-2vL/A,\qquad\mathcal A_1V=L/B_*+2AyU/(vB_*).
$$
故 (4) 的两向量在固定 Gauss 二阶方程内带完整物理强迫。

## 三、全部超奇点和额外标记 $0$ 的方阵

取 $\mathcal X=\{0\}\cup\{\beta:P(\beta)=0\}$，$\mathcal H=\{h:H(h)=0\}$。定义方阵 $C_{hx}=1/(h-x)$，并令 $D_{\mathcal H}=\operatorname{diag}(36h)$。则
$$
 C^\mathsf t D_{\mathcal H}C=D_{\mathcal X}
   =\operatorname{diag}\big(-3,\ (-1/(1-\beta))_{\beta}\big).       \tag{6}
$$
实因 $\sum_h1/(h-\beta)=-H'(\beta)/H(\beta)=0$。异 $\beta,\beta'$ 的叉积可按这两个简单分式分解；与 $0$ 的叉积也为零。单 $\beta$ 对角抵掉一阶和后为 $-36\beta H''(\beta)/H(\beta)=-1/(1-\beta)$，用 (1)。$0$ 处因 $\sum_h1/h=-H'(0)/H(0)=-1/12$ 给 $-3$。两边权都可逆，$C^{-1}=D_{\mathcal X}^{-1}C^\mathsf t D_{\mathcal H}$；尤其 $(C^{-1})_{0h}=-12$。对于 $\deg f\le N-1$，令 $g_0=0,\ g_\beta=f(\beta)/P'(\beta)$，则 $(Cg)_h=f(h)/P(h)$ 由 $f/P$ 的完整部分分式。故 (6) 对 (4) 正是两个实际读数从全部 $P$ 根到全部 $H$ 根的传递。

写 $D_h=\operatorname{diag}(h)$、$\mathbf1$ 为全一列，则坐标乘法在此变换中的全矩阵及额外标记投影是
$$
 Y=C\operatorname{diag}(x)C^{-1}
   =(I-6\mathbf1\mathbf1^\mathsf t)D_h,\qquad
 C e_0e_0^\mathsf t C^{-1}=-12(h^{-1})_{h}\mathbf1^\mathsf t .      \tag{7}
$$
确实 $D_h C-C\operatorname{diag}(x)=\mathbf1\mathbf1^\mathsf t$，结合 (6) 可算 $\mathbf1^\mathsf t C^{-1}$ 的第 $h$ 项为
$-12-36h[N+(1-h)P'(h)/P(h)]=6h$，因为 $ZP'(h)/P(h)=a(2h-1)$。$6k=1$，故括号真为减去坐标平均的投影。两式无未知倍数。

$R$ 表示 $\mathcal H$ 上置换 $h\leftrightarrow1-h$，在 $\mathcal X$ 的列基上严格有
$$
 C^{-1}RC\,e_\beta=-e_{1-\beta},\qquad
 C^{-1}RC\,e_0=e_0+3\sum_\beta e_\beta.                             \tag{8}
$$
第一式由核直接交换。第二式的 $h$ 侧为 $1/(1-h)$，反投影 $0$ 坐标 $-12\sum_h1/(1-h)=1$，因 $H'(1)/H(1)=-1/12$。其 $\beta$ 坐标为 $-36(1-\beta)\sum_h h/[(h-\beta)(1-h)]$；分解为 $\beta/[(1-\beta)(h-\beta)]+1/[(1-\beta)(1-h)]$ 恰给 $3$。这个反射补项来自原 $0$ 标记。

## 四、整个原 P3 在真实分歧权及线性 Frobenius 下的读法

在 R1517 的 $B$ 坐标，$\rho=M/X^a,\ W_{\rm old}(B)=w(1-B)$，$W_{\rm old}'=X^aP^2/3,\ W_{\rm old}(1)=0$。完整 P3 为同一 $\chi\in\mathbf F_p^\times$ 在内部各 $\beta$ 给 $\rho(\beta)=\chi W_{\rm old}(\beta)^p$，在 $0$ 给 $M(0)=\chi W_{\rm old}(0)$。两函数均以底域定义，$\mathcal X\subset\mathbf F_{p^2}$。原 P2 与低前缀仍对同一个 $M$ 施加。令 $\Gamma=\operatorname{diag}(1,3,\ldots,3),\ A=C\Gamma$，$\sigma_{\mathcal X}$ 为 $f(x)\mapsto f(x^p)$ 的**线性置换**，不动外部标量。则 P3 双向等价于
$$
       A\rho_{\mathcal X}=\chi\,\mathcal F A(W_{\rm old})_{\mathcal X},
 \qquad \mathcal F=C\sigma_{\mathcal X}C^{-1}.                        \tag{9}
$$
这里 $\Gamma$ 与置换交换，$\mathcal F^2=I$。右侧对底域定义的函数才是逐点 $p$ 次值；没有将 $\mathcal F$ 写成 $h\mapsto h^p$ 的裸置换。逐元可完全用真标记表示为
$$
 \boxed{\quad\mathcal F_{h h'}=-12/h-36h'\sum_\beta
       \frac{1-\beta^p}{(h-\beta)(h'-\beta^p)}.\quad}                 \tag{10}
$$
$\mathcal F$ 与 (8) 的 $R$ 交换，因为 $\sigma_{\mathcal X}$ 保 $0$ 且与内部反射交换。(8) 在 $A$ 的坐标将额外列送至 $e_0+\sum_\beta e_\beta$。特别 (9) 可同时取 $R$ 两分量，但不能在内部偶、奇商中删去 $M(0)$ 的贡献。

更准确，置 $\mathcal B=D_{\mathcal H}(I-Y)$。由 (6–7)，
$$
 \mathcal B=36[\operatorname{diag}(h(1-h))+6(h)_h(h)_h^\mathsf t],
 \qquad A^\mathsf t\mathcal B A=-3\operatorname{diag}(1,3,\ldots,3).
$$
故 $\mathcal F$ 保这个可逆双线性型。其源权 $1,3,\ldots,3$ 恰是在 $b^3=B$ 上实际 $0$ 一点与每个内部 $\beta$ 三升点的计数。这个实际全标记配对未将任意有限域平方型假作正定，也未认作 Néron 或全 Hecke 规范极化。该矩阵方向可直接把 $W_{\rm old}'$ 的支持锁定：
$$
             W_{\rm old}'(Y)= -4P(0)^2 (h^{-1})_{h}\mathbf1^\mathsf t .
$$
这由 (7) 及 $W_{\rm old}'(\beta)=0,\ W_{\rm old}'(0)=P(0)^2/3$ 得到；是原平方原函数的导数在这个全谱上的值，不把 (9) 的零阶数值式擅自微分。原 $K_4$ 及 (9) 对全素数的排零仍待证明。

来源为 R1275、R1333、R1478、R1486、R1495、R1517、R1539、R1541、R1544。全文纸证。

**根核验。** R1275 的同一 f₁ 与 Lamé 方程、R1486 的物理 Hasse 和三次商、R1495.9 的完整有界源、R1517 的全 P3（含 B0）均回读。Rodrigues 的完整常数、H′=−P/12、所有临界根简单且避端点，以及两指定求积的系数36均逐式核。Cauchy对角/交叉权、Y的完整rank-one项、0列反射三重补项、线性Frobenius核和所保持的双线性型直接验证；不把H根假置Fp²，不把其导数谱值当作P3的可微分等式。物理Sturm两强迫来自同一G的完整三残类，未另选U,V。第四读数与P3在同一除子上的两种读法仍各保原输入，没有声称d≥2已产生一组P3解。全文纸证，没有数学程序执行。
