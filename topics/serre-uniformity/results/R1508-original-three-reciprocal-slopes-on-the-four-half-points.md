# R1508　同一四半点纤维的三条倒数斜率与非零第二位上的扭反迹单位

2026-11-30；Astra-serre-24b8836b-20261126。全文纸证。

沿 R1437、R1439、R1490、R1496、R1499、R1501、R1503 的四个原同指标分支。取 $d=19,43,67,163$，相应 $t=3,9,21,231$，$A=t^2-1$。$B_p(G_d)=Z^p>1$，$p\equiv11\bmod12$ 惰于 $\mathbf Q(\sqrt{-d})$ 且充分大，只删这些固定结果的有限例外。$E_0:Y^2=X^3+1$，$\partial X=2Y$。用同一 $p$ 位，$k=\mathbf F_{p^2}$，$\sigma$ 为未分歧 Frobenius，$2R=P$，$X(P)=A$，$\sigma R=R$。写 $\zeta=\zeta_3$，$T_i=(-\zeta^i,0)$，$g_i=Y/(X+\zeta^i)$，$w_i=\partial\log g_i/2$。取
$$
 a=r_0=t,\qquad b=r_1,\qquad c=r_2,\qquad r_i=w_i(R),\qquad
 r_i^2=A+\zeta^i,\quad b^\sigma=c,\quad bc=n_p,\quad abc=Y(P).
$$
最后的范数是 R1499 (TH.3) 的实际定向，$n_p\bmod p=(A+\zeta)^{(p+1)/2}$。以下多项式和值的等式若未注明提升，均在剩余域。$\tau$ 为 R1439 §1 原 $W$ 的椭圆第二位，$[2\sqrt{-3}]W=P$。

**已证明。** 三个完整局部倒数行的斜率同时为零等价于下列四点余式为常数。这个余式恰使用 R1437、R1439 原十二点互反核。若 $\tau\ne0$，原纯半点互反强制两个扭系数相等，并使全局扭行的反迹斜率精确为 $-1/n_p$。此时反迹行单独确定原整数提升的第二位。$\tau=0$ 时保留完整余式和两扭行；没有得到四个原分支的统一排除。

## 一　实际深槽的三斜率

由倍法 $\partial w_i(R)=2Y(P)/r_i=:v_i$。令 $\rho_i=\partial^p w_i(R)/(p!v_i)\bmod p$。R1496 (SL.2–3)、R1499 §4 的短窗积分性与 CM 旋转给
$$
       \rho_i=\zeta^{-i}S_p(\zeta^{-i}A),\qquad
       \rho_0\in\mathbf F_p,\qquad\rho_2=\rho_1^\sigma ,
$$
其中 $S_p$ 是 $(X^2-X+1)^{(p-1)/2}$ 除以首一 $\partial^{p-3}X$ 的普通商。

在同一余盘将 $t$ 换为 $t+p\delta'$，取 $w_0$ 对应的同一 étale 半点提升；$r_i$ 的改变量模 $p^2$ 为 $p t\delta'/r_i$。用 R1499 (TH.1) 的符号 $d_i=p b_{p^2}-(b_p)^\sigma-p(b_{p^2+p-1})^\sigma$ 读取深行，$b_j$ 为已匹配浅部的规范 germ 的不变时间对数系数。自然行用 R1490；两扭行可用 R1501 的固定实际参考 $G_{T_i^*}$（这里 $T_i^*$ 是原 $\mathfrak d_i$ 挠生成元）。在任一提升上用 $[2r_i/C_{T_i^*}]$ 匹配首导，取固定参考的逆因子。该标量的改变量在 $p\mathcal O_{K_{0,p}}$；在被评价的原 $E_0[p]$ 上两个自同态严格相等。若将函数先除以原点值，这一步只留下与挠标记无关的常数，倒数权和严格为零。因此 R1499 §4 的有限平移证明逐字给
$$
 \frac{d_i(t+p\delta')-d_i(t)}p=
       2t\delta'\left\{\frac1{r_i}-
                     \left(\frac{\rho_i}{r_i}\right)^\sigma\right\}.    \tag{HS.1}
$$
更具体地，形式平移的不变时间 $s$ 满足 $s v_i=p t\delta'/r_i\bmod p^2$；比值对数的一阶项为 $2s(w_i(R+V)-w_i(R))$。其第 $1,p$ 槽依次为 $v_i,\partial^pw_i(R)/p!$，按 R1499 的深 AH 两格组合即为 (HS.1)，误差归入 $p^2$。实际固定参考的比较来自 R1501、R1503 (FR.3) 的全 $k$ 比例，在原整数 $t$ 有 $d_i(t)/p=0\bmod p$。只用 R1499 (TH.3) 的有理迹时，得不到该全 $k$ 条件。

因 $v_i=2Y(P)/r_i$ 且 $Y(P)\in\mathbf F_p^\times$，第 $i$ 个全行斜率零恰当且仅当 $\partial^p w_i(R)/p!=v_i^p$。乘 $r_i^\sigma$ 后以 $M=2t\delta'$ 为自变量的斜率记为
$$
             H_i=r_i^\sigma/r_i-\rho_i^\sigma .                         \tag{HS.2}
$$
在此导数中 $r_i^\sigma$ 的变化无贡献，因为深格保证 $d_i\in p\mathcal O_{K_{0,p}}$。

## 二　全部四点使用与十二标记同一个多项式

令 $p=6h-1,\ m=(p-1)/2$。在整数多项式 $\partial^{p-1}X$ 中取**准确的常数项** $\lambda$。$\partial^2 f=4(X^3+1)f''+6X^2f'$ 给出仅有 $X^3$ 的整幂、次数 $3h$、最高系数 $\prod_{j=1}^m2j(2j+1)=p!$。R1363 (PL.1)、R1441 的实际超奇异导子给 $\partial^{p-1}X\bmod p=C\in\mathbf F_p^\times$ 为常数（亦由其微分为零、该多项式的 $X$ 次数小于 $p$ 得常数）。所以系数逐一可除，定义
$$
          \Lambda(X^3)=\frac{\partial^{p-1}X-\lambda}{p}\bmod p ,
          \qquad \deg\Lambda=h,\quad \Lambda(0)=0,\quad
          [J^h]\Lambda(J)=-1,\qquad C=\bar\lambda .
$$
在 R1437 的原局参 $s=X^{-1/2}$、$Y=-s^{-3}\sqrt{1+s^6}$ 下，不变时间为 $z=sP_0(s^6)$，$P_0(v)=\sum_{j\ge0}\binom{-1/2}{j}v^j/(6j+1)$。特征零的 $X(z)=z^{-2}+O(z^4)$；作用 $\partial^{p-1}/p$ 后正则部分仍正则，全部极部来自 $(p-1)!\,z^{-(p+1)}$。换回 $s$，只取 $s^{-(p+1)+6j}$ 的严格负次幂，故仅需 $0\le j<h$，其中 $P_0$ 诸分母是 $p$ 单位。在该截断中 $P_0^{-p}=1\bmod p$。由于准确扣除了常数项，这决定整个多项式，得到
$$
 \boxed{\quad\Lambda(X^3)=-\sum_{j=1}^h X^{3j}[v^{h-j}]P_0(v)^{-1}
                         =\tfrac12 D_p(X).\quad}                         \tag{HS.3}
$$
$D_p$ 正是 R1437、R1439 的原逆范数单挠核。

在 $E[2]$ 上写 $n_{iS}=\operatorname{ord}_S(g_i)$，其在 $O,T_i$ 为 $-1$、另外两点为 $+1$。在特征零有
$$
             \partial w_i(U)=-\tfrac12\sum_{S\in E[2]}n_{iS}X(U+S).
$$
两边在每个 $S$ 的双极首项为 $-n_{iS}/2$，无单极。$O$ 处的常数均为 $-\zeta^i$：左侧用 $g_i(z)=-z^{-1}(1-\zeta^iz^2+O(z^4))$，右侧用 $\sum_{S\ne O}n_{iS}X(S)=2\zeta^i$。故差为零。设 $x_S=X(R+S)$；再作 $\partial^{p-1}/p!$，$\sum_S n_{iS}=0$ 消 $\lambda$，$(p-1)!\equiv-1$ 给
$$
 \frac{\partial^p w_i(R)}{p!}
   =\tfrac12 \sum_S n_{iS}\Lambda(x_S^3),\qquad
 \frac{\partial^p w_i(R)}{p!}-v_i^p
   =\tfrac12 \sum_S n_{iS}\{\Lambda(x_S^3)+x_S^p\}.                    \tag{HS.4}
$$
三条 $-n_{iS}$ 正是 Klein 四群的三个非平凡字符，故三斜率同时零恰当且仅当 $\Lambda(x_S^3)+x_S^p$ 与 $S$ 无关。四横坐标在所取大素数处互异（两个相同迫两个半点互为负，则 $2P=O$），其首一式为 $D_A=X^4-4AX^3-8X-4A$。余式 $\Lambda(X^3)+X^p\bmod D_A$ 为常数即是完全等价的判据，该常数在 $\mathbf F_p$。

R1496 §1 已在同一 $R$ 证明 $D_A=Q_+Q_-$，$Q_\pm=X^2-(1+u_\pm)X+1-u_\pm$，$u_\pm=2t^2-3\pm2Y(P)/t$。$Q_+$ 的两点 $R,R+T_0$ 被 $\sigma$ 各自固定；$Q_-$ 的两个半点 $R+T_1,R+T_2$ 被交换。因此判据也可以去掉大幂：$\Lambda(X^3)+X\bmod Q_+$ 和 $\Lambda(X^3)+(1+u_-)-X\bmod Q_-$ 必须为同一个常数。它同时指定两对点各自的差商，及两对中的值相等。

## 三　同一原点的常数及除法多项式

对 $\alpha=2,\pi=\sqrt{-3}$ 在特征零有 $\sum_{S\in E[\alpha]}X(U+S)=\alpha^2 X([\alpha]U)$。极部和不变微分给相差常数，原点常数是非零核横坐标之和，分别为 $-(1+\zeta+\zeta^2)$ 与 $0+0$。作 $\partial^{p-1}$ 再用上节整归一，得到
$$
 \sum_{E[2]}\Lambda(X(U+S)^3)=4\Lambda(X(2U)^3)+4Cq_p(2),
 \quad
 \sum_{E[\pi]}\Lambda(X(U+S)^3)=3\Lambda(X(\pi U)^3)+\tfrac32 Cq_p(3).
$$
其中 $\pi^{p+1}=3^{m+1}$，$(3/p)=1$，故 $(3^m-1)/p\equiv q_p(3)/2$。作为有理函数这些等式在所有相关固定标记可评价处成立。取 $U=(0,1)$ 于第一式（其与三个 $T_i$ 之和的横坐标为 $2\zeta^i$），$U=T_0$ 于第二式（$\pi T_0=T_0,\ X(T_0\pm(0,1))=2$），得
$$
       3\Lambda(8)=4Cq_p(2),\qquad
       \Lambda(8)-\Lambda(-1)=\tfrac34 Cq_p(3).
$$
若四点余式为常数，其值只能是 $\Lambda(A^3)+A+3\Lambda(8)/4$，因 $\sum_S x_S^p=4A$。而 R1363 (PL.1) 的 $CK_p=T_h(J)^p-W^{p+1}-Cq_p(3)/4$，$W=\partial^{p-2}X$，在同一个 $\bar P\in E_0(\mathbf F_p)$ 有 $K_p(P)=0$，所以还须
$$
             W(P)^2=T_h(A^3)+\{\Lambda(-1)-\Lambda(8)\}/3 .           \tag{HS.5}
$$
此处使用原 $K_p(P)$ 的已付等式；没有把 $T_h$ 与 $\Lambda$ 当作同一个多项式。

## 四　非零第二位上反迹方向单位

在 R1439 §3 末段同一四纤维上写
$$
    X_\epsilon=A+a(\epsilon_1 b+\epsilon_2c)+\epsilon_1\epsilon_2bc .
$$
点 $R+S$ 处的三个半根依序为 $a\epsilon_1\epsilon_2,b\epsilon_2,c\epsilon_1$。确实 $w_i$ 在 $T_i$ 平移保持，在另外两非零二挠平移变号（R1499 §1 的 $g_i$ 函数等式取对数导数）。倍法给 $X(R)=A+ab+ac+bc$，于是各项的相对符号正是上式。故 $n_{1S}=-\epsilon_2$、$n_{2S}=-\epsilon_1$。由原十二点互反的实际纯半点行
$$
       \tau\sum_{\epsilon}(b\epsilon_2-c\epsilon_1)D_p(X_\epsilon)=0.
$$
代 (HS.3–4) 并用 $b v_1=c v_2=2Y(P)\ne0$，得
$$
                   \boxed{\quad\tau(\rho_1-\rho_2)=0.\quad}             \tag{HS.6}
$$
特别它是原余点上可直接评的多项式条件
$\tau\{\zeta^2 S_p(\zeta^2 A)-\zeta S_p(\zeta A)\}=0$。从 (HS.2) 得
$$
 \tau\left\{\frac{H_1-H_2}{\zeta-\zeta^2}+\frac1{n_p}\right\}=0,
 \qquad H_1+H_2=J_{\rm tw}.
$$
这是全 $k$ 两行、同一 $n_p=bc$ 的定向。若 $\tau\ne0$，反迹斜率为 $-1/n_p\in\mathbf F_p^\times$；特别两个共轭扭行各有非零斜率。另可直接核：$\sum_\epsilon (b\epsilon_2-c\epsilon_1)X_\epsilon^p=4a(b^2-c^2)=4t(\zeta-\zeta^2)$，故 $\tau\ne0$ 与四点余式为常数不相容。

最后令 $t^\flat$ 是 $\bar t$ 的 Teichmüller 提升，$M=2\bar t(t-t^\flat)/p$，并记 $C_i^\flat=\bar r_i^\sigma\,(d_i(t^\flat)/p\bmod p)$，这里 $d_i$ 取第一节实际固定参考。$C_2^\flat=(C_1^\flat)^\sigma$ 可用共轭运输的参考，或直接对第一个全 $k$ 行取 $\sigma$。R1501 的实际原点条件与 (HS.1) 给 $C_i^\flat+H_i M=0$。所以在 $\tau\ne0$ 支强制
$$
       M=n_p\frac{C_1^\flat-C_2^\flat}{\zeta-\zeta^2}
        =D_1+2L_1+\mathscr L_1(\bar t^2) .                            \tag{HS.7}
$$
右端为 R1496 (SL.4) 同一两个偶角色确定的值。这同时确定自然行及有理迹扭行所用的第二位，即使其各自斜率为零也成立。$\tau=0$ 时留 (HS.1–5)、两条未经约去 $\tau$ 的恒等及 $C_i^\flat+H_iM=0$，没有从 (HS.6) 推出非零。尚无证明 (HS.5)、(HS.6) 与原各常数项对四个指定 $A$ 不可同时成立。未执行数学程序。

**来源与范围。** R1437、[R1439 §三](R1439-original-twelve-preimage-virtual-units-and-complete-critical-reciprocity.md) 的同一十二点/纯半点原行，R1496 的实际早槽商及共同第二位，R1499 的整AH深行，R1501/R1503 的固定参考。R1439原行只在τ非零时除τ；本文HS.6保留未除版本，HS.7明确限该支。原τ=0和各参考首层以外的零支没有被删除。
