# An unrestricted complementary part for the total remaining Cartan depth, and growing pure-primary norm shells

**状态：已证明。** 这是带原导子和指定 Frobenius 类条件的结论，单个大异常素数尚未在一般情形下排除。

Fix $0<\epsilon<1/2$. Let $p>37$ be sufficiently large, $K$ an imaginary quadratic field inert at $p$, $D=|\operatorname{disc}K|$, and $c\ge1$ a seed prime to $p$. Take $t=2$ for an original full-Cartan-inertia quartic own prime, $t=3$ for either full-Cartan-inertia cubic orientation. Write

$$
             n=p+1=b t^v,\quad (b,t)=1,\qquad
             t^v>2t,\qquad m=\gcd(n,2tb).

$$
Thus $8\mid n,\ m=4b$ for the quartic case, or $9\mid n,\ m=3b$ for the cubic case. $K$ need have neither a separating discriminant prime nor an opposite-inertia prime. In particular it can be Gaussian for $t=2$, or Eisenstein for $t=3$.

There is one positive-density split Frobenius class, chosen from the coarse prime-level residual Hecke systems and seed, with the following implications. The inputs are actual non-CM curves with original full nonsplit-normalizer image, the indicated full own inertia and quadratic quotient $K$, and true matching external ring conductor

$$
                            a=c\prod_{q\in U}q

$$
for **any finite subset** $U$ of the class away from $6pDc$. Sizes and number of added primes and the opposite-type conductor are unrestricted.

1. Suppose $\sqrt D\,c\le p^{1-\epsilon}$. For **every** complementary part $b$, the full rational height satisfies $h(j(E))\ll_\epsilon p^{2-\epsilon/4}\log^2p$. More precisely, for $R$ as specified below the estimate is

$$
              h(j(E))\ll (p^2/R+pR)\log^2 p .

$$
The reduced denominator also divides $\mathcal N^p$ for the explicit positive integer in (5). For the same original curve let $h_r$ denote the full attained Cartan depth at an exceptional prime $r$. Then

$$
                            \sum_{r\ge p}h_r=1 .

$$
In particular this original $p$ has exact depth one and is the largest exceptional prime of the curve, independently of the other own types or Cartan fields. This applies to integral and nonintegral invariants.
2. There is an absolute constant $C$ such that if

$$
                       C m^2\varphi(m)^2\log(2m)<\log p,                 \tag{1}

$$
the weaker seed bound $\sqrt D\,c\le p^{1-\epsilon}$ forces integrality, and $D^{3/2}c\le p^{1-\epsilon}$ excludes the curve outright. This permits an unbounded complementary part, for example $m\le c_1(\log p/\log\log p)^{1/4}$ with sufficiently small absolute $c_1$. No assertion on infinitude of primes of a particular prime-power shape is required.
3. If $j$ is integral and $D^{3/2}c\le p^{1-\epsilon}$, full exclusion holds for **every** complementary part $b$. Thus the growing norm-shell condition (1) in the stronger seed range is needed only to treat a genuinely nonintegral invariant.

Under the stronger seed bound choose the class once using the larger set of probe columns. With a general seed use the smaller set below. The same chosen class works for every conclusion whose hypotheses hold. No exceptional-point list or size pruning of the new primes is used.

## The actual character and common Frobenius class

Let $\xi$ be a faithful character on the projective nonsplit Cartan $C_p$ of order $n$, $\lambda:G_K\to C_p$ the original rotation and $B$ the actual own unit exponent, prime to $n$, with $B-1$ of additive order $t\bmod n$. Take $s=b(1+tj)\bmod n$, $\phi_s=\xi^s,\theta_s=\phi_s^B$. These characters have exact order $t^v>2t$. They preserve all external matching inertia and kill the opposite inertia. The quotient $\eta=\theta_s/\phi_s$ is independent of $s$ and nontrivial of order $t$; in particular $\phi_s^{\pm1}$ occur in the actual finite cuspidal $R_{\theta_s}$. Indeed equality $\theta_s=\phi_s^{-1}$ would give order at most $2t$, and equality $\theta_s=\phi_s$ would give $\eta=1$. The original ring class character $\Omega_s=(\phi_s\lambda)^{-1}$ has the stated external conductor and trivial prime-to-$t$ part. Its coefficient reduction at $t$ is the *same* coarse vector $F_{1,a}$ for the entire family. Inverting all the characters gives the same rank and dual rank-zero tests. The weight and inverse-weight pairs are on the same rational orbit.

Use the common coarse commutator subgroup at $p$ in the [pure-primary theorem](R2119-pure-primary-characters-and-a-wild-discriminant-reflection-at-the-original-full-inertia-level.md). In the [residue-minor theorem](R2119-clean-residual-hecke-columns-at-larger-initial-conductors-and-arbitrary-final-conductors.md) take $R=\lfloor p^{\epsilon/4}\rfloor$ under the weaker bound, and $R=\lfloor p^{\epsilon/4}\sqrt D\rfloor$ under the stronger bound. There are $k\gg R/\log p$ independent unit-minor probe columns of $F_{1,c}$ in residue characteristic $t$. In a basis of the coarse generalized residual blocks some $g$ in this subgroup has $\operatorname{tr}\rho(g)\ne2$ on blocks retaining at least $(k-1)/5$ independent pivot rows. The Frobenius class of $g$ gives primes split in $K$, $1\bmod pt$. At each one $F_{1,aq}=(T_q-2)F_{1,a}$, with $T_q-2$ invertible on every retained block. Thus after every finite product the characteristic-zero toric sum of every physical label is supported on $\gg R/\log p$ distinct true Hecke systems with nonzero actual central value. Their exact rational rank-zero quotients on the full twist follow from the [full-inertia theorem](R2119-a-rank-zero-quotient-on-the-full-cartan-inertia-twist-using-only-the-matching-additive-primes.md), with their coefficient conjugates and canceling determinant twists. This part uses no upper bound on $b$. The boundedness assumption on $b$ in the earlier pure-primary theorem entered its fixed-support finite-place argument only.

## One non-absent primitive type controls every denominator and the full height

Fix one of the preceding physical pairs $(\theta,\phi)$ and put $e=t^v$. For a fixed nonsplit $C_p\subset\mathrm{PGL}_2(\mathbb F_p)$, a maximal unipotent $U=(u_x)$, and $\psi(x)=\zeta_p^x$, set

$$
        e_\phi=\frac1n\sum_{z\in C_p}\phi(z)^{-1}\rho(z),\qquad
        P_A=\frac1p\sum_{x\in\mathbb F_p}\psi(-Ax)\rho(u_x)
                        \quad(A\ne0)

$$
in $R_\theta$. The $A$-th diagonal entry of the actual first-coefficient row is

$$
               L_{\theta,\phi,A}=\operatorname{tr}_{R_\theta}(P_A e_\phi).
                                                                        \tag{2}

$$
This is (181.11) with its input index equal to $A$, not a change of the prescribed first frequency. Multiplying by $pn$ makes it an algebraic integer by the character formula. The character values of $R_\theta$ on regular elliptic elements are $-\theta(z)-\theta(z)^{-1}$, on nonidentity unipotents $-1$, on regular split elements zero, and at identity $p-1$. Thus (2) belongs to $\mathbb Q(\zeta_p,\zeta_e)$. Both projectors are orthogonal over $\mathbb C$, so $0\le L_{\theta,\phi,A}\le1$. Since $R_\theta$ restricts on $U$ to the nontrivial characters each once, summing over $A\ne0$ gives $\operatorname{tr}(e_\phi)=1$. The automorphisms on $\zeta_p$ that fix $\zeta_e$ transitively permute the $A$'s. Consequently (2) is strictly positive for **each** $A$ and every simultaneously conjugate pair. The same statements hold for the diagonal rows at every actual marked cusp. Indeed the Cartan acts transitively on rational projective lines, so it takes the unipotent subgroup fixed by the cusp to the fixed $U$. A change of its generator only changes $A$, and a change by the normalizer can invert the two labels simultaneously. Nonzero $A$'s and all such pairs are all included.

At one fixed additive embedding trace the angle coefficients only. Put

$$
  H_A=pn\sum_{u\in(\mathbb Z/e)^\times}L_{\theta^u,\phi^u,A}
                       \in\mathbb Z[\zeta_p],\qquad
  \mathcal N=\left|N_{\mathbb Q(\zeta_p)/\mathbb Q}H_1\right|.
                                                                        \tag{5}

$$
Then $H_A>0,\ H_A\le pn\varphi(e)\le p n^2$, the $H_A$'s are the $\zeta_p$-conjugates, and

$$
      1\le \mathcal N\le (p n^2)^{p-1},\qquad
                       H_A\ge (p n^2)^{-(p-2)}.                       \tag{6}

$$
All conjugate physical characters here have genuine rank-zero projections. They are obtained either from the same toric argument with all pure primitive characters or from the simultaneous coefficient conjugates of the given quotient. At $t=3$ powers $u=-1\bmod3$ invert a physical pair from the initial family; conjugation of the reduced module is still trivial and conjugation of the actual period and the sign pair is allowed. At each actual complex cusp, (6) thus supplies a *particular* supplied pair with diagonal row at least $\exp(-C_2 p\log p)$, and with the same $\gg R/\log p$ distinct systems. Varying coefficient labels here does not vary that cusp's frequency.

Write $j(E)=a_J/b_J$ in lowest terms, $b_J>0$. At a genuine pole $\ell$ the width-$p$ local parameter has normalized valuation $d_\ell=v_\ell(b_J)/p\ge1$. The original Tate criterion gives $\ell>p+1,\ \ell\nmid p(p^2-1)$, and divisibility of the valuation by $p$. The image of $P-c_\ell$ in each actual finite quotient is torsion by its rational rank zero and the Manin–Drinfeld cusp difference. Its formal logarithm is zero in the residue disc after untwisting, with the same constant at $c_\ell$. Equivalently take an integral multiple of the quotient map, kill the torsion, and divide the resulting equality of logarithms in characteristic zero. This does not require torsion injectivity after unbounded ramification. The explicit pullback differentials of [R181 (181.7–11)](R181-all-cuspidal-orders-integral-rows-and-the-order-four-cm-boundary.md) are integral at $\ell$, including the projected diagonal form in (2); their leading coefficients are those displayed in (2) up to the same choice of parameter unit. No division by a Hecke idempotent at $\ell$ occurs. If the pullback is $(a_1+a_2x+\cdots)dx$, the identity $\sum a_jx^j/j=0$ gives $v_\ell(a_1)\ge d_\ell$, since $(j-2)d_\ell\ge v_\ell(j)$ for $j\ge2$. This comparison is at the same cusp for every $u$. Consequently $v_\ell(H_A)\ge d_\ell$ at the actual embedding for its prescribed $A$, and all other conjugates are integral. Taking the ordinary norm in (5), which is the same for every $A$, gives $v_\ell(\mathcal N)\ge d_\ell$; in particular

$$
                b_J\mid \mathcal N^p,\qquad \log b_J\ll p^2\log p.    \tag{7}

$$
Here an extension of a normalized valuation does not change these inequalities, and its contribution to the ordinary norm is weighted by the positive local degree.

## Simultaneous Fourier frequencies at the finite and archimedean places

We give the stronger height bound from the rank of the surviving probe columns; the physical family may have small cardinality. Put $E_0=\mathbb Q(\zeta_e)$, $F_0=E_0^+$, and $d_0=[E_0:\mathbb Q]$. For one chosen primitive angle pair let $\mathcal G$ be all normalized cuspidal eigenforms in that type with nonzero projection of its actual toric vector. Its cardinality is $O(p)$ by the full-level cochain multiplicity estimate. It is stable under Galois fixing $F_0$: conjugation interchanges the two angles and reverses the weighted class sum, while the good Hecke eigenspaces are real. In more detail the algebraic permutation-module projector onto an eigenpacket is defined by its Hecke eigenvalues, and these are real for trivial central character, so vanishing is the same for the inverse weighted sum. Other embeddings give the simultaneous conjugate sets $\mathcal G_u$. The preceding residue-minor argument yields rank $\ge k_1\gg R/\log p$ for the rows of the ordinary normalized coefficients $(a_j(f))_{f\in\mathcal G}$, $1\le j\le R$. Indeed the independent translated columns use degree-one spherical operators $T_r-\beta_r$ with $r<R$; on each packet these act by $a_r(f)-\beta_r a_1(f)$, with $a_1(f)=1$. All coefficients are real algebraic integers. Taking $R<p^{1/2}$, as holds in the two seed applications, every displayed index is prime to the level $p$.

We recall the scalar factor for the full Fourier *series* of each finite translate, rather than multiplying the diagonal coefficient (2) by all subsequent Hecke eigenvalues. In the finite cuspidal $R_\theta$, let $e_s$ be the projection to the full split Cartan's trivial line and $e_\phi$ the projection to the given nonsplit Cartan line. Both have rank one. The split Cartan acts transitively on the nontrivial $U$-weights, whence $\operatorname{tr}(e_sP_j)=1/(p-1)$. Choose one finite group element $k_0$ with $e_\phi[k_0]e_s\ne0$, by irreducibility. In the split-invariant finite vector for the normalized modular differential, project by $e_\phi[k_0]$. Its $j$-th Fourier coefficient at our marked cusp, for $1\le j<p$, is

$$
                   u_j S_{u,A j}\, a_j(f),                              \tag{8}

$$
after a common integral normalization by a polynomially bounded integer supported on $p(p^2-1)$. Here $u_j$ is a root of unity or fixed normalization unit independent of $f$, of absolute value one with this clearing convention. One can use
$S_j=(p-1)\operatorname{tr}(e_sP_j e_\phi[k_0]e_s)$ times the fixed clearing integer. Indeed the $j$-th coefficient functional is $U$-equivariant of the frequency $Aj$, hence factors through its one-dimensional slot. On the reference vector it gives $a_j(f)$ by (181.7), and its split-invariant normalization gives the factor $p-1$. Ordinarily conjugating the Borel frame to put the Cartan at the chosen cusp rescales the frequency by a common $A$ and multiplies its coefficient by a root of unity. This is the argument and precise scalar of [R2077 §2, formula (4)](R2077-the-visible-cuspidal-lines-of-the-full-original-three-primary-rotation.md); here there is no auxiliary two- or three-level marking or oldform contribution. All orders of the expansion have coefficients integral at every true pole, by R181. All complex norms of the individual normalized projected forms are bounded by a fixed power of $p$. Each $S_j$ is nonzero: all relevant pairings between the $P_j$-line and the $e_\phi$-line are nonzero by (2), and those with the $e_s$-line and the chosen $k_0$ are nonzero by construction. The $S_{u,A j}$'s are the conjugates of one nonzero integer $S\in\mathcal O_{E_0(\zeta_p)}$ obtained by raising $\zeta_e$ to power $u$ and $\zeta_p$ to power $Aj$. All archimedean conjugates have absolute value at most $p^{C_7}$, by the finite group sums. All angle embeddings are independent of the additive embeddings because $e\mid p+1$.

For the full good set choose in increasing order the first $k_1$ row indices $n_1<\cdots<n_{k_1}\le R$ at which the rank increases (truncate if necessary). They are the same under all field embeddings. Write $a_i=(a_{n_i}(f))_{f\in\mathcal G}$ and $\Delta_j=\det((a_i\cdot a_l)_{i,l\le j})$. The Gram matrices are positive definite over the reals at **every** embedding and $\Delta_j\in\mathcal O_{F_0}$, by the stability of the set and the symmetric sums. Moreover $\Delta_j\le\exp(C_8 j\log p)$ in every embedding, by Hadamard's inequality, $|\mathcal G|\ll p$, and the usual good Hecke coefficient bounds at $n_i<p$. For every $j$ the vector with integral entries

$$
 d_j=\Delta_{j-1}a_j-
       \sum_{i,l<j}(a_j\cdot a_i)
           \operatorname{adj}((a_h\cdot a_{h'})_{h,h'<j})_{il}\,a_l,
 \qquad \Delta_0=1 ,

$$
annihilates all rows of smaller Fourier index and has dot product $\Delta_j$ with $a_j$, by the determinant formula. Earlier rows are in the span of the earlier rank-increasing rows. The first projected coefficient of the combination with coefficients $d_j(f)$ is therefore at $n_j$, with value $u_{n_j}\Delta_j S_{1,A n_j}$, and similarly at every embedding $u$.

All these combinations have zero formal integral at the original pole, since each normalized differential came from a genuine finite slot at the given true marking. The tail is integral at $\ell$ before termwise integration. As $n_j\le R<p<\ell-1$, the term of order $n_j+1$ has unit integration denominator, and for $n>n_j+1$ one has $n-n_j-1\ge v_\ell(n)$: if $n$ is a multiple of $\ell$ use $n_j< p\le\ell-2$ and $v_\ell(n)\le n/\ell$. Since $v_\ell(x)=d_\ell\ge1$, it follows that

$$
                       v_\ell(\Delta_{j,u}S_{u,A_\ell n_j})\ge d_\ell .

$$
For a fixed $\ell$ its $A_\ell$ is common to all $u,j$ in the single normalized frame. The $d_0k_1$ embedding pairs $(u,A_\ell n_j)$ are distinct. Sum these inequalities for every $\ell\mid b_J$ with weights $\log\ell$. For the $S$ costs the ordinary nonzero integer norm gives an upper bound $C_7d_0(p-1)\log p$, even if different embeddings induce the same prime. Each $\Delta_j$ uses all angle embeddings once and contributes at most $C_8d_0 j\log p$, with no factor $p-1$, because it lies in the angle field alone. Consequently

$$
                    \log b_J\ll (p^2/k_1+p k_1)\log p.                 \tag{9}

$$

Here is the archimedean argument for the same original cusp. Suppose $L_\infty=\log^+|j(E)|$ exceeds $C_9(p^2/k_1+pR)\log p$, with a sufficiently large absolute $C_9$. Its width-$p$ parameter then has $-\log|x|\gg L_\infty/p$; outside the cusp disc $L_\infty$ is bounded. For any conjugation-stable subset of $s>k_1/3$ good systems in the fixed type, form the short integral Hecke/deck correspondence supported there and on its simultaneous conjugates, compress to components, and apply the two integral reflection-prime torsion annihilators as in [the finite-product theorem §5](R2119-excluding-arbitrarily-many-split-conductor-primes-from-one-frobenius-class-at-every-full-inertia-level.md). The log norm is $O((p/s)\log p+\log p)$. The reflection primes are polynomially bounded since $D\le p^2$, and the annihilator works for nonintegral rational $j$ as well. Its effect on $[P-c_\infty]$ is zero. Its integral period on the true short path is below the polynomial period lower bound and hence zero. On the nonempty surviving eigenpackets and their simultaneous conjugates this says the actual cusp integrals of the projected differentials in (8) vanish. Component compression preserves the relevant determinant twists; on conjugating back to the selected type it detects at least one full coefficient orbit as proved in that §5. Here one deletes the whole detected orbit: the squared-eigenvalue component compression is invariant under determinant twists, and its integral endomorphism is rational. Thus its nonvanishing support is stable both under twisting and simultaneous coefficient conjugation. If a quadratic determinant ambiguity takes a slot back into the same rational family, it sends both labels to their quadratic translates ($B$ is odd), with the same tensor, as in §5 of that theorem. One uses all those translates before taking the intersection with the chosen type. The vanishing of the conjugate integrals follows from the action on this support of the very same zero period, not from applying a field automorphism to an analytic equality. Remove all these detected systems and repeat while more than $k_1/3$ systems remain. This is an argument on finite sets of systems, not an assumption that one short correspondence acts on every good system. In the detected sets $\mathcal H_u\subseteq\mathcal G_u$ the rank of coefficient rows up to $R$ is now at least $2k_1/3$, since at most $k_1/3$ coordinates were lost in the initial type and in each simultaneous conjugate. The sets remain conjugate and stable over $F_0$. All attached cusp integrals vanish.

Take $k_2\ge 2k_1/3$ rank-increasing indices for these detected sets, with positive integral Gram determinants $\Delta'_j$ as above; take just the first $\lceil 2k_1/3\rceil$ if there are more. For every positive integer norm, the sum of all negative logarithms of absolute values over embeddings is bounded by the sum of all positive logarithms. Applied to $S$, its average negative logarithm over the $d_0 k_2$ distinct pairs $(u,A n_j)$ is $\ll (p/k_2)\log p$. Applied to the separate $\Delta'_j$'s, which involve no additive field, the corresponding average is $O(R\log p)$. There is thus one pair $(u,n_j)$ satisfying both costs together:

$$
  \log^+|S_{u,A n_j}|^{-1}+
       \log^+|\Delta'_{j,u}|^{-1}
             \ll (p/k_2+R)\log p .

$$
Use the unit complex vector obtained by orthogonally projecting the $n_j$-th row away from the earlier row span, then normalizing. It annihilates all the smaller frequencies, and the absolute value of the remaining Hecke coefficient at $n_j$ is $\sqrt{\Delta'_{j,u}/\Delta'_{j-1,u}}$. The denominator has positive log $O(R\log p)$, so the first nonzero coefficient of this combination in (8) is at least $\exp[-C_{10}(p/k_2+R)\log p]$ in modulus. Its Petersson norm is polynomial since there are only $O(p)$ normalized differentials and the vector has norm one. The fixed-disc Cauchy estimate bounds the tail of its primitive divided by $|x|^{n_j+1}$ by $\exp(C_{11}R)p^{C_{11}}$; the integration denominator $n_j$ in the leading term costs only $O(\log p)$ in logarithm. Under the displayed assumption on $L_\infty$, the first term strictly dominates the tail, contradicting its zero integral. This proves

$$
              \log^+|j(E)|\ll (p^2/k_1+pR)\log p .

$$
The finite and archimedean arguments use separately chosen increasing indices; neither chooses a different cusp or actual parameter to improve a frequency.

Together with (9) and $k_1\gg R/\log p,\ k_1\le R$, this proves the height bound in part 1. In particular it is $o(p^2)$ even under the weaker seed bound. If the total attained depth at $r\ge p$ were at least two, choose a subproduct $M$ of total depth two; at most two different quadratic fields occur. [The original simultaneous period bound R1838](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md), as applied in [R1928 §8](R1928-one-torsion-projection-full-j-height.md), gives $p^2\le M\ll h(j(E))+1=o(p^2)$, impossible. Hence this $p$ is the only level at least $p$, of exact depth one. Under the stronger seed bound $D^{3/2}c\le p^{1-\epsilon}$, the chosen $R=\lfloor p^{\epsilon/4}\sqrt D\rfloor$ satisfies $R\ll p^{1/3}$ and the height bound is $o_\epsilon(p^2/(\sqrt D\log^2(2p)))$. For an integral original $j$ this contradicts [R2065 (2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md). This proves exclusion for every $b$ on the integral branch.

## An effective uniform independence bound in the characteristic of the pole

We establish the following quantitative form of [R2092, proof B](R2092-simultaneous-physical-characters-and-the-original-eisenstein-conductor-directions.md). Let $m\ge3,\ p=-1\bmod m,\ d=\varphi(m)$, and assume (1) for an absolute $C$. In a symplectic plane over $\mathbb F_p$, let $H$ be a nonsplit maximal torus and $h$ an element of order $m$. For **every** nonzero displacement $v_0$ and every full torus eigenvector $f\ne0$, the $m$ Weyl translates $W(h^i v_0)f$ are linearly independent over the complex numbers or in algebraically closed characteristic $\ell>p+1$. The estimate controls all residue characteristics at once.

Use $E_m=\mathbb Q(\zeta_m)$ and the Euclidean inner product $\langle w,z\rangle=\sum_{\nu=1}^{d/2}\Re(\bar w_\nu z_\nu)$ on its complex archimedean coordinates, one from each conjugate pair. Define $M=d m^2+1$ and rotations

$$
                    T_j=(j-\zeta_m)/(j-\zeta_m^{-1}),
                               \quad 2\le j\le M+1.

$$
For every real unit vector $w$ there is a **single** $j$ such that all distinct $s,s'\in\mu_m$ satisfy

$$
             |\langle w,T_j(s-s')\rangle|\ge \delta,\qquad
                    \delta=(10m(M+3)^2)^{-(d+2)}.                      \tag{8}

$$
To prove this, fix a pair. Write $z_\nu=\sigma_\nu(\zeta_m)$ and $v_\nu=\sigma_\nu(s-s')$. Every $|v_\nu|\ge4/m$, since distinct $m$-th roots have separation at least $2\sin(\pi/m)$. Multiply $\langle w,T_X(s-s')\rangle$ at real $X$ by $\Phi_m(X)$. The resulting polynomial $P(X)$ of degree at most $d$ has the expansion

$$
 \tfrac12\Phi_m(X)\sum_\nu\left\{
 \bar w_\nu v_\nu {X-z_\nu\over X-\bar z_\nu}
 +w_\nu\bar v_\nu {X-\bar z_\nu\over X-z_\nu}\right\}.

$$
At $z_\nu$ its value is $\frac12 w_\nu\bar v_\nu(z_\nu-\bar z_\nu)\Phi_m'(z_\nu)$. Take a coordinate with $|w_\nu|\ge1/\sqrt d$; root separation gives absolute value at least $(4/m)^{d+1}/(2\sqrt d)$. If $d+1$ distinct integers $2\le j\le M+1$ had $|\langle w,T_j(s-s')\rangle|<\delta$, then $|P(j)|<\delta(M+2)^d$ at these integers. Lagrange interpolation at $z_\nu$, using $|z_\nu-j|\le M+2$ and integral interpolation denominators of absolute value at least one, would give $|P(z_\nu)|<(d+1)\delta(M+2)^{2d}$, strictly below its lower bound by the choice of $\delta$. Thus each pair forbids at most $d$ integers. There are fewer than $m^2/2$ pairs and $M$ choices; this proves (8).

Let $\mathfrak a$ be the principal integral ideal generated by $\prod_{j=2}^{M+1}(j-\zeta_m^{-1})$ and take the fractional ideal lattice $\Lambda=\mathfrak a^{-1}$. It contains $1,\zeta_m$ and all $T_j\mu_m$; moreover

$$
           \log N\mathfrak a\le M d\log(M+2)\ll m^2d^2\log(2m).

$$
Increase the absolute constant in (1) so $p>N\mathfrak a$. Reduction at a prime over $p$ sends $\zeta_m$ to a generator of the designated order-$m$ subgroup, with conjugation reducing to degree-one Frobenius, and every $T_j$ to an invertible norm-one rotation. The reduction of $\Lambda$ spans the full additive plane because $1,\zeta_m$ give an $\mathbb F_p$-basis of $\mathbb F_{p^2}$. Here $m>2$ ensures that the residue degree is two.

Suppose a relation exists on a nonempty support $S\subset\mu_m$. A singleton is impossible. Torus covariance transports it to all $T_jS$, since $f$ is a full eigenvector. For nonzero $x\in\Lambda$ use $w=x/\|x\|$ in (8), and let $s_*$ maximize $\langle w,s\rangle$ on the transported support. Every competing support point $s'$ has a gap $\ge\delta$ and $\|s'-s_*\|^2\le 2d$. Left translation by the Weyl operator of $(x-s_*)v_0$ expresses $W(xv_0)f$ as a linear combination on lattice indices $x+s'-s_*$. Weyl phases are nonzero and

$$
      \|x+s'-s_*\|^2\le\|x\|^2-2\delta\|x\|+2d.

$$
Induction in the discrete lattice bounds the dimension of the whole span by the number of lattice points in the ball of radius $1+d/\delta$. For each nonzero $y\in\Lambda$, the norm of its principal fractional ideal gives $|N_{E_m/\mathbb Q}y|\ge (N\mathfrak a)^{-1}$. Hence $\|y\|\ge(N\mathfrak a)^{-1/d}$ by the geometric-mean inequality on complex coordinates. Packing disjoint balls of half this last radius bounds the number of points by

$$
             (1+2(1+d/\delta)(N\mathfrak a)^{1/d})^d
                          \le\exp(C' m^2d^2\log(2m)).

$$
If (1) holds with $C>C'$, this is less than $p$. On reduction the same vectors contain the full Weyl orbit span of $f$, which is the irreducible $p$-dimensional Heisenberg representation. This contradiction proves independence, including for a dual row after transpose and inversion of displacements. All estimates are elementary with absolute constants.

## The pole and the larger archimedean range

For the true $s=b(1+tj)$, the restriction of $\theta_s$ to $H=\ker N_{\mathbb F_{p^2}/\mathbb F_p}$ has exponent $-2Bs\bmod n$ in compatible generators. These fill a whole coset modulo $m$. Its restriction $\gamma$ on $H[m]$ is nontrivial, since $2b\not\equiv0\bmod m$, and is even. At a pole the actual rank-zero systems of all these physical labels force all matching R181 rows at that *one* primitive frequency $A$ to vanish. The norm-shell identity of the finite-product theorem §4 gives the actual operator $\Pi_\eta Q_A=0$, $Q_A=\sum_{h\in H[m]}\gamma(h)^{-1}D_{hA}$, on its torus eigenrow. The coefficient at zero vanishes by $\gamma\ne1$, and at nonzero arguments the identity is Fourier inversion over the full supplied coset. Since all $m$ coefficients are nonzero, this contradicts the uniform independence proved under (1). Thus $j$ is integral under the weaker seed bound.

Under the stronger seed bound this integrality contradicts part 3, as proved at the end of the preceding multi-frequency argument. The growing-shell finite-field computation therefore excludes arbitrary rational invariants in this range. For unrestricted $b$ and genuinely nonintegral $j$, part 1 allows one isolated large exceptional prime of depth one.
