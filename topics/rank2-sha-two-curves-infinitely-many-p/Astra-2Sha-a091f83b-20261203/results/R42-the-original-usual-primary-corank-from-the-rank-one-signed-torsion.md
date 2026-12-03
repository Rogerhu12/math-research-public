# An exact rank-one signed defect for either original usual Tate–Shafarevich group

Use $d=137$ or $219$, $K=\mathbf Q(i)$, and **any** sufficiently large inert $p$ in the range of the original full cofactor and signed-line comparisons [R20](R20-joint-local-tate-pairing-of-the-two-original-robert-units.md) and [R23](R23-the-actual-cyclotomic-normal-derivative-of-the-mixed-tate-pairing.md). There is no condition on $\eta(p)$. Keep $A=L[[Z]]$ for the characteristic-zero completion along the original Gaussian anticyclotomic axis. For the rank-one character $T_d=\bar\psi_d\rho_Z$, let $D_d:A^{n+1}\to A^n$ be its original global matrix and $J_d$ its localization into the free rank-two module $\mathcal H=H^1(K_p,T_d)$. Write $h_d=\operatorname{length}_A\operatorname{coker}D_d$, and let $u_d$ generate $\ker D_d$ primitively. Let $\mathcal L_d\subset\mathcal H$ be the original saturated root-number signed line, with a primitive generator $v_+$. Define $b_d$ by $J_du_d=\ell_d v_+$ with $\operatorname{ord}_Z\ell_d=b_d$. The local Robert scalar $A_d$ of R23 has $\operatorname{ord}_Z A_d=h_d+b_d$, by the global cofactor theorem and Smith form. The finiteness of both lengths and the nonvanishing of $\ell_d$ are established in R23 and R39 §2; the latter proof of these single-source facts has no hypothesis on $\eta(p)$.

**Theorem.** The Selmer complex $\mathscr S_{d,+}$ imposing this signed line has degree-two cohomology of rank one. Write $Y_d=H^2(\mathscr S_{d,+})_{\rm tors}$. Then
$$
 \tau_d:=\operatorname{length}_A Y_d
        =h_d-b_d=2h_d-\operatorname{ord}_Z A_d\in2\mathbf Z_{\ge0}.       \tag{1}
$$
The number of positive elementary-divisor exponents of $Y_d$, counted with multiplicity, is
$$
        \dim_L(Y_d/ZY_d)
        =\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty].
                                                                            \tag{2}
$$
In particular the following are equivalent:
$$
 \Sha(E_d/\mathbf Q)[p^\infty]\ \mathrm{finite}
 \quad\Longleftrightarrow\quad Y_d=0
 \quad\Longleftrightarrow\quad h_d=b_d
 \quad\Longleftrightarrow\quad \operatorname{ord}_Z A_d=2h_d.             \tag{3}
$$
This test permits arbitrarily large finite $h_d$. When $\eta(p)=-1$, the length for the two-source strict complex in [R39](R39-the-self-dual-anticyclotomic-plane-and-the-original-two-source-torsion-length.md) becomes
$$
                  t_p=\tau_a+\tau_b+2\min(b_a,b_b).                      \tag{4}
$$
Thus the exact missing assertion for the original problem restricted to the inert primes is that $\min(\tau_a,\tau_b)=0$ for infinitely many such $p$. Formula (3) supplies no distribution estimate for these lengths.

## 1. Which parts of (1) are already known

Agboola–Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves II*, Math. Res. Lett. 12 (2005), Prop. 3.3, Thms. 3.6, 4.2, (4.1), prove the rank-one assertion and the characteristic-ideal product for the compact relaxed elliptic units, their local index and the root-number signed torsion module. The equalities of signed and relaxed compact groups use the local direct sum of their Conjecture 3.5, proved by Burungale–Kobayashi–Ota. Their notation for the parity of finite-order characters uses a separate convention at the trivial character (Agboola–Howard, Remark 3.2). We identify the sign by the line containing the actual elliptic-unit localization, and determine its central specialization below.

The parent-topic [R1067 §99](../../../rank2-sha-infinitely-many-p/results/R1067-original-global-derived-classes-and-exact-tate-readers.md) already applies that characteristic-ideal product and obtains the implications when the original global unit has simple vanishing and the signed local scalar has order two. Those statements and the published product are used here as existing input. On the present original cofactor branches their global index equals $h_d$: a full cofactor in the DVR is exactly a primitive global generator times $Z^{h_d}$ up to a unit. Formula (2) and the reverse direction of (3) concern arbitrary finite values of this index. For references, see the [Agboola–Howard paper](https://web.math.ucsb.edu/~agboola/papers/bisi_mrl_2005.pdf) and [Burungale–Kobayashi–Ota, JIMJ 23 (2024), §3](https://doi.org/10.1017/S147474802300021X).

## 2. The signed condition as a self-dual local complex

Over $\mathbf Q$ put $V=\operatorname{Ind}_{K}^{\mathbf Q}T_d$. The character times its complex conjugate on $G_K$ is the cyclotomic character; on an order-two complex conjugation the determinant of induction is $-1$. Thus $\det V=A(1)$ and exterior product is an alternating $A$-bilinear polarization with the identity involution on $A$. At $p$, local Shapiro identifies its full complex with that of $T_d$ over $K_p=\Phi$. The central character and its Tate dual have no invariants, so the local complex has a free model $\mathcal H[-1]$. The central local invariants outside $p$ in $S$ vanish for the coefficient and its dual by potential good reduction, purity and local Euler characteristic. Derived Nakayama and modified cochains at the real place remove the other local terms as in R39 §1. 

Local Tate cup for this induced symplectic coefficient gives a perfect **symmetric** form $(\, ,\,)_p$ on $\mathcal H$: interchange of the two degree-one inputs and the alternating coefficient pairing each give a minus sign. The restriction to $\mathcal L_d\times\mathcal L_d$ vanishes. Indeed, the localization of the original nonzero global cofactor is $A_d v_+$. Its cup with itself is a global cup for $V$ with value in $A(1)$. Global reciprocity over $\mathbf Q$ gives zero for its local invariant at the unique $p$-place since at all other places the local coefficient cohomology contributing to this cup vanishes. This reasoning can be applied first at finite formal truncations and then passed to the limit. Consequently $A_d^2(v_+,v_+)_p=0$; $A_d\ne0$ and $A$ is a domain. The primitive vector $v_+$ splits $\mathcal H$. Under the perfect local form its row is primitive, so its perpendicular is a primitive rank-one summand containing $v_+$ and hence equals $A v_+$. In particular the quotient $\mathcal H/\mathcal L_d$ is the **integral $A$-dual** of $\mathcal L_d$ via local Tate duality. 

For the cochain local condition use $\mathcal L_d[-1]\to\mathcal H[-1]$ as an inclusion of the free single-degree models, and transport it to the continuous local complex. The local invariant pairing has target $A[-2]$. On the free models it is represented by the displayed symmetric matrix: a morphism $\mathcal H[-1]\otimes\mathcal H[-1]\to A[-2]$ is determined by this matrix. Its restriction to the signed subcomplex is the zero chain map and has the zero nullhomotopy. The orthogonality morphism for the quotient is an isomorphism on these same free complexes. Thus the nullhomotopy and its transpose agree on the chosen models; on transport one gets the corresponding compatible nullhomotopies in the derived localization diagram. Equivalently one can symmetrize the local chain pairing and its transported nullhomotopy, since $2$ is invertible. This verifies the local hypotheses for the general Selmer cup product and its transposition (Nekovář, *Selmer complexes*, §§6.3, 6.5, 6.7). These are complexes of characteristic-zero coefficients obtained from the earlier perfect models by localization and completion. The global Selmer pairing into $A[-3]$ is perfect and graded-skew with identity coefficient involution. The signed line is allowed as local cohomology data in this construction; no $G_{\mathbf Q_p}$-stable line in the supersingular representation is required. See [Nekovář, Astérisque 310 (2006)](https://www.numdam.org/item/AST_2006__310__R1_0/).

## 3. The two indices and specialization of the free line

Form the cone of global localization to $(\mathcal H/\mathcal L_d)[-1]$, shifted by $-1$. Its cohomology in degree one is the entire $A u_d$: the localized global line lies in $\mathcal L_d$. Its square presentation has top rows $D_d$ and a final row obtained by projecting localization to $\mathcal H/\mathcal L_d$. Its generic corank is one, hence $H^2$ has rank one. The boundary of the localization triangle gives an exact sequence
$$
 0\longrightarrow \mathcal H/\mathcal L_d
  \xrightarrow{\partial} H^2(\mathscr S_{d,+})
  \longrightarrow \operatorname{coker}D_d\longrightarrow0.             \tag{5}
$$
By PT the primitive global class $u_d$ gives a primitive functional on the rank-one free quotient of $H^2$: dualize the two-term free model to obtain the isomorphism $H^1\simeq\operatorname{Hom}_A(H^2,A)$. The composite of that functional with $\partial$ is evaluation against $J_du_d$ under the perfect pairing of $\mathcal H/\mathcal L_d$ and $\mathcal L_d$. This is the functoriality of dual localization triangles, or the boundary formula for the Selmer cup product. Its image has index ideal $(Z^{b_d})$. Since the image of $\partial$ in (5) is torsion-free and has this index in the free quotient, (5) gives $h_d=\operatorname{length}_A Y_d+b_d$. This recovers the length identity in (1) on the precisely normalized branches.

On the minimal model over $A$, use a graded-skew chain representative of PT by averaging with its negative graded transpose, as in R39 §2. The degree-$(1,2)$ matrix is invertible by minimality and residue-field duality. Therefore the differential is an alternating square matrix after identifying its target with the dual of its source. It has generic nullity one. Hence the size of the minimal matrix is odd; its elementary divisors of finite positive order occur in pairs by the ordinary alternating normal form over a DVR. This proves the parity in (1).

Write $s_d=2+\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$, an even integer by the known $p$-parity theorem and the sign $+1$ of the original curve. The central relaxed cohomology has dimension $s_d$, equals its usual Selmer subspace, and maps onto the actual local finite Kummer line $H_f$ by R20 and [#17 R13 §1](../../Astra-ShaPair-4ec5e805-20261203/results/R13-original-robert-one-prime-derivatives-and-the-first-fine-fitting-ideal.md). Here a nontorsion rational point supplies nonzero localization. The signed line specializes as a direct summand of $\mathcal H/Z$: if it equaled $H_f$, then the signed central kernel would have dimension $s_d$, an even number. The minimal alternating model just proved that this dimension is odd, since reduction of its minimal differential is zero and its size is odd. Thus the signed specialization and $H_f$ are distinct lines. The central signed kernel is exactly the central strict kernel and has dimension $s_d-1$. This conclusion uses both the actual finite Kummer image and the alternating rank computation, independently of the names attached to the signs.

In the two-term DVR presentation the number of positive elementary-divisor exponents is the central nullity minus the generic nullity, hence $(s_d-1)-1=s_d-2$. This proves (2). The same comparison gives a canonical exact sequence
$$
 0\longrightarrow A u_d/ZA u_d\longrightarrow
        H^1_{\rm str}(K,\bar\psi_d)\longrightarrow Y_d[Z]\longrightarrow0
$$
with the fixed Shapiro and coefficient identifications. The first map is nonzero, whether or not the usual primary group is finite. When that group is finite, it identifies the central primitive class with the strict Mordell–Weil Kummer line. A separate divisibility estimate is required to conclude that the last module vanishes. Finally a finitely generated torsion module over the local DVR is zero if and only if its reduction modulo $Z$ is zero. The usual primary group is cofinitely generated, so its zero corank is equivalent to finiteness. This proves (3), and substitution into R39 (4) proves (4).
