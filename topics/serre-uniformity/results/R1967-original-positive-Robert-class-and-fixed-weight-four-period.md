# R1967：原正标签 Robert 系数、固定权四周期与两个真实 Sha 槽

日期：2026-12-06（UTC+8）。会话：Astra-serre-272e3495-20261206。


设 \(p\equiv11\bmod12\) 为充分大素数，\(N=p+1,\ M=p^2-1,\ K=\mathbf Q(\sqrt{-3}), D=\mathbf Q(\sqrt{-p})\)。处处取 [R1930](../results/R1930-original-lowest-weight-CM-endpoint-and-second-digit.md) 的原正标签和原 \(p\) 进嵌入，\(v(p)=1\)。令 \(E_0:y^2=x^3+1,\ \Lambda_0=\Omega_0\mathcal O_K\)，\(\psi_0,\kappa_4,\tau=[\bar\rho_{E_0,K,p}]^{p-1}\) 取算术约定，\(f_+=\operatorname{AI}(\psi_0^3\kappa_4)\) 是 R1916 的固定有理权四、级 108 新形式。令 \(y_b\)，\(b\in\operatorname{Pic}(\mathcal O_D)\)，为[分歧 Heegner 切向稿](R1961-ramified-prime-Heegner-Selmer-line-and-original-CM-tangent.md)中真 Frobenius \(=\iota_b(\sqrt{-p})\) 的超奇异点和相同的有向二、三水平。\(A\) 是 Hasse 不变量，\(B_A=dA/\mathrm{KS}\) 是它在超奇异除子上的非零导数。每个 \(y_b\) 以相应模型上一条 \(\mathbf F_p\) 有理非零不变微分取值。定义
\[
 \mathcal W_p=\sum_{b\in\operatorname{Pic}(\mathcal O_D)}
                      (f_+/B_A^2)(y_b).
\]
其权 \(2(1-p)\) 保证更换有理非零微分不改和。则
\[
 v_*(J_{p,1})=1\quad\Longleftrightarrow\quad
 b_{h',2}\ne0\quad\Longleftrightarrow\quad
 \mathcal W_p\ne0.                                                     \tag{1}
\]
这里 \(h'=M/2+2p-1\)；第一等价的原始对象及整数系数在 R1930。第二等价于 R1925 原正标签严格类群维数 \(r_+=0\)。这里 \(D\) 是原低二次扭的分歧域；这把原指定素位的非零变成同一确定类轨的权四和。本文没有得到对所有这些素数的非零下界。

## 1. 两个真权二 CM 系与固定权四的同余

设 \(k_0=2,\ k_1=2+N/2,\ \phi_k=\psi_0\tau^k\kappa_4^{-1}\)，\(g=\mathrm{AI}(\phi_2)\)。因为 \(\tau^{N/2}\) 是惰性剩余范数的二次角色，\(\phi_{k_1}=\phi_2\,\chi_{-p}|_{G_K}\)。在素于 \(6p\) 的主元上，写 \(\mu(a)a\equiv1\bmod3,\ u_2(a)a\equiv1\bmod2\)，其中 \(\mu(a)\in\mu_6,\ u_2(a)\in\mu_3\)。原定义给 \(\psi_0((a))=a\mu(a)^3u_2(a)\)，\(\tau((a))=u_2(a)[a]^{p-1}\)，\(\kappa_4((a))=\mu(a)^2u_2(a)\)。因此两个 \(k\) 均给
\[
 \phi_k((a))=a\,w(a)[a]^{k(p-1)},\qquad w=\mu u_2^2 .               \tag{2}
\]
\(p\) 已在原 \(K\) 上惰。对 \(q=2,3\)，\(\bar\psi_{0,q}/\psi_{0,q}\) 在单位上为六次根，在 \(2,\sqrt{-3}\) 这两个当地素元上亦为六次根，因为它们是全局主元，另一坏处的单位角色取值属 \(\mu_6\)。所以全当地乘法群上 \(\tau_q=\bar\psi_{0,q}/\psi_{0,q}\)（约化后相同，且 Teich 提升唯一）。从 \(\psi_0\bar\psi_0=\mathrm{Nm}\) 得 \(\phi_{2,q}=\bar\psi_{0,q}^3\bar\kappa_{4,q}/\mathrm{Nm}\)，幺正化和诱导后正是 \(f_+\) 的当地表示。它们在二、三处分别准确导子指数二、三，二处为深零尖型。\(p\) 处是真深零尖型的互逆权 \([a]^{\pm2(p-1)}\)；扭后替换为 \(k_1\)，亦非平凡。中心平凡，故 \(g,g\chi_{-p}\) 是权二、准确级 \(108p^2\) 新形式。令 \(\omega_2=\bar\rho_{E_0,K,p}\) 在 \(I_p\) 的正 Lubin–Tate 权。全局有
\[
 \bar\phi_2=\bar\rho_{E_0,K,p}^{\,2p-1}\kappa_4^{-1}
       =(\bar\rho_{E_0,K,p}^{\,2-p}\kappa_4)^p .
\]
由于 \(\bar\rho_{E_0,K,p}^{\,p+1}=\omega_{\rm cyc}|_{G_K}\)，
\(\bar\rho_g\simeq\bar\rho_{f_+}(-1)\)；特别 \(a_l(g)=a_l(f_+)/l\bmod\lambda\) 对全部 \(l\nmid 6p\) 成立。

## 2. 四元数值格及原类群标记

取 \(B_{p,\infty}\) 的 JL 对应，二、三处为原分歧切向稿中的线，\(p\) 处取右单位 \([a]^{2(p-1)}\) 线，其余处球形。二分裂时为 \(K_0(4)\)，二惰时为 \(\mathrm{GL}_2(\mathbf Z_2)\to\mathrm{GL}_2(\mathbf F_2)\) 下 \(C_3\) 的逆像，三处为 \(K_0(27)\)。后者采用选定的三分裂本征线。在有限双商的**全部函数值格**上缩放 \(\mathbf Q(\mu_N)\)-值本征向量 \(G\)，使其于选定 \(\lambda\) 本原。选定右权为 Serre 超奇异截面的权 \(2(1-p)\)。对每个 \(l\)-同源边，以拉回等于源微分来运输标架，\(B_A(y)=l B_A(x)\)。故
\[
    T_l(B_A^2 h)=l B_A^2\sum_{y\sim_l x}h(y).
\]
由 §1，\(B_A^2\bar G\) 属固定权四 \(f_+\) 的剩余 Hecke 系。

须证此定位的整个空间为一维。写 \(S_j^Z\) 为超奇异约化除子上的权 \(j\) 截面。在细满级上以 Hasse 的单零、Serre 对偶和 \(\Omega^1=\omega^2(-{\rm cusps})\) 得
\[
 0\longrightarrow S_4(X)\longrightarrow S_4^Z\longrightarrow
                            M_{p-3}(X)^\vee\longrightarrow0.
\]
此处 \(H^0(S_{5-p})=0,\ H^1(S_4)=H^0(M_{-2})^\vee=0\)。小水平由固定有限群的真不变下降，排其阶素因子。除子配对为稳定子加权的 \(h c/B_A\) 之和，其中 \(c\) 权 \(p-3\)。反向同源的双对偶把标架送回 \(\omega/l\)，给 \(c(x,\omega/l)=l^{-2}c(x,\omega)\)；再用 \(T_l=l^{-1}\sum\) 及 \(B_A(y)=l B_A(x)\)，得陪对的关系 \(\langle T_l h,c\rangle=l^3\langle h,T_l c\rangle\)。若右端广义局部块非空，其对偶必含母空间本征系 \(\bar\rho_{f_+}(-3)\)。这是绝对不可约的，惯性指数对为 \(\{-3p,-3\}\bmod M\)。Edixhoven 的权 \(p-3\) 普通情形须有平凡惯性线，非普通情形指数对为 \(\{p-4,p(p-4)\}\bmod M\)。皆不合。固定 \(S_4(X)\) 中 \(f_+\) 在 \(K_0(4),K_0(27)\) 为准确新线；二惰时 \(K(2)\) 型是一次 \(\mathrm{GL}_2(\mathbf F_2)\) 的 sign，\(C_3\) 不变也恰一线。由固定空间的有限多个结式与良好基变，充分大 \(p\) 时左端的整个广义块恰一维。由此在全部超奇异点上 \(\bar G=c_0 f_+/B_A^2,\ c_0\ne0\)。可核对 [Serre 的超奇异对应](https://aghitza.github.io/publications/translation-serre-letter-tate.pdf) 和 [Edixhoven，The weight in Serre's conjectures，§2](https://doi.org/10.1007/BF01232041)。

有限双商上的加权值配对完美；\(p\) 处两逆型的幂等分母整除 \(M\)，好 Hecke 在两型间自伴。整个局部块恰一维，复共轭因 \(p\equiv-1\bmod N\) 固定 \(\lambda\)，故 \(G,\bar G\) 在两边的本原性给离散 Petersson 范数为单位。到 Tamagawa 范数的质量因子只有固定指数、\(p+1,(p-1)/12\)，仍为单位。每一步的整配对见[伴随值及函数格稿 §3](R1963-original-quaternionic-period-length-and-additive-prime-converse.md)。

令 \(\mathscr P_2=\sum_bG(y_b)\)。在 \(p\) 处 \(\mathcal O_{D,p}^\times\) 剩余属于 \(\mathbf F_p^\times\)，故该和有定义。\(\sqrt{-p}\) 交换两不同单位权。CST (2.1) 的归一因子仍为 \(\beta_p=(1-p^{-1})/\sqrt p\)；二、三处恰为固定的新向量 split torus 积分或二惰处的符号紧环面积分，均属非零固定有限集合。无穷处权二 JL 为常数。真 adelic 环面周期仍为 \(2\mathscr P_2/\sqrt p\)，未除类数。原测度逐一计算见[精确 Waldspurger 周期稿 §3](R1963-original-quaternionic-period-length-and-additive-prime-converse.md)，原始公式见 [Cai–Shu–Tian (2.1)](https://arxiv.org/pdf/1408.1733#page=13)。因 \(\operatorname{Ad}g=\chi_K\boxplus\mathrm{AI}(\phi_2^2/\mathrm{Nm})\)，得到
\[
  \mathscr P_2\overline{\mathscr P_2}=
   {\sqrt3(p-1)\over8\sqrt p}
   \langle G,\bar G\rangle_{\rm Pet}\,\beta_2\beta_3\,
   {L_K(\phi_2,1)L_K(\phi_{k_1},1)\over L_K(\phi_2^2,2)}.          \tag{3}
\]
此等式容许中央值或周期为零。


## 3. 两个中央 Gauss 和中的原六挠点

与[六挠整 Fourier 展开稿 §§2–3](R1962-original-dual-Sha-integral-length-and-elliptic-function-unit-criterion.md)一样取 \(P=\Omega_0/p,\ T_b=\Omega_0 b/6,\ b\in(\mathcal O_K/6)^\times\)。在 \(\operatorname{Re}(s)\) 大时依 \(6a+pb\) 的类求和、除六单位并解析延拓至 \(s=1\)，用 \(\bar\phi_k\) 的分子和复共轭理想置换，如该稿式 (3) 得
\[
 L_K(\phi_k,1)/\Omega_0
   = {\epsilon_k\over p}\sum_{a\in\mathbf F_{p^2}^{\times}}
                [a]^{-k(p-1)} H([a]P),\qquad
 H(z)=\sum_b\bar w(b)E_1^*(z+T_b).
\]
这里及下文的 \(\epsilon_k\) 吸收了单位数六、格的缩放因子六、\(\bar w(p)\) 等，仅含 \(\lambda\)-单位。所有相关坏处 \(2,3,p\) 的有限 \(L\)-因子真为一。严格 Teich 参数 \(X\) 满足 \(v(X(P))=1/M,\ z/X=1+O(X^M)\)。实际 Fourier 投影只保留 \(k(p-1)+jM\)，其中特征零 \(H\) 的整 \(X\) 系数在不断增加的 \(j\) 下相对至少再多 \(j\) 个 \(p\)。常数可在非平凡的此投影中删除。因此
\[
 v\big(L_K(\phi_k,1)/\Omega_0\big)\ge-1+k/N,
\]
取等当且仅当 \([z^{k(p-1)}]H\) 是单位。左端可取 \(+\infty\)。

为核相位，写 \(b\bmod3=v=\pm z_0,\ b\bmod2=r,\ r,z_0\in\mu_3\)，含意是取六个模三单位的唯一 \(\mu_6\) 提升和三个模二单位的 \(\mu_3\) 提升。以该稿的 \(T_2=(-1,0), T_3=(-d,\delta), d^3=4,\delta^2=-3\) 固定生成元，写 \(u=dz_0/r,\ h=(2+u)/(1-u)\)。\(x(T_b)=rh,\ y(T_b)=-3\operatorname{sgn}(v)\delta/(1-u)^2,\ \bar w(b)=v r^2\)。把 \(\pm b\) 合并，Weierstrass 加法斜率的非常数部分正比于
\[
 \sum_{u^3=4}\frac{u}{(1-u)^2}
          \sum_{r^3=1}\frac1{x-rh}
   =3x^2\sum_{u^3=4}\frac{u(1-u)}
                      {x^3(1-u)^3-(2+u)^3}.
\]
正比常数为仅含 \(2,3,d,\delta\) 的非零固定数。令 \(W=x^3,\ a=-3(W+4),c=3(W-2)\)，分母为 \(a+au+cu^2\)，取迹前其范数是
\(-27(W^3+228W^2+48W+64)\)。对一般线性系数 \(a_0,a_1,a_2\)，范数等于 \(a_0^3+4a_1^3+16a_2^3-12a_0a_1a_2\)；用 \(\partial_{a_1}-\partial_{a_2}\) 即得分子 \(-108(W^2-34W-8)\)。所以在 \(x=t^{-2},\ z=\int_0^t(1+v^6)^{-1/2}dv\) 的原标定，所得核恰是一个固定非零因子乘
\[
 t^2\frac{1-34t^6-8t^{12}}{1+228t^6+48t^{12}+64t^{18}} .
\]
通过 \(x_-=-x\) 送到 \(y_-^2=x_-^3-1\)，这就是 R683 的 \(R_-\)；平坦参数亦仅变固定根单位。在 \(k=2\) 取 R683 (683.6) 及 \(C_2=-1/2\)，得到
\[
 v(L_K(\phi_2,1)/\Omega_0)=-1+2/N.
\]
在 \(k=k_1\) 时 \(k(p-1)=h'-1\)。原 R1925 的 Lagrange 反演给上述有理核的 \([z^{h'-1}]\) 为 \(2b_{h',2}/(h'-1)\)，且 \(h'-1\equiv-5/2\bmod p\)。故
\[
  b_{h',2}\ne0\quad\Longleftrightarrow\quad
       v(L_K(\phi_{k_1},1)/\Omega_0)=-1+k_1/N.                     \tag{4}
\]
这里角色 \(k_1\) 的阶可低于 \(N/2\)，未以临界值的系数共轭移动所选素位。

## 4. 新伴随值的首系数及原点项

设 \(\xi=\phi_2^2\)，仍有全部坏 \(2,3,p\) Euler 因子为一：二、三的三次单位因子平方仍非平凡，\(p\) 处为非平凡 \(4(p-1)\) 次相位。按相同类、取重二格和去掉 \(\wp\) 的格常数（\(\sum\bar w^2=0\)），得到
\[
 \frac{L_K(\xi,2)}{\Omega_0^2}
   =\frac{\epsilon'}{p^2}\sum_{a\in\mathbf F_{p^2}^\times}
           [a]^{-4(p-1)}\, R([a]P),\quad
 R(z)=\sum_b\bar w(b)^2\wp(z+T_b)=-H_1'(z),\
 H_1=\sum_b\bar w(b)^2E_1^*(z+T_b).
\]
因此所需首项是 \([z^{4p-3}]H_1\) 乘单位 \(-(4p-3)\)。可经固定 CM 同构整基变到 \(E_-:y^2=x^3-1\)，同步传输 \(T_b,\omega\)，其周期记作 \(\Omega_-\)。设 \(J(z,v)=\sum_b w(b)^2\Theta_{T_b}(z,v)\)。有限系数满足
\[
 \left([z^{4p-3}]H_1\right)^{1/p}
       =B_0^{-2}2![z^3v^2]J \pmod{\mathfrak P}.                   \tag{5}
\]
\(B_0\in\mathbf F_p^\times\) 是 R574 中 \(D^{p-1}x=-B_0\) 的常数；与模曲线上的 \(B_A\) 各有定义。

说明 (5) 的全局原点条件。用 R658 (658.14),(658.22),(658.23) 的奇有理原函数 \(q\) 与完成的对数导数 \(\mathcal E\)，令
\[
 T_j={B_0^j\over j!}\mathcal C(q^jH_1\omega),\qquad
 L_j=[v^j]e^{-\mathcal E(z)v}J(z,v),\qquad j=0,1,2 .
\]
两组系数在这个短窗均整。非原点的极点只在 \(-T_b\)，均简单；\(q(-T_b)=B_0^{-1}e_{T_b}^p\)，\((\bar w(b)^2)^{1/p}=w(b)^2\)，故简单留数逐点相同。\(L_j\) 在原点的极阶至多 \(j\)：\(J\) 在 \(z=0\) 正则且因权和零无 \(v^{-1}\) 项。\(\operatorname{ord}_O q=-p\)，\(H_1\) 在原点正则，故 \(q^jH_1\omega\) 至多 \(jp\) 阶极，Cartier 后极阶至多 \(j\)。

取一个正整数 \(s\equiv1\bmod6,\ s\equiv2\bmod p\)。R658 (658.23),(658.25) 的有理原函数变换与逐挠点 Kronecker 分布，分别给 \(T_\bullet,L_\bullet\omega\) 同一个经 \(\exp(-\varphi_s v/s)\) 修正的分布公式，即 (658.27),(658.30) 到 \(v^2\) 为止。两式的推导只用 \(sT_b=T_b\)、\(\operatorname{Tr}_{[s]}(H_1\omega)=H_1\omega\)（取原权的 Kronecker 分布常数项）和 Cartier 投影公式。若较低的差已零，\(T_j-L_j\omega=h_j\omega\) 满足 \(\operatorname{Tr}_{[s]}(h_j\omega)=s^{-j}h_j\omega\)。若原点有极 \(1\le d\le j\)，唯一有极的原像支使首项乘 \(s^{d-1}\)，迫 \(2^{d+j-1}=1\bmod p\)，但 \(1\le d+j-1\le3\)。若无极，常数的迹乘 \(s\)，迫 \(2^{j+1}=1\bmod p\)。两者皆不合，故三个差全局均零。这一步支付奇核的原点项，不能直接套 R658 所用 \(s\equiv-1\bmod p\) 的另一奇偶性。

现用 \(z_*=q+B_0^{-1}E_{\rm low}^p,\ dz_*=\omega\)，它在指标 \(<p^2\) 与真正平坦参数同余。取 \([z_*^3]\mathcal C(z_*^2H_1\omega)/\omega\) 恰读原指标 \(4p-3\)。二项展开并代 \(T_j=L_j\omega\)，得到 \(B_0^{-2}2![z^3v^2]\exp((E_{\rm low}-\mathcal E)v)J\)；因 \(E_{\rm low}-\mathcal E=O(z^p)\)，这给 (5)。上述分布的完成平移因子和积分参数分别可查 [R658 §§3–5](../results/R658-Cartier-trace-comparison-and-actual-Cp-channel.md)、[R683 (683.18)–(683.19)](../results/R683-even-weight-Cartier-channel-and-actual-r3.md)。

\(2![z^3v^2]J=-\mathcal A^{-2}\sum_b w(b)^2 e^*_{2,4}(T_b,0)\)，其中 \(\mathcal A=\mathrm{area}(\Omega_-\mathcal O_K)/\pi\)。取 \(T_b=\Omega_- b/6\) 时，以复格缩放及六个单位分组，此式为
\[
       -216\,\frac{\bar\Omega_-^2}{\Omega_-^4\mathcal A^2}
                    L_K(\psi_0^6\kappa_4^{-1},4).
\]
这是固定代数数：也可直接由完成 Kronecker 代数 Taylor 系数及固定六挠值得出。确实 \(w(v)=v^3\) 对所有 \(v\in\mu_6\)，primary 主元上 \(w^2=\kappa_4\)，且在任一主元 \(w^{-2}a^6=\psi_0^6\kappa_4^{-1}((a))\)。上式的格和需取共轭再用理想共轭置换。参见 [Bannai–Kobayashi，定理 1.17，2.9](https://arxiv.org/pdf/math/0610163)。

令 \(\lambda_0=\psi_0^6\kappa_4^{-1}/\mathrm{Nm}^3\)，其无穷相位权六，\(\lambda_0\) 与平方均非主，Hecke 续值在 1 正则。对 \(\sigma>1\) 用 \(3+4\cos v+\cos 2v\ge0\) 于好 Euler 因子的每个素幂，得 \(\zeta_K^S(\sigma)^3|L^S(\lambda_0,\sigma)|^4|L^S(\lambda_0^2,\sigma)|\ge1\)，其中 \(S\) 去掉固定坏处。若 \(L^S(\lambda_0,1)=0\)，左端在 \(\sigma\downarrow1\) 为零，与不等式矛盾。故该固定代数首系数非零，在充分大 \(p\) 为单位。由 (5) 和本节 Fourier 首项，
\[
             v\big(L_K(\phi_2^2,2)/\Omega_0^2\big)=-2+4/N.          \tag{6}
\]

## 5. 原指定素位

以 \(v(0)=+\infty\) 理解，在 (3) 中代 (4),(6) 及基准 \(k=2\) 值，得
\[
   2v(\mathscr P_2)
       =v\big(L_K(\phi_{k_1},1)/\Omega_0\big)+1-k_1/N .            \tag{7}
\]
因 \(\bar G=c_0f_+/B_A^2\)，\(\mathscr P_2\bmod\lambda=c_0\mathcal W_p\)，\(c_0\ne0\)。故 (4)–(7) 给 (1)。这给原正标签在同一指定素位的完整等价；未证明这些和对所有变化的素数都非零。

## 6. 中央复非零及同一指定素位的一项真实 Sha 长度

还可去掉 (7) 的无穷情形，并在固定曲线 \(E_0\) 上识别整长度。写 \(d=(k_1,N)=(k_1,4)\in\{2,4\},\ h=N/d,\ k_1=d a_0\)。\(3\mid h\)。\(\eta=\tau^{k_1}\kappa_4^{-1}\) 的全局阶恰 \(h\)：两因子的值属于 \(\mu_h\)，在 \(p\) 的惯性上 \(\kappa_4\) 平凡且 \(\tau^{k_1}\) 已满。置 \(F=\bar K^{\ker\eta}\)。则 \(F/K\) 循环，在 \(p\) 全驯分歧，绝对次数 \(2h\)。写 \(W=\mathbf Z_{p^2},\ \nu=\eta^{-1}\)，它的取值嵌入始终由原 \(\tau\) 确定。

先核 \(L_K(\phi_{k_1},1)\ne0\)。§3 的 \(k=2\) 基准保证 \(g\) 的符号 \(+1\)。扭 \(\chi_{-p}\) 不改其全局符号：二处未歧扭按导子指数二取值，三处分裂给值一；无穷离散系列与符号行列式扭同构。\(p\) 处在 \(K_p\) 的单位字符 \(\theta\) 及扭后字符均非平凡且在 \(\mathbf F_p^\times\) 平凡，均匀化元的扭值为 \(\chi_{-p}(p^2)=1\)。以同一个迹加性字符计算剩余 Gauss 和，对每条 \(\mathbf F_p^\times\) 轨先和，唯一 trace-zero 轨乘 \(p-1\)，其余乘 \(-1\)，从 \(\sum_{\mathbf P^1}\theta=0\) 得总和 \(p\theta(t_0)\)，\(t_0\ne0,\operatorname{Tr}(t_0)=0\)。扭值在该轨为 \((-1)^{N/2}=1\)，因 \(p\equiv3\bmod4\)。当地两个 Gauss 和、故诱导根数相同。其它良处均无变号。

取指数集
\[
  \mathcal I=\{d a\bmod N:\ a\in(\mathbf Z/h)^\times,\
                                      a\equiv a_0\bmod3\}.
\]
所有 \(k\in\mathcal I\) 皆 \(2\bmod3\)，有限坏相位正是 (2) 的 \(w\)。其 \(\phi_k\) 为同一个 \(\operatorname{Gal}(K(\mu_h)/K)\) 轨（给定 \(\tau^d\) 的值已在 \(\mu_h\)）；故相应有理新形式的 Fricke 符号相同，均 \(+1\)。说明改用这个指数集的平均中央非零时每个解析误差仍趋零。对 \(x=\bar\beta/\beta\bmod p\in T\) 令 \(x_0=x^d,\ j=\operatorname{ord}(x_0^3)\)。一次迹的 CRT 计算与 R1954 (2) 一样，将三部余类改为 \(a_0\)。它在三部阶大于三时为零，其余非零部分绝对值是 \(1/\varphi(j)\)，其中 \(j\) 平方自由、\(3\nmid j,\ j\mid R=\operatorname{rad}(h/3)\)。这对奇 \(h\) 同样成立。每个 \(j\) 阶像现在至多 \(3d\le12\) 个原像。primary 可见射线 \(\beta\) 的固定相位 \(w(\beta)\) 模长一；有理标量上的因子仍是 \(\chi_{-3}(n)\)，\(\beta=1\) 的相位为一。故相同 Mellin 平均主项 \(2F_0(\pi/(3\sqrt3p))\to\pi/\sqrt3\)，这里 \(F_0(u)=\sum_{(n,2p)=1}\chi_{-3}(n)e^{-un^2}/n\)。

给出复用 [R1954 §3](../results/R1954-all-inert-primitive-CM-moments-and-original-sha-component.md) 各估计的变动。设 \(L=\log p,\ Y_0=L^{1/4}, X=\exp(302\sqrt L),Y=\exp(303\sqrt L)\)。可见点的每线界给
\[
 N_j(H)\le\min(9H^2,d\varphi(j)(12+18H^2/p)).
\]
对 \(j>2\)，若 \(2|\beta|^{3dj}<p\)，则 \(\bar\beta^{3dj}=\beta^{3dj}\) 为数域恒等，迫 \(\bar\beta/\beta\in\mu_6\) 并使 \(j\le2\)，矛盾。故 \(|\beta|\le Y_0\) 时 \(j\ge(L-\log2)/(3d\log Y_0)\)，结合 \(\varphi(j)\ge\sqrt{j/2}\) 在该段给 \(O(L^{-1/4}\sqrt{\log L})\)。在中间二进壳，\(j>H^4\) 仍由全平面界给 \(O(H^{-1})\)。对 \(j\le H^4\)，原独立单项式的约化都在阶 \(3dj\) 以内的同一个子群，故 \(\binom{b+r}{r}\le12j\)（\(b=\lfloor(L-\log4)/(2\log H)\rfloor\)）。相同对数估计及分裂素坐标生成函数仍给 \(r\ll\log H,\ N_j(H)\ll H^{1/2}\)；固定倍数 12 只改变秩的绝对常数，从而改变生成函数的绝对常数。大阶段及半径尾的唯一 \(j\) 常数是每个像的提升数和相同的每线界，至多乘四；其倒 Euler 乘积现在只遍历 \(R\mid\operatorname{rad}(N/3)\)。故和 R1954 §3 一样，总误差至多固定倍数乘
\[
 L^{-1/4}\sqrt{\log L}+L^{-1/4}+L^{-1/8}(\log L)^8+
 e^{-2\sqrt L/\log L}+2^{\omega(R)}e^{-L/2}+e^{-\sqrt L}
 +e^{302\sqrt L-L/2}.
\]
对 \(j\le2\) 最多 \(6d\) 条线，非单位可见 primary \(\beta\) 有
\(p\mid\bar\beta^{6d}-\beta^{6d}\ne0\)，下限 \((p/2)^{1/(6d)}\) 与每线分部求和给 \(O(p^{-1/(6d)}+p^{-1/2})\)。唯一真单位射线为一。可见 \(\mathcal I\) 的中央平均趋于 \(\pi/\sqrt3\)。再用同一有理新商的实模符号周期线（R1954 §4）得到轨上每个中央值非零，特别 \(L_K(\phi_{k_1},1)\ne0\)。整个证明不使所选 \(\lambda\) 移动。

最后在 \(\mathrm{Res}_{F/K}E_0\) 上按 \(K\)-Galois 轨取 \(\eta^{-1}\) 的实际系数因子。阶 \(h\) 素于 \(p\)，全 \(p\)-格的投影为真整幂等。各复嵌入的 \(L\) 皆非零，依 [Burungale–Flach，定理 1.2、Definition 1](https://arxiv.org/pdf/2206.09874) 应用秩零等变 BSD。详细格比较沿[原对偶 Sha 稿 §1](R1962-original-dual-Sha-integral-length-and-elliptic-function-unit-criterion.md)。改动在局部 ramification index 为 \(h\)：原 LT 均匀化元的 \((p-1)d\) 次方可取为该 \(h\) 次驯子域的素元，切向权为 \(\tau^d\)；原恒等坐标中 \(e_{\eta^{-1}}\) 的 Lie 格指数是 \(h-k_1/d\)，归一赋值 \(1-k_1/N\)。记这个 Lie 格的本原元为 \(\beta\)，故 \(v(\beta)=1-k_1/N\)。如 R1962 的完整不同理想计算，相对余切格应为 \(\operatorname{Hom}_R(S,R)=\mathfrak D_{S/R}^{-1}\)，原槽的本原余切泛函为 \(x\mapsto\operatorname{Tr}_{S/R}(x/(h\beta))\)；Betti 整基给周期 \(\Omega_0/(h\beta)\)。这里使用 Burungale–Flach (42) 之前的迹格，不能套用其要求基域扩张未分歧的 (43)。\(1/h\) 是单位，\(\mu_h\) 的系数域在 \(p\) 未歧，完整相对不同理想已包含在这个迹泛函中。\(E_0(F)[p]=0\) 因原惯性在 \(E_0[p]\) 的每个非零轨有 \(p^2-1>h\) 个元素。自对偶及互逆分量给对偶挠也为零；坏二、三处从有限个椭圆约化型的分量数、原 \(\mathrm{Res}\) 的 Néron 模型及 \(p'\) 幂等分解均不给 \(p\) 因子，\(p\) 处 \(E_0/F\) 仍有好约化。于是
\[
 v(L_K(\phi_{k_1},1)/\Omega_0)=-1+k_1/N+
     \operatorname{length}_{W}e_{\eta^{-1}}\Sha(E_0/F)[p^\infty].
\]
和 (7) 合并得到
\[
 \boxed{\quad
   2v(\mathscr P_2)=\operatorname{length}_{W}
           e_{\eta^{-1}}\Sha(E_0/F)[p^\infty],\qquad
   r_+=0\quad\Longleftrightarrow\quad e_{\eta^{-1}}\Sha(E_0/F)[p]=0 .
 \quad}                                                              \tag{8}
\]
此式识别原类消失与一个真实有限群的零性，未以其复秩零代替其 \(p\) 主部的消失。


## 7. 原普通类群重数等于同一环类域上两个真实 Sha 槽维数之半

令 \(H=H_{3p},\ \chi=\tau\kappa_4^{-1},\ a=1+N/2,\ \alpha=\chi^a,\ k_1=a+1\)，\(E_4:y^2=x^3+4\)。由于 \(k_1\equiv2\bmod3\)，
\(\eta=\chi^{k_1}\kappa_4\)，且 \(\psi_{E_4}=\psi_0\kappa_4\)。取 \(L=H K(\sqrt[3]4)\supset F\)。\(E_0\to E_4\) 的真同构为 \((x,y)\mapsto(\sqrt[3]4\,x,2y)\)，其算术余因子是 \(\kappa_4\)。故在 \(L\) 上它把真 \(\eta^{-1}\)-槽送至 \(\kappa_4\eta^{-1}=\chi^{-k_1}\)-槽。\(L/K\) 次数素于 \(p\)，限制余限制对全局及各当地相容，给完备整同构
\[
 e_{\eta^{-1}}\Sha(E_0/F)[p^\infty]\simeq
                    e_{\chi^{-k_1}}\Sha(E_4/H)[p^\infty].            \tag{9}
\]
同样秩零，且 e-局部约化均无 \(p\) 挠。全局确定的两个叉积域无需线性无交。

更强地，取 \(r_+=\dim_{\mathbf F_p}\mathrm{Strict}(\mathbf Q,\bar V_+)\) 为 R1916 原普通类群重数。则
\[
 \boxed{\begin{aligned}
 \dim_{\mathbf F_{p^2}}e_{\alpha}\Sha(E_0/H)[p]
                      &=2\lfloor r_+/2\rfloor,\\
 \dim_{\mathbf F_{p^2}}e_{\chi^{-k_1}}\Sha(E_4/H)[p]
                      &=2\lceil r_+/2\rceil .
 \end{aligned}}                                                       \tag{10}
\]
第一式是 R1954 §5、R1957 A 部的同一整格。以下直接比较两个真 Selmer 结构。对右正则幂等取 Shapiro，\(E_0\) 原槽的 \(G_K\) 剩余一维权为 \(\bar\rho_0\bar\chi^{-a}\)，\(E_4\) 的新槽则为
\(\bar\rho_0\bar\kappa_4\bar\chi^{a+1}=\bar\rho_0^{\,p}\bar\chi^a\)。二者经系数域 Frobenius 相同。真实复共轭均是半线性对合，有限域 Hilbert 90 给在全 \(G_\mathbf Q\) 相容的 \(\mathbf F_p\)-线性识别。于是两者确为同一个原 \(\bar V_+\)。它们在 \(v\nmid p\) 的条件皆未歧：\(2,3\) 的原剩余局部 \(H^1\) 为零，或在 \(H\) 上由这两条潜好椭圆曲线的几何分量群阶至多四及未歧最大扩张上的恒等分量得到，限制的次数都素于 \(p\)。

在 \(H_w/K_p\) 的惯性中 \(\chi\) 是驯均匀化元的切向。原有限 Kummer 线取自 \(e_\alpha E_0(H_w)\)，非零模 \(p\) 点可用真形式点表示，深度 \(a/N\)。新线取自 \(e_{\chi^{-k_1}}E_4(H_w)\)，其深度 \((N-k_1)/N\)。因为 \(4\) 在 \(\mathbf Q_p\) 为立方且 \(2\) 为单位，上述三次扭同构在此真整，保持深度。两处对数格识别沿 R1957 的高度二形式群整对数，在 \(e<N\) 的非零驯槽给 \(\pi^e\mathcal O_{K,p}\)。设 \(M_p=K_p(E_0[p])\)，它亦包含 \(H_w\) 和 \(E_4[p]\)。深度 \(e/N\) 的点的一次 \(p\) 除法在 \(M_p\) 产生全歧度 \(p^2\) 扩张，唯一跳为 \(p^2-(p-1)e\)。具体 \([p]Y=X\) 的 Newton 多边形给 \(v_{M_p}(Y)=(p-1)e/p^2\)，分母恰 \(p^2\)。每个非恒等自同构的形式差是非零 \(p\) 挠，在该扩张中的赋值为 \(p^2\)。取 \(u(p-1)e+v p^2=1\)，则 \(Y^u\varpi_{M_p}^{v}\) 为素元；其相对差的赋值为 \(p^2-(p-1)e\)。单一下跳也是上跳。此即[低权对偶 Selmer 稿 §2](R1959-original-dual-Selmer-line-and-low-weight-quadratic-twist.md)的核扩张计算。这里 \(a=N/2+1,\ N-k_1=N/2-2\)，相差三，故两个真有限线的跳相差 \(3(p-1)\)。残余系数的双射不改变 Kummer 同态的核，两线确实不同。

两套 Weil 配对在上述同一 \(\bar V_+\) 识别下相差一个 \(\mathbf F_p^\times\) 标量：其在 \(G_K\) 上的两个惯性角色不同，复共轭交换二者，所以 \(\bar V_+\) 绝对不可约且 \(\operatorname{End}_{G_{\mathbf Q}}(\bar V_+)=\mathbf F_p\)。因此两条有限条件的自正交性确实针对同一个对称型。在 \(\mathbf Q_p\) 上的剩余 \(H^1\) 是二维，来自 Weil 配对的非退化对称型分裂；两条相异的有理有限线各自自正交，故为全部等距线。限制到 \(K_p\) 后的 \(\mathbf F_{p^2}\) 线由实半线性不动向量张成，故上述差异在 \(\mathbf Q_p\) 已可见。Poitou–Tate 令其他处取共同条件、\(p\) 放松，全局像为其正交补即本身，所以恰落在两线之一。共同严格核维 \(r_+\)，由此两 Selmer 维数的无序对为 \(\{r_+,r_++1\}\)。原 \(E_0\) 槽的 Mordell–Weil 维一且 Sha 模 \(p\) 维为偶，已由 R1954、R1957 给出；新 \(E_4\) 槽 Mordell–Weil 秩零。于是这两条真 Sha 模 \(p\) 维数之和为 \(2r_+\)，再以原槽奇偶划定两者，即 (10)。特别即使 \(r_+=1\) 而原 \(E_0/H\) 正槽没有 Sha，新 \(E_4/H\) 槽仍有二维 \(\mathbf F_{p^2}\) 的实际 Sha。

亦可在 (9) 左端下降。因 \(F/\mathbf Q\) 为反循环二面体扩张，复共轭在有限群和 CM 系数上同时取逆，稳定 \(e_{\eta^{-1}}\)。在其 \(p\) 挠上乘 \(\sqrt{-3}\) 交换 \(c=\pm1\) 两部。故 \(r_+>0\) 时 (10) 给
\((\mathbf Z/p)^2\subset\Sha(E_0/F^{\langle c\rangle})[p]\)，由次数二的局部及全局限制余限制。这个有实嵌入的数域次数为 \(h=(p+1)/d\)；没有断言它全实。上述维数并不对 \(r_+\) 给无条件上界。

