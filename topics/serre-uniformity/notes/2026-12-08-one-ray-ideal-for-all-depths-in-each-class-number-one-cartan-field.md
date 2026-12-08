# One ray ideal for all depths in each class-number-one Cartan field

Let $E/\mathbf Q$ be non-CM, $J=j(E)$, and let $K_p$ be the imaginary quadratic quotient at an exceptional prime $p>37$. Write $P_p=p^{h_p}$ for the largest depth at which the original image lies in a nonsplit Cartan normalizer, $P_K=\prod_{K_p=K}P_p$, and $P(E)=\prod_KP_K$. We use containment throughout. Write
$$
 U=\prod_{\substack{q\ge5,\ v_qJ>0\\3\nmid v_qJ}}q,\qquad
 R=\prod_{\substack{q\ge5,\ v_q(J-1728)>0\\2\nmid v_q(J-1728)}}q,
 \qquad M=\mathbf Q(\sqrt{-3}).
$$

**Theorem.** For each imaginary quadratic $K$ of ordinary class number one and each $\epsilon>0$ one has the following effective bounds, with constants uniform over these nine fields:
$$
 \begin{array}{ll}
 P_K\ll_\epsilon U^{8+\epsilon}, & K\ne M,\quad U>1,\\[2mm]
 P_M\ll_\epsilon R^{6+\epsilon}, & R>1 .
 \end{array}                                                     \tag{1}
$$
There are no denominator primes on either right side. These estimates bound the product of the highest actual powers at the same original curve, including the primes dividing the respective support. Combining them with the effective nonprincipal ideal-class estimate gives, when $U,R>1$,
$$
          \log P(E)\ \ll\ \log(2U)+2^{\omega(R)}\log(2R).        \tag{2}
$$
The constant in (2) is absolute and effective. In particular if $R$ has at most $s$ prime factors, $P(E)$ is bounded by a fixed power of $6UR$ depending only on $s$, for arbitrary sizes and numbers of poles. The estimate for a field in (1) needs just the support condition on its own line. The entire conclusion remains valid on replacing $h_p$ by $\max(h_p,\min(2h_p,v_p(d_E)))$ at the cost of squaring the right side of (1), or doubling the bound for the logarithm in (2).

## 1. The actual finite character

Fix one of the nine fields $K$, choose one rational elliptic curve $A$ with complex multiplication by the full ring $\mathcal O_K$, and write $\psi_h$ for its $P_p$-torsion character over $K$. Since $p$ is inert and unramified in $K$, this acts on a free rank-one $\mathcal O_{K,p}/P_p$ module. Fix one of the two embeddings of $K$ into $\mathbf Q_{p^2}$ and orient the original character $\lambda_h$ accordingly. The main theorem of complex multiplication gives for the Hecke character of $A$ a generator of each unramified prime ideal evaluated at that prime, in a single embedding. On principal ideals its difference from the tautological generator is a unit of $\mathcal O_K$. More explicitly, its finite factor at a place away from its representation prime takes values in $\mathcal O_K^\times$: principal ideals are all the ideals, and at any auxiliary good ideal prime the CM Frobenius generates that ideal. On local units at $p$ the same finite factor remains after dividing out the degree-one algebraic character. These descriptions follow as well by passing to a modulus of definition for the algebraic Hecke character and evaluating on principal generators there. Since $\mathcal O_K^\times\subset\mu_{12}$, $\psi_h^{12}$ is the canonical twelfth-power ideal character. This argument also applies to a fixed twist of $A$ at a prime of bad reduction.

By the [full-depth principal ideal theorem, R2118](../results/R2118-full-depth-inertia-and-principal-ideals.md), $\lambda_h^{12}$ has the identical value on every $p$-unit principal ideal; the orientation is the one fixed by its Lubin–Tate inertia. Thus on $G_K$ one has
$$
               \lambda_h=\psi_h\nu_p,\qquad
               \nu_p^{12}=1,\qquad \nu_p^c=\nu_p^{-1}.           \tag{3}
$$
Indeed equality of the twelfth powers on the unramified prime ideals gives equality of the Galois characters by density, and equality of the two determinants gives the conjugation relation. A character killed by $12$ at level $p^{h_p}$ has its unique Teichmüller lift; we use its complex root-of-unity values consistently at the chosen embedding. For every $g$ exterior to $G_K$, the induced rank-two matrix has determinant minus the value of its inducing character at $g^2$. Consequently the equality of the two cyclotomic determinants also gives
$$
                       \nu_p(g^2)=1 \quad(g\notin G_K).          \tag{4}
$$
This is an identity at the full indicated level.

Use $(a,B)=(4,U)$ for $K\ne M$ and $(a,B)=(6,R)$ for $K=M$. Define $\chi_p=\nu_p^a$, of order dividing $12/a$. In the first case every unit of $\mathcal O_K$ has fourth power one. In the second case every unit has sixth power one.

At a prime $q\ge5$, $q\ne p$, a pole has at most scalar-sign inertia at the original level. At a potentially good prime the geometric inertia is tame cyclic of order $e=12/\gcd(12,v_q\Delta_{\min})$, faithful on $E[p]$. The identity $v_qJ=3v_q(c_4)-v_q\Delta_{\min}$ detects $3\mid e$ exactly at the primes of $U$. The identity $v_q(J-1728)=2v_q(c_6)-v_q\Delta_{\min}$ detects $4\mid e$ exactly at the primes of $R$ in the potentially good range. At every $q\mid U$ the order is $3$ or $6$ and the projective inertia has order $3$. The original normalizer quotient is trivial on this inertia, so $q$ is unramified in $K$. At every $q\mid R$ in the second line of (1), $K=M$ is unramified since $q\ge5$. Thus in the applicable case, at $q\mid B$ the indicated inertia order survives restriction to $G_K$. Since the finite inertia of $\psi_h$ is killed by $a$, $\chi_p$ is nontrivial at each prime over $q\mid B$. The nontriviality is already visible modulo $p$. Its exact inertia order is $3$ or $2$ respectively. Elsewhere over $q\ge5$, $q\ne p$, $\chi_p$ is unramified, including at a prime ramified in $K$ outside $B$.

For $q=p$ write $T=p^2-1$ and $\delta=v_p\Delta_{\min}$. The residual original character on inertia has exponent $p^j(1-\delta T/12)$ in a fundamental character $\omega_2$ by [R294, (294.4)–(294.5)](../results/R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md). In the same oriented embedding the algebraic part of $\psi_1$ has exponent $p^j$, with its finite unit factor killed by $a$. The orientation agrees on the entire inertia: after twelfth powers the two possibilities $12$ and $12p$ are distinct modulo $T$ since $p+1>12$. Equivalently use the Lubin–Tate orientation in (3). Therefore
$$
           \chi_p|_{I_p}=\omega_2^{-p^j\delta T/(12/a)}
$$
in the residual identification of its prime-to-$p$ roots of unity. Its order is precisely $3$ if $a=4$ and $3\nmid\delta$, or $2$ if $a=6$ and $2\nmid\delta$, and is one otherwise. The original $J$ is $p$-integral; these conditions are exactly $p\mid U$ and $p\mid R$ in the respective cases. This also proves unramifiedness of the *quotient* character at $p$ when $p\nmid B$. Reversing the common orientation in these local tests replaces a nontrivial value by its inverse and preserves nontriviality.

At the places over $2,3$ the conductor exponents of characters of order dividing $12$ are bounded in terms of the fixed local fields: local units modulo their twelfth powers are finite, with $1+\mathfrak p^c$ in the twelfth powers for an effectively known $c$ by the local logarithm. The other ramification of $\chi_p$ is tame and has conductor exponent one. The upshot is that every $\chi_p$ has conductor dividing $b_K B\mathcal O_K$ for a fixed integer $b_K$ supported at $2,3$. We may increase a separate fixed coprimality modulus to contain $|\operatorname{disc}K|$ and the bad primes of $A$.

## 2. One ray class chosen at an active prime

Assume $B>1$. Fix **one** rational prime $q_0\mid B$ and a place $w_0\mid q_0$ of $K$. On the residue field at $w_0$ take a generator of its multiplicative group. At every other place above $B$, including the other place above $q_0$ in the split case, prescribe $1$. At the places above $2,3$ prescribe $1$ to the conductor bound just proved. At any other fixed bad prime of $A$ or ramified prime of $K$ outside these moduli prescribe a unit. All these constraints are compatible even when a fixed bad prime lies in $B$: the already prescribed residue there is a unit. By the Chinese remainder theorem choose an integral $\alpha\in\mathcal O_K$ satisfying them all. An ordinary fixed integral basis for $\mathcal O_K$ gives
$$
            1\le |N_{K/\mathbf Q}\alpha|\ll_K B^2.                \tag{5}
$$
Indeed the constraints are classes modulo an ideal containing $c_K B\mathcal O_K$ for a fixed $c_K$; take both integral coordinates in an interval of length $c_K B$. The resulting ideal $(\alpha)$ is prime to all the moduli and all the fixed discarded primes.

The principal-idele product formula gives $\chi_p((\alpha))\ne1$ for **every** exceptional prime with original field $K$. Only $w_0$ contributes a nontrivial local unit value. Its value, or its inverse according to reciprocity, is nontrivial because the residue generator is tested by an actual nontrivial character of prime order. This remains true if $q_0=p$ for one of the primes. If an inert prime over a rational $r$ divides $(\alpha)$, its unramified value under $\chi_p$ is one by (4): square any arithmetic Frobenius lift at $r$. This also holds for $r=p$ when $p\nmid B$, since $\chi_p$ itself is then unramified there. Ramified primes of $K$ were excluded from $(\alpha)$. Thus for each $p$ there is a **split** prime ideal $\mathfrak r\mid(\alpha)$ above some rational $r$ at which $\chi_p$ is nontrivial. For definiteness assign $p$ to any one such factor. All these $r$ are prime to $6$ and to the fixed bad reduction of $A$. Since $p$ is inert in $K$, no split carrier equals its assigned $p$.

## 3. A nonzero integer for every carrier

For an assigned $\mathfrak r$, take a Frobenius lift in $G_K$ and the corresponding CM eigenvalue $\pi$ for $A$. Its principal ideal is $\mathfrak r$ or $\bar{\mathfrak r}$ and $|\pi|=\sqrt r$. In choosing a common orientation across the assigned $p$, replacing $\pi$ by $\bar\pi$ only inverts the root-of-unity labels in the polynomial below. Replacing a generator by an actual CM unit permutes them as well because that unit has $a$th power one.

At a potentially good place $r$, the same lift can be used for a characteristic-zero integer trace $t_r$, independent of the assigned $p$ and of absolute value at most $2\sqrt r$. Explicitly, take the finite-inertia quotient for an auxiliary Tate module away from $r$ and take the closed subgroup generated by the lift. Its projection onto the unramified Galois group is an isomorphism: the procyclic subgroup maps onto $\widehat{\mathbf Z}$ with the chosen topological generator, so the section from $\widehat{\mathbf Z}$ is injective. Its inverse image has finite index and cuts out a totally ramified good-reduction field with the same residue field. The integer Frobenius trace of that good special fiber works in all the prime-to-$r$ Tate modules. The potentially multiplicative case will be treated separately. The good CM reference is unramified at $r$.

Put
$$
  \mathcal P_{\mathfrak r}(X)=
       \prod_{\substack{\zeta^{12}=1\\\zeta^a\ne1}}
              \big(X-\zeta\pi-\zeta^{-1}\bar\pi\big)\ \in\mathbf Z[X].
$$
Both conjugations of $K$ and all automorphisms of the roots of unity permute the factors, and their coefficients are algebraic integers. The degree $d_0$ is $8$ or $6$ on the respective lines of (1). The integer $\mathcal P_{\mathfrak r}(t_r)$ is nonzero. If one of its traces were integral, $\beta=\zeta\pi$ would solve $X^2-t_rX+r=0$ and have degree at most two. But $\beta^{12}=\pi^{12}$ generates $K$: the valuations of this last element at the two primes over $r$ are $12,0$ in some order. Consequently $\mathbf Q(\beta)=K$, forcing $\zeta\in K$ and $\zeta^a=1$, a contradiction. The statement works equally for small split carriers.

For each assigned $p$, its value of $\nu_p$ at the lift has $a$th power different from one. Equation (3) gives the corresponding trace congruence modulo the entire $p^{h_p}$. Therefore
$$
          \prod_{p\ {\rm assigned\ to}\ \mathfrak r}p^{h_p}
                 \ \mid\ |\mathcal P_{\mathfrak r}(t_r)|
                 \ \le\ (4\sqrt r)^{d_0}.                        \tag{6}
$$
At a pole, choose any Frobenius lift. Its action preserves a primitive Tate line over $\mathbf Z/p^{h_p}$. Because $r$ is split in $K$, the action is also a Cartan multiplication. An element of the unramified quadratic algebra preserving a primitive rational line is scalar: its action on a primitive vector, a unit in the rank-one quadratic algebra, determines it. The two Tate eigenvalues, with a common splitting sign, are $1$ and $r$. Hence $r\equiv1\bmod p^{h_p}$ for every assigned prime. Their product divides $r-1$. This is stronger than the bound on the right of (6). It holds also for potentially multiplicative reduction after a ramified quadratic twist, because multiplying by a scalar sign leaves the preserved line and the eigenvalue ratio intact.

The product of the rational $r$ over the distinct assigned prime ideals, counting both sides if both occurred, is at most $|N\alpha|$. The factor $4^{d_0}$ per prime ideal contributes $O_\epsilon(|N\alpha|^\epsilon)$, by the elementary bound for a fixed multiple per distinct rational prime; there are at most two ideals over each. Equations (5)–(6) prove $P_K\ll_\epsilon B^{d_0+\epsilon}$ as asserted.

## 4. The simultaneous estimate and its limits

Every $K_p$ is imaginary, unramified at $p$, and unramified away from $6R$. At a pole the projective inertia is trivial, and at a potentially good $q\ge5$ outside $pR$ it has order one or three. Thus $|\operatorname{disc}K_p|\mid24R$, and at most $O(2^{\omega(R)})$ quadratic fields occur. For each field of ordinary class number greater than one the effective [same-class bound, R2118, (C)–(D)](../results/R2118-effective-same-class-primes-and-all-original-Cartan-depths.md) gives $P_K\ll (24R)^{24}\log^{144}(48R)$. For the nine remaining fields apply (1), using for instance $\epsilon=1$. Summing logarithms proves (2).

The earlier Gaussian result bounds each individual $p$ by testing its cubic character. Here the chosen local generator sees all of the nontrivial characters at once, yields one integral ideal before any prime is assigned, and pays for each of its split prime factors just once across the full original depths. [Gaussian single-prime comparison](2026-12-07-the-active-gaussian-numerator-at-every-original-inertia-index.md). The preceding estimate $\log P(E)\ll_\epsilon(UR)^{2+\epsilon}$ uses a simultaneous integral companion and a quantitative Hecke separation. [Two positive contact supports](2026-12-08-the-two-positive-contact-supports-after-simultaneous-integral-level-lowering.md). Bound (2) instead uses the common ray ideal and the previously established bound for each individual nonprincipal field. The cases $U=1$ for the cubic test, $R=1$ for the quadratic test, arbitrarily many possible nonprincipal fields, and growing positive supports remain outside an absolute uniformity conclusion.