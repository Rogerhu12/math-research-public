# The full weight-two projection of the two Fourier coefficients and two split axis markings

Keep the rational target vector $f=f_T$ for $E:y^2=x^3+225$ on the definite algebra $B=K+jK$ of discriminant three, $K=\mathbf Q(\sqrt{-3})$, $j^2=-1$. We use the order $\mathcal O=\mathcal O_K+j\mathcal O_K$, the actual finite table $W(a,b)$, and $F=F_{p,0}$ of [the three fixed horizontal shells](2026-12-09-three-fixed-horizontal-shells-and-a-two-coefficient-holomorphic-reading-of-the-original-definite-sphere.md). Write $f_E(Q)=\sum a_n Q^n$ for the normalized weight-two newform. The measured scalar $S_{p,2}$ is the squared-Fermat-quotient sum of $f$ on the nonaxial depth-two sphere at $p$. The comparison with the original ordinary derivative, including its rank-zero reference unit, is in [the single horizontal sphere](2026-12-09-the-rotary-symmetry-and-the-single-horizontal-sphere-for-the-definite-quadratic-coefficient.md).

We first identify the complete weight-two eigenform that occurs after the two study-prime Hecke operations. Then we isolate the nonzero fixed-shell logarithmic square using just split axes at two fixed auxiliary primes. Both markings preserve the compact torus characters. We compute their full local toric factors on the original unramified representation, including the action of a torus uniformizer.

## The complete Fourier expansion

Take $p=\pi\bar\pi$ sufficiently large on the full old ray of the preceding paper. Enlarge the fixed ray so that $p$ acts trivially on the principal level of the theta series. Put $k=p-1$,
$$
     F=p^{-2}\sum_{a,b}W(a,b)a^k b^k(a^k-b^k)^2 Q^{Na+Nb}.
$$
It is integral at $p$ and has weight $2+4k$. Its full $q$-expansion satisfies
$$
               T_p(T_p+1)\bar F
                 =12 S_{p,2}\,{\rm Ha}^4\, \bar f_E^{(30)} .          \tag{1}
$$
The bar means reduction at the marked prime, $\mathrm{Ha}$ is the Hasse invariant of weight $p-1$ with $q$-expansion one, and the superscript removes coefficients of index divisible by $2,3,5$. The formula only needs the specified old-depleted form. In fact all three primitive Euler factors of $f_E$ at these bad primes are one. We compare forms on one common fixed level prime to $p$.

For $m$ coprime to $30p$ and $r\ge2$ consider all integral right ideals of norm $mp^r$ whose local quotient at $p$ is cyclic. Holding fixed the local vertex $v_r$, the sum of all other local choices acts on $f$ by $T_m$ at $v_r$. Indeed for $\ell^a\parallel m$ the allowed choices are all index-$\ell^a$ lattices, including central multiples. Their double cosets give the usual unramified $T_{\ell^a}$ in the arithmetic weight-two normalization. In particular at $a=2$ the classes are the primitive sphere and one central sublattice; the scalar action is $a_{\ell^2}=a_\ell^2-\ell$. The operators commute at distinct primes, and $T_m f=a_m f$. Each ideal has exactly twelve generators, by principality and the twelve right units. The resulting sum of their weights is $12 a_m f(v_r)$.

Let $S_r$ be the sum of $f(v_r)$ over unit-slope vertices of depth $r$, weighted by the square of $q_p$ of the slope modulo $p^2$. Thus $S_2=S_{p,2}$ in the residue field. The polynomial on the first column counts precisely the matrices with unit-slope primitive first column, evaluating the indicated weight mod $p$. The missing first columns have both coordinates divisible by $\pi$. Write their generators $q=q'\pi$, now of norm $mp^{r-1}$. The second column gives the same weight from the conjugate coordinates of $q'$, with its unit mask. The factor $\pi$ leaves the old table unchanged and simultaneous conjugation preserves $W$. If the matrix had been nonprimitive, no primitive unit-slope column contributes even in the lower term. This argument tracks the slope modulo $p^2$ since each primitive matrix with determinant divisible by $p^2$ has a unique cyclic image line modulo $p^2$. We obtain
$$
 [Q^{mp^r}]F+[Q^{mp^{r-1}}]F=12a_m S_r\quad\bmod p .               \tag{2}
$$

For the first outward step each depth-two vertex contributes $a_p f(v_2)-f(v_1)$ from its children. At a fixed first-sphere unit parent the values $q_p(u+pj)=q_p(u)-j/u$ run through the full residue field; their squares sum to zero. Hence $S_3=a_pS_2$ in that field. For later steps the weight is constant on all children of each vertex, so the incoming parent contribution, summed with its multiplicity, is $pS_{r-1}$. Consequently $S_{r+1}=a_pS_r-pS_{r-1}$ for $r\ge3$ before reduction with lifted residue weights, and $S_r=a_p^{r-2}S_2\bmod p$. Also $a_{p^d}\equiv a_p^d\bmod p$ in weight two. In weight $2+4k$ the terms with a divisible-index parent in the good $T_p$ Fourier formula contain $p^{1+4k}$ and disappear modulo $p$. Substituting $r=d+2$ in (2) proves (1) at every $mp^d$. At indices sharing a prime with $30$, both operands on the left vanish by the old support and the right vanishes by depletion. This proves the complete expansion. In particular, when the original usual primary group is infinite the whole integral reduction $\bar F$ is killed by $T_p(T_p+1)$ on this ray. This assertion concerns the divided form whose Fourier coefficients use $W$; omitting $p^{-2}$ changes the test.

## Three fixed coefficients with compact torus character unchanged

At every old place the local $j_v$ preserves the one-dimensional target torus-invariant line, since it normalizes $K_v$ and the character is trivial. Its square is central, so the scalar is $+1$ or $-1$. It follows that, starting with any old-unit class with nonzero $W$, one may interchange the two coordinates separately at each old place, up to units, signs or simultaneous conjugation as dictated by left multiplication by $j_v$. Its old argument then changes by right action on that local line and stays nonzero. The norm is a unit, so at least one coordinate is a unit at each old place. Take the first coordinate to be a unit at all three. Locally multiplying the quaternion on the left by its first coordinate's inverse in $K_v^\times$ then sets that coordinate to one without changing the new nonzero value. At two the second coordinate is even. This gives an old residue prescription $(1,b_0)$ of nonzero value.

Choose an ideal-power product $B_0=2^{d_2}\delta^{d_3}5^{d_5}$ with valuations consistent with this prescription for $b_0$ and $d_2>0$. Take $b=B_0\beta$, where $\beta$ is a principal prime generator in the ray class that realizes the prescribed residues, exactly as for the large-coordinate prime in the preceding proof. Let $\ell_2=N\beta$ be good and split. Choose $h>0$ with $2^h\equiv1$ at the two odd old congruences, and set $b_i=2^{hi}b$ for $0\le i\le2$. Choose a second degree-one principal prime $\lambda$ on the full old ray, with $\ell_1=N\lambda>\max_i N b_i$. The three shells
$$
             q_i=\lambda+jb_i,\qquad n_i=\ell_1+N b_i
$$
are coprime to $30\ell_1\ell_2$. Their common old value $w_*=W(\lambda,b_i)\ne0$: at two they have the same reduction as $(1,b_0)$, and the other old markings were preserved.

Use the chosen split matrix
$$
     \begin{pmatrix}a'&-\bar b'\\b'&\bar a'\end{pmatrix}
$$
at both $\lambda$ and $\beta$, with $\infty$ the first column axis and zero the second. For $q'=a'+jb'$ insert the same two masks on the three shells:
$$
      M(q')=\mathbf1_{q'\infty=0\ (\bmod\lambda)}
                         \mathbf1_{q'\infty=\infty\ (\bmod\beta)} .    \tag{3}
$$
They are respectively the conditions $\lambda\mid a'$ and $\beta\mid b'$, as the determinant is a unit at both places. On the nonaxis part of $n_i$ the first condition gives $Na'=\ell_1$, because $\ell_1\mid Na'$ and $\ell_1<n_i<2\ell_1$. Thus $a'=u\lambda$ and $Nb'=Nb_i$. The second condition gives $N(b'/\beta)=N(2^{hi} B_0)$, whose rational prime factors have unique primes above them in $K$. Therefore $b'=v b_i$, $u,v\in\mu_6$. All 36 possibilities occur with the same $w_*$. Terms with zero quaternion coordinate have no unit angular read; they also have zero target old value.

For every sufficiently large good split study prime, form the finite sum on the $i$th shell with joint weight $WM$ and insert $\langle a'/b'\rangle^s$ on the two $\pi$-unit coordinates. Its second derivative $L_i$ at zero then satisfies
$$
 L_i=36w_*\log_p(\lambda/b_i)^2,\qquad
     (L_2-2L_1+L_0)/(36w_*)=2h^2\log_p(2)^2\ne0 .                   \tag{4}
$$
This is a generator sum, as opposed to the unmarked vertex sum in (1). The two axes in (3) are fixed by both compact copies of the split torus. In particular their insertion introduces no nontrivial compact toric character, no increasing auxiliary level as $p$ varies, and no change in the weight-two logarithmic read. The mod-$p$ version after converting the divided logarithms to Fermat quotients reads $2h^2q_p(2)^2$.

## The full split toric functional at either marking

Here is the valuation-direction calculation at either $\ell=\ell_1,\ell_2$. Let $A,B$ denote the unitary Satake parameters of $\pi_{225,\ell}$, with $AB=1$ and $(A+B)\sqrt\ell=a_\ell$. Use its normalized unitary principal series, spherical vector $v=1$ in the compact model, and probability inner product on the maximal compact. Its invariants of principal level one form the permutation representation on $\mathbf P^1(\mathbf F_\ell)$. Write $e_x$ for the characteristic vector at an axis, so the $\ell$-integral automorphism $q$ has $(\ell+1)\langle\pi(q)e_x,e_y\rangle=\mathbf1_{qx=y}$. The dual model may be used to identify column lines from the row realization of the induced representation.

Associate to the two special vectors the two diagonal uniformizers $t_x$, interchanged by the integral Weyl element; the naming of $t_x$ follows the action on the chosen compact model. Then
$$
 R(t_x)v=\frac A{\sqrt\ell}\,v+
             \left(B\sqrt\ell-\frac A{\sqrt\ell}\right)e_x .          \tag{5}
$$
For example with $t_x=\operatorname{diag}(\ell,1)$ in the bottom-row realization, the bottom row of $k t_x$ has unit content except when the second entry of the bottom row of $k$ is zero modulo $\ell$. On that single line it has content $\ell$. Normalized induction gives the two displayed values by the diagonal part of the Iwasawa decomposition. Integral Weyl conjugation handles the other axis. Temperedness ensures the denominator in (5) is nonzero.

Let a full local toric functional have eigenvalue $\theta(t_x)$ on $R(t_x)$. For an unramified character the values at the two axes are mutual inverses. On the dual functional the eigenvalues are reciprocal. Evaluating (5) gives the ratio
$$
       \frac{L_\theta(e_x)}{L_\theta(v)}
           =\frac{\theta(t_x)-A/\sqrt\ell}{B\sqrt\ell-A/\sqrt\ell}.    \tag{6}
$$
Equivalently this is an identity without division after cross-multiplication. In particular it does not use invariance of $e_x$ under a uniformizer. At the trivial full character the spherical toric integral is nonzero: the unramified local Waldspurger factor has nonzero local Euler factors; equivalently summing the absolutely convergent spherical diagonal matrix coefficient along the apartment gives the same value. Pairing (6) with its contragredient, interchanging $A,B$, shows that the complete normalized local bilinear factor of **either** choice of input and output axes is
$$
 \frac{(\ell+1)(1-A/\sqrt\ell)(1-B/\sqrt\ell)}
 {(B\sqrt\ell-A/\sqrt\ell)(A\sqrt\ell-B/\sqrt\ell)}
               =\frac{\ell+1}{\ell+1+a_\ell}.                        \tag{7}
$$
It is a fixed positive rational number by Hasse's bound and a unit outside finitely many study primes. At a pure study-prime character, the unramified eigenvalues in (6) are retained. These formulas give the local toric contribution after passage to the original global representation. The finite products of local incidence functions in (3), inserted in a complete raw shell, still require the global isotypic projection. Formula (1) determines that projection after the stated two Hecke operations for the unmarked form. An implication from (4) at the three fixed indices to a nonzero unmarked scalar in (1) has not been established.
