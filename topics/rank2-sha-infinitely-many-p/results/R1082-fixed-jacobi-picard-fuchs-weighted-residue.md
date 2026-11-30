# R1082：固定Jacobi Picard–Fuchs系统及原完整CM全迹的指定Teich加权留数

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

原固定E137、全部f标记、同一规范p-torsion线及Honda角色均保持。下面的无穷级数U/V是固定有理Picard–Fuchs解；每个p的实际全p+1商组成其首盘全部根。特别保留晶体标量b_p、逐marked的真实Frobeniusσ和角因子D_p，最后仍是[原primitive杯积](R1082-primitive-cup-finite-sha-residual-condition.md)所读c0，未由留数表达宣称无穷p的上界。

Let $E:y^2=x^3-137^2x$ and retain the original Gaussian partner notation $I=\mathbf Q(i)$, $\Phi=I_p$, $q=p^2$, $m=p+1$, $f=(2+2i)137$, $s_1^{q-1}=p$, and $t=s_1^{p-1}$. The sufficiently large research prime is inert in $I$. Thus $p\equiv3\bmod4$. Write $h_0=\sqrt{274}$, making the same level-four choice on every curve. The fixed source Jacobi model and its differential are
$$
 C_0:\ w^2=1+v^4,\qquad v=h_0(-x/y),\qquad
 w(O)=1,\qquad \omega_J=dv/w=h_0\omega .
$$
For the physical isogeny $\phi_H:E\longrightarrow E/H$ with $H$ any of the $m$ lines, use the *marked* Jacobi model supplied by the [actual level-four norm construction](R1082-marked-global-jacobi-coordinate.md):
$$
 C_{\lambda_H}:\ w_H^2=1+\lambda_H v_H^2+v_H^4,\qquad
             v_H=\operatorname{Norm}_H(v),\qquad w_H(O)=1 .
$$
Here and below the norm coordinate is a function on the quotient. Put $\Delta_H=\prod_{T\in H\setminus0}v(T)$. Its pullback cotangent identity is
$\phi_H^*(dv_H/w_H)=\Delta_H\,\omega_J$.
For $H=\langle[u]P_1\rangle$, put $\rho_H=[u]^{p-1}t$, so $\rho_H^m=p$. The *other*, strict Honda norm differential $\omega_H$ has $\phi_H^*\omega_H=-\rho_H\omega$.
These two frames are kept distinct. The marked Jacobi parameters reduce to zero, and the level-four model has integral good reduction. Equivalently, $\operatorname{Norm}_H(v)\circ\phi_H$ reduces to $v^p$. The square equation on the quotient reduces to that of $C_0$, and the reduction of the second coordinate is $w^p$, rather than its negative, since its value at the origin is one. Thus under these actual identifications the reduction of *every* $\phi_H$ is the same relative $p$-Frobenius of $C_0/\mathbf F_p$. These statements concern the two Jacobi models; transporting a Weierstrass differential separately by Frobenius would change its $h_0$-factor.

## Two fixed solutions with the complete scalar

Use $\lambda$ as coordinate on the smooth family $C_\lambda$ with $\lambda^2\ne4$. Its invariant differential satisfies the Picard–Fuchs equation
$$
 (4-\lambda^2)\nabla^2 \omega_J-2\lambda\nabla\omega_J-\omega_J/4=0,
 \qquad \nabla=\nabla_{\partial/\partial\lambda}.
$$
In fact the same differential expression on $dv/w$ is exactly
$\tfrac14d((v^5-v)/w^3)$ on the fibers. Put $\theta_0=(\nabla\omega_J)_0$. The reduction of the elementary identity for $d(v^3/w)$ at $\lambda=0$ gives
$\theta_0=[v^2dv/(4w)]$. This de Rham basis is integral at odd $p$. The connection is integral at $\lambda=0$, and the pairing of $dv/w$ with $v^2dv/w$ is $2$ up to the common cup sign: at the two infinities, with coordinate $z=1/v$, the leading terms of the two forms are respectively $\mp dz$ and $\mp dz/z^2$, giving a residue of one at *each* infinity upon multiplying the second form by a local primitive of the first. The factor $1/4$ is a unit.

In the horizontal trivialization with initial basis $(\omega_J,\theta_0)$ the holomorphic class has coordinates $(U,V)$, where
$$
 U(\lambda)={}_2F_1(1/4,1/4;1/2;\lambda^2/4),\qquad
 V(\lambda)=\lambda\,{}_2F_1(3/4,3/4;3/2;\lambda^2/4).
$$
Indeed the four initial data are $U(0)=1,U'(0)=0,V(0)=0,V'(0)=1$. Substituting the even and odd series in the displayed equation gives the two hypergeometric recurrences. The scalar Wronskian is
$$
                  UV'-U'V=4/(4-\lambda^2).
$$

We explain why this normalization computes the scalar of the isogeny on the actual highly ramified fibers. Work with the rational Dieudonné crystal, equivalently the primitive de Rham cohomology of the formal elliptic group. On the open deformation disk it is the horizontal extension of the constant crystalline space. In the Gross–Hopkins construction this is the vector-space trivialization by horizontal sections in the proof of Theorem 1, before passage to projective space; the Gauss–Manin description is the remark immediately after construction of the period map. A lifted isogeny acts on that *crystal* by its special-fiber isogeny, with its scalar intact. Another description is the functorial rigid-to-de Rham comparison on the tube of the smooth proper special fiber, valid after extending to a ramified fraction field: an absolute rigid class restricted to the relative family is horizontal by the defining Gauss–Manin boundary map, and evaluation on each lifted proper fiber is the comparison isomorphism. Taking the map of the two lifts with reduction the stated Frobenius therefore gives the same pullback matrix on the two horizontal bases. This is a rational comparison; the integrality assertions below are proved at the unramified base or independently in the normalized power series. The two solutions converge on the entire open unit disk. In each hypergeometric coefficient each arithmetic progression in its Pochhammer symbols contributes at a prime power a floor differing from the corresponding length divided by that prime power by less than one. More precisely the count in a length-$n$ progression is $\lfloor n/p^j\rfloor$ or one more, while that of $n!$ is the former. The coefficient valuation is consequently at least $-\lfloor\log_p(4n+4)\rfloor$ for $p>3$.

Let $F$ be the pullback of the geometric morphism $(v,w)\mapsto(v^p,w^p)$, considered on this fixed crystalline fiber and extended linearly from $\mathbf Q_p$. It is defined over $\mathbf F_p$. It interchanges the two CM lines: the eigenvalues of $(v,w)\mapsto(iv,w)$ on $(\omega_J,\theta_0)$ are $i,-i$, and composition with relative Frobenius conjugates the endomorphism. As $C_0$ has $j=1728$ and $p$ is inert, the trace is zero (equivalently, the two opposite CM eigenspaces are interchanged) and $F^2=-p$. On the unramified base the Hodge lattice gives $F(\omega_J)\in pH^1_{\rm cris}$ by reduction to pullback by Frobenius in de Rham cohomology, which kills regular differentials. The integral basis above therefore gives the unique actual unit $b_p$ such that
$$
        F(\theta_0)=b_p\omega_J,\qquad F(\omega_J)=-p\,b_p^{-1}\theta_0.
$$
In particular no projective rescaling of the matrix is permitted here. Transporting $\phi_H^*\omega_{J,H}$ now gives, for *every* line,
$$
          U(\lambda_H)=0,\qquad
          \Delta_H=b_pV(\lambda_H)
                  =-\frac{4b_p}{(4-\lambda_H^2)U'(\lambda_H)}.       \tag{1}
$$
The unit $b_p$ is common and defined by the fixed Gaussian model, not by a varying differential on $E/H$.

## The first disk and its genuine root labels

Write $U=\sum_{n\ge0}a_n\lambda^{2n}$. Set $k_0=m/2$. For $0\le n<k_0$ every $a_n$ is integral. At $n=k_0$ the denominator $(1/2)_n$ acquires one factor $p$, while $(1/4)_n$ has none: its first numerator multiple is $3p$. Thus $v_p(a_{k_0})=-1$. For $k_0<n<(p^2-4)/4$ each coefficient has valuation at least $-1$ by the count at a single prime power. Beyond this range the preceding logarithmic bound gives $2n/m-\lfloor\log_p(4n+4)\rfloor>0$; this follows successively on $p^j\le4n+4<p^{j+1}$, $j\ge2$, from $(p^j-4)/(2m)>j$ for sufficiently large $p$. In $\lambda=tY$ on the closed unit disk, the reduction of $U(tY)$ consists precisely of $1+p a_{k_0}Y^m$. It has $m$ distinct unit roots over the algebraic residue field. Hensel (or Weierstrass preparation) therefore gives exactly $m$ simple roots in this disk.

To see they are our $m$ marked roots without identifying unmarked isomorphism classes, note that all $\lambda_H$ belong to the same field $B=\Phi(t)$ and lie in its maximal ideal. The series $V(\lambda)/\lambda$ is a unit at each such argument, congruent to one modulo that ideal. For $n<(p^2-4)/4$, the coefficients $(3/4)_n^2/((3/2)_n n!4^n)$ are integral: at a single prime power $p$, the residual block for $3/4$ first hits $p$ at $n=(p+1)/4$, before that for $3/2$ at $n=(p-1)/2$. For the larger indices use the same logarithmic bound. The fixed-source identity $\Delta_H=h_0^{p-1}\prod_{0\ne T\in H}(-x(T)/y(T))$ gives $v_p(\Delta_H)=1/m$ because each of the $p-1$ factors has valuation $1/(q-1)$. Equation (1) yields $v_p(\lambda_H)=1/m$. A uniformizer generates this totally ramified degree-$m$ field. The conjugates $\lambda_H$ are distinct as the $m$ marked lines form its Galois orbit, and exhaust the disk roots. If the fixed tame global labels require a finite unramified coefficient extension, base change throughout; the degree $m$ and these conclusions are unaltered.

There is an exact root label on this same disk. Put
$$
 A(\lambda)=\sum_{n<k_0}a_n\lambda^{2n},\qquad
 B_*(\lambda)=p\lambda^{-m}\big(U(\lambda)-A(\lambda)\big).
$$
Both $A$ and $B_*/B_*(0)$ reduce to one after $\lambda=tY$, by the coefficient estimates. Choose $d\in\mathcal O_\Phi^\times$ lifting the residue of the *physical* quotient $\lambda_H/\rho_H$. This residue is common because the quotient elements are Galois conjugate over a totally ramified extension. It satisfies $d^m\equiv-1/B_*(0)$ at the residue field. On the whole disk define
$$
 D_p(\lambda)=d\left(\frac{-A(\lambda)}{d^mB_*(\lambda)}\right)^{1/m},
$$
using the power series branch of the $m$th root at one. This series converges since $m$ is prime to $p$ and the argument reduces to one. At every root the $m$th powers of $D_p(\lambda_H)$ and $\lambda_H/\rho_H$ agree. Their residues agree by construction, so
$$
              D_p(\lambda_H)=\lambda_H/\rho_H.                    \tag{2}
$$
This fixes the angular orientation even when using an ordinary geometric residue sum. The function $D_p$ varies with $p$; the Picard–Fuchs system and both fundamental solutions are fixed.

## The actual tame source and the weighted residue

Let $T_t$ now label the original $f$-torsion marks, and let $\kappa:E\to C_0$ be the fixed level-four model change. Its coefficients and all the $\kappa T_t$ belong to a fixed finite Galois field after enlarging it once. Fix a place of this field over the research prime, and let $\sigma$ be the *actual* Frobenius on the marked points of the rational model $C_0$. At $\lambda=0$ take the points $\sigma(\kappa T_t)$. Their unique sections above the disk are denoted by $S_t(\lambda)$. Indeed the $4\cdot137$ torsion scheme is finite étale here; on the prime-to-$p$ level cover these are algebraic sections, and lifting from the reduction on a residue disk fixes their branches uniquely. In particular at every $\lambda_H$ they are precisely $\phi_H(T_t)$ in the Jacobi model, by the common marked Frobenius reduction. There is no choice of a new generator for any quotient. On a fixed Frobenius element, after a choice of place in each conjugacy class, this construction comes from a single characteristic-zero algebraic germ at $\lambda=0$. Congruence modulo an integer alone need not fix all marked points, so one may instead partition by the finitely many actual Frobenius labels. The density-one nonvanishing result remains density one on any compatible fixed positive-density Chebotarev set.

On the marked family take the multiplicative Miller tensor with divisor
$\sum_t\bar\epsilon(t)[-S_t(\lambda)]$, using the whole parent orbit and the same $4\cdot137$ denominators as on $E$. Its logarithmic derivative divided by $dv/w$, evaluated at $O$, is the algebraic germ $R_\sigma(\lambda)$. It is regular at the origin of each fiber, and the actual power series is integral away from a fixed finite set: the level is invertible, the marks reduce separately from $O$, the normalized local functions and their logarithmic derivatives are computed on a fixed smooth marked model. Scalar normalizations of the Miller factors do not change the germ. This definition is an equality *on the source*, so for the Honda-framed $F_H(O)$ of the original CW construction,
$$
 F_H(O)=-h_0\,\frac{\Delta_H}{\rho_H}\,R_\sigma(\lambda_H).
$$
Taking the full sum and using (1), (2) now gives the promised exact residue:
$$
 \boxed{\displaystyle
 c_0=\frac1m\sum_H F_H(O)
 =\frac{4h_0b_p}{m}\sum_{\substack{U(\alpha)=0\\v_p(\alpha)\ge1/m}}
   \operatorname{Res}_{\lambda=\alpha}
     \frac{R_\sigma(\lambda)\,D_p(\lambda)}
          {\lambda(4-\lambda^2)\,U(\lambda)}\,d\lambda .}
$$
Only the $m$ indicated simple poles occur in the sum. If expressed as a residue around the boundary of a slightly enlarged disk, the origin's possible residue must also be subtracted. The original local Tate cup equals $5imc_0/f$. This identity retains the complete tame source, the selected Teichmüller orientation and the scalar of the physical isogeny. It does not by itself bound the valuation of the sum from above at infinitely many research primes.

Primary sources for the rational period comparison are Hopkins–Gross, *The rigid analytic period mapping, Lubin–Tate space, and stable homotopy theory*, Theorem 1 and its construction using the horizontal Dieudonné module, [source](https://arxiv.org/pdf/math/9401220); Berthelot, *Cohomologie rigide et théorie de Dwork*, §§0.5–0.6 and its introductory proper-smooth comparison, [source](https://www.numdam.org/article/AST_1984__119-120__17_0.pdf); Berthelot–Ogus, *F-isocrystals and de Rham cohomology I*, Invent. Math. 72 (1983), 159–199. The Gaussian level-four norm frame, the full first-layer CW value and its integral Tate test are the preceding fixed-curve results.


## 原点项与后续精度的边界

The displayed sum is over the actual m nonzero roots. A boundary Laurent calculation must retain its possible pole at zero and subtract that residue. In particular the new R_sigma is obtained by Frobenius transport of the labels while the displayed coefficients bar-epsilon stay fixed. At an inert rational prime sigma conjugates i. Therefore the earlier relation F_E(iP)=-F_E(P) cannot by itself be used to set R_sigma(0)=0. Such a vanishing, if used in a later finite-window formula, needs its own complete comparison with the conjugate finite character and the fixed original critical L-value. No such deletion is used in the theorem above.

The field B here remains the full locally marked degree-(p+1) field. Its ring-class quotient from the square of Delta has half that degree; the m roots in this statement have not been divided by that involution. The logarithmic-coefficient estimates and the crystal comparison prove the full root identity in characteristic zero; the remaining task is an upper bound for this very weighted residue at infinitely many p.
