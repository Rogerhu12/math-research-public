# Serre–Tate Hecke depletion and the integral Mellin square of the original ordinary Katz branch

Let $W=C=E_{225}$ or $R=E_{5625}$. At a sufficiently large nonanomalous split study prime $p\equiv1\bmod360$, take the original old torus projector, rational sign choice and algebraic CM horizontal coordinate in [the single-place comparison](2026-12-10-the-real-structure-on-the-two-heegner-differentials-and-their-single-place-katz-comparison.md). Enlarge unramified coefficients to $\mathcal O=\widehat{\mathbf Z_p^{\rm ur}}$. Write $\nu_W=F_W(q)d\log q$ in an ordinary Serre–Tate parameter $q$ at the maximal-order CM point. Let $\mu_W$ be the bounded measure on $\mathbf Z_p$ with Amice transform $F_W(1+T)$. The measure is integral: the old differential and its normalization extend integrally outside a fixed finite set, and $q-1$ is an integral parameter on the ordinary deformation disk with a primitive Igusa framing. Form the principal character component on the units
$$
   M_W(Y)=\int_{\mathbf Z_p^\times}
       (1+Y)^{\log_p\langle x\rangle/\log_p(1+p)}\,d\mu_W(x)
                           \in\mathcal O[[Y]],\qquad [x]\langle x\rangle=x.
$$
On the same coordinate let $K_W(Y)$ be the Katz function whose arithmetic value at $Y_n=(1+p)^n-1$, $p-1\mid n$, is evaluation at $\psi_W h_W^n$, $h_W=\psi_W/\psi_W^c$. Equivalently interpolate $\psi_W\langle h_W\rangle^s$ in the principal weight $s$. This is a bounded power series: these continuous weights are obtained from the split two-variable Galois group by the homomorphism $\log_p\langle h_W\rangle/\log_p(1+p)$ into $\mathbf Z_p$, after twisting the measure by $\psi_W$. Use the primitive Katz period and smoothing from the single-place comparison. We prove
$$
 \begin{split}
  M_C(Y)^2 K_R(Y)
    &=e_p(1+Y)^{t_p}M_R(Y)^2 K_C(Y),\qquad
                        e_p\in\mathcal O^\times,\quad t_p\in\mathbf Z_p,\\
                M_R(0),\ K_R(0)&\in\mathcal O^\times .                \tag{1}
 \end{split}
$$
In particular $(K_C)=(M_C^2)$ in the integral Iwasawa algebra. This statement uses the invariant differential of the actual Heegner map at the fixed CM point and holds on the whole open weight disk. It gives a single logarithmic moment criterion for the whole usual primary group.

## The trace of the mixed ordinary neighbors

Write $\pi=\psi_W(\mathfrak p)$, with $\mathfrak p$ the formal CM direction, and $\pi\bar\pi=p$, $a=\pi/\bar\pi$. Multiplication by $\pi$ or $\bar\pi$ gives the two CM-returning isogenies of the maximal-order point, whose geometric endomorphism algebra there contains $K$. In the quaternionic moduli description use the two-dimensional factor for the split local quaternion action; its ordinary deformation has one connected and one étale Tate direction. The old marking of each returning branch is translated by the corresponding old units (or inverses, depending on right coordinates). Both are in the kernel of the old character: for an ideal prime to the conductor, its CM generator $\pi=\psi_W(\mathfrak p)$ has trivial finite generator character, and conjugation preserves that kernel. Thus the full old projection introduces scalar one on both returning branches. Translations at the other good places fix the spherical vector. The full spherical Hecke correspondence $T_p$ acts on the old weight-two differential by $\pi+\bar\pi$, the unnormalized degree-$p+1$ eigenvalue on differentials.

For exact tangent scaling recall the Serre–Tate lifting equation for an isogeny $f:A\to A'$:
$$
                       q_A(x,f^ty)=q_{A'}(fx,y)
$$
on the étale Tate factors. At the connected return $f=[\pi]$ the étale actions of $f$ and $f^t$ are $\bar\pi,\pi$. At the other returning reduction they exchange places. In fixed matched source and target bases the connected lift therefore has target $q^a$. The other $p$ lifts have targets $\zeta q^{a^{-1}}$, $\zeta^p=1$: they solve $q_{A'}^\pi=q^{\bar\pi}$ and comprise the étale return and the $p-1$ mixed lifts. Basis changes on a fixed component conjugate this description by powers of units and leave the displayed operator unchanged. The old markings at these $p$ lifts share their reduction, transported by the same prime-to-$p$ isogeny and the unique lift of the old étale level. These assertions can also be expressed on the correspondence by writing the source as $q^a$ and taking its $p$ possible target roots, without choosing a branch of a $p$-th root. Pullback of $d\log q$ contributes $a,a^{-1}$ respectively. Thus the Hecke trace on the ordinary disk gives
$$
 (\pi+\bar\pi)F_W(q)=
       a F_W(q^a)+a^{-1}\sum_{\zeta^p=1}F_W(\zeta q^{a^{-1}}).
$$
The sum is single-valued on the correspondence. Substitute $q^a$ for $q$. The $p$-depleted Amice transform, with $\mathscr M F(q)=aF(q^a)$, is exactly
$$
   F_W(q)-\frac1p\sum_{\zeta^p=1}F_W(\zeta q)
                =(1-\mathscr M/\pi)(1-\mathscr M/\bar\pi)F_W(q).     \tag{2}
$$
The left side restricts the original measure to $\mathbf Z_p^\times$ by finite additive orthogonality. In (2) both quotients of $\mathscr M$ are integral operators since $a/\pi$ is a unit and $a/\bar\pi$ has valuation one. This keeps the ordinary returning branches and their actual multiplicities.

Let $D=q\,d/dq$ and put $t_{W,n}=\pi^n/\bar\pi^{n+1}$. Applying $D^n$ at $q=1$ shows, for $n\ge0$ divisible by $p-1$, that
$$
 M_W(Y_n)=(1-t_{W,n})(1-t_{W,n+1})D^nF_W(1).                      \tag{3}
$$
At $n=0$ the first factor is a unit precisely outside the anomalous congruence $\bar\pi\equiv1\bmod p$; the second is always a unit. The reference differential $F_R(1)$ is a unit at all large primes by [its fixed nonzero Waldspurger period and the integral tangent comparison](2026-12-10-the-two-fixed-waldspurger-values-in-the-first-differential-of-the-actual-heegner-parametrizations.md). The target differential has $F_C(1)=0$. Accordingly $M_R(0)$ is a unit and $M_C(0)=0$.

## The square at positive weights

Let $J_{W,m}$ be the primitive coefficients in the algebraic CM horizontal frame of the single-place comparison. The ordinary horizontal frame identifies its period coordinate with $c_{W,p}\log q$ as a formal germ, where $c_{W,p}\in\mathcal O^\times$ for all our primes. For a check without integrating a differential on a ramified disk, apply the connected CM return above to the two germs. Its action in the algebraic horizontal period coordinate is multiplication by $a$, the quotient of its two CM eigenvalues. Its action on the Serre–Tate parameter is $q\mapsto q^a$. Writing the first coordinate as a characteristic-zero power series in $\log q$ forces every term of degree $i\ne1$ to vanish, since $a^i\ne a$. In this argument the fixed old-mark translation is removed from the returning branch by the old unit automorphism; that automorphism extends to the good integral local model. The first derivative compares an integral algebraic uniformizer and the primitive Serre–Tate parameter, multiplied by the fixed nonzero leading coefficient of the algebraic period coordinate. It is a unit after fixed exclusions. This is a germ argument, so it does not assert injectivity of $\log$ on a disk containing torsion. It gives
$$
                  D^nF_W(1)=(n+1)!\,c_{W,p}^{n+1}J_{W,n+1}.         \tag{4}
$$

Write $u_{W,n}$ for the original unary Hermite coefficients and $A,B$ for the fixed units outside a finite set in the real square comparison. For all $6\mid n$ one has
$$
  J_{C,n+1}^2u_{R,n}^2=A B^n J_{R,n+1}^2u_{C,n}^2.
$$
In fact this is the cross product of the two individual fixed Waldspurger formulas, with the same high central factor $L(\psi_W^{2n+3},n+2)$, after the absolute unary comparison. For the same $n$ divisible by $p-1$, the interpolation of the full ordinary Katz function in the specified period choices gives
$$
 K_W(Y_n)=(1-t_{W,n})^2
      \frac{\Omega_{p,W}^{2n+1}N(f)^n}{6f^{2n+1}}
                           A_W B_W^n u_{W,n}^2,
                   \qquad f=90 .                                    \tag{5}
$$
Here $A_W,B_W$ are the fixed absolute Hermite constants and $\Omega_{p,W}$ is an integral ordinary period unit. Equation (5) is the primitive Euler comparison of the single-place result. Thus $K_R(0)$ is a unit since $u_{R,0}=1$ and $1-t_{R,0}$ is a unit. The other factor in (3) is exactly the same for $C,R$: if $\xi=\psi_C/\psi_R$ has order three then $t_{C,n+1}/t_{R,n+1}=\xi(\mathfrak p)^{2n+3}=1$. Equations (3)–(5) give, without division at any central zero,
$$
       M_C(Y_n)^2K_R(Y_n)=e_p d_p^n M_R(Y_n)^2K_C(Y_n)               \tag{6}
$$
for all $p-1\mid n$. In particular $e_p,d_p$ are units in $\mathcal O$: the factors making them up are respectively fixed nonzero algebraic constants and powers of the ordinary frame units $c_{W,p},\Omega_{p,W}$. One may enlarge the fixed residue field for the former constants at the finitely many initially excluded ramified primes. For example the coefficient of $n$ in the unit power is $d_p=(c_{C,p}/c_{R,p})^2 B(\Omega_{p,R}/\Omega_{p,C})^2 B_R/B_C$ in these choices. The common factorial in (4) cancels integrally in characteristic zero without assuming it a unit.

## Rigidity of the exponent

Choose a positive integer $L$ prime to $p$, divisible by $p-1$ and by the order of the residue of $d_p$. On $L\mathbf Z_{\ge0}$ one has $d_p^n=\exp(n\log_p d_p)$. The bounded functions $G=M_C^2K_R$ and $H=M_R^2K_C$ are nonzero. Indeed $M_R(0)$ is a unit and $K_C$ is nonzero at the reverse argument $\rho_C$ by the [global Robert and finite-quotient calculation](2026-12-10-the-split-weight-two-companion-mordell-weil-logarithm-and-the-whole-finite-quotient-on-the-ordinary-katz-axis.md). Equation (6) then excludes identical vanishing of $G$, using the accumulation at the origin. The identity principle gives in a neighborhood of $Y=0$
$$
       G(Y)/H(Y)=e_p(1+Y)^{t_p},\qquad
                   t_p=\log_p d_p/\log_p(1+p)\in\mathcal O.
$$
The quotient is interpreted meromorphically where necessary. Both functions are analytic on the whole open unit disk, so the identity
$(1+Y)(G'H-GH')=t_p GH$ holds on that disk. A zero or pole of $G/H$ at a point there would give a pole with nonzero integral residue in its logarithmic derivative. Thus the quotient is analytic and invertible everywhere on the open disk, including at any common zero after cancellation. Its Taylor series at the origin has radius at least one. For instance on every smaller closed disk one can factor the finitely many zeros of the denominator by Weierstrass preparation and cancel them before taking the quotient.

This forces $t_p\in\mathbf Z_p$. Otherwise let $e\ge0$ be the length of its maximal initial string of $p$-adic digits in $\mathbf F_p$. Congruences $i\equiv t_p\bmod p^k$ can hold for $i\in\mathbf Z$ for $k\le e$, and for no $k>e$. For $N=p^j$ with $j>e$, counting these congruences in $0\le i<N$ and subtracting $v_p(N!)$ gives
$$
                 v_p {t_p\choose p^j}
                           =-\frac{p^{j-e}-1}{p-1}.
$$
Hence the binomial expansion would have radius strictly less than one. This contradicts the analyticity just proved. The exponent is therefore integral in the rational coefficient ring, not only in its unramified extension. Its binomial gives a genuine group-like unit of $\mathcal O[[Y]]$. This proves (1).

Finally the [ordinary height and characteristic-order theorem](2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md) identifies finiteness of $\mathrm{Sha}(C/\mathbf Q)[p^\infty]$ with order exactly two of the primitive anticyclotomic Katz branch. Our $Y$ has nonzero derivative in that line since the principal local ratio $h_C$ is nontrivial on split local units. Thus (1) gives the precise criterion
$$
 \#\mathrm{Sha}(C/\mathbf Q)[p^\infty]<\infty
 \quad\Longleftrightarrow\quad
       \int_{\mathbf Z_p^\times}
          \frac{\log_p\langle x\rangle}{\log_p(1+p)}\,d\mu_C(x)\ne0 .
$$
The measure is the integral ordinary Serre–Tate expansion of the fixed old projected weight-two holomorphic differential. Its constant term was computed in (2)–(3). Nonvanishing of this first logarithmic moment for infinitely many split primes remains to be proved.
