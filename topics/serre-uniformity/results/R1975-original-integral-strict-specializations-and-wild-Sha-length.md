# R1975：原指定 CM 角色的整严格群特化与深野层准确长度

2026-12-06；Astra-serre-272e3495-20261206。kummer 构造，root 逐项复核有限／无限真实条件、同一整特化、Smith 核像与分歧系数长度。

\(p\equiv11\bmod12\) 充分大，沿用 [R1962](R1962-original-dual-Sha-integral-length-and-elliptic-function-unit-criterion.md)、[R1965](R1965-original-low-weight-Fricke-orbit-and-all-prime-Heegner-rank-one.md)、[R1969](R1969-original-primitive-CM-orbit-integral-length-average-and-zero-Sha-slots.md)、[R1971](R1971-original-Sha-and-exact-anticyclotomic-wild-layer-Selmer-alternation.md)、[R1973](R1973-original-elliptic-Selmer-tower-and-single-strict-parameter.md)。取 \(K=\mathbf Q(\sqrt{-3}), W=\mathbf Z_{p^2},k=W/p\)，
\(E=E_4^{(-p)}\)。在共轭的 \(W\)-模坐标写其 Tate 字符为 \(\phi_0=\bar\psi_4\delta,\ \delta=\chi_{-p}\)，此坐标仍对应原先指定的复乘素位。置
\[
 \nu=\psi_0\tau/\bar\psi_0,\quad a=1+(p+1)/2,\quad
 \phi_h=\phi_0\nu=\psi_0\chi^a .
\]
\(\nu\) 在反圆分 \(\Gamma=\operatorname{Gal}(K_\infty/K)\) 给范数一主单位群的同构。取 \(\Gamma\) 生成元 \(\gamma\)，\(b=\nu(\gamma)-1\) 满足 \(v_p(b)=1\)。下述双数确实来自同一个保持原 \(p\) 嵌入的整理想。

设 \(t=v_\lambda(\mathscr P)\) 为 R1963–R1969 的原四元数周期赋值，其完整原槽是 \((W/p^t)^2\)。令 \(u\) 为低曲线 \(E(\mathbf Q)\) 的一个 \(p\)-本原生成元在 \(E(\mathbf Q_p)^\wedge_p\) 秩一格上的 \(p\) 整除深度。低本地点对数非零，故 \(u<\infty\)。存在 \(\mathcal I\subset\Lambda=W[[T]],\, T=\gamma-1\) 使
\[
 \mathcal I(0)=(p^u),\qquad \mathcal I(b)=(p^t),\qquad
 \overline{\mathcal I}=(T^d)\subset k[[T]] .
\]
其中 \(d\) 是原野场严格群参数，容许 \(d=\infty\)，表示零理想；原指定槽为零恰有 \(\mathcal I=\Lambda\)。定义 \(\mu\) 是该理想系数中最小 \(p\)-赋值，\((p^{-\mu}\mathcal I\bmod p)=(T^\ell)\)，\(\ell\) 有限。当 \(n\) 充分大且奇、\(e_n=\varphi(p^n)>\ell\) 时，R1971 的实际 \(\mathbf Q\)-阿贝尔簇满足
\[
  \Sha(Y_n/\mathbf Q)[p^\infty]\simeq
 \left(\mathcal O_{L_n^+,\boldsymbol\lambda_n}/
        \boldsymbol\lambda_n^{\,e_n\mu+\ell}\right)^2 .
\]
这里 \(\mu\le\min(u,t)\)；\(\mu=0\) 时 \(\ell=d\)，否则 \(d=\infty\)。没有预设好约化反圆分 \(\mu\) 定理适用于低二扭的加性素数。

## 1. 一个 \(p^\infty\) 整严格模

令 \(A_0=(\mathrm{Frac}(W)/W)(\phi_0)\)，\(R^\infty_{\rm str}=\varinjlim_j\mathrm{Sel}^0(A_0/K_j)\)，严格群在 \(p\) 取零，其余留真实有限条件。对有限域上椭圆曲线的 \(p^\infty\) Kummer，在 \(q\ne p\) 该条件为零（\(E(K_{j,q})\otimes\mathbf Q_p/\mathbf Z_p=0\)）。在好处，转取 \(p^m\) 核后为未歧类；这是因为无限系数的未歧群为 \(A_0/(\mathrm{Fr}_q-1)A_0=0\)，而有限系数嵌入在惯性同态上单射。坏 \(2,3\) 在塔全分裂；在这些处原剩余无不变量（R1959，亦可由原 CM 惯性的非平凡有限角色），也无 \(p\)-初级 Tamagawa 因子。\(V=E[p]\) 在每一全局层、在 \(p\) 的每一当地层乃至无限层没有不变量，因为其非平凡的驯惰性在 pro-\(p\) 扩张中保留，\(A_0\) 亦无不变量。有限群与无限 Kummer 列遂给
\[
  R^\infty_{\rm str}[p]=\varinjlim_j\mathrm{Sel}^0_p(E/K_j).
\]
令 \(X=(R^\infty_{\rm str})^\vee\)，对偶取带 \(W\) 作用的连续 Pontryagin 对偶（未歧 \(W/\mathbf Z_p\) 的迹格自对偶）。R1973 的严格群控制给 \(X/pX=k[[T]]/(T^d)\)，故紧模的拓扑 Nakayama 给 \(X\cong\Lambda/\mathcal I\)，\(z=0\) 时把零模写为 \(\mathcal I=\Lambda\)。此处可不假设既有 Iwasawa 有限生成定理：提升模 \((p,T)\) 的至多一个生成元，若余商非零，其离散对偶的非零 \(p\)-挠光滑向量产生一个有限维非零 \(k\)-表示，必有 \(\Gamma\)-不变元，矛盾。于是所得理想为闭理想，且其模 \(p\) 化像准确如上。

## 2. 真实整特化，不改剩余素位

取 \(\eta=1,\nu\)，或取准确阶 \(p^n\) 的有限野特征 \(\rho:\Gamma\to\mathcal O^\times\)，此时 \(\mathcal O=W[\zeta_{p^n}]\)。在后者 \(\phi_0\rho\) 就是 R1971 的实际 \(Y_{n,K}\) 的一个 CM 坐标，\(\rho\) 及其逆任取，须配准群环的左右作用。\(A_\eta=(A_0\otimes_W\mathcal O)(\eta)\)。系数扩张有限自由。膨胀限制、全球及 \(p\) 上 \(A_0(K_\infty)=0\)，给
\[
  \mathrm{Sel}^0(A_\eta/K)^\vee
       \simeq \mathcal O/\mathcal I\big(\eta(\gamma)-1\big).
\]
具体，原严格离散模在 \(K_\infty\) 上张量 \(\mathcal O\) 并扭 \(\eta\)，其 \(\Gamma\) 不变部等于所需群。\(p\) 处限制单射故“为零”下降；好 \(q\ne p\) 的惯性未变，\(\phi_0\eta\) 的 Frobenius 权一，故未歧无限群为零，限制到无穷层后满足的条件正确下降。坏 \(2,3\) 塔全分裂且 \(\eta\) 在全部当地群平凡。反过来可把任一有限阶类的 cocycle 放在某个 \(p^m\) 核；在足深层 \(\eta\bmod p^m\) 平凡，其好处局部只是原来的有限未歧条件，坏处及 \(p\) 如上，故进入上述直接极限。对偶以逆作用取 \(\Gamma\)：离散 \(\eta^{-1}\)-特征给对偶端 \(\gamma=\eta(\gamma)\)。\(\mathrm{Hom}_W(\mathcal O,W)\) 是逆不同分式理想；选其任一局部生成元只改自由格的同构，不改商理想与长度。

低端 \(\eta=1\)。R1965 给 \(\mathrm{Sel}_{p^\infty}(E/\mathbf Q)=\mathbf Q_p/\mathbf Z_p\)，由实际有理点生成，故 strict 核为 \(\mathbf Z/p^u\)。用 CM \(W\) 作用和次数二的半线性下降将其扩至 \(K\)，核恰为 \(W/p^u\)；当地格扩成 \(W\) 时 \(p\) 仍是均匀元，度二与 \(\sqrt{-3}\) 都是单位。于是 \(\mathcal I(0)=(p^u)\)。

高端 \(\eta=\nu\)。在 \(H=H_{3p}\) 上 \(\phi_h\) 是 \(E_0\) 的真 Tate 类型，按 \(\chi^a\) 的素于 \(p\) 幂等元和限制余限制下降。R1969 在这一个指定素位给其全 \(p^\infty\)-Selmer 群为 \((W/p^t)^2\)，整个有理点分量零。其 \(K_p\) 处的真 Kummer 像为可除 \(W\)-余秩一：把 \(E_0\) 在 \(H\otimes K_p\) 各处的紧点格张量 \(\mathbf Q_p/\mathbf Z_p\)，由形式对数有理化后即为 \(H\otimes K_p\)，取指定角色的素于 \(p\) 幂等元。正常基定理或对各完成域先诱导回全分解群给每个角色恰一次。有限 \(p'\) 扭及对角标记控制真 \(K_p\) 条件，格指数不改变该可除群。故全 Selmer 局部化的像循环，而核由上面同一 \(\Lambda/\mathcal I\) 的特化亦循环。指数 \(p^t\)（按 \(W\)-长度 \(t\)）的两份循环模映往可除余秩一，若其像长度 \(h\) 则核同构 \(W/p^t\oplus W/p^{t-h}\)（在 \(W/p^t\) 上作一行 Smith 化）。核循环迫 \(h=t\)，所以 \(\mathcal I(b)=(p^t)\)。


## 3. 野圆分点的最低项及整双循环群

\(u<\infty\) 给 \(\mathcal I\ne0\)。令 \(\mu=\min_{f\in\mathcal I,j\ge0}v_p([T^j]f)\)，则 \(p^{-\mu}\mathcal I\) 是 \(\Lambda\) 的理想，模 \(p\) 非零，像为 \((T^\ell)\)，\(\ell<\infty\)。在任一 \(\eta=\rho\) 的准确 \(p^n\) 阶特化，\(x=\rho(\gamma)-1\) 有 \(v_p(x)=1/e_n\)。若 \(e_n>\ell\)，则从 \(p^{-\mu}\mathcal I\) 取模 \(p\) 初次项为 \(T^\ell\) 乘单位的 \(f\)，第 \(\ell\) 项在 \(f(x)\) 有唯一最低赋值 \(\ell/e_n\)：次数小于 \(\ell\) 的项赋值至少一，较高次数则严格较大。整个理想中无更小赋值。因此
\[
 \operatorname{length}_{\mathcal O}\mathrm{Sel}^0(A_\rho/K)
          =e_n\mu+\ell .
\]

为把这个长度变成实际 \(Y_n/\mathbf Q\) 的完整群，写 \(M_{\rho}=\mathrm{Frac}(\mathcal O)\)，\(L_n=K(\mu_{p^n}),\ \mathcal O_+=\mathcal O_{L_n^+,\boldsymbol\lambda_n}\)。\(M_\rho/\mathrm{Frac}(\mathcal O_+)\) 未歧二次，\(\mathcal O/\mathcal O_+\) 也是整未歧二次扩张。R1971 已付 \(T_pY_{n,K}\) 是 \(\mathcal O\)-秩一，实际 \(\mathcal O\)-模可取为 \(A_\rho\) 的坐标。取 \(n\) 充分深且奇，R1971 已付实乘秩零及整个几何模型的 \(\Sha(Y_n/\mathbf Q)\) 有限。因此
\[
  \mathrm{Sel}(A_\rho/K)=
  \mathcal O\otimes_{\mathcal O_+}\Sha(Y_n/\mathbf Q)[p^\infty] ,
\]
由次数二限制与 \(c\) 在两个系数因子上的同一次共轭给出。具体 \(c\)-不变部分是 \(\mathbf Q\) 上原群，由未歧二次的半线性整下降，张回即全部。也可用 \(\sqrt{-3}\) 将其加减部分互换；因 \(2,3\) 均为单位这直接给同式。

\(\mathrm{Sel}(A_\rho/K)\) 的局部 \(p\)-Kummer 像在一个可除余秩一 \(\mathcal O\)-模中，故为循环。确切地，在 R1971 的几何块上 \(Y_{n,K}=I_n\otimes E\) 按 \(\rho\) 扭，其 Lie 的 \(\mathbf Q_p\) 维为 \(2e_n\)（维 \(e_n\) 的簇、当地 \([K_p:\mathbf Q_p]=2\)），\(\mathcal O\) 由全体 CM 整数真整作用，局地有理点格对其分式域为秩一；张量 \(\mathbf Q_p/\mathbf Z_p\) 给上述可除群。R1971 的有理 \(p'\) 度极化则使完整有限 \(\Sha(Y_n/\mathbf Q)[p^\infty]\) 的每一 elementary divisor 对 \(\mathcal O_+\) 偶重。当原 \(z=1\) 时余维恰二，故必须是 \((\mathcal O_+/\boldsymbol\lambda_n^h)^2\)；\(z=0\) 时可置 \(h=0\)。张到 \(\mathcal O\) 后每个长度保持 \(h\)。同 §2 的 Smith 论证，循环 strict 核及循环局部像迫二者长度均 \(h\)，因而 \(h=e_n\mu+\ell\)。对属于原低点和高点的两个有理值特化，各理想值均为 \(p^\mu\) 的倍数，故 \(\mu\le\min(t,u)\)。

## 4. 有关最低正长度的限制

这里的复共轭在 \(\Lambda\) 上半线性，作用于系数为 \(W/\mathbf Z_p\) 的共轭，\(1+T\mapsto(1+T)^{-1}\)。在 \(b\) 处 \(\overline{1+b}=(1+b)^{-1}\)。这些对称性单独未迫正 \(d\) 或 \(t\) 大。一个纯代数一致性检查是 \((p+((1+T)-(1+T)^{-1})^2)\)，它甚至在分别作 \(T\)-反演与系数共轭后都不变，且给 \(\mu=0,\ell=d=2,\ u=t=1\)。若仅保实际半线性共轭，取 \(p+c\sqrt{-3}((1+T)-(1+T)^{-1})\)，选 \(p\)-单位 \(c\in\mathbf Z_p\) 避开至多一个剩余类，即可兼有 \(d=1,\ u=t=1\)。这些理想是对称性检验，不是对实际原曲线的反例。进一步排除正 \(d\) 需对真实 \(\mathcal I\) 的系数输入，或对这个驯二次分量的深野精确长度作独立单位判定。
