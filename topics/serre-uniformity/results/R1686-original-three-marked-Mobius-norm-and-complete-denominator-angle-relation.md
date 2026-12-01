# R1686　原 Möbius 分子的三标记范数、恰好 $2s$ 的深度与全分母角等式

2026-12-01，纸证。取 R1336–37、R1361、R1366、R1614、R1684 的同一四个 $d$、同指标 $B_p=|Z|^p>1$ 及有理二标记，$p\equiv11\bmod12$，$p$ 在 $\mathbf Q(\sqrt{-d})$ 惰性。取充分大的 $p$，尤其 $p\nmid 6dA$，其中 $A=X(P)=8,80,440,53360$。本篇对同一个实际 Möbius 点算出：
   
* R1684 中 $C=(a^\circ)^{12}$，$a^\circ=|a|/d^{v_d(a)}$，$a/b=x_F$ 为该篇最简短式横坐标。其费马商条件在 $\beta_F=0$ 时由原标记自动满足。
* 若 $\beta_F=0$ 且全部原分母位为负，将 $a_\ell=0$ 延至 $N\setminus B$，则在 $\mathbf F_p$ 中
$$
        \boxed{\quad\sum_{\ell\in N}m_\ell(3a_\ell^2-1)
                          \frac{\ell+1}{p}=0.\quad}                  \tag{1686.1}
$$
所取整数 $(\ell+1)/p$ 仅在最后约化。这行不含原 Möbius 分子或三个坏素的校正。保留所有权为零及异项相消的情形。

## 1. 同一实际二根坐标的迹与范数

令 $\pi=\sqrt{-3}$、$E_0:Y^2=X^3+1$，$T=(0,1)$。记 $Q_i=(x_i,y_i)$ 为 $\pi Q_i=P$ 的三个解，由 $T$ 平移排列；$\smash{Q_i'=(x_i',y_i')=[-p]Q_i}$。$[-p]T=T$，所以靶端取同一顺序。$H=\mathbf Q(A_d[2])$ 包含 $Q_i,Q_i'$。R1366 §1 给
$$
 x_i^3+3A x_i^2+4=0,\quad
 \prod_i x_i=\prod_i x_i'=-4,\quad u_i=-x_i^3/4\in\mathcal O_H^\times.
$$
第二个三根积对靶端由同一 $\pi$ 坐标公式（将 $P$ 换为 $[-p]P$）。各坐标分母下述皆非零：$P$ 非挠，若 $y_i'=y_i$ 则 $[-p]Q_i=[\zeta_3^j]Q_i$，亦将令 $P$ 挠。

在 $M_d$ 取 $G$ 的符号使原固定参考的 $y$ 标记一致（若翻 $G$，两套标记同时运输）。固定 $c_0$ 为 R1366 §1 的 $c_0^2=-4d,\ c_0\pi=2\sqrt{3d}$。对锚点 $(x_i,y_i)$，参考曲线 $A_d$ 的三个横坐标在同一短式为
$$
       \frac{c_0}{6x_i}\big(y_i,\ (3-y_i)/2,\ (-3-y_i)/2\big).
$$
这正是 R1366 的 $w_i/6$；由 R1337，$G=\pm P_0$，可用实际参考的短式，整体取负的扭号不改求无穷像的源横坐标。靶端三个坐标相同地用 $Q_i'$ 替换，并乘 $t_0 B_p$。为核这一步，R1550.(KC.6) 后的参考短式取 $c_4=4x([-p]G)B_p^2,\ c_6=8y([-p]G)B_p^3$，其三根正是未清分母三根各乘 $B_p$；其判别式 $-d^3B_p^6$。实际 $F$ 采用 R1684 的极小长式化短式。两者有同一 $j\ne0,1728$，故两套短式的 $c_4,c_6$ 比为 $t_0^2,t_0^3$，其中 $t_0\in\mathbf Q^\times$（取两比之商）。任一原正负 $c_6$ 差已计入 $t_0$。由 R1614 §1–2 的原极小 $\Delta$ 可知 $t_0=\pm1$ 或 $\pm d$，$D_d=3+6v_d(t_0)$。这些三根与源的配对为真正的原配对：$c_0$ 的 Galois 号与 $y_i$ 的公共反号相抵，$[-p]$ 与该作用相容；全 $S_3$ 在三个非零二挠上的自中心化子为一，故两个等变配对必相等。

写 $\lambda=(1+y_i)/2,\ \lambda'=(1+y'_i)/2$。分别把第2、3个横坐标送到 $1,0$，第1个即 $\lambda,\lambda'$。唯一送 $\lambda\mapsto\lambda'$, $1\mapsto1$, $0\mapsto0$ 的射影变换在无穷点的值为 $\lambda'(1-\lambda)/(\lambda'-\lambda)$。恢复靶坐标：
$$
   x_F=\frac{t_0c_0 B_p}{12x_i'}
            \frac{\phi_i}{y_i'-y_i},\qquad
                \phi_i=3-y_i'^2-2y_i y_i'.                         \tag{1686.2}
$$
这是原实际 $x_F$；源端的仿射坐标调整保持无穷点。

以下令 $e=p^2-1$，$c_p=\Psi_p(2)$，$\delta_i=\Psi_p(x_i)/c_p$，$D=\Psi_p(P)/c_p=\pm B_p$。R1366.(TU.3) 给 $\prod_i\delta_i=D$。在同一 $E_0$ 上 $\Psi_\pi=\pi X$ 有首项 $\pi t^{-2}$，其中 $t=-X/Y$。比较 $\Psi_p([\pi]Q)\Psi_\pi(Q)^{p^2}$ 与 $\Psi_\pi([p]Q)\Psi_p(Q)^3$ 的除子、在 $O$ 的首项 $p\pi t^{1-3p^2}$，两者完全相等。因 $c_p^2=2^{2e/3}3^{e/2}$ 且 $24\mid e$，得
$$
      x_i'\delta_i^3=x_i u_i^{e/3}D.
$$
故置 $n_i=\delta_i^6\phi_i,\ d_i=\delta_i^3(y_i'-y_i)$ 后，(1686.2) 成为
$$
 x_F=\frac{t_0c_0}{12x_i u_i^{e/3}}\frac{B_p}{D}\frac{n_i}{d_i}.       \tag{1686.3}
$$
$\prod_i n_i$ 是非零有理数：Galois 只置换 $x_i$，对源、靶 $y$ 同时可能取反；非零亦由 $v_p(x_F)<0$。

还能直接看清这个范数的有理立方根。令 $J=\frac13\sum_j x_j'/x_j\in\mathbf Q$。对每个锚点，R1366 的加法给 $X(Q_i+T)/x_i=-1/\lambda,\ X(Q_i-T)/x_i=-1/(1-\lambda)$，靶同样成立。于是
$$
  3J=\frac{x_i'}{x_i}
        \left(1+\frac{\lambda}{\lambda'}+
                         \frac{1-\lambda}{1-\lambda'}\right)
       =-\frac{\phi_i}{x_i x_i'^2}.
$$
取三者积，得到 $\prod_i\phi_i=12^3 J^3$。从而
$$
                  \prod_i n_i=12^3 D^6 J^3.                          \tag{1686.4}
$$

## 2. 原分子的全部有限位及三个固定坏位

对 $q\nmid6d$，在 $H$ 的任意 $q$ 位以 $v_q(q)=1$。$E_0$ 好，$x_i,u_i,c_p$ 皆单位。若 $\delta_i$ 是单位，$Q_i'$ 有整坐标，$n_i,d_i$ 都整，且当 $d_i$ 有正赋值时，$\phi_i\equiv-3x_i^3$ 为单位。若 $v_q(\delta_i)=h>0$，则 $q\ne p$，且 $Q_i'$ 的形式深度正是 $h$，由 R1366 §2 的同一整除法函数在原单挠因子处的首单位。于是 $v_q(y'_i)=-3h$ 且 $y_i$ 整，$n_i,d_i$ 都是单位。在 $p$，R1366 已给 $\delta_i\equiv1\bmod p$。由 (1686.3) 的其它因子均为单位和 $a/b$ 最简可知，对每个这样的 $q$，
$$
                     v_q\Big(\prod_i n_i\Big)=3v_q(a).                \tag{1686.5}
$$
包括 $q\mid Z$，没有因那里 $Q_i'$ 可能在无穷点而误判公因子。

在 $2,3,d$ 用 R1361、R1366 的好缩放，$\delta_i$ 在三处都是单位。仍以有理素数赋值一。

* 在 $2$，$v_2(x_i)=2/3$。写 $X=2^{2/3}\widetilde x,\ Y=2\widetilde y+1$。源 $P$ 的约化有 $\widetilde x=0$，是 $\ker\pi$ 中的非零点，故 $[3]\bar Q_i=0$；$p\equiv-1\bmod3$ 给 $\bar Q_i'=\bar Q_i$。二者有限，由好式得 $v_2(w_i)>1$，其中 $w_i=y_i'-y_i$。$\phi_i=-3x_i^3-4y_iw_i-w_i^2$ 的赋值恰为 $2$。对 (1686.3)，$v_2(t_0c_0/12)=-1$，$v_2(x_F)=-1-2/3+2-v_2(w_i)<0$。故 $2\nmid a$，$v_2(\prod n_i)=6$。实际 $F$ 在二好，$A_d$ 在二好超奇异且迹零；原模三给 $a_2(F)\equiv0\bmod3$，Hasse 界迫其为零。极小长式的 $a_1$ 为偶数，故 $b_2/12=(a_1^2+4a_2)/12$ 在二整，R1684 的 $e_2=0$。
* 在 $3$，$u^4=3,\ X=u^2\widetilde x-1,\ Y=u^3\widetilde y$。$x_i+1\in3\mathcal O$，所以原三点都约化为好式的 $(0,0)$ 二挠，$Q_i'$ 也如此。于是 $v_3(y_i),v_3(y_i')>3/4$，$v_3(\phi_i)=1$。$v_3(t_0c_0/12)=-1,\ v_3(x_i)=0$ 给 $v_3(x_F)=-v_3(w_i)<0$，故 $3\nmid a$，$v_3(\prod n_i)=3$。原 $F$ 在三好，$F[3]\simeq A_d[3]$ 的同一二级基本惯性角色排除普通约化（R1336 §2）。极小长式配方后的三次式二次项 $b_2/4$ 模三是 Hasse 不变量，所以 $3\mid b_2$ 且平移 $b_2/12$ 在三整，$e_3=0$。
* 在 $d$，源 $\bar P$ 是有限二挠，故 $[6]\bar Q_i=0$。$-p\equiv1\bmod6$ 给 $v_d(w_i)>0$，而 $x_i$ 是单位，故 $v_d(\phi_i)=0$。由 (1686.3)，$v_d(x_F)=v_d(t_0)+1/2-v_d(w_i)<D_d/6$。R1684 对好缩放坐标的实际校正遂为 $e_d=-12v_d(a)$，不需忽略该处的 $3/9$ 分支。

定义 $\epsilon_0=\operatorname{sgn}(\prod_i n_i)$。三固定素的计算与 (1686.5) 一起给精确有理等式
$$
 \left|\prod_i n_i\right|=12^3(a^\circ)^3,\qquad
           \frac{\epsilon_0 a^\circ}{|Z|^{2p}}
           =J=\frac{x_i'^3-2+2y_i y_i'}{3x_i x_i'^2}.                 \tag{1686.6}
$$
这已固定实符号，未从理想等式留下未定单位。R1684 的 $C$ 同时成为 $(a^\circ)^{12}$。

## 3. 原始差的首项及留一全域行

在任一固定 $p$ 位，$W=[-p-1]Q_i$ 与 $i$ 无关。R1614.(M3) 的深度是 $s=v_p(t(W))\ge1$；令 $\tau=t(W)$。取 $Q_i'=Q_i+W$，在好模型上以 $Q_i$ 平移的形式加法系数整。因 $\omega=dX/(2Y)$、不变导子 $D_0X=2Y,D_0Y=3X^2$ 且其对数参量等于 $\tau+O(\tau^5)$，逐次求导给
$$
 J=\tfrac13\sum_i\left(1+2(y_i/x_i)\tau+3x_i\tau^2+O(\tau^3)\right)
                  =1-3A\tau^2+O(\tau^3).
$$
余项属于 $\tau^3\mathcal O_{H_w}$。一次项消失，因 R1366 的 $c_0y_i/x_i$ 恰是无二次项的二除三次式的根。二次项用 $\sum_i x_i=-3A$。故
$$
 v_p(\epsilon_0 a^\circ-|Z|^{2p})=2s,\qquad
 \overline{\frac{\epsilon_0 a^\circ/|Z|^{2p}-1}{p^{2s}}}
            =-3A\,\overline{\tau/p^s}^{\,2}\ne0.                       \tag{1686.7}
$$
在未分歧二次 $H_w$，Frobenius 对 $y_i$ 的共同符号为负（$c_0^2=-4d,\ (-d/p)=-1$），对 $Q_i$ 还可置换加上同一三挠轨中的平移；$p+1$ 杀该平移。因此 $\sigma W=-W,\ \sigma\tau=-\tau$。$\overline{\tau/p^s}$ 非零且迹零，其平方是 $\mathbf F_p^\times$ 的非平方。(1686.6–7) 不使用 $\beta_F=0$。

现在假 $\beta_F=0$，则 $s\ge3$，因而 $\log_p C\equiv24p\log_p|Z|\bmod p^3$。代入 R1684.(1684.1) 第二式，并以 $\overline{\log_p|Z|/p}=\sum_{\ell\in N}m_\ell h_\ell,\ h_\ell=-\overline{(\ell+1)/p}$、$r_\ell^2=9m_\ell^2a_\ell^2$，即得 (1686.1)。对 R1675 §3 任一可用的 $T=C_1\cup Q$ 及固定共同向量 $\mathcal V$，原全域导数行化为
$$
 \sum_{i\in B}\frac{h_i}{m_i}K_{T\setminus i,p}
                 =3\left(\sum_{i\in N}m_i h_i\right)\mathcal V .
$$
这里 $Q$ 对所有 $i$ 相同；$s=3,4$ 和 $s\ge5$ 的选取预算仍分别为 $d(C_1)$ 与 $d(C_1)-1$。若 $\sum_{i\in N}m_i h_i\ne0$，则 $B$ 中确须有 $v_p(i+1)=1$ 的位，且其平方加权和非零。若它为零，等式要求活跃加权和为零而不保证有低阶位。R1675 的不同角质量下界尚不能排除这些完整相消。

## 独立核验与来源范围

O1 对冻结稿 98617044714e3987e6678d9c6d1593529f38cde1 全文独核 PASS；亲读 R1337、R1366、R1550.(KC.6)、R1614.(M1–3) 和 R1684。root 全文逐式终核，另亲读 R1336 §2 的实际好约化/模三惯性、R1361 §1 的全部固定位与除法常数。三根的同一排序由原 $S_3$ 标记核准；复合除法函数在 $O$ 的常数、$12^3J^3$ 的范数、$2,3,d$ 的全部精确赋值、$e_d$ 两个判别式分支及实符号均重新纸推。二处使用 $\bar P\in\ker\pi$，故 $\pi^2\bar Q_i=0$，这里比旧文仅给阶整除九的界更强且有原模型来源。

$J$ 的首项从同一个公共形式差 $W$ 求得，有限例外 $p\mid6dA$ 已明排。原换位的反号与三挠平移同时保留，才得 $\sigma W=-W$；未把三个 $Q_i$ 各自都当作同一换位的固定横坐标。实际角行中 $N\setminus B$ 的 $-m_\ell$ 项不可删。这里明确剔除 R1684 第一测试在原零支上的自动性，保留完整有权角行和全相消分支；没有从不同标签的数量推该和非零。全文纸证，无数学程序。
