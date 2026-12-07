# A finite congruence representation for the complete oriented theta correspondences

Let $E:y^2=x^3-x$, $O=\mathbf Z[i]$, $X=E^2$, and $L=\mathscr O_E(T_0)$ with the zero rigidification of the original lemniscatic section $U$, $U(0)=1$. Set $V_m=H^0(X,L^m\boxtimes L^m)$ over $K=\mathbf Q(i)$, and $F=U\boxtimes U\in V_1$. Choose once at each admissible $Q\equiv1\bmod8$ the original side $\lambda_Q=\bar\pi$, using the two actual primary $E_1$ Fourier roots and excluding $Q\mid 2m$. All products below use this choice at every occurrence of a given rational prime. In particular the rule includes repeated factors.

Consider the integral Hamilton matrices
$$
 H=\begin{pmatrix}A&B\\-\bar B&\bar A\end{pmatrix},\qquad
 H^\dagger H=nI,\qquad n=N\lambda,\qquad
 \lambda=\prod_Q\lambda_Q^{e_Q}.
$$
Here $n=NA+NB$. Write $D=[\lambda]I$ and use the origin rigidifications. The operator is defined by
$$
 D^*T_{H,\lambda}s=\frac1{n\lambda}\sum_{v\in\ker D}
 T_v H^*s .                                                        \tag{1}
$$
$T_v$ is deck translation for the target pullback; $\ker D$ has $n^2$ elements. For prime $n=Q$, its effective sum on one nonzero column has $Q$ terms and normalization $1/\lambda$, as in the [original complete-section formula](R156-the-complete-two-dimensional-original-theta-transfer.md). Products of these operators act through an actual finite group of isometries. More precisely, for $m=274,438$ their value depends only on the matrix
$$
             \lambda^{-1}H \pmod {4mO}.                            \tag{2}
$$
The same congruence claim holds for products. The rule is an anti-representation in the pullback convention. Both original complete sections for each angle are values of this action on one of two fixed sections, with the exact old calibrations of R156 at the origin.

## Rigidifications and composition

On the square period lattice, the label of the degree-one theta semicharacter is $\nu_0(x+iy)=(-1)^{xy}$. The other dyadic label occurring in the original odd degrees is $\nu_1(x+iy)=(-1)^{xy+x+y}$. If $c=a+ib$, then
$$
       \nu_\epsilon(cz)/\nu_\epsilon(z)^{Nc}
                   =(-1)^{ab(\Re z+\Im z)}.
$$
When $n\equiv1\bmod4$, one of $A,B$ is Gaussian odd; the other is divisible by $2$, since its norm is divisible by $4$. Both have even product of their real and imaginary coordinates. The same holds for $\lambda$. Orthogonality of the two columns of $H$ supplies the cross term of the Appell–Humbert datum, so $H^*(L^m\boxtimes L^m)$ and $D^*(L^m\boxtimes L^m)$ have the same datum and a unique identification respecting the rigidification. This gives (1) by finite flat descent. The identification is defined over $K$ and composes with pullback. The canonical metrics agree.

Put $A_D=\ker D$ and let $e_D$ denote its averaging idempotent. Formula (1) is $\bar\lambda (D^*)^{-1}e_DH^*$. Over any odd isotropic torsion subgroup carrying a deck splitting, the symmetric splitting is unique: the quotient of two symmetric linearizations is a character equal to its inverse. The original deck splittings are symmetric because the rigidified pullback maps commute with inversion; this does not require $s$ itself to be an even section. In particular the $H$- and $D$-splittings coincide on their common kernel.

For $n=Q$ the kernel of $H$ meets $A_D$ in one line, and meets $E[\pi]^2$ in one line. These two lines are paired trivially by the commutator for $H^*(L^m\boxtimes L^m)$, on which both are $H$-deck groups. On the whole of $A_D\times E[\pi]^2$ the commutator is perfect, by the $Q$-Weil pairing and $Q\nmid m$. Thus representatives of the $Q$ cosets of the first line translate $H^*s$ to mutually orthogonal eigenvectors for the second line. Formula (1) therefore preserves the $L^2$ norm of every $s$. It preserves a fixed integral lattice as well. Use the rigidified good abelian-scheme models over one fixed extension with potential good reduction at $2$ and intersect the lattices with $V_m(K)$. Rigidified identifications extend over the models since an integral-fibre vertical divisor is fixed by its scalar at zero. Choose the first or second coordinate according as its column is nonzero on $E[\lambda]$. The resulting $Q$-term sum divided by $\lambda$ is the integral duality trace for $[\lambda]$ on relative one-forms in a Néron frame. The further descent along the other factor preserves integrality by faithful flatness. At both complex embeddings the operator is isometric. Its lattice determinant over $\mathbf Z$ has absolute value one. Hence it is an automorphism of the lattice; the group of lattice automorphisms preserving these positive metrics is finite.

For two oriented words, averaging after pullback gives
$$
 T_{H_1,\lambda_1}\,T_{H_2,\lambda_2}
                 =T_{H_2H_1,\lambda_1\lambda_2}.                    \tag{3}
$$
Here are the details also for a shared prime. After pulling to $D_1D_2$ and removing the common factor $\bar\lambda_1\bar\lambda_2$, the left side becomes
$e_{D_1D_2}H_1^* e_{D_2}H_2^*$.
Indeed pulling the $D_1$-average up through $D_2$ gives the whole $D_1D_2$-average on the $D_2$-invariant section. Every $u\in\ker D_2$ admits $v\in\ker(D_1D_2)$ with $H_1v=u$. On each primary summand supporting $u$, $\bar\lambda_1$ is a unit by the common orientation. Solve $N\lambda_1\,w=u$ in $\ker(D_1D_2)$ on this primary summand and take $v=H_1^\dagger w$. Thus any inner translation lifts to an outer translation. On $\ker(D_1D_2)\cap H_1^{-1}(\ker D_2)$ the pullback linearization of the inner translation equals the outer one by symmetric uniqueness. The outer average absorbs the inner average, giving (3). No primitivity of the product matrix is used, even for $H_2=H_1^\dagger$.

## The actual phase in degree one

For prime $Q$ write $T_{H,\lambda}F=c(H)F$. Integrality over all finite places, rationality and the complex norm give $c(H)\in\mu_4$. For the primary representatives write $A=x+iy$, $B=z+iw$, with $x\equiv1\bmod4$, $y,z,w$ even. Then
$$
                c(H)=(-1)^{(z+w)/2}.                                \tag{4}
$$
Use the normalized full trace $(Q\lambda)^{-1}\operatorname{Tr}_D$ on the section identity (1) of [R42](R42-one-integral-theta-vector-for-both-original-ordinary-periods.md), read at blob 66d1f99f9df739a34279b01d70465afdb773841e. The $\bar\pi F(\bar\pi Z)$ term descends to $QF$. In the term $\pi F(\pi Z)$ all $Q^2$ translates are orthogonal: the kernel $E[\pi]^2$ fixing this pullback pairs perfectly with the translating group $E[\bar\pi]^2$. Its normalized descended multiple of $F$ has absolute value $|\pi|Q/(Q|\bar\pi|)=1$. Thus
$$
           \sum_{H\ {\rm primary}}\epsilon_H c(H)=Q+u,\qquad |u|=1 .
$$
There are $Q+1$ summands in $\mu_4$. The total deficit of their real parts from one is at most two. Every $B\ne0$ is in a four-element orbit under $B\mapsto iB$, with $A$ fixed. The sign $\epsilon_H=(-1)^{(z+w)/2}$ is constant there since $w$ is even. The scalar $c$ is constant there by conjugation with $\operatorname{diag}(i,1)$, which preserves $F$, commutes with $D$ and respects the rigidifications. A four-element orbit must contribute four ones. The two $B=0$ terms have sign $+1$ and equal scalar $c$ by interchanging the coordinates. Now $|2c-1|=1$ and $|c|=1$ give $c=1$. This proves (4) individually.

For any integral Hamilton matrix of norm a product of the specified good primes, exactly one of its four coordinates is odd. Right multiplication by one of the eight integral quaternion units makes it primary, and these units fix $F$. Such a primary matrix factors into primary matrices at the individual rational primes. Indeed an index-$Q$ right or left divisor can be selected in the Hurwitz PID by the local mod-$Q$ rank condition, with a choice also available for the zero matrix mod $Q$. Every norm-$Q$ ideal has its integral primary representative, as in R42. The quotient remains integral: multiplication by an odd-norm integral quaternion preserves the half-integral coset of the Hurwitz order, since it has an odd number of odd coordinates. Normalize the successive factors by integral units. Products of primary matrices stay primary, so any residual right integral unit for a primary product must be one. The sign in (4) is multiplicative on primary quaternions by reduction mod $4$. Consequently (4), after primary normalization, holds for all these composite words by (3). In particular the phase equals one whenever the matrix is scalar modulo $4$. This also applies to the real scalar $QI$.

## From the finite Heisenberg action to literal congruence

Use Weyl translations $W_v$ on $V_m$ indexed by $v\in O^2$ for the point $v/m$. With the symmetric Gaussian convention their exact operator is unchanged under $v\mapsto v+2m t$, $t\in O^2$. This follows from the theta translation formula: the lattice multiplier on $2t$ is one and the commutator half-pairing has integral phase. Given $v$, choose $r\in O^2$ such that $Hr\equiv v\bmod 2m$ and set $u=\lambda r\bmod2m$. These are available since $N\lambda$ is prime to $2m$. Weyl transport by $r/m$ in the two pullbacks sends $W_v$ to $W_u$ after descent. Indeed $H(r/m)$ and $D(r/m)$ differ from the chosen representatives by even lattice translations, and the $D$-deck translations commute with the lift of $W_u$. Thus $T_{H,\lambda}W_v=W_uT_{H,\lambda}$, with no unfixed phase. The degree-$m$ translation representation has scalar commutant: in a Schrödinger basis the modulations distinguish the $m^2$ basis lines and the translations act transitively on them. Hence two congruent matrices $H/\lambda$ modulo $2m$ give operators differing by a scalar.

To determine this scalar take a fixed integral Hamilton matrix $C$ of norm $m$ whose Gaussian entries are both odd. For $m=274,438$ respectively, one may take $(\Re A,\Im A,\Re B,\Im B)=(1,2,13,10),(1,2,17,12)$. The two odd entries square the original dyadic label, so $C^*F$ is a nonzero section of $V_m$ in the same rigidification. Suppose $H_1/\lambda_1\equiv H_2/\lambda_2\bmod4m$ and $T_1=cT_2$. Put $h=H_2^\dagger H_1$, so
$$
 h\equiv kI\bmod 4m,\qquad k=N\lambda_2\,\lambda_1/\lambda_2
                      \pmod {4mO}.
$$
Then $j=Ch C^\dagger/m$ is an integral Hamilton matrix, is scalar mod $4$, and has norm $N\lambda_1 N\lambda_2$. Since $C$ permutes the $D_1D_2$-kernel, (1) gives
$$
 T_{h,\lambda_1\lambda_2}^{(m)} C^*F
       =C^*T_{j,\lambda_1\lambda_2}^{(1)}F=C^*F.
$$
Likewise $T_{N\lambda_2 I,\lambda_2^2}^{(m)} C^*F=C^*F$. By (3) these two operators differ by $c$. Since the section is nonzero, $c=1$. This argument applies to any two words, giving (2) and an exact anti-representation of the subgroup generated by the finite reductions. The images form a group since they are an invertible finite monoid.

## The two original inputs

Write the original norm-$2Q$ lift of R156 in its convention as $M=\bigl(\begin{smallmatrix}\alpha&-\bar\beta\\\beta&\bar\alpha\end{smallmatrix}\bigr)$ and put $N_\eta=\bigl(\begin{smallmatrix}1&-\bar\eta\\\eta&1\end{smallmatrix}\bigr)$. Both $\alpha,\beta$ are odd. Select $\eta\in\{1,i\}$ with $\alpha\equiv\bar\eta\beta\bmod2O$. Then $H=N_\eta^\dagger M/2$ is integral of norm $Q$, and $M=N_\eta H$. For the original $S_d=P_d(z_1)V(\bar\delta z_2)$, the section $N_\eta^*S_d$ belongs to $V_{2d}$ by the matching dyadic labels on the two odd entries. Equating the two rigidified pullbacks yields
$$
          S_{d,Q,u}=T_{H,\bar\pi}^{(2d)}(N_\eta^*S_d).               \tag{5}
$$
This is the complete original section with its full old marking. In particular R156 (3) evaluates (5) with the same signed scalar at the origin. The common group for both rows may use the reduction modulo $\operatorname{lcm}(8\cdot137,8\cdot219)$. For a fixed $Q$ the assignment of the finitely many group elements and of $\eta$ still varies over the actual angle $u$. Formula (5) does not make their multiplicative angular moment a class function of the Frobenius of $Q$ in a fixed number field.


The source used for the degree-one phase is the registered full analytic section identity, including its two actual E1 Fourier roots and original dyadic signs. The present trace calculation determines each individual correspondence scalar from that identity; it does not infer a scalar from finitely many angle samples. The two fixed Hamilton norms used above are exactly 1+4+169+100=274 and 1+4+289+144=438.
