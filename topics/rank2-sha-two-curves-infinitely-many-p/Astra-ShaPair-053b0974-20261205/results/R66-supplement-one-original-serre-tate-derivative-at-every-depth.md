# R66 supplement — One Serre–Tate derivative of the two fixed original differentials at every full tame star

Use the precise old maps of R66 on the common fixed fine Shimura curve $X$ of discriminant $2\cdot311$:
$$
 \Phi_d=h_+\sum_t[\tau(t)]\phi_d(\,\cdot\,t),\qquad
 \Omega_d=\Phi_d^*\omega_{E_d},\quad d=137,219.
$$
The fixed denominator clearing, full dyadic and 311 lines, the split 137 or 73 test and the four-neighbour old 3 test for $d=219$ are as in that result. Take a sufficiently large study prime $p$ splitting completely in the common old field of R66, enlarged by the roots of unity of a fixed old principal congruence level dominated by the chosen fine cover. In particular $p$ has trivial old central diamond operator, and $E_{0,d}:y^2=x^3+311d^2x$ and $E_d$ become isomorphic over $\mathbf Z_p$ by the original $h_+$. Write $a=a_p(E_{0,d})=a_p(E_d)$, and $u,r$ for the unit and nonunit roots of $T^2-aT+p$. They satisfy $1-u\in\mathbf Z_p^\times$ by R66. The supersingular-pole result for R66 gives the simple-pole source on the R66 eligible old determinant orbit of the special fibre. The calculation below takes place only on the actual ordinary disks and also works at every higher precision.

For $M=p^n\parallel q+1$ take the actual R66 $q$-star (including its prescribed old determinant component and the full Frobenius condition) with $q\equiv-1\bmod1244$. At the ordinary residue of each of its geometric children $x_v,\ v\in U_q=\mathbf F_{q^2}^\times/\mathbf F_q^\times$, choose a multiplicative Serre–Tate parameter $w_v=1+t_v$ centred at the canonical lift. Put
$$
 H_{d,v}(w_v)=\Omega_d/d\log w_v,\qquad \theta_v=w_v\,d/dw_v,\qquad
 k_n=p^{\,n-1}(p-1)-1.
$$
The $H_{d,v}$ are expansions of **one fixed holomorphic differential for each curve**. With $j(v)\in[0,M-1]$ the R66 angular index, including every actual fibre member, the following identity holds:
$$
 \boxed{\ (1-u)\,\psi_{E_d}(\Delta_s y_d)
    \equiv\sum_{v\in U_q}j(v)\,(\theta_v^{\,k_n}H_{d,v})(1)
                                      \pmod {p^n}.\ }                 \tag{1}
$$
The right side is in the same canonical unramified Witt ring as the left. After summation it lies in its constant $\mathbf Z/p^n$ subring. Before the sum the individual points need not be rational over the degree-$M$ subfield. The same old multiplier is used on both sides. Any subsequently specified real rephasing is an angular rotation and multiplication by its actual Gaussian unit at $p$, as in R66. Replacing a Serre–Tate framing by $w_v'=w_v^b,\ b\in\mathbf Z_p^\times$, multiplies the corresponding derivative by $b^{-k_n-1}\equiv1\bmod p^n$. Thus the formula allows independent ordinary framings at the different children.

**The full $p$-Hecke relation.** Write $V$ for the operation on functions $g\mapsto g\circ v_p$, where $v_p$ quotients the ordinary universal object by its connected canonical subgroup and transports the old level. Fix the $\mathbf Z_p$ coefficients of the old field through the chosen split place. Put $L(x)=\log_{E_d}(\Phi_d(x))$; the logarithm on each residue disk is the ordinary elliptic logarithm translated from the formal group. Over $\mathbf C_p$ all reductions are torsion, so the logarithm is a group homomorphism on these points, is analytic on each residue disk, and $dL=\Omega_d$. On the canonical section put $\mathcal F=(V-r)L/p$. At each ordinary canonical point $x$, $v_p x$ is its unramified arithmetic Frobenius conjugate, and $\mathcal F(x)=\psi_{E_d}(\Phi_d(x))$ by R66 and Buium–Poonen (4.8).

On elliptic-valued maps $T_p\Phi_d=a\Phi_d$ up to a torsion translation killed by $L$. Indeed $T_p$ on the fixed old test comes from the $E_{0,d}$ Hecke line and commutes with all old translations. One may equivalently start with the rational canonical Hodge class giving exact Hecke equivariance of the Abel map after clearing; each residual fixed base translation cancels in the full nontrivial $\tau$-sum with compatible Hodge choices. The Hecke operation on points here is the *sum* of the $p+1$ cyclic Morita $p$-quotients (no $1/p$). At $v_px$ one of them is $v_p^2x$; the remaining $p$ are the objects $z$ with $v_p z=v_p x$, after the central old diamond has been removed. More explicitly, the dual to an étale arrow from $v_p x$ is a canonical connected arrow back to $v_p x$. Their composition is $[p]$; the chosen old central diamond is trivial. The $p$ sources are the points $z$ in the same underlying ordinary residue disk as $x$ with $v_p z=v_p x$. In compatible multiplicative Serre–Tate coordinates $v_p$ is $w\mapsto w^p$; hence these $z$ have parameters $\zeta w$ for all $\zeta\in\mu_p$. This uses the height-two Morita factor, not the multiplicity of the quaternionic surface kernel. Consequently
$$
 (V-u)\mathcal F=\frac{V^2-aV+p}{p}L
       = L(w)-\frac1p\sum_{\zeta\in\mu_p}L(\zeta w).                  \tag{2}
$$
Only the values at the canonical lifts are needed in (1). In particular the functions at noncanonical neighbouring points in the average in (2) are the ordinary elliptic logarithms $L$ and do not require any extension of the R66 equality at CM points.

**The one derivative, including its constant term.** In any such residue disk $H=\Omega_d/d\log w$ belongs to $W(\overline{\mathbf F}_p)[[w-1]]$. Let $\mu_H$ be the corresponding bounded integral measure on $\mathbf Z_p$: the coefficient of $(w-1)^j$ is its integral of $\binom{x}{j}$, by the integral Mahler basis. On the open unit disk,
$$
 L(w)=L(1)+\int_{\mathbf Z_p}\frac{w^x-1}{x}\,d\mu_H(x),\qquad
 \left.\frac{w^x-1}{x}\right|_{x=0}=\log w .
$$
For a direct analytic justification, its coefficient at $t^j,\ j\ge1$, is the integral of $\binom{x-1}{j-1}/j$, of norm at most $|1/j|_p$. The series and its differentiations converge on every closed disk of radius less than one; applying $\theta$ gives $H$ and both values at $1$ agree. Root-of-unity averaging is valid there after expanding to a closed disk also containing all $\zeta w$. For integral $x$, continuous exponentiation and the finite geometric sum give $p^{-1}\sum_\zeta\zeta^x=1_{p\mathbf Z_p}(x)$; at $x=0$ the logarithm is unchanged. Thus the constant of integration cancels, with no free constant left:
$$
       (V-u)\mathcal F(w)=\int_{\mathbf Z_p^\times}x^{-1}w^x\,d\mu_H,
 \qquad (V-u)\mathcal F(w)\equiv\theta^{k_n}H(w)\pmod {p^n}.         \tag{3}
$$
The congruence is coefficientwise between bounded integral expansions. On units use $x^{k_n+1}\equiv1\bmod p^n$; on $p\mathbf Z_p$ use $k_n\ge n$. This argument at $w=1$ in particular retains the complete constant term of the depleted primitive, which is essential at the actual CM lifts.

**Return to the original star.** At its old-split study place the operation $v_p$ on the canonical $q$-children coincides with unramified arithmetic Frobenius; it permutes $U_q$ and translates the new quotient by a fixed $c$ prime to $p$ (R66). Hence $j(v_p v)\equiv j(v)+c\bmod M$. The complete marginal $\sum_v\mathcal F(x_v)$ vanishes since the actual full elliptic $q$-trace is torsion by $a_q=0$, and the arithmetic character annihilates that torsion. Therefore summing (3) on the original children with integer weights $j(v)$ sends $V\mathcal F$ and $\mathcal F$ to the same value modulo $p^n$. This proves (1). As in R64, any nonzero instance proves usual finiteness for that $d,p$; no occurrence at infinitely many $p$ follows from the calculation.

The function $\mathcal F$ is integral on each ordinary formal chart, not merely at canonical points. Indeed let $[\pi]$ be the canonical CM lift of Frobenius on the target, with logarithmic scalar $r$. Since the old field splits at $p$ and the old central diamond is trivial, the two maps $\Phi_d\circ v_p$ and $[\pi]\circ\Phi_d$ have the same special-fibre reduction. Their difference lies in the formal group with parameter in $pA$, where $A$ is the integral ordinary chart; the formal logarithm divided by $p$ is then integral. It equals $(V-r)L/p$. Its reduction is the actual $f_d$ by the canonical-section comparison, with the coefficient Frobenius carried along. Thus no integrality or extension from a nonintegral primitive is being assumed.

At $n=1$, throughout the ordinary special-fibre Igusa chart, $V\mathcal F\bmod p=\overline{\mathcal F}^{\,p}=f_d^p$ on the Frobenius-descended coefficient field. Equation (3) gives the pointwise identity
$$
                 f_d^p-a f_d=\theta^{p-2}H_d .                        \tag{4}
$$
On canonical points this follows directly, and their reductions are dense, so the equality also holds as rational functions, with Serre–Tate or Igusa coordinates carried along. The scalar law above makes the last derivative weight zero modulo $p$. In particular its poles on R66's eligible components have order exactly $p$ at the nonvanishing supersingular values of $\Omega_d$; the simple poles of $f_d$ already determine their entire Artin–Schreier primitive up to an unramified constant where applicable. Equation (4) specifies the actual old vector, beyond equality of away-$p$ Hecke eigenvalues. Multiplying $f_d$ by the quaternionic Hasse invariant gives a holomorphic weight-$p-1$ reduction, and its good Hecke eigenvalues in the convention $T_\ell=\ell^{-1}\sum_C$ are $a_\ell(E_{0,d})/\ell$. These eigenvalues agree with those of the characteristic-zero Gaussian CM character raised to $p-2$ modulo the chosen ordinary prime, since its two roots multiply to $\ell$ and reduce to $\mathbf F_p$. No additional characteristic-zero Jacquet–Langlands line identification is used.

The depleted primitive and the Serre–Tate differential operator are classical inputs; compare Bertolini–Darmon–Prasanna, *Duke Math. J.* **162** (2013), 1033–1148, §3.8 (3.8.4) and Th. 5.13, and Ernest Hunter Brooks, *Int. Math. Res. Not.* **2015**, 4177–4241, DOI https://doi.org/10.1093/imrn/rnu062 . The proof here calculates them directly with the complete R66 test, all canonical cofactor children and the full integral angular derivative. Comparative sources in the mother topic are R135, *Canonical-lift companion and linear-degree reciprocity*, blob 4a089d35605dd10148c9aeb5a327d0c588b7a156, §§1–2, and *Actual Artin–Schreier moments and depleted Coleman trace*, blob 07d4b61455f076a83554eb12365702f2818bf47a, §§2,4–5, on the $X_0(9248)$, $K=\mathbf Q(\sqrt{-15})$ source. Its R1082 supersingular-poles file, blob b528bc542675946a4bd3215a54b1172cd2cb4b68, treats the other $X_0(32)$ source. Formula (1) specializes depletion to both full disc-622 old tests, including every angular cofactor and integer weight at all tame depths.