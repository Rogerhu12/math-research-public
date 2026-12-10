# An octahedral positive series charges all actual quotients at once for every noncube

**Proved.** Let $E/\mathbf Q$ be non-CM, $J=j(E)\notin\mathbf Q^{\times3}$. Take any nonempty set of attained nonsplit-normalizer levels $W_i=p_i^{a_i}$ with distinct $p_i>37$, **without requiring the same quadratic quotient**. Put $P=\prod_i W_i$ and
$$
   V=\prod_{\substack{q\ge5\\ v_q(J-1728)>0,\ 2\nmid v_q(J-1728)}}q,
   \qquad T=\prod_{\substack{q\ge5\\3\nmid v_qJ}}q,\qquad R=6VT .
$$
Thus $T$ includes the poles of nontriple width, and $V$ does not include poles. Then
$$
       R\gg_\epsilon P^{2-\epsilon},\qquad
       \prod_{q\mid R,\ q\nmid P}q\gg_\epsilon P^{1-\epsilon}.        \tag{1}
$$
In particular this bounds the simultaneous full depth product even if some of the actual quotient fields are Eisenstein and all the others vary. For one non-Eisenstein field the [two-factor comparison](R2119-the-original-cubic-partition-character-and-the-fourth-power-of-every-noneisenstein-same-field-level.md) has a stronger exponent. The point here is simultaneous control across **all** fields by a single witness with no loss from averaging quadratic signs.

## 1. A positive degree-four series

Let $G$ be the projective Galois image on the four cyclic three-subgroups. It equals $S_4$. Indeed there is no rational $3$-isogeny by P. Lemos, [*Serre's uniformity conjecture for elliptic curves with rational cyclic isogenies* (2017), Theorem 1.1](https://arxiv.org/pdf/1702.01985), since we have an exceptional prime above 37. The action on the three pairings surjects onto $S_3$ by the noncube hypothesis and the cubic resolvent in [the three-pairing theorem, §2](R2119-the-other-congruence-class-via-a-single-cm-orbit-on-the-three-pairing-cover.md). A nontransitive action without a fixed point would preserve a pairing. Hence $4$ and $6$ divide $|G|$, and the only index-two subgroup $A_4$ does not surject onto $S_3$ via pairings.

Let $\rho$ be the ordinary three-dimensional standard representation of $S_4$ tensored by its sign, and $A=1\oplus\rho$. The representation $\rho$ is irreducible and monomial. In the sum-zero space of the permutation representation the three lines spanned by the permutations of $(1,1,-1,-1)$ are permuted transitively. The sign twist preserves the lines. Hence
$$
                  \rho=\operatorname{Ind}_{G_C}^{G_\mathbf Q}\xi ,
$$
where $C$ is the cubic field fixing one pairing and $\xi$ is its quadratic line character. The notation means the character of the stabilizer inflated to the absolute group of $C$. This representation is orthogonal with determinant one. The Euler polynomial inverses of $A$, with variable $x$, according to the order of the group element, are
$$
 \begin{array}{c|c}
 1&(1-x)^{-4}\\
 2&(1-x^2)^{-2}\\
 3&((1-x)(1-x^3))^{-1}\\
 4&(1+x)/((1-x)(1-x^4)).
 \end{array}                                                        \tag{2}
$$
Indeed the three eigenvalues on $\rho$ are $1,z,z^{-1}$ with $z$ of that exact order, as is also immediate from the permutation model. All coefficients are nonnegative. An odd exponent with positive coefficient requires that the projective Frobenius is not an involution. In particular any matrix giving it on $E[3]$ has trace nonzero modulo three: trace zero would imply a scalar square by Cayley–Hamilton, with a scalar matrix itself having nonzero trace.

## 2. Uniform conductors and a sign witness

Let $B$ be the compositum of the actual quotient fields $K_i$. Let $\psi$ run through all rational quadratic characters of $\operatorname{Gal}(B/\mathbf Q)$, including the identity. All are unramified outside $6V$ by the original inertia argument of [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). For every such $\psi$ consider
$$
 L(s,A\otimes\psi)=L(s,\psi)L_C(s,\xi(\psi\circ N_{C/\mathbf Q})).
                                                                        \tag{3}
$$
The second factor is nonprincipal, since $\rho\otimes\psi$ stays irreducible. This is Artin formalism for induction of characters, so only degree-one Hecke theory over number fields is required.

The product of the analytic finite conductors over $\mathbf Q$ (including the cubic discriminant in the second factor) is $\ll R^2$. At $q\ge5$ inertia on the original four lines is trivial outside $VT$: on potentially good reduction projective tame inertia has order three at nontriple positive contacts and order two at positive odd shifted contacts, and elsewhere is trivial; on a Tate twist the projective unipotent part is trivial precisely at triple widths. This follows from the minimal tame discriminant valuations and good specialization on $E[3]$; an automorphism of order three is nontrivial there since the level-three kernel is torsion-free, and cannot become scalar of order three over $\mathbf F_3$. At a prime of $T$, $\psi$ is unramified and the fixed dimension of $A$ is two. At a prime of $V$ the four eigenvalues are $1,1,-1,-1$, giving again exactly two invariants even after a ramified quadratic twist. Thus the conductor exponent is two throughout $VT$ by the tame Artin formula. At two and three there are only finitely many local representations of the bounded finite groups in question, by finiteness of local extensions of bounded degree. This proves the assertion, using the conductor-discriminant formula for induction.

If $P\le R^{1/2}$ there is nothing to prove. Otherwise let $Z=2PR$, so $Z\ll P^3$, and delete the Euler factors at $RP$ in (3). The deleted series have coefficients $a(m)\psi(m)$, with $0\le a(m)\le \tau_4(m)$ by (2), and with $a(m)=0$ for $(m,RP)>1$. For any fixed $\eta>0$ set
$$
                            X=R Z^\eta .
$$
For all sufficiently large $Z$ there is an integer $m\le X$ with $a(m)>0$, prime to every pole, and
$$
             \operatorname{Frob}_B(m)=c|_B,\quad\text{so that}\quad
                              \chi_{K_i}(m)=-1\ \text{for all }i.     \tag{4}
$$
Here $\operatorname{Frob}_B(m)$ means the product of prime symbols with multiplicity. The second assertion holds since every actual quotient is imaginary: complex conjugation is a split nonscalar involution, necessarily outside the nonsplit Cartan.

To prove existence, use a nonnegative smooth weight supported in $(1/2,1)$ with Mellin transform positive at one. On the line $\Re s=1/2$ the product (3) is
$$
              \ll_\alpha R^{1/2+\alpha}(2+|\Im s|)^{C_0}
$$
for every fixed $\alpha>0$, with absolute $C_0$ for small $\alpha$. This is ordinary convexity: on $1+\alpha'$ the undeleted product is bounded by $\zeta(1+\alpha')^4$, and the functional equations of the two Hecke characters bound it on $-\alpha'$ by the conductor to $1/2+\alpha'$ times a polynomial from the four gamma factors. Interpolate, after removing the possible pole by $(s-1)/(s+1)$, using the finite order and vertical strip growth of the Hecke functions (J. Tate, *Fourier analysis in number fields and Hecke's zeta-functions*, 1950, published 1967). Deleted reciprocal local factors cost $Z^{o(1)}$ on and to the right of the central line. Therefore shifting the Mellin integral to that line gives an error
$$
                      \ll_\alpha X^{1/2}R^{1/2+\alpha} Z^{o(1)}.
$$
Only $\psi=1$ has a pole at one. Its residue after deletion is $\gg_\alpha Z^{-\alpha}$ for any $\alpha>0$. Indeed $L_C(1,\xi)$ is the ratio of the zeta residues of the quadratic extension of $C$ cut out by $\xi$ and of $C$; both discriminants are bounded by a fixed power of $R$ by the conductor formula. Apply Brauer–Siegel in bounded degree to their normal closures or directly to these fields, which lie in a solvable normal extension (the bounded-degree ineffective residue bounds suffice). For specificity, the lower residue bound for the sextic field follows also from the ordinary Brauer–Siegel theorem for its normal closure of degree at most 24: the quotient of the two zeta functions is entire by Aramata–Brauer, has degree at most 24 and conductor polynomial in $R$ by the discriminant formula and bounded ramification, and is $\ll_\alpha R^\alpha$ at one by the same interpolation near one. The cubic residue has the elementary convexity upper bound there. Deletions cost only $Z^{o(1)}$ in the reciprocal bound.

The number of characters is at most $2^{\omega(6V)+2}=Z^{o(1)}$. Project onto the symbol $c|_B$ by orthogonality. Taking $\alpha$ small in terms of $\eta$ gives a positive main term of size $\gg_\alpha X Z^{-\alpha-o(1)}$ with error saving a fixed power of $Z$. To remove **all** pole primes, each such $q$ satisfies $q\equiv\pm1\bmod W_i$ for every $i$, by the primitive Tate line as in [the simultaneous binary witness](R2119-a-four-character-burgess-witness-for-the-actual-binary-field-with-all-poles-removed.md). Thus $P\mid q^2-1$ and they occupy at most $2^{\omega(P)}$ classes modulo $P$. The sum of their reciprocals up to $X$ is $O(2^{\omega(P)}(P^{-1/2}+P^{-1}\log(2X)))$. Since $X$ is polynomial in $P$, the $\tau_4$ bound shows they remove $O(XP^{-1/2+o(1)})$ weight. This proves (4).

## 3. Charging the levels

At any prime $q$ dividing $m$ to odd order, take one Frobenius lift acting on all prime-to-$q$ Tate modules. Here $q\nmid6P$ and the reduction is potentially good. The good-model trace is a single integer bounded by $2\sqrt q$ as in §3 of the simultaneous binary witness. It is nonzero by (2) on $E[3]$. For each negative $\chi_{K_i}(q)$ its image lies in the outer normalizer coset at the full level $W_i$, so the integer trace is divisible by the product of all these pairwise coprime levels. By (4) each selected level occurs at least once. Consequently
$$
                   P\le 2^{\omega(m)}\sqrt m
                        \le R^{1/2}(2PR)^{\eta/2+o(1)} .
$$
Absorb the arbitrarily small powers to get the first inequality of (1). Deletion of the selected coefficients loses at most $\operatorname{rad}P\le P$. This proves the second inequality as well.
