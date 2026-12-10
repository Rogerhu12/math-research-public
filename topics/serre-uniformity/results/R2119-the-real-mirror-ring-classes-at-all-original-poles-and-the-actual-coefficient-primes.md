# The real mirror ring classes at all original poles and signed classes of the actual coefficient primes

**Status.** Proved. Let $E/\mathbf Q$ be non-CM, put $J=j(E)$, and suppose $v_2J=v_3J=0$. Consider its actual nonsplit-normalizer primes $p>37$ with $3\parallel p+1$ whose Cartan field is the original two-division sign field $K=\mathbf Q(\sqrt{J-1728})$. Assume there is at least one considered prime. Write $M=\mathbf Q(\sqrt{-3})$, $L=\mathbf Q(\sqrt{-3(J-1728)})$. By [the small-prime and original field calculation, §§1–2](R2119-the-original-two-division-cubic-character-and-the-full-ring-class-retraction-at-one-inertia-prime.md), $K$ is imaginary and split at two and three. $L$ is real quadratic. Define
$$
 \Sigma=\{q\ge5:v_qJ>0,\quad 3\nmid v_qJ\},\qquad m=|\Sigma|.
$$
There is no restriction on the true poles of $J$. For any integer $f\ge1$ supported there, use the ordinary class group of the real quadratic order
$$
 G_f=\operatorname{Pic}(\mathbf Z+f\mathcal O_L)/3\operatorname{Pic}(\mathbf Z+f\mathcal O_L).
$$
All ideals considered as elements of $G_f$ are coprime to $f$, and are identified with their contractions. The entire collection of conductors, the field and the marked classes at $\Sigma$ are determined by $E$, without choosing one of its considered primes.

Choose $v^2=1-J/1728$ in $L$. Every $q\in\Sigma$ splits in $L$; choose $\mathfrak q$ by $v\equiv1\bmod\mathfrak q$, and put $a_{q,f}=v_qJ[\mathfrak q]\in G_f$. Every considered $p$ also splits in $L$. For $p\notin\Sigma$ choose a prime $\mathfrak p$ above it; for $p\in\Sigma$ use the marked choice. Put $e_p=\pm1$, $e_p(p+1)/3\equiv1\bmod3$. Then:
1. In every $G_f$ one has $\sum_{q\in\Sigma}a_{q,f}=0$.
2. For each considered $p$, after these choices, there exists a **single** subset $I_p\subseteq\Sigma$ such that
$$
             e_p[\mathfrak p]=\sum_{q\in I_p}a_{q,f}
                         \quad\text{in every }G_f.                    \tag{1}
$$
In particular $p$ splits completely in the subfield over $L$ of the elementary cubic ring class field corresponding to $G_f/\langle a_{q,f}:q\in\Sigma\rangle$. For $m\le1$ this is the entire elementary ring class field, including for $p\in\Sigma$. These are relations in the mirror field $L$; the original field $K$ and the integer $p^h$ from the [ring-class retraction at an attained layer](R2119-the-original-two-division-cubic-character-and-the-full-ring-class-retraction-at-one-inertia-prime.md) serve different purposes.
3. Suppose $n$ different prime divisors of $f$ split in $K$. The common subfield just specified has degree at least
$$
             3^{\max(0,n-\max(1,m))}
                        \quad\text{over }L.                           \tag{2}
$$
Thus sufficiently many original split poles force complete splitting of every considered coefficient prime in a nontrivial, explicitly specified extension, regardless of the ordinary class number, all other poles, and the size of $|J|$ or of the discriminant. For example with $m=1$ and $n\ge2$ there are at least $n-1$ independent cubic splitting conditions over $L$. Principal ordinary classes alone cannot test these ray conditions.

## The two real-mirror radicals

For the original two-division class use the global cube class
$$
           \gamma=(1-v)/(1+v)\in L^\times/L^{\times3}.
$$
Indeed $v^2=1-J/1728$ defines the indicated quadratic field. For $k=J/(J-1728)$ a cubic for the nontrivial two-torsion is $X^3-3kX-2k$. The two Cardano radicals before taking cube roots are $k(1\pm1/v)$; one is $-(1-v)(1+v)^2/v^3$, equal to $\gamma$ up to a cube. Over $LM$, which contains the cube roots of unity, adjoining its cube root gives the two-division extension after this base change. The local and global restrictions from $L$ to $LM$ are injective on cube classes by the degree dividing two. As $(1-v)(1+v)=J/1728$ and $q\ge5$ is odd, at each $q\in\Sigma$ Hensel gives the two local embeddings, and the valuations of $\gamma$ at $(\mathfrak q,\bar{\mathfrak q})$ are exactly $(v_qJ,-v_qJ)$.

For the considered $p$ use the global radical $\Gamma_p\in L^\times/L^{\times3}$ of the actual cubic quotient of its rotation with the actual reflections. We use the [original rotation theorem, §§1–3](../notes/2026-12-07-the-original-cubic-rotation-as-a-rational-three-isogeny-selmer-class-for-every-cartan-field.md). Its two paired valuations sum to zero modulo three, by anti-invariance under the nonidentity automorphism of $L$. At $q\in\Sigma$, $q\ne p$, its valuation at the marked place is $\epsilon_qv_qJ\bmod3$ for a sign $\epsilon_q$. At $p$, $K_p=M_p$ is unramified quadratic, so $L$ is split there. The valuation of $\Gamma_p$ at the chosen $\mathfrak p$ is $\eta(e_p+v_pJ)\bmod3$ with $\eta=\pm1$. This formula holds even when the sum is zero, in which case either choice works. A considered prime is potentially good and cannot be a pole.

For both radicals the valuations at every prime outside $\Sigma\cup\{p\}$ are divisible by three. At $q\ge5$ away from poles and the stated support this follows for $\Gamma_p$ from its prime-to-three unramified local Kummer class. For $\gamma$, at an ordinary $q$ with $v_qJ=0$ both $1\pm v$ are integral units, while for positive valuation divisible by three one factor is a unit and the valuation of the other is divisible by three. At two $L$ is inert, and at three $L$ is ramified. At a unique prime above a rational prime the anti-invariance of either class forces its valuation zero modulo three.

More strongly, **both radicals are local cubes at every true pole**, including those subsequently assigned high exponent in $f$. On a local Tate curve the whole two-division decomposition image has order at most two, since twist signs disappear and mod two the Tate group is upper unipotent. Passing to the sign field kills this image. For $E[p]$ the original local Tate matrices are upper triangular up to twist. Their intersection with the nonsplit Cartan consists of scalars, since every nonscalar Cartan element has irreducible characteristic polynomial. Thus the projective rotation on the local group over $K$ is trivial as well. Passing to $LM=KM$ kills both cubic classes, and quadratic restriction injectivity gives the two local cube assertions back over $L$.

## Principal ideals in the same orders

Here is the ideal argument for all prescribed conductor exponents. Suppose $\delta$ is either radical, represented by an element of $L^\times$. At each place $w\mid f$ there is an actual cube root of $\delta$. By weak approximation choose $t\in L^\times$ sufficiently close to the inverses of all these roots that $\delta t^3\equiv1\bmod f\mathcal O_{L,w}$ at every such $w$. Hence the principal ideal of $\delta t^3$ is prime to $f$ and maps trivially to the ordinary ring class group. One way to see this is to contract prime-to-$f$ fractional ideals and use that $\delta t^3$ belongs to the local unit group of the order at $f$ by the displayed congruence. At primes away from $f$, multiplying by $t^3$ preserves all valuations modulo three. Thus the sum of the valuations of $\delta$ times the corresponding prime classes outside $f$ is zero in $G_f$. This argument uses a simultaneous choice at all places over the one composite $f$ and works for non-squarefree conductors.

At any chosen split prime not over $f$, the conjugate ideal has the negative class, since their product has rational generator. Applying the argument to $\gamma$, conjugate contributions combine as $2a_{q,f}$. The scalar two is invertible, proving the first assertion. For $\Gamma_p$ the same division by two gives
$$
 0=\eta e_p[\mathfrak p]+\sum_{q\in\Sigma}\epsilon_q a_{q,f},         \tag{3}
$$
where for $p\in\Sigma$ we set $\epsilon_p=\eta$. When $p\notin\Sigma$ its valuation $v_pJ$ is a multiple of three. All signs come from the fixed valuations of one global class at the chosen places, and do not involve $f$. Multiplying (3) by $\eta$ puts $e_p[\mathfrak p]=\sum t_q a_{q,f}$ with $t_q=\pm1$. If $I$ is the set of negative signs then this signed sum equals $-2\sum_{q\in I}a_{q,f}=\sum_{q\in I}a_{q,f}$ in characteristic three, since the complete sum is zero. This proves (1), including the statement for every conductor at once. For an unramified prime of $L$, trivial image in the indicated quotient is complete splitting in its class field; the other prime over $p$ has inverse class. Thus the rational prime $p$, which already splits in $L$, splits completely in the stated field.

## Size supplied by the actual poles

Write $G=\operatorname{Pic}(\mathbf Z+f\mathcal O_L)$ before quotienting by three. Its kernel $U$ onto $\operatorname{Cl}(L)$ is
$$
 U=\big((\mathcal O_L/f\mathcal O_L)^\times/
               (\mathbf Z/f\mathbf Z)^\times\big)\big/\operatorname{im}(\mathcal O_L^\times).
$$
This is the ordinary order class sequence, obtained by extending prime-to-$f$ ideals to $\mathcal O_L$ and quotienting the principal generators by the local units of the order. The statement includes $f=1$, with trivial kernel. At each one of the $n$ selected true poles $r$, $K$ is split and $r\ge5$. The quadratic character of $L$ there equals that of $M$, so $r$ splits in $L$ for $r\equiv1\bmod3$ and is inert for $r\equiv2\bmod3$. In both cases
$$
 3\mid r-\chi_L(r)
     =\left|(\mathcal O_L/r\mathcal O_L)^\times/\mathbf F_r^\times\right|.
$$
This local quotient is cyclic. The product of the unit ratios at $f$ maps onto the product of these residue quotients by the Chinese remainder theorem and surjectivity of reduction on local units. The rational units $\{\pm1\}$ contribute nothing; the remaining global units of a real quadratic field are cyclic. Quotienting by them loses at most one dimension modulo three. Thus $\dim U/3U\ge n-1$. For a finite abelian group its dimensions of three-torsion and quotient by three coincide; the injection $U[3]\hookrightarrow G[3]$ proves $\dim G_f\ge n-1$ even if $U/3U\to G_f$ has a kernel. Finally the space generated by the $m$ marked classes has dimension at most $\max(0,m-1)$ by the first assertion. Taking the quotient proves (2).

The [exact support of the rotation radical, §5](R2119-the-exact-prime-support-of-the-cubic-rotation-radical-and-a-dyadic-class-obstruction.md) already places its signed ideal relation in the single real mirror ring class group at the squarefree product of the true poles. It also combines the two actual radicals on the special dyadic cube-class branch there. The statements here use the simultaneous two-division relation at arbitrary positive support to obtain the actual coefficient-prime subset sum and the degree estimate (2). The [simultaneous ring classes of an imaginary mirror field](R2119-the-actual-coefficient-prime-in-simultaneous-ring-classes-of-the-imaginary-mirror-field.md) treat an integral range with a different quadratic field and conductor built from auxiliary small primes. Here the real mirror is fixed by the original sign field and every prescribed conductor is supported on the actual denominator. None of (1)–(3) bounds the least possible completely split coefficient prime uniformly as the original curve varies.