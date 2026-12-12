# An octic residue constraint at the actual sign discriminant

Let $p>73$ be prime with $p\equiv1\bmod8$, put $F=\mathbf Q(\sqrt{-p})$, let $\mathfrak d,\mathfrak p$ be its primes over $2,p$, respectively, and write
$$
 n=|\operatorname{Cl}(F)[2^\infty]|,\qquad
 C'=\operatorname{Pic}(\mathbf Z+2\mathcal O_F).
$$
We use $4\mid n$ and cyclicity of the two-part as in [the genus calculation](R2119-real-twists-and-the-entire-dyadic-eisenstein-sector-via-genus-divisors.md). Let $K$ be the actual Cartan sign field and write its discriminant as $-D$. For $j=A/B^p$, $B>0$, in lowest terms put
$$
 s=-\operatorname{sgn}(j-1728),\qquad \eta=\chi_{s B},\qquad a=(p-1)/8.
$$
The squareclass identity $\eta=\chi_K\chi_{j-1728}$ and $|A-1728 B^p|=D y^2$ (here $D$ is odd) use [R1927, §1](R1927-original-denominator-squareclass-law-and-integral-entanglement.md). In particular the integral squareclass identity predates the more detailed [integral valuation and Gaussian prime tests](R2119-the-integral-sign-field-and-all-prime-divisors-at-the-gaussian-fibre.md). For oddness of $D$ use the local argument at two there, which only needs potential good reduction at two. Every denominator prime is $\pm1\bmod p$.

**Theorem (proved).** The Sylow two subgroup of $C'$ is cyclic of order $2n$. Choose a primitive residue $b\bmod p$ and a generator of this Sylow group independently. For an odd prime $r\ne p$ split in $F$ use the exponents
$$
 h_r=\log_b r\bmod 8,\qquad i_r\in\mathbf Z/8\mathbf Z
$$
where $i_r$ is the exponent modulo eight of the projection of either prime over $r$ onto the indicated Sylow subgroup. Its sign is immaterial below. Every prime of $D$ splits in $F$.

* For $r\mid D$, $r\equiv3\bmod4$, both exponents are odd and
$$
                \left(\frac{2}{h_r}\right)\left(\frac{2}{i_r}\right)
                      =c\,\eta(r)^a                                      \tag{1}
$$
for one common $c\in\{\pm1\}$. The symbols on the left denote the sign on odd residues modulo eight. In particular the left sides are equal on the whole reflection part of $D$ if $j$ is integral or $p\equiv1\bmod16$.
* For $r\mid D$, $r\equiv1\bmod4$, both exponents are even and $h_r\equiv i_r\bmod4$. When $4\mid h_r$ one must have
$$
                      (-1)^{(h_r-i_r)/4}=\eta(r)^a .                       \tag{2}
$$
Thus in the integral case, among these quartic residues the eighth powers correspond exactly to classes with $8\mid i_r$. If $8\mid n$ this is read in the ordinary class group of $F$. In particular a prime of trivial two-primary class there must be an eighth power. A prime whose class projects to the involution must be an eighth power for $n\ge16$ and must be quartic but not octic for $n=8$.

The same two tests apply at the additional even-multiplicity integral cases specified in [§4 of the integral theorem](R2119-the-integral-sign-field-and-all-prime-divisors-at-the-gaussian-fibre.md). In (1) the constant is shared with the odd-multiplicity tests. These assertions allow arbitrarily many prime factors and concern their actual classes.

## 1. Two cyclic factors of order eight

The ring class group $C'$ is the ray group modulo $\mathfrak d^2=(2)$, since the rational unit residue subgroup at conductor two is trivial. Its map to $\operatorname{Cl}(F)$ has kernel of order two: the local unit group modulo $(2)$ has order two and the global units $\{\pm1\}$ reduce to the identity. There is only one nontrivial quadratic character of $C'$. Indeed as in [the ray theorem, §4](R2119-the-quartic-ray-character-of-the-actual-1728-obstruction.md), a quadratic squareclass of conductor dividing $\mathfrak d^2$ has even valuation at $\mathfrak d$ (an odd valuation would give conductor exponent five), and also at all odd primes. The two possible ideal classes of a square root of its principal ideal are the identity and the class of $\mathfrak d$. Thus the squareclasses are among $\pm1,\pm2$. The classes $\pm2$ have conductor exponent four at $\mathfrak d$ and $-1$ gives the unramified genus character of $F(i)/F$. This proves the Sylow assertion.

Let $\zeta$ be a primitive eighth root of unity, $\nu$ the Dirichlet character of order eight with $\nu(b)=\zeta$ and $\Omega$ the character of $C'$ taking the specified generator to $\zeta$ and trivial on its odd part. On ideals prime to $2p$ form
$$
                     \theta=(\nu\circ N_{F/\mathbf Q})\Omega .            \tag{3}
$$
This is a character of modulus $\mathfrak p\mathfrak d^2$. At $\mathfrak p$ the norm on residue units is squaring, so the first factor is tame of exact order four and the second is unramified. Moreover $\Omega^4$ is the unramified genus character and $\nu^4\circ N$ cuts out $F(\sqrt p)=F(i)$. Consequently $\theta^4=1$, so it is one of the characters of [the quartic ray theorem](R2119-the-quartic-ray-character-of-the-actual-1728-obstruction.md). This also shows directly that the dyadic conductor is trivial exactly when $8\mid n$: the map of cyclic Sylow groups of orders $2n,n$ preserves the exponent modulo eight exactly in this case. The other factor of (3) is unramified at two.

The product of the two primes over $r$ has trivial ring class, so the two values in the ray theorem are
$$
                            \zeta^{h_r+i_r},\quad\zeta^{h_r-i_r}.          \tag{4}
$$

## 2. The actual local tests

At primes $r\mid D$, $r\ge5$, the binary sign ramifies by R1927 and hence the valuation of $j-1728$ is odd and positive. The two alternatives of [the 1728 collision theorem](R2119-two-independent-characters-at-every-gaussian-mark-and-the-1728-sieve.md) show $(r/p)=(-1/r)$, which is splitting in $F$. At three the local proof of [the ramified trace theorem, §3](R2119-the-ramified-cm-trace-calibrates-every-reflection-sign.md) applies unchanged as $3\nmid B$. If $3\mid D$, $p\equiv17\bmod24$ and $\eta(3)$ selects the label there. This also gives splitting in $F$. The value of the genus character on a prime over $r$ is $(-1/r)$, giving the asserted parity of $i_r$.

For a reflection prime exactly one entry of (4) is real. Its value is positive precisely for $h_r\equiv\pm i_r\bmod8$, equivalently the two odd symbols in (1) are equal. The ray theorem and orientation at three now give (1). In the integral case $\eta$ is trivial or $\chi_{-4}$ and hence constant on this set.

For the split Gaussian case both entries are real. Thus $h_r\equiv i_r\bmod4$. If $h_r\equiv2\bmod4$ they have opposite signs. If $4\mid h_r$ they coincide, and the forbidden pair in (4) of the ray theorem forces their common value to be $\eta(r)^a$. This proves (2), including the integral assertion since $\eta(r)=1$ for these primes in that case. The same computations use only the orientation and the forced Gaussian marking, hence apply to the stated even-multiplicity cases. Finally for $8\mid n$ reduction to the ordinary class group preserves the exponent modulo eight, and the exponent of its two-primary involution is $n/2\bmod8$. This gives the last claims.
