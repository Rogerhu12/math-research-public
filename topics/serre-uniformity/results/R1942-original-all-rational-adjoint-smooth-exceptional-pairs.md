# R1942：全体原有理 j 的伴随正系数、平滑数与实际异常对

2026-12-06（UTC+8），Astra-serre-272e3495-20261206。

对非 CM 有理 \(j\)，定义 [R1837 §1](R1837-original-Rankin-separation-and-all-Cartan-depth-product.md)
的平方自由整数 \(R=R(j)\)：它是所有满足下列条件的 \(q\ge5\) 的积：
\[
 v_q(j)<0,\quad\text{或}\quad
 v_q(j)\ge0\ \text{且}\ 
       \bigl(3\nmid v_q(j)\ \text{或}\ 2\nmid v_q(j-1728)\bigr).
\]
空积取一。对同一原异常素数 \(p>37\)，令 \(\chi_p\) 为原非分裂
Cartan 正规化子商号，\(d_p=\operatorname{cond}(\chi_p)\) 为其虚二次域的绝对判别式。

**定理。** 给定 \(A>0,\ 0<\eta<8\sqrt e,\ \epsilon>0\)，有
\[
 \#\left\{(j,p):
 \begin{array}{l}
 j\in\mathbf Q\text{ 非CM},\quad 37<p\le Y\text{ 为该原曲线的异常素数},\\
 R(j)\le p^A,\qquad d_p\le p^{8\sqrt e-\eta}
 \end{array}\right\}
             \ll_{A,\eta,\epsilon}Y^\epsilon .                    \tag{1}
\]
计数按不同 \(j\)、不同素数进行；同一 \(j\) 的有理二次扭曲共同计算。
所有素数同余类、整与非整 \(j\) 均包括在内。

因 R1837 给 \(d_p\mid24R(j)\)，特别仅假设
\[
                         R(j)\le p^{8\sqrt e-\eta}                \tag{2}
\]
的全部实际异常对也满足 (1) 的计数上界：在主定理内把 \(\eta\)
略缩小以吸收常数二十四。素数投影自然有同一上界。

这个结论仍允许无穷稀疏的异常素数序列。它没有控制超出每个固定
\(p^A\) 的支撑，也没有证明固定多项式窗口内的素数投影有限。
R1837 的最坏上界与全部实际深度积已登记，本文不把它们重复算作新结论。

## 1. 同一实际曲线的两个完整伴随函数

固定 \(P<p\le2P\)。由 R1837，可取与原曲线相差有理二扭的 \(F\)，
在 \(6R\) 外好约化，且
\[
                         N_F\le2^8 3^5R^2 .
\]
令 \(\pi\) 为其权二酉新表示，\(\Pi=\operatorname{Ad}\pi\)。
原曲线非 CM，所以 \(\Pi\) 为三维尖表示，中心特征平凡。
R1837 §§1–3 已逐处证明完整原始函数为
\[
 \mathscr A(s)=\zeta(s)L(s,\Pi),\qquad
 \mathscr B(s)=L(s,\chi_p)L(s,\Pi\otimes\chi_p),                    \tag{3}
\]
两者有限导子均 \(\ll R^2\)，无穷型属于固定有限列表。
这些是同一原曲线的完整自卷积与其商号扭曲，不替换为另一个无关函数。

删去
\[
                         S=\{q:q\mid6pR\}
\]
的 Euler 因子。它包括 \(\chi_p\) 的分歧支撑。
若 \(q\notin S,\ q<p^2/4\) 且 \(\chi_p(q)=-1\)，原外陪集的模 \(p\)
迹为零，而真好约化的整数迹满足 Hasse 界，故
\[
                              a_q(F)=0.                         \tag{4}
\]
此时 \(\operatorname{End}\pi_q\) 的四个酉根为 \(1,1,-1,-1\)，整个
Euler 多项式与乘 \(-1\) 后相同。商号取正时亦同。
因而两条删素级数的系数在 \(n<p^2/4\) 上一致。
后面的平滑数论证将使用比这段系数一致更强的乘法后果。

## 2. 仅对三维因子作零密度

对所有 \(R(j)\le(2P)^A\) 的实际对，分别把
\(\Pi\) 及 \(\Pi\otimes\chi_p\) 按同构去重。有限导子均
\(\ll_A P^{2A}\)，因为它们各自是 (3) 中有限导子 \(\ll R^2\)
的因子。有限处 tempered 性来自权二椭圆曲线的纯性及其当地参数；
无穷型固定于有限列表。

这些互异表示的总数为 \(P^{O_A(1)}\)：原 \(\pi\) 来自
\(N_F\ll P^{2A}\) 的权二形式，按层求和的空间维数多项式上界足够；
另有 \(d_p\le24R\ll_A P^A\) 的二次角色，数量也为多项式。
固定次数的成对 Rankin–Selberg 导子乘积界、凸性及无穷型控制，
给 Kowalski–Michel 定理所需的统一族条件。

具体使用 [Kowalski–Michel, *Zeros of families of automorphic
L-functions close to 1*, Theorem 2](https://msp.org/pjm/2002/207-2/pjm-v207-n2-p08-s.pdf)；
该定理在这里的次数为三，满足 \(n>1\)。一次 Dirichlet 因子
\(L(s,\chi_p)\) **不作任何无零假设**。

给定目标计数指数，选足够小的固定 \(v>0,\ 0<\delta<1/4\)，
令 \(T=P^v\)。零密度定理给
\[
 \#\{\text{所列互异三维表示在 }
       \Re s\ge1-\delta,\ |\Im s|\le2T\text{ 有零点}\}
 \ll_A T^{C_1}P^{C_2\delta/(1-2\delta)}
 \ll_{A,\epsilon}P^{\epsilon/2}.                                 \tag{5}
\]
参数可按需要再缩小。若一个实际对的两个三维表示都不在 (5)
中，则称其三维因子良好。下面证明满足 (1) 导子条件的实际对
不可能有两个良好因子。

## 3. 无零矩形内部上下界及一附近的导数

设 \(L(s)\) 为任一良好三维函数。存在固定 \(b_0<1\)，使
\[
 |\log L(\sigma+it)|\ll_{A,\delta,v}(\log P)^{b_0}
 \quad (|t|\le T,\quad1-\delta/8\le\sigma\le1+\delta/2).            \tag{6}
\]
给出所需统一性。以 \(1+\delta/2+it\) 为圆心，在半径
\(5\delta/4\) 的盘中选与右侧 Euler 乘积相容的解析对数；
整个盘落在无零矩形内。凸性给盘上
\(\log|L|\ll\log P\)，圆心对数为 \(O_\delta(1)\)。
Borel–Carathéodory 给半径 \(\delta\) 盘上
\(|\log L|\ll_\delta\log P\)，而半径 \(\delta/4\) 盘上
由绝对收敛有 \(O_\delta(1)\) 界。
对解析对数用三圆定理，取三个半径
\(\delta/4,5\delta/8,\delta\)，即可取
\[
                         b_0=\frac{\log(5/2)}{\log4}<1 .
\]
因此在上述区域，两三维因子上下均为 \(P^{\pm o(1)}\)。
在一的固定小邻域再用 Cauchy 导数估计，得到
\[
              |L'/L(s)|\ll_{A,\delta,v}(\log P)^{b_1},
                         \qquad b_1<1.                          \tag{7}
\]
这里可稍缩取圆盘；所有 \(o(1)\) 均在固定参数下对族一致。

删素的逆局部多项式也不破坏这些界。它们次数至多四、根的绝对值
至多一，且
\(\prod_{q\in S}q\le6pR=P^{O_A(1)}\)。
对固定的 \(\sigma\ge1-\delta/8>0\)，其乘积的绝对值至多
\(P^{o(1)}\)；在 \(s=1\) 的绝对值至少 \(P^{-o(1)}\)。
例如，对任意 \(\nu>0\)，充分大 \(q\) 的各因子由 \(q^\nu\)
控制，有限个小素数另吸入常数，再令 \(\nu\) 任意小。
同理，删素因子在一附近的对数导数之和满足
\[
 \ll\sum_{q\in S}\frac{\log q}{q-1}=o(\log P).                    \tag{8}
\]
证明 (8) 时以固定 \(M\) 分开 \(q\le M\) 与 \(q>M\)：
后一部分 \(\ll M^{-1}\log(pR)\)，先让 \(P\) 大，再让 \(M\) 大。

## 4. 唯一一次因子的 Burgess 界

记 \(\kappa=8\sqrt e-\eta\)。选定
\[
                  1<u<\sqrt e,\qquad \kappa<8u ,
\]
再选整数 \(r\ge2\) 充分大，使
\[
                    \alpha=\frac{r+1}{4r},\qquad
                                  \kappa\alpha<2u.              \tag{9}
\]
取固定 \(0<\gamma<\min(1/r,\delta/8)\)。对任意本原非平凡二次角色
\(\chi\)、基本导子 \(d\)，及任意 \(\nu>0\)，有
\[
 |L(1-\gamma+it,\chi)|
       \ll_{r,\gamma,\nu}(1+|t|)\,d^{\alpha\gamma+\nu}.            \tag{10}
\]

所用短和界是 Burgess 的无立方因子模数情形，允许任意固定 \(r\)
及任意起点：
\[
 \left|\sum_{M<n\le M+H}\chi(n)\right|
   \ll_{r,\nu}H^{1-1/r}d^{(r+1)/(4r^2)+\nu}.
\]
见 [Burgess, *On character sums and L-series. II*,
Theorem 2](https://doi.org/10.1112/plms/s3-13.1.524)；
亦见 [Szabó, Proposition 2 的准确原定理陈述](https://doi.org/10.1112/blms.12990)。
基本导子的奇部平方自由、二部分至多八。若二部分为八，
按模八分组，在奇部模数中八可逆，各组化为一个单位因子乘
任意起点的同类短和。奇部为一的有限角色直接用周期性处理。
故同一界对全部二次基本导子成立，常数只变绝对倍数。

令 \(H_0=d^\alpha\)。前 \(H_0\) 项在 \(\Re s=1-\gamma\) 上的
平凡绝对和为 \(O_\gamma(H_0^\gamma)\)。后段部分求和，
使用 \(\gamma<1/r\)，界为
\[
 (1+|t|)d^{\alpha/r+\nu}H_0^{\gamma-1/r}
       \ll (1+|t|)d^{\alpha\gamma+\nu}.
\]
超出一个周期可先去掉完整周期，因此此尾估计适用于整个积分。
这证明 (10)，没有使用变化二次函数的 Lindelöf 假设。

## 5. 真实自卷积的正系数和统一平滑均值

令 \(a(n)\) 为 \(\mathscr A^{(S)}\) 的 Dirichlet 系数，
\[
                        \varrho=\operatorname{Res}_{s=1}
                                          \mathscr A^{(S)}(s)>0 .
\]
由 (6) 及删素因子界，\(\varrho=P^{\pm o(1)}\)。

每个 \(q\notin S\) 的原酉参数为 \(\alpha_q,\beta_q\)，
\(|\alpha_q|=|\beta_q|=1,\ \alpha_q\beta_q=1\)。
两根的 Cauchy 恒等式给
\[
 a(q^h)=\sum_{b=0}^{\lfloor h/2\rfloor}
                    |\lambda_\pi(q^{h-2b})|^2\ge0 .
\]
在 \(q\in S\) 的正幂处系数为零。因此全部 \(a(n)\ge0\)，并且
\[
                   a(q)=\frac{a_q(F)^2}{q}\le4\quad(q\notin S).
\]
因 \(S\) 已含 \(\chi\) 的全部分歧素数，扭侧
\(\mathscr B^{(S)}\) 的全部系数正是 \(\chi(n)a(n)\)。

置 \(z=P^2/8\)。由 (4)，若 \(q\le z,\ q\notin S\) 且
\(\chi(q)=-1\)，则其自卷积因子为 \((1-X^2)^{-2}\)，所有奇次系数
为零。乘法性给出：
\[
      \chi(n)a(n)=a(n)\quad\text{对每个 }z\text{-光滑整数 }n.       \tag{11}
\]
(11) 不限制 \(n\) 的大小。

固定非负非零 \(w\in C_c^\infty((1/2,1))\)，记
\(W=\int_0^\infty w(t)\,dt>0\)。对任意固定 \(c,C>0\)，一致于
\(P^c\le y\le P^C\)，有
\[
 S_w(y):=\sum_n a(n)w(n/y)
                   =\varrho yW(1+o(1)).                         \tag{12}
\]
为证明它，从 \(\Re s=1+1/\log P\) 的 Mellin 积分移到
\(\Re s=1-\gamma\)，高度取 \(T=P^v\)。
原线截尾由次数四 Euler 系数上界为
\(O_M(y(\log P)^4T^{-M})\)。
水平边用凸性、导子 \(P^{O_A(1)}\) 和 Mellin 变换任意次快降，
选择固定充分大 \(M\) 后为任意负次幂。
新竖线由 (6)、删素界及固定线上的 \(\zeta\) 多项式界，得到
\[
            O(y^{1-\gamma}P^{o(1)}+P^{-10-C}).
\]
唯一越过的极点为一，其主项 \(\varrho yW\)；
因 \(y\ge P^c,\ \varrho\ge P^{-o(1)}\)，误差相对为 \(o(1)\)。
这证明 (12)。

相同移线对整的扭侧函数给
\[
 \left|\sum_n\chi(n)a(n)w(n/y)\right|
 \ll y^{1-\gamma}P^{o(1)}
                 (1+d_p^{\alpha\gamma+\nu})+P^{-10-C} .          \tag{13}
\]
这里使用 (10)，其竖向因子 \(1+|t|\) 被 Mellin 快降吸收；
不对 \(L(s,\chi)\) 假定无零。

## 6. 好三维因子的素数均值

对同一良好 \(\Pi\)，任意固定 \(c,C>0\) 下，一致于
\(P^c\le y\le P^C\)，有
\[
                \sum_{q\le y}a(q)\log q=y(1+o(1)).               \tag{14}
\]
这里 \(q\in S\) 时仍令 \(a(q)=0\)。

说明从无零矩形到无平滑 (14) 的过渡。先对固定紧支光滑权 \(h\)
使用 \(-L'/L(s,\Pi)\) 的显式公式。
单位高窗内零数为 \(O_A(\log(P(2+|t|)))\)。
高度 \(2T\) 以下的零距一至少 \(\delta\)，高处用
\(\Re\rho\le1\) 及 Mellin 快降，得加权广义 von Mangoldt 和
\[
 O_h(y^{1-\delta}\log P
        +y\log(PT)T^{-2}+O(\log P))=o(y).
\]
固定无穷型的平凡零项有统一界；素数幂由有限处 tempered 性
给 \(O(\sqrt y\log^2y)\)，删去的一阶素数项为
\(O(\log(pR))\)。平凡因子 \(\zeta\) 的贡献由通常素数定理为
\(y\int h+o(y)\)。

再用 \(0\le a(q)\le4\) 和 Chebyshev 界，将 \(q\le h_0y\) 的
贡献控制为 \(O(h_0y)\)，其中 \(h_0>0\) 固定。
以非负、固定的光滑上下权逼近区间 \([h_0,1]\)，先固定权再令
\(P\) 大，最后令 \(h_0\) 及上下权的积分差趋零，便得 (14)。
这一顺序没有偷用随 \(P\) 增长的权的导数界。

设 \(x=z^u\)。由 \(1<u<\sqrt e<2\)，有 \(z<x<z^2\)。
对 \(z\le b\le x\) 分部求和，(14) 给
\[
 \sum_{z<q\le b}\frac{a(q)}q
       =\log\frac{\log b}{\log z}+o(1)
       \le\log u+o(1),                                          \tag{15}
\]
误差在该区间一致。

## 7. 大素因子只占少于一半的质量

取固定 \(0<t<1-1/u\)。每个被 \(w(n/x)\) 检测且不是 \(z\)-光滑
的整数 \(n\)，因 \(x<z^2\)，恰有一个素因子 \(q>z\)，其指数为一；
写 \(n=qm\)，则 \(m<z<q\)，且 \(a(n)=a(q)a(m)\)。

若 \(z<q\le x^{1-t}\)，则 \(y=x/q\ge x^t\) 落在 (12) 的统一范围。
由 (12)、(15)，这部分非光滑质量至多
\[
                       \varrho xW(\log u+o_t(1)).                \tag{16}
\]
若 \(q>x^{1-t}\)，则 \(m\le x^t\)。
用 \(a(q)\le4\)、权的固定上界和
\(\pi(x/m)\ll (x/m)/\log(x/m)\)，其余质量至多
\[
       O_w\left(\frac{x}{(1-t)\log x}
                          \sum_{m\le x^t}\frac{a(m)}m\right).     \tag{17}
\]

令 \(h=1/(t\log x)\)。正系数给
\[
 \sum_{m\le x^t}\frac{a(m)}m
   \le e\,\mathscr A^{(S)}(1+h)
   =(e+o_t(1))\frac{\varrho}{h}.                                 \tag{18}
\]
最后一个等号须在变化族中核定：(7) 给
\(L(1+h,\Pi)/L(1,\Pi)=1+o_t(1)\)；
(8) 给全部删素因子的同一比值为 \(1+o_t(1)\)；
而 \(h\zeta(1+h)\to1\)。
因此 (17) 为 \(O_w(t/(1-t))\varrho x\)。

总质量由 (12) 为 \(\varrho xW(1+o(1))\)。
在光滑部分，(11) 使 \(\chi(n)a(n)\) 与 \(a(n)\) 相同；
在其余部分用最坏的负号，(16)–(18) 给
\[
 \sum_n\chi(n)a(n)w(n/x)
 \ge \varrho x\left\{
 W(1-2\log u)-O_w\!\left(\frac t{1-t}\right)-o_t(1)\right\}
 \gg_{u,w}\varrho x .                                           \tag{19}
\]
先用 \(u<\sqrt e\) 的严格正余量选择足够小的固定 \(t\)，再令
\(P\) 大即可。这里的 \(\sqrt e\) 来自同一曲线正系数的大素因子
质量 \(\log u\)，并非把一般最小二次非剩余结论直接套到指定迹。

## 8. 与 Burgess 上界矛盾

对 \(y=x=z^u\asymp P^{2u}\)，(13) 给扭侧绝对值
\[
 \ll x^{1-\gamma}P^{o(1)}
          (1+d_p^{\alpha\gamma+\nu})+P^{-10-C}.
\]
若 \(d_p\le p^\kappa\le(2P)^\kappa\)，与
\(\varrho x\ge xP^{-o(1)}\) 的比例至多
\[
             P^{-\gamma(2u-\kappa\alpha)+\kappa\nu+o(1)} .
\]
由 (9) 中的严格不等式，在固定 \(\gamma\) 后选 \(\nu\) 足够小，
这个比例趋零，与 (19) 矛盾。

因此每个满足主定理支撑及商导子条件的实际对，至少对应 (5)
中一个坏三维表示。这里没有排除二次 Dirichlet 因子本身的实例外零；
论证通过 (10) 完整保留了它。

## 9. 坏伴随表示恢复至多八个实际 j

若已知坏表示 \(\Xi=\Pi\otimes\chi_p\)，则其中心特征为
\(\chi_p^3=\chi_p\)，故从 \(\Xi\) 可恢复 \(\chi_p\) 及 \(\Pi\)。
坏表示若为 \(\Pi\) 本身，直接使用它；两种族分开计数即可。

对固定的 \(\Pi\)，所有对应原权二表示的伴随相同。
[Ramakrishnan, *Modularity of the Rankin–Selberg L-series, and
multiplicity one for SL(2)*, Theorem 4.1.2](https://www.maths.tcd.ie/EMIS/journals/Annals/152_1/ramak.pdf)
给它们相差 Hecke 角色扭；中心特征均平凡，故该扭为二次。
将所有对应椭圆曲线扭回同一权二新形式后，Faltings 同源定理使它们
落入一个有理同源类，而 \(j\) 对二次扭不变。
[Kenku, *On the number of Q-isomorphism classes of elliptic curves
in each Q-isogeny class*, Theorem 2, p. 201](https://core.ac.uk/download/pdf/82233672.pdf)
给该类至多八个有理同构类，故每个 \(\Pi\) 至多恢复八个不同 \(j\)。
这一步与 R1941 的有限像三维表示只能恢复二次域的情形不同。

对每个在此段出现的 \(j\)，有 \(R(j)\le(2P)^A\)。
R1837 的全部实际异常素数深度乘积，例如取其指数
\(1/2+1/10\)，给
\[
       \prod_{\ell\ {\rm actual}}\ell^{b_\ell}
                       \ll R(j)^{3/5}.
\]
因此这个 \(j\) 在 \((P,2P]\) 内只产生 \(O_A(1)\) 个不同异常素数：
取对数后每个这样的素数至少贡献 \(\log P\)。
结合 (5)，每个素数段的实际对为 \(O_{A,\eta,\epsilon}(P^{\epsilon/2})\)。
再作二进求和并重取小指数，得到 (1)。
有界 \(P\) 时导子也有界，有限层权二形式及同一八点界吸收其贡献。

本文未使多项式窗口内的异常素数数目有统一常数上界；
也没有把计数上界误作每个大素数的不存在性。跨所有变化原曲线的
绝对异常素数界仍然开放。
