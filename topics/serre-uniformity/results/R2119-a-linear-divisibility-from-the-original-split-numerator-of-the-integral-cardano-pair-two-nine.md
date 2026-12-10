# A linear divisibility from the original split numerator of the integral Cardano pair (2,9)

**Proved.** Let $E/\mathbf Q$ be non-CM, with integral invariant and with actual Cartan and binary sign fields both $M=\mathbf Q(\zeta)$, $\zeta^2+\zeta+1=0$. Use the ordered Cardano factors $U+V=16,\ J=27UV$, the Mordell model $A_b:Y^2=X^3+b^2$, and the orientation in which the cubic comparison with $A_1$ is $\kappa_b^{-1}$. Here $\kappa_b(g)=g(\sqrt[3]b)/\sqrt[3]b$. Consider the actual rank-zero side $A_{b/U}(\mathbf Q)$ on the residual pair
$$
             V=2y^3=16s^3,\qquad U=16(1-s^3),\qquad [b]=[9U].
$$
The [eventual three-pair theorem](R2119-three-fixed-pairs-for-a-rank-zero-cardano-side-of-the-original-integral-invariant.md) and the [signed Frobenius comparison on those pairs](R2119-signed-frobenius-on-the-three-cardano-pairs-and-an-unavoidable-large-split-contact.md) give the following precise inputs. As proved by the [fixed-frequency second moment](R2119-a-fixed-frequency-second-moment-on-the-original-rotation-and-the-remaining-integral-cardano-pair.md), this is the only possible rank-zero pair for sufficiently large actual primes. The parameter $s=y/2$ is integral. Either $4\mid s,\ d=2$, or $s\equiv1\bmod32,\ d=-2$. At every sufficiently large actual prime on this side, $3\mid v_pJ$; the local classes of $b$ and $U/V$ give the same line at three. For the model
$$
 F:Y^2=X^3+3U^3(2)yX+2U^4(2)(8-V)
$$
the signed comparison is between $F^{(d)}$ and $A_{9U}$, over $G_M$ in the physical Cartan marking. Let $P$ be any product of coprime attained powers $p^h,\ p>37$, each satisfying these inputs at its prime. The same $s,c=9,d$ are used at every factor. The conclusions concern this particular comparison; no assumption is made that other large primes select the same Cardano pair. At any individual $p>37$ the local and signed inputs above suffice without an asymptotic assertion about the other pairs.

Put
$$
 N=(s^2+s+1)/3,\qquad \beta=(s-\zeta)/(1-\zeta).
$$
Below $N$ is an integer prime to six, and $N=N_{M/\mathbf Q}(\beta)$. For each $q\mid N$ let $\mathfrak q=(q,\zeta-s)$; it is the unique prime above $q$ dividing $\beta$. Put $m_q=v_qN$. In the Eisenstein ring take the generator $\lambda\equiv1\bmod 2(1-\zeta)$ of
$$
             \prod_{\substack{q\mid N\\3\mid m_q}}\mathfrak q^{m_q/3}.
$$
An empty product gives $\lambda=1$. Define $\omega=-\zeta$ if $d=-2$, and $\omega=\zeta(\frac{-1}{N_{M/\mathbf Q}\lambda})$ if $d=2$. The character at norm one has value one. Set $\tau_\zeta=1-\zeta,\ \tau_{-\zeta}=\zeta^2$. Then
$$
 \boxed{\quad P^2\ \mid\
 L(s)=\frac{(s-\zeta)\bar\lambda^{\,3}
                  -\omega(s-\bar\zeta)\lambda^3}{\tau_\omega}
                        \ \in\mathbf Z\setminus\{0\}.\quad}                 \tag{1}
$$
Once the indicated cube divisor is read off, the right side is one specified integral linear expression in $s$ (a constant is allowed). In particular $P^2\le |L(s)|\le2\sqrt{3N}\,|N_{M/\mathbf Q}\lambda|^{3/2}$. The actual integer can be much smaller. If no positive $m_q$ is divisible by three, including when $N$ is cubefree, (1) becomes
$$
 \begin{array}{ll}
 4\mid s: & P^2\mid s+1,\\
 s\equiv1\bmod32: & \displaystyle\prod_{p^h\parallel P}p^{\,3\lceil2h/3\rceil}\mid s-1 .
 \end{array}                                                            \tag{2}
$$
In the first row every $p\mid P$ must be a supersingular prime of the single non-CM invariant $j=-13824$. In the second, if $s-1$ is cubefree outside a fixed finite set $S$, all these original primes belong to $S$. The latter assertion excludes the actual (2,9) rank-zero branch at all sufficiently large $p$ on the indicated inputs.

## The signed phase at the split contacts

At three $v_3V=0,\ v_3U\equiv2\bmod3$, and the two nontrivial classes are inverse. Indeed $3\mid s$, or $s\equiv-1\bmod3$, would make $v_3U=0,\ v_3V=0\bmod3$, incompatible with $v_3 b=2\bmod3$ and equality of the local lines. Hence $s\equiv1\bmod3$. For $k=v_3U$, the required relation $2+k\equiv\pm k\bmod3$ forces the negative sign and $k\equiv2$. Its unit component says $12(1-s^3)$ is a cube in $\mathbf Q_3^\times$, since $bU/V=144(1-s^3)^2/s^3$. Thus $v_3(s-1)\equiv1\bmod3$. If it is one, write $s=1+3n$: the unit $4n(1+3n+3n^2)$ must be $\pm1\bmod9$. For $n\equiv1\bmod3$ this is $n\bmod9$, and for $n\equiv2\bmod3$ it is $4n\bmod9$. This gives $n\equiv1,2\bmod9$, respectively. In all cases
$$
                        s\bmod27\ \in\{1,4,7\}.                       \tag{3}
$$
As $s\equiv1\bmod3$, the numerator of $N$ has valuation one at three. It is odd. The assertion about the prime above each factor of $N$ follows from $\zeta\equiv s$ there and $\zeta-\bar\zeta$ being a unit away from three. In particular $q\equiv1\bmod3$ and $q\ne p$.

For $\mathfrak q\mid\beta$ with $3\nmid m_q$, let $\pi=\psi_0(\mathrm{Frob}_{\mathfrak q})$, where $\psi_0$ is the CM character of $A_1$. It is the generator of $\mathfrak q$ congruent to one modulo $2(1-\zeta)$. Indeed the good Frobenius endomorphism has zero differential modulo $\mathfrak q$, and has norm $q$. All $A_1[2]$ and $A_1[1-\zeta]$ are defined over $M$, the latter subgroup having points $(0,\pm1)$ off the origin. Units $\mu_6$ map bijectively onto the units of this six-divisor modulus by the Chinese remainder theorem.

In $F^{(d)}$ the short constant coefficient is $B=4d^3 U^4(8-V)$; in $A_{9U}$ it is $C=81U^2$. At $\mathfrak q$ one has $v_qU=m_q,\ V\equiv16$. Upon using a sixth root of $B$, the good model of $F^{(d)}$ reduces to $Y^2=X^3+1$: the valuation of the linear coefficient minus $2v_q(B)/3$ is $m_q/3>0$. Étale specialization identifies its prime-to-$q$ action with the local sextic twist of $A_1$ by $B$, including all Frobenius lifts. The two cubic inertias on the geometrically CM-oriented lines are opposite since $v_qB=4m_q,\ v_qC=2m_q$. The true signed comparison consequently takes the conjugate CM orientation here. More explicitly, a primitive order-three inertia element generates the unramified quadratic Cartan algebra modulo $p^h$; a conjugating matrix therefore normalizes that algebra modulo $p^h$, and the inertia values force its nonidentity automorphism.

This orientation also fixes the diagonal coefficient modulo $p^{2h}$. In a lift of the comparison basis, the $p^{2h}$-level local change is a Cartan-normalizing lift followed by $1+p^hX$. The Cartan component of $[X,m_z]$ vanishes for multiplication $m_z$, by the direct-sum decomposition into multiplication and conjugate-linear maps. Hence conjugation by $1+p^h X$ leaves the Cartan coefficient unchanged modulo $p^{2h}$. On the other hand the original doubled diagonal character equals the true signed CM character at this precision: the twelfth-power comparison for integral $J$ and class number one leaves only the Teichmüller lift of the residual discrepancy, which the signed model removed. This uses [the doubled coefficient theorem](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md), without requiring that the full representation normalize a Cartan at precision $p^{2h}$.

For a short coefficient $D$ write $\theta_D(g)=g(D^{1/6})/D^{1/6}$ on $G_{M_{\mathfrak q}}$. The CM character on its good line is $\psi_0\theta_D^{-1}$. The reverse equality gives $\pi/\bar\pi=\theta_{BC}(\mathrm{Frob}_{\mathfrak q})$ modulo $p^{2h}$. Here $BC/U^6=324d^3(8-V)\equiv-2592d^3\bmod\mathfrak q$. This last unit is $144^2$ if $d=-2$, and $-144^2$ if $d=2$. Since $144=18\cdot2^3$, we have proved simultaneously
$$
  \frac{\pi}{\bar\pi}\equiv
  \kappa_{18}(\mathrm{Frob}_{\mathfrak q})
       \left(\frac{-1}{q}\right)^{[d=2]}\pmod{P^2}.                 \tag{4}
$$
All roots of unity here refer to the same $\zeta\in M$ and reductions in $O_M/P^2$. The unramified Euler value on the right is independent of a Frobenius lift. At a single such $q$, (4) already forces $q\ge P^4/4$: the nonzero algebraic integer $\pi-\theta_{BC}\bar\pi$ belongs to $P^2O_M$, has complex absolute value at most $2\sqrt q$, and nonzero Eisenstein integers have absolute value at least one.

## Evaluation on the actual parameter

The primary generator of $(\beta)$ is $\beta^*=u\beta$ with $u=\zeta$ for even $s$, and $u=1$ for odd $s$. Indeed $\beta=((2s+1)+(s-1)\zeta)/3$ is one modulo $1-\zeta$ and has the claimed correction modulo two. Let $\chi$ be the ideal character on the right of (4). Multiply (4) with exponents $m_q$ over those prime ideals where $3\nmid m_q$. As $\beta^*/\lambda^3$ is the primary generator of their product with multiplicities, and $(1-\zeta)/(1-\bar\zeta)=-\zeta$, the result is
$$
 \frac{s-\zeta}{s-\bar\zeta}
 \equiv -\zeta u^{-2}\chi((\beta))\,\chi((\lambda))^{-3}
                              (\lambda/\bar\lambda)^3 \pmod{P^2}.
                                                                    \tag{5}
$$
Only the quadratic factor can contribute $\chi((\lambda))^{-3}$, which is $(\frac{-1}{N\lambda})^{[d=2]}$. For $4\mid s$ the integer $N\equiv3\bmod4$, giving $-\zeta u^{-2}\chi((\beta))=\zeta^2\kappa_{18}((\beta))$. For $s\equiv1\bmod32$ it is $-\zeta\kappa_{18}((\beta))$.

Here is the entire cubic ray calculation. The value of $\kappa_{18}((\beta))$ depends only on $s\bmod108$. Two such parameters have $\beta$'s with the same unit residue modulo two and quotient in $1+(1-\zeta)^5 O_{M,3}$ at three. At two the cubic Kummer character is tame. At three the latter units are cubes by Hensel's lemma, since the valuation exceeds $2v_{1-\zeta}(3)=4$. Away from two and three the character is unramified. Global reciprocity on the quotient of the two generators proves the claim. By (3), parity modulo four leaves only the following six rows. The representative may be used for the ray evaluation even if it is not an original point.

| $d$ | representatives $s\bmod108$ | $N$ at these representatives | $\kappa_{18}((\beta))$ |
|---|---|---|---|
| $2$ | $28,4,-20$ | $271,7,127$ | $\zeta^2,\zeta^2,\zeta^2$ |
| $-2$ | $1,-23,-47$ | $1,13^2,7\cdot103$ | $1,1,1$ |

At each indicated prime use the embedding $\zeta\equiv s\bmod q$ and $18^{(q-1)/3}$. In the first row the residues modulo $271,7,127$ are $242,2,19$, respectively, equal to $s^2$; repeated squaring gives $18^8=45,\ 18^{16}=128,\ 18^{64}=200\bmod271$, and $18^8=15,\ 18^{32}=79\bmod127$. At thirteen $18^4=1$. For $s=-47$ the residues modulo $7,103$ are $2,46$, giving $\zeta,\zeta^2$; at 103 use $18^2=15,\ 18^{16}=26,\ 18^{32}=58$. The primalities in the table follow by trial division up to the square roots.

These values give precisely the $\omega$ in (1). The numerator $D$ there has $\bar D=-\bar\omega D$. The two $\tau_\omega$ have this same conjugation ratio and are primitive in the integral basis $1,\zeta$, so $D/\tau_\omega$ is a rational integer. Each $p\mid P$ is prime to $\tau_\omega$. It is also prime to $\lambda$ since $p$ is inert, proving divisibility. There is always a prime $q\mid N$ with $3\nmid m_q$. Otherwise $N=t^3$ for a positive integer $t$ and
$$
                ((s+2)/(3t))^3+((1-s)/(3t))^3=1.
$$
Fermat's theorem for exponent three gives $s=1,-2$; the first gives $U=0$ and the second fails the dyadic alternatives. A prime above such an active $q$ distinguishes the fractional ideals of $(s-\zeta)/(s-\bar\zeta)$ and $(\lambda/\bar\lambda)^3$, so $D\ne0$. The stated bound follows from the ordinary complex absolute value. In fact put $a=N_{M/\mathbf Q}\lambda$. Since $\lambda^3\mid\beta$, both terms in $D$ are divisible by $a^3=\lambda^3\bar\lambda^3$. The integer $a$ is prime to $3P$, and $\tau_\omega$ divides three in the Eisenstein ring. Thus we have the stronger form
$$
       0\ne L(s)/a^3\in P^2\mathbf Z,\qquad
               P^2\le |L(s)/a^3|\le 2\sqrt{3N/a^3}.
$$
Only the active part of $N$ enters this last bound.

For $\lambda=1$, direct substitution in (1) gives $s+1$ up to sign for $\omega=\zeta$, and $s-1$ up to sign for $\omega=-\zeta$. In the latter row $v_pJ=v_p(s-1)$ whenever $p\mid s-1,\ p>37$, since $U=16(1-s^3)$ and $V$ is a unit there. The triplicity of $v_pJ$ proves the second divisibility in (2). In the first row $s\equiv-1\bmod p$ gives $J=-13824\bmod p$. This value differs from $0,1728\bmod p$ for $p>37$, since their differences are supported on two and three. The original potential good supersingularity at its own $p$ forces the claimed supersingularity of this fixed reduction.

## Size and finite local tests of the excluded inputs

Fix a finite set $S$ containing $2,3$, and choose the second dyadic and the permitted triadic disk, for example $s\equiv1\bmod32,\ s\equiv7\bmod27$. One can additionally arrange compatibility with both signed representations at any prescribed finite set of primes $r\ge5$, by including these in $S$. Locally take $s=1+6t^3$ with $t$ sufficiently divisible by $r$, and prescribe a sufficiently close fixed residue class for $s$. At such an $r$ we have $r\nmid N$. Write $U=t^3 U_0$ with $U_0\to-288$ as $t\to0$. After good scaling with $x=t^4X$ on $F^{(-2)}$ and $x=t^2X$ on $A_{9U}$ (and the corresponding $y$-scalings), the limiting short linear terms vanish, while the constant terms are $256\cdot288^4$ and $81\cdot288^2$. Their ratio is $2^{18}=8^6$. The two good special fibres are therefore isomorphic for $r\ge5$, including their rational Frobenius action on all prime-to-$r$ torsion. This calculation explains why cube factors at prescribed small primes in $s-1$ may be retained.

In the resulting fixed progression a positive proportion of integers $s$ have both $N$ and $s-1$ cubefree away from $S$. Indeed at each $r\notin S$ at most three classes modulo $r^3$ are forbidden: the two potential roots of $X^2+X+1$ are simple for $r\ge5$. The finite Chinese remainder sieve has positive limiting density bounded away from zero as its cutoff tends to infinity. For $1\le s\le X$ the sum of the tails beyond a cutoff $B$ is $O(X/B^2+X^{2/3})$ by summing $3(X/r^3+1)$ up to $O(X^{2/3})$. The primes of $S\setminus\{2,3\}$ can all be given the just-described progression with $r\nmid N$. Thus $N$ is cubefree everywhere, while $s-1$ is cubefree outside $S$. Formula (2) excludes every coefficient outside $S$ from this side subject to the original signed inputs. This gives infinitely many unbounded integral invariants. Their non-CM members are cofinite since only finitely many rational CM invariants exist. The progressions demonstrate the compatibility of the specified finite reduction tests; the argument does not assert existence of an exceptional coefficient at any of these invariants.
