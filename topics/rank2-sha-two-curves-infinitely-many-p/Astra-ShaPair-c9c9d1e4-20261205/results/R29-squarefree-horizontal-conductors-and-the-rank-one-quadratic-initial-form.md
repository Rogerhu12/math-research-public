# R29 — Squarefree horizontal conductors and the rank-one quadratic initial form of the original Robert moments

**Proved intermediate result.** Fix a sufficiently large split study prime $p$ on the R23/R26 comparison and any finite set $S$ of distinct auxiliary primes of its regular ray. Each $Q_i\in S$ satisfies $\chi_3(Q_i)=1$, $\chi_{219}(Q_i)=-1$, $Q_i=1\bmod 8p$, and its chosen primitive order-$p$ character $\nu_i=\zeta_p^{\operatorname{ind}_i}$ has $\nu_i(2)=1$. Use $r_i=\lambda(\bar\pi_i)$, $s_i=\lambda(\pi_i)$ in $\mathbf F_p$ (reduced), so $r_i s_i=1$ and $r_i,s_i\ne\pm1$. Write $b_i=\operatorname{ind}_i(\mathcal B_{Q_i})$ for the complete R3 product. For $m=\prod_{i\in S}Q_i$ use $F=\delta(\partial\log R_{219})/\sqrt{219}$, $\delta=-1+i$, from R27. Put $P_u=[\Omega u/m]$ and write $d_i(u)=\operatorname{ind}_i((u/\bar u)\bmod\pi_i)$. Define
$$
 H_S(v)=\sum_{u\in(O_K/m)^\times}
       \Big(\sum_{i\in S}v_i d_i(u)\Big)^2\,\bar F(P_u),
 \qquad L_S(v)=\sum_{i\in S}\frac{v_i b_i}{r_i-s_i}.
$$
Then, for one scalar $c_p\in\mathbf F_p^\times$ common to every such set,
$$
       \boxed{\quad H_S(v)=c_p\prod_{i\in S}(1+r_i)(1+s_i)\,L_S(v)^2.\quad} \tag{1}
$$
If all $b_i$ over the entire auxiliary ray are zero, $H_S=0$ for every $S$ and any $c_p\ne0$ works. In particular
$$
               \big(a_Q(E_1)-2\big)\,H_{\{Q\}}(1)
                       =c_p\,\operatorname{ind}_Q(\mathcal B_Q)^2.    \tag{2}
$$
For any nonempty support of $v$, the order-$p$ anticyclotomic character on $K$ is the product of $\theta_i/\theta_i^c$ to the powers $v_i$, with $\theta_i((\alpha))=\nu_i(\alpha\bmod\pi_i)$ for primary generators. The normalized primitive value of its $219$-twist in (6) has $\varpi$-valuation two if and only if $L_S(v)\ne0$. Thus a *squarefree-conductor* central value with this exact valuation implies nonvanishing for at least one of its individual prime divisors. An individual mixed coefficient of $H_S$ is nonzero precisely when both corresponding complete original prime indices are nonzero. Establishing a seed of valuation two for infinitely many study primes remains open.

## Several auxiliary Euler factors in the one-sided Eisenstein input

Initially let every $v_i\ne0$. Write $\nu=\prod\nu_i^{v_i}$, $\theta=\prod\theta_i^{v_i}$, and $F_\theta=\operatorname{AI}_K^{\mathbf Q}(\lambda\theta^2)$, of primitive conductor $32m$. The Gaussian character may be defined multiplicatively on ideals by its primary generator because $K=\mathbf Q(i)$ has class number one. At each $Q_i$ there is exactly one ramified inducing character, and the other unramified eigenvalue reduces to $r_i$. On the fixed real quadratic field $\mathbf Q(\sqrt{219})$ use the *single* diagonal Eisenstein input $e_\nu=(\Delta\chi E_1(1,\omega\nu_F))^{(2)}$ of R18, with the same marked component and odd projection at 2. All these operations, including restriction to that component, are independent of $m$. Define the elliptic $V_i$ by $h(z)\mapsto h(Q_i z)$ with no weight multiplier in the Fourier expansion. Let $G_i=e_{\nu_i}/\varpi\bmod\varpi$ be the R18 single-axis derivative, and $D$ the normalized trace of the fixed dyadic level to 32.

The full Fourier-expansion identity before tame spectral projection is
$$
          e_\nu/\varpi\bmod\varpi
            =\sum_{i\in S}v_i\prod_{j\ne i}(1-V_j)\,G_i.             \tag{3}
$$
To prove it, keep the entire set of ramified Euler conditions, allowing formal trivial character values without restoring a missing Euler factor. For each positive Fourier ideal $I$ the arithmetic coefficient is the sum over divisors $\mathfrak a\mid I$ prime to all $\mathfrak Q_j$ of $\omega(\mathfrak a)\prod\nu_j^{v_j}(N\mathfrak a)$. The first term of this product minus 1, divided by $\varpi$, is the sum of the single-coordinate logarithmic derivatives. This works for every $v_{\mathfrak Q_j}(I)$, without omitting the bad-index coefficients. The fixed class character, diagonal sum and odd projection are linear and preserve the identity. The all-trivial coefficient system with these same omissions has zero diagonal, since it is $\prod_j(1-V_j)$ applied to the completely old zero diagonal of R18. For this claim $\omega(\mathfrak Q_j)=1$, $\chi((Q_j))=1$, and scaling by $(Q_j)$ multiplies the diagonal Fourier trace index by $Q_j$. Each $Q_j$ is inert in the real quadratic field, so there is a single such ideal above it. The constant at infinity is removed by the odd projection.

More explicitly, the one-parameter system with the other omissions is *exactly*
$$
             \prod_{j\ne i}\big(1-\nu_i(Q_j^2)^{v_i}V_j\big)
                                e_{\nu_i^{v_i}} .
$$
Removing the second Satake parameter of the local divisor series leaves its first parameter 1, including its powers at every $\mathfrak Q_j^a$. The derivative of the displayed product of depletion factors is multiplied by the zero diagonal $e_{1}$ with the $i$-th omission retained, namely $(1-V_i)$ of the completely old zero. Equivalently $e_{\nu_i^{v_i}}$ is already divisible by $\varpi$. This proves (3), including the absence of cross-character first-order terms from the other primes. The integral prime-to-$p$ Fourier-expansion and boundary arguments of R15/R18 apply to the product tame level; their fixed dyadic levels and the absolutely irreducible residual CM representation are the same.

## The joint old projection and its dual

At trivial residual diamond, on the weight-two cusp space of level $32m$ the simultaneous primary part of $U_{Q_i}$ at $(r_i)_i$ has dimension one. In characteristic zero, decompose by newforms and degeneracies. Every packet new at some $Q_i$ has $U_{Q_i}^2=1$ on that factor, also integrally on its stable lattice. Its joint generalized residue part is zero since $r_i\ne\pm1$. The remaining fully old part comes from the single form $f_0=f_{E_1}$ at level 32. Each of its local old polynomials has the two distinct roots $r_i,s_i$ after reduction, giving one simultaneous line. For a lattice argument take separately the commuting primary idempotents of the $U_{Q_i}$, obtained by Hensel factorization of their integral characteristic polynomials and Bézout; their product is an integral summand. Its rank is computed after extension to characteristic zero by the preceding newform decomposition, and its reduction has that same dimension. For the twisted diamond lattice its reduction embeds in trivial-diamond regular differentials as in R16: the joint $p$-diamond cover is étale, since the cuspidal inertia and elliptic stabilizers have orders prime to $p$, and faithfully flat descent applies to invariant differentials. The normalized $F_\theta$ supplies the line. The normalized dyadic trace $D$ has index a power of two independent of $m$, fixes these old vectors and commutes with every $U_{Q_i}$ and with the other-prime degeneracies in (3). First localize away from the Eisenstein residual systems as in R18, so the possible characteristic-zero boundary does not enter the spectral coefficient.

If a normalized old eigenform $h$ has the two distinct roots $r_j,s_j$ at the new prime $Q_j$, its $r_j$-stabilization is $h-s_j V_j h$ and its $s_j$-stabilization is $h-r_jV_jh$. The $r_j$-component of $(1-V_j)h$ therefore has scalar $D_j=(r_j-1)/(r_j-s_j)$ relative to the normalized first stabilization. In projecting an individual summand of (3), first take its $i$-th root at level $32Q_i$. R18 gives the normalized scalar $r_i b_i/[6(1+r_i)(r_i-s_i)]$. Projection at each other prime multiplies it by $D_j$. Since $s_i=r_i^{-1}$, the quotient of the single scalar by $D_i$ is $b_i/[6(r_i-s_i)]$. Thus the actual characteristic-zero Petersson coefficient, with the R18 convention linear in the first variable, satisfies
$$
  C_{\nu,\theta}=
       \langle e_\nu,F_\theta\rangle/\langle F_\theta,F_\theta\rangle
       \in\varpi\mathcal O,\qquad
  \overline{C_{\nu,\theta}/\varpi}^{\,\mathrm{res}}
             =\frac{\prod D_j}{6}L_S(v).                             \tag{4}
$$
The other first residue needed for a norm is computed independently. Complex conjugation on the algebraic spectral coefficient replaces $e_\nu$ by $e_{\nu^{-1}}$ and its one-sided Gaussian cusp representation by the test at the opposite Gaussian place of *each* $Q_i$. Thus $r_i,s_i$ exchange and $v_i$ changes to $-v_i$. The input in R18 is determined by the rational norm character, and its scalar $b_i$ for the chosen residual index is independent of which one-sided CM root is used in the test; this is also immediate from $2(1+U_{Q_i})G_i=(b_i/3)f_0$ before projection. The two minus signs cancel in $L_S$. Applying (4) gives the same $L_S(v)$ with prefactor $6^{-1}\prod_j (s_j-1)/(s_j-r_j)$. Both prefactors are units. No equality of the two $p$-adic valuations under complex conjugation has been assumed.

## Product comparison to the primitive central value

Set $g=F_\theta\otimes\nu^{-1}=\operatorname{AI}(\lambda\theta/\theta^c)$ and $\kappa=\chi_{-219}$. The following specialization of the R20 and R23 proofs now holds:
$$
 v_\varpi(C_{\nu,\theta}\overline{C_{\nu,\theta}})
      =v_\varpi\!\left(\frac{L(g\otimes\kappa,1)}
                              {L(F_\theta^\#,1)}\right).              \tag{5}
$$
Here the bar denotes usual complex conjugation, whereas all valuations are at the single chosen study embedding. We detail the changes for the product level.

* At every $Q_j$, the real quadratic field supplies the same unramified quadratic local algebra as in R20, with the inert torus and the one-sided primitive principal-series test. The other $\nu_i$ are unramified there. Their factors on uniformizers are roots of $p$-power order and reduce to 1. On units, the Jacobi sum uses exactly the nontrivial $\nu_j^{v_j}$ and reduces to $Q_j$ since $x^2-219$ is never zero mod $Q_j$. The residue Gauss sum over $\mathbf F_{Q_j^2}$ reduces to $-1$. The unramified root reduces to the same regular $r_j$ (opposite test $s_j$). With $q=Q_j$, the first Hilbert inducing character is 1 there, and write $v_E$ for the actual second one. The correction after the complete Euler factor is exactly $J_j A_j/(q W_j(1))$, where $A_j=1/(\lambda(\bar\pi_j)\theta(\bar\pi_j)^2)$ uses the full $\theta$, and $W_j(1)=v_E(q)^{-1}q^{-2}\sum_{z\in\mathbf F_{q^2}^\times} v_E(\widetilde z)\psi_E(-\widetilde z/q)$. The factor $v_E(q)^{-1}$ is the value on the unique surviving Jacquet shell $x=q^{-1}\widetilde z$: the upper triangular part of $w n(x)$ has diagonal $x^{-1},x$. In the other integral the surviving $x\in\mathbf Z_q$ have $x+\sqrt{219}$ a unit, and the outer $y$-annuli contribute $A_j/(1-A_j)$ with the full unramified cusp character. The denominator $1-A_j$ is precisely the complete Euler factor denominator and is a unit on the regular ray. The support outside the integral $x$-shell still integrates to zero by the nontrivial ramified unit character squared. All factors are units. The normalized Waldspurger matrix coefficient at this nonsplit auxiliary torus equals $1/(Q_j+1)$: the same primitive Iwahori direction has norm mass $1/(Q_j+1)$, and unramified twists of either character do not change it on the torus modulo its center. The same statements hold for the opposite test. The global integral unfolds as a restricted tensor product, so these factors multiply over $j$.
* The tests at $2,\infty,3,73$ are exactly R20/R23's fixed family. At 2 every $\nu_i(2)=1$, and $\theta_i(1+i)=1$ follows by squaring. The auxiliary twists at $3,73$ only change the displayed old local factors by $p$-power roots of unity. At all other good places the vectors remain spherical and give their complete $L$-factors. The Rankin--Selberg norm correction from $\Gamma_0(32m)$ to adelic compact normalization is, up to the same fixed constant, $\prod_jQ_j/(Q_j+1)$ times $L(1,\operatorname{Ad})$. Each index and local newvector correction is multiplicative because the $Q_j$ are distinct. Combining with the local toric factors, the squared torus period acquires $\prod_j Q_j/(Q_j+1)^2$ against $L(g,1)L(g\otimes\kappa,1)$, with the same fixed nonzero constant as R23.
* The Betti period comparison uses the signed parabolic character lattices at level $32m$. At trivial residual diamond the two degeneracy maps at $Q_j$ on the localized lower level have Gram determinant a $p$-unit: its residual determinant is $(Q_j+1)^2-a_{Q_j}(f_0)^2$, nonzero by the root restrictions. More explicitly after localization $T_{Q_j}$ has the given residual eigenvalue, so the displayed Gram endomorphism has an inverse on the localized lattice. The two old images are saturated with stable orthogonal complement; there $U_{Q_j}^2=1$ for trivial nebentypus as in R20. Iteration over the distinct primes leaves precisely one line in each Betti sign, with integral crossed cup of the two opposite joint stabilizations a $p$-unit, the product of the individual $((Q_j+1)^2-a_{Q_j}^2)/Q_j$ times the old cup. The R20 twisted-local-system reduction uses the same non-Eisenstein $H^0,H^2$ vanishing and the unramified product diamond cover; the same Nakayama and unit pairing arguments apply. The dyadic translation by $1/4$ preserves the full character and interchanges the signs as before, since the odd Gaussian norm coefficients are supported at $n=1\bmod4$.
* The normalized values $L(F_\theta,1)$ and $L(F_\theta^\#,1)$ relative to their positive Betti periods reduce, up to units, to the value for $f_0$ times $\prod_j(1-s_j/Q_j)$ and $\prod_j(1-r_j/Q_j)$, respectively. These are units. The primitive even twist giving $g$ contributes the tensor product of the finite translate sums: deleting residue zero independently at the $Q_j$ on the joint old eigenvector gives $\prod_j(r_j-1)$ times its central value. Indeed the Ramanujan sum of $e(na/m)$ over $(a,m)=1$ is $\prod_j(Q_j\mathbf1_{Q_j\mid n}-1)$. For each divisor $c\mid m$ the central Mellin series restricted to $c\mid n$, multiplied by $c$, equals $(\prod_{Q_j\mid c}r_j)L(f_{\vec r},1)$ after reduction, by the respective $U_{Q_j}$ eigenidentities. This gives the asserted factor, also as the same integral modular-symbol operator before reduction. The product of the Gauss factors is a $p$-unit since the conductor $m$ is prime to $p$. Thus $L(g,1)$ relative to its positive period is a unit too. These are exactly the extra complete values and periods occurring on multiplying the unfolded projection and its conjugate. All remaining dyadic and archimedean constants are the fixed ones already calibrated in R20/R23. This proves (5), with the same fixed prime exclusions.

Equations (4)--(5) imply
$$
    v_\varpi\!\left(L(g\otimes\kappa,1)/L(F_\theta^\#,1)\right)\ge2,
 \qquad \text{equality}\ \Longleftrightarrow\ L_S(v)\ne0.             \tag{6}
$$
This uses each conjugate first residue, and is valid if a value is zero by assigning infinite valuation. More precisely, if $L_S(v)=0$, both actual spectral coefficients in (5) are divisible by $\varpi^2$, so the value in (6) has valuation at least four. Valuation three cannot occur in this family. Therefore a seed with valuation at most three is already sufficient; a mere nonzero central value or a lower bound on its valuation is not.

## The quadratic polynomial and its common scalar

For all $v\in\mathbf F_p^S$, including zero coordinates, the R26 primary-residue calculation at $4dm$ gives the exact equality between $\sum_u\zeta_p^{-\sum v_i d_i(u)} F(P_u)$ and
$$
                   -\frac{4(4dm)}{\sqrt d\,\Omega}
                           L^{(4dm)}(\lambda\kappa\gamma_v,1),
 \qquad \gamma_v=\prod_i(\theta_i/\theta_i^c)^{v_i}.                 \tag{7}
$$
Here the twist by $\kappa$ is through Gaussian norm. Rational CRT scales drop from every anticyclotomic character and the fixed old weight. The proof of the denominator unit $L(F_\theta^\#,1)/\Omega$ in R26 works with a product of deleted Euler factors, all units. For $v_j=0$, omission of the two otherwise unramified factors at $Q_j$ and the multiplier $Q_j$ in $m$ together have residue
$$
    E_j=Q_j(1+r_j/Q_j)(1+s_j/Q_j)=(1+r_j)(1+s_j)\quad\bmod p.        \tag{8}
$$
Indeed $\kappa(Q_j)=-1$ and the other tame twists take $p$-power roots of unity there. These are units; thus (6) with the support reduced proves the same exact order-two condition for (7) at every nonzero $v$. At $v=0$ the central value of $E_{219}$ vanishes exactly.

As in R26 all evaluations in (7) are in an unramified integral ring at $p$. The first divided linear moment vanishes mod $p$ separately in every coordinate by (6) for that support. Expansion to second order now gives $H_S(v)/2$ as the second divided residue. Its coefficients are in $\mathbf F_p$. Indeed $F$ is defined over $K$, the chosen study completion of $K$ is $\mathbf Q_p$, and Frobenius acts on the labels $u$ by a single invertible Gaussian scalar. It translates every $d_i(u)$ by a constant. The vanishing constant and linear sums imply invariance of each quadratic coefficient. Its zero set over $\mathbf F_p$ is exactly $\ker L_S$.

If $L_S=0$ as a functional, this forces $H_S=0$, since a polynomial of degree two over $\mathbf F_p$, $p>2$, vanishing on the full affine space is zero. Otherwise vanishing on the hyperplane forces divisibility by $L_S$ as polynomials, by the same degree bound after an invertible linear change of variables. The remaining linear factor is over $\mathbf F_p$ and has no zero outside that hyperplane, so it is a nonzero scalar multiple of $L_S$. This proves $H_S=k_S L_S^2$ with $k_S\ne0$. At a coordinate vector $e_i$, the exact imprimitive comparison (7)--(8) gives
$$
             H_S(e_i)=\prod_{j\ne i} E_j\,H_{\{Q_i\}}(1).
$$
Consequently $k_S/\prod_j E_j$ agrees with $H_{\{Q_i\}}(1)(r_i-s_i)^2/(b_i^2 E_i)$ for every $i$ with $b_i\ne0$. Applying this to pairs of primes proves independence of $Q_i$ over the full fixed-$p$ auxiliary family. Finally $E_i/(r_i-s_i)^2=1/(r_i+s_i-2)$ and $r_i+s_i=a_{Q_i}(E_1)\bmod p$. This proves (1)--(2).

## The third moment when all original indices vanish

Suppose every $b_i$ for the finite set $S$ is zero. Apply (4) to every nonempty support and to both conjugate coefficients. The valuation of (7) is at least four, since the deleted Euler factors in (8) are units. Expand its actual unramified integral coefficients at $\zeta_p=1+\varpi$. The constant is zero. Its first two binomial-coefficient sums are multiples of $p$; after multiplication by $\varpi$ or $\varpi^2$ their valuations exceed three, since $p\ge7$. The third binomial sum must therefore vanish modulo $p$ for every $v$. The lower moments already vanish, and $p>3$, so polarization kills every total-degree-three mixed moment. Consequently the reduced marked group-ring sum in $\overline{\mathbf F}_p[(C_p)^S]$ belongs to the fourth power of the augmentation ideal. This is a consequence of failure of all the original indices, not a construction of a seed.

