# R1468 — 同一固定有理级数对两类归约的原Hamilton对数检测

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-ordinary-hamilton-logarithm-from-a-second-endpoint-and-a-rational-frobenius-test-at-both-reduction-types.md)。以下保留全部证明正文。

# The ordinary Hamilton logarithm from a second endpoint and a rational Frobenius test at both reduction types

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and use the Hamilton algebra $K+bK$, $b^2=-2$. Take the spherical quaternionic vector $f$ of $E_{300}$ with the original full old toric character $\Omega$ for $E_{225},E_{400}$. Use the normalization $R(b^{\rm old})f=\bar f$ and a fixed integral scaling $f=a+\delta w$ from [the Hamilton shell products](../notes/2026-12-08-global-norm-one-products-for-every-depth-of-the-principal-hamilton-derivative.md). Its value at the root is zero. For $q=x+by$ in the primitive norm-$N$ shell with $(N,30)=1$ put $W(q)=w((q^{-1})^{\rm old})$. Include all $24$ generators per ideal. In the chart of [the rational Hecke source](../notes/2026-12-08-a-fixed-rational-hecke-source-for-the-hamilton-products-and-the-finite-euler-factors-of-their-split-divisors.md) write
$$
 qt=\frac{xt-2\bar y}{yt+\bar x},\qquad
 F_N(t)=\prod_{q\in\mathcal P(N)}(qt)^{W(q)},\qquad
 V_N=F_N(\infty),\quad U_N=V_N^2 .
$$
That source proves $\bar F_N=F_N^{-1}$, with conjugation on coefficients. Terms of zero weight are omitted.

Take a fixed totally real cyclic extension $L/\mathbf Q$ of odd degree $d>1$ and a totally positive integral primitive element $\tau$ of $L$. Put
$$
                  Y_N=\prod_{\sigma\in{\rm Gal}(L/\mathbf Q)}
                                      F_N(\sigma\tau)\in K^1.         \tag{1}
$$
All zeros and poles of the individual fractional factors are in $\mathbf P^1(K)$, so these evaluations are finite and nonzero. The product lies in $K$ since $K\cap L=\mathbf Q$, and conjugation inverts it. We first compute the ordinary split-prime projective moment from (1), and then the inert signed moment from the same sequence. A special case of the ordinary computation covers the specific second endpoint $F_N(\sqrt{-2})$ of the rational Hecke source.

Exclude the fixed bad primes, divisors of $d$ and of the discriminant of the minimal polynomial of $\tau$, and divisors of $N_{L/\mathbf Q}(\tau^2+2)$. We specify fixed additional exclusions for the rational series below.

## The two axial directions at an ordinary split prime

Take $p$ split in $K$ and not completely split in $L$. At the study place choose a generator $\lambda$ of the corresponding prime ideal of $K$; $z=\lambda/\bar\lambda$ has valuation one. Use the unit root $\alpha$ of $X^2-a_p(E_{300})X+p$ and put $\beta=p/\alpha$. The physical chart is the first column coordinate divided by the second. On a depth-$m$ projective ball whose vertex is $v$, the stabilized measure is
$$
 \eta_f(C_v)=\alpha^{-m}\big(\varphi_f(v)-\alpha^{-1}
                           \varphi_f({\rm par}(v))\big),\qquad m\ge1. \tag{2}
$$
The other adelic components are fixed. The adjacency equation gives compatibility on the $p$ children, and boundedness follows from the fixed integral class table and the unit root. This is the ordinary oriented-edge normalization of [the split distributions](../notes/2026-12-09-the-complete-split-ordinary-wild-distributions-of-the-two-rank-one-ternary-components.md). Use it also for $w$ and denote its integral against the test $\mathbf1_{\mathbf Z_p^\times}(t)\log_p(t)$ by $J_w$. All logarithms on the coefficient fields kill $p$ and the Teichmüller units.

Every axial vertex is a translate by a power of $\lambda$ or $\bar\lambda$. Its value is a scalar multiple of $\varphi_f(o)=0$ by rational invariance and the full old toric character. The conjugate and $w$ have the same zero values there. The unit-annulus mass vanishes: the sum on the whole first sphere uses the root equation, and its two removed axial values and the root are zero. The normalizer $b$ acts by $t\mapsto-2/t$ at the study prime, fixes the root, and is a spherical unit elsewhere outside the old places. Its old action therefore gives
$$
                         J_{\bar f}=-J_f,\qquad J_w=J_f/\delta .     \tag{3}
$$
The additive constant $\log_p(-2)$ multiplies the zero unit mass.

For $M$ prime to $30p$ put $S_m=\log_pY_{p^mM}$. For $m\ge1$ write $C_m$ for its finite logarithmic sum restricted to generators whose image vertex $q_po$ has first direction in $\mathbf F_p^\times$, and $A_m^+,A_m^-$ for the complementary first directions toward $0,\infty$. We first use the weight $f$ in these three sums, before extracting $w$. In that case $S_m$ denotes the finite linear sum, not an exponentiation by the coefficients of $f$.

Let $\epsilon$ be the eigenvalue of $\lambda^{-1}$ on the full old toric line. The eigenvalue of $\bar\lambda^{-1}$ is $\epsilon^{-1}$. Then $s_p=\epsilon+\epsilon^{-1}$ is an integer, the same for both inverse characters. It is independent of the generator because the total old character on a global unit is trivial. Left multiplication of a generator by $\lambda$ multiplies its weight by $\epsilon$ and its slope by $z$. On a positive-length path it prepends the step toward zero provided there is no opposite first step. Indeed the image lattice in that direction lies inside $\lambda_p\mathcal O_p^2$ in the split matrix model. Dividing by $\lambda$ on the left keeps the generator integral, changes only the length at $p$, and preserves primitivity there precisely under the nonbacktracking condition. This gives a bijection of generators including all $24$ multiplicities. Prepending $\bar\lambda$ gives the other direction.

At a fixed $p$-vertex, summing weights alone over the remaining components and generators gives $24c(M)\varphi_f(v)$ by the other spherical Hecke operators, with the unnormalized cyclic eigenvalue $c(M)$. The total weight of each axial cap of any prescribed initial length is zero. Indeed the sum over all descendants to a given depth is a linear combination of the values at the initial vertex and its parent. The first refinement gives $a_p\varphi_f(v)-\varphi_f({\rm par}(v))$, and subsequent refinements subtract the $p$ backtracks. Both initial values are zero on the axial path. The root Hecke equation gives zero for the whole sphere as well. Thus the additive constants $\pm\log_p z$ from prepending an axial step have zero total coefficient. For $m\ge2$,
$$
 A_m^+=\epsilon(S_{m-1}-A_{m-1}^-),\qquad
 A_m^-=\epsilon^{-1}(S_{m-1}-A_{m-1}^+).
$$
Eliminating the caps using $S_j=C_j+A_j^++A_j^-$ gives for $m\ge3$
$$
 S_m-s_pS_{m-1}+S_{m-2}=C_m-C_{m-2}.                              \tag{4}
$$
The same derivation for $\bar f$ interchanges $\epsilon,\epsilon^{-1}$. Thus (4) holds for $w$ and the actual logarithm of (1). This keeps the phases of both eigenweights on a ray where the two old eigenvalues can be nontrivial.

For any sufficiently large split $p$ inert in $\mathbf Q(\sqrt{-2})$, equations (4)–(7) also hold with $S_m=\log_pF_{p^mM}(\sqrt{-2})$ and $d=1$. That endpoint lies in $K^1$ by the Hurwitz symmetry in the rational Hecke source. Its reduction is a nonrational input at $p$, as required by the precision proof below. No condition of full dyadic ray triviality is imposed for this particular quadratic endpoint.

## Precision on the unit annulus

For a depth-$m$ unit-direction vertex choose a unit $t_v$ lifting its slope modulo $p^m$. Every conjugate of $\tau$ reduces outside $\mathbf F_p$ since $L$ is Galois, $p$ does not split completely, and the minimal polynomial has separable reduction. The image lattice of $q_p$ reduces into the line $(t_v,1)$ modulo $p^m$. Both rows are primitive modulo $p$ on this unit direction, since $q_p$ is primitive and the image line has two nonzero entries. The denominator of $q(\sigma\tau)$ is consequently a unit. Thus $q(\sigma\tau)\equiv t_v\bmod p^m$, and their logarithms agree modulo $p^m$. This does not require the two individual columns to be primitive. Applying the weight count at the fixed vertex gives
$$
 C_m\equiv24d\,c(M)\sum_{v\,{\rm unit},\,|v|=m}
                      \varphi_w(v)\log_p t_v\pmod{p^m}.             \tag{5}
$$
In particular $C_1\in p\mathcal O$, since logarithms of units in these unramified extensions are in $p\mathcal O$. For $w$ the full sums of the conjugates descend to $\mathbf Q_p$.

Approximating the integral of the bounded measure (2) by the depth-$m$ values of the logarithm is accurate modulo $p^m$. For each unit parent at depth $m-1\ge1$ the sum of the $p$ logarithms of its child labels is $p\log_p t_{\rm par}\bmod p^m$. Indeed one may take the representatives $t_{\rm par}+jp^{m-1}$ for $0\le j<p$. The linear change has sum divisible by $p^m$ since $p\mid\sum j$, and each term of higher order in the logarithm is in $p^m$ at a sufficiently large odd $p$. Changing the child representatives further leaves the same congruence. The parent term in (2), including this factor $p$, now gives
$$
 C_m-\beta C_{m-1}\equiv24d\,c(M)\alpha^m J_w\pmod {p^m},
                        \qquad m\ge2.                               \tag{6}
$$
Set $Z_m=S_m-s_pS_{m-1}+S_{m-2}$. From (4) and (6),
$$
 \lim_{m\to\infty}\alpha^{-m}(Z_m-\beta Z_{m-1})
            =24d\,c(M)(1-\alpha^{-2})J_w .                           \tag{7}
$$
For $m\ge5$ the error is in $p^{m-2}$. The factor $1-\alpha^{-2}$ is nonzero since both Frobenius roots have complex absolute value $\sqrt p$. Taking $M=1$ reads the original Hamilton ordinary moment, with its unit root, old trace and table scale. If $J_w=0$, induction from $C_1\in p\mathcal O$ and (6) gives $C_m\in p^m$ for every $M$, hence $Z_m\in p^{m-2}$ for $m\ge3$. Conversely $Z_m\to0$ on the full pure tower suffices for $J_w=0$ by (7).

## Inert study primes and split divisor support

At a good inert $p$ of $K$ take $p^{2m}\parallel N$. For $q=x+by$, primitivity and the determinant equation imply that $x,y$ are both $p$-units. The sole forbidden input residue is $-\bar x/y$ in $\mathbf F_{p^2}$, of norm $-2$. The residue degree at $p$ in $L$ is odd. Therefore a conjugate of $\tau$ reducing in $\mathbf F_{p^2}$ reduces in $\mathbf F_p$. Equality with the forbidden residue would force $(\sigma\tau)^2=-2\bmod p$, excluded by our fixed norm condition. The exact matrix identity
$$
 \frac{q(\sigma\tau)}{q\infty}=
          1-\frac{N}{xy(\sigma\tau+\bar x/y)}
$$
shows that $Y_{p^{2m}M}\equiv V_{p^{2m}M}^{\,d}\bmod p^{2m}$ with unit values. For the original signed Hamilton derivative $A_p$, the fixed-shell formula becomes
$$
 2\delta\log_pY_{p^{2m}M}
       \equiv-24d(-p)^m c(M) A_p\pmod {p^{2m}}.                    \tag{8}
$$

At every good $p$ split in $K$ but not completely split in $L$, $Y_N$ is a unit at the two places over $p$ for **every** $N$. To see this also when $p\mid N$, write the two rows of $q_p$ as $(a,b')$ and $(c,e)$. A primitive rational row does not vanish on $\sigma\tau$ modulo $p$. Therefore
$$
 v_p(q(\sigma\tau))=\min(v_p(a),v_p(b'))-\min(v_p(c),v_p(e)).
$$
When $p\nmid N$ both minima vanish. For $p^m\parallel N$ at least one row is primitive and each minimum is at most $m$ by the determinant. The top row is divisible by $p^j$ precisely when the image lattice is in the initial axial shadow of depth $j$ toward zero. The bottom row describes the shadows toward infinity. Taking the difference over all $j$ and using the vanishing weight of every axial cap proved above gives valuation zero. At inert places of $K$ the norm-one condition directly gives valuation zero. Thus, up to a fixed finite set, the possible prime divisors of (1) lie over rational primes completely split in $KL$.

For arbitrarily large odd degrees choose a prime $q\equiv3\bmod4$ away from all old data and take $L=\mathbf Q(\zeta_q+\zeta_q^{-1})$, $d=(q-1)/2>1$, $\tau=3+\zeta_q+\zeta_q^{-1}$. Its conjugates lie in $[1,5]$. This field is cyclic and totally ramified at $q$, so its intersection with the normal closure of the fixed old ray field, unramified at $q$, is trivial. The full old split ray can thus be imposed simultaneously with nonsplitting in $L$. Among all rational primes the complete-splitting set in $KL$ has density $1/(2d)$.

## One rational series for the two local vanishing conditions

For each split prime $r$ away from the old places use the actual integer $s_r$ of (4). For $(n,30)=1$ form $\widehat Y_n$ by applying to the indexed multiplicative sequence $Y$ at $n$ the operator
$$
            \prod_{\substack{r\ {\rm split}\\ r^2\mid n}}
                       (1-s_r E_r^{-1}+E_r^{-2}) .
$$
Here a term $cE_r^{-j}$ means exponent $c$ on the factor at index $n/r^j$. The set of factors is chosen at the original $n$, the product is expanded in the commuting index shifts, and an empty product of operators is the identity operator. In particular no shift mixes the exponents of different primes. Put
$$
 e_n=\prod_{r\mid n,\ r\ {\rm prime}}(r^2-1),\qquad
 B_n=\widehat Y_n^{\,e_n},\qquad t_n=2-\operatorname{Tr}_{K/\mathbf Q}B_n .
$$
These are fixed arithmetic data independent of the study prime. The complex value satisfies $0\le t_n\le4$ since $B_n\in K^1$. At a good $p$ not completely split in $KL$ all the $Y$ factors are local units by the preceding section. At $p\mid n$ the exponent $e_n$ kills every residual Teichmüller part, since the residue fields of $K$ have degree at most two. At a pure $p$ power $e_n=p^2-1$ is a $p$-unit. The norm-one identity $t_n=-(B_n-1)^2/B_n$ and the logarithm isometry on principal units give
$$
                    v_p(t_n)=2v_p(\log_p B_n)\quad(p\mid n).         \tag{9}
$$
For $p\nmid n$ one simply uses $v_p(t_n)\ge0$.

Let $P(X)$ be the integral monic minimal polynomial of a primitive algebraic integer of $KL$. Outside the discriminant of $P$, a linear factor modulo $p$ is equivalent to complete splitting, since $KL/\mathbf Q$ is Galois. Thus $P(n)$ is a $p$-unit for all $n$ at every remaining prime under consideration. Define
$$
 O_-(n)=\prod_{\substack{p\ {\rm inert\ in}\ K\\v_p n\ {\rm odd}}}p^{v_p n},
 \qquad u_n=\frac{\operatorname{rad}(n)^4 O_-(n)^2t_n}{P(n)^8}
               \quad ((n,30)=1),
$$
and $u_n=0$ for $(n,30)>1$. The eighth power makes $u_n$ nonnegative and $O_L(n^{-2})$ at the real place. One has $P(n)\ne0$ for integral $n$ since the field degree exceeds one. Use the rational series
$$
 D_L(X)=\sum_{n\ge1}\frac{X^n}{n^2}\sum_{h\mid n}u_h
       =\sum_{h\ge1}\frac{u_h}{h^2}{\rm Li}_2(X^h).
$$

For all sufficiently large $p$ outside the complete-splitting set in $KL$,
$$
 D_L(X)-p^{-2}D_L(X^p)\in\mathbf Z_p[[X]]
 \quad\Longleftrightarrow\quad
 \begin{cases}
    A_p=0,&p\ {\rm inert\ in}\ K,\\
    J_w=0,&p\ {\rm split\ in}\ K .
 \end{cases}                                                        \tag{10}
$$
To prove the forward divisibilities from the moment condition on the right, take $m=v_p n$. If $p$ is split and $m\ge3$, the $p$ factor of the product defining $\widehat Y_n$ takes the precise logarithmic difference $Z_m$. All the other factors change only $M$ in (4)–(6); the full mixed-shell estimate holds for every one of those changes. Hence $\log_p B_n\in p^{m-2}$ when $J_w=0$. For $m=1,2$ the unit assertion suffices. Equation (9) and the exponent four in the radical give $v_p(u_n)\ge 2m$. If $p$ is inert and $m$ is positive even, (8) gives valuation at least $m$ in the logarithm assuming $A_p=0$. All shifted indices still have exactly that exponent at $p$. If $m$ is odd the factor $O_-(n)^2$ supplies $2m$ on its own. This gives $v_p(u_n)\ge2v_p n$ for all $n$ in both cases. At an index $sp^m$, $(s,p)=1$, $m>0$, the numerator of the Frobenius difference with denominator $(sp^m)^2$ is precisely $\sum_{h\mid s}u_{hp^m}$. At indices prime to $p$ the integrality is direct.

Conversely integrality at all pure indices gives $v_p(u_{p^m})\ge2m$. For split $p$, all $m\ge3$ give $v_p Z_m\ge m-2$ by (9) and the unit $p^2-1$. Equation (7) with $M=1$ gives $J_w=0$. For inert $p$ take the indices $p^{2m}$, with no split shift or odd-exponent factor. They give $v_p(\log_pY_{p^{2m}})\ge 2m-2$. Substitution in (8) with $M=1$ forces $A_p=0$. The coefficient argument is the [rational dilogarithm criterion](../notes/2026-12-08-a-rational-dilogarithm-series-whose-frobenius-integrality-tests-the-entire-hamilton-derivative.md) with (4), (8), and (9) supplying the two native local inputs.

Equation (10) concerns the original Hamilton projective logarithm in the ordinary case and the original signed Hamilton logarithm in the inert case. An arithmetic application on an ordinary ray must identify (2) on that ray with the corresponding usual-primary criterion. No lower bound on either logarithm, and no estimate for the total local radius loss at completely split primes of $KL$, enters (10). In particular shrinking the density of possible exceptional primes does not control that sum.
