# R1451 — 完整算术酉群与三条原对数周期的有限普通Brandt模型

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-arithmetic-unitary-group-and-a-finite-ordinary-brandt-model-for-the-three-original-logarithmic-periods.md)。以下保留全部证明正文。

# The arithmetic unitary group and a finite ordinary Brandt model for the three original logarithmic periods

Use the choices, degree-$d$ ordinary measures $\mu_s$, and raw two-variable sections $H_X,H_S$ of [the conditional distribution identities](../notes/2026-12-08-two-conditional-logarithmic-identities-and-noncommuting-distribution-relations-for-the-original-theta-rows.md), equations (1)–(9). In particular $E:y^2=x^3+1$, $K=\mathbf Q(\sqrt{-3})$, $p=\pi\bar\pi$ is a sufficiently large split rational prime, the physical embedding makes $\pi$ a nonunit, $\rho=\pi/\bar\pi$, and $B=\left(\begin{smallmatrix}1&-2\\2&1\end{smallmatrix}\right)$. In the raw coordinates $d=72$ on each factor. The unaveraged section after $B$ has degree $360$ on each factor. We first establish the full arithmetic covariance. We then take the fixed split ray $\pi\equiv\bar\pi\equiv1\bmod720$ so that the elementary radial step has length one. All old rows and all quotient groups away from $p$ stay fixed as $p$ varies on this ray.


## The full old congruence group by a two-variable connected Fourier sum

The same covariance actually holds on a finite-index congruence subgroup of the rational unitary group, without a generating assertion for the reflections (9). Normalize the generator $\pi$ at 3 by $\pi\equiv1\bmod3$, possible since $\mu_6\to(\mathcal O_K/3)^\times$ is bijective. This changes previous $\rho^{t_0}$ by no factor, since $t_0$ is divisible by 6 (or on the $t_0=1$ ray the generator was already primary). For $d=72$ let
$$
 \Gamma_d=\{g\in U_2(\mathcal O_K[1/p]):g\equiv I\bmod 2d\,\mathcal O_K[1/p]\}.
$$
For any $s$ on the symmetric product line of degrees $(d,d)$, its extended measure satisfies (8) for every $g\in\Gamma_d$. The argument works also at $d=360$, or at a fixed positive multiple of 6 after choosing a suitable initial radial exponent. Thus both complete raw graph measures, before angular projection, satisfy this assertion at their original degree 72.

First assume $g_\pi$ is integral and write $m=v_p(\det g)\ge0$. Put $A=g^{-t}=\bar g$, $L=\Lambda^2$ and $J=(AL+L)/L$. All entries are integral away from $p$. At $\pi$, $A_\pi=g_\pi^{-t}$ takes the standard lattice onto a superlattice; at $\bar\pi$ it takes the standard lattice into itself. Consequently $J$ is a $K$-CM division subgroup (an $\mathcal O_K$-submodule) of $E[\pi^R]^2$ for sufficiently large $R$, of order $p^m$. Under the fixed connected parametrization it identifies with the complete additive character annihilator of $g_\pi\mathbf Z_p^2$. Indeed the annihilator lattice in the dual $\mathbf Q_p^2$ is $g_\pi^{-t}\mathbf Z_p^2$; changing the primitive connected torsion generator multiplies both coordinates by the same local unit and preserves this subgroup. We may increase $R$ until $\pi^R,\bar\pi^R\equiv1\bmod2d$.

For the product theta metric denote by $T_w^d$ the reduced translate, with the original half multiplier and the sum of the Hermitian pairings in both coordinates. Consider the entire function
$$
                 P_g s(z)=\sum_{w\in J}(T_w^d s)(A z).             \tag{10}
$$
Take representatives in $AL$. A change of such a representative adds a vector in $L\cap AL$; it acts trivially because the product cocycle for the lattice $AL$ is trivial (the form is positive unitary and $d$ is even), and a period acts trivially on $s$. For the physical $p$-adic interpretation representatives can be chosen as $w=A\bar\pi^R v,\ v\in L$. They fill $J$ since $\bar\pi^R$ is a unit on $J$, and they lie simultaneously in $AL$ and $(\bar\pi^R/\pi^R)L$ by enlarging $R$. In the latter lattice the ordinary connected translate of a section is precisely its reduced complex translate coefficient by coefficient: this is the two-coprime-power rigidification and the full-germ identity (6) of the opposite-tower comparison. Apply that identity in the two coordinates to a tensor decomposition of $s$. Thus (10), composed with the formal multiplicative coordinate, is exactly $p^m$ times the Amice germ of $C\mapsto\mu_s(g_\pi C)$. This follows also by the ordinary finite Fourier projector onto $g_\pi\mathbf Z_p^2$, followed by pullback of characters via $g_\pi^{-t}$; any denominator in the latter matrix is harmless on a sufficiently small neighborhood of the origin in characteristic zero. The measure on the left of this Fourier comparison is bounded.

The sum before substitution by $A$ is invariant under reduced translation by $AL$, since it permutes the representatives and its product cocycle is 1 there. Unitarity now makes $P_gs$ a section of the same product line over $L$. It commutes with the full degree-$d$ theta group. In detail, start with a label $u\in L/d$, and replace its lift by $p^j u$ with $p^j\equiv1\bmod2d$, $j$ sufficiently large. The operator attached to $u$ was unchanged. For the new lift, $Au-u\in2L$: this follows at every finite place away from $p$ from the congruence condition, and at the primes over $p$ from the deep factors just inserted. Also the commutator $e_d(u,w)$ is one for every chosen $w$, since its denominator is bounded by a fixed $p$-power before changing $u$. The unitary substitution sends the output translation $T_u^d$ to $T_{Au}^d$ before substitution. The difference $Au-u\in2L$ permits $T_{Au}^d$ to agree with $T_u^d$ on the input after commuting through the sum; the possible commutator of $Au$ with $w$ is likewise one by choosing $j$ large enough. Thus $P_g$ is scalar by the two independent primitive Heisenberg pairs on $E[d]^2$; their Schrödinger representation on the product space is irreducible.

Write the scalar $c_g$. The terms before substitution in (10) have distinct characters under translation by $L$, given by $\lambda\mapsto e_d(\lambda,w)$: the only possible coincident labels would differ by $d$-torsion, whereas $J$ is $p$-primary. They are pairwise orthogonal in the invariant metric integrated on a common sublattice such as $L\cap AL$, with normalized volume. Each term has the same squared norm; $A$ is unitary. It follows that $|c_g|^2=p^m$. Evaluate on the product of the two sections $S(z_i)^d$ from (6), of value 1 at the origin. The sum is algebraic over $K$ and fixed by Galois over $K$ since $J$ is stable under all scalar CM actions and the reduced values have their connected rigidification. The sum is integral outside 2 by the individual opposite-tower valuation calculation, including terms with a zero coordinate. At the physical place it has valuation at least $m$ by the full Fourier calculation and integrality of this product measure. The norm fixes both valuations over $p$ and that over 2. Thus $c_g=\epsilon\pi^m$ for $\epsilon\in\mu_6$. Use $s_* \boxtimes s_*$, $s_*=(-y\sigma^3)^{d/3}$, exactly as after (6). The diagonal action applies the same $u\in\mu_6$ to the two coordinates. The subgroup $J$ is an $\mathcal O_K$-module, so it is preserved. A nonzero coordinate of a nonzero point cannot be fixed by $u\ne1$, since $N_K(u-1)$ is supported on 2 and 3. Thus this simultaneous action has free orbits on $J\setminus\{0\}$, the reduced values at all of them are integral over 3, and the origin contributes one. So $c_g\equiv1\bmod3$; as $\pi$ is primary, $c_g=\pi^m$. Dividing (10) by $p^m$ gives the scalar $\bar\pi^{-m}$ in (8).

For arbitrary $g\in\Gamma_d$, multiply by a sufficiently high scalar $\rho^{t_0 j}I$ to put its $p$-matrix in the integral case. This scalar is itself in the same old congruence group, and the central extension formula above removes it, for all compact opens of $\mathbf Q_p^2$. The congruence group at this single degree does not alter the fixed old vectors: the Schur statement acted on the entire product space and hence on the raw $H_i$. The bound on translates of each marked periodic axis through the standard vertex holds for the group generated by $\Gamma_d$ and (9) as well, by the same integral stabilizer argument. The additional distribution symmetries and their transported conditional tests do not on their own supply a nonzero value for the original usual-primary criterion.


## The ordinary eigenfunction on a quotient with a fixed finite set of old states

From now on take the fixed ray specified above. Denote by $\widetilde\mu_s$ the extended measure of a section $s$ at degree $(d,d)$ with $\pi\equiv\bar\pi\equiv1\bmod 2d$. For a full $\mathbf Z_p$-lattice $L_0\subset\mathbf Q_p^2$ write $n(L_0)=v_p(\det M)$ for any matrix $M$ whose columns form a basis of $L_0$. It can be negative. Put $\alpha=\bar\pi$ in the chosen completion. The function on tree vertices is
$$
       f_s([L_0])=\alpha^{n(L_0)}\,\widetilde\mu_s(L_0).
                                                               \tag{11}
$$
It is unchanged by homothety. Multiplication by a $p$-adic unit preserves $L_0$ as a set. In particular $pL_0=\rho L_0$, since $p/\rho=\bar\pi^2$ is a unit. The scalar law for $\rho I$ multiplies the measure by $\alpha^{-2}$ and the determinant exponent goes up by two. The arithmetic covariance gives invariance of (11) under $\Gamma_d$.

The degree-$(p+1)$ adjacency operator on the Bruhat--Tits tree satisfies
$$
                    T_p f_s=(\bar\pi+\pi)f_s .                    \tag{12}
$$
Indeed the neighbors of $[L_0]$ are represented by its $p+1$ sublattices of index $p$. A vector of $L_0\setminus pL_0$ belongs to exactly one of these, and a vector of $pL_0$ belongs to all of them. Sum their measures using the scalar law just proved and multiply by $\alpha^{n(L_0)+1}$. This gives $\alpha(1+p\alpha^{-2})f_s([L_0])$. In particular the coefficient in (12) is the sum of the two CM generators in the selected ray normalization. Its unit root is $\alpha$.

The full unitary group $\mathcal U=U_2(\mathcal O_K[1/p])$ is transitive on the exact $p$-adic lattices. Prescribe the local $\mathcal O_K$-lattice in $K^2$ to be $L_0$ at $\pi$, its Hermitian dual at $\bar\pi$, and the standard lattice at all other finite places. Patching these finitely many lattice conditions gives a positive definite self-dual global Hermitian lattice. It is free since $\mathcal O_K$ is a PID. To see that its Hermitian form is standard choose a shortest nonzero vector of squared length $a\in\mathbf Z_{>0}$. This vector is primitive and extends to a basis. The determinant in this basis is the positive rational unit 1 by self-duality. Adding an integral multiple of the first vector to the second makes the cross term $c$ satisfy $|c|\le a/\sqrt3$, by the covering radius of the triangular Eisenstein lattice. If the second length is $b$, then $b\ge a$ and $1=ab-|c|^2\ge 2a^2/3$. Hence $a=1$. Remove the integral cross term and the second vector also has norm one. Such an orthonormal basis supplies the desired rational unitary matrix, integral with integral inverse outside $p$. This proves the transitivity claim. The stabilizer of the standard exact lattice is the integral unitary group, consisting of monomial matrices with entries in $\mu_6$.

It follows that the vertex quotient by $\Gamma_d$ has at most $|U_2(\mathcal O_K/(2d))|$ states, uniformly in $p$. The function can in fact be computed from the original fixed linear system by the finite theta action, up to a bounded finite choice of scalars independent of $p$. To verify this, for any $g\in\mathcal U$ use the construction (10), first with $g_\pi$ integral, then multiply by a central power of $\rho$ to reduce to that case. Even without the congruence on $g$, the sum is a section of the *same* line: the translation invariance by $AL$ and the unitary multipliers proved above did not require $g\equiv I$. Define $W_p(g)s$ by its measure on the standard lattice,
$$
           \mu_{W_p(g)s}(C)=\alpha^{v_p(\det g)}
                                 \widetilde\mu_s(gC).
                                                               \tag{13}
$$
At an integral $g_\pi$ this section is $\alpha^{m}p^{-m}P_gs$. The central distribution identity makes the definition independent of the clearing power at a general $g$. The extended measures obey the same identity, since central scaling commutes with $g$. Therefore $W_p(g)W_p(h)=W_p(hg)$, and (8) puts $\Gamma_d$ in its kernel. In particular the image is finite. Equation (11) for $L_0=g\mathbf Z_p^2$ now gives exactly $(W_p(g)s)(0,0)$.

To bound the possible matrices uniformly in $p$, fix the reduced theta operators at $E[d]^2$ with lifts in $(d^{-1}L)/(2L)$. Repeating the commutation calculation for (10) before using $g\equiv I$ shows that its intertwining automorphism sends each such label to $\bar g$ times that label modulo $2L$. In that calculation replace the label by $p^j$ times its lift with $p^j\equiv1\bmod2d$ to clear the $p$-denominators. This representative change introduces no central multiplier. The automorphism thus depends only on $g\bmod 2d$, independently of the study prime. For each residue that occurs choose one of these intertwiners once. Irreducibility of the finite theta representation makes any other intertwiner for the same residue a scalar multiple. Both have order dividing the fixed order of $U_2(\mathcal O_K/(2d))$, so their scalar quotient is a root of unity of bounded order. The matrices can be taken algebraic: apply the coordinatewise rigidification in (10) to an algebraic theta basis, write the resulting section in that basis using finitely many Taylor jets of full rank, and use algebraicity of the CM argument matrix. Such a finite system of jets exists by independence of the analytic germs and finite dimension. This proves the asserted fixed finite set of possible old values; it does not make a choice of intertwiner or of a representative at $p$ invisible in (13).

## Projective balls and the four ordinary logarithmic periods

Write $o=[\mathbf Z_p^2]$. Let $\eta_s$ be the pushforward of the restriction of $\mu_s$ to primitive vectors $\mathbf Z_p^2\setminus p\mathbf Z_p^2$ by $(x,y)\mapsto [x:y]$. A projective ball $C_n$ of depth $n\ge1$ is the set of directions with one prescribed primitive line modulo $p^n$. Write $v_n=[L_n]$ for the depth-$n$ vertex, choosing $L_n=\mathbf Z_p v+p^n\mathbf Z_p^2$ for a lift $v$ of that line. For its parent use $L_{n-1}$ with the same $v$ (so $v_0=o$). The set of primitive vectors over $C_n$ is precisely $L_n\setminus pL_{n-1}$; both displayed lattices are contained in the standard lattice. Hence
$$
           \eta_s(C_n)=\alpha^{-n}
                    \big(f_s(v_n)-\alpha^{-1}f_s(v_{n-1})\big).
                                                               \tag{14}
$$
The relative exponent of the second term follows from $n(pL_{n-1})=n+1$, not $n-1$. It is the ordinary unit-root boundary distribution on this finite arithmetic quotient with the indicated marking. No averaging over $\mathbf Z_p^\times$ with a $p$-power denominator occurs: the pushforward integrates the constant function on the primitive vectors in each fiber against the original bounded measure. For a $p$-integral invertible matrix, projectivization commutes with pushforward since that matrix preserves the set of primitive vectors.

For a measure $\theta$ on the projective line put $J(\theta)=\int_{\mathbf Z_p^\times}\log_p(t)\,d\theta([t:1])$. For unary measures write $M_k(s)=\int_{\mathbf Z_p^\times}x^k\,d\mu_s(x)$ and $M(s)=M_0(s)$. In the prescribed ray (6) gives $M(s)=(1-\alpha^{-1})e(s)$ for every relevant univariate section. The factor is nonzero since $\bar\pi$ has complex absolute value $\sqrt p$. In fact it is a unit for all sufficiently large primes on the ray: otherwise $a_p=\pi+\bar\pi\equiv1\bmod p$, forcing $a_p=1$ by the complex bound. But $\pi,\bar\pi\equiv1\bmod6$ gives $a_p\equiv2\bmod6$.

On the subset of primitive vectors over $t\in\mathbf Z_p^\times$, both $x$ and $y$ are units and $\log t=\log x-\log y$. It follows exactly that
$$
 J(\eta_{s_1\boxtimes s_2})
    =L(s_1)M(s_2)-M(s_1)L(s_2).
$$
The test here is separately $\mu_6$-invariant. For $\eta_i=\eta_{H_i}$, write $c_i=c_{i,1}+c_{i,2}$ from (1). Use $e(U)=e(a)=e(b)=0$ and (1), (2) to obtain
$$
 \begin{split}
 J(\eta_i)&=6c_i L(U)M(V_i), \qquad i=X,S,\\
 J(B_*\eta_X)&=k L(b)M(j_0),\\
 J(B_*\eta_S)&=k_2 L(b)M(a_0)-k_1 M(b_0)L(a).
 \end{split}                                                   \tag{15}
$$
All coefficients multiplying the three native unknowns are nonzero; $c_X=-\delta$, $c_S=\delta$. In particular the first line with either $i$ reads the true unary logarithm for $E_{-648}$ up to its known nonzero normalization; the last two form a triangular system reading those of $E_{-200}$ and $E_{225}$. These are equalities of entire $p$-adic numbers, including valuations greater than the first digit. They use the same two finite-level old tables and the same two projectively marked apartments. Writing $B$ in the measure variables is essential: $B_*\eta_i$ tests $t\mapsto(t-2)/(2t+1)$ on its true unit locus. No derivative of a rank-zero row remains in (15). A nonzero first or second line implies finiteness of the corresponding usual primary by the criterion in (3) of the preceding note. If the second line vanishes and the third is nonzero, the latter gives finiteness for $E_{225}$.

## The genuine symmetric powers at all weights divisible by six

More of the conditional information survives on this same geometry than just the four weight-two periods. For an even integer $k\ge0$ form the vector-valued function
$$
 f_{s,k}([L_0])=\alpha^{n(L_0)}\rho^{-n(L_0)k/2}
           \int_{L_0}v^{\otimes k}\,d\widetilde\mu_s(v)
                        \ \in\ \operatorname{Sym}^k(\mathbf Q_p^2)
                                  \otimes \operatorname{Frac} O.
                                                               \tag{16}
$$
Multiplication by a unit preserves the lattice; when checking the change of representative $L_0\mapsto pL_0$ the moment scales by $\alpha^{-2}\rho^k$, because $pL_0=\rho L_0$ as sets and the integral uses the changed vector. Thus (16) is homothety independent. On $\Gamma_d$ it transforms by $\rho^{-v_p(\det g)k/2}\operatorname{Sym}^k g$, so this is a section of a specified finite-quotient coefficient system. The same index-$p$ lattice sum gives
$$
 T_p f_{s,k}=(\alpha\rho^{-k/2}+\pi\rho^{k/2}) f_{s,k}.
                                                               \tag{17}
$$
After multiplying the eigenvalue by $p^{k/2}$ it is $\bar\pi^{k+1}+\pi^{k+1}$. The terms of the tensor, evaluated on the polynomials $x^j y^{k-j}$, are the actual mixed moments, with the chosen convention of evaluation on polynomials; no identification of words with identical total degree is used. At the standard vertex they give the entire degree-$k$ Hermite tensor up to the common formal period $\Omega_*^k$. For either nonzero raw $H_i$, there is some fixed positive such $k$, divisible by 6, with a nonzero vector at the standard vertex: its full measure transform is a nonzero analytic germ by (2), its value at $(0,0)$ vanishes, and it is invariant under simultaneous multiplication by $\mu_6$. Independence of this $k$ from the study prime follows by using the algebraic invariant differential coordinate before multiplying by $\Omega_*^k$.

For a homogeneous polynomial $P(x,y)$ of degree $k$, push forward $P(v)d\mu_s(v)$ on primitive vectors to a measure $\eta_{s,P}$. Values on each ball follow by subtracting the two actual tensor moments on $L_n,pL_{n-1}$ in (16). With $6\mid k$, $P=y^k$ is invariant under both old unit rotations, and the two unknown-free mass cancellations still hold on the rows with first rank-two slot. One obtains
$$
 \begin{split}
  J(\eta_{H_i,y^k})&=6c_i L(U)M_k(V_i),\qquad i=X,S,\\
  J(\eta_{B_*H_X,y^k})&=k_X L(b)M_k(j_0),
 \end{split}                                                     \tag{18}
$$
where $k_X$ is the nonzero scalar denoted $k$ in (2), (15). Indeed the possible term with $\int y^k\log y$ on the second factor is multiplied by the zero unit mass of the first factor. On the left of the second formula the tensor weight $y^k$ is in the **output** coordinates; in raw coordinates it is $(2x+y)^k$. The two-term $S$ output for $k>0$ also contains $L(b_0)M_k(a)-M(b_0)\int_{\mathbf Z_p^\times}y^k\log y\,d\mu_a(y)$ in its $k_1$ term. Formula (18) makes no vanishing assertion about this latter expression. The period equations at all weights concern the specified polynomial and the original fixed old projection, even when a different coordinate of the vector in (16) is nonzero.

Equations (15) and (18) give a finite old arithmetic model and identify the actual test on its boundary at each weight. They do not give a nonzero value of one of the marked logarithmic periods for infinitely many $p$. In particular a nonzero tensor at a vertex, or a different translate of a closed geodesic, does not establish a nonzero value of (15).
