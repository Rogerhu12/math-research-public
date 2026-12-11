# Strict simultaneous support bounds on both orientations and on every first escaping dyadic layer

Let $E/\mathbf Q$ be non-CM with discriminant class $[-3]$. Let $P>1$ be a product of attained powers of distinct original nonsplit-normalizer primes $p>37$ with rotation field $M=\mathbf Q(\sqrt{-3})$. Use a single actual rational companion $A$ of invariant zero, with $E[P]\simeq A[P]$. In the notation of [the two orientations](R2119-separate-lower-bounds-for-the-two-oriented-cubic-supports-of-one-actual-eisenstein-comparison.md), make a simultaneous quadratic twist and set
$$
  J=1728-3u^2,\quad u=m/N,\quad (m,N)=1,\quad N>0,\quad
  E:y^2=x^3+(J/16)x-uJ/96,\quad A:y^2=x^3+C .
$$
Write
$$
 U=(u-24)/(u+24),\qquad T=\operatorname{sf}(N),\qquad
 \Omega_r=C U^r,\quad R_r=\prod_{q\ge5,\ 3\nmid v_q\Omega_r}q
                         \quad (r=\pm1),\qquad
 R_*=\prod_{q\ge5,\ v_qJ>0,\ 3\nmid v_qJ}q .
$$
Here $\operatorname{sf}$ denotes the positive squarefree kernel. Also put
$$
                  T_b=\prod_{q\ge5,\ v_qJ<0,\ v_2(-v_qJ)=b}q .
$$
In particular $T_1=T$, by the coprimality with six and $-v_qJ=2v_qN$ at the poles.

**Theorem.** There exists an absolute $\delta>0$ with the following properties.

1. If $N$ is nonsquare then for every $r$ with $\Omega_r$ a noncube,
$$
                        R_r T\gg P^{4+\delta}.                          \tag{1}
$$
If the two-division modules differ, then in particular
$$
                        R_*T^2\gg P^{8+2\delta}.                        \tag{2}
$$
2. Suppose the two-division modules are isomorphic with image $S_3$. Take any $b\ge1$ such that all pole orders are divisible by $2^b$, $T_b>1$, and $E[2^b]\simeq A[2^b]$. Then
$$
                       R_* T_b\gg (2^bP)^{4+\delta}.                    \tag{3}
$$
The implied constant and saving are uniform in $b$. The same holds for $b=1$, $T_1=1$ in the extra signed case of [the two moving supports theorem](R2119-a-fourth-power-bound-for-two-moving-supports-at-the-same-eisenstein-companion.md), with oriented squareclass $[-1]$.
3. In the setup of (8) of [the rank-dependent distance theorem](R2119-rank-dependent-distance-for-every-subspace-of-the-actual-eisenstein-cubic-differences.md), take $N$ nonsquare and the product $P_{\rm mat}$ of individually matched powers, allowing different companions. For some absolute $\epsilon_0>0$ one has
$$
       P_{\rm mat}\ll (R_*T)^{1/4-\epsilon_0}\,R_*^{1/(4e^{2/3})}.        \tag{4}
$$
When the normalized companions coincide, the last factor can be omitted.

All implied constants are absolute. These strict savings are existence statements. The estimates with an arbitrarily small loss in the cited papers retain their effective content.

## Proof

Use [the simultaneous prime theorem](R2119-a-strict-half-power-simultaneous-prime-for-arbitrary-coprime-cubic-and-quadratic-conductors.md) with saving $0<c<1/2$. For (1), the two-orientations calculation proves $R_+R_-=R_*$, $(R_*,N)=1$ and the existence of a unique sign $\sigma$ with $[C/J]_2=[\sigma N(-3)^i]_2$ for some $i\in\{0,1\}$. Over $M$ take the cubic Kummer character of $\Omega_r$ and the norm pullback of the quadratic character of $-r\sigma T$. Both are nontrivial by the noncube hypothesis and $T>1$ prime to six. Their rational conductors away from six are $R_r,T$. The simultaneous prime theorem gives a split rational prime $q\nmid6R_rT$ with both values nontrivial and
$$
                          q\ll(20+R_rT)^{1/2-c}.
$$
The local test (5) and §§2–3 of the two-orientations calculation give $P^2\le16q$. In particular the test includes the contacts on the other support $R_{-r}$, so no additional prime deletion is made. Taking $\delta=2/(1/2-c)-4$ proves (1). A rational cube on either side would identify the two-division modules by their Cardano classes. Hence under the hypothesis of (2) both bounds apply and multiplication proves (2).

For (3) use §1 of the two moving supports theorem. Now the cubic character is either generator of the common binary field over $M$, whose rational Kummer class is $-1/U$ up to inversion. The quadratic character is the norm pullback of the sum of the three nilpotent coordinates of the first difference of the two framed representations, divided by $2^b$ before reduction. The conductor verification there gives exactly $R_*,T_b$ away from six. It proves nontriviality also in the extra signed case. At a simultaneous prime the binary action is a three-cycle. The scalar bit equals one, so the integral trace difference is $2^b$ modulo $2^{b+1}$ and is divisible by $P$. The prime cannot be a pole, since the cubic character is trivial at a pole. The coefficient primes are inert. We obtain from (4) there
$$
                         (2^b P)^2\le16q\ll(20+R_*T_b)^{1/2-c}.
$$
This proves (3), retaining the whole dyadic factor even if it exceeds any fixed power of $P$.

Finally [the normalized companion theorem](R2119-one-normalized-eisenstein-companion-for-all-matched-levels-at-a-wild-three.md) divides the individually matched powers into at most two groups. On the larger product use (3) with $b=1$, requiring only the common binary module. If there is a second group its product is $\ll_\eta R_*^{1/(4e^{2/3})+\eta}$ for every fixed $\eta>0$, by the last paragraph of the rank-dependent distance theorem. Taking $\eta=\tfrac12(1/4-1/(4+\delta))$ and using $R_*\le R_*T$ gives (4) with $\epsilon_0=\eta$.
