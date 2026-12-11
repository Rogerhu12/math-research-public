# The original projective tower and the whole maximal pro-p extension of the cyclotomic field

Let $(E,p)$ be a sufficiently large actual non-CM exceptional pair. Work either over $F=\mathbf Q$ or over $F=\mathbf Q_p$. In the latter case take the local fields in a fixed algebraic closure. Write
$$
       P=F(\mathbf P E[p^\infty]),\qquad L=F(\zeta_p),
                 \qquad L_2\subset L,\quad [L_2:F]=2.
$$
Let $L(p)$ be the maximal pro-$p$ extension of $L$, without any restriction on ramification. For every admissible receiver $t$ use the actual rank-two fundamental lattice $T_t$, its residual module $M$ with the fixed rational subline $C$, and $V_{t,l}=T_t/p^l$.

**Theorem.** In both settings,
$$
                           P\cap L(p)=L_2 .                                \tag{1}
$$
In particular, taking the compositum of the full receiving torsion towers for **all** admissible receivers simultaneously, we have
$$
                 P\cap F(T_t:\ t\text{ admissible})=L_2.                  \tag{2}
$$
Here $F(T_t)$ denotes the fixed field of the kernel of the action on $T_t$. For each individual $t$ the images on $T_t$ are exactly
$$
 \begin{split}
    \rho_t(G_F)&=\left\{g\in\mathrm{GL}_2(\mathbf Z_p):
                        g\bmod p=\begin{pmatrix}1&b\\0&d\end{pmatrix}
                                             \right\},\\
    \rho_t(G_P)&=\left\{g\in\rho_t(G_F):
                                      \det g\bmod p\text{ is a square}\right\}.
 \end{split}                                                              \tag{3}
$$
Use any lift basis with first residue vector a generator of $C$. In particular
$$
                 V_{t,l}^{G_P}=C
                 \quad\text{inside }V_{t,l}[p]=M \qquad(l\ge1).           \tag{4}
$$
For every $l$ the map
$$
                        H^1(F,V_{t,l})\longrightarrow H^1(P,V_{t,l})
                                                                            \tag{5}
$$
is injective. The same holds with $F,P$ replaced by $L,PL$. The results at $p$ include the potentially good cases, even when the local projective image is open.

## 1. Residual dihedral groups after adjoining the cyclotomic field

Let $D$ be the projective residual image over $F$. It is contained in the nonsplit dihedral normalizer. In either setting it contains a cyclic rotation group of order at least $(p+1)/6$ and a reflection. We give the local argument, which suffices also globally.

Use §1 of [the first derivative theorem](R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth.md). A good supersingular model is available over a tame extension of index $e\le6$, and a nonzero $p$-torsion parameter there has absolute valuation $1/(p^2-1)$. Thus inertia over the good-model field has image of order at least $(p^2-1)/e$ on the torsion, by the ramification index required for the parameter. Projectivization costs at most $p-1$. The original residual inertia is cyclic since its order is prime to $p$. Its projective order exceeds two, so it lies in the rotations since all elements outside the rotations are involutions. Frobenius conjugates this inertia by the $p$-th power, hence by inversion because rotation orders divide $p+1$. It is therefore a reflection.

The determinant square class of a projective matrix on $E[p]$ is well defined and equals the quadratic cyclotomic character by the Weil pairing. Thus $L_2\subset P$. Any cyclic prime-to-$p$ quotient of $\operatorname{Gal}(P/F)$ factors through $D$, whose abelianization has exponent two. Consequently $P\cap L=L_2$. Let $D^+$ denote the subgroup cut out by the square determinant condition. It contains a rotation group of order at least $(p+1)/12$ and a reflection: even locally, inertia has both determinant square classes by the full cyclotomic action on inertia, so we can multiply a reflection by a suitable inertia element.

The fixed space of $D^+$ on $\mathfrak{sl}_2(\mathbf F_p)$ under conjugation is zero. Indeed a rotation of order greater than two has nonsplit quadratic centralizer algebra, whose trace-zero part is a line, and a reflection negates that line. Since $|D^+|$ is prime to $p$, no submodule of this adjoint module has a nonzero trivial quotient.

## 2. Excluding the whole pro-p intersection

By the preceding intersection calculation,
$$
                     \operatorname{Gal}(PL/L)
                               \simeq\operatorname{Gal}(P/L_2).
$$
This group has no nonzero additive character to $\mathbf F_p$. Otherwise take a finite projective level through which such a character factors. The character must be nonzero somewhere on the principal kernel, since the residual quotient is $D^+$. Take the last congruence subgroup on which it is nonzero. Its restriction factors through the corresponding grade, a $D^+$-submodule of $\mathfrak{sl}_2(\mathbf F_p)$, and is invariant for conjugation. This contradicts §1.

Every nontrivial pro-$p$ group has a quotient of order $p$, by first taking a nontrivial finite quotient. Hence $PL\cap L(p)=L$, which proves (1). Over $L$ each $T_t$ has pro-$p$ image because its residual image is upper unipotent and the principal kernel is pro-$p$. Thus even their full compositum lies inside $L(p)$. Each determinant is cyclotomic, so each tower contains $L$, proving (2).

In particular the restriction to $G_P$ does not cause any additional relations among the receiving systems beyond the single determinant square class. More precisely the joint image is the subgroup of the joint image over $F$ fixing $L_2$. We do not assert that the receiving systems are independent of one another.

## 3. The full receiving image already occurs locally

It suffices to prove the first equality of (3) over $\mathbf Q_p$. The global image is then the same by the common residual shape. For the second equality use (2) for the individual receiver.

Write $\omega$ for the residual cyclotomic character. In a lift basis as in the statement the residual extension of $\mu_p$ by $C$ has class $\beta\in H^1(F,\mathbf F_p(-1))$, nonzero on wild inertia by [the residual model theorem](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md). The lower-left entry divided by $p$ modulo $p$ represents
$$
                    c_t=\Lambda_p[t]/q_p(t)\in H^1(F,\mu_p),
$$
nonzero locally at $p$ by [the rigidity theorem](R2119-rigidity-of-the-second-galois-layer-across-non-wieferich-auxiliary-levels.md). Both remain nonzero on $G_L$ by prime-to-$p$ restriction. On this subgroup they are ordinary additive characters, transforming under conjugation by the distinct weights $\omega^{-1},\omega$. In particular they are independent. The residual image is the full affine group by the nonzero upper entry and cyclotomic surjectivity.

Choose $\alpha\in G_L$ with $\beta(\alpha)=0$ and $c_t(\alpha)\ne0$. Then
$$
                   \rho_t(\alpha)=1+pX\bmod p^2,\qquad X_{21}\ne0.
$$
Take a commutator with an element lifting $\operatorname{diag}(1,d)$ for $d\ne1$. This gives a determinant-one element with first principal digit $Y$ of trace zero and $Y_{21}=(d-1)X_{21}\ne0$, using the order of the commutator with the diagonal element first. Conjugate by lifts of the upper unipotents. Writing $Y$ in the basis of the two elementary off-diagonal matrices and the trace-zero diagonal, the conjugates by $1+z E_{12}$ are
$$
               Y+z[E_{12},Y]-z^2 Y_{21} E_{12}.
$$
They span all trace-zero matrices by the nonzero lower entry and interpolation. Thus the determinant-one part of the image contains the full first principal grade of $\mathrm{SL}_2$. Successive $p$-th powers give the higher grades, and closedness gives the full first principal subgroup.

Also the determinant-one image contains lifts of every residual upper unipotent by commutators with diagonal lifts. Finally the determinant ranges over all $\mathbf Z_p^\times$ by cyclotomic surjectivity. Correcting first the residual upper entry at fixed determinant and then the determinant-one principal matrix proves (3).

The residual invariants over $P$ are exactly $C$. A point of order $p^2$ fixed over $P$ would reduce to a nonzero invariant vector in $C$, which cannot be fixed at height two by the lower principal elementary matrix $1+pE_{21}$ in (3). A fixed point of higher $p$-power order would give a fixed point of order $p^2$ by multiplication. This proves (4). In particular the local torsion bound used for corestriction can be made independent of both the level and the receiver.

## 4. Restriction in cohomology

For a cocycle with coefficients $V_{t,l}$ over $L$, its affine action together with the coefficient action factors through a finite $p$-group since the latter is a $p$-group over $L$. Thus the class is inflated from the maximal pro-$p$ quotient. The image of $G_{PL}$ in that quotient is the whole group by §2. Pullback along a surjection is injective in first cohomology for a module of the quotient, as follows directly by testing the coboundary equation. This proves the assertion over $L$. The same proof works for any finite $p$-primary module with pro-$p$ action over $L$. The assertion (5) now follows by injecting from $F$ to $L$ via prime-to-$p$ restriction. In particular an actual point class defined over $F$ cannot become zero in the indicated Kummer cohomology by passage up the projective tower.
