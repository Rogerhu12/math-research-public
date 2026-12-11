# R1962 — One integral Alexander module for every marked Prym and the fixed logarithm extension behind the six Frobenius coefficients

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-integral-alexander-module-for-every-marked-prym-and-the-fixed-logarithm-extension.md)。以下保留全部证明正文。

# One integral Alexander module for every marked Prym and the fixed logarithm extension behind the six Frobenius coefficients

Let $K=\mathbf Q(\sqrt{-3})$, let $E:y^2=x^3+225$, and use the actual six $K$-rational marks $D$ and function $U$ of the marked Frobenius construction. Its divisor consists of three distinct simple zeros and three distinct simple poles. In particular its map $X=E\setminus D\to\mathbf G_m$ has primitive geometric winding character. Over $K$ let $C_m$ be the smooth compactification of $s^m=U$ and $B_m$ the connected norm kernel in $J(C_m)\to E$. We keep the finite-level rigidification of $U$, including its constant. Replacing it by another constant multiple changes the arithmetic action on the logarithm local system.

**The integral lattice at every level.** Choose a complex embedding and write $\widetilde X$ for the infinite cyclic cover classified by the winding of $U$. Let $R=\mathbf Z[t,t^{-1}]$, $Y=t-1$, and define
$$
 \mathcal A=H_1(\widetilde X,\mathbf Z),\qquad
 \mathcal B=\ker(\mathcal A\longrightarrow H_1(E(\mathbf C),\mathbf Z)),\qquad
 N_m=1+t+\cdots+t^{m-1}.
$$
The map to $E$ uses the covering followed by inclusion. For every $m>1$ the natural map into the compactified cover induces
$$
 \mathcal B/N_m\mathcal B \ \xrightarrow{\ \sim\ }\ H_1(B_m(\mathbf C),\mathbf Z).
 \tag{1}
$$
It commutes with pushforward down the tower. In particular the right side is free of rank six over $R/(N_m)$.

For the integral computation retract $X(\mathbf C)$ to a graph with seven loops. Take two elliptic loops and five meridians, including a meridian $d_1$ of a simple zero. They give a free basis, as follows also by eliminating the sixth meridian from the usual surface presentation. Keep $d_1$ and multiply each of the other six generators on the right by the power of $d_1$ making its winding zero. This is a free change of generators. In the two-term lifted chain complex the differential is now $(Y,0,\ldots,0)$. Thus $\mathcal A=R^6$, with two elliptic coordinates and four corrected meridian coordinates, and
$$
 \mathcal B=YR^2\oplus R^4.
 \tag{2}
$$
Indeed the two elliptic loops map to a basis for $H_1(E)$ and all meridians die there. The displayed bases are only used to verify the canonical map (1).

Put $R_m=R/(t^m-1)$. Before compactifying, $H_1$ is $R_m^6\oplus\mathbf Z N_m d_1$. A branch loop of winding $s_i=\pm1$ closes after $m$ turns; the sum of its translates has coefficient $N_m$ on its corrected meridian coordinate and $s_iN_m$ on $d_1$. The first meridian has boundary $N_m d_1$. These five independent boundaries generate the full subgroup killed by compactification, since the sixth is minus their sum. The resulting integral homology is therefore
$$
 R_m^2\oplus(R_m/\mathbf Z N_m)^4.
$$
The norm to $H_1(E)$ is augmentation on the first two coordinates. It is surjective, so the norm kernel of Jacobians is connected and its homology is exactly the lattice kernel. On each elliptic coordinate $YR\to YR_m$ has kernel $N_mYR$; on each corrected meridian $R\to R_m/\mathbf ZN_m$ has kernel $N_mR$. This proves (1). Pushforward along $C_{m'}\to C_m$ for $m\mid m'$ sends the images of the same lifted cycles to each other, proving compatibility.

**Arithmetic and the finite logarithm calculation.** Fix $p>3$ and form the completed coefficient ring $\Lambda=\mathbf Z_p[[\mathbf Z_p(1)]]$ with augmentation ideal $I$. Use the logarithm sheaf on $X_{\bar K}$ obtained by pulling back the geometric Kummer tower of $\mathbf G_m$ along the fixed $U$. Its fiber is a module over $\Lambda$ with the Galois action semilinear for the natural action on $\mathbf Z_p(1)$. Homology with these coefficients may equivalently be computed by the inverse limit of the cellular complexes for $s^{p^a}=U$ with pushforward transition; the terms are finite free at each level and surjective on chains. The geometric comparison gives the same completed complex $(Y,0,\ldots,0)$ for any chosen compatible generator $t$ of $\mathbf Z_p(1)$. Denote the resulting completed versions of $\mathcal A,\mathcal B$ by $\mathcal A_p,\mathcal B_p$. Both their geometric definitions and the map (1) are canonical on the marked tower. They are therefore equivariant for the semilinear arithmetic action; the choices of topological coordinates in (2) furnish no arithmetic splitting. This also follows by using geometric étale homology of the actual finite covers followed by its comparison with topological homology. In particular
$$
 T_p B_{p^a}=\mathcal B_p/N_{p^a}\mathcal B_p .
 \tag{3}
$$

In $\Lambda/I^2$ one has $N_{p^a}=p^a+\binom{p^a}{2}Y=p^a(1+(p^a-1)Y/2)$. Its last factor is a unit. Consequently the original entire first-order lattice at depth $a$ is
$$
 T_pB_{p^a}/I^2=(\mathcal B_p/I^2)/p^a.
 \tag{4}
$$
Here and below an ideal in the denominator means its product with the indicated module. No splitting of individual character lattices over $\mathbf Z_p$ has been used. At $a=1$ equation (4) is exactly the whole original rank-six relative Frobenius polynomial over $\mathbf F_p[Y]/Y^2$ on the subgroup fixing $\mu_p$. For $a>1$ the left side includes all nontrivial conductors dividing $p^a$ before quotient by $I^2$.

Let $M=[L\to E]$ be the fixed six-mark 1-motive. The finite kernel comparison in [the marked Prym tower](../notes/2026-12-11-one-fixed-integral-one-motive-through-every-layer-of-the-marked-prym-tower.md) identifies $B_{p^a}[Y]$ with $M[p^a]$ over $K$, with pushforward transition. Passing from kernel to coinvariants introduces a Tate twist:
$$
 \mathcal B_p/I\simeq T_pM(1),\qquad
 0\longrightarrow T_pM(2)\longrightarrow
 \mathcal B_p/I^2\longrightarrow T_pM(1)\longrightarrow0 .
 \tag{5}
$$
Indeed $Y$ is invertible rationally on the nontrivial-character homology in (3). Thus $v\mapsto Y^{-1}v\bmod T_p B_{p^a}$ identifies its integral $Y$-coinvariants with the kernel on the abelian variety after choosing $t$. For $g\in G_K$ one has $gYg^{-1}=t^{\chi_{\rm cyc}(g)}-1$, whose quotient by $Y$ has augmentation $\chi_{\rm cyc}(g)$. Hence this map carries the inverse cyclotomic factor in its arithmetic action, or canonically $T_pB_{p^a}/I\simeq B_{p^a}[Y](1)$. The maps commute with pushforward. Since $\mathcal B_p$ is free over $\Lambda$, multiplication gives $I\mathcal B_p/I^2\simeq(\mathcal B_p/I)\otimes (I/I^2)$ and $I/I^2=\mathbf Z_p(1)$. These facts give (5).

It suffices to use fixed finite logarithm sheaves in (5). Write $\mathscr L_k$ for the pulled-back coefficient sheaf truncated modulo $I^k$. The exact homology base-change sequence is
$$
 0\longrightarrow \mathcal A_p/I^k
 \longrightarrow H_1(X_{\bar K},\mathscr L_k)
 \longrightarrow \operatorname{Tor}_1^\Lambda(\mathbf Z_p,\Lambda/I^k)
 \longrightarrow0 .
$$
It follows from the above free chain complex, whose zeroth homology is the augmentation module. The transition from $k+1$ to $k$ on the Tor term vanishes; in the presentation with differential $Y$ its representatives lie in $I^k/I^{k+1}$. Meanwhile $\mathcal A_p/I^{k+1}\to\mathcal A_p/I^k$ is onto. Therefore $\mathcal A_p/I^3$ is exactly the image of $H_1(X_{\bar K},\mathscr L_4)\to H_1(X_{\bar K},\mathscr L_3)$. Take in this image the kernel of the canonical specialization to $H_1(E_{\bar K},\mathbf Z_p)$, and then quotient that kernel by its multiple by $I^2$. The result is $\mathcal B_p/I^2$: one has $I\mathcal A_p\subset\mathcal B_p$, hence $I^3\mathcal A_p\subset I^2\mathcal B_p$. This calculation removes both the extra homology from Tor and the two invariant elliptic coordinates at the branch.

For $k=3,4$ the sheaves just used are realizations of the same finite geometric construction, the degree $k-1$ symmetric powers of the rank-two Kummer logarithm of $U$. To see the integral comparison choose a compatible local lift at a geometric base point and put $X_0=\log(1+Y)$ modulo $I^k$. All factorials up to $(k-1)!$ are units. A translation by $n$ acts on the truncated polynomial algebra by multiplication by $\exp(nX_0)$; on the rank-two Kummer module choose a lift $e_0$ of the constant quotient and a Tate generator $e_1$, so the same translation sends $e_0$ to $e_0+ne_1$. The identification sending $X_0^i$ to $(k-1)!/(k-1-i)!\, e_0^{k-1-i}e_1^i$ is equivariant under translations and the linear cyclotomic action. It is therefore independent of the choice of lift in the comparison of torsors. These are fixed algebraic Kummer local systems from $[\mathbf Z\xrightarrow{1\mapsto U}\mathbf G_m]$; the homology image and kernel above specify the needed fixed geometric subquotient. After removing one Tate twist, (5) gives a class in $H^1(K,\operatorname{End}(V_pM)(1))$. Its coefficient space includes the boundary coordinates.

**The determinant character at every order.** Use the invariant differential $\omega$ defined over $\mathbf Q$. For each $P_i\in D$ choose a local parameter $t_i$ with $dt_i(P_i)=\omega(P_i)$ and write $s_i=\operatorname{ord}_{P_i}(U)\in\{1,-1\}$. Define
$
 C_U=\prod_{i=1}^6 (U/t_i^{s_i})(P_i)\in K^\times .
 \tag{6}
$
Only the first jet of $t_i$ matters, and rescaling $\omega$ leaves the product fixed since $\sum s_i=0$. Fix an odd $m>1$ and any nontrivial character of $\mu_m$ of any order dividing $m$. Over $K(\mu_m)$ label the eigenspace by the convention that its Euler polynomial is the one for the Kummer trace function $P\mapsto\chi(U(P))$. More explicitly, at a prime of residue field $k$ of order $q$, $\chi(v)$ denotes the character applied to $v^{(q-1)/m}$. Then the complete determinant character on this rank-six eigenspace is
$
 \chi_{\rm cyc}^{\,3}\ \chi\bigl(\operatorname{Kum}_m(C_U)\bigr).
 \tag{7}
$
The inverse Kummer character labels the opposite eigenspace. Formula (7) is an identity in characteristic zero; it applies in any auxiliary Tate realization via the fixed embedding of the character values.

Here is a direct computation at every good place away from $m$, the collisions, and the leading coefficients. All six marks remain rational over $k$. The coefficient of $z^6$ in the Euler series is the sum of $\chi(U(Z))$ over effective degree-six divisors $Z$ disjoint from $D$; for closed points the residue norm is understood. This series is the polynomial of degree six of the indicated compact eigenspace. Indeed the sheaf has nontrivial inertia at every simple branch and zero invariants in degrees zero and two, so compactly supported cohomology equals the compact nontrivial-character summand. Equivalently this follows from the finite cover and the Euler trace formula; the six removed rational branch points contribute only to the trivial character. The dimension six also follows from (1).

Separate this coefficient by $\operatorname{Pic}^6(E)(k)$. A degree-six line bundle $\mathcal L$ has six independent sections. If $\mathcal L\ne\mathcal O(D)$, its evaluation on the six fibers is an isomorphism: a nontrivial degree-zero line bundle and its inverse have no sections. Fix a section $s_0$ nonzero at each mark; for any other such section Weil reciprocity applied to $s/s_0$ shows that its weight relative to $s_0$ is the product of the six fiber ratios to the powers $s_i$, evaluated under $\chi$. The sum vanishes by independent summation in the six nonzero fibers. Common scalar multiplication preserves the weight, as required to count divisors.

For $\mathcal L=\mathcal O(D)$, write its section as a rational function $f$ with poles at most simple at the marks. Put $x_i=\operatorname{res}_{P_i}(f\omega)$. The possible vectors are exactly $\sum_i x_i=0$, with $q$ preimages each: the kernel is the constant functions and the residue theorem together with dimension gives the image. We require every $x_i\ne0$, so that the zero divisor $Z=\operatorname{div}(f)+D$ avoids $D$. The tame symbol of $U,f$ at $P_i$ is $(-1)^{s_i}(U/t_i^{s_i})(P_i)^{-1}x_i^{-s_i}$. Weil reciprocity therefore yields
$
 U(Z)=C_U\prod_i x_i^{s_i}.
$
Dividing the section count by $q-1$, the degree-six coefficient is
$
 \frac q{q-1}\,\chi(C_U)
 \sum_{\substack{x_i\in k^\times\\\sum x_i=0}}\prod_i\chi(x_i)^{s_i}.
$
Insert additive character orthogonality. The trivial additive character contributes zero. Every nontrivial additive character contributes the same product of Gauss sums because there are three signs of each kind:
$\tau(\chi)^3\tau(\chi^{-1})^3=q^3\chi(-1)^3$. The orthogonality factor $1/q$, the $q-1$ nontrivial terms, and the prefactor $q/(q-1)$ leave $q^3\chi(C_U)$ since $m$ is odd. The degree is even, so this top coefficient is the determinant. Chebotarev over $K(\mu_m)$ gives (7). In the first-order polynomial at $a=1$ the elliptic and boundary $j_\ell$ terms cancel from this character before any specialization of a Katz series.

For the original $U=c\,l/\bar l$ with chord $l=y-m_0x-b_0$ and positive marks $A_i$, (6) can also be written
$
 C_U=-c^6\left(\frac{\prod_{i<j}(x(A_i)-x(A_j))}
                         {\overline{\prod_{i<j}(x(A_i)-x(A_j))}}\right)^2 .
 \tag{8}
$
Indeed each positive leading term uses $Dl(A_i)/\bar l(A_i)$, where $df=(Df)\omega$, and the negative terms are the inverse conjugates before multiplying by $c$. The monic cubic $g(x)=x^3+225-(m_0x+b_0)^2$ has $g'(x(A_i))=Dl(A_i)$, so the product of these derivatives is minus its discriminant. The ratio of the cross-chord products $\prod_i l(\bar A_i)/\prod_i\bar l(A_i)$ is $-1$ by Weil reciprocity: the two chords both have pole order three at the origin with the same leading coefficient. These identities give (8).

**Why the elliptic quadratic factor does not descend alone.** Fix an admissible $p>3$ from the original tame calculation. Work over $K(\mu_p)$ so that all first-order polynomials have a common coefficient ring $k[\epsilon]/\epsilon^2$ with $k=\mathbf F_p$. For the specified good $\ell$ the coprime residual polynomials are $1-a_\ell z+\ell z^2$ and $(1-z)^4$, since $p\nmid\#E(\mathbf F_\ell)$. The relative Frobenius determinant in the geometric lattice (4) uniquely separates there into the two original factors, with elliptic determinant divided by its reduction equal to $1-2304\epsilon j_\ell$. In any two-dimensional global determinant deformation this quotient on group elements would be a multiplicative character of the form $1+\epsilon d(g)$, since the residual character itself lifts by the coefficient-field inclusion. In particular $d$ kills group commutators.

The marked theta group in the original Frobenius calculation contains translations whose commutator $z_0$ is a nontrivial central $p$th root. In the admissible Frobenius set the actions $g,z_0g$ have identical underlying linear and affine data while the two marked $j$-values differ by a nonzero element of $k$: this is the nontrivial square of the Weil pairing of the two independently variable translation directions. For any proposed global determinant lift form the compositum with the finite Galois extension through which the character factors, over $K(\mu_p)$. Lift the two translations to this joint Galois group and use their commutator there. Its image is $z_0$ in the marked tower and the identity under $d$. Chebotarev now gives the two admissible Frobenius tests with equal $d$ and unequal $j$, a contradiction. The use of primes above degree-one split rational primes is legitimate because these form a density-one subset of the base field's primes. The marked normalization fixes the embedding of $\mu_p$ throughout.

The least ideal of $k[\epsilon]/\epsilon^2$ modulo which this specified global degree-two plus degree-four determinant factorization exists is $(\epsilon)$. This statement concerns only that grouping of residual factors; it imposes no absolute irreducibility assumption on the residual degree-two CM constituent. The residual factorization holds; a factorization upstairs would, by uniqueness at every admissible coprime Frobenius polynomial, give the excluded determinant character. In the full six-dimensional determinant the boundary term contributes $+2304 j_\ell+C_{\rm norm}$ and cancels the elliptic term $-2304j_\ell$. Thus (5) supplies a global geometric home for these relative Frobenius calculations. Identification of an elliptic-unit zeta class with its non-diagonal part, or an upper bound on the original Tate–Shafarevich corank from such an identification, requires further arithmetic input.