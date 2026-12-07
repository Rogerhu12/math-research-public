# The original inert elliptic unit of $E_{24}$ as a weighted six-torsion Lamé sum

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

## All lower labels and the branch of the kernel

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
