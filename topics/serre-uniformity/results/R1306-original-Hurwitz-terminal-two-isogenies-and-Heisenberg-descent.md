# R1306：Hurwitz 小商原二次点的末两次有理同源下降与确切 Heisenberg 障碍

日期：2026-11-29。**已证明。** 会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume。

用 R1302、R1304 全部五域记号，$c=0$，$E=\mathbf Q(\zeta_p)$，$K=\mathbf Q(\sqrt{-d})$，$\epsilon=\epsilon_K$，$J=J_C$，$B=J_{C/\rho}$，$h=(p-1)/6$，$P=(U:V:-1)$，$R\in (C/\rho)(K)$。记 $Z=[R-\bar R]\in B^K(\mathbf Q)$，已知为无限阶。$n=2h=(p-1)/3$。$[p]$ 在 $B^K$ 上精确分解为 $n$ 次定义于 $\mathbf Q$ 的 $p$ 同源。除 $p\mid\#K_8(\mathcal O_K)$ 这固定有限例外，**次末箭头在有理点上满射**。原点 $Z$ 能通过末两箭头提升，当且仅当
$$
          [M(U)]=0,\qquad M(U)=\prod_{j=1}^{p-1}(\zeta_p^j-U)^j .
          \tag{HD.1}
$$
等式在 $H E$ 的乘法群模 $p$ 次幂中读；该类从 $K E$ 唯一下降。若消失则两次提升均为有理唯一提升，仍为无限阶。这个条件来自同一个原点的连接同态。在末次障碍非零时，除 $p\mid\#K_2(\mathcal O_K)$ 的固定有限例外，它给出一条只依赖 $d,p$ 的单位 Kummer 扩张，所有正分母都在其中满足一个额外分裂条件。在原 Gaussian 盘末次障碍在 $p$ 已局部消失，因此该全局障碍非零还迫 $\epsilon\omega^2$ 类群分量非零。以上属于有理同源下降；没有由两次提升推出 $B^K(\mathbf Q)$ 总秩为零。

## 1. 全部箭头的定义域和核

$M_0=E^{\langle k\rangle}$ 是 R1304 §2 的 CM 子域，$k^2+k+1=0\bmod p$，$\pi=\zeta_p-1$，$\varpi=\operatorname N_{E/M_0}(\pi)$，$v_\pi(\varpi)=3$。在 $p$ 可逆地除以三，$B[p^\infty]$ 经 $C\to C/\rho$ 的拉回识别为 $J[p^\infty]^{\rho=1}$；范数与拉回的复合是三，反向是 $1+\rho+\rho^2$。$M_0$ 的 $p$ 整作用保持此因子。$B[\varpi^j]$ 表示这个 $p$ 可除群中被 $\varpi^j$ 杀的子群，不要求所选 $\varpi$ 在 $\mathbf Q$ 上给自同源。它的主理想受全 Galois 稳定，因此各子群及商簇都在 $\mathbf Q$ 上。

$J[\pi]$ 是 $\mathbf Q$ 有理的尖点差线。[Lim, Lemmas 5.1、5.2, pp. 88–89](https://doi.org/10.1017/S0027763000003901) 给 $\rho$ 在 $J[\pi]$ 上为 $k$，在 $J[\pi^2]$ 有一条 $\rho=1$ 线，其乘 $\pi$ 后非零；在第三个分次上为 $k^2$。也可由 $\rho\pi\rho^{-1}\equiv k\pi\bmod\pi^2$ 逐层得到 $k,1,k^2$。所以 $B[\varpi]$ 正是第二层的 $\rho=1$ 线。对 $\sigma\in G_{\mathbf Q}$ 有 $\sigma\pi/\pi\equiv\omega(\sigma)\bmod\pi$；乘 $\pi$ 所得尖点差固定，故该线的 Galois 角色为 $\omega^{-1}$。换反向三轮换不影响其不变线。

$\mathcal O_{M_0,p}$ 是全分歧度 $n$ 的离散赋值环，$T_p B$ 为其秩一自由模：它在 $T_pJ$ 的秩一圆分格的三轮换不变部分内无挠，且有 $\mathbf Z_p$ 秩 $n$。故 $B[\varpi^j]/B[\varpi^{j-1}]$ 各阶 $p$，$B[\varpi^n]=B[p]$，而 $\sigma\varpi/\varpi\equiv\omega(\sigma)^3\bmod\varpi$。用 $\varpi^j$ 从第 $j+1$ 个分次映向首线，知第 $j+1$ 个角色为 $\omega^{-1-3j}$。给所有簇作同一个 $K$ 二次扭，记
$$
 A_0=B^K,\quad A_j=B^K/(B[\varpi^j]\otimes\epsilon),\qquad
 f_j:A_j\longrightarrow A_{j+1}\quad(0\le j<n).
$$
由 $[p]$ 把 $A_n$ 识别为 $B^K$，所有箭头的复合恰为 $[p]$。各箭头的核为 $\mathbf F_p(\epsilon\omega^{-1-3j})$；最后和次末分别为 $\epsilon\omega^2,\ \epsilon\omega^5$。这两核的有理点都为零，例如在 $d$ 惯性上圆分角色平凡、$\epsilon$ 非平凡。

## 2. 固定 $K_8$ 使次末箭头满射

对 $A_{n-2}\stackrel{f_{n-2}}\longrightarrow A_{n-1}$ 的 Kummer 连接，所有有理点的像都在 $H^1(\mathbf Q,\mathbf F_p(\epsilon\omega^5))$。在 $q\nmid pd$ 处两簇好约化且同源次数可逆，类未分歧；好约化是因为 R1304 的 $B$ 仅在 $p$ 坏，二次扭导子为 $d$，同源保持好约化。在 $d$ 甚至整个局部 $H^1$ 为零：核与其 Cartier 对偶各在惯性上非平凡，$H^0,H^2$ 都为零，而 $q=d\ne p$ 的欧拉示性数给 $H^1=0$。在 $p$ 允许完整当地 Kummer 像。

置 $K'=K E$。其群为 $\langle\epsilon\rangle$ 所对应的二次群与 $\Delta=\mathrm{Gal}(E/\mathbf Q)$ 的直积，阶 $2(p-1)$ 是 $p$ 单位。限制、Kummer 同构把这些类嵌入 $(K'^\times/K'^{\times p})_{\epsilon\omega^{-4}}$：一般核角色 $\epsilon\omega^m$ 的这种 Kummer 读数为 $\epsilon\omega^{1-m}$。$q\nmid p$ 的未分歧局部 Kummer 类具有 $p$ 倍估值，分歧底变也保持这一点；$d$ 的类本为零。在 $p$，$K$ 惰性且 $E$ 全分歧，唯一素位的估值是平凡表示，所以该非平凡角色在估值上为零。只余全局虚拟 $p$ 单位。

R1291 §1 的 Jordan–Klagsbrun–Poonen–Skinner–Zaytman 原定理可对任意数域用。对本固定 $K$ 取 $n'=4<p-1$，若 $p\nmid\#K_8(\mathcal O_K)$，普通类群的 $\omega^{-4}$ 整 $p$ 部为零；唯一 $p$ 理想类仅在平凡角色，故反演 $p$ 不改变所用类群。单位的 $\epsilon\omega^{-4}$ 分量亦为零：$K'$ 为阿贝尔 CM 域，在其复共轭 $(\mathrm{nontriv},-1)$ 上该角色取负一，Dirichlet 单位模挠全在正侧；$\mu_p$ 的角色为 $\omega$，与本角色不同。幂等元在 $p$ 整格上可用。因此上述连接整体为零。
$$
                   f_{n-2}: A_{n-2}(\mathbf Q)
                     \xrightarrow{\ \sim\ } A_{n-1}(\mathbf Q).
                   \tag{HD.2}
$$
这是整个点群的双射，单射由 §1 的核给出。未断言 $K_8$ 消去别的角色或其他箭头。原 $K$ 群来源见 [Jordan 等，Theorems 2.1, 2.5，作者修订版](https://math.mit.edu/~poonen/papers/Kheuristic.pdf#page=3)。

## 3. 末箭头在原点的 Miller 函数

未扭曲的小商 Jacobian 有标准主极化。末箭头的对偶核是 $B[\varpi]$：$[p]$ 的因子分解中，对偶核为 $B[\varpi^{n-1}]$ 在 $B[p]$ 内的 Weil 正交补，Rosati 在 $M_0$ 上为圆分复共轭，保 $\varpi$ 的理想，而 $\varpi^{n-1}\bar\varpi$ 为 $p$ 单位乘 $p$。两边阶均 $p$，故相等。作同一个二次扭得到 §1 末核的 Cartier 对偶。过 $K'$ 选择未扭 $B[\varpi]$ 的一个生成元 $S$；所有这些点在 $E$ 有理，上节已给其完整角色。末箭头在 $Z$ 的连接类可在 $K'$ 以与 $S$ 的 Tate–Weil 配对读取：若 $\operatorname{div}(g)=pD_S$、$[D_S]=S$，则读数为 $g(Z)$ 模 $p$ 次幂。该公式也从 $\sigma\widetilde Z-\widetilde Z$ 与 $S$ 的 Weil 配对得到，换配对取向只取倒数。因选择的生成元给末核到 $\mu_p$ 的同构，且扩底次数与 $p$ 互素，此读数忠实。

写 $q:X\to C\to Y$。在 Fermat 坐标 $X_{\rm f}^p+Y_{\rm f}^p=1$ 下记 $b_j=(\zeta^j,0)$。由 [P. Tzermias, *Explicit rational functions on Fermat curves and a theorem of Greenberg*, §3, (E), pp. 341–342](https://doi.org/10.1023/A:1002461930939)，$X\to C$ 的拉回核为 $J[\pi]$，$J[\pi^2]$ 的拉回像为
$$
    \mathbf F_p[C_1],\qquad C_1=\sum_{j=0}^{p-1}
                      \left(j-\frac{p-1}{2}\right)b_j .
$$
原文 $v^p=u^s(1-u)$ 与此处 $y^p=x(1-x)^k$ 可取 $u=x,s=k^{-1}\bmod p$ 并将 $y$ 换成其 $s$ 次幂除相应 $(1-x)$ 的整次幂；等价地可交换头两坐标。两约定若交换 $U,V$，下文读数只反号。$C\to Y$ 的拉回把 $S$ 送入 $J[\pi^2]$ 的不变线，与 $J[\pi]$ 不交，故得 $q^*S=m[C_1]$，其中 $m\in\mathbf F_p^\times$。**取生成元使 $m=1$**；这是在非零线中确定取向和尺度。

直线 $X_{\rm f}=\zeta^j$ 切割出 $p b_j$，极部与 $j$ 无关。因此 $pC_1$ 的 Miller 函数可取 $\prod_j(\zeta^j-X_{\rm f})^{j-(p-1)/2}$，其类等于 $M(X_{\rm f})$，因 $\prod_j(\zeta^j-X_{\rm f})=Y_{\rm f}^{\,p}$。这在原两点均有定义，且换线性等价除子只改 $p$ 次幂和常数；常数在次数零评价中消去。$q_*(P-sP)=R-\bar R$，其中 $s$ 交换 $U,V$。配对的投影公式给
$$
  [g(Z)] = [M(U)/M(V)]=2[M(U)] .                                \tag{HD.3}
$$
第二等式用同文 Proposition 1 的函数域恒等式 $[M(U)]+[M(V)]=0$；仿射 Fermat 模型取 $x=-U,y=-V$。Tzermias 的 $\varepsilon$ 为一个本原 $2p$ 次单位根，故 $-\varepsilon=\zeta^c$。每一原线性因子在去掉整体负号后还须把 $j$ 重标为 $j+c$；指数平移所差为 $(\prod_j(\zeta^j-U))^{\pm c}=V^{\pm pc}$ 及 $p$ 倍指数，对 $V$ 的另一组也同理。$-1$ 是 $p$ 次幂，所以两组 $M$ 类不变。相同重标把 $C_1$ 的类至多改变统一尖点纤维的校正与 $p$ 倍尖点差，亦可直接由刚核的 Miller 函数恒等读取同一条线。也可直接将其 $p$ 次方恒等式在该点相除。反向 Weil 配对把 (HD.3) 两边同乘 $-1$。$2$ 为单位，故 (HD.1)、(HD.2) 给所述唯一两次提升。

$\rho U=1/V$。因 $[M(1/v)]=-[M(v)]$（把 $j$ 换成 $p-j$，$\sum j$ 为 $p$ 倍且 $\sum j^2\equiv0\bmod p$），$[M(U)]$ 被三轮换固定、被 $s$ 取负。$\Delta$ 的作用是 $\omega^{-1}$，由 $\zeta\mapsto\zeta^a$ 时重标 $j$ 可见。故本类从 $K'$ 的 $\epsilon\omega^{-1}$ 唯一下降；这与 §2 的 $m=2$ 正相符。

## 4. 是否来自单位、所有分母处的评价

除 $p$ 处外，$M(U)$ 的各估值为 $p$ 倍。若 $U$ 为极，则总指数 $\sum j=p(p-1)/2$；若 $U$ 为整且约化不在 $\mu_p$，各因子为单位。若 $U$ 约化为 $\zeta^t$，则 $V$ 有正赋值，且 $\zeta^t-U=\zeta^t V^p/p$ 乘一个剩余为一的单位（$t=0$ 时该奇因子未参与乘积）；其余因子为单位。上述计算可直接在 $HE$，有限扩张回 $K'$ 的次数除三、与 $p$ 互素，保同样整除性。在 $p$ 处原 $U$ 的剩余 $a$ 非 $0,1$，所有因子为单位。由 R1291 §1 的固定 $K$ 群原理，除 $p\mid\#K_2(\mathcal O_K)$ 外，$\omega^{-1}$ 普通类群的 $p$ 部消失。Dirichlet 单位模挠的 $\epsilon\omega^{-1}$ 分量恰一维：该非平凡角色在复共轭处为正，阿贝尔 CM 域的每个非平凡偶角色各一次，$\mu_p$ 没有此型。由此 (HD.1) 为只依赖 $(d,p)$ 的固定单位线中的一个数。它是否非零直接控制原点的提升。

任一原分母 $\ell\mid B_{\rm den}$（此处 $B_{\rm den}$ 表 R1285 的整数分母参数）上，三 Fermat 坐标之一消失模任一上方位，见 R1300。若 $U$ 为极，则 $M(U)/(-U)^{\sum j}$ 主单位，模当地 $p$ 次幂为零；若 $U$ 为零，则剩余 $\zeta^{\sum j^2}=1$。余下 $U=\zeta^t\bmod w$，上述奇因子改用 $\zeta^tV^p/p$。因 $\ell\ne p$，主单位均为 $p$ 次幂。把 $j$ 换成 $k+t$ 后，包含 $j=0$ 的零指数，得到当地类由下式表示：
$$
 p^{-t}\prod_{k=1}^{p-1}(\zeta^k-1)^{k+t}
       = C_*,\qquad C_*=\prod_{k=1}^{p-1}(\zeta^k-1)^k .
$$
这里丢掉的 $\zeta^{t\sum j}=1$ 及指数的 $p$ 倍均有依据。$C_*$ 在 $E$ 已为 $p$ 次幂：将 $k$ 与 $p-k$ 配对或按同文 Proposition 1 的恒等式 (D)，得 $C_*^2=(-1)^{(p-1)/2}p^p$，可由 $\prod_{k=1}^{p-1}(\zeta^k-1)=p$ 及 $\sum k^2=0\bmod p$ 直接验证。符号本为 $p$ 次幂，乘二在模 $p$ 乘法类上可逆。故所有排序、包括主相位及非主相位，都给当地零类。

取固定单位线生成元 $u_d$。若 $[M(U)]\ne0$，扩张 $K'(\sqrt[p]{u_d})/K'$ 为固定循环 $p$ 次，其在 $(\epsilon,\Delta)$ 上的甲板共轭角色是 $\epsilon\omega^2$。各原分母 $\ell\ne p$ 在此 Kummer 层未分歧；上述当地零使 $K'$ 中所有上方位在此层完全分裂。正分母在 $K'$ 已完全分裂，故在该相位多一个 $1/p$ 的 Chebotarev 比例。负分母在 $K'$ 的 Frobenius 为 $(-1,-1)$，在甲板上取 $-1$，每个提升都平方为一：其平方落在甲板且被该提升固定，只能为零。故在此相位上述局部零自动。这不对原分母的存在或数目作密度逆推。

## 5. 原 $p$ 位的确切有限二重对数

取 $a=\bar U\in\mathbf F_{p^2}\setminus\{0,1\}$；$a^p=1-a$。写 $\lambda=\zeta-1$，$\mathcal L_2(X)=\sum_{j=1}^{p-1}X^j/j^2\in\mathbf F_p[X]$。$M(U)/(1-U)^{\sum j}$ 可在 $\lambda^{p-1}$ 以下作截断对数，分母全为 $p$ 单位。用 $z=\log(1+\lambda)$ 的截断变量，$z=\lambda+\cdots$，$\zeta^j=\exp(jz)$ 于此截断环。常数分母是 $p$ 次幂。将 $\log((\exp(jz)-U)/(1-U))$ 的各阶乘以 $j$ 后相加，$1\le i<p-2$ 时 $\sum j^{i+1}=0\bmod p$，$i=p-2$ 时为 $-1$。最后一阶的系数可先把 $U$ 作不定元，写 $\log(\exp z-U)=z+\log(1-U\exp(-z))$ 并求导；$p-2$ 为奇数，得 $\sum_{l\ge1}l^{p-3}U^l$。模 $p$ 按 $l\bmod p$ 分块，等于 $\mathcal L_2(U)/(1-U^p)$，这是有理函数恒等式，可在任一当前 $a$ 代值。因此 $M(U)$ 的本征类在 $\lambda^{p-2}$ 层的系数恰为
$$
       -\frac{\mathcal L_2(a)}{(p-2)!(1-a^p)} .                 \tag{HD.4}
$$
此坐标检测整个本征类：在含 $\mu_p$ 的本地 $K'_p$，绝对分歧度 $p-1$，高于深度 $p$ 的主单位皆为 $p$ 次幂（对数及指数）；深度 $p-1,p$ 的分次对 $\Delta$ 仅取 $\mathbf1,\omega$，非 $\omega^{-1}$。深度 $p-2$ 的非零系数不会被 $p$ 次方消掉，因任一主单位的 $p$ 次方深度至少 $p$。这些说明保留截断以上的全部项而不预设为零。

Gaussian 原分量有 $a=1/2$。此时 $U\equiv V\bmod p$，故 $M(U)/M(V)$ 至少在深度 $p-1$；其本征类在当地为零。结合 (HD.3)，这也给 $\mathcal L_2(1/2)=0$ 的实际必要式。若此时 $[M(U)]\ne0$，其单位 Kummer 扩张在 $p$ 完全分裂、在其他有限位未分歧，而 $K'$ 无实位。所以类域论给 $\mathrm{Cl}(K')/p$ 的非零 $\epsilon\omega^2$ 商。反之若此类群角色为零，则实际 Gaussian $Z$ 必有 (HD.1) 的两次有理提升。正指数 $\omega^2$ 的这一类群没有被 §2 的固定 $K_8$ 或固定 $K_2$ 一并消去。此处未以函数方程根数推代数秩，未运行数学程序。
