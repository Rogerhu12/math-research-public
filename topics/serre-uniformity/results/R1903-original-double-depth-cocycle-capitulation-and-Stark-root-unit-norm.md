# R1903　原双深环类商上的整二维退出、指定类的不投降与 Stark 根的真单位范数

日期：2026-12-05。已证明以下原双深角色的必要条件；没有宣称其对所有大素数都失败。

沿用 R1898、R1901 的整 $j$、$p>37,\ p\equiv1\bmod12$ 原曲线、实际虚二次商域 $K$、本位未分歧二次整环 $O=\mathcal O_{K_w}=\mathbf Z_{p^2}$、真实全局整 Cartan 深度 $h\ge1$。记 $M=P_1$，$k=2h-1$。R1901 的实际同态 $\Psi:G_K\to T_{2h}$ 指定核域 $N$，用 $u\mapsto u/\bar u$ 将 $T_{2h}$ 写为 $O/p^{2h}$ 中的范数一单位群，记实际角色为 $\eta$。于是
$$
 \mathrm{Gal}(N/K)=\Delta\times G,\quad
 \Delta=C_{p+1},\quad G=\mathrm{Gal}(N/M)=C_{p^k}.
$$
$N/K$ 在惟一 $p$ 位全分歧且异处未分歧。应使用实际直因子域 $N$，不能任取同度的环类商。记 $W=O/p$ 的加法模，$\Delta$ 通过 $\eta\bmod p$ 作用；$\chi$ 是这一对 Frobenius 共轭忠实特征确定的 $\mathbf Z_p$ 型。$\kappa:\mathrm{Cl}(M)\to W$ 为原真实首退出商（R1724），其目标随实际轴的单位或共轭标记一同识别。

## 1. 双深真实余循环

在 R1740 (1740.1)、(1740.7) 对齐的实际本位 LT 轴中，用 $\tau u=\bar u\tau,\tau^2=1$。对 $\gamma\in G_K$ 写
$$
 \rho(\gamma)=(1+w(\gamma)\tau)u(\gamma),\qquad
            u\in O^\times,\quad w\in p^h O .
$$
这等价于 R1901 的 $u+p^hv\tau$，其中 $w=p^hv/\bar u$。它定义的 $w$ 不依赖 $\mathbf Z_p^\times$ 标量。相乘用
$$
  (1+w\tau)(1+(u/\bar u)w'\tau)
   =d+(w+(u/\bar u)w')\tau,\qquad
  d=1+w\overline{(u/\bar u)w'} .
$$
将右边写成 $(1+w''\tau)d$，得到 $w''=(w+(u/\bar u)w')/\bar d$。因 $\bar d\equiv1\bmod p^{2h}$，
$$
       c_{2h}(\gamma)=p^{-h}w(\gamma)\pmod {p^{2h}}
       \ \in Z^1\bigl(K,(O/p^{2h})(\eta)\bigr).
$$
其在实际本位的整个 $G_{K_w}$ 为零，在其余有限位的惯性群为零：前者来自完整本位 LT Cartan，后者来自整 $j$ 与 R1898 的射影惯性平凡。模 $p$ 在 $G_M$ 上就是同一 $h$ 级偏轴首系数；左、右归一化的标量因子在 $G_M$ 的剩余射影 Cartan 平凡时消失。改变轴的剩余标记只给 $W$ 的同构，余边界在 $G_M$ 上也消失。

限制到 $G_N$，$\eta$ 平凡，所得为同态。它满射：R1740 (1740.1) 给真实闭像包含 $1+p^hM_2(\mathbf Z_p)$，所以任意 $1+p^ht\tau$ 都是实际矩阵；其 $u=1,\eta=1,c_{2h}=t\bmod p^{2h}$。有限位局部条件给普通类群满射
$$
                   \varphi:\mathrm{Cl}(N)\twoheadrightarrow O/p^{2h},
$$
且所有 $p$ 位完全分裂。余循环公式给 $\mathrm{Gal}(N/K)$ 在这个商上的作用准确为 $\eta$。

## 2. 原类延拓的准确读数

记 $j:\mathrm{Cl}(M)\to\mathrm{Cl}(N)$ 为理想延拓。范数 $\mathrm{Cl}(N)\to\mathrm{Cl}(M)$ 满，因为 $N/M$ 的每个非平凡子扩张均在惟一 $p$ 位分歧，故与 $M$ 的 Hilbert 类域不交；交换互反或 Chebotarev 给范数满。取 $a=\mathrm{Norm}_{N/M}x$。由互反的范数相容性与首系数识别，
$\kappa(a)=\varphi(x)\bmod p$。另一方面，$j a=\sum_{g\in G}g x$（类群加法），故
$$
        \varphi(j a)=\Bigl(\sum_{g\in G}\eta(g)\Bigr)\varphi(x)
                    =p^k\kappa(a)\ \in O/p^{k+1}.                 \tag{1}
$$
这里最后用 $p^k:O/p\hookrightarrow O/p^{k+1}$。确取 $G$ 生成元，其 $\eta$ 像 $z$ 具有阶 $p^k$、可写 $z=1+p\beta$。对 $p$ 奇，
$\sum_{i=0}^{p^k-1}z^i\equiv p^k\bmod p^{k+1}$：二项展开项 $j\ge2$ 的估值至少 $k-v_p(j)+j-1\ge k+1$。因此 $\ker j\subset\ker\kappa$。这是同一首退出类的不投降条件，光知道两个类群分别存在大小合适的商不能推出式 (1)。

## 3. 对原真单位的含义

写 $U_L=\mathbf Z_p\otimes\mathcal O_L^\times$，并令 $C_M=\mathbf Z_p\otimes\mathcal E_M$，其中 $\mathcal E_M$ 是 R1827 同一真椭圆单位群。R1827 §2–3 在 $M$ 给
$$
 e_\chi U_M\simeq O,\quad e_\chi C_M=p^b e_\chi U_M
            =O(e_\chi U),\quad
 \#e_\chi(\mathbf Z_p\otimes\mathrm{Cl}(M))=p^{2b},\quad b\ge1,
$$
其中 $U$ 就是 R1827 (1) 的实际 Stark 范数单位。这些等式不假设 $p\nmid h_K$：这里 $M/K$ 的阶 $p+1$ 素于 $p$，忠实非平凡角色在唯一 $p$ 位分歧；R1827 的逐角色指数等式正适用。$b\ge1$ 来自同一 $\kappa$ 的满射。令 $j_\chi$ 为 $j$ 的 $\chi$ 部分，则
$$
      [e_\chi U_M:\mathrm{Norm}_{N/M}(e_\chi U_N)]
               =\#\ker j_\chi\ \le p^{2b-2}.                       \tag{2}
$$
证明等号：Hilbert 90 及 $1\to\mathcal O_N^\times\to N^\times\to P_N\to1$ 给 $P_N^G/P_M=H^1(G,\mathcal O_N^\times)$。$I_N^G/I_M$ 由唯一分歧素理想生成，而 $\Delta$ 固定此理想；取忠实非平凡的 $e_\chi$ 后为零。因此在 $\mathbf Z_p$ 系数上 $\ker j_\chi=H^1(G,e_\chi U_N)$。Dirichlet 单位表示给 $e_\chi(U_N\otimes\mathbf Q_p)\simeq\mathbf Q_{p^2}[G]$：选择 $K$ 的一个复嵌入，全部复位成 $\Delta\times G$ 的正则集，增广核取 $e_\chi$ 后与正则模相同。故 $e_\chi U_N$ 的 Herbrand 商为一（与 $O[G]$ 交换格，有限群模的 Herbrand 商为一），循环群公式给
$$
   |H^1(G,e_\chi U_N)|
      =|\widehat H^0(G,e_\chi U_N)|
      =[e_\chi U_M:\mathrm{Norm}_{N/M}e_\chi U_N].
$$
式 (1) 及 $\kappa$ 满给不等式，因 $W$ 的阶是 $p^2$。这是普通单位群，未把元素范数和单位范数等同。

特别地，$e_\chi U_M$ 是 $O$ 的秩一格，其范数子格为 $p^e e_\chi U_M$，式 (2) 给 $e\le b-1$。从而
$$
                 \boxed{\ p^{-1}e_\chi U
                       \ \in\mathrm{Norm}_{N/M}(e_\chi U_N).\ }
$$
这是 $p$-完备化的真单位范数格中的确切包含；除以 $p$ 由 R1827 的 $b\ge1$ 及无 $p$-挠保证。若 $b=1$，整个 $e_\chi U_M$ 均由上层真单位取范数，原 $e_\chi\mathrm{Cl}(M)_p=W$ 在 $N$ 不投降。若指定 $N$ 的范数格不含这个 Stark 根，或原有 $\kappa(a)\ne0$ 而 $a$ 在 $N$ 投降，则该实际分裂角色不能来自原曲线。要排除一个未定向的 $K,p$ 必须对其所有实际可能的角色作证，不能任意选一项。

R1724 给原 $W$，R1740 在原 $h$ 级射影分点域内给 $W_h$ 最大商，R1827 给旧 Stark 单位格指数及模 $p$ 幂判据；R1901 提供指定高环类循环直因子。这里的基域是其核域 $N$，新条件把同一 $\kappa$、理想延拓及真单位范数联系起来。仅凭 $p^{-1}e_\chi U$ 在下层完整单位格内，或已知 Stark 单位的范数相容性，均未得到其 $p$ 根属于上层真单位范数格。尚无一致证明此条件对每个大 $p$ 的全部实际可能数据都失败。


## 原输入、来源与范围核验

- [R1740 (1740.1)、(1740.7)](R1740-original-all-local-Cartan-types-Tate-depths-and-maximal-unramified-division-quotient.md) 给同一实际闭像的全部主核与原本位轴模 $p^h$ 的一致性；本条没有用抽象同型群替换真实表示。
- [R1898](R1898-original-projective-division-tower-and-minimal-anticyclotomic-base.md) 给本条整 $j$、$p\equiv1\bmod12$ 范围的全本位 LT Cartan 与其它地方射影惯性零；[R1901](R1901-original-double-depth-ring-class-splitting-and-ideal-power-test.md) 给本条实际 $\eta$ 和指定直因子域 $N$。
- [R1827 §§2–3](R1827-original-projective-Stark-unit-and-exact-class-group-power-criterion.md) 给同一 $\chi$ 的真单位格、单个 Stark 范数生成元及精确普通类群指数。其有限层 Rubin/OV 输入已按原前提核定；不添加类群循环性或 $p\nmid h_K$。
- 这里使用的 Hilbert 90、循环 Tate 上同调及同有理表示整格的 Herbrand 商不变性，可对照 [Milne, Class Field Theory, II §1、§3，VII §3 Lemma 3.4](https://www.jmilne.org/math/CourseNotes/CFT.pdf)。上文已对本条忠实角色逐步给出单位范数与投降核的等式。

全部条件只约束原表示指定的导子层。不能将任意更大交换扩张中的主理想化，或允许新辅助分歧素数的存在定理，改写成该固定 $N/M$ 的投降。上述结论亦不取代全部除法塔的相容性或异常素数投影的有限性。
