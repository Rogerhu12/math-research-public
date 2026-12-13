# A single determinant matrix compares all decomposable points on a Moret–Bailly line

Use [the elliptic-norm interpretation](R2119-angular-counts-as-elliptic-norms-on-a-line-of-principal-polarizations.md) with any coefficients $u_m$. Keep $B,\lambda_B$, the rational lines $l$ in $W$ and the principal quotients $\pi_l:B\to A_l$. Put $Q=p^2$, $D=(p-3)(p+1)$. Choose a basis of $\operatorname{Lie} B$ and a rational vector $v_l\ne0$ on each line, all over $\mathbf F_Q$. The tangent of $W=\alpha_p^2$ is the full Lie space.

For $g:A_l\to Z$ define $c_l(g)$ by
$$
                   d(g\pi_l)(w)=c_l(g)\det(v_l,w),
$$
using the normalized frame on $Z$. The left side kills $v_l$ and $c_l(g)\in\mathbf F_Q$. Put
$$
 X_l=\sum_{m=1}^t u_m\sum_Z\frac1{w_Z}
                           \sum_{gg^\dagger=[m]} c_l(g)^D,\qquad
 M_{sl}=\det(v_l,v_s)^D .
$$

**Theorem (proved).** For every decomposable $A_s=(E\times F)^{(p)}$ with its product principal polarization, there is a specific $z_s\in\Omega$ and $b_s\in\mathbf F_Q^\times$ such that
$$
                 w_F\mathcal N_{E,F}(z_s)= b_s^D (M X)_s .          \tag{1}
$$
All such equations on this line share **the same** vector $X$. Here one uses the models of the elliptic-norm theorem. Any geometric polarized decomposition can be taken over $\mathbf F_Q$ since the scalar Frobenius on $A_s$ and on those models is $-p$. The ordered factors and a polarized identification may be chosen at each decomposable member.

The whole matrix $M$ has rank $(p-2)^2$, nullity $4p-3$, with explicit kernel below. Nonzero vectors in its image have at least $2p+4$ nonzero entries. In particular (1) gives the restriction to decomposable members of a single polynomial evaluation, with this matrix independent of the elliptic curves. No vanishing on the other members is assumed.

## 1. Changing the starting member

Since the kernel line of $\pi_s$ is contained in $B[\mathrm{Fr}]$, write $f_s\pi_s=\mathrm{Fr}_B$. Put $P_s=f_s^{(p)}:E\times F\to B$ using double twist over $\mathbf F_Q$. Then
$$
             \pi_s P_s=\mathrm{Fr}_{E\times F},\qquad
             P_s^*\lambda_B=p\,\lambda_{E\times F}.
$$
Indeed $\pi_s^{(p)} f_s=\mathrm{Fr}_{A_s}$ by functoriality and surjectivity of $\pi_s$. The polarization formula follows by pullback. The kernel of $P_s$ is a copy of $\alpha_p$ since $\ker f_s=B[\mathrm{Fr}]/\ker\pi_s$. Thus $dP_s$ has rank one and image the line of $v_s$.

Neither factor tangent is killed. Otherwise the kernel of $P_s$ would be the Frobenius kernel of one factor (subgroups $\alpha_p$ of $(E\times F)[\mathrm{Fr}]$ are determined by their tangent). The polarized quotient by it would have polarization the product of a principal polarization and $p$ times a principal polarization, by the pullback formula and uniqueness of descent. Its kernel would be the $p$-torsion of one elliptic curve, of Lie dimension one instead of two. Write $dP_s$ on the normalized first tangent as $b_s v_s$ and on the second as $b_s z_s v_s$.

For $l\ne s$ the degree-$p^2$ kernel of $\pi_l P_s$ lies in $(E\times F)[p]$ and is maximal isotropic by its polarized pullback. It meets neither factor nontrivially since its tangent is the kernel of $dP_s$, and the group schemes in question are local. So it is the graph of a rational anti-isometry $E[p]\to F[p]$ with differential $-1/z_s$. Every rational homomorphism between these group schemes comes from an actual homomorphism modulo $p$. Indeed the differential has at most $p^2$ values, and maps with zero differential kill $E[\mathrm{Fr}]$ and factor through $\alpha_p$ with image in $F[\mathrm{Fr}]$, giving at most $p^2$ choices over $\mathbf F_Q$. The preceding theorem supplied $p^4$ distinct restrictions. By the degree and differential rule, $(-1/z_s)^{p+1}=-1$ and $z_s\in\Omega$.

Apply the preceding theorem with $P_s$ in place of $\pi$ and $s$ the distinguished line. The tangent scalar occurring there is
$$
                  d(g\pi_l P_s|_E)=b_s c_l(g)\det(v_l,v_s).
$$
On $\mathbf F_Q^\times$ the power $D=Q-1-2(p+1)$ gives inverse squared norm, and the same power at zero gives zero. It therefore incorporates both the nonvanishing condition and the weight. The missing line $s$ also gives zero. This proves (1).

## 2. Linear algebra over the residue field

Rescale the representatives to $v_x=(x,1)$ for $x\in\mathbf F_Q$ and $v_\infty=(1,0)$. Other choices only give diagonal scalings. In the determinant expansion the nonzero binomial coefficients in characteristic $p$ are exactly at indices
$$
                  I=\{a+pb:0\le a,b\le p-3\},
$$
by factoring $(1+X)^D=(1+X)^{p-3}(1+X^p)^{p-3}$. The evaluations of $X^a Y^{D-a}$ for $a\in I$ are linearly independent already on the finite chart, since $D<Q$. The determinant matrix is the product of this rectangular evaluation matrix, an invertible weighted reversal on its columns, and the transposed evaluation matrix. This gives the rank and identifies the image. A nonzero homogeneous polynomial of degree $D$ has at most $D$ projective roots, proving the support bound.

Explicitly the kernel has the following basis. Take all the functions equal to $x^r$ at finite points and zero at infinity, where $0\le r\le Q-1$ and $Q-1-r\notin I$. Include also the function $x^{Q-1-D}$ with value one at infinity. Indeed for $0\le r\le Q-1$ the finite pairing against $x^a$, $a\in I$, is zero unless $a+r=Q-1$, when it is $-1$. This is the sole positive multiple of $Q-1$ in range, and the sum for exponent zero also vanishes. The value at infinity affects just $a=D$. These functions have independent finite restrictions and number $Q+1-|I|=4p-3$, as claimed.
