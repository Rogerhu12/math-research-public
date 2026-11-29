# R1417　相邻项中不同 CM 标记轨的 p/log p 下界

2026-11-29。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume，root 全文纸核。**已证明以下条件命题；原 Serre 目标仍 OPEN。**

在 R1416 的四域同指标、R1396 的原标量 $c=1$ 下，设 $\mathcal Q_p$ 是 $B_{(p+1)/3}$ 中同时满足本原、在 $H$ 完全分裂、$q\equiv1\bmod p$ 及 $\operatorname{Frob}_q(A[p])=\pm I$ 的素数。对于充分大的 $p$，这些素数把原 $R\in X_{\rm ns}(p)(K)$ 约化到 $j=j(A)$ 的几何纤维。将每个约化点唯一提升到同一 $j(A)$ 上的特征零 CM 标记点，取其 $\mathbf Q$-Galois 轨。所占的**不同 CM 标记有理轨数**为 $\gg_d p/\log p$。R1416 已给其加权质量 $\gg_d p^2$ 及在 $K$ 模 $p$ 射线类域分裂；此处从加权质量推出新的 CM 几何分散。同一批标量素数及其 Fermat 剩余斜率已有较强的 $\gg_d p/\sqrt{\log p}$ 下界，这是 R1400 的逐线界在 R1416 正质量子集上的直接应用。仍没有相反方向的根基界。

## 1　同一个父纤维与实际标记

沿用 R1416 的 $X,\mu,j_0,R,D_\infty$。$q\in\mathcal Q_p$ 大于所有固定坏素数且异于 $p$，$j_0\ne0,1728\bmod q$。有理 $j_0$ 上有限 étale 的完整标记概形定义在 $\mathbf Z_q$，所以几何特殊纤维点与几何一般纤维点规范对应，在最大未分歧扩张上可逐点唯一提升。固定 $K$ 的一个 $q$ 位再选择几何延拓，$R$ 是 $K$ 点，换该延拓仅将标记送至 $G_K$ 共轭。这里 $q$ 在 $K$ 分裂，换到另一个 $K$ 位时可能同时把 $R$ 换为它的正规化子反射。因此一个有理素数至多占两条有理轨，每个 $K$ 位的绝对局部权为一半。并且 $R$ 在该位与此点同处一圆盘，$j-j_0$ 深度 $\ge e_q$，见 R1416 (CM.2)。

固定 $A[p]$ 的基以后，$j_0$ 上的几何标记是满基模右 Cartan 和曲线自同构 $\{\pm1\}$；后者在中心且已在 Cartan 中。源 $A$ 真实有 CM $\mathcal O_K$，其 $G_K$ 像入阶 $p^2-1$ 的 Cartan，$\mathbf F_p^\times$ 的中心在任一满基的 Cartan 类上都平凡。因此**任一**几何标记的 $G_K$ 轨长至多 $p+1$，全 $G_{\mathbf Q}$ 轨长至多 $2(p+1)$。此界包括非规范的 CM 标记，毋须把每个点当作 $K$ 有理。所有标记可以放入共同的有限 Galois 域 $E=\mathbf Q(A[p],\zeta)$，界中不会出现 $[E:\mathbf Q]$。

## 2　共轭行的有理小基

若一批 $k$ 条有理标记轨的并为 $\mathcal O$，记 $s=\#\mathcal O\le2k(p+1)$。给每点施加 $t$ 阶消失。R1416 §§2–3 的整函数 $g_i$、(CM.3) 及两条实际 Taylor 界也在**每个** $P\in\mathcal O$ 成立：复盘上不同 $p$ 标记只改变一个斜矩阵；有限位上同一归一微分模函数 $p^h[j(j-1728)]^h(d/dj)^h g_i$ 对全部满水平特征多项式整于 $\mathbf Z[j]$。代 $j=j_0$ 即得
$$
 b_{P,h,i}=p^h h! L_d^h [z^h]g_i(P+z)\in\mathcal O_E,\qquad
 \log\max_{\sigma:E\hookrightarrow\mathbf C}\max(1,|\sigma b_{P,h,i}|)
       \ll_d t\log(2pt)\quad(0\le h<t).
$$
$P+z$ 指以 $z=j-j_0$ 为参数的该支，并非群加法。

将全体 $(P,h)$ 作行构成矩阵 $B$。Galois 严格置换行，因为 $z$ 与 $g_i$ 有理，逐行清分母因子也有理且只依 $h$。设秩 $\rho\le st$，选择 $\rho$ 个独立列和行，非零子式记 $D_0$。对任一非枢轴列，以这些基列的线性组合写出该整列。系数唯一，故 Galois 不变，均在 $\mathbf Q$。它们以 $D_i/D_0$ 表示，$D_i\in\mathcal O_E$，且
$$
       \log\max_{\sigma}\max(1,|\sigma D_0|,|\sigma D_i|)
             \ll_d st\{t\log(2pt)+\log(2st)\}.
$$
$D_0$ 可取自一组未必 Galois 稳定的行；这里只对唯一的列关系主张有理。

对这一个核向量，把所有比 $D_i/D_0$ 的既约有理分母取最小公倍数 $b$。若 $\ell^e\Vert b$，某个比的有理 $\ell$ 赋值为 $-e$；对**每个** $\mathfrak l\mid\ell$，$D_i$ 整迫 $\operatorname{ord}_{\mathfrak l}(D_0)\ge e(\mathfrak l/\ell)e$。故 $D_0/b\in\mathcal O_E$。选一个复嵌入使 $|\sigma(D_0)|/b\ge1$，存在性由非零代数整数的绝对范数至少一。于是所有整数系数在**同一嵌入**下满足 $|bD_i/D_0|\le|\sigma D_i|$ 且 $b\le|\sigma D_0|$；这里用比值本在 $\mathbf Q$。各非枢轴列分别这样处理，得到整个有理核的生成集，每条至多 $\rho+1$ 项，$\log\sum|c_i|$ 有同一个上界。没有用未经归一的域范数作为系数。

若 $\mu-st-1>\mu/6$，R1416 的 Riemann–Hurwitz 及 Serre 对偶给 $\mathscr L(-t\mathcal O)$ 在原 $R$ 无基点。故上面整生成集中一条 $\Phi=\sum c_i g_i$ 在 $R$ 非零。对每个 $q\in\mathcal Q_p$ 及其上使 $R$ 落入 $\mathcal O$ 的 $K$ 位 $w$，均有 $v_w(\Phi(R))\ge t e_q$（以 $v_w(q)=1$ 归一），理由仍为该 CM 标记的真 étale 圆盘中整 Taylor 展开。令 $n_q(\mathcal O)\in\{0,1,2\}$ 计这样的 $K$ 位数。由 (CM.3) 及 $h(j(F))=6p^2\widehat h(G)+O_d(1)$，
$$
 t\sum_{q\in\mathcal Q_p}\frac{n_q(\mathcal O)}2 e_q\log q
 \le 6p^2\widehat h(G)+
             O_d\big(st\{t\log(2pt)+\log(2st)\}+\log p\big).         \tag{MO.1}
$$
界对轨的选择无依赖。

## 3　所占轨数

由 R1416，有固定 $a_d>0$ 使 $\sum_{q\in\mathcal Q_p}e_q\log q\ge a_d p^2$。固定 $t$ 使 $t a_d>12\widehat h(G)+1$。若全部实际占据轨数 $k$ 小于 $c_d p/\log p$，取两个 $K$ 位所占全部轨的并，则每个 $q\in\mathcal Q_p$ 都满足 $n_q(\mathcal O)=2$。此时对充分大 $p$ 有 $st=o(\mu)$，有上述无基点性，而 (MO.1) 的误差 $\ll_{d,t}k p\log p+O_d(\log p)$。选固定 $c_d>0$ 足够小，与 $ta_d p^2$ 矛盾，故 $k\gg_d p/\log p$。每个有理素数至多占两个 CM 轨。对素数与根基可直接消费 R1400 §§1–3 在另一套 Fermat 标记上的更强界：任取每个 $q$ 上的一个 $H$ 位，零向量总质量 $O_d(p)$，每个非零射影剩余斜率的总质量 $O_d(p\sqrt{\log p})$。权重非负，同一上界适用于 $\mathcal Q_p$ 子集。其总质量 $\gg_d p^2$，故它实现 $\gg_d p/\sqrt{\log p}$ 条不同 Fermat 线，亦含这么多不同 $q$。再由 $q\ge dp^2/4$ 得 $\sum_{q\in\mathcal Q_p}\log q\gg_d p\sqrt{\log p}$。CM 轨与 Fermat 线均在同一批素数上出现；未断言两种标签独立。结论描述同一真实相邻项，对所有充分大的原候选 $p$ 一致成立；并未从变化域的 Chebotarev 密度推任何分母消失。全文纸证。