# Independent quartic residue tests from the order-eight classes of an original nonsplit Cartan field

Let $E/\mathbf Q$ be non-CM and let $p>37$ be an actual prime at which its residual representation is contained in the normalizer of a nonsplit Cartan. Let $K$ be the field cut out by the quotient by the Cartan. In particular $K$ is imaginary quadratic, and $p$ is inert and unramified in $K$. The test below uses the Galois representation of this $E$. It allows integral and nonintegral $j(E)$, arbitrary pole support and arbitrary ordinary class number of $K$.

Write $r=\dim_{\mathbf F_2}(4\,\mathrm{Cl}(K)[8])$, in additive notation. This counts the invariant factors of the ordinary class group whose order is divisible by eight. For $r>0$ we exhibit $r$ explicit quartic residue signs. For $p\equiv15\bmod32$ and all ramified rational primes of $K$ square modulo $p$, every one of the signs must be $+1$. After imposing *any compatible fixed finite rational abelian Frobenius condition*, the $2^r$ sign vectors have equal relative natural density. One minus sign rules out $K$ for every non-CM rational curve at that individual $p$. The density concerns the residue test. It makes no assertion about the existence of elliptic curves for the all-plus vector.

## 1. The original linear character and its ordinary class condition

Suppose $p\equiv3\bmod4$, and set $s=(p+1)_2$, the greatest power of two dividing $p+1$. Choose an identification of the Cartan with $\mathbf F_{p^2}^{\times}$. The restrictions of the two eigencharacters to $G_K$ are $\lambda$ and $\bar\lambda=\lambda^p$. Their product is cyclotomic. Set

$$
 T=\mathbf F_{p^2}^{\times}/\mathbf F_p^{\times},\qquad
 \chi=(\lambda/\bar\lambda)_{(2)}.

$$
The subscript is projection to the 2-primary factor of a finite cyclic group. Thus $\chi$ has values in the 2-Sylow $C_s$ of the norm-one group. The two choices of Cartan identification interchange $\chi$ and its inverse.

The actual character $\chi^2$ is unramified at every finite place of $K$ away from $p$. At a place of potentially multiplicative reduction, the residual inertia of a Tate twist is scalar up to a unipotent whose order is $1$ or $p$. The normalizer has order prime to $p$, hence this unipotent is trivial. At a potentially good place, geometric inertia acts through automorphisms of the good elliptic special fibre, and the prime-to-residue-characteristic Tate module realizes that action. Each such automorphism has order in $\{1,2,3,4,6\}$: its eigenvalues are roots of unity, with integral trace and determinant one, and a finite-order automorphism acts faithfully on that Tate module. This includes residue characteristics 2 and 3. Inertia over $K$ lies in the Cartan, and its determinant is one. On this group $\lambda/\bar\lambda=\lambda^2$, so the bound four on the 2-part of each inertia element kills $\chi^2$. There is no real place of $K$.

At $p$, the tame character $\chi$ on local units factors through $T$. Indeed wild inertia has trivial residual image, and equivariance of local reciprocity for the unramified quadratic extension $K_p/\mathbf Q_p$ gives $\lambda(\operatorname{Art}_{K_p}u)=\bar\lambda(\operatorname{Art}_{K_p}u)$ for $u\in\mathbf Z_p^\times$. The image of inertia on $E[p]$ lies in the Cartan since $K_p/\mathbf Q_p$ is unramified. Its norm, the mod $p$ cyclotomic determinant, surjects onto $\mathbf F_p^\times$. In the cyclic 2-Sylow of $\mathbf F_{p^2}^\times$, an element whose norm generates the 2-part of $\mathbf F_p^\times$ has odd exponent relative to a generator. The inertia image therefore contains the whole 2-Sylow. Taking the ratio with its Frobenius conjugate maps this 2-Sylow onto $C_s$. Consequently the map $T_{(2)}\longrightarrow C_s$ induced by $\chi$ on local units is an isomorphism. No choice of its odd exponent will enter the test.

For a fractional ideal $\mathfrak a$ prime to $p$ and $\mathfrak a^m=(\alpha)$, $m>0$, reciprocity on the principal idèle gives

$$
 \chi^2(\operatorname{Art}\mathfrak a)^m
    =\chi^2(\operatorname{Art}_{K_p}\alpha)^{\pm1}.

$$
The sign accounts for Frobenius convention. At primes away from $p$ all unit components disappear by the preceding inertia argument. In particular

$$
 [\alpha]_{T_{(2)}}\ \in\
       (T_{(2)})^{\gcd(m,s/2)}.                                      \tag{1}

$$
Indeed, after choosing a generator the condition on $C_{s/2}$ says that the exponent of $[\alpha]$ is divisible by $\gcd(m,s/2)$.

The original linear principal-ideal theorem already supplies the character information in (1). Since the 2-primary part of $\det$ has order at most two for $p\equiv3\bmod4$, one has $\chi^2=\lambda_{(2)}^4$, and the 2-primary part of $\lambda^{12}$ is $(\chi^2)^3$. This is an invertible power on the target. The new conclusions below extract explicit tests from a basis of ordinary classes and prove the joint distribution of those tests even on abelian congruence classes. The earlier theorem also gives separate simultaneous bounds at a fixed nonprincipal field by comparison of distinct split prime ideals. Its residual exclusion examples do not require the joint distribution proved here. See [R2118, full-depth inertia and principal ideals](R2118-full-depth-inertia-and-principal-ideals.md), especially (2) and (4), and [the original residual inertia calculation](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md).

## 2. Representatives for the order-eight classes

Choose ideals $\mathfrak a_i$ representing classes in $\mathrm{Cl}(K)[8]$ such that $[\mathfrak a_i]^4$, $1\le i\le r$, form a basis of $4\,\mathrm{Cl}(K)[8]$, now in multiplicative notation. They have order exactly eight. Each order-two class has a representative which is a product of distinct ramified prime ideals. To verify this, for a representative $\mathfrak b$ its conjugate is in the same class, since conjugation inverts classes. Write $\bar{\mathfrak b}/\mathfrak b=(u)$. Then $u\bar u=1$, by positivity and the ideal equation. Hilbert 90 supplies $v$ with $v/\bar v=u$. The ideal $v\mathfrak b$ is fixed by conjugation. Removing rational principal ideals leaves only the parities of its valuations at ramified primes. Write the resulting representatives as $\mathfrak d_i$, with $D_i=N\mathfrak d_i>0$ squarefree, and fix $\beta_i\in K^\times$ by

$$
 \mathfrak a_i^4=(\beta_i)\mathfrak d_i,\qquad
 \mathfrak a_i^8=(D_i\beta_i^2),\qquad
 n_i=N\beta_i=(N\mathfrak a_i)^4/D_i.                              \tag{2}

$$
Here $\mathfrak d_i^2=(D_i)$. Integral representatives $\mathfrak a_i$ suffice. For an individual $p$, use representatives prime to $p$; any prescribed list of representatives excludes at most finitely many primes in the distribution assertion.

Let $d<0$ be the squarefree radicand of $K$. The rational squareclasses of $-1,d,D_1,\ldots,D_r$ are independent when $r>0$. Suppose the product of a nonempty subcollection of the $D_i$ is square or $|d|$ times a square. The product of the corresponding ramified ideals differs by a rational fractional ideal from the unit ideal or from $(\sqrt d)$, respectively. This follows prime by prime: at a ramified prime $\ell$, the ideal $(\sqrt d)$ has valuation $v_\ell(d)$; a ramified 2 not dividing $d$ has valuation zero there. This contradicts independence of their ideal classes. Positivity excludes the negative squareclasses. Finally $d\ne-1$ because $r>0$. These observations prove the assertion, including the dyadic squareclasses.

Let $p\equiv15\bmod32$ be inert in $K$ and suppose every ramified rational prime of $K$ is a square modulo $p$. Work away from the finitely many primes dividing the chosen representatives. Then $s=16$ and $(D_i/p)=1$. In $\mathbf F_{p^2}$, $\beta_i$ is a square because its norm $n_i$ is a square modulo $p$. Its quartic symbol is therefore the explicit sign

$$
 \epsilon_i(p)=\beta_i^{(p^2-1)/4}\bmod p\mathcal O_K\quad\in\{+1,-1\}.
                                                                         \tag{3}

$$
From (1) at $m=8$ and (2), the class of $\beta_i$ must be a fourth power in $T$. In a cyclic group of order divisible by 16, a square is an eighth power exactly when its square root is a fourth power. The rational factor $D_i$ disappears in $T$. Every element of $\mathbf F_p^\times$ is already a fourth power in $\mathbf F_{p^2}^\times$, since $4\mid p+1$. Thus (1) requires

$$
                    \epsilon_i(p)=+1\quad (1\le i\le r).             \tag{4}

$$
Changing $\mathfrak a_i$ in its class multiplies $\beta_i$ by a fourth power up to a unit. The units are $\{\pm1\}$ since $r>0$. Both are fourth powers in this residue field. Alternate ramified products for the same class differ up to a rational multiple by a principal ambiguous ideal whose generator has square in $\mathbf Q^\times$. Definition (2) with a fixed choice of ramified representatives suffices throughout.

## 3. Independence after abelian congruence conditions

Take a finite abelian extension $B/\mathbf Q$ containing $K,\mu_{32}$ and the positive square roots of all rational primes ramified in $K$. Fix an element $b\in\mathrm{Gal}(B/\mathbf Q)$ which sends $\zeta_{32}$ to $\zeta_{32}^{15}$, fixes those positive square roots, and induces conjugation on $K$. This specification is compatible on the minimal such $B$. The intersection of its multiquadratic part with $\mathbf Q(\mu_{32})$ lies in $\mathbf Q(\mu_8)$, and the exponent 15 acts there by complex conjugation, which fixes the positive square roots and conjugates $K$. The resulting automorphism extends to any finite abelian overfield. Any further prescribed abelian Frobenius conditions are allowed when compatible.

Fix $i=\sqrt{-1}$, $\theta_j=\sqrt[4]{n_j}>0$ and $\gamma_j=\sqrt[4]{\beta_j}$ in an algebraic closure. Put

$$
        B'=B(\theta_1,\ldots,\theta_r),\qquad
        L=B'(\gamma_1,\ldots,\gamma_r).

$$
Both fields are normal over $\mathbf Q$. For $\gamma_j$ this follows because the conjugates of $\beta_j$ are $\beta_j$ and $n_j/\beta_j$, with fourth roots in $\mu_4\gamma_j$ and $\mu_4\theta_j/\gamma_j$. We first show

$$
                 \mathrm{Gal}(L/B')=(\mathbf Z/4\mathbf Z)^r         \tag{5}

$$
in its phase action on the chosen $\gamma_j$.

Use auxiliary automorphisms $\sigma,\tau_j$ of the algebraic closure. On the multiquadratic field generated by $K,i,\sqrt{D_1},\ldots,\sqrt{D_r}$, let $\sigma$ conjugate $K$ only and let $\tau_j$ change the sign of $\sqrt{D_j}$ only. Independence in §2 gives both. They commute on $B$, which is abelian. On every $\theta_i$, both act by multiplication by fourth roots of unity and fix those roots of unity, so their commutator fixes $B'$. Put $z_i=\gamma_i^2$ and $t_i=\theta_i^2=\sqrt{n_i}$. We have

$$
 \sigma(z_i)=\pm t_i/z_i,\quad \tau_j(z_i)=\pm z_i,\quad
 \sigma(t_i)=t_i,\quad \tau_j(t_i)=(-1)^{[i=j]}t_i .

$$
Thus the two compositions on $z_i$ differ in sign exactly for $i=j$. The commutator belongs to $\mathrm{Gal}(L/B')$, where its effect on $z_i$ is this sign (a sign change also changes $t_i/z_i$ by the same sign). The phase subgroup in $(\mathbf Z/4)^r$ therefore surjects after reduction modulo two. For a subgroup of this finite group, surjectivity modulo two implies equality, by lifting once more modulo four. This proves (5).

Now let $g\in\mathrm{Gal}(L/\mathbf Q)$ lie over the **specified** $b$. This $g$ changes $i$ to $-i$ and conjugates $K$, while fixing every $t_j$. Write

$$
         g(\theta_j)=v_j\theta_j,\qquad
         g(\gamma_j)=e_j\theta_j/\gamma_j,\qquad
         v_j\in\{\pm1\},\quad e_j\in\mu_4 .

$$
It follows that $g^2(\theta_j)=\theta_j$ and $g^2(\gamma_j)/\gamma_j=v_j e_j^{-2}\in\{\pm1\}$. If $a\in\mathrm{Gal}(L/B')$ has phases $i^{u_j}$, replacing $g$ by $ag$ changes $e_j$ to $e_j i^{-u_j}$. This changes the $j$-th sign by $(-1)^{u_j}$. Both inversions, on $\mu_4$ and in the expression $\theta_j/\gamma_j$, are used here. In each fiber over an extension of $b$ to $B'$, all $2^r$ sign vectors thus occur equally often. The same holds over $b$. This calculation does not require $b$ itself to have order two in an auxiliary abelian field.

The resulting subsets of the fiber are stable under conjugation in $\mathrm{Gal}(L/\mathbf Q)$. Conjugation can replace a chosen $\gamma_j$ by a fourth-root phase times $\gamma_j$ or $\theta_j/\gamma_j$; $g^2$ fixes the phase and $\theta_j$, and its sign is its own inverse. At an unramified rational Frobenius $g$ over $b$, the reduction of $g^2(\gamma_j)/\gamma_j$ is exactly (3), as $g^2$ raises residues to $p^2$. Chebotarev's density theorem now yields

$$
 \operatorname{dens}\bigl(\mathrm{Frob}_p(B)=b,\ 
           (\epsilon_1(p),\ldots,\epsilon_r(p))=\mathbf e\bigr)
       ={1\over [B:\mathbf Q]\,2^r}
       \qquad(\mathbf e\in\{\pm1\}^r).                              \tag{6}

$$
The relative fraction ruled out for $K$ by at least one of the equations (4) is $1-2^{-r}$. Formula (3) gives a finite computation at each proposed $p$. Equation (6) concerns fixed input fields. It supplies no uniform threshold for a first prime as $K$, $r$, or $B$ change. Kummer theory and Chebotarev are classical here. For related governing fields and quartic symbols for quadratic class groups, see P. Stevenhagen, *Rédei reciprocity, governing fields and negative Pell*, Math. Proc. Cambridge Philos. Soc. 172 (2022), 627–654, [DOI](https://doi.org/10.1017/S0305004121000335).

## 4. An individual calculation

Take $K=\mathbf Q(\sqrt{-95})$, $p=79$. The prime 2 splits. If $\alpha=(13+3\sqrt{-95})/2$, then $N\alpha=256$ and $\mathrm{Tr}(\alpha)=13$. Only one prime above 2 divides $\alpha$, so choose $\mathfrak a$ above 2 with $\mathfrak a^8=(\alpha)$. Its class cannot have order dividing four: a generator of $\mathfrak a^4$ would have norm 16, and $x^2+95y^2=64$ forces $y=0$, leaving rational $\pm4$ with both primes above 2 in their divisor. One has

$$
 \alpha=5\beta^2,\qquad \beta=(15+\sqrt{-95})/10,\qquad N\beta=16/5.

$$
The corresponding ramified ideal is the one over 5, as follows by squaring the ideal equation. Here $79\equiv15\bmod32$, both 5 and 19 are squares modulo 79, and $-1$ is a nonsquare, so $79$ is inert. Arithmetic in the ring $\mathbf F_{79}[w]/(w^2+95)$ gives

$$
 (15+w)^{8}=48+70w,\quad (15+w)^{16}=60+5w,\quad
 (15+w)^{512}=73+68w,\quad (15+w)^{1024}=75+53w.

$$
Their product is $-1$, since $8+16+512+1024=(79^2-1)/4=1560$. The rational denominator 10 has trivial quartic symbol. This single sign excludes $K$ at 79 independently of a choice of $E$. The example illustrates the test, without a claim of priority over other trace exclusions for this numerical pair. In particular this theorem has no force from eight-classes when $K$ has class number one, and it leaves the unbounded-field and isolated-prime cases of the original uniformity problem open.


## Verification record

The complete source was independently reviewed by the root, global, height and Kummer agents. The three reviewers independently checked the original local character, the ordinary ideal-class relation, the full joint Kummer group and the Frobenius fibers after arbitrary compatible abelian conditions. The finite-field certificate at 79 was also recomputed independently with exact integer arithmetic. Equation (1) is explicitly identified as a consequence of the previously registered linear-character theorem; the new assertions are the explicit joint residue tests and their independence from fixed rational abelian conditions.
