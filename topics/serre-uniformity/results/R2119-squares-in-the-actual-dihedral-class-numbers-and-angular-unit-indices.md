# Perfect squares in the dihedral angular class numbers and unit indices

Keep the notation and hypotheses of [the full torsion-coordinate theorem](R2119-all-exact-order-class-numbers-on-the-actual-torsion-coordinate-field.md) and [the angular index descent theorem](R2119-the-fixed-angular-index-and-descent-of-the-original-ideal-classes.md). Thus $M=K(x(E[p]\setminus0))$, $K$ is imaginary quadratic with discriminant $-D$ inert at $p$, $N=(p^2-1)/2$, $C_d=\operatorname{Gal}(M_d/K)$ is cyclic of order $d\mid N$, $U_d$ denotes units modulo roots of unity, $W_d$ is the coordinate-ratio lattice, and $i_d=[U_d:W_d]$. Write $h_d=h(M_d)$, $h_1=h_K$, and $b_d^*=\prod_{e\mid d}b_{d/e}^{\mu(e)}$ for any positive family.

**Theorem (proved).**

1. For **all** $d>1$ dividing $N$, $h_d^*$ is integral and positive, subject to a possible denominator of three only at $d=3$ and only when $M_3/K$ is unramified. More precisely, for $d=\ell^a b$ with $\ell$ prime, $(\ell,b)=1$ and $b>1$, the valuation $v_\ell(h_d^*)$ is a nonnegative multiple of $\operatorname{ord}_b(\ell)$.
2. Suppose $D>4$. For each odd $d>1$ dividing $p+1$ let $c$ be complex conjugation, $F_d=M_d^{\langle c\rangle}$ of degree $d$ over $\mathbf Q$, and put
$$
    m_d=[\mathcal O_{F_d}^\times/\{\pm1\}:W_d^c],\qquad
    \epsilon_d=\begin{cases}
        1&3\mid d\text{ and }v_3(i_3)\text{ odd},\\
        0&\text{otherwise}.
    \end{cases}
$$
Then
$$
           h_d/h_K=h(F_d)^2/3^{\epsilon_d},\qquad
           i_d=m_d^2/3^{\epsilon_d}.                              \tag{1}
$$
In particular for odd $d>3$ dividing $p+1$ **both $h_d^*$ and $i_d^*$ are squares of positive integers**. The square roots are exactly the Möbius quotients for the cubic or higher odd-degree fields $F_e$ and their corresponding indices $m_e$, taking $F_1=\mathbf Q$, $m_1=1$. The only possible defect in (1) has $v_3(N)=1$ and $J^{N/6}p\in\mathbf Q^{\times3}$. For $3\mid p+1$, if $M_3/K$ is unramified then $v_3(i_3)$ is odd.

## 1. Integrality of the class-number quotients

In any Galois extension $L/L_0$ the cokernel of the ideal class norm is canonically the Galois group of the intersection of $L$ with the Hilbert class field of $L_0$, over $L_0$. Indeed by Artin reciprocity the image of the norm is the restriction image from $L$ in that Hilbert class field: its compositum with $L$ is unramified, and prime ideal norms and Frobenius restrictions agree. In our cyclic tower this identification is equivariant for the rotations. In particular the norm from $M_d$ to $M_{d/\ell}$ when $\ell\mid d$ has cokernel of order at most $\ell$, and the rotations act trivially on it. When the prime over $p$ ramifies in that relative extension the cokernel is trivial.

Fix $\ell$ and write $d=\ell^a b$, $(\ell,b)=1$. The subgroup of order $b$ acts on $\operatorname{Cl}(M_d)_\ell$. Project to its exact-order-$b$ part by multiplying one minus each averaging idempotent for the prime-order subgroups. For a subgroup of order $f\mid b$, the invariant $\ell$-classes come from $M_{d/f}$ by extension, with no kernel, by norm and extension. Thus the length of the projected group is
$$
                        \sum_{f\mid b}\mu(f)v_\ell(h_{d/f}).
$$
When $a=0$ this proves the claim, including divisibility by the Frobenius orbit length. Otherwise $v_\ell(h_d^*)$ is the difference between this length and its counterpart one level down. If $b>1$, the norm is surjective on the projected group because the possible cokernel is trivial as a representation. Subtraction therefore gives a nonnegative length, divisible by $\operatorname{ord}_b(\ell)$ since all simple factors have that dimension.

It remains to consider $d=\ell^a$. The inertia image at $p$ in $C$ has index 1 or 3. In the latter case $v_3(N)=1$: indeed the local exponent $k$ in §1 of the torsion-coordinate theorem has $12(k-1)\equiv0\bmod p^2-1$, so $9\mid N$ would force $k\equiv1\bmod3$. Thus the last step in the prime-power tower ramifies at $p$ unless $d=3$ with inertia index three. The preceding class field argument proves part 1.

## 2. Reflection lattices

Take $D>4$ and odd $d>1$ dividing $p+1$. Put $\sigma$ a generator of $C_d$, so $c\sigma c=\sigma^{-1}$. The only roots of unity in $M_d$ are $\{\pm1\}$ by the abelian subfield calculation of the angular index descent theorem, since $\mu_p$ would already require degree divisible by $p-1$ over $K$. Moreover
$$
                    U_d^c=\mathcal O_{F_d}^\times/\{\pm1\}.
$$
Indeed a unit with $c(u)=-u$ would give a norm unit in $K$ negated by conjugation, impossible since $d$ is odd and $\mu(K)=\{\pm1\}$. This applies to every reflection by conjugacy.

For either $\Lambda=U_d$ or $W_d$, written additively, put $V_\Lambda=\Lambda/(\sigma-1)\Lambda$. This finite group has order $d$ by the rational augmentation representation. Put
$$
             q_\Lambda=[\Lambda:\Lambda^c+\Lambda^{\sigma c}].
$$
The sum of fixed lattices contains $(\sigma-1)\Lambda$ by the identity $(1+\sigma c)c-(1+c)=\sigma-1$. Its image modulo that subgroup is precisely $V_\Lambda^+$ for $c$: both fixed lattices map into it, and $1+c$ covers it since $d$ is odd. Hence $q_\Lambda=|V_\Lambda^-|$.

The logarithm isomorphism of §3 of the full torsion-coordinate theorem identifies $W_d$ with the full integral augmentation lattice on $C_d$ since $p-1\nmid d$ and $d<N$. It respects the reflection action by taking as origin a nonzero vector fixed by complex conjugation on $E[p]$. On labels the action is then $v\mapsto v^p$ in this basis, hence inversion on $C_d$. Equivariance follows on each generator by the rational $x$-coordinate formula. Thus $V_{W_d}=\mathbf Z/d$ with $c$ acting by $-1$: the class of $[\sigma]-[1]$ generates, and $[\sigma^{-1}]-[1]$ gives its negative. In particular $q_{W_d}=d$.

The kernel of $V_{W_d}\to V_{U_d}$ has order $|T_d^{C_d}|$ by (6) of the angular index descent theorem, since $H^1$ is given by coinvariants in these two lattices. Thus $q_{U_d}=d$ except possibly for the loss of one factor three in the cubic exception. We determine this factor. On the 3-primary part when $3\parallel d$, first take invariants of the subgroup of order $d/3$. Averaging is integral at three, so it identifies the $3$-part of $V_{U_d}$ with that of $V_{U_3}$, compatibly with $c$. Here the subgroup invariants of units modulo signs equal the lower units modulo signs since its order is odd. At level three $U_3\otimes\mathbf Z_3$ is free of rank one over the discrete valuation ring $R=\mathbf Z_3[\zeta_3]$, with $\sigma$ acting by $\zeta_3$: the group norm is zero, and the lattice is torsion free. Write $\pi=1-\zeta_3$, $k=v_3(i_3)$. The lattice for $W_3$ is $\pi^k$ times that for $U_3$. Since $c$ acts on $R$ by inversion of $\zeta_3$ and $\bar\pi/\pi\equiv-1\bmod\pi$, the sign of $c$ on $V_{U_3}$ is $(-1)^{k+1}$. If $9\mid d$ the cubic exception is already impossible. This proves
$$
                          q_{U_d}=d/3^{\epsilon_d}.                 \tag{3}
$$

For the unramified assertion, the Hilbert 90 and ideal sequence of the angular index descent theorem identifies $H^1(C_3,\mathcal O_{M_3}^\times)$ with the capitulation kernel in $\operatorname{Cl}(K)$ when $M_3/K$ is unramified. Its order is three, and conjugation acts on it by inversion. On $H^1(C_3,U_3)$ the sign is the negative of the coinvariant sign, because conjugation replaces the generator of $C_3$ by its inverse. The roots of unity do not change the $3$-part. Hence $(-1)^k=-1$.

## 3. The two regulators and class numbers

In the complex logarithm coordinates of $M_d$ (twice the absolute logarithms), the fixed space for $c$ has one real position with log $2r$ and $(d-1)/2$ pairs of equal entries $b_i$, with $r+\sum b_i=0$. Thus it is parametrized by $b_i$ on the basis $e_i+e_{-i}-2e_0$, where $e_j$ are the standard integral coordinate vectors. The fixed space for $\sigma c$ uses the translated basis at its unique fixed position. The two bases together have determinant $d$ on deleting one row, because they generate the two fixed integral augmentation sublattices, with index $d$ as computed above for $W_d$. The determinant in the $b_i$ coordinates for units of $F_d$ is $R(F_d)$, deleting its real logarithm row. The two reflections are conjugate, so the determinants in their respective coordinates agree in absolute value. Consequently
$$
             q_{U_d}R_d=dR(F_d)^2,\qquad
             q_{W_d} i_d R_d=d\,m_d^2 R(F_d)^2.
$$
This gives (1) for the index.

The dihedral permutation identity gives $\zeta_{M_d}=\zeta_K(\zeta_{F_d}/\zeta_{\mathbf Q})^2$. Indeed the regular character is the permutation character on the two cosets of the rotations plus twice the permutation character on the reflection cosets minus two trivial characters, by evaluating on identity, nonidentity rotations and reflections. The same identity on Artin conductors gives $|\operatorname{disc}M_d|=D|\operatorname{disc}F_d|^2$. The roots of unity of all three fields have order two and the signatures give
$$
                 h_d R_d/h_K=h(F_d)^2 R(F_d)^2 .
$$
This proves (1) for the class number. Taking Möbius quotients removes the factor three for every $d>3$. The index quotients are integers by the full torsion-coordinate theorem and the class-number quotients by §1. Thus their rational square roots are themselves integers.
