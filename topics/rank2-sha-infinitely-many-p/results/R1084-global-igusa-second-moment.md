# R1084：原第二mixed矩的全局wild Igusa整函数及同一Serre配对

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

保留E389、原K−7、全部q的prime-to-p范数、两种389方向各自原标记、父点Artin指数。整函数J在真实level-p² Igusa cover上，M1=J(x)+j(a)F0(x)仍是指定CM原点的读数。其野差分的全局Serre单位已支付，独立的算术求值非零尚未支付。

Fix E=389a1, K=Q(sqrt(-7)), a supersingular study prime p>=11 split in K, and an inert auxiliary q and the actual q index I_i as in the [original mixed p^2q result](R1084-mixed-p-squared-fermat-moment.md). We use either of its two original 389 Heegner directions. Keep the full tame frame, the Weil components and the true quotient maps. The result below identifies the absolute local moment with a divided Katz function and its wild difference with the previously constructed Serre-duality unit. It does not deduce the value of the function at the specified CM center from that unit.

## The single marked disk

On the fine modular curve Y with full projective q frame let d_i:Y->E be the maps given by quotient by the ith q-line, transport of the 389 flag and the optimal parametrization. Define the actual elliptic group map Phi_I=sum_i I_i d_i, and let f_I denote its pullback of the Neron differential, viewed as a weight-two cusp form. Thus one evaluates the complete q sum before taking any primitive or derivative. A choice of cusp constants affects neither this differential nor the two slots of the local logarithmic variation.

For the CM curve A before either isogeny, choose its physical p^2 line and all q-neighbor kernels in the same frame. For every such pair (C,i), the two orders of successive quotient are canonically isomorphic with target A/(C+i); the common prime-to-p flag is transported by this quotient. In the class-one field here the two local nontrivial ring-class ray factors at p and q form the direct product (the only global units are the rational +/-1). The q component moves its q line while fixing the p^2 CM line; for the actual prime-to-q torsion bases it can equally be lifted by q-inertia, since the parent has good q reduction. Equivalently the commutative quotient square and the product indexing give the identity before taking either derivative. Thus the original logarithmic sum can be computed on one disk of Y: the center is the canonical lift of the full etale p^2 quotient, with the transported original q frame and 389 flag. On that disk use one polarized etale basis x and write Q_ST=1+w. The p line with initial Artin index has parameter zeta_{p^2}^a and its full open orbit has parameters zeta_{p^2}^{a u(1+p)^j}. Here a is a unit modulo p^2. The indexed q sum is built into Phi_I. If the individual q target disks have independently chosen bases, the pullback of their differentials and the induced transformations of the initial exponents restore exactly the separate a_i of the mixed proof. No separate a_i is set equal to 1. In the single disk write

  Phi_I^* omega_E = F(w) dlog Q_ST,     F(w)=integral Q_ST^n dmu(n).

Katz's ordinary Igusa trivialization associates to the global differential f_I a global Katz function F on the tower. With this polarized basis the Kodaira--Spencer trivialization gives the coefficient written above; it has the same normalization at a Tate cusp, where KS(omega_can^2)=dlog Q_Tate. Howe, A unipotent circle action on p-adic modular forms, Corollaries 6.3.1 and 6.5.1 and Remark 6.3.2 (https://arxiv.org/pdf/2003.11129) identifies the integral theta operator in the local multiplicative coordinate with Q_ST d/dQ_ST, and with Q_Tate d/dQ_Tate at cusps. His formula (6.4.0.1) and discussion give the square action of a change of etale basis. Only the differential operator is used globally; the Serre--Tate coordinate itself is local.

## The divided function and its descent

Put k=p-2, l=p(p-1)-1, and define

  F0=Theta^k F mod p,
  J=(Theta^k F-Theta^l F)/(p(p-1)) mod p.

The numerator is divisible by p on the integral ordinary tower: in every ordinary completed disk its multiplier on the bounded integral measure is n^k-n^l, a multiple of p for every n in Z_p, as k and l are positive and congruent modulo p-1. The completed local rings at ordinary geometric points detect the reduction, and the tower is p-torsion-free. One can also check the integral q-expansions at the cusps. For p dividing n the divided multiplier vanishes modulo p, since k>=3. For a unit n, write n=[bar n](1+p)^{j(n)} modulo p^2. Then

  (n^k-n^l)/(p(p-1))=j(n)/n mod p,

since n^{p(p-1)}=1 mod p^2 and n^{p-1}=1+p(p-1)j(n) mod p^2. Evaluating at Q_ST=1 therefore gives, in the exact normalization of the mixed proof,

  M0 mod p=F0(x),       M1=J(x)+j(a)F0(x).

The two expressions on the right are on the genuine full single disk. On changing x to bx, the polarized Serre--Tate parameter changes to Q_ST^{b^2}. Thus the coefficient F changes by b^-2 at the new corresponding point and Theta^i F by b^{-2(i+1)}. Since the two exponents k+1 and l+1 are p-1 and p(p-1), respectively,

  F0(bx)=F0(x),      J(bx)=J(x)-2j(b)F0(x).

At the same time a changes to b^2a. This proves exact covariance of the reading for every unit b, including all the wild bases. In particular the reduction of J factors through the actual level-p^2 Igusa tower (the kernel 1+p^2Z_p acts trivially), and through its quotient by the tame Teich units. The inverse-limit description of the ordinary Igusa scheme identifies its geometric coordinate ring with the union of the finite-level rings. The indicated invariance therefore gives descent for the ordinary finite etale torsor. On the compact normalization the descended function is meromorphic. Under bad the previously proved M0=0 mod p pays the removal of the single j(a) correction.

Let the original q-Cartan T=(F_(q^2)^times/F_q^times) be H times U, with H=<sigma> of order p and U the full prime-to-p complement. The source point is N_U P_q before D_H. Label every genuine q-line once as i_(u,j), u in U and 0<=j<p, and put I_(u,j)=j. Thus f_I=sum_(u,j) j f_(u,j); the full unweighted line sum is sum_(u,j) f_(u,j)=a_q f_*. With the indexing convention (sigma-1)D_H=p-N_H, one has exactly (sigma-1)f_I=p sum_u f_(u,0)-a_q f_*. Reversing the action only reverses the wrap convention. In particular N_H f_I=[p(p-1)/2]a_q f_*, rather than a_q f_* itself. This retains the full prime-to-p norm from the original packet. Both coefficients are divisible by p. The divided construction above is Z_p-linear and integral for every integral weight-two form, including this wrap-around block and f_*. Therefore J mod p, as well as F0, descends through X=Y/<sigma>. All Weil components and the chosen 389 flag descend together. Write pi:X'->X for the compactified wild Igusa cover after quotient by the split tame units and gamma for its deck element 1+p. Then

  (gamma-1)J=-2 pi^*F0.                                                   (1)

This is an equality of meromorphic functions, proved on the dense ordinary locus.

## The original Cartier class and a compact wild differential

Use throughout the original Neron normalization: if h was written for the newform with a_1=1, multiply it and e_F by the same Manin constant c_E defined by phi^*omega_E=c_E f dlog Q_Tate. This is a fixed unit at the study primes. With that convention the function F0 here is the original full indexed primitive F_native=sum I_i h(A/i) on X. One direct check uses the Tate expansions on Y. On the unmarked target the normalized h=Theta_Katz^{p-2}f/A_Hasse^p (with the characteristic-p holomorphic-weight operator in its numerator) has expansion sum_{p not dividing n}a_n Q^n/n. For each etale or multiplicative q-degeneracy, pullback substitutes an actual root of unity times Q^{1/q} or Q^q and multiplies the differential coefficient by 1/q or q, respectively. The operation Theta^{p-2} on that pulled-back coefficient contributes the inverse scale modulo p because these factors are p-units; the root of unity is retained. Thus the weight-zero function is exactly h pulled back by that same degeneracy. The same argument works in the full tame cusp coordinates by keeping the common cusp width. Applying the q-expansion principle on every component gives the equality; the original normalizations have zero constant at the cusps. In particular dF0 is holomorphic with the original Cartier class e_F in H^1(X,O). Equivalently the coefficients a_{pn} are zero modulo p before all prime-to-p pullbacks because a_p=0, so Theta F0 is precisely the original differential.

Take e_{desc((gamma-1)J)} to mean the Cech class of the pth roots of the polar parts of the descended difference in (1). These polar parts have pth roots because its differential is holomorphic. By (1),

  e_{desc((gamma-1)J)}=-2 e_F.

The factor -2 lies in the prime field and is unchanged by the semilinear inverse Frobenius in this construction. The same [integral old-orthogonal differential s previously produced on X](R1084-integral-old-orthogonal-differential.md) by the genuine q-torsor trace (choose P(t)=(sigma-1)e_i and s=pi_{q,*}t) therefore satisfies

  < e_{desc((gamma-1)J)}, s > = -2 < e_F,s > != 0.

This is the pairing on the original f-block and actual indexed maps. There is also a true regular differential upstairs detecting its pullback. By Katz--Mazur, Arithmetic Moduli of Elliptic Curves, Corollaries 12.6.2 and 12.7.2 (https://math.bu.edu/people/jsweinst/AWS/Files/KatzMazurArithmeticModuli.pdf), pi is a degree-p cyclic Galois cover of proper smooth curves, ramified totally above each supersingular point, on each connected geometric component after the indicated tame quotient. If a global section of pi_*O_{X'}/O_X has local lifts g_i then (gamma-1)g_i glue to a global regular function upstairs, hence a constant. Evaluating at a fixed point above a supersingular point gives zero. The lifts are then invariant and descend, so the global section was zero. The cohomology sequence gives injectivity of pi^*:H^1(X,O)->H^1(X',O). By Serre duality the trace on regular differentials is onto. Choose s' with pi_*s'=s mod p; away-Hecke equivariance permits projection to the same generalized block. Then

  <pi^*e_{desc((gamma-1)J)}, s'>=-2<e_F,s> !=0.

On components where F0 is nonzero the function -J/(2F0) satisfies gamma(t)=t+1. It generates the actual degree-p extension there and t^p-t is downstairs. This does not provide a global Serre--Tate parameter, a holomorphy assertion for dJ, or an evaluation of the Serre pairing by a single CM point. Both M0 and M1 are actual point readings at the specified complete-packet center; their simultaneous vanishing remains compatible with the nonzero Serre pairing just proved until an independent arithmetic specialization or an admissible trace calculation supplies a bridge.


## 源定理和下降的精确范围

Howe §7, Theorem 7.1.1 additionally identifies the integral action of continuous functions on Z_p with their coefficientwise multipliers at every cusp; it supplies a second check of the divided multiplier used here. Its §6.4 explicitly excludes a global Serre–Tate coordinate. Only Theta and the finite-level meromorphic functions above are global. Katz–Mazur Corollary 12.6.2 gives the smooth, connected Igusa cover and total ramification at supersingular points; Corollary 12.7.2 supplies the smooth compactification and cusp behavior. The indicated full tame frame makes the base moduli problem fine; the original q-Sylow action is free for the study primes, so its quotient retains these properties. The pullback-injectivity proof uses the supersingular fixed point on each proper connected component, not an assertion that a degree-p trace is invertible.

The actual valuation tests of the original mixed source force both M0 and M1 to vanish under bad. This result has not shown that a Serre pairing is a complete class-group point-value trace, nor that an arbitrary detection differential is one of the allowed arithmetic readers. Those are separate remaining requirements.
