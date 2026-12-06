# 原负权四中央零迫真实低曲线的有理生成元在二处八可除

承接[两条二进局部线及半密度稿](2026-12-06-original-negative-weight-four-twist-two-local-lines-and-explicit-half-density.md)。设 \(p>37,\ p\equiv11\bmod12,\ d=-p,\ A=A^d:y^2=x^3-4p^3\)，\(f=f_-\chi_{-p}\) 为同一原权四形式，\(T\subset V=V_2(f)(2)\) 为该稿的整格。R1965 给 \(\operatorname{rank}A(\mathbf Q)=1,\ \Sha(A/\mathbf Q)[2^\infty]=0\)。设 \(P\) 是有理自由部分的任一生成元，\(t\) 为其在 \(A(\mathbf Q_2)^\wedge_2\simeq\mathbf Z_2\) 中的二进赋值；给 \(P\) 加有理挠或变号不改 \(t\)。因为 \(A[2](\mathbf Q_2)=0\)，在完备点群中八可除等同于在原点群八可除。

**结论。** 若 \(L(f_-\chi_{-p},2)=0\)，则
\[
 \dim_{\mathbf Q_2} H^1_f(\mathbf Q,V)=2,\qquad
                  P\in 8A(\mathbf Q_2).
 \tag{1}
\]
因此 \(t=0,1,2\) 均强迫原负标签中央值非零。\(t=0\) 恰为前稿已计密度的半类；对 \(t=1,2\) 本稿给点上判据，未计算出现比例。\(t\) 取在素数二，不能当成原变化 \(p\) 的 Kummer 深度或正标签类群。

## 1. 真实 Flach 商的交替性

记 \(D=V/T\)，\(S_D\) 为按 \(H_f^1(\mathbf Q_v,V)\) 的像定义的离散 Bloch–Kato Selmer 群。中心权四表示的行列式为 \(\chi_{\rm cyc}\)。取 \(\wedge^2 T\simeq\mathbf Z_2(1)\) 任一整同构，给完美交替配对。其有理局部 Bloch–Kato 条件两两自正交（在二为 de Rham 有限对偶，其余处未歧，实处有理上同调零）。把有理交替形式模 \(\mathbf Z_2(1)\) 取值于 \(\mu_{2^\infty}\)，则 \(T\) 恰为自身的正交格，且只有有限个坏处。这付清 Morgan–Smith, *The Cassels–Tate pairing for finite Galois modules*, [Notation 1.5, Theorem 1.7, Remark 1.8](https://arxiv.org/pdf/2103.08530#page=7) 的输入，即该文 §5.2, Theorem 5.17 在此格上的情形。

在 \(T/2=W\simeq\mathbf F_2^2\) 上有 \(G_{\mathbf Q}\)-不变的**系数模**二次精化 \(q(0)=0,\ q(v)=1\ (v\ne0)\)，以加法记 \(\mu_2\)。其极化在两个不同非零向量上为 \(1\)，恰是原行列式配对。于是 Remark 1.8 所述 Poonen–Stoll 类为零（\(x\mapsto(q(x),x)\) 裂开其 (1.16)）。这与前稿在局部上同调上使用的低曲线 theta 二次型对象不同。Morgan–Smith/Flach 在真实有限商
\[
                X=S_D/\operatorname{im}H^1_f(\mathbf Q,V)
\]
上给**完美交替**配对。有限性也可由有限生成整上同调的通常比较读出：对有限分歧集合 \(S\)，映 \(S_D\) 至 \(H^2(G_{\mathbf Q,S},T)_{\rm tors}\)，后者有限；在其核内，取有限个局部约束的整格，放宽有限处后再定位，理性线性映射的格像在自身饱和化中有限指数。故 \(\operatorname{im}H^1_f(\mathbf Q,V)\) 正是最大可除子群，余秩为 \(\dim_{\mathbf Q_2}H^1_f(\mathbf Q,V)\)。等价地，取 \(\varprojlim S_D[2^n]\) 再张量 \(\mathbf Q_2\)，由有限地的 lattice 比较得到同一个 \(H_f^1(\mathbf Q,V)\)。

详核离散条件的模二识别。对每个 \(v\)，映 \(H^1(\mathbf Q_v,T/2)\to H^1(\mathbf Q_v,D)[2]\) 由 \(t\mapsto t/2+T\) 给出。若其像来自 \(b\in H^1_f(V)\)，则 \(2b\) 来自 \(b_0\in H^1(T)\)；\(b_0\) 是整有限类，其模二与所给类在 \(H^1(D)\) 同像。两者差在 \(D^{G_v}/2\) 的连接像，取 \(D^{G_v}\) 经 \(0\to T\to V\to D\to0\) 的整连接，得到同一个模二类，且其理性像零。因此预像正是前稿的整有限降模二；反向显然。全球 \(D^{G_{\mathbf Q}}=0\)，因为 \(W^{G_{\mathbf Q}}=0\)，故 \(\mathcal S_{\rm hi}(d)=S_D[2]\)。完美交替有限二群分解成成对的同阶循环群；可除部分是内射群。于是
\[
       \dim_{\mathbf Q_2}H_f^1(\mathbf Q,V)
                \equiv\dim_{\mathbf F_2}\mathcal S_{\rm hi}(d)
                =1+\epsilon_p\equiv0\pmod2 .
 \tag{2}
\]
它也小于等于右侧整数 \(1+\epsilon_p\le2\)。原中央零由 Burungale–Tian Th. 3.1 的逆否给维数正，故准确为二。没有援引一般权四的二进解析奇偶猜想。

## 2. 同一全局模八格

置 \(O=\mathbf Z_{2^2}\)。对低曲线在 \(G_K\) 的字符作 \(O\) 共轭，未扭的高低商成为
\[
 R=(\psi_0^3\kappa_4^{-1}/\chi_{\rm cyc})/
                      (\bar\psi_0\kappa_4^{-1})
             =(\psi_0/\bar\psi_0)^2 .
\]
因 \(E_0[2]\) 已在 \(K\) 有理，\(w=\psi_0/\bar\psi_0=1+2a\)。\(w\bar w=1\) 给 \(a+\bar a=0\bmod2\)，故 \(a\bmod2\in\mathbf F_2\)。于是 \(R=1+4(a+a^2)=1\bmod8\) 对每个 \(G_K\) 元成立。外陪集正可取复共轭；两格可分别以整单位作基使它们均为 \(x\mapsto\bar x\)，因为范数一的乘因子由 Hilbert 90 写成单位 coboundary（本域未歧，乘二的幂调整估值）。这两次基变不改 \(G_K\) 字符。故对同一二次扭
\[
                         T/8T\simeq A[8]
\tag{3}
\]
为实际 \(G_{\mathbf Q}\)-整同构，模二归回唯一 \(S_3\) 标记。

在 \(q\nmid 6p\) 的奇处同为未歧条件，在3最初的三循环无不动元，由模二逐层提升有 \(H^1(\mathbf Q_3,T/8)=0\)。实处 \(c_\infty=\pm\) 共轭，\(O/\!8\) 对共轭用整基 \(\zeta_3,\bar\zeta_3\) 互换，变号后同为自由交换模，故 \(H^1\) 为零。在 \(q=p\) 的两未扭格，沿 (3) 的基写 \(F_i(x)=u_i\bar x,\ u_i\bar u_i=-p\)；两者由 (3) 满足 \(u_1/u_2\equiv1\bmod8\)。Hilbert 90 给单位 \(b\) 使这个商为 \(b/\bar b\)，故 \(b=\bar b\bmod8\)。因 \(\zeta_3-\bar\zeta_3\) 为单位，\((O/8)^{\sigma}=\mathbf Z/8\)；可乘一个有理二进单位使 \(b=1\bmod8\)。这样得到的真正整同构在模八诱导**固定的全局 (3)**。同扭 \(\chi_{-p}\) 后当地 BK 条件及整降像完全相同。这证明 (3) 在二以外共同给真低条件。

## 3. 一次全局互反给八倍界

在二，\(H^0(W)=H^2(W)=0\)。两整有限格自由秩一；其模八在 \(B_8=H^1(\mathbf Q_2,A[8])\) 中是自由秩一子群 \(K_8,H_8\)。模二时为前稿已标定的不同直线。以低 Weil 配对在 \(B_8\) 做局部 cup，配 \(K_8\) 与 \(H_8\) 的值在两条基向量上是 \(\tfrac18\mathbf Z/\mathbf Z\) 的生成元：将 \(\mu_8\) 映 \(\mu_2\) 会在 Brauer 不变量上乘四，而还原的低线自正交、高线不同，模二配对遂非零。故两条八线之间配对完美；此处无需猜高线的二次函数。

记 \(S_8^H\) 为真实高整有限降模八的全球群，其定位零核与低 \(\operatorname{Sel}_8(A)\) 的二严格核相同。R1965 的秩一与 \(\Sha[2^\infty]=0\)、无有理二挠给 \(\operatorname{Sel}_8(A)=\langle P\rangle\simeq\mathbf Z/8\)。其局部像为 \(2^tK_8\)，严格核阶 \(2^{\min(3,t)}\)。任意高模八类与低模八类在所有 \(q\ne2\) 的 Weil cup 不变量皆零，因 (3) 使二者同落真低 Kummer；全球互反使在 2 的不变量也为零。故高类在 \(H_8\) 的像落入 \(2^tK_8\) 对面的消子，阶至多 \(2^{\min(3,t)}\)。得到
\[
                       |S_8^H|\le 2^{2\min(3,t)}.
 \tag{4}
\]
若中央值为零，§1 的 \(H^1_f(\mathbf Q,V)\) 有维二；其饱和整格模八单射入 \(S_8^H\) 且有阶 \(8^2\)。由 (4)，\(t\ge3\) 如 (1)。因此在 R1912 真实浅分支上，可将已证必要析取加强为
\[
   v_*(J_{p,1})\ge2\qquad\text{或}\qquad P\in8A(\mathbf Q_2).
\]
中央零是后项的充分条件，未证明它是等价条件；此处也未证明 \(t<3\) 对所有 \(p\) 成立。R1965 的真 Heegner 迹为生成元的奇倍，故亦可在该点上作完全相同的二进八可除检验。
