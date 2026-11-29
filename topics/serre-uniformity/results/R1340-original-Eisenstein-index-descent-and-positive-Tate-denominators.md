# R1340：Eisenstein 原始分母的正 Tate 位与素指标的一次高度界

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

仍仅考虑 R1331–R1337 固定二挠符号与立方类后留下的四个真正模六 CM 同余分支。\(K=\mathbf Q(\sqrt{-d})\)，\(d=19,43,67,163\)；\(M_d:y^2=x^3+27d^3,\ G=\pm P_0\) 为已定的整非挠生成元。原曲线所对应的点是 \(nG,\ (n,6)=1\)，取 \(n>0\)。\(B_n\) 为其 \(x\) 坐标的正平方分母的平方根；原 \(j=(-4x(nG)/d)^3\)，原真实代表 \(F[6p]\simeq A_d[6p]\)。[R1335](R1335-original-four-Mordell-rank-one-and-prime-index-perfect-power-descent.md) 确定全部原 \(j\) 分母素数正好是 \(q\mid B_n\)，且 \(p\mid v_q(B_n)\)。对所有充分大 \(p,n\)，令
\[
  L=\mathbf Q(\sqrt{-3}),\qquad
  n_-=\prod_{l^a\parallel n,\ l\equiv2(3)}l^a,\qquad
  J(n)=\frac{\prod_{l^a\parallel n,\ l\equiv1(3)}(2a+1)-1}{2}.
\]
则原 \(j\) 至少有 \(J(n)\) 个**互不相同的正 Tate 分母素数**（在 \(K\) 分裂，\(q\equiv1\bmod p\)），另有一个与前述均不同的原分母素数。这些素数都是原整数指标 \(n\) 的原始除子，均有 \(q>n\)。特别，只有负 Tate 分母或只有一个分母素数的原分支，其整个 \(n\) 只能由 \(2\bmod3\) 的素数组成。只要 \(n\ne n_-\)，还有
\[
                          n\, n_-\gg p\log n,\qquad
                          n\, n_-\gg p\log p.                       \tag{EP.1}
\]
对素指标 \(r\equiv1\bmod3\) 这成为 \(r\gg p\log p\)，且有至少两个不同分母素数，其中至少一个正 Tate。结论也适用于从裸素指标完幂由 [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) 重建的真 \(F_r\)。对 \(r\equiv2\bmod3\) 没有给出此一次降阶。

## 1. 完整 CM 理想指标及其有理底素数

在固定域 \(L\) 上，\(M_d\) 的全部几何自同态组成 \(\mathcal O=\mathbf Z[\zeta_3]\)，作用 \((x,y)\mapsto(\zeta_3 x,y)\) 已在 \(L\) 上定义；\(\mathcal O\) 是主理想整环。对非零 \(\alpha\in\mathcal O\)，按
\[
          (x([\alpha]G))=\mathfrak A_\alpha\,\mathfrak B_\alpha^{-2}
\]
以互素整理想定义分母；这是同一整 Weierstrass 模型，绝对范数记 \(N\)。单位只转动 \(x\) 的单位倍，不改分母。对主理想 \((\alpha)\) 用同一分母。特别 \(\mathfrak B_{(n)}=B_n\mathcal O\)。

[Marco Streng，Divisibility sequences for elliptic curves with complex multiplication，Main Theorem 与 Corollary 1.2，印刷页 183–184](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-p.pdf#page=4) 的输入是数域上的整 Weierstrass 模型、非挠有理点、在该域上定义的自同态环及其可逆整理想。这里底域为固定 \(L\)，点 \(G\in M_d(\mathbf Q)\subset M_d(L)\)，环是完整 \(\mathcal O\)，每个非零理想均可逆。故除了有限个 \(\mathfrak a\)，\(\mathfrak B_{\mathfrak a}\) 有一个原始素理想 \(\mathfrak q\)：它不整除任何 \(\mathfrak B_{\mathfrak b}\) 使 \(\mathfrak a\nmid\mathfrak b\)。可同时避开坏位和任何预定有限位：每个固定 \(\mathfrak q\) 最多为一个理想指标的原始除子（否则这两个理想须互相整除）；这只增加有限多个例外指标。在取到的好位处，约化点的 \(\mathcal O\)-消去理想恰为 \(\mathfrak a\)。事实上 \(\beta \bar G=O\) 等价于 \(\mathfrak q\mid\mathfrak B_\beta\)，原始性迫 \(\beta\in\mathfrak a\)，反包含由 \(\mathfrak a\) 的生成元约化即得。Streng 的原推论已给由分裂素因子个数控制的分裂原始除子下界；下文逐个数全部与整数指标有同一收缩的理想，并将其转为原 \(F\) 的 Tate 相位。

考虑满足 \(\mathfrak a\mid(n),\ \mathfrak a\cap\mathbf Z=n\mathbf Z\) 的全部理想。商中 \(1\) 的加法阶为 \(n\)，所以 \(N\mathfrak a\ge n\)，对 \(n\) 大全部同时适用上述定理。对于每个 \(\mathfrak a\) 取一个原始素理想 \(\mathfrak q\)，下方有理素数记 \(q\)。由于 \(G\) 有理，\(\bar G\in M_d(\mathbf F_q)\) 的实际加法阶恰为 \(n\)。所以 \(q\mid B_n\) 且不整除任何不被 \(n\) 整除的指标项。有理非零二挠在 \(q>3\) 仍为二挠，\(n\) 为奇数，故 \(2n\mid\#M_d(\mathbf F_q)\)。Hasse 给 \(2n\le(\sqrt q+1)^2\)，对 \(n\ge7\) 迫 \(q>n\)。

在不同的 \(\mathfrak a\) 之间，同一个有理 \(q\) 上只有同一 \(\mathfrak q\) 或其共轭两个选择。因 \(G\) 有理、自同态共轭与 \(\mathcal O\) 上的标准共轭一致，\(\mathfrak q\) 的消去理想共轭成 \(\bar{\mathfrak q}\) 的消去理想。因此只有共轭的理想指标可能使用同一下方 \(q\)。若 \(\mathfrak a\ne\bar{\mathfrak a}\)，其 \(\mathfrak q\) 也不同于共轭，故 \(q\) 在 \(L\) 分裂。

## 2. 个数及原 Tate 相位

因 \((n,6)=1\)，没有分歧的指数素数。若 \(l^a\parallel n\) 在 \(L\) 惰性，\(\mathfrak a\) 在 \(l\) 的指数必须是 \(a\)。若 \(l=\pi\bar\pi\) 分裂，两个指数 \(i,j\) 落在 \([0,a]\)，且 \(\max(i,j)=a\) 才有规定的收缩。恰有 \(2a+1\) 种。所有选择独立；仅一个理想被共轭固定，即 \((n)\) 本身。故有 \(J(n)\) 个非实共轭轨道和独立的 \((n)\) 轨道。每一轨道选上节一个素数，给 \(J(n)+1\) 个不同有理原始除子，其中前 \(J(n)\) 个在 \(L\) 分裂。

固定下降类 \(\delta(nG)=[x(nG)+3d]=[3d]\) 由 \(n\) 为奇数成立。在任一好分母 \(q\nmid6d\)，\(x=x(nG)\) 有负赋值；从 \(y^2=x^3(1+27d^3/x^3)\) 得 \([x]=1\) 于 \(\mathbf Q_q^\times/\mathbf Q_q^{\times2}\)，因括号是主单位。又 \(1+3d/x\) 为平方，故 \([x+3d]=1\) 在当地，遂 \((3d/q)=1\)。这说明 \(q\) 在 \(K\) 与 \(L\) 的分裂符号总相同，特别上述非实轨道的 \(q\) 在 \(K\) 也分裂。

原异常 \(F\) 在这样的真分母为潜在乘法；于 \(q\ne p\) 的 \(F[p]\) 半单 Frobenius 值是 \(\epsilon,\epsilon q\)，其中 \(\epsilon=\pm1\)；若有二次扭，取同一个 Frobenius 提升。固定 \(A_d[p]\) 在此未分歧，\(F[p]\simeq A_d[p]\)，故惯性二次符号也平凡。原 \(p\) 在 \(K\) 惰性且非分母。分裂 \(q\) 的真正 CM Frobenius \(\lambda_q\in\mathcal O_K,\ N\lambda_q=q\) 在非分裂 Cartan 内；因它的模 \(p\) 特征根之一是 \(\epsilon\in\mathbf F_p\)，乘法表示迫 \(\lambda_q\equiv\epsilon\bmod p\mathcal O_K\)，另一根同为 \(\epsilon\)，所以 \(q\equiv1\bmod p\)。此外 \(\lambda_q\ne\epsilon\)，写 \(\lambda_q=\epsilon+p\beta,\ 0\ne\beta\in\mathcal O_K\)。虚二次整数 \(|\beta|\ge1\)，故 \(q\ge(p-1)^2\)。这里不需补入二次同余的特定方向或更强的 \(2p\) 尺度。

## 3. 小次数 CM 倍点的高度与完整分母赋值

若有分裂的指标因子，取每个分裂 \(l^a\parallel n\) 的指数对为 \((a,0)\)，每个惰因子照旧。所得非实理想在 \(\mathcal O\) 中为 \((\alpha)\)，次数
\[
                   \deg[\alpha]=N(\alpha)=n n_- .
\]
取其上节原始 \(\mathfrak q\mid q\)，故 \(q>n,\ q\ge(p-1)^2\)，且 \(q\mid B_n\)。写 \(\beta=n/\alpha\in\mathcal O\)。因 \(N\beta=n/n_-\le n<q\)，该自同态在此好模型的形式群上的线性项为单位：\([\bar\beta][\beta]=[N\beta]\) 的线性项为单位，而两者均由好模型延拓为整同态。由此在 \([\alpha]G\) 约化为原点的同一 \(\mathfrak q\)，乘 \(\beta\) 不变正参数的赋值，得到
\[
                  v_{\mathfrak q}(\mathfrak B_\alpha)
                  =v_{\mathfrak q}(B_n)=v_q(B_n)\in p\mathbf Z_{>0}.
\]
这里 \(\mathfrak q\) 在 \(L/\mathbf Q\) 的剩余次数和分歧指数均一。因此
\[
 p\log q\le\log N\mathfrak B_\alpha
 \le h(x([\alpha]G))\le 2N(\alpha)\widehat h(G)+O_d(1).
\]
中间首个高度界用 \([L:\mathbf Q]=2\)：分母理想为 \(\mathfrak B_\alpha^2\)，除以二正好得到所写 \(\log N\mathfrak B_\alpha\)。末步是固定曲线的绝对高度差和规范高度在同源下的尺度。代回 \(q>n,\ q\ge(p-1)^2\) 即证 (EP.1)。

尤其当 \(n=r\equiv1\bmod3\) 时，\((\alpha)=(\pi)\)，其余独立轨道 \((r)\) 的原始素位不在 \(\pi,\bar\pi\) 的分母中；它与前一有理 \(q\) 必不同。\(r\equiv2\bmod3\) 时唯一理想为 \((r)\)，本文不给第二素数，也不从高分母赋值断言穷尽惰性指数。