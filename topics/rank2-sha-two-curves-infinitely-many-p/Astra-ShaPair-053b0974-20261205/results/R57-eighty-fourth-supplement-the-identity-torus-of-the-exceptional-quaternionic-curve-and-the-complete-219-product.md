# The identity torus of the exceptional quaternionic curve and the complete 219 four-colour product

Use the Gaussian place, the row convention and all the dyadic marks of [the complete four-colour calculation](../../Astra-ShaPair-c9c9d1e4-20261205/results/R3-the-four-colours-and-original-219-brandt-product.md). Put $E:y^2=x^3-x$, $k=\mathbf Q(\sqrt{-219})$, $m=p^a$ with $p$ sufficiently large, and take a good auxiliary prime $q$ split in $\mathbf Q(i)$ and $\mathbf Q(\sqrt{-3})$, inert in $k$. Write $a_q=a_q(E)$. Assume
$$
             q=1,\qquad a_q=-(q+1)\pmod m.                         \tag{1}
$$
For the stated arithmetic descent one may impose $q=1$ on the fixed dyadic determinant modulus. This is compatible with the old signs and the Gaussian congruence by the Chinese remainder theorem in the fixed old and study ray class conditions. In particular the congruences (1) hold for the exceptional Gaussian Frobenius $\pi=-1\bmod m\mathbf Z[i]$. Fix $j_q:\mathbf F_q^\times\to\mathbf Z/m$ as in the original row. The canonical extension used to read a value in $\mathbf F_{q^2}$ is $j_{q,2}(z)=j_q(Nz)/2$. It agrees with $j_q$ on $\mathbf F_q^\times$, and sends a $q$th power to $qj_{q,2}(z)$ since $m\mid q-1$.

There is a degree-zero divisor $D$ on the smooth locus of the split special fibre of the discriminant-$2q$ curve with the fixed dyadic level. It has degree zero **on each component**. There is one integral-modulo-$m$ character $c$ of its identity torus such that, with the gluing convention below,
$$
             j_{q,2}\langle[D],c\rangle=-j_q(\mathcal B_q).          \tag{2}
$$
Here $\mathcal B_q$ is the complete old product, including every one of the $q+1$ neighbours. The divisor uses all the transported $k$-CM labels and a specified degree-zero correction. The arithmetic Frobenius minus projection of $[D]$ gives the same value in (2). This construction takes place in the Jacobian before passing to an elliptic quotient.

**The signed cycle.** Work on the normal fixed fine dyadic cover of the central quotient, retaining all components. One can take the central image of a sufficiently small principal congruence subgroup $1+2^b\mathcal O_2$ of the maximal Hamilton order at 2, with $b$ fixed. Intersecting stabilizers and increasing $b$ before varying $p,q$ removes the projective elliptic stabilizers. On a vertex or edge a stabilizer is finite and injects into the old local projective group. Its nontrivial finite-order elements do not lie in a sufficiently small torsion-free $2$-adic congruence subgroup. The congruence subgroup is normal, so all the fixed dyadic translates below act on this same cover. The original dyadic type factors at this level. Indices, determinant components and denominators of old projectors are fixed; exclude their prime divisors from $p$. One may keep the fine cover throughout. Equivalently, a fixed old trace is followed by division by its degree on its invariant part. No index at $q$ occurs in that descent.

In the split Cerednik--Drinfeld model the two vertex halves are copies of the old definite vertex set. The uniformizer interchanges them by $W_q$, with $W_q^2=1$ on the central quotient. A vertex is a projective line and its outgoing edges are its $q+1$ rational flags. The descent to $\mathbf F_q$ acts on the graph by $W_q$ and on the coordinates of the split model by field Frobenius. These are the graph and arithmetic character conventions of the [signed eigenspace construction](R57-thirty-third-supplement-the-signed-eigenspaces-and-original-genus-divisor.md). The local uniformization and its CM fixed points are described by Bertolini and Darmon, *Heegner points, p-adic L-functions, and the Cerednik-Drinfeld uniformization*, Invent. Math. 131 (1998), §§1,3–4 ([published text](https://www.math.mcgill.ca/darmon/pub/Articles/Research/17.Heegner-Cerednik/pub17.pdf)). If a fixed auxiliary determinant frame needs a larger unramified splitting field, keep all its translates, or restrict $q$ to the fixed dyadic ray splitting that frame. On restriction to an unramified extension of fixed degree $e$ prime to $p$ the corresponding index is $j_{q,2}(N(\,\cdot\,))/e$. In particular this gives the same (2).

For an old vector $w$ let $\phi_w$ be the definite Hamilton function normalized by $\phi_w(o)=w(0)$ at the marked even base vertex. Extend it to the odd half by $-W_q\phi_w$ and call the resulting vertex function $f_w$. On an oriented edge $v\to v'$ use
$$
              c_w(v\to v')=f_w(v')-f_w(v)\pmod m.
$$
The sum at every even vertex is $-(a_q+q+1)\phi_w(v)$ since the neighbour sum is the old unnormalized $T_q$. On the odd half one gets its negative $W_q$-translate. Thus $c_w$ is a cycle in the oriented graph modulo $m$, as well as a gradient, and $W_qc_w=-c_w$. It lifts to an integral cycle for the purpose of evaluating the torus modulo $m$. Indeed the image of the integral incidence map consists of the zero-total-degree vertex chains on each connected component, a saturated lattice. Two integral lifts differ by $m$ times an integral cycle.

For $J=A i+B j+Cij$ in the 48 unoriented embeddings of c9 R3, let $w_J$ be its actual toric vector. At the original outgoing flag $x$ with normalized Hurwitz generator $\beta_x$ the target vertex reads $w_J(h(\beta_x))$ before the change of parity. Consequently
$$
 c_{w_J}(e_x)=-w_J(h(\beta_x))-w_J(0),\qquad
 w_J(h)=4{\bf1}_{c(J)=h}-1\quad(h\in V_0).                        \tag{3}
$$
The first equality retains the same left kernel $x\beta_x=0$ and the same inverse dyadic argument as in R3. The 96 pairs $(C,g)$ consist of four ideal classes times the 24 old rotations. For $H=g b_C^{-1}$ they give $J_H=H J_* H^{-1}$, and $w_{J_H}=W(H_2)w_*$. The factor $t_{C,2}$ fixes $w_*$. Changing $J$ to $-J$ fixes this old vector. In the whole old lattice $\sum_{A>0}w_J=0$, by the vanishing of the full old class vector in R31 §4, the sum over the 96 pairs being twice this sum. This last assertion can also be checked on both four-element argument fibres. In particular it holds after any old translate.

**The marked divisor and gluing.** For $J^2=-219$ put $F_J(X)=\det\binom{X}{XJ}$ in the original Gaussian coordinates on the marked component at $o$. There are two distinct zeros $\tau_J,\tau_J^q$ on its normalization, neither at a node: the discriminant is $-4\cdot219$ and $q$ is inert in $k$. They are the reductions of the two fixed flags of the optimal unramified quadratic embedding. In the Drinfeld half-plane the two lifts solve the same eigenflag equation, and smooth reduction follows from the separability and irreducibility of that quadratic at $q$. Transport by $H_q$ sends the *unordered* two flags for $J_*$ to those for $J_H$ in the given row coordinates (act on rows by the inverse). These statements describe the local marked CM divisors without making any global Frobenius identification of the two flags. Choose one of the fixed forms $F_*$, and put on this component
$$
       D_J=(\tau_J)+(\tau_J^q)-(\tau_*)-(\tau_*^q).
$$
On its projective line this is the divisor of $F_J/F_*$, even when written at infinity in homogeneous coordinates. It is zero on every other component.

For an integral cycle $c'$ the identity Picard torus of a nodal union of projective lines pairs with $c'$ by the product of its edge gluing parameters to the powers $c'(e)$. Specifically, for component functions $h_v$ with $\operatorname{div}(h_v)=D|_v$, choose the outgoing convention $h_v(e)/h_{v'}(e)$ on $e:v\to v'$. This is the normalization exact sequence for line bundles: trivializing on every component leaves one invertible identification per node, and changing the constant trivialization at a vertex changes these by a vertex coboundary. Pairing with a cycle kills this change. This convention is equivalent to specifying one of the two inverse identifications of the character lattice. The identity Picard group of this split semistable fibre is the identity torus of the Jacobian's Néron model. There is no component-group correction, because $D_J$ has multidegree zero. Set $h_o=F_J/F_*$ and $h_v=1$ elsewhere. Reduction and the chosen logarithm therefore give precisely
$$
 j_{q,2}\langle[D_J],c_{w_J}\rangle
       =\sum_{x\in\mathbf P^1(\mathbf F_q)}
                    c_{w_J}(e_x)\,j_q(F_J(x)/F_*(x)).               \tag{4}
$$
The denominator has degree two and the normalization has no loop at $o$, since the split graph is bipartite. All homogeneous ratios are honest units at the complete row set. A change of integral lift of $c_{w_J}$ contributes an $m$th power.

Take the fixed old vector $w_*$ and let $r_J$ be the right dyadic deck action of $H_2$ so that $r_J^*c_{w_*}=c_{w_J}$. In the preceding notation the first equality follows from $\phi_{W(h)w}(z)=\phi_w(zh)$ and equivariance of incidence. The divisor in (2) is $D=\sum_{A>0}(r_J)_*D_J$ and $c=c_{w_*}$. By adjointness its evaluation is the sum of (4). To compute it, choose affine representatives $(u,1),(1,0)$. For every nonsplit binary quadratic $F=a(X-\tau Y)(X-\tau^qY)$ one has
$$
 \prod_x F(x)=a^{q+1}(\tau^q-\tau)(\tau-\tau^q)
                    =-\operatorname{disc}(F).
$$
Here $a\in\mathbf F_q^\times$ and $a^{q+1}=a^2$. Hence $\sum_x j_q(F_J(x)/F_*(x))=0$ for every $J$. This kills the $w_J(0)$ term in (3). At each fixed $x$ one has $\sum_J w_J(h(\beta_x))=0$, so the remaining $F_*$ terms also disappear. The expression left is the negative of $\sum_{x,J}w_J(h(\beta_x))j_q(F_J(x))$, exactly the original index. If the ordinary ideal-class average is used instead of the 48 representatives, the sum over the 96 terms divided by 24 gives $2/24$ times (2). Both factors are fixed units. No average over flags or torus units at $q$ has been taken.

**Arithmetic sign and scope.** Over the split field all special-fibre torus points used in (4) are defined over $\mathbf F_{q^2}$ on the fixed determinant ray. Equivariance of the torus evaluation and the character sign give, for arithmetic $\mathrm{Fr}_q$ on the descended curve,
$$
 j_{q,2}\langle\mathrm{Fr}_q[D],c\rangle
    =q\,j_{q,2}\langle[D],\mathrm{Fr}_q^{-1}c\rangle
    =-q\,j_{q,2}\langle[D],c\rangle.
$$
This distinguishes the fixed pair of roots on one component from the arithmetic action which exchanges the two halves. Since $q=1\bmod m$ and $2$ is a unit, the minus projection of $[D]$ modulo $m$ preserves (2) and the plus projection has zero reading. The sign agrees with the unramified quadratic character of $k$ at $q$. Via the finite-field Kummer sequence of this torus, (2) is an actual unramified torus Kummer evaluation. In particular, over $\mathbf F_{q^2}$, if $y=\langle[D],\widetilde c\rangle$ for an integral lift and $z^m=y$, then $\mathrm{Fr}_{q^2}(z)/z=y^{(q^2-1)/m}$. A primitive choice of index identifies this Kummer coordinate with (2) up to its chosen unit of orientation.

The marked correction $\sum_J(r_J)_*((\tau_*)+(\tau_*^q))$ was included before taking the identity torus; only its contribution in the displayed reading has been removed. The argument constructs the special-fibre torus point with the original angle. An ambient map of $m$-torsion from this Jacobian to $E[m]$ with this specific period coordinate would require an additional lifting assertion at the repeated root. In the signed construction at primes congruent to $-1$, the two Frobenius eigenvalues in the Raynaud sequence are $\nu$ and $q\nu$ and the period lift uses $((1-q)\nu)^{-1}$. In (1) they coincide. [Ribet, *On modular representations of Galois groups arising from modular forms*, Invent. Math. 100 (1990), Theorem 6.4, p. 471](https://math.berkeley.edu/~ribet/Articles/invent_100.pdf#page=42), assumes the residue characteristic prime to $q-1$ for its character-module bound. Neither that bound nor the signed splitting furnishes the extra lift here. The independently proved comparison with the original usual group remains the exceptional split-row theorem; (2) supplies no unconditional horizontal nonvanishing.

## Source verification

The original product and row coordinates are the registered c9 R3, blob `b2a8401aa948a99272f2eebbaead7b1e9072ee65`. The comparison with the original signed index uses every row and colour of that formula. Root read the published Bertolini–Darmon §§3–5, including Proposition 3.4, Corollary 4.14 and Theorem 5.3, for the torus and CM-marking conventions. Ribet Theorem 6.4 is on printed p. 471 (zero-based page 41 of the linked PDF); its residue-characteristic condition excludes the repeated-root ray here. The computation in (4) itself follows from the displayed normalization sequence and retains the marked reference divisor until its contribution has been cancelled in the actual evaluation.
