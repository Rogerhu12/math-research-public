# The exact wild period of the genuine conductor-p-squared companion on the ramified 627 packet

**会话核验：2026-11-30。** 接续[四个原完整种数包及 wild 群环单位](R1082-four-complete-genus-packets-and-actual-wild-group-ring-units.md)，companion 的整归一沿用[原 old/new 首位投影](R1082-integral-old-new-projector-first-carry.md)。根核同一原 E137、真 p²-new 局部型与全部 proper ring-class 纤维；末节的 β 因子按已核 Cai–Shu–Tian 原式逐项比较。

Continue (I1)–(I5) and (J1)–(J3) on their common progression. Write $C=\operatorname{Pic}(\mathcal O_L)$ and $C'=\operatorname{Pic}(\mathbf Z+p\mathcal O_L)$, $L=\mathbf Q(\sqrt{-627p})$. Use the actual $p^2$-new CM companion $g=\theta(\psi_{137}\eta_p)$ and $h$ for the scalar form of $E_{137}$. The fixed prime-to-$p$ test of $g$ is the one used in the original coefficient-module comparison, including the full $137$ norm twist and the common actual finite type at $2$. Do not substitute a different fixed twist for either form.

**K1. A normalized test on the actual ordered path.** At a vertex represented by its lattice, let $G=\mathrm{PGL}_2(\mathbf F_p)$ and $T$ a nonsplit finite Cartan, and use the actual integral cuspidal type $\mathcal T$ of $g$ with residual quotient $1$. Its dual has the trivial subrepresentation. Normalize the integral global companion as in *An integral old and new projector and the first coefficient of the entire toric sum*, in the paragraphs “The exact local projector” and “Actual signed first coefficient” (R1082). Namely its vector-valued form maps to the physical fixed $h$ in that residual quotient. Before the common fixed tame twist this starts with the scalar vector for $E_1$. Twisting its whole tame data by $\chi_{137}\circ\mathrm{nrd}$ on both sides gives the stated normalization for $h$. Fixed averaging denominators are $p$-units. In this normalization the dual nonsplit-Cartan functional $\lambda_T$ reduces to the map to the trivial quotient: it pairs to one with the primitive $T$-invariant vector, and the invariant line is identified by the integral prime-to-$p$ averaging projector.

An ordered pair of distinct directions in $\mathbf P^1(\mathbf F_p)$ has stabilizer a split diagonal torus $D$. Put $\lambda_D=\lambda_T e_D$ with $e_D=|D|^{-1}\sum_{d\in D}d$. It is invariant under $D$ and reduces to the same trivial functional. The invariant line is unique: on the true characteristic-zero type the trace is $p-1$ at one and zero at every nonidentity split regular element. This gives dimension one after averaging over $D$ of order $p-1$. Pairing with $\lambda_D$ at the middle vertex $y$ and transporting both flags gives a fixed integral $g_D(z,y,w)$ on the resulting ordered nonbacktracking path. Its stabilizer in the maximal compact at $y$ is the inverse image of $D$, which is conjugate to the usual $K_0(p^2)$ in $\mathrm{PGL}_2(\mathbf Q_p)$, since both stabilize this oriented length-two segment. It satisfies
$$
                 g_D(z,y,w)\equiv h(y)\pmod p .                    \tag{K1}
$$
The character traces of this physical type are defined over $\mathbf Z_p$: $p$ acts by inversion on the Teichmüller norm-one group of order $p+1$. The integral comparison may equivalently be carried out over an unramified finite local coefficient extension, with uniformizer $p$. In particular the modulus in (K1) is the integer $p$, before adjoining the wild character values.

Fix the incoming direction at $y$. Its upper unipotent subgroup $N$ acts simply transitively on the $p$ other directions. The true characteristic-zero type has $\tau^N=0$ by cuspidality. Thus, exactly and with the original fixed marked weights,
$$
                   \sum_{w\ne z}g_D(z,y,w)=0.                     \tag{K2}
$$
This is the trace from the actual conductor-two path to its first edge, without dividing by $p$.

**K2. The full class-group calculation before and after division.** For any one of the four characters $\theta$ from (J1), fix the origin for the canonical order-class factor $C'\simeq C\times U$ with $U\simeq(\mathbf F_p,+)$ as in (J3). Index the children of $y=z_{a\mathfrak p}$ other than $z_a$ by $w(a,k)$ over its proper class $a\mathfrak p$, with $k\in U$. The full coefficient is
$$
 G_\theta(k)=\sum_{a\in C}\theta(a)g_D(z_a,z_{a\mathfrak p},w(a,k)).
$$
All three vertices of the evaluation use a single automorphic level, with the other-place data transported and never chosen separately for $k$. From (K1)–(K2),
$$
  G_\theta(k)\equiv A_\theta:=s_\theta P_\theta\pmod p
          \text{ for every }k,\qquad \sum_{k\in U}G_\theta(k)=0,
               \quad s_\theta=\theta(\mathfrak p).                \tag{K3}
$$
Here $A_\theta$ is a unit by the complete genus-period theorem (J1). Let $b_\theta(k)=(G_\theta(k)-A_\theta)/p$ in the unramified integral coefficient ring. Then $\sum_k b_\theta(k)=-A_\theta$ exactly, so $\sum b_\theta(k)[k]$ is a unit of its $U$-group ring. In an integral model the identity is
$$
   \sum_k G_\theta(k)[k]
      = A_\theta\sum_k[k]+p\sum_k b_\theta(k)[k].                 \tag{K4}
$$
For every nontrivial character $\nu:U\to\mu_p$ this yields
$$
  \frac{1}{p}\sum_k\nu(k)G_\theta(k)\equiv-A_\theta
                                  \pmod{\zeta_p-1},\qquad
             v_p\!\left(\sum_k\nu(k)G_\theta(k)\right)=1.        \tag{K5}
$$
The choice of inverse character makes no change to this congruence. This is a proper toric period: the local stabilizer of the ordered path inside the torus units is precisely $\mathbf Z_p^\times(1+p\mathcal O_{L_p})$. The class lies above $a\mathfrak p$ rather than $a$, so an intrinsic $\theta\nu$-period written with the downstairs class as argument differs by the displayed sign $s_\theta$; an initial change of wild origin multiplies by a root of unity which is one in (K5). All other local stabilizers are those of the original properly marked vector. Thus in particular the complex Rankin central value for $g$ over $L$ with each of these actual characters of conductor $p$ is nonzero, by the definite toric period formula. The $p$-adic valuation in (K5) is stated for this unaveraged integral automorphic period, independent of any assertion about Petersson or motivic period normalization. The corresponding unaveraged proper period of $h$ on the terminal vertices $w(a,k)$ is a unit by (J3).

**K3. The exact local factors on the two tests.** Both periods sample the same ring class character $\theta\nu$ with nontrivial $\nu$. Normalize the Haar measure of $L_p^\times/\mathbf Q_p^\times$ to one. Its units modulo scalars and its ramified uniformizer coset each have mass $1/2$, and $\theta$ is trivial on the units. For the scalar $h$ take the spherical vector based at the child $w$. The stabilizer in the torus units has index $p$. Inside the unit orbit every other image of this child lies at distance two. The normalized spherical function at distances one, two and three is respectively $0,-1/p,0$ by the Hecke recurrence with $a_p=0$. The uniformizer interchanges the stable edge endpoints, taking each child of one endpoint to a child of the opposite endpoint; its distance from $w$ is three. It follows for the normalized matrix-coefficient integral that
$$
                  I_p(h,\theta\nu)=\frac{p+1}{2p^2}.            \tag{K6}
$$

For $g_D$, the $p$-adic type realizes depth-zero compact induction from the center times the vertex stabilizer. Thus the matrix coefficient of two vectors supported on that vertex vanishes on the uniformizer coset moving the vertex. The torus units at the middle vertex reduce to its full unipotent group $N$. In characteristic zero $\tau|_N$ contains each nontrivial additive character once: there are no invariants, conjugation by $D$ permutes the $p-1$ nontrivial characters transitively, and $\dim\tau=p-1$. The $D$-fixed vector, transported to the specified ordered path, has equal squared projections to all these lines by a $G$-invariant Hermitian norm. Each projection has squared norm $1/(p-1)$ times its norm. Consequently
$$
                  I_p(g_D,\theta\nu)=\frac1{2(p-1)}.            \tag{K7}
$$
Here the second endpoint of the marked path specifies the splitting $D$ which normalizes the unipotents fixing the incoming line. Both projections in (K6),(K7) are unchanged by reversing $\nu$.

In the normalized local factor of Cai–Shu–Tian, §2 equation (2.1), the ramified quadratic character of $L_p$ has $L_p(1,\chi_L)=1$. Both local base-change Rankin factors are one since the character $\nu$ is wild and both representations are at most tamely ramified over $L_p$. Indeed the nontrivial character of $1+\mathfrak p_L$ modulo central units and $1+p\mathcal O_{L_p}$ is nontrivial on wild inertia. At the scalar spherical place the two Satake eigenvalues have ratio $-1$, hence
$$
 L_p(1,\mathrm{Ad}\,h)=((1-p^{-1})(1+p^{-1})^2)^{-1}.
$$
For the depth-zero supercuspidal induced from the unramified quadratic field the adjoint has a single unramified quadratic line; its remaining two inertia characters are nontrivial since the torus character has order $p+1>2$. Therefore $L_p(1,\mathrm{Ad}\,g)=(1+p^{-1})^{-1}$. After multiplication by these adjoint factors, with the same $\zeta_p(2)$ and quadratic factor on both sides, the two normalized toric factors coincide exactly:
$$
  \frac{\beta_p(g_D,\theta\nu)}{\beta_p(h,\theta\nu)}
      =\frac{p^2}{p^2-1}(1-p^{-2})=1.                              \tag{K8}
$$
This local identity preserves the difference between the global integral period valuations one and zero. Comparing algebraic central values themselves further requires the global adjoint and automorphic period data. The faithful character $\nu$ is not a genus character, and its automorphic induction to $\mathbf Q$ is irreducible. In particular its Rankin factors cannot be replaced by the two rational quadratic factors of the order-one packet. The original bad condition concerns the untwisted genus on a different whole middle coefficient, whose value is not determined by (K5).
