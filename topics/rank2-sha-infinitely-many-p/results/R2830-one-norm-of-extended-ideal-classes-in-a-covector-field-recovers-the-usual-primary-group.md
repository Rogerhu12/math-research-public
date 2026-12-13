# R2830 — One norm of extended ideal classes in a covector field recovers the usual primary group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-norm-of-extended-ideal-classes-in-a-covector-field-recovers-the-usual-primary-group.md)。以下保留全部证明正文。

# One norm of extended ideal classes in a covector field recovers the usual primary group

Let $E/\mathbf Q$ be non-CM. Take $p>3$ of good reduction with full $p$-adic image, $p\nmid\#E(\mathbf F_p)$, and sufficiently large in terms of the finitely many bad places of $E$. Write $R_i=\mathbf Z/p^i$, $V_i=E[p^i]$, $F_b=\mathbf Q(V_b)$, and take $1\le m\le b$. Let $\lambda$ be a primitive element of $V_b^*=\operatorname{Hom}(V_b,R_b)$, with the ordinary contragredient action and trivial target. The field
$$
                  K=\mathbf Q(\lambda),\qquad
                  [K:\mathbf Q]=p^{2b}-p^{2b-2}                     \tag{1}
$$
is attached to the curve alone. In particular its definition involves no choice of a rational point or of a Selmer class. The central involution $-I$ induces an automorphism $\iota$ of $K$.

Complete $\lambda=e_1$ to a basis $(e_1,e_2)$ of $V_b^*$. The permutations of
$$
                            e_1,\ e_2,\ -e_1-e_2
$$
form a subgroup $\Gamma\simeq S_3$ of $\operatorname{Gal}(F_b/\mathbf Q)$. Put $J=F_b^\Gamma$, $D=F_b^{\operatorname{Stab}_\Gamma(e_1)}$. Thus $K\subset D$, $J\subset D$, and $D/J$ is cubic. The one correspondence used below is an ordinary map of ideal class groups,
$$
 \mathcal N:\operatorname{Cl}(J)\longrightarrow\operatorname{Cl}(K),
            \qquad \mathfrak a\longmapsto
            N_{D/K}(\mathfrak a\mathcal O_D).                       \tag{2}
$$
Write $C_{b,m}$ for $\operatorname{Cl}(K)/p^m$, divided also by the image of (2) and by every prime above $p$ and the old bad primes. Additional primes that may be divided out simultaneously are specified below. The involution preserves this quotient, since $-I$ commutes with $\Gamma$.

**Theorem.** There is a natural evaluation isomorphism
$$
 \ker\left(\operatorname{Sel}_{p^m}(E/\mathbf Q)
                 \longrightarrow E(\mathbf Q_p)/p^m\right)
                    \ \simeq\ \operatorname{Hom}(C_{b,m}^-,R_m).
                                                                    \tag{3}
$$
The superscript takes the minus eigenspace for $\iota$. At ordinary $p$ the same isomorphism holds with the entire $C_{b,m}$. All $b\ge m$ are allowed. For each good $\ell\ne p$ let $e_\ell$ be the $p$-valuation of the exponent of $E(\mathbf F_\ell)$. One may additionally divide out every prime above every $\ell$ with $e_\ell\le b-m$ in (3). In particular all rational primes through any specified $Y$ can be marked using $b=m+\lfloor\log_p(2Y+4)\rfloor$.

Here and below the strict kernel means local triviality as a class in $H^1(\mathbf Q_p,V_m)$. Via the injective Kummer map this is the displayed kernel. The positive and negative eigenspaces use idempotents with denominator two.

## Restriction to a single covector

Write $G= \mathrm{GL}_2(R_b)$ and $H=\operatorname{Stab}_G(\lambda)$. A cocycle representing a strict class $x$ gives an honest character
$$
      h_x:G_K\longrightarrow R_m,\qquad
                     g\longmapsto \lambda_m(x(g)),
$$
where $\lambda_m$ is the reduction of $\lambda$. The stabilizer fixes $\lambda_m$, so coboundaries give the zero character. The negative sign under $\iota$ follows by transporting the global cohomology class and replacing $\lambda_m$ by $-\lambda_m$. At $p$ the character is locally zero. At a fixed bad prime $\ell$, $E(\mathbf Q_\ell)[p]=0$ for all sufficiently large $p$, independently of $b,m$. Local duality and the local Euler characteristic at $\ell\ne p$ then give $H^1(\mathbf Q_\ell,V_m)=0$. At good $\ell\ne p$ the usual local condition is unramified. This proves that $h_x$ is a character of the indicated class group before imposing (2).

In fact let $F$ be arithmetic Frobenius on $T_pE$ at such an $\ell$ and $f$ the residue degree of any prime in $K$ above $\ell$. In coordinates for that prime, the corresponding row $\lambda'$ satisfies $\lambda' F^f=\lambda'\pmod {p^b}$. Choose an integral lift of the row and of the value $v$ of an unramified cocycle at Frobenius. The value on the prime is
$$
          \lambda'(F^f-1)(F-1)^{-1}v \pmod {p^m}.
$$
The cokernel of $F-1$ on the Tate lattice has the invariant factors of $E(\mathbf F_\ell)[p^\infty]$, by the Smith form or the action on $T_pE\otimes\mathbf Q_p/\mathbf Z_p$. Thus $p^{e_\ell}(F-1)^{-1}$ is integral. The prime value vanishes if $b-m\ge e_\ell$. The advertised interval follows from Hasse's bound. This argument fixes only a row at depth $b$, even when other coordinates of $F^f$ are far from the identity.

## Three conjugates and an ideal norm

For a character $h$ of the marked class group of $K$, and each primitive row $u=g\lambda$, define
$$
                 h_u(\tau)=h(g^{-1}\tau g),\qquad \tau\in G_{F_b},
$$
using any lift of $g$. This is well-defined, since $h$ is a character of $G_K$. Let $\bar h=h_\lambda$. We use the Artin isomorphism at the finite class group level, so $\bar h$ corresponds to $h\circ N_{F_b/K}$. On the negative eigenspace $h_{-u}=-h_u$. The condition $h\circ\mathcal N=0$ is equivalent to
$$
                      h_{e_1}+h_{e_2}+h_{-e_1-e_2}=0.               \tag{4}
$$
Indeed the sum over $\Gamma$ of the translates of $\bar h$ is twice the left side. For a class $z$ of $F_b$, its $\Gamma$-sum is the extension of $N_{F_b/J}z$. Conversely every extended class from $J$ occurs up to multiplication by six among such sums, by taking $z$ itself extended. Finally $N_{F_b/K}\operatorname{ext}_{F_b/J}=2N_{D/K}\operatorname{ext}_{D/J}$ since $[F_b:D]=2$. Both factors are units at $p$. This argument applies to ordinary classes before passage to any marked quotient.

For $h=h_x$ one has $h_u(\tau)=u_m(x(\tau))$, which gives (4) directly. Conversely, on the minus side (4) says additivity on one ordered basis. Transport by $G$ gives additivity for every ordered basis, simultaneously as homomorphisms on $G_{F_b}$. These identities force the value on every primitive $u=a e_1+b'e_2$ to equal $a h_{e_1}+b'h_{e_2}$. In fact iteration with $e_1$ gives the asserted rule first on $k e_1+e_2$ for every $k\in R_b$. For unit $k$, addition of $k e_1$ to $e_2$ therefore gives $h_{k e_1}=k h_{e_1}$. Interchange the axes to obtain the same rule on the other axis. For a general primitive pair of coordinates, start on the axis with unit coefficient and add multiples of the opposite basis vector one at a time. At every step the two summands form a basis. The coefficient action factors through $R_m$.

We obtain a unique equivariant continuous homomorphism $G_{F_b}\to V_m$ by the values on the two basis rows. The central element $-I\in G$ kills $H^1(G,V_m)$ and $H^2(G,V_m)$ by Sah's lemma, since $-2$ is invertible. Inflation-restriction therefore lifts it uniquely to $x\in H^1(\mathbf Q,V_m)$.

## Local descent and the stabilizer kernel

The resulting $x$ is unramified at each good $\ell\ne p$. Indeed all characters $h_u$ are unramified on $F_b$, and $F_b/\mathbf Q$ is unramified at these primes, so the inertia groups are unchanged. At old bad primes the local cohomology vanishes as above. At $p$, the characters at all conjugate rows split over every prime of $F_b$ because $h$ is split at all primes of $K$ above $p$. Hence $x$ vanishes locally over $F_b$. We check injection of local restriction at $p$.

In the ordinary case the residual representation has an unramified quotient with Frobenius value $\alpha\equiv a_p\bmod p$, and inertia ranges over all scalars on the other diagonal while fixing the quotient. Nonanomaly gives $\alpha\ne1$. Multiply a Frobenius representative by inertia to make its two diagonals equal to $\alpha$, then take its $p$th power to kill its residual off-diagonal. At a supersingular $p$, residual inertia contains the nonsplit Cartan of order $p^2-1$, hence a nontrivial scalar. In both cases the local group modulo $p^b$ contains a scalar whose difference from 1 is invertible. Indeed lift any residual scalar $tI$ in it and raise it to a sufficiently large power of $p$ to kill the principal congruence factor after extracting the Teichmüller scalar. The resulting scalar still reduces to $t$. Sah's lemma on this local finite group gives the required injection of $H^1$. At the real place positive-degree cohomology of odd-order coefficients vanishes. The class $x$ is therefore in the strict kernel of (3).

For a residual-ordinary or supersingular inertia description over $\mathbf Q_p$, see [J.-P. Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, Invent. Math. 15 (1972), §§1.9–1.11](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf).

The difference $h-h_x$ factors through $H$. The central matrix $-I$ acts trivially by conjugation on $H$ and the difference is anti-invariant, so the difference vanishes. This also proves injectivity of the forward construction, since its restrictions on all conjugate rows recover $x|_{G_{F_b}}$. These arguments prove (3).

For the ordinary strengthening, first decompose any $h$ satisfying (2) into positive and negative parts. On the plus part (4) gives $h_{u+v}=-h_u-h_v$ for every ordered basis. Replacing $v$ by $-v$ yields $h_{u+v}=h_{u-v}$. Since $(u+v,u-v)$ is also a basis, this gives $h_{2u}=-2h_{u+v}=2(h_u+h_v)$. Fixing $u$ shows $h_v$ is independent of the choice of complement $v$. Any two primitive rows have a common complement (choose its residual line distinct from their two lines), so all primitive rows have a common value. Equation (4) makes three times that value zero, hence it vanishes. Thus a positive $h$ factors through $H$. In coordinates $H$ consists of matrices with first row $(1,0)$. Its abelianization is $R_b^\times$ via determinant, since conjugation by a diagonal unit different from $1$ modulo $p$ kills the additive lower unipotents in the abelianization. Therefore $h$ comes from a character of the cyclotomic determinant modulo $p^b$. At an ordinary $p$ the characteristic-zero Tate lattice has a primitive unramified rank-one quotient. Its coordinate row is fixed by inertia, giving a place of $K$ unramified over $\mathbf Q_p$. The determinant of its local inertia is onto $R_b^\times$. Since $h$ splits there, it vanishes. This proves the ordinary strengthening. At any supersingular $p$ the same calculation bounds the unused positive part by one cyclic factor coming from the determinant.

## Recovery of the entire usual truncation

For concreteness take the fixed non-CM curve $E_*:y^2=x^3+5x^2-12x$ of [R2733](R2733-the-full-prime-conductor-rank-bound-and-an-untrimmed-integral-tensor-at-every-good-prime.md). Its rank is two and every sufficiently large good $p$ is nonanomalous by rational two-torsion and Hasse. Its root number is $+1$. For completeness, the two-isogeny descent [in the original rank proof](../notes/2026-12-07-a-rank-two-non-cm-curve-and-one-tame-quadratic-coefficient.md) exhausts both isogeny Selmer groups. On $E_*$, any everywhere locally soluble square class must be supported on $-1,2,3$ by the valuation argument there, all eight classes being rational-point classes. On the dual curve the same argument restricts support to $73$ and real solubility forces positivity, leaving the two classes $1,73$, both rational-point classes. Thus both isogeny kernels on $\Sha$ are zero, and by factoring $[2]$ we get $\Sha[2]=0$. The rational $2^\infty$-Selmer corank is two. The all-primes parity theorem over $\mathbf Q$ now gives the asserted sign and even rational $p^\infty$-Selmer corank for every $p$. [T. and V. Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*](https://annals.math.princeton.edu/2010/172-1/p11)

Let $u_j$ count elementary divisors of $C_{b,m}^-$ of length at least $j$ for $1\le j\le m$. Then the number of elementary divisors of the complete usual $\Sha(E_*/\mathbf Q)[p^m]$ of length at least $j$ is exactly
$$
                       2\lceil u_j/2\rceil-2.                       \tag{5}
$$
Indeed $\operatorname{Sel}_{p^m}$ is the $p^m$-torsion in the usual divisible-coefficient Selmer group, since $E_*(\mathbf Q)[p]=0$. Its cyclic-factor counts are all even by $p$-parity and the perfect alternating Cassels–Tate form on the quotient of the primary $\Sha$ by its divisible subgroup. The quotient of this finite-level Selmer group by the strict subgroup is cyclic, since $E_*(\mathbf Q_p)/p^m$ is cyclic by nonanomaly. For finite abelian $p$-groups $B\subset S$ with cyclic quotient, their counts of factors of length at least $j$ differ by either zero or one: the socle of $p^{j-1}B$ embeds in that of $p^{j-1}S$, and $p^{j-1}S$ is generated by $p^{j-1}B$ and one more element. Evenness gives the count for $S$ by rounding $u_j$ up to even. Subtract two rational factors of length $m$ to obtain (5), using the divisibility of $E_*(\mathbf Q)\otimes\mathbf Q_p/\mathbf Z_p$ to split the usual divisible-coefficient sequence as abelian groups.

The three-value Kummer test of [R2247](R2247-three-conjugate-values-in-one-division-point-field-recover-every-truncated-usual-primary-group.md) uses a cyclic CM translation on a field of a root of a rational point. The parity rounding was already used in [R1095](R1095-one-ordinary-division-field-class-group-recovers-every-truncated-usual-primary-group.md). Evaluation on finite torsion orbits in explicit prime descent is classical; see [E. Schaefer and M. Stoll, *How to do a $p$-descent on an elliptic curve*](https://eref.uni-bayreuth.de/id/eprint/6228/). For the residual comparison with class groups on the full division field see [D. Prasad and S. Shekhar, *Relating Tate-Shafarevich group of an elliptic curve with class group*](https://arxiv.org/abs/1912.12928). Here the ordinary class group of the non-CM dual-row field, one norm of extended ideal classes, the local descent at ordinary and supersingular primes, and arbitrary additive extra depth supply the exact input to that rounding. The marked primes are specified by their rational residue characteristic. Formula (5) does not give an independent bound for the size of this ideal quotient as $p$ varies.
