# A single wild orbit at its first digit and a fixed complete unit reference

**会话核验：2026-11-30。** 接续[p³ 全谱及两物理轨](R1082-full-horizontal-p3-spectrum-and-two-physical-galois-orbits.md)。根核每条原特征线的首 λ₀ 位，以及固定 L₀ 的完整 Picard、实际 2/137 测试和同一物理单位归一；参照域没有替换待求的原 L 周期。

Use the two exact conductor-$p^3$ positive-sign systems, the genuine integral test vectors $Y_{t,+}$, and the original fixed $L=\mathbf Q(\sqrt{-2})$ toric data of (7), (11)–(15). Write $\zeta=\zeta_p$ and $\lambda_0=\zeta+\zeta^{-1}-2$, a uniformizer of the physical maximal real cyclotomic field over the chosen unramified base. This uniformizer has normalized $p$-valuation $2/(p-1)$; the notation is distinct from the prime used in $v_\lambda(t_p)$. For each $t\ne0$ a **single** full period, divided by $\lambda_0$, has first digit equal to $-t$ times the right side of (7). On the positive-density subray $(137/p)=1$ the same genuine system has a second complete imaginary-quadratic toric evaluation which is a unit for all sufficiently large study primes. Its field is fixed as $p$ varies. The subsequent use of (7) is still conditional on the indicated $v_\lambda(t_p)\ge2$.

## The individual first digit

Set $\varpi=\zeta-1$ and use any integer exponents representing $ar+(t/a)k$ in (11). Expansion to order two gives
$$
 K_t(r,k)\equiv(p-1)-[t]\lambda_0 [r][k]\pmod{\lambda_0^2}.
 \tag{16}
$$
In fact the sum of the exponents is zero modulo $p$, while the sum of their squares is $-2t r k\bmod p$ because $\sum a^2=\sum a^{-2}=0$ in $\mathbf F_p$ for $p>3$. The linear term therefore disappears and the quadratic binomial gives $-t r k$ in degree two. Replacing $\varpi^2$ by $\lambda_0=\varpi^2/(1+\varpi)$ proves the assertion first modulo $\varpi^3$. Both sides of (16) are in the maximal real field, so their difference has even $\varpi$-valuation and the congruence improves to $\lambda_0^2$. Formula (16) also holds when one coordinate is zero. All chart transports, stabilizer averages, reversal and the good projector are integral. Thus in the original three-path module
$$
 \mathcal P Y_{t,+}\equiv
 (p-1)\frac{h(w_a)+h(w)}2-[t]\lambda_0\mathcal P Z
                                      \pmod{\lambda_0^2}.          \tag{17}
$$
The complete $L$-period of the first term is zero, since both genuine old horizontal translates have the old vanishing. Therefore
$$
    \frac{P_{+,t}(L)}{\lambda_0}\equiv
              -t\,\mathcal T_{L,3}(\mathcal P Z)\pmod{\lambda_0}.
 \tag{18}
$$
This establishes the first digit for each of the two physical orbit representatives separately, including their relative opposite signs. It also proves the integrality of each divided period before taking a Galois idempotent.

## The complete comparison field

Let $L_0=\mathbf Q(\sqrt{-274})$. It has discriminant $-1096=-8\cdot137$. An actual embedding in the fixed Hamilton algebra maps $\sqrt{-274}$ to $15i+7j$. Its intersection with the Hurwitz order is the maximal order $\mathbf Z[\sqrt{-274}]$: a zero $k$-coordinate forces integral quaternion coordinates and $\gcd(15,7)=1$. In particular the test uses a genuine fixed global torus. Its local type at $2$ is that of $L$, since $137\equiv1\bmod8$. At $p$ it is split when $p=11\bmod56$ and $(137/p)=1$. This is a nonempty union of fixed prime-to-$p$ arithmetic progressions by the Chinese remainder theorem and quadratic reciprocity. The local character of the physically twisted model is trivial.

The fixed scalar $h$ on $E_{274}$ has a nonzero full toric period over $L_0$ with fixed tame test choices. Indeed the primitive base change factors at the center as
$$
                     L(E_{274},1)L(E_1,1).
$$
The second quadratic twist is isomorphic to $E_1$, since the quadratic parameter $274$ of the congruent-number model is multiplied by $-274$. Both central values are nonzero by Tunnell's formula. For $274$ use the fixed counts $24$ and $8$ in the even case. For $1$ the two counts in the odd case are both $2$ and one of them is multiplied by $2$ in the difference. See Tunnell, *A classical Diophantine problem and modular forms of weight 3/2*, Theorems 1 and 3, https://doi.org/10.1007/BF01389327 .

For clarity the local test can be chosen on this Hamilton algebra. At $2$ conjugate the actual compact $L_2$-toric test to this embedding of the isomorphic field. At $137$ the original principal series is the spherical $E_1$ representation twisted by the fixed quadratic character on determinant; the extra unramified $\chi_8$ is trivial there. The local field $L_{0,137}$ is $\mathbf Q_{137}(\sqrt{137})$ since $-2$ is a local square. Thus the ramified quadratic twisting character is trivial on its norms. In the untwisted model embed its integer ring optimally at a vertex and choose the spherical vector. The torus unit group fixes that vertex, and its uniformizer carries it to a neighbor. On the compact projective ramified torus the normalized matrix coefficient integral is
$$
                    \frac12\left(1+\frac{a_{137}(E_1)}{138}\right)\ne0 .
$$
Indeed the units and the uniformizer coset have equal mass, and the spherical neighbor value is the good weight-two adjacency eigenvalue divided by the degree. The Weil bound gives the strict inequality needed for nonvanishing. Conjugate the test back into the actual fixed local embedding and restore the twist. At all other odd good primes use the unramified test, and at infinity use the definite weight-two transfer. Waldspurger's period formula, for instance in the normalization of Cai–Shu–Tian §§2–3, https://arxiv.org/pdf/1408.1733 , now gives a nonzero period. These choices differ from the original test only at finitely many fixed places: the optimal global embedding above supplies the standard compatible unramified spherical data. Its full algebraic definite sum, using compact unit mass and the complete Picard group, is a nonzero fixed number up to fixed nonzero normalization. Thus it is a unit at all sufficiently large study primes. No class-number-one premise for $L_0$ is made.

Choose a fixed factored finite linear combination $C$ of tame quaternionic translations carrying the nonzero local vectors of $h$ to the foregoing tests at the places where they differ. Such operators exist by irreducibility of the fixed local representation, since the translates of any nonzero smooth vector span it. One can take coefficients in a fixed number field: use the algebraic models of the fixed vector and its torus average, choose a finite spanning set of translates, and solve the finite system over their common field of definition. Equivalently choose a translate with nonzero period and apply the prescribed fixed compact averaging. These operations cost only fixed denominators, prime to all sufficiently large study primes. The original $137$ vector in this construction is the entire contracted $137$ Gauss vector; untwisting starts with every one of its signed terms. The new reference has its own actual ramified $137$ test. No termwise identification with the old split $137$ test is required.

Apply $C$ to $\mathcal P Y_{t,+}$ **after** the original projection. It acts away from $p$ and preserves the good eigenvalues there, the local newvector type at $p$ and the sign. The image is a vector in the same global automorphic representation, now with the reference's tame data. In particular the reduction in (13) is transported to $-((C h)(w_a)+(C h)(w))/2$. At $L_{0,p}$ take the full two-orientation horizontal evaluation on length-three paths. Horizontally translating an old marked point permutes the **whole Picard group** by the corresponding split prime ideal. Both orientations and both old endpoints therefore give a fixed unit multiple of the just-proved nonzero old period. With the two-orientation sum and unchanged compact masses, the multiplier in (13) is $-2$. We obtain
$$
       P_{+,t}(L_0;C)=\mathcal T_{L_0,3}(C\mathcal P Y_{t,+})
                                      \in\mathcal O^\times .        \tag{19}
$$
This proves the unit directly for the actual normalized physical eigenvectors, without an assumption on newform periods or class groups. In comparing squared toric periods of the same eigenrepresentation in characteristic zero, the common central factor and global inner product cancel. The two remaining primitive factors are its twists by $\chi_{-8}$ and $\chi_{-1096}=\chi_{-8}\chi_{137}$. Their local split data at $p$ agree upon conjugating the split embeddings and their horizontal frames. The separate actual $2,137$ integrations and test norms must still be retained in a numerical ratio. Formula (19) is an integral unit statement and does not need to invert any of those local pairings for the variable representations.

Combining (18) and (19) yields a first-digit criterion on any one physical positive-sign characteristic-zero global eigenline. The hypotheses do not determine whether its $L$-period has valuation exactly one in the $\lambda_0$ normalization, or whether the opposite-cusp residue vanishes under the original usual bad hypothesis.

## Explicit fixed count check

The counts used above can be checked directly, without a variable-prime computation. For \(274\), the two even ternary equations after division by two are
\[
137=4x^2+y^2+8z^2,\qquad 137=4x^2+y^2+32z^2.
\]
For the first, \(z=0\) contributes \(4\), \(z=\pm3\) contributes \(16\), \(z=\pm4\) contributes \(4\), and the other possible \(z\) contribute zero, giving \(24\). For the second, \(z=0\) and \(z=\pm2\) contribute \(4\) each, giving \(8\). Thus the relevant difference is \(24-2\cdot8=8\ne0\). For \(1\), each odd-form count is \(2\), so the difference is nonzero. Tunnell's Theorem 3 supplies the unconditional central-value conclusion; these are not uses of the conjectural converse to the congruent-number criterion. The original paper is available at https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf .
