# R2118 补充：一个固定辅助素与所有原Cartan深度的乘积

**状态：已证明。** 下述所有常数有效；原非CM曲线、全部异常素、二次商域、任意深度及所有极点均可同时变化。这里的界依赖实际支撑，尚非绝对 Serre 界。

来源ce4707b4329b53f666bfe3f9167a66e5d39414ce/blob3c1ebb4ace0389da62f1adf2d33ff8e8db4abbb8。root 已全文核读、直接读TZ刊本定理1.1及定义(1-3)/(1-6)，并重核同类深度正式页的全部证明。末§6给一枚已精确认证的辅助素和可用绝对指数。


For a non-CM elliptic curve $E/\mathbf Q$, put $J=j(E)$. At the positive contacts let
$$
 U=\prod_{\substack{q\ge5,\ v_qJ>0\\3\nmid v_qJ}}q,\qquad
 R=\prod_{\substack{q\ge5,\ v_q(J-1728)>0\\2\nmid v_q(J-1728)}}q,\qquad S=UR.
$$
For a prime $\ell$ let
$$
             T_\ell=\prod_{\substack{q:\,v_qJ<0\\ \ell\nmid v_qJ}}q.
$$
Let $P(E)=\prod_{p>37}p^{h_p}$ over the actual exceptional primes, with $h_p$ the maximal original nonsplit Cartan normalizer depth, and $K_p$ its original quadratic quotient. Only containment in the normalizer is used. Empty products are one.

**Theorem.** There is a fixed prime $\ell_0>37$, independent of every elliptic curve and of every exceptional prime, and effective absolute constants $c,C$ such that
$$
                          P(E)\ \le\ c(6S T_{\ell_0})^C.              \tag{1}
$$
One may take any fixed $\ell_0>163$ which splits in the nine imaginary quadratic fields of ordinary class number one. In particular, if every pole order is a multiple of this one fixed integer $\ell_0$, the entire product of the original Cartan powers is bounded by a fixed power of $6UR$, even when either or both positive contact supports are empty. All primes of $S$, the auxiliary prime itself if exceptional, and integral $J$ are included. Pole primes of arbitrarily large size and number make no contribution when their orders are multiples of $\ell_0$.

More generally fix *any* prime $\ell>37$. If it is exceptional, remove the primes $p$ having $K_p=K_\ell$; otherwise remove none. Then
$$
          \prod_{\substack{p>37\ {\rm exceptional}\\
                      K_p\ne K_\ell\text{ if }\ell\text{ is exceptional}}}
                   p^{h_p}\ \ll_\ell (6S T_\ell)^{C_\ell},         \tag{2}
$$
with effective constants depending only on $\ell$. The size of the compositum of the $K_p$ does not occur in this exponent. When the omitted field has class number greater than one, the removed product also satisfies a polynomial bound in $6R$.

## 1. The auxiliary torsion and its ramification

If there is no exceptional prime the assertions hold directly. Otherwise the original Tate criterion puts every pole outside $2,3$ and outside every exceptional representation prime. For each $q\ge5$ of potentially good reduction, tame inertia is cyclic of order $e_q=12/\gcd(12,v_q\Delta_{\min})$, with $3\mid e_q$ precisely when $q\mid U$ and $4\mid e_q$ precisely when $q\mid R$. Thus outside $6S$ inertia at a potentially good prime is scalar, of order dividing two. Choose one global quadratic twist $E_0$ which has good reduction at all these primes and multiplicative reduction at every pole. It is enough to multiply together the odd primes where a ramified quadratic twist is required. Twisting does not change any original Cartan depth or quotient: it multiplies matrices by scalars.

Every $K_p$ is unramified at $p$, which is inert, by [R5](R5-quadratic-self-twist-and-inertness.md). At an original pole the residual projective inertia is trivial. At a potentially good prime $q\ge5$, $q\ne p$, outside $R$, projective inertia of order one or three cannot map nontrivially to the quadratic quotient. Consequently
$$
                      |\operatorname{disc}K_p|\mid24R.              \tag{3}
$$
For this divisibility use the fundamental-discriminant formula, allowing exponent three at $2$ and at most one at each odd ramified prime.

Set $W=\mathbf Q(E_0[\ell])$ and $n=[W:\mathbf Q]\le|\mathrm{GL}_2(\mathbf F_\ell)|$. At a multiplicative place $q\ne\ell$, inertia on $E_0[\ell]$ is trivial if $\ell\mid v_qJ$: the order of the Tate unipotent is read from $-v_qJ$, and the splitting character of a multiplicative curve is unramified. It follows that $W$ is unramified away from the primes of $6\ell S T_\ell$. Moreover
$$
                |\operatorname{disc}W|
                      \ \le\ n^n\operatorname{rad}(6\ell S T_\ell)^n.   \tag{4}
$$
Indeed in a finite local extension with ramification index $e$ the different exponent is at most $e-1+e\,v_q(e)$ over its maximal unramified subextension. In the Galois extension $W/\mathbf Q$, $e\mid n$. Summation with residue degrees gives $v_q(\operatorname{disc}W)\le n(1+v_q(n))$ at a ramified $q$. There is no factor for the other pole primes in (4).

## 2. Which sign can fail the trace test

For a quadratic field $K_p$, call an element $\gamma$ of the absolute Galois group a witness for its sign if $\chi_{K_p}(\gamma)=-1$ and $\operatorname{tr}\bar\rho_{E_0,\ell}(\gamma)\ne0$. If $\ell$ is surjective, every $K_p$ has witnesses. When its quadratic character is independent of $W$, take the identity matrix and negative quadratic sign. Otherwise the character of $\mathrm{GL}_2(\mathbf F_\ell)$ is the quadratic determinant: its commutator subgroup is $\mathrm{SL}_2(\mathbf F_\ell)$. The matrix $\operatorname{diag}(a,1)$ with $a$ nonsquare different from $-1$ is a witness.

If $\ell$ is exceptional, let $H^+$ be the preimage in $G_\mathbf Q$ of its rotation subgroup, so $H^+=G_{K_\ell}$. The projective rotation order $d$ satisfies $d\ge(\ell+1)/3>2$; it is in fact greater than four. To recall the local estimate, in a fundamental-character orientation the exponent $B$ of the inertial Cartan character has $B\equiv1\bmod(\ell-1)$ by the determinant, and $12B\equiv12$ or $12\ell\bmod(\ell^2-1)$ by R21. Thus $\gcd(B,\ell+1)$ divides $12$ and is odd. The projective rotation on inertia has order at least $(\ell+1)/3$. This calculation allows proper subgroups of the normalizer. If $K_p\ne K_\ell$, $\chi_{K_p}$ is nontrivial on $H^+$, and its negative coset there projects to at least $d/2$ distinct projective rotations. At most one projective rotation has zero trace: on $\mathbf F_{\ell^2}$ multiplication by a trace-zero unit has ratio of eigenvalues $-1$, the unique projective element of order two. Hence $K_p$ has a witness. For $K_\ell$ itself the trace on the negative coset always vanishes.

Both tests concern a single fixed finite group. In any finite Galois quotient carrying both $W$ and $K_p$, the proportion of witnesses for every field under consideration is at least
$$
                         \delta_\ell=(2|\mathrm{GL}_2(\mathbf F_\ell)|)^{-1}.
                                                                    \tag{5}
$$
Indeed the joint quotient for just these two representations has order at most $2|\mathrm{GL}_2(\mathbf F_\ell)|$, and at least one point in it is a witness.

## 3. Uniform prime bound with all the signs present

Take $m=24\ell S T_\ell$ and $V=W\mathbf Q(\zeta_m)$, $G=\operatorname{Gal}(V/\mathbf Q)$. By (3) the quadratic signs of *all* the original exceptional primes factor through this same group. Every prime dividing $6\ell S T_\ell$ ramifies in the cyclotomic factor: the odd prime divisors occur to exponent at least one and $8\mid m$. Fix any $\sigma\in G$. The natural map $G\to\operatorname{Gal}(W/\mathbf Q)\times\operatorname{Gal}(\mathbf Q(\zeta_m)/\mathbf Q)$ is injective, so $\operatorname{Gal}(V/W)$ is central. Thus
$$
 H=\langle \sigma,\operatorname{Gal}(V/W)\rangle
$$
is abelian. Its fixed field is $F=W^{\langle\sigma|_W\rangle}$, a subfield of $W$ of degree at most $n$. In particular $W/F$ is cyclic.

Every character of $H$ is a product of restrictions of a character of $\operatorname{Gal}(W/F)$ and a Dirichlet character modulo $m$. Indeed $H$ embeds in the product of that cyclic group and $\operatorname{Gal}(\mathbf Q(\zeta_m)/\mathbf Q)$, and every character of a subgroup of a finite abelian group extends to the whole group (or extend successively by choosing a root of the value on a power of a generator). The conductor–discriminant formula for $W/F$ bounds the norm of the finite conductor of the first factor by $|\operatorname{disc}W|$. For the second character local reciprocity gives pullback by the norm $F_v^\times\to\mathbf Q_q^\times$. It is trivial on elements congruent to $1\bmod m\mathcal O_{F_v}$: their norms are $1\bmod m\mathbf Z_q$, by the integral determinant formula for the norm. Thus its conductor norm is at most $m^{[F:\mathbf Q]}$. In particular the maximum conductor norm $\mathcal Q$ of the characters of $H$ is at most $|\operatorname{disc}W|\,m^n$, and $|\operatorname{disc}F|\le|\operatorname{disc}W|$.

Use Thorner–Zaman, *An explicit bound for the least prime ideal in the Chebotarev density theorem*, Algebra Number Theory **11** (2017), 1135–1197, Theorem 1.1, pp. 1136–1137, applied to $V/\mathbf Q$, the conjugacy class of $\sigma$ and the subgroup $H$. Their definition (1-3) takes the minimum norm of an unramified prime with the specified Frobenius and requires that norm to be a rational prime. Their (1-6) takes the maximum finite conductor norm over the characters of $H$. The theorem gives a rational prime $r$ with Frobenius conjugate to $\sigma$ satisfying
$$
 r\ll |\operatorname{disc}F|^{694}\mathcal Q^{521}
       +|\operatorname{disc}F|^{232}\mathcal Q^{367}
                         [F:\mathbf Q]^{290[F:\mathbf Q]}
 \ \ll_\ell (6S T_\ell)^{c_\ell}.                                 \tag{6}
$$
Their footnote 1 makes the implied constant effective. The base of the Galois extension to which the theorem is applied is $\mathbf Q$; $F$ enters only on the right of (6). This avoids replacing $n$ by $[V:\mathbf Q]$, which could grow with the cyclotomic modulus. [Publisher's text, Theorem 1.1 and definitions (1-3), (1-6)](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf#page=3).

## 4. One rational trace and all the selected depths

Apply (6) whenever $\operatorname{tr}\bar\rho_{E_0,\ell}(\sigma)\ne0$. The resulting $r$ avoids $6\ell S T_\ell$. If $E_0$ is good at $r$, let $t_r=a_r(E_0)$. If $r$ is a pole, let $t_r=\epsilon_r(r+1)$, with $\epsilon_r$ the split multiplicative sign. In the latter case $\ell\mid -v_rJ$, so this is precisely the trace modulo $\ell$ of the unramified auxiliary residual representation. In both cases
$$
                      0<|t_r|\le r+1,\qquad \ell\nmid t_r .
$$
The prime $r$ cannot itself be an original exceptional prime. Indeed an original exceptional prime is potentially good and therefore is not a pole. If it equals $r$, the curve $E_0$ is actually good there since $r\nmid6S$; its good reduction is supersingular by the original nonsplit inertia criterion. The Hasse bound at $r>37$ then forces $a_r=0$. This contradicts $\ell\nmid t_r$.

For each original $p$ such that $\chi_{K_p}(\sigma)=-1$, the matrix of any Frobenius at $r$ belongs to the exterior coset of the nonsplit normalizer modulo $p^{h_p}$. The exterior matrix is multiplication by a unit followed by the nontrivial quadratic automorphism and has trace zero, also over $\mathbf Z/p^{h_p}$. The actual characteristic-zero trace is the same integer $t_r$: at a multiplicative place an arbitrary Frobenius lift is triangular with the signed diagonal eigenvalues $r,1$. Therefore the product of all the selected $p^{h_p}$ divides $t_r$. For every such $\sigma$ this gives a bound $O_\ell(\log(6S T_\ell))$ for the sum of the selected $h_p\log p$ by (6).

Average this inequality over $G$, assigning zero when the auxiliary trace is zero. Interchange the finite sum over primes with the average and apply (5). The result is (2), with the factor $\delta_\ell^{-1}$ absorbed in the effective exponent. This counts the weights for the same original curve and the same simultaneous family of depths.

## 5. Paying for the possible self-twist and comparing the supports

Choose $\ell_0$ once and for all congruent to $1$ modulo $8\cdot3\cdot7\cdot11\cdot19\cdot43\cdot67\cdot163$ and greater than $163$; existence follows from Dirichlet and the first such prime is effectively findable. The class-number-one theorem lists exactly the fields of discriminants $-3,-4,-7,-8,-11,-19,-43,-67,-163$. All split at $\ell_0$. If $\ell_0$ is exceptional then $K_{\ell_0}$ is inert there, so its ordinary class number exceeds one. The effective [same-class prime bound, R2118, (C)–(D)](R2118-effective-same-class-primes-and-all-original-Cartan-depths.md) applied to this single field gives
$$
   \prod_{\{p:\ K_p=K_{\ell_0}\}}p^{h_p}\ll
      |\operatorname{disc}K_{\ell_0}|^{24}
               (\log(2|\operatorname{disc}K_{\ell_0}|))^{144}
          \ll(6R)^{C_0}
$$
for an effective absolute $C_0$, using (3). This proves (1) including the auxiliary prime if it is exceptional. The enhanced exponents $k_p$ in that same result are at most $2h_p$, so (1) also gives a bound of the stated polynomial shape for their product, by squaring.

[R1837](R1837-original-Rankin-separation-and-all-Cartan-depth-product.md) gives the sharper exponent $1/2+\epsilon$ for $P(E)$ in terms of the support containing **every** pole as well as $U,R$. Here every pole whose order is a multiple of $\ell_0$ is deleted from the right of (1). In particular a hypothetical sequence with unbounded $P(E)$ must have unbounded $UR T_{\ell_0}$, even if all its retained pole orders and quadratic quotient fields vary. This is independent of integral level lowering or any individual Mordell rank test. The estimate retains a growing right side when the two positive supports or the auxiliary shallow pole support grow.

## 6. 一枚明确的辅助素、绝对指数及根的范围核定

无需为每条曲线重选辅助素。可以固定
$$
 M_0=8\cdot3\cdot7\cdot11\cdot19\cdot43\cdot67\cdot163
       =16\,488\,700\,536,\qquad
 \ell_0=2M_0+1=32\,977\,401\,073.
$$
root 实际执行了下面的完整试除证书。$\lfloor\sqrt{\ell_0}\rfloor=181596$，所有运算中的整数及平方均小于 $2^{53}$，JavaScript整数值精确；检查2、3以及每个 $6t\pm1$ 足以穷尽可能的素因子。结果为 $\ell_0$ 素；作为额外检查，$M_0+1$ 被17整除。这个有限计算只认证一个固定辅助素，不扫描原异常素。

```javascript
const M0 = 8*3*7*11*19*43*67*163;
const ell0 = 2*M0 + 1;
function factor(n) {
  if (n%2 === 0) return 2;
  if (n%3 === 0) return 3;
  for (let d=5; d*d<=n; d+=6) {
    if (n%d === 0) return d;
    if (n%(d+2) === 0) return d+2;
  }
  return 0;
}
if (M0 !== 16488700536 || ell0 !== 32977401073 ||
    factor(M0+1) !== 17 || factor(ell0) !== 0)
  throw Error("fixed auxiliary certificate failed");

```


因为 $\ell_0\equiv1\bmod M_0$，二次互反律直接给它在§5的九个域中全部分裂。使用的分类正是虚二次**域**的普通类数一分类，不是所有非极大整环的类数表；[类数一定理的研究文献与重新证明](https://www.cambridge.org/core/journals/mathematika/article/abs/class-number-one-from-analytic-rank-two/EE7CDCE27FFF74B35757C11A11165B68)列出相同九个域。异常素在自己的二次商域中惰性，故若 $\ell_0$ 异常，唯一未被自身迹检测的 $K_{\ell_0}$ 必有普通类数大于一。

还可把(1)中的一个绝对指数写出来。令
$$
 n_0=|\mathrm{GL}_2(\mathbf F_{\ell_0})|
     =(\ell_0^2-1)(\ell_0^2-\ell_0),\qquad B=6URT_{\ell_0}.
$$
§1给 $D_W\ll_{\ell_0}B^{n_0}$，§3给 $\mathcal Q\ll_{\ell_0}B^{2n_0}$。在已引用的TZ不等式中，两项的 $B$ 指数分别不超过 $1736n_0$ 与 $966n_0$，而 $[F:\mathbf Q]^{290[F:\mathbf Q]}$ 只进入固定常数。因此所有真有理检测素统一满足 $r\ll_{\ell_0} B^{1736n_0}$。§2的每个受测符号占比至少 $1/(2n_0)$，§4平均后得到
$$
 \prod_{\substack{p>37\ {\rm exceptional}\\K_p\ne K_{\ell_0}
                   \text{ if }\ell_0\text{ exceptional}}}p^{h_p}
       \ll_{\ell_0} B^{3472n_0^2}.
$$
若有未受测域，已正式的[同类积界(C)–(D)](R2118-effective-same-class-primes-and-all-original-Cartan-depths.md)给
$$
 \prod_{K_p=K_{\ell_0}}p^{h_p}
 \ll D^{24}\log(2D)^{144}
 \ll B^{168},\qquad D\mid24R.
$$
于是一个可用的绝对有效指数为
$$
                    C=3472n_0^2+168.
$$
固定 $\ell_0$ 后所有前因子也绝对且有效。此巨大指数只为把存在量词完全明确；本结论不声称该数值适合实际计算。若只关心某个固定辅助素所覆盖的其它域，(2)本身仍可用较小的该素作相同计算。

三处接合均使用原对象：

1. 检测素可能是真极点；只要其阶被 $\ell_0$ 整除，辅助剩余表示在那里无歧，而原所有选中的Frobenius迹仍是同一个 $\pm(r+1)$，故整除式不丢深度。
2. 检测素不能等于任何原异常素；因它在 $6UR$ 外好约化，若异常便超奇异且整数迹零，与辅助非零迹冲突。这不是事先把全部原p放入模数。
3. 二次字符数目任大时，只有带辅助表示的一个有限商的正比例用于平均；不把整个二次合成域的次数塞入Chebotarev指数。$H$ 的固定域在 $W$ 内，才给统一的常数。

本条与[两正接触的观察Hecke界](R2118-the-two-positive-contact-supports-and-one-observed-Hecke-loss.md)独立。它不要求 $U,R>1$，不要求任一Mordell靶零秩，也不使用整层下降；代价是仍保留实际 $T_{\ell_0}$。若所有原极点阶都被这一固定 $\ell_0$ 整除，则该因子确实为一，得到对单接触及空接触也有效的 $P(E)\ll(6UR)^C$。任大 $URT_{\ell_0}$ 尚未被约束，绝对完成量词保持开放。
