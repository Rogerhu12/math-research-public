# The full 137 angular product on a component group at a second prime

Keep the primitive integral Hamilton vector $\Phi$ of the original $137\times1$ comparison, in the representation $\Pi=\operatorname{AI}_{K/\mathbf Q}(\rho\eta^c)$, $K=\mathbf Q(i)$. Its level at 2, signed newvector at 137 and normalization are those of the 142-coordinate certificate. For $Q\equiv1\bmod8$, $G_Q=\mathbf F_Q^\times/\mu_4$ and $C_Q=\operatorname{Pic}(\mathbf Z+Q\mathcal O_K)$, the original table is

$$

 H_Q=\sum_{t\in C_Q}\eta(t)\Phi(tg_Q)[e(t)] .

$$

Here $e:C_Q\to G_Q$ is the original quotient of order two in its kernel, and $g_Q$ is its specified off-apartment neighbour. Both lifts of an angular label are kept. For $p^a\mid |G_Q|$, let $J:G_Q\to\mathbf Z/p^a$ be any additive logarithm. The evaluation $\sum J(e(t))\eta(t)\Phi(tg_Q)$ gives the two logarithms of the multiplicative product in the basis $1,i$, with $J$ applied to the original group $G_Q$.

For each such $p^a$, choose another prime $\ell\ne Q$, inert in $K$, with $\ell\equiv-1\bmod p^a$ and $\ell\equiv-1$ modulo a fixed multiple of $4\cdot137$ and the fixed auxiliary level used below. This is one reduced Dirichlet class for all sufficiently large $p$. In particular $\chi_{137}(\ell)=1$. Use the indefinite quaternion algebra of discriminant $2\ell$, maximal division level at $\ell$, with the same away-$\ell$ levels as the original Hamilton vector. At the fixed old places pass to a sufficiently small finite cover where $\Phi$ is a function. One may add a fixed projectively neat auxiliary congruence level at another prime to remove effective stabilizers of vertices and edges. The indices and determinant component group of these choices are bounded independently of $p,Q,\ell$. The following formula uses individual lifts to this cover and the *original* values of $\Phi$; it needs no averaging by a variable fibre size.

Write $\mathcal C_\ell$ for the geometric Néron component group of the Jacobian, taking the product over connected components if necessary. There is an explicit character $\Lambda_\Phi:\mathcal C_\ell\to\mathbf Z[i]/p^a$, and a weighted degree-zero divisor $D_{Q,J}$ of CM points on this Shimura curve with coefficients localized at $p$, for which

$$

 \Lambda_\Phi\big(\operatorname{sp}_{\ell} D_{Q,J}\big)
    =\sum_{t\in C_Q}J(e(t))\,\eta(t)\Phi(tg_Q)
       \quad\bmod p^a .                                               \tag{1}

$$

Use arbitrary integer lifts of $J$ in defining the divisor. The equality and its left side as evaluated by $\Lambda_\Phi$ are independent of these lifts. The character is extended linearly when the divisor has coefficients. No descent of $D_{Q,J}$ to $K$ modulo $p^a$ is required here.

**The actual graph character.** In Cerednik–Drinfeld uniformization at $\ell$, the group acting on the upper half-plane comes from the definite quaternion algebra of discriminant 2. This is the Hamilton algebra used to construct $\Phi$. On any geometric component its reduction graph is the quotient of the Bruhat–Tits tree by the uniformizing arithmetic group of even determinant valuation. Keep the usual parity label, so the two classes of vertices correspond to the two copies of the definite vertex set. In adelic uniformization this label can equivalently be recorded by the parity of the valuation of the determinant of a representative of the lattice relative to the discrete uniformization index. Simultaneous rational left multiplication changes both parities by the same amount. Away-$\ell$ Hecke translations preserve this label.

At an even vertex represented by the lattice $g_\ell\mathbf Z_\ell^2$ and away-$\ell$ level $g^{(\ell)}$, put $f(v)=\Phi(g_\ell,g^{(\ell)})$. Put $f(v)=0$ on the odd part. This is well-defined: the original local vector is spherical, its central character is unramified at $\ell$ and trivial on the scalar $\ell$, and it has the requisite rational left invariance. The parity is normalized to be even at the old CM parent. Set $\Delta f(v)=(\ell+1)f(v)-\sum_{w\sim v}f(w)$, counting geometric edges with their full multiplicities. At an even vertex all neighbour values are zero. At an odd vertex the neighbour sum is the original unnormalized spherical $T_\ell$ applied to $\Phi$ (or its transpose, differing by the central unit). Its eigenvalue is exactly zero since $\ell$ is inert. Thus

$$

                         \Delta f=(\ell+1)f

$$

over $\mathbf Z[i]$. On the neat cover the nodes have thickness one. The monodromy description gives $\mathcal C_\ell=\operatorname{Div}^0(V)/\Delta \mathbf Z[V]$ on each connected graph, with the usual specialization of a smooth section to its vertex. Pairing a divisor with $f$ descends to this quotient modulo $p^a$, by symmetry of the graph Laplacian. This is the specified character, without a multiplicity-one normalization or an unidentified unit.

**The actual CM inputs.** The field $K$ embeds into the indefinite algebra of discriminant $2\ell$, since both ramified places are nonsplit, and into the definite uniformizing algebra. Fix the latter embedding to be the original Gaussian torus. At the away-$\ell$ places the two algebras are identified with matching Gaussian embeddings, by local conjugacy; the old levels and $g_Q$ are transported with the embeddings. In the Drinfeld upper half-plane choose one of the two fixed points of the unramified quadratic torus $K_\ell^\times$. It reduces to its unique fixed vertex, that of $\mathcal O_{K,\ell}$, in the smooth locus. Concretely the corresponding residue direction is defined over $\mathbf F_{\ell^2}$ and lies outside the rational directions indexing nodes. Choose the even copy of this vertex. Attach the away-$\ell$ label $tg_Q$ to this fixed point to get the genuine CM point $x_t$. This is the uniformizing description of reduction of optimal CM embeddings used by Bertolini–Darmon, §8 before (61). Finer old level may refine the old field or conductor by a fixed factor. It does not alter the prime $Q$ label. One may take representatives $t$ supported at $Q$, with $Q$-component a split torus unit: the class number of $K$ is one and the projective ring-class group here is the quotient of the local unit group by central and global units. Both primitive torus characters and all repeated contributions are evaluated in the coarser original table. In particular

$$

                         f(\operatorname{red}_\ell x_t)=\Phi(tg_Q).

$$

For a degree-zero divisor, fix an inert prime $r$ away from the level, $Q,\ell,p$, independent of all sufficiently large varying primes (exclude the one equality $Q=r$ or $\ell=r$). Take a fixed $k\ge1$ such that $T_r^k$ preserves each determinant component. This is possible since its determinant translation has order dividing the finite fixed-level determinant quotient: the reduced norm of the maximal unit group at the variable division place is $\mathbf Z_\ell^\times$. After fixing the parity convention, $T_r$ acts only on the away-$\ell$ label. The divisor

$$

        d_t=[x_t]- (r+1)^{-k}T_r^{\,k}[x_t]

$$

has degree zero on every component. Its denominator is fixed and prime to every sufficiently large $p$. The away-$\ell$ correspondence with full neighbour multiplicities commutes with reduction. Since $T_r\Phi=0$ and its transpose also kills $\Phi$, one has $f(\operatorname{red}_\ell d_t)=\Phi(tg_Q)$ term by term. Take $D_{Q,J}=\sum_t J(e(t))\eta(t)d_t$, which proves (1). Fine lifts differing by an old level change compatible with the signed vector give the same weighted evaluation. This statement only concerns that evaluation; the divisor itself can depend on the lifts.

The general geometry here is classical. Bertolini–Darmon, *Iwasawa’s Main Conjecture for elliptic curves over anticyclotomic $\mathbf Z_p$-extensions*, Ann. of Math. 162 (2005), §§5.2–5.5, Prop. 5.4, the matrix in the proof of Prop. 5.13, and §8 up to (61), give the tree, component groups and reduction of toric points. The simple Laplacian computation keeps the old $\Pi$-vector, the two old local types, the split angular $Q$, and the indicated parity at the auxiliary $\ell$. It does not invoke that paper's one-dimensional admissible-prime comparison. In fact $a_\ell(\Pi)=0$ forces $\ell=-1\bmod p$ for Steinberg level raising, and the untwisted-over-$K$ wording must account for $\eta$: after twisting, the $K_\ell$-Frobenius scalar is $(-\chi_{137}(\ell)\ell)\eta((\ell))=-\ell=1\bmod p$. The finite and singular local spaces both have two dimensions over the residue coefficient field.

The right side of (1) is the original angular logarithm with all its individual labels. Its image lies on the $\ell$-new indefinite curve. Comparing it with the fixed $E_{137}$ marked Hecke divisor whose reciprocal evaluates to $Z_Q$ requires a global compatibility of the two classes. In particular a literal characteristic-zero quotient from this $\ell$-new Jacobian onto the $\ell$-spherical $\Pi$ is unavailable. The equality (1) does not give $B_{\mathrm{Im},Q}^{\,4}=Z_Q$, even modulo $p$-th powers.

[Original source, §§5 and 8](https://www.math.mcgill.ca/darmon/pub/Articles/Research/27.Main-conjecture/pub27.pdf)


The original vector and all its normalization are fixed in [R108's integral certificate](R108-supplement-the-primitive-gaussian-brandt-vector-and-exact-calibration.md). The other geometric scalar referred to in the last paragraph is constructed in [R114](R114-a-fixed-marked-hecke-correspondence-for-the-original-miller-value.md), and its required nonpower auxiliary supply is [R112](R112-auxiliary-primes-detecting-the-fixed-generalized-jacobian-point.md). The comparison between these two geometric scalars is not a consequence of (1).
