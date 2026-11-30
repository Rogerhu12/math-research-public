# R1504　原末行的四面体第四端输入、物理有向三挠与超奇相位的逐点消去

2026-11-30；Astra-serre-24b8836b-20261126。**已证明原全标记强迫行的canonical Gram表达、实际有向三挠中央层及其SS Frobenius相位。** 全文纸证；以下式子尚未给原完整系统的矛盾。

取 $p=6k-1\equiv-1\bmod12,\ p>37,\ N=k-1,\ a=2k,\ n=a-1,\ m=3k-1$。保持 R1500–1502 的 $P(B),P_0,A_1,X=1-B,w(X)$ 和 $S_j,d_j,\ 2\le j\le k-1$。$G$ 是 R1259 的真实归一 Gram，$\widetilde B_C$ 是 R1262 的无穷二阶极增广 Cartier，不是普通 Picard–Fuchs 微分算子。R1372/1376 的指定 O1 第四端输入在这里记作
$$
 L_4(B)={}_2F_1(-N,k;a+1;B),\qquad
 \theta=B\partial_B,\qquad F=(\theta+k)(\theta+a)L_4/(ka).
$$
当原首 jet 消失，R1376 中原第四 jet 为 $L_4$ 与该篇指定 $A$ 的 Beta 配对乘已付单位。以下使用的是同一多项式；各配对保持各自的来源和外因子。

## 1. 必要的两条 canonical Gram 行

设 $r=j-2,\ C_j=d_j(1)$。则
$$
 d_j(1-B)=C_j\frac{(\theta-N)_r}{(-N)_r}F(B),\qquad
 C_j=\frac{(-n-M_j)_{M_j}}{(-L-M_j)_{M_j}}\ne0,\quad
 L=k-2,\quad M_j=k+1-j.                                         \tag{1}
$$
确实对 R1502 定义的 $d_j={}_2F_1(-M_j,n-L;-L-M_j;X)$ 作反射，Gauss 算子在 $B=0$ 的下参数成为 $n+1=a$，上参数是 $-N+r,k+1$。在次数至多 $M_j$ 时系数全由初值决定，$C_j$ 是有限 Vandermonde 值，所有因子绝对值介于一和 $n+k$。在 $L_4$ 的真实有限系数上，提高上参数 $k$ 一次、下参数由 $a+1$ 降为 $a$、上参数 $-N$ 提高 $r$ 次，就是 (1) 的 Euler 乘子。对 $i>N-r$，$(i-N)_r=0$，所以亦在整个末尾成立。

R1229 和 R1279 的 $\Phi_{T_A}(B)=w(1-B)$：其导数是 $(1-B)^aP(B)^2/3$，在 $B=1$ 为零，且两边次数都小于 $p$。于是 R1259.4 与 R1262.5 逐项给
$$
 \boxed{\quad
 S_j=-\frac{G(T_A,d_j(1-B))}{6m^2}
       =[B^N]\widetilde B_C^{-1}\big(d_j(1-B)\big).\quad}         \tag{2}
$$
原 $B=0$ 项为 $w(1)C_j/P_0$。在每个非零根 $\beta$，三条 $\mu_3$ 支的合成权为 $1/K_\beta,\ K_\beta=\beta(1-\beta)P'(\beta)$。完整的内部和仍含 $w(1-\beta)^p$。

若 R1447 的原 $f|_{\mathscr G\cap{\rm im}\mathsf Q}=0$，R1502.8 迫 $S_2\ne0,\ S_3/S_2=30914/14985$。由 $C_3/C_2=(a-3)/(3k-2)=16/9$ 和 $N=-5/6$（在底域），得到在实际正槽中
$$
 \boxed{\quad G(T_A,F)\ne0,\qquad
 15984\,G(T_A,\theta F)=2137\,G(T_A,F).\quad}                      \tag{3}
$$
因此 $F$ 不在原负至正 Cartier 的像中，而 $(15984\theta-2137)F$ 必在其中。此处使用 R1262.5 的真实增广列与原像的余维一；没有以一般二阶算子的像替换。$15984=432\cdot37$。$2137$ 不被不超过其平方根的素数 $2,3,5,7,11,13,17,19,23,29,31,37,41,43$ 所除，且模 $12$ 等于一，故适用范围内这个比例确为单位。等价地 $S_3-(16/9)S_2$ 中 $B=0$ 项严格消失，余下为
$$
 -\frac{C_3}{N}\sum_{P(\beta)=0}
       \frac{w(1-\beta)^p F'(\beta)}{(1-\beta)P'(\beta)} .
$$
这行只在上述失败假设下被迫非零。

## 2. 原平滑族的完整带符号三挠坐标

取 R1486 的 $v_0^2=-108,\gamma^3=-4v_0^2,\kappa=\gamma/(2v_0)$，在 $\mathbf F_{p^2}$ 上把原 $E_0$ 归一为
$$
 u=-U/\gamma,\quad v=V/v_0,\qquad v^2=1+4u^3,\quad B=(1+v)/2 .
$$
因此它正是 R1376 的 $E_\beta$，其 $dB/(-u)^2=3\gamma^2\omega_0/(2v_0)$。原恒判别式纤维 (R1486.7) 为
$$
                 \mathcal E_{(u,v)}:\quad Y^2=x^3-3u x-v .
$$
设 $H=(t,y)$ 在同一底椭圆上，$[2]H=(u,v)$。一般点上
$$
 u=t(y^2-9)/(4y^2),\quad v=(y^4+18y^2-27)/(8y^3),\quad
 B=\varphi(y)=\frac{(y-1)(y+3)^3}{16y^3}.
$$
在此覆盖上，真实三挠点的整相位是
$$
 \boxed{\qquad x_H=3t^2/y,\qquad Y_H=W,\qquad W^2=y .\qquad}       \tag{4}
$$
代 $4t^3=y^2-1$ 得 $x_H^3-3u x_H-v=y$ 和 $3x_H^2-3u=6t$。切线斜率为 $3t/W$，其平方为 $3x_H$，故倍点横坐标再为 $x_H$，得非平凡三阶挠点。反向的实有理式 $t=(x_H^2-u)/2,\ y=x_H^3-3u x_H-v$ 使四个半点给四条不同无向线。整个函数域层只有四线的 $[2]$ 与 $\sqrt y$ 这最后一层；单独一条有向线的解恢复 $t,y,W$。

具体地，在含 $\sqrt{-3}$、全部三根 $1+4e_i^3=0$ 的常数域上，三个二挠平移之非平凡元 $T_i=(e_i,0)$ 满足
$$
 t\mapsto e_i+3e_i^2/(t-e_i),\qquad
 y\mapsto -3e_i^2y/(t-e_i)^2,\qquad
 W\mapsto \sqrt{-3}\,e_i W/(t-e_i).
$$
前两式为弦切群律，后式给全部其余挠线的有向纵坐标（可另取负号）；这些常数均在 $\mathbf F_{p^2}$。每个提升的平方都是 $W\mapsto-W$，所以阶八分裂群为四元数群 $Q_8$：中心核为 $\{\pm1\}$，商为二挠四群，三个非零陪集的元素全为四阶。中心层 $W^4=1+4t^3$ 在三二挠及 $O$ 各分歧二，因为 $y$ 在三个有限点各有单零，在 $O$ 有三阶极。该二次延拓非平凡且光滑正规化属三，Riemann–Hurwitz 给 $2g-2=4$。这些四点全在 $[2]$ 下映到 $O$；对原有限正则纤维没有增加分歧。R1486.8 已给四条无向线；(4) 固定的是此前保留的有向中央层。

## 3. 在实际 SS 纤维上，这个中心符号等于 Gram 的反射相位

对每个 $P(\beta)=0$，在 $E_0$ 上取 $B=\beta$ 的任一升点。由 R1258/1478，$\beta,1-\beta$ 都是 $\mathbf F_{p^2}$ 中的立方，这三个升点全部定义在该域。R1259.5 的 $\epsilon_\beta=K_\beta^{p-1}\in\{1,-1\}$。以下在同一纤维确定它的有向来源。

在真实恒判别式联络中记 $\mathfrak h=UP(B)/\gamma,\ c=-1/(2\kappa),\ D=d/\omega_0$，纤维微分为 $\omega_f=dx/(2Y),\ \eta=x\omega_f$。原 R1486.10 给 $\nabla_D\omega_f=c\eta,\ \nabla_D\eta=(cL_f/3)\omega_f$。写 $F_{\rm rel}$ 为该族的相对 Frobenius，撇表目标的 Frobenius 拉回标架。特殊纤维的 de Rham 映射严格为
$$
 F_{\rm rel}^*\omega_f'=0,\qquad
 F_{\rm rel}^*\eta'=\mathfrak h\,\eta-(D\mathfrak h/c)\omega_f .   \tag{5}
$$
确实相对 Frobenius 杀掉正则微分；其在 $H^1(\mathcal O)$ 上是正则微分 Cartier 的 Serre 对偶，所以第二列的 $\eta$ 系数是字面 Hasse 标量 $\mathfrak h$。两标架的 $\langle\omega_f,\eta\rangle$ 相同：在 $-x/Y$ 参数有 $\omega_f=(1+\cdots)dt,\ \eta=(t^{-2}+\cdots)dt$，给固定符号的单位。源标架撇列由基 Frobenius 拉回，在特征 $p$ 的联络下水平；$F_{\rm rel}^*\eta'$ 水平，依 $\eta$ 槽恰定出显示的 $\omega_f$ 系数。故 (5) 是实际 Frobenius 列，未将 $p$ 曲率本身当作 Frobenius。

在 SS 处记 $s=-D\mathfrak h/c\ne0$。在该椭圆及其两次共轭的晶体上用提升上述 de Rham 标架的杯积规范基。相对 Frobenius 拉回的第一列为 $p(A,C)$，第二列模 $p$ 为 $(s,0)$。因为同源度 $p$ 乘杯积、两个基的杯积规范一致，行列式为 $p$，所以 $C\equiv-1/s\bmod p$。下一共轭层的相应系数是 $-1/s^p$，因此真正 $p^2$ 次 Frobenius $\pi$ 满足
$$
 \pi^*\omega_f/p\equiv -s^{1-p}\omega_f\pmod p .                  \tag{6}
$$
这是先用两个整晶体矩阵再除以 $p$ 所得。在 SS 椭圆，$[p]$ 纯不可分、次数 $p^2$，而 $\pi$ 也是；两者相差一个保原点自同构 $\alpha$：任一这个次数的纯非分子域恰是原曲线函数域的 $p^2$ 次幂域。取 $\pi=[p]\alpha$，则它在整 $H^1_{\rm cris}$ 的除 $p$ 映射就是 $\alpha^*$，因为群乘法 $[p]^*$ 在一阶上同于乘 $p$。R1486.13 给内部 $D\mathfrak h=-3K_\beta/\kappa$，故 $s=-6K_\beta$。由 (6) 得 $\alpha^*\omega_f=-\epsilon_\beta\omega_f$。在特征大于三时，保原点的椭圆自同构在微分上的角色忠实（短 Weierstrass 标架中的尺度），故 $\alpha=[-\epsilon_\beta]$，也覆盖中央 $j=1728$ 点。在两个 CM 标记 $D\mathfrak h=A_1/\kappa$，同样给 $s=2A_1\in\mathbf F_p^\times,\ \alpha=[-1]$。

因 $p\equiv-1\bmod3$，$\pi$ 在纤维的真实三挠上作用为 $\epsilon_\beta$。四条无向线均定义在 $\mathbf F_{p^2}$，由 (4) 的逆式，原同一点的全部四个半点亦在此域。其上的纵坐标 $W$ 被 $\pi$ 送为 $\epsilon_\beta W$，于是
$$
                y^{(p^2-1)/2}=\epsilon_\beta .                    \tag{7}
$$
这个算式保留了中央 $j=1728$ 的非零二挠基点；两个 CM 标记单独有正号。它是实际物理纤维在该 SS 点的 $p^2$-Frobenius，未识别成普通开集所选 $p$-同源的目标扭号。

此外每个内部半点的 $(1+y)/2,(1-y)/2$ 都是 $\mathbf F_{p^2}$ 中的立方。确实 R1486.9 的 Fermat 度三同源将 $b^3+s^3=1$ 送至 $B=b^3,\ 1-B=s^3,\ U=\gamma b s$，原基点已在其有理像内（取一立方根，另一由乘积定）。有理点上的余核被三所杀，由对偶同源与原同源复合 $[3]$ 即证。因为 $[2]H$ 在像内，$H$ 亦在像内。内部点 $\beta\ne0,1$ 的四个 $y$ 均避开 $0,\pm1,\pm3,\infty$，并且彼此不同：若同 $y$ 则半点至多相差 $t\mapsto\zeta_3t$，但内部基点 $u\ne0$ 不固定。四个 $y$ 恰为 $\varphi(y)=\beta$ 的所有根。

## 4. 撤去 $w^p$ 后的四点公式

记
$$
 a_+=(y+1)^a,\quad a_-=(y-1)^a,\qquad y^\dagger=(a_+^3-a_-^3)/2-y .
$$
两 $a_\pm$ 均在 $\mathbf F_p^\times$：上节立方性及底域常数 $2,-2$ 是立方，给 $a_\pm$ 为立方根的范数。展开 $a_+^3-a_-^3=(y+1)^{p+1}-(y-1)^{p+1}$ 得 $y^\dagger=y^p$。这里未假定半点本身在 $\mathbf F_p$。

R1376.1 的完整倍二公式，在此正是
$$
 L_4(\varphi(y))=2^{2-a}\,
      \frac{(y+1)^a+(y-1)^{2a-1}}{(y+3)y^m}.                     \tag{8}
$$
其第二项包含原首次 Gauss 分母共振所加的高尾。为了在 (1) 中逐层求导，先在整个函数域上置 $t_+=a,\ t_-=2a-1$ 和
$$
 D_\pm=\frac{y(y-1)(y+3)}{(y-3)^2}
       \left(\partial_y+\frac{t_\pm}{y\pm1}-\frac m y-\frac1{y+3}\right),
 \qquad H_{\pm,r}=(D_\pm-N)_r(D_\pm+k)(D_\pm+a)\,1 .
$$
这里 $\varphi/\varphi'=y(y-1)(y+3)/(y-3)^2$，括号内是对 (8) 两个完整乘因子作对数导。故绝不能在求导前因 $a_\pm$ 的节点评价固定而删除 $t_\pm/(y\pm1)$。所有显示分母在内部半点均为单位。令
$$
 L_r(y)=\frac{2^{2-a}y^m}{(y^\dagger+3)ka(-N)_r}
 \left(a_+H_{+,r}(y^\dagger)
   +\frac{a_-^2}{y^\dagger-1}\,H_{-,r}(y^\dagger)\right).
$$
则原 $S_j$ 有无裸 Frobenius 幂的读法
$$
 \boxed{\quad
 S_j=C_j\left\{\frac{w(1)}{P_0}+
   \frac14\sum_{P(\beta)=0}\frac{w(1-\beta)}{K_\beta}
          \sum_{\varphi(y)=\beta}L_r(y)\right\}. \quad}           \tag{9}
$$
确实 (1)、(8) 给 $d_j(1-\beta)^p/C_j=\epsilon_\beta L_r(y)$，用了 $(y^{-m})^p=\epsilon_\beta y^m$、$(y^p-1)^{2a-1}=a_-^2/(y^\dagger-1)$。与此同时 $K_\beta^p=\epsilon_\beta K_\beta$。在R1502.7的 $S_j$ 定义上重标整个 $\beta\mapsto\beta^p$，这两个实际符号逐节点抵去；同一 $\beta$ 的四个半点给相同的 $L_r$，故取平均。附加的 $B=0$ 项沿原标记保持为 $C_j w(1)/P_0$，没有对该处有极的分式作求值。

完整式 (9) 的各权仍依真实节点与四个有向层的输入。本文没有从两个符号的消去推出 (3) 不可能，也没有从原 $L_4$ 在两个问题中出现便将其 Beta 配对认成 canonical Gram。

**来源。** R1259.4–5、R1262.5、R1279、R1372、R1376.1、R1486.5–13、R1500–1502；全文纸证。