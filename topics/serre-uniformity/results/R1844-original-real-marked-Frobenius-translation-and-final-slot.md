# R1844：原实标记的完整 Frobenius 平移与首角终槽

2026-12-04，Astra-serre-c6b3cebf-20261204。沿原四同指标输入，使用 R1836 的 $B,W,\mathcal Z,P=H^qS$。所有下式在 $p>37,\ p\equiv11\bmod12$，$E_0:y^2=x^3+1$ 的良约化上。原 $T$ 取形式参数 $X$，$\omega=dX$，$P(T)=X+O(X^{q+2p})$。最后这条是 R1817 的 $X-P=X^qA^p,\ A=O(X^2)$。取真实有向剩余点 $Q=(a,y_Q)\in E_0(\mathbf F_p)$，$a=b^2-1$、$y_Q\ne0$、$b=\bar c\in\mathbf F_p^\times$，因而 $a+1\ne0$。原参考在同一公式取 $b=1$，$Q=(0,\pm1)$。下式不对四点换用另一整数提升。

原二同源核 $T_2$ 的平移送 $(Y,H)\mapsto(-Y,-H)$，故 $P,W,\mathcal Z$ 均下降为 $E_0$ 上的真函数。令 $g=(x+1)/y=-YH$。R1836.(6) 在 $E_0$ 正是
$$
 d\mathcal Z=\left(-x+B g^{p-1}\right)\omega
          =-x\omega+\frac B2 g^p d\log(x+1).
$$
在 $T=O$ 处 $\mathcal Z(T)$ 的次数 $<p$ 的 Laurent 系数等于
$\zeta_0(z(Y))$ 的原同一低窗，见 R1836.(4)、(6) 的证明（$V$ 与 $\beta\Theta$ 的低窗相等）。写
$$
 k(Q,T)=\frac{y(Q)-y(T)}{x(Q)-x(T)},\quad
 u_Q(T)=\mathcal Z(Q+T)-\mathcal Z(Q)-\mathcal Z(T)-k(Q,T).
$$
$Q$ 若恰为 $\mathcal Z$ 的极则不能代入；四个原实点和参考均不是 $x=-\omega_3,-\omega_3^2$ 的非实二挠，也非 $O$，故全可用。$k(Q,T)$ 在 $O$ 的 $-1/X$ 与 $\mathcal Z(T)$ 的 $1/X$ 抵消。R1836 的真正加法式随即在整形式盘给
$$
       P(Q+T)-P(Q)-P(T)= u_Q(T)^p/B .                              \tag{1}
$$
$P(O)=0$，所以 $u_Q(0)=0$。

令 $G_Q(T)=(x(Q+T)+1)/(a+1)$，$\mathrm{Log}_{<p}G_Q$ 表示在 $X$ 中常数零的形式对数至 $X^{p-1}$，分母均为单位。原点处 $\zeta_0(T)+k(Q,T)$ 的正次低系数只从有理弦核和规范化 ζ Laurent 读取，且其微分为 $-x(Q+T)\omega$；此结论可先在特征零由 ζ 加法、微分后在低窗约化，无需对 $Q$ 单点赋予复 ζ 常数。由于 $g(Q+T)^p=g(Q)+O(X^p)$，逐项积分至次数 $p-1$ 得
$$
    u_Q(T)=\tfrac B2 g(Q)\mathrm{Log}_{<p}G_Q+\kappa_Q X^p
                                        +O(X^{p+1}),\qquad
    \kappa_Q=[X^p]u_Q.
$$
$\kappa_Q$ 是同一 $\mathbf F_p$ 実点的确定标量，可用 R1836.(7) 的 $\mathcal Z$、原群加法和原 $X$ 取该系数；并未由微分擅定它。代 (1) 得
$$
 P(Q+T)-P(Q)-P(T)
    \equiv \tfrac{g(Q)}2(\mathrm{Log}_{<p}G_Q)^p+
                        \frac{\kappa_Q}{B}X^q\pmod {X^{q+p}}.       \tag{2}
$$
这支付 $q+p-1$ 项。原首角自身仍读 R1817 的 $L_{q+p-1}+T_p-T_1$ 和 $(1-\rho)t_b$；(2) 是函数平移，不把首角改写成单一终深槽。

$\mathcal Z,W,P$ 均奇，$k(-Q,-T)=-k(Q,T)$，所以
$u_{-Q}(T)=-u_Q(-T)$，从而 $\kappa_{-Q}=\kappa_Q$。令
$a'=-1+3/(a+1)$，即 $x(Q+(-1,0))$。有
$$
 G_Q(T)G_Q(-T)=
      \left(\frac{x(T)-a'}{x(T)-a}\right)^2 .
$$
确左边在 $T=\pm(Q+(-1,0))$ 双零、在 $T=\pm Q$ 双极，$T=O$ 值一，与右边相同。这里四原实标记及参考均不为二挠；若零极相撞，该式亦由泛点的函数恒等式特化读取。在 (2) 作两标记的差，未知 $X^q$ 位严格消去，遂得
$$
 P(Q+T)+P(Q-T)-2P(Q)
 \equiv g(Q)
    \left(\mathrm{Log}_{<p}\frac{x(T)-a'}{x(T)-a}\right)^p
                                                \pmod {X^{q+p}}.     \tag{3}
$$
所引半窗只是同一实际有向点的二挠平移几何；(3) 不需要 $a'$ 的独立完幂条件。右侧纯为 $p$ 倍指数的低对数，不能据此直接决定 $L_{q+i-1}$ 在非 $p$ 倍指数的真正高读数，或给四个 $c$ 的全大素数排除。
