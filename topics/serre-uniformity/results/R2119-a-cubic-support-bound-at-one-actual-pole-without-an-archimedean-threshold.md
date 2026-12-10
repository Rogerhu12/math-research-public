# A cubic support bound at one actual pole without an archimedean threshold

**Proved.** Let $p>37$ be an actual exceptional prime of a non-CM $E/\mathbf Q$ with $J=j(E)\notin\mathbf Z$. Suppose
$$
          p\equiv2\bmod3,\qquad \omega(p+1)\le3 .
$$
For $x=J$, and also separately for $x=U,V$ if the binary sign field is $M=\mathbf Q(\sqrt{-3})$ and $J=27UV,\ U+V=16$, use the notation of [the cubic-support theorem](R2119-a-cubic-support-bound-for-the-actual-invariant-independent-of-the-rotation-field.md). Thus
$$
 R_x=\prod_{q\ge5,\ q\ne p,\ 3\nmid v_qx}q,\qquad
 w_x=(-1)^{1+v_3 N(A_x)}W_2(A_{4x})W_3(A_x)
                        \left(\frac{-3}{R_x}\right),\qquad A_x:y^2=z^3+x^2.
$$
For every $\eta>0$,
$$
                    w_x=+1\quad\Longrightarrow\quad
                    p\ll_\eta(1+R_x)^{1+\eta}.                  \tag{A}
$$
The actual rotation field is arbitrary. Neither the size of $|J|$ nor any extra depth or number of poles is required. The third prime divisor of $p+1$, if present, and all exponents are unrestricted.

## The finite first coefficient

Let $p>3$ be inert in $\mathbf Q(\sqrt{-3})$, put $n=p+1$, and let $q$ be a prime distinct from $p$ such that $q\equiv\pm1\bmod p$. Then $q\ge 2p-1$ since $p-1,p+1$ are even and exceed 2. In particular $2pn$ is invertible in $k=\overline{\mathbf F}_q$. Fix a primitive $p$-th root in $k$ and put $e(x)=\zeta_p^x$. The calculation below works equally for every odd $q\nmid pn$.

Let $T$ be any nonsplit torus in $\mathrm{PGL}_2(\mathbf F_p)$ and $U$ the unipotent subgroup at any specified cusp. In coordinates with the cusp at infinity, the quadratic fixed points of $T$ have the form $A\pm\sqrt D$ for a nonsquare $D$. Translation by $-A$ centralizes $U$, giving representatives
$$
 1,\qquad t_x=\begin{pmatrix}x&D\\1&x\end{pmatrix},\quad x\in\mathbf F_p .
$$
Take a specified first frequency $b\in\mathbf F_p^\times$, $u_v=\left(\begin{smallmatrix}1&v\\0&1\end{smallmatrix}\right)$, $P_b=p^{-1}\sum_v e(-bv)u_v$, $P_T=n^{-1}\sum_{t\in T}t$. Write $H=\ker(N:\mathbf F_{p^2}^\times\to\mathbf F_p^\times)$. We identify $\mathbf F_{p^2}^\times/\mathbf F_p^\times$ with $H$ by $z\mapsto z/\bar z$, where $\bar z=z^p$. The finite cuspidal representation $R_\theta$ has projective torus parameter $\theta$ in this normalization.

**First-coefficient assertion.** Suppose one of the following holds.

* The only prime divisors of $n$ are $2,3$.
* The only prime divisors of $n$ are $2,3,\ell$ for an odd prime $\ell>3$, and either $2\parallel n$ or $\ell\ge7$.

For either specified nontrivial restriction of a primitive $\theta$ to $H[3]$, there is a primitive $\theta$ with that restriction such that
$$
             \operatorname{tr}_{R_\theta}(P_TP_b)\ne0\quad\text{in }k .
$$
This uses the original $T,U,b,q$ throughout. Since the trace is the diagonal coefficient on the unique $b$-Whittaker line, it certifies a nonzero first coefficient of the $T$-invariant row in this same marked chart. Any nonzero normalized first coefficient of the low-level component multiplies this certificate. Coefficients can be computed in the ordinary cyclotomic integer model and then reduced since $q\nmid|\mathrm{PGL}_2(\mathbf F_p)|$ for the indicated pole primes. In fact the character-sum calculation only requires $q\nmid 2pn$.

### 1. A norm-circle Fourier coefficient

Let $\chi$ and $\delta$ be the quadratic characters of $\mathbf F_p^\times$ and $H$, respectively. Choose $k_0\in\mathbf F_{p^2}$ with $Nk_0=c=Db^2/4$. For a character $\nu$ of $H$ set
$$
 B_{\nu}(s)=\sum_{t\in H}\nu(t)e\big(s\,\mathrm{Tr}(k_0t)\big)\qquad(s\in\mathbf F_p).
$$
Then
$$
 pn\operatorname{tr}_{R_\theta}(P_TP_b)
       =B_{\theta\delta}(-1)B_{(\theta\delta)^{-1}}(1).
 \tag{1}
$$
In particular the right side is a root of unity times $B_{\theta\delta}(1)^2$. Indeed $t\mapsto-t$ gives $B_\nu(-1)=\nu(-1)^{-1}B_\nu(1)$. Put $a=\bar k_0/k_0$. The involution $t\mapsto a/t$ fixes $\mathrm{Tr}(k_0t)$, giving $B_{\nu^{-1}}(1)=\nu(a)^{-1}B_\nu(1)$. Thus simultaneous vanishing on either primitive half implies it on both halves by inversion at the *same* residue characteristic and place. Also
$$
  \delta(a)=\chi(Nk_0)=-1 .
  \tag{2}
$$

For completeness, the ordinary character of $R_\theta$ is $p-1$ on scalars, $-1$ on nontrivial unipotents, zero on split regular elements, and $-\theta(w)-\theta(w^{-1})$ on regular nonsplit elements of eigenvalue ratio $w$. These are the finite cuspidal character values in the original toric-row calculation. The scalar-torus summand $\sum_v e(-bv)\operatorname{tr}_{R_\theta}(u_v)$ is $p$. For $t_xu_v$ put $y=2x+v$, whose determinant is $x^2-D$. For a ratio $w\ne-1$ contributing to the character, write $A=2+w+w^{-1}$. Its contribution before the factor $-\theta(w)$ is
$$
 \sum_{x,y:\ y^2=A(x^2-D)} e\big(-b(y-2x)\big)
      =\delta(w)\,\mathrm{Kl}\big(1,cN(1-w)\big),
 \tag{3}
$$
where $\mathrm{Kl}(1,z)=\sum_{h\ne0}e(h+z/h)$. Indeed insert additive orthogonality for the conic equation. The zero multiplier vanishes. For $h\ne0$, completing the squares in $y,x$ gives a product of quadratic Gauss sums divided by $p$, equal to $\chi(A)$, and the phase is $hAD+b^2(4/A-1)/(4h)$. Rescaling $h$ gives the stated Kloosterman parameter since $4-A=N(1-w)$. Finally $\chi(A)=\delta(w)$ follows from $A=N(1+w)$ and $(1+w)/(1+\bar w)=w$. When $w=1$ the double eigenvalue contributes once, with a nontrivial Jordan block because the lower left entry is $1$.

For $w=-1$ the trace is zero. Count the nonsplit trace-zero elements with multiplicity two using $1-\chi(-1)\chi(x^2-D)$. The sum of $e(2bx)$ is zero, while
$$
 \sum_x\chi(x^2-D)e(zx)=\mathrm{Kl}(1,Dz^2/4).
$$
To see this, expand $\chi$ by its Gauss sum and complete the square in $x$. Since $\delta(-1)=-\chi(-1)$, this gives the same expression (3) at $-1$. Consequently the full trace times $pn$ is $p-\sum_w(\theta\delta)(w)\mathrm{Kl}(1,cN(1-w))$.

The Fourier transform of a nonsplit norm circle is
$$
 \sum_{Nh=c}e(\mathrm{Tr}(hz))=-\mathrm{Kl}(1,cNz)+p\,{\bf1}_{z=0}.
$$
Indeed insert the additive constraint $Nh=c$. The zero multiplier contributes $p{\bf1}_{z=0}$. For $d\ne0$, completing the norm square leaves $e(-Nz/d)\sum_h e(dNh)$; the latter sum is $-p$ since every nonzero norm value has $p+1$ preimages. Change $d$ to $-dc$. Applying this identity at $z=1-w$ cancels the scalar contribution exactly. Substituting $h=k_0t$, and replacing the inner variable $w$ by $tw$, proves (1).

### 2. The primitive Fourier support

Put $f(t)=e(\mathrm{Tr}(k_0t))$. It obeys $f(-t)=f(t)^{-1}$, and
$$
 f(t)=f(t')\quad\Longleftrightarrow\quad t'=t\ \text{or}\ t'=a/t .
 \tag{4}
$$
Indeed equality of the additive characters is equality of traces in $\mathbf F_p$; the two arguments $k_0t,k_0t'$ already have equal norm $c$.

Suppose that every allowed first coefficient vanishes. By (1), all primitive $\theta$, in both halves, have $B_{\theta\delta}(1)=0$. If $4\mid n$, multiplication by $\delta$ permutes the primitive characters of $H$: in exponent notation it adds $n/2$, which is even and divisible by every odd prime factor of $n$. Put $G=H$ and $g(t)=f(t)-f(t)^{-1}$. Its Fourier support has odd exponents by the shift $t\mapsto-t$. It misses all primitive characters. If $2\parallel n$, put $G=H/\{\pm1\}$ and $g(t)=f(t)+f(t)^{-1}$. The characters $\theta\delta$ are precisely the primitive characters of $G$. In both cases every character supporting $g$ is trivial on a subgroup $G[r]$ of prime order for at least one odd $r\mid n$. All Fourier splittings are over $k$ since $q\nmid n$.

If $3$ is the only odd prime, $g$ is invariant under $G[3]$. In the minus case equality $x-x^{-1}=y-y^{-1}$ with $x,y\in\mu_p(k)$ forces $x=y$, since $xy=-1$ is impossible. By (4) a fiber contains at most two points. In the plus case $x+x^{-1}=y+y^{-1}$ implies $y=x^{\pm1}$. By (4) the possible points in $H$ are $t,-t,a/t,-a/t$, at most two points on $G$. A three-element coset cannot be constant, a contradiction.

### 3. Two odd prime divisors

Assume the odd primes are exactly $3,\ell$, with $\ell\ge5$. Fourier support gives $g=g_3+g_\ell$ where $g_r$ is invariant under $G[r]$, by assigning each supported character to an odd prime on whose subgroup it is trivial. Lift generators $\omega,z$ of the order-$3,\ell$ subgroups to the same respective orders in $H$. Then on every such product coset
$$
 g(t\omega^i z^j)=A_i+B_j,\qquad i\bmod3,\ j\bmod\ell .
 \tag{5}
$$
For each $j$ the three phases $x_i=f(t\omega^iz^j)$ have product $1$ by $1+\omega+\omega^2=0$ in $\mathbf F_{p^2}$.

In the plus case choose $t$ with $-a/t^2\notin H[\ell]$: the squares fill a group of order $n/2>\ell$. The $\ell$ entries of row $i=0$ are distinct. Indeed (4) and its negative leave only $t'=t$ among pairs of distinct entries, since $a$ is nonsquare by (2), $-1\notin H[\ell]$, and the remaining $-a$ case was excluded by choice of $t$. Consequently the $B_j$ are distinct. For $X_i=x_i+x_i^{-1}$ with $x_0x_1x_2=1$,
$$
     X_0^2+X_1^2+X_2^2-X_0X_1X_2=4 .
$$
Substituting $X_i=A_i+B_j$ gives a polynomial in $B_j$ with leading term $-B_j^3$. This contradicts the $\ell$ distinct roots.

In the minus case the $\ell$ row entries are distinct for every $t$: equality requires equality of $f$, and the reflected alternative in (4) contradicts $\delta(a)=-1$ since $H[\ell]$ consists of squares. Put $X_i=x_i-x_i^{-1}$. Then
$$
 (X_2^2-X_0^2-X_1^2)^2-4X_0^2X_1^2-X_0^2X_1^2X_2^2=0 .
$$
This follows by substituting $x_2=(x_0x_1)^{-1}$ and expanding. Upon substituting (5), the leading term is $-B_j^6$. This excludes every $\ell\ge7$, as asserted.

### 4. Removing the exception at five

When $4\mid n$ and the odd prime divisors are $3,5$, allow characters of exact order $n$ **or** $n/5$, with the same prescribed nontrivial restriction at three. For large $p$ these are all genuine cuspidal parameters and all are odd. If the first coefficient vanished on both half orbits, (1) and inversion would imply the absence in $g=f-f^{-1}$ of all frequencies of exponent coprime to $n$ or of gcd exactly five with $n$: translation by $n/2$ preserves both conditions. Thus every supported exponent is divisible by three or by 25, the latter alternative needed only when $25\mid n$. If $25\nmid n$ the order-three invariance already contradicts (4). Otherwise repeat (5) with the subgroup of order 25 in place of the subgroup of order $\ell$: the Fourier splitting uses invariance under the order-three or the order-25 subgroup, and all 25 entries in the first row are distinct since this odd order subgroup consists of squares. The same degree-six polynomial rules this out. This proves the required unit assertion in all cases of (A).

## From the coefficient to the original point

### 5. Rank zero on the entire retained set

Assume $w_x=+1$ and $p>c_\eta(1+R_x)^{1+\eta}$, with the constant sufficiently large. Use the half orbit $\theta(\zeta_3)=\zeta_3^{-1}$ of the cubic-support theorem, adjoining the half orbit of order $n/5$ in §4 above. Write $A=A_1$, $\Xi_\theta=\theta(\psi_A\bmod p)$. For both orders $n'=n,n/5$ the sign of $\psi_{A_x}\Xi_\theta$ is $w_x$: its dyadic cubic is unchanged, its value from $\Xi_\theta$ on the triadic uniformizer is still $-1$ by oddness, and the order on the $p$-units after the cubic twist is at least $n'/3$. Thus the conductor is again $p^2 C_x^2$ with $C_x\asymp R_x$.

The mean of [the primitive central-value theorem, §§1–3](R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md) applies separately for each order. With a genuine anchor of order $n'$ the exponents $1+6j$ run over $j\bmod n'/6$ excluding one residue for each prime divisor of $n'$ greater than three. The varying sixth power is unramified outside $p$ and the kernel size on residue lines is $a=6n/n'$. For $a=30$ instead of the stated bound 18 the proof is identical: (6) there has factor $a$, its fourfold product subgroup has size at most $ad$, and the noncentral shortest-vector inequality is $2\lambda_L^{ad}\ge p$. All three estimates use only an absolute bound for $a$.

Consequently there is a nonzero central value in each indicated half orbit. By the modular rank-zero argument in [the two-sided rank theorem, §2](R2119-both-original-integral-cardano-sides-have-positive-rational-rank.md) and coefficient conjugation over $M$, the actual point space of $A$ of character $\kappa_x\Xi_\theta^{-1}$ in that CM type vanishes for **every** retained $\theta$. No archimedean size assumption enters this implication.

### 6. The Tate chart and the vanishing integral

Take any pole prime $q$ and $d=-v_qJ>0$. It is not $p$: at a potentially multiplicative prime over $p$ the ratio on inertia would have full order $p-1$ in the split torus, impossible in the nonsplit normalizer. At $q\ne p$ the projective Tate representation has no nontrivial unipotent since $p$ does not divide the normalizer order. The Tate parameter must have valuation divisible by $p$ (its $p$-th root gives the extension on inertia), so $p\mid d$. The two projective Frobenius eigenvalues have ratio $q\bmod p$, forcing $q\equiv\pm1\bmod p$: any regular split nonidentity element of the normalizer has order two. The possible quadratic Tate twist disappears projectively. Thus $q\ge 2p-1$.

Use the full curve of width $N=3p$ for $J$ or $N=6p$ for $U,V$. Fix a place above $q$ and choose a full marking $P$ in the actual Tate chart, transporting the torus by this same frame. Take the cusp $c$ of that chart and parameter $t$ with $t^N$ the Tate parameter. Then $v_q(t(P))=d/N\ge1/6$, normalized by $v_q(q)=1$.

In this frame use §§1,3–4 of [the rotation-independent CM comparison](R2119-removing-the-actual-rotation-field-from-the-large-cusp-cm-comparison.md). The required part of the proof is purely the construction and descent of the differential and the evaluation formula, **before** the archimedean estimate. It also applies to order $n/5$: the type is still cuspidal, oddness gives the identical normalizer-invariant line, and the seed conductor, CM period and coefficient conjugation calculations use only the fixed cubic restriction and regularity at $p$. One can choose the standard Tate frame by the level structure $(\zeta_N,t)$ in Tate coordinates; all cusp expansions and the leading cube root of $j$ then use this same parameter. Transporting the original marking changes no assumption on the relative position of the torus. The three-line character is the one defined by $j^{1/3}$ at that cusp: for $3p$ its retained weight is $\kappa_J$, for $6p$ it is $\kappa_J^{-1}$. In the latter case the two binary projections give $\kappa_U,\kappa_V$ after multiplication, with factor $1/2$ in the first coefficient. Changing the orientation of the binary frame just interchanges the two projections.

Specifically project the normalized seed first to the primitive upper translation frequency of $t$, then to the stated low lines and to $T$-invariants. Its differential $\omega$ is a linear combination of pullbacks of the invariant differential of $A$ by homomorphisms from the component Jacobians. By the rank-one unipotent projector identity of [the cuspidal first-coefficient theorem](R2119-the-two-true-torus-lines-and-a-uniform-cuspidal-first-coefficient.md) its first coefficient is the trace above, times $1$ or $1/2$. Choose the retained member making this a unit by §§1–4, using the reduction of the chosen roots of unity.

Write $\omega=\sum_{j\ge1}b_j t^j\,dt/t$. All $b_j$ are integral at this place: the harmonic seed has denominators supported on $6p$, and integral special-linear slash matrices act on the theta rows by compositions of diagonal roots of unity and the finite Fourier matrix with denominator $m\sqrt{-3}$ for $m=N$ or $4N$, as in [the period theorem](R2119-a-simultaneous-integral-period-lattice-for-the-full-level-cm-theta-rows.md). The projecting averages introduce only primes of $6pn$. Coefficients with fractional indices cancel by descent at width $N$.

For clarity the integral of this differential must vanish. By the same evaluation formula the homomorphism with exterior coefficients corresponding to $\omega$ takes the cusp-adjusted class to the zero element in the point module, by §5. In the whole coefficient-stable projected span choose a basis of actual homomorphisms after clearing denominators, as in the rotation-independent comparison. Every one sends $[P]-[c]$ to torsion by Manin–Drinfeld. At $q\nmid N$ the full curve has good reduction with the usual completed Tate disk at $c$; $A$ also has good reduction. After finite extension the maps from the Jacobian extend over the valuation ring by the Néron mapping property. Composing them with $z\mapsto[z]-[c]$ takes that disk to the formal group of $A$. The formal group logarithm evaluated at its torsion point is zero, and its pullback is precisely the primitive of the pulled-back invariant differential with constant term zero. By linearity this gives
$$
                          \sum_{j\ge1} b_j t(P)^j/j=0 .
$$

But $b_1$ is a unit and for $j\ge2$ one has
$$
             v_q(j)\le (j-1)/(q-1)<(j-1)v_q(t(P)).
$$
Thus the initial term has strictly smallest valuation. This proves the contradiction and (A). The use of the formal logarithm requires no assertion about a unit isogeny degree of a CM quotient; only the original differential needs an integral expansion. For the prime-to-level integral model and cusp parameters we use the standard theory of P. Deligne and M. Rapoport, *Les schémas de modules de courbes elliptiques*, 1973, Chapters IV and VII.

The restriction on the number of distinct prime factors here belongs to the finite-field first coefficient, not the analytic mean. The argument does not settle the other factorizations or the negative signs.
