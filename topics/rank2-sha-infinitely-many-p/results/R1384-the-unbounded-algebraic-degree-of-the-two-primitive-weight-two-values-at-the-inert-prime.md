# R1384 — 两条原驯权二值比值的无界代数次数及定量例外集

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-unbounded-algebraic-degree-of-the-two-primitive-weight-two-values-at-the-inert-prime.md)。以下保留全部证明正文。

# The algebraic degree of the ratio of the two primitive weight-two values at the inert study prime

Set $K=\mathbf Q(\sqrt{-3})$, $F=K(\sqrt[3]{15})$, $D=E_{-648}$, $D'=E_{-200}$, where $E_d:y^2=x^3+d$. For each good inert rational prime $p$ use the original CM embedding at $p$ and the primitive opposite angular characters of [the reciprocal period chart](../notes/2026-12-08-the-opposite-period-chart-and-the-tame-central-values-of-the-original-supersingular-branch.md). Put
$$
 e=p+1,\quad \xi_{C,p}=\operatorname{Teich}(\widehat{\phi_C/\bar\phi_C}),
 \qquad V_C(p)=\frac{6 f_Cp}{\Omega_C}L_K(\bar\phi_C\xi_{C,p},1)
 \quad(C=D,D').
$$
The generators $f_C=72,120$ and $\Omega_C>0$ are primitive. For every fixed $r\ge1$, apart from
$$
                     O_r\big((1+\log\log X)^2\big)                   \tag{1}
$$
inert primes $p\le X$, both numbers are nonzero and their quotient belongs to $F(\mu_e)$ and has degree greater than $r$ over $F$. Thus the two values are linearly independent over $F$ outside the exceptional set for $r=1$. We use complex nonvanishing and two actual algebraic central values at the same conductor prime; the estimates concern field degree and do not give an upper bound for the valuation of either original value at its prescribed $p$-adic place.

## Simultaneous conjugation in the common level-360 frame

Take $R=E_{-45000}$ and write the true old characters on $(\mathcal O_K/360)^\times$ as $\epsilon_C=\epsilon_R\xi^{\pm1}$, for the cubic character of $F/K$. With $u_C=(d_C/d_R)^{1/6}>0$, $r_D=6$ and $r_{D'}=3$, write
$$
       \alpha_{C,M}=r_C u_C^{-(2M+1)}H_C(M)\quad(6\mid M).          \tag{2}
$$
These are the actual common-frame derivatives in [the two fixed jet determinants](../notes/2026-12-08-two-fixed-jet-determinants-of-the-cubic-packet-and-every-positive-even-diagonal.md). All $u_C$ belong to $F$. The nonzero coefficients $H_C(M)$ at every positive $6\mid M$ are rational and both $H_C(6)$ are 13-adic units.

Let $k=\mathbf F_{p^2}$, $S_x=\Omega_R x/p$, $T_b=\Omega_R b/360$ on $R$, and $\theta(x)=\operatorname{Teich}(x/\bar x)$. For $(a,e)=1$, $a\equiv1\bmod6$, form the exact algebraic sums
$$
 W_{C,a}=\sum_{x\in k^\times}\theta(x)^a
            \sum_{b\in(\mathcal O_K/360)^\times}\epsilon_C(b)\zeta_R^*(T_b+S_x).
                                                                        \tag{3}
$$
The old weight here is positive: special Frobenius interchanges the two old CM embeddings in the opposite chart. All the marks are nonzero torsion. The normalized logarithmic derivative of the multiplication function at an integer congruent to one modulo $360p$ gives reduced zeta there, hence it is algebraic and equivariant under $G_K$. Homothety to $C$ and the weight-one distribution on all old lifts give $W_{C,1}=r_Cu_C^{-1}\epsilon_C(p)^{-1} V_C(p)$. For the $D$ lifts under 5 the displacement $S_x$ is multiplied by 5, which leaves $\theta$ unchanged, and the excluded labels divisible by 5 have the same displacement after reindexing. For the $D'$ lifts under 3 the same argument applies and all lifts are primitive. Thus the scalar multiplying either $V_C$ belongs to $F^\times$.

The normal closure $F/\mathbf Q$ has group $S_3$, so $F\cap\mathbf Q(\mu_e)=K$. For every such $a$, choose $\sigma\in G_F$ acting by $a$ on $\mu_e$. On $R[360]$ and $R[p]$ it acts by units $g_0$ and $g_p$ in the corresponding CM coefficient rings. At a good Artin element $g_0=\epsilon_R(v)v$, hence $\epsilon_R(g_0)=1$ and $\xi(g_0)=\xi(v)$. Finite Chebotarev or CM reciprocity gives the same identities on the entire finite Galois group, so $\xi(g_0)=1$ for $\sigma\in G_F$. Reindexing both sums in (3) gives
$$
                \sigma W_{C,1}=\theta(g_p)^{-a} W_{C,a}.             \tag{4}
$$
The factor is identical for the two rows. If nonzero, their quotient is therefore fixed by $G_{F(\mu_e)}$, and each $W_{D,a}/W_{D',a}$ is an $F$-conjugate. A zero denominator at $a=1$ forces zero denominators at all these $a$.

We record the uniformity in [the conjugate first-shell jet calculation](../notes/2026-12-08-density-one-nonvanishing-of-the-individual-tame-weight-two-companion-at-the-study-prime.md) that will be needed below. Choose $\pi^e=p$, the same special predecessor on $R$, the same root corresponding to the line $1$, and the same horizontal pullback $\mu$, of valuation $1/e$. There is a common unit $z_p$ and roots of unity $c_C$ independent of $a$ such that for $a=M+1$, $6\mid M$, $0\le2M+13<p$,
$$
 \frac{W_{C,M+1}}{\mu e\, c_C\pi^M}
       \equiv z_p^{M+1}\frac{\alpha_{C,M}}{M!(6d_R)^M}\pmod\pi .     \tag{5}
$$
The fixed excluded primes in (5) are independent of $M$. To see this explicitly, the two complete target sections on $R$ are fixed algebraic functions on a fixed étale neighborhood of the CM marking, integral away from one fixed finite set. At the predecessor the change $b\mapsto h\bar b$ contributes only $c_C$, independent of $M$. In the Picard–Fuchs recurrence from degree $n$ to $n+3$ the denominator is $108d_R^2(n+2)(n+3)$; inside the $M$-window it is a unit at every recurrence step starting at 0 or 1. At degree $e$ the first nonintegral block of $A$ is $c_p X^e$ times the truncated second solution $B(t)/t$ modulo $\pi^{M+1}$ because $e\equiv1\bmod p$. For the remaining degrees $i\ge e+M+1$ the scaled lower bound $i-e\lfloor\log_p(i+1)\rfloor$ exceeds $M$, including the jumps at $p^h-1$ for $h\ge2$. The second solution has no first denominator before degree $2p-1$. At each of the $e$ roots of $A(\pi X)$ the Hensel inverse of $B/A$ gives precisely the fixed $M$-jet (2), scaled by $(6d_R)^{-M}$ and $z_p^{M+1}$, $z_p^e=-1/c_p$. Extracting the $\theta^{M+1}$ component retains just degree $M$ because $M<e$. This is the original congruence with both sections on one geometric family. The only denominator $M!$ is a unit under the displayed bound; (5) holds also when $\alpha_{C,M}$ reduces to zero.

## A nonconstant auxiliary ordinary interpolation of the ratio

Use the split auxiliary prime 13 and a fixed prime $\mathfrak q$ of $K$ over it. Write $x_C=\phi_C(\mathfrak q)$ in the algebraic CM embedding with $v_{\mathfrak q}(x_C)=1$. It generates $\mathfrak q$ and $x_C\bar x_C=13$. The quotient $x_D/x_{D'}=\zeta$ is a cubic root of unity different from 1, since the traces on the two curves are respectively $-5$ and $-2$. For $m=6+12j$, $j\ge0$, the two Euler factors in [ordinary Katz interpolation](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md) have product
$$
      E_C(m)=\left(1-x_C^{2m+1}/13^{m+1}\right)^2.                 \tag{6}
$$
Indeed $\psi_m=\phi_C(\phi_C/\bar\phi_C)^m$ has both $\psi_m(\mathfrak q)/13$ and $\psi_m^{-1}(\bar{\mathfrak q})$ equal to $x_C^{2m+1}/13^{m+1}$. Thus (6) is $1$ modulo $13^m$. One must retain these Euler factors when using fixed low weights.

Choose the formal ordinary periods by transport from $R$, so $\Omega_{C,13}=u_C^{-1}\Omega_{R,13}$ for the stated differentials. These choices are legitimate after an unramified extension at 13. The pro-13 character $w=(\widehat\phi_C/\widehat{\bar\phi}_C)^{12}$ is common to the two curves; let $u=w(\gamma)$ for a generator of the anticyclotomic group. For the finite character through $m=6$, both actual bounded series $A_{C,6}(T)$ have unit constant by the two certified $H_C(6)$. In the above periods their specializations are
$$
 A_{C,6}(u^j-1)=\frac16\Omega_{C,13}^{2m+1}f_C^{2m}E_C(m)H_C(m).
$$
Consequently there is a single analytic unit on the entire closed 13-adic unit disk,
$$
 G(j)=\frac{r_D}{r_{D'}}\left(\frac{f_{D'}}{f_D}\right)^{2(6+12j)}
               \frac{A_{D,6}(u^j-1)}{A_{D',6}(u^j-1)},\qquad
 \frac{\alpha_{D,m}}{\alpha_{D',m}}=G(j)\frac{E_{D'}(m)}{E_D(m)}.   \tag{7}
$$
The exponent is defined using the constant power at $m=6$ and the principal unit $(f_{D'}/f_D)^{24}$. On $|j|_{13}\le1$ one has $|u^j-1|_{13}\le13^{-1}$, making the composition of the bounded series analytic and preserving the denominator's unit constant.

This $G$ is nonconstant on every open subdisk. Otherwise analytic uniqueness on the closed disk would make it constant, and (7) at $m=6$ would make its constant value algebraic. For every $m$ in this progression the ratio on the left of (7) is a nonzero rational number times the same fixed positive real algebraic number $u_{D'}/u_D$. It follows, under a single complex embedding, that all $E_D(m)/E_{D'}(m)$ would lie on one real line through zero. But $2m+1\equiv1\bmod3$, so these are the values on the circle of
$$
         H(z)=\left(\frac{1-\zeta\,13^{-1/2}z}{1-13^{-1/2}z}\right)^2,
       \qquad z=(x_{D'}/\sqrt{13})^{2m+1}.
$$
These $z$ are dense on the unit circle: $(x_{D'}/\bar x_{D'})^{12}$ is not a root of unity by its nonzero valuations at the two primes over 13. The function $H$ is holomorphic near the closed disk. If its boundary were in a real line, rotation followed by the harmonic maximum principle would make its image entirely real. The open mapping theorem contradicts $\zeta\ne1$. This proves nonconstancy. In particular it was necessary here to keep the actual primitive Euler factors rather than only their auxiliary valuations.

Fix $s=r+1$. On the disk $j\in13\mathbf Z_{13}$ choose $s$ integral arguments with distinct $G$-values. This is possible by nonconstancy and density of nonnegative integers there. Shrinking to disjoint arithmetic progressions $j\bmod 13^t$ separates their values modulo $13^b$ for some fixed $b,t$; one can take $b$ larger than every pairwise difference valuation. For all sufficiently large ordinary integers in these progressions (6) is $1\bmod 13^b$. Thus the true algebraic ratios $\alpha_{D,m}/\alpha_{D',m}$ for any two different progressions are distinct. The corresponding progressions of $a=m+1=7+12j$ modulo $12\cdot13^t$ are reduced classes: $a\equiv7\bmod12$ and $a\equiv7\bmod13$. They contain a positive proportion of all primes in $[Y,2Y]$ for large $Y$, by the prime number theorem in fixed arithmetic progressions. All constants here may depend on $r$ and the two fixed curves.

## Heights of the determinants and the number of exceptional primes

Put $J_{C,M}=u_C\alpha_{C,M}=r_C(d_R/d_C)^{M/3}H_C(M)\in\mathbf Q$. Uniformly for $6\mid M$, its logarithmic rational height is $O((M+1)\log(M+2))$. Here is an explicit denominator argument. The fixed tame $F_C(t)$ is an algebraic germ regular at the marked CM point. Multiplication-function smoothing on the finite étale marked family expresses it in rational functions and the algebraic torsion sections. Away from a fixed finite set of primes the étale coordinate equations, nonzero division denominators and Hensel lifting give integral Taylor coefficients. At each excluded place the fixed smooth algebraic germ has positive radius of convergence, hence its coefficient denominators grow at most exponentially with degree. This supplies a common bound of the shape $B^{l+1}$ in degree $l$, after clearing by a fixed integer $B$ (coefficients lie in one fixed number field). The same assertion holds for $W_0(t)=27d_C^2/(4t^3+27d_C^2)$.

The rational recurrences for $A_C(t)$ and $V(t)=B_C(t)/t$ give denominator divisors of the shape $B^{l}(l+1)!$ in every positive degree $l$. Namely the products of the factors $(n+2)(n+3)$ along a progression with step three divide $(l+1)!$, including the shift from the solution starting at $n=1$. The fixed coefficients $108d_C^2$ give only exponential factors. We can enlarge the clearing divisor to $B^l(2l)!$. Series with this divisor bound and unit constant are closed under multiplication and inversion: a coefficient partition $l=\sum l_i$ gives $\prod(2l_i)!\mid(2l)!$, including any number of parts. The first two fixed germs can use $B^l$ in positive degree after enlarging $B$ and clearing a fixed scalar at degree zero. The exact Lagrange coefficient formula
$$
 \frac{H_C(M)}{M!(6d_C)^M}
      =[t^M]F_C(t)W_0(t)A_C(t)^M V(t)^{-M-1}
$$
therefore has denominator dividing a fixed constant times $B^M(2M)!$. At the complex place the analytic germ $U_C$ has positive convergence radius, so $|H_C(M)|\le M!B_1^{M+1}$ for a fixed $B_1$. These estimates prove the rational height bound for $J_{C,M}$. The proof does not require the full inverse-period series to be globally integral.

For two primes $a,b$ from distinct progressions above let $M=a-1$, $N=b-1$, and
$$
   \Delta_{a,b}=J_{D,M}J_{D',N}-J_{D',M}J_{D,N}\in\mathbf Q^\times. \tag{8}
$$
For $a,b\in[Y,2Y]$ its numerator has logarithmic absolute size $O(Y\log Y)$. By the actual height proof, all its denominators are prime to $p$ for $p>4Y+13$ outside the fixed bad set. Nonvanishing follows from (7), not from assigning independence to separate finite torus labels.

Take $\sqrt X<p\le X$ inert, excluding the fixed bad primes, and put $Y=L_r\log X$ with $L_r$ a sufficiently large fixed constant. Each of the $s$ chosen progressions provides $\gg_r Y/\log Y$ primes $a\in[Y,2Y]$ prime to $p+1$. Indeed at most $\log(X+1)/\log Y$ primes in this interval divide $p+1$, and one may take $L_r$ so this is less than half the lower count in every progression. The upper count per progression is $O(Y/\log Y)$. All the hypotheses of (5) now hold when $X$ is sufficiently large.

Call $p$ exceptional when a $V_C(p)$ vanishes or when their nonzero quotient has degree at most $r$ over $F$. For every tuple $(a_1,\ldots,a_s)$ of the admissible primes, there exist two indices $i<j$ with
$$
 W_{D,a_i} W_{D',a_j}-W_{D',a_i}W_{D,a_j}=0.                        \tag{9}
$$
If one original value is zero then all its conjugate rows are zero. Otherwise (4) gives (9) by the degree bound and the pigeonhole principle. Substituting (5) in (9), dividing by the two explicit leading powers of $\pi$ and the common nonzero scalars, yields $\Delta_{a_i,a_j}\equiv0\bmod p$. The possible row-dependent units $u_C,c_C$ occur with the same product on both sides. This step uses the integral leading coefficients, so remains valid if some of them are divisible by $p$.

There are $\gg_r(Y/\log Y)^s$ tuples for each exceptional $p$, and a fixed pair occurs in at most $O_r((Y/\log Y)^{s-2})$ of them. Hence every exceptional $p$ divides the nonzero rational numerators of at least $\gg_r(Y/\log Y)^2$ eligible determinants (8). There are altogether $O_r((Y/\log Y)^2)$ pairs, with the total logarithmic numerator budget $O_r((Y/\log Y)^2Y\log Y)$. As $\log p\ge\frac12\log X$, the number of exceptions in this range is at most
$$
                O_r\!\left(\frac{Y\log Y}{\log X}\right)
                         = O_r(1+\log\log X).
$$
Iterating on $(\sqrt X,X]$, $(X^{1/4},\sqrt X]$ and their successors gives (1). The finitely many excluded small primes may be absorbed in the constant. This is a statement about the full Galois orbit of the ratio. Its proof uses coefficient automorphisms which can move the place above the inert study prime; their small leading terms do not force small valuation at the original place.
