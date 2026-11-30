# R1596　原 P3 全窗的判别式二整阶、坏素数带权对合与两端角色

2026-11-30，会话 Astra-serre-24b8836b-20261126，o1_theta_resume / root。全文纸证。

**状态：已证明原全部标记的整阶读取、坏素数带权对合和真实两端角色；指定常数槽与主问题仍未闭合。**

取 $p=6k-1\equiv11\bmod12,\ p>37$ 素，$K=\mathbf Q(\zeta)$，$\zeta^2+\zeta+1=0$，$\lambda=1-\zeta,\ d_0=\zeta-\zeta^2=c/48,\ d_0^2=-3$。$r^3=1/c,\ c^2=-6912,\ C_p=-2/(rc^{2k}),\ T=q^{1/12},\ A_\eta=\eta^2$ 均用原 Tate 尖。$S_j$ 是 R1593 的全段原标记读数，保留 $B=1$。

## 1. 循原位符号升到判别式二整阶

写 $O_K=\mathbf Z[\zeta],\ O=O_K+O_K{\bf j}$，其中 $\mathbf j^2=-2,\ \mathbf j x=\bar x\mathbf j$，约化范数 $N(x+y\mathbf j)=Nx+2Ny$。R1556.(2) 的真实 $[T^{3pn}](A_\eta I_G)$ 是 $-1/(144r)$ 乘
$$
 \sum_{Nx+2Ny=3pn}\epsilon_2(x)\chi_\lambda(xy)
  \{(1-d_0)-(1+d_0)(-1)^{Ny}\} y^{\,2p-1}.
$$
只需 $n$ 奇、$3n<p$。$\chi_\lambda$ 是 $\mathbf F_3^\times$ 的符号，$\epsilon_2(v(1+2h))=(-1)^{\operatorname{Tr}_{4/2}(\zeta h)}$，$v\in\mu_3$；两者于非单位延零。范数被三整除迫 $x,y$ 模 $\lambda$ 同为零或均非零。后者配 $y$ 与 $-y$，因幂奇、符号反转，两项相等；故取 $x\equiv y\bmod\lambda$ 去掉 $\chi_\lambda$ 并乘二。均为零的一支现在可以全补回，因为 $x\mapsto-x$ 保其余因子且 $\epsilon_2(-1)=-1$。置
$$
 \mathscr H=(1+\mathbf j)^{-1}\{x+y\mathbf j\in O:x\equiv y\bmod\lambda\},\qquad
 E(x,y)=\epsilon_2(x)\{(1-d_0)-(1+d_0)(-1)^{Ny}\}.
$$
遂得 $-1/(72r)$ 乘 $\sum_{Nv=pn}E(x,y)y^{2p-1}$，其中 $x+y\mathbf j=(1+\mathbf j)v$，$v\in\mathscr H$。

$(1+\mathbf j)O$ 满足该同余，在 $O$ 指数九；同余格在 $O$ 指数三。取 $u=(\lambda-\bar\lambda\mathbf j)/3$，则 $(1+\mathbf j)u=\lambda$，故 $\mathscr H=O+\mathbf Zu$。模 $O$ 有 $u\equiv\lambda(1+\mathbf j)/3$，$\zeta u,u\zeta\equiv u,\ \mathbf j u\equiv-u,\ u\mathbf j\equiv u$（$\bar\lambda=3-\lambda,\ \lambda^2\in3O_K$）。又 $\operatorname{tr}u=Nu=1$，$u^2=u-1$；故乘法及标准四元数共轭封闭。$O$ 的约化迹配对在 $1,\zeta,\mathbf j,\zeta\mathbf j$ 上分两二阶块，行列式绝对值 $3\cdot12=36$；指数三后 $\mathscr H$ 的约化判别式为二。也可将其写成所有 $a+b\mathbf j$，$a,b\in\lambda O_K/3$ 且 $a-b\in O_K$：两者逐一同余于 $0,\lambda/3,2\lambda/3$。

对每个正奇数 $l$ 有 $\#\{v\in\mathscr H:Nv=l\}=24\sigma(l)$。确若 $r_O(l)=\#\{v\in O:Nv=l\}$，配两非零剩余支，均被 $\lambda$ 整除的一支除 $\lambda$，所求为 $(r_O(3l)+r_O(l))/2$。R1556.(3) 给 $r_O(l)=6(\sigma(l)+3\sigma(l/3))$，并用 $\sigma(3l)+3\sigma(l/3)=4\sigma(l)$，非整数下标为零。特别单位群大小为二十四。局部指数三为奇，$\mathscr H/2=O/2=\mathbf F_4+\mathbf F_4\mathbf j$，$\mathbf j^2=0$，有十二个单位，由第一坐标非零判定。整单位向此群的核只有 $\pm1$：写 $e=1+2v$，$Ne=1$ 给 $\operatorname{tr}v=-2Nv$，由 $(\operatorname{tr}v)^2\le4Nv$ 得 $v=0$ 或 $-1$。所以满射。

每个左单位轨及每个右单位轨因此都有唯一规范代表
$$
 t=a+b\mathbf j\equiv1\bmod2,\qquad \epsilon_2(a)=1 .             \tag{1}
$$
两同余按分母三在二处的单位读取。先由满射得 $t\equiv1$，再以 $\epsilon_2(-1)=-1$ 分两符号。规范元素的积仍规范：第二坐标均偶，故积的第一坐标模四为两第一坐标之积。对任一整单位 $h$，$hth^{-1}$ 仍满足 (1)：写 $t=1+2v$，$v$ 在 $\mathscr H/2\to\mathbf F_4$ 的像在共轭下不变，正是 $\epsilon_2$ 所读的模四位。记 $\mathcal N_l$ 为全部 (1) 的范数 $l$ 元素，故有 $\sigma(l)$ 个。

## 2. 全短窗及一、三两个实际末端

在惰性 $p$ 上 $\mathscr H/p=O/p=M_2(\mathbf F_p)$，用 $\mathbf F_{p^2}$ 上 $\mathbf j(x)=\nu x^p,\ \nu^{p+1}=-2$（R1556）。$t\in\mathcal N_p$ 给非零秩一矩阵。同像线的 $t,t'$ 满足 $\operatorname{adj}(t)t'/p\in\mathscr H^\times$，故在 (1) 下相同；同核线亦然。由计数 $p+1$，两个投影各遍历全射影线。给 $Nv=pn,\ n<p$，核线唯一给 $t$，$v=zt$，$z=v\operatorname{adj}(t)/p\in\mathscr H,\ Nz=n$。像线同样可用于左提取。若 $v$ 已规范，$z$ 也规范（$t$ 在二处可逆，按 (1) 作除法），所以两种规范因子分解都唯一。

令 $\mathcal C=\{s\in\mathbf F_{p^2}^\times:s^{p+1}=-1/2\}$。对 $t=a+b\mathbf j\in\mathcal N_p$，$a,b$ 模 $p$ 均非零，$s_t=b/\bar a\in\mathcal C,\ W_t=a^2/\bar a$。$s_t$ 等价于像线：每个非零像元素 $v$ 满足 $v^{p-1}=\bar a/(b\nu)$。故 $s_t$ 恰遍历 $\mathcal C$。写 $(1+\mathbf j)z=x_0+y_0\mathbf j$。右乘 $t$ 后 $x=x_0a-2y_0\bar b\equiv x_0a\bmod4$，$y=x_0b+y_0\bar a\equiv y_0\bmod2$。故 $E(x,y)=E(x_0,y_0)$，保全原二标记。又 $y=\bar a(y_0+x_0s_t)\ne0\bmod p$，否则 $x=0\bmod p$，与 $Nx+2Ny=3pn<p^2$ 矛盾。得
$$
 [T^{3pn}](A_\eta I_G)=-\frac1{72r}\sum_{t\in\mathcal N_p} W_t R_n(s_t),\quad
 R_n(s)=\sum_{Nz=n}E(x_0,y_0)\frac{(\bar y_0-\bar x_0/(2s))^2}{y_0+x_0s}. \tag{2}
$$
分子来自 $y^{2p-1}=(y^p)^2/y$。前篇 R1552/54 的实际 $\Phi=G I_A$ 在 $0<i<p$ 满足 $\Phi_{pi}=-[T^{pi}]A_\eta I_G$，其除 $i=3\bmod6$ 外为零。故对 $2\le j\le k+1$ 有
$$
 S_j=c^k\sum_{i=1}^{6(k+1-j)+3}
 [T^{-i}]\,(b_{\rm Fer}d_j(B)/A_\eta)\,(C_p\Phi_{pi})^{1/p}.      \tag{3}
$$
这是 R1552 同一尖六分歧的原式，其证对任意 $\deg d_j=k+1-j$ 都适用。最大上界 $p-2<p$。特别 $S_{k+1}=c^kr(C_p\Phi_{3p})^{1/p}$，而 $S_k=S_{k+1}/15-7c^kr(C_p\Phi_{9p})^{1/p}/(5c)$，由 $d_k=1-7B/5,\ B=c^{-1}T^{-6}+1/2+O(T^6),\ b_{\rm Fer}/A_\eta=rT^{-3}(1+cT^6/6+O(T^{12}))$ 得到。式 (2–3) 同时覆盖 R1593 的全部 P2 折叠权及 R1502 的指定短行。

计算 $R_1$。$(x_0,y_0)$ 遍历 $Nx_0+2Ny_0=3,\ x_0\equiv y_0\bmod\lambda$。轴为 $(d_0e,0),\ e\in\mu_6$，$\epsilon_2(d_0)=-1$，六项合为 $-9/s^3$。余为 $(ev,v),\ e\in\mu_3,\ v\in\mu_6$，括号为二、$\epsilon_2(ev)=v^3$；合为 $12\sum_{e^3=1}(1-1/(2es))^2/(1+es)$。以 $x=es$ 展开 $(1-1/(2x))^2/(1+x)=1/(4x^2)-5/(4x)+9/(4(1+x))$，得
$$
 R_1(s)=81/(1+s^3)-9/s^3=72(1+s^3)^{p-1}\quad(s\in\mathcal C). \tag{4}
$$
$1+s^3$ 无零，否则 $(-1/2)^3=1$，与 $p>37$ 相反。式 (4) 在每个 $s$ 的范数恰 $72^2$。

## 3. 坏素数作用的每个简单零与准确余值

记 $d=2p-1$。对 $u=\alpha+\beta\mathbf j\in\mathcal N_n$（或任一整单位），置
$$
 c_u(x)=\bar\alpha-2\bar\beta x,\quad
 \phi_u(x)=(\alpha x+\beta)/c_u(x),\quad
 U_u^{(h)}f(x)=c_u(x)^h f(\phi_u(x)),\qquad T_n^{(h)}=\sum_{\mathcal N_n}U_u^{(h)} .
$$
这是齐次 $h$ 次作用，乘法次序在拉回时反向。$p\nmid n$ 时分母在 $\mathcal C$ 无零，$\phi_u$ 置换 $\mathcal C$。写 $D(x)=1+2x^{p+1}$，乘开得 $c_u^{p+1}D(\phi_u)=nD(x)$。圆上 $c_u^p=\alpha+\beta/x,\ \phi_u/x=c_u^{p-1}$，所以 $x^2 U_u^{(d)}f=c_u(\phi_u^2 f(\phi_u))$。对 $Nz=n$ 按左单位轨分成 $z=h u$。在 (2) 右边乘 $ut$ 时其像线从 $s_t$ 变为 $\phi_u(s_t)$，权从 $W_t$ 变为 $W_tc_u(s_t)^d$（第一坐标乘 $\alpha+\beta/s_t$，其共轭为 $c_u$）。$ut$ 整且满足 (1)，故其二标记照常消去，剩下是原单位轨 $h$ 的 $R_1$。得到 $R_n=T_n^{(d)}R_1$ 于 $\mathcal C$。它对 $s\mapsto\zeta s$ 不变，因 $\zeta$ 共轭保持规范集、$3\mid d$。

对 $\mathcal C$ 上任意 $\mu_3$ 不变函数 $F$ 定义原坏素数齐次读数
$$
 V_F(x)=\sum_{t\in\mathcal N_p}F(s_t)c_t(x)^d,\qquad P_F(x)=V_F(x)/D(x).
$$
每个 $t$ 都有 $x c_t(x)^p-s_tc_t(x)=-b_tD(x)$，用 $2b_t\bar b_t=-a_t\bar a_t$ 即得。平方除 $c_t$，按 $t\mapsto\zeta t\zeta^{-1}$（$s_t,b_t$ 同乘 $\zeta^2$ 而 $a_t$ 不变）求和，两项 $\sum s_t^2c_t F(s_t)$、$\sum s_tb_tF(s_t)$ 恰零。得有理函数恒等
$$
 x^2 V_F(x)=D(x)^2\sum_t b_t^2 F(s_t)/c_t(x).                     \tag{5}
$$
$N a_t\equiv p\equiv3\bmod4$ 因 $b_t$ 偶，故 $\epsilon_2(\bar a_t)=-1$。规范对偶 $t^\#=-\operatorname{adj}(t)=(-\bar a_t)+b_t\mathbf j$ 属 $\mathcal N_p$，$(t^\#)^\#=t$，$s_{t^\#}=-b_t/a_t=\bar a_t/(2\bar b_t)$ 正是 $c_t$ 的零点。各零点互异遍历 $\mathcal C$。所以 (5) 给真多项式 $P_F\in\mathbf F_{p^2}[x^3],\ \deg_x P_F\le p-2$，不变性亦由共轭置换直接见。由 $D'(s)=-1/s$ 于圆上，取极限逐点得
$$
 P_F(s_{t^\#})=\frac{b_t^2 F(s_t)D'(s_{t^\#})}{-2\bar b_t s_{t^\#}^2}
             =W_tF(s_t),\qquad W_{t^\#}W_t=-Na_t.                 \tag{6}
$$
这是圆对三次单位取商后的 $(p+1)/3$ 维函数空间到同一空间的可逆算子；平方逐点乘 $-Na_t$（$Na_{t^\#}=Na_t$）。取 $F=R_1$ 时 (4),(6) 给 $\gcd(P_{R_1},D)=1$，$V_{R_1}$ 在全部 $p+1$ 点各恰单零。指定常数槽是 $V_F(0)=P_F(0)=\sum W_t F(s_t)$，因为 $c_t(0)^d=W_t$；它不在这些圆点之内。

## 4. 两端的投影与保留的角度权

在上述不变函数上定义
$$
 \mathcal B(F,G)=\sum_t s_{t^\#}^3W_t F(s_t)G(s_{t^\#})
   =-\sum_t\frac{b_t^3}{Na_t}F(s_t)G(s_{t^\#}).                   \tag{7}
$$
交换 $t,t^\#$ 保第二权，各三元轨内相同且单位，所以配对对称、非退化。令 $F_0(s)=s^{-3}$，则 $\mathcal B(F,F_0)=P_F(0)$。

对奇 $n<p$，两种规范因子分解给 $V_{T_n^{(d)}F}=T_n^{(d)}V_F$；可任选 $F$ 的次数 $\le p$ 的圆插值，再作齐次 $d$ 次，在秩一矩阵上该作用恰是定义的 $V_F$。故 $P_{T_n^{(d)}F}=nT_n^{(p-2)}P_F$。上述式也适用于保持 $\mu_3$ 不变子空间的整单位作用之和（此时 $n=1$），因 $\mathcal N_p$ 在单位共轭下稳定。源的 $s^2G$ 所受作用是乘 $c_u$ 再代 $\phi_u$；靶的 $sP_F$ 受乘 $c_u^{-1}$ 再代入。式 (7) 即两者在圆上逐点相乘之和。换元用 $c_{\operatorname{adj}u}(\phi_u)=n/c_u$，而 $\chi_{-4}(n)\operatorname{adj}u$ 是规范代表（$Na_u\equiv n\bmod4$），于是
$$
 \mathcal B(T_n^{(d)}F,G)=\chi_{-4}(n)\mathcal B(F,T_n^{(d)}G).     \tag{8}
$$

取三个实际单位 $h_e=d_0(1+e\mathbf j)/3,\ e^3=1$，其两坐标同余模 $O_K$ 且在 $\lambda O_K/3$，故在 $\mathscr H$。令 $\mathcal A=\sum U_{h_e}^{(d)}$。共轭 $\zeta$ 置换三者，所以保上述空间。$h_e^2=-1$，不同两者反交换：纯四元数标量内积为 $(3+6\operatorname{Re}(e/\tilde e))/9=0$。于是 $\mathcal A^2=-3$。对 (7) 同样换元，$\operatorname{adj}h_e=-h_e$，$d$ 为奇数，故 $\mathcal A$ 反自伴。规范 $\mathcal N_n$ 共轭不变，又给 $\mathcal A T_n=T_n\mathcal A$。在一次作用的规范下 $s^2 F_0=1/s$，而
$$
 U_{h_e}^{(1)}(1/s)=\frac{d_0}{3}\frac{(1-2s/e)^2}{s+e}.
$$
其多项式部分为 $(d_0/3)(4s/e^2-8/e)$，合三项恰消，余为 $3d_0/(s+e)$。由 $s^2 R_1=-9/s+27\sum_{e^3=1}1/(s+e)$ 得同一真实源的投影
$$
 R_1=-9(I-\mathcal A/d_0)F_0,\qquad
 \sum_t W_t R_n(s_t)=
 \begin{cases}
 -9\mathcal B(T_n F_0,F_0),&n\equiv1\bmod4,\\
 (9/d_0)\mathcal B(\mathcal A T_n F_0,F_0),&n\equiv3\bmod4 .
 \end{cases}                                                       \tag{9}
$$
这里 $T_n=T_n^{(d)}$。确由 (8) 和反自伴性，两个二次读数各在相反同余类严格为零。尤其 $n=1$ 只余 $-9\sum_t(Na_t)^2/b_t^3$。其中整坐标 $t\in O$ 的子和亦消：$t\mapsto(-\bar a_t)-b_t\mathbf j$ 保整坐标、规范和范数但翻转该项；在分母三的轨上不使用这一步。

$n=3$ 的全部代表为 $-d_0$ 和 $(d_0/3)(1-2e\mathbf j)$（$e^3=1$）。这些坐标在 $\mathscr H$（后者第二坐标同第一坐标模 $O_K$），均 $\equiv1\bmod2$，$\epsilon_2(-d_0)=\epsilon_2(d_0/3)=1$；范数三、互异，由 $\#\mathcal N_3=4$ 即全。故
$$
 R_3(s)=d_0 R_1(-s)-\frac{d_0}{3}\sum_{e^3=1}
       \frac{(1-2e/s)^2}{1+4s/e}\,R_1\!\left(\frac{2e-s}{1+4s/e}\right).
$$
三个可变乘子是完整角度权。式 (9) 在这个端只消轴部，仍留全四邻居。亦可取良三的平方：$\mathscr H/3$ 的迹配对非退化使 Jacobson 根基为零（任一根基元与任意元的积幂零，其正则迹即二倍约化迹为零）。又 $\mathbf j\zeta-\zeta\mathbf j=-d_0\mathbf j\notin3\mathscr H$，有限非交换半单四维代数只可能是 $M_2(\mathbf F_3)$。每个规范范数三矩阵都非零秩一，同像或同核线又由相差整单位判唯一。四个代表各平方为 $-3$；其余十二个乘积不被三整除，且由像线、核线标定，两两不同。由 $\#\mathcal N_9=13$，恰得 $T_3^2=T_9-9I$，因多计三次 $-3$，它在奇权 $d$ 的作用为 $(-3)^d=-3\bmod p$。此递推没有替代式 (9) 的实际 $n=3$ 输入。

**范围。** R1556 的两局部特征和完整 theta 卷积、R1552/54 的绝对 Cartier 给 (2–3) 的来源。R1569 的另一母矩用 $Nx+4Ny$ 格及 $7\bmod12$ 槽；这里升格的是原 $Nx+2Ny$，读取 $3n$ 槽。(6) 的圆上单位、(9) 的角色消去及 (3) 的两个实际末端没有单独确定 (3) 的两个指定低行或 R1593 的整个仿射约束。所有测试的尖端、Frobenius 与 $B=1$ 均保留。

**根复核。** root 全读 R1552、R1554、R1556 的原标记、全部短窗口和范数 theta 恒等，逐项核本篇整阶闭合/指数、24单位及模四规范、两侧唯一因子分解、$R_1$ 全24项、坏素数多项式恒等与每个节点值、配对的对称非退化、良奇自伴符号、三个真实单位投影和 $T_3^2$ 的全部13个范数九代表。升格式中的字面乘积已核为 $(1+\mathbf j)u=\lambda$。所有步骤为纸证，未执行数学程序；圆上可逆性不代圆外常数槽非零。
