# R1496 — 原Robert首导的惯性剩余、首邻同源与完整Miller乘积

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-a-marked-inert-reduction-of-the-first-robert-derivative-on-the-original-coefficient-225-curve.md)。以下保留全部证明正文。

# A marked inert reduction of the first Robert derivative on the original coefficient-225 curve

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, and let $p>7$ be a sufficiently large good inert prime as in [the comparison of the actual global derivative with the two division fields](../notes/2026-12-09-the-first-global-derivative-of-the-twisted-elliptic-unit-and-the-two-mordell-weil-division-fields.md). Write $\mathcal O=\mathcal O_{K,p}$, $m=p^n$, $n\ge1$. Use the Grossencharacter $\psi$ of $E/K$ for which arithmetic Frobenius acts by $\psi$ on the Tate module of $E$, and put $\chi=\overline\psi_p^{-1}$. The conductor $\mathfrak f$ of $\psi$ is stable under conjugation. It is prime to $7p$. Use the conjugation-stable smoothing ideal $(7)$ in the canonical CM elliptic unit of Kato, §§15.3–15.5. Its smoothing augmentation is $49-\overline\psi((7))=42$ since $7$ splits in $K$. All the formulae below concern this particular smoothing. No choice of an auxiliary marked point on a different elliptic curve enters the global class.

Let $P,Q$ be the fixed, $p$-saturated, independent rational Mordell–Weil generators used in that comparison. The primitive strict vector $e^*$ is the normalized vector proportional to $(\log_E Q)P-(\log_E P)Q$. Its coefficients lie in $\mathbf Z_p$ since the points and differential are rational. Write $Z_0=d e^*$ for the specialization of the integral $t$-division of the actual twisted elliptic unit. The integral equality holds as an equality of global classes even if the compact Selmer group has extra dimension: in that case the entire $Z_0$ is zero. The first Hamilton derivative at $p$ is nonzero precisely when $d\ne0$. This statement about the original $d$ is the input from the linked proof.

## The descended radical and exact rational auxiliary level

Set $L_n=K(\mathfrak f p^{n+1})$, let $D_n$ be the anticyclotomic layer of degree $p^n$ over $K$, and put
$$
 B_n=K(\mathfrak f p^n)D_n,\qquad H=\operatorname{Gal}(L_n/B_n).
$$
We reserve $B$ without a subscript for an old torsion point below. Class field theory identifies $H$ with the one-dimensional rational line $1+p^n\mathbf F_p$ in the last local ray-unit quotient $1+p^n\mathbf F_{p^2}$. Indeed complex conjugation acts on the additive last quotient as the nontrivial automorphism of $\mathbf F_{p^2}$, and $D_n$ selects its anti-invariant quotient. The old modulus kills the global units in this identification. The anticyclotomic conductor at layer $n$ is $p^{n+1}$: the principal local units modulo rational principal units have logarithm a free rank-one $\mathbf Z_p$-module starting at depth one. In particular $|H|=p$ and $c$ acts trivially on $H$.

Fix the twisting generator $w$ of $\operatorname{Hom}_{\mathbf Z_p}(\mathbf Z_p(1),T_pE)$ to be fixed by complex conjugation $c$. This module is rank one over $\mathcal O$, $c$ acts semilinearly, and the unramified quadratic extension has unit Hilbert 90, so such a basis exists. The true elliptic unit $u_n={}_{(7)}\theta(\alpha)^{-1}$ is fixed by $c$: conjugation preserves the canonical complex pair $(\mathbf C/\mathfrak f p^{n+1},1)$, and the smoothing ideal and the normalized theta function are conjugation stable. The twisted Iwasawa class is $c$-fixed under this marking. Since $c(\gamma-1)c^{-1}=-\gamma^{-1}(\gamma-1)$, its divided specialization is anti-invariant. Thus $d=\delta d^+$ with $d^+\in\mathbf Z_p$. Equivalently the conjugation prescriptions on the two coordinates of the Kummer radical below follow directly from the action on the actual units.

Write $G=\operatorname{Gal}(B_n/K)$, fix the generator $\gamma$ used to divide the Iwasawa class, set $g|_{D_n}=\gamma^{j(g)}$ and write $\chi(g)=a_g+b_g\delta\bmod m$. These are well defined on $G$ because both functions are constant on $H$. Set $u'_n=N_{L_n/B_n}u_n$. Use symmetric integer representatives modulo $m$ in the two exponents
$$
 k_g=-j(g)a_g,\qquad l_g=-j(g)b_g .
$$
The radicals
$$
 U_0=\prod_{g\in G}(g u'_n)^{k_g},\qquad
 U_1=\prod_{g\in G}(g u'_n)^{l_g}                                      \tag{1}
$$
are defined directly in $B_n$. Above $B_n$ the integral finite-layer identity $-\mathfrak D_n z_n=\operatorname{res}Z_0-p^n Z_n$ of the linked proof gives the pair (1). This last descent does not follow just from equality after restriction to $L_n$: restrict the transfer defining $z_n$ from $D_n$ to $B_n$, group its Kummer summands by $H$, and use the norm formula for Kummer corestriction, since $H$ kills the twist modulo $m$. Applying the same finite-group derivative then gives (1). Equivalently one may first transfer from the full ray field to $B_n$ by $u'_n\otimes w$, and next from $B_n$ to $D_n$; transitivity gives the same integral class modulo $m$. The identifications of $T/m$ and $\mu_m\otimes\mathcal O$ are valid over $B_n$, which contains $E[m]$ and $\mu_m$. As $j(cgc^{-1})=-j(g)$ and $\chi(cgc^{-1})=\overline{\chi(g)}$, the symmetric representatives give exact equalities
$$
                        cU_0=U_0^{-1},\qquad cU_1=U_1.                 \tag{2}
$$

There are positive-density sets of rational inert primes $\ell$ at which arithmetic Frobenius on $B_n$ is the indicated reflection $c$ after choosing the place, $v_p(\ell+1)=n$ exactly, and the two rational-point Kummer evaluations can be chosen independently on their full $c$-fixed lines. Here is the simultaneous field check. The compositum of the $[m]$-division fields of $P,Q$ over $B_n$ has kernel $(E[m])^2$ by the integral Kummer surjectivity of the linked proof: over the still larger $L_n$ the image is already $(E[m])^2$. Thus over $B_n$ this compositum is disjoint from $L_n$. Choose $1\ne k\in H$ and prescribe $ck$ on $L_n$. On the division field over $B_n$ prescribe $gc$ with any translation $g$ of the two division points. One can use $c$-fixed division points of the rational points at this finite level: if $cT-T$ is anti-invariant torsion, a torsion translation adjusting half that difference gives such a point. Squaring $gc$ gives $(1+c)g$, with image exactly $(E[m]^+)^2$. The two prescriptions coincide on the intersection. Chebotarev applied to their common lift, with the prime above $\ell$ marked to fix the representative, gives the assertion. Finitely many bad or denominator primes may be omitted. Indeed $(ck)^2=k^2\ne1$ on $L_n/B_n$, and its action on the $p^{n+1}$-torsion is $\psi((\ell))=-\ell$ since $\ell$ is inert and good. It is $1$ modulo $m$ and differs from $1$ modulo $pm$, proving the exact valuation.

At this place of $B_n$ the residue field is $\mathbf F_{\ell^2}$. In (2) complex conjugation reduces to the $\ell$-power map. The residue of $U_1$ belongs to $\mathbf F_\ell^\times$, hence its $m$-power residue symbol is trivial. The residue of $U_0$ belongs to $\mu_{\ell+1}$. With the power-residue convention $u\mapsto u^{(\ell^2-1)/m}$ and the fixed basis $w$, the other symbol is exactly
$$
 w\!\left(\bigl(U_0^{(\ell+1)/m}\bigr)^{-2}\right)
       =\left[\frac{-\ell-1}{m}\right]\widetilde{d e^*}
           \quad\text{in }\widetilde E[m].                            \tag{3}
$$
The exponent $-2$ is valid in $\mu_m$ because $\ell-1=-2\bmod m$. The notation on the right means reduce any integral Mordell–Weil lift of the vector modulo $m$, then apply the indicated integer. The resulting point is independent of the lift, since the group $\widetilde E(\mathbf F_{\ell^2})$ is annihilated by $\ell+1$. In particular the visible scalar in (3) is a $p$-unit. To check the sign, in characteristic $\ell$ the square Frobenius acts by $[-\ell]$. It therefore subtracts $[\ell+1]$ on any $m$-division point; this is the Kummer value of arithmetic Frobenius for (1). The base point $e^*$ is a primitive rational combination; the joint choice above can make its real Kummer value a generator of $E[m]^+$. On that positive-density set the left side of (3) has order precisely $p^{\max(0,n-v_p d)}$.

## Passing to the first cyclic isogenies on the fixed curve

Identify the complex CM pair on the fixed curve $E$ by writing its lattice as $\Omega\mathcal O_K$ and choosing a generator $c_f$ for $\mathfrak f$. Its marked point is $T=\Omega/(c_f p^{n+1})$ modulo the lattice. It is defined over $L_n$: for an ideal $(a)$ with $a=1\bmod\mathfrak f p^{n+1}$, the finite part in $\psi((a))=a$ is trivial and the modulus torsion is fixed. The choice of generator of the lattice or ideal changes the point by a sixth root of unity, which preserves the smoothing function. Decompose $T=A+R$ into its old and $p^{n+1}$ components. The old component is nonzero of exact annihilator $\mathfrak f$ and has order prime to $7p$, and $R$ is a generator of $E[p^{n+1}]$ as an $\mathcal O_K/p^{n+1}$-module. For each ray conjugate write these components $A_g,R_g$.

For a short Weierstrass curve over the base field, use the odd division polynomial $\Psi_7$ with divisor $[7]^*[O]-49[O]$ and leading term $7$ in the parameter $-x/y$ at pole order $48$. Through the CM isomorphism the reciprocal canonical theta is $C\Psi_{7,E}(T)$ with $C$ in the fixed base field: the two rational functions have the same divisor and both are defined over $K$ on $E$. The canonical sheaf-theoretic construction is invariant under isomorphisms of the marked pairs. In particular the scalar is independent of $g$. Both functions are invariant under $\mu_6$; for the polynomial this follows either from its normalization at the origin or from $48=0\bmod6$.

For a lift of $g$ to $L_n$ put $T_{0,g}=[m]R_g$, $L_g=\mathbf F_p T_{0,g}$. Use the quotient with its normalized invariant differential
$$
       \varphi_g:E\longrightarrow E'_g=E/L_g,\qquad
       B_g=\varphi_g(A_g),\qquad S_g=\varphi_g(R_g).
$$
The ambiguity of the lift runs through $R_g+tT_{0,g}$, $t\in\mathbf F_p$, since $H$ acts trivially on the old component. Thus the curve, differential and the two points $B_g,S_g$ descend to $B_n$. The point $S_g$ has exact order $m$ and $\widehat\varphi_g S_g=[p]R_g$. The first assertion follows because the subgroup of $\langle R_g\rangle$ killed by the quotient has order exactly $p$. At the reductions in (3) all of these curves, isogenies and marked points are defined over $\mathbf F_{\ell^2}$. In particular one does not require an $\mathbf F_{\ell^2}$-rational point of order $p^{n+1}$.

The cyclic norm along $\varphi_g$ is
$$
   \prod_{U\in L_g}\Psi_{7,E}(Z+U)
       = C_{L_g}\Psi_{7,E'_g}(\varphi_g Z),\qquad
   C_L=\prod_{U\in L\setminus\{O\}}\Psi_{7,E}(U).                    \tag{4}
$$
Both sides have the same divisor since $7$ is prime to $p$. Their leading term at $O$ gives the stated constant, the quotient differential being normalized. For these short models a change of coordinates respecting the differential preserves that leading term. In the ray group let $s$ be the involution prescribed by $+1$ on the old modulus and $-1$ on the full $p$-power modulus. It has $j(s)=0$ and $\chi(s)=-1\bmod m$. The two indices $g,sg$ have opposite exponents in (1), the same $A_g,L_g$ and opposite $S_g$. In particular all constants $C^p C_{L_g}$ from (4) cancel separately for each $L_g$. With one representative in each pair, (1) becomes the literal equality
$$
 U_0=\prod_{g/\langle s\rangle}
   \left(\frac{\Psi_{7,E'_g}(B_g+S_g)}{\Psi_{7,E'_g}(B_g-S_g)}
   \right)^{k_g}.                                                     \tag{5}
$$
The old and $p$-power orders ensure that these values are defined and nonzero. Replacing all $k_g$ by $l_g$ gives the analogous equality for $U_1$, prior to its automatic triviality at these marked primes.

## Removing the auxiliary smoothing and reversing the variable

Choose a positive integer $M$ annihilating the fixed group $E[\mathfrak f]$ and prime to $7p$. For any old point $B$ occurring on one of these curves, let $h_B$ be the unique function with
$$
 \operatorname{div}(h_B)=M([-B]-[B]),\qquad h_B(O)=1 .
$$
The divisor is principal by Abel's theorem since $[M]B=0$, and the normalization gives descent to the field of the curve and $B$. In particular $h_B(-Z)=h_B(Z)^{-1}$. The marked $B$ has order greater than two, as its annihilator retains the quinary part. A comparison of divisors followed by evaluation at $O$ gives the exact identity
$$
 \left(\frac{\Psi_{7}(B+Z)}{\Psi_{7}(B-Z)}\right)^M
               =\frac{h_{[7]B}([7]Z)}{h_B(Z)^{49}}.                  \tag{6}
$$
In fact the divisor in the numerator on the right is
$M[7]^*([-7B]-[7B])$. Its denominator subtracts $49M([-B]-[B])$. The left hand side has exactly this divisor; both sides take the value one at $O$, and $\Psi_7(B)$ is a unit there.

Define
$$
 \mathcal H_0=\prod_{g/\langle s\rangle}h_{B_g}(S_g)^{k_g}.
$$
It is independent of the representatives, since $s$ changes $S_g$ to $-S_g$ and $k_g$ to $-k_g$. Let $\tau$ be arithmetic Artin of $(7)$ over $K$. It acts on every marked component here by $[7]$, because $\psi((7))=7$. It preserves $L_g$, so all these comparisons use the very same quotient curve. Moreover $j(\tau)=0$: a rational ideal has inversion-invariant class in the anticyclotomic quotient, which has odd order. Thus $k_{\tau^{-1}g}=7k_g\bmod m$, using $\chi(\tau)^{-1}=7\bmod m$. Substitution of (6) in (5) gives
$$
                   U_0^{M}=\mathcal H_0^{-42}
                            \quad\text{in } B_n^\times/B_n^{\times m}. \tag{7}
$$
The same identity holds with the imaginary-coordinate exponents. Since $M$ and $42$ are units modulo $m$, the membership of $U_0$ in the group of $m$th powers, including its exact remaining $p$-power order at the marked residue place, can be tested using only the functions $h_B$. Their divisors have fixed degree and are supported at the two old points $\pm B$. In (3) the $M$ and $-42$ multipliers from (7) must be kept if an oriented residue is desired.

There is a more explicit consequence at $n=1$. Now the group
$$
 \langle\sigma\rangle=\operatorname{Gal}(B_1/K(\mathfrak f p))
$$
has order $p$. Choose $\sigma$ so that $j(\sigma)=1\bmod p$. Each orbit of $\langle s,\sigma\rangle$ on $G$ has, up to $s$, a unique representative $g$ with $j(g)=0\bmod p$. Put $U_g=S_{\sigma g}-S_g$ and note that
$$
    U_g\text{ generates }\ker\widehat\varphi_g,\qquad
    S_{\sigma^i g}=S_g+iU_g,\qquad B_{\sigma^i g}=B_g .               \tag{8}
$$
Indeed any lift of $\sigma$ has scalar $1+p a\bmod p^2$ at the CM place, with $\bar a$ in $\mathbf F_{p^2}\setminus\mathbf F_p$. Hence $U_g=\varphi_g([a]T_{0,g})$ generates $\varphi_g(E[p])$. The result is independent of the rational ambiguity in $a$. The character $\chi$ is constant modulo $p$ along this orbit. Thus $k_{\sigma^i g}=-i\,a_g\bmod p$, with $a_g$ the real coordinate of $\chi(g)$. This is precisely the factor which would be erased by an ordinary unweighted trace around the line.

For $S=S_g,\ U=U_g$ consider the divisor on $E'_g$
$$
  \mathcal D_{S,U}=\sum_{i=0}^{p-1}i[S+iU]-\frac{p(p-1)}2[O].
$$
Here $S,U$ are independent points of $E'_g[p]$: $U$ generates the dual kernel while $\widehat\varphi_g S=T_{0,g}\ne0$. The divisor has degree zero and its Abel sum is zero since $p$ divides both $\sum i$ and $\sum i^2$. Take a Miller function $F_{S,U}$ with this divisor. It is defined over the field of $E'_g,S,U$ up to an irrelevant nonzero scalar. Since $B_g$ has order prime to $p$ and is nonzero, the divisors of $F_{S,U}$ and $h_{B_g}$ are disjoint. Weil reciprocity over this field gives the exact, oriented identity
$$
 \prod_{i=0}^{p-1} h_{B_g}(S+iU)^i
               =\left(\frac{F_{S,U}(-B_g)}{F_{S,U}(B_g)}\right)^M.    \tag{9}
$$
Consequently (7) at $n=1$ can be written with *no loss of a $p$th power in the symbol* as
$$
 U_0=\prod_{g/\langle s,\sigma\rangle,\ j(g)=0}
       \left(\frac{F_{S_g,U_g}(-B_g)}
                  {F_{S_g,U_g}(B_g)}\right)^{42a_g}
                     \quad\text{in }B_1^\times/B_1^{\times p}.        \tag{10}
$$
To see the exponent, (8) and (9) in $\mathcal H_0$ give the exponent $-M a_g$, (7) multiplies by $-42$, and division by $M\bmod p$ is legitimate. Replacing $g$ by $sg$ changes both $S_g,U_g$ to their negatives and $a_g$ to $-a_g$. A change of variables by $[-1]$ exchanges numerator and denominator, making (10) independent of that choice. Each test value in (10) is evaluated in $\mathbf F_{\ell^2}$ at the places of (3). Raising the finite product there to $(\ell+1)/p$ is unambiguous in the norm circle for $U_0$ itself. To evaluate (10) without first selecting a norm-circle representative, use the full exponent $(\ell^2-1)/p$ on the product; this is invariant under multiplying representatives by any $p$th power in $\mathbf F_{\ell^2}^\times$.

For comparison, if $G_B(Z)=\prod_{i=0}^{p-1} h_B(Z+iU)^i$, the second isogeny gives
$$
 \frac{G_B(Z+U)}{G_B(Z)}
       =\frac{h_B(Z)^p}{h_{\widehat\varphi B}(\widehat\varphi Z)}.    \tag{11}
$$
Cyclic reindexing gives $h_B(Z)^p/\prod_{i=0}^{p-1}h_B(Z+iU)$, and the norm in the denominator has the same divisor as the displayed function on the quotient. Its value at $O$ is one because $h_B(O)=1$ and the other factors pair under $i\leftrightarrow-i$. This checks the direction and constant. Formula (9) uses the entire marked divisor with multiplicities $i$. Taking the dual-isogeny norm alone in (11) loses precisely this marked value.

The degree of $\mathcal D_{S,U}^+$ grows with $p$, while all $\pm B_g$ in (9) arise as images of the prescribed old marking of $E$. No character projection is removed from (10). Each $a_g$ and the joint sum over all the first cyclic isogenies and old points are necessary. Nontriviality of one ratio in (9), or of the cyclic cover defined by a Miller function before evaluation at $B_g$, does not prove that the specified product in (10) has nontrivial power residue. An independent nonpower for that product for infinitely many $p$ would prove the original usual-primary finiteness assertion on that set. The displayed identities establish the exact reduction and residual tests and leave this infinitude open.
