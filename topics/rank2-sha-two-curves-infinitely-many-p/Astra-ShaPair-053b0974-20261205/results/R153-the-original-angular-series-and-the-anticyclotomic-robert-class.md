# R153. The twisted elliptic unit as the angular series times the projected diagonal class

Let $E=E_{137}$ and let $p$ be a sufficiently large split study prime on one of the ordinary branches of R150 and R152. Use its specified $p$-distinguished orbit of order $17$. Let $\mathcal O$ contain the three coefficient systems. We allow the common unramified coefficient extension used for the Katz measures. We use the parameter $S=W_1$ on $W_2=0$, so $S=0$ is the weight $(2,1,1)$ point. The translated weight variables in Castella's Proposition 3.3.1 have this origin at $S_1=S_2=u-1$. Put $D=(\Lambda_W[1/p])_{(S)}$, the discrete valuation ring at augmentation of the resulting one-variable algebra. All statements about a unit in $D$ refer to its nonzero value at $S=0$ in the coefficient field.

Let $\mathcal T$ be the squared-angle ordinary Hamilton series of R150 with
$$
 \mathcal T(\xi)=\tfrac12\Theta_{\Phi,\alpha}(\xi^2)
$$
at primitive characters on the wild group. This specifies its normalization at every weight. Fix one auxiliary smoothing ideal $\mathfrak a$ prime to $p$ and the conductor of $E$ with nonzero augmentation of its smoothing factor. One can take $(d)$ for a fixed positive rational integer $d>1$ congruent to $1$ modulo the conductor, prime to $p$. At the identity the factor in the Agboola–Howard convention is $d-d^2$. Let $c_{\mathfrak a}$ be the actual anticyclotomic class of twisted Robert units from Agboola–Howard, and let $Z_\sigma$ be the second summand of the diagonal class from Castella's Definition 6.1.2 for the original old embedding $\sigma$. The anticyclotomic group acts through the inverse universal character on compact cohomology, as in Castella's (4.1). Write $\kappa_{\sigma,p}=Z_\sigma(0)$.

There is a unique $u_{\sigma,p}\in D^\times$ such that the following equality holds in global compact cohomology after scalar extension to $D$:
$$
 c_{\mathfrak a}=u_{\sigma,p}\,\mathcal T\,Z_\sigma.                 \tag{1}
$$
In particular $c_{\mathfrak a}/S$ belongs to the same global module, and its specialization is
$$
 (c_{\mathfrak a}/S)(0)=u_{\sigma,p}(0)\,\mathcal T'(0)\,\kappa_{\sigma,p}.       \tag{2}
$$
The coefficient of the physical unsquared Hamilton series in its own generator agrees with $\mathcal T'(0)$ when the wild generators are matched, since the derivative of the square substitution is $2$.

## The common CM line

Use the idempotent of $T_pE$ for which $T$ is connected at $v_0$ and unramified at $v_1$. In Agboola–Howard these are respectively $\mathfrak p$ and $\mathfrak p^*$ for the lattice $T_{\mathfrak p}E$. In Castella they are the first and second places of $\mathrm{Sel}_{0,\emptyset}(K,T_{\psi_E}\otimes\Psi_S^{c-1})$. Indeed Castella uses the inverse Galois avatar in the definition of $T_\nu$ in §4.1. Formula (4.3) and the local projection (5.3) select the second global summand, with character $\lambda_0\lambda_1^c\lambda_2^c=\psi_E$ in Hecke notation. The surviving étale term is at $v_1$ as in the proof of Theorem 5.1.1 and Lemma 6.1.3. Labeling the two places by their local inertia characters also works if the conjugate initial embedding is used, provided the group parameter and both localizations are transported together. We use the inverse tautological anticyclotomic twist in Shapiro on the compact side. Equivalently choose $\gamma$ so that $\Psi_{S}^{1-c}(\gamma)=1+S$. This identifies the parameters in (4.1) and the second summand without reversing only one of the two classes.

The Robert class is formed by twisting the Kummer classes of Robert units using $T_{\mathfrak p}E=\mathbf Z_p(1)\otimes\psi_{\mathfrak p^*}^{-1}$ and taking corestrictions to the anticyclotomic tower $D_\infty$ (Agboola–Howard, Proposition 2.3.1, pp. 1022–23). Fix this identification and its basis once. Its localization at $v_0$ is zero by Proposition 2.4.3, since the root number is $+1$. It is unramified outside $p$ by Lemma 2.4.2. It thus satisfies the reversed conditions. Equivalently it suffices to put both classes in the relaxed module $S_{\rm rel}(D_\infty,T)$. Proposition 2.4.4 and its proof give a torsion-free rank-one module and an injection
$$
 S_{\rm rel}(D_\infty,T)\longrightarrow H^1(D_{\infty,v_1},T).
$$
The second class satisfies the reversed conditions by Castella's Proposition 4.3.2, hence belongs to this relaxed module too. All these maps are retained by the flat coefficient extensions and localization used here.

## Two local regulators and specialization

Agboola–Howard's Proposition 2.3.4, p. 1025, gives an isomorphism $\mathrm{Col}_1$ from the $v_1$ local module to the one-variable Iwasawa ring over their coefficient field. It gives the integral version over their $R_0$ if $p$ does not divide the fixed ray-class degree. Write
$$
 \mathrm{Col}_1(\operatorname{loc}_1 c_{\mathfrak a})
       =\lambda_{\mathfrak a}\,K^{AH}_E .
$$
Here $K^{AH}_E=\mu_{\mathfrak p^*}(D_\infty,\psi_{\mathfrak p^*})$ is the surviving branch. Let $K_E=L^-_{p,\psi_E}$ be the second factor of Castella's Proposition 3.3.1, in the same group coordinate. The ratio $d_{K,p}=K^{AH}_E/K_E$ is a unit in $D$. This last assertion needs no equality of period normalizations. Agboola–Howard Theorem 2.4.17(1)(c), p. 1034, and Castella Theorem 4.1.3 identify the two ideals with the characteristic ideal of the same dual usual group. The latter theorem expressly identifies its CM elliptic-curve case with the former. The compact twist in (4.1) is $\Psi^{-1}$, and its discrete dual uses $\Psi$. This is the orientation of the second factor, without the involution on the first factor. We keep $d_{K,p}$ for independently fixed conventions.

To justify the restriction of Castella's regulator, work first over the two-variable coefficient ring $R=\mathcal O[[W_1,W_2]]$. The variable change of Proposition 3.3.1 is an isomorphism since $2$ and $u$ are units. The local $R$-lattice $T_R$ is free of rank one, with the second-summand action of (5.3). Modulo the maximal ideal its character at $v_1$ is unramified and its Frobenius differs from $1$. The unit root for $E$ reduces to $a_p(E)$ or its inverse according to reciprocity. Full rational $2$-torsion makes this trace even, and $|a_p(E)|\le2\sqrt p<p-1$ for large $p$. The Tate dual of this residual local line has nontrivial cyclotomic inertia. Thus the local residual $H^0$ and $H^2$ vanish by invariants and local duality. The local Euler characteristic gives $\dim H^1=1$, since $K_{v_1}=\mathbf Q_p$.

Here is base change including the closed point. For every finite Artin quotient $A$ of $R$ and each small extension with kernel $J$ annihilated by the maximal ideal, the kernel of coefficient reduction is $\bar T\otimes J$. The local long exact sequence gives a short exact sequence in $H^1$, with kernel $H^1(\bar T)\otimes J$, and gives vanishing in degrees zero and two. Choose compatible lifts of a generator of residual $H^1$ over $R/\mathfrak m^n$. In a small extension multiplication by each $j\in J$ on such a lift gives $j$ times its residual generator in the displayed kernel. Induction in the length of $A$ therefore identifies $H^1(T_A)$ with $A$ by multiplication on that generator. Taking inverse limits gives $H^1(T_R)$ free of rank one. The cohomological inverse limit has no $\varprojlim^1H^0$ term, since each $H^0$ vanishes. The same generator calculation for quotients by $(W_2,\mathfrak m^n)$ shows that the map after restriction to $W_2=0$ is the actual local cohomology base change.

Theorem 5.1.1 of Castella, pp. 19–20, supplies an injection from this local module into $R$ with pseudo-null cokernel. With the free generator it is multiplication by a nonzero element of $R$. A nonunit generates an ideal contained in a height-one prime by the principal ideal theorem. Thus the map is an isomorphism, and tensoring with $R/(W_2)$ contributes no kernel or Tor term. Write
$$
 v_{\sigma,p}=\mathrm{Log}_{\phi,\sigma}|_{W_2=0}\circ\mathrm{Col}_1^{-1}(1).
$$
This is a unit in $D$. With matching integral lattices and the integral coefficient extension just specified it is an integral unit. Its value at zero may also be evaluated on the local class specializing the Coleman preimage of $1$, by the nonzero dual-exponential interpolation constant $c_{1,1}$ of Theorem 5.1.1. The two local regulators use this one étale place throughout.

## The scalar

Let $K_1$ be the first Katz factor (the curve $E_1$), and $K_{+,\sigma},K_{-,\sigma}$ the third and fourth factors in the order of Castella's Proposition 3.3.1. Define
$$
 A_{\sigma,p}(S)=K_1^{\iota}(S)K_{+,\sigma}(0)K_{-,\sigma}(0).
$$
Its augmentation is nonzero by the three complex companion values, the interpolation factors and R149. The curve $E$ contributes the separate, vanishing factor $K_E$. With the chosen generators of the congruence ideals, Proposition 3.3.1 gives
$$
 L_{\sigma}(S)^2=w_{\sigma,p}\,A_{\sigma,p}(S)K_E(S),
 \qquad w_{\sigma,p}\in W[1/p]^\times .
$$
Theorem 5.1.1 gives $\mathrm{Log}_{\phi,\sigma}(\operatorname{loc}_1 Z_\sigma)=L_\sigma$. By the individual old coefficient of R152,
$$
 L_\sigma = H_{\sigma,p}\mathcal T,\qquad
 H_{\sigma,p}=
 \frac{\eta_{\bar\Pi}(Q_0)b_\sigma[8]^{-1}}
 {4(1-\beta_p/\alpha)\,\sigma(\eta_1(1+i)^3)E_{\sigma,p}}.
$$
Here $[8]$ denotes its wild translation and has augmentation $1$. All factors in $H_{\sigma,p}$ are nonzero at augmentation. The two-variable factorization keeps the involution on the $E_1$ factor; the involution on a factor evaluated at zero has no effect.

Applying the two regulators to the two global classes and using the displayed squared identity now proves (1), with
$$
 u_{\sigma,p}(S)=
 \frac{\lambda_{\mathfrak a}(S)d_{K,p}(S)v_{\sigma,p}(S)H_{\sigma,p}(S)}
 {w_{\sigma,p} A_{\sigma,p}(S)} .                                 \tag{3}
$$
Indeed their images under $\mathrm{Col}_1\circ\mathrm{loc}_1$ coincide. This map is injective on the relaxed global module. The unit in (3) is unique since the surviving Katz branch is nonzero (Agboola–Howard Corollary 2.1.5), so $L_\sigma$, $Z_\sigma$ and $\mathcal T$ are nonzero before specialization. Formula (2) follows from $\mathcal T(0)=0$ and specialization of (1) divided by $S$. This uses only the natural map to finite-level cohomology.

In particular the right side of (3) evaluated with $[8]=1$ gives the augmentation scalar even when the Kato class or its angular derivative vanishes there. The formula retains the inter-period unit and the normalization of the two local regulators. A nonzero value of the derived Robert class at infinitely many study primes would give the desired infinitude by (2) and Castella's Theorem B. The equalities here do not evaluate those derived classes at a varying prime.

### Sources

- A. Agboola and B. Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves*, Ann. Inst. Fourier 56 (2006), 1001–1048, in particular Propositions 2.3.1, 2.3.4, 2.4.3, 2.4.4 and Theorem 2.4.17. [Published paper](https://doi.org/10.5802/aif.2206) · [Author PDF](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf).
- F. Castella, *Generalised Kato classes on CM elliptic curves of rank 2*, Proposition 3.3.1, Theorem 4.1.3, Proposition 4.3.2, Theorem 5.1.1, Definition 6.1.2, and the displayed factorization in the proof of Theorem B. [Author PDF](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf).

## Verification and precise use of control

The root read the full proof and the original Agboola–Howard propositions and CM main-conjecture statement at printed pages 1022–27 and 1034; the root also checked Castella's character conventions, factorization and regulator at sections 3.3, 4.1 and 5.1. Global review separately checked the étale local direction, the Artin-quotient freeness argument, the actual inverse character in Shapiro and every factor in (3). Only direct specialization of the two actual classes is used. No surjectivity of compact Selmer specialization is required. The claimed unit is a unit in the stated characteristic-zero augmentation DVR; this does not provide a fixed unit shared by all study primes. The reference to R152 is [the individual old spectral coefficient](R152-the-individual-old-spectral-coefficient-and-the-prime-power-period.md).
