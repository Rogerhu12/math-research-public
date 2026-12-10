# The two oriented toric old lines and the complete Mellin transform of the fixed coefficient-144 vector

Use the definite quaternion algebra of discriminant $3$, its maximal order $\mathcal R=\mathcal O_K+j\mathcal O_K$ for $K=\mathbf Q(\sqrt{-3})$, $H=\mathcal R^\times$, and $G=(\mathcal R/180)^\times$. Let $C=s_{225}$ and $R=a_{22500}/a_{22500}(O)$ be the rigidified degree-$90$ sections of the [physical comparison](2026-12-10-the-rank-zero-coefficient-144-form-in-the-physical-moment-and-its-rational-winding-symbol.md). Put $V_+=C\otimes R$, $V_-=R\otimes C$ and
$$
 w_\pm(s)=(e\otimes e)\rho(s^{-1})V_\pm\quad(s\in S_0),\qquad
 w_\pm(s)=0\quad(s\notin S_0).
$$
Here $e$ is evaluation at the origin and $S_0$ is the group of old reductions of rational special unitary quaternions. Let $\phi_\pm$ denote the fixed projection of $w_\pm$ onto the complete $\pi_{144}^B$-isotypic component of the level-$180$ Brandt space. We use the actual two vectors, including the normalization of both sections. Their difference times $D_*/\delta$ projects to the rational vector of [the noncritical boundary formula](2026-12-10-the-fixed-quaternionic-coefficient-144-vector-and-its-noncritical-cm-boundary-integral.md). We calculate the right action at all old torus units, including the two possible quadratic directions invisible on the norm-one group, and the complete wild Mellin transform on each of the two resulting lines. We also identify the normalized compact global torus integral at every finite character.

### Detecting the projected vector on the norm-one fiber

The proof of (1)–(4) of the boundary formula applies to each tensor separately. The inert two-step sphere identity holds on the full evaluation covector, and the split sphere gives the eigencharacter of $W(b)\otimes W(b)$ on either ordered tensor. The left single-step sphere at an inert prime thus kills $w_\pm$, and the good systems in each $w_\pm$ lie in the twists $\pi_{144}^B\otimes\chi$ by characters of $(\mathbf Z/180)^\times$. Multiplication by $\chi(Ns)$ fixes $w_\pm$ and permutes all these distinct systems, with stabilizer $\{1,\chi_K\}$ where $\chi_K=\chi_{-3}$. In particular
$$
 w_\pm(s)=24\phi_\pm(s)\qquad(Ns=1\bmod180).                         \tag{1}
$$
For a vector $z$ in that same $\pi_{144}^B$ component with $\chi_K(Ns)z(s)=z(s)$, its values on the entire norm-one fiber determine it. Indeed the indicator of this fiber is the average of the $48$ multipliers $\chi(Ns)$. Projection of their sum applied to $z$ back to $\pi_{144}^B$ retains exactly $z$ and its equal self-twist. Hence the projection of the restriction extended by zero is $z/24$. All right torus-unit translates of $\phi_\pm$ still satisfy the self-twist condition, since $\chi_K(Nt)=1$ for an old quadratic unit $t$.

### A split sphere at any old norm

For an old unit $t\in(\mathcal O_K/180)^\times$, write $D_t=\operatorname{diag}(t,\bar t)$. Use the finite ideal convention $\psi_d((\lambda))=\lambda\eta_d(\lambda)$ for degree-one prime generators, and write $\vartheta=\eta_{22500}/\eta_{225}$, the cubic character of $K(\sqrt[3]{10})/K$ in this convention. We prove the complete right relations
$$
          \phi_+(sD_t)=\vartheta(t)\phi_+(s),\qquad
          \phi_-(sD_t)=\vartheta(t)^{-1}\phi_-(s) .                 \tag{2}
$$
On the norm-one subgroup, (2) follows from the [oriented unary transform (3)–(4)](2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md). In fact if $a$ has norm one, $b/\bar b=\tau a$ with $\tau=a\bmod\delta=\pm1$, then $\rho(D_a)=U_\tau W(b)\otimes U_\tau W(b)^{-1}$. The two physical sections are even. On passing to right translation in $w_+$, the pullback action on its input is $\rho(D_a^{-1})$, of eigenvalue $w_R(b)/w_C(b)=\vartheta(b)^{-1}=\vartheta(a)$. Here $w_C,w_R$ are the two actual unary eigencharacters. The ratio is the relative orientation in the physical comparison. The entire right action commutes with the left Hecke projections.

To include arbitrary norm, choose a split prime generator $\lambda\equiv1/\bar t\bmod180$, put $\ell=N\lambda$ and $q=\lambda/\bar\lambda$. For each quaternion $M$ of norm $\ell$, the rational matrix $G_M=M\operatorname{diag}(1/\bar\lambda,1/\lambda)$ is special unitary and has reduction $M D_t$. Its denominator is one or $\ell$, and its old sign is positive since $\ell$ splits. The geometric computation of the two axes in (5) of the oriented unary transform applies before multiplication by its old diagonal factor. It gives
$$
 \frac1{12}\sum_{NM=\ell}(e\otimes e)\rho(G_M^{-1})
  =(e\otimes e)\{\lambda (W(\lambda)^{-1}\otimes1)
                         +\bar\lambda(1\otimes W(\lambda))\}.        \tag{3}
$$
To check its applicability without a condition on $\ell\bmod180$, the intermediate lattices at $\ell$ are the same $\ell+1$ pairs of perpendicular split lines. One gives the integral correspondence. On the other $\ell$ lines the additive sum over $k\bmod\ell$ kills exactly the pairs $ij\ne0$; the two remaining axis sums have normalization $\sqrt\ell$ and slopes $q^{-1},q$. This calculation requires only $\ell\nmid 180$ and that $\ell$ split. Replacing $\sqrt\ell T_{q^{-1}},\sqrt\ell T_q$ by the two terms of (3) uses (1) of that source. The congruence $\ell\equiv1\bmod180$ in its subsequent application made $M$ itself an old special unitary element. Here it is $MD_t$ which belongs to $S_0$.

Put $s'=D_t^{-1}sD_t$. On $S_0$ the actual conjugation, with its scalar, is
$$
 \rho(s'^{-1})=(W(\lambda)\otimes1)\rho(s^{-1})(W(\lambda)^{-1}\otimes1).
                                                                    \tag{4}
$$
Indeed $U=\operatorname{diag}(q,1)$ differs from $D_t\bmod180$ by a scalar. Choose a rational special unitary lift $k$ of $s^{-1}$ integral and congruent to $1$ modulo $\ell^2$ at the two primes above $\ell$. Weak approximation in the rational Cayley coordinates gives this additional open condition. The conjugate $U^{-1}kU$ is then integral at $\ell$, and has the same least denominator as $k$ away from $\ell$, since $U$ is integral unimodular there. Both denominators are prime to $180\ell$. Apply the coprime-index correspondence product to the two expressions for $kU=U(U^{-1}kU)$. The two special unitary signs coincide and the common scalar normalizing $W(\lambda)$ cancels, proving (4) with the displayed pullback order. It also proves that conjugation by $D_t$ preserves $S_0$ in both directions.

For $Ns=1$, the left Brandt operator at $\ell$ evaluated on $sD_t$ is $24a_\ell(f_{144})\phi_+(sD_t)$: every twist contributes the factor $\chi(\ell Nt)=1$. To evaluate the same left sum use $MsD_t=G_Ms'$ on reduction. Compose (3) with (4) and apply it to $V_+$. The simultaneous $W(\lambda)\otimes W(\lambda)$ commutes with $\rho(s^{-1})$ by the coprime simultaneous correspondence identity in the oriented unary transform. This gives
$$
 24a_\ell(f_{144})\phi_+(sD_t)
     =\big(\lambda w_C(\lambda)^{-1}+\bar\lambda w_R(\lambda)\big)w_+(s).
                                                                    \tag{5}
$$
Outside $S_0$ in the norm-one fiber both sides vanish, since $MsD_t=G_Ms'$ stays outside $S_0$. For two split primes in the prescribed old ray class the coefficient rows $(\lambda,\bar\lambda)$ are independent by their distinct prime divisors. Substitute the ideal-character formula for $a_\ell(f_{144})$, then separate these rows. Since $t=\bar\lambda^{-1}$ on the old units and both unary and finite ideal characters take value one at the split rational norm $\ell$, we obtain
$$
       \phi_+(sD_t)=\xi(t)\phi_+(s),\qquad
       \xi(t)=(w_C(t)\eta_{144}(t))^{-1}=w_R(t)\eta_{144}(t).
                                                                    \tag{6}
$$
The detection following (1) extends the equality to all old states. For the reversed tensor the eigenvalue is $\xi^{-1}$. These vectors are nonzero since their difference gives the established original nonzero example, and the two orientations are conjugate under the rigid old involution.

Both $\xi$ and $\vartheta$ are trivial on rational units. On the norm-one subgroup they already agree. Moreover $t^2/(Nt)=t/\bar t$ has norm one, so $\xi/\vartheta$ is quadratic. The local unit quotients by rational units at $4,9,5$ have orders $6,9,6$ respectively. At $4$ and $5$ the norm induces the surjection to rational units modulo squares, with quotient of order two in each case. This follows from surjectivity of the norm on units of an unramified quadratic extension; at $5$ it also follows on the residue field. Thus the only remaining quadratic characters are products of the norm characters from $-4$ and $5$. For $\lambda=3+\omega,4+\omega$ of norms $7,13$ the [complete trace-fiber certificate, (5) and table](2026-12-10-the-single-coefficient-nine-cm-form-in-the-physical-first-moment-and-its-cubic-galois-projector.md) gives $w_C(\lambda)=\omega^2,-1$. The actual traces $5,2$ of $E_{144}$ give $\eta_{144}(\lambda)=1,-\omega^2$ respectively in the same two orientations. Thus (6) takes a cubic value at both generators. Their rational norms have respective quadratic signs $(-,-),(+,-)$ at $4,5$ and separate the two characters. This proves (2).

At the ramified old prime $3$ the torus also has a uniformizer modulo rational scalars. Its action is fixed by the same calculation and the global principal element $\delta$. Indeed $D_\delta$ normalizes $\mathcal R$ and its principal levels: on a quaternion matrix conjugation by $D_\delta$ just negates its off-diagonal entries. It fixes $w_\pm$ under conjugation, since this is the integral unitary change $\operatorname{diag}(1,-1)$ on the two sections and their evaluation. One can use a rational special unitary lift and its conjugate to see directly that the old correspondence signs agree. This conjugation preserves every good sphere and hence fixes $\phi_\pm$. In the adelic right action by the idele $\delta_3$, left multiply by $D_\delta^{-1}\in B^\times(\mathbf Q)$. At $3$ one now has precisely this conjugation. At $2,5$ one has the same conjugation followed by the right old unit $D_u$, with $u_2=u_5=\delta^{-1}$ and $u_3=1$. Away from the level the remaining matrices are integral units. Consequently the right multipliers are $\vartheta(u)^{\pm1}$, exactly as dictated by triviality on the global principal idele $\delta$. At the two unramified old primes rational powers already account for the other valuations. Thus (2) also determines the entire local old torus type. In the ideal convention for the global Hecke character $\xi_{10}((\lambda))=\vartheta(\lambda)$ away from the conductor, the value of its adelic old component on a unit $t$ is $\vartheta(t)^{-1}$ by the principal idele relation. The positive oriented vector therefore pairs with the character $\xi_{10}$ in an integral containing the product of the vector and the character.

### The complete analytic transform and its finite toric integrals

Let $p$ be a sufficiently large good inert prime under the signed comparison, put $r=p+1$, $g=(1+p\delta)/(1-p\delta)$ and $\mathscr T=\{x\in K_p:Nx=-1\}$. Mark the principal quotient of this torsor by $j(x)=-\log_p(x)/\log_p(g)$. This lies in $\mathbf Z_p$ and is insensitive to the Teichmüller factor. For the distributions of the noncritical boundary formula write
$$
       \mathcal M_{\pm}(Y)=
             \int_{\mathscr T}(1+Y)^{j(x)}\,d\mu_{p,1}^{\phi_\pm}(x),
             \qquad |Y|_p<1 .
$$
No denominator-clearing factors from the rational difference of the tensors occur in this definition. Define the convergent analytic product
$$
 \mathcal L_{\rm even}(Y)=\prod_{i\ge1}\frac{\Phi_{p^{2i}}(1+Y)}p .
$$
For every fixed closed disk strictly inside the open unit disk, the factors tend to one since $(1+Y)^{p^k}\to1$ uniformly there. Put $U_R=D_R/D_B$, where $D_R$ is the actual signed angular coordinate of $R$ and $B$ is the original unit frame with $B(O)=1$. Then $U_R(0)=1$, and at the good primes in question $U_R$ is a bounded unit. Write $a^{BB}$ for the bounded unit in (5) of [the all-depth graph calculation](2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md), with $a^{BB}(0)=r$. In the variable $\tau=1+Y$ put $\iota Y=\tau^{-1}-1$. The exact analytic identities are
$$
 \begin{aligned}
  24\mathcal M_+(Y)&=p^{-1}\mathcal L_{\rm even}(Y)\,
                          a^{BB}(Y) F(\iota Y)U_R(Y),\\
  24\mathcal M_-(Y)&=p^{-1}\mathcal L_{\rm even}(Y)\,
                          a^{BB}(Y) U_R(\iota Y)F(Y).
 \end{aligned}                                                       \tag{7}
$$

Indeed at depth $2h$ the boundary kernel $(x,1)$ is the same primitive line as $(1,\theta_0\epsilon g^j)$ in the all-depth graph. Thus $x=(\theta_0\epsilon g^j)^{-1}\bmod p^{2h}$ and $j(x)=j\bmod p^{2h-1}$. The primitive embeddings form all the cylinders, with one left unit orbit per cylinder. The rigid graph evaluation has old sign $(-1)^h$; its product with the cylinder mass scale $(-p)^{-h}$ is $p^{-h}$. By (1) the finite sums for $24\mathcal M_\pm$ are therefore $p^{-h}b_h^{C,R}$ and $p^{-h}b_h^{R,C}$ evaluated at $\tau$, with any representatives of the cyclic exponents. Changing each tag by a multiple of $p^{2h-1}$ changes the transform by a quantity tending to zero on every such closed disk. In fact $\tau^{p^{2h-1}}-1$ has norm $O(p^{-(2h-1)})$ there with a disk-dependent constant; this follows by raising a uniformly principal unit to further $p$-powers. The cylinder mass costs at most $O(p^h)$ in this estimate.

The original finite signed division writes $b_h=P_h a_h$, $P_h=\prod_{i<h}\Phi_{p^{2i}}(\tau)$ with $i\ge1$, and the classes $a_h$ agree with their bounded limits modulo $\Psi_h=Y\prod_{i=1}^h\Phi_{p^{2i-1}}(\tau)$. This remains true with the marked reference $R$ by the same finite perfect pairing of the two inverse angular components. In particular the limits in the two orientations are $a^{BB}F^\iota U_R$ and $a^{BB}U_R^\iota F$. All integral congruences allow the fixed old exclusions. On the closed disk the difference after multiplying by $p^{-h}P_h$ tends to zero since $P_h\Psi_h=\tau^{p^{2h-1}}-1$. Finally $p^{-h}P_h\to p^{-1}\mathcal L_{\rm even}$. This proves (7) analytically throughout the open disk, including the normalization at the trivial character.

For precision about its global interpretation, view $\phi_\pm$ as the weight-two definite forms with spherical vector at $p$, and Haar probability on $K^\times\mathbf A_\mathbf Q^\times\backslash\mathbf A_K^\times$ (the archimedean compact quotient is included with probability one). Fix a Teichmüller $x_0\in\mathscr T$ and let $g_{2h}$ have trivial components off $p$ and send the local root vertex to the depth-$2h$ vertex on the path to $x_0$. Its projective scalar can be chosen to give determinant one at $p$. For a finite principal character $\chi$ of order dividing $p^{2h-1}$ let $\widetilde\chi$ be the anticyclotomic idele-class character with trivial old unit components and value $\chi^{\,j(t/\bar t)}$ on a local $p$-unit $t$, where the notation means evaluation of the chosen cyclic root $\chi=\tau_\chi$ at the integer $j(t/\bar t)$. The same logarithm quotient defines $j$ on norm-one units. The character exists by class number one, since the local formula kills rational units and the six global units. The cubic character is unramified and trivial at the inert $p$: an unramified local uniformizer is rational and the character is anticyclotomic of odd order. Put
$$
 {\cal I}_{h,\pm}(\chi)=
 \int_{K^\times\mathbf A_\mathbf Q^\times\backslash\mathbf A_K^\times}
       \phi_\pm(tg_{2h})\,\xi_{10}^{\pm1}(t)\widetilde\chi(t)\,dt .
$$
Then
$$
     \mathcal M_\pm(\tau_\chi-1)
                 =(-1)^h(p+1)p^{h-1}{\cal I}_{h,\pm}(\chi).          \tag{8}
$$
Indeed every torus class has unit representatives at all finite places by class number one. At the old places (2) cancels the character, and away from $p$ the other unramified factors are trivial on units. The quotient by the global units does not change a normalized integral of this invariant integrand. Locally $t\mapsto t/\bar t$ on unramified quadratic units is onto the norm-one group and carries Haar probability to Haar probability. Its translate by $x_0$ ranges once with uniform mass over the $(p+1)p^{2h-1}$ boundary cylinders. The orientation of $D_t$ acts as $x\mapsto (t/\bar t)x$ in the conic coordinate, so the cyclic character is exactly the tag in (7), with $j(x_0)=0$. At an even vertex represented by $M$ the spherical value adelically is $\phi_\pm(p^{-h}M\bmod180)$: taking the local vertex $(p^{-h}M)^{-1}o$ and left multiplying by the global quaternion $p^{-h}M$ leaves these old components and integral units at the other primes. This proves (8) with the even-level cylinder scale and no ambiguity from old volumes.

Thus every principal character of exact order $p^{2h-1}$ reads the single original angular coordinate, with its marked involution as appropriate, from a compact global torus integral of a fixed vector with a specified cubic old character. The factor $\mathcal L_{\rm even}$ in (7) vanishes instead on nontrivial characters of positive even conductor exponent in the principal variable. At the origin it is one; a first derivative in (7) recovers the earlier logarithmic normalization. In particular all low-order comparisons retain the marked reference unit and the original tame line. Infinitude of primes with nonzero derivative is still a separate arithmetic assertion.
