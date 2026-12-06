# R1959：原对偶 Selmer 线与低权二次扭曲

日期：2026-12-06。会话：Astra-serre-272e3495-20261206。

本条给同一指定素位的精确维数公式，并无条件计算实际低权曲线的二 Selmer 维数；不预设其解析秩、Sha 有限或一个未验证的二逆定理。

设 \(p>37,\ p\equiv11\bmod12,\ K=\mathbf Q(s),\,s^2=-3,\ N=p+1,\ m=(p-1)/2\)，保留[二素数下降](R1957-original-integral-Sha-descent-and-Weber-half-index-Euler-criterion.md)的 \(H=H_{3p},\,\alpha=\eta_+^{-1},\ E_0:y^2=x^3+1\)，及 \(S_{\bar\alpha}=e_{\bar\alpha}\operatorname{Sel}_p(E_0/H)\)。令
\[
 E'_p:\ y^2=x^3-4p^3,\quad
 t=\dim_{\mathbf F_p}\operatorname{Sel}_p(E'_p/\mathbf Q),\quad
 z=\dim_{\mathbf F_p}\ker(\operatorname{Sel}_p(E'_p/\mathbf Q)
              \to H^1(\mathbf Q_p,E'_p[p])).
\]
则
\[
 \boxed{\ \dim_{\mathbf F_{p^2}}S_{\bar\alpha}=2z+1-t.\ }       \tag{1}
\]
特别 \(S_{\bar\alpha}=0\) 恰当 \(t=1,z=0\)：若 \(z=0\)，由 \(p^\infty\) 奇偶及 Cassels 配对有 \(t\) 奇，且 \(t\le1\)；反向因为两边的严格核都具有维数 \(z\)。所以 \(\operatorname{Sel}_p(E'_p/\mathbf Q)\) 不能由一个当地非零的类张成时，原 \(e_\alpha P\) **在全局点格被 \(p\) 除**，从而原 Weber 短系数为零。这是二素数下降的逆否；没有推出 \(b_{h',2}=0\)。

## 1. 真实剩余曲线及远离 \(p\) 的条件

记 \(\omega=\bar\psi_0:G_K\to k_2^\times\) 是固定 CM 作用的模 \(p\) 角色，\(\kappa_4\) 是固定立方 Kummer 角色。由 R1957 A–B 部所固定的原 CM 角色及 \(u(a)^{(p-1)m}=u(a)^2\) 的真实有限部分，
\(\bar\eta_+=\omega^{(p-1)m}\kappa_4\)。对 \(e_{\bar\alpha}=e_{\eta_+}\) 的右正则投影作 Shapiro（[R1957 A.2](R1957-original-integral-Sha-descent-and-Weber-half-index-Euler-criterion.md)），故其剩余角色为
\[
 \omega\bar\eta_+^{-1}
 =\omega^{p-(p^2-1)/2}\kappa_4^{-1}
 =\omega^p\kappa_4^{-1}\chi_{-p},
 \qquad\chi_{-p}|_{G_K}=(\mathrm{Nm}\,\omega)^{(p-1)/2}.
\]
对 \(k_2\) 系数取 \(p\) 次方，得 \(\omega\kappa_4\chi_{-p}\)。它属于上面的**实际**有理曲线：\((x,y)\mapsto(\sqrt[3]4x,2y)\) 是从 \(E_0\) 到 \(E_4:y^2=x^3+4\) 的同构，其 Galois 余因子为 \([\kappa_4]\)，再以 \(-p\) 二次扭。两个表示在 \(G_K\) 均是一维 \(k_2\) 模。它们到 \(G_{\mathbf Q}\) 的真实共轭都是半线性对合，不同选择只差一个范数一标量；有限域 Hilbert 90 给 \(k_2^\times\) 标量使对应在 \(G_\mathbf Q\) 相容。任一这样的标量均保持下述 \(k_2\) 直线。原 \(S_{\bar\alpha}\) 中 \(c\)-不动部的 \(\mathbf F_p\) 维等于其 \(k_2\) 维（实、虚部以 \(s\) 互换），故可在 \(\mathbf Q\) 上比较。

在每个 \(v\nmid p\)，两套条件同为未分歧。好处取通常未歧 Kummer。坏处两条 \(j=0\) 曲线在有限扩张后始终潜好，几何 Néron 分量阶至多四；在最大未歧扩张的单位连通部分，乘 \(p\) 满射（剩余特征不同于 \(p\)）。因此 Kummer 像包含于未歧子群；其维数等于 \(H^0(F_v,E[p])\) 的维数，也等于未歧子群的维数。上述 e 分量起初在 \(H\) 上计算；因 \(H/K\) 及 \(K/\mathbf Q\) 次数素于 \(p\)，对惯性限制的核也素于 \(p\) 的有限商给出，故未歧条件在限制和投影后完全对应。无穷处 \(p\) 奇无贡献。

## 2. 在原 \(p\) 位区分两个局部平面中的真线

写 \(K_p=\mathbf Q_{p^2},\,M=K_p(E_0[p]),\,H_w=K_p(\pi),\ \pi^N=p\)。R1957 的真 LT 参数给 \(M/K_p\) 全歧 \(p^2-1\)（若先扩未歧常数，对跳跃无影响），且 \(H_w\subset M\)。对局部 \(K_p\) 的 Kummer 线限制到 \(M\)，比较由核切出的实际扩张。原 \(e_{\bar\alpha}\) 的点对数格为 \(\pi^m\mathcal W\)，\(\mathcal W=\mathbf Z_{p^2}\)，因 \(\bar\alpha=\eta_+\) 原惯性指数为 \(m\)。非零模 \(p\) 点在形式群上作代表有 \(K_p\)-正规化深度 \(m/N\)，这是[R1957 B.3–B.4](R1957-original-integral-Sha-descent-and-Weber-half-index-Euler-criterion.md) 的等距对数用于此幂等。可选任一实在形式点有该对数，因对数为真形式群与极大理想的整同构。

低权 \(E'_p\) 在 \(H_w\) 也等同于 \(E_0\)：\(p\equiv2\bmod3\)，故 \(4\) 在 \(\mathbf Q_p\) 已有立方根，\(\sqrt{-p}\in H_w\)（\(-1\) 在 \(K_p\) 为平方）。\(E'_p(K_p)\) 的完备 Kummer 点格因此是 \(E_0(H_w)\) 的二次反不变格，对数为 \(\pi^{N/2}\mathcal W\)。手续为二次限制次数素于 \(p\) 及固定素元 \(\pi^{N/2}\)；低权非零点的深度是 \((N/2)/N\)。真实剩余比较尚含上一节的标量共轭；对 \(M\) 上的 Kummer 同态只给靶 \(E[p]\) 加一个可逆 \(\mathbf F_p\)-线性变换，不改变核。

具体地，若 \(X\) 有上述深度 \(s_0/N\)，其中 \(s_0=m\) 或 \(N/2\)，取 \(pY=X\)。height-two formal LT 的 Newton 多边形给 \(v_{K_p}(Y)=s_0/(Np^2)\)（首项 \(-pT+T^{p^2}\) 模型，\(s_0/N<1\)）。故 \(v_M(Y)=(p-1)s_0/p^2\) 的分母恰 \(p^2\)；\(M(Y)/M\) 已全歧 \(p^2\)，且因 \(M\) 含全 \(p\) 挠为 Galois。任一非平凡 \(\sigma\) 的形式差为非零 \(p\) 挠，在该扩张正规化赋值 \(p^2\)。普通参数差也有此赋值，因为形式减法为 \((T_1-T_2)\) 乘常数项一的整单位。置 \(r=(p-1)s_0\)，取 \(Ar+Bp^2=1\)，则 \(Y^A\varpi_M^B\) 是此扩张的素元且 \(p\nmid A\)（这里 \(Y\) 指形式坐标）。由此对各非平凡 \(\sigma\)，素元的相对差赋值是 \(p^2-r\)，所以唯一的下／上跳均为
\[
                  p^2-(p-1)s_0.                                \tag{2}
\]
两条线的跳跃相差 \(p-1\)。非零 \(k_2\) 标量和系数共轭都是 \(E[p]\) 的双射，不改同态的核或跳跃。故在 \(H^1(K_p,E'_p[p])\) 中两条有限 \(k_2\) 线不同。它们稳定于二次共轭，其 \(\mathbf F_p\) 不动线在 \(H^1(\mathbf Q_p,E'_p[p])\) 亦不同。
## 3. 有理处的两线互补与全局维数

令 \(W=E'_p[p]\)，\(B=H^1(\mathbf Q_p,W)\)。上节 \(M\) 的真 \(p\) 挠在 \(H_w\) 上无不动元，故 \(H^0(\mathbf Q_p,W)=H^2(\mathbf Q_p,W)=0\)。当地 Euler–Poincaré 公式给 \(\dim B=2\)。以 Weil 配对作 cup 并取局部不变量，得到非退化的**对称**双线性型（两个反号相消）。\(E'_p\) 的有限线各向同性。原线也各向同性：先限制到 \(H_w\)，两输入原本是 \(E_0\) 的有限类，故配对为零。真实剩余系数换基的 Weil 乘子为某个可逆行列式，不改零性；限制域次数亦为 \(p\) 单位。两个不同的各向同性直线遂是这个分裂对称平面中全部各向同性直线：若取两线各一个基元 \(u,v\)，非退化给 \((u,v)\ne0\)，故 \(au+bv\) 各向同性恰为 \(ab=0\)。

把两个 Selmer 结构在 \(p\) 同时放松，其他位取共同的自对偶 Kummer 条件，记所得全局像为 \(J\subset B\)。Poitou–Tate 的严格／放松比较给 \(J=J^\perp\)：带其余位原条件的放松空间映到 \(B\) 后再映到其对偶的放松 Selmer 群之对偶，第二映射正是与局部像配对；精确性识别核和像。原有 Weil 自对偶与各处原 Kummer 的自正交使这两处的放松群一致。因此 \(J\) 是一条各向同性直线，恰是上述两线之一。共同零条件的核维为 \(z\)；两个 Selmer 维数是 \(z\) 和 \(z+1\)，且按第一个为 \(t\) 唯一确定第二个，证明 (1)。如 \(e_\alpha\delta P\ne0\)，二素数下降已给 \(S_{\bar\alpha}=0\)，于是 \(z=0,\ t=1\)。反过来，(1) 自身不证明 \(e_\alpha\delta P\ne0\)。

低权的严格局部核可按有理点读：在最小模型 \(y^2=x^3-4p^3\)，\(p>3\) 约化 \(I_0^*\)，几何分量群指数二，\(E^0/E^1\simeq\mathbf F_p^+\)。当地无 \(p\) 挠，故 \(p E^0=E^1\)（右边为形式核，指数 \(p\)，左边亦指数 \(p\)）。于是一个有理非二挠点 \(Q\) 在此处 \(p\) 可除当且仅当 \(v_p(x(2Q))<0\)；把 \(Q\) 换为 \(2Q\) 仅乘 \(p\) 单位，而 \([2]Q\in E^0\)。若另证 \(Q\) 在全局非 \(p\) 倍，这就是 \(z>0\) 的证书。该稿不主张已有这样的 \(p,Q\)。

设 \(x(Q)=X/Z^2,\ y(Q)=Y/Z^3\) 为原始整式、\(X,Z>0\)。若 \(Q\) 非挠且 \(X\le p^2\)，必在 \(\mathbf Q_p\) 非 \(p\) 倍。因 \(X^3>4p^3 Z^6\)，故 \(p\nmid Z\)。若 \(p\nmid X\)，约化在光滑仿射部分，给 \(\mathbf F_p^+\) 的非零元。否则 \(X=pA,\ A\le p\) 且 \(Y^2=p^3(A^3-4Z^6)\)，故 \(p\nmid A\) 且 \(v_p(A^3-4Z^6)\) 为正奇数。倍点公式
\[
 x(2Q)=\frac{p A(A^3+32Z^6)}{4Z^2(A^3-4Z^6)}
\]
表明若 \(Q\) 局部 \(p\) 可除，则 \(v_p(A^3-4Z^6)\ge3\)（分子括号模 \(p\) 是 \(36Z^6\)）。这与 \(0<A^3-4Z^6<p^3\) 矛盾。

## 4. 所有这些素数上的完整 \(2\)-Selmer 上界

有 \(\dim_{\mathbf F_2}\operatorname{Sel}_2(E'_p/\mathbf Q)=1\)，所以 \(\operatorname{rank}E'_p(\mathbf Q)\le1\)。证明：三次下降代数 \(F=\mathbf Q(\sqrt[3]2)\)（\(\sqrt[3]4\) 与它同域），无有理二挠。三个非零二挠点的 Weil 配对给
\[
  0\longrightarrow E'_p[2]\longrightarrow
       \operatorname{Res}_{F/\mathbf Q}\mu_2
       \xrightarrow{\operatorname{Nm}}\mu_2\longrightarrow0.
\]
对角嵌入是范数的截面，因为三为奇数。Kummer 与 Shapiro 因而把 \(H^1(\mathbf Q,E'_p[2])\) 识别为 \(F^\times/F^{\times2}\) 到 \(\mathbf Q^\times/\mathbf Q^{\times2}\) 的范数核；实际点映为 \(x-p\sqrt[3]4\)。这给所需的 norm-square 上界，而不把所有这样的平方类默认成 Selmer 类。\(2,3\) 都全歧，分别用 \(\sqrt[3]2\) 及 \(1+\sqrt[3]2\) 的 Eisenstein 方程；范数平方于二处均迫唯一 \(f=1\) 素的赋值偶。\(q\nmid6p\) 处好约化且余特征奇，未歧 Kummer 给在 \(F\) 全部 \(q\) 素处赋值偶。\(p\equiv2\bmod3\)，\(X^3-2\) 在 \(\mathbf F_p\) 分解为 \((1,2)\)，第一素也因范数须偶，惟 \(f=2\) 处能有一个自由奇偶。

\(F\) 的判别式绝对值至多 \(108\)，签名 \((1,1)\)；Minkowski 上界 \((4/\pi)(6/27)\sqrt{108}<3\)，而唯一范数二素理想由 \(\sqrt[3]2\) 生成，故 \(h_F=1\)。给定各素赋值奇偶，可能平方类是一组单位类；单位秩一，\(\operatorname{Nm}(-1)=-1\) 固定所需符号，所以范数平方单位自由度至多一。以上总维数至多二。

母曲线 \(E_4:y^2=x^3+4\) 的级为 \(108\)。它在二、三处的根号分别为 \(-1,+1\)，无穷处为 \(-1\)，所以全局根号为 \(+1\)（实际模型 108.a2；二处 \(IV^*\)、三处 \(II\)）。\(-p\) 为素于108的基本判别式，因此二次扭根号为 \(\chi_{-p}(-108)=-1\)，因 \(\chi_{-p}(3)=1\)。Dokchitser–Dokchitser 定理 1.4=4.19 对所有 \(E/\mathbf Q\) 和所有素数 \(\ell\) 给出 \(\ell^\infty\)-Selmer **余秩**的奇偶等于解析秩的奇偶，文献在 \(\ell=2\) 归于 Monsky。对每个 \(\ell=2,p\)，\(E'_p(\mathbf Q)[\ell]=0\)；椭圆曲线 Cassels 交替配对在 \(\Sha[\ell^\infty]\) 模可除部分后非退化，故有限模 \(\ell\) 的 Selmer 维数与该余秩同奇偶。这给 \(t\) 奇，并以二下降上界给准确的 \(2\)-Selmer 维数一。这里只得 Mordell–Weil 秩上界，未将其奇偶直接替成有限或无穷 Selmer 余秩，亦没有使用任何当代的 \(2\)-converse 声称解析秩恰一。

另可排除原 Weber 点在指定特征零分量完全消失。令 \(g_b\pi=\chi(g_b)\pi\)。对 \(e_\chi P\) 用原式 (5) 取指数一，\(\mathcal L'(0)\) 是单位，所有较高返回模 \(p\) 消失（首次 \(1+N\equiv2\bmod p\)）；故这个点特征零非零。原 \(\alpha=\chi^{1+N/2}\)，\(1+N/2\) 素于 \(N\) 且与 \(1\bmod3\) 同余；\(\zeta_N\mapsto\zeta_N^{1+N/2}\) 固定真 CM 系数域 \(K\)。在实际 \(E_0(H)\otimes_{\mathcal O_K}K(\mu_N)\) 上共轭标量并保持 \(P\)，即给 \(e_\alpha P\ne0\) 于特征零。因此剩余全局除法确系有限指数问题。此共轭一般改变被选素位，不能据此传递 \(\chi\) 槽的模 \(p\) 非消失。

## 5. 新结论的使用边界与一手来源

上式 (1) 还有一个直接推论：\(t\) 为奇数，而 \(t-z\in\{0,1\}\)，所以原对偶槽维数为偶数；它非零时至少为二。又
\[
 S_{\bar\alpha}=0
 \quad\Longleftrightarrow\quad z=0
 \quad\Longleftrightarrow\quad (t,z)=(1,0).
\]
这里的 \(z\) 是实际低权 \(p\)-Selmer 群在原 \(\mathbf Q_p\) 处的严格核；不能换成 Mordell–Weil 秩或特征零点的非零性。

二 Selmer 维数一只给 Mordell–Weil 秩至多一。它不排除 \(\Sha[2^\infty]\) 的可除部分，故未推出 Mordell–Weil 秩恰一，也未推出 \(L'(E'_p,1)\ne0\)。同样，即使某个非挠点已生成全局 \(p\)-Selmer 群，也仍须核其在 \(\mathbf Q_p\) 的非零定位。第 3 节的小坐标点是该定位的充分证书，不断言这样的点总存在。

所有原半指标、原 Robert 普通类群与两个有限局部条件保持 R1957 的原嵌入。若本条给对偶槽非零，只能用已证 Euler 下降的逆否推出实际 Weber Kummer 类为零；未直接推出另一指定 Robert 系数为零，也不称原异常曲线已经排空。

一手参考：T. Dokchitser–V. Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Theorems 1.4/4.19, https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf ；原母曲线 https://www.lmfdb.org/EllipticCurve/Q/108/a/2 ；原 CM 角色、LT 标架、Kummer 及下降分别见 R1957 A–D 部。
另见 B. Mazur–K. Rubin, *Kolyvagin Systems* 的全局对偶比较，https://doi.org/10.1090/memo/0799 。本文第 3 节已逐项给出所用严格／放松比较的自对偶识别。乘二描述亦可核作者 M. Stoll 的 [Descent on elliptic curves](https://arxiv.org/pdf/math/0611694)；本文第 4 节直接给出三次代数范数正合列和全部所需赋值、类数及单位计数。
