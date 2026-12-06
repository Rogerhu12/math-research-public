# The complete relative Amice identity and the ideals of its signed unit measures

Fix a sufficiently large ordinary study prime $p=\pi\bar\pi$ in R101, with $\pi$ connected. Use the same Amice coordinate $w$, common ordinary frame, $W=W(\overline{\mathbf F}_p)$ and $\kappa=1+p$. Write $\Lambda=W[[T]][1/p]$; thus a single power of $p$ clears all coefficients of each element. For $\theta$ a character of the Teichmüller group $\mu_{p-1}$ let $M_{F,\theta}$ be the Amice transform on $\Gamma=1+p\mathbf Z_p$ of the unit restriction of $\mu_F$ weighted by $\theta(\omega(x))$. Its coordinate is $T=[\kappa]-1$. The principal transform uses $\theta=1$.

The target is precisely $H=U((1+100i)z)-U((1-100i)z)$, with $M_{H,1}'(0)\ne0$. For $F=P_d$ set $\epsilon_F=(p/d)$; for $F=H,U$ set $\epsilon_F=1$. The complete original cone is
$$
 \mu_F|_{p\mathbf Z_p}=(\epsilon_F/\bar\pi)[\rho]_* \mu_F,\qquad
 \rho=\pi/\bar\pi=p v,\qquad v=\bar\pi^{-2}\in\mathbf Z_p^\times.        \tag{1}
$$
Indeed this gives precisely the $n$-th unit-moment Euler multiplier $1-\epsilon_F\pi^n/\bar\pi^{n+1}$ of R45 (2), including its unit reindexing. Conversely those moment equalities determine (1) for bounded measures by polynomial density. The cone for the unmarked $U$ is the unmarked Gaussian axis in R43's toric measure formula. The two multiplicative unit substitutions forming $H$ commute with the cone and preserve its sign.

The following three conditions on this particular prime and these particular sources are equivalent.

* The exact identities R101 (7) exist along some unbounded $k$ with $4k-D_k\to+\infty$.
* For every $\theta$,
$$
    M_{H,\theta}\ \in\
       (M_{P_d,\theta}:\ d=137,219,\ \epsilon_{P_d}=1)\,\Lambda .         \tag{2}
$$
* At every $k\ge1$ there are exact R101 (7) with $B_k=1$, using only the rows with $\epsilon_{P_d}=1$, and with $D_k\le C_p$ independent of $k$. The number of summands and the individual unit dilations may depend on $k$.

If (2) fails, all exact identities at sufficiently large levels have $D_k\ge(2/s)k^2-O_p(k)$, where $s=1$ if all source rows have positive sign and $s=2$ otherwise, or no such identities exist. The all-annulus argument below also permits $D_k=o(k^2)$ in the first condition. In particular if both signs are negative no identities exist for any sufficiently large $k$, regardless of the coefficient bound. Neither the coprime elliptic cofactors nor the nonzero derivative of $H$ implies (2).

## Four tests on two actual annuli

Given an exact R101 (7) at level $k\ge2$, denote the constants $A_{a,k}(0)$ by $c_a$. They have valuation at least $-D_k$. A coefficient measure dilated by $\pi^k$ is supported on $p^k\mathbf Z_p$ and its first three nonconstant additive moments vanish by $[i]$-invariance. Consequently on every coset modulo $p^k$, testing the exact identity against $x^j$, $0\le j\le3$, replaces each coefficient measure by its mass. This uses the binomial expansion of $(x+y)^j$, with $y\in p^k\mathbf Z_p$; it is an exact equality. On units, for every finite character $\chi$ of conductor dividing $p^k$, this gives
$$
 \int_{\mathbf Z_p^\times}\chi(x)x^j\,d\mu_H
 =\sum_a c_a\chi(\alpha_a)\alpha_a^j
                \int_{\mathbf Z_p^\times}\chi(x)x^j\,d\mu_{P_{d(a)}}.    \tag{3}
$$
For conductor dividing $p^{k-1}$, one can test simultaneously on $p\mathbf Z_p^\times$ using $\chi(x/p)(x/p)^j$. Division by $p^j$ is in characteristic zero. The character on the divided argument is constant on the original cosets modulo $p^k$. By (1) every term in (3) thereby gains precisely the factor $(\epsilon_F/\bar\pi)\chi(v)v^j$. It follows by adding the two resulting identities after removing their common factor that only the positive-sign rows are needed on these nodes, with their very same $c_a$.

For fixed $\theta$, put
$$
 C_{d,k,\theta}(T)=\sum_{a:d(a)=d}c_a\,\theta(\omega(\alpha_a))
                  (1+T)^{\log\langle\alpha_a\rangle/\log\kappa}.
$$
Here $p^{D_k}C_{d,k,\theta}\in W[[T]]$ and the bound is independent of the number of summands. For each $j$ choose the tame part of $\chi$ to be $\theta\omega^{-j}$. The wild part with value $\zeta$ on $\kappa$ ranges over $\zeta^{p^{k-2}}=1$. Then $\chi(x)x^j=\theta(\omega(x))(\kappa^j\zeta)^{\log\langle x\rangle/\log\kappa}$. By (3) and its first-annulus version,
$$
 D(T)=M_{H,\theta}(T)-\sum_{\epsilon_{P_d}=1}C_{d,k,\theta}(T)M_{P_d,\theta}(T)
$$
vanishes at every $T=\kappa^j\zeta-1$ just described. Those nodes are distinct, including between different $j$, since a nontrivial power $\kappa^{j-j'}$ is not torsion. Their monic polynomial is distinguished, so integral Weierstrass division gives
$$
 D(T)=Q_{k-1}(T)R_{k,\theta}(T),\qquad p^{D_k}R_{k,\theta}\in W[[T]],\qquad
 Q_{k-1}(T)=\prod_{j=0}^3((1+T)^{p^{k-2}}-\kappa^{jp^{k-2}}).           \tag{4}
$$
This sign separation sacrifices just one level; on the units alone all rows occur and (4) uses $p^{k-1}$.

On any fixed closed disk $|T|\le r<1$, the quotient $Q_{k-1}/p^{4(k-2)}$ converges uniformly to $\prod_{j=0}^3(\log(1+T)-j\log\kappa)$. Indeed on the disk the logarithm is bounded and multiplication by $p^{k-2}$ puts it in the convergent exponential disk for large $k$; the identity with the power follows as an identity of series. In particular at every fixed $t$ of positive valuation in a completed algebraic closure of $\operatorname{Frac}W$ the Taylor coefficients of $D$ at $t$ through any fixed order have valuations $\ge4k-D_k-O_{p,t}(1)$ by (4) and the disk bound.

Every nonzero element of $\Lambda$ is a distinguished polynomial times a unit there, by Weierstrass preparation. The ideal of two of them is generated by their polynomial gcd: after division by it the polynomial cofactors have nonzero resultant, a unit after $p$ is inverted. This includes the case of just one nonzero row. If (2) fails for such a branch, some common root $t$ occurs to smaller multiplicity in the target. At that fixed Taylor order, the coefficient of $D$ is exactly the nonzero target coefficient, independent of $k$. The preceding bound gives $D_k\ge4k-O_p(1)$. If all available rows vanish identically on that branch and $M_{H,\theta}\ne0$, the distinct nodes in (3) give too many zeros of a fixed nonzero bounded series for all large $k$. This proves necessity and the stated lower alternative. If both signs are negative apply this last argument to the known nonzero principal transform of $H$.


## Using all disjoint annuli at the same level

Write $s=1$ when the target and all rows used have positive sign, and $s=2$ when both signs occur among the target and the rows. For $0\le l\le L<k$ take a fixed finite character $\chi$ of conductor dividing $p^{k-L}$. On $p^l\mathbf Z_p^\times$ test with $\chi(x/p^l)(x/p^l)^r$, now for any nonnegative integer $r$. For a convolution term with input $F$, unit dilation $a$ and coefficient $C([\pi^k]w)$, put $c_h=\int y^h\,d\mu_C(y)$. Use $a=1,C=B_k,F=H$ on the left. Adding $\pi^k y$ to $ax$ leaves its annulus and tested character unchanged. The binomial expansion and (1) give the exact contribution
$$
 \left(\frac{\chi(v)v^r}{\bar\pi}\right)^l
 \sum_{\substack{0\le h\le r\\4\mid h}}
       (\epsilon_F\rho^{-h})^l
       \binom rh\pi^{kh}c_h\chi(a)a^{r-h}
       \int_{\mathbf Z_p^\times}\chi(x)x^{r-h}\,d\mu_F(x).                 \tag{5}
$$
Indeed the small-shift term before applying (1) is $(\pi^k/p^l)^h$. The original point divided by $p^l$ contributes $(v^l)^{r-h}\chi(v)^l$, and the mass is $(\epsilon_F/\bar\pi)^l$. The omitted terms vanish by actual invariance of $C$ under the four roots. Everything after extraction of the displayed $l$-power is independent of $l$. For distinct $h$ the numbers $\epsilon\rho^{-h}$ have unequal absolute values; for the same $h$ the two signs are distinct. The equalities for $l=0,\ldots,L$ separate all terms when $s(\lfloor r/4\rfloor+1)\le L+1$, by the usual characteristic-zero Vandermonde determinant. No valuation bound for its inverse is used. Extract the basis value $+1$: this is exactly $h=0$ with positive sign. Thus (3), restricted to the positive rows and with the same constants $c_a$, holds for every $0\le r<b$, where $b=4\lfloor(L+1)/s\rfloor$.

With tame part $\theta\omega^{-r}$ as before, the distinguished polynomial
$$
 Q_{k,L,b}(T)=\prod_{r=0}^{b-1}
   \left((1+T)^{p^{k-L-1}}-\kappa^{r p^{k-L-1}}\right)
$$
divides the positive-row residual $D$, with quotient in $p^{-D_k}W[[T]]$. At the principal center, if the first derivatives of all contributing positive rows vanish, this implies
$$
 D_k\ge b(k-L)-1+v_p((b-1)!)-v_p(M_{H,1}'(0)).                           \tag{6}
$$
The derivative of the zero factor has valuation $k-L-1$. Every $r$-th nonzero factor at zero has valuation $k-L+v_p(r)$. The original signed principal constant terms vanish.

The different depths at different weights are compatible. For $0\le r<4\lfloor k/s\rfloor$ take
$$
 L_r=s(\lfloor r/4\rfloor+1)-1,\qquad n_r=k-L_r-1,
$$
the least sufficient separation length. The roots of all factors $f_r(T)=(1+T)^{p^{n_r}}-\kappa^{r p^{n_r}}$ are disjoint between different $r$. Their same residual is divisible by their product with the same quotient bound: monic integral division and the distinct-root argument apply directly to that product. Put $b_*=4\lfloor k/s\rfloor$. At zero the derivative valuation of this product is exactly
$$
 \sum_{r=0}^{b_*-1}(n_r+1)-1+v_p((b_*-1)!).
$$
Here
$$
 \sum_{r=0}^{b_*-1}(n_r+1)
 =4\sum_{j=1}^{\lfloor k/s\rfloor}(k-sj+1)
 =\frac{2}{s}k^2+O(k).
$$
Thus a complete identity under the indicated principal vanishing requires
$$
 D_k\ \ge\ \sum_{r=0}^{b_*-1}(n_r+1)-1+v_p((b_*-1)!)
                 -v_p(M_{H,1}'(0)),\qquad
 \liminf_{k\to\infty}\frac{D_k}{k^2}\ge\frac2s,                           \tag{7}
$$
over every unbounded sequence of exact levels.

The same leading bound holds at any fixed common Mellin zero of any multiplicity where (2) fails. On a fixed closed disk $|T|\le r_0<1$, the Gauss norm of each $f_r$ is at most $p^{-n_r+C_{r_0}}$, uniformly in nonnegative $r,n_r$. For all sufficiently large $n_r$ this follows by the logarithm and exponential on that disk, using $|r\log\kappa|\le|\log\kappa|$. For bounded $n_r$ the integral binomial expansion suffices after adjusting the constant. Their product has norm at most $p^{-\sum n_r+O_{r_0}(k)}$. Extract at the given root the first nonvanishing target Taylor coefficient, using a slightly larger such disk. The fixed-order coefficient estimate and the integral Weierstrass quotient give
$$
                         D_k\ge (2/s)k^2-O_p(k).                        \tag{8}
$$
The implicit constant can depend on the fixed branch and root, which are fixed once failure of (2) is chosen. If the positive rows vanish identically on that branch one has the earlier stronger impossibility for all large $k$.

Consequently the first condition in the opening equivalence can equally require existence of exact identities along an unbounded sequence with $D_k=o(k^2)$, or with $\liminf D_k/k^2<2/s$ when the sign bound $s$ is fixed along that sequence. The opposite direction uses the bounded full-base lift below. Neither (7) nor (8) constructs such a family.

## Lifting to the whole ordinary base with bounded coefficient measures

Suppose (2) holds. Choose finitely many bounded quotient series $G_{d,\theta}$ giving (2). Amice on $\Gamma$ and Fourier inversion on the tame group combine them into bounded measures $\nu_d$ on $\mathbf Z_p^\times$: explicitly the component on $\eta\Gamma$ is the translate by $\eta$ of the inverse Amice transform of $(p-1)^{-1}\sum_{\theta}\theta(\eta)^{-1}G_{d,\theta}$. A common $p^{C_p}$ makes their values integral. Multiplicative convolution on units now gives
$$
    \mu_H|_{\mathbf Z_p^\times}
       =\sum_{\epsilon_{P_d}=1}\nu_d\star_\times(\mu_{P_d}|_{\mathbf Z_p^\times}).
$$
Extend each convolution using the map $(a,x)\mapsto ax$ on $\mathbf Z_p^\times\times\mathbf Z_p$. All signs in it are positive, and every such convolution commutes with the scalar substitution $[\rho]_*$ in (1). The equality consequently holds on every $p^l\mathbf Z_p^\times$ with the full rotation $v^l$ retained. Both sides have total mass zero since $H(0)=P_d(0)=0$. This proves equality on every $p^l\mathbf Z_p$ by subtracting the finitely many previous annuli, hence on all compact opens of $\mathbf Z_p$. In particular it leaves no undetected mass at $x=0$.

Write $A=W[[w]]$, $A_k=W[[Y]]$ acting through $Y=(1+w)^{\pi^k}-1$. The unit factor $\pi^k/p^k$ is a formal group automorphism of the source base parameter. Thus this subring is also the image for $Y'=(1+w)^{p^k}-1$, and $A$ is finite free of rank $p^k$ over $A_k$ by monic division of $(1+w)^{p^k}-1-Y'$. In particular $(p,Y)A$ and $(p,w)A$ define equivalent topologies: modulo $p$, $Y'$ reduces to $w^{p^k}$.

Inside this finite $A_k$-module put
$$
       V_k=\sum_{\epsilon_{P_d}=1,\ a\in\mathbf Z_p^\times}
                     A_k\,P_d([a]w),\qquad [a]w=(1+w)^a-1 .
$$
The sum is algebraic (each element is a finite sum). The ring $A_k$ is Noetherian, so $A/V_k$ is a finite module separated for its maximal-ideal topology by Krull intersection. Consequently $V_k$ is closed in $A$ for the equivalent topologies just identified.

The Amice transform of the complete measure equality is
$H(w)=\sum_d\int P_d([a]w)\,d\nu_d(a)$. After multiplication by $p^{C_p}$, the finite cylinder sums for these integrals belong to $V_k$ and converge in the $(p,w)$-adic topology. For a direct verification, modulo any prescribed finite $w$-degree and $p$-accuracy the coefficients of $P_d([a]w)$ depend continuously and uniformly on $a\in\mathbf Z_p^\times$, since the finitely many maps $a\mapsto\binom a n$ do. The integral of an integral measure respects that accuracy. Closedness therefore gives $p^{C_p}H\in V_k$. Express that member as a finite sum over $A_k$, divide by the *same* $p^{C_p}$, and average its coefficient functions by $Y\mapsto[i]^eY,\ 0\le e<4$. The sources $H,P_d([a]w)$ are $[i]$-invariant and the scalar substitutions commute, so the identity is preserved and every coefficient is $[i]$-invariant. The denominator 4 is a unit. This is exactly R101 (7), including the whole ordinary base and all its jets, with $B_k=1$.

The use of finite generation here gives neither a uniform number of unit dilations nor a bound on their algebraic height. R101 (7) allows finite sums depending on $k$, arbitrary $\alpha_{a,k}\in\mathbf Z_p^\times$, and bounded coefficient measures. All these conditions have been retained. Identifying or excluding common zeros in (2) still requires arithmetic of the original signed sections.
