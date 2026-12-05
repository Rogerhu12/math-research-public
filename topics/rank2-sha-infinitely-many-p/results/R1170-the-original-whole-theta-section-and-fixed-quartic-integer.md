# R1170 — The original principal obstruction acts on an entire integral theta section at every depth

Fix $d=137$ or $219$ and the original signed Jacobi factor $P=P_d$ over the Gaussian field. Use the doubled lattice $\Lambda=\mathbf Z[i]$, actual theta section $U(w)=U_{\rm old}(2\Omega w)$ of degree four, and the fixed old norm-$d$ matrices $g_y$, signs $\xi_y$, and norm-$p$ letters $g_\alpha,\epsilon_\alpha$ of the original two-curve topic. All multipliers and pushforwards below use its actual algebraic tangent. Assume the same fixed sufficiently large good split-prime conditions as for its R42, R43, R85 and R87 and the finite-mark result R1169. This one lower threshold is independent of any torsion-order parameter. Write $p=\pi\lambda$ with $\pi$ connected in the plus marking, $K=\mathbf Q(i)$, $\rho=\pi/\lambda$, and $n=p^{j-1}$.

For each unit slope $u\bmod p^j$ and each old $y$, take the unique complete word $\alpha_1,\ldots,\alpha_j$ of the primitive ray $g_y^{-1}(u:1)$ in the plus marking, deleting the first letter at each step using the transpose matrix $g_{\alpha_l}^t$. Define the Gaussian column and its sign by
$$
  \binom{a_{u,y}}{b_{u,y}}=
       g_{\alpha_j}\cdots g_{\alpha_1}g_y^t\binom01,\qquad
  s_{u,y}=\prod_{l=1}^j\epsilon_{\alpha_l}.
$$
It has $N a_{u,y}+N b_{u,y}=d p^j$ by the exact complex Hermitian similitudes. With $h(u)=\log\langle u\rangle/\log(1+p)\bmod n$ and its usual nonnegative representative, put
$$
 \mathcal P_{p,j}^+(z)=
    \sum_{u\in(\mathbf Z/p^j)^\times}[h(u)]_n
       \sum_y \xi_y s_{u,y} U(a_{u,y}z)U(b_{u,y}z).                 \tag{1}
$$
This is a single explicit algebraic section of $\mathcal O(D_j[O])$ on the original doubled curve $E'$, $D_j=4d p^j$. Each summand has this same index, with no marking denominator in (1). At the good reduction model it is integral at both primes over $p$. If the original principal signed derivative vanishes in both Gaussian markings, in particular if the usual $p$-primary group is infinite, then for every $j$
$$
       \mathcal P_{p,j}^+\in
              p^{j-1}H^0(\mathcal E',\mathcal O(D_j[O]))
                            \quad\text{locally at both primes over }p.    \tag{2}
$$
Here $\mathcal E'$ denotes the smooth proper good model at the indicated place; coefficient divisibility means divisibility of the whole section in this integral lattice. The statement permits (1) itself to be zero in a particular layer.

## 1. All prime-to-$p$ marking orders in the same ordinary model

For every $N\ge1,\ p\nmid N$ put $V=N^{-2}\Lambda/\Lambda$ and use the sections $U_N(w)=U(Nw)$, $P_N(w)=P(Nw)$, $U_v=W_v^{4N^2}U_N$, $P_v=W_v^{4dN^2}P_N$ of R1169. The unitary translation is $W_v^a F(w)=e^{-\pi a\bar v w-\pi a|v|^2/2}F(w+v)$. For these indices changing a representative of $v\in V$ by a lattice vector has phase exactly one, and $(W_v^a)^{N^2}=1$. The algebraicity proof in R1169 applies to every such $N$; a possibly different field of definition is allowed for the single-place test.

At a fixed good ordinary $p$ all these sections are locally integral, with no requirement that $p$ grow with $N$. Indeed $[N]$ is étale on the good model and its tangent is a unit. The bundle isomorphism representing $[N]^*F$ by the analytic section $F(Nw)$ in degree $aN^2$ is integral and invertible. To see the scalar precisely, extend a rational isomorphism between the invertible sheaves after pullback to an integral one: the only vertical prime divisor is the irreducible smooth special fiber and a uniformizer adjusts its coefficient. Compare using the section represented by the pure sigma power $\sigma^a$, i.e. by the rational function $1$ in $\mathcal O(a[O])$. Its pullback has vanishing order $a$ at the identity and a unit first coefficient there since $p\nmid N$. The analytic ratio $\sigma(Nz)^a/\sigma(z)^{aN^2}$ has leading coefficient $N^a$, also a unit, in the algebraic tangent and hence in its integral uniformizer. The scalar is therefore a unit. The same argument applies to the fixed $U,P$, already integral as sections at the chosen good $p$. The smooth sigma is itself an integral uniformizer times a unit by the original ordinary CM sigma comparison of R43.

For translation by $v\in V$ pass to a finite local extension containing the torsion point and the algebraic theta lifts. Translation extends to the proper good model, and the pullback line bundle is isomorphic to the original one over the generic fiber because $a v=0$. As above an isomorphism can be scaled to extend as an isomorphism of integral line bundles. Its $N^2$-fold composite is an integral invertible scalar on the proper connected model. The analytic operator $W_v^a$ is an algebraic lift by R1169 and its $N^2$-th power equals one. Comparing powers forces the scalar between these two lifts to have valuation zero. Thus both the forward and inverse magnetic translations are integral bundle isomorphisms. In particular the valuation of a translated section's value in an integral frame at $O$ is exactly the valuation of the original section's value in an integral frame at $v$. These arguments apply at every conjugate prime over the fixed connected prime.

## 2. Exact zero frequency with no exclusion depending on $N$

We prove
$$
                       \mu_{U_v}(p\mathbf Z_p)
                                   =\lambda^{-1}U_{\rho v}(0)              \tag{3}
$$
for every $p\nmid N,\ v\in V$. Recall the true zero-frequency operator on index-$a$ sections from [R85, house supplement](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R85-supplement-a-uniform-house-bound-for-every-original-signed-cell.md) and [R87 (7)](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R87-exact-signed-fourier-reciprocity-with-the-same-original-jacobi-section.md). If $\pi=A+iB$, $q=p$, $v_0=1/\pi$, and $4c_a\equiv aB/A\bmod p$, then
$$
 \mathscr G_\pi^a G(w)
   =p^{-1/2}\sum_{b\bmod p}e_p(c_ab^2)
                           (W_{b/\pi}^{a}G)((\lambda/\pi)w),\qquad
 \mu_G(p\mathbf Z_p)=p^{-1/2}(\mathscr G_\pi^aG)(0).                     \tag{4}
$$
Here $a=4N^2$. The second formula refers to the original smooth ordinary specialization. To check it without any condition on the divisors of $G$ after reduction, the multipliers $R_m^G(z)=G(mz)/G(z)^{Nm}$ are algebraic for Gaussian $m$ by elliptic descent in the fixed tangent. The four fixing multipliers of R85 give the genuine field descent of every nonzero smooth connected torsion value, and the multiplier with $m=1+p$ fixes its archimedean modulus. Integer multiplication gives the common chirped phase at $b/\pi$ with exponent $b^2$. Comparing $b,b+p$ and using $1+\pi$ yields the displayed $c_a$ as in R85, independent of the section. If zeros at some $p$-torsion prevent those divisions for this $G$, first apply them to $G+s U^{a/4}$ for two distinct rational integers $s$ avoiding these finitely many zeros. The reference $U^{a/4}$ has no zeros on the $\pi$-division group: its zero divisor on the doubled curve lies in its two-power torsion, and $U(0)=1$. Its smooth value and its algebraic section are locally nonzero there; for $U$ this also follows from its unit integral ordinary expansion. The same rational multiplier comparison is valid on every integral smooth germ where that section's value is nonzero. The divisibility of neither its first coefficient nor its value modulo $p$ is required for the displayed identities in characteristic zero. The Amice transform is linear in $G$, as is the right side of (4); linear interpolation thus proves the required formula for $G$ itself. The frequency-zero sum is independent of which compatible primitive generator of the connected group was initially used.

The true root $\pi=A+iB$ has $A$ odd: $\#E_1(\mathbf F_p)=p+1-2A$ is divisible by four from full rational two-torsion on $y^2=x^3-x$. Thus $B$ is even and $r=\pi/\lambda\equiv1\bmod4\mathbf Z[i]$ in the prime-to-$p$ marking. In index four the two half-period translations $W_{1/2}^4,W_{i/2}^4$ fix $U$, directly from $U(w)=e^{2\pi w^2}\vartheta(2w)/\vartheta(0)$ in doubled units. Their common fixed space is a line, since the two resulting extra automorphies identify it with the sections of a degree-one line bundle on $\mathbf C/(\Lambda/2)$. R87 (7) implies that $\mathscr G_\pi^4$ commutes with these two operators: $r/2$ and $ri/2$ differ from $1/2,i/2$ by members of $2\Lambda$ modulo the index-four marking. Hence $U$ is an eigenvector. Its eigenvalue, from (4), $U(0)=1$, and R43's actual $\mu_U(p\mathbf Z_p)=1/\lambda$, is $\sqrt p/\lambda$.

Termwise in the first formula of (4),
$$
            \mathscr G_\pi^{4N^2}(U(N\,\cdot))(w)
                         =(\mathscr G_\pi^4 U)(Nw).
$$
Indeed $c_{4N^2}=N^2c_4\bmod p$; the Weyl operator acting on the pulled back argument is the one with translation $Nb/\pi$. Reindex by $Nb\bmod p$; the possible lattice shift is collinear with that translation, hence introduces no Weyl phase. The chirp likewise only depends on the residue. Finally R87 (7), at index $4N^2$ prime to $p$, gives $\mathscr G_\pi^{4N^2}W_v^{4N^2}=W_{\rho v}^{4N^2}\mathscr G_\pi^{4N^2}$. Combining with (4) proves (3). All finite Heisenberg calculations cited from R87 (7) use exactly coprimality of $p$ with the index and its double, both valid here for every $N$ considered.

## 3. Exact word formulas and the whole test for every prime-to-$p$ mark

Let $\nu_v=\mu_{U_{v_1}}\boxtimes\mu_{U_{v_2}}$, $b_v=U_{v_1}(0)U_{v_2}(0)$ on $V^2$. By (3) its primitive mass is now exactly
$$
          M_v=b_v-\lambda^{-2}b_{\rho v}.
$$
The magnetically translated Hecke identity R42 and the primitive-ray inverse of R43, both as in R1169, give
$$
    \lambda C_{v,1}(b)=\epsilon_\alpha(M_{v'}-C_{v',1}(b^*)),
                    \qquad v'=g_\alpha\lambda^{-1}v .
$$
For this system the exact solution is
$\lambda^2 C_{v,1}(b)=\lambda\epsilon_\alpha b_{v'}-b_{\rho v}$.
In fact substituting it on the right with the adjugate letter gives the left side, since the adjugate has the same sign and its new mark is $\rho v$. Uniqueness holds on the finite set of pairs of marks and first rays: at a complex embedding the difference of two solutions has supremum at most $p^{-1/2}$ times its own supremum. No size estimate depending on the marking order appears. At higher depths the inverse image is just the unique preceding primitive ray with its actual marked first letter deleted, so the unchanged induction of R1169 proves the same word identity at every depth and for every $N$ prime to this one study prime.

The original fixed old sum gives its signed unstabilized coefficient for a mark $v\in V$ as
$$
 A^{(N)}_{j,v}(u)
       =\sum_y\xi_y s_{u,y}\,
          U_{\lambda^{-j}a_{u,y} v}(0)\,
          U_{\lambda^{-j}b_{u,y} v}(0).
$$
Here we suppress R1169's clearing integer: at our fixed place everything is already integral, by section 1, and there is no need for a simultaneous global clearing over all $N$. We have exactly
$$
 e_d\lambda^{j+1}(\mu_{P_N}\boxtimes\mu_{P_v})(B_j((u:1)))
  =\lambda A^{(N)}_{j,v}(u)-A^{(N)}_{j-1,\rho v}(u\bmod p^{j-1})
$$
with $A^{(N)}_{0,v}=e_d P_N(0)P_v(0)=0$. The proof used only (3), the genuine marked old sums, and the primitive-ray inverses, all just established uniformly in $N$.

Both measures are now bounded integral at the chosen place. The first has mass zero and the same principal derivative as the original $P$, since $N$ is a unit. Thus if the latter vanishes, the weighted integral over both unit coordinates with $h(x)-h(y)$ vanishes regardless of the second mark. Integer logarithm representatives modulo $n$ approximate this integral to precision $p^{j-1}$. The identical zero-augmentation and lift calculation of R1169 gives the one-place assertion
$$
              \sum_{u}[h(u)]_n A^{(N)}_{j,v}(u)
                          \in\pi^{j-1}\mathcal O
                            \qquad(v\in V,\ p\nmid N).                   \tag{5}
$$
Concretely the sum of all $A^{(N)}_{j,v}$ is zero by the displayed stabilization and induction. The weighted sum at level $j$ is congruent to $\pi$ times the level-$(j-1)$ sum at mark $\rho v$ modulo $\pi^{j-1}$, starting with zero at level one. All statements use the same fixed ordinary embedding at this $p$; the relevant finite extensions can be embedded in its algebraic closure.

## 4. From all torsion values to divisibility of the polynomial section

The expression (1) is algebraic in the sigma trivialization by elliptic descent from its Laurent series in the original algebraic tangent. Its integrality follows directly in the ordinary formal group. There $U(a z)$ is the integral original germ composed with the integral endomorphism $[a]$, and similarly for $b$; $U(0)=1$ handles a zero entry. Its product divided by $\sigma(z)^{D_j}$ is a rational function with only a pole of order at most $D_j$ at $O$. Its formal Laurent series is integral, since $\sigma$ is an integral uniformizer times a unit. In the good Weierstrass basis $x^k,x^l y$ with pole orders $2k,2l+3\le D_j$, distinct pole orders and unit leading coefficients successively recover all coefficients integrally. This proves the required integral-section assertion for (1), at either marking.

For each algebraic torsion point $Z$ of order prime to $p$, choose a complex period representative $z_0\in N^{-1}\Lambda$, $p\nmid N$, and $w_0=z_0/N\in V$. In (5) take $v=\lambda^j w_0$. In each summand the terminal marks may then be represented by $a_{u,y}w_0,b_{u,y}w_0$, by the exact lift-independence. The product of the two metric factors is $\exp(-\pi D_j|z_0|^2/2)$, independent of $u,y$, using the common norm of the column. Thus the number on the left of (5) is exactly
$$
         (W_{w_0}^{D_jN^2}\,[\mathcal P_{p,j}^+(N\,\cdot)])(0)
        =e^{-\pi D_j|z_0|^2/2}\mathcal P_{p,j}^+(z_0).
$$
The first expression is an algebraic evaluation, so no independent analytic phase or unbounded denominator is introduced. Section 1 applies to index $D_jN^2$ as well: $D_j$ can be divisible by $p$, but the translation and the auxiliary pullback here have prime-to-$p$ order and degree, respectively. Thus the local valuation of this number is precisely the valuation of the value of $\mathcal P_{p,j}^+$ at $Z$, measured in any integral local frame. This proves divisibility to valuation $j-1$ at every such point in the fixed $p$-adic embedding.

If the integral section had content $r<j-1$ there, dividing by $\pi^r$ would yield a nonzero section on the special elliptic curve. Its zero locus is finite. For any fixed prime $\ell\ne p$, the reductions of the $\ell$-power torsion have unbounded cardinalities $\ell^{2k}$, because $[\ell^k]$ is finite étale over the good model and its torsion lifts in the strict henselization. These reductions are therefore Zariski dense. Some lift has nonzero reduced value of the primitive section, contradicting the valuation just proved. This establishes (2) at the plus marking.

At the minus marking construct $\mathcal P_{p,j}^-$ in exactly the same lattice and prove its connected-place divisibility there. The identity $\bar g=J^{-1}gJ$, $J=((0,1),(-1,0))$, including for transposes, aligns every word for $u$ in the plus marking with the word for $-u^{-1}$ in the minus marking. The Gaussian column in (1) and its signs are literally equal after reindexing. The weights are negatives modulo $n$. Therefore $\mathcal P_{p,j}^++\mathcal P_{p,j}^-$ is a sum of the same integral sections with coefficients divisible by the rational integer $n$, which transfers the minus-place divisibility to (1). This finishes the simultaneous coefficient assertion (2). It gives a global section to which the whole-primary hypothesis applies in every coefficient. A proof that some coefficient violates this condition for infinitely many $p$ is still required.

## 5. The unconditional Frobenius congruence in the full space of sections

Write $m_v=P_v(0)$. For all prime-to-$p$ markings, with the same sign $\epsilon\in\{1,-1\}$ depending only on $d,p$, one has
$$
                  \lambda\mu_{P_v}(p\mathbf Z_p)=\epsilon m_{\rho v}.
                                                                        \tag{6}
$$
Indeed R87, after its equation (7), proves that the original degree-$4d$ signed $P$ is an eigenvector for $\mathscr G_\pi^{4d}$, with complex scalar $t$ of absolute value one. The same proof of the dilation identity in section 2, now with index $4dN^2$, transports that very scalar to $P_N$, and (4) and intertwining transport it to every marking: $\mu_{P_v}(p\mathbf Z_p)=p^{-1/2}t m_{\rho v}$. To fix the square, the twice-marked identity for $e_d P\boxtimes P$ in R1169 applied to $p\mathbf Z_p^2$, using (3) in both variables, gives
$$
 \lambda^2\mu_{P_a}(p\mathbf Z_p)\mu_{P_b}(p\mathbf Z_p)=m_{\rho a}m_{\rho b}.
$$
This identity can be used in any fixed marking with $N^2>4d$, $p\nmid N$, since the old norm-$d$ similitudes are invertible at $p$. Some $m_{\rho a}\ne0$, by the degree bound on the zero divisor of $P$. It follows that $\lambda t/\sqrt p=\epsilon$, proving (6) for every $N$. Conjugating the arithmetic zero-frequency evaluation at the opposite marking, as proved for the finite marks in R1169, preserves this rational sign. The original $P$ is real. No equality of independently chosen complex square roots is needed.

Let $M'=M'_{d,p}(0)$ denote the derivative of the unit measure projected onto the principal labels $h$. Its values in the two markings are the same rational $p$-adic integer. Explicitly each automorphism over the decomposition field reindexes the original integral cells by a unit by the smooth CM action of [R85](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R85-the-original-signed-fourier-cells-as-a-bounded-height-opposite-division-tower.md); changing $h(x)$ to $h(cx)$ adds a constant times the zero total unit mass. This proves Frobenius invariance in $W(\overline{\mathbf F}_p)$, hence $M'\in\mathbf Z_p$. The two embeddings give the same formal germ of the rational original section in the rational tangent, and two integral multiplicative frames differ by a unit multiplier. This gives the same $M'$ at the opposite embedding. The same argument applies to the dilation $P_N$ because $N\in\mathbf Z_p^\times$.

For the weighted mixed-slope sum the integral of $h(x)-h(y)$ is therefore $M'(m_v-\epsilon\lambda^{-1}m_{\rho v})$. The term containing the logarithm of the second measure is multiplied by the zero unit mass of the first. The weighted sum of its bounded integral cells agrees with this expression modulo $n=p^{j-1}$, by reduction of $h$ on each residue. Write $L_{j,v}^{(N)}=\sum_u[h(u)]_n A_{j,v}^{(N)}(u)$. Applying the exact stabilization of section 3 gives
$$
 L_{j,v}^{(N)}=\pi L_{j-1,\rho v}^{(N)}
       +e_d\lambda^j(m_v-\epsilon\lambda^{-1}m_{\rho v})M'
                                               \pmod{\pi^{j-1}} .
$$
Here and below these one-place equalities are in the integral completion at the original ordinary marking. To see the factor $\pi$ explicitly, each parent has $p$ wild children, with the unique lifts of its tame labels. The sum of their integer logarithm weights is $p$ times the parent's logarithm weight plus $p^{j-2}p(p-1)/2$, an integer multiple of $p^{j-1}$. Dividing the stabilization by $\lambda$ leaves $p/\lambda=\pi$. The base $L_{1,v}^{(N)}=0$ follows from $h\bmod 1=0$. Iteration is valid at the claimed precision since multiplication by $\pi$ increases the parent precision by one.

In that iteration take $v=\lambda^j w_0$, $Nw_0=z_0$, as in section 4. The point representing $\rho^k v$ may be taken to be precisely $\pi^k\lambda^{j-k}w_0$ for $0\le k\le j$. Thus all the mass evaluations of index $4dN^2$ have the same complex metric factor $e^{-\pi D_j|z_0|^2/2}$. The comparison is in the *same* fiber frame as for the left side, since each argument endomorphism has norm $p^j$. Each of the corresponding algebraic sections $P(\pi^k\lambda^{j-k}z)$ is integral in degree $D_j$ by the sigma/Laurent argument of section 4; no prime-to-$p$ assumption is needed on this endomorphism itself. Finally apply the special-fiber density argument of section 4 to the difference of the two integral $p$-adic sections. It applies over the completed local field as well: all $p'$-torsion lifts used have integral fiber frames, and a nonzero special-fiber section is still nonzero off a finite set. For every $j\ge2$ this proves the unconditional *congruence of sections*
$$
 \mathcal P_{p,j}^+(z)\equiv e_d M'\sum_{k=0}^{j-2}\pi^k\lambda^{j-k}
 \left[
    P(\pi^k\lambda^{j-k}z)
     -\epsilon\lambda^{-1}P(\pi^{k+1}\lambda^{j-k-1}z)
 \right] \pmod{\pi^{j-1}} .                                             \tag{7}
$$
In particular the coefficient calibrating $M'$ is itself a primitive section at this marking. Its fourth derivative in the algebraic Abel tangent reduces modulo $\pi$ to $e_d\lambda^{5j} P^{(4)}(0)=b_d\lambda^{5j}$, a unit for $p\nmid b_d$. Taking that derivative preserves integral coefficients for $p>5$: in an integral smooth uniformizer this finite differential functional uses only the fixed first four Taylor coefficients of the ordinary sigma and the inverse formal logarithm, and $1,2,3,4$ are units. Equivalently repeated invariant differentiation four times on the smooth algebraic model after multiplication by its integral local frame gives the same integral jet. The truncated content of (1) in the full integral lattice at this marking consequently equals $\min\{j-1,v_p M'\}$.

## 6. A fixed fourth-order harmonic numerator at every depth

Use the same rational algebraic Abel tangent as in [R42](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R42-one-integral-theta-vector-for-both-original-ordinary-periods.md). The derivatives in what follows use this coordinate even though the automorphy and evaluation formulas use the period-normalized variable $w$. Set
$$
 B_j^+=D^4\mathcal P_{p,j}^+(O)
   =2\sum_{u,y}[h(u)]_n\,\xi_y s_{u,y}
                             (a_{u,y}^4+b_{u,y}^4)\in\mathbf Z[i].
$$
Indeed $U(0)=1$, its first three derivatives vanish, and $D^4U(0)=2$. At the opposite marking define $B_j^-$ by exactly the same rule. Section 4 proves $B_j^-+B_j^+\in n\mathbf Z[i]$ by matching columns, with no scalar normalization. Applying $D^4$ to (7) and $D^4 P(0)=e_d b_d$, where $b_{137}=32640,\ b_{219}=23040$, gives at the connected marking
$$
 B_j^+\equiv b_d M'\,\lambda^{5j}
        (1-\epsilon\pi^4/\lambda^5)
               \sum_{k=0}^{j-2}(\pi/\lambda)^{5k}\pmod{\pi^{j-1}}.
$$
The omitted geometric tail has valuation at least $5(j-1)$; the denominator $1-(\pi/\lambda)^5$ is a unit. The connected equation is equivalently
$$
 (\lambda^5-\pi^5)B_j^+
       \equiv b_d\lambda^{5j}(\lambda^5-\epsilon\pi^4)M'\pmod{\pi^{j-1}}.
$$
In the opposite marked equation interchange $\pi,\lambda$ and replace $B_j^-$ by $-B_j^+$ modulo $n$. Put $T_k=\lambda^k+\pi^k\in\mathbf Z$. Since in either factor the terms divisible by the local prime to exponent $5j$ disappear, the two congruences together give, for every $j\ge2$,
$$
 (\lambda^5-\pi^5) B_j^+
  \equiv b_d\big(T_{5j+5}-\epsilon p^4 T_{5j-4}\big) M'
             \pmod{p^{j-1}(\mathbf Z[i]\otimes\mathbf Z_p)} .             \tag{8}
$$
This combination uses the same $M'$ and the same rational sign at both factors, as proved in section 5. Write $V=(\lambda^5-\pi^5)/i\in\mathbf Z$. It and the rational multiplier $b_d(T_{5j+5}-\epsilon p^4 T_{5j-4})$ are $p$-units. For the latter reduce modulo $p$ at the connected factor to $b_d\lambda^{5j+5}\ne0$. Comparing the two coefficients of $1,i$ in (8) thus proves
$$
 \operatorname{Re} B_j^+\in p^{j-1}\mathbf Z,\qquad
 \min(v_p\operatorname{Im} B_j^+,j-1)=\min(v_p M',j-1).                 \tag{9}
$$
In particular the same complete primitive test at every depth can be carried out on one *ordinary rational integer* obtained by the original fourth-degree harmonic on the explicit Gaussian columns. R42 already proves that this unweighted harmonic belongs to the actual weight-six Hecke packet with split eigenvalues $\pi^5+\lambda^5$. Formula (8) adds the calibration for the original weighted principal logarithm, the exact rational sign, and both Gaussian markings. A proof of nonvanishing of this integer modulo $p^{j-1}$ at some depth for infinitely many $p$ remains outstanding.
