# The fixed simple-pole CM source has full additive spectrum at almost every auxiliary conductor and the translated mixed logarithms span the whole two-axis subspace

Let $K=\mathbf Q(\sqrt{-3})$, $O=\mathcal O_K$, $E:y^2=x^3+225$, and write the period lattice for the real invariant differential as $\Omega O$. The primitive old CM character satisfies $\psi((u))=\epsilon(u)u$ on generators coprime to its conductor $(f)$. Extend $\epsilon$ by zero to the nonunits of $O/f$. Write $D=|(O/f)^\times|$. Normalize $E_1^*(z)=E_1^*(z,O)$ to have residue $1$ at zero, and set
$$
 g(z)=\Omega^{-1}\sum_{t\bmod f}\overline{\epsilon(t)}E_1^*(z+t/f),
 \qquad z\in\mathbf C/O.
 \tag{1}
$$
Thus $z$ labels the point with logarithm $\Omega z$ on $E$. In the raw CM expression of [R3322](2026-12-13-the-integral-functional-equation-on-the-two-sided-primitive-ray-quotient-its-full-reciprocal-coefficient-rectangle-and-the-one-sided-origins-of-the-pure-jets.md), write a torsion parameter of conductor $fm$ by the Chinese remainder theorem as $a/m+t/f$. Its numerator modulo $f$ is $mt$. Summing over the old coordinate gives $\overline{\epsilon(m)}g(a/m)$ up to the stated common factor $1/(|\mu(K)|fm)$. Consequently the samples with $a$ a unit modulo $m$ give the actual ungrouped ray data. Here we complete the table to every $a\in O/m$ using (1), before taking its additive Fourier transform.

The [earlier exact symplectic transform, R3036](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md) proves the complete two-sided self-duality of this same native function in the Weil-pairing frame, fixes its sign, and proves unit coefficients on a short varying-conductor family. Its translated rank counts the square of convolution by the single weight $\ell(x/y)$. The full $m=q$ identity below is a comparison in a different pairing convention. The extensions here treat both one-sided moduli in the same trace formula, bound the number of exceptional conductors over the whole range for each fixed study prime, and treat the distinct product weight $\ell(x)\ell(y)$ to every $p^a$-depth. The fixed geometric difference at the end distinguishes these spectral bounds from the distinguished primitive alignment.

**Theorem.** For every sufficiently large study prime $p$ and fixed embedding into $\overline{\mathbf Q}_p$, at most $\lfloor(D-6)/6\rfloor$ good split rational primes $q\ne p$ coprime to $6f$ have either of the following features. A nonzero input in the completed table on $E[q]$, or in either of its one-sided tables on $E[\mathfrak q]$ and $E[\bar{\mathfrak q}]$, has nonunit value. A nontrivial additive Fourier coefficient in any of these same three tables is a nonunit. This is one common exceptional set, independent of the orders of the ray characters. It consists precisely, among the allowed $q$, of the prime orders of nonidentity points in the special-fiber zero divisor of $g$.

Suppose $p^a\mid q-1$ and let $\ell:\mathbf F_q^\times\to\mathbf Z/p^a$ be surjective. Assume $q$ is outside the exceptional set and $\ell(p)$ is a unit. Identify $O/q$ with $\mathbf F_q^2$ by the two primes and put
$$
 W(z)=\sum_{x,y\in\mathbf F_q^\times}\ell(x)\ell(y)\,g\bigl(z+(x,y)/q\bigr),
 \qquad z\in E[q].
 \tag{2}
$$
Over an unramified $p$-adic coefficient ring modulo $p^a$ containing all entries and the $q$th roots of unity, the additive translates of $W$ span exactly the submodule of functions whose sum in each row and each column is zero. It is a free direct summand of rank $(q-1)^2$. For the corresponding single-side logarithm and grid the rank is $q-1$. There are infinitely many such $q$ also splitting completely in $K(E[p^a])$. The coefficient and rank bounds use the old conductor and the fixed special fiber alone.

### The finite transform

Put $\delta=\sqrt{-3}$ with positive imaginary part. Write
$$
 e_\lambda(z)=\exp\big(2\pi i(\lambda z/\delta+
                      \overline{\lambda z/\delta})\big).
$$
For $m\in O$ prime to $f$, the pairing $e_v(a/m)$ identifies $O/m$ with its additive dual. Define
$$
 G=\sum_{t\bmod f}\overline{\epsilon(t)}e_1(t/f),\qquad
 {\cal F}_m(v)=\sum_{a\bmod m}e_{-v}(a/m)g(a/m).
$$
Let $b\in O$ satisfy $mb\equiv1\bmod f$, and set $s=(1-mb)/f$, so $sf\equiv1\bmod m$. Then
$$
 {\cal F}_m(v)=-\frac{m}{\bar f}\,\epsilon(m)G\,
          \frac{\bar\Omega}{\Omega}\,
          \overline{g(sv/m)} .
 \tag{3}
$$
There is no coprimality restriction on $v$. For the two one-sided tables take $m$ a generator of the corresponding prime. For the full table take $m=q$.

Here are details of the Fourier normalization. The covolume of $O$ is $A=\sqrt3/2$. As distributions with Lebesgue area, $\partial_{\bar z}E_1^*=\pi\delta_0-\pi/A$ on the torus, by its simple pole and the constant antiholomorphic derivative. Its Haar average is zero by oddness. For $\lambda\ne0$ the Fourier multiplier of $\partial_{\bar z}$ is $2\pi i\,\overline{\lambda/\delta}$, so the Fourier coefficient of $E_1^*$ is $-1/\bar\lambda$. Translation by $t/f$ multiplies this by $e_\lambda(t/f)$. The primitive finite Gauss sum of the old weights equals $G\epsilon(\lambda)$ for every $\lambda$, with value zero at a nonunit. For a unit this follows by reindexing. At a nonunit use primitivity at a prime dividing $(\lambda,f)$ to translate by a multiplicative element of the conductor kernel which fixes the additive character and changes the multiplicative one. In particular $|G|^2=N(f)$, also obtained by finite Parseval and the unit formula.

Retain a factor $\exp(-u|\lambda|^2)$ until the end of the computation. Heat regularization converges at each sample since the old poles are disjoint from $E[m]$. Finite orthogonality leaves $\lambda=v+mk$, $k\in O$, and gives
$$
 -\Omega^{-1}N(m)G\lim_{u\downarrow0}
 \sum_{\substack{\lambda\equiv v\bmod m\\\lambda\ne0}}
       \frac{\epsilon(\lambda)}{\bar\lambda}\exp(-u|\lambda|^2).
 \tag{4}
$$
For each old residue $t$ put $k=t-bv+fj$. Then $\epsilon(\lambda)=\epsilon(m)\epsilon(t)$ and
$\lambda=mf(j+sv/m+t/f)$. The regularized sum of $1/\overline{j+z}$ is $\overline{E_1^*(z)}$. This is the centered Gaussian form of Eisenstein summation. It also follows by Mellin inversion of $\exp(-u|j+z|^2)$ and the continuation of the weight-one Kronecker series to $s=1$; the constant term comes from the simple pole of the gamma factor at zero. If $v=0$ the omitted origin has old weight zero. Finally $N(m)/\bar m=m$, and (4) becomes (3). The continuation, normalization and relation to CM partial values are given in [Goldstein and Schappacher, §§1 and 5](https://irma.math.unistra.fr/~schappa/NSch/Publications_files/1981_CGNSchCrelle.pdf).

### One zero divisor for all the conductors

The sum of the old weights vanishes since the character is nontrivial. Hence $g$ is meromorphic with $D$ distinct simple poles, all at primitive old torsion. Its residues relative to the invariant differential are the indicated roots of unity. The addition formula for $E_1^*$ expresses its translates minus $E_1^*(z)$ in terms of $\wp,\wp'$ and constants at the old torsion. The torsion constants in the scale $\Omega^{-1}$ are algebraic by the CM Eisenstein value formula. Thus $g$ is a rational function on the fixed algebraic curve over a fixed number field. Outside a fixed finite set of primes it spreads with precisely those simple poles and nonzero reduction. A prime-to-$p$ point of exact order $q$ preserves its exact order under reduction.

The rational curve model and its real differential give $\bar\Omega/\Omega\in O^\times$. Also $(\bar f)=(f)$ and $\epsilon(\bar t)=\overline{\epsilon(t)}$, by $\psi(\bar{\mathfrak a})=\overline{\psi(\mathfrak a)}$. Let $u=f/\bar f$. Conjugating (1) and substituting $t'=u\bar t$ gives
$$
                  \overline{g(z)}
        =(\Omega/\bar\Omega)\overline{\epsilon(u^{-1})}\,g(\bar z).
 \tag{5}
$$
Thus after reindexing and CM uniformization, every term on the right of (3) is the very same algebraic function on a point of the same order. All fixed multipliers and $m$ are $p$-units at the primes under consideration. This argument uses (5) before reducing, so no identification of two different $p$-adic primes is needed.

For every unit $e\in O^\times$ one has $\epsilon(e)e=1$. The scaling formula for $E_1^*$ and reindexing give $g(ez)=g(z)$. Moreover $g(0)=0$ by the untwisted partial-value formula and [$L(E,1)=0$ for the fixed curve](2026-12-09-the-complex-analytic-rank-of-the-curve-with-coefficient-225-and-the-second-radial-period-of-its-native-fourier-kernel.md). The zero at the origin has multiplicity at least six, since a primitive sixth root acts faithfully on its tangent line. Equivalently the local analytic expansion has only powers divisible by six, and the order cannot decrease on good integral reduction. Away from the origin every prime-order point of order $q>3$ has a free six-element orbit under $O^\times$, since $N(1-e)$ has no prime factor bigger than three for $e\ne1$. The zero divisor has degree $D$ in each good fiber. This proves the stated bound simultaneously for (1) and (3). For the converse, prime-to-$p$ torsion lifts bijectively over the strict unramified extension, and the full $E[q]$ table covers the entire group. One can in addition bound an exceptional $q$ in terms of $p$: over a field of definition of residue degree $h$, a zero has residue extension degree at most $D$, so $q\le(p^{hD/2}+1)^2$ by Hasse's bound.

### Multiplicative logarithms under the additive transform

Set $n=p^a$ and extend $\ell$ by zero at $0$ for the single logarithm weight. For a primitive $q$th root $\zeta$ put $A_0=\sum_{x\ne0}\ell(x)\zeta^x$. In the unramified coefficient ring modulo $n$ one has
$$
 \sum_{x\ne0}\ell(x)\zeta^{yx}=A_0+\ell(y)\quad(y\ne0),\qquad
 \sum_{x\ne0}\ell(x)=0 .
 \tag{6}
$$
The first identity uses $\sum_{x\ne0}\zeta^x=-1$; the second uses the uniform fibers of the logarithm and odd $p$. Modulo $p$, Frobenius gives $A_0^p-A_0=\ell(p)\bmod p$. Thus every nonzero-frequency value in (6) is a unit if $\ell(p)$ is a unit. Changing a sign or a generator in the chosen perfect pairing just permutes these frequencies.

For the product weight the transform is the product of the two single-coordinate transforms, with each divided or multiplied coordinate constant absorbed by reindexing. It vanishes on the two axes and is a unit everywhere else. Translation convolution with the completed sample table multiplies by its finite transform, up to inversion of a character. By (3) this preserves all the indicated units. The idempotents of the additive group algebra are integral since $q$ is invertible, and the Fourier transform splits that algebra over the indicated unramified ring. The translation module of (2) is consequently each off-axis character summand in full, with the other summands zero. This proves the assertion over $\mathcal O/p^a$, including its rank. The same proof on an individual prime gives the single-side assertion.

For existence, $K(E[p^a])/K$ is abelian by complex multiplication and contains the $p$th roots of unity. The commutator of $\operatorname{Gal}(K(\mu_p,p^{1/p})/K)$ contains its entire translation group of order $p$: $p$ has valuation one at each prime of $K$ above it, the cyclotomic character over $K$ has nontrivial image for large $p$, and Kummer theory over $K(\mu_p)$ gives degree $p$ (the local ramification index there divides $p-1$). Its intersection with the abelian CM division field is exactly $K(\mu_p)$. Both fields are Galois over $\mathbf Q$. Chebotarev gives infinitely many rational primes $q$ splitting in the whole $p^a$-division field over $K$, split also in $K$, and acting by a nonidentity Kummer translation on $p^{1/p}$. Hence $p$ fails to be a $p$th power modulo $q$, which is exactly $\ell(p)\ne0\bmod p$. Removing the bounded exceptional set has no effect.

### The distinguished unshifted moment

The following geometric example shows the distinction between the size of the translation module and its value at the unshifted alignment. Fix a rational prime $l$ prime to $6f$, and form the rational function
$$
                  F=([l]^*-1)^3 g .
$$
It has a genuine pole at a preimage under $[l^3]$ of an old pole with exact $l$-primary order $l^3$. Terms from the lower pullbacks are regular there. Hence it and its good reductions away from a fixed finite set are nonzero. It is still invariant under all six units and vanishes at the origin. Its pole divisor has a fixed degree $D_F$. On every $E[m]$ considered above with $l\nmid m$, the Fourier transform of a pullback by $[l]^j$ is the original transform with frequency multiplied by $l^{-j}$ modulo $m$. Reindex the frequency by $l^3$. The reciprocal of $(X-1)^3$ is its negative, so the resulting transform equals the right side of (3) with $g$ replaced by $-F$. Thus the same bounded exception and complete translated rank conclusions hold with $D_F$.

On the multiplicatively primitive one- or two-sided grid, multiplication by $l$ is a bijection and translates its discrete logarithms by fixed constants. For any polynomial weight of total degree at most two in these logarithms, moving $([l]^*-1)^3$ from the samples to the weight gives the third difference of that polynomial in a single constant direction, identically zero modulo $p^a$. All the unshifted quadratic and lower readings of $F$ vanish at every eligible conductor. The finite Fourier lower bound for the primitive original $g$ therefore supplies independent nonvanishing at additive frequencies and for translated moments. Detecting the original mixed moment at the specified alignment still requires input which retains the primitive old source; $F$ has larger pole level.
