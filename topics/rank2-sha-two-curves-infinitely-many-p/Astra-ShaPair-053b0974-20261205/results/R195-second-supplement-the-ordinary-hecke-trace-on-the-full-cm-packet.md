# R195 second supplement: the ordinary Hecke trace on the full CM packet at the auxiliary division prime

Use the weight-two $137\times1$ packet of R108, R118 (with its orientation correction) and R130. Let $K=\mathbf Q(i)$, let $\psi=\rho\eta^c$ in the outgoing-functions convention, and choose the ordinary embedding at a sufficiently large split study prime $p$. Fix an inert auxiliary prime $\ell$ on R130's full old progression, with $m=p^a\Vert(\ell+1)$, $a\ge1$. At $\ell$ the old central character is $+1$. The projective residue torus has order $\ell+1$; its quotient by the image of the global Gaussian units has the same $p$-part. As $K$ has class number one, this supplies an actual ring class quotient $C_m=\langle x\rangle$ of conductor $\ell$. All the characters below are trivial on the old part of this quotient. In particular the dyadic and $137$-adic local types of all the selected forms are fixed. The auxiliary neat level used to describe the CM points in R130 merely repeats eigensystems and is unnecessary for the good Hecke algebra.

Choose a coefficient DVR $\mathcal O$ containing the fixed values in this $p$-adic embedding, and write $\Lambda=\mathcal O[[W]]$ for the ordinary weight branch through weight two. Denote the ordinary CM family through $\mathrm{AI}(\psi)$ by $F_1$. Over $\Lambda$ the two characters on $G_K$ inducing this family are the CM character $\Psi$ and its conjugate $\Psi^c$: in a principal Gaussian ideal prime to the old conductor and $p$, the universal factor is the group-like value of its selected $p$-adic unit component, with fixed finite part and Teichmüller component. Class number one and the fixed choices of the finite and infinity types give values in $\Lambda^\times$ on $G_K$. For $z^m=1$, let $\vartheta_z(x)=z$ and let $F_z$ be the family induced by $\Psi\vartheta_z$, over $\mathbb I_z=\mathcal O[z][[W]]$. A subscript $1$ always means the trivial auxiliary character. In all displayed ideal identities generators obtained from different canonical periods may differ by a unit.

Put $\Sigma=\{\ell\}$. Let $A=\mathbb T_\Sigma$ be the ordinary algebra of Maksoud's Theorem 14, with the residual representation of $F_1$ and its chosen ordinary filtration. Its level is $N_0\ell^2$, where $N_0$ is the old tame conductor. Indeed the residual representation is unramified at $\ell$, so its inertia coinvariants have dimension two. At the fixed bad primes the finite inertia has order prime to every sufficiently large $p$ and the old characteristic-zero conductor is preserved by reduction. In this one local algebra $U_\ell=0$ and the good Hecke operators generate. In the trivial branch one takes the $\ell$-depletion of $F_1$, which at classical weight $k$ with nebentype $\varepsilon$ is $F_1-a_\ell(F_1)V_\ell F_1+\varepsilon(\ell)\ell^{k-1}V_{\ell^2}F_1$. Here $a_\ell(F_1)=0$ throughout the family. Each $F_z$ for $z\ne1$ already has conductor exponent two at $\ell$ and $U_\ell=0$. The uniform choice of local ring matters when comparing these specializations.

## The integral CM quotient and its two different ideals

The image of $A$ on this specified collection of CM families is exactly
$$
                         R=\Lambda[C_m].
$$
For $g\in G_K$, let $x^{v(g)}$ be its image in the auxiliary torus quotient. The universal split trace is
$$
     t(g)=\Psi(g)x^{v(g)}+\Psi^c(g)x^{-v(g)}.
$$
The trace vanishes on the other coset of $G_K$. Evaluation on all $m$ characters embeds $R$ in their characteristic-zero product. The good Hecke operators therefore have image in $R$. Conversely, Chebotarev and the continuity of the universal trace show that every $t(g)$ lies in the image: the algebra $A$ is finite over the complete local weight algebra with finite residue field, hence compact, and its image is closed. Choose $g$ with $v(g)=1$ and $h$ in tame inertia at the connected study place with $\overline{\Psi}(h)\ne\overline{\Psi^c}(h)$. The auxiliary quotient is unramified there. The traces $t(g)$ and $t(hg)$ give two equations for $x$ and $x^{-1}$; their determinant is $\Psi(g)\Psi^c(g)(\Psi^c(h)-\Psi(h))$, a unit in $\Lambda$. This proves surjectivity.

On the division side take the level at $\ell$ given by the inverse image of the kernel of the full $C_m$ in the projective unit group, and retain the original old vector away from $\ell$. For each nontrivial $\vartheta_z$ its local induction is depth-zero supercuspidal: its restriction to the residue units and the conjugate have ratio $\vartheta_z^2\ne1$. Its division transfer contains the two torus lines $\vartheta_z^{\pm1}$ as in R130. The trivial character gives an unramified principal series on the split group, so it has no division transfer at $\ell$. Thus the good Hecke image on precisely the transferred CM families is
$$
            R_D=\Lambda[X]/(1+X+\cdots+X^{m-1}).
$$
This statement about good operators on the indicated packets uses their characteristic-zero transfer and the integral image just computed. It compares neither polarizations nor the full integral homology of two Shimura curves.

Over a ring containing the $m$-th roots of unity, evaluation at a root $z$ of a monic separable $P$ in the order $\Lambda[X]/P(X)$ has congruence ideal $(P'(z))$. Indeed the kernel is $(X-z)$ and its annihilator is generated by $P(X)/(X-z)$. Thus, for every $z\ne1$, the full and transferred CM orders give respectively
$$
                       (m),\qquad (m/(z-1)).
$$
For $m=p$ the second is the cyclotomic different, up to a unit. At larger depths it includes the other nontrivial characters of all orders in $C_m$.

## Divisibility in the group ring

The residual representation is absolutely irreducible and distinguished at $p$. Its two characters on $G_K$ are distinct on tame inertia, and an element in the other coset interchanges them. Thus the (CR) hypothesis of Maksoud holds. Theorem 14 and Proposition 7 give a reduced finite flat ordinary algebra $A$ with $A^\vee=\operatorname{Hom}_\Lambda(A,\Lambda)$ free of rank one over $A$. Fix a generator $u$ and define $D_A\in A$ by
$$
                          u(D_A t)=\operatorname{Tr}_{A/\Lambda}(t).
$$
After coefficient extension splitting the generic Hecke algebra, the trace is the sum of its distinct normalized eigensystems under the $q$-coefficient duality. By Maksoud's Definition 4, equation (16), and Theorem 12, $D_A$ gives the universal adjoint generator up to an $A$-unit. Equivalently the equality can be checked with each coefficient ring $\mathbb I_z$: after scalar extension the evaluation $\lambda_z$ has a single generic factor $\operatorname{Frac}\mathbb I_z$; the Frobenius duality identifies its integral kernel annihilator with the line generated by the preimage under $u$ of the functional $\lambda_z$. On the evaluation factor this preimage and $D_A$ have the same value. Hence $(\lambda_z(D_A))$ is exactly the corresponding congruence ideal, without a choice of splitting field for the other factors.

Let $\pi:A\twoheadrightarrow R$ be the quotient. The coefficient $v(r)=[1]r$ generates $R^\vee$, and $\operatorname{Tr}_{R/\Lambda}(r)=m v(r)$. There is a unique $\widetilde B\in A$ such that $u(\widetilde B t)=v(\pi t)$ for all $t$. Perfectness gives $\widetilde B\ker\pi=0$. Put $B=\pi(\widetilde B)$. If $r=\pi(t)$, then
$$
 v(\pi(D_A)r)=u(\widetilde B D_A t)
 =\operatorname{Tr}_{A/\Lambda}(\widetilde B t)
 =\operatorname{Tr}_{R/\Lambda}(Br)=m v(Br).
$$
For the middle trace equality the generic quotient is a direct factor and $\widetilde B$ vanishes in the complementary factors. Both sides are integral already. The perfect coefficient pairing on $R$ gives the group-ring equality
$$
                             \pi(D_A)=mB.                         \tag{1}
$$

Maksoud's Proposition 15 and equation (17) at the spherical branch $F_1$ give
$$
 (D_A(1))=(L_p(\mathrm{ad}\,F_1))\bigl((\ell-1)
       (a_\ell(F_1)^2-\theta_{\mathbb I}(\ell)(1+\ell)^2)\bigr)
           =(m^2L_p(\mathrm{ad}\,F_1)).
$$
The diamond factor is a unit and $\ell-1$ is prime to $p$. In particular $B(1)\in m\Lambda$, including when the original congruence ideal is itself nontrivial. Since $B$ is integral in $R$, $B(z)-B(1)\in(z-1)\mathbb I_z$ and $z-1$ divides $m$. At each nontrivial $z$ the family has primitive level $N_0\ell^2$, so the same Proposition 15 introduces no old multiplier. Consequently
$$
                 L_p(\mathrm{ad}\,F_z)\in m(z-1)\mathbb I_z .
                                                                    \tag{2}
$$
Individual divisibilities by $m$ on the normalization of the CM order would not yield the extra factor. Equation (1) is the integral assertion used to obtain it.

## The classical ordinary adjoint local conditions

For clarity, (CR') in Maksoud's Theorem 3 holds here. The residual characters remain distinct on $G_{K(\mu_p)}$: the two independent tame inertia groups at the split study primes contain, after multiplication, elements with axis values $b,b^{-1}$ and cyclotomic value one, where $b^2\ne1$. They do not change the old characters. As $K\cap\mathbf Q(\mu_p)=\mathbf Q$, there is also an element outside $G_K$ fixing $\mu_p$ and interchanging the axes. Hence the restriction to $G_{\mathbf Q(\mu_p)}$ is absolutely irreducible. The forms are twist-minimal. At 2 the inducing character is nontrivial on $-1\in1+(1+i)^2$; all norm twists are trivial on $-1$, and the original conductor is $(1+i)^3$. At 137 the two split inducing characters have quotient of conductor exponent one. At $\ell$ the ratio of the two inertia characters is the nontrivial $\vartheta_z^2$; a rational twist cannot make either the tame non-norm character or its conjugate unramified. All remaining good places are minimal already.

At $\ell$ the unramified quadratic twist fixes the local induction from the unramified quadratic extension. Hence $\ell$ belongs to Maksoud's exceptional set $\Sigma_e$. Its factor $1+\ell^{-1}$ generates $(m)$. The only other possible exceptional prime is 2, with factor $3/2$, a $p$-unit. By Theorem 3, for the Pontryagin dual $X_z$ of the primitive ordinary adjoint Selmer group of $F_z$,
$$
               \operatorname{char}_{\mathbb I_z}(X_z)
                      \ \subseteq\ (z-1)\mathbb I_z .             \tag{3}
$$
Here and below the local conditions are unramified away from $p$, and at $p$ the restriction to inertia in the quotient by the raising nilpotent line in $\mathrm{ad}^0$ is zero.

Write $w=W-w_2$ for the weight-two parameter and $\mathcal D=\mathrm{ad}^0(T_{F_z})\otimes_{\mathbb I_z}\mathbb I_z^\vee$, where $\mathbb I_z^\vee$ is the Pontryagin dual. Multiplication by $w$ is onto, with kernel the classical discrete adjoint $\mathcal D_2$. There are no $G_{\mathbf Q}$-invariants in $\mathcal D$, by residual absolute irreducibility, trace zero, and induction on finite length. Thus $H^1(\mathbf Q,\mathcal D_2)=H^1(\mathbf Q,\mathcal D)[w]$, with the same allowed ramification set on both sides. At good places and at the fixed bad places other than $\ell$, the inertia invariants are cofree direct summands, using the prime-to-$p$ old inertia action. At $\ell$, in the inducing basis, the three inertia characters on the adjoint are $1,\vartheta_z^2,\vartheta_z^{-2}$, constant in $W$. The invariant module consists of a cofree summand and two summands dual to $(\mathcal O[z]/(z^2-1))[[W]]$. Multiplication by $w$ on this latter compact module is injective even though its coefficient ring need not be a domain (translate the parameter in the complete local ring). It follows that $w$ is surjective on the discrete inertia invariants. At $p$ the CM representation is split along its ordinary lines. In the ordinary adjoint quotient the diagonal line has trivial inertia, and the other character has nontrivial tame inertia on this weight branch. The quotient's inertia invariants are again cofree. These checks give injectivity of every required local $H^1(I_v,-)$ specialization map, using the indicated ordinary quotient at $p$. The global identification therefore restricts to exact control
$$
             \mathrm{Sel}_{\rm ord}(\mathrm{ad}^0 F_{z,2})^\vee
                         \simeq X_z/wX_z .                         \tag{4}
$$
The zeroth Fitting ideal of the finitely presented torsion module $X_z$ is contained in its characteristic ideal, by localization at the height-one primes of the regular ring $\mathbb I_z$. Fitting ideals commute with (4). Thus the classical dual is nonzero. If finite, it has $\mathcal O[z]$-length at least $v_{\mathcal O[z]}(z-1)$, in uniformizer-normalized valuation.

On the actual induced lattice the adjoint decomposes integrally, since $p>2$, as the diagonal character $\chi_{K/\mathbf Q}$ and the induction of $(\psi/\psi^c)\vartheta_z^2$, up to exchanging the two axes. On the diagonal summand (4) imposes unramifiedness at $p$ as well. Restriction to $K$ is injective and gives an everywhere-unramified class with trivial coefficients; $K$ has class number one. Thus the forced classical group occurs on the off-diagonal induced summand.

For comparison, at weight two take the matching division torus line at $\ell$ and its dual, giving the compact torus quotient Haar mass one. The local rank-two Weil induction is induced by $\mu\vartheta_z$, with unramified unitary $\mu(\ell)=-1$: the central character at $\ell$ is $+1$ and induction contributes the unramified quadratic rectifier. The old characters are trivial at the uniformizer on the chosen progression. On either matching toric branch the base-change $L$-factor has unramified constituent $\mu$ and ramified constituent $\mu\vartheta_z^{\pm2}$. Its value at $1/2$, the adjoint factor at 1, and the quadratic $K/\mathbf Q$ factor at 1 all equal $(1+\ell^{-1})^{-1}$. The normalized integral of Cai–Shu–Tian, §3A, p. 2556, is therefore $1-\ell^{-1}$, a $p$-unit, for this choice of Haar measure and eigenlines.

Equations (1)–(4) measure a congruence in the split ordinary Hecke algebra containing both the old and supercuspidal packets. The transferred CM order supplies a separate, explicit comparison of good operators. Passing from either comparison to the polarization of the saturated Jacobian map in R130 would require an integral period comparison on that particular division curve. The adjoint Selmer group in (4) has its stated inertia conditions and coefficient representation. The original usual Selmer group and the primitivity of its marked CM point remain separate arithmetic questions.


## The precise local difference and the limit of the divisibility

Here the adjective primitive refers to removing the imprimitive Euler factors in the family theorem. It does not change the explicitly stated inertia definition of the Greenberg local condition. This distinction is material. At $K_\ell$ let
$$
 \chi=(\psi/\psi^c)\vartheta_z^2,\qquad
 T_\chi=\mathcal O[z](\chi),\quad V_\chi=T_\chi\otimes\operatorname{Frac}(\mathcal O[z]),
 \quad D_\chi=V_\chi/T_\chi .
$$
The inertia character is $\vartheta_z^2$. A Frobenius lift given by the rational uniformizer $\ell$ has $\chi$-value one: the CM ratio and the projective ring-class character are both trivial on this rational element. Therefore
$$
 V_\chi^{I_\ell}=0,\qquad
 D_\chi^{I_\ell}\simeq\mathcal O[z]/(z^2-1),\qquad
 H^1_{\rm unr}(K_\ell,D_\chi)
   =D_\chi^{I_\ell}/(\operatorname{Fr}_{K_\ell}-1)D_\chi^{I_\ell}
   \simeq\mathcal O[z]/(z^2-1).
$$
The last group has length exactly $v_{\mathcal O[z]}(z-1)$, since $z+1$ is a unit. By contrast the image of $H^1_{\rm unr}(K_\ell,V_\chi)$ in $H^1(K_\ell,D_\chi)$ is zero. Shapiro's lemma leaves one copy of this difference for the off-diagonal induced summand over $\mathbf Q_\ell$.

In particular a nonzero invariant torsion element $d$ gives an unramified cocycle with value $d$ on Frobenius and zero on inertia. It is permitted by the Greenberg condition. The connecting classes from $H^0(K_\ell,D_\chi)$ can have zero Frobenius coordinate, but they are the kernel of the coefficient-change map and do not exhaust the inverse image of the unramified local group. Thus (3)–(4) alone do not force a zero Frobenius coordinate on the original residual divided-monodromy class. To force a nonzero global class satisfying the stricter propagated local condition at $\ell$, one would still have to bound the actual local image below the full group above, or prove that the global length exceeds this local length. No such improvement is asserted here.

The integral Frobenius-algebra argument itself cannot supply a second extra factor. For example the finite flat reduced complete intersection
$$
 A_0=\Lambda[X]/\bigl((X^m-1)(X-1+m)\bigr)
$$
surjects onto $R=\Lambda[C_m]$. Its Frobenius functional takes the coefficient of $X^m$, and its trace element is the derivative of the displayed monic polynomial. At the trivial root it has value $m^2$; at a nontrivial $m$-th root $z$ its value is
$$
                       m z^{-1}(z-1+m).
$$
For odd $p$, $v(z-1+m)=v(z-1)$, because $v(m)>v(z-1)$. Thus this example attains exactly the divisibility $m(z-1)$ proved above. This is an algebraic sharpness example for the available trace data, not an identification with the actual ordinary Hecke algebra. A stronger conclusion for that algebra needs an additional arithmetic property.

Primary sources: A. Maksoud, [A canonical generator for congruence ideals of Hida families](https://doi.org/10.1007/s40687-026-00598-y), Research in the Mathematical Sciences 13 (2026), article 18, Definition 4, Theorems 3, 12, 14, 17, Proposition 15, equations (16), (17), (19); L. Cai, J. Shu, Y. Tian, [Explicit Gross–Zagier and Waldspurger formulae](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf), Algebra & Number Theory 8 (2014), §3A.
