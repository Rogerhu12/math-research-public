# The original binary sign alone in a quarter-power window, without restricting the Cartan field

**Proved.** Let $p\equiv3\bmod8$ be an actual exceptional prime of a non-CM rational elliptic curve. Put $\delta=\operatorname{sgn}(E[2])$ and
$$
       \theta=\delta\chi_{-p}^{\mathbf1_{p\mid\operatorname{cond}\delta}},
       \qquad D=\operatorname{cond}\theta,\qquad
       b_2(\theta)=\mathbf1_{2\mid D}.
$$
Then
$$
    \theta(-1)=(-1)^{b_2(\theta)}
              \quad\Longrightarrow\quad D\gg_\epsilon p^{1/4-\epsilon}.
                                                                         \tag{1}
$$
There is no condition on $K$, the number of primes dividing $p+1$, the height, or the poles. The sign here is tested **after** removing the possible character at $p$. The [two available rows](R2119-the-two-available-binary-rows-up-to-the-quadratic-scale-outside-the-gaussian-field.md) give stronger bounds whenever they apply; in particular they settle the case $p\nmid\operatorname{cond}\delta$ of (1). If $p$ ramifies in the binary field the parity at infinity reverses on stripping, and those rows do not in general give the required sign.

## 1. A rational twist of the exact conductor-two Gross forms

Fix $0<\epsilon<1/4$. For any primitive quadratic $\theta$ of conductor $D\le p^{1/4-\epsilon}$ (allow the trivial character), prime to $p$, with the sign in (1), we prove for sufficiently large $p$ that
$$
                    L(f_\lambda\otimes\theta,1)\ne0                   \tag{2}
$$
for at least one exact conductor-two Gross form of [the ordinary and ring class twist theorem](R2119-one-rotation-order-for-all-ideal-class-twists-of-the-gross-system.md). Here $k=\mathbf Q(\sqrt{-p})$, and $f_\lambda$ comes from $\phi\lambda$ for the canonical $\phi$ and all the $2h(k)$ ring characters nontrivial on the cubic kernel.

The twist has square-root level
$$
                   H=p\,\operatorname{lcm}(2,D).
$$
Indeed the parameter at $p$ is the quartic depth-zero type of conductor exponent two, at two it is the depth-zero sign type and elsewhere the form is unramified. At a ramified twist prime off $2p$ the conductor exponent is twice that of $\theta$ and the root number is $\theta_q(-1)$ by duality. At two with $\theta$ unramified the root number is $-1$, and at $p$ it is $+1$. To check the latter two signs, in each unramified quadratic extension the induction character is the product of a rational-scalar-trivial residue character and the unramified quadratic; its determinant after induction is trivial. The unramified twist contributes $-1$ at conductor one and induction contributes the root number one of the unramified quadratic at additive conductor zero. By Fröhlich–Queyrut the remaining factor is evaluation at a trace-zero unit. This is $1$ at two and $(-1)^{(p+1)/4}=-1$ at $p$, because the unit represents the order-two residue direction there. Unramified quadratic twists from the base do not affect these signs.

When $\theta_2$ ramifies, its exponent $a$ is two or three. Over the unramified quadratic field the norm pullback has the same exponent. Multiplying by the tame cubic leaves the exponent $a$ and leaves the epsilon factor unchanged. Indeed in the local Gauss sum decompose units by the last unit subgroup $1+2^{a-1}\mathcal O$. The surviving residue is one, since the pullback character there is the nontrivial additive character of $\mathbf F_2$ composed with trace, and the additive character is also composed with trace. The tame cubic is one on these units of residue one, and trivial on the uniformizer. After dropping it the induced representation consists of the twists of two inverse unramified characters (the original unramified character upstairs takes value $-1$ at two). Thus the sign here is $\theta_2(-1)$ by duality. Multiplying with the infinity sign $-1$ gives global sign $\theta(-1)(-1)^{b_2(\theta)}=1$.

By splitting the Mellin integral at the Fricke fixed height and applying the functional equation of this sign,
$$
       \tfrac12 L(f_\lambda\otimes\theta,1)=
        \sum_{\mathfrak b}
         \frac{\phi\lambda(\mathfrak b)\theta(N\mathfrak b)}
              {N\mathfrak b}\exp(-2\pi N\mathfrak b/H),                \tag{3}
$$
where ideals are prime to $2p$. This also holds for even $D$ because the dyadic Euler factor is absent before and after twisting.

Average (3) over the specified characters. Only ordinary principal ideals remain, with factor one for the trivial ring class and $-1/2$ for either other class above the ordinary identity. For the real generators the contribution is
$$
     \sum_{m\ge1,\ (m,2D)=1}\frac{\chi_{-p}(m)}m
                    \exp(-2\pi m^2/H)
        =L^{(2D)}(1,\chi_{-p})+O(p^{-c})                              \tag{4}
$$
for an absolute $c>0$, where the superscript deletes the indicated factors. For example the Burgess bound with $r=2$ gives a power saving for undeleted sums from length $p^{.43}$. Apply inclusion-exclusion above $p^{.45}$ with divisors up to $p^{.02}$ and use the trivial estimate on the larger divisors. There are $p^{o(1)}$ divisors. Partial summation to $p^{10}$, then periodicity, gives the tail estimate for both sums; below $p^{.45}$ use $H\ge p$. Here we use D. A. Burgess, [*On character sums and L-series II* (1963)](https://doi.org/10.1112/plms/s3-13.1.524). The main term is positive and $\gg_\alpha p^{-\alpha}$ for any $\alpha>0$ by Siegel's theorem and the deleted Euler factors.

## 2. A complete mean square in the transverse variable

Write the other generators as $\beta=(x+y\sqrt{-p})/2$ with $x,y$ integers of equal parity and $y\ne0$, counting both signs with factor $1/2$. The canonical finite multiplier is the Legendre symbol of $x/2\bmod p$. The ring weight, the integrality test and coprimality with two depend only on $x,y\bmod4$. The factor $\theta(N\beta)$ at the odd part $d$ of $D$ is the Jacobi symbol of $x^2+p y^2$ modulo $d$; its dyadic factor requires at most residues modulo $32$. Thus all multipliers except $(x/p)$ combine, up to a constant of absolute value one, into
$$
             G(x,y)=g_2(x,y)\left(\frac{x^2+p y^2}{d}\right),
             \qquad |g_2|\le1,
$$
where $g_2$ has period 32 in both variables. Set $Q=32d$. For complex weights $|c_y|\le1$ supported on $0<|y|\le C_0Y$ write $G_c(x)=\sum_y c_yG(x,y)$. For $Y\ge1$ and fixed $C_0$,
$$
         \sum_{x\bmod Q}|G_c(x)|^2
                  \ll Q p^{o(1)}(Y+Y^2/\sqrt d).                    \tag{5}
$$
Indeed the complete correlation for a pair $y,z$ is bounded by
$O(1)^{1+\omega(d)}\sqrt d\,\gcd(d,y^2-z^2)^{1/2}$ by CRT. At a prime not dividing the difference the product of the two quadratics has a simple root over the algebraic closure, and the usual quadratic Weil bound applies, including when one factor is a square. Else use the trivial bound. For each fixed $y$ and $a\mid d$ there are $O(2^{\omega(a)}(1+Y/a))$ possible $z$ with $a\mid y^2-z^2$, since $d$ is squarefree. Majorize the gcd square root by the sum of $\sqrt a$ over such divisors and sum to obtain (5).

## 3. Simultaneous shifts without an endpoint loss

Use a smooth dyadic partition on $\sqrt{x^2+py^2}\asymp X$, with first scale $\sqrt p$ and $X\ll\sqrt{pD}\,p^\eta$ for an arbitrarily small fixed $\eta>0$; the discarded part is negligible by exponential decay. Set $Y=X/\sqrt p\ge1$. Since $\beta/N\beta=1/\bar\beta$, the sum to estimate at each scale is a constant times
$$
       \frac1X\sum_{x,y,\ y\ne0}
                 (x/p)G(x,y)\,W(x/X,y/Y),
$$
for smooth weights supported on a fixed annulus with uniformly bounded derivatives of each fixed order. This includes the exponential even on the last scales, since the radial variable stays away from zero on the annulus.

Put $L=\lfloor p^{1/4}\rfloor$ and $A=\lfloor X/(QL)\rfloor$. The hypothesis on $D$ ensures $A\gg p^\epsilon$. Translate the $x$ sum by $Quv$ for $1\le u\le A,\ 1\le v\le L$, averaging over both. The multiplier $G$ stays unchanged. To separate the weight, on fixed boxes expand
$$
                   W(s+c\,a b,t),\qquad c=QAL/X\le1,
$$
in a Fourier series in the four real variables $s,t,a,b$ evaluated at $x/X,y/Y,u/A,v/L$. Multiply first by smooth cutoffs equal to one on the relevant boxes and use larger periodic boxes. The absolute sum of the Fourier coefficients is bounded uniformly by integration by parts, using compact support and bounded derivatives. The sum in $x,y$ may be restricted to a fixed enlarged rectangle even after shifting. Thus it suffices to treat separated factors of modulus at most one on the four indices. The factor in $y$ goes into $G_c$ of (5). For $x=0$ after translation use the trivial contribution $O(Y/X)$.

For the remaining terms put
$$
             I(z)=\sum_{\substack{0<|x|\ll X,\ 1\le u\le A\\
                                    x/(Qu)\equiv z\bmod p}} |G_c(x)|.
$$
Write $M_0=Y+Y^2/\sqrt d$. Then
$$
            \sum I\ll XA\sqrt{M_0}\,p^{o(1)},\qquad
            \sum I^2\ll XA M_0\,p^{o(1)}.                            \tag{6}
$$
The first estimate follows from (5) since $X\ge Q$ for large $p$. For the second, $XA\ll p^{3/4+2\eta}=o(p)$, so a collision $xu'=x'u\bmod p$ gives equality over the integers. For fixed $x,u$ the possible $u'$ are multiples of $u/\gcd(x,u)$, at most $A\gcd(x,u)/u$. By $2ab\le a^2+b^2$ charge each pair to squared weights. Sum in $u$ using $\sum_{u\le A}\gcd(x,u)/u\le\tau(|x|)(1+\log A)$, then apply (5). This proves (6) with no loss at small $x$.

For any $|c_v'|\le1$ the fourth moment
$$
       \sum_{z\bmod p}\left|\sum_{1\le v\le L}c_v'((z+v)/p)\right|^4
                  \ll pL^2+\sqrt p L^4\ll p^2
$$
follows by expansion, bounding paired tuples trivially and the rest by the complete Weil estimate (A. Weil, *On some exponential sums*, 1948). Factoring out $(Qu/p)$ and applying Hölder with exponents $1/2,1/4,1/4$ to the first, second and fourth moment bounds, we obtain after division by $XAL$
$$
    \ll p^{o(1)}\frac{p^{3/16}Q^{1/4}\sqrt{M_0}}{\sqrt X}
       \ll p^{-1/16+\eta/2+o(1)}D^{1/4}.
$$
Indeed $Y/\sqrt d\ll p^\eta$. With $\eta$ sufficiently small in terms of $\epsilon$, this saves a power. Summing the scales and using (4) proves (2).

## 4. Returning to the actual coefficient

Suppose $D\le p^{1/4-\epsilon}$ and the stipulated sign holds. The full binary discriminant has absolute value at most $pD$, so [the simultaneous witness](R2119-a-four-character-burgess-witness-for-the-actual-binary-field-with-all-poles-removed.md) forces $K\subset F(i)$ with $F$ the binary field. If $K\ne\mathbf Q(i)$ then $\chi_K=\delta$ or $\delta\chi_{-4}$; since $K$ is unramified at $p$, one has $|\operatorname{disc}K|\le4D$. The [trace-plane inequality](R2119-a-trace-plane-and-a-near-linear-discriminant-bound-for-every-nonprincipal-rotation-field.md) forces class number one for large $p$. This also holds for the Gaussian possibility.

By [the full-height theorem](R2119-full-absolute-height-from-a-single-missing-cm-rotation-for-every-actual-field-and-either-congruence-class.md) the trivial rotation occurs for every one of these forms. The finite quartic cuspidal type has a single $T$-fixed line. A reflection acts there by $+1$: its trace on this line is the average of the finite character over the reflection coset. Half are split involutions with value zero, half nonsplit involutions with value $-2(-1)^{(p+1)/4}=2$, by the finite cuspidal character formula. Thus this line has trivial normalizer character. The [arithmetic marking argument, §3](R2119-every-individual-form-over-the-original-projective-field-with-inertia-forcing-and-no-auxiliary-attachment.md) now gives a nonzero rational point modulo torsion on the $\delta$-twist at each coefficient embedding: the deck average over $T$ restricts the dual representation to that same line, and the auxiliary binary marking contributes exactly $\delta$.

Such a point implies $L(f_\lambda\otimes\delta,1)=0$. Explicitly use Kummer at a good auxiliary prime split in $k$ and the chosen coefficient field, giving a nonzero finite Selmer class at that embedding (the rational point span is a vector space over the coefficient field). The CM form twisted by $\delta$ has trivial central character and at this auxiliary place the two characters on inertia are trivial and cyclotomic in Tate normalization. Thus the same hypotheses (A1), (A2) as in §5 of the arithmetic marking argument hold, now directly over $\mathbf Q$. Apply J. Nekovář, [*Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two* (2012), Theorem B(c), §0.11](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf). Since $\chi_{-p}$ is the inducing quadratic character it is a self-twist, so the central value equals that for $\theta$. This contradicts (2) and proves (1).
