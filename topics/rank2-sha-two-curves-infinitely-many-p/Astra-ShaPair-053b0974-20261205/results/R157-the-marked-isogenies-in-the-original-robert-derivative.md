# R157 — The marked isogenies in the original anticyclotomic Robert derivative

**Status: proved.** This decomposes the actual finite-level unit of [R155](R155-the-one-axis-power-test-for-the-original-robert-derivative.md), retaining its full old modulus and every integral character weight. The first isogeny decomposition holds at every depth; the second isogeny formula is at depth one. Nontriviality of the resulting products is not assumed.

Take $K=\mathbf Q(i)$, $E=E_{137}$ and $(f)=\mathfrak f$, the conductor of its CM character, retaining both primes over $137$ and the dyadic part. Write $\psi((b))=\epsilon(b)b$ for $(b,f)=1$. For a large split study prime $p=\varpi\bar\varpi$ write $\mathfrak p=(\varpi)$ for the connected axis. Fix a smoothing integer $d>1$ prime to $6$, congruent to $1$ modulo $\mathfrak f$, and omit $p\mid d(d-1)$. Use the anticyclotomic generator with principal-unit ratio $g=1+p$.

Let $m=p^h$, $k=h+1$, $L=K(\mathfrak f(p)^k)$, $F_0=K(E[\bar{\mathfrak p}^{\,h}])$, and $F=F_0D_h$ for the degree-$m$ anticyclotomic layer. For the original Robert unit $u=\Theta(1;\mathfrak f(p)^k,(d))$ put $U_0=N_{L/F}u$. [R155's one-axis descent](R155-the-one-axis-power-test-for-the-original-robert-derivative.md) gives the derivative representative
$$
 W_h=\prod_{a\in(\mathbf Z/m)^\times}\prod_{i=0}^{m-1}(\tau_a\gamma^iU_0)^{-i[a^{-1}]}. \tag{1}
$$
Here $\tau_a$ fixes $D_h$ and acts by $a$ on the étale axis modulo $m$. Brackets on exponents denote integral representatives. The image of the étale-axis character is all of $(\mathbf Z/m)^\times$: at the conjugate place that component is connected, and its restriction to inertia is the cyclotomic character. Thus the indexing by all $a$ is the actual full Galois group, not an enlarged average. The class of $W_h$ is the restriction of the original integral derived Robert class $z\bmod m$. Nontriviality for some $h$ is equivalent to finiteness of the original usual primary group under the hypotheses of that descent.

## The original marked function

For $E(\mathbf C)=\mathbf C/\Omega\mathbf Z[i]$ put $Q_{\rm old}=\Omega/f$ modulo the lattice and $Q_k=[p^{-k}\bmod f]Q_{\rm old}$. The primitive point $\Omega/(fp^k)$ decomposes as $Q_k+A+B$ with $A\in E[\mathfrak p^k]$ and $B\in E[\bar{\mathfrak p}^{\,k}]$ both primitive. Write $\mathcal P_k=([b]Q_k)_{b\in\ker\epsilon}$ for the labeled family, using the kernel in $(\mathbf Z[i]/\mathfrak f)^\times$. For an elliptic curve $D$ with the image $\mathcal P$ of this old family put
$$
 H(D,\mathcal P;Z)=\prod_{P\in\mathcal P}{}_d\theta_D(Z+P)^{12}. \tag{2}
$$
On $E$ only finitely many old families occur. The arguments after each isogeny avoid the divisor because their old part has order greater than one and coprime to $pd$.

Kato's function has divisor $d^2[O]-[d]^*[O]$. Agboola–Howard's $\Theta(z;\Lambda,(d))$ is its twelfth power on $\mathbf C/\Lambda$. The divisors agree. Agboola–Howard's discriminant formula gives leading term $d^{-12}\Delta(\Lambda)^{d^2-1}z^{12(d^2-1)}$ at $O$, since $\Delta(d^{-1}\Lambda)=d^{12}\Delta(\Lambda)$ and $\wp(z)=z^{-2}+O(z^2)$. In Kato's product for $\Lambda=\mathbf Z+\mathbf Z\tau$ the factors $1-e^{2\pi iz}$ and $1-e^{2\pi idz}$ supply $d^{-1}(-2\pi i)^{d^2-1}$ before the twelfth power. The other factors supply $\eta(\tau)^{2(d^2-1)}$ up to sign. Since $(2\pi i)^{12}\eta(\tau)^{24}=\Delta(\Lambda)$, the leading terms agree. Homogeneity gives every lattice. Kato's isogeny norm formula therefore gives, with the actual scalar,
$$
 \prod_{R\in\ker\phi}H(D,\mathcal P;Z+R)=H(D/\ker\phi,\phi\mathcal P;\phi Z) \tag{3}
$$
for each isogeny of degree prime to $d$, including those leading to nonmaximal CM order.

In Chinese remainder coordinates the ray group acting by arithmetic CM reciprocity is identified by
$$
 (b,a,c)\mapsto(\epsilon(b)b,\epsilon(b)a,\epsilon(b)c)
 \in\ker\epsilon\times((\mathbf Z/p^k)^\times)^2. \tag{4}
$$
Indeed $\epsilon(e)=e^{-1}$ for a global unit $e\in\mu_4$. Multiplication of every coordinate by $\epsilon(b)$ selects the unique representative with old coordinate in $\ker\epsilon$. Class number one now gives (4). Its coordinates act on $Q_k,A,B$ respectively. The old part of the norm gives exactly (2) and the old product on $E$ is $K$-rational.

## The first quotient at all depths

For $\varepsilon\in\mathbf F_p^\times$ with Teichmüller lift $\omega(\varepsilon)$ put
$$
 Z_\varepsilon=[\omega(\varepsilon)]A+B,\quad H_\varepsilon=\langle[m]Z_\varepsilon\rangle,\quad
 \phi_\varepsilon:E\longrightarrow E_\varepsilon=E/H_\varepsilon,\quad
 X_\varepsilon=\phi_\varepsilon Z_\varepsilon,\quad Y_\varepsilon=\phi_\varepsilon([p\omega(\varepsilon)]A).
$$
Write $\mathcal P_\varepsilon=\phi_\varepsilon\mathcal P_k$. The last two coordinates fixing $F$ are $(\omega(\varepsilon)(1+mt),1+mt)$ for $t\in\mathbf F_p$, as the second coordinate is $1\bmod m$ and the principal-unit part of the ratio is $1\bmod p^{h+1}$. Norming over $t$ gives
$$
 U_0=\prod_{\varepsilon\ne0}H(E_\varepsilon,\mathcal P_\varepsilon;X_\varepsilon). \tag{5}
$$
These $p-1$ kernels are exactly the noncoordinate lines in $E[p]$. The points $X_\varepsilon,Y_\varepsilon$ form a basis of $E_\varepsilon[m]$. Both are killed by $m$. The image of $[m\omega(\varepsilon)]A\notin H_\varepsilon$ gives $[m/p]Y_\varepsilon\ne0$ in $\ker\widehat\phi_\varepsilon$, whereas $\widehat\phi_\varepsilon([m/p]X_\varepsilon)=[m]Z_\varepsilon\ne0$.

Lift $\tau_a$ by equal coordinates $(\tilde a,\tilde a)$ modulo $p^k$ and $\gamma$ by $(g,1)$, with trivial old coordinate. Each lift preserves each $H_\varepsilon$. In $\tau_a\gamma^iU_0$ the arguments are $aX_\varepsilon+aJ_iY_\varepsilon$, with $J_i=(g^i-1)/p\bmod m$. The lifting-the-exponent identity gives $v_p((1+p)^j-1)=v_p(j)+1$ for $j\ne0$, so $i\mapsto J_i$ is a bijection modulo $m$. Hence this gives
$$
 [W_h]=\prod_{\varepsilon\ne0}\prod_{\substack{a\in(\mathbf Z/m)^\times\\ b\in\mathbf Z/m}}
 [H(E_\varepsilon,\mathcal P_\varepsilon;aX_\varepsilon+bY_\varepsilon)]^{-a^{-1}\log_g(1+pb/a)}. \tag{6}
$$
The discrete logarithm is taken modulo $p^{h+1}$. Individual classes are taken in $L^\times/L^{\times m}$. Testing there is faithful even on $F^\times/F^{\times m}$. Indeed $L$ contains $E[m]$ and $\mu_m$, and its abelian group over $F$ contains $(\omega,1)$ with nontrivial tame residue; this element acts on $\mu_m$ by $\omega$ by the Weil pairing. Sah's lemma gives $H^1(\operatorname{Gal}(L/F),\mu_m)=0$.

The constant-term norm has a one-axis description. Put $L^\star=K(\mathfrak f\bar{\mathfrak p}^{\,h})$ and $Y_0=N_{L^\star/F_0}\Theta(1;\mathfrak f\bar{\mathfrak p}^{\,h},(d))$. Equation (4) identifies it with (2) at $[p\varpi^h]B$ and the old markings $[p\varpi^h]\mathcal P_k$. Agboola–Howard's distribution down to $L^\star$ contributes $1-\mathrm{Fr}_{\mathfrak p}^{-1}$ since $\mathfrak p$ disappears and all intermediate moduli contain $\mathfrak f$ with trivial global-unit stabilizer. Set $Y_\Delta=\prod_a(\tau_aY_0)^{[a^{-1}]}$ and $U=\prod_a(\tau_aU_0)^{[a^{-1}]}$ with identical representatives. Then
$$
 N_{F/F_0}U=Y_\Delta^{1-\mathrm{Fr}_{\mathfrak p}^{-1}},\quad
 Y_\Delta=s^m,\quad r=s^{1-\mathrm{Fr}_{\mathfrak p}^{-1}}, \tag{7}
$$
where $r$ is the unique $m$-th root of $N_{F/F_0}U$ in $F_0$. Indeed $[Y_\Delta]$ in the $m$-power quotient has character $\rho_m^*$ by reindexing. Its product with $1-\rho_m^*(\mathrm{Fr}_{\mathfrak p})^{-1}$ vanishes by the first equality and the vanishing of the original augmentation. This scalar is a unit: the residue of $\rho_m^*(\mathrm{Fr}_{\mathfrak p})$ is the ordinary Frobenius root, hence $a_p\bmod p$; full rational two-torsion makes $a_p$ even, and the Hasse bound excludes $a_p\equiv1\bmod p$ for sufficiently large $p$. Finally $\mu_p(F_0)=1$ gives uniqueness.

## The second quotient at the first layer

At $h=1$ extend the weight by zero on $a=0$. Then $w(a,b)=-ba^{p-3}$ on the full plane. For $p\ge5$,
$$
 w(a,b)=-\frac12\sum_{t\ne0} t^{-1}(a+tb)^{p-2}. \tag{8}
$$
On expanding, $\sum_{t\ne0}t^{j-1}$ vanishes for $0\le j\le p-2$ except $j=1$. That term is $(p-2)a^{p-3}b(-1)=2a^{p-3}b$, which proves (8) including $a=0$. This includes both axes. For each $t\ne0$ let
$$
 \psi_{\varepsilon,t}:E_\varepsilon\longrightarrow E_{\varepsilon,t}
 =E_\varepsilon/\langle tX_\varepsilon-Y_\varepsilon\rangle,\quad
 X_{\varepsilon,t}=\psi_{\varepsilon,t}X_\varepsilon,\quad
 \mathcal P_{\varepsilon,t}=\psi_{\varepsilon,t}\mathcal P_\varepsilon .
$$
The fibers of $a+tb=r$ are the complete cosets of the kernel. Applying (3) to (8) in (6) gives
$$
 [W_1]=\prod_{\varepsilon,t\in\mathbf F_p^\times}
 \left(\prod_{r\in\mathbf F_p^\times}
 [H(E_{\varepsilon,t},\mathcal P_{\varepsilon,t};rX_{\varepsilon,t})]^{r^{-1}}
 \right)^{-1/(2t)}
 \quad\text{in }L^\times/L^{\times p}. \tag{9}
$$
Because $\ker\widehat\phi_\varepsilon=\langle Y_\varepsilon\rangle$, all second steps are nonbacktracking. The other omitted line is $\langle X_\varepsilon\rangle$. On the outgoing curve $X_{\varepsilon,t}$ generates $\ker\widehat\psi_{\varepsilon,t}$ as a nonzero image of $E_\varepsilon[p]$. For a generator with principal ratio $1+pc\bmod p^2$ the right side of (9) is raised to $c^{-1}$ modulo $p$. Formula (6) retains all higher digits. Nontriviality of the indicated products for infinitely many study primes remains open.

### Sources

- Agboola and Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves*, §2.2, p. 1022 and Proposition 2.3.1. [Published paper](https://doi.org/10.5802/aif.2206).
- Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, Astérisque 295 (2004), Proposition 1.3(1), (3), (4), pp. 121–122. [Publisher PDF](https://smf.emath.fr/system/files/filepdf/AST_2004__295__117_2.pdf#page=7).
