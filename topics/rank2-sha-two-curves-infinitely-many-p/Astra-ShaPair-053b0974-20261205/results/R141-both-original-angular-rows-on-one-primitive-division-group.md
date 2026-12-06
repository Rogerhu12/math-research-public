# R141. Both original angular rows on one primitive division group

Use the true opposite Gaussian ray and the integral Hamilton normalizations of R132–R135 and R140. Fix an allowed prime $Q\equiv1\bmod 8$, the same primary $\bar\pi$ as in those formulas, and a generator $T$ of $E[\bar\pi]$. All evaluations are on the odd torsion with the R85 doubled marking. Write $T_d=t_d T$ for the originally prescribed positive-section generator and continue to use its originally prescribed reference generator $(d/d')T_d$. Put $G=\mathbf F_Q^\times/\mu_4$; brackets below are the original angular labels. Set
$$
 (\ell_1,\delta_1,d_1,d'_1,k_1)=(137,11-4i,137,1,1),\qquad
 (\ell_2,\delta_2,d_2,d'_2,k_2)=(73,3-8i,219,3,2).
$$
Let $I_i=E[\delta_i]$, let $\chi_i$ be the Legendre weight in R136 or R139, and retain its paired $\kappa_i$. Write $\lambda=1+i,\ h_1=U_{\rm ar},\ h_2=P_{3,\rm ar}$. The groups $\mathcal T^\times=E[\bar\pi]\setminus\{0\}$ and $I_i^\times=I_i\setminus\{0\}$ are used at their full sizes. The map $(a,s_1,s_2)\mapsto Z=aT+s_1+s_2$ identifies their product with the points of exact Gaussian annihilator $(\bar\pi\delta_1\delta_2)$. Define two elements of the *same* angular group ring on this set by
$$
 {\cal D}_i=\sum_{a\ne0,\ s_1\in I_1^\times,\ s_2\in I_2^\times}
      [a]\,\chi_i(s_i)\,h_{k_i}(Z).                                     \tag{1}
$$
The choice of $Q$ omits the fixed bad model and level primes.

## The arithmetic normalization on mixed points

The multiplicative section quotients $R_b(z)=U(bz)/U(z)^{N b}$ are rational on the doubled curve (R85). The R85 rigidification extends to these mixed groups without an individual choice of roots. If $\beta$ is their Gaussian annihilator, then $\gcd(\Re\beta,\Im\beta)=1$, since it is a product of distinct split prime ideals with no conjugate pair. Each of $v=1\pm\beta,1\pm i\beta$ fixes every point of this group. The four integers $N v-1=N\beta\pm2\Re\beta,N\beta\pm2\Im\beta$ are odd and have gcd one. For any such point $Z$, the equations $u_0^{1-Nv}=R_v(Z)$ are compatible by $R_{bv}(Z)=R_b(vZ)R_v(Z)^{Nb}$ and commutativity. Bézout therefore gives one $u_0=U_{\rm ar}(Z)$. All quotients at these points are regular and nonzero: $U$ has zeros only above a nonzero two-torsion mark, and the endomorphisms in the four equations fix $Z$. Applying the same multiplication identity also gives $U_{\rm ar}(bZ)=R_b(Z)U_{\rm ar}(Z)^{Nb}$ whenever the quantities are evaluated on odd torsion. It agrees with the original pure-ray values by uniqueness. The same-index ratio of two sections retains its rational value at these points. This follows by writing each as $U^e$ times its original rational factor on the doubled marking. All these identities can be used before reduction. At study primes outside the fixed exclusions and distinct from $Q$, the same points have their prime-to-study order on the good elliptic model. In particular the quotients through $U$ and the reference sections used here are units there: the Gaussian pullback quotients extend after cancelling their divisors over the good model, with any vertical scalar fixed by the value 1 at $O$.

There is a single arithmetic gauge in (1). With $s=\sigma/U,\ t=s'$ from R43 and R85 put $u(Z)=s(Z)U_{\rm ar}(Z)$ on the primitive group. It never vanishes there; the zeros and poles of $s$ have two-power order. The addition law gives $s(\lambda Z)=\lambda s(Z)/t(Z)$ and $U_{\rm ar}(\lambda Z)=t(Z)U_{\rm ar}(Z)^2$. Thus
$$
 h_1(Z)=\frac{u(\lambda Z)}{\lambda u(Z)},\qquad
 h_2(Z)=U_{\rm ar}(Z)U_{\rm ar}(\lambda Z)
       =\frac{u(\lambda^2 Z)}{\lambda^2 u(Z)}.                            \tag{2}
$$
The dissimilar degrees $137$ and $219$ of the two old sections are retained.

## Both distribution constants, including the crossed ones

For $\delta=\delta_j$ and either reference put $B_0(z)=h(\delta z), C_0(z)=h(\bar\delta z)$, in this paragraph taking the underlying analytic sections $h=U,P_3$. The even rational function $R=C_0/B_0$ has at most simple poles in the translated $I_j$ above the nonzero half-period zeros of $h$. Its full translate sum $\sum_{s\in I_j}R(z+s)$ descends to the elliptic quotient, where the possible simple poles are at half periods. Evenness precludes each simple pole. Denote its constant value by $c_{kj}$, with row $k=1,2$, column $j=1,2$. The complete constants in these exact frames are
$$
 (c_{kj})_{k,j}=\begin{pmatrix}
     -\delta_1&-\delta_2\\ +\delta_1&-\delta_2
 \end{pmatrix}.                                                          \tag{3}
$$
They correspond to the primary $-\delta_j$ and the reference twist sign $(\ell_j/d')$. One can check all four without using a large-prime assertion at either particular old prime. Use the origin-normalized old polynomial $D(X)=U(\delta z)/U(z)^{\ell}$ from R136 or R139, $D(0)=1$, in the algebra $B=K[X]/(X^{(\ell-1)/4}D(1/X))$ of unshifted nonzero old orbits. Put $r=\bar D(X)/D(X)$, $L_X=-4X/(1-X)^2$, $r_\lambda=\bar D(L_X)/D(L_X)$. The exact regular traces $1+4\operatorname {Tr}_{B/K}(r),1+4\operatorname {Tr}_{B/K}(r r_\lambda)$ are respectively $(-11+4i,11-4i)$ for $\ell=137$, and $(-3+8i,-3+8i)$ for $\ell=73$. These follow by polynomial remainder arithmetic: for either element $v$ reduced in $B$, add the coefficient of $X^j$ in $X^j v\bmod X^{(\ell-1)/4}D(1/X)$ over $0\leq j<(\ell-1)/4$. The four conjugate points in each orbit and the value 1 at the identity are both included.

For a point $Y$ of odd order coprime to $\ell_j$, solve $\bar\delta_j Z=Y$ within its cyclic Gaussian submodule and write $\rho_j=\delta_j/\bar\delta_j$ on that submodule. In each summand the arithmetic denominator of $R(Z+s)$ is $h_k(\delta_j Z)$; its numerator is $h_k(Y+\bar\delta_j s)$. Multiplication by $\bar\delta_j$ permutes $I_j$. Consequently
$$
 \sum_{s\in I_j} h_k(Y+s)=c_{kj}\,h_k(\rho_j Y).                        \tag{4}
$$
The same denominator cancellation in the *weighted* R136 and R139 formulas yields the literal original positive section
$$
 P_{d_i,\rm ar}(aT_{d_i})=
 \kappa_i\chi_i(\bar\delta_i)\sum_{s_i\in I_i^\times}
                  \chi_i(s_i)\,h_{k_i}(\bar\delta_i\,a t_{d_i}T+s_i).
                                                                            \tag{5}
$$
Here $\chi_i(\bar\delta_i)=+1$, from the residues $22$ and $6$, respectively. Every other old factor, including the four 3-neighbors for $219$, is carried by the originally normalized (5).

## The full group ring and every primary angle

Put ${\cal A}_i=\sum_{a\ne0,s_i\in I_i^\times}[a]\chi_i(s_i)h_{k_i}(aT+s_i)$. For $j\ne i$, (4) first sums over the complementary *nonzero* fibre in (1), giving the full angular identity
$$
 {\cal D}_i=(c_{k_i j}\chi_i(\rho_j)[\rho_{j,Q}^{-1}]-1){\cal A}_i,
 \quad
 \Xi_{d_i}=\kappa_i\chi_i(\bar\delta_i)
       [(\bar\delta_{i,Q}t_{d_i})^{-1}]{\cal A}_i.                         \tag{6}
$$
Here subscripts $Q$ reduce modulo $\bar\pi$; the $-1$ removes the zero point of the complementary old group. At $i=1$, $i=\sqrt{-1}$ reduces to $37\bmod137$, so $\delta_2,\bar\delta_2$ have residues $118,25$; their quotient is $65$. At $i=2$, the Gaussian root is $-27\bmod73$; $\delta_1,\bar\delta_1$ have residues $46,49$ and quotient again $65$. Both Legendre values of $65$ are $+1$. Therefore the augmentation factors are $-\delta_2-1,\delta_1-1$ with norms $80,116$. In the group ring of **any primary quotient** of $G$ at an odd study prime $p\notin\{5,29\}$ away from the original exclusions, the corresponding factor in (6) is a unit over the local integer ring. Its augmentation is a unit and the augmentation ideal of a finite $p$-group is nilpotent modulo the local maximal ideal. This applies integrally through every exponent of the primary quotient. Over all of $G$ formula (6) keeps the displayed angular operator.

For every odd $m\mid |G|$ supported away from these exceptions and every group logarithm $J:G\to\mathbf Z/m$, write $J({\cal C})=\sum_a J(a){\cal C}_a$. The original positive row has augmentation zero; (5) gives $\operatorname{aug}{\cal A}_i=0$. In (6) all angular shifts consequently drop out *after* first-moment evaluation: the term involving $J(\rho_{j,Q})$ multiplies this same zero. R140 (4), with $A_{137}=-2,A_{219}=-1,\ e_i=(Q/\ell_i)$, the original $s_{Q,i}$, and $\epsilon_{d_i'}=(Q/d_i')$, now gives
$$
 J(\mathbf H_{d_i,Q})=
 \frac{\kappa_i(\epsilon_{d_i'}\bar\pi-1)}
 {2A_{d_i} e_i s_{Q,i}\bar\pi(c_{k_i j}-1)}
 \sum_{a,s_1,s_2}J(a)\chi_i(s_i)\,
           \frac{u(\lambda^{k_i}Z)}{\lambda^{k_i}u(Z)}
 \pmod m.                                                                \tag{7}
$$
All three sums use precisely the primitive sets in (1). In particular the possibly nonunit varying Euler numerator is present in each row.

For a fixed $i$, the two parts with $\chi_i=+1,-1$ are preserved by $\lambda^{k_i}$, since $(38|137)=+1$ and $(47|73)=-1$. Already on the single-old grid their unsigned total reference masses are each $-(\delta_i+1)(\epsilon_{d_i'}\bar\pi-1)/2$: (4) with the old zero removed gives the sum of the two masses and (5) gives their equality. They are nonzero in characteristic zero. Thus a common gauge and the relation $[D_J,T_\lambda]=-J(\lambda)T_\lambda$ for $(T_\lambda f)(Z)=f(\lambda Z)$ do not give separate additive boundaries on the old sign components. Equation (7) tests one first-step functional with weight $\chi_1$ and a different second-step functional with weight $\chi_2$ on the same integral primitive group. It gives no nonvanishing assertion for those two readings as $Q$ varies.

## Exact constants and review

The [standalone cross-trace certificate](../scripts/r141-crossed-old-traces.mjs) starts from the lemniscatic Hurwitz recurrence, constructs both actual Gaussian division polynomials, and computes the four regular traces in the 34- and 18-dimensional quotient algebras using exact rational BigInt arithmetic. The root read and ran the complete program independently (1,428 ms), obtaining the two pairs displayed in (3). The global reviewer separately recomputed the crossed references from the old polynomials and reviewed the full proof, including the mixed-point rigidification, both inverse angular shifts, the actual primitive conductor, the primary-quotient unit assertion and the unreduced Euler numerators. The group-ring identity in (6) and the original first moments in (7) are the conclusions; no horizontal nonvanishing is inferred from sharing the primitive grid.
