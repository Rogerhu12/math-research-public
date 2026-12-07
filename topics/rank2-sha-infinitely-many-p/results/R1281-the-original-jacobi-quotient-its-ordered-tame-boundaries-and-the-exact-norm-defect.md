# R1281. The original Jacobi quotient, its ordered tame boundaries and its exact norm defect

**Theorem.** On the same maximal-order elliptic curve that carries the complete old elliptic unit, the normalized quotient of the two Jacobi sections has an explicit third-kind primitive. The two entries of its Milnor symbol have known tame symbols at every point. Each of the $4{,}646{,}400$ primitive old values of the normalized squared quotient is outside $\mathbf Q^{\rm ab}$, and its two marked translates of norm $557$ have nontorsion multiplicative quotient. The translated Weil reciprocity identity retains exactly $-8$ times the original signed divisor as its torsion part. For every sufficiently large inert $p$, the vertical valuation of the resulting rational norm defect on the good special fiber is exactly the minimum of the valuations of the fixed nontorsion elliptic logarithms in its divisor. At the origin the defect has value one.

Fix the two original twists and the degree-124 polynomials $Q,P$ from [R1276](R1276-the-reciprocal-original-jacobi-sections-and-all-their-nontorsion-zeros.md). We use the physical elliptic parameter of the full $2024\sqrt{-7}$ marking and the physical elliptic parameter in each of the two unary Jacobi sections. The deformation parameter in [R1277](R1277-the-honda-corank-rows-as-complete-systems-of-coleman-logarithmic-moments.md) is a separate variable.

## A marked isogeny and two complete functions on the same elliptic curve

The double cover on which $B^2=s$ has a single-valued square root is the original maximal-order curve
$$
 E_1:\quad y^2=x(x^2+21x+112),\qquad W=(0,0).
$$
Indeed the degree-two Vélu quotient by $W$ has $s=(y/x)^2$, $Y=y(x^2-112)/x^2$ and $Y^2=s(s^2-42s-7)$, with $ds/(2Y)=dx/(2y)=\omega$. In the additive parameter $X$ for $\omega$ we have $x=X^{-2}+\cdots$, $y=-X^{-3}+\cdots$, so $B=-y/x$ has the sign imposed in the original Jacobi calculation. In lattice terms the cover replaces $\mathbf Z+\tau_1\mathbf Z$ by $\mathbf Z+2\tau_1\mathbf Z$, the prequotient maximal-order lattice. The normalized quotient of the two actual sections is
$$
 R=BQ(s)/P(s),\qquad E(X)=(3E_2/O_3)R(X)O(X).
$$
In particular $R$ is rational over $\mathbf Q$. Writing $z=1/B$, the physical source coordinate $t_1=2y/(x^2-112)$ on this same curve satisfies
$$
 t_1=-2z h(z^2),\qquad h(u)=(1-42u-7u^2)^{-1/2},\qquad
 \frac{dt_1}{\sqrt{1+21t_1^2+112t_1^4}}=-2h(z^2)\,dz .
$$
For the first identity use $x+112/x=z^{-2}-21$ and $x-112/x\sim z^{-2}$. For the second, put $u=z^2$, $G=1-42u-7u^2$ and use $G^2+84uG+1792u^2=(1+7u^2)^2$. The square roots have constant term one. On the twist by $D=506$ or $-506$, the map $(x,y)\mapsto(Dx,D^{3/2}y)$ gives $t_D=t_1/\sqrt D$. Thus these substitutions apply to the complete original $\phi_\pm(t_D)$ with their full finite divisors. No marks have been removed.

Let $S$ be either of the two points of $E_1[2]\setminus\{O,W\}$. They map to $U=(0,0)$ on the quotient. The reciprocal identity of R1276 yields
$$
 R(T+W)=-R(T),\qquad R(-T)=-R(T),\qquad
 R(T+S)R(T)=c_S,\qquad
 c_S=\pm\delta Q(0)^2/(-7)^{124},\quad\delta^2=-7.
$$
Indeed $B(T+S)B(T)$ is one of the two roots of $-7$ and $Q(-7/s)/P(-7/s)=Q(0)^2P(s)/((-7)^{124}Q(s))$. Set $r=R^2/c_S$. This normalized rational function belongs to $K(x)$ for $K=\mathbf Q(\delta)$ and changes to $1/r$ under either choice of $S$. It is invariant under $W$ and inversion. The physical $\Phi_\pm$ are invariant under $W$, become their reciprocals under $S$ and inversion, and exchange signs under the separate marked translation by an order-four point $R_4$ with $2R_4=W$. These are the actions proved on their complete divisors in the [original construction](../notes/2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md). In particular $d\log r$ and $d\log\Phi_\pm$ have the same $W,S$ characters.

## Integration of the full Jacobi quotient on the original curve

The poles of $R$ are all simple, by R1276. They are the two lifts of the origin of the quotient and the two lifts of each of the 248 additional negative zeros. At each orbit $\{T,T+W\}$ choose one representative and let $c_T=\operatorname{res}_T R\omega$. Put $f_T(A)=1/x(A-T)$ on $E_1$. Its divisor is $2[T]-2[T+W]$. Since $x(A+W)=112/x(A)$, its logarithmic derivative is anti-invariant under $W$. Opposite residues of $R\omega$ at $T,T+W$ then give the *complete equality*
$$
 R\omega=\frac12\sum_T c_T\,d\log f_T .
$$
Both sides have precisely the same principal parts. Their difference is a holomorphic differential, and translation by $W$ acts on all holomorphic differentials as the identity. This rules out a remaining holomorphic summand. The coefficients and the marked functions live in one fixed finite extension. At any two regular algebraic points $A_0,A_1$ the Coleman integral is consequently $\tfrac12\sum c_T\log_p(f_T(A_1)/f_T(A_0))$, with the same chosen logarithm on both sides. At poles the same equality uses the constant term in a specified tangent coordinate. At every large residue characteristic, absolute Cartier sends this differential to $\tfrac12\sum c_T^{1/p}d\log f_T$. Thus the Cartier image stays nonzero, as the calculation of any individual nonzero residue also shows.

## The symbol at every old and new mark

Transport $\Phi_\pm$ to $E_1$ on a common fixed number field. In its function field take $B_\pm=\{\Phi_\pm,r\}$. This lies in the Milnor $K_2$ of the function field. At a primitive old mark $P_v$, its tame symbol is $r(P_v)^{-\chi_\pm(v)}$. At a nontorsion zero or pole $T$ of $R$ it is $\Phi_\pm(T)^{2\,\mathrm{ord}_T R}$. At the four two-torsion points it is $1$ since $\Phi_\pm$ evaluates there to $1$. At all other points it is $1$. Indeed the supports are disjoint and the tame symbol of $\{f,g\}$ is $(-1)^{v(f)v(g)} f^{v(g)}/g^{v(f)}$. Inversion acts by $-1$ on $B_\pm$. Every translation by a two-torsion point fixes it, since the two entries either stay fixed or both invert. Therefore after inverting two one has
$$
 B_\pm=\tfrac14 [2]^*\operatorname{Cor}_{[2]} B_\pm .
$$
This follows from restriction after corestriction for the finite étale Galois cover $[2]$, after adjoining the two-torsion if necessary. The complete product of all the tame symbols is $1$ by Weil reciprocity.

**Every old value $r(P_v)$ lies outside $\mathbf Q^{\mathrm{ab}}$.** In particular none is a root of unity. To prove this put $\mathfrak f=(2024\delta)$. The reduced CM representation on primitive $\mathfrak f$ points modulo $\{\pm1\}$ gives the Weber ray field $L=K(x(P_v))$ with
$$
 G=\operatorname{Gal}(L/K)=(\mathcal O_K/\mathfrak f)^\times/\{\pm1\},
 \qquad |G|=4^2\,10^2\,22^2\,6/2=2323200.
$$
Here the class number is one. One may also obtain this directly from the canonical $\psi((b))=(b\bmod\delta\,|\,7)b$ for $X_0(49)$: prime-to-$\mathfrak f$ ideals with specified residue all exist, and on the Weber coordinate the sign has no effect. The field is stable under complex conjugation because $\bar{\mathfrak f}=\mathfrak f$, and $c$ acts on this abelian ray group by sending $b$ to $\bar b$. Equivalently this follows from the CM theorem for Weber functions, in the form of the reduced Cartan theorem cited in R1276. Twisting and transport to $E_1$ do not change the set of primitive points. The function $r=sQ(s)^2/(c_S P(s)^2)$ has degree $249$ in $s$, and $s=x+21+112/x$ has degree two in $x$. Hence
$$
 [L:K(r(P_v))]\le498,\qquad [K(r(P_v)):K]\ge4666.
$$
The evaluation is regular and nonzero, since the other zeros and poles of $r$ are nontorsion or two-torsion. If $r(P_v)$ lay in $\mathbf Q^{\rm ab}$, then $K(r(P_v))/\mathbf Q$ would be abelian. Its group over $K$ would be a quotient of the $c$-coinvariants of $G$. The two copies of each split local group at $2,11,23$ are exchanged, so their coinvariants on the full direct product are the single groups of orders $4,10,22$. Conjugation is trivial on the ramified residue group $\mathbf F_7^\times$. The image of the diagonal $-1$ is trivial in the three split factors and is $-1$ in the last factor. The coinvariant group has order $4\cdot10\cdot22\cdot6/2=2640$, a contradiction.

Outside a fixed finite set of primes every one of the finitely many old values is a local unit at every place above $p$. A non-torsion algebraic number which is a local unit has nonzero full $p$-adic logarithm. The tame class therefore has genuine nonzero old boundaries, so it is not an unramified $K_2$ class of the proper curve. Moreover the scalar product over the full signed old divisor is exactly $1$: the pair $v,-v$ has the same $r$ value and opposite $\chi_\pm$. This cancellation must be accounted for in any regulator comparison.

The identity $E=(3E_2/O_3)RO$ uses the two original physical Jacobi sections. In the Honda row the square is extracted by the *diagonal heat operator* on two elliptic arguments, with the study-prime tame projection applied afterwards as in R1277. Integrating $R\omega$ on $E_1$ and extracting that diagonal on the deformation disk are different operations. No comparison making any of the nonzero individual old logarithms a nonzero R1277 moment is yet known.

## A true equal-norm anticyclotomic difference on every original primitive mark

Put $\lambda=23+2\delta$, of prime norm $557$. It is prime to $\mathfrak f$. For every primitive old mark $T$, the algebraic number $r([\lambda]T)/r([\bar\lambda]T)$ is not a root of unity. On the Weber ray field its two arguments are exchanged by $g=\lambda/\bar\lambda$ in $G$. This element lies in $(1-c)G$, so it fixes all roots of unity in that field, by the coinvariant argument above. It has order dividing ten: at the split primes over 23 the ratio is $-1$; the two groups at 11 have exponent ten; the dyadic unit groups have exponent two; the ramified component at $\delta$ is one. If $g(z)/z$ for $z=r([\bar\lambda]T)$ were a root of unity $\zeta$, telescoping the orbit would give $\zeta^{10}=1$. The Weber ray field is unramified over $K$ at 5, so it cannot contain a primitive fifth root. Hence $\zeta=\pm1$.

The two even functions $r\circ[\lambda],r\circ[\bar\lambda]$ have degree $498\cdot557$ each on the $x$-line, over $K$. Numerators of their sum and difference have degree at most twice this, $554772$, below the Weber degree $2323200$. Equality up to that rational sign at $x(T)$ would make the functions equal up to that sign everywhere. But at a nonzero point in $\ker[\lambda]$, the first has a pole and the second takes a finite nonzero value. Indeed $\lambda$ and $\bar\lambda$ are coprime, and the nonzero $557$-torsion is disjoint from all the zero and pole support of $r$. This proves the assertion for every old primitive mark. Where these algebraic values are local units, their full logarithmic difference is nonzero. Norm-only character averages of the two multiplicative old-label permutations coincide; that reindexing is a separate operation from the individual anticyclotomic difference.

## The moving reciprocity and a quantitative norm defect of the actual unit translates

Write $D_r=\sum m_T[T]$, and define a rational function
$$
 \mathcal J_\pm(Z)=\prod_T\Phi_\pm(Z+T)^{m_T}.
$$
Weil reciprocity on $E_1$ over the generic $Z$ yields the exact identity
$$
 \mathcal J_\pm(Z)=\prod_{v\ {\rm primitive}}r(vT_0-Z)^{\chi_\pm(v)},
$$
where here $T_0$ denotes the chosen primitive old generator of annihilator $\mathfrak f$. Specialization gives the same rational identity outside the usual divisors. Its divisor on torsion points is **exactly** $-8\,\mathrm{div}(\Phi_\pm)$: the contributions from $O,W,S,S+W$ are respectively $-2,-2,+2,+2$ times the corresponding translates of the original divisor. All remaining translates are supported on nontorsion points. The function is nonconstant, is invariant under $W$, and inverts under $S$ and inversion. It has value one at zero, and the physical order-four translation interchanges its two signs. The differentiated reciprocal has a particularly simple expression on the actual old line:
$$
 D\log R=\frac{2}{t_1}
 \left(1+2s\bigl(Q'(s)/Q(s)-P'(s)/P(s)\bigr)\right),\qquad D=d/\omega .
$$
Indeed $Yt_1=2s$. The rational function in parentheses is invariant under $s\mapsto-7/s$, so depends on $s-7/s=42+4/t_1^2$. This is a fixed odd rational function on the very projective line of both entire old sources.

The nontorsion poles can be separated from one another **modulo all old translations**. Put $n=7\cdot2024=14168$, which kills the full $\mathfrak f$-division group. In the same ring $\mathbf F_{512579}[s]/\bar Q$ as in R1276 form the multiplication pair $(X_n,Z_n)$ with the Montgomery ladder of that result. In the ascending power basis $1,s,\ldots,s^{123}$ the matrix of the 124 elements
$$
 X_n^i Z_n^{123-i},\qquad 0\le i<124
$$
has determinant $470995$ modulo $512579$. The first four coefficients of $X_n$ are $182815,203711,235097,402597$ and those of $Z_n$ are $186358,290695,292046,284896$. The [standard-library determinant check](../scripts/check_original_jacobi_old_translation_separation.py) imports the [original CM-axis certificate](../scripts/check_original_jacobi_124_and_its_torsion_support.py). Running the new script in that scripts directory reconstructs the monic polynomial as well as the stated determinant. That result already shows that no $Z_n$ vanishes at a root. Thus the coordinate $X_n/Z_n$ has 124 distinct geometric values: evaluation of the displayed matrix over a splitting field is a Vandermonde matrix scaled by units. Integral specialization proves the same separation in characteristic zero. Also $[n]P_i\ne-[n]P_i$ because $P_i$ is nontorsion. Consequently two points in the nontorsion support of $D_r$ can differ by an old division point only in their same orbit under $E_1[2]$. In detail, project to the degree-two quotient. The negative zeros are the $U$-translates of the positive ones; multiplying by $n$ first kills $U$. Distinct $Q$ roots and opposite signs have just been excluded. Lifting the possible equality back gives exactly the two kernel lifts and their two $S$-translates. After excluding finitely many primes the same disjointness holds for the reductions of this fixed finite family of translated divisors.

Now let $p$ be a sufficiently large inert prime, and $\sigma$ arithmetic Frobenius at a fixed unramified place of a normal field containing the marked points and the coefficients. On $E_1$ in the special fiber $\sigma^2=[-p]$, since $a_p=0$. For each nontorsion mark put
$$
 \Delta_T=[-p]T-\sigma^2T,\qquad
 e_p=\min_T v_p(\log_{E_1}T).
$$
The invariant differential is the indicated rational one. The $\Delta_T$ reduce to the origin, have nonzero formal logarithms, and
$$
 \log_{E_1}\Delta_T=-p\log_{E_1}T-\sigma^2\log_{E_1}T,\qquad
 v_p(\log_{E_1}\Delta_T)=v_p(\log_{E_1}T).
$$
The global-on-local-points elliptic logarithm kills precisely torsion in this finite local extension; the two terms on the right have unequal valuations. In particular $e_p\ge1$. The old physical norm identity is
$$
 \prod_{V\in E_1[p]}\Phi_\pm(Z+V)=\Phi_\pm([-p]Z).
$$
Its divisors agree because $-p$ is a unit modulo $\mathfrak f$ and $\chi_\pm(-p)=1$ (its norm is $p^2$ and its residue has Legendre symbol one at 7 for inert $p$). At $Z=0$ the inverse pairs in $E_1[p]$ give the normalization one. Writing $Y=[-p]Z$ and using rationality of $D_r$ gives therefore the *actual complete formula*
$$
 \frac{(\mathrm N_{[-p]}\mathcal J_\pm)(Y)}{\mathcal J_\pm(Y)}
 =
 \prod_{T\ {\rm nontorsion}}
 \left(
 \frac{\Phi_\pm(Y+\sigma^2T+\Delta_T)}
      {\Phi_\pm(Y+\sigma^2T)}
 \right)^{m_T}.
$$
There is no remaining torsion factor: $\sigma^2T=[-p]T=T$ on the two-torsion. Work in the valuation at the generic point of the good special fiber over the unramified coefficient ring. Taylor expansion of translation by the integral formal point $\Delta_T$ shows that the quotient minus one, divided by $p^{e_p}$, reduces to the rational function
$$
 \sum_{T\ {\rm nontorsion}} m_T
 \overline{\frac{\log_{E_1}\Delta_T}{p^{e_p}}}\,
 (D\log\Phi_\pm)(Y+\sigma^2 T).
$$
To see the precision integrally, a strict integral parameter of $\Delta_T$ equals its formal logarithm modulo $p^{e_p+1}$ at these primes. In the formal group translation of a regular rational function on the open complement of its zeros and poles, the coefficient of that parameter is $D\Phi_\pm$ and all higher terms have integral coefficients. Products and the negative powers preserve this first digit at the generic point.

This residual rational function is nonzero. Choose a $T$ attaining the minimum. The simple poles of its displayed term at the full old divisor can overlap only with the three other points in its $E_1[2]$ orbit by the separation just proved. Their displacements agree since $\sigma^2$ fixes the two-torsion. Translation by $W$ preserves both $m_T$ and the old logarithmic derivative; translation by $S$ changes both signs. The combined coefficient has the nonzero factor $4m_T$, and no other translated old pole meets it. In particular the generic valuation of the complete quotient minus one is **exactly $e_p$** for every sufficiently large inert $p$. At the particular point $Y=0$ the quotient equals one by inversion. Its first derivative, or a fixed log moment on the Honda deformation, evaluates a further weighted combination; the generic noncancellation does not decide that value.
