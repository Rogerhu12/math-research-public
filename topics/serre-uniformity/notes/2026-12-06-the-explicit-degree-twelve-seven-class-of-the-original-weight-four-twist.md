# 原七伴随在一个十二次数域上的普通类群精确判据

沿辅助七的原晶体伴随定理，$p>37,\ p\equiv11\bmod12$，
$$
 B=E_{-4\cdot7^5}^{(-p)}:y^2=x^3+4\cdot7^5p^3,\quad
 s=\sqrt{-3},\quad K=\mathbf Q(s),\quad \omega=(-1+s)/2 .
$$
定下一个随 $p$ 的域
$$
 J=K(Z,Y),\qquad Z^3=7(1+3s),\quad Y^2=-p(3+2s),\qquad
 \gamma(Z)=\omega^2Z,\quad\gamma(Y)=-Y .
 \tag{1}
$$
$J/K$ 为循环六次，$\gamma$ 是生成元。普通类群上令
$$
 b_7=\dim_{\mathbf F_7}\left\{\varphi:\operatorname{Cl}(J)\longrightarrow
         \mathbf F_7\ \text{加性字符}:\ \varphi\circ\gamma=3\varphi\right\}.
 \tag{2}
$$
则
$$
 \dim_{\mathbf F_7}\operatorname{Sel}_7(B/\mathbf Q)=2\lceil b_7/2\rceil,\qquad
 b_7=0\quad\Longleftrightarrow\quad L(B,1)/\Omega(B)\in\mathbf Z_{(7)}^\times .
 \tag{3}
$$
原负 $L(f_-\chi_{-p},2)=0$ 迫 $b_7>0$。因为 $\gamma^3$ 在此字符上为 $-1$，它杀掉固定域 $K(Z)$ 拉上来的理想类。这个固定底域次数六，原 $J$ 仅是它的变二次扩张。式 (2) 还指定 $\gamma^2$ 的三阶角色，不能只查未投影的相对类数。

## 七挠坐标与原字符

在 $K$ 上七分裂，两个七扭 CM 特征线互为共轭，作为 $G_{\mathbf Q}$-模有 $W=B[7]\simeq\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\mathbf F_7(\xi)$，任取两条线之一即可，保持下面的标架。$\xi$ 的惰性在二处有三阶，原 $p$ 处有因子 $-1$，故像为 $\mathbf F_7^\times$。在七处母稿的两条余惯性角色为 $\omega_{\rm cyc}^2,\omega_{\rm cyc}^5$，亦各非平凡。

对每条七扭线，乘 $2$ 在其六个非零点上为三阶 CM 自同构，在横坐标上乘一个本原三次单位；两线分别取 $\omega,\omega^2$。选使 $x(2P)=\omega x(P)$ 的线与非零 $P$。这样 $2P=(\omega x(P),y(P))$：若纵坐标取负，则所得点自同构在此线上为六阶，与 $2^3=1\bmod7$ 矛盾。$x(P)y(P)\ne0$（$x=0$ 为三挠，$y=0$ 为二挠）。令 $a=4\cdot7^5p^3,\ u=x(P)^3/a$，由通常短式的双倍横坐标得
$$
 {u-8\over4(u+1)}=\omega,\qquad
 u={8+4\omega\over1-4\omega}={2+6s\over7},\qquad
 u+1={9+6s\over7}.
$$
因此可选择真坐标
$$
 x(P)=(14p)Z,\qquad y(P)=(2\cdot7^2p\,s)\,Y .
$$
第二式平方后为 $4\cdot7^4p^3(9+6s)$，这里 $s^2=-3$ 支付符号及因子三。于是 $J=K(P)$ 正是 $\ker\xi$ 切出的六次扩张。送 $P\mapsto3P=-4P$ 在横、纵坐标上的作用分别为 $\omega^2,-1$，给出 (1) 的 $\gamma$；$\xi(\gamma)=3$。两条线一起共轭只共轭 (1) 的域和标架，不能单独倒置 (2) 的本征字符。

## 从真正严格条件到普通类群

令 $Z_7^{\rm str}$ 为 $\operatorname{Sel}_7(B/\mathbf Q)$ 在 $\mathbf Q_7$ 处的零局部化核。其它极坏处 $2,3,p$ 的整个 $H^1(\mathbf Q_q,W)$ 为零，余处良好取未歧。Shapiro 同构 $H^1(\mathbf Q,W)\simeq H^1(K,\mathbf F_7(\xi))$ 在各地为全体 $v\mid q$ 的局部 Shapiro；惯性处的 Mackey 分解亦保未歧条件。在门 $q=7$ 个别 CM 分量已经有理有限为零，时刻取严格核后两个七位均须零。$C_6=\operatorname{Gal}(J/K)$ 的阶可逆，通胀限制给
$$
 Z_7^{\rm str}=\operatorname{Hom}_{C_6}
 (\operatorname{Cl}(\mathcal O_J[1/(42p)]),\mathbf F_7(\xi)).
$$
确实，限制到 $J$ 后得到普通加性字符，零局部条件给相应素分裂；反向每个局部通胀核同为 $7'$-群的同调而消失。$K$ 无实素。

此处也可取完整普通类群。对 $2,3,p,7$ 的任一高素 $\nu$，其理想由相应的分解群固定；只要在 $\nu/K$ 的惯性上 $\xi$ 非平凡，该理想的等变像就为零。二、$p$ 及两个七素如上。三处在 $K_3$ 而非只在 $\mathbf Q_3$ 仍不变为零：$v_3(\Delta)=3$，基变到分歧二次的 $K_3$ 后是 $6\bmod12$，故不能好约化。势好惯性经特征三的曲线自同构群，其阶素于七；非平凡惯性亦在剩余模非平凡。$K_3$ 上两条 CM 线已分开，行列式在惯性平凡，因而两线的惯性皆非平凡。这里 $v_3(a)=0$，不会因变 $p$ 扭改变这段论证。所以 (2) 恰为 $\dim Z_7^{\rm str}$，无需对原域的类群额外规定 $S$-单位。

当地七有限 Kummer 线一维，故完整七 Selmer 维数与 $b_7$ 只差零或一。母稿的权二正根号、Nekovář 的权二奇偶和模可除 Sha 的 Cassels–Tate 完美交替给完整维数偶。于是 (3) 第一式成立。若 $b_7=0$，则 $\operatorname{Sel}_7=0$，Burungale–Tian 的 CM 椭圆秩零逆定理给低中央非零，Burungale–Flach 的 Cor. 2 给其秩零 BSD；所有 Tamagawa 数及有理挠阶均是七单位（处处势好，余表示无全局不变量）。故低实 Néron 周期中央数是七单位；反向同用 BSD。最后，权四原高中央零经辅助七母稿的真实整有限比较迫低七 Selmer 非零，即 $b_7>0$。这些论证没有假设高权七进秩的奇偶，也未使用任何较深射线塔。