# R1834 — Removing the conjugate auxiliary primes from the ordinary Frobenius conductor with its full Euler transfer

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-removing-the-conjugate-auxiliary-primes-from-the-ordinary-frobenius-conductor-with-its-full-euler-transfer.md)。以下保留全部证明正文。

# Removing the conjugate auxiliary primes from the ordinary Frobenius conductor with its full Euler transfer

Let $E:y^2=x^3+225$ over $K=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$, and write $\psi((z))=\epsilon(z)z$ at ideals prime to $f=90$. There is a fixed positive-density set of ordinary rational primes $p$ with a marked prime $v\mid p$ for which the following holds. Put $\pi=\psi(v)$, $\alpha=\omega\pi$, $n=p^j$, $\mu_j=\Phi_n(\alpha)$. From every pair of conjugate prime ideals which both divide $\mu_j$, delete the entire power on the side of smaller multiplicity, choosing either side in a tie. Write the remaining ideal as $\mathfrak m_j$.

Every rational prime appearing in $(\mu_j)$ splits in $K$ and is $1\bmod n$. The modulus $\mathfrak m_j$ is genuinely one-sided above each of its rational prime factors and contains a nonanomalous prime for every $j$. In its ray class group the Frobenius of the marked study place has order $n$, also after projecting to the full ray group of each individual prime factor. The transfer of the original full $\mu_j$ marked orbit to the $\mathfrak m_j$ ray is integral and has a prescribed leading Frobenius-coset moment at every sufficiently large $j$ for this fixed $p$. More precisely, one can choose the first reduced nonzero moment to be any $0\le i\le n/3-1$ and its value to be any element of $\mathbf F_p^\times$. The same is true of the primitive marked orbit formed directly at $\mathfrak m_j$.

## The fixed ordinary ray

At $5$ the local old character $\epsilon_5$ on $\mathbf F_{25}^\times$ has exact order three: $225=15^2$ gives the tame cubic twist with valuation one of $15$ at the inert prime $5$, and the $j=0$ good character is unramified there. At $2$ the old character on $\mathbf F_4^\times$ has exact order three. Indeed $225$ is a sixth power in $\mathbf Q_2$ since $15$ is a cube there, while $E_1$ is the nontrivial tame cubic twist at $2$ of $E_{16}$ with good model $y^2+y=x^3$. These are the conductor computations for the native character. Choose a primitive element $\beta\in\mathbf F_{25}^\times$ with $(\beta+1)/(\beta-1)$ a noncube. The eight generators have distinct images under this fractional linear transformation, all in $\mathbf F_{25}^\times\setminus\{1,-1\}$. Since both $1$ and $-1$ are cubes, there are only six cubes in the latter set.

Prescribe a generator $z$ of a prime ideal by the congruences
$$
 z\equiv1\bmod9,\qquad z\equiv\beta/\omega\bmod5,\qquad
 z\equiv e(1+2\sqrt{-3})\bmod8 .
$$
Here $e\in\mu_3$ is chosen so that the old characters at $2,5$ multiply to one. Then $\epsilon(z)=1$ and $Nz\equiv13\bmod24$. The ray class prime theorem gives a positive density of prime ideals with such a generator. The degree-two primes have density zero as prime ideals of $K$; removing them leaves a positive lower density among rational primes, and in fact this set of rational primes is a union of Chebotarev classes in the normal closure. Choose the marked $v$ in that class. Its normalized generator $\pi=\psi(v)$ has the prescribed residues.

The prime $\pi$ never divides $\mu_j$ since $\alpha\equiv0\bmod\pi$. At $\bar\pi$ it suffices to exclude $\alpha\equiv1\bmod\bar\pi$, for in characteristic $p$ one has $\Phi_{p^j}(T)=(T-1)^{\varphi(p^j)}$. Otherwise $p\mid N(1-\alpha)=p+1-\operatorname{Tr}\alpha$, forcing $\operatorname{Tr}\alpha=1$ for sufficiently large $p$ by $|\operatorname{Tr}\alpha|\le2\sqrt p$. In contrast $\pi\equiv1\bmod9$ gives $\operatorname{Tr}\alpha\equiv-1\bmod9$. Thus $p\nmid N\mu_j$.

For every prime $\lambda\mid\mu_j$ of rational residue characteristic $q$, $\alpha\bmod\lambda$ has exact order $n$ by separability. In particular $q\nmid30$ for large $p$. Suppose $q$ is inert. Then $q\equiv\pm1\bmod n$, since $p$ is odd and $n\mid q^2-1$. If $q\equiv1\bmod n$ then $\bar\alpha=\alpha^q\equiv\alpha\bmod(q)$, which implies $q\le|\alpha-\bar\alpha|\le2\sqrt p$. The difference is nonzero because the two principal prime ideals of $\alpha$ and $\bar\alpha$ differ. This contradicts $q\ge n+1$. If $q\equiv-1\bmod n$ then $\bar\alpha\equiv\alpha^{-1}\bmod(q)$, so $q\mid p-1$, whereas $q\ge n-1\ge p-1$ and $p-1$ is composite. All such $q$ therefore split and $n\mid q-1$. The order of $\alpha$ modulo any prime power dividing $\mu_j$ still equals $n$ because $\mu_j\mid\alpha^n-1$. Ray reciprocity represents $v$ by $\pi$, which differs from $\alpha$ by a global unit. Every local component of its class in the individual ray group thus has exact order $n$.

At $2$ and $9$ the residues of $\mu_j$ equal one. At $2$ the sum of $p$ successive powers of a cubic unit is one since $p\equiv1\bmod3$, including the case of the identity in characteristic two. At $9$ use $\alpha\equiv\omega$ and again sum the $p$ powers. At $5$, since $p\equiv13\bmod24$, the powers $\beta^{p^{j-1}},\beta^{p^j}$ alternate between $\beta$ and $-\beta$. Hence $\mu_j\bmod5$ is either $-(\beta+1)/(\beta-1)$ or its inverse. It is a noncube in both cases. In particular $\epsilon(\mu_j)\ne1$, whereas $\mu_j\equiv1\bmod\pi$. If all $q\mid N\mu_j$ were anomalous at $p$, then $\psi((\lambda))\equiv1\bmod\pi$ for all prime factors: $q\equiv1\bmod p$ makes the two residual scalars of $\psi((\lambda))$ inverses, so either being one forces both. This contradicts $\psi((\mu_j))=\epsilon(\mu_j)\mu_j\bmod\pi$. At least one nonanomalous rational $q$ occurs. Deleting the smaller conjugate side retains a prime above each $q$, and $\#E(\mathbf F_q)$ is the same on either side. The proof does not require that every factor be nonanomalous.

## Removing the conjugate side

With $p$ fixed, $\alpha,\bar\alpha$ are multiplicatively independent by taking valuations at $v,\bar v$. Apply Corvaja and Zannier, Corollary 1 and equation (1.3) of [A lower bound for the height of a rational function at S-unit points](https://arxiv.org/pdf/math/0311030). Use the finitely generated subgroup containing $(\alpha^n,\bar\alpha^n)$ as $n$ varies. The height of each coordinate is $O_p(n)$, and each pair remains multiplicatively independent. Taking the nonarchimedean part in their logarithmic gcd bound gives
$$
     \log N\gcd((\alpha^n-1),(\bar\alpha^n-1))=o_p(n).
$$
The subscript records that $p$ is fixed *before* $j$ grows. If $\lambda,\bar\lambda$ above $q$ have exponents $e,e'$ in $\mu_j$, the conjugate gcd includes $q^{2\min(e,e')}$ in norm. The discarded ideal $\mathfrak d_j=(\mu_j)/\mathfrak m_j$ therefore satisfies
$$
          N\mathfrak d_j=\exp(o_p(n)),\qquad
          N\mathfrak m_j=p^{n-n/p}\exp(o_p(n)).
$$
Here $N\mu_j=|(1-\alpha^n)/(1-\alpha^{n/p})|^2\asymp p^{n-n/p}$. No rational conductor is substituted for $\mathfrak m_j$.

## The actual transfer and the local counting bound

On the cubic twist over $k=\mathbf F_p$ with arithmetic Frobenius $[\alpha]$, the geometric group $E[\mu_j]$ is the kernel of the point trace from $k_j=\mathbf F_{p^n}$ to $\mathbf F_{p^{n/p}}$. In particular $E[\mathfrak m_j]$ is a subgroup of $E^\omega(k_j)$. Reduction identifies the prime-to-$p$ torsion and its primitive marks. The original marked coefficients at $\mathfrak m_j=(m)$ are represented by a rational function $F_m(P)$ of degree bounded independently of $p,j$ on the marked points, including its scalar $1/m$. This is the full old sum (3) in [the inert Frobenius proof](../notes/2026-12-10-equidistribution-of-the-original-marked-frobenius-moments-on-a-one-sided-conductor-at-every-depth.md). It has simple poles at the primitive old marks with nonzero residues. Its old constant term in the addition formula vanishes by the central zero. Although individual old marks need not be rational over $k$, arithmetic Frobenius permutes the summation indices by $b\mapsto\pi b$ with $\epsilon(\pi)=1$. The character weights are unchanged. Consequently the full rational function is defined over $k$ and its unit invariance descends it to the cubic twist. The coordinates $m^{-1}\bmod f$ and $f^{-1}\bmod m$ are included in the original sum and the primitive mark, respectively.

Let $S$ consist of the distinct prime ideals of $\mathfrak d_j$. They are coprime to $\mathfrak m_j$, even when the conjugate side remains. For each $\lambda\in S$ choose a generator $l$ and let $c_l=\bar\psi((l))/Nl$, a $p$-adic unit. Fourier evaluation of the integral orbit gives the exact transfer to the smaller ray group
$$
        \operatorname{pr}d_{\mu_j}
              =d_{\mathfrak m_j}\prod_{\lambda\in S}
                         \big(1-c_l[\operatorname{Art}_{\mathfrak m_j}((l))]\big).
$$
This is one omitted Euler per discarded prime ideal, irrespective of its positive exponent. At the level of coefficients, translate by the product of the $l$ to clear all inverse actions in this convolution. The resulting coefficient function on the primitive $\mathfrak m_j$-points is
$$
                       F'_m=\prod_{\lambda\in S}([l]^*-c_l)F_m .
$$
Translation of the index preserves the distribution and permutes complete Frobenius cosets. The choice of a unit in $l$ is harmless on the $\mu_6$-invariant function and $c_l$ depends only on the ideal.

The degree of $F'_m$ is at most $D\prod_{\lambda\in S}(1+Nl)\le D\,2^{|S|}N\mathfrak d_j=\exp(o_p(n))$. Every pullback is étale in characteristic $p$. A primitive $(f\prod_{\lambda\in S}\lambda)$-division point lying over an old pole of $F_m$ under the product of the $[l]$ gives a simple pole unique to the term containing every factor. Indeed one may choose all its components at the $\lambda\in S$ nonzero and choose its old component by the Chinese remainder theorem. Each proper subproduct leaves a nonzero new component and hence misses the old pole. Therefore the highest term has a nonzero residue, and $F'_m$ is not an Artin–Schreier difference. Its poles do not meet $E[\mathfrak m_j]$. This argument handles the transferred imprimitive orbit even at primes where an Euler augmentation might fail to be a unit.

For either $F_m$ or $F'_m$, the complete mixed character bound on a subgroup of an elliptic curve over $k_j$ is at most twice the degree times $p^{n/2}$ for every nontrivial additive character. This follows from Kohel and Shparlinski, Theorem 1 and Corollary 1 of [On Exponential Sums and Group Generators for Elliptic Curves over Finite Fields](https://www.i2m.univ-amu.fr/perso/david.kohel/pub/character.pdf), using the noncancelled simple pole. Inclusion–exclusion imposes exact annihilator $\mathfrak m_j$ at a cost $2^{\omega(N\mathfrak m_j)}=\exp(o_p(n))$. In fact all $q\mid N\mathfrak m_j$ are $1\bmod n$ and $\omega(N\mathfrak m_j)\ll_p n/\log n$. The primitive point count is $N\mathfrak m_j\prod_{q\mid N\mathfrak m_j}(1-1/q)=p^{n-n/p}\exp(o_p(n))$. Additive Fourier inversion now counts values in any $\mathbf F_p$-affine subset of $k_j$ of codimension $d$ by
$$
              |E[\mathfrak m_j]^*|\,p^{-d}
                        +O\big(p^{n/2}\exp(o_p(n))\big).
$$
For every sufficiently large $j$ at the fixed $p>6$, this is positive whenever $d\le n/3$. A basis of the $\mathbf F_p[\operatorname{Fr}]$-module $k_j$ is normal. The conditions that the first $i$ binomial moments vanish and the next equals a given $b\in\mathbf F_p$ form a nonempty affine subspace of codimension $i+1$, by the divided-derivative identity in the inert proof. Dividing the primitive count by six passes to ray marks and proves the assertion for both the directly formed and the transferred coefficient functions.

This projects the complete ray orbit across the discarded conjugate factors before prescribing its Frobenius cosets. A remaining projection to a specified cyclic primary quotient of $\mathfrak m_j$ can still sum such cosets. The ordinary construction establishes availability and the stated equidistribution of the one-sided marks, while leaving the total low moment in that further quotient open.