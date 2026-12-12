# R2501 — One harmonic lift on the two local dual lattices reads inert and ramified full Heegner traces

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-harmonic-lift-on-the-two-local-dual-lattices-reads-inert-and-ramified-full-heegner-traces.md)。以下保留全部证明正文。

# One harmonic lift on the two local dual lattices reads inert and ramified full Heegner traces

Keep $E:y^2=x^3+225$, $N=24300$, a sufficiently large $p\equiv2\bmod3$ and an inert $q$ for $\mathbf Q(\sqrt{-3})$ with $p\mid q+1$. Use the marked supersingular centers $s$, trace-zero lattices $L_s$, old orientations, nonsplit $q$-masks and cyclically weighted quotient map of [the first Witt reading](../notes/2026-12-12-the-full-first-heegner-derivative-as-one-harmonic-quadratic-ternary-theta-series-at-the-study-prime-itself.md). We specify the harmonic lift there one digit further. This gives information even at fundamental discriminants divisible by the study prime, where the first digit of every summand vanishes.

There is a single characteristic-zero weight-$7/2$ harmonic theta series $\Theta$ integral at the given $p$-place with the following two readings. Write $U_p$ for taking coefficients at multiples of $p$ and rescaling those indices by $1/p$. Then
$$
                \Theta^\dagger=p^{-1}U_p\Theta
$$
is integral, and is the theta series on the locally dual lattices with their rescaled norms and weights. If $-D$ is an allowed fundamental discriminant splitting at $2,3,5$ and inert at $q$, we have in the residue field
$$
 \begin{array}{ll}
 [T^D]\Theta=-2D S_D & (p\text{ inert in }\mathbf Q(\sqrt{-D})),\\[2mm]
 [T^d]\Theta^\dagger=(d/2) S_{pd} & (D=pd,\ p\nmid d).
 \end{array}                                                        \tag{1}
$$
Here $S_D$ is the actual full Hilbert derivative reading, using the inertia average in the second line as defined below. In particular, **either** a first-digit nonzero coefficient in the first line or an original coefficient of valuation exactly one in the second line proves $\Sha(E/\mathbf Q)[p^\infty]=0$. There is no exclusion on the class number. The same congruence masks are applied to the vector before rescaling the norm, so the index in those masks in the second line is $pd$.

## The first two derivatives in the crystal coordinate

Put $k=\mathbf F_{p^2}$, $W=W(k)$. For a trace-zero vector use the matrix convention of the first Witt reading,
$$
             \begin{pmatrix} a & p b\\ c & -a\end{pmatrix},
                 \qquad c=b^\sigma,\qquad n=-a^2-pbc .
$$
Here $\sigma$ is Witt Frobenius and $a^\sigma=-a$. The lifted filtration is spanned by $e_2+y e_1$ in the constant crystal. At each marked center and accepted matrix modulo $q$, let $A(y)$ be the actual weighted quotient map to $E$ with one fixed initial line. With $B=\#E(k)=(p+1)^2$ write its local logarithmic jet
$$
      B^{-1}\log_E([B]A(y))=pC+\lambda y+\mu y^2
                     \pmod{(p^2,py,y^3)}.                            \tag{2}
$$
Here we use the formal logarithm after clearing the special point. Equivalently take the constant term over $W/p^2$ and the first two Taylor coefficients of the difference on the deformation disk. The first two data $C,\lambda$ agree modulo $p$ with the constant and slope of the first Witt reading. In particular $\mu$ is the coefficient of $y^2$, with the factorial included.

We specify why this coordinate and (2) may be used in a ramified quadratic extension. Let $\mathcal O$ be the integers over $W$ obtained by adjoining a square root of $-pd$, with uniformizer $\pi$. The maximal ideal has the divided powers $z^m/m!$ since $m-2v_p(m!)$ tends to infinity and is positive for $m>0$. They descend to every quotient by $\pi^i$ since $im-2v_p(m!)\ge i$. Thus Grothendieck–Messing over these thickenings gives the constant crystal with a lifted line, by base change from the Witt crystal. This uses the deformation theorem with nilpotent divided powers, or the construction of the canonical lifts in [Gross](https://doi.org/10.1007/BF01388810). The same calculation for the universal two-jet uses $W[Y]/(p^2,pY,Y^3)$ with divided powers on $(p,Y)$ obtained from the canonical ones on $p$ and truncated powers on $Y$. The substitutions $Y\mapsto y\in\pi\mathcal O/\pi^3$ preserve these divided powers, including the higher powers which vanish for $p\ge7$. The line parametrizes the deformation with its prime-to-$p$ levels by Serre–Tate. The logarithm in (2) has the indicated truncation also for actual points: terms of degree $m\ge3$ in a parameter of valuation at least $1/2$ have $\pi$-order at least $m-2v_p(m)\ge3$. One can first translate by the value at the reference lift and use the logarithm additively.

## A distinguished harmonic lift

Choose lifts of the three coefficients in (2) and take the local polynomial
$$
   P=C(a^2-pbc/2)-\lambda ab/2-p\mu b^2/2.                           \tag{3}
$$
The inverse-form Laplacian is, up to a nonzero scalar, $\partial_a^2+(4/p)\partial_b\partial_c$, so (3) is harmonic. The linear coordinates in (3) are integral on $L_s$ at $p$. As in the first Witt reading, choose global harmonic polynomials approximating (3), now **modulo $p^2$ coefficientwise** on that lattice. This is possible by density in the finite-dimensional kernel of the rational Laplacian after scalar extension. Use these polynomials in the weighted lattice series, with multiplicity $2/|R_s^\times|$ and the same away-from-$p$ cosets. Harmonicity gives weight $7/2$ by the lattice transformation law there. Reduction of (3) at the original lattice gives exactly its first Witt polynomial. This proves the first line of (1).

Let $L_s'$ consist of the vectors in $L_s$ with $a\in pW$. This condition is equivalent to $p\mid n$, since $a$ lies on the trace-zero unramified line. At $p$ the norm lattice is diagonal of valuations $0,1,1$, and $L_s'$ is precisely $p L_{s,p}^\vee$ there. Away from $p$ it is unchanged. At $L_s'$ the weight $P$ is divisible by $p$. Taking $n'=n/p$ and $P'=P/p$ therefore proves the asserted integral identity for $\Theta^\dagger$, with no adjustment by an averaging idempotent. At $a=p\alpha$ its new weight reduces to
$$
                  -Cbc/2-\lambda\alpha b/2-\mu b^2/2.                \tag{4}
$$
The term in $\mu$ is invisible on the original lattice modulo $p$. An arbitrary harmonic lift of just the first digit need not give (4).

## Ramified embeddings and the trace

Suppose now $D=pd$ is fundamental as in (1). The ideal above $p$ in the ring class group of conductor $q$ has square generated by the rational integer $p$. Thus its unramified residue degree over the ramified quadratic local field is at most two. All readings may be made over $\mathcal O$. Write $\tau$ for the ramified involution over $W$ and $T_D$ for the complete sum over Hilbert cosets of the $q$-derivative with the fixed old ideal and relative generator. Define
$$
         S_D=\frac{1}{2pB}\log_E\big([B](T_D+\tau T_D)\big)\bmod p .
$$
The sum is unramified, so this is integral. It kills $p$-multiples of points over $\mathcal O$ and is independent of a change of initial line, by the zero unweighted sum and $p\mid q+1$.

For each admissible vector of norm $pd$ we have $bc\equiv-d\bmod p$ and $c$ is a unit. Preservation of the Hodge line by its quadratic action is
$$
                       c y^2-2a y-pb=0.
$$
The two roots $y_\pm=(a\pm\sqrt{-pd})/c$ are exchanged by $\tau$. There is exactly one for each specified characteristic-zero action of $\sqrt{-pd}$ on the line, since the eigenvalue is $cy-a$. These are actual lifts: the displayed lines at every precision give compatible deformations with the endomorphism by Grothendieck–Messing, hence a CM elliptic curve with its prime-to-$p$ levels by Serre–Tate and algebraization. The half-generator is integral by the lattice condition and lifts as well, since two is a unit and the prescribed action on two-torsion lifts uniquely. Conversely reduction of a marked CM point with specified action gives just such a vector, and uniqueness for the specified eigenvalue gives back the point. The quadratic order is maximal by fundamentality. Thus for one fixed type the vectors modulo the marked automorphisms give exactly one entire ideal-class packet, by the complex classification of CM elliptic curves with the fixed split old ideal. The opposite root is the inertia image with the same reduced endomorphism and the same labeling of prime-to-$p$ lines. In contrast to the unramified quadratic calculation, both roots lie over **one** reduced embedding. Their sum realizes the trace in the definition of $S_D$.

Now $y_++y_-=2p\alpha/c$ and $y_+^2+y_-^2=2pb/c\bmod p^2$. Applying (2) to both and dividing by $p$ gives
$$
       2C+2\lambda\alpha/c+2\mu b/c\bmod p.
$$
The ignored terms have $\pi$-order at least three, and after summation are invariant, hence have order at least four. Multiplication by $d/4$ gives exactly (4). Summing over the vectors gives the second line of (1).

Finally the [finite-level signed reciprocity argument](../notes/2026-12-12-reading-a-complete-optimal-hilbert-derivative-from-frobenius-counts-without-a-class-number-or-orbit-degree-denominator.md) applies here too. For clarity, the extension of each auxiliary ring class field over the quadratic field at the study place is unramified, even though the quadratic field itself is ramified. The good-reduction local Kummer condition descends across that unramified extension by the same formal norm and Lang argument. The quadratic field differs from the fixed CM field, and the squares of the residual CM Cartan still act over their compositum, giving absolute irreducibility over the varying quadratic field and a central nonidentity scalar. The auxiliary primes for detection may still be taken above the conjugacy class of complex conjugation. The inert conductor exchange and old bad-place conditions are unchanged. Hence with three independent rational Selmer classes the full one-prime derivative has zero Kummer image. In that case $T_D$ is a $p$-multiple in the ring class field, whose local completion is contained in the stated quadratic extension of the unramified base. Its trace reading is zero. This proves the implication, while nonvanishing for unbounded $p$ still needs an argument on the complete sums.
