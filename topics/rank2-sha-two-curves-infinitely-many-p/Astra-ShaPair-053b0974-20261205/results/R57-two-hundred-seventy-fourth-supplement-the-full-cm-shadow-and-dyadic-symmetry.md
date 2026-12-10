# R57, Supplement 274: the full original CM shadow and dyadic symmetry

**Status: proved intermediate integral and symmetry comparison. Both original completion targets remain open.**

Use the marked $X,x,G_d,\omega_d,v$ of the fixed-morphism and supersingular-residue notes, with $d=137,219$, and the reference $G_0$ for $E_1$. All assertions about primes concern the same sufficiently large split ordinary study range. The Hodge-slope parameter $v$ differs from the complex disk coordinate $(\tau-i)/(\tau+i)$ by one fixed nonzero scalar; $v=\log(1+U_p)/C_p$ in the ordinary Serre–Tate disk, $C_p$ a $p$-unit. Let $b=\psi_1(\chi_D\circ N)$, $D=137,-219$, $q=b/b^c$, and $\xi_0=q^{-1}$ with its *complete dyadic part*. Write $\pi_b=b(\mathfrak p)$ for the nonunit Frobenius root and $\epsilon_b=\pi_b/p=\bar\pi_b^{-1}$ for the $p$-adic unit used in the preceding note. Put
$$
 G_d^*\omega_d=\sum_{n\ge0}c_{d,n}v^n\,dv,\qquad
 Y_d(v)=\log_{\omega_d}(G_d(v)-G_d(x))
                  =\sum_{j\ge1}c_{d,j-1}v^j/j .
$$

**The ratio is unnecessary on all positive indices in the same tame component.**
For every integer $n>0$ divisible by $p-1$ the integral reference measure satisfies
$$
        n!c_{0,n}/C_p^{n+1}
        =\int y^n\,d\mu_0(y)
        \equiv\int_{\mathbf Z_p^\times}d\mu_0(y)\not\equiv0\pmod p .
$$
The last nonzero mass in the common positive frame was obtained from the genuine split Kirillov quotient $(1-1/\bar\pi)(1-\pi/\bar\pi^2)$, the fixed nonzero unramified differential and the integral Serre–Tate unit. This is the assertion about the *undivided derivatives* $n!c_{0,n}$; $c_{0,n}$ need not be integral for $n\ge p$. At every such $n$, weight $k=1+n$ lies in the same old character component. The two-rank-one Katz factors have identical periods, gamma factors and study factors up to units as in the fixed-morphism note. Each omitted old factor is an integral unit throughout this component, by its nonzero constant and its fixed Gaussian angular powers. The source comparison thus has the sharpened form
$$
         v_p(n!c_{d,n})
             =v_p\!\left(\Theta_d(D_0(\gamma)^n-1)\right).               \tag{1}
$$
Simultaneously inverting the branch gives the same valuation comparison with the corresponding choice of $\Theta_d$. If the original order of $\Theta_d$ is $r_d\ge1$, all these fixed-source moments have valuation at least $r_d(1+v_p(n))$. The proof uses the reference measure at every index and therefore has no hypothesis about nonvanishing of a reference complex value in these weights.

**The weight-zero CM shadow in characteristic zero.** For the original normalized CM newform $f_b=\sum a_mq^m$, the ordinary companion on its $p$-adic CM family has the exact Tate expansion
$$
 {\mathcal G}_{b,p}(q)=
      \sum_{p\nmid m}\frac{a_m}{m}\sum_{j\ge0}\epsilon_b^{\,j}q^{mp^j},
 \qquad \theta{\mathcal G}_{b,p}= f_b-\bar\pi_b V_p f_b .              \tag{2}
$$
Here $V_p f(q)=f(q^p)$ and $\theta=q\,d/dq$. To check the second identity, the right-hand coefficient at $mp^j$ is $a_m\pi_b^j$ by the split Euler polynomial. The $p$-depleted weight-zero theta family is obtained by summing the conjugate inverse of $b$ on the appropriate ordinary ideals; equivalently use the following classical congruences, which also give all its coefficients without a formal weight specialization. For $h\ge1$, $N_h=(p-1)p^{h-1}$, let $g_h=\theta_{b^{N_h-1}}$ of weight $N_h$ and $E_{p-1}$ the normalized level-one Eisenstein lift of the Hasse invariant. Its Fourier expansion is $1\bmod p$, by the ordinary Bernoulli denominator formula. On the ordinary integral curve,
$$
        {\mathcal G}_{b,p}\ \equiv\  {g_h\over E_{p-1}^{\,p^{h-1}}}
                                                      \pmod {p^h}.      \tag{3}
$$
Indeed $b(\mathfrak a)^{N_h-1}\equiv b(\mathfrak a)^{-1}\pmod {p^h}$ at every ideal away from the chosen split factors, since its value belongs to $\mathbf Z_p^\times$. Sum over conjugate ideals to obtain $a_m/m$ for $p\nmid m$, including the actual old imprimitive conventions. On the $p$-power part the nonunit root has valuation $N_h-1\ge h$, while the unit root is $\bar\pi_b^{N_h-1}\equiv\epsilon_b\bmod p^h$. Raising $E_{p-1}$ to $p^{h-1}$ gives series $1\bmod p^h$, and its denominator is invertible on the ordinary locus. The characteristic-zero integral function with (2) is already furnished there by the original CM Frobenius difference (4) in the supersingular-residue note, multiplied by $-\epsilon_b^{-1}$ and the inverse of the fixed new differential normalization. The expansion principle over $\mathcal O/p^h$, or successively reduction modulo $p$ and $p$-torsion-freeness in the integral formal curve, therefore gives (3) on each relevant component. Overconvergence can alternatively be seen in the actual canonical-subgroup strict neighborhood for the Frobenius primitive; for the integral conclusions only the entire formal ordinary locus from (3) is needed.

For the fixed sum of old maps set $H^{\rm sh}_{G}=-\epsilon_b^{-1}\Delta_G$, where
$$
        \Delta_G=p^{-1}\log_{\omega_d}(G^\sigma\circ\Phi-[\pi_b]G).
$$
Its reduction was identified with a genuine modular rational function with simple supersingular poles in the previous note. Equations (2) and (3) describe its characteristic-zero input, with the same old translates, CM endomorphisms, and fixed Néron factors. They are pulled back through genuine tame correspondences. A denominator pulled back from a lower-level curve need not be the same lift of Hasse as a separately chosen Eisenstein series higher up. Use each corresponding pullback in (3), which is all that congruence requires. The positive Frobenius maps prime-to-$p$ $p$-divisible group data functorially on every such branch.

At $x$, $\Phi^*v^\sigma=pB_pv$ with $B_p$ a unit. Subtracting the value at $x$ gives the identity of genuine $p$-adic analytic germs
$$
      H^{\rm sh}_G(v)-H^{\rm sh}_G(0)
           =Y_d(v)-\pi_b^{-1}Y_d^\sigma(pB_pv).                         \tag{4}
$$
The coefficient of $v^j$ on the right is $y_j-\pi_b^{-1}(pB_p)^j y_j^\sigma$, $y_j=c_{d,j-1}/j$. Since the Frobenius action on the coefficients and normalized base point is isometric, for every $j\ge2$
$$
  v_p([v^j](H^{\rm sh}_G-H^{\rm sh}_G(0)))=v_p(c_{d,j-1}/j).          \tag{5}
$$
This holds also when the coefficient is zero. The semilinear correction raises valuation by $j-1$ on that degree, irrespective of the factorial denominator. Thus (4) can be inverted on the ramified zero-constant, zero-linear germ, coefficient by coefficient by a convergent geometric series of these Frobenius operators. For $j=p$, (3) even gives the same digit to any precision $p^h$: first subtract the Taylor polynomial of degree $e_x(G)-1$ in the *algebraic* parameter $t$ from the integral approximation to $H^{\rm sh}_G(t)$. This agrees with the true nonconstant germ to the same precision, because all these lower terms vanish identically. Only the $p$-integral inverse $t(v)$ through $p-e_x(G)+1$ then enters the coefficient of $v^p$. Without subtracting the lower polynomial, a nonzero linear lift in $p^h\mathcal O$ could incorrectly be multiplied by a nonintegral inverse-coordinate coefficient of degree $p$.

**A fixed order-four old action.** The raw finite toric sum for the spherical-at-$p$ vector in the fixed-morphism construction gives the Taylor coefficient of its original complex disk differential at each weight $k\ge1$. Indeed one can take the one old torus subgroup in the kernel of the complete finite unit character and stabilizing the old vectors, independent of $k$. The cancellation condition on the weight at infinity holds for each $k$, and the old factors from each finite representative are literal $b_j^k$ for every $k$. The actual vector at $2$ was chosen by projection to the full compact projective torus character $\xi_{0,2}^{-1}$ (with the sign transported for the opposite period). This includes the ramified uniformizer class, not only the unit group. It is a compact projection because $K_2^\times/\mathbf Q_2^\times$ is compact. The local value of $\xi_{0,2}$ on $1+i$ has order four: the global principal idele has trivial character, all other finite factors on $1+i$ are trivial, and the complex value is $(1+i)/(1-i)=i$. A toric test against $\xi_0^k$ on this vector is therefore zero unless $k\equiv1\bmod4$, by changing the local variable at $2$. This is an equality of complex linear periods, without assuming a nonzero central $L$-value or a global sign for the incompatible tests. Consequently
$$
             Y_d(v)=v\,B_d(v^4),\quad B_d(0)=0,\qquad
             e_x(G_d)\equiv1\bmod4,\quad e_x(G_d)\ge5.                 \tag{6}
$$
The same support assertion holds for the reference primitive, with nonzero linear term. In the preceding divided-jet formula the inverse algebraic parameter is thus needed through $p-e_x(G_d)+1\le p-4$; the more generally valid connection bound through $p-1$ still applies independently.

This identity of analytic germs is an actual symmetry of algebraic maps. Let $\rho$ be the rational positive determinant Gaussian transformation fixing $i$ and acting by $\rho^*v=i v$, represented by multiplication by $1+i$ or its conjugate according to the disk orientation. Its projective order is four. Replace the congruence subgroup by the intersection of its four conjugates under $\rho$; this gives one further fixed finite-level cover on which the cyclic action is algebraic, after enlarging the fixed number field once. Then on the whole connected component one has
$$
                (G_d-G_d(x))\circ\rho=[i](G_d-G_d(x)).                 \tag{7}
$$
Indeed the invariant differential of the difference of these two maps vanishes on a disk by (6), hence identically. In characteristic zero a map to the elliptic curve with zero differential is constant, and the value at $x$ fixes it. Choosing the conjugate target CM embedding replaces $[i]$ by its inverse. For an assertion about the untranslated center one may also sum point values directly: the rational rotations that absorb $b_j^k$ fix $i$, so the value at $x$ is the unweighted full torus average of the old map. Multiplication by a dyadic torus unit $i$ permutes the points in the quotient (the archimedean stabilizer fixes the CM point); it multiplies the actual dyadic vector in ${\rm Hom}(J_X,A_d)\otimes\mathbf Q$ by $-1$. On representatives as maps of curves the additive ambiguity is a torsion constant: all the maps send a chosen cusp to torsion by the cuspidal divisor theorem, and each tame translate sends cusps to cusps. Hence the full average with cusp-normalized lifts is torsion. The identities (4)–(7) use the translated map and do not require this last point-value conclusion.

On the same cover one may average the differential with prescribed principal part at $x$ in (2) of the residue note against this order-four action. Because $p\equiv1\bmod4$, the principal part $dv/v^{p+1}$ lies on the $i^{-p}=i^{-1}$ eigenspace in an equivariant parameter. Such an algebraic local parameter can be obtained by averaging any étale parameter against the $i$-character, which preserves a nonzero linear term. In the normalization and characteristic-$p$ jet in use, this changes neither (7) nor the computed pairing after transporting coordinates. Alternatively retain the original $t$; the possible discrepancy in the unspecified $v$-coefficient of degree $p$ makes no contribution because the tested function is ramified. The product of the chosen differential with the nonconstant part of $H^{\rm sh}_G$ then has invariant residue under the cyclic action, so each orbit is counted with its actual multiplicity. This reduces the symmetry of the genuine supersingular functional. A single fixed functional on the two true eigencolumns can still vanish on both; (6) gives no supply of primes where this does not happen.

The ordinary split primes supply both the integral character $D_0$ of (1) and the canonical subgroup in (4). No statement here identifies the critical derivative with a single finite algebraic point logarithm, even though the value of (4) at a canonical lift is an elliptic logarithm of a Frobenius difference. Buium–Poonen, *Independence of points on elliptic curves arising from special points on modular and Shimura curves, II: local results*, Compos. Math. 145 (2009), Theorem 3.17(3), already gives the CM canonical-lift reciprocity Fourier series $-u f^{(-1)}_{[u]}$ and its residual Artin–Schreier equation; Remark 3.18 raises the issue of a direct rational-function proof. Here the actual CM theta form of weight $p-1$ identifies its reduced rational function, and (3) supplies every precision in the same fixed test maps. Their theorem does not give nonvanishing of the original divided $p$-coefficient.

## Dependencies and scope

The marked original morphism and the actual integral normalization are [R272](R57-two-hundred-seventy-second-supplement-the-fixed-ramified-morphism-and-first-ordinary-digit.md); the full original Frobenius primitive and its common residue are [R273](R57-two-hundred-seventy-third-supplement-the-original-companion-and-supersingular-residue.md). The Buium–Poonen priority stated above is in their [primary author text](https://math.mit.edu/~poonen/papers/local.pdf). Root read this entire proof, original SHA-256 65d2bc1a7a63c615cf136d877b48912e5933b5dae599a7238a8663d207aa0a2a, and global review independently checked the complete dyadic character, every-weight raw sum, fixed algebraic order-four action and principal-part ambiguity.

Equation (1) normalizes n!c rather than c at all positive n divisible by p−1. Its valuations are p-specific and concern that tame sector. The contraction (4) preserves the full ramified primitive; it does not turn one coefficient into an automatically nonzero value. The stronger e≥5 bound lowers the inverse-coordinate cutoff to p−4 and still leaves the required simultaneous residue-pairing nonvanishing open.
