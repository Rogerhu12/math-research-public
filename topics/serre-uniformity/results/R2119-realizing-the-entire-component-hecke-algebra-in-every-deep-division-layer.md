# The entire component Hecke algebra on each deep primitive division layer

Let $p>73$ and let $P$ be an actual non-CM rational nonsplit-normalizer marking on $E/\mathbf Q$ at $p$. Let $r\ne p$ be any prime at least five with full projective image on $E[r]$. One can take $r=13$ for every sufficiently large actual $p$ by §1 of [the fixed thirteen argument](R2119-a-growing-integral-eisenstein-quotient-on-the-level-thirteen-free-standard-part.md). Write $J=\operatorname{Jac}(X_{\mathrm{ns}}^+(p))$, $g_0=g(X_0(p))$, $M_k=\mathbf Q(\mathbf P(E[r^k]))$. Use $\mathcal L_k=\mathbf P^1(\mathbf Z/r^k)$ for the cyclic subgroups of order $r^k$, with parent map $A\mapsto rA$. Let $P_A$ on the original $X_{\mathrm{ns}}^+(p)$ be the target under $E\to E/A$ with transported $p$-marking.

Let $\Lambda_k=\ker(\mathbf Z[\mathcal L_k]\to\mathbf Z[\mathcal L_{k-1}])$ for $k\ge2$. Its generators are differences of children of a common parent. Write $V_k$ for the $\mathbf Q$-span of all good Hecke translates of the images of $\Lambda_k$ in $J(M_k)\otimes\mathbf Q$.

**Theorem (proved).** There is an absolute constant $C$ such that for all
$$
                  k\ge3,\qquad r^{(k-2)/2}> C(k+1)p,
$$
the integral unital image of the good Hecke operators $T_q$, $q\ne p$, on $V_k$ surjects compatibly onto the entire algebra $R_p$ on [the component quotient](R2119-the-full-supersingular-relation-for-tame-isogeny-targets.md) $C_p$. This realizes every mod-two good-Hecke eigensystem of level-$p$ cusp forms in the characteristic-zero support of the actual primitive layer. Moreover
$$
                      \dim_{\mathbf Q}V_k\ \ge\ (r^k-r^{k-2})g_0 .
$$
For $n\ge k_0$ and a field $L_n$ of definition of a single cyclic order-$r^n$ subgroup, the primitive layers $k_0\le k\le n$ alone give
$$
           \operatorname{rank}J(L_n)-\operatorname{rank}J(\mathbf Q)
                         \ \ge\ (n-k_0+1)g_0,
$$
where $k_0$ is any threshold beyond which the displayed condition on $k$ holds, including at $k_0$. For fixed $r$ one can take $k_0=2\log_r p+O(\log\log p)$. No condition on the Merel sum is needed.

## 1. Exact integral generation by the differences of siblings

Let $S$ be the geometric supersingular vertices in characteristic $p$, put $w_i=|\operatorname{Aut}E_i|/2\le3$ and $h_*=\sum_i 1/w_i=(p-1)/12$. Fix a source vertex $i$ and let $N_d(i,j)$ count cyclic subgroups of order $r^d$ with target vertex $j$. The Brandt operators counting all subgroups satisfy the usual Hecke recurrences; the cyclic operator for $d\ge2$ is $T_{r^d}-T_{r^{d-2}}$. Indeed the noncyclic subgroups of order $r^d$ contain all of $E[r]$ and are in bijection with the subgroups of order $r^{d-2}$ via $[r]$. The only noncuspidal eigenspace on the full Brandt module is the constant function. The Jacquet–Langlands correspondence and the weight-two Ramanujan bound give, uniformly in the two vertices and $d\ge1$,
$$ w_j N_d(i,j)=\frac{(r+1)r^{d-1}}{h_*}
                         + O((d+1)r^{d/2}). $$
In more detail, on every cuspidal eigenline $|a_{r^d}|\le(d+1)r^{d/2}$. Use the self-adjoint inner product with weights $1/w_i$ and $w_i,w_j\le3$ to pass from the spectral bound to the displayed matrix entry. The constants are absolute, also for varying $r$. We use the prime-level supersingular Hecke correspondence as in M. Emerton, *Supersingular elliptic curves, theta series and weight two modular forms* (2002), and P. Deligne, *La conjecture de Weil I* (1974), for the Ramanujan bound.

At a fixed vertex $j$, prescribe two distinct outgoing $r$-lines $b_1,b_2$ in a fixed model $E_j$. Set $d=k-1$. Count cyclic isogenies of degree $r^d$ into this fixed $E_j$ modulo postcomposition by the central sign; there are $w_j N_d(i,j)$. If the dual kernel of the last step is a prescribed $b\subset E_j[r]$, each such isogeny factors uniquely through the fixed dual of $\phi_b:E_j\to E_j/b$ and a cyclic degree-$r^{d-1}$ isogeny to $E_j/b$, all modulo the common sign. Indeed composing with $\phi_b$ gives the latter isogeny times $[r]$, by uniqueness in the isogeny category; the chain obtained by truncating the original cyclic chain is cyclic. Thus at most $w_{j_b}N_{d-1}(i,j_b)$ of the counted isogenies have this forbidden final line, where $j_b=j(E_j/b)$. Framing the targets modulo the sign is what removes any extra multiplicity at $j=0,1728$.

The combined main terms for $b_1,b_2$ are $2/r$ times the incoming main term. The displayed bound on $k$ therefore leaves an isogeny whose forbidden backward edge is neither $b_1$ nor $b_2$. Appending either line now gives a cyclic order-$r^k$ isogeny; the two kernels have the same parent. The specialization of the corresponding sibling difference, as a vector on $S$, is $[j_{b_1}]-[j_{b_2}]$. Paths and kernels may be lifted back to the original elliptic curve through prime-to-$p$ good specialization, after passing to a field of good reduction if needed.

All differences of endpoints of two-edge walks have thus been obtained. They generate the full lattice $B^0=\operatorname{Div}^0(S)$. The undirected $r$-isogeny graph is connected and nonbipartite: the trivial eigenvalue $r+1$ of its adjacency operator is simple, and $-(r+1)$ is absent by the same cuspidal spectral bound. In a connected nonbipartite graph every pair of vertices is connected by an even length walk, so telescope in pairs of edges. Loops and parallel edges cause no change.

## 2. Specialization and torsion

The specialization theorem linked above shows that at a single place over $p$ these actual differences map onto $C_p$. In particular the assertion does not require the line field to be unramified. The integral good-Hecke span of the differences still maps to $C_p$, equivariantly. By [the projective tower torsion theorem](R2119-no-new-torsion-in-any-full-projective-auxiliary-tower.md), $G_k=\operatorname{Gal}(M_k/\mathbf Q)=\mathrm{PGL}_2(\mathbf Z/r^k)$ and all torsion of $J(M_k)$ is rational.

For $G_k=\mathrm{PGL}_2(\mathbf Z/r^k)$ one has $(\Lambda_k)_{G_k}=0$ integrally. Indeed the stabilizer of a parent induces the full affine group on its $r$ children: take its lifts in the chart $t=t_0+r^{k-1}u$ and use translations by $r^{k-1}c$ and arbitrary unit dilations about $t_0$. For any pair of children fix a third child and send the first to the second. Their difference is $(g-1)$ of another sibling difference.

Let $F$ be an integral polynomial in the good operators annihilating $V_k$. Then $F$ sends the actual differences to torsion. The map $\Lambda_k\to J(M_k)_{\rm tors}$ so obtained is $G_k$-equivariant, with trivial target action. Thus it is zero integrally by the coinvariant calculation. Consequently $F$ annihilates $C_p$ by §1. This proves the claimed surjection of image algebras.

## 3. Dimension and the primitive Galois representation

By [the integral good image theorem](R2119-the-integral-good-hecke-image-on-the-full-component-quotient.md) the target algebra acting modulo two has dimension $g_0$ and is the full cuspidal prime-level Hecke algebra modulo two. Hence the rank over $\mathbf Z$ of the image on $V_k$ is at least $g_0$. Each residual system in that target lifts to a characteristic-zero system on $V_k$ by lying over for the integral closure of this finite torsion-free order in its rational algebra.

Finally $\Lambda_k\otimes\mathbf Q$ is absolutely irreducible of dimension $r^k-r^{k-2}$. In fact the stabilizer of a line has exactly $k+1$ orbits on $\mathcal L_k$, distinguished by how far the lines agree modulo successive powers of $r$. Transitivity within each stratum follows from the usual upper triangular stabilizer: lines with invertible second coordinate are translated arbitrarily, while on lines reducing to the fixed line a unit diagonal changes their slope by any unit. The permutation representation thus has endomorphism algebra of complex dimension $k+1$. Its $k+1$ nonzero, pairwise orthogonal natural layers from all depths $0,\ldots,k$ consequently must be irreducible and nonisomorphic. Each occurs once in the permutation representation.

The module $V_k$ is a quotient of the tensor product over $\mathbf Q$ of the rational Hecke algebra with $\Lambda_k\otimes\mathbf Q$. The algebra is a product of fields and commutes with $G_k$. In each surviving factor $K_f$, absolute irreducibility yields precisely one copy of $\Lambda_k\otimes K_f$. Thus the rational dimension equals $(r^k-r^{k-2})$ times the rank of the integral Hecke order acting on $V_k$. For $L_n$, take invariants under a single line stabilizer, which has a one-dimensional invariant line in every layer by multiplicity one and Frobenius reciprocity. Distinct primitive layers remain nonisomorphic after inflation to $G_n$. None has a $G_n$-invariant vector. This proves both lower bounds.
