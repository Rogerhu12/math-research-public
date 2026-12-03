# R32 — The tame Fricke involution and the opposite-sign cuspidal measure of the original weight-one eigenpacket

Let $(d,b,\ell)=(137,1,137)$ or $(219,3,73)$, $N=4\ell^2$, $\eta=\chi_{-4}$, and let $f$ be the normalized primitive newform of [R28](R28-alternate-cm-induction-and-fixed-nonzero-katz-value.md). Its representation is the representation of the particular toric test section of [R23](R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md). Let $p\nmid 2\ell$ be inert in $\mathbf Q(i)$. Then $a_p=0$, $\eta(p)=-1$, and the two $U_p$ roots are $\alpha=\pm1$ and $\beta=\eta(p)\alpha=-\alpha$. Fix one root. Write $\Gamma=\Gamma_1(N)\cap\Gamma_0(p)$ and $D_0=\{0\}-\{\infty\}$.

Let $\Phi=\Phi^-_\alpha$ be a weight minus-one overconvergent eigensymbol in Ferrara's minus line for $f_\alpha$. Define $W_0$ by choosing $D\in\mathbf Z$ with $ND\equiv1\bmod p$, putting $B=(ND-1)/p$, and setting
$$
 W_0=\begin{pmatrix}N&B\\Np&ND\end{pmatrix}.
$$
Use the coefficient action with no determinant factor. Define the opposite symbol by the actual operator $\Psi=\Phi|W_0$. Define $\mu=\Phi(D_0)|_{\mathbf Z_p^\times}$ and $\nu=\Psi(D_0)|_{\mathbf Z_p^\times}$. Then $\Psi$ is a nonzero plus eigensymbol for $f_\beta$, independent of the choice of $D$ once $\Phi$ is fixed. On the units there is an equality of bounded measures
$$
 \nu=-\frac{\eta(p)}{N}\,J_*(y^{-1}\mu),
 \qquad J(y)=-\frac1{Ny}.                                      \tag{1}
$$
In particular for any finite order $p$-power character $\rho$ on the units,
$$
 \nu(\rho)=-\frac{\eta(p)}{N}\rho(-N^{-1})\,\mu(y^{-1}\rho^{-1}(y)).
                                                                    \tag{2}
$$
The same normalization gives a functional equation for the entire unit Cauchy transforms. Writing $\mathcal C_\lambda(z)=\int_{\mathbf Z_p^\times}(y-z)^{-1}\,d\lambda(y)$ for $z\in\mathbf C_p\setminus\mathbf Q_p$, one has
$$
 \mathcal C_\nu(z)=\frac{\eta(p)}{Nz}\,
       \mathcal C_\mu\left(-\frac1{Nz}\right),\qquad
 \mathcal C_\nu(i)-\mathcal C_\nu(-i)
       =-\frac{2i\eta(p)}{N}\mathcal C_\mu(i/N).                 \tag{3}
$$

### The tame normalizer, the sign, and both refinements

We use [Ferrara, §§3.1–3.2, Definitions 3.4–3.6 and Remark 4.5](https://mathweb.ucsd.edu/~jferrara/pAdicStarkRankOne.pdf). The right symbol action is $(\Phi|g)(D')=\Phi(gD')|g$, with the usual left fractional action on the cusps. For $g=\left(\begin{smallmatrix}a&b'\\c&d'\end{smallmatrix}\right)$ in $\Sigma_0(p)$ and a locally analytic function $H$ the right distribution action tests against
$$
 (a+cx)^{-1}H\left(\frac{b'+d'x}{a+cx}\right).
$$
Here $\Sigma_0(p)$ requires integral entries at $p$, $p\nmid a$, $p\mid c$ and nonzero determinant. Both $W_0$ and $W_0^{-1}=\left(\begin{smallmatrix}D&-B/N\\-p&1\end{smallmatrix}\right)$ belong to this monoid since $ND-pB=1$.

The matrix normalizes $\Gamma$ and $\Gamma_0(Np)$. At $p$ this follows from membership in the upper Iwahori subgroup and at $q\nmid Np$ from invertibility over $\mathbf Z_q$. At $q\mid N$, write $w_N=\left(\begin{smallmatrix}0&-1\\N&0\end{smallmatrix}\right)$. Then $w_N^{-1}W_0=\left(\begin{smallmatrix}p&D\\-N&-B\end{smallmatrix}\right)$ has determinant one and lower-left entry divisible by $N$. The group with lower-left zero and both diagonal entries one modulo the local $N$-part is normal in the group with lower-left zero modulo that part. Conjugation by $w_N$ interchanges the diagonal entries of a determinant-one matrix and preserves both groups. Thus conjugating $\Gamma_0(Np)$ by $W_0$ inverts its diamond class modulo $N$. On the $\Gamma$-invariants of character $\eta$, the action of $\gamma\in\Gamma_0(Np)$ is $\eta(d_\gamma)$ (either inverse diamond convention gives the same quadratic scalar). In particular $\Psi$ retains character $\eta^{-1}=\eta$. Changing $D$ or $B$ without changing $ND-pB=1$ gives $W'_0 W_0^{-1}\in\Gamma$. Indeed its bottom-left entry is $Np(D-D')$, and its diagonal entries are $ND-pB'$ and $ND'-pB$, both $1\bmod N$.

For $\iota=\operatorname{diag}(1,-1)$, the determinant-one matrix
$$
 W_0\iota W_0^{-1}\iota^{-1}
  =\begin{pmatrix}ND+pB&2B\\2NpD&ND+pB\end{pmatrix}
$$
lies in $\Gamma_0(Np)$ and has right lower entry $-1\bmod N$. Hence $\Phi|W_0\iota=\eta(-1)\Phi|\iota W_0=\Psi$.

For a prime $q\nmid N$ put $\delta_q=\operatorname{diag}(1,q)$. We may choose $D$ with $pq\mid ND-1$, including $p^2\mid ND-1$ at $q=p$. Thus $q\mid B$, without changing the operator. The matrix
$$
 H_q=W_0\delta_q W_0^{-1}\delta_q^{-1}
 =\begin{pmatrix}
 ND-pqB&(q-1)B/q\\
 NpD(1-q)&ND-pB/q
 \end{pmatrix}
$$
belongs to $\Gamma_0(Np)$ and has lower right entry $q^{-1}\bmod N$. Conjugating the $\Gamma$ double coset of $\delta_q$ by $W_0$ gives $H_q$ times the same double coset since $H_q$ normalizes $\Gamma$. Hence its eigenvalue on $\Psi$ is $\eta(q)$ times the eigenvalue on $\Phi$. For $q\ne p$ this equals $a_q$ because our form is induced from $\mathbf Q(i)$ and has the self-twist $\eta$. For $q=p$ it equals $\beta$. These operators, together with the diamonds, are precisely Ferrara's Hecke algebra in §3.1. Invertibility gives $\Psi\ne0$. Thus this explicit choice fixes the relative normalization between the two signs on opposite refinements. There is still the common scaling of the initially chosen $\Phi$.

### Computation on every unit residue disk

For a unit representative $a\bmod p^r$ with $r\ge1$ write $D_{a,r}=\{a/p^r\}-\{\infty\}$. For any $U_p$ eigensymbol $\Xi$ with eigenvalue $\gamma\ne0$ and any locally analytic $H$ on $a+p^r\mathbf Z_p$, iteration of $U_p$ gives
$$
 \Xi(D_0)(1_{a+p^r\mathbf Z_p}H)
     =\gamma^{-r}\Xi(D_{a,r})(H(a+p^rx)).                       \tag{4}
$$
Indeed the cosets of the iterate are represented by $\left(\begin{smallmatrix}1&j\\0&p^r\end{smallmatrix}\right)$ for $j\bmod p^r$ and each contributes the corresponding test $H(j+p^rx)$ on its disk. Translating $j$ by $p^r$ has the same effect on the two sides by $\Gamma$-equivariance, so any integer representative is allowed. Both $\mu,\nu$ are bounded by ordinarity; a direct boundedness proof in these conventions is in R30. For clarity, take finitely many integral Manin generators of the cusp divisors as a $\mathbf Z[\Gamma]$-module. The restrictions of their symbol values to the Tate algebra on the unit disk are continuous, and the $\Gamma$ coefficient action is contractive on that algebra. Thus those restrictions have a common bound for every divisor, using integral sums of translates. Equation (4), with $|\gamma|_p=1$, bounds every disk mass; approximating a locally analytic $H$ by its disk-wise constants using the same estimate on the small-disk Taylor remainders proves agreement with the resulting bounded measure.

Choose $A\in\mathbf Z$ with $NAa\equiv-1\bmod p^r$, set $B_a=-(1+NAa)/p^r$, and use the determinant-$N$ matrix
$$
 W(a,r)=\begin{pmatrix}NA&B_a\\Np^r&-Na\end{pmatrix}.
$$
Its upper left is a $p$-unit. It sends $a/p^r$ to $\infty$ and $\infty$ to $A/p^r$, and hence sends $D_{a,r}$ to $-D_{A,r}$. Furthermore $W(a,r)W_0^{-1}$ is integral of determinant one, with lower left $Np^rD+Nap$ divisible by $Np$ and lower right $-p^r B-Na\equiv p^{r-1}\bmod N$. Consequently
$$
 \Phi|W(a,r)=\eta(p)^{r-1}\Psi.
$$
The constant test $1$ transforms under $W(a,r)$ to $1/[N(A+p^rx)]$. Substituting this divisor and test in (4) twice gives
$$
 \begin{aligned}
 \nu(1_{a+p^r\mathbf Z_p})
  &= -\frac{\beta^{-r}\eta(p)^{1-r}}{N}
       \Phi(D_{A,r})((A+p^rx)^{-1})\\
  &= -\frac{\beta^{-r}\eta(p)^{1-r}\alpha^r}{N}
       \mu(1_{A+p^r\mathbf Z_p} y^{-1})\\
  &= -\frac{\eta(p)}{N}\mu(1_{A+p^r\mathbf Z_p}y^{-1}).
 \end{aligned}
$$
The inverse image of $a+p^r\mathbf Z_p$ under $J$ is $A+p^r\mathbf Z_p$. Boundedness and equality on every residue disk prove (1). Formula (2) follows by testing on $\rho$. Substituting $H(x)=(x-z)^{-1}$ into (1) gives the first identity in (3). As $D_0$ is fixed by $\iota$, $\mu$ is odd and $\nu$ is even. In particular $\mathcal C_\mu(-z)=\mathcal C_\mu(z)$ and $\mathcal C_\nu(-z)=-\mathcal C_\nu(z)$. This proves the remaining identity.

### The trivial Teichmüller component and the original finite vector

At $p$ also satisfying $(\ell/p)=-1$, the same newform has the ordinary split-imaginary CM realization over $J_\ell=\mathbf Q(\sqrt{-\ell})$ of R28. Equation (2) identifies the full trivial Teichmüller component of the plus unit measure with the $y^{-1}$-shifted component of Ferrara's minus measure under inversion. For $p$-power-order characters $\rho,\sigma$ with nonzero reference moment,
$$
 \frac{\nu(\rho)}{\nu(\sigma)}
   =(\rho/\sigma)(-N^{-1})
      \frac{\mu(y^{-1}\rho^{-1})}{\mu(y^{-1}\sigma^{-1})}.
$$
For the nontrivial characters and choices in [Ferrara, Definition 4.4 and Theorem 5.13](https://mathweb.ucsd.edu/~jferrara/pAdicStarkRankOne.pdf), the last ratio is the ratio expressed in projected $p$-adic Stark logarithms. This uses the same choice of $\Phi$ in both signs and no division by a new relative period. With the probability-average projector $e_0$ on $\mu_{p-1}$ and $h_z(x)=(x-z)^{-1}$, the corresponding projected plus difference is
$$
 \nu(e_0(h_i-h_{-i}))=
  -\frac{2i\eta(p)}N
     \int_{\mathbf Z_p^\times}
       \frac{y^{-1}}{1+N^{-(p-1)}y^{-(p-1)}}\,d\mu(y).          \tag{5}
$$
Indeed $e_0(h_i-h_{-i})(x)=2i/(1+x^{p-1})$ since $p\equiv3\bmod4$. The extra factor on the right of (5) is a continuous function of the principal-unit component only. Finite Fourier inversion on the principal-unit quotients and boundedness recover its integral divided by any nonzero reference moment from those ratios (including the missing trivial moment by the finite Fourier sum argument in R30). Individual nonzero character moments do not ensure that the integral of this one function is nonzero.

Here the tame level in (1) is the primitive newvector level. The source is related to the original test vector by the explicit finite projection in [R30](R30-original-theta-real-structure-and-fixed-stark-cusp-period.md), at the same $\pi$ and before $p$-refinement. Namely, for R30's nonzero tame translate and retained cosets, with $F^{\rm T}=F_\theta^{\rm per}/(2\pi i)$, one has
$$
 f=(M_0 A_h)^{-1}\sum_j s_j F^{\rm T}|_1g_j.
$$
Adelically this is a translate followed by the $K_1(N)$ Haar projection and first-coefficient normalization. The finite operator, in its adelic realization supported at the exceptional tame places, commutes with the two $p$-stabilization operators on the automorphic tensor product. Thus the expression specifies how to obtain the primitive form used to define the two actual eigensymbol lines from the given section. At weight one Ferrara's symbols are defined through the eigenpacket, not by the classical weight-two integration of a holomorphic section; no identification of a particular symbol at full tame level with the original deformation-disk integral is made here. Formula (1) is an identity on $\mathbf Z_p^\times$ and (3) uses that restriction on both sides. The supersingular lift-to-quotient endpoints in [R27](R27-inert-signed-central-slope-and-actual-cauchy-period.md) still require a comparison; these formulas do not give their divided period or its nonvanishing at infinitely many primes.

### Exact comparison with arbitrary prime-to-level Dirichlet twists

This comparison also transports tame twisted moments, with each Gauss normalization recorded by the choice below. Let $(m,Np)=1$, let $\chi$ be any Dirichlet character modulo $m$, $L=Nm^2$, $n(t)=\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)$, and define the unnormalized operator
$$
 \operatorname{Tw}_\chi\Xi
    =\sum_{a\bmod m}^{\times}\chi(a)\,\Xi|n(a/m).
$$
Write $\mu_\chi=(\operatorname{Tw}_\chi\Phi)(D_0)|_{\mathbf Z_p^\times}$ and $\nu_\chi=(\operatorname{Tw}_\chi\Psi)(D_0)|_{\mathbf Z_p^\times}$. Then for every continuous $H$ on the units one has
$$
 \boxed{\displaystyle
 \nu_{\chi^{-1}}(H)=
   -\frac{\eta(p)\chi(-N)}{Nm\eta(m)}\,
      \mu_\chi\left(y^{-1}H\left(-\frac1{Nm^2y}\right)\right).}     \tag{6}
$$
In particular $\nu_{\chi^{-1}}(1)\ne0$ if and only if $\mu_\chi(y^{-1})\ne0$. All quantities in this equivalence refer to the same initial choice of $\Phi$; the unnormalized factors are nonzero constants.

To see the changed character, take $\gamma=\left(\begin{smallmatrix}a_0&b_0\\c_0&d_0\end{smallmatrix}\right)\in\Gamma_0(Lp)$. The matrix $n(a/m)\gamma n(-a'/m)$ belongs to $\Gamma_0(Np)$ for $a'\equiv a d_0^2\bmod m$. Its lower right entry is congruent to $d_0\bmod N$ since $L\mid c_0$. This gives the nebentypus $\varepsilon=\eta\chi^{-2}$ for $\operatorname{Tw}_\chi\Phi$ as a $\Gamma_1(L)\cap\Gamma_0(p)$ symbol. The sign is multiplied by $\chi(-1)$ since $n(t)\iota=\iota n(-t)$. For $\delta_j=\left(\begin{smallmatrix}1&j\\0&p\end{smallmatrix}\right)$ one has $n(a/m)\delta_j=\delta_j n(pa/m)$. First sum over $j$ and use the $U_p$ eigenvalue, then reduce $pa\bmod m$ using invariance under integral upper translations. Thus the new root is $\alpha'=\alpha\chi(p)^{-1}$. The unit disk argument applies to this ordinary twist including if it is zero.

To fix the full relative scalar, let $W_L=\left(\begin{smallmatrix}L&C\\Lp&LE\end{smallmatrix}\right)$ with $LE-pC=1$. For $a\in(\mathbf Z/m)^\times$, take $b\equiv-(Nap^2)^{-1}\bmod m$ and put
$$
 \gamma=m^{-1}n(a/m)W_L\big(W_0n(b/m)\big)^{-1}.
$$
Its entries are
$$
 \begin{pmatrix}
 N(m+ap)D+Npb+p(Napb-C)/m-NapE&
 -(m+ap)B-Nb+(C-Napb)/m+NaE\\
 Nmp(D-E)+Np^2 b&
 -mpB-Npb+NmE
 \end{pmatrix}.
$$
As $C\equiv-p^{-1}\bmod m$, all entries are integral. This determinant-one matrix belongs to $\Gamma_0(Np)$ and its lower right entry is $m\bmod N$. The central matrix $mI$ acts trivially on divisors and by $m^{-1}$ on weight minus-one coefficients. Thus
$$
 (\operatorname{Tw}_\chi\Phi)|W_L
   =\frac{\eta(m)}m\,\chi(-N^{-1}p^{-2})
        \operatorname{Tw}_{\chi^{-1}}\Psi.                         \tag{7}
$$
All character arguments denoting fractions are units modulo $m$. For a general nebentypus $\varepsilon$ with convention $\Xi|\gamma=\varepsilon(d_\gamma)\Xi$ on $\Gamma_0(Lp)$, the $H_p$ computation in the proof gives the transformed root $\beta'=\varepsilon(p)^{-1}\alpha'$. The same $W(a,r)$ at level $L$ has correcting diamond $p^{r-1}$, hence the unit-measure constant is $-(\beta')^{-r}\varepsilon(p)^{1-r}(\alpha')^r/L=-\varepsilon(p)/L$. Applying this disk calculation to (7), using $\varepsilon(p)=\eta(p)\chi(p)^{-2}$ and $L=Nm^2$, proves (6). If twist operators normalized by primitive Gauss sums are used, divide separately by the chosen nonzero sums on the two sides; no such divisions occur in (6).

For clarity on passage between full mass and unit mass, applying (4) with the disk $p\mathbf Z_p$ and test $1$ gives the same formula even though its index $a=0$ is a nonunit: $D_{0,1}=D_0$. Thus, writing $\widetilde\nu_{\chi^{-1}}=(\operatorname{Tw}_{\chi^{-1}}\Psi)(D_0)$ on all of $\mathbf Z_p$,
$$
 \nu_{\chi^{-1}}(1)
   =\left(1-\frac1{\beta\chi(p)}\right)
       \widetilde\nu_{\chi^{-1}}(1).                               \tag{8}
$$
For example this Euler factor is nonzero when $\beta=-1$ and $\chi(p)$ has odd order. Formula (8) only evaluates the omitted disk's constant mass. The inversion of (6) is on the units.

### An auxiliary quadratic twist does not kill the ordinary symbol

Here $r\nmid Np$ is an odd prime inert in $\mathbf Q(i)$, so $T_r$ is zero on the original eigensymbol. Write $\kappa=(\cdot/r)$, $n(t)=\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)$ and use the unnormalized twist of (6). For either sign and refinement of any such tame-level eigensymbol $v\ne0$ one has
$$
 \operatorname{Tw}_\kappa^2v
   =\kappa(-1)r\,D_r v,\qquad
 D_r v=v-\frac1r\sum_{a\bmod r}v|n(a/r),\qquad
 e_r D_r v=(1-r^{-2})v.                                          \tag{9}
$$
In the last formula $e_r$ is the probability trace from a common raised $r$-level back to the original unramified $r$-level. In particular both the once and twice twisted symbols are nonzero in characteristic zero. If $r\equiv3\bmod4$ and $r\equiv1\bmod p$ for $p\equiv3\bmod4$, then $\kappa(-1)=\kappa(p)=-1$ by quadratic reciprocity. The twist exchanges both signs and roots. Infinitely many choices of $r$ are available by Dirichlet's theorem, excluding the finitely many primes of the original level.

For the first equality of (9), $n(t)n(t')=n(t+t')$ and $n(1)$ fixes the original symbol. The convolution coefficient at $t=0\bmod r$ equals $\kappa(-1)(r-1)$; at $t\ne0$ it equals $-\kappa(-1)$. For the latter identity, changing variables $a=tx$ gives $\sum_x\kappa(x(1-x))$, independent of $t$. Its value also follows since the sum of all convolution coefficients is $(\sum_a\kappa(a))^2=0$. This proves the displayed double twist, without choosing a square root in a Gauss sum.

Here is the trace computation with all constants. In the unramified $r$-spherical Hecke algebra put $K=\operatorname{GL}_2(\mathbf Z_r)$, $Z=rI$, and let $P_2$ be the probability $K$-double-coset average for $\operatorname{diag}(r,r^{-1})$. Put $A$ equal to the sum of the $r+1$ right translates taking the standard lattice to its adjacent index-$r$ lattices (equivalently use the corresponding left representatives for the right action). A two-step path either returns to the initial homothety class, in $r+1$ ways, or ends at one of the $r(r+1)$ vertices at distance two, once each. Indeed chains of two lattices of index $r$ end either at $r\mathbf Z_r^2$ or at a sublattice with cyclic quotient of order $r^2$; such a cyclic quotient has a unique intermediate index-$r$ lattice. Dividing the endpoint lattices by the central $Z$ gives elementary divisors $(1,1)$ or $(r^{-1},r)$, respectively. Thus, on $K$-fixed vectors,
$$
 A^2=(r+1)Z\,(1+rP_2).
$$
The normalization of the prime-to-level $T_r$ represented by $\operatorname{diag}(1,r)$ differs from this unnormalized adjacency by at most an invertible scalar or invertible central/diamond convention. In particular $Av=0$ when $T_rv=0$. The central translate $Z$ is invertible, so $P_2v=-v/r$. For $a\not\equiv0\bmod r$, $n(a/r)$ has determinant one and elementary divisors $(r^{-1},r)$. Away from $r$, the integral unipotent $n(a/r)$ at a prime dividing $Np$ has diagonal $(1,1)$ and lies in the defining open level. At $p$ its simultaneous coefficient-and-divisor action is the level action. Consequently the original-level trace of this rational correspondence is precisely the $r$-spherical probability average $P_2$ applied to $v$; for $a=0$ it is the identity. One may compute the trace adelically, or as the normalized finite trace over $\Gamma\cap n(-a/r)\Gamma n(a/r)$. Both computations average the same distance-two orbit: reduction of $\Gamma$ at $r^2$ contains $\operatorname{SL}_2(\mathbf Z/r^2)$ by the Chinese remainder theorem and elementary generation of $\operatorname{SL}_2(\mathbf Z/r^2)$. That group is transitive on the primitive lines for the cyclic index-$r^2$ quotients. This verifies the normalization also for a connected classical modular symbol at the original $\Gamma_1(N)\cap\Gamma_0(p)$ level. Hence
$$
 e_r D_r v=v-\frac1r(v+(r-1)P_2v)
           =(1-r^{-2})v.
$$
The sign and $U_p$ statements follow from $n(a/r)\iota=\iota n(-a/r)$ and $n(a/r)\delta_j=\delta_j n(pa/r)$ as in the proof of (6). Here the nonzero factor in (9) is asserted in characteristic zero; if $r\equiv1\bmod p$ the trace scalar itself is divisible by $p$.
