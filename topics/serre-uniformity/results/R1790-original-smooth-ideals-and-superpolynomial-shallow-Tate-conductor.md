# R1790　原最浅 Tate 素数乘积超过任一固定幂，以及反圆分各层的有效下界

沿用 R1789。设 \(A=A_D/\mathbf Q\) 是 Gaussian 或六角 CM 曲线，\(K=\mathbf Q(i)\) 或 \(\mathbf Q(\sqrt{-3})\)，\(p>37\) 惰，\(F[p^n]\simeq A[p^n]\) 是实际全局标记。令 \(s=\min_{\ell:v_\ell j(F)<0}v_p(-v_\ell j(F))\)。本篇处理有最浅 Tate 位且 \(n\le s<2n\) 的情形，置 \(d=2n-s\)。对 \(1\le j\le d\)，定义
\[
 b=d-j+1,\qquad
 f_j=\prod_{\ell:\,s\le v_p(-v_\ell j(F))<s+j,\ v_\ell j(F)<0}\ell .
\]
在下式，\(\log\) 是自然对数。存在绝对有效常数 \(C,c>0\) 及充分大的绝对有效门槛 \(p_0\)，使所有 \(p\ge p_0\)、所有上述 \(D,F,n,s,j\) 同时满足
\[
 \log f_j\ \ge C\, B\log p\,
     \min\!\left\{ B\log p,\ \frac{j\log p}{\log(2j\log p)}\right\},
 \qquad
 B=\begin{cases}
 s,&s\log p\le c\,p^b,\\
 b,&\text{其余}.
 \end{cases}                                                     \tag{1790.1}
\]
特别 \(f_1\) 的素支撑恰是达到最小赋值 \(s\) 的全体有理素数，且
\[
 \log f_1\gg\frac{(2n-s)(\log p)^2}{\log\log p}.                 \tag{2}
\]
因此 \(n=s=1\) 时，在原标记出现的充分大素数中，\(f_1\) 超过 \(p\) 的每个预先固定的幂。若只有一个最浅位，(2) 直接约束该素数。另取 \(j=\lceil d/2\rceil\)，有
\[
          \log f_j\gg \frac{d^2(\log p)^2}{\log(2d\log p)}.       \tag{3}
\]
这里允许 \(p\mid Dg_D\)，标记曲线及坏约化素数均可变化。先前的逐素同余 \(\ell\equiv\epsilon_K(\ell)\bmod p^n\) 只给 \(\ell\ge p^n-1\)；R1719 的双 flex 标记要求两包同时可除。此处只使用现有的一个 \(p^n\) 标记。结论给分母中指定部分的下界，仍允许 \(F\) 的分母随 \(p\) 无界增长。

## 1　小素理想的实际 Cartan 读数

R1789.(3–5) 给原反圆分同态 \(\lambda:G_K\to p^{n-d}(O^-/p^n O^-)\)，像满，其中 \(O=\mathcal O_{K_p}\)，\(O^-=\{a:\bar a=-a\}\)。选择 \(O^-\) 的一个基将像识别为 \(\mathbf Z/p^d\)，取惟一阶 \(p^j\) 商 \(\lambda_j\)。在 \(\mathfrak l\mid\ell\) 的原惯性生成元处，像在 \(\mathbf Z/p^d\) 中的赋值是 \(v_p(-v_\ell j(F))-s\)，上截于 \(d\)。故 \(\lambda_j\) 的完整导子等于 \(f_j\mathcal O_K\)，所有以上素理想都只驯分歧，其余处未歧，\(p\) 处全裂。因 \(h(K)=1\)，主理想 Artin 映射在
\((\mathcal O_K/f_j\mathcal O_K)^\times\) 上定义一个满同态到 \(\mathbf Z/p^j\)。选择单位或取全局一致的互反反号不改变其核。该核精确指数为 \(p^j\)。

下面对原模型的坏素也作小理想估算，以免让 \(D\) 或 \(F\) 的导子混入常数。若 \(\mathfrak q\nmid f_j\) 固定于共轭，则其 \(\lambda_j\) 值是自己的负数，故为零。此论证包括惰、有分歧以及本位的理想。在这两个域中 \(2,3\) 均非分裂。其余待核的素数为分裂 \(q\ge5\)。固定 \(\mathfrak q\mid q\) 及算术 Frobenius 的一个提升 \(g\in G_{K_\mathfrak q}\)。有
\[
 \rho_A(g)=\pi\in\mathcal O_K,\qquad \pi\bar\pi=q.                 \tag{4}
\]
具体地，去扭的固定曲线 \(y^2=x^3-x\) 或 \(y^2=x^3+1\) 于 \(q\) 好，普通约化的 Frobenius 与完整 \(\mathcal O_K\) 作用可交换，是范数 \(q\) 的 CM 整数。在 \(G_K\) 上回到给定扭只乘 \(\mu_4\) 或 \(\mu_6\) 的一个元素。允许 \(q\mid D\)，因而也允许此单位随所选 Frobenius 提升而变。定义 \(h=\min(n,v_p(\pi-\bar\pi))\)。非实坐标确实非零，因为有理整数的范数不可能为质数 \(q\)。

若 \(F\) 在 \(q\) 潜好，则 \(\rho_F(g)\) 的迹 \(a(g)\) 是绝对值至多 \(2\sqrt q\) 的有理整数。这也可直接由好约化解释：在有限正规好扩域上取特殊纤维，算术 Frobenius 的作用是度 \(q\) 的相对 Frobenius 后接由同一 \(g\) 的下降给出的几何同构。下降同构固定零点；所得椭圆曲线自同态的次数为 \(q\)，并由专化作用在全部素于 \(q\) 的 Tate 模上。其迹整，由 \(\deg([u]+[v]\phi)=u^2+uv\,\operatorname{Tr}(\phi)+qv^2\ge0\) 对所有 \(u,v\in\mathbf Z\) 得界。对不分歧的好处它就是通常 \(a_q\)。R1789.(6) 的推导对每个 \(g\in G_K\) 逐矩阵成立，故
\[
 a(g)-\pi-\bar\pi\equiv p^n
               \operatorname{Tr}_{O/\mathbf Z_p}(\pi\lambda(g))
                \pmod {p^{2n}} .                                   \tag{5}
\]
特别左端被 \(p^s\) 除。当 \(4\sqrt q<p^s\) 时，(5) 的左端在整数中为零。写 \(\lambda(g)=p^{n-d}\kappa u\)，\(\kappa\) 是生成纯虚线的单位，则 \(\operatorname{Tr}(\pi\kappa)=(\pi-\bar\pi)\kappa\)，故 \(p^{d-h}\mid u\)（\(h<d\) 时）。于 \(h<b=d-j+1\) 便有 \(\lambda_j(g)=0\)。

若 \(F\) 在分裂 \(q\) 潜乘，模 \(p^n\) 的 Tate 特征线含本原向量，CM 乘法 \(\pi\) 因而是 \(\mathbf Z/p^n\) 标量（R1789 §1）。这给 \(h=n\)。从 (4) 还可得 \(2\sqrt q\ge |\pi-\bar\pi|\gg p^n\)：因 \(p\) 惰且不分歧，\(\pi-\bar\pi\in p^n\mathcal O_K\) 正是非零虚坐标被 \(p^n\) 整除。把 \(\pi=a+b_0\omega\) 写在标准整基 \(\omega=i\) 或 \((-1+\sqrt{-3})/2\) 上，\(|\pi-\bar\pi|=|b_0|\,|\omega-\bar\omega|\)。同样，任意分裂 \(q\) 只要真 \(h\ge b\)，便有 \(q\ge 3p^{2b}/4\)。因此取
\[
               Y=p^{2B}/100                                            \tag{6}
\]
时，在 \(B=b\) 的情形，所有范数 \(\le Y\)、与 \(f_j\) 互素的素理想都入 \(\lambda_j\) 的核；这包括较深 Tate 位处所有不分歧项。此处无需在所有坏素外先增大一项随曲线变化的例外集。

在 \(B=s\) 的情形，删去以下明确的分裂有理素 \(q\)：存在一个范数为 \(q\) 的 CM 整数 \(\pi\) 使 \(\pi-\bar\pi\in p^b\mathcal O_K\)。这一条件允许所有单位旋转与两个共轭取向，包含一切可能损失。若 \(q\le T\) 满足它，在标准整基的本原表达有 \(b_0\ne0,\ p^b\mid b_0,\ |b_0|\ll\sqrt T,\ |a|\ll\sqrt T\)。故删去的有理素数计数
\[
             E(T)\ll T/p^b,\qquad
 \sum_{\substack{q\le T\\q\ {\rm 删去}}}q^{-1}
                     \ll \log(2T)/p^b .                              \tag{7}
\]
在 \(T<3p^{2b}/4\) 时其数为零，否则各非零 \(b_0\) 的数量为 \(O(\sqrt T/p^b)\)，因而 (7) 没有需要独立吸收的 \(\sqrt T\) 误差。删去这些素后，所有互素于导子、范数不超过 (6) 的素理想仍在核内。

## 2　同一核中的光滑理想有多少

以下常数可在这两个固定整环同时选取。记 \(A_K(T)\) 为范数至多 \(T\) 的非零整理想数。每个理想有 \(w_K=4\) 或 \(6\) 个等绝对值的生成元，按复平面圆盘中格点计数即得 \(c_1T\le A_K(T)\le C_1T\)（\(T\ge1\)，调小绝对常数即可）。因此被某个素理想 \(\mathfrak q\) 整除的理想数至多 \(C_1T/N\mathfrak q\)，在 \(T<N\mathfrak q\) 时为零。需要筛去 (7) 的情形，每个 \(T\le Y\) 的余因子中，剔去含上述任一素理想者后仍有至少 \(c_1T/2\) 个；确因每个有理素至多两个上位，总损失 \(\ll T\log(2Y)/p^b\)。这里固定 \(s\log p\le c p^b\) 中的绝对 \(c>0\) 足够小。暂时允许理想含导子素，下一节统一扣除。

选择一个充分小的绝对 \(c_2>0\)，令
\[
 k=\left\lfloor c_2\min\{\log Y,\ j\log p/\log(2j\log p)\}\right\rfloor,
 \qquad X=Y^{k/2},\quad L=X^{(k-1)/(k(k+1))},\quad U=X^{1/(k+1)} .
                                                                    \tag{8}
\]
\(p\) 过一个有效固定门槛便有 \(k\ge3\)。\(U/L=\exp(\log Y/(2(k+1)))\)，通过 \(k\le c_2\log Y\) 可保证包含多个完整二等分区间；每个区间的下端至少为 \(Y^{1/4}\)。对分裂有理素数，模 \(4\) 或 \(3\) 的固定等差数列素数定理给 \(\#\{T<q\le2T:q\ {\rm 分裂}\}\ge c_3T/\log T\)。一个已发表且有效的来源是 Bennett–Martin–O'Bryant–Rechnitzer，*Explicit bounds for primes in arithmetic progressions*，Illinois J. Math. 62 (2018), 427–532, Theorem 1.2：它给固定 \(a=1,\ Q=3,4\) 的 \(\theta(x;Q,a)=x/\varphi(Q)+O(x/\log x)\) 及显式起点。于 \(2T,T\) 相减并除以 \(\log(2T)\) 给上述区间下界。原文 https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf 。

若需 (7) 的筛选，在每个这样的区间至多删去 \(O(T/p^b)\) 个，依 \(c\) 的选择及 \(\log U\le\log Y\)，剩下仍至少 \(c_3 T/(2\log T)\) 个。从每个剩下的分裂素只选一个上位素理想。得到的理想集 \(\mathcal P\) 满足
\[
                  \sum_{\mathfrak q\in\mathcal P} (N\mathfrak q)^{-1}
                                      \gg 1/k .                      \tag{9}
\]
这是因为每个完整区间贡献 \(\gg1/\log Y\)，而其个数 \(\gg \log(U/L)\gg(\log Y)/k\)。固定数域、固定模数的区间估计与变量扭及 \(f_j\) 无关。

取其中有序 \(k\) 个素理想，重复亦可，乘积为 \(\mathfrak g\)。由 \(L^k\le N\mathfrak g\le U^k\)，有
\[
          X^{1/(k+1)} \le T_\mathfrak g=X/N\mathfrak g
                          \le X^{2/(k+1)}=Y^{k/(k+1)}<Y .
\]
用范数 \(\le T_\mathfrak g\) 的任一容许余因子相乘，则得到范数 \(\le X\) 的 \(\mathfrak a\)，且其每个素因子的范数 \(\le Y\)，需要时全都避开 (7)。不同 \(k\) 元组所得同一理想的次数有确切的统一上界：一切被选素因子的范数至少为 \(L\)，计重也不超过 \(\log X/\log L=k(k+1)/(k-1)\le2k\)，故元组至多有 \((2k)^k\) 种，给定元组后余因子唯一。结合 (9) 与余因子计数，所得不同理想个数满足
\[
       \#\{\mathfrak a\}\ge c_4 X(c_5/k^2)^k
                              \ge c_4 X p^{-j/3}.                   \tag{10}
\]
最后的不等式只须再次把绝对 \(c_2\) 选小：\(k\le c_2j\log p/\log(2j\log p)\) 给 \(k(2\log k+|\log c_5|)\le (j/3)\log p\)。以上未按 Frobenius 符号或各扭的好素密度平均。

## 3　用实际指数比较同一圆盘

反设 \(f_j\le\sqrt X\)。由 R1789 的 Tate 特征及原标记，所有 \(\ell\mid f_j\) 均有 \(\ell\ge p^n-1\)。故 \(\omega(f_j)\le\log f_j/\log(p^n-1)\ll k\)；这里使用 \(B\le s<2n\)。与 \(f_j\) 不互素的全部理想在 \(X\) 的计数至多 \(O(kX/(p^n-1))\)，因 \(n\ge j\) 和 (8)，对充分大 \(p\) 一致为 \(o(Xp^{-j/3})\)。从 (10) 扣去它们，仍有 \(\gg Xp^{-j/3}\) 个不同理想；每一个都由 §1 的素理想乘法性落入**同一个** \(\lambda_j\) 核。

每个理想取一个生成元，均位于 \(|\alpha|\le\sqrt X\) 的固定复圆盘，且模 \(f_j\mathcal O_K\) 为单位。在任一固定剩余类，圆盘格点数至多 \(C_6(1+\sqrt X/f_j)^2\le4C_6 X/f_j^2\)；这是复格 \(f_j\mathcal O_K\) 的最短非零间距和不交小圆盘面积比较。核的剩余类数恰为 \(|(\mathcal O_K/f_j)^\times|/p^j\le f_j^2/p^j\)。故同一核至多贡献 \(4C_6X/p^j\) 个生成元，与刚才的下界矛盾。由此 \(f_j>\sqrt X=Y^{k/4}\)，代回 (6)、(8) 得 (1)。对 (3)，取 \(j=\lceil d/2\rceil\) 时 \(j,b\) 均与 \(d\) 同阶。所有起点和计数常数来自两张固定复格和固定 \(Q=3,4\) 的算术级数，完全不依赖 \(D,F\) 或原标记精度。

另一个直接应用是对变化指数的标记给上界。若 \(s=n\)，则 \(d=n\) 且 \(f_{\lceil n/2\rceil}\mid\operatorname{rad}(\mathrm{den}\,j(F))\)。写 \(R=\operatorname{rad}(\mathrm{den}\,j(F))\)，由 (3) 逆解 \(n\log p\ll\sqrt{\log(2R)\log(2+\log(2R))}\)。若 \(n=s=1\)，原最浅位均满足 \(p\mid -v_\ell j(F)\)，故进一步
\(\log \mathrm{den}\,j(F)\ge p\log f_1\gg p(\log p)^2/\log\log p\)。这些不等式只涉及实际已出现的负赋值；对无负位或 \(s\ge2n\) 的原分支，\(\lambda\) 可为零，本证明没有指数 \(p\) 的核可供比较。