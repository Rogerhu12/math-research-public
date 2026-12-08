# R2118 supplement: an effective simultaneous bound for all original Cartan fields

**Status: proved.** This page makes the simultaneous two-division-sign bound effective and combines it with the proved effective same-class estimate. The pre-existing R2090 estimate has a stronger exponent with an ineffective constant; the two assertions are distinguished throughout. The bound still depends on the actual two-division discriminant and is not an absolute solution of Serre uniformity.

Let $E/\mathbf Q$ be non-CM, let $k$ be the sign field of the permutation on its three nonzero two-torsion points, and suppose $k$ is quadratic and distinct from $I=\mathbf Q(i)$. Write $D=|\operatorname{disc}k|$, $T=kI$. For an arbitrary finite set of genuine exceptional primes $p>37$, write $K_p$ for the nonsplit-normalizer quotient field and $h_p$ for the largest actual integral nonsplit-normalizer depth. Fix compatible embeddings into one algebraic closure. Let $L=T\prod K_p$ and $G=\operatorname{Gal}(L/T)$. For $s\in G$ put
$$ P_s=\prod_{\chi_{K_p}(s)=-1}p^{h_p},\qquad P_{\mathrm{out}}=\prod_{K_p\not\subset T}p^{h_p}. $$
Uniformly for arbitrary numerators, denominators and numbers of quotient fields,
$$
 P_s\le 2^{19}D,\qquad P_{\mathrm{out}}\le (2^{19}D)^2. \tag{1}
$$
All constants here are effective. When $J=j(E)$ is integral one also has $P_s\ll_\epsilon D^{1/2+\epsilon}$ and $P_{\mathrm{out}}\ll_\epsilon D^{1+\epsilon}$ effectively. The fixed Gaussian integral basis underlying (1) already appears in [R1314, §2](R1314-original-many-negative-Tate-primes-and-superlinear-discriminant.md), where it tests one quotient character at a time. [R2090](R2090-the-fourth-power-two-division-discriminant-and-all-eligible-cartan-depths.md) tests simultaneous signs by Fourier inversion and obtains the stronger exponent $P_{\mathrm{out}}\ll_\epsilon D^{1/2+\epsilon}$ with a Siegel constant. The effective proof below puts every prescribed sign pattern in one small ray ideal. The Frobenius carrier of a given prime can vary across its prime factors.

## One ideal for an entire prescribed element

At every odd rational prime, ramification of $K_p$ implies ramification of $k$, by [R1318, §1](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md), including residue characteristic three. At an odd ramified place of both quadratic fields the two tame quadratic restrictions to inertia agree. Thus $K_pT/T$ is unramified away from two. At a place over two, every element of $1+8\mathcal O_{T_w}$ is a square, by Hensel's lemma applied at $1$. Since $T$ is totally imaginary, Artin reciprocity realizes $G$ as a quotient of its ordinary ray class group modulo $8\mathcal O_T$. This also applies when some of the quadratic fields coincide.

Choose an integral ideal $\mathfrak b$ coprime to $2$ whose ray class has inverse mapping to $s$. By the Chinese remainder theorem, choose $\gamma_0\in\mathfrak b$ with $\gamma_0\equiv1\bmod 8\mathcal O_T$. As $\mathfrak b$ is prime to two, the elements of $\gamma_0+8\mathfrak b$ give the same ray class for $(\gamma)\mathfrak b^{-1}$. Each such $\gamma$ is nonzero.

Here are the bounds with the actual radius. Via the two embeddings of $T$ above the same complex embedding of $I$, the integral ideal is a free rank-two $\mathbf Z[i]$ lattice of real covolume $V=2^{-2}\sqrt{|\Delta_T|}N\mathfrak b\le D N\mathfrak b$ by the biquadratic discriminant formula. Write $\Delta=\sqrt V$. Two disks of radius $2V^{1/4}$ give a nonzero vector $\beta$ of $\mathfrak b$ with $|\beta_1\beta_2|\le4\Delta$. Divide by the Gaussian gcd of its coordinates in any integral Gaussian basis. The resulting primitive $\beta$ extends to an integral basis $\alpha,\beta$. Subtract a Gaussian multiple of $\beta$ from $\alpha$ so that $|\alpha_1|\le|\beta_1|$. Its determinant has absolute value $\Delta$, hence $|\beta_1\alpha_2|\le5\Delta$. For $\gamma=a\alpha+b\beta$ with both coefficients bounded by $R$,
$$
 N((\gamma)\mathfrak b^{-1})
 \le\frac{(2R|\beta_1|)^2(9R\Delta/|\beta_1|)^2}{N\mathfrak b}
 \le324 R^4 D .
$$
Choose the two Gaussian coefficients of $\gamma_0$ modulo $8\mathbf Z[i]$ with absolute values at most $4\sqrt2<6$. Thus $\mathfrak a=(\gamma)\mathfrak b^{-1}$ is integral, odd, maps to $s$, and $N\mathfrak a<2^{19}D$.

## Sharing all prime powers on the same curve

If $\chi_{K_p}(s)=-1$, factorization of $\mathfrak a$ supplies a prime ideal $\mathfrak q\mid\mathfrak a$ of odd multiplicity with $\chi_{K_p}(\operatorname{Frob}_{\mathfrak q})=-1$. Assign one such ideal to $p$. Its rational prime $q$ satisfies $q\equiv1\bmod4$ and its norm is $q$, including when $q\mid D$. To see this uniformly, if $\chi_{K_p}$ is unramified at $q$, use that local character itself. If it is ramified, the odd-ramification inclusion shows that $\chi_k$ is also ramified, and the product $\chi_{K_p}\chi_k$ is unramified since the two tame quadratic inertia restrictions agree. In either case we have an unramified quadratic character on $G_{\mathbf Q_q}$ with the same restriction to $G_{T_{\mathfrak q}}$ as $\chi_{K_p}$. A residue degree two would square its value to one. Residue degrees in the biquadratic field are one or two, so it must be one. Since $i\in T$, this forces $q\equiv1\bmod4$ and in particular $q\ge5$.

Choose one arithmetic Frobenius lift in $G_{T_{\mathfrak q}}$ for every assigned $\mathfrak q$. At a potentially good place it is Frobenius on a good model over a finite totally ramified extension: quotient inertia by the kernel of its action on $T_2E$; the procyclic closed subgroup generated by the lift maps isomorphically to the residue Galois group and has finite index. Its preimage gives the extension by Néron–Ogg–Shafarevich. The resulting trace $a$ is an integer of absolute value at most $2\sqrt q$. The lift fixes $k$, so its action on $E[2]$ is a three-cycle or the identity. In the first case $a$ is odd. In the second case $4\mid q+1-a$, whence $a\equiv2\bmod4$. In particular $a\ne0$. If $p=q$ were an exceptional prime, the good fiber would be supersingular by [R5](R5-quadratic-self-twist-and-inertness.md) and [R15, §6](R15-ramification-splitting-and-cube-numerator.md) and would have trace zero over $\mathbf F_p$, since $p>37$. An exceptional residual prime also cannot be a pole. Hence all assigned $p$ are different from $q$.

In the actual full level $p^{h_p}$ a matrix in the outer normalizer coset has trace zero: conjugation times multiplication in the unramified quadratic algebra has trace zero over the base ring. Therefore all prime powers assigned to this $\mathfrak q$ divide the same $a$. At a potentially multiplicative place their common trace is $\pm(q+1)$ on the Tate semisimplification. In this case their product divides $(q+1)/2$, since each assigned prime is odd. Both local products are less than $q$ for $q\ge5$. Multiplying over the assigned prime ideals incurs at most their product of norms and hence gives $P_s\le N\mathfrak a$. Taking the average of $\log P_s$ over $G$ counts each nontrivial quadratic character with frequency $1/2$. This proves (1). More precisely, any family simultaneously negative on one $s$ has total product at most $2^{19}D$ even when the number of its distinct fields is unbounded.

For integral $J$, every assigned ideal is potentially good. Group all assignments to the same rational prime by first choosing a single representative $\mathfrak q$ above it: quadratic Frobenius characters on $T$ coming from $\mathbf Q$ are invariant under conjugacy, so the alternative above $q$ has the same signs. The total product is at most $2^{\omega(N\mathfrak a)}\sqrt{N\mathfrak a}$. The bound $2^{\omega(n)}\le C_\epsilon n^\epsilon$ is effective by separating primes at most $2^{1/\epsilon}$. Averaging proves the integral assertion.

## The fields inside the biquadratic field

Suppose $D>652$. Among the imaginary quadratic subfields of $T$, apart from $I$, there is exactly one, say $K_0$. It is $k$ when $k$ is imaginary and $\mathbf Q(\sqrt{-s})$ when $k=\mathbf Q(\sqrt s)$ is real. Its absolute discriminant is between $D/4$ and $4D$. Its ordinary class number therefore exceeds one by the imaginary quadratic class-number-one theorem (whose largest absolute discriminant is $163$). Put $W=D\log^6(2D)$. The effective same-class bound of [R2118](R2118-effective-same-class-primes-and-all-original-Cartan-depths.md) controls even the enhanced depths
$$ k_p=\max\{h_p,\min(2h_p,v_p(d_E))\}, $$
where $d_E$ is the gcd of all positive pole orders and is zero for integral $J$. On $K_0$, the product for each actual order $m\mid\gcd(12,p+1)$ is $\ll W^{2\varphi(m)}$ effectively. Consequently the following all-field consequences have effective absolute constants:
$$
 \prod_{K_p\ne I}p^{h_p}\ll D^2 W^{24},\qquad
 \prod_{K_p\ne I}p^{k_p}\ll D^4 W^{24}.                       \tag{2}
$$
For $p\equiv1\bmod4$ a Gaussian quotient is impossible since $p$ must be inert in its Cartan field. Here $\gcd(12,p+1)\mid6$. For $p\equiv1\bmod12$ it divides two. With no restrictions on $K_p$, the bounds become
$$\begin{array}{c|cc}
 & \prod p^{h_p}&\prod p^{k_p}\\ \hline
 p\equiv1\bmod4&D^2W^{12}&D^4W^{12}\\
 p\equiv1\bmod12&D^2W^4&D^4W^4 .
\end{array}                                                        \tag{3}
$$
Each table entry is an upper bound up to an effective absolute factor. For integral $J$, $k_p=2h_p$ throughout, and the corresponding first-column bounds improve to $D^{1+\epsilon}W^6$ and $D^{1+\epsilon}W^2$ effectively. The integral version of the first inequality in (2) is $D^{1+\epsilon}W^{12}$.

There are local original conditions which make (2) cover every prime. If $v_2(J)=0$, choose $a\in\mathbf Z_2$ with $-a-432a^2=1/J$ by Hensel. The equation $y^2+xy=x^3+a$ has $c_4=1$, unit discriminant and the given $J$. Its ordinary good reduction and the fact that the original curve is a quadratic twist show that the projective inertia is trivial at two for every odd $p>37$. The Gaussian quadratic quotient, ramified at two, is excluded. Another sufficient condition is an actual positive contact $q\ge5$ with $v_qJ>0$ and $3\nmid v_qJ$ and $q\equiv5,7\bmod12$. For $q\ne p$, the local sign row of [R2102](R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md) gives $\chi_{K_p}(q)=(-3/q)\ne(-1/q)$. For $q=p\equiv5\bmod12$, the prime already splits in $I$ and hence cannot be exceptional with Gaussian quotient. For $q=p\equiv7\bmod12$, the nontriple positive contact would have to give supersingular reduction with $j=0$, whereas $p\equiv1\bmod3$; this is impossible. Thus the residual-place case is paid separately. Each condition leaves all other coefficients and denominators unrestricted.

For comparison, (2090.3) in place of (1) gives stronger powers $D^{1/2+\epsilon}W^{24},D^{1/2+\epsilon}W^{12},D^{1/2+\epsilon}W^4$ for the three ordinary-depth products, with ineffective constants. These results bound a varying discriminant. They leave the Gaussian quotient open where the local tests above do not exclude it, and give no absolute bound independent of the two-division sign discriminant.


## Uniformity, earlier results, and the remaining original cases

The ray class of $\mathfrak a$ is selected for the entire element $s$ of the actual compositum. A different prime factor may carry each exceptional prime power; the argument groups all powers assigned to a carrier before applying its single integer trace or Tate value. It does not require one rational prime to realize every negative sign, and it does not apply Chebotarev with a constant depending on the number of quotient fields.

At every actual pull used for this proof the root and topic rules were checked. The complete source is 0a537da42b1daebcf73c1f517ffe704ab3c1881e / blob 239d57deee84155deb41652725246548c477019a. Root read the entire source, rechecked the rank-two Gaussian lattice calculation in R1314, the odd-ramification and residue-degree arguments in R1318 §§1--3, the simultaneous but ineffective R2090 theorem, and the positive-contact row in R2102. The good-model trace and the outer-coset matrix calculation apply at every attained integral depth.

Only the effective nature and the explicitly stated combinations with the new R2118 theorem are new here. No earlier ineffective exclusion is withdrawn. If an already proved original sign construction gives an element of $G$ negative on all the indicated fields, the stronger first inequality in (1) applies directly to their whole product, without squaring by the group average. This includes precisely those selections for which that simultaneous sign has actually been proved; no independence of the characters is assumed.

The discriminant $D$ can grow with the original curve. The inside field with class number one when $D\le652$, and the Gaussian quotient where it is not already excluded by an original local condition, are not removed by the combinations (2)--(3). Existing treatments of degenerate sign fields and of specific small discriminants retain their original scope. The finite exceptional set notation does not hide a finiteness assumption: all bounds hold for every finite subcollection with a common constant.
