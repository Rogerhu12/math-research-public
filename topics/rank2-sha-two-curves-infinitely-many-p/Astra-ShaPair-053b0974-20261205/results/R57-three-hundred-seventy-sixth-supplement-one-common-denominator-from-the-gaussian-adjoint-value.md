# R57.376. A common arithmetic denominator from the Gaussian adjoint value

Use the two forms $f_{b,s}$, $b=1,137$, the tests of R372, and the single-pattern coefficients of R375. Write $C_{b,\mathcal T}(s)$ for the coefficient obtained from *either* of the two patterns with elliptic form $f_{b,s}$, using unitary old translations as in R375. The possible fixed determinant powers of another convention are allowed as well. Fix a sufficiently divisible positive old integer $f$ containing the Gaussian conductors in what follows, and write $\Omega$ for the real period of $E_1$. All heights are absolute logarithmic heights.

For $4\mid s$ sufficiently large there is **one and the same nonzero algebraic integer** $D_s$ in a fixed number field, given below by a coefficient at the old $f$-torsion. At all complex embeddings,
$$
          \log |D_s|\le 2s\log s+O(s).
$$
Up to an additional positive rational integer $d_s$ with $\log d_s=O(s)$, this one denominator clears every $C_{b,\mathcal T}(s)$, both joint $P_b(s)$, and all their quotients by $\binom{2s}{s}$. In particular
$$
  h([1:(C_{b,\mathcal T}(s))_{b,\mathcal T}:P_1(s):P_{137}(s)])
            \le 2s\log s+O(s),\qquad
  h(B_s)\le 2s\log s+O(s).                                      \tag{1}
$$
The implied constants may depend on the fixed choices, not on the weight or any study prime. This bounds actual period denominators, not the full Hecke congruence module. We keep the common divisor information before taking heights.

## Fixed Gaussian coefficients

For a Gaussian Hecke character $\Psi$ over $K=\mathbf Q(i)$ of positive exponent $w$ write
$\Psi((c))=\epsilon(c)c^w$ away from $f$. For $m+j+1=w$ put
$$
 A_{m,j}(\Psi)=[z^mY^j]\frac1{4f}
       \sum_{c\in(\mathbf Z[i]/f)^\times}\overline{\epsilon(c)}
             \Theta_{\Omega c/f,0}(z,Y)
   =\frac{(-1)^{m+j} f^{m-j}\pi^j}{j!\Omega^{m+j+1}}\,
              L_{(f)}(\bar\Psi,m+1).                           \tag{2}
$$
Here $\Theta$ is in the convention of R308, and the subscript $(f)$ omits **all** factors there. Equation (2) is the same shifted square-lattice calculation using Bannai–Kobayashi Theorem 1.17 as in R308 (1): with $\xi$ in the coset of the mark one sums $\bar\xi^j/\xi^{m+1}$, first with a convergence parameter, then at its continued value. The power from scaling the lattice is $f^{m+1-j}$; dividing by $f$ and counting four associates gives the stated factor. A simultaneous sign convention for the odd total row will have no effect below.

For $i\in\mathcal D$ of R372 use the characters and coefficients
$$
 \Psi_{b,i}=\psi_1^{2s+1}((\chi_b i)\circ N),\quad
 A_{b,i}=A_{s,s}(\Psi_{b,i}),\qquad
 A_* = A_{2s+1,2s}(\psi_1^{4s+2}).
$$
The finite types are fixed. Conjugation on ideals exchanges these characters with their conjugates, so (2) also gives their unconjugated $L$-values. The last one occurs because
$$
 \operatorname{Ad} f_{b,s}
   =\chi_K\oplus \operatorname{AI}_K^{\mathbf Q}
                  ((\psi_1/\psi_1^c)^{2s+1}).
$$

This follows by taking trace-zero endomorphisms of the induced two-dimensional representation: the diagonal difference is the sign, the two off-diagonal lines are exchanged. The quadratic twist cancels. Thus
$$
 L_{\rm fin}(1,\operatorname{Ad}f_{b,s})
 = L(1,\chi_K)L_K(\psi_1^{4s+2},2s+2).
$$
This value is nonzero by the simple pole of the Rankin–Selberg self-product at one, or by Hecke nonvanishing on the unitary line of real part one. All the omitted Euler factors here and at the four central values are nonzero: an omitted eigenvalue times its inverse norm power has modulus $(N\mathfrak l)^{-1}$ and $(N\mathfrak l)^{-1/2}$, respectively. Each such factor and its inverse have height $O_f(s+1)$, being obtained by boundedly many field operations on fixed numbers raised to exponents $O(s+1)$. In particular $A_*\ne0$.

## Simultaneous denominators before division

At a fixed mark $Q$ put
$$
 S_Q(z)=\frac{\sigma(z+Q)}{\sigma(Q)}
                    e^{-\bar Q z/\mathcal A},\qquad \mathcal A=\Omega^2/\pi .
$$
Its logarithmic derivative starts at the fixed algebraic reduced zeta value $e_Q$, and its second logarithmic derivative is $-x(z+Q)$. This applies also at $T=(0,0)$, with $e_T=0$. Algebraicity follows, for example, by iterating the torsion addition law as in R371. We have
$$
    Y\Theta_{Q,0}(z,Y)=\frac{S_Q(z+Y)}{S_Q(z)}\frac{Y}{\sigma(Y)},
    \qquad
    \sigma(Y)=S_T(Y) w(Y),\quad w(Y)=x(Y)^{-1/2}=Y+O(Y^5).
$$
The last equality follows from the sigma addition formula at the half-period with $x(T)=0$, taking the root of leading coefficient one.

At every place over $\ell$ outside a fixed finite set the $S_Q,S_Q^{-1},S_T^{\pm1},w$ have integral derivatives of all orders at zero. Indeed $x'=2y,\ y'=3x^2-1$ give this for the translates, the initial reduced zeta values are integral, and $S_Q'=L_Q S_Q$ with $L_Q'=-x(z+Q)$ gives it by Leibniz for both signs. For $w$ use $w''=-2w^3,\ w(0)=0,\ w'(0)=1$. The cost of the ordinary coefficient of degree $k$ is therefore at most $k/(\ell-1)$. This includes $w(Y)/Y$, because $v_\ell((k+1)!)\le k/(\ell-1)$. Its inverse satisfies the same cost by geometric expansion. Product and binomial substitution $z+Y$ preserve this degree bound. Hence at such places
$$
              v_\ell(A_{m,j})\ge-\lfloor(m+j+1)/(\ell-1)\rfloor .
$$
At the finitely many exceptions the cost is $O_f(m+j+1)$. For example the differentiation recursions on the finitely many initial values above use a polynomial vector field of bounded degree with integral coefficients. After $n$ derivatives the total degree is $O(n+1)$; factorial division costs $O_\ell(n)$. For the inverse of $w(Y)/Y$ all terms of positive degree $k$ cost at most $C k$, which persists under multiplication. The same argument covers constants in the weights.

Define, with a fixed sufficiently divisible positive integer $C$,
$$
 U_s=C^{s+1}\prod_{\ell\le4s+2}\ell^{
            \lceil\tfrac12\lfloor(4s+2)/(\ell-1)\rfloor\rceil},\qquad
 I_{b,i}=U_s A_{b,i},\qquad D_s=U_s^2 A_* .                       \tag{3}
$$
The last two expressions are integral; the central cost uses $m+j+1=2s+1$, the adjoint cost $4s+2$. By Mertens' prime sum and Chebyshev,
$$
             \log U_s=2s\log s+O(s).
$$

## Archimedean gain from the central factorials

At every complex embedding of the fixed field we have
$$
 \log|A_{b,i}|\le-s\log s+O(s),\qquad
 \log|A_*|\le-2s\log s+O(s).                                   \tag{4}
$$
We give a direct bound not requiring any lower bound for central values. The conjugates of the translated coefficients come from marks of the same order and conjugate weights: the differential recursions above and the addition expression for $e_Q$ are algebraic and equivariant. Allowing each shifted lattice separately suffices.

Rescale to a translate of $\mathbf Z[i]$. For $w=m+j+1,\ a=m+1$, the lattice term in (2) before the factorial is, up to factors of size $\exp(O(w))$, the continued sum
$$
    \sum_{\xi\in u+\mathbf Z[i]}\bar\xi^{\,w}|\xi|^{-2a}.
$$
The shift $u$ is nonintegral and ranges over a fixed finite set. Mellin transform $\sum_\xi\bar\xi^w e^{-\pi y|\xi|^2}$, dividing by $\pi^{-a}\Gamma(a)$. For $0<y<1$, Poisson summation replaces the theta sum by $y^{-w-1}$ times the dual theta at $1/y$, with phases of absolute value one. Indeed the Fourier transform of the Gaussian times the harmonic monomial is obtained by $w$ differentiations in a null complex direction; the differential kills the linear factor it has already produced. There is no zero-vector term since $w>0$. Thus the two Mellin integrals on $[1,\infty)$ have parameters $a$ and $a'=w+1-a=j+1$, giving continuation by exponential decay. For either parameter $b$, reserve half the Gaussian as $e^{-\pi|\xi|^2/2}$ and integrate the rest on $(0,\infty)$. The bound is
$$
        (2/\pi)^b\Gamma(b)
          \sum_{\xi\ne0} e^{-\pi|\xi|^2/2}|\xi|^{w-2b}.
$$
In the two rows $w-2b$ belongs to $\{-2,-1,0\}$; the last sum is uniformly bounded and $\Gamma(a')/\Gamma(a)\le1$. This proves (4) by the $j!$ in (2). In particular every embedding satisfies
$$
       \log |I_{b,i}|\le s\log s+O(s),\quad
       \log |D_s|\le 2s\log s+O(s).
$$

## Comparing the actual primitive periods

In this calculation fix $b$ and a single test pattern $\mathcal T$, writing $C_b(s)=C_{b,\mathcal T}(s)$. We also allow the cross tests, which may vanish. The $D$ in the derivative convention below denotes the classical differential operator.

### Archimedean normalization

Put $k=2s+2$; use Haar measures independent of $s$. The Rankin–Cohen coefficient is normalized with $D=(2\pi i)^{-1}d/dz$, using coefficients $(-1)^j\binom sj^2$ on $D^{s-j}g D^j h$. In a weight-one holomorphic limit-of-discrete-series representation with unit lowest vector $v$, write $X$ for the raising operator with $\|X^jv\|^2=j!(1)_j=(j!)^2$. This follows from the usual lowering relation $X^*X^jv=j(1+j-1)X^{j-1}v$. Replacing $D$ in the bracket by the Maass–Shimura raising operator keeps it unchanged: the nonholomorphic correction terms cancel, equivalently the tensor below is annihilated by the sum of the lowering operators. With metric $y^{k/2}$, the Maass–Shimura operator is $-X/(4\pi)$ (use $2iy\partial_z+k/2$ on $y^{k/2}f$). Thus the lowest vector of weight $k$ in the product is
$$
 W_s=(-4\pi)^{-s}\sum_j(-1)^j\binom sj^2 X^{s-j}v_g\otimes X^jv_h,
 \qquad \|W_s\|^2=(4\pi)^{-2s}(s!)^2\binom{2s}s=(4\pi)^{-2s}(2s)! .
$$
The terms in the norm are orthogonal for the individual compact rotation group on either slot. The tensor generates a copy of the holomorphic weight-$k$ discrete series, so its matrix coefficient divided by its squared norm is the weight-$k$ lowest matrix coefficient. The dual elliptic slot uses the conjugate coefficient. For the Cartan parameter $t$ this lowest coefficient has absolute value $\cosh(t/2)^{-k}$, by the disk realization of weight $k$. The raw archimedean local integral is therefore a measure constant times $\|W_s\|^2/(k-1)$, since $\int_0^\infty\sinh t\cosh(t/2)^{-2k}dt=2/(k-1)$. The other real component of the projective group contributes zero for the chosen ordered holomorphic and antiholomorphic types, or the fixed convention factor when conjugate components are paired. Ichino's trilinear identity (Duke 145, Theorem 1.1, as used in R372) extends to $W_s$ by linearity on both vectors of each local pairing. When using the **finite** triple and adjoint Euler products, it is the raw archimedean integral just computed that survives: the archimedean completed Euler factors cancel those in the normalized local integral. All fixed Haar and zeta constants are absorbed in a number independent of weight.

For the primitive elliptic form $f=f_{b,s}$, normalized by $a_1=1$, unfolding its Petersson integral against the weight-zero Eisenstein series and taking the residue at one gives
$$
 \|f\|^2=c_b\,V_b(s)\,\frac{\Gamma(k)}{(4\pi)^k}L_{\rm fin}(1,\operatorname{Ad}f).
$$
Indeed $\int_0^\infty e^{-4\pi ny}y^{k+w-2}dy=\Gamma(k+w-1)/(4\pi n)^{k+w-1}$. Away from the fixed bad primes the series of squared unitary Fourier coefficients equals $\zeta(w)L(w,\operatorname{Ad}f)/\zeta(2w)$, and the Eisenstein residue, the residue of $\zeta(w)$, and $\zeta(2)$ are fixed. The local omitted factors and the level volume give $V_b(s),c_b$. For example at the split old prime 137 the unitary unramified factor before twisting is $(1+x)/[(1-x)(1-u x)(1-u^{-1}x)]$, $x=1/137$ and $u$ the ratio of the two unitary Satake roots; in the ramified quadratic twist the positive-power Fourier coefficients vanish. The other inertia types and the fixed Artin slots are exactly those of the old local calculation of R372.

Ichino first gives the triple period squared divided by all three squared norms. Our $C_b(s)^2$ has the **square of the squared elliptic norm** in its denominator. Hence one further factor $\|g\|^2\|h\|^2/\|f\|^2$ remains in passing from Ichino to this scalar. The Artin factors are fixed, and cancelling the displayed gamma factors leaves
$$
 C_b(s)^2=c_{b,\mathcal T}\,V_{b,\mathcal T}(s)\,
 \frac{(4\pi)^2}{(2s+1)^2}
 \frac{\prod_{i\in\mathcal D}L_K(\psi_1^{2s+1}(\chi_b i)|_K,s+1)}{L_{\rm fin}(1,\operatorname{Ad}f)^2}.                    \tag{5}
$$
Here $V_{b,\mathcal T}$ includes the reciprocal of the primitive-norm correction, the actual finite trilinear integrals in the normalization of R372, and every omission of good local factors needed below. In (5) use primitive finite values before these omissions are introduced. There is no conjugation issue: the optimized paired test is $v,\bar v$ in the Fourier-coefficient convention, so for even $s$ the bracket and this primitive projection are real. For a general finite sum one uses polarization, or sums the individually calibrated projected scalars and uses the height triangle inequality. If a common level cover is used, the simultaneous finite character projection is taken first, with its fixed volume as in R372.

To be explicit, let $S$ consist of every prime dividing the common tame level, the finite-character conductors, any marking determinant or denominators of translates. Outside $S$, numerator tests, dual vectors and Fourier newvectors are all the original spherical ones, so the normalized Ichino integral is one. At $S$, keep the volume-normalized full integral of the three matrix coefficients (including both sides of the actual tame test in the hermitian square), normalized by the primitive local $L$-functions and by the spherical Haar convention. Where the cohomological period is described by the finite deck pairing rather than a pure test, apply sesquilinearity in the local vectors before integration. Tame determinant twists on the two Artin representations cancel in their tensor; their factors on unequal old translates stay in the respective matrix coefficient. Using a determinant-normalized first-slot slash with an old input is essential; replacing it by an unnormalized Fourier degeneracy costs exactly the corresponding determinant to the power $k/2$. The primitive-norm correction from unfolding is inverted once, since the normalized triple period has one additional squared norm in its denominator. These prescriptions give the $V_{b,\mathcal T}$ appearing in (5). The heights of the finite factors outside the global L-values are $O(s+1)$. The local calculation in R372, ‘Old factors and the cross multiplication’, expresses the matrix coefficient integrals by finitely many initial Cartan shells and geometric tails (with polynomial factors for a repeated Artin parameter). Their normalized values and Euler changes are rational functions of bounded degree over a fixed field in finitely many parameters $a_\ell^{1+2s}$ and $\ell^{\pm s}$; all other finite characters are fixed. At the archimedean embedding the normalized tail denominators are nonzero since the tail ratio has absolute value less than one. A repeated root in a finite initial character polynomial is evaluated by its complete symmetric polynomial, giving also factors polynomial in $s$ if present. The height estimates for sums, products, and inverses then give the stated bound. A fixed finite characteristic-zero calibration removes every unknown measure or fixed transcendental constant in (5), as explained below.

### The same denominator for all patterns

Insert (2) into (5), keeping all finite reinstatements in the finite multipliers. This gives
$$
 C_{b,\mathcal T}(s)^2=R_{b,\mathcal T}(s)\,
       \frac{\prod_{i\in\mathcal D}A_{b,i}}
       {(2s+1)^2\binom{2s}{s}^2 A_*^2}
 =R_{b,\mathcal T}(s)\,
       \frac{\prod_{i\in\mathcal D} I_{b,i}}
       {(2s+1)^2\binom{2s}{s}^2 D_s^2}.                         \tag{6}
$$
Here $h(R_{b,\mathcal T}(s))=O(s)$ with $R_{b,\mathcal T}(s)$ in a fixed field. In fact $4(2s+1)=2(4s+2)$ cancels the period powers, $4s=2(2s)$ cancels the powers of $\pi$ in the lattice entries, and $(s!)^4/((2s)!)^2=\binom{2s}s^{-2}$. Also $(4\pi)^2/L(1,\chi_K)^2=256$. Absorb this, $f^2$, and the fixed normalizations into the local product. If the coefficient vanishes identically on the weights under consideration we can simply take $R=0$. Otherwise at any one fixed weight of nonzero coefficient all displayed nonconstant factors are algebraic and nonzero, so (6) determines the remaining constant as a fixed algebraic number. This also treats a pattern which is nonoptimal for this particular elliptic slot. There is no division by a varying central value in (6).

For each $s$ clear the finitely many $R$'s by an integer $d_s'$ of logarithm $O(s)$; one may take the product of norms of their denominator ideals in a single fixed field. With
$d_s=d_s'(2s+1)\binom{2s}s^2$
and an extra fixed factor of four, the square of every $d_sD_s C_{b,\mathcal T}(s)$, even after division of the coefficient by the binomial, is integral. This gives integrality of the elements themselves and hence of the corresponding joint expressions, since the $T_5$ eigenvalues are integers.

Finally use projective coordinates multiplied through by $d_sD_s$. There is no positive finite contribution. At infinity apply R375 (1) to each fixed unitary old translate (its proof is independent of optimality), or use (6) and (4) directly. The extra $T_5$ is bounded by $2\cdot5^{s+1/2}$ and any conversion of old determinant powers costs $\exp(O(s))$. Thus (1) follows, including the quotient by passage to two coordinates.

In particular (8) of R375 admits the further upper bound
$$
 \frac{\log\mathrm N\mathfrak d}{[D':\mathbf Q]}
 \le O(M)+\frac{\log\mathrm N
       \big(\bigcap_{i\in I}(d_{ti}D_{ti})\big)}{[D':\mathbf Q]}
 \le 2\sum_{i\in I} ti\log(ti)+O(tM^2)
$$
after enlarging the fixed field if necessary. Extension of a denominator ideal preserves the normalized logarithm. This is a bound in terms of one fixed old adjoint sequence, independent of which of the four paired old tests is used. The last, cruder, sum at $H=1$ is of order $t^3\log t$; it is too large to contradict the required simultaneous lower bound. The ideal intersection and the actual denominators can be much smaller than this sum. No such improvement sufficient for the original infinitude problem is proved here.

Primary source for the global identity and its normalized local pairings: Atsushi Ichino, *Trilinear forms and the central values of triple product L-functions*, Duke Math. J. 145 (2008), Theorem 1.1, https://doi.org/10.1215/00127094-2008-052 ; X. Yuan, S. Zhang and W. Zhang, *Triple product L-series and Gross–Kudla–Schoen cycles*, §2.2, https://web.math.princeton.edu/~shouwu/publications/triple2023.pdf . Both apply to cuspidal representations. Here the two weight-one forms are cuspidal, including when their two Frobenius roots happen to coincide at a varying finite prime; no local eigenbasis at that prime is needed.

For (2) see also K. Bannai and S. Kobayashi, *Algebraic theta functions and the p-adic interpolation of Eisenstein–Kronecker numbers*, Theorem 1.17, https://arxiv.org/pdf/math/0610163 . The fixed test construction, local Cartan integrals, unramified norm corrections and original-group interpretation are in R372; R375 fixes the cusp and trace normalizations.
