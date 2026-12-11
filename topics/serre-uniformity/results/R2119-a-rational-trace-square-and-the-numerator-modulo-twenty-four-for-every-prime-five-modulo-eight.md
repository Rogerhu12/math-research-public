# A rational trace square and the numerator modulo twenty-four for every prime five modulo eight

**Theorem (proved).** Let $p>37$, $p\equiv5\bmod8$ be a nonsplit-normalizer prime for a non-CM $E/\mathbf Q$. Write $J=A/B^p$ with $B>0$, $(A,B)=1$, and put $\epsilon=\operatorname{sign}(J-1728)$. Then
$$
        2\nmid A\ \Longrightarrow\ A\equiv-\epsilon\bmod8,\qquad
        3\nmid A\ \Longrightarrow\ A\equiv-\epsilon\bmod3 .             \tag{1}
$$
In particular
$$
                     (A,6)=1\quad\Longrightarrow\quad
                                  A\equiv-\epsilon\bmod24 .
$$
For sufficiently large $p$, an integral invariant prime to six thus satisfies $|J|\equiv23\bmod24$. There is no condition on the multiplicities, labels or number of poles. We derive a rational square identity valid also at inert auxiliary primes and calculate its first nonconstant dyadic bit.

## 1. Descent to a rational square

Here $M=2$ in [the pole-corrected comparison](R2119-removing-every-pole-from-the-real-comparison-and-a-simultaneous-numerator-test-at-two-and-three.md), so $T=\mathbf Q(\sqrt p)$ and $r=N_{F/T}R$. Let $P_0$ be any of the integral CM references there for which $p$ is inert, with type sign $\epsilon_0$. Put
$$
               \alpha=r(P)/r(P_0),\qquad \delta=\epsilon\epsilon_0.
$$
Then
$$
           \boxed{\quad U=\alpha+2+\alpha^{-1}
                      =\delta B\,v^2,\qquad v\in\mathbf Q.\quad}          \tag{2}
$$
The norm of $R$ to $\mathbf Q$ is $-1$ by [signed descent (5)](R2119-signed-descent-and-an-exact-twenty-fourth-power-for-every-individual-norm-product.md), so $\alpha$ has norm one. The two signs of $\alpha$ are both $\delta$: use §3 of the pole-corrected comparison, where $M\mid 2k$ is now automatic, so the order computation gives zero signature for equal types and the all-ones signature otherwise. By §§1–2 there, $\alpha/B$ has even finite orders, and the unit signatures in $T$ are full. This gives
$$
                     \alpha=\delta B\,y^2,\qquad y\in T^\times .
$$

It is essential to fix the sign of $N_{T/\mathbf Q}y$, even though its absolute value is already $1/B$. At the unique place over $p$, $\alpha\equiv1$ by [signed descent (6)](R2119-signed-descent-and-an-exact-twenty-fourth-power-for-every-individual-norm-product.md): every $R$ reduces to the same $a$. For clarity the same computation applies to the CM references. They have potentially good supersingular reduction at the inert prime and good reduction up to unramified extension and twist (their discriminants are prime to $p$). On a good model the $p$-torsion is formal, and the unramified quadratic CM order at $p$ acts transitively on its nonzero vectors modulo $p$ by endomorphisms with unit derivative. Hence their formal parameters have equal valuation. The reduced linear ratios in §2 of signed descent identify the Cartan action with multiplication in $\mathbf F_{p^2}$ directly by reduction of these derivatives. Equations (7)–(8) there give the same residue, independently of the CM order.

Since $p\nmid B$, $y$ is a unit at $p$. Conjugation acts trivially on the residue field. Thus
$$
           N_{T/\mathbf Q}y\equiv y^2\equiv1/(\delta B)\bmod\sqrt p,
                   \qquad N_{T/\mathbf Q}y=1/(\delta B).
$$
The two candidates differ modulo the odd prime $p$. Writing $y'$ for the conjugate now gives $\alpha^{-1}=\delta B(y')^2$ and $U=\delta B(y+y')^2$, proving (2). In particular $\alpha=-1$ is impossible.

For every odd prime $q\ne p$ of common noncuspidal marked reduction with $P_0$, $\alpha\equiv1$ at all places over $q$ and $U\equiv4\bmod q$. Consequently
$$
                             (\delta B/q)=1 .                            \tag{3}
$$
Formula (3) also applies to inert $q$. At $q=3$ when $3\nmid A$, use exactly the good models and CM references of §4 of the pole-corrected comparison. They give $\epsilon_0\equiv-J\bmod3$. Then $\delta B\equiv1\bmod3$ proves the second assertion of (1).

## 2. Determining the dyadic derivative without differentiating a Siegel function

Suppose $2\nmid A$. Write $P_1,P_3$ for the CM references of invariants
$$
               J_1=-3375\equiv1\bmod8,\qquad J_3=255^3\equiv-1\bmod8.
$$
They exist since the ordinary trace forces $(-7/p)=-1$. At the unramified dyadic completion of $T$ the function $r$ on the ordinary marked residue disk can be written as a power series in $j-J_1$ with integral coefficients and unit constant term. Indeed, use the good model $y^2+xy=x^3+C$ with $j=1/(-C-432 C^2)$. The equation for $C$ has unit derivative at the special point. Over an unramified extension trivializing special-fiber $p$-torsion, the torsion sections and the chosen Cartan lift uniquely over the complete local ring in $j-J_1$. The marked branch descends by the uniqueness of the Frobenius Cartan on the special fiber. The signed ratios are units there. This also shows directly that the same power series works when centered at either $J_i$, with identical derivative modulo two.

Now $\beta=r(P_3)/r(P_1)$ belongs to $1+2\mathcal O$ and has norm one. Its two real signs are negative by the computation in §1. Since the CM points are integral, $\beta$ is a unit. Thus $\beta\notin1+4\mathcal O$: that would make it a global square by §2 of the pole-corrected comparison, impossible at infinity. Write $\beta=1+2w$. Since 2 is inert in $T$, the norm condition implies
$$
                  \operatorname{Tr}_{\mathbf F_4/\mathbf F_2}\bar w=0,
                       \qquad \bar w\ne0,\qquad \bar w=1 .
$$
Here one can equally obtain the norm condition and unit assertion just from the modular units and their all-finite orders, without applying any non-CM conclusion to the reference points. As $(J_3-J_1)/2$ is odd, the logarithmic derivative $r'/r$ on this disk therefore reduces to **one**.

Choose $P_0=P_i$ with $J\equiv J_i\bmod4$ and write $t=(J-J_i)/4\in\mathbf Z_2$. The derivative computation gives
$$
         \alpha\equiv1+4t\bmod8,\qquad
         U/4=1+\frac{(\alpha-1)^2}{4\alpha}\equiv1+4t\bmod8 .
$$
By (2), $v/2$ is a rational dyadic unit, whose square is $1\bmod8$. We obtain
$$
                    \delta B\equiv1+4t\equiv J/J_i\bmod8 .
$$
Multiplying by $J$ and using $B^p\equiv B$, $J^2\equiv1$ and $J_i\equiv-\epsilon_0\bmod8$ gives $A\equiv-\epsilon\bmod8$ as desired.

The integral assertion follows by the open image theorem on the finite interval $[0,1728]$ away from CM. Neither the rational trace identity nor the numerator test so far rules out all compatible points.
