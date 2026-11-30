# R1082：原proper Jacobian在指定伴随素位的完整八维块

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

直接在原proper J_0(Np²)的整群上同调上证明：指定残余块恰为三个旧E137拷贝和一个指定新CM伴随。整权格、完整det作用、p-level Steinberg排除及全部有限GL2因子在同一证明中核算；这仍不界定任何实际Heegner点的整指数。

Let $f$ be the normalized form of $E_{137}$, put $N=32\cdot137^2$, and let $p$ be a sufficiently large prime inert in $\mathbf Q(i)$. Write $\mathfrak m$ for the system of good Hecke eigenvalues of $E[p]$, using all $T_\ell$ with $\ell\nmid Np$. The canonical companion $g_p=\theta(\psi\eta_p)$ has trivial nebentypus, exact level $Np^2$, and the same residual representation as $f$ at the coefficient place defined by $\eta_p=[\bar\psi_p/\psi_p\bmod p]$. That completion is $\mathbf Q_p$, since the coefficient field is contained in $\mathbf Q(\zeta_{p+1})^+$ and $p$ acts there as the identity.

Over $\overline{\mathbf Q}_p$, the entire $\mathfrak m$-part of the weight-two cuspidal cohomology at level $\Gamma_0(Np^2)$ consists of three old copies of $f$ and the one copy of $g_p$ at this place. Each copy contributes two dimensions in $H^1$. The assertion is independent of central-value nonvanishing.

## Integral cohomology with full determinant action

Let $G=\mathrm{GL}_2(\mathbf F_p)$, let $D$ and $B$ be the diagonal torus and the upper triangular Borel, and put $\Gamma=\Gamma_0(N)/\{\pm1\}$. For a coefficient module with trivial action of $-1$ use $\mathcal H(V)=H^1(\Gamma,V)_{\mathfrak m}$. Use classical good Hecke operators, with full determinant on coefficients. In the polynomial convention tensoring by $\det^a$ multiplies $T_\ell$ by $\ell^a$: each representative in the good double coset has determinant $\ell$. This is the symmetric-power normalization in Ash--Stevens, *Modular forms in characteristic l and special values of their L-functions*, §2. The finite types below have trivial center and are self-dual in the Grothendieck group. One can take coefficients over a splitting extension of $\mathbf Z_p$ and compute all dimensions over its residue or fraction field.

The group $\Gamma$ is torsion-free since $4\mid N$ excludes order-two elliptic points and $2\mid N$ excludes order-three elliptic points. Its quotient surface is noncompact, so $\Gamma$ is free of finite rank and has cohomological dimension one. For finite $G$-coefficients, $H^0$ consists of $\mathrm{SL}_2(\mathbf F_p)$ invariants, by surjectivity of the reduction of $\Gamma_0(N)$. On these invariants $G$ acts through determinant and $T_\ell$ is $\ell+1$ times the determinant action at $\ell$. All such eigensystems are Eisenstein. Since $E[p]$ is absolutely irreducible, $H^0_{\mathfrak m}=0$. The long exact sequence proves both of the following.

* The functor $\mathcal H$ is exact on residue-field coefficients.
* For any stable free lattice $V$ in a finite type, $\mathcal H(V)$ is torsion-free and commutes with reduction. Possible uniformizer torsion comes from $H^0(V\bmod\varpi)_{\mathfrak m}$, and there is no $H^2$. This also applies to algebraic polynomial lattices with the stated finite reduction.

After inverting $p$, the localized cohomology of finite types is cuspidal. At finite principal level the boundary systems have the two parabolic diagonal characters as their good Satake parameters, including the usual cyclotomic factor. Equivalently they are the Eisenstein summands of classical Eichler--Shimura. Their traces remain reducible upon reduction. In particular localization of open-curve $H^1$ in characteristic zero computes the actual localized proper Jacobian.

## The residual weights

Write $F(a,b)=\det^a\operatorname{Sym}^{b}\overline{\mathbf F}_p^2$, with $0\le a\le p-2$ and $0\le b\le p-1$, and allow the determinant exponent modulo $p-1$. If $\mathcal H(F(a,b))\ne0$, lift the coefficient module on $\Gamma$ to the polynomial lattice $\det^a\operatorname{Sym}^b\mathcal O^2$. Its localized characteristic-zero cohomology is nonzero by integral reduction. Eichler--Shimura therefore gives a weight-$b+2$ cusp eigensystem, of prime-to-$p$ level, whose residual representation twisted by the $a$th cyclotomic power is $E[p]$. The lifted representation at $p$ is crystalline with Hodge--Tate weights $\{a,a+b+1\}$, in the convention that the cyclotomic character has weight one. Its absolutely irreducible residual representation is $E[p]$, with tame inertia $\omega_2,\omega_2^p$. Apply the purely local equality $W_{\rm cris}=W_{\rm explicit}$ for semisimple residual representations in Gee--Liu--Savitt, Theorem 4.1.6, together with Definitions 4.1.3--4.1.4. Their highest-weight pair is $(a+b,a)$; here $e=f=1$, so the auxiliary integer in the explicit recipe is zero and its two balanced choices interchange the two embeddings of $\mathbf F_{p^2}$. The recipe gives
$$
 a(p+1)+b+1\equiv 1\ \text{or}\ p\pmod {p^2-1}.
$$
The exponent lies between $1$ and $p^2-2$, giving only $\mathbf1=F(0,0)$ and $\mathrm{St}=F(0,p-1)$. Only this local theorem is needed; no global Taylor--Wiles hypothesis or change to a quaternionic coefficient lattice enters the argument. The weights that occur in the permutation module below have trivial central character, so in particular their polynomial lifts have trivial action of -1, as required by the definition of Gamma.

The spherical space has $\dim\mathcal H(\mathbf1)=2$ for all sufficiently large $p$. At fixed level $N$, $f$ has exact conductor and each of the finitely many other eigensystems differs from it in a fixed good Hecke eigenvalue. Exclude primes dividing these fixed nonzero differences or equal to the separating primes. For the Steinberg weight use the true permutation representation on $G/B$. It splits integrally as the constants and augmentation space since $p+1$ is a unit; the augmentation reduces to $\mathrm{St}$. Shapiro gives the cohomology of $\Gamma_0(Np)$. Here $f$ occurs twice. Any weight-two form new at $p$ at this level has a Steinberg local twist and $U_p=\pm1$. The associated $p$-adic representation is reducible locally: in its semistable module the Frobenius slopes are $0,1$, and $\ker N$ has slope zero and Hodge number zero by weak admissibility. It gives a weakly admissible line; its saturated intersection with a stable lattice gives a residual line. Thus no such form has the required system. The dimension for $G/B$ is four and $\dim\mathcal H(\mathrm{St})=2$.

## The complete split-Cartan permutation module

Conjugating $K_0(p^2)$ by $\operatorname{diag}(p,1)$ makes both off-diagonal entries multiples of $p$, giving the full inverse image of $D$. At the tame primes the conjugating matrix preserves the original level. This is the middle-curve description of a cyclic two-step isogeny by its ordered pair of distinct lines. Shapiro identifies the full good-Hecke module of level $Np^2$ with $\mathcal H(\Pi)$ for $\Pi=\mathcal O[G/D]$. The geometric group $\mathrm{SL}_2(\mathbf F_p)$ is transitive on $G/D$ because $\det D=\mathbf F_p^\times$; the good double cosets still act through their true determinants.

We compute the two surviving composition multiplicities of $\bar\Pi$. All ordinary constituents have trivial center. Its only one-dimensional constituent is the trivial character, occurring once. Steinberg occurs twice, since $D$ has three orbits on $\mathbf P^1$ and one subtracts the constants. Its quadratic determinant twist has simple reduction $\det^{(p-1)/2}\mathrm{St}$, a different weight. Each regular principal type induced from $\omega^k,\omega^{-k}$, $1\le k<(p-1)/2$ with $\omega$ the finite Teichmüller character, has reduction
$$
             F(-k,2k)+F(k,p-1-2k).
$$
Neither is a surviving weight.

The regular cuspidal types of trivial central character are parametrized by $\omega_2^{(p-1)k}$ up to conjugation, $1\le k\le (p-1)/2$. Each has multiplicity one in $\Pi$: on $D$ its character is zero off the center and $p-1$ on the center. Its two composition factors are
$$
              F(k,p-1-2k)+F(1-k,2k-2).
$$
For a direct check, at a regular split element with eigenvalues $x,y$ write $r=y/x$. The cuspidal pair sums the powers of $r$ with exponents $1-k,\ldots,p-1-k$, giving zero. At a nonsplit element put $y=x^p$. The two exponent lists become $1-k,\ldots,k-1$ and $k+1,\ldots,p-k$, omitting exactly $k,-k$ modulo $p+1$ and giving $-r^k-r^{-k}$. On scalars the dimensions sum to $p-1$. For the principal pair the split exponents overlap at their endpoints to give $r^k+r^{-k}$; at nonsplit elements they cover one complete cycle and sum to zero. On scalars their dimensions sum to $p+1$. These are the ordinary characters on all $p$-regular elements. Each displayed $F$ is simple, proving the assertions by Brauer characters. The ordinary character table here is the degree-two case of Green, *The characters of the finite general linear groups*, Trans. AMS 80 (1955), 402--447.

Exactly the cuspidal type with $k=1$ contributes one additional $\mathbf1$. None contributes a Steinberg weight. Ordinary character decomposition is used only in the Grothendieck group under reduction; no projector for an individual finite type is divided by a power of $p$. We have proved
$$
 [\bar\Pi:\mathbf1]=2,\qquad [\bar\Pi:\mathrm{St}]=2,\qquad
 \dim\mathcal H(\bar\Pi)=2\cdot2+2\cdot2=8.
$$
Integral base change gives the same dimension in characteristic zero. The three degeneracy copies of $f$ contribute six dimensions, and the normalized newform $g_p$ at its distinguished place contributes two further dimensions. They exhaust the eight dimensions. In particular the rational $p$-adic orthogonal complement of the old part in this localization is precisely the distinguished factor of $A_{g_p}$. The integral old--new intersection uses the actual degeneracy pairing. Primitivity of a particular Heegner divisor is a further arithmetic question.

Primary sources: [Ash--Stevens, §2](https://math.bu.edu/people/ghs/papers/Mod_fms_char_ell.pdf), [Gee--Liu--Savitt, Definitions 4.1.3--4.1.4 and Theorem 4.1.6](https://arxiv.org/pdf/1309.0527), [Green](https://doi.org/10.1090/S0002-9947-1955-0072878-2).


For the determinant convention, Ash--Stevens use a right coefficient action P|sigma=P((X,Y)sigma^{-1}) and the good coset sigma_l=diag(l,1)^{-1. Their determinant twist is det(sigma^{-1})^a and multiplies T_l by l^a (printed pp.853--854 and 858--859). Equivalently one can label the coefficient matrix by sigma^{-1}, of determinant l, as above. Thus the exponent a(p+1)+b+1 keeps the full determinant action and is not inferred only from an SL_2 character. The elementary character calculation uses all scalar, regular split, and regular nonsplit p-regular classes; no finite-type projector of p-divisible denominator is used.
