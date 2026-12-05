# R78 — A fixed old number field for the full angular derivatives of the two marked differentials

Let $K=\mathbf Q(i)$ and use the two *complete* maps $\Phi_d$ of R66 on the disc-$622$ fine curve, their differentials $\Omega_d$, and the integral Serre–Tate derivative formula (1) of the single-derivative supplement, $d=137,219$. Choose one fixed CM parent $x_0$ with all fixed old translations still in $\Phi_d$. Enlarge its fixed field $L_0$ to contain the old neat level, the chosen determinant component and parent, $K$, the splitting of the quaternion algebra over $K$, the CM isogeny and the old Hodge differential chosen below, and the full $5$-torsion of $E_1:y^2=x^3-x$. The field is independent of the conductor prime $q$, the study prime $p$ and the differential order $k$. Restrict the eligible $q=-1\bmod1244$ further to $q=2\bmod5$ (or $3\bmod5$). R66's Chebotarev construction still works with this fixed reduced congruence for $p>5$ splitting completely in $L_0$. If working on a specified determinant component, take the component of this progression; all eligible components are in the good old-unit orbit by R66.

**Algebraic values before any study prime.** Fix a rank-one Hodge generator $\eta_0\ne0$ at the parent, for the two-dimensional Morita factor $\mathcal H$ of de Rham cohomology. Its line is denoted $\omega$. Choose the quaternionic Kodaira–Spencer isomorphism ${\rm KS}:\omega^{\otimes2}\to\Omega^1_X$ attached to the fixed polarization, with its pairing on $\mathcal H$. All these data are available after one fixed enlargement and clearing of finitely many primes: a CM false elliptic surface at $x_0$ is isogenous to $E_1^2$ over a finite extension, since it has a Gaussian CM multiplicity factor. The action of the quaternion algebra on the multiplicity-two isotypic decomposition gives a splitting $B\otimes K\simeq M_2(K)$. Choose a self-adjoint rank-one idempotent whose multiplicity vector is nonisotropic for the polarization and restrict to its two-dimensional de Rham summand (one fixed enlargement of the old field suffices). At good split study primes this is the usual rank-two polarized Morita factor. Use the same normalization of KS in forming the differential operators and Serre–Tate coordinates; a change of the fixed pairing merely changes the common period.

Let $s_{d,0}={\rm KS}^{-1}\Omega_d$. On symmetric powers of $\mathcal H$, define a connection operator $D$ by applying the Gauss–Manin connection, then ${\rm KS}^{-1}$ to its differential factor, including $\omega^{\otimes2}$ into ${\rm Sym}^2\mathcal H$, and multiplying symmetric factors. Set $s_{d,k}=D^k s_{d,0}$. This is a section of ${\rm Sym}^{2k+2}\mathcal H$ on the characteristic-zero curve, defined over the same fixed field. It uses no inversion of any integer depending on $k$ in the indicated symmetric algebra.

The full $q$-star is indexed by the lines in one two-dimensional multiplicity space at $q$, with the same $U_q=\mathbf F_{q^2}^\times/\mathbf F_q^\times$-labelling as the original. Denote the polarized $q$-quotient isogeny by $a_v:A_0\to A_v$; it has polarization multiplier $q$ and induces an isomorphism on prime-to-$q$ de Rham fibres. Define $\eta_v$ by $a_v^*\eta_v=\eta_0$. At each child the rational Gaussian endomorphisms split $\mathcal H_v$ into the Hodge eigenspace and its complementary CM eigenspace. The projection to the first, including induced symmetric powers, is written ${\rm pr}_v$. Define the actual marked value
$$
 b_{d,q,v,k}=\frac{{\rm pr}_v(s_{d,k}(x_v))}{\eta_v^{2k+2}}.            \tag{1}
$$
All maps, Hodge choices and CM projections in this definition transport equivariantly under ${\rm Gal}(\overline L_0/L_0)$. The values therefore rotate with their lines and are independent of any study prime. Fixed bad places and the moving place $q$ are excluded in statements of integrality. In fact the CM projectors are $p$-integral for $p\nmid 2q$ splitting the old field: the order at the child differs from the old order only at $q$, the two idempotents of its Gaussian action over $\mathbf Z_p$ then split integrally, and $a_v^*$ is an isomorphism. Together with the integral smooth connection, the polarized KS and $\eta_0$, this gives integrality at every sufficiently large split study place, for every $k$. The moving conductor prime itself is treated below.

The marginal is zero *in characteristic zero*:
$$
                          \sum_{v\in U_q} b_{d,q,v,k}=0 .              \tag{2}
$$
To see this, trivialize the prime-to-characteristic $q$-branches locally over the parent in characteristic zero. On a branch $a_v$ the polarization pairing of two pulled-back classes is $q$ times the target pairing. Thus ${\rm KS}_{\rm target}$, pulled back to the base and evaluated in target frames carried to source frames, is $q^{-1}{\rm KS}_{\rm source}$; this follows also by applying the pairing definition of KS to a Hodge frame and its covariant derivative. Pullback and $\nabla$ commute. Applying the defining rule of $D$, the pulled-back $s_{d,k}$ equals $q^{k+1}$ times the same construction on the pullback of $\Omega_d$ with the source KS. The factor is common to all branches. The sum of these pulled-back differentials is $a_q(E_{0,d})\Omega_d=0$ by the original spherical Hecke test. Project at the parent by the common CM splitting and divide by the common $\eta_0^{2k+2}$. This proves (2), with all Gaussian repetitions retained.

At a sufficiently large split study place, choose a parent ordinary Igusa differential $\omega_{\mathrm{Ig},0}$, and transport it by $a_v^*\omega_{\mathrm{Ig},v}=\omega_{\mathrm{Ig},0}$. These are valid integral Igusa frames since $q$ is invertible and the connected height-one factors are isomorphic. The dual frame is chosen with unit symplectic pairing; transport on the dual line acquires the common scalar $q$. The corresponding Serre–Tate parameters have ${\rm KS}(\omega_{\mathrm{Ig},v}^2)=d\log w_v$ in the polarized normalization. Equivalently, in the standard Serre–Tate de Rham basis the unit-root vector is horizontal and projecting $\nabla\omega_{\mathrm{Ig},v}$ to the Hodge line gives zero. The defining operation $D$ then induces $\theta_v=w_v\,d/dw_v$ on coefficients. At the canonical point the unit-root complement is precisely the other CM eigenspace. This proves
$$
       (\theta_v^k H_{d,v})(1)=c_p^{2k+2} b_{d,q,v,k},
       \qquad c_p=\eta_0/\omega_{\mathrm{Ig},0}\in
                         W(\overline{\mathbf F}_p)^\times.             \tag{3}
$$
Here $H_{d,v}=\Omega_d/d\log w_v$. One may instead use a KS pairing rescaled by a fixed scalar and leave its corresponding common factor in (3). Changes of the $\mathbf Z_p$-unit Serre–Tate frame have no effect on the eventual congruence when $\varphi(p^n)\mid k+1$. No algebraicity of $c_p$ is assumed. For the Serre–Tate realization of the Katz operator on false elliptic curves see E. H. Brooks, *Int. Math. Res. Not.* **2015** (12), 4177–4241, https://doi.org/10.1093/imrn/rnu062 ; the local calculation here needs only the horizontal summand and the displayed polarization normalization.

**A trace unit on the full inert star.** Use the fixed isogeny $A_0\sim E_1^2$ and the quaternion splitting over the old base. Outside finitely many primes it identifies the Morita $q$-multiplicity lattice with $E_1[q]$ as a Galois and Gaussian module. Concretely, after the chosen splitting the quaternion order acts on the two copies as matrices over the local Gaussian order; choosing a generator of its rank-one Morita summand over $\mathcal O_K/q$ identifies it with the same Gaussian line as $E_1[q]$. The ambiguity is multiplication by a Gaussian residue unit and amounts to a rotation, with the orientation chosen to match the original $U_q$ action. Thus each actual neighbour has a corresponding $\mathbf F_q$-line $L_v\subset E_1[q]$, with simultaneous Galois permutations of $L_v$ and $x_v$. This does not require faithful Galois action on every repeated geometric mark. Fix any $T\in E_1[5]\setminus\{O\}$ and let
$$
        s_v=\sum_{P\in L_v\setminus\{O\}} x(T+P).
$$
At every good finite place these coordinates are integral: the orders 5 and $q$ are coprime, and at each place at least one of their nonzero torsion components retains its entire order, so $T+P$ cannot reduce to $O$. The sum satisfies the exact formula
$$
          D_q:=\sum_v s_v=q^2x(qT)-x(T)=q^2x(2T)-x(T).                 \tag{4}
$$
Indeed all nonzero $q$-torsion occurs once. The multiplication formula $\sum_{P\in E_1[q]}x(Z+P)=q^2x(qZ)$ follows by comparing principal parts on the complex torus: the residual constant is $\sum_{P\ne O}x(P)=0$ by the permutation $P\mapsto iP$. The sign in $qT=\pm2T$ drops under $x$. Since $2T\ne\pm T$, $x(2T)-x(T)$ is a fixed nonzero algebraic number. For every sufficiently large $p\mid q+1$, $D_q$ is a unit at all old places above $p$.

Choose an isomorphism $J:U_q\to\mathbf Z/N$, $N=q+1$, lifting each residue to $[0,N-1]$ in weighted sums. With the same orientation at every place, put
$$
 B_{a}=\sum_v J(v/a)b_{d,q,v,k},\qquad
 C_{d,q,k}=\sum_{a\in U_q}s_a B_a.                                    \tag{5}
$$
Since all Galois elements above $L_0$ rotate both lists and their angular differences are unchanged, $C_{d,q,k}\in L_0$. There is no field norm of degree $q+1$ and no division by an integer divisible by the study prime. At every good place above $p\mid N$, (2) and the identity $J(v/a)-J(v)=-J(a)+N\epsilon_{a,v}$, $\epsilon_{a,v}\in\{0,1\}$, give $B_a\equiv B_1\pmod{N}$. Consequently $C_{d,q,k}\equiv D_q B_1\pmod N$ at these places.

For $M=p^n\parallel N$ choose the R66 generator induced by $J$. Every $k\ge n$ with $\varphi(p^n)\mid k+1$ satisfies $x^k\equiv x^{-1}$ on $\mathbf Z_p^\times\bmod p^n$ and vanishes modulo $p^n$ on $p\mathbf Z_p$; it can replace $k_n$ throughout the single-derivative formula. Using (3) and (5) therefore gives the full original fixed-field comparison
$$
 \boxed{\quad c_p^{2k+2} C_{d,q,k}\equiv
       D_q (1-u_{d,p})\,\psi_{E_d}(\Delta_s y_d)\pmod {p^n}. \quad}     \tag{6}
$$
The right side uses the R66 old normalization. Both $D_q$ and $1-u_{d,p}$ are units at these study places. The very same $L_0$-number $C_{d,q,k}$ works for every eligible $p^n\parallel q+1$ satisfying the displayed congruence on $k$, independently of the $p$-adic periods on the left. Other choices of the full angular generator rescale the reduction by the corresponding unit.

For orientation about sizes, at each complex embedding $\sum_v|s_v|=O(q^2\log(2q))$ with a constant depending only on the fixed parent and old mark. In fact it is at most the sum of $|x(T+P)|$ over all $q^2-1$ nonzero $P$, a shifted square lattice of mesh $\asymp q^{-1}$ with distance at least $c/q$ from the double pole since $qT=\pm2T$ is fixed and nonzero. Counting $O(j+1)$ points in each annulus of scaled radius $j$ gives the estimate. There is a useful additional integral estimate at the conductor prime, where the child CM projection by itself has denominators. For all sufficiently large inert $q$, the old model, pairing, connection, KS, old Hodge generator, fine level and parent are good. Move the CM projection in (1) through the isogeny to write
$$
 b_{d,q,v,k}=
 \frac{{\rm pr}_0\!\left(({\rm Sym}^{2k+2}a_v^*)s_{d,k}(x_v)\right)}
      {\eta_0^{2k+2}} .
$$
The cohomological pullback is integral also at $q$, without inverting its degree. At the fixed parent the full maximal Gaussian action is integral; the two eigenprojections of $i$ over the old integers are integral since $2i$ is a unit at $q$. Thus no denominator at the moving $q$ remains. More precisely $s_{d,k}$ has at least $k+2$ Hodge factors in the natural Hodge filtration. This follows by induction from $s_{d,0}\in\omega^2$: one covariant derivative loses at most one Hodge factor, while multiplication by the KS factor adds two. The pullback $a_v^*$ on the Hodge line has valuation $1/(q+1)$, with $v_q(q)=1$. Indeed the good parent has the supersingular height-two Morita formal group, since $q$ is Gaussian inert. Its $[q](z)/z$ has Newton segment from $(0,1)$ to $(q^2-1,0)$: the constant is $q$, intermediate coefficients are divisible by $q$ in the unramified old model and the terminal coefficient is a unit. Each of the $q-1$ nonzero points in the kernel line has parameter valuation $1/(q^2-1)$. The formal isogeny reduces to an inseparable degree-$q$ isogeny, so Weierstrass preparation shows that its linear coefficient is a unit times the product of these $q-1$ parameters. This is the pullback on invariant differentials. One may use a genuine $\mathbf Z_q$-Morita idempotent of the split quaternion order here; after extending scalars to the old local integers its Hodge determinant agrees up to a unit with the chosen rank-one summand, by the same matrix-module equivalence and quaternion-linearity of the isogeny. It follows that at the chosen extension of any $q$-adic place,
$$
 v_q(b_{d,q,v,k})\ \ge\ (k+2)/(q+1),\qquad
 v_q(C_{d,q,k})\ \ge\ \left\lceil (k+2)/(q+1)\right\rceil .            \tag{7}
$$
For the second inequality the $s_v$ are integral and the output is in the fixed old field, unramified at all sufficiently large $q$.

For comparison, at every complex embedding the Hodge norm of $\eta_v$ is $q^{-1/2}\|\eta_0\|$ (degree $q^2$, polarization multiplier $q$). The CM complement is the other Hodge summand and the projection has norm one in the polarization metric. Compactness gives $\|s_{d,k}\|_\infty\le C_0^{k+1}k!$: on finitely many nested complex coordinate disks of fixed radii, Cauchy's estimate on a radius decrease $c/(k+1)$ at each step costs $O(k+1)$, as do the connection matrices on symmetric powers of degree at most $2k+2$; the fixed KS multiplication has bounded norm. Fixed comparisons between analytic frames and metrics on their symmetric powers cost at most a constant to the power $2k+2$, using symmetric tensor norms induced by the fixed rank-two bundle. Thus $|b_{d,q,v,k}|\le C_1^{k+1} k!\,q^{k+1}$, and (5) adds at most $O(q^4\log(2q))$ to its multiplicative bound. These are complex bounds and integral bounds at good places, not a bound silently omitting fixed bad places. The guaranteed $q$-divisor (7) covers only part of the $q^{k+1}$ scale, while (6) detects an actual nonzero residue only when its fixed-field coefficient has the required valuation.

The fixed 5-torsion trace-unit method has an exact predecessor for split auxiliary primes on one Gaussian division axis in Astra-ShaPair-83a984dc-20261204, R30 §1, blob 24f8076e5dc45f5b7901217d4dcfa4366e4aca8f; also see its preliminary double-pole version, blob 95c8c28e5e08d9a26a70e3610b4e76321adb8e8e. The present application uses all norm-$q$ lines of an inert prime and retains the two original disc-622 Hecke differentials and angular weights.

**Remove the inner torsion sum by a fixed classical Eisenstein series.** Write the Hodge-framed elliptic curve $E_1$ with differential $dx/(2y)$, so its normalized even double-pole coordinate has its standard short Weierstrass normalization. On $X_1(5)$ put
$$
  h(E,T;\omega)=x_\omega(T)-x_\omega(2T).
$$
Only the difference of the two $x$-coordinates is needed, so translation of a Weierstrass $x$-coordinate by a constant does not enter. This is a weight-two modular form with diamond character $\chi_5=(\,\cdot\,/5)$: $T\mapsto2T$ switches the two terms since $4T=-T$, and sign on $T$ fixes $h$. It is holomorphic at the cusps. On each Tate chart $T=\zeta_5^a Q^{b/5}$, choose $0\le b<5$; the normalized Tate expansion of $x(T)$ has bounded constant or positive exponents, since $b=0$ gives $\zeta_5^a\ne1$ and $0<b<5$ gives positive valuation for the parameter $T$. The same holds for $2T$ after reduction of its exponent into $[0,5)$. At the cusp with $T=\zeta_5$, the limiting difference of $\zeta_5/(1-\zeta_5)^2$ and $\zeta_5^2/(1-\zeta_5^2)^2$ is nonzero. Thus $h$ is noncuspidal. Its exact good Hecke eigenvalues below identify its Eisenstein system.

For a line $L\subset E[\ell]$, $\ell\ne5$, write $\phi_L:E\to E/L$ and transport $\phi_L^*\omega_L=\omega$. Vélu's formula, or a comparison of poles for the normalized isogeny, gives
$$
 h_L:=h(E/L,\phi_LT;\omega_L)
   = h(E,T;\omega)+\sum_{P\in L\setminus0}
               \{x_\omega(T+P)-x_\omega(2T+P)\}.
$$
In fact the coordinate of $\phi_L Z$ equals the sum $\sum_{P\in L}x_\omega(Z+P)$ up to a constant independent of $Z$, which suffices for this difference. The full multiplication formula with $E[\ell]$ holds similarly up to a constant, also cancelling in the difference. Counting each nonzero $\ell$-torsion point once now yields, on the entire modular curve,
$$
 \sum_L h_L=\ell h(E,T;\omega)+\ell^2 h(E,\ell T;\omega)
            =\ell(1+\ell\chi_5(\ell))h(E,T;\omega).                   \tag{8}
$$
In particular the standard $\ell^{-1}\sum_L$ has eigenvalue $1+\ell\chi_5(\ell)$. This computation requires no auxiliary Hecke eigenvalue nonvanishing theorem.

For our fixed Gaussian $E_1,T$, take the original synchronized $q$-lines $L_a$ from above and the true quotients $E_1/L_a$, with all their transported old marks and Hodge frames. Replace (5) by
$$
  C^{\rm Eis}_{d,q,k}
     =\sum_{a,v\in U_q}
       h(E_1/L_a,\phi_{L_a}T;\omega_{L_a})\,J(v/a)\,b_{d,q,v,k}.
$$
This is still in $L_0$. Indeed Vélu identifies its row with $s_a(T)-s_a(2T)+h(E_1,T)$; adding the last common constant makes zero contribution since $\sum_aB_a=(\sum_v J(v))\sum_v b_{d,q,v,k}=0$ exactly. The analogue of (6) holds with the single fixed-field normalization
$$
 D_q^{\rm Eis}=q(1-q)\,h(E_1,T;\omega),\qquad
 c_p^{2k+2} C^{\rm Eis}_{d,q,k}\equiv
 D_q^{\rm Eis}(1-u_{d,p})\,\psi_{E_d}(\Delta_s y_d)\pmod{p^n}.        \tag{9}
$$
Here $q=\pm2\bmod5$, $q=-1\bmod M$, so $D_q^{\rm Eis}\equiv-2 h(E_1,T;\omega)\bmod M$; $h(E_1,T;\omega)\ne0$ since $T$ and $2T$ are distinct up to sign. As $h_L$ is the indicated difference of two integral markers plus a fixed constant, (7) and the same good-place and complex size estimates hold for $C^{\rm Eis}$ outside the fixed exceptional primes. The two functions in this sum are on their own genuine objects: the original disc-622, $q$-isogenous false elliptic children for $b$, and the synchronized split elliptic $X_1(5)$ children for $h$. Their actual Galois-compatible Morita lines identify the index $a$. No morphism of the two ambient Shimura curves is assumed. The relative angular weight $J(v/a)$ is retained in full, and the Eisenstein mass in (8) supplies only its indicated unit normalization.

## Removing the auxiliary 5-splitting condition

Choose the fixed point $T$ on the Gaussian axis $E_1[2+i]$ and normalize the Eisenstein row by $h_0=h(E_1,T;\omega)\ne0$. The full 5-torsion need not then remain in the base field. If a Galois element fixing $K$ sends $T$ to $mT$, $m\in\mathbf F_5^\times$, both $h_0$ and every synchronized quotient value transform by the same factor $\chi_5(m)$. Hence the ratios $h(E_1/L_a,\phi_{L_a}T;\omega_{L_a})/h_0$ transform only by the actual permutation of $a$. Their sum is exactly $q(1-q)$. Consequently $C^{\rm Eis}_{d,q,k}/h_0$ belongs to the fixed old field obtained before adjoining $E_1[5]$, and (9) holds there with the rational unit multiplier $q(1-q)$. Remove only the fixed finite primes at which $h_0$ or the chosen old data are not units. The old-field splitting and original R66 conditions are retained; there is no new required splitting in the 5-division field.

If the fixed-field scalar in (6) or (9) is a $p$-unit, reduction modulo $p$ reads the original degree-$p$ first derivative, with all remaining fibre members in its actual cofactor trace. R66 identifies the character with the usual local $p$-completed lattice. The all-$q$ statement of R60 (supplement commit `65cb0899fc81b4dc8c4c469bc6fcd4c6b8bbed43`) then gives $\Sha(E_d/\mathbf Q)[p^\infty]=0$, without requiring $p\parallel q+1$ or a lower bound on $q$. A nonunit value that is merely nonzero modulo $p^n$ gives the finiteness conclusion of R64; the two conclusions are not conflated.

## The exact symmetric-part limitation

Let $J_{av}=J(v/a)$ for the full cyclic group $U_q$ of order $N=q+1$. Its diagonal entries are zero and, for $a\ne v$, $J(v/a)+J(a/v)=N$. Thus
$$J+J^{\mathsf T}=N(\mathbf 1\mathbf 1^{\mathsf T}-I).$$
For the actual column $b=(b_{d,q,v,k})_v$, equation (2) gives $\sum_v b_v=0$. It follows, at every complex embedding, that
$$2\operatorname{Re}(b^*Jb)=-N\sum_v|b_v|^2.$$
For any marker column $h$ one also has the exact algebraic identity
$$h^{\mathsf T}Jb+b^{\mathsf T}Jh=-N\sum_v h_vb_v.$$
These are elementary identities for this actual full-angle matrix. The definite self-correlation and the symmetric cross-correlation carry an explicit factor $N$; at every study prime power dividing $N$ they contribute no shallow nonzero residue. Hence complex nonvanishing of such a definite expression is insufficient. The relevant remaining information is in the unsymmetrized angular pairing in (6) or (9), which the formula has not proved nonzero.
