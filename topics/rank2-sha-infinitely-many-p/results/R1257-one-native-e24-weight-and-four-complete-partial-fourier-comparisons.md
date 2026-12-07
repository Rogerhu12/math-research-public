# R1257 — One original tame weight for the fixed rank-two curve E24, with all four partial Fourier comparisons

Date: 2026-12-07. Session: Astra-rank2-Sha-405cb21f-20261207.

## The proved statement and its quantifiers

Fix \(E_{24}:y^2=x^3+24\) over \(\mathbf Q\), of rank two. The original conductor-72 elliptic-unit row, including all its primitive finite characters, is the 36-term Baker–Akhiezer sum \(B(t)=\sum_{6Y=-A}c_YK(Y-t,A)\) specified below. For every sufficiently large prime \(p\equiv-1\pmod {72}\),
\[
 J_p=[t^{p-1}]B(t)\in p^2\mathcal O,\qquad
 J_p\notin p^3\mathcal O\ \Longrightarrow\
       \Sha(E_{24}/\mathbf Q)[p^\infty]=0 .
\]
The higher column of the complete third local digit vanishes modulo \(p^3\) by the same original rank-zero comparison and Cartier identity, rather than by truncation of the source. At \(p=71\), the complete two-column computation independently gives the nonzero third digit \(29+58\omega\), proving \(\Sha(E_{24}/\mathbf Q)[71^\infty]=0\).

For every \(d\mid6\), \(e=6/d\), the exact same original array satisfies
\[
 B(t)=\sum_Yc_YK(dY-dt,-eY).
\]
Consequently there are four exact coefficient/power-sum comparisons and two whole algebraic difference identities, all given below. Their coordinate corrections through \(p^3\) are retained. The two resulting finite power sums need not have the same first surviving residue. This theorem does not assert that \(J_p\notin p^3\mathcal O\) for infinitely many \(p\).

The four proof parts below collect the original calculations, with their complete finite markings and arithmetic normalizations. Sources and earlier comparison results are linked at their point of use.



---

## The original inert elliptic unit of $E_{24}$ as a weighted six-torsion Lamé sum

Let $K=\mathbf Q(\delta)$, $\delta=1+2\omega$, $\omega^2+\omega+1=0$. Write $E_d:y^2=x^3+d$. This calculation concerns the complete primitive elliptic-unit source for the rank-two curve $E_{24}$. It gives an exact formula with 36 bottom marks at varying good inert primes, and a certificate for $\Sha(E_{24}/\mathbf Q)[71^\infty]=0$. The horizontal nonvanishing question remains open. In Cremona's complete conductor-$15552$ table the twelve isogeny classes with $j=0$ contain just one rank-two class, 15552bq, represented by $E_{24}$ and $E_{-648}$. If a ray character has proper conductor dividing $(72)$, the projector onto a nontrivial omitted top character annihilates its pullback. This rules out obtaining a second primitive rank-two row by a lower-conductor pullback at this fixed level. [Cremona, allcurves.10000-19999, conductor 15552](https://github.com/JohnCremona/ecdata/blob/master/allcurves/allcurves.10000-19999)

## The primitive character

On $E_1$ take $x=\wp(z)$, $2y=\wp'(z)$ for the differential $dx/(2y)$. Choose a generator $\Omega$ of the period lattice over $\mathcal O_K$ so that $D=\Omega/2=(-1,0)$ and $R=\Omega/\delta=(0,1)$. The six generators up to lattice equality permute the six pairs of a nonzero two-torsion and a nonzero $\delta$-torsion point transitively. Write $\partial=d/dz$.

The base character on $(b)$ prime to $2\delta$ equals $b/\mu(b)$, where $\mu(b)\in\mu_6$ represents $b\bmod 2\delta$. This follows since $E_1[2\delta]$ is rational over $K$ and the CM Frobenius generator acts by $1$ there. Put
$$
 w(b)=\mu(b)\left(\frac{\delta}{(b)}\right)_3
                       \left(\frac{-8}{N b}\right).
$$
In fact $k=\sqrt{-2}\,\delta^{1/3}$ has $k^6=24$ and the isomorphism $E_{24}\to E_1$, $(x,y)\mapsto(x/k^2,y/k^3)$, gives $\psi_{24}((b))=b/w(b)$. The conductor is $(8\delta^4)=(72)$. At 2 the primitive quadratic character of conductor eight pulled back by the unramified norm is still primitive (on the last principal unit quotient the norm is the nonzero residue trace). The base tame character and the $\delta$ cubic character cannot cancel this last quotient. At 3 the different exponent of $t^3=\delta$ is $v(3t^2)=8$ in the cubic extension, so the equal Artin conductors of its two nontrivial characters are four. The base character has smaller conductor and $-2$ is a square in $\mathbf Q_3$. There are $48\cdot54=2592$ primitive CRT marks.

Here is a calibration of the cubic symbol independent of primitive-root choices. Write $b\bmod 9=\epsilon(1+3a+3b'\omega)$, $\epsilon\in\mu_6$, $a,b'\in\mathbf F_3$. The conductor bound and multiplicativity show that the cubic character on $1+3\mathcal O$ is a linear form in $(a,b')$. It is trivial on $4$ since $\delta\bmod2=1$. The prime $1+2\delta^3$ has norm $109$, with $\delta=91$, $\omega=45$ in its residue field and $91^{36}=45\bmod109$. Since $1+2\delta^3\equiv1+3(1+2\omega)\bmod9$, the symbol equals $\omega^{-b'}$. The character on $\epsilon$ is trivial as it is defined on ideals.

### All lower labels and the branch of the kernel

Set $\beta=2\delta$, $A=D+R=(2,-3)$, and
$$
 F_D(z)=\partial\log\frac{x(z)+1}{y(z)}
       =\frac{-x(z)^2-2x(z)+2}{y(z)}.
$$
For $u\in(1,3,1+2\omega,3+2\omega)$ in this order and $a,b\in\{0,1,2\}$ put
$$
 v=1+\delta(a+b\omega),\qquad X=\Omega(u/8+v/9),\qquad Y=\beta X.
$$
The bottom coefficients of the inverse character are
$$
 c_{u,a,b}=-\epsilon_u\omega^{h_{ab}},\quad
 (\epsilon_u)=(1,1,1,-1),\qquad
 (h_{ab})=\begin{pmatrix}0&0&1\\0&0&0\\2&1&2\end{pmatrix}.
$$
Indeed the combined CRT label is $9u+8v$, for which $\mu=-1$, and the cubic exponent of the inverse is the coefficient of $\omega$ in $(v\omega^{a+b}-1)/3\bmod3$. The four signs are the quadratic norm values on the four $u$.

Write $\eta$ for the real-linear quasi-period map and use the Kronecker theta function
$$
 K(s,A)=e^{-\eta(A)s}\frac{\sigma(s+A)}{\sigma(s)\sigma(A)}.
$$
Its branch at every $Y$ is fixed by the exact identity
$$
 \boxed{\quad \beta K(\beta z,A)=F_D(z)+\omega F_D(z+R)+\omega^2 F_D(z-R).\quad} \tag{1}
$$
The dyadic top shifts are $sD+t[\omega]D$ for $s,t\in\{0,1\}$. Their four weights relative to the bottom are $(-1)^t$, by the dyadic norm character on $1+4\mathcal O$. The resulting four shifted completed zeta functions have poles of residues $+1,+1,-1,-1$ at $O,D,[\omega]D,[\omega^2]D$ and equal $F_D$, whose divisor before logarithmic differentiation is the same signed set. The difference is a constant by ellipticity and vanishes by its nontrivial translation character. At the prime above 3 the top inverse weights at $X+jR$ are $\omega^j$, by the preceding computation of the cubic character. The pullback on the left of (1) is elliptic. For example $A/\Omega=1/6-2\omega/3$ and its translation character on $R,D,[\omega]D$ equals respectively $\omega^2,1,-1$ by the Legendre relation. The two sides therefore have identical residues at all $12$ points and their constant difference has nontrivial character. This proves (1), which also applies after replacing $A,\omega$ by $-A,\omega^{-1}$.

Write $\mathcal E(z)=\zeta(z)-\eta(z)$ and define the full inverse row
$$
 G^-(z)=\sum_{b_0\bmod72}^{*} w(b_0)^{-1}\mathcal E(\Omega b_0/72+z).
$$
Its holomorphic coefficients for $k\equiv-1\bmod6$, $k\ge5$, satisfy
$$
 b_k=[z^{k-1}]G^-(z)=
 \frac{6\beta^k}{(k-1)!}\sum_{u,a,b}c_{u,a,b}\partial^{k-1}K(Y,A). \tag{2}
$$
The $6$ comes from simultaneous unit rotations of the old labels: $w(\epsilon b)=\epsilon w(b)$ and the degree-$k-1$ coefficient of $\mathcal E(\epsilon X+z)$ transforms by $\epsilon^{-k}$. Equations (1)–(2) retain $6\cdot12\cdot36$ terms. The corresponding direct character uses $\bar c$ and $-A$ for $k\equiv1\bmod6$. Replacing either primitive torsion generator at $8,9$ by another compatible generator reindexes the complete rows and scales each row by a fixed character unit.

The standard zeta addition law gives $a_A=\mathcal E(A)=1$ (the values at $D,R$ are zero and their chord has slope one), hence
$$
 \partial\log K=1+\frac{y+3}{x-2},\qquad
 K^6=\frac{((x+1)^2-3y)^2}{x+1},\qquad
 \partial^2 K-2\partial K-(2x+1)K=0.                     \tag{3}
$$
For the middle identity the divisor is $6[-A]-6[O]$. For $B=-A$, $2B=(0,1)$, $3B=D$, the triple addition function is $x+1-3y/(x+1)$ up to its leading normalization. Doubling it and using the two-torsion function $x+1$ gives the displayed formula with leading coefficient one. For the last identity put $V=(y+3)/(x-2)$ and compute $\partial V+V^2=2x+2$. Equation (1) specifies the sixth root before using (3).

## Whole usual arithmetic test and one exact prime

The rank of $E_{24}(\mathbf Q)$ is two and its root number is $+1$ ([R1211](../results/R1211-the-e24-e-minus3-pair-and-all-36-rational-labels-after-one-seven-neighbor.md), R393/R397/R398 as cited there). For $p>7$, $p\equiv-1\bmod72$, set $q=p^2$, $M=q-1$, $L=K(E_{24}[p])$, $F=K(72p)$. CM reciprocity and inert Lubin–Tate inertia give $L\subset F$, $[L:K]=M$, $[F:L]=432$. Put $\xi=\operatorname{Teich}(\bar\psi_{24}\bmod p)$. In the coefficient ring $\mathcal O=\mathbf Z_{p^2}$, the $\xi$ unit lattice has rank one by Dirichlet, and roots of unity contribute zero on this factor (the norm-one order-three inertia at $p$ distinguishes the cyclotomic character). For $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_{24}/\mathbf Q)$, the length of the $\xi$ part of $\operatorname{Cl}(F)$ is at least $s-1$: the inert theorem of De–Majumdar–Mondal bounds $s-1$ by the corresponding relative class rank in $L$, extension followed by norm multiplies by $432$ and coefficient conjugation preserves the length. Rubin's finite Gras theorem equates this length with the index length of all elliptic units in the rank-one unit lattice. The required hypothesis $p\nmid 6[F:K]$ holds. Thus the original $5$-smoothed Kato–Robert unit is in $p^{s-1}$ times this lattice for $s\ge1$. Both coefficient embeddings give the same divisibility. See [De–Majumdar–Mondal, Theorem 3.2](https://arxiv.org/pdf/2412.13022#page=9), [Rubin, Theorem 3.3](https://doi.org/10.1007/BF01239508) and [R1250, §1](../results/R1250-three-global-tame-digits-and-the-coupled-fifth-local-digit.md) for the precise integral unit comparison.

On this ray $-p\equiv1\bmod72$, the old tame marks split in $K_p$. Let $\pi^{M}=p$, use the strict Lubin–Tate/Néron logarithm $\ell(Z)=Z+A_pZ^q+O(Z^{2q-1})$, $A_p=-1/[p(1-p^{q-1})]$. For the original unit the second coordinate is $y_{\rm loc}=\phi(p\,P_p\log(U)/\pi^p)$, with $P_p$ the inertia character projector and $\phi$ acting on local unramified coefficients before external multiplication. Its value lies in $\mathcal O$. The conjugate finite weight in the row before $\phi$ is exactly $w^{-1}$ as in (2), up to a common sign and the factor $1/2592$, both $p$-units. The same units may absorb a change of the compatible primitive $p$-mark. The smoothed $z$-coefficient is $f_{k-1}=(25+5^k)b_k$, since the theta divisor is $25[O]-[5]^*[O]$ and $w(5)=-1$. This is distinct from the tame group-ring smoothing operator $25+\operatorname{Teich}(5)$.

Expanding $Z\,d\log U/dZ$ and summing $\pi$-powers in the complete $P_p$ projector gives, with this common normalization,
$$
 \phi^{-1} y_{\rm loc}\equiv
 (1+p^2 A_p)(25+5^p)b_p+
  \frac{p^2}{q+p-1}(25+5^{q+p-1}) b_{q+p-1}\pmod {p^3}.       \tag{4}
$$
Indeed the two terms before changing coordinates are $C_p+p^2 C_{q+p-1}/(q+p-1)$, with $C_p=f_{p-1}$ and $C_{q+p-1}=f_{q+p-2}+(q+p-1)A_p f_{p-1}$. The integral tail estimates in [R1250, (3)–(4)](../results/R1250-three-global-tame-digits-and-the-coupled-fifth-local-digit.md) apply to this $72$-tame unit. The implication $s\ge4\Rightarrow y_{\rm loc}\in p^3\mathcal O$ already suffices here. At primes satisfying the finite comparison of the fourth-digit theorem, its strengthened implication $s\ge4\Rightarrow y_{\rm loc}\in p^4\mathcal O$ also applies: the unique $p$-place of $L$ and the nontrivial tame inertia at both $2,3$ give the same strict-Selmer and Bloch–Kato-line argument. The calculation below uses the three-digit implication only.

At $p=71$, taking coordinates $a+b\omega\bmod71^3$, two primitive marks are
$$
 P_8=(272270,61918+123836\omega),\qquad
 P_9=(86756,331103+304295\omega).
$$
They satisfy $4P_8=D$ and $\delta^3P_9=R$. The [exact BigInt certificate](../scripts/check_e24_six_torsion_lame_71.js) runs with Node and takes no parameter. It Hensel-lifts the marked division polynomials to $71^{74}$, checks (3) at all 36 points, and computes the low coefficient twice: once from (1),(3), and once by ungrouping all 432 terms. Both give
$$
 b_{71}=136107+272214\omega=71^2(27+54\omega)\pmod {71^3}.
$$
For $k=5111=q+p-1$, the ungrouped computation uses
$$
 \partial^2(yx^r)=2(2r+3)(r+2)yx^{r+1}+4r(r-1)yx^{r-2}.
$$
It evaluates $-\partial^{k-2}x$ at all 432 marks with the signs of (1) and divides by $(k-1)!$. The script checks the exact divisibility of the numerator before division. Here $v_{71}(5110!)=72$ and $b_{5111}=0\bmod71$. Thus the complete right side of (4) is $71^2(29+58\omega)\bmod71^3$. No high correction is discarded on numerical size grounds.

It follows that $s\le3$. The usual Selmer corank is even by the $p$-parity theorem and the root number, and is at least two by the two independent rational points. It is therefore two. The ordinary Kummer exact sequence gives finite $\Sha[71^\infty]$ and the finite Cassels pairing implies that $\dim_{\mathbf F_{71}}\Sha[71]$ is even. Its dimension is at most one, since $s\le3$ and the rank is two, hence the entire $71$-primary group vanishes. The computation makes no claim about the frequency of this third digit at other primes. [Dokchitser–Dokchitser, Theorem 1.4](https://annals.math.princeton.edu/2010/172-1/p11)


---

## The single tame coefficient of $E_{24}$ and the complete trace of its two six-torsion kernels

Retain $E_1:y^2=x^3+1$, $D=(-1,0)$, $R=(0,1)$, $A=D+R=(2,-3)$, $\beta=2\delta$ and the 36 marked points $(Y,c)$ with their fixed lifts in [the native conductor-72 calculation](../notes/2026-12-07-the-native-six-torsion-lame-sum-for-e24.md). Set $K_\pm(t)=K(t,\pm A)$ and $B(t)=\sum cK_+(Y-t)$. On the strong inert ray $p\equiv-1\bmod72$ the native third digit at all sufficiently large primes is determined by the single coefficient $[t^{p-1}]B(t)$. We give a characteristic-zero power-sum identity for these same 36 marks and pin down the finite characters of all six translates in the cyclic group generated by $A$.

## Removing the entire high correction

Let $G^+,G^-$ be the full bare conductor-72 completed-zeta rows with old weights $w,w^{-1}$. The supersingular strict parameter is $Y_0$, its Néron logarithm $z(Y_0)$, and $M=p^2-1$. Put
$$
 h_i=[Y_0^{iM}]G^+(P(Y_0))\bmod p .
$$
We apply the two-direction first-layer argument of [R1231](../results/R1231-two-native-inert-directions-and-one-low-coefficient.md) to the rank-two curve $E_{24}$ (positive root number). A common-modulus rank-zero comparison exists: $E_{-3}$ has conductor $18$ over $K$ and its complex central value is nonzero, as recorded in [R1211](../results/R1211-the-e24-e-minus3-pair-and-all-36-rational-labels-after-one-seven-neighbor.md). Inflation gives the exact common-modulus sum
$$
 \sum_{b\bmod72}^{*}w_{-3}(b)\mathcal E(z+\Omega b/72)
     =4\sum_{b\bmod18}^{*}w_{-3}(b)\mathcal E(4z+\Omega b/18).
$$
The sixteen lifts of an $18$-unit are all units as the two moduli have the same prime support. This is precisely the complete $E[4]$ distribution. Thus its mass is four times the nonzero smaller-conductor mass. The same distribution on modulus $72p^2$ versus $18p^2$ gives identical Euler support at the first wild characters, with only the factor four and the character of $4$, both units. The sextic scalars $24,-3$ are sixth powers in $K_p$ since they are rational $p$-units and $6\mid p+1$. The local CM isomorphisms therefore identify the signed comparison lattices used in R1231 up to units. The rank-zero signed Rubin and cyclotomic functions are units outside the fixed exceptional primes of that comparison. All the remaining steps of R1231 use the same height-two strict formal group, its common integral wild normal basis and the original $p$-power character. Consequently $h_2=h_{p+1}=0$. In particular the passage to $72$ has not asserted that the imprimitive rank-zero measure is an exact primitive measure at newly introduced places. [Burungale–Kobayashi–Ota, Lemma 3.14 and Corollary 4.11](https://doi.org/10.1017/S147474802300021X)

Here are the needed old-source and integral details. Each dyadic top sum is a translate of $d\log((x-x(D'))/y)$ at $D'\in E[2]\setminus\{O\}$, by equation (1) of the native calculation; applying all six simultaneous unit rotations supplies the appropriate $D'$. The invariant differential is denoted by $\eta$. Cartier therefore gives $C(G^+\eta)=G^-\eta$ in the special fibre by conjugation of the finite coefficients, since it fixes logarithmic differentials. Its single-coefficient consequence is
$$
 [Y_0^{p^2+p-2}]G^-(P(Y_0))\,z'(Y_0) =h_{p+1}^{1/p}=0\bmod p.
$$
Indeed $z'(Y_0)=1\bmod p$, and $p(p^2+p-2)+(p-1)=(p+1)M$.

Further, $\sum_{T\in E[p]}G^+(T)=0$ by the full $[-p]$ distribution and $G^+(O)=0$ (the native rank-two central value). Removing the origin and using $Y_0(P)^M=p$ gives $[Y_0^M]G^+=-p[Y_0^{2M}]G^+\bmod p^2=0$. Multiplying by $z'$ does not alter the $M$-coefficient, since the constant of $G^+$ is zero. For each actual logarithmic unit germ, the logarithmic-derivative ghost at index $p^2$ equals the unramified Frobenius of that at $p$ modulo $p^2$, as follows by expanding an integral unit as a product of $1-a_nY_0^n$. Applying this to the individual dyadic logarithmic germs, before conjugating their external old weights, gives $b_p\in p^2\mathcal O$ for the bare horizontal coefficient $b_p=6\beta^p[t^{p-1}]B(t)$. These are the same two elementary comparisons as in [R1251](../results/R1251-the-native-single-column-third-digit-and-its-exact-finite-recovery.md). Because the first $p$-denominator of $z$ is $-1/[p(1-p^M)]$, the already $p^2$-divisible $b_p$ contributes zero modulo $p$ to the change of parameter at $p^2+p-2$. Hence $b_{p^2+p-1}=0\bmod p$. In the closed formula (4) of the native calculation the complete second term now vanishes modulo $p^3$. The remaining smoothing $25+5^p$ is $30\bmod p$. Therefore
$$
 [t^{p-1}]B(t)\notin p^3\mathcal O
 \quad\Longrightarrow\quad \Sha(E_{24}/\mathbf Q)[p^\infty]=0                 \tag{1}
$$
for sufficiently large primes on this ray. We used the finite-level $s\le3$ and Cassels argument of that calculation. Its $p=71$ certificate used the full two-term sum directly.

## An exact sixfold trace with all 36 marks

Use the algebraic coordinate $W=1/K_-(t)$ on the cyclic sixfold cover of $E_1$ where the kernel is single valued, with $t=0$ the chosen point above $O$. It has local expansion $W=t+O(t^2)$. Write $T(W)$ for the local inverse, and put $U(t)=tK_-(t)$. For every positive $n\equiv5\bmod6$,
$$
 [t^{n-1}]U(t)^n B(t)=\sum_{(Y,c)}c\,K_-(Y)^n.                 \tag{2}
$$
In fact $K_-^n$ and $K_+$ have identical lattice multipliers in this residue class. In their degree-zero nontrivial line bundle, $(-1)^{j-1}\partial^{j-1}K_+/(j-1)!$ has principal part $t^{-j}$ and no other pole modulo the lattice. Expanding all principal parts of $K_-^n$ in this basis is an exact identity: the difference is a holomorphic section of a nontrivial degree-zero bundle and vanishes. Evaluating at $Y$ and summing those very $c$ gives (2). For $n=p$, this retains **all** lower coefficients coming from $U^p$. In particular $\partial^{p-1}K_+\equiv-K_-^p\bmod p$ on the magnetic cover: alternatively this follows directly by Cartier from the opposite dyadic logarithms, with the factors $\beta^p$ cancelling.

Lagrange inversion applied to (2) gives the full projection of the marked primitive onto degrees $5\bmod6$ in $W$:
$$
 \left[\int_0^{T(W)} B(t)\,dt\right]_{5\bmod6}
  =\left[-\sum_{(Y,c)}c\log(1-W K_-(Y))\right]_{5\bmod6}.       \tag{3}
$$
This is also one sixth of the local sum over the six branches of the degree-six map $W$ on the cover, with their translation multipliers. The displayed logarithms involve the fixed 36 algebraic values, whose sixth powers are the negatives-of-$A$ version of the Miller expression of the native calculation. Formula (3) specifies the degree class and the coordinate; replacing $W$ by the strict Lubin–Tate parameter in the projection does not follow from (3).

Two further fixed facts determine how much information a scalar trace retains. With $f=K_-^6=((x+1)^2+3y)^2/(x+1)$, $\partial\log K_-=-1+(y-3)/(x-2)$. Its two simple critical points away from the totally ramified zero and pole are $D,R$ and their values are $27,16$. At $(2,3)$ the apparent denominator cancels and the derivative is nonzero. The map $W$ has six simple critical points above each of these two values of $f$, all unramified under the magnetic isogeny. Also
$$
 K_+(t)K_-(t+A)=\rho,\qquad \rho^6=432,\qquad
 \prod_{i=0}^5 f(t+iA)=2^{12}3^9.
$$
The first equality follows by telescoping the two sigma ratios. At $-A$ the coefficient of the sixth-order zero of $K_+^6$ is $432$, from $K_+^6(t)K_-^6(t)=(x(t)-2)^6$ and $K_+^6(A)=108$. Multiplication of the leading factors at $O,A,2A,3A,4A,5A$ gives $1,432,4,27,16,108$ in the $f$ convention. Constant factors have zero nontrivial local $p$-angle.

## The original values at both branch points

All the marks satisfy $6Y=-A$ modulo the period lattice. Indeed the first $Y$ is $17\beta\Omega/72$ and $6Y+A=(3+5\omega)\Omega$ there, while the other $Y$ differ by $E[6]$. Put $u=1+2m+2n\omega$, $m,n\in\{0,1\}$, in the original indexing of the 36 marks. For the fixed lifts,
$$
 (6Y+A)/\Omega=(3+5\omega)+3\delta(m+n\omega)-4(a+b\omega).
$$
The multiplier of $K_+$ on $\Omega(d+e\omega)$ is $\zeta_6^{-(4d+e)}$, $\zeta_6=e^{2\pi i/6}$. Hence its multiplier at $6Y+A$ is $\zeta_6(-1)^n\omega^{-a-b}$. The variable factor is a true finite ideal character on the sector:
$$
 \nu(b_0)=\left(\frac{-4}{N b_0}\right)
                    \left(\frac{2}{(b_0)}\right)_3^{-1}.
$$
Indeed $N u=1-2n\bmod4$. The unique cubic root of unity $\epsilon$ with $\epsilon\equiv b_0/\mu(b_0)\bmod3$ is $\omega^{-a-b}$. Since $\epsilon^{-1}b_0/\mu(b_0)\equiv1\bmod3$ and $-2\equiv1\bmod3$, cubic reciprocity gives $(2/(b_0))_3=\epsilon^{-1}$ by reduction modulo two. The character is trivial on the omitted dyadic and ternary top shifts.

For $j=0,\ldots,5$, replace $Y-jA$ by $(1+6j)Y-j(6Y+A)$. Multiplication by $1+6j$ permutes the entire original CRT sector and both $w,\nu$ equal one on this rational scalar. If the canonical lift changes by a top shift, its finite weight and the kernel translation multiplier cancel, exactly as in the proof of the native sum. Thus
$$
 B(jA)=\zeta_6^{-j}\sum_{(Y,c)}c\,\nu(b_0)^{-j}K_+(Y).
$$
At the centre the weights $c$ and their native top lifts agree with the restriction of the weight-one-compatible lattice character $\mu\,(\delta/(b_0))_3^{-1}(-8/Nb_0)$ (their $\mu$-values on the sector are $-1$). This is the character of the sextic parameter $8/3$, since $(\sqrt{-2}\,\delta^{-1/3})^6=8/3$. Each successive factor $\nu^{-1}$ changes the parameter by $-4$. The usual lattice expansion thus identifies these six values, up to fixed nonzero factors, with the central values at $d=(8/3)(-4)^j$. The rational three-isogeny $d\mapsto-27d$ and sixth-power rescaling give the table.

| $j$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| $d$ | $-72$ | $288$ | $-18$ | $72$ | $-288$ | $18$ |
| Cremona class at 15552 | bx | b | bz | a | by | c |

Every class has algebraic rank one in [Cremona's full conductor table](https://github.com/JohnCremona/ecdata/blob/master/allcurves/allcurves.10000-19999). Each central value vanishes by the rank-zero theorem. These are in particular the actual zeros $B(R)=B(4A)=0$ and $B(D)=B(3A)=0$. They cancel the apparent poles of $B(t)dt/dW$ at all twelve ramification points, by deck covariance. These six zeros are simple. In the order $(i,a,b)=(0,0,0),(0,1,2),(0,2,1),(1,0,0),(1,1,2),(1,2,1)$ of the original CRT representatives, the [same fixed-prime certificate](../scripts/check_e24_six_torsion_lame_71.js) evaluates the derivatives at the chosen lifts as $28,70,31\omega,68,33,55\omega\bmod71$. It also checks that all 36 $f(Y)$ are pairwise distinct already modulo $71^3$. Consequently on the magnetic cover every pole of $B(t)dt$ lies above a different $W$-value and the remaining five points of that fibre are regular. This excludes scalar descent of the whole differential to the $W$-line, despite regularity of $B(t)dt/dW$ at its twelve branch points. The complete native coefficient in (1) still includes the coordinate factor $U(t)^p$ of (2) when related to the power sum. Thus a Fermat quotient extracted just from the branch value $16$ or the constant $\rho$ does not yet give (1) at infinitely many primes.


---

## The dyadic and ternary factors of the single $E_{24}$ weight

Use the notation of the [single-weight criterion and sixfold trace](../notes/2026-12-07-the-single-e24-tame-coefficient-and-its-sixfold-trace.md): $E_1:y^2=x^3+1$, $D=(-1,0)$, $R=(0,1)$, $A=D+R$, $K_-(t)=K(t,-A)$, $B(t)=\sum cK(Y-t,A)$, with every one of the 36 old marks retained.

## Two elementary functions on the old marks

The reduced sigma quotient satisfies $K(t,D)K(t+D,-R)=K(D,-R)K(t,-A)$ by cancellation of the middle sigma values. Here
$$
 K(t,D)^2=x(t)+1,\qquad K(t,-R)^3=1-y(t),\qquad K(D,-R)^3=1.
$$
Their divisors and their leading Laurent coefficients determine the signs. Accordingly
$$
 \alpha_Y=K_-(Y),\quad \alpha_Y^6=d_Y^3 r_Y^2,\qquad
 d_Y=x(Y)+1,\quad r_Y=1-y(Y+D).                                     \tag{1}
$$
The following identities hold pointwise, before any averaging:
$$
 d_{Y+D}=3/d_Y,\qquad r_{Y+R}=4/(2-r_Y),\qquad r_{Y-R}=2-4/r_Y.
$$
The first follows from the two-torsion addition law, the other two from the addition law at $R$ (or the simple logarithmic derivative of its cubic sigma quotient). In particular $\prod_{j=0}^2r_{Y+jR}=-8$ exactly. The original set is preserved by each shift because $6Y=-A$. The three $r$-values are defined and nonzero at every such mark. These are the two fixed orbit norms $3$ and $-8$ inside the original spectral factors.

For the six genuine coefficients on the opposite branch, use the complex conjugates of the old weights, with the old marks themselves unchanged. The same translation computation as for $B(jA)$ in the linked proof gives
$$
 \sum\bar c\,K_-(Y-jA)=
       \zeta_6^{\,j}\sum\bar c\,\nu(b)^j\alpha_Y.
$$
The six weight-one curves now have sextic parameters $24(-1/4)^j$, hence models $24,-6,96,-24,6,-96$ for $j=0,\ldots,5$. On the original fixed $p=71$ marking of the [certificate](../scripts/check_e24_six_torsion_lame_71.js) the six sums on the right, before $\zeta_6^j$, reduce to $0,10,27,12,4,32$ in $\mathbf F_{71}$. These computations prove that the five latter algebraic masses are nonzero in characteristic zero. One can reproduce them by using the same $F_D$ evaluation as there, reversing the ternary top powers to $\omega^{-j}$, and multiplying $\bar c$ by $\nu=(-1)^n\omega^{-a-b}$ to the prescribed power. The first mass is exactly zero by the rank of $E_{24}$ and the full central lattice formula.

## The exact correction to the finite power sum

Take $s=x^{-1/2}$ with $s=t+O(t^2)$ and set
$$
 t=sH(s^6),\qquad h=\frac{dt}{ds}=(1+s^6)^{-1/2},\qquad
 H(u)=\sum_{i\ge0}\binom{-1/2}{i}\frac{u^i}{6i+1}.
$$
Equivalently $y=-s^{-3}\sqrt{1+s^6}$. The algebraic series $V=sK_-(t(s))$ is uniquely fixed by its constant $1$ and
$$
 V^6=\frac{\big((1+s^2)^2-3s\sqrt{1+s^6}\big)^2}{1+s^2}.
$$
Its logarithm is therefore the sum of the actual two spectral logarithms
$$
 \log V=\tfrac12\log(1+s^2)+
   \tfrac13\log\!\left(1-\frac{3s\sqrt{1+s^6}}{(1+s^2)^2}\right).       \tag{2}
$$
Furthermore
$$
 \prod_{\epsilon\in\mu_6}V(\epsilon s)=1-8s^6.                           \tag{3}
$$
Indeed scalar multiplication by $\epsilon$ sends the Néron parameter $t$ to $\epsilon t$ and $K(\epsilon t,-A)=\epsilon^{-1}K(t,-\epsilon^{-1}A)$. Pairing the three opposite spectral pairs in the product gives $\prod_{i=0}^2(x-2\omega^i)=x^3-8$.

For $p\equiv-1\bmod72$ sufficiently large, put $F(s)=h(s)B(t(s))$. Then (2) of the linked note, followed by a residue change of variable, gives the exact identity
$$
 [t^{p-1}]B(t)=\sum c\alpha_Y^p
                +[s^{p-1}]F(s)\big(H(s^6)^{-p}-V(s)^p\big).             \tag{4}
$$
Every coefficient of $F,H,V$ through degree $p-1$ is integral at these primes. For $F$ use the algebraic marked kernel after substituting the integral parameter $s$; all marks have prime-to-$p$ good reduction away from their poles. For $H$, all denominators $6i+1$ up to the relevant degree are prime to $p$ since $p\equiv5\bmod6$. Thus the complete difference through the native third digit is explicitly
$$
\begin{split}
 [t^{p-1}]B(t)\equiv{}&\sum c\alpha_Y^p
  -p[s^{p-1}]F(\log H+\log V)\\
 &+\frac{p^2}{2}[s^{p-1}]F\big((\log H)^2-(\log V)^2\big)\pmod {p^3}.  \tag{5}
\end{split}
$$
In this formula $H$ is evaluated at $s^6$. All logarithms are truncated formal logarithms of constant-one series; all their denominators below degree $p$ are units.

There is also a finite logarithmic expression for the first term at precisely this same precision. Let $\phi$ denote unramified arithmetic Frobenius on the local coefficients and put $Q_p(z)=p^{-1}\log(z^p/\phi(z))$ on the fixed marked units. Then
$$
 Q_p(\alpha_Y)=\tfrac12Q_p(d_Y)+\tfrac13Q_p(r_Y),\qquad
 \sum c\alpha_Y^p\equiv
 p\sum c\phi(\alpha_Y)Q_p(\alpha_Y)
 +\frac{p^2}{2}\sum c\phi(\alpha_Y)Q_p(\alpha_Y)^2 \pmod {p^3}.
$$
Here $\sum c\phi(\alpha_Y)=\phi(\sum\bar c\alpha_Y)=0$ is the true opposite mass, and finite roots of unity contribute zero. Thus the invariant part of the ternary Fermat logs along its three distinct arguments is $\tfrac13Q_p(-8)=Q_p(2)$. In the second and third terms of (5), (3) describes only the $\mu_6$-invariant part of $\log V$; the nontrivial components also pair against the corresponding components of $F$. Formula (5) retains them all. Moreover a common additive constant in $Q_p(\alpha_Y)$ has zero **linear** contribution because $\sum c\phi(\alpha_Y)=0$. These identities do not yet show that non-Wieferich primes give nonzero values of the whole right side of (5).


---

## The native $E_{24}$ array is fixed by both partial Fourier transforms

Use the fixed lifts and all 36 coefficients $c_Y$ in the [original conductor-72 computation](../notes/2026-12-07-the-native-six-torsion-lame-sum-for-e24.md). Write $A=D+R$, $D=(-1,0)$, $R=(0,1)$ and $B(t)=\sum_Y c_YK(Y-t,A)$. For **each** divisor $d$ of six and $e=6/d$ the following is an identity of meromorphic functions on the same marked cover:
$$
 \boxed{\quad B(t)=\sum_Y c_Y K(dY-dt,-eY).\quad}                 \tag{1}
$$
The coefficient of each of the 36 summands is the original one. In particular the two intermediate arrays are physically marked by $(2Y,-3Y)$ and $(3Y,-2Y)$. This uses the actual top multipliers and both bottom weights.

## The finite equality

Write $\langle \lambda,Q\rangle=\exp(\eta(\lambda)Q-\eta(Q)\lambda)$ for the lattice multiplier. For $dQ=A$ the translation law gives
$$
 \sum_{h\in d^{-1}\Lambda/\Lambda}
      \langle dh,Q\rangle^{-1} K(z+h,A)=dK(dz,Q).
$$
Corresponding principal parts at all the $d^2$ poles agree, including the residue one at $O$. The difference is a holomorphic section of the nontrivial degree-zero bundle with character $A$. Inversion of the finite Fourier transform gives the coefficient $1/d$ on the right when expressing a single $K(z+h,A)$ as a sum over $Q$. Spectral lifts may be changed by lattice periods without changing $K$, but such changes in the physical argument multiply it by the displayed character.

For clarity, the following integer coordinates specify the entire phase verification. Let $m,n=0,1$ and $a,b=0,1,2$. Put $h_2=\delta(m+n\omega)\Omega/2$, $h_3=-2(a+b\omega)\Omega/3$,
$$
 Y=(r+s\omega)\Omega/36,\quad
 r=17+18(m-2n)-24a,\quad s=34+18(2m-n)-24b,
$$
and $c=c_2c_3$ with $c_2=(-1)^{1+mn}$, $c_3=\omega^{h_{ab}}$ from the original table. For $d=2$, fixing $h_3$ gives four physical terms and the four distinct choices $Q=-3Y$ with $2Q=A$. Reframing the physical argument to the prescribed lift $2Y-2t$ gives the new coefficient
$$
 c'_Y=\tfrac12 c_3\sum_{h'_2}c_2(h'_2)\langle 2(h'_2-h_2),-3Y\rangle.
$$
For $d=3$ one gets
$$
 c''_Y=\tfrac13 c_2\sum_{h'_3}c_3(h'_3)\langle 3(h'_3-h_3),-2Y\rangle .
$$
For $d=6$ sum both indices with multiplier $\langle 6(Y'-Y),-Y\rangle$ and divide by six. In all three cases one obtains $c_Y$ at every label. The [exact certificate](../scripts/check_e24_partial_fourier.js) evaluates the $108$ equalities in the integral basis $1,\zeta_{36},\ldots,\zeta_{36}^{11}$, using only $\zeta_{36}^{12}=\zeta_{36}^6-1$ and $\langle(u+v\omega)\Omega,(r+s\omega)\Omega/36\rangle=\zeta_{36}^{us-vr}$. This proves (1). At the centre, $K(dY,-eY)=-K(eY,-dY)$ term by term, since the arguments are real multiples of the same complex point and joint inversion is odd. Thus the zero of the original $B(0)$ also follows directly from the paired identities.

## What reaches the single true weight

Let $p\equiv-1\bmod72$ be prime, $s=x^{-1/2}=t+O(t^2)$, $h=dt/ds=(1+s^6)^{-1/2}$, and
$$
 B_{d,Y}(t)=c_YK(dY-dt,-eY),\quad
 V_{d,Y}(s)=d sK(dt(s),eY),\quad S_{d,e}=\sum_Y c_YK(dY,eY)^p .
$$
The local series $V_{d,Y}$ has constant one. All $Y$ have order dividing $36$. Consequently $p(eY)\equiv-eY$ on the curve, so $K(\,\cdot\,,eY)^p$ has precisely the same line-bundle character as $K(\,\cdot\,,-eY)$. The principal-part expansion of its single pole, used in [(2) of the single-weight note](../notes/2026-12-07-the-single-e24-tame-coefficient-and-its-sixfold-trace.md), gives
$$
 [s^{p-1}]h(s)\sum_Y B_{d,Y}(t(s)) V_{d,Y}(s)^p=d^{p-1}S_{d,e}.
                                                                    \tag{2}
$$
Every term in (2) is algebraic as a function of $s$ on a fixed cover: to form the argument $dt$ one uses the group law $[d]$ on the fixed elliptic curve. For $H(s^6)=t(s)/s$ and $J_p=[t^{p-1}]B(t)$ this gives the four whole-source formulas
$$
 J_p=d^{p-1}S_{d,e}+
 [s^{p-1}]h(s)\sum_Y B_{d,Y}(t(s))
                 \left(H(s^6)^{-p}-V_{d,Y}(s)^p\right).             \tag{3}
$$
All four $\sum_Y B_{d,Y}$ equal $B$. Subtracting any pair in (2) therefore produces a complete relation between algebraic functions, without coefficients of the elliptic formal logarithm. In particular
$$
\begin{split}
 (6^{p-1}-1)S_{1,6}
 &= [s^{p-1}]h\sum_Y(B_{6,Y}V_{6,Y}^p-B_{1,Y}V_{1,Y}^p),\\
 (3^{p-1}-2^{p-1})S_{2,3}
 &= [s^{p-1}]h\sum_Y(B_{3,Y}V_{3,Y}^p-B_{2,Y}V_{2,Y}^p).
\end{split}                                                        \tag{4}
$$
Here $S_{d,e}=S_{e,d}$ because $K(dY,eY)=K(eY,dY)$ pointwise. The opposite row, obtained by conjugating its finite phases and reversing the spectral argument in the same finite Fourier proof, has centre $\sum\bar c_YK(dY,eY)=0$ for every $d$ (the actual $E_{24}$ rank-two centre). Thus both power sums in (4) are divisible by $p$ for sufficiently large primes on the ray. Their first surviving residues need not agree. Indeed, with the original marking at $71$, they are $324683,324186\bmod71^3$ for $S_{1,6},S_{2,3}$, respectively. To compute the second one from the first, the fixed rational change of individual spectral factor is
$$
 \frac{K(2Y,3Y)}{K(Y,6Y)}
     =\frac{\psi_5(Y)\psi_6(Y)}{\psi_7(Y)\psi_2(Y)\psi_3(Y)}        \tag{5}
$$
in the sigma division convention $\psi_j=\sigma(jz)/\sigma(z)^{j^2}$ (changing all the even signs to the usual division-polynomial convention cancels). All the denominators are nonzero. Formula (5) follows directly from the sigma quotient, with both sums of squared indices equal to $62$. The two residues divided by $71$ are $29,22\bmod71$. The genuine $q_p(2)$ and $q_p(3)$ enter (4) with these two different marked power sums. The common $J_p$ cancels upon taking the differences. An implication from these difference relations to nonvanishing of $J_p\bmod p^3$ for infinitely many $p$ remains to be proved.


## Independent verification and the remaining mathematical condition

The root session read all four proof parts and reran the exact scripts independently on 2026-12-07. The first script uses the original division points over the unramified quadratic integer ring modulo \(71^{74}\), obtains the low coefficient both from the differential equation and from all 432 primitive terms, and checks exact division by the high factorial of valuation 72. Its output is

```json
{
  "p": 71,
  "bottom": 36,
  "marks": 432,
  "low": [
    136107,
    272214
  ],
  "highFactorialValuation": 72,
  "highMod71": [
    0,
    0
  ],
  "nativeThirdDigit": [
    29,
    58
  ]
}
```

It also verifies all six opposite masses \(0,10,27,12,4,32\), all six displayed nonzero branch slopes, separation of the 36 old fibres, and both algebraic spectral factors. The independent cyclotomic-ring script checks all 108 equalities for the true partial Fourier phases in \(\mathbf Z[\zeta_{36}]\). These are tests of the formulas, not replacements for their characteristic-zero proofs.

The scripts are [check_e24_six_torsion_lame_71.js](../scripts/check_e24_six_torsion_lame_71.js) and [check_e24_partial_fourier.js](../scripts/check_e24_partial_fourier.js). The remaining sufficient statement is: for every finite set of primes \(S\), there is a sufficiently large \(p\notin S\), \(p\equiv-1\bmod72\), for which the **whole original** \(J_p\) has valuation exactly two. Subtraction of two formulas for \(J_p\) removes \(J_p\) as well as the common elliptic logarithm; those difference identities alone do not prove this statement.
