# A fixed alternating map for the conductor-one classes on all admissible division curves

**Hecke orientation correction (2026-12-06):** This text uses the corrected positive-coset cycle and polarized quotient. See [the correction and dependency diagram](R118-supplement-positive-coset-and-dual-cm-axes.md); the original angular table is unchanged.

Fix a sufficiently large split study prime $p$, a coefficient embedding $k=\mathbf F_p$, $K=\mathbf Q(i)$, a sign $\nu$ of the normalized R118 quotient, and the fixed neat old cover of the two-inert-star formula. Use division and auxiliary primes on the deep progression $r\equiv-1\bmod p$ and $r\equiv-1$ at the fixed old level. Discard the fixed bad primes. The two inert primes of a star are always distinct. We use the following full original data.

* Put $T^0=V_{\bar\Pi}^\vee(1)\simeq V_\Pi$ in one fixed $G_{\mathbf Q}$ model. Over $G_K$ the old $\eta$ twist has axes $U=\bar\rho$ and $V=\rho\tau_{137}$, respectively from $E_1$ and $E=E_{137}$. Fix bases $e,f$ of these lines. Fix a basis $e'$ of the Weil dual $U'=U^\vee(1)$, realized on the other $E_1$ axis, and a generator of $\mu_p$. All local coordinates below are written in these fixed bases.
* For each admissible inert $q$ take the actual distinguished submodule, its dual quotient of the Jacobian of discriminant $2q$, its normalized period generator $j_{\nu,q}$, and its fixed $\eta$-weighted conductor-one point $P_{0,q}$. Choose a $G_{\mathbf Q}$ identification of the dual quotient with $T^0$. Its scalar is permitted to vary with $q$ and will be removed explicitly. Write $z_q=q_{\nu,*}\kappa(P_{0,q})$. The conductor-one local calculation, before its dimension argument, gives $z_q\in S=\operatorname{Sel}(K,V)$ under the usual elliptic conditions, with $\operatorname{loc}_q z_q=0$. Indeed the conductor-one toric period gives zero singular row, the actual Kummer class lies on the mixed coefficient line, and the $E_1$ usual Selmer group vanishes. These facts do not require $\dim S\ge3$.
* Choose at each admissible $r$ an embedding of the old algebraic field in $\overline{\mathbf Q}_r$ compatible with the fixed Gaussian marking and an arithmetic Frobenius $j_r$ in its decomposition group. For $x\in S$ put $\lambda_r(x)=x(j_r^2)$ in the $f$-coordinate. The residual action of $G_{K_r}$ is trivial. Evaluations below are therefore independent of cocycle coboundaries. The relevant inert-star angle $J_r:\mathbf F_{r^2}^\times/\mathbf F_r^\times\to k$ is fixed once at each $r$. For the displayed numeric finite-row convention take $J_r$ normalized by the reduction of the chosen $\mu_p$ generator on the norm-one residue circle, namely $u^{(r+1)/p}=\bar\zeta_p^{J_r(u)}$ in its chosen orientation. An arbitrary nonzero $J_r$ introduces its known reciprocal scaling in the corresponding finite-row factor. Take a tame inertia lift $\tau_r$ whose image generates the $p$-part of the anticyclotomic $r$-ray quotient with $J_r=1$. This is possible by total ramification. Write $x_f=x(j_r^2)$ and $x_s=x(\tau_r)$, using subscripts $f,s$ for finite and singular coordinates in local formulas. The local Tate form between $U$ and $U'$ is $t_r(x_f y_s-x_s y_f)$ in the chosen bases, for a nonzero $t_r\in k$. This specifies its normalization without making a simultaneous identification of residue-field generators at different primes.

Let $\mathcal H(q,s)\in k$ be the actual mixed coefficient, obtained from the original Hamilton $\eta(t)\Phi(tg_qg_s)$ on the two stars by multiplying by $J_qJ_s$ and summing on the canonical joint quotient. The fixed coefficient embedding is applied to this sum. The two disjoint adelic factors commute and this convention gives $\mathcal H(q,s)=\mathcal H(s,q)$. If one interchanges the two residue orientations in a single coordinate the corresponding $J_r$ changes at that prime in every occurrence. We use the full signed old trace throughout. On the indicated neat $3$ cover, the number of old sheets at conductor one is $h=4$; the $s+1$ fibres on every old sheet are literal. The joint unit quotient accounts for the additional factor two in the finite-row formula.

**Two factors of the original mixed coefficient.** Let $L_q\subset U\oplus V$ be the local Kummer coefficient line of the $q$-division curve. There is a unique $E_q\in k^\times$ such that evaluation at the actual $j_{\nu,q}$ of a coefficient in $L_q$ is $E_q$ times its $e$-coordinate in our $T^0$ model, with values written in the chosen $\mu_p$ generator. Both maps on $L_q$ are nonzero. Define $F_r$ to be $j_r$ acting on $T^0$ without the $\eta$ twist; on this progression the twist on $G_{K_r}$ is trivial. Define $v_r$ by
$$
                -rF_r^{-1} f=v_r e .
$$
Here $v_r\ne0$: inert Frobenius interchanges the two inducing CM axes. In particular the factor $v_s$ used on the curve of discriminant $2q$ comes from the fixed $G_{\mathbf Q}$ representation $T^0$ at $s$ and has no $q$-dependence.

The usual group of $U'$ also vanishes for large $p$. Relax its local condition at $q$ and keep the usual conditions everywhere else. By Poitou–Tate and the vanishing of the two opposite usual $E_1$ groups there is a **unique** class $u_q$ in this relaxed group with singular coordinate $1$ in the $e'$ basis. For $s\ne q$ put $G(q,s)=(u_q)_{f,s}$ for its finite value at $s$. Apply the actual inert-conductor descent to the $q$-division curve and the $s$ star, without imposing $z_q=0$. Write $w_s$ for the $U$ component of its derived class. At $s$ the earlier geometric formula gives
$$
                 (w_s)_{s,s}=v_s\lambda_s(z_q).
$$
Its localization is usual away from $s$, including $q$: the original one-inert-star component row at $q$ is zero by the norm support and the whole local class is an actual Kummer class on $L_q$. The finite component on the same line is computed by the two smooth points with directions $\theta,\theta^q$ and the geometric operator $W_q^{-1}\operatorname{Fr}_q$. With the $J_r$ conventions and the full old trace the finite result is
$$
                 E_q(w_s)_{f,q}=-2h\nu\,\mathcal H(q,s).
$$
These are statements about the same class. In the first identity the cyclic derivative is normalized by $J_s(\sigma_s)=1$; its auxiliary fibre sum has no division by the prime-to-$p$ part of $s+1$. Pair $w_s$ with $u_q$ globally. Only the two indicated places contribute and the result is
$$
 t_q(w_s)_{f,q}=t_s v_s\lambda_s(z_q)G(q,s),\qquad
 \mathcal H(q,s)=U_q V_s\,\lambda_s(z_q)G(q,s),\quad
 U_q=-\frac{E_q}{2h\nu t_q},\quad V_s=t_s v_s .                       \tag{1}
$$
In particular this fixed notation uses a prime in the subscript of $U_q$ only for the scalar in (1); the unadorned $U$ is the elliptic coefficient module.

**Reciprocity for the rank-zero factor.** Use the actual $E_1$ action of a fixed global complex conjugation $c$ to take a $U'$ cocycle $u$ to a $U$ cocycle $u^\dagger(g)=c\,u(cgc^{-1})$. For each admissible $r$, conjugation transports its finite coordinate to $c_r u_f$ and its singular coordinate to $r c_r u_s$, for one $c_r\in k^\times$. Explicitly $c_r$ is the scalar in our fixed bases of $c\,U'(j_r c)^{-1}:U'\to U$. This uses $j_r$, not a complex conjugation in the local decomposition group: writing $d=j_rc\in G_K$, the $d$-conjugation cocycle identity converts $cgc^{-1}$ to $j_r g j_r^{-1}$ up to coboundary. Locally the action on coefficients is trivial, $j_r$ fixes $j_r^2$, and on the tame quotient $j_r\tau_rj_r^{-1}$ acts as $\tau_r^r$. Thus the two scalar factors hold for ramified as well as unramified classes in this calculation.

Pair $u_s^\dagger$ with $u_q$. Away from $q,s$ the local values are usual and complementary. At $q$ the contribution is $t_q c_q G(s,q)$ and at $s$ it is $-t_s s c_s G(q,s)$. Since $s=-1$ in $k$, putting $C_r=t_r c_r$ gives
$$
                  G(s,q)=-\frac{C_s}{C_q}\,G(q,s).                    \tag{2}
$$
Define $d_r=U_r C_r/V_r$. All three factors are nonzero and use a single inert prime. From the literal symmetry of $\mathcal H$ and (1)–(2), whenever $G(q,s)\ne0$,
$$
             \lambda_s(d_q z_q)=-\lambda_q(d_s z_s).                 \tag{3}
$$
A rescaling of the identification with $T^0$ at $q$ rescales $z_q$ and $E_q$ inversely, so $d_qz_q$ is unchanged.

**Realizing the missing finite rows.** Given distinct admissible $q_1,\ldots,q_b$ and any $\lambda\in S^\vee$, there exist further admissible primes $s$ with
$$
    \lambda_s\in k^\times\lambda,\qquad  G(q_i,s)\ne0\quad(1\le i\le b).          \tag{4}
$$
For fixed $p$ and finite list the corresponding Frobenius classes have positive density. First prescribe the displayed evaluations exactly at one Frobenius representative and one prime of the normal field over the prime of $K$. Changing that choice over $K$ multiplies each one-dimensional unramified evaluation by its Galois-character scalar, the same scalar for every member of $S$. Thus the projective statement (4) holds with the embeddings fixed in advance. A rational inert Frobenius has a representative over the unique place of $K$ as specified below; its rational conjugates are already conjugates under $G_K$, since the representative itself belongs to the other coset. Work over a fixed normal field containing the old congruence marking and the elliptic $p$-torsions, of degree prime to $p$ for large split $p$. Restriction on the residual classes is injective. On its Galois kernel these classes are additive homomorphisms. The restrictions of a basis of $S$ and the $u_{q_i}$ are linearly independent in their common Cartan character after splitting the old quadratic twist: the $u_{q_i}$ have a nonzero inertia value at precisely their respective $q_i$ among these primes, while all the elements of $S$ are unramified there. The fixed old field may be taken unramified at the admissible $q_i$, and the good elliptic torsions are unramified there. The conjugate of this system lies on the other, distinct split Cartan character. Its joint image with the first system is therefore the direct sum of the two full translation spaces. Choose an element $A$ of this kernel taking arbitrary prescribed values on the first system and zero on its conjugate. In the coset of complex conjugation a Frobenius $cA$ gives $(cA)^2=(cAc^{-1})A$, so the valuations on the **one** $K$-prime over $s$ are precisely the prescribed additive values. Impose the original congruences by the already fixed cyclotomic marking. Chebotarev on the finite normal closure proves (4). All comparisons in (1)–(3) can therefore keep their original fixed marked embeddings.

**The fixed map.** Write $\widetilde z_q=d_q z_q$. There is a unique alternating $k$-linear map
$$
                        A_p:S^\vee\longrightarrow S,\qquad
                        \widetilde z_q=A_p\lambda_q                  \tag{5}
$$
for all the admissible division primes. To see this, choose $q_1,\ldots,q_D$ so that their finite functionals are a basis of $S^\vee$, which is possible by (4). Define a linear map $A$ by $\lambda_{q_i}(A\lambda)=-\lambda(\widetilde z_{q_i})$. For any fixed $q$ and any $\lambda$, realize (4) simultaneously for these basis primes and $q$ (remove a repeated index if needed). Write $\lambda_s=b\lambda$ with $b\in k^\times$. From (3) with all the basis primes one gets $\widetilde z_s=A\lambda_s$, and then (3) for $q$ gives $\lambda(\widetilde z_q)=-\lambda_q(A\lambda)$ after canceling $b$. Thus for every $q$, $\widetilde z_q=-A^t\lambda_q$. Applying this to the same $s$ gives $A\lambda=-A^t\lambda$ for all $\lambda$. This proves (5), as $p$ is odd. It also shows that one may use any compatible embeddings on the fixed primes in (5), without treating their simultaneous evaluation at another prime as independent Frobenius elements.

The original projected rational points $P,P'$ are independent in $S$ for large split $p$. If $D=\dim S=2$ they are a basis, so there is one scalar $a_p\in k$ for which, with the convention $(P\wedge P')\lambda=\lambda(P)P'-\lambda(P')P$,
$$
      d_q z_q=a_p\{\lambda_q(P)P'-\lambda_q(P')P\}
             \qquad\text{for every admissible }q.                    \tag{6}
$$
If $D\ge3$, the original conductor-one vanishing theorem applies to each $q$, and $A_p=0$; one can take $a_p=0$ in (6) with the same two original points. Hence (6) holds throughout the stated large split study primes. A first nonzero mother at one $q$ would give $D=2$ and $a_p\ne0$; at that same $p$ all division primes with $\lambda_q\ne0$ would then have nonzero mothers in the precise directions shown. The scalar $a_p$ and its possible vanishing as $p$ varies are not determined by the reciprocity calculation.
