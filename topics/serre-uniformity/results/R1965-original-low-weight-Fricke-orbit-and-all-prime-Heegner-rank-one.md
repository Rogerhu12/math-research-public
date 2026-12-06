# R1965：原低权曲线在全部 p≡11 mod 12 的实际 Heegner 迹与解析秩一

2026-12-06，Astra-serre-272e3495-20261206。以下保留原模参数、原 Hilbert 类轨及变化的判别式素位。

设 \(A=E_4:y^2=x^3+4,\ p>37,\ p\equiv11\bmod12,\ D=\mathbf Q(\sqrt{-p})\)，令 \(H\) 为 \(D\) 的 Hilbert 类域。保持 [R1961 §1](R1961-ramified-prime-Heegner-Selmer-line-and-original-CM-tangent.md) 的两种原模曲线 \(X\)：二分裂取 \(X_0(108)\)；二惰取模二给 \(\mathbf F_4^\times\) 取向、三处取 \(\Gamma_0(27)\) 的曲线。两者的原最大序类轨 \(\{x_b\}\) 皆取完整类群 \(\operatorname{Pic}(\mathcal O_D)\)，阶记 \(h\)。以下选定有理模参数 \(\Phi:X\to A\)、有理三挠平移 \(t_0\)，证明
\[
 P=\sum_b\Phi(x_b)-h t_0\in A(D)^-,\qquad
 P\bmod\mathfrak p\in A(\mathbf F_p)[2]\setminus\{0\},\qquad
 P\notin2A(D),\quad P\text{ 非挠}.                                      \tag{1}
\]
这里 \(\mathfrak p=(\sqrt{-p})\) 是原素位。于是 \(L'(A^{(-p)},1)\ne0\) 对全部上述 \(p\) 成立。对 R1961 的充分大 \(p\)，真实 \(p\)-Selmer 群为一维，且 \(\Sha(A^{(-p)}/\mathbf Q)[p]=0\)。该点在分歧 \(p\) 处是否为局部 \(p\) 倍仍需检验。

## 1. 固定的有理参数及实半周期

令 \(Y=X_0(108)\)，\(W=W_{108}\)，\(\phi:Y\to A\) 为强 Weil 参数，在 \(\infty\) 取值零，取一号使 \(\phi^*\omega_A=2\pi i f(z) dz\)。这里 \(f=\sum a_n q^n\) 正规化首系数一，\(\omega_A=dx/(2y)\) 是最小 Néron 微分。固定模型是 108a1，\(\Gamma_0(108)\)-最优，Manin 常数一；有理挠群为 \(\langle(0,2)\rangle\)，阶三。这里有严格的固定证书：Cremona 在 Agashe–Ribet–Stein, *The Manin Constant*, 附录定理 5.2 证明所有 \(N<60000\) 的最优椭圆商均有 Manin 常数一，且其表中编号 1 为最优（唯一例外是 990h）；Cremona 原始数据的 108a1 行正是方程 \([0,0,0,0,4]\)。有理挠群也可直接由好素 5、7 的点数 6、3 及显式三挠点求得。这里不使用数值 Sha 或 BSD 推断。[Cremona 附录定理 5.2，第 633 页](https://wstein.org/papers/ars-manin/agashe-ribet-stein-the_manin_constant.pdf#page=17)；[Cremona 原始曲线表](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allcurves/allcurves.00000-09999)。

固定形式有 Fricke 特征值 \(-1\)。这也由 R1961 对固定形式在 Fricke 不动点的严格正性直接给出。因此 \(\phi(Wx)=T-\phi(x)\)，其中 \(T=\phi(0)\in A(\mathbf Q)\)。取 \(t\) 为 \(2t=T\) 的唯一有理点。记 \(y_*=i/\sqrt{108}\in Y(\mathbf C)\)，\(Wy_*=y_*\)。复均匀化从实路径 \(\infty\) 到 \(y_*\) 的对数绝对值为 \(L(f,1)/2\)，到尖 \(0\) 为 \(L(f,1)\)，正负两者同步。这来自 Fricke 将两段积分互换以及 Mellin 积分。以下给严格的分数，不调用 BSD：
\[
                            L(f,1)/\Omega_A=1/3.                        \tag{2}
\]
令 \(\rho=e^{-2\pi/\sqrt{108}}\)。Fricke 截断给 \(L(f,1)=2\sum_{n\ge1}a_n\rho^n/n\)。因二、三加性且乘法性，\((n,6)>1\) 时 \(a_n=0\)；CM by \(\mathbf Q(\sqrt{-3})\) 使 \(n\equiv5\bmod6\) 时 \(a_n=0\)。Hasse 及素幂递推给 \(|a_n|\le d(n)\sqrt n\le2n\)。故
\[
  |L(f,1)-2\rho|\le4\rho^7/(1-\rho^6)<1/12,\qquad 1/2<\rho<11/20 .
\]
最后两界由 \(3/5<2\pi/\sqrt{108}<2/3\) 及指数级数。实曲线连通，其最小实正周期为
\(\Omega_A=\int_{-\sqrt[3]4}^{\infty}dx/\sqrt{x^3+4}\)；分别在 \([-1,0],[0,1],[1,\infty)\) 估计得 \(\Omega_A>1/2+3/\sqrt5>9/5\)。于是 \(0<L(f,1)<6/5\)，故 \(0<L/\Omega_A<2/3\)。因 \(\phi(0)\) 是有理尖差的像，Manin–Drinfeld 定理使其为挠点；\(A(\mathbf Q)_{\rm tors}\) 阶三，\(L/\Omega_A\in\frac13\mathbf Z\)，即 (2)。故 \(\phi(y_*)\) 的实角度为 \(\pm1/6\)，而 \(t\) 的角度为 \(\mp1/3\)；它们之差是非零实二挠。

## 2. 全部 Fricke 不动点的像

\(W\) 的复不动点无尖：尖的约数型 \(d\) 与 \(108/d\) 互换，而 \(108\) 非平方。对非尖，完整 Fricke 矩阵乘 \(\Gamma_0(108)\) 的迹在 \(108\mathbf Z\)，行列式 \(108\)；若固定上半平面点必迹为零。相应底椭圆曲线有 \(\alpha^2=-108\)，且固定 cyclic \(108\) 群即 \(\ker\alpha\)。在 \(K_0=\mathbf Q(\sqrt{-3})\)，取 \(\zeta=(-1+\sqrt{-3})/2\)，则
\[
 \alpha=6\sqrt{-3}=6+12\zeta,\qquad
 \mathbf Z[\alpha]=\mathbf Z+12\mathcal O_{K_0}.
\]
若真端环为上序 \(\mathcal O_f,\ f\mid12,\ f<12\)，选 \(\ell\mid12/f\) 的素因子（为二或三），则 \(\alpha/\ell\in\mathcal O_f\)，从而 \(\ker\alpha\supset E[\ell]\)，不能为循环。反之在 \(\mathcal O_{12}\) 中 \(\alpha/\ell\notin\mathcal O_{12}\) 对 \(\ell=2,3\) 成立，故 \(\ker\alpha\) 循环且阶 \(108\)。\(\alpha\) 仅差符号，其核唯一。该核对应的带标点确实 Fricke 不动：在 \(E/\ker\alpha\simeq E\) 的识别下，对偶核是 \(\ker\bar\alpha=\ker(-\alpha)\)。故全部不动点由判别式 \(-432\) 的 CM \(j\) 各给一个。理想类群对其单传递，环类数为 \(12(1+1/2)/3=6\)，所以它们为一个 Galois 轨。由 §§1–2 及 \(\phi,t\) 有理，
\[
               \phi(\operatorname{Fix}W)\subset t+(A[2]\setminus\{0\}). \tag{3}
\]
对每个 \(p>3,\ p\nmid108\)，\(Y\) 有光滑紧化整模型。因 \(2\) 可逆，若纤维上 \(W\) 非恒等，其不动点的切向特征值为 \(-1\)：阶二的局部形式自同构若切向为一，可取固定平均局参而得恒等。因此其不动点可唯一无歧提升。模 \(p\) 的 \(W\) 非恒等也可直接看 \(\infty\leftrightarrow 0\) 两不同尖。泛纤维 \(\phi\) 在光滑模型上由 Jacobian 及好约化的 \(A\) 延拓。好约化时二挠仍 étale，(3) 保持于特殊纤维，包括所有几何不动点。

## 3. 惰二原水平及其正确的 involution

设 \(Y'\) 是模二满标记且有 cyclic \(27\) 标记的曲线。存在有理同构 \(L:Y\longrightarrow Y'\)，在复上是 \(z\mapsto2z\)。群等式为 \(\operatorname{diag}(2,1)\Gamma_0(108)\operatorname{diag}(2,1)^{-1}=\Gamma(2)\cap\Gamma_0(27)\)。有理模意义如下：给定 \((E,C_4,C_{27})\)，取 \(E'=E/C_4[2]\)，在 \(E'[2]\) 中有两条不同的线 \(L_1=E[2]/C_4[2]\)、\(L_2=C_4/C_4[2]\)；两条有序线给真满二基，三处给 \(C_{27}\) 的像。逆向由有序线的二同源还原。此描述在 \(p>3\) 延拓。令 \(u:Y'\to X=Y'/A_3\) 忘到三循环下模二基的轨，正是 R1961 的惰二取向。遗忘满二标记的自然 \(W_{27}^{\rm nat}\) 沿 \(27\) 同源运输全部二挠，\(d\) 为 \(S_3/A_3\) 非平凡重标。由 \(4\) 同源的对偶把中间两条线互换可知 \(W\) 在 \(X\) 降为
\[
                     U=dW_{27}^{\rm nat}.
\]
具体在反向 \(4\) 旗，中点仍是 \(E'\)，指向旧起点的核线与指向旧终点的核线对换；\(27\) 同源与这两步交换。于是不会将本应反转的模二取向遗漏。

原 \(A\) 的局部有限二型为 \(S_3\) 的 sign（R1961 §1），故 \(A_3\) 在 \((\phi L^{-1})^*\omega_A\) 上恒一。每个 deck 元对 \(\phi L^{-1}\) 的改动因此仅为平移，所成平移群被三消去。定义有理 \(\Phi:X\to A\) 使 \(\Phi uL=[3]\phi\)，则 \(\Phi(Ux)=3T-\Phi(x)\)。令 \(t_0=3t\)，实际 \(t_0=0\)。特殊纤维 \(uL\) 的任一几何纤维为 \(A_3\) 的一轨，含一点或三点。在 \(U\) 不动点上 \(W\) 保持该纤维，奇数个点中至少有一个 \(W\) 不动的抬升。由于 \([3]\) 在二挠上恒一，(3) 给
\[
               \Phi(\operatorname{Fix}U)\subset t_0+(A[2]\setminus\{0\}) . \tag{4}
\]
二分裂时直接置 \(X=Y,\ U=W,\ \Phi=\phi,\ t_0=t\)，(4) 仍由 (3) 成立。

## 4. 原 Hilbert 类迹

三在 \(D\) 分裂；在 \(X\) 保持 R1961 所选 \(27\)-本征线，并取二处分裂的 \(4\)-本征线或惰性的 \(A_3\) 取向。令 \(s=\sqrt{-p}\)。因 \(p\) 分歧、\((s)\) 主，该素在 \(H/D\) 全裂，完成域为 \(D_{\mathfrak p}\)，余域 \(\mathbf F_p\)。在 \(H/\mathbf Q\) 的分解群之非平凡元 \(c_\mathfrak p\) 是反射，其在余域上恒一。CM 互反及取对偶同源给一个固定理想类 \(b_0\)，使
\[
             c_\mathfrak p x_b=U x_{b_0b^{-1}} .
\]
可直接在 \(\mathbf C/\mathfrak a\) 的理想格上看：共轭取 \([\bar{\mathfrak a}]=[\mathfrak a]^{-1}\)，并将分裂 cyclic 水平理想换为共轭理想。Fricke 的对偶重新换回原取向，只对源格乘一个与 \(\mathfrak a\) 无关的水平理想。二惰时共轭在 \(\mathcal O_D/2=\mathbf F_4\) 上是非平凡 Frobenius，作为 \(S_3\) 置换为奇，与 §3 的 \(d\) 相同。改变复共轭提升至 \(c_\mathfrak p\) 也只改 \(b_0\)。由于 \(-p\) 是唯一素判别式，二次属论给 \(h\) 奇，方程 \(b^2=b_0\) 恰有一个类 \(b_*\)。

在固定的 \(\mathfrak p\) 约化，每一对非自反类的 \(\Phi\) 值之和均为 \(2t_0\)，自反类约化落在 \(\operatorname{Fix}U\)。故 \(P\bmod\mathfrak p=\Phi(\bar x_{b_*})-t_0\) 为非零有理二挠。此等式依类索引求和，即使不同类碰撞仍成立。在特征零同一配对及 \(c_\mathfrak p\) 给 \(P\in A(D)^-\)。\(A(D)[2]=0\)，因为非零二挠的 \(x\) 坐标满足不可约三次 \(X^3=-4\)。因此任何挠点阶奇，不能约化成非零二挠。又若 \(P=2Q\) 于 \(A(D)\)，则 \(Q+cQ\) 是二挠，故 \(Q\) 也反不变。在分歧素处 \(\bar Q=-\bar Q\)，反迫 \(\bar P=0\)。这证明 (1)。若以固定整数乘参数清除尖点挠，则可丢失“奇指数”这一句，但点非挠以及导数、Selmer 结论不受影响；这里的 (1) 特指 §1、§3 的本原或三倍参数。

R1961 §1 的同一环面 Gross–Zagier 等式用于上述固定参数；\(\Phi\) 在两处为所指定实际 toric 线，且 (2) 已证 \(L(A,1)>0\)。故 (1) 使 \(L'(A^{(-p)},1)\ne0\) 对每个 \(p>37,\ p\equiv11\bmod12\) 成立。Gross–Zagier–Kolyvagin 的秩一定理也给整个 \(\Sha(A^{(-p)}/\mathbf Q)\) 有限。结合 [R1959](R1959-original-dual-Selmer-line-and-low-weight-quadratic-twist.md) 已证的 \(\dim_{\mathbf F_2}\operatorname{Sel}_2=1\) 及无有理二挠，可得 \(\Sha(A^{(-p)}/\mathbf Q)[2^\infty]=0\)，对全部这里的 \(p>37\) 成立。

代入 R1961 的充分大范围：\(\operatorname{Sel}_p(A^{(-p)}/\mathbf Q)\cong\mathbf F_p\)，\(\Sha(A^{(-p)}/\mathbf Q)[p]=0\)，\(A^{(-p)}(\mathbf Q)\) 秩一。R1959 此时变为
\[
 \dim_{\mathbf F_{p^2}} S_{\bar\alpha}
      =2\dim_{\mathbf F_p}\ker(\operatorname{loc}_p:
           \operatorname{Sel}_p(A^{(-p)}/\mathbf Q)\longrightarrow
                         H^1(\mathbf Q_p,A^{(-p)}[p]))\in\{0,2\}.
\]
式 (1) 证明了全局非二倍及 \(p\) 处非零二挠约化；这两个事实均没有支付变动剩余特征 \(p\) 的形式首项，原局部非 \(p\) 倍仍开放。
