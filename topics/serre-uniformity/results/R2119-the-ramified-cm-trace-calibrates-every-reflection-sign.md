# Calibrating a reflection sign by the CM trace of its own discriminant

Use [the 1728 collision theorem](R2119-two-independent-characters-at-every-gaussian-mark-and-the-1728-sieve.md) and [the quartic ray theorem](R2119-the-quartic-ray-character-of-the-actual-1728-obstruction.md), at $p>73$ with $p\equiv1\bmod8$. Write $D_0$ for the common rational divisor of degree one and $\psi$ for Kummer evaluation against the unique rational point of order two. For any prime
$$
                   r\equiv3\bmod4,\qquad (r/p)=-1
$$
put $L_r=\mathbf Q(\sqrt{-r})$, $h_r=h(-r)$. The prime $p$ is inert in $L_r$. Write $Z_r$ for the rational degree-$h_r$ divisor of maximal-order CM points for $L_r$, with canonical normalizer marking. Its degree is odd by genus theory.

**Theorem (proved).** At a place over $r$ the reduction of $Z_r$ as a formal divisor modulo two is the **distinguished** marked point $Q_{b_r}$ of the 1728 theorem. This includes $r=3$, using the definition by Frobenius on $E_i:y^2=x^3-x$. Consequently
$$
       s_p(r)=\psi([Z_r-h_rD_0])(r).
$$
In particular for any two such primes $r,r'$, using any of the allowed characters of the ray theorem,
$$
 w_p(r)w_p(r')=(-1)^{\delta_r+\delta_{r'}+\epsilon_r+\epsilon_{r'}}.    \tag{1}
$$
Here $\delta_r$ is the rational supersingular bit of [the two-point theorem](R2119-the-dyadic-kummer-character-of-two-rational-points-and-integral-collisions.md) at the unique Frobenius-fixed CM class of $Z_r$ above $p$, and $\epsilon_r$ is its real bit at the unique real CM class. The same shared choices of origin and reference cusp are used at the two primes. If $r=3$, $Z_r$ is the single rational CM point of invariant zero.

## 1. Reduction at the ramified prime

The CM orbit is the ideal class torsor, with ring class field the Hilbert class field of $L_r$. At $r$ the inertia subgroup over $\mathbf Q$ has order two on that field, since the Hilbert class field is unramified over $L_r$. Its generator acts on the class torsor by inversion followed by translation, and has exactly one fixed class by oddness. All other pairs reduce to identical points, since inertia is trivial on the residue field. The fixed class has good potential reduction and it suffices to identify the reduction and marking of this one class.

Take first $r>3$. Let $\sigma$ in inertia lift the reflection just described. It fixes the singular modulus and negates $\sqrt{-r}$. For any curve $A$ of this fixed invariant and the CM endomorphism $\alpha=\sqrt{-r}$, any isomorphism $A^\sigma\to A$ conjugates $\alpha^\sigma$ to $-\alpha$, as is seen from the differential eigenvalue in characteristic zero. After a finite local extension take good models. The isomorphism extends and induces an automorphism of the same geometric reduction since $\sigma$ is in inertia. The resulting automorphism negates the reduced endomorphism by conjugation. The endomorphism is nonzero of degree $r$. Its two signs are distinct, so the projective automorphism group must have even order. In characteristic $r>3$ this forces invariant $1728$.

Identify the reduction with $E_i$. The reduced $\alpha$ is purely inseparable of degree $r$, since its square is $[-r]$ and this fibre is supersingular. Thus $\alpha=v\pi_r$, where $\pi_r$ is the arithmetic Frobenius endomorphism on the indicated model and $v\in\{\pm1,\pm i\}$. The endomorphism $(\alpha-1)/2$ is integral by the maximal-order hypothesis. Consequently $\alpha$ acts trivially on the 2-torsion. All of $E_i[2]$ is rational over $\mathbf F_r$ and $i$ acts nontrivially on it, so $v=\pm1$. The specialized marked Cartan is therefore exactly the one defined by $\pi_r$, which is nonsplit and regular on $p$-torsion because $(-r/p)=-1$. This is $Q_{b_r}$.

At $r=3$ the curve $E_i$ has invariant zero and has the automorphism $u:(x,y)\mapsto(x+1,y)$ of order three. It is defined over the prime field, hence commutes with $\pi_3$. The reduction of the maximal CM mark for $L_3$ is determined by the order-three automorphism subgroup, unique in the geometric projective automorphism group $S_3$. Since $p\equiv2\bmod3$ here, this automorphism defines a nonsplit Cartan. Its Cartan contains $\pi_3$ and is the distinguished one as before.

These arguments identify the formal reduction modulo two. The difference of the full reduction and the distinguished point is twice a divisor defined over the residue field, since all coefficients are even and Frobenius invariant. Subtracting $h_rD_0$ and applying Kummer evaluation yields the assertion by good reduction, since $r$ is odd.

## 2. Comparing the two bits

The rational Kummer class of $Z_r-h_rD_0$ belongs to $\{1,-1,p,-p\}$. Its sign at $r$ is therefore the same as at every reflection prime. In the comparison of the two classes for $r,r'$ we may instead evaluate $\psi([h_{r'} Z_r-h_r Z_{r'}])$, since the degrees are odd. The ramification bit at $p$ is read on the mod-two Frobenius quotient. All non-fixed CM classes cancel there in pairs, and exactly one class survives from each orbit by inertness and oddness, as in [the odd-class CM trace theorem](R2119-no-missing-dyadic-eisenstein-lift-for-any-rational-source.md). Thus the bit is $\delta_r+\delta_{r'}$. The same argument at infinity uses connectedness of the real Jacobian identity component: conjugate pairs contribute norms from complex Jacobian points, which lie in the identity component and are divisible by two over $\mathbf R$. More explicitly choose a real cusp as basepoint and subtract the matching degree times that cusp for each orbit. The surviving real classes are compared by the endpoint rule, giving $\epsilon_r+\epsilon_{r'}$. This proves (1), since the sign comparing $s_p$ with $w_p$ cancels.

## 3. Including three in the actual integral assertion

Suppose now that $j$ is integral for an actual non-CM source $P$. Use [the integral sign theorem](R2119-the-integral-sign-field-and-all-prime-divisors-at-the-gaussian-fibre.md) for the sign $\eta$. If $p\equiv1\bmod24$, the Cartan field is unramified at three. Indeed the decomposition image lies in the square-determinant normalizer, whose rotations have odd order $(p+1)/2$ prime to three. The wild inertia image is trivial. A nontrivial Cartan sign on inertia would require a tame reflection, which is self-normalizing there, forcing a projectively scalar Frobenius lift. Its degree-three trace cannot satisfy $a^2\equiv12\bmod p$ with $|a|\le2\sqrt3$.

Suppose $p\equiv17\bmod24$ instead. Then three is a reflection prime. If it ramifies in the Cartan field, its projective inertia contains a reflection, so the good geometric reduction must have invariant zero in characteristic three, since all other invariants have only scalar automorphisms. Identify it with $E_i$ so that a transposition of projective inertia is the image of $i$. This is possible because the geometric projective automorphism group is $S_3$. The transported marking is $Q_D$ for a nonsquare $D$. These marks remain distinct even over $\overline{\mathbf F}_3$: if the stabilizer in $S_3$ is the whole group there is nothing to check. Otherwise its only involution is $i$, so a conjugator between two such marks would centralize $i$, hence belong to $\langle i\rangle$. The Frobenius $\pi_3$ preserves the projective $i$ and must preserve this particular mark because its coarse point is rational. Thus $D=\pm b_3$.

A Frobenius lift on the potential good model acts by $v\pi_3$ for some projective automorphism $v\in S_3$ preserving the same mark. Its binary sign is that of $v$, since all $E_i[2]$ is rational. The Cartan sign of $v$ is also its permutation sign, by the inertia calculation for the individual automorphism orders in the integral sign theorem. Thus $\eta(3)$ is exactly the Cartan sign of $\pi_3$, giving $D=\eta(3)b_3$ as at the other reflection primes. The two-isogeny identity is still valid by specialization at three, including its sign comparison. This proves the reflection rule at three itself.

For example take $D_0=Q_0$, the rational CM point of invariant zero. Then $s_p(3)=1$ in multiplicative notation. For any reflection prime $r$ ramifying in the actual integral Cartan field, including three when applicable, one has
$$
 \frac{w_p(r)}{w_p(3)}
      =(-1)^{\epsilon_P+\epsilon_{Q_0}+\delta_P+\delta_{Q_0}}
                              \,\eta(3)^{(p-1)/8}.
$$
Indeed the rational sign on the right is constant at every reflection prime, and $\eta$ is trivial or the sign of $-1$ by the integral sign theorem. In particular if three ramifies then every other reflection divisor must share the sign of three.

More generally fix one reflection prime $r_0$ and use $Z_{r_0}$ as reference. For every reflection prime $r$ ramified in the integral sign field,
$$
 \frac{w_p(r)}{w_p(r_0)}
    =(-1)^{\epsilon_P+\epsilon_{r_0}+\delta_P+\delta_{r_0}}
                                            \eta(r)^{(p-1)/8}.
$$
This follows by evaluating the degree-zero divisor $h_{r_0}P-Z_{r_0}$ at $r$ and using §2 and the two-isogeny orientation rule. No rational point of invariant zero is needed for this version. It also holds at the extra even-multiplicity reflection primes in §4 of the integral sign theorem, since there the same oriented mark is forced.
