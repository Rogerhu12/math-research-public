# R1 — All-shell invariant direct limit and effective pure ordinary lifts

Status: proved intermediate result, not a Sha finiteness theorem. Keep the actual physical Fourier packet, signed coefficients, uniformizer, weight-zero variable t, and study prime assumptions of GPT62-ShaPair-f6c28d71-20261207 R1 (18fdfe5da072d072dd8a93d6ec494ec8dd07d7ce), sections 1–2, and R2 (932020a39e6386af3bd5507aa01d38eb1682e921). In particular use the proved all-shell characterization of its physical lattice, not merely the unit shell. O is the unramified coefficient DVR, F=Frac(O), p>=5, T_e=c_e(1+p Z_p), c_e=p^((p-1)e). V_k is the degree <=k space over F modulo constants, L_k its true physical lattice, S P(t)=P((1+p)t), and A_k=(V_k/L_k)^(S=1). Let D, alpha and c=(p-1)log(1+p)/p be as in that R1.

## 1. Exact shell coordinates

There are injective maps A_k -> A_(k+1) since L_(k+1) intersects V_k in L_k. Put l(u)=log(u)/log(1+p) on 1+p Z_p. The map

    h_e([P]) = P(c_e(1+p))-P(c_e) mod O

induces an isomorphism

    colim_k A_k = direct sum_(e>=0) F/O.                 (1)

The shell coordinates are exact, not asymptotic. For invariants, S P-P has integral differences on each shell, so its class as a function on that shell modulo O is constant. Telescoping over powers (1+p)^m, for every integer m, gives

    P(c_e u)-P(c_e) = h_e([P]) l(u) mod O.               (2)

This extends from powers to all units in 1+p Z_p by continuity (F/O is discrete). All h_e vanish for sufficiently large e because P(c_e u) tends uniformly to P(0). The kernel is zero by the actual all-shell characterization. Conversely a polynomial satisfying (2) on all shells is invariant, since l((1+p)u)-l(u)=1. Surjectivity is supplied by the following effective construction, not by an assumption of approximation in the physical lattice.

## 2. Explicit integral lifts at arbitrary precision

Fix integers a>=1 and e>=0. Define

    N=a+ceil(log_p(2a+2)), d=1+floor(log_p N),
    r=ceil((a+d)/(p-1)), n=N+r, A=a+d+n.

Construct H_e in F[t], integral on every T_j, with H_e(c_e u)=l(u) mod p^a for all u in 1+p Z_p, and H_e=0 mod p^a on every other T_j. Its degree is at most

    K(a,e)=n+A sum_(v=1)^e (2p)^v.                     (3)

In particular K(a,0)=n=(p/(p-1))a+O(1+log_p(a+1)), with an absolute implied constant. Thus pure ordinary D can be realized at arbitrary depth a in degree almost a, without using any higher-shell Frobenius correction.

For the construction choose nonnegative integers m_j (j=e-1,...,0 in that order) by

    m_j=a+d+(p-1)(e-j)n+(p-1) sum_(j<i<e)(i-j)m_i.

Set W(t)=prod_(0<=i<e)(1-t/c_i)^(m_i). With u=t/c_e, form the Taylor expansion at u=1 of

    l(u) u^(-r) W(c_e u)^(-1).

Let T_N(u-1) be its truncation through degree N and put H_e(t)=W(t)u^r T_N(u-1). All factors other than l have integral Taylor coefficients: u^-r is binomial integral and c_e/c_i is divisible by p for i<e, so (1-(c_e/c_i)u)^(-m_i) has integral Taylor coefficients at 1. The degree-b coefficient of the product, for b>=1, has valuation at least -1-floor(log_p b), because l has coefficients (-1)^(b+1)/(b log(1+p)). Its constant coefficient is zero. For b>N, b-1-floor(log_p b)>=a. Indeed for b<=2a+2 use floor(log_p b)<=ceil(log_p(2a+2)), and for b>2a+2 use floor(log_p b)<=(b-1)/2, which follows from p^v>=2v+1. Consequently the omitted tail vanishes mod p^a on 1+p Z_p. W(c_e u) and u^r are units there. Thus H_e has the prescribed value at T_e.

In the monomial basis in u, u^r T_N(u-1) has coefficients in p^-d O, degree <=n, and is divisible by u^r. On T_j for j>e all factors of W are units and v_p(u)>=(p-1); the valuation of H_e is at least r(p-1)-d>=a. On T_j for j<e the factor indexed j in W has valuation at least m_j; earlier factors are units and later factors have valuation exactly -(p-1)(i-j)m_i. The other polynomial has valuation at least -d-(p-1)(e-j)n. The chosen m_j make the total >=a. This proves the assertion on every shell (also H_e(0)=0).

For the degree bound put B=2p. Inductively m_(e-v)<=A B^v: the source term a+d+(p-1)vn is <=A[1+(p-1)v]<=A B^v/2; the remaining sum is bounded by A B^v (p-1)sum_(w>=1) w/B^w < A B^v/2. The latter inequality follows from (p-1)B/(B-1)^2<1/2. This proves (3). The formula for n follows from its definition. For e=0 no W or m_j occurs.

By the actual all-shell characterization H_e belongs to L_K. Moreover H_e/p^a has differences (2) with h_e=1/p^a and all other coordinates zero, so is invariant. For any finite set of shell coordinates of order dividing p^a, choose lifts b_e in O of p^a h_e and take sum b_e H_e/p^a. This has degree at most K(a,E) if the largest shell index is E. This proves surjectivity of (1), and the explicit finite-degree saturation of every finite support, finite-depth coordinate box.

## 3. Actual full Fourier expansion and both original marks

Let [P] be killed by p^a and choose b_e in O with h_e=b_e/p^a mod O (only finitely many nonzero). Applying the actual own-p reindexing in f6 R1 section 2 at each norm p^v n_0, p not dividing n_0, gives the entire coefficientwise congruence

    Theta[p^a P] = gamma sum_e b_e alpha^e V_p^e D mod p^a,          (4)

where gamma=c p/log(1+p) is the unit converting the log(t)/p normalization of that R1 into l(t). Indeed on shell e the common unit factor in the two arguments cancels in the logarithmic difference, so its contribution at p^v n_0 is the original signed logarithmic difference at n_0 times alpha^v b_e when v>=e, and zero when v<e. This is exactly the coefficient of alpha^e V_p^e D at that index, because the original D has the same own-p unit-root multiplier on each lower shell. Constant contributions vanish in the signed pairs. This uses every own-p shell and is not a depleted identity. For H_0 (4) is pure gamma D mod p^a, at degree n from section 2.

For the ordinary meromorphic realization of (4), use Astra-ShaPair-053b0974-20261205, R186 supplement, blob d9f9aabee3bb032de97f3b4fc10959f017838f5a, `R186-supplement-both-original-markings-on-the-full-integral-frobenius-span.md`, especially “Lifting the Frobenius span” and “The two Néron-normalized rows.” Its normalized V is defined on the actual ordinary tame chart at every precision and agrees with V_p on q-expansions. Each finite sum in (4) extends after clearing some supersingular pole divisor at that precision; the same finite set of original marks is ordinary. We use its actual two normalized linear functionals, not a new residue test. The equal-weight q-expansion principle identifies the section in (4); changing a representative by L_k gives the same section modulo p^a. Increasing a gives compatible divided values. No uniform pole cap or short common Fourier cutoff is claimed.

On the fixed full-old ray of R186 where pi=1 mod its fixed m_0, the two actual Néron-normalized functionals on V^e D are barpi^(-e) times the corresponding original B_i=M'_i(0) for every e and precision. Thus the divided marked map on (1) is exactly

    (h_e) -> gamma (sum_e (alpha/barpi)^e h_e) (B_137,B_219)
          in (F/O)^2.                                             (5)

The product means multiplication by the integral B_i. It is independent of representatives. In particular the marked image on the p^a-torsion of the direct limit has length max(0,a-m), where m=min_i v_p(B_i) (m=infinity if both zero). The scalar sum is onto F/O and onto its p^a-torsion, since the e=0 coordinate is present, and multiplication by the pair B kills exactly the elements of order dividing p^m if m is finite. When B=0 the whole map is zero. All other shell coordinates can be removed from the scalar by subtracting their weighted sum in the e=0 coordinate. Therefore these genuine extra directions never give a second independent marked line on this ray, even at arbitrary depth. At fixed k, let b_k be the length of the scalar sum image of A_k in F/O. This image is a finite cyclic O-module, and its marked image has length max(0,b_k-m); by the determinant computation in f6 R1 section 3, b_k<=k+v_p(k!), while b_k>=a whenever n(a)<=k by the pure lift. These are exact statements about the physical invariants and their ordinary realization. We do not assert that the full global finite-degree comparison lattice for arbitrary k has already been constructed or that its relative index equals this marked image without further comparison.

## 4. Completion boundary

This extends the first-shell Smith classifications to an exact direct-limit description and effective pure D lifts at all depths. It explains why continuing to enumerate shell factors on the full-old ray alone cannot supply a second independent marked coordinate; the original B_i remain the only nonzero source there. The remaining problem is the true across-p nonvanishing of at least one original usual witness (or the original C_q nonzero in every finite-prime-excluding progression, as in 93e06dda R5), not the existence of high-precision physical invariant classes. No new successful study prime, no height saving for a joint CRT mask, and neither Sha goal are established. No auxiliary-field or altered local-condition statement is substituted.
