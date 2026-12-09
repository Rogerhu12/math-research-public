# The two fixed orthogonal residues and the common Gaussian norm of the joint toric moment

Let $K=\mathbf Q(i)$, $S=\{2,3,73,137\}$, and retain the integer vector $v$, character $m$, maximal order $\mathcal O$ and full old weight $w:\mathcal O/M\mathcal O\to\mathbf Z[i]$ of [R167](https://github.com/Rogerhu12/math-research-public/commit/5352d1fca01ceecda133b0f66eab7ba47ded61b1) and [R168, (1)](https://github.com/Rogerhu12/math-research-public/commit/494a899e2b1c3b00b781c9e4aa1c7ecbde127341). Here $\mathcal D=K+Kj$, $j^2=-3$, $jz=\bar z j$. For $x=X+Yj$ its norm is $Nx=|X|^2+3|Y|^2$. The factors $X,Y$ belong to $\frac12\mathbf Z[i]$. The weight $w$ vanishes for $(Nx,M)>1$; the primes of $M$ are exactly $S$. The auxiliary curve is $E':y^2=x^3+30003x$, with form $f'$ of level $N'=32(3\cdot73\cdot137)^2$ and Gaussian character $\psi'=\psi_1m_0$, $m_0=\delta_{-30003}^{-1}$. Its old level, representation and form are fixed.

Take a sufficiently large ordinary study prime $p=\pi\bar\pi$ with $\chi_{137}(p)=\chi_{-219}(p)=-1$. Choose the primary $\pi$ uniformizing the chosen $p$-embedding. Put $\alpha=\psi'((\bar\pi))$, $\beta=p/\alpha$, $\ell=\log_p(1+p)$. Write $\mathcal M$ for the full normalized second moment of R167 on the $m=(\chi_{137}\circ N)m_0$-branch, with its coordinate centered at one half of the coordinate of $-3$. Its nonvanishing suffices for finiteness of both original usual $p$-primary groups. We give a single characteristic-zero sequence over $K$ for each of finitely many old labels; the sequence, including its projection denominator, is independent of $p$. The study prime enters through its old label, its ordinary root, and the choice of indices of this sequence.

**The fixed-level projections.** For $4\mid t$, $t>0$, define the ideal character $\xi_{2t}((z))=z^{2t}$, independent of all four Gaussian generators, and the primitive normalized form
\[
 f_t=\mathrm{AI}_{K/\mathbf Q}(\psi'\xi_{2t}),\qquad k=2+2t.
\]
The level is $N'$, the nebentype is trivial, and the coefficients are rational: conjugating a Gaussian ideal conjugates the corresponding complex coefficient of its character. At old primes the added character is unramified. At nonsplit old primes an unramified character of $K_\ell$ extends, by local norm, from an unramified character of $\mathbf Q_\ell$; this leaves the conductor exponent unchanged. At split old primes both locally inducing characters keep their conductors. The local Euler factors of the primitive $f_t$ at every prime of $S$ remain one. Write $P_t$ for the projector onto its entire old isotypic subspace in $S_k(\Gamma_0(L))$, with $L=12\operatorname{lcm}(N',36(6M)^6)$ as in R172. Distinct systems of good Hecke eigenvalues are orthogonal. The specified system is rational, so semisimplicity and Galois descent also give this projector over $\mathbf Q$. Set
\[
 (U_1,V_1)=(X,\bar Y),\qquad (U_2,V_2)=(-3Y,\bar X),
 \qquad w_1(x)=w(x),\quad w_{2,c}(x)=w(xc)
\]
for $c\in(\mathbf Z[i]/M)^\times$. Define
\[
 \Xi_{1,t}=\sum_x w(x)(U_1 V_1)^t Q^{Nx},\qquad
 \Xi_{2,c,t}=\sum_x w(xc)(U_2 V_2)^t Q^{Nx},\qquad
 A_t=a_1(P_t\Xi_{1,t}),\quad B_{t,c}=a_1(P_t\Xi_{2,c,t}).                    \tag{1}
\]
Both theta polynomials are homogeneous harmonic of degree $2t$: each variable is complex linear or conjugate linear in a separate Gaussian coordinate. Their theta series are cusp forms because the polynomial and all its full-lattice Fourier transforms at the old cusps vanish at the origin; equivalently, use the finite decomposition into products of cuspidal positive-type Gaussian theta series in [R172](https://github.com/Rogerhu12/math-research-public/commit/04887892c8b67a7d208634b37a645a7fe8090031). The same old residue partition and rational dilation there give exactly this common level. Their coefficients lie in $K$. In fact $A_t\in\mathbf Q$ and $\overline{B_{t,c}}=B_{t,\bar c}$. Conjugation $x\mapsto j^{-1}xj$ permutes the order: at $3$ the local division algebra has a unique maximal order, and elsewhere $j$ is a normalizing unit in the chosen order. It conjugates the coefficients of the two displayed column polynomials. In the sum defining $w$, conjugate the old torus units and use $m^c=m^{-1}$, the real vector $v$, its separate $R(j_\ell)$-invariance at the old primes and rational left translation by $j$. The remaining $j_\ell$ outside $S$ fix the spherical vectors. This sends $w(xc)$ to $\overline{w(x\bar c)}$. Apply the rational $P_t$.

**The common indices and their full precision.** Suppose $p-1\mid t$, $r=2+v_p(t)$, and take $c=\pi\bmod M$. Then $4\mid t$ and the congruence and limit are
\[
 \mathcal M=0\ \Longrightarrow\
 v_\pi(\alpha A_t+B_{t,c})\ge3(1+v_p(t)),                                   \tag{2}
\]
\[
 \mathcal M=-\frac{\alpha-\beta}{12\alpha^2}
  \lim_{j\to\infty}
   \frac{\alpha A_{(p-1)p^j}+B_{(p-1)p^j,c}}
        {((p-1)p^j\,\log_p(1+p))^2}.                                        \tag{3}
\]
We verify the change from the single branch $t=p^j$ in R172. Use the genuine ordinary Gaussian character $\lambda(z)=z/\omega(z)$ on the $\pi$-units. On these units $\lambda(z)^t=z^t$ now, and $k_t=(1+3^t)/2$. Keep *both* unit conditions on the three products $\Phi_{i,b,t}$ of R172 (2). Because $v_p(t\ell)=r-1$, the coefficientwise congruence of its centered divided difference to the entire squared quantity (3) there holds modulo $p^{r-1}$. The full relative norm count, the lifts of the centered digit and the factor $24$ in its (4) are unchanged. In the unary decomposition of the products the weights are $b,2t-b$. Their varying finite $\pi$-characters are now trivial: where an Euler deletion is needed the original $\pi$-unit condition removes that ideal using a degree-one old degeneracy at $p$, for either exponent, including exponent zero. Products of the two resulting forms are at level $Lp$; multiplying forms at level $Lp$ does not raise it to $Lp^2$. The total diamond in weight $2+2t$ with trivial nebentype lies on the same total Teichmüller branch as weight two. At good $\ell_0$ the Hecke second coefficient changes by $\ell_0^{2t}=\langle\ell_0\rangle^{2t}\equiv1\bmod p^{r-1}$.

The integral ordinary Hecke summand of R172 (7)–(8), with old degeneracies retained, therefore applies with ordinary root $\alpha_t=\alpha\bar\pi^{2t}$ and other root $\beta_t=p^{2t+1}/\alpha_t$. Indeed all tame degeneracies of the ordinary stabilization of $f_t$ give the required number of independent vectors. Their good eigenvalues reduce to those of $f'$ since $p-1\mid t$, and the common Hida rank at weight two is unchanged. The unramified ordinary root is unique. To compare coefficientwise congruences use the common polynomials in the good $T_{\ell_0}$ and $U_p$ of R172, which preserve this modulus. The old left ideal characters again obey $\tau_1\tau_2^c=m^{-1}$. The right torus calculation (6) there, independent of $t$, eliminates a selfconjugate weight-one old character at each endpoint. The two cuspidal endpoint central factors in (9) there are still precisely $L(E_{219},1)$ and $L(E_{137},1)$, both zero, and the deletions above are just changes of vectors. Consequently the projected endpoints vanish in characteristic zero. With $e_t$ the integral ordinary summand and
\[
 J_t=a_1 e_t(\alpha_t\Phi_{1,t,t}+\bar\pi^{2t}\Phi_{2,t,t}),
\]
we obtain for these indices the same full precision as R172 (11):
\[
 \frac{-2k_t\alpha_t^{r-1}}{(t\ell)^2}J_t
 \equiv\frac{24\alpha^{r+1}}{\alpha-\beta}\mathcal M\pmod {p^{r-1}}.          \tag{4}
\]
In the middle product restoring a nonunit coordinate changes each coefficient by a multiple of $\pi^t$ in the chosen lattice, since *both* exponents are $t$. Integral projection preserves that ideal. The $\pi$-unrestricted projections of (1) are $p$-old. In the space spanned by the two refinements $f_t-\beta_t V_p f_t$ and $f_t-\alpha_t V_pf_t$, the first coefficient of the ordinary projection of $f_t$ is $\alpha_t/(\alpha_t-\beta_t)$. The same computation on each tame degeneracy, followed by $a_1$, gives
\[
 J_t\equiv\bar\pi^{2t}\frac{\alpha_t}{\alpha_t-\beta_t}
       (\alpha A_t+B_{t,c})\pmod {\pi^t}.                                    \tag{5}
\]
These formulas also show the projected old coefficients individually integral at this study place, by applying $e_t$ to each integral $\Xi_{i,t}$ and dividing by the displayed unit stabilization coefficient. For all sufficiently large $p$, $t\ge (p-1)p^{r-2}\ge3(r-1)$. Hence (4)–(5) give (2). On $t=(p-1)p^j$, $k_t,\bar\pi^{2t},\alpha_t/(\alpha_t-\beta_t)$ tend to one, $\alpha_t/\alpha\equiv1\bmod p^{j+1}$, and $t-2(j+1)$ tends to infinity. Divide (5) by $(t\ell)^2$ and pass to the limit in (4). This gives (3), including the case of a zero value.

**Petersson projection without a varying Gram determinant.** Use the pairing linear in the first entry. For cusp forms $F,G$ of weight $k$ on $\Gamma_0(L)$, unfolding the weight-zero real analytic Eisenstein series at infinity gives
\[
 \int_{\Gamma_0(L)\backslash\mathfrak H}
 F(z)\overline{G(z)}\,y^k E_\infty(z,s)\,d\mu
 =\frac{\Gamma(s+k-1)}{(4\pi)^{s+k-1}}
    \sum_{n\ge1}\frac{a_n(F)\overline{a_n(G)}}{n^{s+k-1}}.
\]
Here the cusp has width one and $E_\infty$ has residue $1/\operatorname{vol}(\Gamma_0(L)\backslash\mathfrak H)$ at one. Indeed integration in $0\le x<1$ picks equal indices and the remaining $y$-integral gives the stated gamma factor. For $d\mid L/N'$ the Fourier support of $V_df_t$ has $v_\ell(n)=v_\ell(d)$ at every $\ell\in S$ since all these local Euler factors are one. Distinct $d$ give disjoint supports. Unfolding proves that the entire tame-old basis is orthogonal. Only $d=1$ has nonzero first coefficient. Thus for either $\Xi$ in (1),
\[
 a_1(P_t\Xi)=\langle\Xi,f_t\rangle/\langle f_t,f_t\rangle
  =\frac{\operatorname {res}_{s=1}\sum a_n(\Xi)\overline{a_n(f_t)}n^{-s-2t-1}}
         {\operatorname {res}_{s=1}\sum |a_n(f_t)|^2 n^{-s-2t-1}}.             \tag{6}
\]
The residues here include the same volume and gamma factors, which cancel exactly in their ratio. In particular computing the denominator of (6) computes the full Petersson projection norm in this normalization.

**The fixed one-variable denominator.** Write $\psi'((z))=\varepsilon(z)z$ for $z$ prime to the old primes; extend the finite function $\varepsilon$ by zero at the remaining Gaussian integers. An integer modulus supported on $S$ can be chosen for it. For every Gaussian unit $e$, $\varepsilon(ez)=e^{-1}\varepsilon(z)$. The average of $\varepsilon^2$ over a complete additive square of any such modulus is zero: on the invertible residues it is a nontrivial multiplicative character (in particular $\varepsilon(i)^2=-1$), and the rest contribute zero. Define the holomorphic germ
\[
 G(w)=\sum_{z\in\mathbf Z[i]\setminus\{0\}}\frac{\varepsilon(z)^2}{(\bar z-wz)^2}
       \qquad(|w|<1),                                                        \tag{7}
\]
summing by complete translates of an old period cell. The same prescription after multiplying each summand by $|z|^{-2(s-1)}$ converges locally uniformly for $\Re s>1/2$ near $s=1$. In a distant cell of center $z_0$, subtract from the smooth factor its value at the center. Uniformly on compact sets in $w,s$ the gradient is $O(|z_0|^{-2\Re s-1})$, and the subtracted constant sums to zero. The finitely many near cells are handled individually without the origin. This proves the continuation from the region of absolute convergence and the validity of Taylor coefficient extraction. With $\tau=i(1+w)/(1-w)$ and $z=a+bi$, $\bar z-wz=(1-w)(a-b\tau)$. Thus (7) is also the full old-weight holomorphic elliptic Eisenstein kernel in a fixed frame at $i$. No choice of scale for this germ appears below.

Let $G_j=[w^j]G$. At good primes the tensor of the normalized CM character with its dual is $1\oplus\chi_{-4}\oplus\operatorname{Ind}(\varepsilon^2(z)(z/\bar z)^{2t+1})$. Comparing good Euler factors gives
\[
 \sum_n |a_n(f_t)|^2 n^{-s-2t-1}
 =\frac{\zeta^S(s)L^S(s,\chi_{-4})}{\zeta^S(2s)}
     L_K^S\!\left(s,\varepsilon^2(z)(z/\bar z)^{2t+1}\right).
\]
For example the unramified coefficient-square series is the tensor Euler factor times $1-\ell_0^{-2s}$, since the unitary central character is trivial. All factors at the primes of $S$ are deleted on both sides. Summing over the four Gaussian generators of an ideal in the expansion of (7) shows
\[
 G_{2t}=4(2t+1)L_K^S(1,\varepsilon^2(z)(z/\bar z)^{2t+1}).
\]
Indeed $|z|^{-2}(z/\bar z)^{2t+1}=z^{2t}/\bar z^{2t+2}$ and the complete generating term is invariant under the four associates. Put
\[
 C_S=\frac{\operatorname {res}_{s=1}\zeta^S(s)\,L^S(1,\chi_{-4})}{\zeta^S(2)}
     =\frac{816}{851\pi_{\rm circ}} .
\]
To check the constant, the complete prefactor is $3/(2\pi_{\rm circ})$. Deleting $2,3,73,137$ multiplies by $2/3,1,72/74,136/138$ respectively. The denominator of (6) is therefore exactly $C_S G_{2t}/(4(2t+1))$. It is positive by unfolding the norm of the normalized eigenform; in particular $G_{2t}\ne0$ for every positive $t$ in (1).

**The two fixed holomorphic numerators.** For a chosen chart put $d_1=1,d_2=1/3$. Thus $Nx=d_i(|U_i|^2+3|V_i|^2)$. On the rational space $\mathcal D\oplus K$ let $Q_0(x,z)=Nz-Nx$, of signature $(2,4)$. Its rational Witt rank is two: $Y=0,\ z=X$ gives a totally isotropic rational plane. The lattice $L_0=\mathcal O\oplus\mathbf Z[i]$ is even integral for the bilinear form of $Q_0$. The finite functions $\varphi_1(x,z)=w(x)\overline{\varepsilon(z)}$, $\varphi_{2,c}(x,z)=w(xc)\overline{\varepsilon(z)}$ are constant on cosets of $H L_0$ for one fixed integer $H$, independent of $t,p,c$. Since $L_0\subset (H L_0)^\vee$, these are particular discriminant cosets of the even lattice $H L_0$. A coset with an actual null point has isotropic discriminant class. Sum all nonzero integral null vectors in these cosets, with every imprimitive multiple and its original weight.

In the ball $|u|^2/d_i+|v|^2/(3d_i)<1$ use
\[
 h=1-|u|^2/d_i-|v|^2/(3d_i),\qquad J=z-uU_i-vV_i,\qquad
 \mathscr E_i(u,v;s)=\sum_{\substack{(x,z)\in L_0\setminus0\\Q_0(x,z)=0}}
     \varphi_i(x,z)\,\frac{1}{J}\left(\frac{h}{|J|^2}\right)^s.              \tag{8}
\]
Suppress $c$ in the second chart when there is no ambiguity. The linear functional $J$ is given by pairing with an isotropic vector $Z(u,v)$ in the complexified quadratic space. Indeed $z,U_i,V_i$ are complex isotropic functionals on their three mutually orthogonal real planes. The ratio of its positive Hermitian norm to that of $Z(0,0)$ is $h$, by the three inverse metric coefficients. This fixes a holomorphic cone frame on the whole ball. Cauchy–Schwarz gives $|uU_i+vV_i|\le\sqrt{1-h}\,|z|$ on the null cone. Nonzero null vectors have $z\ne0$. On compact subballs $|J|\gg |z|$, so the defining series and all derivatives of bounded order converge normally in a right half-plane: one can even count all vectors in the six-dimensional lattice in Euclidean norm boxes and use $\Re s>4$. Differentiation in $u,v$ introduces only locally bounded factors $U_i/J,V_i/J$ and derivatives of the nonvanishing metric. The image of the ball lies in the interior of the orthogonal symmetric domain.

Here the required continuation and holomorphic residue use the **full coset** theta lift. Kiefer, [*Orthogonal Eisenstein series and theta lifts*, Theorems 5.1 and 8.1](https://arxiv.org/pdf/2109.06603), unfolds the weight-zero lift at $(b^+,b^-)=(2,4)$ into the sum over every nonzero null point in the specified coset, followed by grouping positive multiples of primitive rays with their partial zeta coefficients. In his tube frame the power is precisely $(\lambda,Z_L)^{-1}(q(Y)/|(\lambda,Z_L)|^2)^s$; the scalar relating the raw series to the lift is nonzero and regular at $s=1$ (the gamma multiplier is $\Gamma(s+1)/((-2\pi i)\pi^s)$). Normalizing the metric at the origin introduces only a positive constant to the power $s$. Changing cone frame by a holomorphic nonvanishing factor changes the weight-one section by its inverse; the metric and absolute square transform together. This proves meromorphic continuation of (8) in the specified frame, including continuation as a smooth family in the interior. For the residue use Kiefer, [*Orthogonal Eisenstein series at harmonic points and modular forms of singular weight*, Math. Z. 301 (2022), Theorem 8.10, last sentence and proof](https://doi.org/10.1007/s00209-022-03011-w). At $\kappa=1,l=4$ the residue includes the additional constant from the lower-rank lift. It is constant in a tube frame and is retained under transfer to (8); it need not have constant Taylor series in the ball frame. The result is a holomorphic weight-one section, with at most a simple pole in $s$ before the residue is taken. A linear combination can have zero residue. One needs neither surjectivity onto single-cusp Eisenstein series nor an integral splitting of two hyperbolic planes. Define $F_i(u,v)=\operatorname {res}_{s=1}\mathscr E_i(u,v;s)$, the complete section with this normalization.

For a smooth germ the pure coefficient means $(t!)^{-2}\partial_u^t\partial_v^t|_0$ using Wirtinger derivatives. In the initially convergent region the pure jet at zero of $h^s$ is one in degree zero and zero in all positive degrees, as every term of $h-1$ has an antiholomorphic factor. The negative power of $\bar J$ likewise contributes its value at zero. The remaining holomorphic factor is the binomial expansion of $J^{-1-s}$, using the local power series about $z\ne0$ so no choice of logarithm affects the initial term. Hence
\[
 [u^tv^t]_{\rm pure}\mathscr E_i(u,v;s)
  =\frac{(s+1)_{2t}}{(t!)^2}
    \sum_{Nx=Nz=n>0}\varphi_i(x,z)\,
       \frac{\bar z}{n^{s+1}}\left(\frac{U_iV_i}{z^2}\right)^t .            \tag{9}
\]
Smooth meromorphic continuation allows taking the same finite jet of the residue. Equivalently the continued Fourier expansion of the full lift and its finite interior derivatives are locally normally convergent after extracting the polar part; the polynomially bounded Fourier coefficients and exponential damping in compact tube subdomains in Kiefer's expansion allow each fixed derivative. Equation (9) introduces no omission of a tube-frame constant. The sum on the right equals four times the numerator Dirichlet series in (6), since
$\bar z\,z^{-2t}/n^{s+1}=\bar z^{2t+1}/n^{s+2t+1}$ and there are four associates per ideal. Taking residues at $s=1$ gives the numerator of (6) as $(t!)^2 [u^tv^t]F_i/(4(2t+1)!)$.

Consequently for all $4\mid t$, $t>0$,
\[
 \boxed{\quad A_t=\frac{[u^tv^t]F_1}{C_S\binom{2t}{t}\,[w^{2t}]G},\qquad
 B_{t,c}=\frac{[u^tv^t]F_{2,c}}{C_S\binom{2t}{t}\,[w^{2t}]G}.\quad}          \tag{10}
\]
The germs in (10) are independent of the study prime. The finite list $c$ contains every actual old label. Their normalized ratios belong to the explicit fields in (1); no $p$-adic reduction of a bare complex Taylor coefficient is used. At $t=(p-1)p^j$, the factor $\binom{2t}{t}$ has valuation one, as adding the two base-$p$ digits $p-1$ in position $j$ makes exactly one carry. Equations (2), (3), and (10) use the same fixed numerator germs and the full projection norm at all these depths and for every admissible prime. They leave open a global estimate or algebraic relation strong enough to contradict the simultaneous inequalities (2) for all sufficiently large study primes.


## Root review

The root read this proof in full and independently matched the Kiefer hypotheses with the actual norm-difference lattice and the complete weighted cosets. The review checked the R167 local j-invariance used in (1), the restoration error and ordinary stabilization in (2)–(5), the disjoint tame-old supports in (6), the exact Euler constant in (7), and the full cone-frame Wirtinger calculation in (8)–(10). The exceptional weight-one residue term is retained. The binomial valuation at t=(p−1)p^j is one, but this alone does not pay the other arithmetic denominators of the fixed complex germs. Neither holomorphy nor positivity of the norm denominator gives nonvanishing of the indicated numerator combination. The exact scope of the ordinary Taylor congruences checked separately by the root is recorded in [source61](../notes/source-sync61-and-the-actual-cm-taylor-congruences-20261209.md).
