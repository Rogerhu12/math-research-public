# R2114 应用补充：同一原本原塔的 Runge 估计与全部立方相位

2026-12-07 UTC，Astra-serre-272e3495-20261206。root 完整独立核定；这是 [R2114](R2114-fourth-power-contact-growth-from-the-two-actual-two-division-fields.md) 的应用补充，不另改编号。

## 原对象、已付范围与边界

这里始终使用原负平方极点模型的同一对正互素根 \(u=x^{p^h},v=y^{p^h}\)，\(p>37,\ p\equiv2\pmod3\)，\(xy\) 素于 \(6p\)。每个除去唯一可能的 \(p\) 因子的本原商 \(B_{j,\sigma}\) 非立方，准确等价于该商含一个三活动素；这个素对 \(x/y\) 的准确阶是 \(p^j\) 或 \(2p^j\)，且升至原最高 \(u^2-v^2\) 不改其估值。本文不从取了 \(p^h\) 次根推出任何未经证明的模 \(p^h\) 表示同余。

本文证明三个可直接用于同一原输入的判据。第一，轴或有理对角附近的任意指定 \(s\) 个本原因子，可用同一个整辅助式检验；其两个整性条件在 \(\mathbf F_3^s\) 上的共同核 \(J\) 有 \(b=|J|>1\) 个元素时，实逼近的阈值指数可任取 \(b/(b-1)+\varepsilon\)。第二，无实逼近前提时，原坐标 \(V\) 的惰于 \(\mathbf Q(\sqrt{-3})\) 的素幂部分超过有效常数乘 \(H_0^{1/b+\varepsilon}\)，也迫至少一因子活动。第三，在所有指定因子均为立方的情况下，每个非平的实际立方剩余相位对都须在这个同一 \(V\) 中出现，并分别占有 \(H_0^{2/b\pm\varepsilon}\) 量级的素幂部分。

这些结论包括所有指定层、原 \(p\)-同余的两个符号、任意正互素端点和任多素支撑，不需类群消失。特殊的立方端点另有正文式 (1) 和 (3) 的直接数值门。匹配对角的任意两个不活动因子有 \(b=3\)，故原 \(x-ey\) 中非平相位支撑必须达到 \(H_0^{2/3\pm\varepsilon}\)。这是实际原整数的条件，不是任选 Chebotarev 素的存在结论。

完整证明如下。其辅助式只需有限有理线性代数；非零性由不同分圆零点的 Kummer 字符独立性给出，不假设某一指定 Padé 行列式非零。对辅助式在有理点恰为零的可能性，取全部 Kummer 共轭的范数并逐一用有理根定理处理。首层系数的界也在末节显式支付，包含可能有理零的阈值。

**尚未支付的量词。** 常数依赖实际 \(P=p^h\) 与所选层。首 \(p\) 两号的阈值虽有 \(\log H_{\rm threshold}=O_\varepsilon(p\log p)\)，另一个同量级的高度上界不能自行产生矛盾。所有相位均满足必要大小的原参数、一般高度区间和任意大的相容活动支撑仍在原题量词内。本文没有给全部非 CM 曲线的绝对异常素界，也没有构造异常反例族。

## 完整证明

以下保留同一符号以便逐式核算。符号对角的整数和范数论证中，任何涉及坐标大小的界都读作 \(|W|\)；原 \(H_0\) 始终是原来两个正端点的最大值。若取负对角，则 \(|V|=x+y\ge H_0\)，在末节全实界的“大 \(|V|\)”分支直接适用，不需要假设负的 \(W\) 为正。

Let \(p>37\) be prime, \(p\equiv2\pmod3\), and let \(X,Y\) be distinct positive coprime integers prime to \(6p\). In the original negative-square-pole family one takes \(X=x^{p^{j-1}},Y=y^{p^{j-1}}\) for any \(1\le j\le h\), where \(u=x^{p^h},v=y^{p^h}\). Write
\[
 H_+(X,Y)=\frac{X^p-Y^p}{X-Y},\qquad
 H_-(X,Y)=\frac{X^p+Y^p}{X+Y}.
\]
Let \(e_\pm=v_p(H_\pm)\) and \(B_\pm=H_\pm/p^{e_\pm}\). The valuation is one on the sign where \(X\equiv\pm Y\bmod p\), if any, and zero on the other sign. Each \(B_\pm\) is a positive integer prime to \(6pXY\). In particular it fails to be a cube precisely when it has a prime divisor of valuation nonzero modulo three. Such a divisor is an actual active prime of this primitive layer: \(X/(\pm Y)\) has order \(p\) in its residue field, and \(x/(\pm y)\) has order \(p^j\). Here and below the sign on \(Y\) agrees with the definition of \(H_\pm\).

Suppose first that \(X\equiv Y\bmod p\) and put \(\Delta=X-Y\), \(k=(p-2)/3\), \(D_k=3^{k+v_3(k!)}\).

1. If \(Y>1\) is a cube and
   \[
   Y^{2/3}>4D_k(8p|\Delta|)^{k+1},
   \tag{1}
   \]
   each of \(B_+, B_-\) has an active prime.

2. For arbitrary \(Y\), if
   \[
   Y>(100p)^{7p}|\Delta|^{p},
   \tag{2}
   \]
   at least one of \(B_+, B_-\) has an active prime.

There is also a one-sided conclusion near the rational axis. Suppose \(X>Y\), \(X\) is a cube, and
\[
 X^{2/3}>4D_k(8Y)^{k+1}.
 \tag{3}
\]
Every sign with \(e_\pm=0\) has an active prime. Interchanging the endpoints gives the other axis. These conditions make no class-number or single-prime-support assumption. The numerical constants provide upper bounds for the errors in the proof and have not been optimized.

## The diagonal with a cubic endpoint

Set \(D_+(T)=H_+(1+T,1)/p\) and \(D_-(T)=H_-(1+T,1)\), so both have constant term one. On \(|T|\le1/(8p)\), \(D_+\) is the average of \(1,(1+T),\ldots,(1+T)^{p-1}\), whence \(|D_+-1|\le e^{1/8}-1<1/4\). For the other sign use
\[
 D_-(T)=\frac{(1+T)^p+1}{2+T},\qquad
 |D_--1|\le\frac{e^{1/8}-1+1/(8p)}{2-1/(8p)}<1/4.
\]
Their analytic cube roots with constant term one have absolute value less than two throughout the disk. If \(T_\pm\) denotes the Taylor polynomial of the corresponding cube root through order \(k\), the coefficient bound from Cauchy's formula and summation of a geometric series give
\[
 |D_\pm(t)^{1/3}-T_\pm(t)|\le4(8p|t|)^{k+1}
 \quad (|t|\le1/(16p)).
\]
Hypothesis (1), \(|\Delta|\ge1\) and \(k\ge13\) imply \(Y>16p|\Delta|\). Thus \(t=\Delta/Y\) is in the stated range.

The coefficients of \(D_-\) are integral. The sole possible denominator in \(D_+\) is the coefficient of degree \(p-1\). Indeed the lower coefficients are \(\binom{p}{a+1}/p\) for \(0\le a<p-1\). Consequently every coefficient of \(T_\pm\) has denominator dividing \(D_k\). To verify this, use the binomial expansion of \((1+(D_\pm-1))^{1/3}\). For \(j\le k\) the denominator of \(\binom{1/3}{j}\) divides \(3^{j+v_3(j!)}\): away from 3 this is a binomial coefficient with argument in \(\mathbf Z_\ell\), and at 3 the numerators \(1-3i\) are units.

If \(B_\pm\) were a cube, its positive cube root would be \(Y^{k+1/3}D_\pm(t)^{1/3}\). The truncation \(Y^{k+1/3}T_\pm(t)\) lies in \(D_k^{-1}\mathbf Z\), since \(Y^{1/3}\) is integral. Their difference has absolute value at most \(4(8p|\Delta|)^{k+1}Y^{-2/3}<D_k^{-1}\). They must coincide. But \(p^{e_\pm}D_k^3(D_\pm-T_\pm^3)\in\mathbf Z[T]\) has degree \(p-1>3k\) and leading coefficient exactly \(D_k^3\). The reduced denominator \(Y\) of its proposed root \(t=\Delta/Y\) would divide \(D_k^3\). This contradicts \(Y>1\) and \(3\nmid Y\).

## Two factors with arbitrary endpoints

Put \(d=p-1\), \(G(T)=D_+(T)^2D_-(T)\), and let \(T_d\) be the Taylor polynomial of the analytic cube root \(G^{1/3}\) through degree \(d\). The preceding disks give \(|G^{1/3}|<2\). Set \(D=p^d3^{d+v_3(d!)}\le(6p)^d\). The coefficients of \(T_d\) have denominators dividing \(D\): equivalently multiply the expansions of \(D_+^{2/3}\) and \(D_-^{1/3}\); terms of total binomial order at most \(d\) have 3-part bounded by \(3^{d+v_3(d!)}\), and all other denominators divide \(p^d\). Also \(p^2G\) has integral coefficients.

If both normalized factors were cubes then
\[
 Y^dG(\Delta/Y)^{1/3}=(B_+^2B_-)^{1/3}\in\mathbf Z.
\]
The rational \(Y^dT_d(\Delta/Y)\) lies in \(D^{-1}\mathbf Z\) for every integral \(Y\). As \(Y>16p|\Delta|\) by (2), the absolute difference is at most \(4(8p|\Delta|)^{d+1}/Y<D^{-1}\). Equality is impossible. Indeed \(p^2D^3(G-T_d^3)\) is integral; if \(a_d\) is the coefficient of \(T^d\) in \(T_d\), its coefficient of \(T^{3d}\) is \(D^3(1-p^2a_d^3)\). This is nonzero because \(p^{-2}\) is not a rational cube. By the preceding Cauchy estimate \(|a_d|\le2(8p)^d\), and the absolute value of that leading coefficient is bounded by
\[
 (6p)^{3d}\big(1+8p^2(8p)^{3d}\big)<(100p)^{7p}<Y.
\]
The rational-root theorem therefore rules out \(\Delta/Y\).

## Near the rational axis

Use \(D_\pm(T)=H_\pm(1,T)\), with constant and leading coefficients one and integral coefficients throughout. On \(|T|\le1/8\) their difference from one has absolute value at most \(\sum_{i\ge1}8^{-i}=1/7\). Apply the first proof with \(t=Y/X\), Cauchy radius \(1/8\), Taylor degree \(k\), and the same \(D_k\). Inequality (3) implies \(X>16Y\) and gives an error smaller than \(D_k^{-1}\) after multiplying by \(X^{k+1/3}\). Exact equality would make \(Y/X\) a root of an integral polynomial of degree \(p-1\) with leading coefficient \(D_k^3\), contrary to \(X>1\) and \(3\nmid X\). When \(e_\pm=0\), the integer being tested is exactly the original normalized primitive factor.

## Simultaneous layers and stronger height exponents

The preceding table gives simple explicit estimates at one layer. A single auxiliary polynomial can use several primitive factors and does substantially better for large pairs. This part includes arbitrary coprime endpoints, both signs of the original \(p\)-adic congruence, and all specified layers of one pair.

Return to \(u=x^{P},v=y^{P}, P=p^h\), with \(x,y>0\) coprime, distinct and prime to \(6p\). Number the \(2h\) factors by \(i=(j,\sigma)\), where \(1\le j\le h,\ \sigma=\pm1\). Put
\[
 H_i(x,y)=\sum_{a=0}^{p-1}x^{p^{j-1}a}(\sigma y^{p^{j-1}})^{p-1-a},
 \qquad d_i=(p-1)p^{j-1},\qquad e_i=v_p H_i(x,y).
\]
We use two coordinate choices. At the axis let \(W=x,V=y,T=V/W\), and put \(D_i(T)=H_i(1,T),\delta_i=0\). At the positive diagonal let \(W=y,V=x-y,T=V/W\), put \(\delta_i=1\) for the plus sign and 0 for the minus sign, and put \(D_i(T)=p^{-\delta_i}H_i(1+T,1)\). In either choice \(D_i(0)=1\) and
\[
 W^{d_i}D_i(V/W)=p^{e_i-\delta_i}B_i,\qquad B_i=H_i(x,y)/p^{e_i}.
 \tag{4}
\]
For the symmetric axis interchange \(x\) and \(y\). In both coordinates \(\gcd(V,W)=1\) and \(V\ne0\).

Fix a set \(I\) of \(s\) distinct indices. Take the rank \(r\le2\) over \(\mathbf F_3\) of the two rows \((d_i)_{i\in I}\) and \((e_i-\delta_i)_{i\in I}\). Put \(b=3^{s-r}\). For any \(\alpha>1+1/(b-1)\), provided \(b>1\), an effectively computable constant \(C(P,I,\alpha)\) has the following property:
\[
 W>C(P,I,\alpha)|V|^\alpha
 \quad\Longrightarrow\quad\text{at least one of these original \(s\) factors has an active prime.}
 \tag{5}
\]
The constant requires polynomial arithmetic over \(\mathbf Q\) and elementary integer linear algebra. Its construction follows below. In particular, for any \(\eta>0\), let \(s\) satisfy \(3^{s-2}>1+1/\eta\). Taking the maximum of the constants over the finitely many choices of \(I\) and the two \(p\)-adic signs gives, when \(2h\ge s\),
\[
 W>C(P,\eta)|V|^{1+\eta}
 \quad\Longrightarrow\quad
 \text{at least \(2h-s+1\) distinct active primes in the \(2h\) original factors.}
 \tag{6}
\]
For three specified indices, every exponent \(3/2+\epsilon\) in (5) suffices. On the positive diagonal with \(x\equiv y\bmod p\), one has \(e_i=\delta_i\) throughout, so two specified indices already suffice for \(3/2+\epsilon\). This strengthens (2) across the full tower without requiring either input to be a cube. The dependence of \(C\) on \(P\) matters.

### Construction of the approximant

Let \(J\subset\mathbf F_3^I\) be the common kernel of the two rows and take representatives \(a_i\in\{0,1,2\}\) of each \(a\in J\). Write
\[
 k_a=\frac13\sum a_i d_i\in\mathbf Z_{\ge0},\qquad
 u_a=\frac13\sum a_i(e_i-\delta_i)\in\mathbf Z,\qquad
 f_a(T)=\prod D_i(T)^{a_i/3},
\]
using the analytic branches equal to one at zero. Here \(|u_a|\le s\), \(|J|=b\). The finite zero sets of the \(D_i\) in characteristic zero are disjoint, and each zero is simple. In axis coordinates their roots are the primitive roots of orders \(p^j\) or \(2p^j\). In diagonal coordinates they are the translates by \(-1\) of those roots. Thus the classes of the \(D_i\) are independent modulo cubes even over \(\overline{\mathbf Q}(T)\), by valuation at any root of a chosen \(D_i\). The \(f_a\) have distinct characters of the resulting Kummer group and are linearly independent over \(\overline{\mathbf Q}(T)\).

Choose an integer \(L\ge\max k_a\). Put
\[
 \nu=\sum_{a\in J}(L-k_a+1)-1.
\]
Choose \(L\) large enough that \(\nu>L\) and \(\nu/(\nu-L)\le\alpha\). This is possible since the ratio tends to \(b/(b-1)\). There exist integer polynomials \(A_a(T)\), not all zero, with \(\deg A_a\le L-k_a\), for which
\[
 U(T)=\sum_{a\in J}A_a(T)f_a(T)=O(T^\nu).
\]
Indeed there are \(\nu+1\) unknown coefficients and \(\nu\) homogeneous rational equations obtained from the Taylor series. Choose any nonzero vector in their rational nullspace and clear its denominators. The established independence makes \(U\) a nonzero algebraic function. Let \(H\ge1\) be the maximum absolute coefficient of the chosen polynomials. This gives an exact finite algorithm; no nonvanishing of a prescribed Padé determinant is needed.

On the complex disk of radius \(1/(8P)\), \(|D_i-1|<1/4\). At the axis this follows by summing the geometric tail. On the diagonal the plus polynomial is the average of \((1+T)^{a p^{j-1}}\), each within \(e^{1/8}-1\) of one. For the minus polynomial use \(((1+T)^{p^j}+1)/((1+T)^{p^{j-1}}+1)\), whose difference from one has absolute value at most \(2(e^{1/8}-1)/(2-(e^{1/8}-1))<1/4\). Consequently \(|f_a|\le2^s\). Write \(C_1=2^{s+1}b(L+1)H(8P)^\nu\). Cauchy's coefficient estimate gives \(|U(t)|\le C_1 |t|^\nu\) for \(|t|\le1/(16P)\). The real branches here are all positive near zero.

If all \(B_i\) were cubes, (4) would make each \(p^sW^{k_a}f_a(V/W)\) an integer. Hence \(p^sW^LU(V/W)\) would be an integer as well. It has absolute value less than one when \(W^{\nu-L}>p^s C_1|V|^\nu\).

To rule out equality to zero, form the product
\[
 N(T)=\prod_{\chi\in\operatorname{Hom}(J,\mu_3)}
       \ \sum_{a\in J} A_a(T)\chi(a) f_a(T).
\]
All the individual factors are nonzero by independence. The product is invariant under the full geometric Kummer group, since its action on the characters of \(J\) is by translation. Conjugating the coefficients \(\mu_3\) permutes the factors, whereas the selected formal \(f_a\) have rational Taylor coefficients. Hence \(N\in\mathbf Q(T)\), and integrality of each \(f_a\) over \(\mathbf Q[T]\) gives \(N\in\mathbf Q[T]\). Equivalently the product can be multiplied formally with the relations \((D_i^{1/3})^3=D_i\). Clear rational content to get a nonzero primitive integer polynomial and let \(H_N\) be the absolute value of its leading coefficient. If \(U(V/W)=0\) and this polynomial is nonconstant, the rational-root theorem gives \(W\le H_N\); for a nonzero constant there is no root.

One may now take
\[
 C(P,I,\alpha)=1+\max\{16P,H_N,(p^sC_1)^{1/(\nu-L)}\}.
\]
The two rows and thus this construction involve only the original residues \(x/y\bmod p\), through the pattern of the \(e_i\). Taking a maximum over the three possible patterns removes even that dependence. Finally the prime witnesses coming from distinct indices are different: away from \(2p\) the order of \(x/y\) is exactly \(p^j\) or \(2p^j\) according to the sign. This proves (5) and (6).


## Simultaneous divisibility at the inert part of an original integer

The same integer approximant also detects pairs in the middle of the real interval. For a nonzero integer \(n\), put
\[
 I(n)=3^{v_3(n)}\prod_{\ell\equiv2\bmod3}\ell^{v_\ell(n)}
\]
and let \(H_0=\max(x,y)\). For the signed diagonal one may interchange \(y\) and \(-y\), changing the labels of the two towers by the same sign. With \(s,r,b\) as above and any \(\beta>1/b\), there is an effectively computable constant \(C'(P,I,\beta)\) such that
\[
 I(V)> C'(P,I,\beta)H_0^\beta
 \quad\Longrightarrow\quad
 \text{some \(B_i\), \(i\in I\), has a prime of valuation prime to three.} \tag{7}
\]
Here and below “prime to three” includes valuations congruent to either one or two. Formula (7) imposes no real approximation condition on \(V/W\). The symbol \(I\) indexing a set of factors and the function \(I(n)\) are distinguished by their arguments.

Keep \(b>1\) and take \(L\) large enough that \(L/\nu<\beta\). Suppose all the designated \(B_i\) are cubes. For every \(a\) fix the real algebraic expression \(f_a(V/W)\) by taking *real* cube roots of the rational values of the normalized factors. These real values are rational: the equality \(W^{3k_a}f_a(V/W)^3=p^{3u_a}\prod B_i^{a_i}\) gives their actual rational cube roots, with their signs. Thus
\[
 Z=p^sW^L\sum A_a(V/W)f_a(V/W)\in{\bf Z}.
\]
Its absolute value is bounded by \(C_2H_0^L\) with a constant depending only on the chosen construction. Indeed the homogeneous forms \(W^{d_i}D_i(V/W)\) have absolute value at most \(pH_0^{d_i}\), and \(|V|\le2H_0\). One can take \(C_2=p^{2s}b(L+1)H\,2^L\). Take the primitive polynomial used for \(H_N\) in the preceding paragraph, and remove its largest power of \(T\). If \(Z=0\), its rational root \(V/W\ne0\) has numerator and denominator bounded in absolute value by the larger of the absolute constant and leading coefficients. This bounds \(H_0\le |V|+|W|\) effectively and covers signed coordinates as well.

Now let \(\ell\mid V\) be \(2\bmod3\) with \(\ell\ne p\). At this prime the coefficients of every \(D_i\) are integral and its constant term is one. The binomial series of exponent \(a_i/3\in{\bf Z}_\ell\) is integral and converges after substitution at all \(T\in\ell{\bf Z}_\ell\). Its value is the unique indicated cube root in \({\bf Q}_\ell\), since this field contains no nontrivial cube root of unity. Consequently the Taylor polynomial cancellations of orders \(0,\ldots,\nu-1\) hold at the given rational point to at least \(\nu v_\ell(V)\) in the integer \(Z\). The argument includes \(\ell=2\). At the original \(p\equiv2\bmod3\), substitution \(T=pT'\) puts the normalized diagonal factors in \({\bf Z}_p[T']\) with constant one. For \(v_p(V)\ge2\) it gives \(v_p(Z)\ge \nu(v_p(V)-1)\). At the axis the coefficients were already \(p\)-integral. At 3 the coefficient of the \(j\)-th term in the binomial expansion of exponent \(a_i/3\) has valuation at least \(-j-v_3(j!)\ge-3j/2\). Substituting \(T=9T'\) into \(D_i\) gives integral coefficient series for its fractional powers, convergent also at any \(T'\in3{\bf Z}_3\). Since \(\mu_3({\bf Q}_3)=1\), the same rational branch is recovered and \(v_3(Z)\ge\nu(v_3(V)-2)\) whenever \(v_3(V)\ge3\). For smaller valuations at 3 or \(p\), integrality suffices. Thus a nonzero \(Z\) satisfies
\[
 \big(I(V)/(9p)\big)^\nu\le |Z|\le C_2H_0^L.
\]
The finite height bound for \(Z=0\) and these inequalities give an explicit choice of \(C'\).

For instance choose the diagonal with sign \(e\) satisfying \(x\equiv e y\bmod p\); the original Tate input supplies such a sign. At this center \(e_i=\delta_i\) in the relabelled pair, and two distinct factors have \(b=3\). If \(I(x-ey)>C'(P,\epsilon)H_0^{1/3+\epsilon}\), at most one of the full \(2h\) factors can be inactive. At either axis, three arbitrary indices always have \(b\ge3\). The analogous inequality for \(I(x)\) or \(I(y)\) implies that at most two of the \(2h\) factors are inactive when \(2h\ge3\). These statements control valuations of actual primitive factors of the given pair. They do not bound \(P\) unconditionally.


## Every cubic residue label at the original primes

The preceding integer can also be used in all its Eisenstein conjugates. This gives a condition on the prime divisors of the actual \(V\) for *every* real ratio, with a bound that is effective in the indicated original parameters. Suppose all \(s\) designated factors are inactive and \(b=|J|>1\). Fix any \(\epsilon>0\). Unless \(H_0\) is effectively bounded in \(P,I,\epsilon\), there must be at least
\[
                 (b-1)/2
\]
distinct primes \(\ell\equiv1\bmod3\) dividing \(V\). Moreover they occur in prescribed classes. For every unordered pair of nontrivial inverse characters \(\{\chi,\chi^{-1}\}\) of \(J\), the product \(B_{\{\chi,\chi^{-1}\}}\) of the full prime powers with that label satisfies
\[
 H_0^{\,2/b-\epsilon} < B_{\{\chi,\chi^{-1}\}} < H_0^{\,2/b+\epsilon}. \tag{8}
\]
Taking \(\epsilon<2/b\) gives the count.

Here is the label and its proof. Write \(g_a\in\mathbf Q\) for the real value \(f_a(V/W)\) above. For a prime \(\ell\equiv1\bmod3\) dividing \(V\), the functions \(f_a\) admit integral formal branches at this prime with value one at zero. Denote their values at \(V/W\) by \(h_a\). The ratio \(g_a/h_a\) is a cube root of unity. As \(a\) varies in \(J\), the ratios give a character: reduction of the sum of two representative exponent vectors modulo three introduces the same integral power of \(D_i(V/W)\) on both sides. Choosing the other identification \(\mu_3\subset\mathbf Q_\ell\) with the complex cube roots inverts this character. Group the full powers \(\ell^{v_\ell(V)}\) according to the unordered inverse pair. Denote by \(B_*\) the product over the nontrivial pairs and by \(B_0=|V|/B_*\) the remaining prime-power product. All inert primes and 3 are included in \(B_0\).

For \(\chi\in\operatorname{Hom}(J,\mu_3)\), put
\[
 Z_\chi=p^sW^L\sum A_a(V/W)\chi(a)g_a\in\mathbf Z[\zeta_3].
\]
If any is zero, the same nonzero norm polynomial used above vanishes at \(V/W\). Removing the power of \(T\) and applying the rational-root theorem bounds \(H_0\). Otherwise, for each nontrivial pair \(c=\{\chi,\chi^{-1}\}\) a prime with label \(c\) has one place above it in \(\mathbf Z[\zeta_3]\) where the summands of \(Z_\chi\) realize exactly the integral branches \(h_a\). There \(v_\ell(Z_\chi)\ge\nu v_\ell(V)\). The other place contributes a nonnegative valuation. Consequently
\[
 B_c^\nu\le |Z_\chi\overline{Z_\chi}|\le C_2^2H_0^{2L}.
\]
The integral branches for the trivial character also give \(B_0^\nu\le(9p)^\nu |Z_1|\), by the preceding proof at \(3,p\). At the real place there is a single bound
\[
 |Z_1|\le C_3 H_0^{L-\nu}|V|^\nu.
\]
If \(|V|\ge H_0/(40P)\) the elementary \(C_2 H_0^L\) bound gives this with \(C_3\ge C_2(40P)^\nu\). Otherwise \(W\ge H_0-|V|>H_0/2\) in both coordinate systems, and \(|V/W|<1/(16P)\). The real Taylor estimate gives the assertion with \(C_3\ge p^s C_1 2^{\nu-L}\). Thus
\[
 B_*\ge (9p)^{-1} C_3^{-1/\nu}H_0^{\,1-L/\nu}.
\]
There are \((b-1)/2\) nontrivial pairs. For any one pair, divide this last lower bound by the upper bounds of the other \((b-3)/2\) pairs. Its resulting exponent is \(1-(b-2)L/\nu\), and its upper exponent is \(2L/\nu\). Both tend to \(2/b\) as \(L\) increases. Choosing \(L\) with strict margins and absorbing all displayed computable constants gives (8).

In particular, at the sign \(e\) for which \(x\equiv ey\bmod p\), two inactive factors from anywhere in the original tower would require a nontrivial cubic residue label at some divisor of \(x-ey\), with total labelled part of size \(H_0^{2/3\pm\epsilon}\). At either axis any three inactive factors force this type of split-prime condition on the chosen coordinate \(x\) or \(y\), independently. Counting split primes gives an effective test even when their sizes are unrestricted. The constant depends on \(P\); the result by itself gives no absolute bound on the exceptional prime.


### Coefficient height for the first two signs

For \(I=\{(1,+),(1,-)\}\) on the matched diagonal, the exceptional height threshold in (8) can be chosen with \(\log H_{\rm threshold}=O_\epsilon(p\log p)\) with computable implied constant. The possible rational zero of the norm accounts for the largest term in this bound.

For example take \(\rho=\min(1/10,\epsilon/8)\), \(L=\lceil4p/\rho\rceil\), \(M=3(L+1)-2(p-1)\), and now impose only \(\nu=M-\lceil\rho L\rceil\) initial Taylor equations. The monomials are indexed by \((0,0),(1,2),(2,1)\). The latter two have \(k_a=p-1\). Thus \(2L/\nu\) and \(1-L/\nu\) have strict margins inside the desired exponent interval; one can shrink \(\rho\) further for any stated tolerance. All the preceding arguments require only these Taylor cancellations and the nonzero \(U\).

One may clear the first \(\nu\) coefficient rows by
\[
 D_*=3^{2\nu}p^{\lfloor\nu/(p-1)\rfloor}.
\]
At \(p\) the coefficient of \(T^j\) in the matched polynomial \( ((1+T)^p-1)/(pT)\) is integral for \(0\le j<p-1\). Only the top coefficient has denominator \(p\). The other polynomial is integral. In the binomial expansion, a denominator \(p^k\) therefore requires degree at least \(k(p-1)\); generalized binomial coefficients with exponent \(a_i/3\) are \(p\)-integral. At 3 the earlier valuation bound applies to the product, and every other prime has integral Taylor coefficients. The Cauchy disk in the first layer has radius \(1/(8p)\), giving an absolute bound \(A=8D_*(8p)^\nu\) for each cleared integer matrix coefficient. There is a nonzero integral solution with
\[
 H_A\le 2+\left\lceil(2MA+1)^{\nu/(M-\nu)}\right\rceil .
\]
Indeed a sufficiently large integer box has more columns of possible input vectors than distinct integral outputs of its \(\nu\) equations; subtract two inputs with the same output. With \(H=H_A\) in the preceding bounds this gives \(\log H_A=O_\epsilon(p\log p)\).

The three-factor norm polynomial has rational denominator dividing \(p^2\): on multiplying out, terms surviving the Kummer character average have integral exponents of each \(D_i\), each at most two. On \(|T|=1\), both normalized polynomials have absolute value at most \(2^p\). Hence the first and last nonzero coefficients of its primitive integral multiple are bounded by
\[
 C_N=p^2[3(L+1)H_A 2^p]^3 .
\]
In particular \(Z_\chi=0\) implies \(H_0\le 2C_N\). In the nonzero case the logs of the multiplicative constants in (8) before absorbing the exponent margins are \(O_\epsilon(\log p)\), since they contain the relevant powers of \(C_2^{1/\nu}\) and \(C_3^{1/\nu}\). These estimates prove the stated effective threshold. A separate upper bound of order \(p\log p\) for \(\log H_0\) does not by itself exclude any inputs without a comparison of its constants to the applicable inequalities here.


## 根复核与源记录

原完整输入为 notes/2026-12-08-runge-estimates-for-the-two-primitive-factors-at-a-rational-diagonal.md，提交 ab63eef95807e635ad02b6fc3e3d59af7eba3784，blob c232e570d1f5891e21b7777cc184212c0c9444d4，22,974 字符 / 22,979 字节。root 全文读完并独核：两个整性行、每个真分圆零点、无指定行列式假设的线性代数、全部 \(\mathbf Q\) 有理零、\(3,p,2\) 的收敛和分母损失、同一原点的全部 split 剩余标签、复共轭成对与首 \(p\) 系数高度。这里的初等泰勒、范数和有理根论证均在本页写全；没有引入数值扫原 \(p\) 或外部未审定理。
