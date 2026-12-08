# Full pole multiplicities outside a moving ring-class range in the five original CM comparisons

**Status and scope.** Proven for the entire valuation-weighted denominator of the actual original five-field curve. Section 2 has no auxiliary support or lowered-level hypothesis. Sections 3–5 use the actual companion hypotheses stated there and retain their precise trace ranges. Source 603f337984717cc50dcfe584584c551dd5dbc08d was reviewed in full by root, with global checking §§1–2 and kummer checking §§3–4. The full extension 6bf2f290a4d1a3ff7a099380282e2fe1ad455349, 18867 characters, was also read by root; the primary Fel’dman theorem was checked directly. Session Astra-serre-272e3495-20261206, 2026-12-08 UTC.

Let $d\in\{11,19,43,67,163\}$, $k=\mathbf Q(\sqrt{-d})$. Consider the original non-CM record with a pole, its full even pole gcd $N\ge82$, and the marked isomorphism $E[N]\simeq A_d[N]$ to the rational maximal-order CM model. Each prime of $N$ is inert in $k$. With coprime $(X,Z)$ and the bare-cubic normalization, write
$$
 |G_d(X,Z)|=Y^{N/2}>1,\qquad \operatorname{den}j(E)=Y^N,\qquad
 H=\log|G_d(X,Z)|,\qquad w_r=v_r(G_d(X,Z))\log r .
$$
Thus the genuine poles are precisely the primes of $Y$, and $\sum_{r\mid Y}w_r=H$. Their original logarithmic denominator contributions are $2w_r$. Equivalently, on the single rational two-isogenous auxiliary $B=B_\xi$, the same $w_r$ equal $v_r(j(B)-j(A_d))\log r$. The results concern the entire multiplicity at each selected prime. The exponents $v_r(Y)$ are unrestricted.

For any subset $\mathcal T$ of genuine poles, let $H_{\rm out}(\mathcal T)=H-\sum_{r\in\mathcal T}w_r$. All logarithms are natural. The absolute effective constants below may be taken as the maximum of the constants for these five fixed cubics. Constants subscripted by other data may also depend on those data.

## 1. An effective multiplicity estimate uniform in a changing set

Write the integral equation for $A_d$ as $y^2+y=x^3+a_2x^2+a_4x+a_6$ as in the bare-cubic theorem. The binary form is the homogenization of
$$
          G_d(X,1)=X^3+4a_2X^2+16a_4X+16(4a_6+1).
$$
The roots are four times the abscissae of its three nonzero two-torsion points. Its discriminant is $-256d^3$, and its splitting field has degree six (the recorded original $S_3$ two-division field). Bugeaud–Evertse–Győry, *S-parts of values of univariate polynomials, binary forms and decomposable forms at integral points*, Theorem 2.5, applies to a primitive pair and any finite nonempty set $\mathcal T$. Its hypotheses are degree at least three and at least three distinct linear factors over the splitting field. There are effectively computable constants $c,C_4$ depending only on the binary form such that, on putting $s=|\mathcal T|$ and $R_{\mathcal T}=\max\mathcal T$,
$$
 [G_d(X,Z)]_{\mathcal T}\ \le\
 C_4 |G_d(X,Z)|^{1-\kappa},\qquad
 \kappa^{-1}=c^s\left(R_{\mathcal T}\prod_{r\in\mathcal T}\log r\right)^6.
$$
Enlarge $c,C_4$ to be at least two. Every true pole is $>3$, so reducing $\kappa$ in this way preserves the inequality. With $C_0=\max(1,\log C_4)$, its exact consequence is
$$
 H_{\rm out}(\mathcal T)+C_0\ \ge\
 H \exp\left[-s\log c-6\log R_{\mathcal T}
                   -6\sum_{r\in\mathcal T}\log\log r\right].       \tag{1}
$$
For $\mathcal T=\varnothing$ use $H_{\rm out}=H$. Both $c$ and the additive $C_0$ are independent of the primes, their number, and their exponents. This distinction is important when the selected primes depend on $E$. [Bugeaud–Evertse–Győry, pp. 4–5](https://arxiv.org/pdf/1708.08290#page=5).

## 2. A bound using the full original modulus and no auxiliary level

At an inert pole $r$ one has $r\equiv-1\bmod N$. At a split pole let $\pi$ be the Frobenius of $A_d$ at a place over $r$; it is an algebraic integer of norm $r$. Its action on $A_d[N]$ is multiplication by $\pi$ in the free rank-one $\mathcal O_k/N$ module, up to the choice between the two conjugates. There is a single sign $\epsilon\in\{1,-1\}$ such that $\pi\equiv\epsilon\bmod N\mathcal O_k$. Indeed, in the locally multiplicative normalization of $E$, the Tate quotient of $E[N]$ has unramified sign $\epsilon$ on Frobenius and the cyclotomic Tate line has eigenvalue $\epsilon r$ on a primitive generator. The original split determinant condition is $r\equiv1\bmod N$. Under the marked isomorphism that primitive generator has unit component in each $\mathcal O_k/\ell^a$ for $\ell^a\parallel N$: the extension at $\ell$ is unramified quadratic, and a vector of additive order $\ell^a$ is outside $\ell\mathcal O_k/\ell^a$. Consequently it generates the CM module, which proves the asserted common sign even for composite $N$. Equivalently one can read the invariant eigenline from the Tate presentation after the common local quadratic twist; a common sign is the only change. In particular $r\ge (N-1)^2$ since $0\ne(\pi-\epsilon)/N$ is an imaginary quadratic integer of absolute value at least one.

For $R\ge2$, the number of true split poles $r\le R$ is at most
$$
  C\left(1+\frac{\sqrt R}{N}+\frac{R}{N^2}\right).                  \tag{2}
$$
Indeed each is the norm of one of the elements $\epsilon+N\beta$, where $|\beta|\le(\sqrt R+1)/N$, in the two-dimensional lattice $\mathcal O_k$. Each lattice point and sign give at most one rational norm. Disjoint disks of radius $1/2$ around the lattice points bound their number by $O((1+(\sqrt R+1)/N)^2)$, since distinct integral points have distance at least one. There are at most $\lfloor(R+1)/N\rfloor$ true inert poles up to $R$. Denote their actual number by $s_-(R)$. Take for $\mathcal T$ all genuine poles up to $R$ in (1) to obtain
$$
 \sum_{\substack{r\mid Y\\r>R}} w_r+C_0
  \ \ge\ H\exp\left\{-C\left[\log(2R)+
   \left(1+\frac{\sqrt R}{N}+\frac{R}{N^2}+s_-(R)\right)
                      \log\log(3R)\right]\right\}.                 \tag{3}
$$
For an arbitrarily chosen subset of the genuine inert poles $\le R$, the same formula with its cardinality bounds the mass outside its union with the split poles $\le R$. Taking the subset empty gives the mass in *all inert poles together with split poles larger than* $R$. In particular the $s_-$ cost vanishes if all genuine poles split. This part makes no residual-conductor or auxiliary-curve comparison assumption.

Here is one unconditional growing cutoff. Let $L=\log H$ and fix $0<\delta<1$. Provided $H$ exceeds an effective bound depending on $\delta$ and $\log(2N)\le c_\delta L$ with $c_\delta>0$ sufficiently small, set
$$
 D_L=\log\log\!\left( 20N^2(1+L)^2\right).
$$
For $R=c'_\delta N L/D_L$ formula (3) gives $\sum_{r>R}w_r\ge H^{1-\delta}$ for sufficiently large $H$, on decreasing $c_\delta,c'_\delta$ if necessary. For $R=c'_\delta N^2 L/D_L$ the same conclusion holds for the combined mass of all inert poles and split poles larger than $R$, hence for the sum over $r>R$ alone if every pole splits. In both statements one can restrict to $R\ge2$ or reduce the cutoff. In fact $\log(2R)\le 2\log(2N)+O(\log(2+L))$, $\log\log(3R)\le D_L+O(1)$, while $R/N$ in the first case and $R/N^2$ in the second are at most $c'_\delta L/D_L$. The first case also has $R/N^2\le R/N$. Use $\sqrt R/N\le 1+R/N^2$. The exponent in (3) is at most $\delta L/2$ for the choices just made. Subtracting $C_0$ gives the asserted weaker lower bound. The displayed condition on $\log(2N)$ is only for this simplified corollary; (3) has no size condition on $H/N$.

## 3. The same estimate with actual endomorphism orders

Use the ring-class comparison for the genuine $B_\xi$. Fix a finite set $S$ of odd primes. At a product $M=\prod p^{h_p}$ of distinct exceptional primary factors $p^{h_p}\mid N$, assume that $D_{p^{h_p}}\mid\prod_{s\in S}s$ and $p\nmid D_{p^{h_p}}$, where $D_t$ is the odd radical of the primes at which $t$ fails to divide the minimal discriminant valuation of $B_\xi$. For $p>p_0(S)$ on all the factors the comparison supplies a single non-CM rational curve $F$ from an effective finite list and $B[M]\simeq F[M]$. One can enlarge the threshold above $\max(S\cup\{3\})$ so $F$ has good reduction at all genuine poles, which are $\ge N-1$. The single-prime varying-conductor case below has $F$ good there by its exact conductor. More generally the calculation applies whenever this simultaneous comparison and good reduction are available.

At each split true pole $r$ with $4\sqrt r<M^2$, let $f_r$ be the conductor of the *geometric endomorphism order of $F_r$* in $\mathcal O_k$. If $\eta=\sqrt{-d}$ and $\pi_r$ is the actual CM Frobenius on $A_d$, the preceding scalar-trace comparison gives
$$
  M f_r\mid \left|(\pi_r-\bar\pi_r)/\eta\right|,\qquad
  f_r\le \frac{2\sqrt r}{M\sqrt d},\qquad r\mid W_{f_r}(F).
                                                                    \tag{4}
$$
Here $j(F)=a_F/b_F$ in lowest terms with $b_F>0$ and
$$
 W_f(F)=b_F^{h_f}\mathcal H_{-df^2}(a_F/b_F)\ne0,\qquad
 \lambda_f=\log|W_f(F)|\ge0 .
$$
The ring class polynomial has degree $h_f$. Formula (4) uses the ordinary equal-trace range. It follows from the actual scalar on the torsion at $r$, the extra determinant congruence modulo $M^2$, and the factorization of Frobenius minus its scalar through multiplication by each $\ell^a\parallel M$ in the reduced endomorphism ring. The class value is used only to the *first* power of $r$. These facts and the uniform height bound below are the ring-class theorem, [the full-layer ring-class theorem](R2119-one-full-lowered-hecke-integer-and-the-ring-class-obstruction-at-every-split-pole.md), §§3–4.

Choose **any** subset $\mathcal T$ of the split poles in that trace range and put $\mathcal F=\{f_r:r\in\mathcal T\}$, with repetitions removed. Then the entire weighted mass outside $\mathcal T$ satisfies
$$
 \log^+\!\frac{H}{H_{\rm out}(\mathcal T)+C_0}
 \ \le\ C\left(1+\min\{4\log(2M),\max_{f\in\mathcal F}\lambda_f\}
     +\frac{\log\log(3M)}{\log(2M)}
                    \sum_{f\in\mathcal F}\lambda_f\right).          \tag{5}
$$
Use zero for the empty maximum. Indeed the product of the distinct $r\in\mathcal T$ divides $\prod_{f\in\mathcal F}|W_f|$, even if many choose the same order. Each $r$ is at least $(M-1)^2$ and strictly less than $M^4/16$. Thus
$$
  |\mathcal T|\ll \frac{\sum\lambda_f}{\log(2M)},\quad
  \sum_{r\in\mathcal T}\log\log r\ll
       \frac{\log\log(3M)}{\log(2M)}\sum\lambda_f,\quad
  \log R_{\mathcal T}\le\min\{4\log M,\max_{f\in\mathcal F}\lambda_f\}.
$$
Putting these into (1) proves (5). In particular, when the mass outside chosen orders is at most $H^{1-\delta}$ and $H$ is sufficiently large, $\delta\log H-O(1)$ is bounded by the right side of (5). If $\log H\ge C_\delta\log(2M)$ with $C_\delta$ sufficiently large, this forces
$$
       \sum_{f\in\mathcal F}\lambda_f
        \gg_\delta \frac{\log H\,\log(2M)}{\log\log(3M)} .          \tag{6}
$$
The charge in (6) runs over distinct actual endomorphism orders of the same $F$. Equations (5)–(6) involve no hypothesized upper bound for $v_r(G)$ in terms of $v_r(W_f)$.

## 4. Growing conductor thresholds and an optional inert window

The uniform class-polynomial height bound is
$$
 \lambda_f\ll f\prod_{\ell\mid f}(1+1/\ell)\left(1+h(j(F))+\log(2f)\right).
$$
For $y\ge1$ put $A_F(y)=y^2(1+h(j(F))+\log(2y))$. Then
$$
               \sum_{1\le f\le y}\lambda_f\ll A_F(y).               \tag{7}
$$
Indeed $\prod_{\ell\mid f}(1+1/\ell)=\sum_{e\mid f}\mu^2(e)/e$ and
$\sum_{f\le y,\ e\mid f}f\le y\lfloor y/e\rfloor\le y^2/e$, so the relevant sum is at most $y^2\sum_e e^{-2}$. This bound charges each integer conductor only once.

Take $\mathcal T_y=\{r\mid Y:r\ {\rm split},\ 4\sqrt r<M^2,\ f_r\le y\}$. A uniform bound independent of $M$ in the exponent is
$$
              H_{\rm out}(\mathcal T_y)+C_0\ge H\exp[-C A_F(y)].    \tag{8}
$$
For example use (5) with $\max\lambda_f\le\sum\lambda_f$; the quotient $\log\log(3M)/\log(2M)$ is bounded. Directly from (1), one may use $s\log c\ll\sum_{r\in\mathcal T_y}\log r$, $\sum\log\log r\le\sum\log r$ and $\log R_{\mathcal T_y}\le\sum\log r$. The product of *distinct* primes bounds that last sum by (7). This verifies the dependence of the exponent in (8), including the product of logarithms in the external theorem.

For fixed $S$, any $0<\delta<1$, and all sufficiently large $H$ effectively in $S,\delta$, at least $H^{1-\delta}$ of $H$ is carried by
$$
   r\ {\rm inert}\quad\text{or}\quad
   r\ {\rm split},\qquad
   r\ \ge\ c_{S,\delta}M^2
                   \min\{M^2,\log H/\log\log H\}                    \tag{9}
$$
where the size inequality modifies only the split alternative. In (8) take
$y=\max(1,\lfloor c'_{S,\delta}\sqrt{\log H/\log\log H}\rfloor)$.
The possible $F$ form one effective finite list. Hence $CA_F(y)\le(\delta/2)\log H$ after reducing $c'_{S,\delta}$ and enlarging the lower threshold. Outside $\mathcal T_y$, split primes satisfy either $r\ge M^4/16$ or $r>d M^2 y^2/4$ by (4). This proves (9), with its full valuation weights. Formula (5) gives a larger admissible $y$ whenever
$$
 C\log(2M)+C A_F(y)\,\frac{\log\log(3M)}{\log(2M)}
                      \le(\delta/2)\log H .                          \tag{10}
$$

To require large inert primes as well, take any $L_0\ge0$ and enlarge $\mathcal T_y$ by all genuine inert primes $r\le M L_0-1$. When $L_0=0$ there are none. They satisfy $r\equiv-1\bmod M$ and $M\mid a_r(F)$. Therefore their number is at most
$$
 t=\#\{1\le j\le L_0:\ r=jM-1\text{ is prime, inert in }k,\ 
 F\text{ good at }r,\ M\mid a_r(F)\}\ \le\lfloor L_0\rfloor .
$$
When $2\sqrt{M L_0}<M$ the trace test requires the exact integer zero. Counting also the inert terms in (1) proves for this enlarged set
$$
 \log^+\!\frac{H}{H_{\rm out}+C_0}\ \le\
 C\left[1+\log(2M(1+L_0))+
      t\log\log(3M(1+L_0))+
       A_F(y)\frac{\log\log(3M)}{\log(2M)}\right].                 \tag{11}
$$
The maximum prime costs at most $4\log M+\log(1+L_0)$, and each of the $t$ possible inert primes costs at most $\log c+6\log\log(3M(1+L_0))$. If the right side of (11) is at most $(\delta/2)\log H$, at least $H^{1-\delta}$ of mass (for $H$ sufficiently large in $\delta,C_0$) lies in inert primes $r>ML_0-1$ or split primes satisfying $r\ge\min(M^4/16,dM^2y^2/4)$. Formula (11) also holds with any particular collection of the split primes in (5), replacing $A_F(y)$ by the sum over its *actual* distinct orders, and with $t$ replaced by the actual number of selected inert primes. One can further take the minimum with (2) for the cardinality of a split subset when the primes in it have a specified size ceiling.

For a single $p$ and $D=D_p$ varying with $B$, the dichotomy proved in the ring-class theorem, §4, is effective: for each $\epsilon>0$, either $\log p\ll_\epsilon D^{1+\epsilon}$ or $B[p]\simeq F[p]$ for a non-CM rational $F$ of conductor dividing $256D$ with $h(j(F))\ll 1+D\log(2D)$. The latter $F$ has good reduction at the genuine poles, which divide neither $2$ nor $D$ by the good reduction of $B$ there. In this alternative (5)–(8) and (11) apply with $M=p$ and one can replace $A_F(y)$ in their upper costs by $C y^2(1+D\log(2D)+\log(2y))$. The local equal-trace range and the first alternative of this dichotomy are both retained.

Finally, for fixed $S,y$ the primes supporting $\mathcal T_y$ lie in one fixed finite set: take the prime divisors of the products of $|W_f(F)|$ for every $F$ in the finite list and every $f\le y$, over the five fields if needed. Theorem 2.4(i) of Bugeaud–Evertse–Győry, with degree three and nonzero discriminant, gives the stronger fixed-set bound $H_{\rm out}(\mathcal T_y)\ge(1/3-\epsilon)H-O_{S,y,\epsilon}(1)$. This last constant need not be effective. The effective moving-set estimates use Theorem 2.5 throughout. They apply even if an arbitrarily large power of one low prime divides $G$; the nonzero class integer condition on its own controls only its support.

## 5. Original height and arbitrary supported coefficient powers

Let $T=\max(|X|,|Z|)$ and $J=j(E)$. The fixed degree-six map of the bare-cubic record gives $h(J)=6\log T+O(1)$: its primitive numerator and denominator have nonzero resultant, bounded common content at a primitive pair and simultaneous archimedean maximum comparable to $T^6$. In particular the following comparison with the *full* original height, including its archimedean component, is effective:
$$
                    2H\le h(J)\le C(1+H).                              \tag{12}
$$
The left side is the exact logarithm of the original denominator. For the right side let $\alpha$ be the unique real root of $G_d(x,1)$, a cubic irrational. The two complex conjugate roots have nonzero imaginary part. On a fixed bounded interval about $\alpha$ their distances from real arguments are bounded below, and $T\asymp |Z|$ there. Fel’dman's effective refinement of Liouville's inequality gives constants $a,c>0$ for this fixed $\alpha$ with $|\alpha-X/Z|\ge c |Z|^{-3+a}$ for $Z\ne0$. Thus $|G_d(X,Z)|\gg T^a$ when $X/Z$ lies in that interval. Off the interval, compactness on the real projective line and the absence of any other real zero give $|G_d(X,Z)|\gg T^3$, including the point at infinity. All constants are effective; the latter compact bound can also be computed by polynomial inequalities on the two charts. This proves (12) uniformly over the five forms. [N. I. Fel’dman, *An effective refinement of the exponent in Liouville’s theorem*, pp. 985–1002](https://www.mathnet.ru/eng/im2114).

In particular the effective lower bounds $\gg H^{1-\delta}$ above also give $\gg h(J)^{1-\delta}$ in their stated regimes. One also obtains an asymptotic with an explicit leading coefficient and an ineffective additive constant. Roth's theorem for the one real root, with exponent $2+\epsilon$ in the same calculation, gives $H\ge (1-\epsilon)\log T-O_\epsilon(1)$ for $0<\epsilon<1$. It follows that the entire finite denominator contributes at least $(1-\epsilon)h(J)/3-O_\epsilon(1)$. For fixed $S,y$, combining this inequality with Theorem 2.4(i) as in §4 shows that the true poles outside $\mathcal T_y$ contribute
$$
            2H_{\rm out}(\mathcal T_y)
                   \ \ge\ (1/9-\epsilon)\,h(J)-O_{S,y,\epsilon}(1).
$$
Use a smaller parameter in both input inequalities to obtain the displayed coefficient. Effectivity in (12) and the effective moving-set inequalities does not rely on this asymptotic.

The bounded-loss comparison of [the bounded-loss companion theorem](R2119-a-common-elliptic-companion-after-bounded-loss-at-all-original-prime-powers.md) removes the coefficient-size and coefficient-flat assumptions in §§3–4 at fixed $S$. For an arbitrary nonempty collection of the original prime powers $p^{h_p}\mid N$ assume only $D_{p^{h_p}}\mid D=\prod_{s\in S}s$. Let $M$ denote their product and take the effective integer $C_S$ of that theorem. If $x=M/\gcd(M,C_S)>1$, its single rational non-CM $F$ is good at *every* genuine pole and $B[x]\simeq F[x]$. Formulas (4)–(11) then hold with modulus $x$ wherever the torsion modulus appears, including within the inert trace and cutoff tests. The lattice count (2) and scale $r\ge(N-1)^2$ continue to use the entire original $N$. For fixed $S$ one has $x\ge M/C_S$, so the lower size bound for the split alternative of (9) keeps its stated order in $M$, up to the effective $S$-dependent factor. If $x=1$, $M\mid C_S$ and this bounded case carries no claimed class-value comparison. For variable $D$ and $x>1$, its rational representative has $h(j(F))\ll 1+D^2\log(2D)$, and the same explicit costs (7) and (11) follow with this height and the actual $x$. No simultaneous choice of a characteristic-zero form above the full unshortened level is required.


## Dependency and scope check

The common $N$-torsion module, the inertness of every prime dividing $N$ and the exact primitive binary parameters are those of [the bare-cubic comparison](R2119-five-bare-binary-cubic-perfect-powers-and-the-original-cm-comparison-in-both-directions.md). The exact invariant and degree-six height are also given by [the three-contact-factor identity](R2119-the-real-place-and-all-three-original-cm-contact-supports.md). The equalities at a true pole of the auxiliary curve use [the rational two-isogeny theorem](R2119-a-rational-two-isogeny-at-the-original-poles-and-mandatory-residual-conductor-primes.md). In §2 the one Tate sign is shared over the complete modulus; replacing it by independently chosen signs would incorrectly weaken the lattice count. The exponent and additive constant in (1) are exactly the changing-set dependence of Bugeaud–Evertse–Győry Theorem 2.5; the ineffective fixed-set assertion uses their distinct Theorem 2.4. The effective height comparison uses Fel’dman's Theorem B, whose [original abstract and precise inequality](https://www.mathnet.ru/php/archive.phtml?jrnid=im&option_lang=eng&paperid=2114&wshow=paper) state effective positive constants for each algebraic number of degree at least three. No upper bound on a true pole multiplicity is inferred from a ring-class value that is known only to vanish modulo that prime.
