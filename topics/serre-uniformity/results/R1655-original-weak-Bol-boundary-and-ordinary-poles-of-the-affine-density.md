# R1655　弱 Bol 的唯一尖槽、原偏置的非下降与普通极下界

2026-12-01。设 $p=6k-1\equiv11\bmod12,\ p>37,\ n=k-1,\ a=2k,\ m=3k-1$。本文给出完全除 $p$ Hecke 在原弱输入上的公式与一个必有的非零偏置。原配对及弱 Bol 微分密度在真核上的字面比，在普通点的约后极数 $t$（按阶）满足 $6t+13-5(a-\deg M)\ge k$。所计为这两个指定有理密度之比。未把产生同一有限留数泛函的所有代表视为同一个有理函数，亦未由此界推出 P2 与 P3 不相容。

## 一、所有标记与唯一无穷 Cartier 槽

沿 R1650、R1653，$R=q^{1/6},\ e=\eta^2,\ B=b^3,\ X=s^3=1-B,\ Z=BX,\ A=XP,\ h=bsP$。$P$ 首一，$\deg P=n,\ P_0=P(0)=-P(1)\ne0$。写 $g=2(1-2B)P+6ZP'$，$g'=P/6$，$g$ 首一、次数 $k$。内部 $P$ 根均单，$K_\beta=Z_\beta P'(\beta)\in\mathbf F_p^\times,\ g_\beta=6K_\beta$。内部 $\beta$ 在 $\mathbf F_{p^2}$ 且 $\beta^a,X_\beta^a\in\mathbf F_p^\times$。指定 Tate 尖 $b\sim r_\infty/R,\ s\sim-r_\infty/R,\ d^2=-1/(12r_\infty),\ \kappa=-3/r_\infty=36d^2$。三 Fermat 无穷点及满六上的各原像均用原标记。写
$$
 F_U=(de)^{p-1}bU,\quad \mathsf X_D=d^{p-1}e^{p+3}b^2sD,\qquad
 \mathsf Y_E=e^{p+3}(b^{[\sigma]})^2E(B^{[\sigma]}).
$$
末式作用于基、不作用于外系数。对 $\deg U\le n$，唯一标记转换 $E=E(U)$ 由 R1607.(1) 给
$$
 E(\beta)=-\beta^{a-1}g_\beta^2 U(\beta)^p/2
                         \qquad (A(\beta)=0).                         \tag{1}
$$
以下节点式均先取素域输入，再对整个算子作线性扩张。

沿 R1653.(4) 取 $\Theta_R=6q\partial_q,\ \nabla_l=q\partial_q-lE_2/12,\ 
{\cal B}_2=36\nabla_{p+1}\nabla_{p-1}-(p-1)E_4/4$。对于在尖允许极的同权整提升 $\widehat F_U$，仍有
$$
  \overline{p^{-1}T_p{\cal B}_2\widehat F_U}
       =\tfrac14U_p((E_2^2-2E_4) F_U).                               \tag{2}
$$
这是整 Laurent 级数事实：$T_p=U_p+p^{p+2}V_p$，$U_p\Theta_R=p\Theta_RU_p$，$\Theta_RE_2=(E_2^2-E_4)/2$。在 $\mathcal B_2$ 展开式 $\Theta_R^2-pE_2\Theta_R+p(p-1)E_2^2/4$ 中用这些恒等式即得。有限负部保留 $V_p$ 回程，经除 $p$ 后其约化为零。整性与型由 Serre 导数同斜杠作用交换及各尖的上述展开给出。改整提升不改变 (2)，因 $U_p\Theta_R^2=0\bmod p$。

令 $\Delta=g^2+2ZP^2,\ u_m=[B^m]U$。$\deg\Delta=a$，首系数 $1-2=-1$；$\Delta(0)=\Delta(1)=4P_0^2$。对 $\deg U\le m$，
$$
 (\overline{p^{-1}T_p{\cal B}_2\widehat F_U})^{[\sigma^{-1}]}
  ={e^4bs^2\over4r_\infty^2}
      \left(u_m-\frac{2E(\operatorname{rem}_A U)}{XP}\right).         \tag{3}
$$
确由 $E_2=2\kappa e^2g/(6h),\ E_4=-e^4bs/r_\infty^2$，(2) 是 $U_p\mathsf X_{\Delta U/(ZP^2)}/(4r_\infty^2)$。在可分 Igusa 覆盖 $v^m=h$，有 $v^{-2}=(de)^4,\ v^p=vh^2,\ dR/R=v\,dB/(36(bs)^2)$，所以
$$
 \mathsf X_D\,dR/R={d^{-4}\over36}(vb)^{-p}\,B^aP D\,dB.
$$
取上述 $D$ 后，绝对 Cartier 的输入为 $\tau_U=B^{a-1}\Delta U\,dB/(XP)$。$B=0$ 正则。内部留数为 $36\beta^a K_\beta U(\beta)$，附加端 $1$ 留数为 $-4P(1)U(1)$。无穷多项式部最高次数 $a-1+a+m-(n+1)=p-1$，其 $B^{p-1}$ 系数恰 $u_m$，因 $\Delta,A$ 首系数皆 $-1$。这是唯一不可逐项积分的多项式槽。无穷处与各有限简单极相反的留数随部分分式保留。于是
$$
 C_{\rm abs}\tau_U=(u_m^{1/p}+Q_U/(XP))\,dB,\qquad \deg Q_U\le n .
$$
内点 $Q_U(\beta^p)=36K_\beta^2\beta^{a-p}U(\beta)$，附加端 $Q_U(1)^p=4P(1)^{p+1}U(1)$。置换 $\beta\mapsto\beta^p$ 并用 $\beta^{ap}=\beta^a$，在所有标记给 $Q_U=-2E(\operatorname{rem}_A U)$。乘回 $p$ 次因子并除 $dR/R$ 后有因子 $e^4bs^2$；$(d^{-4}/(4r_\infty^2))^{1/p}d^4=1/(4r_\infty^2)$ 因 $d^4r_\infty^2=1/144\in\mathbf F_p$。绝对 Cartier 对应尖上 $(U_p\cdot)^{[\sigma^{-1}]}$，外系数按 (1) 延拓。得 (3)。

$H=X^aP/P_0$ 次数 $m$，首系数 $1/P_0$，该尖 $F_H=s^p/P_0$，故其输出在恢复 $\sigma$ 后为 $-E_4s^{[\sigma]}/(4P_0)$，在三无穷支各保简单极。也可用 $U_pE_4=E_4\bmod p,\ E_2^2-2E_4=2\Theta_RE_2-E_4$ 验算。不同权间此表示只在 Tate 取 Hasse 为一后使用；恢复同权须乘原 Hasse。$(\operatorname{rem}_A U,u_m)$ 遍历 $\mathbf F_p[B]_{\le n}\oplus\mathbf F_p$，因 $AX^{a-1}=P_0H$。故 (3) 秩 $k+1$，核 $A\mathbf F_p[B]_{\le a-2}$。

## 二、扩大的前向算子及真实 P2 偏置

模 $p$ 写 $\mathcal L=Z\partial_B^2+(4/3-2B)\partial_B-1/4$。R1650 的 $\Theta_R^2F_U=(9/r_\infty^2)\mathsf X_{\mathcal LU}$ 是函数域恒等式，对次数没有额外限制；也可由 $\partial=(bs)^2\partial_B,\ \partial b=s^2/3,\ \partial^2h/h=bs/36$ 和 $\Theta_R h/h=\Theta_R e/e$ 逐项微分。$\deg D\le m-1$ 时 $\mathsf X_D$ 在各 Fermat 尖最多 $p-3$ 阶极（$e^{p+3}$ 在宽六尖阶 $m+2$）；$\deg U\le m-1$ 时 $F_U$ 有同界。取两次 Serre 导数保持此全部极界与标记角色，因此 $\mathcal B_2\widehat F_U$ 仍在所列弱 $\mathsf X$ 整格：除 eta 幂后有限处无极，再按 $b,s$ 角色除 $b^2s$，以分歧三及剩余指数 $<3$ 排去有限有理分母，三尖极阶界给次数 $\le m-1$。各幂有不同首阶及单位首项，故此整格饱和。

对每个此范围 $D$，微分中的 $B^aPD$ 次数 $\le a+n+m-1=p-2$，所以 $T_p\mathsf X_D\equiv0\bmod p$。定义 $\bar A_{\rm wk}(\mathsf X_{\bar D})=\overline{p^{-1}T_p\mathsf X_D}$，在此弱格内独立于整提升。约化输出为全纯；整 $V_p$ 回程可增大极界，并未主张特征零也保持原弱格。准确地，
$$
 \bar A_{\rm wk}(\mathsf X_{\mathcal L U})
       =-{A_p\over9}\mathsf Y_{E(\operatorname{rem}_A U)},\qquad
  A_p=d^{p^2+3p-4}/2,\quad \deg U\le m-1.                            \tag{4}
$$
实因 (3) 之 $u_m=0$，且 $e^4 bs^2/(XP)=e^4b/(sP)=d^{p-1}e^{p+3}b^2$ 在同一 Tate 约化；故还原 $\sigma$ 后为一个不依 $U$ 的标量乘所列 $\mathsf Y$ 基。取 $U=1$，由 $E(1_{\rm pol})\ne0$ 和 R1650.(6)、R1653.(2) 即锁该标量为 $-A_p/9$。$\mathcal L$ 在次数 $\le m-1$ 上三角，对角 $-(i+1/2)^2$ 全单位，于是 (4) 的像为全 $\bar{\mathsf Y}$，核 $\mathcal L(A\,\mathbf F_p[B]_{\le a-2})$。在 $\deg\le m$ 上最高对角为零，$\mathcal LH=0$（原 Jacobi 方程），故此时唯一核为 $\langle H\rangle$。

写原 $r=[H^{-3}]_{<k}+u_1B^k+u_2B^{k+1},\ M=[Hr]_{\le a},\ \ell_r(U)=[B^a]rX^{a-1}U$。前缀固定 $M(0)=1$；在施原 P3 时，附加点 $B=1$ 的条件是 $M(1)=\chi w(1)^p$，不预设它非零；若已用 R1575 的两尖且 $p\nmid7019$ 则 $u_i$ 取该文所定的同一对数。下述结论对任意这两个高槽成立，无须排 $7019$。P2 当且仅当存在唯一泛函 $\lambda_r$ 于 $\deg\le m-1$ 使 $\lambda_r(\mathcal L U)=\ell_r(U)$ 对所有 $\deg U\le m$ 成立；这是刚证的满射和完整核。在 (4) 的真核上
$$
 \lambda_r(\mathcal L(AW))=P_0[B^a]MW\qquad(\deg W\le a-2).          \tag{5}
$$
$M\equiv H^{-2}\bmod B^k$。由 $\mathcal LH=0,\ H(0)=1$ 得 $H$ 前三系数 $1,3/16,81/896$，所以 $M_0=1,\ M_1=-3/8,\ M_2=-135/1792$。取 $W=B^{a-2}$，(5) 等于 $-135P_0/1792$，对每个 $p>37$ 非零。因此在 P2 条件下原弱泛函也不能整体经 (4) 下传。

每个 $\deg U\le m$ 写 $U=U_0+A W,\ U_0=\operatorname{rem}_A U,\ \deg W\le a-1$。因 $A X^{a-1}=P_0H$，$W-u_m X^{a-1}$ 次数 $\le a-2$。实际补偿为
$$
 \ell_r(U)-P_0[B^a]M(W-u_m X^{a-1})=\ell_r(U_0)+P_0u_m\ell_r(H).
 \tag{6}
$$
所以同时使用 P2 与 P3 时，右侧低行才代 R1629.(1) 的同一个 $\chi\ne0$；(5) 的单位留在左侧补偿。无需假设 $G(T_A,T_A)\ne0$。

## 三、原留数密度的普通极数

取 $U=AW$ 时 (3) 的有限部输入就是 $B^{a-1}\Delta W\,dB$。该项同 (5) 之间有精确等式
$$
 \ell_r(AW)=\operatorname{Res}_{0}
 \left(\frac{P_0 M}{B^{2a}\Delta}\right)B^{a-1}\Delta W\,dB .
 \tag{7}
$$
所乘真有理函数在 $0$ 另有 $2a$ 阶极；$\Delta(0)\ne0,\ M_0=1$。记
$$
 t=a-\deg\gcd(\Delta,M),\qquad j=a-\deg M .
$$
$\Delta$ 的零均为普通点，因为在 $B=0,1$ 及各 $P$ 根值分别为 $4P_0^2,4P_0^2,(6K_\beta)^2$。在这些普通点，(7) 的约后分母总次数恰为 $t$；$j\ge0$，且由 $M_2\ne0$ 有 $j\le a-2$。下面证明
$$
                 6t+13-5j\ \ge k .                                    \tag{8}
$$

置 $\theta=B\partial_B,\ S=P/P_0,\ Y=H^2\Delta/P_0^2$。原 Jacobi 可写为
$$
 X\theta^2S=\frac{5B-1}{3}\theta S+\frac{25B}{36}S .
$$
这里上参数 $-n=5/6\bmod p$，下参数 $a+1=4/3\bmod p$。用五个符号坐标 $V_j=X^{2a}S^{4-j}(\theta S)^j,\ 0\le j\le4$（矩阵先按形式对称幂构造，无须断言五个实际函数独立）。其微分系统 $\theta V=\mathscr A V$ 为
$$
 \theta V_j=(4-j)V_{j+1}
   +\frac{j(5B-1)/3-2aB}{X} V_j
   +\frac{25jB}{36X}V_{j-1}.
$$
越界两项由系数零消去。$Y=R_0 V$，
$$
 R_0=((2-4B)^2+2Z,\ 24(1-2B)X,\ 36X^2,\ 0,\ 0).
$$
递归 $R_{i+1}=\theta R_i+R_i\mathscr A,\ L_i=X^iR_i$。各 $L_i$ 是多项式行，逐步求导可见每项次数 $\le2+i$，且 $\theta^iY=R_i V$。取 $i=0,\ldots,5$，定义
$$
 C_i=(-1)^iX^i\det(L_0,\ldots,\widehat L_i,\ldots,L_5).
$$
余子式恒等给 $\sum C_i\theta^iY=0$，且 $\deg C_i\le i+\sum_{0\le u\le5,\,u\ne i}(2+u)=25$。

先在 $\infty$ 证明此算子确为五阶，且最高指标无坏素例外。$\mathscr A$ 在无穷有有限极限 $\mathscr A_\infty$。原两维 $(S,\theta S)$ 在此以 $S,W=\theta S+5S/6$ 作基，有 $\theta S=-5S/6+W,\ \theta W=-5W/6$ 的极限矩阵。因此在第四对称幂及 $X^{2a}$ 扭后，$\mathscr A_\infty$ 是一个五阶 Jordan 块，唯一特征值 $2a-4(5/6)=-8/3\bmod p$，链的非对角系数为 $4,3,2,1$。旧坐标的右特征向量为 $(({-5}/6)^j)_{0\le j\le4}$。$\ell=\lim B^{-2}R_0=(14,48,36,0,0)$ 对它取值 $14-40+25=-1$，故 $\ell$ 是循环行。确在单 Jordan 块中，非零读到右特征向量的行与幂零部分的前四次乘积独立，按链端取坐标即见。由递推 $\lim B^{-2}R_i=\ell(2I+\mathscr A_\infty)^i$。故 $C_5$ 的 $B^{25}$ 系数非零，各 $C_i$ 的 $B^{25}$ 系数给出的指标多项式为 $c(x+2/3)^5$，$c\ne0$。在余子式中 $X^i$ 与各 $X^u$ 的最高号合成同一个 $(-1)^{0+\cdots+5}$，不改变此关系。

有两个共因子可在全部系数中整除。改对称幂基为 $\widetilde V_j=X^jV_j$（用 $X\theta S$ 替 $\theta S$）。其联络仍只有一阶 $X$ 分母：对两维基有 $\theta S=(X\theta S)/X,\ \theta(X\theta S)=((2B-1)/(3X))(X\theta S)+(25B/36)S$，并保同一标量扭。$R_0$ 在新基的行无分母，故每个新行乘 $X^i$ 后都是多项式；在旧 $L_i$ 中第 $j$ 列因此被 $X^j$ 整除。每个五阶子式均含 $X^{0+1+2+3+4}=X^{10}$。在 $B=0$，原系统的两形式本征方向用 $S=x+y,\ \theta S=-y/3$ 表示，极限 Euler 作用为 $\theta x=0,\ \theta y=-y/3$，标量扭在此作用为零。此时 $R_0$ 对应四次式 $4(x+y)^2x^2$，只含 $y^0,y^1,y^2$；欧拉导数在该点对正则有理系数为零，所以全部 $L_i(0)$ 均在这三维对偶子空间。经同一常数可逆换列有两列皆被 $B$ 整除，故每个子式被 $B^2$ 整除。$B$ 与 $X$ 互素。这给非零多项式算子
$$
       {\cal N}=\sum_{i=0}^5 \frac{C_i}{B^2X^{10}}\theta^i,\qquad
       \deg (C_i/(B^2X^{10}))\le13,\quad {\cal N}Y=0 .              \tag{9}
$$
其 $B^{13}$ 系数的指标多项式仍为 $c(x+2/3)^5$。

取真有理函数 $T=\Delta/(P_0^2M)$。由原完整前缀 $M=H^{-2}+O(B^k)$ 得 $T-Y=O(B^k)$；故 $\mathcal NT=O(B^k)$ 在 $0$。另一方面 $T\sim c_1B^j,\ c_1\ne0$ 在无穷。要使最高 $B^{13+j}$ 项为零，必须 $j=-2/3=a-1\bmod p$。由于 $0\le j\le a-2<p$，此不能发生，故 $\mathcal N T$ 确有该首项。$T$ 的约后分母 $D$ 次数是 $t-j$，$D(0)\ne0$。$\theta$ 每次至多增加一个该分母，故 $D^6\mathcal NT$ 是非零多项式，次数精确为 $6(t-j)+13+j$。该多项式在 $0$ 至少 $k$ 阶零，遂得 (8)。

还可辨出绝大多数极的重数。由 $g'=P/6$ 直接有 $\Delta'=P(g+\tfrac23(1-2B)P)$。若 $\Delta=\Delta'=0$，已知 $P\ne0$，故 $g/P=-2(1-2B)/3$；代回得 $Z=-2$，即 $B=-1,2$。这时 $P'/P=-4(1-2B)/(9Z)$，再微分给 $\Delta''/P^2=1/6$，两处若为根则恰二重。因此在这两点以外至少有 $t-4$ 个互异普通简单极（当右端为负只取平凡界）。即使小参数处 (8) 的线性界未强迫 $t>0$，也有 $t\ge1$：否则 $\deg M=a$ 且 $M=\Delta/\Delta(0)$；两边线性项分别是 $-3/8$ 与 $\Delta'(0)/\Delta(0)=2/3$，差 $25/24$ 对 $p>37$ 非零。

(7) 的有理函数可同 R1648 原三极标架逐点比较；有限维等式 P3 只交付 $\deg U\le n$ 的节点行，未交付其对 (5) 真核的下传。任何进一步用全物理母或 whole Abel 排除 (8) 所列普通极，仍须先证明所比的是相同的有理密度，或显式给出所有边界项。全文纸证。

来源：R1575、R1589、R1593、R1607、R1629、R1648、R1650、R1653。


## root 独立核验

主会话与 o2_gaussian_resume 分别全文纸核。完整 Laurent 的 $T_p$ 回程保留到除 $p$ 后，展开 Bol₂ 与 $U_p\Theta_R=p\Theta_RU_p$ 得 (2) 的 $1/4$，没有提前截负部。Cartier 部分逐核内部留数、$B=1$ 附加值与唯一 $B^{p-1}$ 多项式槽；全三尖极界及不同首阶保证弱整格饱和，(4) 在该格内独立于提升。

原 $\mathcal L$ 的低递推给 $H_1=3/16,H_2=81/896$，所以实际核偏置确为 $M_2=-135/1792$，与两个未指定高槽无关。(6) 中 $W-u_mX^{a-1}$ 的最高次准确相消。五维论证先在形式对称幂中作行消元，不以五个实际有理函数的线性独立代替；无穷循环行读到 $-1$，全部子式同含 $B^2X^{10}$，除后最高指标仅根 $a-1$。真实 $j\le a-2$ 排该共振，既约分母六次清除后保 $B^k$，给 (8)。两可能二重普通点和 $t=0$ 的线性项差亦单独核验。此界只约束 (7) 的指定有理比，未擅自识别所有有限测试代表。无数学程序。
