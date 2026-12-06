# A common degree-three bivariate theta section for both original angular tables

Work on the marked square CM torus of R136 and R139, or pull the identities back by the R85 doubled marking. Put $\delta_1=11-4i,\delta_2=3-8i,\beta=\delta_1\delta_2,\lambda=1+i$, and $I_j=E[\delta_j],I_j^\vee=E[\bar\delta_j]$. The Weyl translation on an odd isotropic kernel is the symmetric lift. On a kernel afforded by an isogeny it is the deck action on the pullback. These conventions extend the single-axis translations in R136 and R139.

For $\epsilon=\pm1$ take $\gamma=9+\epsilon i,\ d=\epsilon(1-i)$, and set
$$
 N(u,v)=(u-\bar\gamma v,\gamma u+137v),\qquad
 A(u,v)=(\bar\delta_2 u,\beta v),\qquad
 G_d(x,y)=U(x-\bar d y)U(dx+y),\qquad \Psi=G_d\circ A .
$$
Write $\mathscr F=N^*(P_{137}\boxtimes U)$ and $\mathscr B=N^*(B_1\boxtimes U)$, where $B_1(z)=U(\delta_1z)$. In the common section space let $S_L=\sum_{h\in L}W_h$ be the unnormalized sum of the symmetric Weyl translations. Set
$$
 H=0\times I_1,\quad H^\vee=0\times I_1^\vee,\qquad
 D=I_2^\vee\times I_2,\qquad K=\ker N\cap E^2[73].
$$
For $t\in I_1^\vee$, let $V_t=W_{(0,t)}$ and let
$$
 {\mathfrak g}(t)=\sum_{s\in I_1}\chi_1(s)\,e(-\bar\gamma t,s).
$$
Here $e(t,s)$ is fixed by the convention $W^\vee_t W_s=e(t,s)W_sW^\vee_t$ in the original degree-137 line. Write $\kappa_j$ for the signed constants of R136 and R139. Then
$$
 \mathscr F=
 \frac{\kappa_1(-\delta_1)(-73\epsilon)}{137\cdot73^2}
 \sum_{t\in I_1^\vee}{\mathfrak g}(t)\,V_{-t}S_K\Psi,\qquad
 P_{219}(u)P_3(\beta v)=
 \kappa_2\Theta_{I_2}^{(u)}
       \frac{\Psi(u,v)+\Psi(u,-v)}2 .                                  \tag{1}
$$
The Weyl operator in the last formula is the actual R139 signed sum on the $u$-axis with vacuum $P_3(\delta_2u)$. Its input after taking the even part is $P_3(\bar\delta_2 u)P_3(\beta v)$.

## The three local calculations

The polarizations in the domain of $N$ have degrees $219,137\cdot219$ with zero off-diagonal term. The extra dyadic character on each axis is the R139 ternary character: $N\gamma=82$ has precisely one factor $1+i$ in $\gamma$, every odd factor in the two axes acts as a unit modulo $1+i$, and the two odd $\delta_j$ are $1\bmod2$. More explicitly, after replacing $v$ by $w=\delta_1v$, the vacuum on this product is
$$
 F(u,w)=U(\delta_1 u-\bar\gamma w)U(\gamma u+\bar\delta_1 w).
$$
The matrix $M$ of these arguments satisfies $M^*M=219\,1_2$. Modulo 2 both $M$ and the matrix in $G_d$ equal $\left(\begin{smallmatrix}1&1+i\\1+i&1\end{smallmatrix}\right)$. Comparing on both axes gives the stated extra characteristic; their orthogonality removes the mixed factor. Thus the degree-$(3,3)$ descent below has line $L_{P_3}\boxtimes L_{P_3}$, including its dyadic marking.

For $s\in I_1$ and $t\in I_1^\vee$, translation in the second coordinate by $s,t$ goes under $N$ to translation by $-\bar\gamma s,-\bar\gamma t$ on the first source axis only. The two ways to lift each action preserve the same line and differ by a character of an odd group. Reflection of both coordinates identifies this character with its inverse, so it is trivial. In R136, $P_{137}=\kappa_1\sum_s\chi_1(s)W_s C_1$ for $C_1=U(\bar\delta_1z)$, and $W^\vee_t C_1=C_1,\ S_{I_1}C_1=-\delta_1 B_1$. Since $\bar\gamma$ permutes both $137$-axes, this gives
$$
 S_H V_t\mathscr F=\kappa_1(-\delta_1){\mathfrak g}(t)\,\mathscr B,
 \qquad {1\over137}\sum_t V_{-t}S_H V_t=1.                            \tag{2}
$$
In particular the unshifted trace of the original source is zero. Every $t\ne0$ has a nonzero primitive Legendre Gauss coefficient.

On the 73-primary part of the theta group, $D,K$ are transverse maximal isotropic subgroups of order $73^2$. Indeed $N$ has determinant 219 and primitive entries, and $(s,t)\in D\cap K$ would satisfy $s=\bar\gamma t$, with $s,t$ in complementary 73-axes. Thus both vanish. The commutator pairing on this primary part is perfect. The pullback $\mathscr B$ is $K$-invariant. Summing its translates and using the perfect character pairing gives $S_K S_D\mathscr B=73^2\mathscr B$. Odd Weyl groups on distinct primary factors commute. As $\mathscr B$ already descends under $v\mapsto w=\delta_1v$, compute $S_D$ on $F(u,w)$; the reindexing $t\mapsto\delta_1 t$ permutes $I_2$. Its further descent is under $(u,w)\mapsto(x,y)=(\bar\delta_2u,\delta_2w)$.

The primitive order-nine subgroup $\ker M\cap E^2[3]$ continues to fix this descended vector. In the new coordinates its slope modulo $3$ is $y/x=-\delta_1/\bar\gamma=\epsilon(-1+i)$ in $\mathbf F_9$, using $\delta_2=i,\bar\delta_2=-i\bmod3$. This is exactly the kernel of $(x,y)\mapsto(x-\bar d y,dx+y)$ on $E^2[3]$. Its odd symmetric lift agrees with the canonical deck lift of this isogeny. The invariant subspace is the pullback of the space of sections of the principal product line $L_U\boxtimes L_U$, which has dimension one. Hence
$$
                   S_D\mathscr B=C_\gamma\Psi,\qquad C_\gamma\ne0.       \tag{3}
$$
Nonzero follows already from $S_KS_D\mathscr B=73^2\mathscr B$. The function $G_d$ is invariant under simultaneous inversion. Its even part in the second variable is separately even in both variables. The even sections in each ternary line form the single line spanned by $P_3$, as proved at all three half periods in R139. Its value at $(0,0)$ is one, so
$$
             \tfrac12(G_d(x,y)+G_d(x,-y))=P_3(x)P_3(y).
$$
This proves the second formula in (1); equations (2)–(3) give the first with its indicated normalization once $C_\gamma$ is evaluated.

## Absolute value, integral lattice, and the two signs

At the origin in the $(u,w)$ coordinates, (3) is the trace on $D$ of the degree-zero rational ratio
$$
       F(u,w)\ /\big(P_3(\bar\delta_2u)P_3(\delta_2w)\big).              \tag{4}
$$
The numerator and denominator are products of sections on the marked $K=\mathbf Q(i)$ model. Their zero divisors are defined over $K$, and the ratio has value 1 at the origin, so (4) belongs to $K(E^2)$. The set $D$ is Galois stable. Thus $C_\gamma\in K$. At every odd finite place the model has good reduction. Both zero divisors of (4) before cancellation are pullbacks of the nonzero two-torsion markings by the displayed isogenies or individual linear forms. Neither closure contains the zero section. The ratio normalized to 1 at the origin has no vertical divisor since the special fiber is irreducible. Along $D$ the image of each denominator argument is the origin, where $P_3(0)=1$. Consequently all summands are integral there, also when 73 divides the residue characteristic. At each of the two primes above 73 one of $I_2,I_2^\vee$ specializes to the connected kernel. Each value of the regular function (4) on the reduced support therefore occurs 73 times in the reduction of the sum. In particular $C_\gamma$ is divisible by both primes in $K$.

Use the translation-invariant theta metric, normalized at the zero section, and Haar probability on the square of the complex torus. All symmetric finite-order Weyl translations preserve the resulting norm. If $h\ne0$ in $D$, then $\langle W_h F,F\rangle=0$ by the perfect commutator with a member of $K$ fixing $F$. Hence $\|S_D F\|^2=73^2\|F\|^2$. The input and the comparison section on the right in (3) are both isogeny pullbacks of $U\boxtimes U$, with the same Hermitian form and the same rigidification at zero. Haar pushforward preserves their norms. This gives $C_\gamma\bar C_\gamma=73^2$. At the unique dyadic place the same identity forces valuation zero. Thus $C_\gamma/73$ is a Gaussian unit.

For reproducibility, take periods $\Omega\mathbf Z[i]$ and use the dimensionless coordinate $z$. The normalization $U(0)=1$, the half-period zero and the symmetric square-lattice multiplier give
$$
 U(\Omega z)=\exp(\pi z^2/2)\,
   {\textstyle\sum_{k\in\mathbf Z}}\exp(-\pi k^2+2\pi i k z)/\theta_0,
 \quad \theta_0=\sum_{k\in\mathbf Z}e^{-\pi k^2}.
$$
For $\widehat U(z)=e^{-\pi|z|^2/2}U(\Omega z)$, a lattice shift $n+mi$ multiplies its value by $(-1)^{nm}\exp(i\pi\operatorname{Im}((n-mi)z))$. In (4) the Gaussian norm factors cancel. Set $s=j/\bar\delta_2,\ t=k/\delta_2,\ 0\le j,k<73$. The two denominators in the unitary frame have values $(-1)^j,(-1)^k$. The accompanying integer script sums
$$
 \theta_0^2 C_\gamma=\sum_{j,k}(-1)^{j+k}
   (\theta_0\widehat U)(\delta_1s-\bar\gamma t)\,
   (\theta_0\widehat U)(\gamma s+\bar\delta_1t).
$$
For an argument $n+mi+(a+bi)/73$, with $|a|,|b|\le36$, a term of $\theta_0\widehat U$ has magnitude $\exp(-\pi(73h+b)^2/73^2)$ and phase
$\exp(i\pi(ab+2\cdot73ha+73^2 nm+73(nb-ma))/73^2)$.
Truncating to $|h|\le6$ costs less than $2^{-180}$. The fixed-point scale is $B=2^{96}$. The 90-term Machin arctangent partial sums, each term truncated toward zero, have error below $91/B$ each. After division by $73^2$, the angle error is below $2/B$. The 16-term exponential recurrences for the real decay and complex root approximate each base to $64/B$ in absolute value. At most $474^2$ real multiplications propagate error below $2^{26}/B$ for a decay, and fewer than $2\cdot73^2$ complex multiplications propagate error below $2^{21}/B$ for a phase. Each one-variable sum has magnitude below 3. Combining the 5,329 products costs less than $2^{50}/B$ including truncation. The script places the real part strictly between $-90,-80$ for $9+i$ and $80,90$ for $9-i$. Since $C_\gamma/73$ is a Gaussian unit and $\theta_0^2>0$, these signs certify $C_\gamma=-73\epsilon$.

## Returning to the unchanged quotient angles

Let $T_{d}\in E[\bar\pi]$ be the actual marked auxiliary generators of R132 and R134 and $Q$ avoid the fixed bad primes, including $3,73,137$. For each independent pair $a,b\ne0$ evaluate the first formula of (1) at
$$
             (u,v)=N^{-1}(aT_{137},\,137bT_{137})\quad\text{on }E[\bar\pi]^2 .
$$
Evaluate the second at $(u,v)=(aT_{219},\,\beta^{-1}73bT_{219})$. These endomorphism inverses act on the actual auxiliary group. To make the arithmetic evaluation, divide each section on both sides by the single reference $\mathscr B$, and multiply its rational quotient by
$U_{\rm ar}(\delta_1 N_1(u,v))U_{\rm ar}(N_2(u,v))$.
The latter never vanishes on this odd torsion. The source normalization and the same-index rule follow from the four commuting scalar Gaussian fixers at the pure auxiliary conductor (R85 and R141). More explicitly, a scalar fixing $u,v$ fixes every integral Gaussian linear form of them. Its section quotient has the same weight on both sides and their ratio is the ordinary rational quotient of sections at $(u,v)$; Bézout for the four exponents gives the asserted equality. All resulting field identities reduce at good places where the original arithmetic normalizations are defined. This computes the translates without imposing separately normalized arithmetic values of $U$ on a full old $73$-torsion pair.

Pushing the two independent labels to $[i_Q a/(\delta_{j,Q}b)]$, and using the unchanged R132 or R135 scalar $2/(A_d e_d s_Q\bar\pi)$ in its original single-angle sum, recovers each original angular table. Equivalently sum pairs with that exact equality in $\mathbf F_Q^\times$ for a chosen representative of the angular class; summing directly over pairs after passage to $\mathbf F_Q^\times/\mu_4$ introduces the original factor $1/4$. The first formula uses nontrivial $137$-characters and an unnormalized $73$-kernel sum, while the second uses the $137$-invariant sector and the signed $73$-row. For example the evenization involution in the second formula would act in the first source coordinates by
$$
         N\,{\rm diag}(1,-1)\,N^{-1}
            ={1\over219}\begin{pmatrix}55&2\bar\gamma\\274\gamma&-55\end{pmatrix}.
$$
It changes the tested multiplicative logarithm by a fractional linear transformation of its argument. The identities preserve both full angular measures, with their two different tests. A nonvanishing theorem on the required progressions still needs an arithmetic input for at least one of those tests.
