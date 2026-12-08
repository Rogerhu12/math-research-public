# A common elliptic curve after bounded loss at every coefficient prime, with a polynomial logarithmic cost for the residual support

**Status and scope.** Proven for the original simultaneous modulus in the five-field branch, including every depth at a fixed original prime and non-flat multiplicative coefficient primes. Source ce80f12ce72c62b44d8254d708c2bb1dfcdaef29, 21294 characters, was read completely by root and height. The loss is an explicit integer depending on the actual residual support container; the support-free absolute uniformity problem remains open in this work. Session Astra-serre-272e3495-20261206, 2026-12-08 UTC.

Let $B=B_\xi$, $N$, the five $k=\mathbf Q(\sqrt{-d})$, the odd residual discriminant radicals $D_P$, the container $S$, $D=\prod_{s\in S}s$, and $M=\prod_{p\in\mathcal P}p^{h_p}$ be as in the two preceding results. Thus each $p>37$ is an actual original exceptional prime, $P=p^{h_p}\mid N$ and

$$

                              D_P\mid D .                               \tag{1}

$$

The set $\mathcal P$ is nonempty, its members are distinct, and a coefficient prime can be a non-flat multiplicative place of $B$. We use the actual auxiliary curve theorem [with its actual-curve proof](R2119-a-rational-two-isogeny-at-the-original-poles-and-mandatory-residual-conductor-primes.md), the coefficient-flat deformation and ring-class proof [at the coefficient-flat layers](R2119-one-full-lowered-hecke-integer-and-the-ring-class-obstruction-at-every-split-pole.md), and the fixed-weight Selmer deformation at the remaining coefficient primes [at every remaining layer](R2119-weight-two-selmer-deformations-and-squared-jacobian-orders-at-all-original-poles.md).

There is an effectively computable positive rational integer $C_S$, depending only on $S$, such that for absolute effective constants $c,A$,

$$

                       \log(2C_S)\le c(2D)^A .                         \tag{2}

$$

Define one canonical surviving level from the actual whole product,

$$

                       M_*=\frac{M}{\gcd(M,C_S)} .                    \tag{3}

$$

If $M_*>1$, there is a **single non-CM elliptic curve** $F/\mathbf Q$ of conductor dividing $L_* = 2^{30}D^2$, good at **every** true pole of the original $j(E)$, with

$$

                              B[M_*]\simeq F[M_*].                      \tag{4}

$$

One may take $F$ from a finite computable list depending only on $S$. We do not require all the underlying primes to exceed a bound depending on $S$. The bounded loss in (3) concerns their product, including arbitrarily high powers of any of the finitely many coefficient primes at which different characteristic-zero systems are congruent. If $M_*=1$, $M\mid C_S$.

At a split true pole $r$ with $4\sqrt r<M_*^2$, put $v_r=|(\pi_r-\bar\pi_r)/\sqrt{-d}|$ for the Frobenius of the original CM companion. Then $M_*\mid v_r$ and $F_r$ is ordinary of endomorphism ring $\mathcal O_f$ for some $f\mid v_r/M_*$. In particular, writing $j(F)=a/b$ in lowest terms,

$$

 \prod_{\substack{r\ {\rm true,\ split}\\4\sqrt r<M_*^2,\ v_r/M_*\le y}}r
    \;\biggm|\;\prod_{1\le f\le y}\left|
          b^{h(-df^2)}\mathcal H_{-df^2}(a/b)\right|,\qquad y\ge1.    \tag{5}

$$

Here $\mathcal H$ is the ring class polynomial and none of the integers on the right is zero. At an inert true pole $r$, $M_*\mid a_r(F)$, so $a_r(F)=0$ if $2\sqrt r<M_*$. For each fixed $S$ and any $\epsilon>0$ *every* split true pole satisfies effectively

$$

                       r\gg_{S,\epsilon}M^2(\log(2M))^{2-\epsilon}.   \tag{6}

$$

For a container of any size there is the effective tradeoff

$$

       D^2\left(1+\frac{\sqrt r\,\gcd(M,C_S)}{M}\right)
                    \gg_\epsilon(\log(2M))^{1-\epsilon} .              \tag{6a}

$$

In particular the coefficient loss in this inequality can be tested on $M$ itself. There is also an absolute effective $\kappa>0$ for which the following estimate is uniform as the container varies:

$$

 \boxed{\quad D\le(\log\log(3M))^\kappa
        \ \Longrightarrow\quad
        r\gg_\epsilon M^2(\log(2M))^{2-\epsilon}
        \quad\hbox{at every split true pole }r .\quad}                \tag{7}

$$

In particular one can take $D=\operatorname{rad}(\operatorname{lcm}_{p\in\mathcal P}D_{p^{h_p}})$. These assertions do not assume anything about the distribution of the primes of the original denominator. They give a pointwise restriction whenever it has a split prime.

## 1. Integral separation in the common weight-two space

Write $L=2^{20}D^2$. At each $p$ the preceding two proofs realize the actual torsion, possibly twisted by one of the Dirichlet characters $\kappa_p$ of conductor dividing 32 and order dividing eight, as an Artinian specialization of a reduced finite Hecke order $T$ over a coefficient DVR $\mathcal O$. All its characteristic-zero systems are distinct embedded weight-two normalized newforms of levels dividing $L$. At a coefficient-flat layer the character is trivial and we take the covariant dual of the universal representation in order to use the usual arithmetic Frobenius traces. At a non-flat layer the representation is already covariant. In either case the specialization is the true $B[P]\otimes\kappa_p$. The good Hecke operators $T_n$, for $(n,pL)=1$, and the determinants of the universal representation belong to this order. For a possible temporary omission of good primes in a presentation, one uses the universal Frobenius traces (or their covariant duals); they equal the listed tuples componentwise. In the Selmer case good diamond operators occur in the order; in the coefficient-flat case the characteristic-zero determinant is fixed. Thus the usual prime-power recurrences give the whole tuple of $a_n$ for such $n$. Scalar extension can be chosen large enough to split the finite collection of coefficient fields in the chosen $p$-adic embedding. The order is an algebra of tuples in a finite product of copies of $\mathcal O$, containing the diagonal $\mathcal O$.

We construct a single **rational integer** $C_0=C_0(S)$ which works for all these residual localizations and all $p$, without estimating any abstract congruence ideal. List $\mathscr F$, the distinct embedded normalized cuspidal weight-two newforms with level dividing $L_*$, for all characters, counting all embeddings of their eigenvalue fields once. In particular this list includes the components of every $T$. It also includes the primitive newforms obtained from these components by $\kappa_p^{-1}$-twisting. Indeed the dyadic Artin conductor exponent increases by at most twice the character exponent, thus at most ten, and nothing changes at other finite primes. Equivalently one can use the conductor bound for a Dirichlet twist of a newform. The total number $g_*$ of embedded systems is at most $\dim S_2(\Gamma_1(L_*))\ll L_*^2$. We include all divisor levels through the same ambient old/new space. The two coefficients fields of any pair have individual degrees at most $g_*$.

For distinct $f,g\in\mathscr F$ there are two coprime positive integers $n_1,n_2$, both prime to $L_*$, such that $a_{n_i}(f)\ne a_{n_i}(g)$. They can be found effectively with $n_i\le c L_*^{A_1}$ for absolute constants. Here are details also used for the prime witnesses below. Removing all Euler factors of an eigenform at the primes dividing $b$ gives a cusp form on a level dividing $L_*\operatorname{rad}(b)^2$ if one starts at level dividing $L_*$. At each prime $s$ multiply the formal Dirichlet series by the inverse local Euler factor. On modular forms this is $f-a_s(f)f(sz)+\chi_f(s)s f(s^2z)$ at a good prime, with the one-term or trivial modification at a bad one. The operations at different primes commute. The resulting Fourier coefficients at integers prime to $b$ are unchanged; all others vanish. Equivalently remove only from the original primitive form before regarding it as an oldform on the ambient level. Strong multiplicity one makes the depleted expansions of distinct normalized newforms distinct, since they still differ at infinitely many good Hecke places. The characteristic-zero Sturm bound for weight two on $\Gamma_1(L_*\operatorname{rad}(b)^2)$ is $O((L_*\operatorname{rad}(b)^2)^2)$, by the index formula. This bound applies also to the differences of forms of different characters via the full $\Gamma_1$ group. First take $b=L_*$ to obtain $n_1$; take $b=L_* n_1$ to obtain $n_2$ prime to $n_1$. Each step is polynomial in $L_*$, with a fixed number of steps. These arguments use the usual vanishing-order bound (Sturm/valence) at a cusp in characteristic zero, and do not presume that the first unequal coefficient is a prime coefficient when the characters differ.

For each ordered pair and both choices include in $C_0$ the positive absolute value of the rational norm of the nonzero algebraic integer $\delta_{f,g,i}=a_{n_i}(f)-a_{n_i}(g)$ from its own field. A product of these integers suffices, with an empty product interpreted as one. Its logarithm is bounded by an absolute polynomial in $L_*$. In fact the fields $\mathbf Q(\delta_{f,g,i})$ have degree at most $g_*^2$; this uses the compositum for *that pair*, not the large compositum of the entire list. All complex conjugates of $a_n$ at $(n,L_*)=1$ have absolute value at most $\tau(n)\sqrt n$, by the good Euler factors and the Weil bound. There are at most $2g_*^2$ factors, each with logarithmic norm $O(g_*^2\log(2L_*))$.

Identify the embedded component subset of an arbitrary one of the local orders $T$ above with $\mathscr F_T\subset\mathscr F$; include the corresponding $p$-adic embedding of all coefficients. For each pair $f\ne g$ choose its $n_i$ not divisible by $p$, which is possible since the two choices are coprime. The following identity of tuples gives the primitive coordinate idempotent over the fraction field:

$$

    e_f=\prod_{\substack{g\in\mathscr F_T\\g\ne f}}
             \frac{T_{n_i}-a_{n_i}(g)}
                        {a_{n_i}(f)-a_{n_i}(g)} .

$$

Each numerator belongs to $T$. Each corresponding rational norm in $C_0$ is divisible by its algebraic integer denominator in the ring of all algebraic integers, because it is the product of that integer and its other conjugates. Multiplying the displayed identity by $C_0$ therefore gives $C_0 e_f\in T$. This remains true even in ramified coefficient extensions and after dropping any number of components in a given localization.

For the actual map $\varphi:T\longrightarrow\mathcal O/P\mathcal O$, let $c_p=v_p(C_0)$, and put $m_p=p^{\max(0,h_p-c_p)}$. If $h_p>c_p$, the elements $\alpha_f=\varphi(C_0e_f)$ sum to $C_0$, so for some $f$ the valuation of $\alpha_f$, normalized by $v_p(p)=1$, is at most $c_p$. This is well-defined for this factor since $c_p<h_p$. For **every** $t\in T$,

$$

                     \alpha_f\,(\varphi(t)-t_f)=0\bmod P .

$$

It follows that $\varphi(t)\equiv t_f\bmod m_p\mathcal O$ for all $t$ and the *same* characteristic-zero component $f$. This applies in particular to every entry of the universal representation, and hence to the traces and determinants of every group element. Define $f'=f\otimes\kappa_p^{-1}$ with its primitive level understood. For $m_p>1$, the covariant determinant of $f'$ is the cyclotomic character times its finite nebentype $\chi$, and $\chi(\sigma)\equiv1\bmod p\mathcal O$ for every $\sigma$. Since $p>2$, no nontrivial finite-order element of $\overline{\mathbf Q}_p^\times$ belongs to $1+p\overline{\mathbf Z}_p$: roots of order prime to $p$ reduce injectively, and $v_p(\zeta_{p^a}-1)=1/(p^{a-1}(p-1))<1$. Hence $f'$ has **trivial** character. This argument uses the ideal $p\mathcal O$, which is stronger than the maximal ideal in a ramified coefficient DVR. We now have the common good traces of the actual untwisted $B$ and this one $f'$ modulo $m_p$.

## 2. Simultaneous integral tests for rationality and the common isogeny class

For every pair of distinct embedded forms $f,g\in\mathscr F$ both of trivial character, take three distinct good rational primes $\ell_{f,g,j}\nmid L_*$ at which their prime coefficients differ. They too may be found effectively with $\ell_{f,g,j}\ll L_*^{A_2}$ for fixed absolute $A_2$. Run the depletion/Sturm procedure above with $b=L_*$ times the previously selected primes, at each step starting from the original forms. An unequal coefficient $a_n$ prime to $b$ must have a prime divisor $\ell$ with unequal $a_\ell$: all divisors are good, Hecke coefficients are multiplicative, and both prime-power recurrences have the same trivial character. Remove that $\ell$ in the next step. Three steps is a fixed polynomial bound. Let $\mathcal W$ be the union of these witnesses.

For $\ell\in\mathcal W$ set

$$

           \mathcal U_\ell=
          (\mathbf Z\cap[-2\sqrt\ell,2\sqrt\ell])\ \cup\ \{-(\ell+1),\ell+1\}.

$$

Form an integer $C_1(S)$ by multiplying, for these $\ell$, all $f'\in\mathscr F$ of trivial character and all $u\in\mathcal U_\ell$, the *nonzero* absolute norms of $a_\ell(f')-u$ from their own fields. Its logarithm too is bounded by a fixed polynomial in $L_*$: there are $O(g_*^2)$ witnesses, at most $g_*$ systems, $O(1+\sqrt\ell)$ choices of $u$, and each norm has degree at most $g_*$ and logarithm $O(g_*\log(2\ell))$. Zero differences are omitted deliberately.

At $\ell\in\mathcal W$ distinct from $p$, (1) makes $B[P]$ unramified. The comparison with $f'$ gives $a_\ell(f')\equiv u_\ell(B)\bmod m_p\mathcal O$, for the single actual integer $u_\ell(B)\in\mathcal U_\ell$. Specifically it is the good-reduction trace, or the multiplicative sign times $\ell+1$. These are odd primes outside $2S$, and the auxiliary $B$ is semistable there, so there are no further alternatives. If the difference is nonzero, $m_p$ divides its rational norm as an integer: at the chosen coefficient-field prime its normalized valuation is at least $v_p(m_p)$, and all the other valuations are nonnegative. Thus if $m_p\nmid C_1$, the comparison is exact at every one of these witnesses different from $p$. A nonrational $f'$ differs from a coefficient-field conjugate in $\mathscr F$, and a witnessed unequal coefficient for that pair is a nonrational $a_\ell(f')$; one can choose $\ell\ne p$. This contradicts the exact rational integer comparison. Consequently $f'$ is rational. The Eichler–Shimura elliptic curve $F/\mathbf Q$ in its rational isogeny class has conductor dividing $L_*$.

For any representative curve in this class, $B[m_p]\simeq F[m_p]$. Indeed their traces agree modulo $m_p$ on the entire Galois group by §1, and their residual semisimplifications match by Brauer–Nesbitt. The true $B[p]$ is absolutely irreducible; hence the residuals are actually isomorphic. Over $\mathbf Z/m_p$ the trace comparison descends integrally, as one sees by taking four group matrices spanning $M_2(\mathbf F_p)$ and lifting. Their trace Gram matrix is invertible for the perfect trace pairing, the two sets of matrices therefore each form a basis of $M_2(\mathbf Z/m_p)$, and the matching pair and triple product traces identify the two matrix algebras and all Galois elements. Their algebra isomorphism is inner over the local ring. Equivalently one may use integral irreducible pseudorepresentation uniqueness. If $F$ had CM its residual representation at $p>37$ could not be all of ${\rm GL}_2(\mathbf F_p)$. For example, over its quadratic multiplication field its $p$-adic images commute (they are in a quadratic algebra), hence their reductions commute, whereas any index-at-most-two subgroup of ${\rm GL}_2(\mathbf F_p)$ contains nonabelian ${\rm SL}_2(\mathbf F_p)$. Thus $F$ is non-CM even for a fixed small coefficient prime in the allowed range.

Choose one rational elliptic representative for every rational trivial-character form in the fixed list. This finite choice is effective, e.g. via modular symbols, or by enumerating elliptic curves and verifying conductor and the finite Sturm bound for the newform until a representative of each class is obtained. Form $C_2(S)$ by multiplying over the chosen curves and their multiplicative primes $s\in S$ all positive integers $v_s(\Delta_{F,\min})$. It satisfies the same polynomial logarithmic estimate. At such a prime $v_s(\Delta_{F,\min})=-v_s(j(F))\le h(j(F))/\log s$, and Murty–Pasten Th. 7.1 together with the explicit Silverman comparison gives $h(j(F))\ll 1+L_*\log(2L_*)$, as in the preceding split ring-class proof. There are at most $g_*$ curves and $\omega(D)$ primes per curve. The contribution to $\log(2C_2)$ therefore has the asserted bound.

Take

$$

                       C_S=C_0 C_1 C_2 .

$$

This proves (2), and avoids using a least common multiple of all integers below an exponential threshold. Retain precisely the coefficient primes with $m_p\nmid C_1C_2$. Their full $m_p$-modules admit the preceding rational comparisons. For two different surviving primes $p,p'$, unequal rational isogeny classes would give three witnesses for those two forms. One $\ell$ is distinct from both coefficient primes. At that prime both coefficients are exactly the same $u_\ell(B)$, contradicting their stipulated inequality. Hence all surviving factors compare to the same rational $F$. The numerator $p$-part of $M_*$ is nontrivial precisely for the retained primes, and its exponent $h_p-v_p(C_0C_1C_2)$ is at most $v_p(m_p)$. The Chinese remainder theorem now gives (4) for the canonical level (3).

At a true pole $r$, the actual $B$ is good. If $r\notin S$ the fixed $F$ is already good by its conductor, since no true pole equals two. If $r\in S$, choose any surviving $p$ and use the *full* $m_p$ comparison, with $p\ne r$. Additive potentially good reduction of $F$ with nontrivial finite inertia cannot be unramified modulo $p$: a nontrivial finite subgroup of ${\rm GL}_2(\mathbf Z_p)$ injects under reduction modulo $p$ since the latter principal congruence group is torsion-free for $p>2$. Additive potentially multiplicative reduction has a nontrivial quadratic inertia sign, also visible. At multiplicative reduction, the Tate inertia is killed modulo $m_p$ exactly when $m_p\mid v_r(\Delta_{F,\min})$. This would imply $m_p\mid C_2$, contrary to retention. Since the module of the actual $B$ is unramified there, $F$ has good reduction at $r$ in every case.

## 3. The original true pole and a varying support bound

The square-trace calculation in the [full-layer ring-class theorem](R2119-one-full-lowered-hecke-integer-and-the-ring-class-obstruction-at-every-split-pole.md) applies with $x=M_*$. Briefly, at a split true pole, both $B$ and $F$ have the same scalar on their $x$-torsion. Subtracting the determinants of $\rho({\rm Frob}_r)-s_0I$ for an integral unit lift $s_0$ gives equality of their traces modulo $x^2$. Thus $4\sqrt r<x^2$ gives exact equality and ordinary reduction with common field $k$. Dividing Frobenius minus its scalar endomorphism by each $\ell^a\parallel x$ in the actual endomorphism ring gives $xf\mid v_r$ for $\operatorname{End}(\bar F_r)=\mathcal O_f$. Ordinary lifting gives the nonzero divisors (5). At inert true poles $a_r(B)=0$ by the two-isogeny theorem, giving the asserted criterion there.

For quantitative estimates, put $Z=1+\sqrt r/x$ when $x=M_*>1$. Write simply $W_f=b^{h(-df^2)}\mathcal H_{-df^2}(a/b)$. In the range $4\sqrt r<x^2$, (5) and the individual class-value proof give, with absolute constants for the five $d$,

$$

 \log r\le \log|W_f|\ll
       f\prod_{\ell\mid f}(1+1/\ell)\big(1+h(j(F))+\log(2f)\big),
 \qquad 1\le f\le 2\sqrt r/(x\sqrt d).                                \tag{8}

$$

For fixed $S$, $x\ge M/C_S$, $h(j(F))$ is bounded effectively and $r\ge(N-1)^2\ge(M-1)^2$. Inequality (8) therefore gives (6), by bounding the Euler product and logarithm by $O_\delta(f^\delta)$ for every fixed $\delta>0$. If $4\sqrt r\ge x^2$, then $r\ge M^4/(16C_S^4)$, which implies (6) after adjusting the constant for smaller $M$. In the bounded case $M\mid C_S$, the same adjustment suffices.

For (6a) use $x=M/\gcd(M,C_S)$, so its parenthesis is $Z=1+\sqrt r/x$. If $x=1$, use $\sqrt r\ge M-1$. If $4\sqrt r\ge x^2$ then $Z\ge r^{1/4}/2$, also sufficient. Otherwise (8), the effective bound $h(j(F))\ll1+D^2\log(2D)$, and the elementary Euler-product estimate give $\log(2M)\ll_\delta (D^2 Z)^{1+2\delta}$ for every $\delta>0$, absorbing $\log(2Z)$ and $\log(2D)$ by small powers. This proves (6a).

Finally take $A\ge1$ large enough for (2), and choose $0<\kappa<1/(2A)$. Suppose $D\le(\log\log(3M))^\kappa$. For every $\eta>0$, and for all $M$ exceeding an effective threshold depending only on $\eta$, (2) gives $C_S\le(\log(2M))^\eta$. Also $h(j(F))+1\ll 1+D^2\log(2D)\le(\log(2M))^\eta$ at that threshold (with the fixed dyadic constant included). For $M$ sufficiently large the canonical $x\ge M/(\log(2M))^\eta$ is greater than one. It suffices to treat $0<\epsilon\le1$. Suppose $r\le M^2(\log(2M))^{2-\epsilon}$; this already forces $4\sqrt r<x^2$ for sufficiently large $M$. We obtain $f\ll(\log(2M))^{1-\epsilon/2+\eta}$. Taking for example $\eta=\epsilon/32$, the remaining Euler product and $\log(2f)$ in (8) are each at most $O_\epsilon((\log(2M))^\eta)$, since $f\ll_\epsilon\log(2M)$. Inequality (8) gives $\log r\ll_\epsilon(\log(2M))^{1-\epsilon/2+3\eta}$, contrary to $r\ge(M-1)^2$ for all sufficiently large $M$. Absorbing the finitely bounded range into an effective constant proves (7). The loss (3) and the growing support in (7) both depend on the actual simultaneous original modulus. Applying a single-prime statement separately to its distinct prime divisors would not give these conclusions.


## Primary inputs and the coefficient bound

The reduced good-Hecke order, its componentwise Galois representation and the identification of distinct newform systems are those in [Wiles, Proposition 2.15 and its proof, printed pp. 505–507](https://sites.math.rutgers.edu/~zeilberg/EM22/AW1995.pdf), with the coefficient-flat case supplied by [Dimitrov, §1.2 and Theorem 6.6](https://arxiv.org/pdf/math/0503134). Both full-layer deformation applications were verified in the preceding linked results. The characteristic-zero vanishing bound used here also follows directly by taking the product of the slash translates of a nonzero weight-two form over the cosets of $\Gamma_1(n)$ in $\mathrm{SL}_2(\mathbf Z)$. The product is a nonzero level-one holomorphic form of weight $2[\mathrm{SL}_2(\mathbf Z):\Gamma_1(n)]$, and its order at infinity is at least that of the original form. The level-one valence formula bounds this order by the weight divided by twelve. This proves the stated polynomial coefficient bound for differences, without assuming an unequal coefficient has prime index when the characters differ. Height estimates use [Murty–Pasten, Theorem 7.1](https://people.math.harvard.edu/~hpasten/preprints/modabcJNT.pdf) and [Pazuki, equation (50)](https://arxiv.org/pdf/1611.01094), with the normalizations paid in the preceding ring-class theorem.
