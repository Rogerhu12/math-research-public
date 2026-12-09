# Simultaneous ray characters at small inert primes of the actual rotation field

**Status.** Proved. The pointwise ray-character relation below and the comparison-density estimate are necessary conditions on the specified original inputs. They do not bound an isolated exceptional prime.

Fix $p>37$, $p\equiv5\bmod12$ and $p\equiv2,5\bmod9$, and set $a=2p^j$ with $j=2,1$ respectively. Write $L=\mathbf Q(\theta)$, $\theta^3=a$ real. Suppose the original non-CM curve has $p$ as an exceptional prime and $[J]_3=[a]_3$. In the main assertion $J$ is an arbitrary rational invariant, with no integrality or sign condition. Consider original rotation fields $K=\mathbf Q(\sqrt{-3r})$ with $r$ a prime $5\bmod12$. The original dyadic table forces $r\equiv1\bmod8$. By [R119](R119-ramified-prime-gaussian-frobenius-square-bound.md), $r$ must split completely in the ring class field $\Gamma_p$ of the Gaussian order of conductor $p$. The sharper conductor $2p$ is available for integral $J$ by [R1927, (7)](R1927-original-denominator-squareclass-law-and-integral-entanglement.md).

Let $\Lambda$ be any fixed set of $m$ primes $\ell\equiv2\bmod3$ with $5\le\ell<p^2/4$, $\ell\ne p$. Among primes $r$ satisfying these Gaussian and dyadic conditions and $r\equiv2\bmod3$, the upper relative natural density of those which can arise from such original curves is at most
$$
   2^{-m}\sum_{u=0}^m {m\choose u}\min(1,6/2^{2+u})
       \ \le\ \tfrac32(3/4)^m.                                  \tag{A}
$$
This is an upper density because the set of actual exceptions need not have a density. The finite union of Chebotarev conditions which contains it has a natural density. Choosing all the indicated primes makes the upper bound tend to zero as $p$ tends to infinity within these progressions. This is a relative-density statement in $r$ with $p$ fixed **first**, not an upper bound on $r$ or $p$. Infinitely many comparison primes are compatible with each fixed finite sieve.

For integral $J>1728$ there is a separate pointwise restriction for every $D_0>1$ supported on primes $5\bmod12$ with $K=\mathbf Q(\sqrt{-3D_0})$: the product of specific quadratic Frobenius signs above all $r\mid D_0$ is one. Writing $\mathfrak r$ for the specified degree-one prime of $L$ above each $r\mid D_0$, the restriction is
$$
                 \prod_{r\mid D_0}\chi(\mathfrak r)=1.                 \tag{1}
$$
The same nontrivial character $\chi$ works for every such $D_0$ with the same residue modulo three. For $D_0=r$ it eliminates half the conductor-$2p$ comparison primes even with no auxiliary inert prime prescribed. Neither assertion requires a nontrivial ordinary $2$-class. Sections 1–4 prove this integral assertion, followed by the full rational-invariant sieve.

## 1. Characters and rational local scalars

Let $S$ consist of the unique dyadic prime of $L$ and the two primes above $3$. The latter have completions $\mathbf Q_3$ and $K_3=\mathbf Q_3(\zeta_3)$, since $a$ is a rational local cube there. The group of positive $S$-units modulo squares has dimension four: the $S$-unit rank is $1+|S|=4$, the roots of unity are $\{\pm1\}$, and the unique real sign removes one dimension from the full group modulo squares. An $S$-unit which is a global square is the square of an $S$-unit. Its positive norm lies in the positive rational $S$-units, of dimension two modulo squares. The space
$$
        V=\{\epsilon\text{ a positive }S\text{-unit}:\
                        N_{L/\mathbf Q}\epsilon\in\mathbf Q^{\times2}\}
                      /\mathcal O_{L,S}^{\times2}
$$
therefore has dimension at least two. Each nonzero member gives a quadratic extension $L(\sqrt\epsilon)$ split at the real place and unramified at finite primes away from $2,3$.

At each rational place $v$ use the product $\prod_{w\mid v}(\epsilon,z_w)_w$ of quadratic Hilbert symbols. Its value on a local scalar $z_w=t\in\mathbf Q_v^\times$ is $(N\epsilon,t)_v=1$ by the restriction-corestriction projection formula. It thus reads a class modulo squares and rational scalars in $L\otimes\mathbf Q_v$. We use the customary multiplicative convention; the quadratic Hilbert symbols of a pair of global elements multiply to one over all places. Both facts also follow from the cup-product construction and compatibility of local and global reciprocity; see [Neukirch, *Algebraic Number Theory*, Chapter V, §§2–3, and Chapter VI](https://web.math.ucsb.edu/~agboola/teaching/2021/fall/225A/neukirch.pdf).

Write $J=a n^3$ with $n\in\mathbf Z$, since the cube class is cube-free and $J$ is integral. By [R1927, (1)](R1927-original-denominator-squareclass-law-and-integral-entanglement.md),
$$
          \omega=n\theta-12,\qquad
          N\omega=J-1728=3D_0 y^2,\quad y\in\mathbf Z .
$$
Away from $2,3$, the [factorization in the cubic resolvent](R2119-original-ramified-primes-in-the-ordinary-ideal-classes-of-the-cubic-resolvent.md) shows that the only odd valuations are at the stated $\mathfrak r$. In particular $p$ is absent. For an unramified quadratic character the local symbol on $\omega$ is its Frobenius value to this valuation. The archimedean contributions are one by positivity of $\epsilon$.

## 2. The local class at two is scalar for all these points

The original dyadic table gives $v_2J=4$ or $v_2J\ge13$. In the latter case $J-1728$ is $-3$ times a square in $\mathbf Q_2$, since $1728=3\cdot24^2$ and $1-J/1728\equiv1\bmod8$. But $3D_0$ is $3$ times a square there, a contradiction. Thus $v_2J=4$, $v_2n=1$ and $v_2y=2$. Reducing $J/16-108=3D_0(y/4)^2$ modulo eight gives $J/16\equiv7\bmod8$.

Write $u^3=p^j$ in $\mathbf Q_2^\times$ and $\lambda=\theta/u$, so $\lambda^3=2$. With $n=2n'$,
$$
        \omega=\lambda^4 n'u(1-t\lambda^2),\qquad
                   t=3/(n'u),\quad t^3=432/J .
$$
Here $t\equiv1\bmod4$ because $27/(J/16)\equiv1\bmod4$. Normalize $v_\lambda(\lambda)=1$. The quotient of $1-t\lambda^2$ and $1-\lambda^2$ differs from one to valuation at least eight. It is a square by Hensel, as $2v_\lambda(2)=6$. Also $s=3+\lambda+\lambda^2$ has $s^2=13+8\lambda+7\lambda^2$, and
$$
                 v_\lambda\bigl(s^2+(1-\lambda^2)/3\bigr)\ge8 .
$$
The same Hensel argument shows that $-(1-\lambda^2)/3$ is a square. Hence $\omega$ is a rational scalar times a square in $L_2$ and its dyadic contribution is one for every $\epsilon\in V$.

## 3. Only one possible nontrivial relative class at three

Fix $c^3=a$ in $\mathbf Q_3$ and identify $\theta$ with $(c,c\zeta_3)$ in $\mathbf Q_3\times K_3$. A pair $(x,z)$ of nonzero local elements modulo rational scalars and squares is described by $z/x$ in $K_3^\times/K_3^{\times2}$. Put $\pi=1-\zeta_3$. When $3\nmid n$ or $9\mid n$, the two components of $\omega$ have quotient congruent to one modulo $\pi$ after removing the same rational power of three and are thus in the same squareclass. If $n=3n'$ with $3\nmid n'$, write $b=n'c$. The quotient is $(b\zeta_3-4)/(b-4)$ and is also a square unless $b\equiv4\bmod3$.

In the remaining case write $b-4=3^hD$ with $h\ge1$ and $D$ a unit. We have $J-1728=27(b-4)(b^2+4b+16)$ and $(b^2+4b+16)/3\equiv1\bmod3$. The equality $J-1728=3D_0y^2$ gives $4+h$ odd, so $h$ is odd, and $D\equiv d_0\bmod3$. The component quotient is $1-b\pi/(3^hD)$. The second term has negative valuation and gives its squareclass with the minus sign. Because $\pi^2=-3\zeta_3$, the squareclass of $3$ in $K_3$ is that of $-1$. With $h$ odd and $b\equiv1\bmod3$ we obtain the single possible nontrivial class $\pi d_0$. Thus it is enough to impose one homogeneous linear condition on $V$, namely that the local Hilbert character at three be trivial on $(1,\pi d_0)$. Choose a nonzero $\epsilon$ in its kernel, possible since $\dim V\ge2$. Hilbert reciprocity for $(\epsilon,\omega)$ proves (1) simultaneously for all the original $J$ and $D_0$ in the stated residue.

## 4. The comparison with the Gaussian condition

Let $\chi$ correspond to this $L(\sqrt\epsilon)/L$. The three signed permutations for its induction to $G_\mathbf Q$ have sign product one: the product of the three conjugate square roots of $\epsilon$ is a square root of the rational square $N\epsilon$, hence is rational (up to sign). The permutation quotient is $S_3$ with quadratic field $M=\mathbf Q(\sqrt{-3})$. The kernel of the signed representation over $S_3$ is either zero or the full two-dimensional space of even sign changes. If zero, the nontrivial quadratic extension of $L$ would be $L(\sqrt{-3})$, impossible because $\epsilon$ is positive at the real place. The image is therefore the full $S_4$. This proof allows ramification at $2,3$ in $L(\sqrt\epsilon)$.

For a single $D_0=r$ take $d_0=-1$. The [ordinary-class comparison](R2119-original-ramified-primes-in-the-ordinary-ideal-classes-of-the-cubic-resolvent.md) shows that $\Gamma(\zeta_8)$, with $\Gamma$ the Gaussian ring class field of conductor $2p$, is disjoint from this $S_4$ field: its degree is prime to three and its ramification misses three, whereas the unique quadratic quotient of $S_4$ gives $M$. Among lifts of any transposition in $S_3$, half have negative sign on its fixed coordinate, which is $\chi(\mathfrak r)$. Chebotarev for the disjoint compositum proves the relative density. The construction imposes a genuine condition for every $p$ in the displayed progressions while leaving other rotation fields, other ranges of $J$, and many $r$ in this range unresolved.

## 5. Scalar local classes at every small inert auxiliary prime

Return to arbitrary $J=a(n/m_0)^3$ in lowest cubic coordinates, $(n,m_0)=1$, $m_0>0$, and $D_0=r$ a single prime as in (A). The original factorization uses $\omega=n\theta-12m_0$. Modulo rational scalars we can equally use $\omega_0=\tau-12$, $\tau=(n/m_0)\theta=\sqrt[3]J$. In this section let $\ell\in\Lambda$ be inert in the **actual** $K$. It cannot equal $r$, since $r\ge p^2+4$ by the Gaussian representation. We claim that $\omega_0$ at $\ell$ is a scalar times a square in $L\otimes\mathbf Q_\ell$.

The algebra is $\mathbf Q_\ell\times T$, with $T=\mathbf Q_\ell(\zeta_3)$ unramified quadratic; under an identification, $\tau$ has coordinates $b,b\zeta_3$, where $b^3=J$. If $v_\ell J>0$ both components of $\tau-12$ are $-12$ times squares. If $v_\ell J<0$ the factors $1-12/\tau$ are squares and the ratio of the two components of $\tau$ is $\zeta_3$, itself a square. This covers possible true denominators inside the chosen auxiliary range.

Suppose $v_\ell J=0$. The curve has potentially good reduction, with special invariant not zero. In characteristic $\ell\ge5$ its geometric automorphism group has order two or four. The inertia is contained in the nonsplit Cartan because $K$ is unramified here and, since its determinant is one, its residual order divides $p+1$, which has only one factor of two. Geometric finite inertia of order dividing four acts faithfully on $E[p]$ for $p>37$. Thus the finite inertia is scalar of order at most two. A local quadratic twist makes the curve good (the possible tame quadratic inertia character extends to the local Galois group; then use the good-reduction criterion). Twisting preserves the projective $3$-division action and the Cartan quotient. The good Frobenius has trace $0\bmod p$ because it is outside the nonsplit Cartan. Its integral trace is zero since $2\sqrt\ell<p$. On the good $3$-torsion its characteristic polynomial reduces to $X^2-1$ modulo three, with distinct roots; it acts on the four order-three subgroups by a single transposition.

We give the squareclass calculation linking that *specific* action to $\omega_0$. In a rational short equation $y^2=x^3+A x+B$ the four roots $x_i$ of the monic $3$-division quartic satisfy
$$
       x^4+2A x^2+4Bx-A^2/3=0.
$$
For a partition into two pairs let $t=(x_i+x_j)^2$. Factoring the quartic into the two pair quadratics, whose linear coefficients are opposite, gives $(t+4A/3)^3=-\Delta/27$ with $\Delta=-16(4A^3+27B^2)$. Thus its three possibilities are the conjugates of
$$
       t=\frac{c_4}{36}\frac{\tau-12}{\tau},\qquad
        \frac{t}{(\tau-12)/(J-1728)}
                       =\left(\frac{c_6}{6\sqrt[3]\Delta}\right)^2,
               \quad \sqrt[3]\Delta=c_4/\tau .
$$
Here $c_4=-48A$ and $J-1728=c_6^2/\Delta$. This direct computation identifies the local relative class used in the sieve; the underlying original cubic resolvent is the one already used in R2042, §1, and its source R96, §2.2; no novelty is claimed for that resolvent. In the linear factor at $\ell$ the partition is the unique one fixed by the transposition. Each of its two pairs is preserved, so the sum $x_i+x_j$ is fixed by Frobenius. The projective inertia is trivial on this quartic; equivalently use the good quadratic twist in this calculation, which changes $t$ by a square. Therefore $(\tau-12)/(J-1728)$ is square in the linear component $\mathbf Q_\ell$.

Write $\omega_0=(x,z)$ in $\mathbf Q_\ell\times T$. Since its norm is $J-1728$, the last squareclass is $1/N_{T/\mathbf Q_\ell}z$. Here $z=b\zeta_3-12$ is a unit: $b$ is a rational unit and the residue of $\zeta_3$ is not in $\mathbf F_\ell$. A unit in the unramified quadratic field at odd $\ell$ is square if and only if its norm is square. Thus $z$ is square, and $x$ has even valuation: $v_\ell(J-1728)=v_\ell x$ is even by R1927, (1), since $\ell$ divides neither the rotation-field radicand nor the denominator in this unit case. Every rational unit is square in $T$, so $z/x$ is square in $T$. This proves the claim and includes $J\equiv1728\bmod\ell$.

## 6. All rational invariants and the number of allowed signs

Fix a subset $U\subset\Lambda$ of size $u$, ultimately the primes inert in $K$. Take $S$ in $L$ to contain the dyadic and ternary primes and both primes above every member of $U$. The positive $S$-units have dimension $4+2u$ modulo squares by the same unit theorem. Their norms modulo squares lie in the $2+u$ dimensional space of positive rational units outside $2,3,U$. Choose $d=2+u$ independent positive $S$-units $\epsilon_i$ modulo squares with square norm. At every auxiliary prime of $U$, §5 makes the local Hilbert evaluation one for every $\epsilon_i$. At the real place positivity does the same. Away from $2,3,U$ the only odd prime ideal valuation of $\omega$ is at the unique degree-one prime $\mathfrak r$ above $r$, by the original integral factorization of its norm in R1927 and the cubic-resolvent factorization theorem. Consequently its Frobenius sign vector $(\chi_i(\mathfrak r))$ is the product of the two remaining local sign vectors, at two and three.

At two the rational number $x=n/m_0$ is integral and $v_2J=4$ or $v_2J\ge13$. In the latter case $x\theta-12$ differs from $-12$ by a relative term of $\lambda$-valuation at least seven, hence is scalar times a square. In the former case §2 applies with $n'$ replaced by $x/2$. The unit $t$ may now have either odd residue modulo four. The same Hensel argument gives only two possible relative squareclasses, namely the identity if $t\equiv1\bmod4$ and the class of $1-3\lambda^2$ if $t\equiv3\bmod4$. The denominator $m_0$ is a rational scalar throughout.

At three $x$ is again integral. The ratio computation in §3 applies with $n$ replaced by $x$. If the ratio is not already a square, it equals $1-b\pi/(3^hD)$ with $h\ge1$, $D$ a unit, as there. In the ramified ternary field its squareclass is $\pi$ times that of a rational unit, since $[3]=[-1]$. There are at most the three possibilities $1,\pi,-\pi$, whether or not the denominator has poles of odd order. Hence at most six vectors in $\{\pm1\}^d$ can occur for this $U$. No labels of the degree-one primes, signs, or conjugates are chosen after examining $r$.

## 7. Independent signs and the averaging in (A)

Let $T_0=L(\sqrt{-3})$ be the $S_3$ closure of $L$, and let $H$ be the compositum of the normal closures over $\mathbf Q$ of the $d$ extensions $L(\sqrt{\epsilon_i})$. For each $i$, as in §4 its signed image is $S_4$. The kernel $V_H$ of $\operatorname{Gal}(H/\mathbf Q)\to S_3$ is a subgroup of a direct sum of $d$ copies of the even sign vectors. Conjugation by a lift of a three-cycle acts by the coordinate three-cycle on each such plane, so its difference from the identity is invertible there and on the invariant subgroup $V_H$. Consequently any quotient of order prime to three kills $V_H$ (in such a quotient the lift acts trivially on the kernel: take its odd-order lift of order three, available by Cauchy's theorem in the preimage of the cyclic group). Such a quotient thus factors through $S_3$ and is trivial or the sign quotient with quadratic field $M=\mathbf Q(\sqrt{-3})$.

For a fixed transposition in $S_3$, the $d$ signs on its fixed coordinate are uniformly distributed over $\{\pm1\}^d$ in its lifts. Indeed the elements $\epsilon_i$ remain independent modulo squares in $T_0$: a nontrivial product is positive at the real embedding of $L$, and if it first became square in $T_0$ it would give the quadratic extension $T_0/L$, which complexifies that place. Kummer theory on $T_0$ now makes the restriction of $V_H$ to the $d$ chosen square roots surjective onto $\{\pm1\}^d$. Multiplication by the kernel therefore gives equal fibres for each sign vector. This argument does not require independence of entire $S_4$ fields.

For the distribution of auxiliary splitting signs use
$$
         C=\Gamma_p(\zeta_8,\sqrt{\ell^*}:\ell\in\Lambda),\qquad
                \ell^*=(-1)^{(\ell-1)/2}\ell .
$$
The Gaussian ring class number for conductor $p$ is $(p-1)/2$; for conductor $2p$ it is $p-1$. Either choice, after the indicated multiquadratic extension, has degree prime to three. It is unramified at three and is therefore disjoint from $H$ by the preceding quotient argument. The quadratic characters of the various $\ell^*$ are independent over $\Gamma_p(\zeta_8)$ since each introduces ramification at a different prime away from $2,p$. Specifying $U$ means prescribing $(\frac{-3r}{\ell})=-1$ for $\ell\in U$ and $+1$ otherwise. By quadratic reciprocity these signs have every pattern with conditional density $2^{-m}$ after the Gaussian and dyadic conditions and $r\equiv2\bmod3$. The last condition asks for a transposition in the cubic quotient. For each $U$ the preceding sign count and Chebotarev in the disjoint compositum bound the allowed fraction by $\min(1,6/2^{2+u})$. Summation gives (A).

Each such sign sieve by itself admits infinitely many primes, for instance all positive signs on the fixed coordinate with the prescribed comparison and auxiliary data. No uniform Chebotarev error in $p$ or effective lower bound on all surviving $r$ is claimed. In particular the density estimate cannot be compared as a bound for an individual input with the earlier archimedean height estimate.