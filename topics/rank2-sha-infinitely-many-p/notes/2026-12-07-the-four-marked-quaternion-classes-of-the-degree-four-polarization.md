# The four marked quaternion classes for the degree-four polarization

Put $K=\mathbb Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, and $E_B:y^2=x^3+B$. The polarization $\operatorname{diag}(34,4)$ of the [two-variable six-sigma section](2026-12-07-the-auxiliary-torus-signs-and-the-even-negative-second-moment.md) has special unitary group $\mathrm{SL}_1(B)$ for $B=(-3,-34)$. Indeed the norm coefficient $4/34$ differs from $34$ by the norm of $1/17$. The distinction between marked and unmarked ideal classes can be computed exactly here.

## Four right ideals and the direction of every edge

Write $B=K+Kj$, $j^2=-34$, $jx=\bar xj$. Its norm form is $N(x)+34N(y)$. The inert primes 2 and 17 have odd norm-coefficient valuation. At the ramified prime 3 the unit $-34$ reduces to the nonsquare $2$. At infinity the algebra is definite. The other finite primes are split. The order $R=\mathcal O_K+\mathcal O_Kj$ has reduced discriminant $3\cdot34$, hence is maximal. The rational Eichler class formula gives $h=32/12+4/3=4$, with zero order-four elliptic term.

Use the embedding $\omega\mapsto w\equiv2\bmod7$. The split matrix of $x+yj$ is
$$
\begin{pmatrix}x(w)&-34y(w)\\y(-1-w)&x(-1-w)\end{pmatrix}.
$$
The matrix attached to $(a,b,c)$ is $\bigl(\begin{smallmatrix}a&b\\0&c\end{smallmatrix}\bigr)$, and $I(a,b,c)$ is the right ideal of integral elements whose two columns belong to its column lattice at 7. At other places it equals $R$. Its ideal norm is $ac$. The four representatives, in order, are $(1,0,1),(7,1,1),(7,3,1),(49,8,1)$. Their left orders have $6,2,2,6$ units. For an index-seven sublattice $I$ of a representative, the [exact certificate](../scripts/certify_degree_four_marked_quaternion_classes.mjs) searches $\gamma\in R$ with $N\gamma=N(I)N(J)$ and $\gamma J\subseteq N(J)I$. Equal norms then give equality, so the directed transport is $\gamma/N(J)$ from $J$ to $I$. Conversely, any equivalence has this form since $N(J)R\subset J$. All elements within the positive norm bound are exhausted. Hensel precision $7^6$ exceeds all lattice congruence moduli used. The 32 individual transports give the unmarked matrix
$$
\begin{pmatrix}2&3&3&0\\1&2&4&1\\1&4&2&1\\0&3&3&2\end{pmatrix},
$$
with eigenvalues $8,2,-2,0$.

## The original sextic type

For both $E_{17}$ and $E_{17^5}$, the inertia types at $2,3,17$ give the unramified-quadratic depth-zero parameters. Their residue characters, up to individual conjugation, have orders $3,4,6$. At 2 and 17 these are the primitive cubic and the sextic of the inert quadratic field from the CM Hecke character. At 3 the inducing field $K_3$ is ramified, and the restriction to its tame inertia is quadratic. A tame inertia generator for $\mathbb Q_3$ consequently has square acting as $-1$. Frobenius interchanges the two characters of order four. This gives the same unramified-quadratic parameter description at 3. In the depth-zero Jacquet–Langlands construction the restriction to maximal-order units consists of the two conjugate residue characters. The rectifying unramified character has no effect on these restrictions.

Choose characters at 2, 3 and 17 by labeling $\omega\in\mathbb F_4^\times$ by $\omega$, $1+j\in\mathbb F_9^\times$ by $i$, and $u\in\mathbb F_{289}^\times$ by the lift of $u^{48}$ in $\mu_6$. Reduction at 3 sends $\omega$ to $1$, and $j^2=-1$ there. At 2 and 17 reduction sends $x+yj$ to $x$. The rational units act trivially. The two stabilizers of order six have nontrivial restriction at 2 and trivial restriction of their cubic part at 3 and 17. For the nonprincipal order-six stabilizer this follows also by conjugating its order-three generator locally into $\mathcal O_K$ (the two conjugate cube roots give the same conclusion). Only the middle two classes support marked functions. Using the character of each directed transport gives
$$
T_7=\begin{pmatrix}-2&3\omega^2\\3\omega&-2\end{pmatrix}.
$$
The script works in $\mathbb Z[X]/(X^4-X^2+1)$ and checks $X^2+4X-5$ for each of the eight choices of conjugation. In the displayed labeling $(1,-\omega)$ has eigenvalue $-5$, and $(1,\omega)$ has eigenvalue $1$. Direct point counts over $\mathbb F_7$ distinguish them as $E_{17}$ and $E_{17^5}$ respectively. Each global transfer contributes in this space by its local types, so $(1-T_7)/6$ is the marked $E_{17}$ projector.

At both inert division places $2,17$, $\mathcal O_{K_\ell}^\times$ surjects onto $\mathbb F_{\ell^2}^\times$. Neither constituent is trivial on this group. Thus the local $K_\ell^\times$-toric functional with trivial character vanishes on the whole transferred representation. This prevents the four-class computation alone from furnishing the original ordinary anticyclotomic toric period. It does not address the order of that period or the finiteness of a usual Tate–Shafarevich primary group.

The class formula and the depth-zero local parametrization can be checked respectively in [Kirschmer–Voight, §5](https://www.math.rwth-aachen.de/~Markus.Kirschmer/papers/quatideal.pdf) and [Bushnell–Henniart, *Explicit functorial correspondences for level zero representations of p-adic linear groups*](https://www.sciencedirect.com/science/article/pii/S0022314X10002337).
