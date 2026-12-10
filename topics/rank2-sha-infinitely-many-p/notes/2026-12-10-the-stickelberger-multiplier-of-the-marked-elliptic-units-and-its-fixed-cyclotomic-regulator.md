# The Stickelberger multiplier of the marked elliptic units and its fixed cyclotomic regulator

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $p>7$ be split in $K$, prime to $s=91$. Use the cyclotomic norm $U_n$ and the matched Eisenstein extension classes $b^{\rm ell},b^{\rm cyc}$ of [the two extension directions](2026-12-10-both-global-extension-directions-of-the-matched-eisenstein-system-and-its-original-elliptic-unit-generator.md). We determine their whole multiplier on the indicated tame component. Fix $E(\mathbf C)=\mathbf C/\Omega\mathcal O_K$ with positive CM action. Choose the compatible generators of the two CM axes by projecting $\Omega/p^n$ to them. Write $\zeta_m=\exp(2\pi i/m)$ and $F_n=K(\mu_{p^n})$. Use these same roots in the circular unit and the Tate coefficient. The 648 old points form the full original orbit and their inverses under $[p^n]$ are taken in $E[90]$.

Write $\Gamma^\times=\mathbf Z_p^\times$ and $[a]$ for arithmetic action on $\mu_{p^\infty}$. Let $e=e_{\omega^{-1}}$ be the tame idempotent for field action. We use additive notation on units tensored with $\mathbf Z_p$. Put $c_n=1-\zeta_3\zeta_{p^n}$, $f=90$, and define
$$
  \mathcal B_n=-\sum_{\substack{1\le a<p^n\\p\nmid a}}
            (a/p^n-1/2)[a]^{-1}.
$$
The $e\mathcal B_n$ give one bounded distribution $\mathcal B$ in $e\mathbf Z_p[[\Gamma^\times]]$. We prove at every depth
$$
 eU_n=\mathcal M c_n,\qquad
 \mathcal M=\frac{[f^2][3]^{-1}}{2}
        (s^2-[s^2])\prod_{d\in\{4,3,25\}}(1-[d]^{-1})\,\mathcal B .
 \tag{1}
$$
An element of the completed group ring acts through the layer in use. Specializing the matched line to $\chi_K\mathbf Z_p(2)$ gives
$$
 {\rm sp}\,b^{\rm ell}
     =\frac{s^2-s^{-2}}{450}(1-p)^2
           r_p\big(e^-\epsilon_2(\zeta_3)\big).
 \tag{2}
$$
The right side uses the fixed cyclotomic $K_3$ element with the normalization in the linked comparison. Multiplying the compatible primitive $p$-mark by $v\in(\mathcal O_K\otimes\mathbf Z_p)^\times$ multiplies (1)'s multiplier by $[N v]$.

## The two finite logarithm formulas

For a primitive character $\rho$ of $(\mathbf Z/p^n)^\times$ with $\rho(-1)=-1$ put $S_\rho(u)=\sum_a\rho(a)\log|\sigma_a u|$. Here $\sigma_a$ fixes $\zeta_3$ and acts by $a$ on $\zeta_{p^n}$. We use ordinary complex modulus, so $S_\rho([d]u)=\rho(d)^{-1}S_\rho(u)$. Write $\chi=\chi_K$. Then
$$
 S_\rho(c_n)=-\rho(3)^{-1} L'(0,\rho\chi).
 \tag{3}
$$
Indeed $\rho\chi$ is primitive and even. Hurwitz's derivative at zero and the reflection identity for the gamma function give $L'(0,\rho\chi)=-\tfrac12\sum_b(\rho\chi)(b)\log|1-\zeta_{3p^n}^b|$. The root $\zeta_3\zeta_{p^n}$ has exponent $p^n+3$ at modulus $3p^n$, and $(\rho\chi)(p^n+3)=\rho(3)$ since $p=1\bmod3$. Replacing the action on $\zeta_3$ by inversion gives a second copy of $S_\rho(c_n)$ by oddness of $\rho$. The primitive functional equation and nonvanishing at one give $L'(0,\rho\chi)\ne0$.

For the canonical elliptic mark $\Omega/(fp^n)$ we have
$$
 S_\rho\!\left(N_{K(fp^n)/F_n}\theta_s(\Omega/(fp^n))\right)
 =-\tfrac12(s^2-\rho(s^2)^{-1})
       \prod_{d\in\{4,3,25\}}(1-\rho(d))L(0,\rho)L'(0,\rho\chi).
 \tag{4}
$$
We check the logarithm normalization directly. For $z$ off the lattice $\mathcal O_K$, let $J_z(t)=\sum_{a\in\mathcal O_K}|z+a|^{-2t}$ with its Epstein continuation. Its residue at $t=1$ is independent of $z$. Its derivative at zero has singular part $-2\log|z|$ near the origin. Away from the lattice the ordinary Laplacian gives $4t^2 J_z(t+1)$ first for $\Re(t)>1$, so $\Delta J'_z(0)$ is constant. Consequently $s^2J'_z(0)-J'_{sz}(0)$ and $-2\log|\theta_s(\Omega z)|$ differ by a constant on the torus. Indeed their singular parts at every $s$-division point agree by the divisor $s^2[0]-E[s]$. This verifies the factor of two in ordinary real logarithms. For the Epstein continuation and the CM-pair convention $(\mathbf C/(fp^n)\mathcal O_K,1)$ see [Kato, §§3.8 and 15.3–15.5](https://www.numdam.org/item/AST_2004__295__117_0.pdf#page=137).

Sum over primitive residues $a\bmod fp^n$ modulo the six units with weight $\rho(Na)$. This is the ray Galois sum since $h_K=1$. The constant drops out. The sum of $J_{a/(fp^n)}(t)$ with these weights equals $(fp^n)^{2t}L_{K,fp^n}(\rho\circ N,t)$. Replacing $a$ by $sa$ contributes $\rho(s^2)^{-1}$. Artin factorization gives $L(t,\rho)L(t,\rho\chi)$ times the three factors $1-\rho(d)d^{-t}$ for the omitted primes at $2,3,5$, of norms $4,3,25$. Both primes above $p$ ramify in $\rho\circ N$. The zero of the even factor removes derivatives of the finite corrections and the lattice scale at zero. This proves (4) for the theta value itself.

Choose one primitive old mark $\Omega a_0/f$. Its old inverse is $\Omega a_n/f$ with $p^na_n=a_0\bmod f$. The original composite mark thus has numerator $p^na_n+f$ over $fp^n$. The numerator is an old unit and equals $f\bmod p^n$. CM reciprocity identifies this change with arithmetic Artin action on the canonical value, of index $f^2$ over $F_n/K$. After this action the norm in (4) is $U_n$. The full 648 conjugates occur in this norm with no additional old degree multiplier. Combining (3) and (4) gives
$$
 \frac{S_\rho(U_n)}{S_\rho(c_n)}
 =\tfrac12\rho(3/f^2)
       (s^2-\rho(s^2)^{-1})\!
       \prod_{d\in\{4,3,25\}}(1-\rho(d))\,L(0,\rho).
 \tag{5}
$$
For an imprimitive odd character at layer $n$, apply (5) at its conductor $p^j$ using the exact norms of both units to layer $j$.

## Boundedness and integral specialization

The distributions $\mathcal B_n$ are compatible by the distribution identity for $x-1/2$. For $c=2$ the coefficients of $(c-[c])\mathcal B_n$ at $[a]^{-1}$ are $-\lfloor ca/p^n\rfloor+(c-1)/2$. They are $p$-integral and $c-[c]$ is invertible on the $e$-part, since its value $c-c^{-1}$ in the residue field of $e\mathbf Z_p[[\Gamma^\times]]$ is nonzero. This proves boundedness. In a logarithm row $S_\rho$ the unsmoothed distribution takes the value $-\sum_a(a/p^j-1/2)\rho(a)=L(0,\rho)$ at the conductor. The primitive and imprimitive tests in (5) therefore give all Fourier components of (1) selected by $e$. To descend the equality to units, the embeddings of $F_n$ extending the fixed embedding of $K$ give one representative of each complex pair. Their absolute logarithms detect ordinary units modulo roots of unity, also after extension of scalars on the unit lattice. One can first multiply the rational finite-level operators by a common denominator and apply this fact simultaneously on all odd characters, and then extend scalars to $\mathbf Q_p$ and project by $e$. Integrality follows because the resulting operators are integral and the projected units are torsion free: the only possible $p$-primary roots have tame character $\omega$, distinct from $\omega^{-1}$. This proves (1) in the indicated integral unit group.

On Kummer classes use the same twisted corestriction as in the construction of $b^{\rm ell}$. An action $[a]$ on the unit becomes multiplication by $B(-1)(a)^{-1}$ on the corestricted line. At the arithmetic specialization this is $a^{-1}$ for action over $K$. To compute $\operatorname{sp}\mathcal B$, put $M=p^n$, take $1\le a<M$ prime to $p$, and write $r_a=ca-M\lfloor ca/M\rfloor$. The $r_a$ permute the same indices. Equating the sums of their squares gives
$$
 \sum_a a\lfloor ca/M\rfloor
 =\frac{c^2-1}{2cM}\sum_a a^2
       +\frac{M}{2c}\sum_a\lfloor ca/M\rfloor^2 .
$$
The second term on the right tends to zero $p$-adically, as does $\sum_a a$. The sum of squares over the units divided by $M$ tends to $(1-p)/6$, by subtracting the multiples of $p$ from the full sum. Evaluating the bounded smoothed distribution and dividing by $c-c^{-1}$ gives $\operatorname{sp}\mathcal B=-(1-p)/12$. The old factors contribute $(-3)(-2)(-24)=-144$ and the change of marks and cyclotomic root contributes $3/f^2$. Thus $\operatorname{sp}\mathcal M=(1-p)(s^2-s^{-2})/450$. The preceding matched-extension proof identifies $\operatorname{sp} b^{\rm cyc}$ with $(1-p)r_p(e^-\epsilon_2(\zeta_3))$ by [Huber and Wildeshaus, Corollaries 9.6 and 9.7](https://ems.press/journals/dm/articles/14271120). This proves (2). The fixed nonzero motivic class generates its rank-one lattice away from finitely many primes. The multiplier in (1) is a unit for all sufficiently large split primes.

For the inverse elliptic specialization defining the original compact obstruction $[v_0]\cup\eta_{K,a}$, its unit weight restricted to $\operatorname{Gal}(L_1/F_1)$ is nontrivial. In the two split inertia coordinates $x,y$, the determinant $xy$ is trivial on this subgroup and $x^{-1}(xy)^{-1}$ remains nontrivial. An element of the tame subgroup of order prime to $p$ already witnesses this. Its norm operator is zero on that character integrally at every wild depth. Thus (1) measures an arithmetic factor of the original norm-compatible units and (2) identifies a common motivic specialization as $p$ varies. The usual strict Selmer quotient requires the other tame specialization from the same units.
