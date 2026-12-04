# R1874：原非自对偶中央交叉、规范化 Miller 函数与全几何 Hasse 留数

2026-12-04，Astra-serre-c6b3cebf-20261204。沿 R1797、R1806、R1836、R1852、R1862，另用 [R1870](R1870-original-central-Kronecker-window-and-remote-Hasse-traces.md)。四个 $(d,c)=(19,3),(43,9),(67,21),(163,231)$ 各自保留原有向平方、整数 $c$、相应惰性、$B_p(G_d)=Z^p>1$ 与其余原条件。$p=12m+11>37,\ q=p^2,\ e=q-1,\ M=p(p+1)$。以下槽均在 $q$ 以下，不改变原 $t_b=(c-[b])/p$ 或把不同列合并。$E_0:y^2=x^3+1,\ \omega=dx/(2y),\ D=d/\omega,\ B=\binom{(p-1)/2}{(p-2)/3},\ W=D^{p-2}x,\ DW=-B$。固定一列，$Q=(a,y_Q)$，$a=c^2-1,\ y_Q=c h_Q$；用 $c$ 作剩余域值时理解为 $b=\bar c$。$T=(-1,0),\ R=Q+T,\ V=W(Q),\ k(P,w)=(y_P-y_w)/(x_P-x_w),\ k_0=k(Q,T),\ v_R=V+k_0$。有 $W(R)=v_R$，因标记均在 $\mathbf F_p$，且 $W(T)=0$。$C^2=x+1$ 取原有向二覆盖的根。

## 1. 两轨道的全部局部槽

取 $A,H\in[1,p-1]$，$A\ne H$，$A+H\ne p$。置 $I=Ap+H,\ J=Hp+A,\ I^*=(p-A)p+(p-H),\ J^*=(p-H)p+(p-A)$。每对均为互异的两个 Cartan 角色；两对不交。各指数在 $p+1$ 与 $q$ 之间，$I+I^*=J+J^*=M$。对 $u,v\in\{c,1\}$，R1862 §1 的原全局赋值、唯一 $p$ 位、真幂等元及 AH 对数核论证分别应用于两轨道。因此 $p$ 位 Hilbert 值对各 Cartan 共轭为一，第一单位只留 $I,J$、第二单位只留 $I^*,J^*$。每槽为原 $\bar f_n$。同一 Vostokov 提升 $1/\mathfrak s$ 的唯一负槽是 $\Gamma^{-p}X^{-M}$。两个交叉的非临界和不等于 $M$；其中任一指数乘以 $p$ 后已超过 $M$。故只有上述两等号贡献。令第一单位原样，第二单位取 $t\in\mathbf F_q^\times$ 共轭，所得为
$$
 \mathrm{Tr}\left((I\bar f_I(u)\bar f_{I^*}(v)t^{I^*}
             +J\bar f_J(u)\bar f_{J^*}(v)t^{J^*})/\Gamma^p\right)=0 .
$$
因 $t^{J^*}=(t^{I^*})^p,\ \Gamma^p=-\Gamma$，两项在迹内对 $\mathbf F_p$ 系数的作用相反。$p+1\nmid I^*$，含一的 $t^{I^*}$ 张全二次域；故得到
$$
 H\bar f_I(u)\bar f_{I^*}(v)=A\bar f_J(u)\bar f_{J^*}(v).        \tag{1}
$$

用中央窗的 $K_\chi(z,t)=e^{-\zeta(T)z}\sigma(z+T+t)/(\sigma(z)\sigma(T+t))$，令
$$
 m_{ij}(Q)=[u^it^j]e^{(V-\zeta(Q))t}K_\chi(Q+u,t).
$$
此为相应有理系数模 $p$ 的简记。中央窗全式也对整个正方形 $0\le i,j<p$ 成立：其消主部只用 $i!$, $j!$ 的可逆以及 $\widehat Z-\zeta_{\le i}=O(X^{i+1})$，乘子的常数槽极阶至多 $i+1$，毋需 $j\le i$。$G_j=\nabla_{p(i+1)-1-j} C$ 都是非负指标；$i=p-1,j=0$ 仍用两次 Cartier。其余与原证明相同，包括 $i=0$ 时首极一阶和交换无穷点反号的唯一性。故 $B^jG_j=j! m_{ij}(Q)$ 在该 $\mathbf F_p$ 标记成立。取 $i=A,\ j=p-H$ 同奇偶，四个原 $I$ 等皆奇；R1806 给 $-I\bar f_I=\nabla_{I-1}C$。由 $u!(p-u)!=(-1)^u u$ 与 (1)，对两个独立选取的原标记或参考 $Q_1,Q_2$ 得
$$
 m_{ij}(Q_1)m_{p-i,p-j}(Q_2)
       =-m_{p-j,p-i}(Q_1)m_{ji}(Q_2).                         \tag{2}
$$
式(2)先由上述两轨道给出同奇偶非对角项；对角项由R1862的中央列二选一同样成立。特别 $i=2,j=p-1$，两边每个因子均只有一个接近 $p$ 的指标。

## 2. 标记的 Miller 函数与规范化

因 $Q\in E_0(\mathbf F_p)$、迹零，$(p+1)Q=O$。取唯一的 $M_Q$，除子为 $(p+1)([-Q]-[O])$，在 $O$ 的不变切参数 $r$ 中首项为 $r^{-p-1}$。$M_Q\in\mathbf F_p(E_0)$。$D\log M_Q-k(Q,w)$ 无极为常数。由 $D_w k=x(w)-x(Q+w)$、$W(Q+w)=W(Q)+W(w)+k(Q,w)^p$，有 $D^{p-1}k=-V-k^p$。$D^{p-1}(D\log M_Q)=-(D\log M_Q)^p$，锁定常数为 $V$。因此 $C(Q)M_Q(T+t)/M_Q(T)$ 与 $e^{(V-\zeta(Q))t}K_\chi(Q,t)$ 在 $t=0$ 同值，且在 $t$ 次数小于 $p-1$ 有同一对数导数，给模 $t^p$ 等式。

$\mathcal C(M_Q\omega)/\omega$ 只在 $O$ 有至多双极，在 $-Q$ 消失；首极系数一，故等于 $x-a$。由此
$$
 D^{p-1}M_Q=-(x-a)^p,\qquad
 B D^{p-2}M_Q=(x-a)^pW+(y+y_Q)^p.                            \tag{3}
$$
第二式的导数先相等；余差是 $p$ 次幂。$W=r^{-p}-Br+O(r^{5p}),\ x=r^{-2}+O(r^4),\ y=-r^{-3}+O(r^3)$。两边减去显式 $(x-a)^pW$ 后只需 $L(3O)=\langle1,x,y\rangle$ 的 $p$ 次幂；在 $O$ 的 $3p,2p$ 两极确定 $y$ 的系数一、$x$ 的系数零。$D^{p-2}M_Q$ 在 $-Q$ 仍消失，代入定常数。上述用于主部的不变参数只需低于 $q$ 的整 Laurent 窗。

取第一条 Miller 展开的 $[t^{p-1}]$，由 Cartier 得 $c(-1-a)/M_Q(T)$。另一方面中央矩形 $i=0,j=p-1$ 给 $m_{0,p-1}=-c$。因此 $M_Q(T)=a+1=c^2$。对 $T$ 自己有 $M_T=(x+1)^{(p+1)/2}$。在原有向盘 $M_T(Q+r)/c^2\equiv C(Q+r)/c\bmod r^p$，因为 $C(Q+r)^p=c$ 在此截断成立。实际参考 $c=1$ 两个规范化也均合法。

## 3. 真实 Hasse 函数给全几何对数微分

沿 R1852 记 $H=[s^{p-1}](s^3-3xs+2y)^{(p-1)/2}$，$U=DH$，$K=H\{D^{p-2}(H^{-2})-W/B\}^{1/p}$，$P=-D^{p-2}(H^{-2})$。则
$$
 J=(W+BP)^{1/p}=-B K/H,\qquad
 DJ+x=B/H^2,\qquad
 \mathcal C((K/H)\omega)=(K/H)\omega.                          \tag{4}
$$
确因 $P=X+O(X^q)$，R1836 的真 $(W+BX)^{1/p}$ 与 $J$ 之差在 $O$ 为 $O(X^p)$。所以 $J$ 中 $p$ 以下的项等于真实 $\zeta_{\!<p}$，$DJ+x$ 在原点消失至至少 $p-1$。其 $X^{p-1}$ 槽是 $B$，因为导数在此槽为零且 $\mathcal C(x\omega)=B\omega$。它在 $H$ 各单零至多双极，别处无极，而 $H$ 在 $O$ 极阶 $(p-1)/2$、$H^{-2}$ 在 $O$ 首槽为 $X^{p-1}$ 系数一。故 $H^2(DJ+x)=B$。再对 $D(K/H)=x/B-H^{-2}$ 施 $D^{p-2}$，得到 $D^{p-1}(K/H)=-(K/H)^p$，即 (4)。

对每个几何 Hasse 零点 $\alpha$，R1852 (7) 给 $K(\alpha)^p=U(\alpha)^{p-2}$。固定 Cartier 的微分在各几何点的留数属于 $\mathbf F_p$，所以 $K(\alpha)/U(\alpha)$ 等于自己的 $p$ 次幂 $U(\alpha)^{-2}$。得到在所有几何 Hasse 点的
$$
     K(\alpha) U(\alpha)=1,\qquad U(\alpha)^2\in\mathbf F_p^\times. \tag{5}
$$
这个论断本身不需要预设 $\alpha$ 是 $\mathbf F_p$ 点。

## 4. 原四个单高系数在同一个平移上

在 $O$ 以原 $r=X$ 展开；小于 $p$ 的槽可用不变参数。设
$$
 S(r)=J(r)+k(R,r),\quad F(r)=M_Q(T+r)/c^2,\quad
 G(r)=M_T(Q+r)/c^2 .
$$
这里 $S(0)=0$；$\zeta(R+r)-\zeta(R)\equiv S(r)\bmod r^p$，且 $DS=-x(R+r)+B/H(r)^2$。特别 $F(0)=G(0)=1$。完整四项为
$$
\begin{aligned}
 m_{1,p-2} &= c[r^{p-2}]\,F(S+k_0),\\
 m_{p-2,1} &= c[r^{p-2}]\,G(S+v_R),\\
 m_{2,p-1} &= \tfrac c2[r^{p-1}]\,F\{(S+k_0)^2+a-x(R+r)\},\\
 m_{p-1,2} &= \tfrac c2[r^{p-1}]\,G\{(S+v_R)^2-1-x(R+r)\}.       \tag{6}
\end{aligned}
$$
沿 $u=0$ 的真核是 $c F$，沿 $t=0$ 的真核是 $c G$ 模相应 $r^p$。其横向一阶对数导数分别为 $\zeta(R+r)-\zeta(Q)-\zeta(T)$，以及 $V+\zeta(R+r)-\zeta(Q)-\zeta(T)$。横向二阶对数导数分别是 $a-x(R+r)$ 及 $-1-x(R+r)$。这证明 (6)，各项保留同一实际 $Q$。以 $DS$ 替代 $-x(R+r)$ 时，后两式各自另出 $-Bc/2$，因为 $H^{-2}=r^{p-1}+O(r^p)$。即使两端同有此校正，也须各自按 (2) 相乘。

## 5. 简单、二重 Hasse 极的统一 Cartier 校正

$H$ 的所有几何零点在 $\mathbf F_q$ 有理（全六级超奇点及到 $E_0$ 的像，见中央远端总迹稿）。取 $f\in\mathbf F_p(E_0)$ 在所论 $\alpha$ 正则，以 $r_\alpha$ 表示不变切参数。因 $D^2H=-xH/4$，$H=U_\alpha r_\alpha+O(r_\alpha^3)$，得
$$
 J=\rho_\alpha/r_\alpha+j_\alpha+O(r_\alpha),\qquad
 \rho_\alpha=-B K(\alpha)^2\in\mathbf F_p^\times,\quad
 j_\alpha=-B K(\alpha) DK(\alpha).
$$
因此以下两个微分在这样的每个 $\alpha$ 正则：
$$
 \mathcal C(fJ\omega)-J f^p\omega,\qquad
 \mathcal C(fJ^2\omega)+B J\{D(K^2 f)\}^p\omega.                \tag{7}
$$
第一式的全部主部是留数；$\rho_\alpha$ 不受逆 Frobenius，而 $f(\alpha)^{1/p}=f(\alpha)^p$。第二式的 Cartier 像在 $\alpha$ 也至多简单极；原留数为
$\rho_\alpha(2j_\alpha f+\rho_\alpha D f)_\alpha
=\rho_\alpha[-B D(K^2 f)]_\alpha$。这证明第二式。若以 $J+k_R+s$ 代 $J$，$k_R=k(R,r)$ 在所论 $\alpha$ 正则，则平方项校正为减去
$J\{-B D(K^2 f)+2f(k_R+s)\}^p\omega$。

在 (6) 中 $F,G$ 都在 $-R$ 有 $p+1$ 阶零，各自的极只在 $-T,-Q$，这两点本身均是 Hasse 零。因此 (7) 可同时移去其它与 $-R$ 不重合的全部外点的简单主部；在 $-R$ 由原零极阶直接核局部贡献，不须假设 $R$ 避开 Hasse 除子。校正还在 $O$ 引入极，求其次数零的值须保全在那里产生的主部。上述四个完整取系数和全几何单位 (5) 没有证明各 $c$ 违反 (2)，也没有推出 $J_p(c^2)\ne0$。
