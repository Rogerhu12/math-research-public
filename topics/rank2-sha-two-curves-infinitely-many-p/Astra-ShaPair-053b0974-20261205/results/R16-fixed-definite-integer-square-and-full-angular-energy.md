# R16. A fixed integral definite form for the original Robert autocorrelation

**Proved intermediate result.** The fixed integral vector and its full angular energy below do not establish the required nonvanishing of its order-p quadratic coefficient.

Put $K=\mathbf Q(i)$, $d=219$, and $\tau=\chi_{-219}\circ N_{K/\mathbf Q}$, regarded as a quadratic idele class character of $K$ trivial on $\mathbf A^\times$. Let $Q$ be an odd Gaussian-split prime, $Q\equiv1\bmod8$, $Q\nmid 2d$. Write $G_Q=\mathbf F_Q^\times/\{\pm1\}$ using the split-coordinate ratio, and let $G'=G_Q/\langle[i]\rangle=\mathbf F_Q^\times/\mu_4$. Here $i$ on the residue field is the image of a chosen Gaussian $i$ at the first place over $Q$. Every odd-prime cyclic quotient of $G_Q$ factors through $G'$. Let $\mathcal C_Q\in\mathbf Z[G_Q]$ be the complete autocorrelation of the actual function $D_0\delta(\partial\log R_{219})/\sqrt d$ in [our R15](R15-fixed-integral-autocorrelation-for-original-angular-sums.md). Keep the same $D_0$ throughout. Superscript $\#$ denotes group inversion. The projection to $G'$ satisfies
$$
            {\rm pr}\,\mathcal C_Q=c\,\Theta_Q\Theta_Q^\#,\qquad
                 \Theta_Q\in\mathbf Z[G'],\qquad c\in\mathbf Q_{>0},
 \tag{1}
$$
with a fixed $c$, a fixed finite set of possible coefficients of $\Theta_Q$, and $\Theta_Q(1)=0$ (evaluation at the trivial character). In particular the projected autocorrelation is positive semidefinite. There is a fixed $a>0$ such that
$$
                  \sum_{g\in G'}\Theta_Q(g)^2
                    =a(Q+1)+O(\sqrt Q).
 \tag{2}
$$
Here $\Theta_Q(g)$ in (2) denotes a coefficient. In particular at least a fixed positive proportion of the coefficients are nonzero for all sufficiently large such $Q$. On the original regular ray for a study prime $p$, the projected $\Theta_Q$ in $\mathbf Z[C_p]$ has augmentation depth exactly $2$ at success and depth at least $4$ at failure, outside the fixed prime divisors of the constants. The integral finite-alphabet conclusion concerns $G'$ before this latter pushforward.

## The fixed definite vector and the class sum

Let $\pi_1$ be the weight-two representation of $E_1$, of level $32$, with unitary automorphic induction ${\rm AI}_K(\rho)$. Use the Hamilton algebra $B=(-1,-1)_{\mathbf Q}$ ramified at 2 and infinity, with $K\subset B$ the first Gaussian axis and the Hurwitz order. At the odd primes use spherical vectors in its Jacquet–Langlands transfer, and at infinity its trivial weight-zero line. At $2$ take the line transforming by $\tau_2^{-1}$ under $K_2^\times$.

Here is a justification that this line exists independent of central nonvanishing of the rank-two twist. For $\gamma=1$ the base change at the fixed toric character $\tau$ has global sign $+1$, since its two Hecke factors are the same self-dual $L(\rho\tau,s)$, with common sign $+1$ or $-1$. For the Tunnell–Saito local dichotomy the product of the local quaternion signs is consequently $+1$ (the additional local character and discriminant factors on $-1$ have product one). At infinity a weight-two form and the trivial character of $K_\infty^\times/\mathbf R^\times$ give the definite line. At every odd finite prime the representation is unramified principal series, so the split algebra supplies the toric model: at a nonsplit torus one may also restrict the induced model on $\mathbf P^1(\mathbf Q_\ell)$ to the transitive torus and its central stabilizer. At a split torus the quaternion algebra is necessarily split. Thus the other division sign is at $2$. The local Hom there has dimension one; the quotient torus is compact, so its character eigenspace is also one-dimensional. At this place $\tau_2$ is the fixed unramified sign, given on $1+i$ by $\chi_{-219,2}(2)=-1$.

The resulting finite adelic function $\Phi$ can be scaled to have rational integer values on a fixed finite definite Shimura set. For detail, the smooth dyadic division-algebra representation with trivial center factors through a finite group modulo center. Choose a normal open subgroup modulo center in its kernel. Definite forms of this dyadic level and maximal odd level are functions on a finite double coset set with the rational permutation model. Impose the unramified Hecke equations of $E_1$, whose eigenvalues are rational, and the dyadic torus sign equations, whose coefficients are rational permutations and signs. The resulting line is one-dimensional over $\mathbf C$ by multiplicity one, the local choice above and the spherical lines. A rational nonzero solution exists by linear algebra; clear its finitely many coordinate denominators. The class sum below uses this same $\Phi$ at every $Q$.

Choose at $3$ an adjacent vertex to the vertex fixed by the integral unramified nonsplit torus in the Bruhat–Tits tree; choose at $73$ and $Q$ one edge away from the split apartment, attached to the standard vertex. Let $g_3,g_{73},g_Q$ be translating elements giving these vertices from the spherical base vertex; choose determinant valuation one. Set $g_d=g_3g_{73}$. The stabilizer within the corresponding local torus of each new vertex is the unit group of the order of conductor $\ell$, modulo center, on its unit part. At $3$ this follows from the simply transitive action of $\mathbf F_9^\times/\mathbf F_3^\times$ on the four neighbors. At a split place the two fixed axis neighbors and the free orbit $\mathbf F_\ell^\times$ on the other $\ell-1$ neighbors give the assertion. Consequently the toric summand descends to the ring class group $C_{dQ}={\rm Pic}(\mathbf Z+dQ O_K)$. Define
$$
 \Theta_Q=\sum_{t\in C_{dQ}}\tau(t)\Phi(tg_dg_Q)[e(t)],
 \tag{3}
$$
with $e:C_{dQ}\to G'$ obtained by forgetting the old conductor, then by the split-coordinate ratio modulo $\mu_4$. In (3) the characters are trivial on rational ideles; evaluation of $\Phi$ and the weight together are independent of representatives. In particular the dyadic units fix the vector and their $\tau$ values are one.

The group has order $144(Q-1)$. In fact $h_K=1$ gives a presentation by unit residues at $3,73,Q$ modulo the rational units and the global Gaussian units. The old local orders are $3+1=4$ and $73-1=72$, and the $Q$-factor is $Q-1$. The remaining unit quotient has order two. The fibers over $G'$ have size $576$; each coefficient in (3) is therefore a sum of at most $576$ signed values from the fixed integer function $\Phi$.

## All nontrivial characters and the moving local factor

Let $\gamma\ne1$ be any character of $G'$, interpreted as a ring class character of $K$. Its components at both places above $Q$ have conductor exponent one, even if its order is composite. At $2$ it is unramified and its value on a Gaussian uniformizer is one: the ratio associated to $1+i$ is $i$, killed in $G'$. In contrast, the ratio associated to the *global unit* $i$ is $-1$; this was already killed in $G_Q$. Away from $Q$, the character is unramified and is trivial on rational ideles. At the inert place $3$ it is therefore trivial, since $3$ is also a uniformizer of $K_3$. At the split place $73$ its uniformizer value can vary. We compute the corresponding integral without fixing that value.

Use the Waldspurger product formula with the invariant Hermitian pairing and normalized local factors $\beta_\ell$ as in Cai–Shu–Tian, §2 (2-1):
$$
 \beta_\ell=\frac{L_\ell(1,\eta_K)L_\ell(1,{\rm Ad}\,\pi_1)}
 {\zeta_\ell(2)L_\ell(1/2,\pi_{1,K}\otimes\tau\gamma)}
 \int_{K_\ell^\times/\mathbf Q_\ell^\times}
       \frac{(\pi_1^B(t)v_\ell,v_\ell)}{(v_\ell,v_\ell)}
                 (\tau\gamma)_\ell(t)\,dt .
 \tag{4}
$$
Outside the finitely many marked places the standard unramified normalization is $1$, also at split places with unramified nontrivial character. At $2$ all local data are fixed and the period of the torus eigenvector is nonzero. The archimedean data are fixed with nonzero local integral. At $3$, $\tau_3$ is ramified of conductor exponent one; the local Gauss residue norm $\mathbf F_9^\times\to\mathbf F_3^\times$ is onto. With local torus mass one the integral for the chosen neighbor is $(1-\phi_2)/(3+1)>0$, where $\phi_2$ is the spherical function at distance two. Indeed the stabilizer has index four, and all remaining cosets have the same spherical matrix coefficient at distance two. The primitive nontrivial character sums to zero. All normalizing factors here are fixed.

At a split marked $\ell=q=73,Q$, identify the quotient torus with $\mathbf Q_q^\times$, with unit subgroup of mass one. The character at $73$ is ramified quadratic on the units because $\tau_{73}$ is ramified; at $Q$ the character is ramified because $\gamma\ne1$. Both have conductor exponent one. For $t$ of nonzero valuation, the distance from the marked neighbor $x$ to $tx$ is $|v_q(t)|+2$, independent of the unit part: the two paths from $x,tx$ to the apartment meet it at different vertices. Thus the integral of the character is zero on each such shell for every unramified part. For units it is one matrix coefficient on $1+q\mathbf Z_q$ and the distance-two coefficient elsewhere. The integral in (4) is precisely $(1-\phi_2)/(q-1)$. If $a_q=a_q(E_1)$, the adjacency recurrence gives $\phi_1=a_q/(q+1)$ and $\phi_2=(a_q^2-q-1)/(q(q+1))$. The local base-change character has both inducing factors ramified, so its primitive $L$-factor is one. The unitarily normalized Satake roots $\alpha,\alpha^{-1}$ satisfy $\sqrt q(\alpha+\alpha^{-1})=a_q$, and
$$
 (1-\alpha^2/q)(1-\alpha^{-2}/q)=((q+1)^2-a_q^2)/q^2 .
$$
Substituting $L_q(1,\eta_K)=(1-q^{-1})^{-1}$ and the three adjoint factors in (4) now gives
$$
                         \beta_q=\frac{q}{(q-1)^2}.                  \tag{5}
$$
This calculation also fixes the full uniformizer dependence at $73$. The local measure in (5) is the one used at almost all split places for the unramified normalization. Equivalently (5) is the conductor-one split specialization of the raw formula in Burungale–He–Kobayashi–Ota, proof of Theorem 3.12, following (3.9).

The adelic quotient torus has fixed total volume, and on the class function in (3) is a fixed multiple of the **average** over $C_{dQ}$, since the archimedean function is invariant and the compact finite classes have equal Haar volumes. Thus the square of the size $144(Q-1)$ cancels the moving denominator $(Q-1)^2$ in (5). The global norm of the translated vector equals its fixed norm. Factorization of the base change of ${\rm AI}_K(\rho)$, followed by conjugation of the factor induced from $\rho^c$, gives for a constant $c_1>0$ independent of $Q,\gamma$
$$
 |\Theta_Q(\gamma)|^2
 =c_1 Q\cdot
 L_K(1/2,\rho\tau\gamma)L_K(1/2,\rho\tau\gamma^{-1}).
 \tag{6}
$$
The fixed positive constant includes the norm of the original vector, the global adjoint value, and the fixed places. At $\gamma=1$ the untwisted base-change central value is zero, because $L(E_{219},1)=0$ as used in #86 R26. The numerator period at this character also vanishes by the Waldspurger formula, for the same translated vector. No conductor-one local calculation is asserted for this trivial character.

On the other side, #86 R26's primitive Eisenstein–Kronecker identity (8) applies to **each** nontrivial $\gamma\in\widehat{G'}$. Its proof splits the Gaussian Hecke series into primary residue classes modulo $4dQ$. The primitivity needed there is at each of $3,73$ and both split $Q$-places; this holds for $\tau\gamma$, and the original dyadic CM conductor is fixed. In the CRT split the factor at $Q$ is $\gamma$ of the inverse ratio since it acts on the conjugate numerator; all rational units at $Q$ have trivial angle. Symmetrizing over $u,-u$ and the pullback by $\delta=-1+i$ in R26 (6)–(8) preserves the angular character: the multiplier $\delta/\bar\delta=-i$ belongs to $\mu_4$. Thus for every such $\gamma$, with $S_\gamma$ defined using the **unscaled** $F=\delta\partial\log R_{219}/\sqrt d$ and the inverse character as in R15,
$$
 S_\gamma=-16dQ\, L_K(1/2,\rho\tau\gamma)/(\Omega\sqrt d).
$$
Interchanging the angular orientation interchanges the two factors below. Formula (3) of R15 gives
$$
 ({\rm pr}\,\mathcal C_Q)(\gamma)=
     (256D_0^2d/\Omega^2)\,Q\,
       L_K(1/2,\rho\tau\gamma)L_K(1/2,\rho\tau\gamma^{-1}) .
 \tag{7}
$$
The trivial evaluation is zero by R15. From (6), (7), and the trivial-character zero, Fourier inversion on $G'$ gives (1) over $\mathbf R$ with a single positive real $c$ for all $Q$. To establish rationality take the characteristic-zero certificate at $Q=1321,\ p=11$ in #86 R20. Its explicitly checked R3 index and R18 projection give a nonzero **complex Petersson numerator** for the displayed order-eleven character. The characteristic-zero open-orbit factorization of R20 and Waldspurger factorization of R23 then give $L_K(1/2,\rho\tau\gamma)\ne0$. We use no large-split-study-prime theorem at $11$. The full ring class field of conductor $1321$ is totally ramified at each Gaussian place above $1321$ by R15, whereas $K(\mu_{11})/K$ is unramified there. They intersect in $K$. Hence an automorphism fixing the angular blocks interchanges $\gamma,\gamma^{-1}$, so $S_{\gamma^{-1}}\ne0$ as well. Both integer **group elements** in (1) are therefore nonzero for this $Q$. Choose a nonzero coefficient of $\Theta_Q\Theta_Q^\#$; the quotient of the two corresponding integer coefficients equals $c$. This proves its rationality.

For an order-$p$ quotient, (1) and R15 give the asserted two possible depths of $\Theta_Q$. At the unique cyclotomic prime above $p$, the two faithful character evaluations of $\Theta_Q$ at opposite angles have equal valuation because its coefficients are in $\mathbf Z$; $\Theta_Q(1)=0$. Apply R15's integral augmentation-ideal identification to the projected $\Theta_Q$, discarding the fixed primes of $c$. A zero evaluation is included.

## The energy of the actual fixed vector

Let $U_d=(O_K/d)^\times/(\mathbf Z/d)^\times$ of size $288$, embedded as unit representatives at $3,73$. Define the fixed function on a finite definite Shimura set
$$
                V(x)=\sum_{s\in U_d}\tau_d(s)\Phi(x s g_d).
$$
It is independent of the chosen lifts, since the stabilizer of each marked old neighbor contains the local units reducing to rational residues. Translate the vector adelically on the right. $V$ is spherical away from $2d$, transforms by $\tau_d^{-1}$ under the old local torus units, and transforms by $\tau_2^{-1}$ under the dyadic torus. At the other odd places it is invariant under integral local matrices. At $Q$ put $x_u=t_u g_Q$, with $t_u$ an integral diagonal torus element of ratio $u\in\mathbf F_Q^\times$. The $Q-1$ resulting tree vertices are precisely the nonaxis neighbors, each once, with multiplicities preserved on passing to the arithmetic quotient.

For $\alpha=i,1+i\in K^\times$, the ratios at $Q$ are $-1$ and $i$, respectively. Left invariance under the global quaternion $\alpha$ and commutation in the local torus show that $V(x_{\operatorname{ang}_Q(\alpha)u})=V(x_u)$. Explicitly the other nontrivial factors can only be the $2,3,73$ torus scalars. Their product is $\prod_{v\mid 2d}\tau_v(\alpha)^{\pm1}=1$, since $\tau$ is an idele class character, $\alpha$ is a unit away from $2$, and $\tau$ is trivial at infinity. At primes away from $2dQ$ the matrices are integral. Hence $V(x_u)$ depends only on $u\bmod\mu_4$. The presentation $C_{dQ}=(U_d\times\mathbf F_Q^\times)/\mathrm{image}(O_K^\times)$ has residual global unit divisor of order two. For a class $g\in G'$ represented by $u$,
$$
              \Theta_Q(g)=\frac12\sum_{v\in\mu_4 u}V(x_v)=2V(x_u).
$$
Thus the diagonal coefficient of its Gram has the exact expression
$$
  \sum_{g\in G'}\Theta_Q(g)^2
  =\sum_{u\in\mathbf F_Q^\times}V(x_u)^2
  =(T_Q V^2)(1)-V(x_+)^2-V(x_-)^2,                                \tag{8}
$$
where $x_+,x_-$ are the two axis neighbors and $T_Q$ is the unnormalized Brandt adjacency on the **fixed** level of $V$. Both subtracted terms are uniformly bounded.

With the usual positive stabilizer-weighted inner product on this fixed finite set, the noncuspidal space consists of characters $\eta\circ{\rm nrd}$. Equivalently these characters span functions on the finite norm-class quotient; the projection of $V^2$ to this space is its positive weighted average on each norm fiber. All such characters are quadratic or trivial since the chosen central action is trivial. The coefficient $\langle V^2,\eta\circ{\rm nrd}\rangle=\langle V,(\eta\circ{\rm nrd})V\rangle$ vanishes unless $\pi_1^B$ is isomorphic to its $\eta$-twist. In fact the two vectors belong to the indicated cuspidal representations and are orthogonal for inequivalent representations. The only possibilities are $1$ and $\chi_{-4}$: after restricting ${\rm AI}_K\rho$ to $K$, a finite-order self-twist must preserve each of $\rho,\rho^c$, since $\rho/\rho^c$ has infinite order. It therefore restricts trivially to $K$. At a split $Q$, both characters have value $+1$, so the Eisenstein contribution at the identity in (8) equals $a(Q+1)$ for one fixed $a\ge0$. This is the average on the norm fiber reached by the $Q$-neighbors. It is strictly positive: the preceding characteristic-zero calibration yields a nonzero coefficient of $\Theta_{1321}$, hence $V^2$ is positive at an actual neighbor in that split norm fiber. The averages on all norm fibers with $\chi_{-4}=+1$ are equal by the self-twist computation.

The remaining finite-dimensional spectrum transfers to weight-two cusp forms by Jacquet–Langlands. At unramified $Q$ its unnormalized Hecke eigenvalues have absolute value at most $2\sqrt Q$ by the weight-two Ramanujan bound (Eichler–Shimura and Weil). Evaluation at the identity is a bounded functional in this single fixed space. This proves (2). Since the $\Theta_Q(g)$ are uniformly bounded, (2) gives $\gg Q$ nonzero coefficients on the **full** $G'$. For a specified study $p$, the coefficient at $j\in C_p$ is a signed sum over $(Q-1)/(4p)$ of these values. Formula (8) does not determine the correlations inside those fibers, or the quadratic augmentation coefficient after this pushforward. The infinitude for usual Sha remains open.

For spectral nonnegativity alone one can also use [Lapid–Rallis, Annals of Mathematics 157 (2003), Theorem 1 and its GL$_2$ case on p.892](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n3-p05.pdf). Each automorphic induction in (7) is cuspidal of weight two with unitary trivial central character: the anticyclotomic character restricts trivially to rational ideles, and the quadratic twist preserves the determinant. The cited theorem makes each central value nonnegative. Formula (7) then proves positivity of the faithful spectrum. The fixed integral square root, its bounded coefficient set and (8) use the stronger definite calculation above.

### Sources

* Cai–Shu–Tian, [*Explicit Gross–Zagier and Waldspurger formulae*](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf), §2 (2-1), §3 local factors and Tunnell–Saito dichotomy.
* Burungale–He–Kobayashi–Ota, [*Hecke $L$-values, definite Shimura sets and mod $\ell$ non-vanishing*](https://arxiv.org/abs/2408.13932), proof of Theorem 3.12 between (3.9) and its end (raw conductor-positive local integral). Their horizontal nonvanishing theorem is not used here.
* #86 R26 (3)–(8), R27 (1)–(3), R20/R23's characteristic-zero calibration, and our R15. The varying-level representation in #53 R31 has level $32Q^2$; (3) here uses a fixed Jacquet–Langlands vector of the level $32$ form and only changes the torus points.
