# All attained fields outside the actual ternary rotation at a rational cube

**Proved.** Let $E/\mathbf Q$ be non-CM, with $J=j(E)=t^3$, $t\in\mathbf Q$, and let $L=\mathbf Q(\sqrt{-3(t^2+12t+144)})$ be its actual projective three-division Cartan field. Write $M=\mathbf Q(\sqrt{-3})$ and
$$
                 V=\prod_{\substack{q\ge5,\ v_q(J-1728)>0\\
                                               2\nmid v_q(J-1728)}}q .
$$
Choose any distinct original exceptional coefficients $p_i>37$ with quadratic normalizer fields $K_i\ne L$, and any attained levels $W_i=p_i^{h_i}$. Write $P=\prod W_i$, $B=L\prod_i K_i$ for the compositum, and $W(\sigma)=\prod_{\sigma|_{K_i}\ne1}W_i$. Then, for every $\epsilon>0$,
$$
       W(\sigma)\ll_\epsilon (1+V)^{1/4+\epsilon}
                   \quad(\sigma\in\operatorname{Gal}(B/L)),
       \qquad P\ll_\epsilon(1+V)^{1/2+\epsilon}.                 \tag{1}
$$
If $L$ is not contained in the compositum of the selected $K_i$, the whole product satisfies $P\ll_\epsilon(1+V)^{1/4+\epsilon}$. In general the radical of $V$ outside all selected coefficients is $\gg_\epsilon P^{1-\epsilon}$, and under that independence condition it is $\gg_\epsilon P^{3-\epsilon}$. There is no bound on the number of fields, the ordinary class number of $L$, their relative discriminants, or the pole support. These estimates may be ineffective. The dedicated [individual-field estimate](R2119-a-fourth-power-radical-for-a-rational-cube-with-an-independent-actual-cartan-field.md) gives a sharper conductor in some individual cases.

## The projective representation and induction from a fixed field

Write $D_4=\langle r,s:r^4=s^2=1,\ srs=r^{-1}\rangle$. The [four-line field calculation](R2119-the-moving-four-line-field-and-the-true-linear-shifted-support.md), based on the [directed Cartan theorem](R2082-directed-cartan-signs-and-fourth-power-support-in-the-original-cube-numerator.md), gives this actual projective group on $E[3]$, with rotation subgroup fixing $L$. In particular $L\ne M$. For precision, the rational cubic partition gives a dihedral subgroup, the absence of a rational three-isogeny and the distinct quadratic determinant and Cartan signs yield a rotation of order four and an outside element. The determinant sign of the projective permutation is $\chi_M$; it is nontrivial on the rotation generator (a four-cycle). Its kernel is consequently a Klein four subgroup $H$ containing $r^2$. Choose a character $\eta$ of $H$ nontrivial on $r^2$. Conjugation by $r$ interchanges the two such characters since the two reflections in $H$ differ by $r^2$. Thus $\operatorname{Ind}_H^{D_4}\eta$ is irreducible and is the unique two-dimensional representation $\tau$ of $D_4$. Equivalently it is the representation induced from the faithful quartic rotation character on $G_L$. The first realization writes its $L$-series, including every rational quadratic twist, as a one-dimensional Hecke series over the **fixed** field $M$.

Use the integral Artin representation $A=1\oplus\chi_L\oplus\tau$. For a prime $q$ outside $6V$ all projective data and the $K_i$ are unramified. At a pole this holds for the ternary data since the pole order of a cube is a multiple of three; Tate twisting is scalar on the projective representation. At a potentially good $q\ge5$, the cube condition makes $3\mid v_q\Delta$. The nontrivial projective ternary inertia is then of order two, exactly at the positive odd $J-1728$ contacts. The actual $K_i$ can ramify outside six only in $V$, by their original tame inertia. These statements, including at coefficients, are the inertia computation of the linked four-line theorem.

At an undeleted prime the local eigenvalues of $A$ are $1,1,z,z^{-1}$. For the projective identity take $z=1$, for any involution $z=-1$, and for order four $z=i$. This follows on the rotation subgroup from the usual two-dimensional representation, and on reflections from eigenvalues $1,-1$ on $\tau$. Every local Dirichlet coefficient is nonnegative. The involution generating function is $(1-X^2)^{-2}$; for order four it is $(1+X)/((1-X)(1-X^4))$. In particular a positive coefficient at an **odd** prime power forces the original $E[3]$ trace to be nonzero modulo three. Indeed a trace-zero invertible ternary matrix has projective order two by Cayley–Hamilton; a scalar has nonzero trace. At all indices the coefficients are bounded by the usual fourfold divisor function $d_4$.

## Short positive integers with prescribed quadratic signs

Put $Z=2+V$ and delete the rational primes dividing $6V$ throughout. For any quadratic character $\psi$ of $\operatorname{Gal}(B/\mathbf Q)$ the twist has factors
$$
       L^*(z,\psi)L^*(z,\chi_L\psi)
           L_M^*(z,\eta\,(\psi\circ N_{M/\mathbf Q})).             \tag{2}
$$
The last character is always nonprincipal: otherwise $\eta$ would be stable under outside conjugation, contrary to the irreducibility just proved. Call the two primitive rational conductors $f_1,f_2$ and the primitive ideal norm conductor $Q_3$. Then
$$
                              f_1 f_2 Q_3\ll V^2 .                 \tag{3}
$$
At $q\ge5$ ramifying in $L$, projective inertia is a reflection. The inertia eigenvalues of $\tau$ are $1,-1$, unchanged as a multiset upon any quadratic twist, so its Artin exponent is one. Exactly one rational factor ramifies there. At $q\in V$ unramified in $L$ the inertia generator is the central rotation $r^2$, acting by $-I$ on $\tau$. If $\psi$ ramifies, the two rational factors have exponent one apiece and the twisted $\tau$ is unramified. Otherwise the exponents are zero, zero, two. Outside $6V$ all are unramified. The Artin induction conductor formula for the fixed quadratic $M$ identifies the finite conductor of $\tau\otimes\psi$ with $3Q_3$. At two and three, all factors have absolutely bounded local conductors by their bounded local degrees. Outside six the ideal conductor of its quadratic Hecke character is squarefree, even when only one prime over a split rational prime appears.

Fix a nonnegative nonzero smooth weight $h$ supported in $(1/2,1)$ and $X=Z^{1/2+\delta}$ with fixed small $\delta>0$. In (2) a nonprincipal rational factor saves a power on a smooth dyadic interval $H\ge f_j^{1/4}Z^{\delta/12}$ by the usual cube-free Burgess bound, with the bounded dyadic part treated separately. The ideal factor has the same saving at $H\ge Q_3^{1/4}Z^{\delta/12}$ by the [centered ideal character result](R2119-centered-gaussian-character-sums-and-the-full-external-contact-radical.md). The bounds include the common deletion: Möbius divisors up to $Z^\kappa$ preserve a smaller saving for $\kappa>0$ sufficiently small, and the normalized longer-divisor cost is $O(Z^{-t\kappa})\prod_{v\mid6V}(1+(Nv)^{-1+t})\ll Z^{-t\kappa+o(1)}$ for $0<t<1/2$. The rational argument is the same. At arbitrarily long lengths one can use a cutoff $H^{\kappa'}$ for sufficiently small $\kappa'>0$, retaining a power saving in $H$ for harmonic tails. This is the deleted dyadic calculation in the [two-Euler comparison](R2119-two-euler-factors-and-a-binary-mismatch-on-a-common-actual-eisenstein-companion.md) and the [rational four-character argument](R2119-a-four-character-burgess-witness-for-the-actual-binary-field-with-all-poles-removed.md).

For $\psi\ne1,\chi_L$ all three factors are nonprincipal. Partition their three norm variables smoothly into dyadic intervals under $h(n/X)$. At least one variable is at its saving length by (3). Sum it first with the other two fixed; after trivial estimates in the remaining variables and the dyadic partitions the total is $O_\delta(XZ^{-c_\delta})$. For $\psi=1,\chi_L$, $A\otimes\psi\simeq A$; the two twists have identical coefficients. For example the irreducible $\tau$ is induced from rotations and is stable under $\chi_L$. There is exactly one principal rational factor. Cut each nonprincipal variable smoothly at its primitive conductor to the power $1/4$ times $Z^{\delta/4}$. The complementary blocks save a power as before. On the retained blocks the product of the two short lengths is $O(Z^{1/2+\delta/2})$, so the principal sum has length $\gg Z^{\delta/2}$. Elementary summation with deletion and extension of the two cut harmonic sums gives a common main term
$$
             X\Big(\int h\Big)\operatorname{Res}_{z=1}L^*(z,A)
                         +O_\delta(XZ^{-c'_\delta}).
$$
The error for the principal sum is $O(Z^{o(1)})$ per short pair by Möbius inversion. Harmonic tails save a power by the same smooth dyadic character estimates and completion. The positive residue is $\gg_\epsilon Z^{-\epsilon}$. Indeed the finite $D_4$ extension is normal of fixed degree and has absolute discriminant $Z^{O(1)}$ by its tame inertia outside $6V$ and bounded small-prime contributions. Brauer–Siegel and its Dedekind zeta factorization bound each $L(1,\chi_L)$, $L(1,\tau)$ individually from below by $Z^{-\epsilon}$, since all other finitely many nontrivial factors are Hecke series of bounded degree with convexity upper bound $Z^\epsilon$ at one. Deleted factors cost $Z^{o(1)}$.

The number of quadratic characters of $B$ is $Z^{o(1)}$: all conductors have odd support in $3V$ and bounded dyadic part. Project onto any chosen $\sigma\in\operatorname{Gal}(B/L)$ by character orthogonality on rational integers coprime to $6V$. The two principal contributions agree since $\chi_L(\sigma)=1$; all remaining errors save a fixed power. We obtain nonnegative $A$-coefficient mass $\gg_{\epsilon,\delta} XZ^{-\epsilon}$ at $n\le X$ realizing this exact pattern.

## Excluding all poles and extracting the level product

If $P\le Z^{1/8}$, the requested bounds hold directly. Otherwise every true pole $q$ satisfies $q^2\equiv1\bmod P$, by the primitive Tate line at each layer. Its Frobenius is scalar in the Cartan case, forcing $q\equiv1\bmod W_i$, and outside trace zero forces $q\equiv-1\bmod W_i$. There are at most $2^{\omega(P)}$ possible classes modulo $P$, and $q\ge\sqrt{P+1}$. Thus
$$
 \sum_{\substack{q\le X\\q\ {\rm pole}}}q^{-1}
 \ll 2^{\omega(P)}\left(P^{-1/2}+(1+\log X)/P\right).
$$
The right side saves a fixed power of $Z$. Using $d_4(qm)\le4d_4(m)$ and the elementary divisor sum, the projected mass at all integers containing any pole is $O(X\log^3(2X))$ times this reciprocal sum. Choose the preceding residue tolerance sufficiently small. There exists an integer $n\le X$ of positive coefficient, free of all poles and of the deleted primes, realizing $\sigma$. For bounded $V$, use a sufficiently large fixed search scale in the foregoing character projection over the finitely many possible projective and quadratic fields; for sufficiently large $P$ every pole exceeds that cutoff.

At each rational prime dividing $n$ to an odd exponent the projective Frobenius is not an involution. The original potentially good degree-one fiber has nonzero integer trace $a_q$ by the ternary test and Hasse, with $|a_q|\le2\sqrt q$. In particular such a $q$ cannot itself be any selected coefficient, since then the good degree-one supersingular trace is zero. Projectively unramified ternary action makes the nonzero-trace test independent of the chosen Frobenius lift, even when scalar inertia is present. Each layer negative at $n$ is negative at some odd-exponent divisor $q$, and all layers negative there divide that same $a_q$. Hence
$$
              W(\sigma)\le\prod_{q\mid n,\ v_q(n)\ {\rm odd}} 2\sqrt q
                    \le 2^{\omega(n)}\sqrt n \ll_\epsilon X^{1/2+\epsilon}.
$$
This gives the first inequality in (1). On the uniform group $\operatorname{Gal}(B/L)$ every $K_i\ne L$ is negative on half the elements, so averaging $\log W(\sigma)$ gives $\tfrac12\log P$. If $L$ is independent of their compositum, the complex-conjugation pattern negative on every imaginary $K_i$ extends to an element fixing $L$, giving the asserted stronger whole product. Deleting distinct selected primes costs at most $P$ from $V$.