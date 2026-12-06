# 准确有号扭商的大维数秩一部分

2026-12-06，Astra-serre-272e3495-20261206。下列一阶矩与可达点零坏高度格只用于 p≡1 (mod 4) 的真实环面因子。

此处用忘二后的 \(A=J_0(p)^{(p)}\)，\(p\equiv1\bmod4\)。让 \(f=\sum a_f(n)e^{2\pi i n z}\) 遍历权二平凡中心素级 \(p\) 的所有复嵌入的标准归一新形，\(a_f(1)=1,\ \lambda_f(n)=a_f(n)/\sqrt n\)。因 \(S_2(1)=0\)，这是一组完整正交基。取未除体积的 Petersson 内积及谐权 \(\omega_f=(4\pi\langle f,f\rangle_p)^{-1}\)。\(g=f\otimes\chi_p\) 的局部因子在 \(p\) 为一，导子为 \(p^2\)，根数为负，因为 \(\pi_{f,p}\) 是未歧扭 Steinberg，其驯二次扭导子指数二，标准 \(L_p=1\)，局部根数 \(\chi_p(-1)=+1\)，来自驯二次 Gauss 和平方。无穷处根数为负，其他处为正。

写 \(E_1(x)=\int_x^\infty e^{-u}du/u\)。把完成函数
\(\Lambda(g,s)=(p/2\pi)^s\Gamma(s)L(g,s)\) 的 Mellin 积分在 \(y=1\) 分开，对 \(\Lambda(g,s)=-\Lambda(g,2-s)\) 求导。由于 \(\int_1^\infty e^{-x y}\log y\,dy=E_1(x)/x\) 和 \(L(g,1)=0\)，准确得到
\[
 L'(g,1)=2\sum_{n\ge1}
        \frac{\chi_p(n)\lambda_f(n)}{\sqrt n}\,E_1(2\pi n/p).
\]
权二 Petersson 公式给
\[
 \Delta_p(1,n)=\sum_f\omega_f\lambda_f(n)
  =\delta_{1n}-2\pi\sum_{p\mid c}\frac{S(1,n;c)}c
                        J_1(4\pi\sqrt n/c).
\]
由 Weil 界 \(|S(1,n;c)|\le\tau(c)\sqrt c\)、\(|J_1(x)|\le x/2\) 及 \(\sum_{p\mid c}\tau(c)c^{-3/2}\le2\zeta(3/2)^2 p^{-3/2}\)，有
\[
 |\Delta_p(1,n)-\delta_{1n}|\le
          8\pi^2\zeta(3/2)^2\,\sqrt n\,p^{-3/2}.
\]
\(E_1\) 正且递减，\(\int_0^\infty E_1(u)du=1\)，故
\[
 \left|\sum_f\omega_f L'(f\otimes\chi_p,1)-2E_1(2\pi/p)\right|
 \le 8\pi\zeta(3/2)^2p^{-1/2}.
\]
主项 \(2\log(p/2\pi)-2\gamma+O(1/p)\)。用 \(E_1(x)\ge-\gamma-\log x\)、\(\zeta(3/2)<3\) 即知 \(p\ge4096\) 时该原权和为正。

还可计数。J. W. C. Lam, *A local large sieve inequality for cusp forms*, 定理2.2，在平方自由 \(M=p,\ K=2,\ G=1\) 给每个 dyadic 块 \(N\le n<2N\)
\[
 \sum_f\left|\sum_{n} b_n\lambda_f(n)\right|^2
       \ll_\epsilon(pN)^\epsilon(p+N)\sum_n |b_n|^2.
\]
取 \(b_n=\chi_p(n)E_1(2\pi n/p)/\sqrt n\)。\(N\le p\) 时 \(\sum|b_n|^2\ll(1+\log(p/N))^2\)，\(N>p\) 后从 \(E_1(x)\le e^{-x}/x\) 指数下降。对各块用 \(\ell^2(f)\) 三角不等式并把对数吸收到任意小幂，得到 \(\sum_f|L'(g,1)|^2\ll_\epsilon p^{1+\epsilon}\)。同文定理2.2之前的对称平方权界与经典 Rankin–Selberg 归一给 \(\omega_f\ll_\epsilon p^{-1+\epsilon}\)（彼文所用除以体积的内积须换回来）。于是 Cauchy–Schwarz 与第一矩给
\[
 \#\{f:L'(f\otimes\chi_p,1)\ne0\}\gg_\epsilon p^{1-\epsilon}.
\]
这个数按复归一形计。对每个出现的 Galois 轨，解析一阶的 Kolyvagin–Logachev 型定理给相应 GL2 型 \(A_g(\mathbf Q)\) 的秩等于系数域次数，此处 \(g\) 属奇素平方级 Fricke 正新空间，正合 Dogra–Le Fourn 期刊附录命题8。因此所选不同轨构成 \(A\) 的实际商，维数 \(\gg_\epsilon p^{1-\epsilon}\)，有理秩与维数相等。没有由此断言原点在某个给定生成元上的有理倍数有界。该结果指定了同色半项链对应所给的有色扭商；Dogra–Le Fourn 的全 \(J_{\rm ns}^+(p)\) 存在性本身不指定这个 Steinberg 扭子族。

- J. W. C. Lam，定理2.2及之前的归一关系：https://jtnb.centre-mersenne.org/item/10.5802/jtnb.887.pdf#page=3
- N. Dogra–S. Le Fourn，*Quadratic Chabauty for modular curves and modular forms of rank one*：https://doi.org/10.1007/s00208-020-02112-3


## 仓库中的同一商与真实零坏高度格

R59 定理 1 已把完整环面型因子 \(J_{\rm tor}\) 认作 \(J_0(p)^{\chi_p}\)，并给出 \(T_q\mapsto\chi_p(q)T_q\)。R71 做的是从 \(J_0(p^2)\) 经无序对到完整 \(J_{\rm ns}^+(p)\) 的不同覆盖。R1929 识别两半线的根域，但没有在完整环面型因子内计数解析秩一因子。R45 的 \(\gg_\epsilon p^{3/2-\epsilon}\) 计数针对全部正 Fricke、精确水平 \(p^2\) 的因子。这里新得到同色对应所实现的那个因子内
\[
 a_{\rm tor}=\dim(e_{A}e_{\rm tor}J)\gg_\epsilon p^{1-\epsilon}.
\]
\(A\) 在本式表示 R45 全部解析秩一因子。R47 已给这一子商在任意辅助素数处的对数同构。令 \(\mathbb T_{A,\rm tor}=e_Ae_{\rm tor}\mathbb T_{\mathbf Q}\)，它的维数为 \(a_{\rm tor}\)。在此空间令总迹为零，再令坏处模型 R59 (4.4) 各项在所有可达标号取值相等。R55 定理 2、(4.1) 计这些标号恰有 \(s_p=h(-4p)/2=O(\sqrt p\log p)\) 个。前一个条件至多一行，后面的差至多 \(s_p-1\) 行。与 R45 的可用积分格相交，所得格的秩至少
\[
 a_{\rm tor}-s_p\gg_\epsilon p^{1-\epsilon}.
\]
清除同源与挠点的有限分母不改变格秩。R55 的归一化使其坏 \(p\) 局部高度在全体 \(X_{\rm ns}^+(p)(\mathbf Q_p)\) 恒零；R47–R49 给实际二次 Chabauty 方程及其独立性。这里没有要求环面方向在所有几何标号上恒零，也没有推出这些方程在可达圆盘上的共同有理解均为 CM。

同一原有理项链构造到这个扭商的带号对应见[有标记相交与两半线](2026-12-06-original-marked-cm-collisions-and-signed-half-necklaces.md)。
