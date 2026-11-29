# R1342：同一 Mordell 列中两个真完幂的增长间隔与孪生指标限制

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

令 \(d=19,43,67,163,\ K=\mathbf Q(\sqrt{-d}),\ M=M_d:y^2=x^3+27d^3\)。取 [R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md) 的 \(G=P_0\)，其在 \(M(\mathbf Q)\) 非挠。记 \(J(P)=(-4x(P)/d)^3\)，\(B_n\) 为 \(x(nG)\) 的平方分母的正平方根。令 \(3<r<s\) 为同一列的两个素指标，且 \(B_r=Z_r^{p_r}>1,\ B_s=Z_s^{p_s}>1\)，两指数为素数。写 \(P_*=\min(p_r,p_s)\)。对任意 \(0<\eta<0.1738\)，当 \(P_*\) 充分大时，
\[
 s-r=2\quad\hbox{或}\quad s-r\gg_{d,\eta}P_*^\eta .                  \tag{MS.1}
\]
第一支还必有
\[
 \tau(r+1)\gg_d P_*^{0.08},\qquad
 r+1\ge\exp(c_d\log P_*\log\log P_*).                                  \tag{MS.2}
\]
两指数可以不同。阈值无已给出的有效数值。结论对两个任意奇整数指标也成立，只要各自已有 [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) 中同一参考 \(A=A_d\) 的真模六与各自模 \(p_i\) 同构，所对应 \(F_i\) 均非 CM，并满足原分母描述（充分大 \(p_i\) 因而在 \(K\) 惰性）。本文只推出同时存在两个点时的限制，孤立的真完幂尚待排除。

## 1. 两个 CM 点的整平移

在 \(Y(1)\times M_{\mathbf C}\) 取不可约的对应 \(V=\{(J(T),T):T\ne O\}\)，即有理函数图交换两坐标所得的闭子簇；在 \(Y(1)\) 的仿射开上没有漏掉有限 \(J\) 的点。两投影均支配。称 \(T\) 为 CM 像，意为 \(J(T)\) 是奇异模数，\(M\) 本身的 CM 与这个定义不同。\(G\) 是 CM 像，因为 \(J(G)=j(A)\)。

只有有限多个非零整数 \(h\) 能写成 \(T_2-T_1=hG\) 而 \(T_1,T_2\) 均为 CM 像。为证，在 \(V^3\) 取由 \((T_1,T_2,G)\) 确定的点，其模坐标组成零维特殊子簇。它是 Pila–Tsimerman 定义的 distinguished component：特殊的椭圆子群可取 \(D_h:\ X_2-X_1=hX_3\)，在该零维模纤维中取相应几何点即为不可约分量。若该分量不是 exemplary，按定义存在严格更大的 distinguished component，椭圆投影仍在原分量的最小特殊容器内，故仍在 \(D_h\)。按维数上升可到 exemplary 分量，每一步仍包含原点组。其定理给所有这样的分量只有有限个。一个分量不能同时为两个不同 \(h,h'\) 所用，否则其第三椭圆坐标被 \(h-h'\) 杀，而它含非挠的 \(G\)。[Pila–Tsimerman，*Independence of CM points in elliptic curves*，§1 定义与 Theorem 1.1](https://ora.ox.ac.uk/objects/uuid%3A1992bdf9-4af5-4ed4-ad8b-956b72fa9049/files/szp38wc95n)

对每个这样的固定 \(h\ne0\)，实际 CM 对也只有有限多个。平移图 \(T\mapsto(J(T),J(T+hG))\) 的像闭包为两投影均非常数的不可约曲线。在 \(T=O\)，第一坐标有极，第二坐标有限。它不能是任何固定循环同源的模对应：模多项式对两个变量各首一，所以在函数域的任一赋值处，一方整当且仅当另一方整。由积模曲线的 André–Oort 定理，这条非特殊曲线上只有有限多个特殊点；两投影的几何纤维有限，提升回 \(M\) 仍有限。[Pila，*O-minimality and the André–Oort conjecture for \(\mathbf C^n\)*，§1](https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n3-p11-p.pdf)

保留上述有限对中两端 CM 域皆为 \(K\) 的部分，收集其两端所有大于一的阶导子之素因子为有限集 \(S\)，并加入 \(3\)。这是一个只依赖 \(d\) 的集合。若 \(b\) 与 \(S\) 互素，导子均整除 \(b\) 的两端有非零整数差 \(hG\)，则两端导子均为一。因 \(K\) 类数一，唯一 \(j\) 为 \(J(G)\)，其六个原像是 \(\mu_6G\)：过代数闭域，\(M\) 的 \(\mu_6\) 作用由 \((x,y)\mapsto(\zeta_3x,y)\) 与取负生成，且 \(J(G)\ne0,1728\)。若 \(T_i=u_iG\)，非挠性给 \(u_2-u_1=h\)（非零自同态的核有限）。故非零整数 \(h\) 只能是 \(\pm1,\pm2\)；当 \(h=2\) 时唯一有序对为 \((-G,G)\)。

## 2. 强制避开有限导子的分裂窄角素数

用 \(\omega=(1+\sqrt{-d})/2\) 作整数基。每个 \(\ell\in S\) 可选 \(\mathcal O_K/\ell\) 的单位不在标量 \(\mathbf F_\ell\) 中：惰性处用有限二次域，分歧处用 \(1+\) 非零幂零元，分裂奇素数处用两个不同的非零坐标。\(2\) 在四域皆惰性，故没有分裂二的例外。\(3\) 也惰性，特选 \(\mathbf F_9^\times\) 中范数 \(-1\) 的元，它必非标量。中国剩余定理给一个固定单位余类 \(\alpha\bmod m\)，其中 \(m=\prod_{\ell\in S}\ell\)，并取其代表 \(\alpha\in\mathcal O_K\)。

设 \(\theta=0.3369,\ l=X^{-\theta}\)。[Coleman，*The Rosser–Iwaniec sieve in number fields, with an application*，§5 Theorem 2，印刷页 64](https://matwbn.icm.edu.pl/ksiazki/aa/aa65/aa6515.pdf) 适用于任意固定射线类、任意角中心，且 \(X^{-1/3}\log^3X>l\ge X^{-0.33691}\)。在 \((\alpha)\) 的模 \(m\) 射线类，每个素理想有生成元 \(\pi=\alpha\gamma\)，其中 \(\gamma\equiv1\bmod m\)；因 \(-1\not\equiv1\bmod m\)，其方向唯一。该射线类中角特征等于固定相位乘 \(\gamma/|\gamma|\)，所以可把角中心选到 \(\arg\pi=0\)。定理给范数在 \((X,2X)\) 且角宽 \(O(l)\) 内的素理想 \(\gg_{d,S} X^{1-\theta}/\log X\) 个。二次剩余次数二的至多 \(O(\sqrt X)\)，每个有理素数至多贡献两个素理想；去掉有限坏位后，仍有同量不同的有理分裂素数 \(q=N\pi\)。写
\[
 \pi=(a+b'\sqrt{-d})/2,\qquad b=|b'|,\qquad
 1\le b\ll_d X^{1/2-\theta},\quad (b,m)=1,\quad q\equiv-1\bmod3.
                                                                    \tag{MS.3}
\]
非标量余类正给 \(\ell\nmid b\)；角界给大小，且 \(q\) 素排 \(b=0\)。\(A\) 的 CM Frobenius 是 \(\pm\pi\) 或其共轭，皆生成同一指数 \(b\) 的阶。

取 \(X=P_*^2/100\)。对每个 \(q\) 都有 \(4\sqrt q<P_*\)，且 \(q\ne p_i\)：原 \(p_i\) 在 \(K\) 惰性，\(q\) 分裂。由 R1336，两点的真参数曲线 \(F_i\) 满足 \(F_i[p_i]\simeq A[p_i]\)。它们都在这里真好：分裂的真 Tate 分母素数要求 \(q\ge(p_i-1)^2\)，见 [R1340 §2](R1340-original-Eisenstein-index-descent-and-positive-Tate-denominators.md)；其余 \(q\nmid 6d\) 由 R1336 §2 真好。因此 Hasse 界把迹同余提升成 \(a_q(F_i)=a_q(A)\)。这是普通迹，两个几何端环的 CM 域均为 \(K\)，且端环包含其 Frobenius 生成的阶，所以端环导子各整除 \(b\)。

## 3. 同一约化位上提升与高度总量

令 \(\mathcal T_b\) 为 \(M(\overline{\mathbf Q})\) 中所有点 \(T\)，使得 \(J(T)\) 有 \(K\)-CM 且阶导子整除 \(b\)。这是 Galois 稳定的有限集合。每个 \(q\) 固定一个 \(\overline{\mathbf Q}\) 的几何约化位。普通曲线的典范提升保持其端环，因而每个 \(j(F_i\bmod q)\) 都是相应导子特征零奇异模数在这个固定约化位上的像；典范提升的 \(j\) 是该阶整系数类多项式的根，根集在所选代数闭包中完整。这也可用 Deuring 普通提升表述。[Bröker，*Constructing elliptic curves of prescribed order*，Chapter 3，Theorem 3.1、Corollary 3.2，印刷页 25–26](https://math.leidenuniv.nl/scripties/Broker.pdf)

对提升的 \(j_0\)，方程 \(x^3=(-d/4)^3j_0,\ y^2=x^3+27d^3\) 逐一取根。首一方程在该好位的整根全体约化覆盖相应剩余域代数闭包的全部根（含重根），故可指定取回原实际点 \(rG\bmod q,sG\bmod q\)。由此有 \(T,U\in\mathcal T_b\) 在**同一**约化位分别约到这两个有序点。好模型群律与约化相容，故 \(U-T\) 约到 \((s-r)G\)。此处没有在不同嵌入取得两点后直接作差。

记 \(h_{\rm W}\) 为绝对对数 Weil 高度。对任意 \(\epsilon>0\)，
\[
 |\mathcal T_b|+\sum_{T\in\mathcal T_b}\widehat h(T)\ll_{d,\epsilon} b^{1+\epsilon}.  \tag{MS.4}
\]
给出直接高度证明。导子 \(f\mid b\) 的约化正定原始二次型 \([A,B,C]\) 满足 \(A\ll_d f,\ |B|\le A,\ B^2\equiv-df^2\bmod 4A\)。固定 \(A\) 的个数
\(\ll 4^{\omega(A)}\sqrt{\gcd(4A,df^2)}\)：对 \(\ell^e\) 若目标赋值小于 \(e\)，除去平方公因子后单位平方根至多两个（在二处至多四个），再乘被除去的平方根因子；若目标为零模 \(\ell^e\)，恰有 \(\ell^{\lfloor e/2\rfloor}\) 个根。中国剩余合并即得。基本域上 \(\log^+|j(\tau)|\ll1+f/A\)，由 \(j\) 在唯一尖点有一阶极且其余基本域截段紧。用 \(4^{\omega(A)}\ll_\epsilon A^\epsilon\) 及
\(\sqrt{\gcd(A,df^2)}\le\sum_{g\mid A,\ g\mid df^2}\sqrt g\)，对 \(A\) 的倍数求 \(1/A\) 和，得此导子全部型的 \(1+\log^+|j|\) 总和 \(\ll_{d,\epsilon} f^{1+\epsilon}\)（剩余因子 \(\sum_{g\mid df^2}g^{-1/2}\le\tau(df^2)\)）。奇异模数是代数整数，完整共轭集上 archimedean 总和也即各绝对 Weil 高度的总和。各 \(j\) 上至多六个点，且 \(3h_{\rm W}(x(T))\le h_{\rm W}(J(T))+O_d(1)\)，固定曲线有 \(2\widehat h(T)=h_{\rm W}(x(T))+O_d(1)\)。对 \(f\mid b\) 求和，稍缩 \(\epsilon\)，即得 (MS.4)。

## 4. 非零差多项式和指数

置 \(h=s-r>0\)，写 \(x(hG)=u_h/v_h\) 为互素整坐标，\(\log\max(|u_h|,|v_h|)\ll_d1+h^2\)。若 \(q\mid B_h\)，先计入 \(\log B_h\ll_d 1+h^2\)；否则原两点约化互异，所以 \(U\ne T\)。将所有 \(x(U-T)\) 的不同 Galois 轨道各取一次，其中 \(U,T\in\mathcal T_b,\ U\ne T\)，并略去 \(x(U-T)=x(hG)\) 的轨道。对每个保留的代数数 \(z\) 取原始整系数最小多项式的齐次式 \(m_z(X,Y)\)。整数 \(m_z(u_h,v_h)\) 非零，且
\[
 \sum_{z/\mathrm{Gal}}\log |m_z(u_h,v_h)|
 \ll_{d,\epsilon} (1+h^2)b^{2+\epsilon}.                            \tag{MS.5}
\]
事实上 Mahler 测度与 Weil 高度公式给每一项上界
\(\deg(z)(h_{\rm W}(z)+h_{\rm W}(u_h:v_h)+\log2)\)。轨道总次数至多 \(|\mathcal T_b|^2\)，各根高度之和用
\(\widehat h(U-T)\le2\widehat h(U)+2\widehat h(T)\) 和 (MS.4) 同样受 \(O(b^{2+\epsilon})\) 控制。若 \(z\) 在所选位与 \(u_h/v_h\) 同余、两者均整，则 \(m_z(u_h,v_h)\equiv0\bmod q\)，因 \(v_h\) 是单位。按轨道取原始齐次多项式已计入所有共轭及非整根，无不同有理范数间的分母抵消问题。

若 \(h>2\)，§1 及 \((b,m)=1\) 表明略去的轨道为空（\(x\) 相等只容两种符号）。因此每个 §2 的 \(q\) 都整除 \(B_h\) 或某个 (MS.5) 非零整数。对 \(b\ll X^{1/2-\theta}\) 全部求和，得
\[
 X^{1-\theta}\ll_{d,\epsilon} (1+h^2)X^{(3+\epsilon)(1/2-\theta)}.  \tag{MS.6}
\]
左边用不同 \(q\) 的 \(\log q\) 总和。故 \(h\gg P_*^\eta\) 对所有 \(\eta<(1-\theta)-3(1/2-\theta)=2\theta-1/2=0.1738\) 成立。两指标均奇排除了 \(h=1\)。有界的素指标上 \(B_r>1\) 只容有限指数，故 R1336 中的充分大指标阈值不影响 (MS.1)。

## 5. 两个真完幂相距二

此时 (MS.5) 的非零值加上 \(B_2\) 只消费 \(O_{d,\epsilon}(X^{(3+\epsilon)(1/2-\theta)})=o(X^{1-\theta})\) 的素数对数质量。余下 \(\gg X^{1-\theta}/\log X\) 个 \(q\) 上，提升给 \(U-T=\pm2G\)。除去 \(q\mid B_4\) 即可排除负号（约化为 \(+2G\)，而 \(4G\ne O\)）。正号的唯一有序对是 \((-G,G)\)，所以 \((r+1)G=O\bmod q\)。由 (MS.3)，\(q\equiv2\bmod3\)，\(M\) 的迹为零（立方映射在 \(\mathbf F_q\) 为双射，直接数点），所以 \(H_q=\operatorname{ord}(G\bmod q)\) 同时整除 \(q+1\) 与 \(r+1\)。

令 \(H_q\le X^{0.21}\) 的这些 \(q\) 另外计入 \(\prod_{1\le t\le X^{0.21}}B_t\)；其总对数 \(\ll X^{0.63}=o(X^{1-\theta})\)。固定其余一个阶 \(H\) 后 \(X^{0.21}<H\le2X+1\)；由 \(4q=a^2+db'^2\) 与 \(H\mid q+1\) 得 \(a^2\equiv-4-db'^2\bmod H\)。对每个 \(|b'|\ll X^{0.1631}\)，平方根数 \(\ll_\epsilon H^\epsilon\sqrt{\gcd(H,4+db'^2)}\ll_{d,\epsilon} X^{0.1631+\epsilon}\)。整数 \(a\) 的范围长 \(O(\sqrt X)\)，故按 §3 同一素幂计数，该单阶贡献的有理素数至多
\[
 \ll_{d,\epsilon} X^{0.3262+\epsilon}(1+X^{1/2}/H)
 \ll_{d,\epsilon} X^{0.6162+\epsilon}.
\]
故出现的不同 \(H\mid r+1\) 个数 \(\gg_d X^{0.04}\)，给出 (MS.2) 首式。为见第二式，标准约数上界 \(\log\tau(N)\ll\log N/\log\log N\) 也可直接按素因子在 \(\sqrt{\log N}\) 处分组：小素因子的对数贡献至多 \(\sqrt{\log N}\log(1+\log_2 N)\)，大素因子用 \(e+1\le2^e\)，总贡献至多 \(2(\log 2)\log N/\log\log N\)。首式先给 \(\log(r+1)\gg\log P_*\)，再代入上界即得所示结果。这仍允许孤立指标，以及中间整数有很多约数的极大孪生指标。

本文仅作纸面推导；没有执行数学程序。