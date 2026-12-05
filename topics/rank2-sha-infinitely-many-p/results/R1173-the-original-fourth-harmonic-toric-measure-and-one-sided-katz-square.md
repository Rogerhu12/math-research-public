# R1173 — The original signed principal measure as a fourth-degree quaternionic toric measure

For $d=137,219$ use the actual Gaussian Jacobi factor $P=P_d$, sign $e_d$, integer $b_d$, degree-four theta $U$, and original Fourier roots $\pi,\lambda=\bar\pi$ of $E_1$ at a sufficiently large good split $p$, with $v_\pi(\pi)=1$. Put $\rho=\pi/\lambda$, $h(x)=\log\langle x\rangle/\log(1+p)$. The index-$4d$ section $P$ has $P(0)=0,\ P^{(4)}(0)=e_db_d$, in the same rational algebraic Abel tangent where $U(0)=1,\ U^{(4)}(0)=2$ and $U^{(i)}(0)=0,\ 1\le i\le3$. The original old binary identity is $e_dP\boxtimes P=\sum_y\xi_y(U\boxtimes U)(g_y^t Z)$, with $\xi_y=v_d(y)W_d(y)$. Use its indicated Hermitian similitudes $g_y$ of norm $d$. A norm-$p$ letter is $g_\alpha=((A,B),(-\bar B,\bar A))$, with the true dyadic sign $\epsilon_\alpha$. At $u\bmod p^j$ first take $g_y^{-1}(u:1)$; at each step delete the unique first letter whose transpose $g_{\alpha_k}^t$ has the current image line at $p$. Write
$$
  G_{u,y}=g_{\alpha_j}\cdots g_{\alpha_1}g_y^t,\quad
  (a_{u,y},b_{u,y})^t=G_{u,y}(0,1)^t,\quad s_{u,y}=\prod_k\epsilon_{\alpha_k}.
$$
The empty word is used at level zero. These are the literal labels of the [R43 full toric measure](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R43-supplement-the-full-original-toric-measure-is-the-jacobi-autocorrelation.md), leaving the transpose in the unmarked Hecke pushforward. Let $M_P$ denote the signed principal measure of that result, $B_j^+=\sum_u[h(u)]_{p^{j-1}} A^{(4)}_j(u)$ as below. No comparison of unnamed Hecke vectors is used to construct its integral unit factor.

## 1. Exact stabilization of the finite fourth-degree harmonic at all characters

The fourth-degree numerator admits an exact identity on every primitive ray. Write $H(v)=v_1^4+v_2^4$, $\nu=\mu_U\boxtimes\mu_U$, and $\Omega$ for the original ordinary period, a unit. For a primitive ray $B_j(b)$ and any linear form with coefficient column $v$, set
$$
 I_j(v,b)=\int_{B_j(b)}(v^t X)^4\,d\nu(X).
$$
The complete moment is $2\Omega^4 H(v)$ because the first three moments of $U$ vanish, its mass is one, and its fourth derivative is two. The unary annular identity for $U$ is
$$
                 \mu_U|_{p\mathbf Z_p}=\lambda^{-1}[\rho]_*\mu_U.
$$
For clarity, apply the unmarked Hecke relation of R43 to arbitrary compact-open tests in $\mathbf Z_p^\times\times p\mathbf Z_p$. The unique horizontal letter is $\pm\operatorname{diag}(\lambda,\pi)$ of sign one, as in [R45](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R45-original-annular-measures-and-integral-entire-dilation-primitives.md). Its first component acts on $\mu_U^\times$. Evenness removes the simultaneous minus sign. The unit-root scalar term on the other side has the same first measure $[\lambda]_*\mu_U^\times$, which is nonzero because $\mu_U^\times$ has mass $1-1/\lambda\ne0$. Cancelling that measure gives the assertion on the second coordinate. Consequently the total primitive fourth moment of the binary product equals
$$
                 C(v)=2\Omega^4(1-\lambda^{-2}\rho^4)H(v).
$$
In the Hecke identity leave the literal transpose pushforwards on the left, so that a ray with first letter $\alpha$ sends the coefficient column to $g_\alpha v$. Scaling both variables by the ordinary unit $\lambda$ gives the factor $\lambda^5$, including its original Hecke coefficient. At depth one put $b^*$ for the adjugate ray. The two equations are
$$
 \lambda^5 I_1(v,b)=\epsilon_\alpha\big(C(g_\alpha v)-I_1(g_\alpha v,b^*)\big)
$$
and its adjugate instance. They have the solution
$$
 I_1(v,b)=2\Omega^4\lambda^{-5}
     \left[\epsilon_\alpha H(g_\alpha v)-\frac{\pi^4}{\lambda}H(v)\right].
$$
Indeed the adjugate product is $\pm p I$, and $H(\pm p v)=p^4 H(v)$; also $\lambda^{-5}\pi^4/\lambda=\lambda^{-2}\rho^4$. These prove the identity by substitution. To see uniqueness, apply the adjugate equation to the difference: $\lambda^{10}\Delta I_1(v,b)=\Delta I_1(\pm pv,b)=p^4\Delta I_1(v,b)$ by homogeneity. The two scalars have different valuations at the connected prime. At depth $j\ge2$ the unique preimage is the preceding primitive ray, giving $\lambda^5 I_j(v,b)=\epsilon_\alpha I_{j-1}(g_\alpha v,b')$. This proves the word formula at every ray.

Use now the original signed old identity $e_d\mu_P\boxtimes\mu_P=\sum_y\xi_y(g_y)_*\nu$ and $v=(0,1)^t$. At each old $y$ the preceding calculation applies to $g_y^{-1}(u:1)$ with coefficient column $g_y^t v$. Write $A^{(4)}_j(u)=2\sum_y\xi_y s_{u,y}H(a_{u,y},b_{u,y})$, so $B_j^+=\sum_u[h(u)]_n A^{(4)}_j(u)$. At level zero $A^{(4)}_0=0$ by differentiating the old identity four times in the second variable at the identity and using $P(0)=0$. Since $g_y$ is invertible modulo $p$, reducing its inverse ray gives the inverse of the parent ray. We obtain the exact unstabilized/stabilized comparison
$$
 e_d\lambda^{5j}\int_{B_j((u:1))} y^4\,d\mu_P(x)d\mu_P(y)
   =\Omega^4
      \left[A^{(4)}_j(u)-\frac{\pi^4}{\lambda}
                        A^{(4)}_{j-1}(u\bmod p^{j-1})\right].            \tag{10}
$$
This is an equality at every unit slope before taking a logarithmic weight or its integer representative.

Group the right side, after division by $\lambda^{5j}$, by $h(u)$ with every tame choice. The group-ring elements are compatible by (10). Their full inverse limit is exactly
$$
          e_d\Omega^{-4} M_P(T)\,M_{P,4}^{\#}(T),\qquad
       M_{P,4}=h_*(y^4\mu_P|_{\mathbf Z_p^\times}).
                                                                            \tag{11}
$$
In fact $u=x/y$ on the left side of (10), giving ordinary group convolution with inverse in the second argument, and $e_d^{-1}=e_d$. By R45 (1)–(2), the second factor has unit augmentation $e_db_d\Omega^4(1-\varepsilon_{d,p}\pi^4/\lambda^5)$, with the *known* $\varepsilon_{d,p}=(p/d)$. Thus (11) generates exactly the principal ideal of the original signed measure, including its reduction on every sufficiently deep finite-order character. This has no unknown $p$-adic scalar. For the scalar recurrence the explicit symbol from R45 is available independently of any identification of the unmarked and translated Fourier operators at a variable point. 

Indeed integrate $h(x)-h(y)$ in (10) to precision $p^{j-1}$. The first unit mass vanishes, and the full logarithmic moment is $M'$ times the unit augmentation of $M_{P,4}$. Inflation of the parent weights multiplies their sum by $p$ at that precision. This yields directly
$$
 B_j^+\equiv\pi^5 B_{j-1}^+
        + b_d\lambda^{5j}(1-\varepsilon_{d,p}\pi^4/\lambda^5)M'
                                                           \pmod{\pi^{j-1}}.
$$
Starting with $B_1^+=0$, the precision improves by five on the parent. In particular its truncated valuation at level $j$ equals that of the original derivative through precision $j-1$, because the coefficient multiplying $M'$ after iteration is a unit at the connected prime. The full principal analytic function being nonzero does not itself bound the multiplicity of its zero at the trivial character.


## 2. The exact balanced numerator at the original weight displacement

Call the full element (11) $N(T)$. Write $x=\omega(x)\langle x\rangle$. For a finite principal character $\chi$, evaluate at $1+T=(1+p)^2\chi(1+p)$. Regard $\chi(u)$ as the corresponding character on $p$-adic units trivial on the tame factor. Then
$$
   y^4\langle x/y\rangle^2\chi(x/y)=x^2y^2\eta(x/y),\qquad
                              \eta=\omega^{-2}\chi.                      \tag{12}
$$
This is the faithful tame exponent prescribed in the Katz comparison at $\chi=1$. On the global unit $i\in K$ the ratio is $-1$, killed by $\eta$. The local ring-class character at $1+i$ instead sees the ratio $i$, so $\eta(1+i)=-1$ for every such $\chi$. The balanced infinity monomial $Q(X,Y)=X^2Y^2$ is fixed by the normalized complex Gaussian torus. Let $p^j$ be the exact conductor of $\eta$, with $j=1$ if $\chi$ is trivial. Write
$$
 G_{u,y}=\begin{pmatrix}A&B\\-\bar B&\bar A\end{pmatrix},\qquad
 C_j(u)=2\sum_y\xi_y s_{u,y}\big((AB)^2+\overline{(AB)^2}\big)
                         \in\mathbf Z,
 \quad X_j(\eta)=\sum_{u\bmod p^j}^{\times}\eta(u)C_j(u).
$$
Then
$$
                  N((1+p)^2\chi(1+p)-1)=\lambda^{-5j}X_j(\eta).         \tag{13}
$$
In fact polarize the proof of (10) in all binary fourth powers $Q$, or follow it directly for an arbitrary homogeneous quartic using $Q(pX)=p^4 Q(X)$. The full moment for $Q(G^t X)$ is $2\Omega^4[Q(G^te_1)+Q(G^te_2)]$. For the stated $Q$ this is exactly the bracket defining $C_j(u)$. Its parent has the same correction $-\pi^4/\lambda$; for $j>1$ the primitive character sums to zero on its children, and for $j=1$ the fixed parent disappears under the nontrivial tame character. Formula (12) and (11) now give (13). The intermediate ray masses of $Q$ are invariant under $u\mapsto u^{-1}$ by interchanging the two original coordinates. The same is true of $C_j$ inductively by their exact parent formula, beginning with a constant at level zero. Thus $X_j(\eta)=X_j(\eta^{-1})$ is real algebraic in every embedding. Also $C_j(iu)=-C_j(u)$ at $j=1$: the mass for $Q$ changes sign when the first coordinate is multiplied by $i$, since $[i]_*\mu_P=\mu_P$ and $i^2=-1$, and the level-zero quartic mass of the old signed binary product is zero. In particular the original $t_2=(1+p)^2-1$ has the explicit conductor-one numerator $X_1(\omega^{-2})\in\mathbf Z[\mu_{(p-1)/2}]^+$.

## 3. The actual quaternionic vectors in degrees four and eight

Here is a fixed-degree version of the Brandt and toric class identification, including the old data. Write $\rho_1=\psi_1/N^{1/2}$ for the unitary Gaussian character attached to $E_1$. For $n=4,8$ put
$\mathcal U_n(X^kY^{n-k})=U^{(k)}(0)U^{(n-k)}(0)$. On the identity spin component use this degree-$n$ functional and put zero on the other component, at maximal odd level and the dyadic type $(J_2,\sigma)$ of [R40](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R40-native-quadratic-digit-in-the-ordinary-cm-weight-two-p-lattice.md). This defines a global algebraic modular form: the stabilizer of the identity double class is $\{\pm1\}$, trivial on the even degree and on the type. At each split odd prime the Brandt operator preserves both spin components. In the unitary convention the eigenvalue at the identity component follows from the degree-$n$ derivative of the actual full theta Hecke relation [R42](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R42-one-integral-theta-vector-for-both-original-ordinary-periods.md), with unnormalized eigenvalue $\pi_\ell^{n+1}+\bar\pi_\ell^{n+1}$; on the zero component the same equality holds. Transpose permutes its primary letters with their signs. This form lies entirely in the transfer of $\operatorname{AI}_K(\rho_1^{n+1})$. Indeed decompose it in the finite-dimensional automorphic space. The infinity representation is nonconstant, excluding one-dimensional quaternionic characters. For any cuspidal GL(2) constituent of its JL transfer the unramified parameters at split primes equal those of that induction, since their central character is trivial and their Hecke traces agree. After cyclic base change to $K$ these parameters agree at degree-one primes. The missing inert primes have degree two and $\sum_{\mathfrak l\ {\rm missing}}(N\mathfrak l)^{-s}<\infty$ for every $s>1/2$. By the refined strong multiplicity-one theorem of Ramakrishnan (equivalently use the standard Rankin–Selberg pole argument here, since all these holomorphic modular representations are tempered by Deligne and the missing factors are absolutely convergent at $s=1$), the base changes agree. For precision in the pole argument, the target base change is the sum of the two unitary Hecke characters $\rho_1^{n+1}$ and $\rho_1^{-(n+1)}$. Twisting a candidate base change by the inverse of the first, the product of the two abelian $L$-functions on the target side has a simple pole at one, since the second quotient character is nontrivial and nonzero there. The missing Euler products and their inverses converge absolutely and do not vanish there. A cuspidal GL(2) standard twist is entire there, so the candidate splits and contains the first character; the central character then identifies the second. The fiber of cyclic base change consists of the induction and its quadratic self-twist, which are isomorphic. This identifies the actual full packet at all odd primes and at 2.

The identity spin can be moved to $c_{137}=1,\ c_{219}=(1+i+j_{\mathbb H})_2^{-1}$ by the right translation in [R40, common-vector supplement, (J2)](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R40-supplement-one-unmarked-cm-vector-for-both-fixed-rows.md). This old quaternion $j_{\mathbb H}$ is distinct from the depth $j$. Its element normalizes $J_2,\sigma$. Removing each fixed norm-$d$ old representative $\gamma_y$ leaves $c_d j_y$ with $\sigma(j_y)=W_d(y)$; hence the unitarily normalized value is exactly $d^{-n/2}W_d(y)g_y\mathcal U_n$ at its original old neighbor. The same removal of the ordered norm-$p$ letters contributes their actual signs and $p^{-jn/2}$. This gives precisely the functional $\mathcal U_n(Q(G_{u,y}^t\,\cdot))$ above: pullback of the linear forms by the measured pushforward has first the matrix $g_y$ and then the literal transpose letters in ray order. R43's old change-of-variables bijection is termwise, preserving prefixes, parent, and every sign.

For the torus sum, class number one of $K$ first removes all uniformizers by global principal ideles. The fixed old toric character is $\tau_d=\chi_{137}\circ N$ or $\chi_{-219}\circ N$ as in [R36, (3)](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R36-fixed-definite-form-and-integer-potentials-for-the-original-series.md); its evaluation on the old directions is $v_d(y)$. The dyadic compact intersection $J_2\cap \mathbf Z_2[i]^\times$ has trivial $\sigma$; the remaining unit coset is represented by $i$. The functional is fixed by $\mathrm{diag}(i,-i)$ because its nonzero terms have $4\mid k,n-k$. At $c_{219}$, conjugating $i$ back differs from this integral global unit by an element of $J_2$ with sign one: with $r=1+i+j_{\mathbb H}$, the commutator $r i^{-1}r^{-1}i=(1+2j_{\mathbb H}+2k_{\mathbb H})/3$ is of this type. The other dyadic units follow using $c_dJ_2c_d^{-1}=J_2$ with its character. The balanced monomial is itself invariant under the infinite Gaussian torus; all old finite character factors and the complete Markov ray depend only on the prescribed residue classes. The remaining global unit quotient has order two as in R36; at the study prime the image of the global unit $i$ has ratio $-1$, killed by $\eta$. Thus the raw unitarily normalized class sum in the quartic case is $X_j(\eta)/(2d^2p^{2j})$, up to simultaneous orientation reversal of $\eta$, which does not change $X_j$. The Haar toric integral is this sum divided by its class number, up to a fixed nonzero volume.

At 2 the finite unit part of $\rho_1$ has order dividing four. The fourth power is unramified and takes the value $-1$ at $1+i$, since its unitary infinity phase is an odd eighth root there. Hence $\rho_1^4=\eta_2\circ N_{K_2/\mathbf Q_2}$ with $\eta_2(x)=(-1)^{v_2(x)}$, whereas $\rho_1^8$ is trivial on $K_2^\times$. In degree four the local GL(2) and JL representations are obtained from the old dyadic representations by the indicated unramified twist. The degree-four test character has the extra value $-1$ on $1+i$ from (12), exactly the same twist on the torus. In degree eight both data retain their original signs. This distinguishes the fixed old test from an arbitrary vector with the same split eigenvalues.

## 4. The fixed weight-ten calibration and the moving weight-six formula

In degree eight set $Q_8=X^4Y^4$, at conductor one at the study prime, meaning no new $p$-neighbor or character. Differentiate the original binary identity four times in each variable at the origin. Its left side is $e_d(P^{(4)}(0))^2=e_db_d^2\ne0$; its right side is exactly
$$
  \sum_y v_d(y)W_d(y)\mathcal U_8\big(Q_8(g_y\,\cdot)\big).
$$
The preceding class calculation shows this is a fixed nonzero multiple of the actual toric integral of the degree-eight form at $\tau_d$. The fixed normalization $d^{-4}$ and torus volumes are nonzero. The middle monomial is torus-invariant, and there is no extra dyadic character. Waldspurger's global period formula gives
$$
                            L(\psi_d^9,5)\ne0.                            \tag{14}
$$
Indeed the base change of $\operatorname{AI}(\rho_1^9)$ consists of $\rho_1^{\pm9}$. Multiplication by $\tau_d$ gives the two conjugate factors for $\psi_d^9$, since $\tau_d$ is quadratic and $\psi_d=\psi_1\tau_d$. Their central arguments in the arithmetic normalization are both five; conjugation of ideals identifies them. The nonzero period suffices regardless of any separate assumption about the root number. It forces the corresponding central value itself to be nonzero.

In degree four use $\eta=\omega^{-2}\chi$. With the original fixed good-model complex CM period $\Omega_{\infty,d}$ put $A_d(\eta)=\pi_{\rm circ}^2 L(\psi_d^5\eta,3)/\Omega_{\infty,d}^5$. There is a positive constant $k_d$, independent of $p,j,\eta$ in this family, with
$$
               X_j(\eta)^2=k_d p^{5j} A_d(\eta)A_d(\eta^{-1}).            \tag{15}
$$
We give the local checks. Use the unitary global/local Waldspurger formula of Cai–Shu–Tian, period identity (2-1) in their section 2. The two summands of the base change are $\rho_1^{\pm5}$; $\tau_d$ supplies the original twist, and conjugation of ideals gives precisely the two displayed values at arithmetic center three. The infinity term for a fixed nonzero middle weight vector is fixed. At all odd unmarked places the normalized factor is one. For the old inert 3 in $d=219$, the new finite character is unramified and trivial there, since it is trivial on $\mathbf Q_3^\times$ and 3 is the local uniformizer also over $K$. Its norm-quadratic old character, fixed neighbor, and constituent are fixed. At the old split 73 or 137 the character is ramified on the units from $\tau_d$; each shell of nonzero valuation contributes zero for every unramified twist. The remaining factor for a neighbor is the spherical difference at distances zero and two, divided by $q-1$, times the fixed local normalizing $L$-factors, as in R36. At 2 all new finite characters are unramified with the same value $-1$ on $1+i$, so its factor is fixed. No local nonvanishing assumption is needed: for any fixed large $p$ the nonzero integral series $N$ of (11) is nonzero at $(1+p)^2\chi(1+p)-1$ for every sufficiently deeply ramified $\chi$, by Weierstrass preparation and $\mu(M_P)=0$. By (13) the global period is nonzero for such a choice, forcing every fixed local factor to be nonzero.

At the moving $p$ the spherical vertex is translated distance $j$ off the split apartment, the character on units has exact conductor exponent $j$, and every nonzero valuation shell contributes zero. The primitive unit integral is the spherical difference at distances zero and two divided by $p^{j-1}(p-1)$. The adjoint and discriminant normalizations give $\beta_{p,j}=p^{2-j}/(p-1)^2$, for the same cancellation as [R16, (5)](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R16-fixed-definite-integer-square-and-full-angular-energy.md): the unitary roots $\alpha,\alpha^{-1}$ enter $1-\phi_2=((p+1)^2-p(\alpha+\alpha^{-1})^2)/(p(p+1))$; its numerator $(p-\alpha^2)(p-\alpha^{-2})$ cancels the adjoint factors. The prime-to-$p$ class count is fixed and the moving class count is proportional to $p^{j-1}(p-1)$. Its square cancels the denominator and leaves $p^j$. The fourth-degree unitary normalization contributes the further $p^{4j}$ in the square of the raw integer sums. This proves (15), since $X_j$ is real in every embedding. The fixed global factors may be expressed using the displayed CM period by absorbing the remaining constant into $k_d$. The classical algebraicity of CM critical values with their finite Gauss factors makes $k_d$ algebraic: choose any instance just proved nonzero in (15); the conductor Gauss factors are themselves algebraic. Thus it is a unit at every sufficiently large study prime. No period that varies with $p,j$ was absorbed into this constant.

Equation (15) compares the designated faithful finite character at the balanced point and its inverse. The two marked valuations cannot be equated from their nonzero complex values. The opposite Katz tame branch, controlled by (14), is needed to remove the inverse factor at a specified prime. The separate Katz comparison supplies the exact conductor factors for this operation.


## 5. The entire one-sided Katz square on the prescribed branch

Let $F_0(T)$ be the actual ordinary anticyclotomic Katz series of the usual Selmer problem for $E_d$, with the normalized principal coordinate of the original Katz interpolation. Put $\delta=\psi_d/\psi_d^c$. Let $F_4(T)$ be the branch of the *same* Katz measure with the extra finite character $\omega(\delta)^4$. Thus evaluating at $1+T=(1+p)^s\chi(1+p)$ inserts $\psi_{d,\mathfrak p}\langle\delta\rangle^s\chi$ in $F_0$ and additionally $\omega(\delta)^4$ in $F_4$, with the reciprocity convention of the original interpolation. In these fixed coordinates
$$
  F_0(T)\,
  F_4\!\left(\frac{(1+p)^4}{1+T}-1\right)
       =c_{d,p}\,N(T)^2,\qquad v_p(c_{d,p})=0 .                         \tag{16}
$$
Here the Katz CM type, the two periods, the generating differential, and the additive character in the two Katz specializations are the same. A simultaneous fixed change of their scalar normalization changes $c_{d,p}$ accordingly. Formula (16) concerns the actual one-sided anticyclotomic branch. In particular its integral ideal is exactly $(M_P^2)$ in the common ordinary coefficient ring. At the original low weight it gives
$$
    v_p F_0(t_2)=2v_p X_1(\omega^{-2}),\qquad
    v_{\mathfrak p} D_{E,p}=2v_p X_1(\omega^{-2})-2,                    \tag{17}
$$
with $+\infty$ on simultaneous zeros, using the original ramified Gauss normalization of the low-weight Katz value $D_{E,p}$.

First, $F_4$ is a unit for every sufficiently large $p$. At $1+T=(1+p)^4$ its total avatar is the fixed algebraic character $\psi_d\delta^4=\psi_d^9/N^4$, of type $(5,-4)$. Its unramified critical interpolation uses the fixed, nonzero complex CM value attached to (14), times the fixed algebraic archimedean normalization and a unit $p$-adic CM period. Both $p$-Euler factors are $1-(\psi_d\delta^4)(\bar{\mathfrak p})^{-1}$: the dual HT character agrees with the original one because $(\psi_d\delta^4)(\psi_d\delta^4)^c=N$. The subtracted term has valuation four at the chosen prime, since $\psi_d(\bar{\mathfrak p})$ is a unit and $\delta(\bar{\mathfrak p})$ has valuation $-1$. Fixed factorials and old factors are units after a finite exclusion; the critical value with its CM period is a fixed nonzero algebraic number. The result is a $p$-adic unit. As this specialization reduces to the augmentation modulo $p$, $F_4$ is a unit power series.

Next take $t_\chi=(1+p)^2\chi(1+p)-1$ and $t_{\chi^{-1}}$ with the inverse character. In the algebraic $(3,-2)$ interpolation the two finite characters are precisely $\eta=\omega^{-2}\chi$ and $\eta^{-1}$, with the global ring-class ratio convention of (12). This follows on the first branch from $\psi_d\delta^2\eta$, and on the second from $\psi_d\delta^2\eta^{-1}$, since the latter inserts $\omega(\delta)^4$ into the principal avatar with inverse twist. Their conductors at both $p$-places have the same exact exponent $j$. The two complex values are the ones in (15). At each fixed old prime their finite conductor remains that of $\psi_d$: the fixed finite character times an unramified twist stays ramified, and the fifth power retains the original order-dividing-four finite part. Thus the old deletion factors in the primitive Katz formula are fixed. Both $p$-Euler deletion factors are one since both local characters are ramified.

Use Hida–Tilouine, *Anti-cyclotomic Katz p-adic L-functions and congruence modules*, pages 192–193, (0.8), (0.10), Theorem II, with the fixed different and the same additive character in both evaluations. For $R=\psi_d^3/(\psi_d^c)^2$, each root factor is
$$
    p^{-j} R_{\mathfrak p}(p)^j\,
          \eta_{\mathfrak p}^{\pm1}(p)^{\,j}
       \sum_{x\bmod p^j}^{\times}\eta_{\mathfrak p}^{\mp1}(x)
                                             \mathbf e(c x/p^j),
$$
with the same additive unit $c$ and opposite finite characters. This uses the dual idelic character of the two algebraic inputs, evaluated at $p^{-j}$ in the HT convention; taking the reciprocal orientation interchanges the two displayed finite characters. Their factors at the local uniformizer cancel, even when that finite factor alone is nontrivial. The fixed unramified root is
$$
 R_{\mathfrak p}(p)=\psi_d(\mathfrak p)^3/\psi_d^c(\mathfrak p)^2
               = s_{d,p}\pi^3/\lambda^2,\qquad s_{d,p}\in\{\pm1\}.
$$
Here $p$ and $\pi$ differ by a local unit and $R$ is unramified at the study prime. The two primitive Gauss sums for opposite characters have product $\eta_{\mathfrak p}(-1)p^j=p^j$, since both are even; scaling the common additive character by a unit gives canceling character factors. The complete moving multiplier is therefore exactly
$$
        p^{-2j}(\pi^3/\lambda^2)^{2j}p^j=(\pi^5/\lambda^5)^j .
$$
All other HT factors in the product depend only on $d,p$ with these choices: the infinity types are fixed, the prime-to-$p$ conductor is fixed, the primitive old factors just checked do not depend on the unramified values, and the periods are fixed for this study prime. In particular for a constant $C_{d,p}\ne0$ independent of $\chi,j$ the exact interpolation formula is
$$
 F_0(t_\chi)F_4(t_{\chi^{-1}})
       = C_{d,p}(\pi^5/\lambda^5)^j A_d(\eta)A_d(\eta^{-1}) .
$$
Both normalized critical values on the right are taken in the same selected $p$-adic embedding. Use (15) and $\pi\lambda=p$ to rewrite this expression as
$$
             (C_{d,p}/k_d)\lambda^{-10j}X_j(\eta)^2
                     =(C_{d,p}/k_d)N(t_\chi)^2.
$$
This is an equality of values, including their common scalar, not just of valuations. It holds at every sufficiently deep primitive $\chi$, whose arguments are all distinct. The two sides define bounded integral power series after multiplying by one constant if needed. The involution used on the second factor is a power-series automorphism since its substituted constant lies in $p\mathbf Z_p$. A nonzero bounded integral series over a complete DVR can have only finitely many zeros with argument in the maximal ideal of the completed algebraic closure, by removing its minimum coefficient valuation and applying Weierstrass preparation. The coefficient ring can be enlarged by a finite local extension of the complete unramified coefficient DVR to contain the fixed algebraic constants; the ordinary period is already in that DVR. Hence the difference is identically zero, proving (16) with $c_{d,p}=C_{d,p}/k_d$. Finally the original ordinary input gives $\mu(F_0)=0$ and $\mu(M_P)=0$, while (11) has a unit second factor and the conjugated $F_4$ is a unit. Content on both sides of (16) proves $v_p(c_{d,p})=0$. This proves the ideal assertion and (17) by (13) and the original equality $v_p F_0(t_2)=2+v_{\mathfrak p}D_{E,p}$.

The remaining horizontal test at this fixed low weight is $v_p X_1(\omega^{-2})=1$ for infinitely many split primes on one of the two fixed curves. The exact one-sided identity does not by itself supply such primes.

## 6. A weight-two specialization at every sufficiently large split prime

The same opposite-branch unit gives an unconditional horizontal nonvanishing statement. Let $\kappa_p$ be the finite ring-class character whose value at a prime-to-$p$ Gaussian principal ideal $(a)$ is $\omega_{\mathfrak p}(a/\bar a)^4$ in the marked realization. It has exact conductor $p$ at both split places, and order $m=(p-1)/4$ for $p>5$. For every sufficiently large split $p$, both original $d$, and every finite principal character $\chi$ of arbitrarily deep $p$-power conductor,
$$
                        L(\psi_d\,\kappa_p\chi,1)\ne0 .                  \tag{18}
$$
At weight $s=0$, the underlying algebraic avatar in $F_4(\chi(1+p)-1)$ is simply $\psi_d\kappa_p\chi$ of type $(1,0)$. It is primitive at both $p$-places because the nontrivial tame part and the wild part have coprime orders. Every primitive Gauss factor in its Katz interpolation is nonzero, both deleted Euler factors at $p$ are one, and the old conductor is unchanged. The integral unit $F_4$ has a unit value at every such specialization, proving (18), also for $\chi=1$. If $4\nmid m$, then $K\cap\mathbf Q(\mu_m)=\mathbf Q$. In that case, for the conductor-one layer $j=1$ all characters of exact order $m$ are conjugate over $K$, so all of them have nonzero central values by the usual algebraicity and conjugation compatibility of critical Hecke values, or equivalently by Shimura's critical-value theorem for their weight-two theta series. When $4\mid m$, (18) includes the entire orbit fixing $K$ that contains the specified character. The central rank-two branch at $\kappa_p=1$ is a different specialization.


### Primary references

- Li Cai, Jie Shu and Ye Tian, *Explicit Gross–Zagier and Waldspurger formulae*, period formula §2 (2-1). [Paper](https://arxiv.org/abs/1408.1733)
- Haruzo Hida and Jacques Tilouine, *Anti-cyclotomic Katz p-adic L-functions and congruence modules*, Ann. Sci. ÉNS 26 (1993), 189–259, (0.8), (0.10), Theorem II. [Paper](https://www.numdam.org/article/ASENS_1993_4_26_2_189_0.pdf)
- Adebisi Agboola and Benjamin Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves*, Ann. Inst. Fourier 56 (2006), Theorem 2.1.1. [Paper](https://www.numdam.org/articles/10.5802/aif.2206/)
