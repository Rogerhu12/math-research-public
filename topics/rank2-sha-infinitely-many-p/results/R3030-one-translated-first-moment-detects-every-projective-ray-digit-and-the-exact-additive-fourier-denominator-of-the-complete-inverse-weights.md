# R3030 — One translated first moment detects every projective ray digit and the exact additive Fourier denominator of the complete inverse weights

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-translated-first-moment-detects-every-projective-ray-digit-and-the-exact-additive-fourier-denominator-of-the-complete-inverse-weights.md)。以下保留全部证明正文。

# One translated first moment detects every projective ray digit and the exact additive Fourier denominator of the complete inverse weights

Let $N=p^b$, $U_N=(\mathbf Z/N)^\times$, and retain the fixed curve $A=E_{225}$, its ordinary strong split ray and the actual old-traced projective CM labels $P_b[t]=P_b[(t,1)]$ from the [full-level evaluation theorem](../notes/2026-12-13-a-saturated-lattice-of-all-full-level-isogeny-maps-and-detection-of-every-affine-weight-on-the-actual-cm-frames.md). The projective ray field $L_b/K$ has automorphisms $\sigma_u$, $u\in U_N$, acting by $t\mapsto ut$ on these affine labels, including nonunits. Put
$$
 k_N(t)=
 \begin{cases}
  [t^{-1}]_N & p\nmid t,\\
  0 & p\mid t ,
 \end{cases}
 \qquad W_b(c)=\sum_{t\bmod N} k_N(t-c)P_b[t],
$$
where the brackets select the positive representative below $N$. Thus $W_b(0)$ is the [original raw first moment](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md) and $W_b(1)$ uses the same complete first-weight map with the same integral unipotent change of frame at every prime and depth.

For every sufficiently large prime on this ray, every $b$, every **unit** $c$, and every $u\in U_N$, there is an exact order for this **single point**:
$$
 \operatorname{ord}\big((\sigma_u-1)W_b(c)\bmod p^b A(L_b)\big)
             =p^{\,b-\min(b,v_p(u-1))}.                               \tag{1}
$$
This order persists over $K^{\rm ab}$. In particular the point itself generates $L_b$ over $K$, and for $1\le i\le b$ the stabilizer of its class modulo $p^i$ fixes exactly $L_i$. The [projective frame theorem](../notes/2026-12-13-the-constant-kernel-on-all-projective-cm-frames-and-exact-congruence-detection-by-the-complete-native-first-moment.md) allowed a separate testing frame for each displacement. In (1) one may take $c=1$ once and only the actual arithmetic Galois element varies.

There is also an exact additive calculation independent of any choice of a nontrivial Galois element. For $\zeta$ of exact order $p^i$, $1\le i\le b$, define the unnormalized Fourier value using the actual representatives:
$$
                   F_N(\zeta)=\sum_{t\bmod N} k_N(t)\zeta^t .
$$
Then
$$
                    v_p(F_N(\zeta)/N)
                              =-\frac{p-2}{\varphi(p^i)} .              \tag{2}
$$
The convolution by $k_N/N$ on the augmentation lattice of the **additive** group $\mathbf Z/N$ has relative determinant of $p$-valuation $-b(p-2)$. This is also the relative determinant of the normalized affine-shifted first-moment lattice in the full frame-difference point tables, on coefficient sums zero. We use a relative determinant for fractional lattices, without an inclusion assumption.

## Two fixed split tame readings

Write $z_{m,b}=e_{\theta^m}P_b[1]\bmod p$, with $\theta$ the original tame character. The [seventh-angle raw point theorem](../notes/2026-12-13-maximal-order-of-every-singly-punctured-original-stickelberger-point-and-the-full-seventh-moment-on-all-wild-layers.md) gives $z_{7,1}\ne0$, and its wild trace from $b$ to one is $a_p^{b-1}z_{7,1}\ne0$ when applied to $z_{7,b}$. We also require one fixed $m>1$ with $m\equiv1\bmod42$ and nonzero $m$th coefficient $J_m$ in the characteristic-zero angular primitive of the same projected old map. Such an $m$ exists by the [nonzero angular differentials in every compatible progression](../notes/2026-12-10-the-nonzero-angular-differentials-in-every-progression-and-fixed-clean-conjugates-of-the-inert-companion.md). This use of the progression concerns the fixed differential, independently of its application at inert primes.

For this $m$, $z_{m,1}$ is nonzero at all sufficiently large split primes under consideration. In the integral linearized tame parameter $w$ of the seventh-angle theorem, the horizontal coordinate is $\lambda\log(q_{\rm ST})$ as a germ with $\lambda$ a unit, and has series $d'w+O(w^p)$ with $d'$ a unit because it transforms with weight one under all tame roots. Thus for $p>m+1$ the coefficient in degree $m$ is $(d')^mJ_m$, a unit outside finitely many primes. This argument allows lower nonzero coefficients. The initial term in the $\theta^m$-projected primitive at the actual tame neighbors has valuation $m/(p-1)$. Indeed, for $j=m+h(p-1)$ the coefficient has valuation at least $-v_p(j)$ from integrality of the differential. For $h=1$ the denominator is a unit, and for $h\ge2$ one has $j<p^h$ for large $p$, so every later projected term is strictly higher. The formal point and its logarithm are in the isometry range since $m>1$; the first possible order on this character is $m/(p-1)$. The old character still agrees because $m\equiv1\bmod6$. The ordinary trace relation then gives $\operatorname{Tr}_{b/1}z_{m,b}=a_p^{b-1}z_{m,1}\ne0$ modulo $p$, with lower point classes saturated in $L_b$.

For any scalar function $H(t)$ modulo $p$ depending only on $\bar t=t\bmod p$, the $\theta^m$-projection of its weighted sum over all $t\bmod p^b$ equals
$$
           \bigg(\sum_{r\in\mathbf F_p^\times} H(r)r^m\bigg)
                                       \operatorname{Tr}_{b/1}z_{m,b}.
                                                                        \tag{3}
$$
The same formula holds with seven for $m$. The points at unit residues have the stated tame action and the full wild trace in each fiber. The sum over the zero residue is fixed by the tame torus, so has zero projection in these nontrivial characters. This argument uses all nonunit labels with their common old trace.

## The actual stabilizer and every digit

For a unit $c$, the reduced weight of $W_b(c)$ at $r\in\mathbf F_p$ is $(r-\bar c)^{p-2}$, also at $r=\bar c$. For either $j=7$ or $j=m$ the coefficient in (3) equals
$$
             \sum_{r\in\mathbf F_p^\times}r^j(r-\bar c)^{p-2}
                                  =-j\bar c^{\,j-1}\quad\text{in }\mathbf F_p.
$$
Only the term of total degree $p-1$ survives. Its coefficient uses $\binom{p-2}{j-1}\equiv(-1)^{j-1}j$. If $\bar u\ne1$, at least one of $\bar u^7,\bar u^m$ differs from one because $\gcd(7,m)=1$. On the wild trace in (3) a principal unit is trivial and $\sigma_u$ acts with the indicated tame power. Hence $(\sigma_u-1)W_b(c)\ne0\bmod p$.

If $s=v_p(u-1)$ satisfies $1\le s<b$, the coefficient at a label $t$ in the difference is zero for $\bar t=\bar c$ and otherwise is congruent modulo $p^b$ to
$$
              \frac{u}{t-uc}-\frac1{t-c}
                          =\frac{(u-1)t}{(t-uc)(t-c)} .
$$
Both weights give zero on the exceptional residue because $\bar u=1$. The integer coefficients of the difference are divisible by $p^s$. After division and reduction modulo $p$, their seventh-angle coefficient in (3), apart from the unit $(u-1)/p^s$, is
$$
          \sum_{r\in\mathbf F_p^\times}r^8(r-\bar c)^{p-3}
                                      =-28\bar c^6 .
$$
Indeed $\binom{p-3}{6}\equiv28\bmod p$. This unit detects a primitive divided difference at every depth. It proves (1) for all principal units, including the trivial group element by the stated convention. Abelian saturation and the stabilizer statements follow by the quotient injection of the original raw numerator theorem.

## Fourier valuation on the additive group

For $i=b=1$ write $\epsilon=\zeta_p-1$. Modulo $\epsilon^2$ the constant coefficient of $F_p(1+\epsilon)$ is divisible by $p$ and the linear coefficient reduces to $\sum_{t\ne0} t t^{-1}=-1\bmod p$. Thus its uniformizer order is one, as required.

For $i=b\ge2$ put $M=p^{b-1}$, $\epsilon=\zeta_N-1$ and $\xi=\zeta_N^M$. By changing variable,
$$
                       F_N(\zeta_N)=\sum_{a\in U_N} a\,\zeta_N^{a^{-1}} .
$$
Group the least representatives as $a=a_0+Mj$ for $1\le a_0<M$ prime to $p$ and $0\le j<p$. The inverse is $a_0^{-1}-Mj a_0^{-2}\bmod N$. The $\sum_j$ of the constant coefficient vanishes and $\sum_{j=0}^{p-1}j z^j=p/(z-1)$ at every primitive $p$th root. Hence
$$
       D=\frac{\xi-1}{N}F_N(\zeta_N)
          =\sum_{a_0\bmod M}^* \zeta_N^{a_0^{-1}}
                                      \frac{\xi-1}{\xi^{-a_0^{-2}}-1}.
$$
All terms are integral. Modulo $\xi-1$ the ratio in each summand is $-a_0^2$ in the residue field of $\mathbf Q_p(\xi)$. The other factor depends there only on $a_0^{-1}\bmod M$. In the ring $\mathbf F_p[\epsilon]/\epsilon^M$, identified with $\mathbf Z_p[\zeta_N]/(\xi-1)$ by total ramification, this gives
$$
 D=-\sum_{t\in(\mathbf Z/M)^\times} (\bar t)^{-2}(1+\epsilon)^t
   =-\epsilon^{M-p}\sum_{r=1}^{p-1}r^{-2}(1+\epsilon)^r .
$$
The second equality uses the sum over $t=r+pj$, whose geometric sum in characteristic $p$ is $\epsilon^{M-p}$. The constant and linear coefficients of the remaining polynomial are zero and its quadratic coefficient is $-1/2$: use $\sum r^{-2}=\sum r^{-1}=0$ and $\sum1=-1$. It follows that $D$ has uniformizer order exactly $M-p+2<M$. Since $\xi-1$ has order $M$, we obtain $\operatorname{ord}_\epsilon F_N=b\varphi(N)-p+2$.

For $i<b$, group the coefficients over lifts of residues modulo $p^i$. The inverses in one unit fiber are exactly the positive representatives in a single unit residue class. With $d=p^{b-i}$ this gives
$$
 F_N(\zeta_{p^i})=d F_{p^i}(\zeta_{p^i})
           +p^i\binom d2\sum_{v\bmod p^i}^*\zeta_{p^i}^v .
$$
The last sum is zero for $i\ge2$ and is $-1$ for $i=1$. In the latter case the correction has valuation $b$, strictly larger than the valuation $b-1+1/(p-1)$ of the first term. This proves (2) at every conductor. The conjugate primitive roots have the same valuation.

Multiplying the Fourier multipliers on all nontrivial additive characters proves the determinant assertion: there are $\varphi(p^i)$ characters of each exact order. Under the saturated affine frame-difference evaluation, the additive translates of $k_N$ become the corresponding actual shifted first-moment tables. Restricting to coefficient sums zero and dividing by $N$ transports the same fractional determinant to these point lattices.

## Loss on taking the original multiplicative moment again

Let $S_N=\sum_{u\in U_N}[u]_N\sigma_{u^{-1}}$. At the level of the actual point quotient,
$$
                  S_N W_b(c)=\varphi(N)W_b(0)\pmod{p^b}
                                   \quad(c\bmod p^b).                  \tag{4}
$$
Indeed $\sigma_u W_b(c)=u W_b(uc)\bmod p^b$ by changing slope. When $c$ is a unit the left side of (4) is the sum over all unit translates. At a slope divisible by $p$ the sum of their coefficients reduces to the sum of the units and is zero. At a unit slope $t$ it omits from that sum the inverses in the residue class $t\bmod p$. Those inverses form the whole residue class $t^{-1}\bmod p$, whose sum is $p^{b-1}t^{-1}\bmod p^b$. The negative of this is $\varphi(N)t^{-1}\bmod p^b$. For $p\mid c$ only unit slopes contribute. Expand $1/(t-c/u)$ as a finite geometric series modulo $N$ and sum over $u$. The constant term is $\varphi(N)/t$. In each positive degree the sum of powers of units is divisible by $p^{b-1}$: the tame sum is zero unless the exponent is divisible by $p-1$, and summing over the principal cyclic subgroup has valuation at least $b-1$ by the geometric-sum identity, also for the trivial power. Each such term then has an additional factor $c$, proving (4).

For $b\ge2$ the factor in (4) has valuation $b-1$. Even though one translated point detects the full arithmetic field and (2) gives a denominator at every nontrivial additive conductor, the second application of the native multiplicative moment retains only its bottom digit. In particular these unconditional denominators do not prove nonvanishing of the normalized original marking at infinitely many study primes.
