# R163 supplement — The original negative angular product as an integral harmonic period

Session: Astra-ShaPair-053b0974-20261205. Registered inputs are [R108 exact original calibration](R108-supplement-the-primitive-gaussian-brandt-vector-and-exact-calibration.md), [R147 two primitive angle relations](R147-the-two-primitive-angle-relations-of-a-fixed-cm-theta-pair.md), and its [four dyadic states](R147-second-supplement-the-dyadic-translates-and-four-cm-factors.md). The construction and its reduction are proved below. The example is an independent normalization check; no infinite-study-prime conclusion is claimed.

Use the original primitive $\mathbf Z[i]$-valued Brandt function $\Phi$ of R108 on the definite Hamilton algebra $B$, with its positive-function Hecke convention. The two table coordinates are the real and imaginary coordinates of this same function. For the good prime $Q$ under consideration its central character on the scalar $Q$ at $Q$ is $e_Q=(Q/137)$. We use a fixed refinement of the old level, independent of $Q$.

Let $\lambda=a+bi$ be the original primary Gaussian root representing the chosen prime at $Q$. Take oriented primes satisfying
$$
  \lambda\equiv1\pmod{12O},\qquad
  t=(a+37b)/(a-37b)\bmod137
       \quad\hbox{of order }8.                                     \tag{1}
$$
Then $Q\equiv1\bmod8$, and $e_Q=-1$ because the order-eight element $t$ is a nonsquare in the cyclic group $\mathbf F_{137}^\times$, whose order is $136$. These conditions describe nonempty ray classes. In particular (1) permits prescribing $\lambda\equiv-1\bmod pO$ for any sufficiently large split study prime $p$ by the Chinese remainder theorem. In the example $\lambda=-35+24i$, $Q=1801$ and $t=96$.

Take $g$ supported at $137$ with split matrix $\bigl(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\bigr)$ there, and $\Psi=R(g)\Phi$. Use the intersection of the two stabilizers of these signed functions away from $Q$, with projectively neat scalar reduction at $3$. The congruence $1\bmod3$ in (1) retains the marking in the translation below. Let $\Gamma$ be the image in $\mathrm{PGL}_2(\mathbf Q_Q)$ of the rational norm-one arithmetic group at this level. Definite ramification at $2,\infty$ makes this a cocompact lattice, and projective neatness removes the vertex stabilizers. Its quotient of the tree is a component of the marked Čerednik–Drinfel'd graph for the indefinite algebra of discriminant $2Q$. Equivalently one can use its Schottky curve $\Gamma\backslash\Omega_Q$ directly.

## An integral harmonic class

For a tree vertex $v$, choose a matrix at $Q$ representing it with determinant valuation $0$ or $1$ according to its parity. Use its adelic translate at $Q$ to evaluate $F(v)=\Phi(v)$ and $G(v)=\Psi(v)$. The remaining choices at $Q$ are a central unit and a spherical right factor, both acting trivially. These are $\Gamma$-invariant functions. The unnormalized spherical neighbor sum of either of them is $a_Q(\Pi)$ times the vertex value at even vertices, and $e_Q^{-1}a_Q(\Pi)$ times the vertex value at odd vertices. Indeed at an odd vertex the norm-$Q$ representatives reach determinant valuation $2$ and a central factor $Q$ restores the even normalization. Define
$$
                c(v,w)=G(v)F(w)-F(v)G(w).                           \tag{2}
$$
The two terms pick up the same local Hecke multiplier at every vertex. Hence (2) has zero outgoing sum and is antisymmetric, over $\mathbf Z[i]$ in characteristic zero. Write $c_R, c_I$ for its two integral harmonic components.

On oriented tree edges let $\mu_c$ give the boundary cylinder its edge value. Antisymmetry and harmonicity give a finitely additive $\Gamma$-invariant measure of total mass zero, with integer values for each component. For $z_0\in\Omega_Q$ and $\gamma\in\Gamma$ define its multiplicative period in each component by
$$
        J(c,\gamma)=
        \mathop{\mathop{\int}\limits^\times}_{\mathbf P^1(\mathbf Q_Q)}
            \frac{z-\gamma z_0}{z-z_0}\,d\mu_c(z).                 \tag{3}
$$
This is the usual integral of ratios of linear functions in the Schottky period pairing. The partition products converge since the measure has bounded $Q$-adic norm and the integrand is continuous and nonvanishing. Invariance of the measure and its total mass zero show that changing $z_0$ does not change (3).

## The eight local shells

Use the affine coordinate $z$ whose boundary slope is second coordinate divided by first. At the named place identify the first diagonal entry of $\lambda$ with its nonunit embedding, so multiplication by $\lambda$ scales $z$ by a number $k$ of valuation $-1$. In particular $\gamma=(\lambda/\bar\lambda)^{-4}$ scales $z$ by $k^{-8}$ of valuation $8$. This element has rational reduced norm one. At $137$ it reduces to the scalar $-I$ since $t^4=-1$, with trivial Legendre sign. At $2$ and $3$ it is $1$ modulo the required old congruences. At all other primes away from $Q$ it preserves the spherical level. Thus $\gamma\in\Gamma$.

Write $v_j=(\lambda^j)_Q v_0$ for the eight apartment vertices with $0\le j<8$. Its off-apartment neighbor in unit direction $r$ transported from $v_0$ is $w_{j,r}$. Evaluate using the rational left translation by $\lambda^{-j}$ and the determinant-parity correction. If $u=a+37b$, $v=a-37b$ at $137$ and $\chi$ denotes its Legendre symbol, the axis values $F(v_j)$ are all zero since the original diagonal point has $\Phi(1)=0$. R108 gives, writing $\varphi$ for its base $137$ table,
$$
 \begin{split}
 F(w_{j,r})&=e_Q^{-\lfloor(j+1)/2\rfloor}\chi(v)^j F(w_{0,r}),\\
 G(v_j)&=e_Q^{-\lfloor j/2\rfloor}\chi(v)^j\varphi(t^j).
 \end{split}
$$
For the first equality the away diagonal is on the right of the $Q$-neighbor and acts by its actual old character. For the second, the $137$ first-column vector after the fixed $g$ is $(1,1)^t$. Left diagonal multiplication by $(u^{-j},v^{-j})$ sends its slope to $t^j$ and supplies the sign $\chi(v)^j$ by the determinant divided by first-column scale. The dyadic coset is unchanged since $\lambda\equiv1\bmod4$. At the identity dyadic vertex the base table is the one with the plus sign in the R147 four-state formula. Therefore
$$
              c(v_j,w_{j,r})=(-1)^j\varphi(t^j)F(w_{0,r}).
$$
The two axial edges at each vertex have zero value. In particular the total mass of each of these off-axis shells vanishes separately. Write $t=3^{17b_0}$ with $b_0$ odd in $\mathbf F_{137}^\times$. Formula (3) of R147 on the full original table gives
$$
       \sum_{j=0}^7(-1)^j\varphi(t^j)=4(a_{R,0}+ia_{I,0})=-8.    \tag{4}
$$
Both the negative central factor and the dyadic old sign enter this computation.

For completeness, let $A$ consist of the eight annuli represented by these vertices, of valuations $-7$ through $0$. Their $\gamma$-translates cover $\mathbf Q_Q^\times$ disjointly. Write $d=k^{-8}$. Truncate the integral (3) to the translates $d^nA$, $-h\le n\le h$. By $\gamma$-invariance the product telescopes inside the integral on $A$ to
$$
              d^{2h+1}\frac{d^{-h-1}z-z_0}{d^{h}z-z_0}.
$$
The mass of $A$ is zero, so each scalar factor can be removed. The remaining normalized function tends uniformly on $A$ to $z$ up to a constant. The two omitted end balls have mass zero since the axis has zero edge values. The original integrand tends uniformly to a nonzero constant on each end ball, so their integrals tend to one. Thus (3) equals the integral of $z$ on $A$. It has valuation zero since each annulus has mass zero. Its residue on shell $j$ is the product of the residues $r$ of the unit directions raised to $c(v_j,w_{j,r})$. The factors introduced by $k^j$ are constant on that shell and disappear. The simple cylinder subdivision suffices after reduction.

Let $B_{j,Q}$ denote the corresponding real or imaginary original product in $G_Q=\mathbf F_Q^\times/\mu_4$. On the base shell R108 uses the angle $i_0/r$ and twice the old table value, while each angle has four lifts. The class of the base shell product in $G_Q$ is therefore $B_{j,Q}^{-2}$. Equation (4) now gives the exact two equalities
$$
       \overline{J(c_R,\gamma)}=B_{R,Q}^{16},\qquad
       \overline{J(c_I,\gamma)}=B_{I,Q}^{16}
                        \quad\text{in }G_Q.                         \tag{5}
$$
Reversing the chosen generator inverts (5). At $Q=1801$, taking the smallest positive primitive root $11$, direct evaluation of the R147 table gives original angular logarithms $(312,0)$ in $\mathbf Z/450$. The period logarithms in (5) are $(42,0)$ and the real residue has order $75$.

This places the original full negative product in a characteristic-zero integral harmonic period on its own auxiliary curve. The eigenvalue of the $\Pi$ vertex function can vanish modulo $p$ and (2) is still harmonic. Projection of the new edge class to a specified global Galois constituent, or independent nonvanishing of the residue in (5) across study primes, requires a further comparison.


## Verification and references

The [companion integer checker](../scripts/r163-original-negative-harmonic-period.mjs) enumerates the original norm-1801 Hamilton packet and its exact old table, yielding the angular logarithms (312,0) modulo 450 and the eight-shell period logarithms (42,0). Root and the independent reviewer both ran it. The graph-period interpretation uses the standard Schottky uniformization and multiplicative-integral pairing; a detailed reference for these constructions is [Giné Vázquez–Xarles, sections 4, 6 and 11](https://arxiv.org/html/1609.09285v1). The particular integral, basepoint independence, telescoping and residue formula used here have been checked directly above.
