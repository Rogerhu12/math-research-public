# R38 — Discriminant units on the original Gaussian isogeny tree and independent corrections on the even shells

**已证明（中间结论）。** 本文证明原有限层校正的非零及各层线性独立；尚未证明题目所需的原首层积分非零。

Take either normalized source $E_b:y^2=x^3-b^2x$, $b=1,3$, and its signed theta section $F=F_\theta$ of [R23](R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md). Use a sufficiently large inert prime $p$ and the actual marked $p$-isogeny tree of R31 and [R37](R37-original-central-annular-residues-and-theta-logarithmic-pairing.md). Its even vertices belong to the component of the square center; the original simultaneous Frobenius transport when passing through an odd vertex is as in those results. Write $M=p+1$, $z_b(t)=27t^2/(4b^6)$, $B=B_b$, and keep the original theta primitive $I$ and its original first-quotient value $I_*=I_{*,F_\theta}$. Use a fixed $p$-adic embedding and logarithm branch with $\log_p p=0$.

If $v$ corresponds to a cyclic subgroup $C$ of order $p^n$, let $q_C:E_b\to E_b/C$ be the quotient. Use the original algebraic normalized target differential $\omega_C$ with $q_C^*\omega_C=\lambda_C\omega_0$. There is an algebraic modular unit value
$$
 \mathcal U_C=
 \frac{\Delta(E_b/C,(q_C^*)^{-1}\omega_0)}{\Delta(E_b,\omega_0)}
     =\lambda_C^{12}(1-z_b(t_C)).                                \tag{1}
$$
At every even depth $n=2h>0$ put
$$
 r_C=F(t_C)B(t_C)=\frac{\lambda_CF(t_C)}{(-p)^h},\qquad
 \mathcal L_{2h}=\sum_{|C|=p^{2h}}\!{}^{\mathrm{cyclic}}\ r_C\log_p\mathcal U_C .
$$
Each $\mathcal L_{2h}$ is nonzero. For each fixed sufficiently large $p$ and either source, the entire sequence $\mathcal L_2,\mathcal L_4,\ldots$ is linearly independent over $\overline{\mathbf Q}$ in $\mathbf C_p$. Here the actual coefficients $r_C$ are algebraic residues of the given theta section; the proof applies linear independence of logarithms to these coefficients, after computing all Fourier components of the group of discriminant-unit ratios.

Define the changed frame $\widetilde B=B(1-z_b)^{1/12}$ using the analytic root with value one at zero. The original $I$ is unchanged. On the first outward annulus its boundary pairing with $\log_p\widetilde B$ is exactly $M I_*$. On the outer annulus $D_H$ of R37 after shell $2H+1$ and before shell $2H+2$ one has the finite identity
$$
 O_H:=\langle I,\log_p\widetilde B\rangle_{D_H}
     = M\sum_{j=0}^H p^{2j}I_*-\frac1{12}\sum_{h=1}^{H}\mathcal L_{2h}.  \tag{2}
$$
In particular the algebraic-linear spans of the outer boundaries have unbounded dimension, whether or not $I_*$ vanishes. The identities do not give a vanishing boundary condition at the edge of the open disk.

### Differential and discriminant normalization

For a complex lattice $\Lambda$ with invariant differential $dw$ use
$\Delta(\Lambda)=g_2(\Lambda)^3-27g_3(\Lambda)^2$. The uniformization $x=\wp(w)$, $y=\wp'(w)/2$ of the short Weierstrass model has $dx/(2y)=dw$. Thus the algebraic discriminant in this normalization is $-16(4A^3+27t^2)$ for $y^2=x^3+Ax+t$. In the target frame $A=-b^2$, and its ratio to the source discriminant is $1-z_b(t_C)$, including its sign. Analytically let the source lattice be $\Lambda=\Omega\mathbf Z[i]$ and $\Lambda_C$ be the superlattice representing the quotient with the inherited $dw$. When the target differential is $\omega_C$, its period lattice is $\lambda_C\Lambda_C$. Weight twelve gives
$$
 \frac{\Delta(\Lambda_C)}{\Delta(\Lambda)}
  = \lambda_C^{12}\frac{\Delta(E_b/C,\omega_C)}{\Delta(E_b,\omega_0)}
  = \mathcal U_C .
$$
This verifies (1) over the fixed embeddings. It also describes $\mathcal U_C$ directly as the value of an algebraic modular unit on $Y_0(p^n)$: the degree-$p^n$ isogeny identifies the two Hodge lines in characteristic zero and the two discriminant sections have neither zeros nor poles on the smooth elliptic locus. This description is independent of the auxiliary target frame. Multiplication by $i$ carries $\Lambda_C$ to $\Lambda_{iC}$ and has twelfth power one; therefore $\mathcal U_{iC}=\mathcal U_C$. These assertions use the full discriminant, not a choice of eta multiplier.

The function $(1-z_b)^{1/12}$ is a unit with analytic logarithm on the open supersingular $t$-disk: $z_b(0)=0$ and $|z_b(t)|<1$ there, and $1/12\in\mathbf Z_p$ for $p>3$. On the first disk $I$ is analytic, so the added pairing with the analytic $\frac1{12}\log_p(1-z_b)$ has zero outward residue. At every positive even node, R31 gives $\lambda_C=(-p)^h B(t_C)$. Thus $12\log_p\widetilde B(t_C)=\log_p\mathcal U_C$. The added factor introduces no divisor on the entire open disk. Applying the same local double-index sum as in R37, (12), with $\widetilde B$ gives the odd-node contributions $I(t_w)$ and the even-node contributions $-r_C\log_p\widetilde B(t_C)$. The sum of the odd-node primitives is the stated multiple of $I_*$ by R37, (11). This proves (2). The outer index itself has changed by the pairing with this analytic unit; only its first-annulus value is asserted to stay the same.

### The group of cyclic subgroups and all its discriminant Fourier components

Put $\mathcal O=\mathbf Z[i]$. Up to the common scalar $\Omega$, all the index-$p^n$ cyclic superlattices of $\mathcal O$ are
$$
 \Lambda_u=\mathcal O+p^{-n}u\mathbf Z,\qquad
 u\in T_n=(\mathcal O/p^n)^\times/(\mathbf Z/p^n)^\times .
$$
Indeed $u$ is a generator of the line giving the cyclic subgroup; at an inert prime a primitive Gaussian residue is a unit. The common scale cancels from the ratio of discriminants. Multiplication by $\mathcal O^\times$ orbits pairs $C,iC$ at positive depth. Its image in $T_n$ has order two since $i\notin\mathbf F_p$, and we write $G_n=T_n/\mathrm{im}(\mathcal O^\times)$. This is also the ring class group of conductor $p^n$ here by the class-number-one exact sequence. Only its explicit quotient description will be used.

Take a nontrivial character $\xi$ of $G_n$ and inflate it to $T_n$. Let $f\ge1$ be its exact depth, so it is induced from $T_f$ but no smaller quotient (take $T_0=1$). Define the primitive Gaussian ideal character at modulus $p^f$ by $\xi_f((y))=\xi([y])$ for $(y,p)=1$, with the value zero at ideals divisible by $p$. This is well defined because $\xi$ is trivial on the Gaussian units. In this convention there is no extra inverse or conjugate in the next formula. For $\Re s>1$ put $E_u(s)=\sum_{0\ne x\in\Lambda_u}|x|^{-2s}$. Then
$$
 \sum_{u\in T_n}\xi(u)E_u(s)
  =4p^{2ns}\left(\sum_{k=0}^{n-f}p^{k(1-2s)}\right)L_I(\xi_f,s).       \tag{3}
$$
To see this, write $y=p^n x\in\mathcal O$, and let $k$ be the largest integer with $p^k\mid y$. For $0\le k<n$ the allowable $u$ are the fiber over $[y/p^k]\in T_{n-k}$. The fiber has size $p^k$ because $|T_m|=(p+1)p^{m-1}$ for $m\ge1$. Its character sum is zero if $n-k<f$ and otherwise is $p^k\xi([y/p^k])$. For $k\ge n$ all $u$ are allowed and their character sum is zero. The sum on primitive nonzero Gaussian integers is four times the ideal sum, yielding (3).

For clarity about the absolute-value normalization, write $\Lambda_u=\omega(\mathbf Z+\tau\mathbf Z)$, $\tau=x+iy$ with $y>0$. The Kronecker first limit formula at zero gives
$$
   E_u'(0)=-\tfrac16\log|\Delta(\Lambda_u)|
$$
for the usual complex absolute value. Indeed set
$E(\tau,s)=\sum' y^s/|m+n\tau|^{2s}$. Its value at zero is $-1$ and its derivative is
$-2\log(2\pi)-\log y-4\log|\eta(\tau)|$.
One check is to take the standard Poisson expansion in the horizontal lattice coordinate: the zero modes
$2\zeta(2s)y^s$ and
$2\sqrt\pi\,\Gamma(s-\frac12)\zeta(2s-1)y^{1-s}/\Gamma(s)$
contribute $-2\log(2\pi)-\log y$ and $\pi y/3$ to the derivative. The nonzero modes contribute
$4\sum_{j\ge1}\sigma_1(j)e^{-2\pi j y}\cos(2\pi j x)/j
=-4\sum_{a\ge1}\log|1-e^{2\pi i a\tau}|$.
These terms give the formula by the eta product. Since $E_u(s)=|\omega|^{-2s}y^{-s}E(\tau,s)$ and
$\Delta(\Lambda_u)=(2\pi)^{12}\omega^{-12}\eta(\tau)^{24}$, the displayed lattice normalization follows. See also [Sarnak, *Determinants of Laplacians*, Appendix](https://web.math.princeton.edu/facultypapers/sarnak/Determinants%20of%20Laplacians.pdf).

The primitive finite nontrivial Hecke $L$-function $L_I(\xi_f,s)$ has a simple zero at $0$: the completed primitive series has the one complex gamma factor and the functional equation connects it to the finite nonzero value of $L_I(\bar\xi_f,1)$. Nonvanishing at one also follows from the abelian zeta factorization for the class field cut out by $\xi_f$, since the Dedekind zeta function has a simple pole there and the nontrivial primitive factors are holomorphic there. Thus (3) gives
$$
 \sum_{u\in T_n}\xi(u)\log|\mathcal U_u|
    =-24(1+p+\cdots+p^{n-f})L_I'(\xi_f,0)\ne0.                    \tag{4}
$$
The sum over $G_n$ instead of $T_n$ is half the displayed sum. The base lattice discriminant contributes nothing to a nontrivial character.

### Recovering rational multiplicative relations and applying Baker–Brumer

The genuine Galois translates of the whole row of algebraic values satisfy $\sigma_t\mathcal U_u=\mathcal U_{tu}$ for every $t\in T_n$, with a suitable choice of $\sigma_t$ over the Gaussian base at the chosen $p$-adic place. Indeed the pair $(E_b,C)$ and the invariant-differential ratio in (1) are algebraic, and the local inertia at this inert good prime acts on $p^n$-torsion through the full Gaussian unit group modulo $p^n$. For the latter statement one can use the Lubin–Tate description underlying R31: the formal Gaussian CM group has height one as an $\mathcal O_{I_p}$-module. With $\pi=-p$ the reduction of $[\pi]$ is the $p^2$-power Frobenius, since the $p$-Frobenius of $E_b/\mathbf F_p$ has trace zero and square $[-p]$. Thus its formal group is a Lubin–Tate group for $\pi$, and the torsion/inertia theorem gives all $\mathcal O_{I_p}^\times$ at each level. Inverting an Artin convention permutes the same full group. The same local action can be used compatibly at different depths. No choice of lift of the normalized target differential enters (1).

Fix a base element $1\in G_n$. All $\mathcal U_g$ have the same valuation at this chosen place, by the preceding conjugacy, so each ratio $\mathcal U_g/\mathcal U_1$ is a local unit. We claim that the $|G_n|-1$ ratios for $g\ne1$ are multiplicatively independent modulo roots of unity. A contrary rational relation, after clearing denominators, gives coefficients $a_g\in\mathbf Z$ with $\sum_g a_g=0$ and $\prod_g\mathcal U_g^{a_g}$ a root of unity. Apply every indicated Galois translate and then the same complex embedding and ordinary absolute logarithm. This gives $\sum_g a_g\log|\mathcal U_{tg}|=0$ for every $t\in G_n$. The character transform of this matrix on the augmentation subspace is nonsingular by (4): for each character it is multiplication by its nonzero Fourier sum followed, depending on the row ordering, by character inversion. Thus $a_g=0$ for all $g$, as claimed.

A local unit whose $p$-adic logarithm is zero is a root of unity. This follows by powering into the logarithm-exponential isomorphism disk; for an algebraic number an equality of powers with $1$ in the embedded field is the same equality globally. Therefore the logarithms of these ratios are linearly independent over $\mathbf Q$. Baker–Brumer gives linear independence over $\overline{\mathbf Q}$ as well. One may take sufficiently large powers of the finite set of ratios to put them in any required logarithm disk before applying that theorem; dividing back by the same nonzero integers preserves the conclusion. See [Brumer, *On the units of algebraic number fields*, Mathematika 14 (1967)](https://doi.org/10.1112/S0025579300003703). In particular **any** nonzero algebraic coefficient vector $(a_g)$ on $G_n$ of sum zero has $\sum_g a_g\log_p\mathcal U_g\ne0$. This argument controls possible cancellation between different complex characters simultaneously.

### The actual residues and new components at every even level

For $n=2h$, the original $r_C$ are algebraic by the isogeny normalization (1), the algebraic section $F_\theta$, and $B(t_C)=(-p)^{-h}\lambda_C$. They descend through $C\mapsto iC$. More explicitly the diagram induced from the source automorphism $[i]$ on the quotient in the short model uses $(x,y)\mapsto(-x,iy)$, which sends $E_t$ to $E_{-t}$ and pulls its invariant differential back by $i$. It has the same multiplier $i$ on the source, giving $\lambda_{iC}=\lambda_C$ and $t_{iC}=-t_C$ in the transported marking. In this marking $B$ is even, $X=tU/B$ is odd, and the actual central eigenframe expansion $F_\theta B$ in [R25](R25-order-four-theta-germs-and-full-hadamard-squares.md) is supported on $4\mid m$. Thus $F_\theta$ is an even analytic germ, with the same identity on the entire parameter disk by analytic continuation. This gives $r_{iC}=r_C$. This uses the fixed theta section and its true marking, rather than a character model of its residues.

R37 shows $\sum_{C} r_C=0$ on each positive even shell. Every $r_C$ is nonzero there for all sufficiently large $p$, with exact valuation
$$
 v_p(r_C)=l_n-\frac n2+\frac4{e_n},\qquad
 l_n=\frac{p(1-p^{-n})}{p^2-1},\qquad e_n=(p+1)p^{n-1}.
$$
The preceding logarithm independence now proves $\mathcal L_{2h}\ne0$ (the summation over $T_n$ doubles the one over $G_n$).

We record the stronger fact that the vector of these coefficients on $G_n$ has a nonzero component primitive at level $n$. If it inflated from $G_{n-1}$, then the $p$ even children above each odd vertex at depth $n-1$ would have equal residue. Their sum equals minus the residue at the even grandparent by R37, (5), with $m=0$. For $n=2$ the grandparent residue is $F_\theta(0)=0$, contradicting the already nonzero residues. For $n\ge4$ this would give $r_n=-r_{n-2}/p$ on each such pair. Subtraction of the displayed valuations gives instead
$$
 v_p(r_n)-v_p(r_{n-2}/p)=\frac{p+1-4(p^2-1)}{e_n}\ne0.
$$
Here forgetting the last step is exactly reduction of the primitive line modulo $p^{n-1}$. Thus the coefficient vector is not inflated.

Finally consider any finite set of depths through $n=2H$ at once. Form the finite rational vector space of multiplicative classes spanned by all the unit ratios $\mathcal U_g/\mathcal U_1$ at these levels, modulo roots of unity and tensored with $\mathbf Q$. The actual translation action of $T_n$ permutes, and hence preserves, this span. All these generators are local units. The logarithms of a rational basis are independent over $\mathbf Q$ by the kernel statement above, and over $\overline{\mathbf Q}$ by Baker–Brumer (basis elements can be represented after clearing integer powers). Thus taking the $p$-adic logarithm is injective on the scalar extension of this entire finite vector space.

Give this scalar extension the linear action on multiplicative classes, leaving the algebraic scalar coefficients fixed. For depth $n$ the linear map on augmentation vectors $a\mapsto\sum_g a_g[\mathcal U_g]$ is injective and $T_n$-equivariant up to inversion of the translation labels; the brackets here are understood through ratios to the base element. The projector $1-|H_n|^{-1}\sum_{s\in H_n}s$, where $H_n=\ker(G_n\to G_{n-1})$, kills every class from a smaller depth. It does not kill the image of the depth-$n$ coefficient vector just proved to be noninflated. Therefore a relation with algebraic coefficients among the $\mathcal L_{2h}$, lifted to the multiplicative vector space by the injectivity of logarithms, cannot have a nonzero highest-depth coefficient. Descending induction proves the claimed independence. This does not require applying a field automorphism to a $p$-adic linear relation while treating its algebraic coefficients as fixed: the rational multiplicative representation is constructed first, and is then extended by scalars.

From (2), $O_0=MI_*$ and $O_H-O_{H-1}=Mp^{2H}I_*-\mathcal L_{2H}/12$. Consequently the span of $O_0,\ldots,O_H$ contains all the independent $\mathcal L_2,\ldots,\mathcal L_{2H}$. No assumption about the infinite-depth convergence of a boundary integral is used. In particular the independence of the finite shell corrections gives neither $I_*\ne0$ nor a bound on an individual usual Tate–Shafarevich group.

### Edge normalization

The underlying $p$-isogeny tree has an exact harmonic logarithmic cochain. For an oriented edge use its quotient lattice and take the logarithm of the discriminant ratio with the inherited differential. The reversed edge differs from the inverse by the central weight-twelve factor $p^{12}$, whose logarithm is zero. The product over the $p+1$ forward and backward degree-$p$ neighbors at any vertex is $p^{12}$. Indeed, with lattice $\omega(\mathbf Z+\tau\mathbf Z)$ the $p$ ratios from the bases $(1,(\tau+a)/p)$ contribute $\Delta((\tau+a)/p)/\Delta(\tau)$, and the remaining one is $p^{12}\Delta(p\tau)/\Delta(\tau)$. For the normalized modular discriminant $\Delta(\tau)=q\prod_{j\ge1}(1-q^j)^{24}$ the identity
$\Delta(p\tau)\prod_{a\bmod p}\Delta((\tau+a)/p)=\Delta(\tau)^{p+1}$ follows by grouping the $p$ roots of unity, with $\prod_{a}e^{2\pi i a/p}=1$ for odd $p$. Thus the sum of the edge logarithms at each vertex is zero. The potential along a path from the source is exactly $\log_p\mathcal U_C$. This is a statement about the Gaussian isogeny tree of the original construction.

### Exact norm relation on the same cyclic-line tower

Let $C_1,C_2,\ldots$ be a compatible cyclic path and put $\mathcal U_0=1$ and
$$
                 E_n=\mathcal U_{C_n}/\mathcal U_{C_{n-1}}.
$$
For $n\ge1$, the kernel of $G_{n+1}\to G_n$ has order $p$, and its orbit on the children of the fixed parent is precisely the set of its $p$ forward cyclic children. The image of the Gaussian units already has order two at level one, so taking that quotient does not change this fiber or introduce multiplicity. The actual Galois action above realizes these permutations in the ring-class tower of $I$. On reversing the last edge, the inherited differential changes by the central degree-$p^2$ isogeny, so its discriminant ratio is $p^{12}/E_n$. The product of all $p+1$ incident ratios is $p^{12}$ by the preceding section. Thus the product over the $p$ forward edges is exactly $E_n$, giving
$$
                  N_{n+1,n}(E_{n+1})=E_n .                     \tag{5}
$$
There is no residual eta phase because all quantities use the full discriminant.

This norm relation concerns the actual cyclic-subgroup units. Rational local scalars fix every cyclic subgroup and therefore fix this entire system. If viewed on the full point-level ray tower, its projection to any nontrivial rational-scalar character is zero. Consequently (5) by itself does not identify this system with the original weight-one Robert column; such an identification would require its full point-level source and the matching coefficient twist.


