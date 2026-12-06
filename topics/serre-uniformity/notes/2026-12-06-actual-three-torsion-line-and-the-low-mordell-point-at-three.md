# 原负权四中央扭的真实三挠局部交与低曲线点

沿用[辅助三处有限平面稿](2026-12-06-actual-negative-weight-four-ternary-selmer-plane-and-quadratic-ray-class-groups.md)的 \(p,D,K,\pi,O,B,\delta,\phi\)，令 \(A=E_4^\delta:y^2=x^3-4p^3\)，\(V_h=V_3(f_-\delta)(2)\)，\(V_l=T_3A\otimes\mathbf Q_3\)。R1965 给 \(A(\mathbf Q)\) 的自由秩一，记 \(P\) 为任一生成元。则有实际反推
\[
 L(f_-\delta,2)=0\quad\Longrightarrow\quad
 \Sha(A/\mathbf Q)[3]\ne0\quad\text{或}\quad
       P\in A(\mathbf Q_3)[3]+3A(\mathbf Q_3). \tag{1}
\]
特别是当 \(p\equiv23\bmod24\) 且
\[
 3\nmid\#\big(\mathrm{Cl}(D)/\langle[\mathfrak q_2]\rangle\big), \tag{2}
\]
前一项必为假，故中心零迫真实有理生成元在三处的自由坐标被三整除。此处 \(2\) 在 \(D\) 裂，\(\mathfrak q_2\) 可任选一方。还未证明 (2) 总成立或原点的局部自由坐标对全部 \(p\) 为单位。

## 1. 多到一层的整同余

置 \(\tau=\psi_0\kappa_4^{-1}\)，这是固定 \(E_{16}:y^2=x^3+16\) 的 CM 角色。前稿 (4) 给 \(\tau\equiv1\bmod3\)，而原高、低未扭在 \(G_K\) 的两角色比为
\[
 \frac{\psi_0^3\kappa_4^{-1}/\chi_{\rm cyc}}{\psi_0\kappa_4}
   =\frac{\tau}{\bar\tau}\equiv1\bmod\pi^3 .
 \tag{3}
\]
确实 \(\psi_0\bar\psi_0=\chi_{\rm cyc}\)，且对 \(1+3a\in1+3O\) 有 \(a-\bar a\in\pi O\)。两边半线性复共轭的乘因子范数一，可用 Hilbert 90 在高权 \(B\) 线上选整格使复共轭因子与真低 \(T_3A\) 恰相等；允许乘 \(\pi\) 改变格的有理实现。于是 (3) 在同乘 \(\delta\) 后给实际 \(G_{\mathbf Q}\)-半线性模 \(\pi^3\) 同构。特别是两边有同一 \(W=T_3A/3=A[3]\)，均带行列式圆分的完美交替 Weil 配对，选系数基后二者仅差 \(\mathbf F_3^\times\) 标量。这里不要求剩余模绝对不可约。

沿此标记，除三以外真整有限像相同。良处未歧，由整未歧 \(T/(\mathrm{Fr}-1)T\) 满射相同剩余商。在 \(q=2,p\) 可用真整同构。在 \(K_2\) 上 \(E_{16}\) 有好约化（同构模型 \(y^2+y=x^3\)，\(\mathbf F_2\) 点数 3），故 \(\tau\) 未歧且取 \(\mathrm{Fr}_4=-2\)。在 \(p\)，两条未扭曲线皆好，\(p\) 在 \(K\) 惰，\(\tau\) 未歧且取 \(\mathrm{Fr}_{p^2}=-p\)（CM 有理模型的惰迹零）。故二地在 \(G_{K_q}\) 有 \(\tau=\bar\tau\)，高低未扭整角色恰相等。在 \(G_{\mathbf Q_q}\) 另一陪集上的 Frobenius 半线性系数比范数一（平方在 \(G_{K_q}\)）且由 (3) 属 \(1+\pi^3O\)。此比在 \(1+\pi^3O\) 有唯一平方根 \(v\)，且 \(\bar v=v^{-1}\)，故此比为 \(v/\bar v\)。由此实际整同构模 \(3\) 是原同一标记；同乘分歧的 \(\delta_p\) 不改变结论。无穷处三为单位。记所有这些共同剩余条件为 \(\mathcal L_v\)。

## 2. 三处的交线为原椭圆曲线的真三挠

\(\delta\) 在 \(\mathbf Q_3\) 平方，可把 \(A(\mathbf Q_3)\) 与 \(E_4(\mathbf Q_3)\) 相认。令 \(\Lambda_h,\Lambda_l\) 为高、低真整有限逆像降模 3 后的局部子群。在 \(K_3\)，前稿给 \(H^0(V_i/T_i)=\pi^{-1}T_i/T_i\)，阶为三。低曲线的 \(Q=(0,2)\) 给有理非零真三挠，故两个模三识别下 \(H^0(\mathbf Q_3,V_i/T_i)\) 同为这一个三阶群。两边 \(H_f^1(\mathbf Q_3,V_i)\) 均为一维；模三局部有限像均为二维（秩一加有限挠一份）。在 \(H^1(\mathbf Q_3,W)\) 中它们均全等于自己的正交：局部 Euler 公式给总维四，正交性由有理 BK 的自对偶及 \(H^2(\mathbf Q_3,\mathbf Z_3(1))\hookrightarrow H^2(\mathbf Q_3,\mathbf Q_3(1))\) 降来。这里 Weil cup 是对称型。

对 \(w\in\pi^{-1}T_i/T_i\) 取同一个提升 \(\pi^{-1}e\)。局部整挠类的模三连接余循环是 \(g\mapsto(g-1)(\pi^{-1}e)\bmod3T_i\)；由 (3) 及两标架一致，两个余循环相同（在半线性元上也只差 \(\pi^{-1}\pi^3O\)）。像在模三非零，因为整一维挠并非三倍。故两真有限平面均含
\[
 C=\operatorname{Kum}_3(E_4(\mathbf Q_3)[3]).
\]
局部没有九挠，\(\dim C=1\)。

用 \(W\to T/\pi\) 比较两平面。在实际低模的 \(0\to \langle Q\rangle \to W\to\mu_3\to0\) 中这是到 \(\mu_3\) 的商，因核为有理 \(Q\)。在 \(K_3\) 时，前稿的高 \(\pi\)-有限像是 \( \mathbf Q_3^\times/\mathbf Q_3^{\times3}\)，以 \(\mu_3\) 的自然 Galois 作用，此面全被复共轭固定。由于二可逆，把 \(K_3\) 的整有限 lift 按复共轭平均，得到真正的 \(\mathbf Q_3\) lift。故高 \(\Lambda_h\) 投影满 \(H^1(\mathbf Q_3,\mu_3)\)；这个商二维。

低投影为 \(\langle[2]\rangle\)。确实带有理三挠 \(Q\) 的三同源下降把它表示为 \(P'=(x,y)\mapsto y-2\) 模立方；函数除子是 \(3(Q)-3(O)\)，以非零二次单位幂改 Weil 标架不变像。若 \(v_3(x)<0\) 则 \(v_3(y-2)=3v_3(x)/2\) 被三整除；若 \(x,y\) 整，\(y+2,y-2\) 不同时被三整除，而其乘积为 \(x^3\)，故依然如此。可在 \(-Q=(0,-2)\) 取函数值 \(-4\)，这是非立方单位；\(Q\) 的值为其逆。故所有像为一个单位方向，且这个方向确出现。两平面投影维数不同，又已共含 \(C\)，于是
\[
 \Lambda_h\cap\Lambda_l=C . \tag{4}
\]

## 3. 整体换线

令放松的局部结构在三处取 \(C^\perp=\Lambda_h+\Lambda_l\)，严格的取 \(C\)，其余处为 §1 的条件。其它各处为自对偶的真椭圆曲线 Kummer 结构。Poitou–Tate 比较给放松 Selmer 的局部像在 \(C^\perp/C\) 等于其自身正交。这是 \(\mathbf F_3\) 上的分裂非退化对称平面，两条各向同性线恰为 \(\Lambda_h/C\)、\(\Lambda_l/C\)。所以若存在低 Selmer 类的三处像不在 \(C\)，放松局部商像必为低线，高剩余 Selmer 等于严格核，比低剩余 Selmer 小一维。若 \(\Sha(A/\mathbf Q)[3]=0\)，由 R1965 的真实秩一及 \(A(\mathbf Q)[3]=0\)（\(\delta\) 非平凡，\(G_K\) 上连 \(\pi\)-不变也无），低剩余 Selmer 就由生成元 \(P\) 的 Kummer 类生成。此时 \(P\notin A(\mathbf Q_3)[3]+3A(\mathbf Q_3)\) 使高剩余群为零。高整有限格的模三单射及 Burungale–Tian Thm. 3.1 给原负中央非零，证明 (1)。

## 4. 在 (2) 下支付低曲线三次障碍

现取 \(p\equiv23\bmod24\)。2、3 在 \(D\) 都裂。由 (2) 及前稿 (1)，高 \(\pi\)-结构的两个有理部分 \((U_D,U_F)\) 维数为 \((2,0)\)。低曲线的 \(\pi\)-Selmer 仍按同一 \(D,F\) 幂等分解。在二处它取同一结构（§1 的真整同构）；在三处低 \(D\) 部恰为 §2 的单位线。另一 \(F\) 局部条件是它的正交一维线：在 \(K_3\) 上 \([\pi]\) 的对偶为 \([-\pi]\)，同一曲线 Kummer 像由局部同源对偶自正交；在 \(\mathbf Q_3\) 上分解恰是核 \(\mathbf Z/3\) 与 \(\mu_3\) 的一对对偶三同源的 Kummer 局部结构（\([\pi]\) 在 \(K_3\) 上由这对同源经二次扭同构实现）。同理其它各处也保持对偶。因而与前稿 (6) 的 Wiles 公式相比，低的 \(D\) 与 \(F\) 全局维数差等于 \(2-1=1\)。

高 \(U_D\) 在 3 的单位条件确实减一维。因为 \([\mathfrak q_3]\in 3\mathrm{Cl}(D)+\langle[\mathfrak q_2]\rangle\)，可取与 6 互素的分式理想 \(\mathfrak b\) 及 \(j\in\mathbf Z\) 使 \(\mathfrak q_3\mathfrak q_2^j\mathfrak b^3=(x)\)。在三上指定分量，\(x/\bar x\) 的赋值为一；这是高 \(U_D\) 的类，因在 2、3 之外各赋值均为三倍，2、3 的高 \(D\) 条件全，原 \(p\) 的反变当地空间为零。故低 \(U_D\) 恰一维，由差公式低 \(U_F=0\)。这给低的真 \(\operatorname{Sel}_\pi(A/K)\) 维一。

另一方面 \(\mathrm{rank}_{\mathcal O_K} A(K)=1\)：有理秩一，\(\chi_K\) 二次扭与原曲线三同源，故 \(K\) 上的整数秩为二。没有 \(K\) 有理的 \(\pi\)-挠，故 \(A(K)/\pi\) 已占真 \(\pi\)-Selmer 的全部一维。通常的同源 Kummer 正合列给 \(\Sha(A/K)[\pi]=0\)，由 \(3=-\pi^2\) 得 \(\Sha(A/K)[3]=0\)。二次限制/核限制亦给 \(\Sha(A/\mathbf Q)[3]=0\)，支付 (2) 下 (1) 的头一项。

这项判据不假设该三进点是原变化素 \(p\) 处的点。Kriz–Li 的 Heegner 对数 [Thm. 2.1](https://web.math.princeton.edu/~dkriz/Eisenstein.pdf#page=8) 的平凡角色支要求每个异于辅助素数 3 的坏素在导子只一重；固定 \(E_4\) 的 \(2^2\mid108\)。因此这条现成同余没有证明 (2) 中的 \(P\) 三进自由坐标为单位。
