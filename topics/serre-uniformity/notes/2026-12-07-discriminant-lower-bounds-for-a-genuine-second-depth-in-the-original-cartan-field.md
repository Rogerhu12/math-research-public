# 第二個原 Cartan 深度與近二次高度的直接衝突

以下均為原曲線的有效必要條件。設 $E/\mathbf Q$ 非 CM、$J=j(E)\in\mathbf Z$，$p>37$ 為原異常，$K$ 為其商域，$D=|\operatorname{disc}K|$。考慮兩種情形的任一種：原 $\bmod p^2$ 像仍在非裂 Cartan 正規化子；或同一曲線還有另一異常素數 $\ell>p$ 且其真二次商也是 $K$。在第一情形取 $P=p^2$，第二情形取 $P=p\ell$。有絕對有效 $c>0$ 使下表的下界成立：

| 原輸入 | 商域判別式必須滿足 |
| --- | --- |
| $p\equiv1\bmod3$ | $D\ge c p^4/\log^{10}(2p)$ |
| $p\equiv1\bmod8$ | $D\ge c p^4/\log^{12}(2p)$ |
| $p\equiv2\bmod3$，且 $9\mid p+1$ 或 $J$ 是有理立方 | $D\ge c p^2/\log^5(2p)$ |
| $p\equiv5\bmod8$ | $D\ge c p^{4/3}/\log^4(2p)$ |

因此上述任一輸入的所有固定 $K$（特別是九個類數一域），在充分大 $p$ 時均直接排除這兩種原點。不同 $K$ 的兩個例外不套這個乘積判據。

證明只需配合同一原高度。若 $D>P^2$，以上各行已成立。若 $p^4<D\le P^2$，同樣已足。餘下 $D\le p^4$，故 $\log(2pD)\ll\log(2p)$。 [R2065 (9)](../results/R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) 的 $G$ 在所選兩層最多 $144$，$h_K\ll\sqrt D\log(2D)$，於是
$$
                   1+h(J)\gg {p^4\over \sqrt D\,\log^2(2p)}.
$$
[三色行列式](2026-12-07-the-determinant-cubic-units-and-a-near-quadratic-height-for-every-original-quotient.md)給首行的 $1+h(J)\ll p^2\log^3(2p)$。[四次行列式](2026-12-07-the-relative-determinant-quartic-units-and-the-cancellation-of-the-quadratic-regulator.md)給次行 $1+h(J)\ll p^2\log^4(2p)$，末行因 $f=pD$ 給 $1+h(J)\ll p^2 D\log^4(2p)$。[原旋轉三次域的導子](2026-12-07-the-original-rotation-cubic-at-arbitrary-denominators-and-its-actual-conductor.md)及 R2066 給第三行 $1+h(J)\ll p^2\sqrt D\log^3(2p)$。逐一比較即得。第三行更一般若 $A=\prod_{q\ge5,q\ne p,\;v_qJ>0,\;3\nmid v_qJ}q$ 且 $p\equiv2\bmod3$，同一方法給
$$
                    D A\log^2(2pDA)\log^3(2p)\gg p^2
$$
（當 $D>p^4$ 亦自動成立）。這裡在 $9\mid p+1$ 時可令 $A=1$，無需限制實際分子。這些定量排除仍容一個只有首層的任意大異常素數。
## 任意分母的实际转移

再设 $K$ 固定，且 $p\equiv1\bmod3$；或 $p\equiv2\bmod3$ 且 $9\mid p+1$ 或 $J$ 为有理立方。在原非整数点与相同两层的假设下，有
$$
                    \log\operatorname{den}J\gg_K P^{4/3}.             \tag{1}
$$
R2065(10)不预设分母规模，只下界全高度；(1)约束其有限部分。单独的 Tate 整除会给 $\log\operatorname{den}J\ge P\log(2p-1)$。证明如下。写 $Z=\log B=\log\operatorname{den}J/p$，$L=1+\log^+|J|$。Tate 惯性在非裂 Cartan 层上的原整除给 $Z\ge (P/p)\log(2p-1)\ge p\log(2p-1)$。在 $p\equiv1\bmod3$ 情形，[行列式分母理想估计](2026-12-07-one-fractional-ideal-for-all-original-denominator-primes-in-the-determinant-cubic-field.md)的第二项因此被第一项吸收，$L\ll p^2\log^3(2p)Z$。其它所列情形由[旋转分母理想估计（1）、（2）](2026-12-07-the-original-rotation-cubic-at-arbitrary-denominators-and-its-actual-conductor.md)有 $R h_F\ll_K p\log^2(2p)$，$t\le h_F$、$R\gg1$，因而
$$
 L\ll_K p^2\log^3(2p)Z+
              p^{5/2}\log^4(2p)\sqrt Z
   \ll_K p^2\log^4(2p)\,Z .
$$
兩類均可使用最後的粗式。若 $L\le pZ$，R2065 (10) 的固定 $K$ 三維原比較直接給 $pZ\gg_K P^{4/3}$。若 $L>pZ$，全高度至多 $2L$，R2065 (8) 的二維原比較給 $L\gg_K P^2$（$\log P$ 可由 R1838 吸收）。於是 $pZ\gg_K P^2/(p\log^4(2p))\gg_K P^{4/3}$，最後一步用 $P\ge p^2$。全程沒有把兩個不同商域視作同一標幟。