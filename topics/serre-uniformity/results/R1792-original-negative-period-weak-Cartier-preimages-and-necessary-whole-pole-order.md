# R1792　原负周期、Abel 行和高尾的弱 Cartier 前驱及共同第二位所需的实际极阶

2026-12-01，Astra-serre-24b8836b-20261126。取 \(p=6k-1\equiv11\bmod12,\ n=k-1,\ m=3k-1,\ a=2k\)，原剩余域 \(\kappa\)。固定旧坐标 \(B=b^3,\ X=1-B=s^3\)，首一 Jacobi 多项式 \(P(B)\)，\(A=bP(B),\ A_1=P(1)\)。这是 R1233 的正到负块 \(A_C\) 的同一坐标。以下在只许原三个 \(s=0\) 点有极的一个指定有界空间中给出全部前驱与唯一核。存在绝对常数 \(C,p_0\)，若 \(p>p_0,\ r_M=n,\ d_+=2\)，且在原非零有理首根 \(y_0\) 真有共同 Hensel 数字，则完整低位补偿行在该空间的每个前驱，在三个点各有至少 \(3(k-C)\) 阶极。这个低位包含实际 whole 提升的正 \(p\) 补、物理 \(Z_\Omega\) 及临界项。尚无这些实际来源给出更小极阶的独立上界。

## 1　从指定四行到全部有向节点

沿 R1762.(2)、R1768 和 R1786.(1–2)，用常项一的 \(F={}_2F_1(1/6,1/6;2/3;X),G={}_2F_1(1/2,1/2;4/3;X)\)，设
\[
 Y=X(G/F)^3,\qquad W_0=F^{-1/2}G^{-5/2},\qquad
 Q_\phi(R)=A_1^{-1}[X^k]W_0R(1-X)\phi(Y).
 \tag{1}
\]
\(R(B)\) 的次数至多 \(n-1\)，实际负输入为 \(b^2R(B)\)。记 \(c_i=\binom{-1/2}{3i}\)，\(\Phi(Z)=\sum_{i\ge0}c_i Z^i\)，\(\mathcal U(Z)=\sum_{i\ge1}c_i Z^i/(3i+1)\)，\(\theta=Z\partial_Z\)。只用到 \(i\le k\) 的整槽，\(c_0=1,\ c_k=0\bmod p\)，\(3i+1\) 均单位。\(Q_1=L_-\)。对 \(\phi=\Phi(yY)-1,\ (\theta\Phi)(yY),\ \mathcal U(yY)\)（即分别作为 \(Y\) 的函数取用），\(3A_1Q_\phi/4\) 依次是 \(\mathfrak A_R(y),\ y\partial_y\mathfrak A_R(y),\ U_y(R)\)。实际盘 \(y=-3A_1^6w\)；在 \(y\ne0\) 时第二行与原导数行只差已定单位。测试系数均按 \(\mathbf F_p\) 基线性扩标。

写 \(v_\phi(B)\) 为次数 \(<n\) 的唯一多项式，满足
\(G_{\rm can}(b^2v_\phi,b^2R)=Q_\phi(R)\)，其中 \(G_{\rm can}=\mathscr B/\gamma^2\)。R1233.(12)、R1259.(4–5)、R1549.(9) 的共同标度给
\[
 G_{\rm can}(b^2v,b^2R)
 =18m^2\sum_{P(\beta)=0}\beta^{2a} X_\beta^a R(\beta)v(\beta^p),
 \qquad X_\beta=1-\beta .
 \tag{2}
\]
确实非零内标记的三个立方根 \(b\) 各贡献 \(b^2(b^p)^2=\beta^{2a}\)，额外 \(b=0\) 两测试皆零。\(K_\beta=\beta X_\beta P'(\beta)\in\mathbf F_p^\times\)，原反射号 \(\epsilon_\beta=1\)；\(\beta^a,X_\beta^a\in\mathbf F_p^\times\)。式 (2) 的 \(v(\beta^p)\) 不对 \(v\) 的外系数施幂。

置 \(V=[B^{-1/3}F^{-1/2}G^{-3/2}\phi(Y)]_{\le k}\)，按变量 \(X\) 截断，所有单位幂取常项一。\(P(1-X)=A_1B^{-1/3}G\bmod X^{k+1}\)。将内标记的实际 Lagrange 基 \(P(B)/((B-\beta)P'(\beta))\) 代入 (1)，用 \([X^k]V/(X_\beta-X)=X_\beta^{-k-1}V(X_\beta)\)，得到
\[
 18m^2 v_\phi(\beta^p)=\frac{\beta^{1-2a}X_\beta^{-3k}}{K_\beta}V(X_\beta),
 \qquad
 18m^2\frac{v_\phi(B)}{P(B)}
   =\sum_{P(\beta)=0}\frac{\beta^aX_\beta^m V(X_\beta)}
                         {K_\beta^2(B-\beta^p)} .                         \tag{3}
\]
第二式除以 \(P'(\beta^p)=K_\beta/(\beta^pX_\beta^p)\) 后使用 \(p+1=3a,\ p-3k=m\)。两边在无穷都严格真，故所有标记及常数已定。

## 2　原 Cartier 块在三 CM 弱空间上的全部像与核

令 \({\sf C}_B\) 为保持外系数的相对 Cartier。尖系数从 \(pj+p-1\) 取到 \(j\)，简单极 \(r\,dB/(B-\beta)\) 送至 \(r\,dB/(B-\beta^p)\)。由 R1233.(10) 抽出 \(P^p\)，原正块的有理延伸在此标度为
\[
 A_C(S)=P\,{\sf C}_B(B^{p-1-2a}X^{2a-2}S\,dB/P^3)/dB .
\]
对 \(\deg D\le n\) 定义 \(S_D=BP(B)D(X)/X^k\)；原尖函数去共同 \(12\) 后为 \(S_D/A=b^2D/X^k\)。直接代入得
\[
 A_C(S_D)=P\,{\sf C}_B(B^{a-1}X^{m-1}D(X)\,dB/P^2)/dB .
 \tag{4}
\]
在 \(B=0,1\) 积分核正则；在无穷多项式部分次数 \(\le4k-2<p-1\)，故其相对 Cartier 为零。每个内根的二阶极仅简单留数存活。Jacobi 方程在该点给 \(P''/P'=-(a+1)(1-2B)/(BX)\)，故 (4) 括号的留数为
\[
 -\frac{\beta^a X_\beta^m}{K_\beta^2}(\mathcal L D)(X_\beta),\qquad
 \mathcal L=BX\partial_X+5k-1-(9k-1)X
            =BX\partial_X-1/6-X/2\quad\text{于 }\kappa .
 \tag{5}
\]
即先求 \(B^{a-1}X^{m-1}D\) 的 \(B\) 导数，再减该分子乘 \(P''/P'\)，再除以 \(P'^2\)；求 \(D(X)\) 时的负号已计。比较 (3)，解 \(\mathcal L D=V\) 即给 \(18m^2v_\phi=-A_C(S_D)\)。

完整可解条件是 \(\deg V\le k,\ [X^k]B^{4k-1}V=0\)。确设 \(Z=B^{4k}X^{5k-1}D\)，则
\[
 Z'=B^{4k-1}X^{5k-2}V.
\]
右边次数 \(\le10k-3<2p-1\)，唯一禁积分槽 \(X^{p-1}\) 正为所列条件。反过来，先以常数令原函数在 \(X=0\) 为零，再以唯一 \(X^p\) 补使在 \(B=0\) 为零。因 \(5k-1,4k<p\)，两端导数的零阶分别迫 \(X^{5k-1},B^{4k}\) 整除；且 \(X^p\) 的补不动前端。除完次数 \(\le k-1\)。齐次情形 \(Z\) 只能是常数加 \(X^p\) 倍，两端归一全杀。于 (1) 各真实 \(\phi\)，Wronskian \(d\log Y/d\log X=B^{-2/3}/(FG)\) 与 \(3k\equiv1/2\) 给
\([X^k]B^{4k-1}V=[Y^k]\phi=0\)，确有此解。此处 \(B\) 的单位级数有理幂只在安全窗口约化。

在所有 \(\deg D\le n\) 中，(4) 的核依 (5) 恰为
\[
 \mathcal L D=P(1-X)(u+vX),\qquad u C_k+v C_{k-1}=0,\qquad
 C_j=[X^j](1-X)^{-2/3}G .
 \tag{6}
\]
因为所有内根简单，且 \(\deg\mathcal LD\le k\)；刚算的积分条件代 \(P(1-X)=A_1B^{-1/3}G\bmod X^{k+1}\) 即给 (6)。R1762 §2 的 Gauss 反推以 \(C_0=1\) 证明 \(C_k,C_{k-1}\) 不共零。因此核恰一维，像在次数 \(<n\) 的实际负块中且满到整个负块。任一实际读数的所有这类弱前驱相差 (6)，没有自由加第二条端线。该核指限定的 \(S_D\) 空间，与原正则块的 CM 核在各自定义域内取用。

## 3　闭式前驱与同一个真高尾

对上述四种 \(\phi(Y)=\sum_i\phi_iY^i\) 可取
\[
 D_\phi=\left[B^{-2/3}(F/G)^{1/2}
                 \sum_{i=0}^n\frac{\phi_iY^i}{i-1/6}\right]_{\le n}.
 \tag{7}
\]
这是上一节 \(\mathcal L D=V\) 的解。对 \(b(X)=B^{-2/3}(X/Y)^{1/6}\)，有 \(\mathcal L(bH(Y))=B^{-1/3}F^{-1/2}G^{-3/2}(\theta_Y-1/6)H\)。截到 \(n\) 的各低对角 \(i-1/6\) 都是单位；下一对角 \(k-1/6=0\)，而上节已付其唯一兼容条件，故截断后仍满足全部 \(V\)。例如 \(\phi=\Phi(yY)\) 的和可在此窗写成 \(-6\Psi(yY)\)，其中
\[
 \Psi(V)=\tfrac13\sum_{j=0}^2(1+\zeta^j t)^{1/2},\qquad t^3=V .
\]
实因 \(c_i/(i-1/6)=-6\binom{1/2}{3i}\)。\(\mathcal U\) 的整安全窗用
\(c_i/(3i+1)=2\binom{1/2}{3i+1}\) 以及
\[
 \frac1{(i-1/6)(3i+1)}
 =\frac{2/3}{i-1/6}-\frac2{3i+1}.
\]
须在 \(\mathcal U\) 的两边都删 \(i=0\)。这样 (7) 同时含未积分、导数、以及真正上尾的另一个三次 Fourier 角色，外 \(y\) 保持原盘。

所有这些前驱在几何 Fermat 曲线上都只可能在 \(s=0\) 三点有极。在无穷三个真 Tate 尖，\(b,s\) 都一阶极，\(\deg D\le k-1\) 给 \(b^2D/X^k=O(R_{\rm Tate})\)；\(b=0\) 正则。\(s=0\) 各点的 \(b^2\) 为原三相位单位。若 \(D\ne0\)，三个极阶相同，恰为 \(3(k-\operatorname{ord}_{X=0}D)\)。这是前驱尖函数的极，(3) 的目标始终在原有界块。

## 4　全 whole 低位的必要极阶

先证一个统一的有限接触界，外域可代数闭。对任意 \(y\ne0\) 及任意 \(\lambda_0,\lambda_1,\lambda_2\)，设
\[
 \phi(Y)=\mathcal U(yY)+\lambda_0+
              \lambda_1(\Phi(yY)-1)+\lambda_2(\theta\Phi)(yY).
 \tag{8}
\]
任何满足 \(-A_C(S_D)/(18m^2)=v_\phi\) 的 \(D\)，其 \(\mathcal L D\) 由 (3–6) 等于 \(V+P(1-X)(u+vX)\)。若 \(\operatorname{ord}_0D\ge C+1\)，则 \(\mathcal LD\) 同样至少此阶。由常项一的可逆因子和切向一的 \(X\leftrightarrow Y\)，在 \(C\le n\) 时，必有
\[
 \phi(Y)=(\alpha+\beta X(Y))/W_0(X(Y))\pmod {Y^{C+1}}                \tag{9}
\]
对一些 \(\alpha,\beta\) 成立；它们吸收固定的 \(-A_1\)。这里连 (6) 的额外关系也可放宽。

特征零中全系数 (9) 没有解，允许所有参数为复数。左边是 \(Y\) 的代数函数：\(\Phi\) 是三个 \((1+\zeta^jt)^{-1/2}\) 的平均，\(\mathcal U\) 是 \(2(3t)^{-1}\sum_j\zeta^{-j}(1+\zeta^jt)^{1/2}-1\)，两者 \(t^3=yY\)，其 Euler 导数也代数。若 \((\alpha,\beta)\ne(0,0)\)，右边非代数。具体沿 \(X=-M\to-\infty\)，R1768 §3 的 Euler 积分给 \(F\asymp M^{-1/6}\log M,\ G\asymp M^{-1/2}\log M\)，均有正首常数，\(Y\to Y_\infty\ne0\) 且 \(|Y-Y_\infty|\asymp1/\log M\)。故右边按 \(\beta\) 非零或零分别为非零常数乘 \(M^{-1/3}(\log M)^3\) 或 \(M^{-4/3}(\log M)^3\) 的渐近；它比 \(Y-Y_\infty\) 的每个固定正次幂更快趋零。非零代数函数在有限点的局部 Puiseux 阶有限，矛盾。这一论证针对实际 Gauss germ 的代数关系，即使左边某个根式沿实路径有分支点仍适用。若 \(\alpha=\beta=0\)，对每个 \(i\ge1\) 则
\(c_i y^i(1/(3i+1)+\lambda_1+\lambda_2 i)=0\)。特征零 \(c_i y^i\ne0\)，有理函数 \(1/(3i+1)\) 不能与一个一次多项式在全部正整数相等。

为将此界用于同时变化的 \(p,y,\lambda\)，在
\(\mathbf Q[y,z,\lambda_0,\lambda_1,\lambda_2,\alpha,\beta]\)
取 \(yz-1\) 和 (9) 两边差的所有 Taylor 系数。这些系数均为该环多项式；\(X(Y),F,G\) 在固定次数只有固定有理分母。无复零点给单位理想，故已有有限个槽与 \(yz-1\) 的多项式组合等于一。可在 \(\mathbf Q\) 取证书（域扩张忠实平坦），清除其有限分母。取 \(C\) 不小于所用最大槽，\(p\) 足够大使 \(n\ge C\)，又避开证书和这些固定 Taylor 槽的分母与非零整数因子。此有限恒等在每个几何剩余域仍成立，排除 (9)。于是每个上述前驱均有 \(\operatorname{ord}_0D\le C\)，包括加任意核的代表。

现在假设 \(r_M=n,d_+=2\) 及原非零有理首根 \(y_0\)，在真饱和 \(\mathcal M\) 中取模 \(p\) 为纯负且导数为零的输入。R1762.(1)、R1786 §3 说明它们的负投影恰为
\(\mathcal K=\ker(L_-,\mathfrak A(y_0),y_0\partial_y\mathfrak A(y_0))\) 于整个 \(n\) 维负块。每个这样的剩余输入选真整 whole 提升。若原共同下一位存在，R1673.(16)、R1683.(7)、R1786.(7–8) 给在 \(\mathcal K\) 上
\[
 -\bar K_\diamond\{\overline{\tau(\mathscr D\widetilde T)/p}
            -\mathcal B_\star(T)+\mathcal A_\star(Z_\Omega)\}
 +(G_\star-G_{\star,\rm high})(S)
   =\bar K_\diamond C_{\rm high}w_0^{2k} U_{y_0}(R),\quad
 C_{\rm high}=3^{2k+1}A_1^2/4 .                                    \tag{10}
\]
此右系数非零。左边使用两 deck 的实际整 whole，含其首位正补、全部三 CM 与 SS 收缩、同一物理 \(Z_\Omega\)，以及 \(G_\star\) 中先合后约的含分母两括号和 \(i=k\) 临界。相应整项合在原 \(I\) 中才除 \(p\)。改变 whole 提升加 \(p\Omega'\) 时，完整剩余读数在共同首根只加已零的首行，上尾本身只依剩余输入。故 (10) 的左端在 \(\mathcal K\) 确定且线性；可在素域实际有理结构上先证，再按 R1685 扩标。其到全负块的**任意**线性延拓与右边的差都在这三个定义泛函的 span。去 (10)、(1) 中的共同单位后，延拓对应 (8)。结论是每一个这类延拓的每一个三 CM 弱前驱都必有上述近最高极阶。(4) 满射保证各延拓确有前驱。这一必要界在包含完整低项的实际判别上成立；(10) 的左边是否拥有严格更小极阶的独立几何来源、或是否在给定 \(y_0\) 违反 (10)，仍待判定。原 P2/P3 若同时施加，保其完整 \(r^0\)、两尾、\(\chi\) 和额外标记，本文未以这些条件选前驱或更改 \(y_0\)。
