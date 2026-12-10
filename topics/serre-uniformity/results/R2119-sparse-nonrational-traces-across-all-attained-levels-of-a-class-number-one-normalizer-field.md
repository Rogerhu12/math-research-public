# Sparse nonrational traces across all attained levels of a class-number-one normalizer field

**Proved.** Let $E/\mathbf Q$ be non-CM and $K$ an actual imaginary quadratic normalizer quotient of ordinary class number one. Choose any nonempty set of distinct actual exceptional coefficients $p_i>37$ with quotient $K$, at any attained powers $W_i=p_i^{h_i}$, and put $P=\prod_i W_i$. In the actual orientation write the Cartan character at each level as $\psi_i\nu_i$, with $\psi_i$ the character of one fixed rational maximal-order $K$-CM reference and $\nu_i^{12}=1$. Put $\beta_i=\nu_i^4$, $\theta_i=\nu_i^6$, and
$$
 U=\prod_{\substack{q\ge5,\ v_qj>0\\3\nmid v_qj}}q,\qquad
 V=\prod_{\substack{q\ge5,\ v_q(j-1728)>0\\2\nmid v_q(j-1728)}}q .
$$

**Theorem.** For every $\epsilon>0$ the following bounds are effective.
   
* If $K\ne\mathbf Q(\sqrt{-3})$ and all the selected $\beta_i$ are nonprincipal, then $U\gg_\epsilon P^{4\exp(2/3)-\epsilon}$.
* If $K\ne\mathbf Q(i)$ and all the selected $\theta_i$ are nonprincipal, then $V\gg_\epsilon P^{4\sqrt{\mathrm e}-\epsilon}$.

For the Gaussian field $I=\mathbf Q(i)$, $U>1$ suffices for the first assertion at **all** its attained levels simultaneously. For the Eisenstein field $M=\mathbf Q(\sqrt{-3})$, $V>1$ suffices for the second at all its levels. The conclusions require neither a common kernel nor any lower bound on the second-largest level or on the largest level's share. Deleting all the selected coefficient primes costs at most $P$ in the corresponding squarefree radical. The constants may be taken uniform over the nine fields.

Use the [oriented class-number-one comparison](R21-twelfth-power-signature-and-cm-twists.md) and the [attained-depth principal ratio and local inertia formula](R2119-one-common-quadratic-row-on-all-actual-cartans-with-the-same-moving-field.md): the twelfth powers agree on principal ideals, hence globally in class number one. The $\nu_i$ have norm one, are anticyclotomic, and their twelfth roots lift uniquely. At split good primes the reference Hecke character gives an integral generator of the prime ideal, up to the chosen orientation. Take references good away from $2,3$ and primes ramifying in $K$. Their bad primes belong to a fixed finite set whose contribution below is bounded.

We recall the local conductor input. Away from the fixed small and reference primes the conductor norms of the primitive characters $\beta_i,\theta_i$ are bounded respectively by $O(U^2),O(V^2)$, with squarefree conductor as an ideal outside that fixed set. At a potentially good place the cubic part of the geometric scaling occurs precisely when $3\nmid v_q\Delta_{\min}$, equivalently $v_qj>0$ not divisible by three. Its fourth-order part occurs when $v_q\Delta_{\min}$ is odd, equivalently $v_q(j-1728)>0$ odd. At poles the Tate twisting sign is killed. At its own prime use the corrected inertia constituent $\omega_2^{-v_p(\Delta_{\min})(p^2-1)/12}$ in the actual orientation. The factors at the fixed primes are bounded since local units modulo twelfth powers form finite groups. For $I,M$ the respective references are good outside six, so a prime in the stated positive contact radical indeed makes every corresponding character nonprincipal. These are the local calculations of the [Gaussian level comparison](R2119-the-whole-gaussian-level-at-nontriple-positive-contact.md) and the [Eisenstein level comparison](R2119-the-combined-contact-mass-across-all-eisenstein-depths-with-an-actual-fourth-order-part.md).

## Weighted exceptional primes

Write $\chi_i=\beta_i$ or $\theta_i$ for the tested characters and $T_0=U$ or $V$. Completely multiplicatively fill their values by one at their respective conductor primes, at the fixed primes and at **all** prime ideals over $P$. For each prime ideal $\mathfrak q$ define its weight
$$
       b(\mathfrak q)=\sum_{\chi_i(\mathfrak q)\ne1}\log W_i .
$$
At a degree-two prime over an inert $q$ this is zero. Indeed for a rational Frobenius lift $g$ outside $G_K$, anticyclotomicity gives $\nu_i(g^2)=\nu_i(g^2)^{-1}$; both tested even powers are one whenever the tested character is unramified, including when $\nu_i$ itself is ramified.

Consider a split $q\nmid P$ outside the fixed primes, of potentially good reduction for $E$. Work at the specified split place, choosing **one** Frobenius lift $g$ on a degree-one good model of $E$, the same for every coefficient. One may adjoin $g$ to the good-reduction inertia kernel to obtain a totally ramified good-reduction extension with this lift. Write $a\in\mathbf Z$ for its trace, $|a|\le2\sqrt q$, and $\pi=x+y\omega$ for the fixed reference Frobenius, using an integral basis $1,\omega$ of $\mathcal O_K$. Its norm is $q$ and $|x|,|y|\ll\sqrt q$. In $L=K(\zeta_{12})$, $d=[L:\mathbf Q]\le8$, the possibilities for each characteristic-zero trace are finitely many fixed linear forms
$$
    c_1x+c_2y=\mu\pi+\mu^{-1}\bar\pi,\qquad
    c_1=\mu+\mu^{-1},\quad c_2=\mu\omega+\mu^{-1}\bar\omega,\quad
    \mu\in\mu_{12}.
    \tag{1}
$$
An opposite orientation can also be written in this list by inverting $\mu$. At each chosen coefficient embedding the corresponding form has integral rational $p_i$-adic coefficients: the coefficient involution exchanges the two terms. The true congruence is $a\equiv c_1x+c_2y\bmod W_i$. An unramified tested value is the associated even power of this phase, up to inversion. Hence any layer contributing to $b(\mathfrak q)$ has $\mu\notin K$: the excluded roots are the cubic part for $K\ne M$, the fourth-order part for $K\ne I$.

In any such form at least one $c_j$ is irrational, since $\mu=(c_2-\bar\omega c_1)/(\omega-\bar\omega)$. Moreover $a-c_1x-c_2y\ne0$. Otherwise $\mu\pi$ would solve $Z^2-aZ+q=0$; its twelfth power $\pi^{12}$ generates $K$, as the split principal prime ideal and its conjugate are different. It would follow that $\mu\pi\in K$, impossible. The corresponding algebraic norm is a nonzero integer of magnitude $O(q^{d/2})$, divisible by $W_i$ for every layer assigned this form regardless of its embedding at $p_i$. Taking the product once over the finite list of nonrational forms therefore gives
$$
                         b(\mathfrak q)\le C\log(2q).                \tag{2}
$$

Fix $\eta,\delta>0$, $0<\delta<1$, and put $Y=P^{2-\delta}$. We claim the split primes $q\le Y$ with $b(\mathfrak q)>\eta\log P$ have reciprocal sum $O_{\eta,\delta}(P^{-c})$ for some $c>0$. For a fixed assignment of residues of the forms (1) to the layers, their simultaneous congruences in $(a,x,y)$ define a lattice of determinant $P$: the coefficient of $a$ in every congruence is one. There are $O(1)^{\omega(P)}=P^{o(1)}$ assignments, including the choices of admissible reduction maps of the fixed number field. For the indicated primes a single nonrational form has an assigned product $B\ge P^{c_0\eta}$ for an absolute $c_0>0$. Its nonzero trace-difference norm gives $q\gg B^{2/d}$.

The successive minima satisfy $\lambda_1\gg1$, $\lambda_1\lambda_2\gg B^{1/d}$ and $\lambda_1\lambda_2\lambda_3\asymp P$. To prove the middle estimate take the cross product $w=(w_0,w_1,w_2)$ of independent integral vectors realizing the first two minima. Its coordinates are $O(\lambda_1\lambda_2)$, and $w_j+c_jw_0\equiv0$ at each congruence assigned to $B$. If $w_0=0$, one nonzero entry is a multiple of $B$. Otherwise take an irrational $c_j$; the nonzero norm of $w_j+c_jw_0$ is divisible by $B$ and is $O((\lambda_1\lambda_2)^d)$. The last claim is Minkowski's second theorem. The lattice count in a box of side $O(\sqrt Z)$, using the product of $1+O(\sqrt Z/\lambda_j)$, now gives at most
$$
        O(1+\sqrt Z+Z B^{-1/d}+Z^{3/2}/P)
$$
triples at $q\le Z$. Each determines $q=N(x+y\omega)$. Starting at $q\gg P^{2c_0\eta/d}$, summing dyadically through $Y$, then multiplying by $P^{o(1)}$, gives the claimed power saving. The omitted poles have reciprocal mass $O((1+\log Y)/P)$: at a split pole the primitive Tate line forces scalar Frobenius and $q\equiv1\bmod W_i$ at every chosen level, thus $q\equiv1\bmod P$. The assertion for $b$ at the other primes was zero or covered by filling.

It follows that
$$
 \sum_{N\mathfrak q\le Y}\frac{b(\mathfrak q)}{N\mathfrak q}
 \le \{O(\eta+\eta\log(2/\eta))+o_{\eta,\delta}(1)\}\log P .
 \tag{3}
$$
Indeed outside the sparse large-weight primes and poles, sum (2) up to $P^\eta$, costing $O(\eta\log P)$ by the fixed-field prime ideal theorem. On $P^\eta<N\mathfrak q\le Y$ use $\eta\log P$ and prime ideal Mertens. Bounded excluded primes and all rational coefficient primes have already been filled. Handling the short primes in (2) avoids any growing factor from the number of prime divisors of a typical ideal.

## The smooth ideal argument

The [centered ideal Burgess theorem for fixed imaginary quadratic fields](R2119-centered-gaussian-character-sums-and-the-full-external-contact-radical.md) gives a power saving for each primitive nonprincipal $\chi_i$ in a smooth radial ideal sum of length $X\ge (CT_0^2)^{1/4+\kappa}$ for any fixed $\kappa>0$, uniformly in the layer. The same gives mean $o(1)$ for the filled characters, with a smaller fixed margin. For clarity, filling zeros inserts Euler geometric series, and changing nonzero local values introduces bounded linear Euler numerators as well. Their convolution is supported at primes over $CPT_0$ with $C$ fixed. Divisors of norm $\le X^\gamma$ preserve a smaller power saving if $\gamma>0$ is sufficiently small. For the longer divisors use the trivial linear ideal count and, for $0<t<1/2$, bound their reciprocal sum with absolute coefficients by
$$
 X^{-\gamma t}\prod_{\mathfrak v\mid CPT_0}
  \frac{1+(N\mathfrak v)^{-1+t}}{1-(N\mathfrak v)^{-1+t}}
         \ll_{t,\tau} X^{-\gamma t}(PT_0)^\tau .
$$
The analogous product without the prefactor bounds the short divisor costs. Here $P,T_0$ can be taken polynomial in $X$, since below $X=P^{(2-\delta)s}$ and any larger-than-required $T_0$ already proves the conclusion. This proves the stated uniform mean assertion, including deletions at a growing number of coefficient primes.

Fix a nonnegative nonzero smooth weight supported in $(1/2,1)$ and sample integral ideals of norm weighted at scale $X=Y^s$, $s>1$. Write $b(\mathfrak a)=\sum_{\chi_i(\mathfrak a)\ne1}\log W_i$. If the preceding Burgess threshold holds, the expected value is $(u+o(1))\log P$ with $u=2/3$ in the cubic case and $u=1/2$ in the quadratic case: the real part at a nonidentity value is $-1/2$ or $-1$. The sum of the weights is exactly $\log P$, so no number-of-characters loss occurs.

On the other hand $b(\mathfrak a)\le\sum_{\mathfrak q\mid\mathfrak a}b(\mathfrak q)$. For a prime ideal of norm $v\le X$ its divisibility probability is $1/v+O((1+\sqrt{X/v})/X+1/(v\sqrt X))$ by the planar ideal count in the finitely many ordinary classes. Summing the errors over prime ideals costs $O(1/\log X)$ by the prime ideal theorem. Use (3) up to $Y$, and $b(\mathfrak q)\le\log P$ above $Y$; the latter reciprocal sum is $\log s+o(1)$. Taking any $1<s<e^u$ and then sufficiently small fixed $\eta$ contradicts the first expectation for large $P$. Thus the threshold fails, giving $T_0\gg X^{1/(1/2+2\kappa)}$ with an arbitrarily small adjustment of the margin. Take $s$ sufficiently close to $e^u$ and $\delta,\kappa$ small to obtain both bounds. All constants are effective.

## Separating the actual binary cubic extension at all Gaussian layers

Suppose $F=I=K$, where $F$ is the binary sign field, and $U>1$. Let $\alpha$ be either cubic character of $\mathbf Q(E[2])/I$. At every $q\mid U$ the geometric order-three inertia acts on $E[2]$ by a three-cycle, including at the coefficient prime by prime-to-characteristic specialization. Thus $\alpha$ is nonprincipal and anticyclotomic. Outside six both $\alpha$ and every $\beta_i$ have exactly the support over $U$. At a true pole odd order would ramify $F$, while even Tate valuation has trivial binary inertia. At a potentially good prime a binary inertia three-cycle occurs precisely at a nontriple positive $j$-contact. The small-prime conductor factors are bounded.

Now select all or any levels with $\ker\beta_i\ne\ker\alpha$, and denote their product again by $P$. If the selection is nonempty, then
$$
                         U\gg_\epsilon P^{8\exp(2/3)-\epsilon}.
                         \tag{4}
$$
For a single level this is a dichotomy between exact equality of the two cubic extensions over $I$ and the stronger estimate. At each selected level both $\alpha\beta_i,\alpha\beta_i^{-1}$ are nonprincipal. At $q\mid U$ exactly one of them kills tame cubic inertia. The choice is the same at both places over a split rational prime, by anticyclotomicity. The two primitive conductor norms are consequently $O(U_{+,i}^2),O(U_{-,i}^2)$ with $U_{+,i}U_{-,i}=U$. Choose for each $i$ a sign with $U_{\pm,i}\le\sqrt U$ and let $\xi_i$ be that product. The Burgess threshold in the mean argument is now $X\ge (CU)^{1/4+\kappa}$.

We check the small-prime weight bound for these $\xi_i$, including a prime at which their inertia has canceled. Use any one degree-one good-model lift $g$ as before. If $\alpha(g)=1$, a nonidentity unramified $\xi_i$ forces $\beta_i(g)\ne1$, regardless of whether either factor separately is unramified. Every contributing layer then has a nonrational phase. Bounds (2), (3) and the sparse-box proof apply verbatim to this subset. If $\alpha(g)\ne1$, the original trace $a$ is odd. All nonrational trace differences are nonzero as before, and so are all rational ones because the rational Gaussian traces are $\pm2x,\pm2y$. Their finitely many norms or integer values give $P\ll q^C$; in particular $q\gg P^{c_1}$ up to an absolute constant.

In this odd-trace case the reciprocal mass up to $P^{2-\delta}$ is power-saving even without a hypothesis on the weight. Fix $0<\rho<\delta/(4m)$ with $m$ the number of distinct forms (1). If a nonrational form has assigned product $\ge P^\rho$, use its cross-product bound as above. If two **different rational** forms each have such a product, a cross product of two independent short vectors has both minors $w_j+c_jw_0$ divisible by the assigned product for each of the two forms. If its coordinates were smaller than a sufficiently small constant times $P^\rho$, all those rational minors would vanish as integers, forcing the nonzero vector $w$ to be parallel to two distinct vectors $(1,-c_1,-c_2)$. This is impossible. Thus $\lambda_1\lambda_2\gg P^\rho$, and the same dyadic count (starting at $q\gg P^{c_1}$) proves sparsity. In the remaining case one rational form carries product $>P^{1-m\rho}$, since all other forms carry product $<P^\rho$. Its nonzero integer difference from $a$ has magnitude at most $4\sqrt q$ and is divisible by this product. This contradicts $q\le P^{2-\delta}$ for large $P$. These cases exhaust all assignments. At inert primes the unramified product is one, using the anticyclotomic cubic characters and squares of Frobenius. Poles and filled roots are handled as above. Hence (3) holds for the $\xi_i$. Their mean expectation gives the same contradiction while their conductor norms are $O(U)$ instead of $O(U^2)$. This proves (4).

## Each individual split contact

For $K=I$, let $q\mid U$, $q\ne p_i$, split in $I$. The local cubic part has order three on inertia; in this abelian local character at a split place, tame Frobenius forces $q\equiv1\bmod3$. Modify the degree-one good-model Frobenius lift by inertia to kill this cubic part for the selected layer $i$. The resulting Gaussian trace is the integer trace of an ordinary Gaussian generator of norm $q$ times a Gaussian unit. The original good model has $j=0$ in characteristic $q$ and is ordinary with Frobenius field $M$, since $q\equiv1\bmod3$. Their integer traces are congruent modulo $W_i$, and cannot be equal: equality would identify their polynomials $Z^2-aZ+q$, which generate the distinct ordinary quadratic fields. Thus $q\ge W_i^2/16$ individually. For $K=M$, $q\mid V$ split in $M$, the order-four tame factor forces $q\equiv1\bmod4$. Choose the lift to kill the fourth-order component, leaving an Eisenstein unit phase. The good fiber of invariant $1728$ has ordinary Frobenius field $I$. The same trace comparison yields $q\ge W_i^2/16$.
