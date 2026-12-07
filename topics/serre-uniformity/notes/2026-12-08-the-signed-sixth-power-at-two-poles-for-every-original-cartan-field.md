# The signed sixth power at the poles of the original elliptic curve

Let $E/\mathbb Q$ be non-CM, write $J=j(E)=m/n$ in lowest terms, $n>0$, and put $X=m-1728n$. Both $m$ and $X$ are nonzero. Suppose that $p>37$ is exceptional for $E$. Write $K$ for its actual nonsplit Cartan field, and write $\lambda:G_K\to\mathbb F_{p^2}^{\times}$ for a linear Cartan character. The two choices of $\lambda$ are interchanged by $p$-power Frobenius. Use arithmetic Frobenius on ideals, and denote by $\chi_X$ the rational quadratic character of $\mathbb Q(\sqrt X)$, including the trivial case. All congruences below are on the actual residual layer.

## A sixth-power ideal character

Put $\Psi_p=\lambda^6\,\chi_X|_{G_K}$. It is unramified outside $2p$ and is trivial on the local reciprocity image of $1+8\mathcal O_{K_v}$ for $v\mid2$. Upon choosing one of the two residue-field embeddings $\mathcal O_K/p\simeq\mathbb F_{p^2}$ its ideal character satisfies
$$
 \Psi_p((a))=\bar a^6 \qquad(a\in K^\times,\ a\equiv1\bmod 8\mathcal O_{K,2},\ v_p(a)=0).                 \tag{1}
$$
Here $\bar a$ in (1) denotes reduction, rather than complex conjugation. Fractional ideals prime to $2p$ are allowed. The hypotheses place no restriction on the class number or discriminant of $K$.

Indeed R1/R5/R15 put $p$ inert and unramified in $K$, and $E$ is potentially supersingular at $p$. At a place $v$ above an odd rational prime $q\ne p$ of potentially good reduction, the finite inertia action on the good special fiber embeds into the group of its origin-preserving automorphisms. Its image on $G_K$ is cyclic: prime-to-residue-characteristic torsion $E[p]$ faithfully detects each of these automorphisms, and the image lies in a Cartan. At residue characteristic at least five the geometric automorphisms have orders $1,2,3,4,6$; their action on the three nonzero two-torsion points has sign $-1$ precisely at order four. One can read this directly from the action on the three roots of the short Weierstrass cubic: the kernel is the double-cover involution group $\{\pm1\}$. The order-four element maps to a transposition, and an element of order six maps to a three-cycle. At $q=3$ the ordinary case has only $\{\pm1\}$, and the supersingular case has automorphism group of order twelve with quotient $S_3$ by $\{\pm1\}$; the lifts of transpositions have order four. The latter assertion also follows from faithfulness modulo $\{\pm1\}$ and the uniqueness of the involution on an elliptic curve within this finite automorphism group. Thus $\lambda^6$ on inertia is precisely the sign of the two-torsion permutation, including the wild cubic inertia in residue characteristic three. Its rational quadratic character is $\chi_{J-1728}$ because $J-1728=c_6^2/\Delta$ and $\mathbb Q(\sqrt\Delta)$ is the discriminant quadratic character of $E[2]$. Since $n$ is a $q$-adic unit here, $\chi_n$ is unramified for odd $q$. This proves unramifiedness of $\Psi_p$. At a potentially multiplicative prime the quadratic twist of the Tate representation has only scalar inertia after restriction to the Cartan: a unipotent of order $p$ cannot belong to the normalizer. Its sixth power is unramified, and $q\nmid X$ at a pole. At $2$ use R21, which makes $\lambda^{12}$ unramified, so that $\Psi_p$ restricted to units has order at most two. Every element in $1+8\mathcal O_{K_v}$ is a square by Hensel's lemma, including at ramified dyadic places.

At $p$ write $T=p^2-1$ and let $\delta=v_p(\Delta_{\min})$. R294 §§4–5 normalizes a fundamental character so that $\lambda|_{I_p}$ has exponent $B=1-\delta T/12$, up to the $p$-power conjugation. Since $p\nmid n$, the identity $J-1728=c_6^2/\Delta$ gives $v_pX\equiv\delta\bmod2$. Consequently the quadratic term has inertia exponent $\delta T/2$, and
$$
 6B+\delta T/2=6 .
$$
In the conjugate case the remaining quadratic multiple $(1-p)\delta T/2$ is zero modulo $T$. This proves the inertia character is $\omega_2^6$ up to the chosen embedding. On $p$-adic units arithmetic local reciprocity acts by inverse reduction in this normalization. Global reciprocity for the principal idele $a$, using the dyadic observation and the unique complex place of $K$, gives (1).

## Two poles and an integer

Let $q,r$ be distinct odd poles split in $K$, and fix primes $\mathfrak q\mid q$, $\mathfrak r\mid r$ of $K$ lying in the same ray class of modulus $8\mathcal O_K$. A split pole has $q\equiv1\bmod p$ by the actual projective Tate representation (R2/R15). In detail, over $K_v=\mathbb Q_q$ the two Tate eigenvalues of a Frobenius lift are $\pm1,\pm q$ with common sign, while a Cartan element with one eigenvalue in $\mathbb F_p$ is scalar. Its sixth power is one; the sign of the unramified quadratic correction at this pole is the Legendre symbol $(X/q)=(m/q)$. The value is independent of both choices of a prime over $q$. This also shows that the odd residues in this paragraph never equal $p$.

Choose $a\equiv1\bmod8$ with $(a)=\mathfrak q/\mathfrak r$ and put $\alpha=ra$. Then $(\alpha)=\mathfrak q\,\overline{\mathfrak r}$, $\alpha\in\mathcal O_K$, $\alpha\equiv r\bmod8$, and $N_{K/\mathbb Q}\alpha=qr$. If $P$ is the product of *distinct* exceptional primes greater than 37 of this same $E$ having this same field $K$, (1) gives
$$
 \alpha^6\equiv s r^6\pmod{P\mathcal O_K},\qquad
 s=(X/q)(X/r).                                      \tag{2}
$$
Each embedding at an inert $p$ fixes $s=\pm1$. No collection of local orientations was tacitly identified integrally across distinct $p$. Taking the absolute norm gives
$$
 P^2 \mid |N_{K/\mathbb Q}(\alpha^6-sr^6)|,\qquad
 P\le (qr)^3+r^6 .                                   \tag{3}
$$
The algebraic integer in (3) cannot vanish since $q\ne r$. Equivalently a single specified pair of marked poles and the square class of $X$ selects one of the two factors of the previous twelfth-power test.

For a single odd split pole $\mathfrak q=(\alpha)$ which is principal in the ray class modulo $8$, take $\alpha\equiv1\bmod8$. Then $\alpha^6\equiv(X/q)\bmod P\mathcal O_K$. When $(X/q)=+1$ there is a sharper uniform estimate for every one of its residual exceptional primes,
$$
                         p\le 2\sqrt q+2 .            \tag{4}
$$
In fact $\alpha$ has norm $q$, so its reduction lies on the norm-one torus. If its sixth power is one, its trace belongs to $\{2,1,-1,-2\}$ modulo $p$. Under $p>2\sqrt q+2$, the archimedean bound $|\operatorname{Tr}\alpha|\le2\sqrt q$ forces equality with an integer in that same set. The ray condition gives $\operatorname{Tr}\alpha\equiv2\bmod8$, leaving only $2$. Its reduction then has minimal polynomial dividing $(Z-1)^2$, so $\alpha\equiv1\bmod p$ in the residue field. Thus $p^2\mid N(\alpha-1)=q-1$, contradicting the assumed size of $p$. Neither (2) nor (4) claims any lifting through a non-Cartan $p$-power image.

## Comparison with the unsigned test

R21 and the ray arguments of R2109 give the unsigned twelfth power. For $p\equiv11\bmod12$ the sixth-power test genuinely records further pole information at the residual layer: in the norm-one torus there are elements $u$ of order four, with $u^{12}=1$ and $u^6=-1$. For any imaginary quadratic field inert at such a $p$, the ray prime theorem applied to $8p\mathcal O_K$ supplies infinitely many principal degree-one primes $(\alpha)$ with $\alpha\equiv1\bmod8$ and $\alpha\equiv u\bmod p$. Indeed these congruences define a ray class by Chinese remaindering, and prime ideals of residue degree two contribute density zero. Their rational norms $q$ are $1\bmod p$. The numerical input $J=1/q^p$ has a pole of order $p$ with unit leading coefficient, and $(X/q)=+1$. These data satisfy the unsigned residue congruence at the chosen prime and fail the signed one. This is a separation of the two ray tests; it does not produce a point satisfying all global conditions. R1927 already identifies further signs on its own $p\equiv1\bmod4$ range. For $K=\mathbb Q(\sqrt{-3})$ and the fixed $j=0$ comparator, (1) can equivalently be read by dividing by the sixth power of its linear CM character and retaining its fixed small conductor. The individual principal-ideal formula (1) works without a CM elliptic curve over $\mathbb Q$ attached to $K$.
