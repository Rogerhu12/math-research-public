# A genuine divided point from the same two whole X2 labels

**已证明（2026-11-30）。** 同一个原 mixed 饱和点与真第二纯轴的完整 $X_2$ 底标相等，给出一个无条件的 $U$ 上真除点。其下一底标下降到 $K$；通常支可再次除，非通常支保留为真实 ramified WC 类。

Inputs: [the exact original mixed point lattice](R1084-the-original-integrated-orbit-and-exact-mixed-point-lattice.md), [the one-sided full point lattice](R1084-the-original-one-sided-integrated-axis-and-full-point-lattice.md), and [all true finite first tests](R1084-the-original-one-axis-norm-class-and-all-finite-first-tests.md). Source checkpoint: 086e6cbe5596f2ef2c555dc5e265b6b400b1d1596df2903fbc4b40e081607b93. The compact $v_1$ is a Selmer vector; $g=(t-1)v_1$, as specified below, is an actual point coordinate.

Use the original E=389a1 two-block plane under the bad-prime hypothesis, and the previous complete integrated Heegner orbit and its one-axis norm obstruction. Write n=p^m, s,t for the generators, x=s-1 and y=t-1, C0=U^<t>, C1=U^<s>. Set R'_s=Z_p[s]/(N_s), R'_t=Z_p[t]/(N_t). Shrink the original comparison precision by any fixed multiples of m used in the earlier documents. The auxiliary primes and original calibrated secondaries may be chosen deep enough in advance. In particular take their final comparison precision D>2m. For the integral polynomial U_s=(N_s-n)/x and its analogue U_t use the actual double-kernel point Z congruent to xy w_L from the original full source. The true saturated mixed point

    Q = U_s U_t Z/n

was obtained in the mixed orbit calculation. On the pure second-block tower choose its actual compact generator v1, with N_t v1=res X2, and g=y v1. The latter lies in the genuine Mordell--Weil norm-zero lattice over C1. We construct a new integral joint point, and determine the exact descent alternative for its next finite coordinate.

## Equality of the two bottom coordinates over C0

For T in the actual ker(N_t:M_U->M_U), let theta(T) be its t-augmentation isogeny Kummer in H^1(C0,E[n]). It is the divisible socle element of the true norm kernel over C0 (all its rational faithful components are point-generated). Its restriction to U is the ordinary finite n-Kummer of D_t T, where D_t=sum_(i=0)^(n-1) i t^i and y D_t=n-N_t. This follows directly by dividing T by y as a rational cocycle on the norm-zero representation, where y^(-1)=D_t/n, then evaluating the actual diagonal n-torsion over U. In particular theta(T)=0 if and only if T belongs to y ker N_t M_U. The forward direction follows by dividing D_t T by n as a completed point: vanishing of its n-Kummer over U gives actual divisibility there, and its rational quotient is still killed by N_t. Restriction on finite cohomology here is injective by E[n](U)=0.

In the original full field L, with precision at least n after true division by n, we have

    Q = (N_s-n)(N_t-n)w_L/n
      = n w_L - N_s w_L - N_t w_L        modulo n M_L.

Indeed N_sN_t w_L=0 through the larger working precision. All operands are taken on the same actual full Heegner point. Apply D_t, noting that D_t N_t=binom(n,2)N_t is zero modulo n. Then D_t Q is congruent to -D_t N_s w_L. This last complete moment reads one unit times res X2_n in the finite Kummer group over L. It is the genuine binomial second term at the R1 mark: weighting the t-exponent of a group coefficient of F by its representative modulo n yields exactly the sum of the binomial(i_l,2) terms in R1 with every other true factor retained, modulo n. On the other hand D_t g=(n-N_t)v1, so its n-Kummer over U is -res X2_n. The latter statement is equality under the actual compact-lattice reduction and Kummer on the genuine point D_t g. Finite coefficient restriction from C0 all the way to L is injective. Thus there is an actual p-adic unit c, chosen to lift the common calibrated residual scalar modulo n with its sign, such that theta(Q)=c theta(g). A different higher lift of this same unit gives the corresponding legitimate choice below.

The preceding equality gives the genuine integral point

    P=(Q-c g)/y = D_t(Q-c g)/n  in ker N_t M_U.

This is a division in the Mordell--Weil lattice of U, not just a rational decomposition into characters. Applying N_s, and using g in C1 and N_s Q=0, gives N_s P=-c n g/y in the rational t augmentation over C1. Likewise xQ=-U_t Z because N_s Z=0 and xU_s=N_s-n, while xg=0. Hence

    xP= n Z/y^2.

For p>=5 the element n/y^3 is integral in R'_t: expand N_t(y)=sum_(i=0)^(n-1) binom(n,i+1)y^i. For i+1<=p-1 its coefficients are divisible by n, and the quotient of the initial constant coefficient by n is 1. The corresponding initial polynomial is a unit in the local order R'_t. The remainder is divisible by y^(p-1), so n belongs to y^(p-1)R'_t. This argument treats all character orders together and does not clear a different denominator on each faithful quotient. It now follows that xP belongs to y M_mix. Therefore x theta(P)=theta(xP)=0.

## Descent and the actual next division alternative

The finite class theta(P) is fixed by s on C0 and thus restricts from a UNIQUE a in H^1(K,E[n]); inflation-restriction has both end obstructions zero since E[n](C0)=0. It comes from the actual t-bottom, so a is transverse at every prime of R1 (C0 splits there). Away from R0, R1 it has the true usual conditions, including the prescribed split study/bad places and unramified good descent. At R0 the t-structure over C0 is finite, but C0/K is totally ramified there. This alone does not declare a usual over K. In all cases its restriction to U is the Kummer of the actual point D_t P.

If a is usual everywhere over K, its image in the original usual Sha must belong to the previously proved entire split plane, because that image dies in U. Subtract the two actual finite X1_n,X2_n classes to obtain a Kummer of an original K-point. The completed positive Mordell--Weil lattice has basis given by the two calibrated rational points, and its negative part is generated by Z. Since a is then both finite and transverse at every R1 prime it is locally zero there. All three protected classes are already zero there. The two genuine gauge readings on the positive point span are independent, and give injection through n by their deep two elementary divisors. Thus the two positive point coefficients vanish modulo n. This leaves only a combination of X1_n,X2_n,Z_n.

Every t-bottom supplied by an actual point of the t-norm kernel, including theta(P), is in the left kernel of the global first pairing B_t. For these three restricted base classes the pairing with v0 detects just the Z coefficient (in either order). This can be seen by compatibility of the full local-invariant sum with restriction and corestriction: B_(U/C0,t)(v0,res T)=B_(C1/K,t)(cor_(C0/K) v0,T)=B_(C1/K,t)(X1,T). Concretely the t-character is the same after restriction, the coefficient norm on the first true slot is the ordered sum of its C0 conjugates, and corestriction of local cup products satisfies the projection formula; summing all places above each prime matches the invariant over K. The usual local Kummer lifts commute with norm, and the R1 places are split in C0. This argument applies to the three protected usual T here, all locally zero at R1. The expression is symmetric on these two actual protected inputs by the Weil-cochain switch. The two positive entries vanish by c-anti-invariance, while the entry for Z is precisely the nonzero calibrated unit at the designated R1 prime. Thus if a is usual, it belongs to the span of X1_n,X2_n without a remaining Z term.

Both labels can actually be removed by mixed points. The X2 label was just found on Q. Write z0 for the true C0 generator from the one-sided integral theorem, normalized by N_t z_s=x z0 for the corresponding one-sided point z_s. Then theta(y z_s) is -x z0 at coefficient n. The point y z_s lies in the simultaneous norm kernel since z_s has s-norm zero. Its s-orbit therefore supplies the entire x^2 W, where W=(Z/n)[s]v0. One also has res X1_n=N_s v0 in x^2 W, since the constant and linear coefficients of N_s(1+x) are n and n(n-1)/2. All two required original labels consequently occur as t-bottoms of genuine elements of M_mix. If a is usual, subtract the resulting Q_old in M_mix from P and use theta(P-Q_old)=0. This gives a second genuine division

    P2=(P-Q_old)/y in ker N_t M_U,
    N_s P2 = -c n g/y^2.

Alternatively a is a finite-coefficient original K-class with nonzero local singular part at some genuine R0 or R1 prime, whose WC class nevertheless dies over U. A point Kummer is usual at every place, so any such a has nonzero WC image. This alternative is not identified with a nonzero Sha class. Nor does the present argument assert arbitrarily many further divisions after P2. It gives one unconditional new true divided point and a test with the stated two outcomes. It does not prove finiteness of the original usual Sha for infinitely many primes.
