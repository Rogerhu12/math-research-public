# R2119. Supersingular reductions of the actual common companion and the census of original levels with a small pole

Use the five-field simultaneous CM records, $d=11,19,43,67,163$, $k=\mathbf Q(\sqrt{-d})$, $N$ the even gcd of the original pole orders and $B_\xi$ the particular rational curve with a rational two-isogeny constructed from the original binary cubic. All poles mentioned below are primes in the denominator of the *original* $J=j(E)$. Choose

$$
 M=\prod_{p\in\mathcal P}p^{h_p},\qquad
 p>37\ \text{distinct original exceptional primes},\quad
 1\le h_p\le v_p(N).
$$

Write $D_{P}$ for the odd residual ramification radical of that same $B_\xi[P]$, determined in [the original two-isogeny auxiliary theorem](R2119-a-rational-two-isogeny-at-the-original-poles-and-mandatory-residual-conductor-primes.md) by the valuations of $dI^2V^2$. Use any odd squarefree $D$ divisible by all $D_{p^{h_p}}$, with $S$ its prime support. For the numerics one may always use their least common multiple. The moving-support bounds below allow arbitrary further original pole primes and arbitrary divisible multiplicities.

[The bounded-loss common companion theorem](R2119-a-common-elliptic-companion-after-bounded-loss-at-all-original-prime-powers.md) gives an effective integer $C_S$ such that, with absolute effective $c,A>0$,

$$
        \log(2C_S)\le c(2D)^A,\qquad x=M/\gcd(M,C_S).
$$

When $x>1$, there is a single non-CM rational elliptic curve $F$, of conductor dividing $2^{30}D^2$, good at every actual original pole, with $B_\xi[x]\simeq F[x]$. At an inert pole $r$ the actual $a_r(B_\xi)$ is zero and $r\equiv-1\bmod N$. At a split pole the CM scalar norm bound gives $r\ge(N-1)^2$. These are the only elliptic comparison inputs for the first two conclusions.

**A computable list for each eligible original modulus.** For a non-CM rational elliptic curve $F$, write $j(F)=a/b$ in lowest terms, $b>0$. Write $\mathcal H_{-\Delta}$ for the monic ring class polynomial and $h(-\Delta)$ its degree. At real $Y\ge5$ put

$$
 U=\lfloor4\sqrt{Y/3}\rfloor,\qquad
 W_F(Y)=\prod_{\substack{0<\Delta\le U\\-\Delta\ {\rm imaginary\ order\
 discriminant}}}
 \left|b^{h(-\Delta)}\mathcal H_{-\Delta}(a/b)\right|.
$$

Use any list containing one rational elliptic curve in each non-CM rational isogeny class of conductor dividing $2^{30}D^2$. For each member form the rational primes $5\le r\le Y$ dividing $W_F(Y)$ at which $F$ has good reduction and $a_r(F)=0$; discard also $r$ split or ramified in $k$. Let $\mathcal L_{D,k}(Y)$ be the union of the integers $r+1$ thus obtained. This finite list can be built from the weight-two eigenforms and the ordinary class polynomials. Its definition ranges over rational isogeny classes; good reduction and true Frobenius trace are invariant in any one such class, including at primes dividing an isogeny degree.

If

$$
         Y<(M-1)^2,\qquad 2\sqrt Y<x,                                   \tag{1}
$$

every genuine pole $r\le Y$ has $r+1\in\mathcal L_{D,k}(Y)$ and $M\mid(r+1)$. Thus a modulus $M$ dividing none of the individual members is excluded from *any* actual record with a pole this small and with the specified container, before the original pole support is known. Divisibility of the least common multiple of the members is a weaker simultaneous integer certificate. A record with several such poles uses one and the same $F$ before taking the union. The lists and size inequalities below have no nonvanishing assumption on a class polynomial value: all those values are nonzero because $F$ is non-CM.

**Counting actual composite moduli.** There is an absolute effective $\kappa>0$ such that the following holds. For a fixed $1\le\theta<2$, let $\mathcal E_\theta(X)$ be the positive integers $M\le X$ for which *there exists* a five-field original record and an eligible container with

$$
               D\le(\log(3M))^\kappa,\qquad
        \text{some actual original pole }r\le M^\theta.
$$

Then for every $\epsilon>0$,

$$
                    \#\mathcal E_\theta(X)
                         \ll_{\theta,\epsilon} X^{3\theta/4+\epsilon}.  \tag{2}
$$

For $\theta<4/3$ this is a power saving in the count of integer moduli. The estimate counts each integer once, even when there are many original curves, poles, exponents, supports, or different eligible $S$'s.

**Counting original rational primes up to the endpoint.** Let $0\le\alpha<1$ be fixed. Let $\mathcal P_\alpha(X)$ consist of the distinct original exceptional rational primes $p\le X$ arising for some five-field input with

$$
      D_p\le(\log(3p))^\alpha,\qquad
      r\le p^{4/3}/(\log(3p))^4
               \ \text{for some actual original pole}.
$$

There is an effective bound, for all $\epsilon>0$ and $X\ge3$,

$$
  \#\mathcal P_\alpha(X)
       \ll_{\alpha,\epsilon}
          X(\log(3X))^{-3+2\alpha+\epsilon}.                            \tag{3}
$$

In particular these primes have relative density zero among all rational primes. All arguments are unconditional. This is a census of moduli or primes satisfying an existential original-curve condition; it assigns no density to rational elliptic curves or the prime factors of any individual denominator.

## 1. A supersingular integer uniform in the changing elliptic curve

For every prime $5\le r\le Y$ of supersingular reduction of $F$,

$$
       r\mid W_F(Y),\qquad
       \log W_F(Y)\ll Y^{3/4}
                       \big(1+h(j(F))+\log(2Y)\big).                    \tag{4}
$$

Kaneko's supersingular discriminant theorem for an $\mathbf F_r$-rational invariant gives a non-scalar geometric endomorphism of negative discriminant $-\Delta$, with $0<\Delta\le4\sqrt{r/3}$. Deuring CM lifting gives that the invariant is a reduction of one of that order's singular moduli; equivalently use the criterion in Elkies as below. If one uses the optimal order of the quadratic subalgebra of the geometric endomorphisms, its absolute discriminant can only decrease by a square index and it is included as well. Here $r$ is a rational prime and the actual $F/\mathbf Q$ has genuine good reduction, so its invariant is in $\mathbf F_r$, rather than just its quadratic extension. Good reduction gives $r\nmid b$. This proves the first assertion. See Kaneko, [*Supersingular j-invariants as singular moduli mod p*, Theorem 1](https://www2.math.kyushu-u.ac.jp/~mkaneko/papers/06supersingular_j_invariants.pdf), Osaka J. Math. 26 (1989), 849–855, and Elkies, [Distribution of supersingular primes, pp. 129–131, observation, Kaneko's theorem and Theorem B](https://www.numdam.org/article/AST_1991__198-199-200__127_0.pdf#page=5). We require the height-uniform form of the product estimate, which can be obtained directly.

Each complex singular modulus of discriminant $-\Delta$ is $j((-B_0+i\sqrt\Delta)/(2A_0))$ for a reduced primitive positive binary quadratic form $[A_0,B_0,C_0]$, counted just once with the standard boundary choices. Using all triples with $1\le A_0\le C_0,\ |B_0|\le A_0,\ \Delta=4A_0C_0-B_0^2\le U$ only enlarges an upper bound of nonnegative contributions. These conditions give $A_0\le\sqrt{U/3}$. For each $A_0$ there are at most $2A_0+1$ choices of $B_0$ and at most $1+(U+A_0^2)/(4A_0)$ choices of positive $C_0$, altogether $O(U)$ triples. The modular invariant on the closed standard fundamental region satisfies $\log^+|j(z)|\le c_0+2\pi\operatorname{Im}z$, with an effective absolute $c_0$. For example $e^{2\pi i z} j(z)=E_4(z)^3\prod_{n\ge1}(1-e^{2\pi i n z})^{-24}$ has a uniform absolute bound for $\operatorname{Im}z\ge\sqrt3/2$ by the absolutely convergent Fourier series and product. Each root contributes at most

$$
        \log|a-bj(z)|\le h(j(F))+\log 2+c_0+\pi\sqrt U/A_0 .
$$

Summing the nonnegative right side over the triples gives
$O(U^{3/2}(1+h(j(F))+\log(2U)))$; here the harmonic sum over $A_0$ pays the single logarithm. This proves (4). In particular the number of genuine supersingular primes at most $Y$, uniformly in $F$, is

$$
       \ll Y^{3/4}\left(1+\frac{h(j(F))}{\log(2Y)}\right).             \tag{5}
$$

Indeed primes above $\sqrt Y$ contribute at least $\tfrac12\log Y$ each to (4), and the remaining rational primes are at most $\sqrt Y$ in number. The proof is effective and includes small $Y$ by an absolute adjustment.

Under (1), any actual original $r\le Y$ is inert by the split lower bound, so $x\mid a_r(F)$. The original congruence $r\equiv-1\pmod N$ also gives $(r,M)=1$, so comparison of the actual unramified torsion Frobenius at this pole is legitimate. The second strict inequality in (1) and Hasse give $a_r(F)=0$ as an integer. Since these odd primes are $>3$, supersingularity follows. Applying (4) and the original $r\equiv-1\bmod N$ proves the claimed list. To see explicit effectivity of the class list, enumerate the rational primitive weight-two newforms of trivial character whose levels divide the displayed integer by modular symbols; each corresponds by Eichler–Shimura to a rational elliptic isogeny class. Equivalently enumerate integral models up to a bound on their rational invariant, using the effective conductor height bound below and the finite allowable twist classes, checking good reduction and traces. Replacing by any rational representative in the same class cannot change the good supersingular prime set, so an integral lattice chosen for a particular torsion isomorphism need not be recovered in this enumeration.

## 2. Counting possible original moduli without sampling their prime divisors

Shrink $\kappa$ once so that $A\kappa\le1/4$ and $\kappa\le1/32$, where $A$ is the absolute exponent in the bounded-loss theorem. Work on a dyadic interval $X<M\le2X$, with $X$ sufficiently large; small moduli are absorbed effectively. For $D\le(\log(6X))^\kappa$, the loss satisfies $\log C_S\ll(\log(6X))^{1/4}$, hence $x\ge M\exp(-O((\log(6X))^{1/4}))$. For each fixed $\theta<2$ conditions (1) follow with $Y=(2X)^\theta$. In particular $x>1$ and we always use a real common companion provided by the theorem.

We count *all possible* curves to make the bound independent of the original record. At a fixed $D$ and level $L_*=2^{30}D^2$, the number of rational isogeny classes of conductor dividing $L_*$ is at most $\dim S_2(\Gamma_0(L_*))\ll_\epsilon D^{2+\epsilon}$, since each rational newform contributes to this single full space by degeneracy. The standard index formula bounds its dimension by $O(1+L_*\prod_{\ell\mid L_*}(1+1/\ell))$. The effective conductor height bound $h(j(F))\ll 1+L_*\log(2L_*)$ used in the bounded-loss theorem follows from Murty–Pasten [Modular forms and effective Diophantine approximation, Theorem 7.1](https://people.math.harvard.edu/~hpasten/preprints/modabcJNT.pdf), with the explicit elliptic height comparison. In particular when $D\le(\log(6X))^\kappa$ the ratio $h(j(F))/\log Y$ is bounded absolutely for $Y\asymp X^\theta,\ 1\le\theta<2$, and likewise for $Y\asymp X^{4/3}/\log^j X,\ j\le4$. Summing over *integers* $D\le(\log(6X))^\kappa$, not treating an arbitrary set of primes as a single exploding level, gives $O_\epsilon((\log(6X))^{3\kappa+\epsilon})$ possible classes. Thus by (5) there are at most

$$
 O_\epsilon\big((\log(6X))^{3\kappa+\epsilon}Y^{3/4}\big)              \tag{6}
$$

different primes $r\le Y$ that can work for some such record. The five choices for the true field introduce at most an absolute factor. Because the full original modulus $M$ divides $r+1$, each $r$ contributes at most the divisor count $\tau(r+1)\ll_\eta Y^\eta$. For $Y=(2X)^\theta$, absorption of logarithms and choice of $\eta$ prove the dyadic (2). Summing over consecutive dyadic intervals proves its cumulative version.

If the displayed $M$'s are *prime powers*, there is a sharper endpoint estimate even for variable exponents:

$$
 \#\{P\le X:\ D_P\le(\log(3P))^\kappa,\
       \text{an actual original pole }r\le P^{4/3}/(\log(3P))^2\}
 \ll_\epsilon X(\log(3X))^{-3/2+3\kappa+\epsilon}.                    \tag{7}
$$

All $P=p^h$ here are actual supported powers and $p>37$. On $X<P\le2X$, let $Y=C X^{4/3}/(\log(3X))^2$ with a fixed sufficiently large $C$. For large $X$, if $r\le Y$ then $r+1<X^2$. It cannot be divisible by two distinct prime powers $P,P'$ in this interval: different underlying primes give product $>X^2$, and different powers of the same underlying prime differ by a factor at least 41. Thus (6) applies with no divisor-function loss. Since $\kappa\le1/32$, the exponent in (7) is strictly less than $-1$ for small $\epsilon$. Bounds of this form sum over dyadic intervals with the same power of the logarithm: the contribution at most $X^{1/2}$ is absorbed trivially, and the rest has logarithm comparable to $\log X$ and geometrically summable lengths.

The wider single-prime range (3) comes from the residual dichotomy in [§4 of the full Hecke and ring-class theorem](R2119-one-full-lowered-hecke-integer-and-the-ring-class-obstruction-at-every-split-pole.md). For any fixed $\eta>0$, it gives

$$
 \log p\ll_\eta D_p^{1+\eta}
 \quad\hbox{or}\quad
 B_\xi[p]\simeq F[p]\text{ for a rational non-CM }F,\quad
 N_F\mid256D_p,\quad h(j(F))\ll1+D_p\log(2D_p).
$$

For $D_p\le(\log(3p))^\alpha$ the first alternative fails effectively for sufficiently large $p$: choose $\eta>0$ such that $\alpha(1+\eta)<1$. This includes $\alpha=0$, and handles the possibility that the coefficient prime was in the residual support. All actual poles $r$ are good for $F$, since $r\nmid 2D_p$ from the good reduction of $B_\xi$ there. For $X<p\le2X$ take $Y=C X^{4/3}/(\log(3X))^4$. Then $Y<(p-1)^2$ and $2\sqrt Y<p$ for large $X$, so once again a pole $r\le Y$ is genuinely inert and supersingular for that $F$. All possible classes as $D_p\le(\log(6X))^\alpha$ varies number $O_\epsilon((\log(6X))^{2\alpha+\epsilon})$: now at each given $D$ the dimension is $O_\epsilon(D^{1+\epsilon})$ from $N_F\mid256D$. Their heights are $O_\alpha(1+(\log(6X))^\alpha\log\log(10X))=o_\alpha(\log X)$. Uniformly (5) therefore gives $O(Y^{3/4})$ possible primes per class. Each $r+1<X^2$ is divisible by at most one target prime in $X<p\le2X$. This proves (3) after dyadic summation. Take, for instance, any $0<\epsilon<2-2\alpha$ and apply the prime number theorem to obtain the stated relative density.

There is also a mixed version of (2) when the support hypothesis is required at just one sufficiently large prime factor of $M$. Fix $0\le\alpha<1,\ 1\le\theta<2$. Suppose $M$ has an actual prime divisor $p_*$ with $2M^{\theta/2}<p_*$ and $D_{p_*}\le(\log(3p_*))^\alpha$. The number of distinct such $M\le X$ that occur with an actual pole $r\le M^\theta$ satisfies the same bound $O_{\theta,\alpha,\epsilon}(X^{3\theta/4+\epsilon})$. Indeed $r<(M-1)^2$ for large $M$, and $2\sqrt r<p_*$. Thus the full original congruence still gives $M\mid r+1$, while the residual comparison at the one specified eligible factor alone makes $F$ supersingular at this same $r$. The preceding $(\log X)^{2\alpha+o(1)}$ enumeration bounds all possible residual companions on the interval, and $\tau(r+1)$ counts all $M$ without requiring any property at their other prime factors. The existence of a deterministic certificate (1) for individual inputs, and the census estimates (2), (3), (7), do not exclude every sufficiently large individual $M$.


## 3. Scope, primary-source check, and reproducible counting audit

The statement is about the actual five-field simultaneous-CM input and the actual auxiliary curve constructed from it. The integer modulus is counted only after an original curve, its genuine pole, and its residual conductor container exist. No distribution hypothesis for the prime factors of a fixed denominator is used. No statement bounds every individual original modulus.

The root reviewer read the complete 15,177-character frozen proof (blob `321665571dc4ce3b82b632e7453ca898f4b40c63`) and independently checked Kaneko's author-hosted Theorem 1 and proof, and Elkies's published discussion and Theorem B on pp. 129–131. Kaneko supplies the bound $\Delta\le4\sqrt{r/3}$ for an invariant in the prime field, with possibly nonmaximal imaginary quadratic orders included. The root review independently checked the height-uniform product estimate using all reduced-form triples, including the nonnegative majorant needed when individual logarithms are negative. Both independent mathematical reviewers read the full frozen proof; their checks included the dependence on the moving conductor and the endpoint exponents.

For clarity, the arithmetic of the three counts is:

| Actual inputs on $X<m\le2X$ | Number of possible rational isogeny classes | Pole cutoff $Y$ | Number of possible moduli attached to one pole | Result before dyadic summation |
| --- | --- | --- | --- | --- |
| Composite $M$, $D\le(\log(3M))^\kappa$ | $O((\log X)^{3\kappa+\epsilon})$ | $(2X)^\theta$ | $\tau(r+1)\ll_\eta Y^\eta$ | $O(X^{3\theta/4+\epsilon})$ |
| Prime power $P$, $D_P\le(\log(3P))^\kappa$ | $O((\log X)^{3\kappa+\epsilon})$ | $C X^{4/3}/(\log X)^2$ | At most one | $O(X(\log X)^{-3/2+3\kappa+\epsilon})$ |
| Prime $p$, $D_p\le(\log(3p))^\alpha$, $\alpha<1$ | $O((\log X)^{2\alpha+\epsilon})$ | $C X^{4/3}/(\log X)^4$ | At most one | $O(X(\log X)^{-3+2\alpha+\epsilon})$ |

Here each $\epsilon$ may be shrunk internally. The conductor height divided by $\log Y$ is uniformly bounded in the first two rows and tends to zero in the last row; it must not be counted as another free power of the number of conductor containers. In the two endpoint rows, $r+1<X^2$ and the full original congruence prohibit two distinct eligible prime powers in $(X,2X]$. The mixed version uses the small residual radical only at its one stated prime factor; all other factors enter only through the original divisibility $M\mid r+1$.

These are effective deterministic certificates and unconditional census estimates. The arbitrary growing-residual-radical and large-pole cases remain in [open.md](../open.md) and [GAPS.md](../GAPS.md).
