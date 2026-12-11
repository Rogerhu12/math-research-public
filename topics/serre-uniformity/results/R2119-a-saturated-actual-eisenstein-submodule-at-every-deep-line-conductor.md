# A saturated actual Eisenstein submodule at every deep line conductor

**Proved.** Let $E/\mathbf Q$ be an actual non-CM exceptional curve at a sufficiently large prime $p$. Fix a prime $r>37$ with $r\not\equiv0,\pm1\bmod p$ at which the mod-$r$ image is full. Write
$$
 \begin{split}
 Y_r&=X_{\mathrm{ns}}^+(p)\times_{X(1)} X_0(r)
                      \quad\text{(normalized)},\qquad J_r=\operatorname{Jac}(Y_r),\\
 M_j&=\mathbf Q(\mathbf P E[r^j]),\quad
 S_j=\mathbf P^1(\mathbf Z/r^j),\quad V_j=\mathbf Z_p[S_j],\\
 W_j&=\ker(V_j\longrightarrow V_{j-1}),\qquad S_0=\{*\},\\
 j_0&=\min\{j\ge2:r^{j-2}\ge p^5\}.
 \end{split}
$$
The map defining $W_j$ sends a kernel to its unique subgroup of order $r^{j-1}$. Let $\mathfrak m$ be the Eisenstein maximal ideal $T_\ell=1+\ell\bmod p$ for good operators at $\ell\nmid rp$. For every $n\ge j_0$, the **same** $J_r$ admits an injection
$$
   \bigoplus_{j=j_0}^n W_j
                 \longrightarrow
             \big((J_r(M_n)/{\rm tors})\otimes\mathbf Z_p\big)_{\mathfrak m}
                                                                    \tag{1}
$$
with torsion-free cokernel over $\mathbf Z_p$. The maps are given by the actual last edges and are compatible with increasing $n$ by inclusion of fields. The entire reduction modulo $p$ is detected by one rational cuspidal class in the product of local multiplicative groups at the places above $p$, modulo $p$-th powers. In particular the rank contributed is at least
$$
           (r+1)(r^{n-1}-r^{j_0-2}).
$$
For any fixed prime $r>37$ these conclusions apply uniformly to all sufficiently large actual $p$, ineffectively, by the fixed-prime argument in Section 3 of
[the dispersion theorem](R2119-almost-linear-pole-dispersion-from-an-undetected-full-auxiliary-level.md).
No integrality or non-Wieferich hypothesis is needed for (1). The assertion concerns a specified integral lattice and its local pairing; statements about growth of characteristic-zero ranks alone do not give this saturation.

## 1. The new permutation summands

Surjectivity modulo $r$ implies the full $r$-adic image here. For clarity, the determinant is cyclotomic and the closed commutator subgroup maps onto $\mathrm{SL}_2(\mathbf F_r)$. In a subgroup of $\mathrm{SL}_2(\mathbf Z_r)$ with this reduction, the $r$-th power of any lift of an elementary upper unipotent $1+E_{12}$ is $1+r E_{12}$ modulo $r^2$. Indeed the linear correction for a lift modulo $r^2$ is a sum of polynomials of degree at most two in the index modulo $r$, hence zero for $r>3$. Conjugation spans all trace-zero matrices, and $r$-th powers propagate these full congruence layers. Closedness gives the assertion. Thus
$$
             G_n=\operatorname{Gal}(M_n/\mathbf Q)
                        =\mathrm{PGL}_2(\mathbf Z/r^n),\qquad
                              p\nmid |G_n|.
$$

The fibres in $S_j\to S_{j-1}$ have size $r$ for $j>1$, and $r+1$ for $j=1$. Normalized pullback splits each surjection of permutation modules. Over either algebraically closed coefficient field of characteristic zero or $p$, these decompositions are multiplicity free with all $W_j$ absolutely irreducible and pairwise inequivalent. Indeed the stabilizer of a point of $S_n$ has $n+1$ orbits, classified by the largest level at which the two lines agree. For the fixed line $(1,0)$, primitive vectors with second coordinate a unit form the open orbit by translations. For second coordinate divisible by $r$ normalize the first coordinate to one and use diagonal units to move between all second coordinates of the same valuation. The commuting algebra has dimension $n+1$ by the orbit matrices. Semisimplicity and the $n+1$ nonzero summands already exhibited imply the assertion.

## 2. One pairing detects every summand simultaneously

For a kernel $C$ of order $r^j$ let $B$ denote its predecessor and let $P_C\in Y_r(M_j)$ be the point
$$
                       (E/B,\ C/B,\ \text{transported }p\text{ marking}).
$$
The original marking is rational and the isogeny is prime to $p$, so no additional $p$-field is required. Send differences of kernels with the same predecessor to differences of these points. Extending linearly gives maps $W_j\to J_r(M_j)\otimes\mathbf Z_p$.

Use the class $D_r=\operatorname{div}(u_r)/p$ on $Y_r$, with $u_r=r^{12}\Delta(rz)/\Delta(z)$. It is rational of exact order $p$ and has eigenvalues $1+\ell$ by Section 2 of
[the common fundamental quotient theorem](R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point.md).
The proof there uses only $p\nmid r-1$ and the geometric projective-$p$ group for the exact order. Evaluation on our differences is
$$
      \left[u_r(E/B,C/B)/u_r(E/B,C'/B)\right].
$$
Compose with localization at all places over $p$. The resulting target is a $G_n$-module
$$
                \prod_{v\mid p} M_{n,v}^\times/M_{n,v}^{\times p}.
$$
At each level $j\ge j_0$,
[the last-edge detection theorem](R2119-local-detection-between-two-last-edges-in-every-deep-auxiliary-layer.md)
supplies a nonzero value already at one such place over $M_j$. The original curve is potentially supersingular at $p$ by the nonsplit-normalizer argument. Extension to $M_n$ cannot kill the value, by the local norm since $p\nmid |G_n|$. This evaluation therefore injects each $W_j/p$ by irreducibility. The direct sum also injects by inequivalence. The values are units at $p$ by good reduction after extension and the degree prime to $p$.

The Hecke adjoint of a good $T_\ell$ is itself for the canonical polarization. Functoriality of the pairing and the Hecke action on $D_r$ show that the entire test factors through the $\mathfrak m$-summand. This is the integral idempotent for the finite completed good-Hecke algebra.

## 3. Removing torsion without losing saturation

There is no $W_j/p$ constituent in the $\mathfrak m$-primary torsion over $M_n$. Otherwise the filtration by powers of $\mathfrak m$ and semisimplicity for $G_n$ give such a constituent in the $\mathfrak m$-socle. More explicitly, apply successive Hecke products to a nonzero copy until one has a nonzero copy killed by $\mathfrak m$, taking a submodule killed by $p$ first. Multiplication by $p$ and the filtration by its powers show that every constituent of a finite $p$-primary module occurs in its $p$-torsion.

For any elementary unipotent $x$ in the image of $\mathrm{SL}_2(\mathbf Z/r^n)$, Chebotarev supplies Frobenius conjugate to $x$ at a good $\ell\equiv1\bmod p$. Indeed the intersection with the cyclotomic field is abelian, and elementary unipotents are commutators by conjugation by a diagonal unit whose difference from one is invertible. Eichler–Shimura then gives $(x-1)^2=0$ on the socle. Since $x$ has $r$-power order it acts trivially. The elementary matrices generate the determinant-one image, which acts transitively on $S_j$ and hence has no invariants in $W_j/p$. This is a contradiction.

Consequently passing to the free part preserves the injection of Section 2 modulo $p$. A map of finite free $\mathbf Z_p$-modules injective modulo $p$ is a split injection over $\mathbf Z_p$ by the elementary divisor theorem. This proves (1). The rank formula follows by telescoping the kernel dimensions. The actual construction uses the same edge for the same path in every larger field, so compatibility follows as well.

When $r$ is non-Wieferich the
[unique fundamental system theorem](R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level.md)
and the finite-type exclusion in the common quotient theorem place this support on one specified $p$-adic fundamental system. Without that extra hypothesis (1) is a statement about the entire Eisenstein summand.

Every displayed new summand has zero trace to its preceding layer, since the kernel of $G_j\to G_{j-1}$ is transitive in each fibre of $S_j\to S_{j-1}$. Thus even saturated classes at every deep level do not by trace give a nonzero first-level class or an absolute bound on $p$.
