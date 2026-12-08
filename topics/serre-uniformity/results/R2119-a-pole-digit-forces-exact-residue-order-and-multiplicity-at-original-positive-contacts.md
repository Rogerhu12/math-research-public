# A digit at the actual poles forces an exact prime and contact multiplicity at the two original elliptic invariants

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。冻结源 blob `3a4f0e20e59da3c30c040e75ca12764c3d456c53`；root、global、height 全文复核。附节4源 blob `beadc11a332a792d16498adc8b43cb93a39c5bf6`。原实际商域可以变化；同一原分母、同一普通类阶及原 $j,j-1728$ 的真实估值贯穿全部层数。


Let $E/\mathbf Q$ be non-CM and let $J=j(E)$ be nonintegral, with $0<J<1728$, $v_2J\ge4$ and $v_3J\ge3$. Let $P$ be any product of actual attained layers $p^{h_p}$ of nonsplit Cartan normalizers at distinct primes $p>37$, and let $k_p$ denote the actual quotient field at $p$. There is no common-field or CM-comparison hypothesis. Write $B=\operatorname{den}J>1$, $F=\mathbf Q(\sqrt{J(J-1728)})$ and $\chi_F$ for its quadratic character. In the notation of [the ordinary pole class](../results/R2119-one-ordinary-ideal-class-for-the-simultaneous-local-powers-at-all-original-poles.md), let $b\mid P$ be the order of the class of the signed original pole ideal. The stated $2,3$ conditions give $S=\varnothing$. The field $F$ is imaginary quadratic. Hence there is $u\in F$ of norm one, with

$$
 u+u^{-1}=t=2-J/432,\qquad u=z_0^{P/b},\quad N_{F/\mathbf Q}z_0=1 .

$$
The choice between $u$ and its conjugate has no effect. The existence of the actual Kummer powers at every pole, including split quotient places, is paid in the cited theorem. The construction uses the one class group attached to the original $J$.

Fix an original $p^h\parallel P$, set $d=h-v_p(b)$ and write

$$
 L_B=v_p(B^{p-1}-1).

$$
In particular $p\nmid B$ by the original potential-good coefficient condition. For each $1\le j\le d$ set

$$
 A_j=j-1+L_B-d.

$$
Let $T_p$ be the integral polynomial determined by $T_p(Z+Z^{-1})=Z^p+Z^{-p}$. Define $C_j$ from the same original rational invariant as follows:

$$
\begin{array}{c|c}
 p\nmid \operatorname{num}(J(J-1728))
       & C_j=j-1+v_p(T_p(t)-t)-d \\[2mm]
 v_p(J)>0\ \text{or}\ v_p(J-1728)>0
       & C_j=2(j-1)+v_p(J(J-1728))-2d .
\end{array}                                                           \tag{1}

$$
Here $p>37$ makes the two endpoint residues distinct. Each of $A_j,C_j$ is finite; in the first row $T_p(t)=t$ would make $u$ a root of unity, impossible since $J$ has a pole.

**Theorem.** For every $j=1,\ldots,d$, there is a prime $r>3$, $r\ne p$, unramified in $F$, and one of the two original positive contacts

$$
           w=v_r(J)>0 \qquad\text{or}\qquad w=v_r(J-1728)>0

$$
such that $w$ is even and

$$
 \boxed{\quad j\ \le\ v_p(r-\chi_F(r)),\qquad
            v_p(r-\chi_F(r))+v_p(w)\ \le\ \min(A_j,C_j).\quad}         \tag{2}

$$
If $A_j\ne C_j$, there are **two** such primes, one on each of the two stated sides, with the same bound in (2). All primes selected in this way for different indices or sides of this fixed $p$ are distinct. Different $p$ are tested on the same original $J,B,b$; no disjointness of their prime sets is asserted. The field $F$ and the signed integer $r-\chi_F(r)$ in (2) are those of the original pole construction, and $w$ is the full rational valuation of the original invariant at this prime.

The pole input in $A_j$ has a useful unconditional interpretation. For each genuine pole $q$ let $a_q=-v_qJ$. The original Tate restrictions give $p^h\mid a_q$ and $p^h\mid q-\chi_{k_p}(q)$. In particular

$$
 L_B\ \ge\ \min_{q\mid B}\big\{v_p(a_q)+v_p(q-\chi_{k_p}(q))\big\}
       \ \ge\ 2h,                                                       \tag{3}

$$
with equality in the first bound whenever the minimum is attained only once. This includes every one-pole denominator. Both predicates in that minimum are on the same original pole. There is no assumption that all poles attain it.

For example, take $h=1$ and suppose exactly one pole has both valuations on the right in (3) equal to one. Then either $p\mid b$, or some genuine prime $r$ of one of the two positive contacts satisfies

$$
             v_p(r-\chi_F(r))=1,\qquad p\nmid w,\qquad 2\mid w.        \tag{4}

$$
Indeed $d=1$ in the latter case, $L_B=2$, $A_1=1$. The necessary condition (4) holds at **both** positive contacts (at different primes) when $C_1>1$. This is decided by $v_p(T_p(t)-t)>2$ in the first row of (1), or by $v_p(J(J-1728))>3$ at an endpoint. Conversely, if neither of the two original positive-contact lists contains a prime with the combined properties (4), the entire $p$ is forced into the actual ordinary class order under the pole assumption. If $C_1>1$, absence on either one specified side already has this consequence. For a general $h$ one can test each possible $0\le d\le h$ by (1)–(2): every failed index rules out that value of $d$. If the unique minimum in (3) is $2h$, the upper bound $j-1+2h-d$ in (2) is valid at every retained layer, with no condition at the coefficient $p$.

## 1. The two integer factors and their exact rational contact valuations

For this $p$ use the norm-one element $z=z_0^{(P/b)/p^d}$, so that $u=z^{p^d}$. This choice strips away the other prime indices; a primitive contact prime below is allowed to be another coefficient prime of the original record. Write $z+z^{-1}=a/c$ in lowest terms with $c>0$. If $d=0$ there is no claimed contact at this $p$. In all cases $\operatorname{den}(T_{p^d}(a/c))=c^{p^d}$ since the polynomial is monic integral. Moreover $\operatorname{den}(2-J/432)=B$ since $v_2J\ge4,v_3J\ge3$ and $B$ is prime to six. Hence

$$
                         c^{p^d}=B .                                   \tag{5}

$$
For $n=p^j$ put $f=\varphi(n)/2$ and use the two integers

$$
  Q_1=c^f\Psi_{n}(a/c),\qquad Q_2=c^f\Psi_{2n}(a/c),

$$
where $\Psi_k$ is the monic minimal polynomial of $\zeta_k+\zeta_k^{-1}$, so that $Z^{\varphi(k)/2}\Psi_k(Z+Z^{-1})=\Phi_k(Z)$ for $k>2$. Neither vanishes and every divisor prime is prime to $c$. At a divisor prime $r\nmid 2p$, the element $z$ in a residue field of $F$ has exact order $n$ on the first side and $2n$ on the second, by the separability of $X^{2n}-1$. In either case the roots $z,z^{-1}$ are distinct. Thus the quadratic algebra is unramified there and

$$
                             n\mid r-\chi_F(r).

$$
No prime $2$ or $3$ can divide either integer: the reduction in characteristic two of $\Phi_{2n}$ is $\Phi_n$ with its order-$n$ roots, and both quadratic residue sizes at $2,3$ have multiplicative order at most eight. At such a place $z$ is a unit since $c$ is prime to $6$. In particular any divisor prime distinct from $p$ appears on only one side for one $j$.

At a prime $r\mid Q_1$ with $r\ne p$, $v_r(J)=2v_r(Q_1)$, and at $r\mid Q_2$ with $r\ne p$, $v_r(J-1728)=2v_r(Q_2)$. Indeed the exact orders and $r\nmid p^d$ show that $v(z^{p^d}-1)=v(\Phi_n(z))$ on the first side and $v(z^{p^d}+1)=v(\Phi_{2n}(z))$ on the second. These are rational valuations since $F$ is unramified there. Use $2-(u+u^{-1})=-(u-1)^2/u$ and $2+(u+u^{-1})=(u+1)^2/u$ and recall $r\nmid432c$. This proves the identities including the case $r\mid P$ with $r\ne p$. In particular these multiplicities count without assuming a simple primitive divisor.

In what follows let $\widetilde Q_i=Q_i/p^{v_p(Q_i)}$ and use the $p$-adic logarithm on units, zero on roots of unity. If $K_i=v_p(\log\widetilde Q_i)$ is finite, some prime divisor $r$ of $\widetilde Q_i$ satisfies

$$
   v_p(r-\chi_F(r))+v_p(v_r(Q_i))\ \le\ K_i.                          \tag{6}

$$
In fact $\log\widetilde Q_i=\sum_{r\mid\widetilde Q_i}v_r(Q_i)\log r$, even for a negative integer since $\log(-1)=0$. Each summand has valuation $v_p(v_r(Q_i))+v_p(r-\chi_F(r))$: here $r=\chi_F(r)\bmod p^j$, and the logarithm is an isometry on $1+p\mathbf Z_p$. Inequality (6) follows from the ultrametric inequality and forces at least one genuine prime rather than the unit $\pm1$. By the preceding valuation identities $v_p(v_r(Q_i))=v_p(w)$.

## 2. Digits away from the two endpoint residues

Work in one completion of $F$ at $p$ with $v(p)=1$; the same computations apply if the completion is $\mathbf Q_p$. In the first row of (1) the algebra of the trace roots is unramified and $z$ is an integral unit. Its reduction is different from $\pm1$, since $u=z^{p^d}$ has this property. Write $z=\xi\exp Z$ and $c=\gamma\exp C$ with $\xi,\gamma$ the Teichmüller units. The natural local orientations give $\xi^p=\xi^{\chi_F(p)}$ and $\gamma^{p-1}=1$. For $p\ge41$ the logarithm and exponential have their usual isometric valuations on the principal units under consideration. From (5),

$$
       v(C)=L_B-d.

$$
Since $u^{p-\chi_F(p)}$ reduces to $1$ and $u^p+u^{-p}-(u+u^{-1})=(u^p-u^{\chi_F(p)})(1-u^{-p-\chi_F(p)})$, the last factor is a unit, by $\bar u\ne\pm1$. It follows that

$$
       v(Z)=v_p(T_p(t)-t)-d.                                          \tag{7}

$$
Both quantities in these two formulas are at least one. Neither is infinite, since $B>1$ is rational and $u$ has a pole.

For clarity write $\sigma=+1$ for $Q_1$ and $\sigma=-1$ for $Q_2$. The exact two formulas are

$$
           Q_\sigma=(c/z)^f
              \frac{z^{p^j}-\sigma}{z^{p^{j-1}}-\sigma}.              \tag{8}

$$
None is divisible by $p$. For $X=\xi^{p^{j-1}}$, putting $C=Z=0$ in (8) gives a root of unity. Indeed $X^p=X$ or $X^{-1}$, and $(X^{-1}-\sigma)/(X-\sigma)=-\sigma/X$. The logarithm of this constant is zero. Expand each of the two unit factors of (8) to first order at its Teichmüller argument. After division by $p^{j-1}$ the linear terms in $\log Q_\sigma$ are

$$
 \frac{p-1}{2}C+
 \left(-\frac{p-1}{2}-\frac X{X-\sigma}
              +p\frac {X^p}{X^p-\sigma}\right) Z.                     \tag{9}

$$
All terms omitted in this division have valuation strictly greater than $v(Z)$. For instance with $v(y)\ge1$ and $X-\sigma$ a unit, the leading term of $\log((X\exp(y)-\sigma)/(X-\sigma))$ is $Xy/(X-\sigma)$ and the remaining terms have valuation greater than $v(y)$. Apply this with $y=p^{j-1}Z,p^j Z$. This also proves the asserted strict inequality after dividing.

The coefficient of $C$ is a unit. At $\sigma$ the coefficient of $Z$ modulo $p$ is $-(X+\sigma)/(2(X-\sigma))$, a unit, and these two coefficients for the two signs differ by a nonzero unit since $X^2\ne1$ and $p>2$. If $v(C)\ne v(Z)$, both logarithms in (9) have, before division, valuation exactly $j-1+\min(v(C),v(Z))=\min(A_j,C_j)$. If the two valuations agree, the difference of the two expressions loses its $C$ term and has exactly the valuation of $Z$, so at least one of the logarithms has the required valuation. Apply (6) to the indicated sides. In particular this calculation does not infer that two nonzero residues taken separately at different rational primes come from the same global orientation.

## 3. The coefficient at a true endpoint, including ramification of the trace-root field

Assume the second row of (1), set $t_0=v_p(J(J-1728))>0$ and let $\delta=+1$ at a positive $p$-contact of $J$ and $\delta=-1$ at a positive $p$-contact of $J-1728$. Then $u$ reduces to $\delta$, and so does $z$ because raising to $p^d$ is an automorphism on the residue group of order prime to $p$. The ramification index of our completion is at most two. Write $z=\delta\exp Z$. Here $v(Z)\ge1/2>1/(p-1)$, and $v(Z)=v(z-\delta)$. From the squares $2\mp(u+u^{-1})$ in §1 one obtains

$$
                  v(Z)=t_0/2-d>0.                                     \tag{10}

$$
Thus $t_0\ge2d+1$ without presuming that the trace-root algebra at $p$ is unramified.

With $x=p^{j-1}Z/2$, the logarithms of the two $p$-units $\widetilde Q_i$, in one order, are those of the following two expressions up to a sign:

$$
     c^f\frac{\sinh(px)}{p\sinh x},\qquad
     c^f\frac{\cosh(px)}{\cosh x}.                                    \tag{11}

$$
To see this directly, apply (8) and pull the exponential midpoint from the numerator and denominator. The factors $\exp(fZ)$ cancel against $z^{-f}$. The factor whose endpoint vanishes has precisely one factor $p$ by (10) and $v(\exp y-1)=v(y)$; the other is a unit. The signs have logarithm zero. Thus the explicit coefficient removed in (11) is exactly the rational $p$-factor and cannot provide any of the selected primes.

The two logarithms in (11) consist of $fC$ and a term with respective leading coefficients

$$
               \frac{p^2-1}{6}x^2,\qquad
               \frac{p^2-1}{2}x^2.                                    \tag{12}

$$
The remainder in each has valuation strictly greater than $2v(x)$. Indeed $\sinh(x)/x=1+x^2/6+\cdots$ and $\cosh(x)=1+x^2/2+\cdots$. For an even exponent $k\ge4$ the denominators divide $(k+1)!$, with $v_p((k+1)!)\le(k+1)/(p-1)<(k-2)/2$. Since $v(x)\ge1/2$, these terms are strictly deeper. The subsequent logarithm preserves the displayed quadratic term. The coefficient difference in (12) is a unit. We have

$$
 v(fC)=A_j,\qquad 2v(x)=2(j-1)+t_0-2d=C_j .

$$
If the two numbers differ, both logarithms have valuation exactly their minimum. If they agree, at least one has this valuation by their difference. Applying (6) completes the proof of (2) also at these special coefficients, without a residue-characteristic exception.

Finally, on the actual poles one has the rational identity $\log B=\sum_{q\mid B}a_q\log q$ in $\mathbf Q_p$. The original Tate congruence gives $q=\chi_{k_p}(q)\bmod p^h$, hence $v_p(\log q)=v_p(q-\chi_{k_p}(q))$. Since $(p-1)$ is a unit, $v_p(\log B)=L_B$. This proves (3), including its uniqueness assertion. The theorem does not assume a bound for the size of $F$ or that any selected prime has multiplicity one.



## 4. The same primes at composite indices with a deep coefficient unit

Keep all the hypotheses of the theorem above. Let $m=P/b>1$ and now take $p$ to be the largest prime divisor of $m$, with $p^d\parallel m$. Use the common element $z=z_0$ with $u=z^m$; here the trace denominator $c$ satisfies $c^m=B$. In particular $v_p(\log c)=L_B-d$. Put

$$
 U_p=\begin{cases}
   v_p(T_p(t)-t),&p\nmid\operatorname{num}(J(J-1728)),\\
   \tfrac12 v_p(J(J-1728)),&p\mid\operatorname{num}(J(J-1728)).
 \end{cases}

$$
Suppose that $U_p>L_B$. For each $s\mid m/p^d$ and $1\le j\le d$ there exist **two different original primes** $r$, one at a positive contact of $J$ and the other at a positive contact of $J-1728$, for which

$$
 2s p^j\mid r-\chi_F(r),\qquad
 v_p(r-\chi_F(r))+v_p(w)\le j-1+L_B-d,\qquad 2\mid w.                \tag{13}

$$
Here $w$ is the full valuation of the designated original contact. The $2d\,\tau(m/p^d)$ primes supplied by all sides and indices are pairwise distinct. Thus under the unique-pole minimum $L_B=2h$ one has the bound $j-1+2h-d$ in (13). When $h=d=1$ and $L_B=2<U_p$, every divisor $s\mid m/p$ gives both a numerator prime and a shifted prime divisible in the residue-order sense by $2sp$ **with exactly one factor $p$** in $r-\chi_F(r)$ and with $p\nmid w$. Choosing $s=m/p$ in particular imposes the whole $2m$ congruence and the exact multiplicity restriction at the very same two primes. If the coefficient unit fails the additional inequality, the earlier single-index conclusions still apply.

To prove this, choose a completion of $F$ at $p$ as before and write $z=\xi\exp Z$, where $\xi$ is the Teichmüller unit. Then $\xi^p=\xi$ or $\xi^{-1}$. Indeed this holds in the split or inert unramified cases by the norm-one condition; in a ramified quadratic completion conjugation is trivial on the residue field, so $\xi^2=1$. We have $v_p(Z)=U_p-d$. In the first row this is (7) applied to $u=z^m$; in the second, $\xi^m=\pm1$ is the endpoint sign and

$$
 v_p(u-\xi^m)=v_p(\exp(mZ)-1)=d+v_p(Z)=\tfrac12v_p(J(J-1728)).

$$
Thus $v_p(Z)>v_p(C)$, where $C=\log c$, in both cases. It is not necessary that $\xi=\pm1$ in order to use the endpoint hypothesis.

Let $t'=s$ for the numerator side or $t'=2s$ for the shifted side, and let $n'=t'p^j$. Evaluate

$$
 Q=c^{f}\Psi_{n'}(a/c)=(c/z)^f
          \frac{\Phi_{t'}(z^{p^j})}{\Phi_{t'}(z^{p^{j-1}})},\qquad
 f=p^{j-1}(p-1)\varphi(t')/2,\quad a/c=z+z^{-1}.                    \tag{14}

$$
The ratio follows from $p\nmid t'$ and applies also for $t'=1,2$. Every prime of $s$ is less than $p$; hence $p\nmid\varphi(t')$ and $v_p(f)=j-1$. Put $X=\xi^{p^{j-1}}$, $y=p^{j-1}Z$ and $\Phi=\Phi_{t'}$. Work temporarily in the unramified extension containing $\mu_{t'}$. As $p\nmid t'$, distinct $t'$-th roots have distinct residues. If $\Phi(X)\ne0$, it is a unit, and

$$
                 \Phi(X\exp y)/\Phi(X)=1+O(y).

$$
If $\Phi(X)=0$, it is a simple root and

$$
            \Phi(X\exp y)/(X\Phi'(X)y)=1+O(y).

$$
The notation means the difference is in $y\mathcal O$; factor the polynomial into its distinct linear factors. At a matching root use $(\exp y-1)/y=1+O(y)$, valid since $p\ge41$ and $v_p(y)\ge1/2$. The same estimates apply at $X^p$ and $py$. The root condition at $X$ and $X^p$ is the same. Consequently (14) has precisely one rational factor $p$ if $X$ is a root of $\Phi$, and none otherwise.

The quotient of the two constant terms in (14), after this possible $p$ is removed, is a root of unity. If $X^p=X$ the quotient equals one. If $X^p=X^{-1}$ use the reciprocity identity $\Phi(Y^{-1})=\varepsilon Y^{-\varphi(t')}\Phi(Y)$ with $\varepsilon=-1$ at $t'=1$ and $+1$ otherwise. At a nonroot the ratio is $\varepsilon X^{-\varphi(t')}$. At a root differentiate this identity at $X$ to obtain

$$
       \frac{X^{-1}\Phi'(X^{-1})}{X\Phi'(X)}
                           =-\varepsilon X^{-\varphi(t')}.

$$
The same assertion thus holds in the root case, with the required minus sign. These units and the Teichmüller factors of $(c/z)^f$ have logarithm zero. By the two estimates just proved,

$$
         \log\big(Q/p^{v_p(Q)}\big)=fC+O(p^{j-1}Z),
      \qquad v_p\!\left(\log\big(Q/p^{v_p(Q)}\big)\right)
                                   = j-1+L_B-d.                        \tag{15}

$$
Here the contribution $-fZ$ is in the indicated error, and the log on every displayed principal factor is valuation preserving. Strict dominance follows from $U_p>L_B$.

Every remaining divisor prime $r$ of $Q$ is prime to $c$ by monicity. A prime $r\mid 2s$, $r\ne p$, cannot divide $Q$: in characteristic $r$ every root of $\Phi_{n'}$ would have order $n'/r^{v_r(n')}$ if $r\mid n'$ and order $n'$ otherwise. Either order is divisible by $p^j$. In the quadratic residue algebra the norm-one element has order dividing $r-1$ or $r+1$; in the ramified case its reduction is $\pm1$. Since $r<p$ and $p-1$ is even and greater than two, no such prime is possible. The same argument gives $r>p$ for every remaining prime. It follows that $r\nmid m$, even if the original $P$ has a larger coefficient whose entire layer was lost to $b$. At every such $r$, $z$ has exact order $sp^j$ on the first side and $2sp^j$ on the second. These orders force $F$ to be unramified at $r$ and give (13)'s first divisibility, including the factor two on the odd-order side since $r$ is odd. They distinguish all sides and all indices. As $r\nmid m$, the exact order gives $w=2v_r(Q)$ by the same square identities as in §1, now for $u=z^m$. Applying the logarithmic sum (6) to (15) proves the other assertions. No primitive-prime multiplicity estimate is used.


## 核验：同一个素数与两种精度

root 独立计算普通剩余处两槽的 $Z$ 系数差为 $-2X/(X^2-1)$ 模 $p$，确为单位。两原精度不同则两槽均取最小赋值，相等则差消去分母项而保留至少一槽；不由一次抵消推出两槽都消失。端点处 $v(Z)\ge1/2$，剥去的系数素恰一次，$\sinh$ 与 $\cosh$ 的二次主项差 $(p^2-1)/3$ 是单位。正文阶乘估值对所有后项严格成立，故特殊剩余与二次域在 $p$ 分歧均已支付。每个输出素 $r\ne p$ 的真实接触重数为 $2v_r(Q_i)$，即便 $r$ 是另一原系数素仍成立；不误加另一层指标的 LTE 项。示例的逆向结论明确区分两侧皆缺与 $C_1>1$ 时任一侧缺。原类阶、原系数精度及接触支撑仍可同时增大，未从这些精确必要条件得到绝对异常素数界。

附节4对同一 $m=P/b$ 使用最大素因子 $p$，故 $p\nmid\varphi(2s)$；真正选出的素数均大于 $p$，从而不整除 $m$，接触重数没有额外指标的 LTE 项。端点剩余不强设 $z$ 的 Teichmüller 部分为 $\pm1$；倒数根处的导数比保留负号，且仅剥去精确的一次系数素 $p$。当 $U_p>L_B$ 时两侧的对数都由同一分母项严格主导，才推出所有复合指标的双侧结论。
