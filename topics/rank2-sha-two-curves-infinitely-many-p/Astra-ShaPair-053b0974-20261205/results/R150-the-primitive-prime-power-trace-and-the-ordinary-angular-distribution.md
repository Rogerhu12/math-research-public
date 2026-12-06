# The primitive prime-power trace and the ordinary original angular distribution

Let $M=32\cdot137$, let $\ell\equiv1\pmod8$ be a prime different from137, and set
$$
 G_e=(\mathbf Z/\ell^e\mathbf Z)^\times/\mu_4.
$$
Use the actual untwisted simultaneous dyadic form $L$ of the [fourth R147 supplement](R147-fourth-supplement-the-full-untwisted-original-modular-period.md), the positive function-side representation $\Pi$ with $a_5=4i$, and the primary pair $(\pi,\bar\pi)$ with $\bar\pi$ defining the chosen embedding, including its lifted fourth root $i_e$. Define
$$
 F(a)=[a^2],\qquad S(a)=[\bar a^{-2}],\qquad
 \Psi(a)=[a/\bar a],
$$
deleting precisely the nonunit operands at the specified place. Put
$$
 A_e=L(\eta_1F,\eta_2S),\quad B_e=L(\eta_1S,\eta_2F),\quad
 C_e=L(\eta_1\Psi,\eta_2\Psi),\quad
 \kappa=\eta_1(\pi)\eta_2(\bar\pi).
$$
Specialization at a character $\xi:G_e\to\mathbf C^\times$ is understood below, with
$\chi=\xi^2$ of exact conductor $\ell^e$. This primitive hypothesis is essential. The fixed old trace over $\mathbf Q(\zeta_{17})$ acts coefficientwise and fixes the angular labels.

Let $U_m$ select the coefficient of index $mn$, and let $\mathscr T_e$ be the unnormalized modular sum from $\Gamma_0(M\ell^e)$ to $\Gamma_0(M)$ with old central character $\chi_{137}$. In the original R108 chart $x=i_e/\mathrm{slope}$, put
$$
 H'_e=\sum_x\Phi(g_{e,x})[x^2],\qquad
 H^{\mathrm{phys}}_e=2\sum_x\Phi(g_{e,x})[x].
$$
Here $g_{e,x}$ is the primitive depth-$e$ vertex with the indicated actual image line; the old signed vector and its zero apartment-axis values are unchanged.

**The trace identity.** At these primitive specializations,
$$
 \mathscr T_e(\kappa^e A_e)
   =\kappa U_{\ell^{e-1}}A_e+U_{\ell^e}B_e
   =U_{\ell^e}(A_e+B_e-C_e), \tag{1}
$$
and
$$
 \Delta_{137}\mathscr T_e\operatorname{tr}(\beta\kappa^e A_e)
       =H'_e(\xi)\,\Delta_{137}f_\Pi. \tag{2}
$$
The degree $\ell^e+\ell^{e-1}$ is never divided out. At $e=1$, the two excluded specializations $\xi^2=1$ have exactly the integral old correction proved in the [third R147 supplement](R147-third-supplement-the-single-sided-trace-to-the-fixed-old-level.md). When $e>1$, every primitive $\xi$ satisfies the hypothesis on $\xi^2$.

## 1. The two local trace cells, with their volumes

At the split prime use the hyperbolic coordinates
$$
 u=(a,-\bar b),\qquad v=(b,\bar a),\qquad Na+Nb=\det(u,v).
$$
The partial Fourier transform in $v$, with the alternating pairing
$\langle z,w\rangle=\det(z,w)$ and self-dual measure assigning volume one to
$\mathbf Z_\ell^2$, turns the $\mathrm{SL}_2$ Weil action into right multiplication on the two columns. This can be checked on the generators: upper unipotents translate the second Fourier variable by a multiple of the first, and the Weyl transform exchanges the columns, negating one. The split hyperbolic Weil index is one, as follows also from applying the two self-dual Fourier inversions. The harmless simultaneous sign choices give the same trace sum since $\chi(-1)=1$.

The input is
$$
 \phi(u)\,\mathbf1_{\mathbf Z_\ell^2}(v),\qquad
 \phi(u)=\chi(u_1/u_2)\,
            \mathbf1_{u_1,u_2\in\mathbf Z_\ell^\times}.
$$
It is unchanged by this partial Fourier transform. A common scalar unit on the first column fixes $\phi$. Representatives can be chosen, by CRT in $\mathrm{SL}_2$, to be the identity at every old level. Thus the modular trace is the actual sum over
$\mathbf P^1(\mathbf Z/\ell^e\mathbf Z)$, with no old-character multiplier. We calculate both cells explicitly.

The small cell has $\ell^{e-1}$ terms and sums
$$
 \phi(u+\ell jv),\qquad j\bmod\ell^{e-1}.
$$
Here $v$ is integral, so both entries of $u$ must be units. The permutation
$$
 j\longmapsto \frac{j}{1+\ell jv_2/u_2}
$$
shows that the ratios fill uniformly the multiplicative residue coset of radius
$1+\operatorname{ord}_\ell\det(u,v)$, truncated at depth $e$. The character is primitive at depth $e$. Its sum is therefore zero unless
$\det(u,v)\in\ell^{e-1}\mathbf Z_\ell$, and is then exactly
$\ell^{e-1}\phi(u)$.

Choose $w$ integral with $\det(u,w)=1$. The remaining lattice in $v$ is
$$
 \mathbf Z_\ell u+\ell^{e-1}\mathbf Z_\ell w.
$$
It has volume $\ell^{1-e}$ and alternating dual defined by
$$
 \ell^{e-1}v\in\mathbf Z_\ell^2,\qquad \det(u,v)\in\mathbf Z_\ell.
$$
Inverse partial Fourier transformation multiplies by this lattice volume. It cancels the full factor $\ell^{e-1}$ from the coset sum, leaving coefficient one.

The large cell has $\ell^e$ terms and sums
$$
 \phi(v+ju),\qquad j\bmod\ell^e,
$$
with $u$ integral. Inverse Fourier transformation gives the two primitive one-dimensional Gauss transforms, followed by the sum of the additive characters of $j\det(u,v)$. The product of the former transforms is
$$
 \ell^{-e}\chi(v_1/v_2)
$$
on the support where both $\ell^ev_1,\ell^ev_2$ are units, and zero elsewhere. Indeed the primitive Gauss sums have product
$\tau(\chi)\tau(\chi^{-1})=\chi(-1)\ell^e=\ell^e$; the two self-dual scaling factors give $\ell^{-2e}$. The alternating kernel puts the ratio in the displayed order. On this support $\det(u,v)\in\ell^{-e}\mathbf Z_\ell$. The remaining additive-character sum is $\ell^e$ exactly when the determinant is integral and zero otherwise. The active swapped angle is therefore $v_1/v_2=b/\bar a$, again with coefficient one.

These two computations account for every coset and every power of $\ell$.

## 2. Returning the two cells to the original integral theta series

In the first resulting series, send
$$
 (a,b)\longmapsto(\pi^{e-1}a,\bar\pi^{e-1}b).
$$
This clears exactly the local denominators found above, preserves the unit ratio of $u$, and multiplies the norm by $\ell^{e-1}$. The inverse correspondence to the first integral chart is a bijection at each selected Fourier index. The old character factor is $\kappa^{1-e}$.

In the second series, use
$$
 (a,b)\longmapsto(\pi^e a,\bar\pi^e b).
$$
This preserves $v_1/v_2$, makes both entries of that column units, and contributes $\kappa^{-e}$. In both placements the actual dyadic test is
$(-1)^{N_{\mathrm{even}}/4}$. Multiplication of norms by $\ell^j\equiv1\bmod8$ preserves it. Common Gaussian-unit factors cancel in the angular ratio. Since the norm is the actual Fourier index, these two bijections give the first equality in (1).

For the last equality, consider an original summand of index $\ell^e n$. When both columns have two unit entries, their squared ratios agree modulo $\ell^e$ by the determinant condition; the possible sign disappears under the angular character. If the first chart is active and the second fails, both entries of the second column are divisible by $\ell$. Dividing $a,b$ by $\pi,\bar\pi$ is a bijection to the first-chart terms of index $\ell^{e-1}n$, with the same first angle and the old factor $\kappa$. Consequently
$$
 U_{\ell^e}(A_e-C_e)=\kappa U_{\ell^{e-1}}A_e,
$$
which proves (1).

For example,
$$
 \mathscr T_1(\kappa A_1)=\kappa A_1+U_\ell B_1,\qquad
 \mathscr T_2(\kappa^2 A_2)=\kappa U_\ell A_2+U_{\ell^2}B_2.
$$
At depth two the small cell contributes $\ell$ before Fourier inversion exactly when the determinant is divisible by $\ell$, and its dual lattice removes that same factor. The large cell uses all $\ell^2$ characters in the integral-determinant test. At depth one this is the primitive part of the already proved complete one-sided trace, with its same old phase.

## 3. The entire Hecke form, including indices divisible by ell

At an index $\ell^e n$, the completed series uses exactly the primitive integral matrices with unit image slope modulo $\ell^e$. An active column has both entries units; a primitive matrix of such a rank-one line has at least one active column, and the overlap counts once. Matrices of positive $\ell$ content and the apartment-axis directions contribute zero.

The normalization by eight integral right generators and four slope lifts is exactly the one proved for the [complete two-column source](R147-supplement-the-completed-two-column-ray-and-the-full-hecke-form.md). Passage to $\ell^e$ does not alter these multiplicities or the actual signed old table. When $n$ is prime to $\ell137$, the $n$th coefficient of the left side of (2) is consequently
$a_n(f_\Pi)H'_e(\xi)$ by the original Hecke action. The even-index and $3\bmod4$ zeros persist by the actual dyadic conditions and the CM norm condition.

For completeness, suppose $\ell^v\Vert n$, $v>0$. Primitive local inclusions are the sphere at depth $e+v$ with the first $e$ steps fixed. The sum over the forward $v$ steps is
$$
 a_{\ell^v}\Phi(g_{e,x})
   -\chi_{137}(\ell)a_{\ell^{v-1}}\Phi(g_{e-1,\bar x}). \tag{3}
$$
To prove this, the first forward sum is the full adjacency sum minus its single incoming edge. The latter has the displayed homothetic central multiplier $\chi_{137}(\ell)$. For each additional step, summing and removing the $\ell$ backward continuations gives the recurrence
$$
 a_{\ell^{v+1}}=a_\ell a_{\ell^v}
                 -\ell\chi_{137}(\ell)a_{\ell^{v-1}}.
$$
This proves (3) by induction, starting with the separately treated first backward edge.

On summing against $\xi(x^2)$, the parent term in (3) vanishes by primitivity on the reduction kernel. At $e=1$ its value is already zero because the actual base state has $\Phi(1)=0$. Commuting the operators prime to $\ell$ therefore proves (2) at every Fourier index. This proof includes all powers of $\ell$ and retains the full original central character.

## 4. The actual ordinary measure when ell is the study prime

Now take $p=\ell$ and let $\alpha$ be the ordinary root of
$$
 X^2-a_pX+p\chi_{137}(p).
$$
For $e\ge2$, literal projection of the full group ring gives
$$
 \operatorname{pr}H'_{e+1}
       =a_pH'_e-\chi_{137}(p)\operatorname{Ver}H'_{e-1}, \tag{4}
$$
where $\operatorname{Ver}$ sums all lifts. Squaring permutes the kernel of every reduction above level one, since $p$ is odd. At $e=1$ the incoming term is zero because $\Phi(1)=0$; put $H'_0=0$.

Define
$$
 \Theta'_{\alpha,e}
   =\alpha^{-e}\left(
       H'_e-\frac{\chi_{137}(p)}{\alpha}
                       \operatorname{Ver}H'_{e-1}\right). \tag{5}
$$
These are integral because $\alpha$ is a unit and the original coefficients are integral. They are compatible: applying projection, use
$\operatorname{pr}\operatorname{Ver}=p$ and
$a_p=\alpha+p\chi_{137}(p)/\alpha$ in (4). This gives exactly (5) at the preceding depth, including depth one.

At primitive characters,
$$
 \Theta'_{\alpha,e}(\xi)
       =\alpha^{-e}H'_e(\xi)
       =\Theta^{\mathrm{phys}}_{\alpha,e}(\xi^2)/2. \tag{6}
$$
The full ordinary measures also satisfy the corresponding squaring-pushforward identity. Thus every original additive angular moment $j$ satisfies
$$
 j(\Theta'_\alpha)=j(\Theta^{\mathrm{phys}}_\alpha), \tag{7}
$$
by $j(x^2)=2j(x)$. This is the actual physical first moment, with its original factor two preserved.

For an auxiliary prime $\ell$ distinct from the study prime, (1)–(2) are the classical traces and do not receive the additional ordinary normalization in (5). At $\ell=17$, the geometric identities and original integral trace still make sense: take the prescribed half-integer values
$\operatorname{tr}(\beta_j\zeta_{17}^a)$ before reducing. The residual regularity of the old weight-one characters at17 needs separate treatment in any subsequent Hida-theoretic comparison. The prime2 is outside this split tower.

## Verification and remaining comparison

The root and the designated global reviewer checked the full two-cell proof, the determinant pairing and swapped ratio, all volume and primitive Gauss factors, the central multiplier in the forward recurrence, and the ordinary normalization. In particular, no factor $\ell^e+\ell^{e-1}$, $\ell^{e-1}$, or character-group order is inverted in the integral trace conclusion.

The result identifies the complete primitive tower of the original source with these precise linear periods. Comparing a chosen generalized Kato class still requires the actual test vectors and reciprocity maps. Neither compatibility of the measure nor a nonzero finite-ray value proves that its study-prime first derivative, or the class at the rank-two specialization, is nonzero.

The [independent finite Fourier certificate](../scripts/r150-primitive-cells.mjs) additionally evaluates both trace cells separately at $\ell=17$, depths1 and2, using exact fields137 and3469. Four first columns, including nonunit columns, and ten dual probes give80 cell equalities per depth. The root executed this entire certificate natively; both depths passed. This finite check supports the normalization, while the two-cell proof above applies to all the stated primitive depths.
