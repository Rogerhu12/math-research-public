# R1793　同一条 Frey 曲线的合模标记与四条 Mordell 分母序列的完整完幂指数

沿 R1335–36，取 \(d=19,43,67,163\) 的一条固定曲线 \(M_d:y^2=x^3+27d^3\)、整自由生成元 \(G_d\)，以 \(B_u\) 记 \(x(uG_d)\) 正平方分母的平方根。若 \(B_u>1\)，定义其最大完幂指数
\[
                m_u=\gcd_{\ell\mid B_u}v_\ell(B_u).
\]
对充分大的素指标 \(r\)，有
\[
 \log\operatorname{rad}B_r\gg_d
        \frac{(\log m_r)^2}{\log(2+\log m_r)}.
                                                                    \tag{1793.1}
\]
并且对**任意正指标** \(u\ge2,\ B_u>1\)，令 \(r=P^+(u)\) 为其最大素因子，则存在固定 \(C_d\) 使
\[
          \boxed{\displaystyle
          m_u\le C_d\, r^2\frac{\log\log(3r)}{(\log(3r))^2}.}          \tag{2}
\]
\(m_u\) 是一个整数，可以有任意多个不同素因子。特别 \(B_u=Z^m>1\) 的每个整数指数 \(m\) 都满足 (2)。R1791 的每个单独素幂估计不能相乘给出这个结论。这里所有素数都对应同一参数点的同一条 \(F_r\)，这才使合模 Frobenius 的 Hasse 窗和各射线商的核同时有效。小素指数用 Everest–Reynolds–Stevens 的有限性剔除，故 (1) 的裸 EDS 起点及覆盖全部指标的 \(C_d\) 不宣称有效。

## 1　全部标记属于哪条曲线

固定上列 \(d\)。R1336 §1 先在辛全六水平的曲线 \(X_{A_d}(6)\) 上取
\[
 Q=\eta\big((\varepsilon r-n_0)G_d/6\big),
 \qquad \varepsilon r\equiv n_0\bmod6,\quad \varepsilon=\pm1 .
\]
这里 \(P_0=n_0G_d\) 是固定参考，\(\eta\) 是该节的固定有理同源。素数 \(r>3\) 决定该符号；构造不使用任何完幂素指数。取这一有理非尖点的通用纤维 \(F_r\) 并固定之。R1336 §2 证明 \(r\) 充分大时
\[
 \mathrm{den}\,j(F_r)=B_r^6,\qquad
        -v_\ell j(F_r)=6v_\ell B_r\quad(\ell\mid B_r).
\]
在 \(2,3,d\) 的 \(j\) 均整。R1336 §§3–4 对每个充分大且整除 \(m_r\) 的素数 \(p\)，给这条纤维的同一个固定有理参考 \(A_d\) 上的模 \(p\) 标记，\(p\) 在 \(K=\mathbf Q(\sqrt{-d})\) 惰。阈值取 R1336 的固定 \(p,r\) 起点，以及 181、R1791 的固定门槛之大者。对每个未过此 \(p\) 起点的素指数，Everest–Reynolds–Stevens Theorem 0.1 给全序列中 \(B_r>1\) 为该素次幂的点有限。故在这些固定的有限例外之外，\(m=m_r\) 的每个素因子都适用。此步不提供例外点有效列表。[Everest–Reynolds–Stevens 原文](https://arxiv.org/pdf/math/0606003)。

若 \(p^{a_p}\Vert m\)，则原最浅 \(p\) 深恰为 \(a_p\)，因为 \(p>3\)。R1765 §6 提升指定全局标记到 \(F_r[p^{a_p}]\simeq A_d[p^{a_p}]\)。这些模数两两互素，Tate 分解的 CRT 给同一对曲线的合模标记 \(F_r[m]\simeq A_d[m]\)。在区域 \(m\to\infty\) 研究即可，有界 \(m\) 在 (1–2) 中由固定常数处理。

## 2　可同时读取的射线商

令 \(j_p=\lceil a_p/2\rceil\)，\(b_p=a_p-j_p+1\)，\(H_p=p^{b_p}\)。R1791、R1789.(3–5) 给 \(K\) 上来自原 Cartan 余循环的阶 \(p^{j_p}\) 商 \(\lambda_{p,j_p}\)，完整导子为 \(f_p\mathcal O_K\)，其中
\[
    f_p=\prod_{\ell\mid B_r:\ a_p\le v_p(v_\ell B_r)<a_p+j_p}\ell .
\]
取充分小的固定 \(\delta>0\)，只保留 \(H_p>\delta\log m\) 的 \(p\)，记其集为 \(\mathcal T\)。精确有
\[
 \sum_{p\notin\mathcal T,\ p\mid m} a_p\log p
 \le 2\sum_{p^v\le\delta\log m}\log p
 \le C\delta\log m .
\]
末步是初等 Chebyshev 界 \(\psi(y)\ll y\)：用 \(\binom{2n}{n}\le4^n\) 界 \((n,2n]\) 中的素数对数和，再分层加上各 \(v\ge2\) 的 \(\theta(y^{1/v})\) 即可。因此可令保留的原权重至少为 \(3\log m/4\)。又 \(j_p\ge a_p/2\)，所以
\[
 J=\prod_{p\in\mathcal T}p^{j_p}\ge m^{3/8},\qquad
 f=\operatorname{lcm}_{p\in\mathcal T} f_p\mid\operatorname{rad} B_r.
                                                                    \tag{3}
\]
积映射 \(G_K\to\prod_{p\in\mathcal T}\mathbf Z/p^{j_p}\) 满射：像投到各因子满，而各阶互素，所以像的阶被这些阶的乘积整除。每个惯性在任一分量非零就足以成为积映射的分歧位，且各处均只驯，所以完整导子为 \(f\mathcal O_K\)。由 \(h(K)=1\)，主理想 Artin 映射在 \((\mathcal O_K/f\mathcal O_K)^\times\) 上的核恰有指数 \(J\)。同一有理素可出现在多个 \(f_p\) 中，取最小公倍数已只计一次。

置 \(Y=m^2/100\)。在 \((Y/2,Y]\) 中取分裂有理素 \(q\)，\(m\) 大时这些素都不除 \(6dm\)。固定上位及一个算术 Frobenius \(g\)。参考 \(A_d\) 真好普通，\(\psi_A(g)=\pi\in\mathcal O_K,\ \pi\bar\pi=q\)；它是同一几何 Frobenius，与 \(p\) 无关。若 \(F_r\) 潜乘，其 Tate 线在各 \(p^{a_p}\) 上都是本原的，故 R1789 的分裂位论证给 \(\pi-\bar\pi\in p^{a_p}\mathcal O_K\) 对每个 \(p\mid m\) 成立。CRT 即 \(\pi-\bar\pi\in m\mathcal O_K\)。该元素非零，标准整基下其绝对值至少为 \(m\sqrt{|\Delta_K|}\)，但上界 \(2\sqrt q\le m/5\)。故这些 \(q\) 都不属于 \(B_r\) 的支撑，且 \(F_r\) 在其上有好约化（R1336 §2；潜好处的度 \(q\) 特纤下降整迹也足够）。于是
\[
  m\mid a_q(F_r)-a_q(A_d),\qquad
  |a_q(F_r)-a_q(A_d)|\le4\sqrt q<m,
  \qquad a_q(F_r)=a_q(A_d).                                     \tag{4}
\]
这是全部素幂同时给出的字面整数等式。固定 \(p\in\mathcal T\)，若 \(\pi-\bar\pi\notin H_p\mathcal O_K\)，则 R1790.(5) 取 \(n=s=a_p,j=j_p,b=b_p\)，以 (4) 代入，得 \(\lambda_{p,j_p}(\operatorname{Fr}_{\mathfrak q})=0\)。只要同时避开这些指定的纯虚整除，\(\mathfrak q\) 就落入 (3) 的整个核。

## 3　同时筛去多个 CM 标量条件

写 \(\mathcal O_K=\mathbf Z+\mathbf Z\omega\)。对奇惰 \(p\) 有 \(p\nmid\Delta_K\)，故 \(\pi-\bar\pi\in H_p\mathcal O_K\) 等价于 \(\pi\) 的 \(\omega\) 坐标被 \(H_p\) 整除。坏素 \(q\) 遂由本原正定整二元二次型
\[
                Q_H(x,y)=N_{K/\mathbf Q}(x+H\omega y),\qquad H=H_p
\]
表示。它的首系数一、判别式 \(H^2\Delta_K\)，一般不是基本判别式。该判别式的真类数是序 \(\mathbf Z+H\mathcal O_K\) 的类数，由环类公式等于 \(H(1+1/p)\)： \(h(K)=1\)，两个序的单位同为 \(\{\pm1\}\)，\(H\) 是单个惰素的幂。对 \(H\le Y^{1/10}\)，一旦 \(Y\) 大于依赖于固定 \(\Delta_K\) 的常数，便有 \(Y\ge(|\Delta_K|H^2)^3\)。采用 Zaman，*Primes represented by positive definite binary quadratic forms*，[Q. J. Math. 69 (2018), 1353–1386](https://doi.org/10.1093/qmath/hay028)，Corollary 1.2，取书中 \(\epsilon=1\)。该已发表推论对任一本原正定整型、所有这类判别式统一无条件给
\[
 \#\{q\le Y: q\text{ 可由 }Q_H\text{ 表出}\}
    \le \frac{8\delta_{Q_H} Y}{h(H^2\Delta_K)\log Y}
       \big(1+O(\log\log Y/\log Y)\big)
    \ll_d \frac{Y}{H\log Y},
\]
其中 \(\delta_{Q_H}\le1\)，取固定 \(\epsilon\) 后误差常数与 \(H,p,m\) 无关。[Zaman 原文 Corollary 1.2 与判别式约定](https://arxiv.org/pdf/1710.08914#page=4)。此使用不依赖随变动二次本域的类数下界或未知 Siegel 常数：基本域 \(K\) 固定，序类数由上式精确已知。这里仅需要统一大 \(Y\) 估计，不从该推论读取数值门槛。

对较大 \(H>Y^{1/10}\) 用 R1790.(7) 的原格计数。因 \(q\) 非平方且为素数，\(y\ne0\)，\(|y|\ll_d\sqrt Y/H,\ |x|\ll_d\sqrt Y\)，故贡献 \(\ll_d Y/H\)；当 \(\sqrt Y/H\) 太小时是空集，不能添加每个 \(H\) 一个 \(\sqrt Y\) 误差。现在
\[
 \sum_{p\in\mathcal T}H_p^{-1}
 \le\frac{\sum_{p\in\mathcal T}\log H_p}
          {\delta\log m\ \log(\delta\log m)}
 \ll_{\delta}\frac1{\log\log m}.
\]
\(\sum\log H_p\le\log m\) 因 \(b_p\le a_p\)。所以较小 \(H_p\) 的总损失为 \(o(Y/\log Y)\)。较大 \(H_p\) 的损失至多 \(O_d(Y^{9/10}\log m)=o(Y/\log Y)\)，因为 \(\#\mathcal T\le(\log m)/\log2\)。固定模 \(|\Delta_K|\) 的分裂素下界给 \((Y/2,Y]\) 原有 \(\gg_d Y/\log Y\) 个分裂素，因而仍有 \(\gg_d Y/\log Y\) 个同时落入 (3) 核的真 Frobenius。可每个 \(q\) 只选一个上位素理想，取向不改变为零的结论。

## 4　合模的面积比较和任意指标

令 \(k=\lfloor c_0\log m/\log(2+\log m)\rfloor\)，\(c_0>0\) 为充分小的绝对常数，\(X=Y^k\)。从刚才的集合 \(\mathcal P\) 取 \(k\) 个不同素理想作无序积，得到不同的理想，范数均不超过 \(X\)，全部与 \(f\) 互素并在同一核。没有额外的余因子需要筛。理想的数目至少为
\[
 \binom{|\mathcal P|}{k}\ge (|\mathcal P|/k)^k
          \ge X\,(c_d/(k\log Y))^k\ge X m^{-1/8}
\]
（\(m\) 充分大，选 \(c_0\) 使 \(k\log(k\log Y/c_d)\le(\log m)/8\)）。若 \(f\le\sqrt X\)，每个理想选一个生成元后均位于半径 \(\sqrt X\) 的同一复圆盘。每一模 \(f\mathcal O_K\) 剩余类所含格点为 \(O_d(X/f^2)\)，而核的类数至多 \(f^2/J\)。由 (3) 总数至多 \(O_d(Xm^{-3/8})\)，矛盾。故 \(f>\sqrt X\)，又 \(f\mid\operatorname{rad}B_r\)，于是 (1) 成立。

实际上 \(m_r\log\operatorname{rad}B_r\le\log B_r\ll_d r^2\)，上界来自固定模型 \(h(x(rG_d))=2r^2\hat h(G_d)+O_d(1)\)。照 R1791 §3 反解 (1) 即得素指标的 (2)。对一般 \(u\) 及 \(r=P^+(u)\) 充分大，R1336 §5 给任何 \(\ell\mid B_r\) 有 \(\ell>r\)、\(v_\ell B_r=v_\ell B_u\)，故 \(m_u\mid m_r\)。这里先在 \(r\) 的**完整最大指数**上构造射线角色，不假定 \(v_p(m_u)=v_p(m_r)\)。对有界 \(r\)，R1336 §5 的固定整除商与 Siegel 论证使 \(B_u>1\) 的素完幂指数有界；再对有限个固定素指数各用 Everest–Reynolds–Stevens 的有限性，得只有有限个这样的 \(u\) 可有 \(m_u>1\)。将这些有限值吸收进 \(C_d\) 即得 (2)。本结论不给原 \(m_u=p,\ r=p\) 一支统一的矛盾，亦不将不同曲线的不同标记合为一个 Galois 模。