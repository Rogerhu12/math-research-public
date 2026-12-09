# A fixed rational function on three marked points for the two quaternionic Hecke products

Use the discriminant-three quaternion order, integral vector, two old characters and full compact normalization of R199. Thus $D=K+Kj$, $K=\mathbf Q(i)$, $j^2=-3$, $\mathcal O=\mathbf Z[\omega]+i\mathbf Z[\omega]$, $\omega=(-1+j)/2$, and $\Gamma=\mathcal O^\times=\mathbf Z[\omega]^\times\cup i\mathbf Z[\omega]^\times$. Write $S=\{2,3,73,137\}$, $U$ for the full old unit table of R199 before quotient by the projective Gaussian units, and $\chi_\lambda=\theta\lambda$ for $\lambda=a,c$. At either label write
$$
 W_\lambda(g)=\sum_{t\in U}\operatorname{Im}(\chi_\lambda(t))v(gt),
 \qquad F_\lambda(\gamma)=W_\lambda(\gamma_S^{-1}).
 \tag{1}
$$
The first is a fixed integer function on the integral old quaternion components. The second is exactly the weight in the complete auxiliary-prime products of R199, including its sign. In particular $W_\lambda(1)=0$. Let $\mathscr D_\lambda(q)$ denote its global Gaussian lift, the expression in parentheses in R199 (2), at a good rational $q$ split in $K$. This is an element of $K^\times$; $B_{\lambda,\mathfrak q}^2=\mathscr D_\lambda(q)\bmod\mathfrak q$ separately at the selected Gaussian place. The two study-prime assertions in R199 concern these same $B_{\lambda,\mathfrak q}$.

There is one fixed rational function on three marked points, defined over $\mathbf Q$ in the Gaussian splitting coordinates. On a fixed finite union of copies of the three-point space over $K$, exponentiate it by the two functions (1). The multiplicative $q$-Hecke translates evaluated at the **same** fixed point are precisely $\mathscr D_a(q),\mathscr D_c(q)$ in characteristic zero. This statement does not replace either of them by a power. Their nontrivial finite valuations can occur only above rational primes completely split in $\mathbf Q(\zeta_{12})$ and different from $q$.

## The fixed space, function and correspondence

After taking a fixed sufficiently small compact open normal subgroup at the places of $S$, both $W_\lambda$ factor through the finite quotient $G$ of $\prod_{l\in S}\mathcal O_l^\times$. Central units may be divided out, as $v$ has trivial central character. Left multiplication by every global order unit preserves the values: use the rational left action and its maximal-unit components outside $S$. The finite table is the class-number-one presentation of the definite quaternionic old components. Let $Z=(\mathbf P^1_K)^3$ with simultaneous fractional linear action, and set
$$
       \mathcal X=\Gamma\backslash (Z\times G),\qquad
       \varepsilon\cdot(\mathbf z,g)=(\varepsilon\mathbf z,\varepsilon_Sg).
$$
The central units act trivially in the projective coordinates. These finite group quotients and the rational functions on them can equivalently be read by invariants on the displayed finite union. One can further refine the old level to give trivial stabilizers on the component labels modulo the center. No uniformization of a classical modular curve is required. For the action use the *same* algebra embedding as in R199:
$$
       \gamma=X+Yj\ \mapsto\
        \begin{pmatrix}X&-3Y\\\bar Y&\bar X\end{pmatrix}.
$$

For $q\notin S$ split in $K$ the ordinary spherical Hecke correspondence has $q+1$ branches. In the class-number-one coordinates, at $(\mathbf z,g)$ they are
$$
           (\gamma^{-1}\mathbf z,\,\gamma_S^{-1}g)
       \quad (\mathfrak a=\gamma\mathcal O,\ N\mathfrak a=q).
 \tag{2}
$$
Indeed the open and horizontal neighbour matrices describe the local right ideals with image in each of the $q+1$ lines modulo $q$. Reduction by their rational generators on the left gives (2). Changing a generator by a right order unit makes the corresponding simultaneous left change on the target. Changing the source lift by a left order unit permutes the ideals. For a rational function on $\mathcal X$ the product of its values along (2) therefore defines the multiplicative Hecke norm, with each branch once. This is also the product on the finite correspondence before downward passage to the quotient, so identical values on coinciding branches retain their multiplicities.

For a trace-zero matrix $A=\left(\begin{smallmatrix}a&b\\c&-a\end{smallmatrix}\right)$, its infinitesimal fractional linear action on the affine coordinate $z$ is the vector field $V_A(z)\partial_z$ with $V_A(z)=b+2az-cz^2$. Define the rational function on $Z$ by
$$
 R_A(z_1,z_2,z_3)=\frac{V_A(z_1)}{V_A(z_2)}
             \left(\frac{z_2-z_3}{z_1-z_3}\right)^2,\qquad
 R_j=\frac{z_1^2+3}{z_2^2+3}
             \left(\frac{z_2-z_3}{z_1-z_3}\right)^2 .                \tag{3}
$$
The expression is interpreted in the other projective charts by its rational continuation. As a check, its divisor has the two fixed entries $z_1=\pm\sqrt{-3}$ with sign $+1$, the two entries $z_2=\pm\sqrt{-3}$ with sign $-1$, the coincidence $z_2=z_3$ with sign $+2$, and the coincidence $z_1=z_3$ with sign $-2$. Poles along the affine infinities cancel. Thus (3) is a rational unit on a fixed open subset, independently of $q$.

For any invertible matrix $g$, $V_{gAg^{-1}}(g z)=g'(z)V_A(z)$. Also
$$
 \frac{g z_2-g z_3}{g z_1-g z_3}
 =\frac{z_2-z_3}{z_1-z_3}\frac{c_g z_1+d_g}{c_g z_2+d_g}.
$$
These identities yield $R_A(g^{-1}\mathbf z)=R_{gAg^{-1}}(\mathbf z)$; rescaling $A$ does not change $R_A$. Every $\Gamma$-element conjugates $j$ to $j$ or $-j$: the six Eisenstein units centralize $j$ and $i$ negates it. Thus $R_j$ is a genuine $\Gamma$-invariant scalar function. The two fixed rational functions on $\mathcal X$ are
$$
                   \Phi_\lambda(\mathbf z,g)=R_j(\mathbf z)^{W_\lambda(g)}.
 \tag{4}
$$
Positive, negative and zero exponents are taken on the actual component table.

## The marked value and its two reductions

Fix $P=((0,\infty,1),1)\in\mathcal X(K)$. In the coordinate at $z_2=\infty$, (3) gives $R_A(0,\infty,1)=-b/c$ if $bc\ne0$. Direct multiplication, with $N\gamma=q$, gives
$$
 q\,\gamma j\gamma^{-1}
 =
 \begin{pmatrix}
 3(X\bar Y-Y\bar X)&-3(X^2+3Y^2)\\
 \bar X^2+3\bar Y^2&-3(X\bar Y-Y\bar X)
 \end{pmatrix}.
$$
Put $Q(\gamma)=X^2+3Y^2$. It is nonzero for nonzero $\gamma$ because $-3$ is not a square in $K$. Consequently every characteristic-zero branch in (2) is defined and nonzero at $P$ before taking its integer power, including the unweighted horizontal branches. We obtain, over $K$,
$$
 (\operatorname{Nm} T_q\Phi_\lambda)(P)
     =\prod_{N(\gamma\mathcal O)=q}
          \left(\frac{3Q(\gamma)}{\overline{Q(\gamma)}}\right)^{F_\lambda(\gamma)}
     =\mathscr D_\lambda(q).
 \tag{5}
$$
The exponent sum is zero on the full sphere: conjugation by $j$ pairs the integer weights with their negatives, and both horizontal ideals have zero weight by the unmarked period. This pays the constant $3$ in (5). The third mark in (3) supplies the differential factor which a quotient of two vector-field entries in unrelated affine frames would omit.

At a Gaussian place over $q$, the matrix of a primitive branch becomes singular. In particular the inverse images of the three marked points need not remain distinct on reduction. Formula (5) is computed in characteristic zero first. On an open row of slope $u$, R199 proves $3Q(\gamma)=u^2\bar Q(\gamma)\bmod\mathfrak q$, and a simultaneous zero has weight zero exactly: $Q\in q\mathbf Z[i]$ and $|Q|\le q$ give $Q=q\zeta$ with $\zeta\in\mu_4$, whence $j\gamma j^{-1}=\zeta^{-1}\gamma$. This is the intersection of two old symmetries with opposite signs. It follows that (5) is a unit at both places over $q$, with the reductions $B_{\lambda,\mathfrak q}^2$ and its inverse, as in R199. There is no appeal to evaluating (3) on a collision of reduced marked points.

## Support at other primes and the second four-colour ray

For every ideal in (5) the identity
$$
 Q(\gamma)\bar Q(\gamma)=q^2-3r^2,\qquad
             r=2\operatorname{Im}(X\bar Y)\in\mathbf Z                  \tag{6}
$$
follows by expanding $(NX+3NY)^2$; the integrality of $r$ follows from $X+Y,2Y\in\mathbf Z[i]$. Each factor $Q/\bar Q$ has norm one, so it has zero valuation at a prime fixed by conjugation in $K$, including the ramified prime above two. For a split rational $\ell\ne q$ supporting the divisor of a contributing factor, (6) shows $\ell\mid q^2-3r^2$. Then $\ell\nmid r$, $\ell\ne3$, and $3$ is a square modulo $\ell$. Along with splitting in $K$, this says precisely $\ell\equiv1\bmod12$. By (5) and the independent treatment at $q$, these are the only possible rational primes supporting the divisor of $\mathscr D_\lambda(q)$.

There is a separate simplification on the second four-colour ray of R114: $q=1\bmod4$, $(3/q)=-1$, $(73/q)=+1$. The condition $q=9\bmod16$ is optional. R114 (4) gives $-N_1[x^2]K_{219,q}=(J(\mathcal B_q)/12)^2$ with $N_1=(1-\pi)(1-\bar\pi)$; on the generic study residue $z\ne\pm1$ its proof gives zero linear term because $P_3$ is an integral unit and $P_d(1)=0$ in R114 (3). On this ray the *same* two deleted Euler factors in R114 give $K_{73,q}(1)=4N_1/q$. Using R199 (9) on both study types and canceling the unit $N_1$ yields
$$
                   9J(B_{c,\mathfrak q})^2
                      =A_0^2 J(\mathcal B_q)^2\pmod {p^e}.              \tag{7}
$$
Here $A_0$ is the full compact donor sum of R199. On the other ray the Euler ratio is $N_{219}/N_1$ as in R199 (3). No signs of individual discrete logarithms have been selected in (7).

A usual classical modular-curve Hecke value with divisor supported on CM points of the field $\mathbf Q(\sqrt{-3})$, evaluated on CM points of $K$, would require a separate comparison with (5). Away from fixed bad primes and the moving isogeny degree, ordinary specializations of these two CM types cannot coincide at a prime splitting in both fields: their elliptic endomorphism algebras in characteristic $\ell$ are the distinct imaginary quadratic fields. This is the ordinary-reduction exclusion in the factorization of differences of singular moduli. In particular this classical intersection calculation has no contribution at precisely the good primes allowed to support (5). This observation does not exclude a comparison of residues at one specified $\mathfrak q$. The fixed object in (5) is the three-point space with the action of the definite order, and its finite values alone presently give no lower bound for the orders of their reductions on a positive-density set of $q$.


**Independent verification and source scope.** Root and the original-cycle reviewer read the whole proof independently. They checked both changes of lift in (2), the simultaneous three-point covariance in (3), the projective limit at infinity, and the exact marked value 3Q/barQ. The zero-weight treatment precedes every singular reduction at q. They also checked the support assertion from the integral r in (6) and the precise restriction of the ordinary CM-intersection observation. Root reread the complete registered R114 text, blob9a7175da1889d5c2cfc6606b259b621a4d7a45b0, including its (3), (4), two augmentation factors and optional mod16 condition; this gives exactly (7) under the stated generic hypotheses. The fixed quotient X here is a finite quotient of the three-point space. It has not been identified with a classical modular curve or with a Hilbert Borcherds product. The external source scope is recorded separately in the accompanying note; no unsupported CM-value or order-growth theorem is invoked.
