# The original mixed wild coefficient through two-digit elliptic Faber reciprocity

Use the original $j=1,3$ conductor functions at $37$, $E:y^2=x^3+1$, $\omega=dx/(2y)$, $z=\int\omega$ and the strict Lubin–Tate parameter $Y$ for $[-p]Y=Y^q-pY$, $q=p^2$, at sufficiently large inert $p$. Use the notation of the [full first-layer wild moments](2026-12-07-two-independent-first-layer-characters-and-the-middle-inert-coefficient.md) and the [marked Fay forms](2026-12-07-three-low-index-kronecker-coefficients-for-the-native-inert-third-coefficient.md). Thus $\mathcal L_j=G_j\omega$, $h_l=[Y^{l(q-1)}]G_j\bmod p$, $\beta_i=\sum_T e_Ta_T^i r_T\omega$, and the characteristic-zero functions satisfy
$$
 \mathcal E_1=\beta_0/\omega,\qquad \mathcal E_2=\zeta\,\mathcal E_1-\beta_1/\omega .
$$
In characteristic zero $z=\ell(Y)$ with the normalized strict logarithm. In particular $\omega=dY$ after reduction. Let $f_{i,n}=[z^n]\mathcal E_i$, $b=[z^p]\zeta$, $a=-1/(p(1-p^{q-1}))$ and $t=q+2p-2$. With the same unit $C=C_p$ that normalizes $dS_p=\omega$, the genuine mixed coefficient is
$$
 \boxed{\displaystyle
 \frac{h_{p+2}^{1/p}}C=
    -f_{2,t}+b f_{1,t-p}
    -a\big((2p-1)f_{2,2p-1}-b(p-1)f_{1,p-1}\big)\pmod p.}        \tag{1}
$$
The bracket is divisible by $p$, and the first two terms together are integral. All four coefficients belong to the fixed original marked functions, at the displayed varying indices. The [wild-character implication](2026-12-07-two-independent-first-layer-characters-and-the-middle-inert-coefficient.md) gives $h_{p+2}=0$ if the entire usual primary group is infinite. Formula (1) does not identify this constraint with the homogeneous ambiguity in a separate differential equation for $h_3$.

## The exact mixed Cartier source

Let $\mathcal C$ denote Cartier on differentials. For each $l$, residue compatibility gives
$$
 h_l^{1/p}=\operatorname{res}_O Y^{-lp}\mathcal C(Y^{l-1}\mathcal L_j).
$$
For $l=p+2$ one can extract a factor $Y$ after applying Cartier. The fixed primitive $S=S_p$ and the strict germ $Z=(S-Y)^{1/p}/C$ satisfy $\mathcal C(Y\mathcal L_j)=C(\beta_1-Z\beta_0)$ by the fixed marked residues. Therefore the exact source in the special fiber is
$$
 \frac{h_{p+2}^{1/p}}C=[Y^t]\big((\beta_1-Z\beta_0)/\omega\big).   \tag{2}
$$
Here $\beta_0/\omega$ vanishes through degree three. In the orbit slope formula the terms involving $y(z)$ cancel between $T$ and $-T$, the denominator inverse starts with $x^{-1}$, and its $x^{-1}$ coefficient $\sum e_T y_T$ vanishes by cubic symmetry. Thus (2) needs $Z$ only through $t-4=q+2p-6$. Differentiating $S-Y$ cannot determine the terms of $Z$ at degrees divisible by $p$.

## An integral Faber lift and its coefficient reciprocity

Work over the integers of the unramified coefficient field of the strict model, with arithmetic Frobenius $\phi$. Write $e_i=[Y^i]\ell'(Y)$. For $r\ge2$ let $E_r$ be the unique meromorphic function on $E$ with no pole away from $O$ and expansion
$$
 E_r(Y)=Y^{-r}-e_{r-1}Y^{-1}+\sum_{n\ge1}d_{r,n}Y^n .
$$
These functions are integral on the integral Weierstrass model away from $O$. For each pole degree $r\ge2$, a monomial in $x,y$ with $y$ exponent at most one has that pole order and leading coefficient a unit. Triangular elimination over the integers of the local coefficient field removes all intermediate polar coefficients and the constant. The remaining simple-pole coefficient is forced by $\operatorname{res}_O E_r\omega=0$ and $e_0=1$. Since $\ell'\equiv1\bmod p$, the reductions $F_r$ have pure principal parts $Y^{-r}$ and zero constant. In particular $F_{pr}=F_r^p$ for $r\ge2$ and $S=CF_p$, the latter by the known principal part and constant of $S$.

The residue of $E_v dE_w$ on the proper curve is zero, hence exactly
$$
 v d_{w,v}-w d_{v,w}=e_{v-1}d_{w,1}-e_{w-1}d_{v,1}.                \tag{3}
$$
The $\mu_{q-1}$-equivariance of the strict logarithm gives $e_{r-1}=0$ unless $r\equiv1\bmod q-1$. This is a statement concerning the invariant differential of the formal group; no global $\mu_{q-1}$-action on $E$ is needed.

Take $7\le i\le p-4$ with $i\equiv1\bmod6$. For $r=i,pi,p^2i$ there is no obstructing simple-pole term since $r\not\equiv1\bmod q-1$. There is a two-digit identity of Laurent series
$$
                  E_{p^2i}(Y)\equiv E_{pi}^{\phi}(Y^p)\pmod{p^2},    \tag{4}
$$
where $\phi$ on the right acts on coefficients. To verify it, write $E_{pi}=E_i^p+pV$ for an integral function $V$ with only pole at $O$, using $F_{pi}=F_i^p$ and the integral monomial basis above. The Laurent series $E_i^\phi(Y^p)$ is congruent to $E_i(Y)^p\bmod p$. Raising to the $p$th power improves this congruence to modulus $p^2$. Also $V^\phi(Y^p)\equiv V(Y)^p\bmod p$. Thus the right side of (4) is the expansion of the global integral function $E_i^{p^2}+pV^p$ modulo $p^2$. It has the single prescribed negative term $Y^{-p^2i}$ and zero constant modulo $p^2$. Comparing with $E_{p^2i}$ in the same triangular monomial basis proves (4).

Put $v=p^2i,w=p$ in (3). All $e$-corrections vanish, giving
$$
 pi\,d_{p,p^2i}=d_{p^2i,p}\equiv\phi(d_{pi,1})\pmod{p^2}.
$$
For $m=pi\le q-4p$ the corrected term of $z=\ell(Y)=Y+O(Y^q)$ enters above degree one in $z^{-m}$. In characteristic zero $E_m=(-1)^{m-2}D^{m-2}x/(m-1)!$ in the $z$ coordinate, $D=d/dz$, as shown by the pure principal part and zero constant (here $m$ is odd). The Laurent expansion of $x=\wp$ gives
$$
 d_{pi,1}=-pi\,g_{pi+1}(O),\qquad
 g_v(O)=\sum_{\lambda\in\Lambda\setminus\{0\}}\lambda^{-v}.
$$
Equations (3) and (4) show $d_{pi,1}\in p\mathcal O$ since $d_{p,p^2i}$ is integral. This proves the required integrality of $g_{pi+1}(O)$ by the preceding exact characteristic-zero equality. The model has rational invariants, so these lattice values are rational, fixed by $\phi$. Dividing the displayed two-digit congruence by $pi$ now gives $d_{p,p^2i}\equiv-g_{pi+1}(O)\bmod p$.

## The full range of the strict germ

Since $C\in\mathbf F_p^\times$ on this model, comparison of the coefficient of $Y^{p^2i}$ in $Z^p=C^{1-p}F_p-C^{-p}Y$ proves
$$
                [Y^{pi}]Z=-g_{pi+1}(O)\pmod p
       \qquad(7\le i\le p-4,\ i\equiv1\bmod6).                    \tag{5}
$$
These are exactly the additional multiples of $p$ required beyond $p$: the exponent of $Z$ is $-1\bmod6$, and the next such multiple after $(p-4)p$ is $(p+2)p>t-4$. The principal part of $Z$ is $Y^{-1}$. Its derivative is $(-x-C^{-1}Y^{p-1})dY$ and $pb\equiv C^{-1}\bmod p$. In $\zeta(\ell(Y))-bY^p$, the $Y^p$ coefficient cancels exactly. At all remaining $Y^{pi}$ in the required range, the coefficient of $\zeta(\ell(Y))$ is its classical $-g_{pi+1}(O)$ because $pi<q-2$. At exponents prime to $p$, the derivative
$$
    -x(Y)\ell'(Y)-pbY^{p-1}
$$
is integral and reduces to the derivative of $Z$. This also proves integrality of those coefficients, including the needed coefficients above $q$. The odd and $\mu_6$ symmetries fix the constant and all the other phases. Consequently there is some $\lambda$ in the residue field with
$$
 Z(Y)\equiv\zeta(\ell(Y))-bY^p+\lambda Y^p
                  \quad\text{through degree }q+2p-6.                \tag{6}
$$
By $\mathcal C\mathcal L_j=\beta_0$, the term $\lambda$ in (2) multiplies $[Y^{q+p-2}]\beta_0/\omega=h_{p+1}^{1/p}=0$ for both original curves.

It follows that (2) equals $[Y^t](-\mathcal E_2(\ell(Y))+bY^p\mathcal E_1(\ell(Y)))$. The relation $\ell(Y^q-pY)=-p\ell(Y)$ gives $\ell(Y)=Y+aY^q+O(Y^{2q-1})$. Since $t<2q-1$, changing variable gives exactly (1) before reducing. For the claimed divisibility of its low bracket, $-f_{2,2p-1}+b f_{1,p-1}$ is integral and zero modulo $p$ by the same source for $h_2=0$; its potential $\lambda$ term vanishes since $f_{1,p-1}\equiv h_1^{1/p}=0$. For the last equality here, two Cartier operations on $\mathcal L_j$ extract the index $q-1$; in particular $f_{1,p-1}^p$ extracts the same index in $\mathcal L_j$ directly from $\beta_0=\mathcal C\mathcal L_j$. Writing the bracket as $(2p-1)(f_{2,2p-1}-b f_{1,p-1})+p b f_{1,p-1}$ proves its divisibility. Integrality of the high pair follows from (2). All reductions refer to the indicated combinations, including the first strict logarithm correction.
