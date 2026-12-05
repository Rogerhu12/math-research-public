# The original signed Jacobi values on every connected division group and their opposite-field Fourier coefficients

Take either original signed Jacobi factor $P=P_d$ of R43, with its fixed sign and normalization. Put $K=\mathbf Q(i)$. Let $E'$ be the elliptic curve uniformized by $z\pmod{2\Omega\mathbf Z[i]}$, with the algebraic tangent used by R43. It is a fixed $K$-model of the lemniscatic elliptic curve, isomorphic after the indicated scaling by two. Pull $U,\Sigma,s,t,X$ to this period lattice. The smooth branches of $s,t$ are then elliptic functions, defined over $K$ by their algebraic Laurent expansions in $z$. In particular the factor $r_d=t^{e_d}A_d(X)$ in $P=U^d r_d$ belongs to $K(E')$, with $e_{137}=0,e_{219}=1$. The old common period-doubling introduces no cost at our odd study primes. The formal coordinate on $E'$ identifies its connected $p$-division points with the points used for the original measure via the same algebraic tangent. In ordinary integral parameters this is an invertible isogeny, with unit tangent and the formal-group identification transported along it.

The Fourier values below are the actual values of the original R43 bounded additive Amice transform. They are evaluated at nonzero torsion in the smooth formal parameter, not by inserting the value zero of the $p$-adic logarithm into an additive Taylor series. For all sufficiently large split primes $p=\pi\bar\pi$, use the embedding with $\pi$ the connected direction and the ordinary multiplicative formal frame of R43. For $q=p^j,\ j\ge1$, let $Q$ be the connected $\pi^j$-torsion generator matching a chosen primitive $q$th root of unity $\zeta$ under that identification. Write $P_{\rm ar}(Q)$ for this smooth value, and likewise for multiples of $Q$, with $P_{\rm ar}(O)=0$.

There is a **fixed** positive integer $C=C_d$, independent of $p,j$, such that

1. $P_{\rm ar}(bQ)\in K(bQ)$ and $C P_{\rm ar}(bQ)$ is an algebraic integer for all $b\bmod q$. At every complex embedding $\lvert P_{\rm ar}(bQ)\rvert\le C'_d$ uniformly. These values are Galois covariant over $K$.
2. The genuine cell masses $m_{a,j}=\mu_d(a+q\mathbf Z_p)$ belong to the **opposite** field $L_j=K(E'[\bar\pi^j])$, with $\sigma m_{a,j}=m_{v a,j}$ if $\sigma$ acts by $v$ on $E'[\bar\pi^j]$. Every $B_{a,j}=C\bar\pi^j m_{a,j}$ is an algebraic integer. At every complex embedding,
$$
 \sum_{a\bmod q}|m_{a,j}|^2\le (C'_d)^2,\qquad
 \sum_{a\bmod q}|B_{a,j}|^2\le (C C'_d)^2 q.                              \tag{1}
$$
Each individual $B_{a,j}$ with $p\nmid a$ has absolute logarithmic Weil height bounded just in terms of the fixed row. On the R81 positive-density set all these unit-class $B_{a,j}$ are nonzero, at every depth.
3. With compatible roots and representatives as $j$ grows, the actual integral cells satisfy
$$
 \operatorname{Tr}_{L_{j+1}/L_j} B_{a,j+1}=\bar\pi B_{a,j}\quad (p\nmid a).
                                                                            \tag{2}
$$
The principal logarithmic derivative is read from these signed integers, without first squaring:
$$
 M'_{d,p}(0)\equiv (C\bar\pi^j)^{-1}
      \sum_{a\in(\mathbf Z/q)^\times} r_j(a)\, B_{a,j}
                  \pmod {p^{\,j-1}} .                                      \tag{3}
$$
Here $r_j(a)$ is any integer representative of $\log\langle a\rangle/\log(1+p)\pmod{p^{j-1}}$ and $p$ avoids $C$. In the numerator of (3) one can equally use Gaussian representatives modulo $\pi^{j-1}$. Formula (3) is an equality of congruences at the selected $\pi$-adic embedding. If $M'_{d,p}(0)=0$, the numerator is divisible by $\pi^{j-1}$ in $\mathcal O_{L_j}$, at **all** primes above $\pi$. This keeps every unit class and its original sign.

**Descent from all Gaussian multiplications.** For every nonzero $a\in\mathbf Z[i]$, the quotients $R_a^U(z)=U(az)/U(z)^{N a}$ and $R_a^P(z)=P(az)/P(z)^{N a}$ are meromorphic functions on $E'$. Indeed all semicharacters are trivial on the doubled lattice and the exponent multipliers cancel exactly, since $\bar a a=N a$. Their polar divisors are bounded by multiples of the $K$-defined effective zero divisors of $U$ and $P$. For $U$ these are the preimages under doubling of $T=(0,0)$; for $P$ one can equivalently use $P=U^d r_d$. Their Laurent expansions at the identity have coefficients in $K$, by the original Hurwitz recurrences and $a\in K$. They belong to $K(E')$: in the Riemann–Roch space of the indicated fixed polar bound, expanded to $\mathbf C$, finitely many Laurent coefficients distinguish a vector, and the system in a $K$-basis has coefficients and right-hand side in $K$. This works for every $a$, including nonunits at the old level; no old Hecke operator is asserted. As identities of ordinary smooth germs, $P([a]t)=R_a^P(t)P(t)^{N a}$ and its $U$ analogue hold at every connected torsion point in question, by cross-multiplication and the integral analytic R43 series. For all sufficiently large $p$ the leading fourth-order coefficient of $P$ is a unit, hence at nonzero $t$ in the open unit disk its value is nonzero; $U$ is a unit there.

Write $\pi^j=A+iB$. Since $\pi\ne\bar\pi$ as Gaussian primes, $\gcd(A,B)=1$. The four endomorphisms $a=1\pm\pi^j,\,1\pm i\pi^j$ fix the entire connected group. The four integers $N a-1=q\pm2A,q\pm2B$ are odd; their gcd divides $4A,4B$ and consequently is one. The value of each $R_a^P$ at a nonzero $Q'$ in the group is $P_{\rm ar}(Q')^{1-N a}$. A Bézout product of the four rational functions evaluates to $P_{\rm ar}(Q')$ itself. The same functions and exponents apply to all Galois conjugates and all nonzero multiples of $Q$. This proves the field descent and equivariance, also for $U_{\rm ar}$. In particular it resolves the phase: taking absolute values or arbitrary independent roots would not have given these field statements.

**All archimedean and finite absolute values.** At a complex embedding identify $Q'$ with $z=\Omega w$ modulo $2\Omega\mathbf Z[i]$; the conjugate embedding uses the conjugate marking and gives the same estimate. For a rational integer $m=1+q$ we have $mQ'=Q'$. The modulus of the theta multiplier for translation by $h=(m-1)w$ is
$\exp(\pi d(|mw|^2-|w|^2)/2)$. From the algebraic equality $P_{\rm ar}(Q')^{1-m^2}=R_m^P(Q')$ one thus obtains the exact modulus
$$
             |P_{\rm ar}(Q')|=e^{-\pi d|w|^2/2}\,|P_d(\Omega w)|.
$$
The right side is the norm of a fixed continuous section on the compact torus and is uniformly bounded. This uses the original smooth $p$-adic specialization on its algebraic phase branch.

For finite bounds pass to a fixed number field giving everywhere good reduction of $E'$ (only the finitely many bad places need a potentially good extension). One may argue instead over a fixed local good-reduction extension at each bad place. Let $\mathcal E$ be the smooth proper elliptic model at the given place and use the valuation with a uniformizer of this fixed field of value one. Put $D_U=\operatorname{div}_0 U$ on $E'$, $\overline D_U$ its closure, and $e_v=i_v(O,\overline D_U)$. They are disjoint on the generic fibre. The identity $R_m^U(O)=1$ identifies its vertical divisor exactly:
$$
 {\rm div}_{\mathcal E}R_m^U=[m]^*\overline D_U-m^2\overline D_U
                                  +(m^2-1)e_v\,\mathcal E_v .
$$
The difference is supported on the single irreducible special fibre by the generic divisor formula. Pulling back by the identity section proves its coefficient, since $[m]O=O$. Pulling back by $Q'$, normalizing intersection valuations through finite extensions, now gives
$$
                    v(U_{\rm ar}(Q'))=i_v(Q',\overline D_U)-e_v .
$$
In fact $U_{\rm ar}(Q')^{1-m^2}=R_m^U(Q')$ and $[m]Q'=Q'$. Neither $Q'$ nor its image lies in $D_U$. For the fixed algebraic $r_d=P/U^d$, its integral divisor equals $\overline D_P-d\overline D_U+k_v\mathcal E_v$ for a fixed constant $k_v$, since the generic divisor is exactly $D_P-dD_U$. Consequently
$$
 v(P_{\rm ar}(Q'))=i_v(Q',\overline D_P)+k_v-d e_v\ \ge k_v-d e_v .
$$
At all but finitely many places the two constants are zero, by spreading out the fixed divisors and sections and the disjointness of $O$ from $D_U$ on the generic fibre. Choosing one rational integer $C>0$ clears these finitely many lower bounds at every extension place, uniformly for all $Q'$. This handles bad reduction and collisions at the old places without claiming that the old closures are always disjoint.

**Opposite field and the full finite jet.** Ordinary finite Fourier inversion for the bounded original transform gives
$$
             m_{a,j}=q^{-1}\sum_{b\bmod q}\zeta^{-ab}P_{\rm ar}(bQ).
$$
The Weil pairing with a dual $\bar\pi^j$-division generator can be chosen to be $\zeta$; its pairing between the complementary lines is perfect. If a Galois element acts by $(u,v)$ on these two lines, it takes $\zeta$ to $\zeta^{uv}$ and $P_{\rm ar}(bQ)$ to $P_{\rm ar}(ubQ)$. Reindexing proves the opposite-field Galois action. In particular $Cq m_{a,j}$ is integral everywhere. At every prime over $\pi$ the original Amice coefficient is integral: this holds at the defining embedding by boundedness and at all its conjugates by the just-proved permutation of the actual cells. Therefore the factor $\pi^j$ in $q$ can be removed from the global denominator, giving the asserted integrality of $B_{a,j}$. Parseval on the complete finite group gives (1). Inertia at $\bar\pi$ acts on its connected line through the full character $(\mathbf Z/p^j)^\times$: the other line is étale and unramified, while the determinant on $p^j$-torsion is the cyclotomic character, surjective on this inertia. Thus all primitive $a$ form one Galois orbit and each occurs equally often for any fixed complex embedding of $K$. The mean of $|\sigma B_{a,j}|^2$ over this orbit is at most $(CC'_d)^2 q/\varphi(q)$. The elementary bound $\log^+ u\le\frac12\log(1+u^2)$, Jensen and global integrality give the uniform absolute height bound. A nonzero quadratic mass in R81 forces at least one unit cell to be nonzero already at $j=1$; at every depth at least one child is nonzero by additivity, hence every primitive cell by transitivity.

The $p$ lifts of a primitive class $a\bmod p^j$ are the conjugates over $L_j$ of a single lift at $j+1$, with multiplicity one by the same surjectivity. Additivity of the same measure gives (2). For (3), replace the integral of $\ell(x)$ over each unit cell by its value modulo $p^{j-1}$; the measure is bounded and integral. For the final divisibility under $M'_{d,p}=0$, conjugation by $v$ replaces each weight modulo $\pi^{j-1}$ by $r_j(a)-r_j(v)$, and each integer $B_{a,j}$ remains integral. The constant correction vanishes since $\sum_{a\ {\rm unit}} B_{a,j}=C\bar\pi^j\mu_d(\mathbf Z_p^\times)=0$ exactly. Therefore every conjugate of the integral numerator is divisible at the defining $\pi$-adic embedding, giving the claimed global ideal divisibility. The result supplies a single signed integer tower and an exact arithmetic interpretation of the original full derivative. An independent bound on this logarithmically weighted numerator sufficient for infinitely many $p$ remains open.