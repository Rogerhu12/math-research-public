# The complete primitive ternary shell for the original four-colour and Lang products

**已证明的中间结论；两个原目标均未完成。**

Let $d=219$ and use the oriented Gaussian prime, all original good-prime exclusions, the four original colours, and the original two Lang signs of R57.147 and R57.149. Thus $q=a^2+b^2\equiv13\pmod {24}$, $\pi=a+bi$, $N=q+1+2a$, $(-219/q)=-1$, and $I=i\bmod\mathfrak q$. Write $B_q$ for the original complete four-colour product and $C_q$ for the original Miller ratio. The constants $z_+,z_-,f_0=z_+^2/z_-^2$ refer to the same three rational points as in R57.147. Set

$$

 G_z(x,y)=(x^2+y^2)^2-4z^2x^2y^2,\qquad m_0=(-5,5,-13).

$$

The full indexing set in this result is

$$

 \mathcal V_q=\{n=(x,y,z)\in\mathbf Z^3 : x^2+y^2+z^2=dq^2,\quad q\nmid\gcd(x,y,z)\}.

$$

All triples are ordered and signed. Each coordinate is odd since $dq^2\equiv3\pmod8$. Primitivity at $q$ is ordinary primitivity, since $d$ is squarefree. For odd integers put $\eta(v)=(2/v)=(-1)^{(v^2-1)/8}$, also for negative $v$. Define

$$

 w(n)=\eta(x)\eta(y)+\eta(y)\eta(z)+\eta(z)\eta(x),
 \qquad e_q(n)=-\left(\frac{xy}{q}\right).

$$

The quadratic symbol is zero when $q\mid xy$.

The two following products run over precisely the same complete shell, each triple counted once:

$$

 \begin{split}
 S_q&=\prod_{n\in\mathcal V_q} (m_0\cdot n)^{w(n)}\in\mathbf Q^\times,\\
 T_q&=\prod_{n=(x,y,z)\in\mathcal V_q}
     \left(\frac{G_{z_+}(x,y)}{G_{z_-}(x,y)}\right)^{e_q(n)}
                  \quad\text{in }\mathbf F_q^\times.
 \end{split}                                                        \tag{1}

$$

In the second product the ratios are reduced at the indicated single place first. Then

$$

 \left(B_q/C_q^{12}\right)^{96N}
       = f_0^{-1152b}\,\operatorname{red}_{\mathfrak q}(S_q)^{48N}\,T_q^{6b}.     \tag{2}

$$

In particular squaring (2) gives the third power of the full discrepancy coordinate of R57.146. The constituent $S_q$ is exactly a rational square and its reduction is $B_q^2$. The equality for $T_q$ will use reduction at $\mathfrak q$; the argument gives no equality to a characteristic-zero lift on all conjugate places.

## The complete shell bijection

In the Hamilton order use the $q+1$ normalized representatives $\beta=A+v_1i+v_2j+v_3k$ with $A\equiv1\pmod4$, all $v_j$ even, and reduced norm $q$. The dagger is Hamilton conjugation. Let $\mathcal A=\{m\in\mathbf Z^3:m\cdot m=d\}$. Taking unordered absolute coordinates gives precisely $(1,7,13),(5,5,13),(7,7,11)$. For example enumerate odd smallest coordinate $1,3,5,7$ in the sum of three squares; the remaining larger pairs at these four values are respectively $(7,13),\varnothing,(5,13),(7,11)$. Thus $|\mathcal A|=48+24+24=96$, and the 48 actual old lines of R57.126 are its quotient by $m\leftrightarrow-m$. In fact the old block consists of one line of the second type, two of the first, and one of the third; the signed-permutation blocks of R57.126 give 48 distinct lines. The colour of either orientation is the same.

Identify vectors with pure Hamilton quaternions. There is a bijection

$$

     (\beta,m)\longmapsto n_{\beta,m}=\beta^\dagger m\beta
                \quad(\beta\text{ normalized},\ m\in\mathcal A)
                \quad\longrightarrow\quad\mathcal V_q.             \tag{3}

$$

Indeed use the anti-representation $M$ of R57.149; thus, with $D=M(\beta)$,
$M(n_{\beta,m})=D M(m)\operatorname{adj}D$. Both matrices $D,\operatorname{adj}D$ have rank one modulo $q$; their intervening line is not preserved by $M(m)$, whose characteristic polynomial $X^2+d$ is irreducible there. The resulting matrix is nonzero with trace and determinant zero modulo $q$, and its image is the image of $D$. The images of the normalized $D$ run once over the projective line, by the dagger involution applied to the kernel parametrization. This recovers $\beta$ uniquely from $n$.

For surjectivity, take a primitive $n$ and use its image line to select $D$. The only possible preimage is $m=\beta n\beta^\dagger/q^2$, with denominators supported at $q$. To prove integrality there, split the order over $\mathbf Z_q$ and choose a Smith presentation of $D$ with diagonal $(1,q)$, allowing a unit on that diagonal entry to be absorbed in a basis. Conjugate $M(n)$ into the corresponding target basis. Its reduction has image and kernel both the first line. Thus it has the form $\left(\begin{smallmatrix}qA&B\\ C&-qA\end{smallmatrix}\right)$ with $B$ a unit and $C\in q\mathbf Z_q$. Since its determinant is $dq^2$, in fact $C\in q^2\mathbf Z_q$. Conjugation back by $\operatorname{diag}(1,q)$ and division by $q$ yields entries $A,B,C/q^2,-A$. This is exactly the required inverse transformation, up to the two integral basis changes. The Lipschitz coordinates are integral at the odd split prime since their inverse matrix formulas divide only by units there. At every other prime the displayed quaternion inverse has integral coordinates. Its norm and trace now give $m\in\mathcal A$, proving (3).

## Transport of the physical weights

For odd triples let $t_j(n)=(n_j^2-1)/8\bmod 2$ and form the sum $c(n)$ in the Klein four group of the corresponding axis labels $i,j,k$ for which $t_j=1$, with $i+j+k=0$. On the 96 old triples this is their actual colour. Indeed the type $(5,5,13)$ has all three bits set and gives zero. The types $(7,7,11),(1,7,13)$ give the axis of 11 and of 13 respectively. These values give the four actual base colours in R57.126 and commute with its signed permutations; changing the orientation changes no bit.

Write $u=v/2\bmod2$, whose total parity is odd by the norm equation. Direct Hamilton multiplication as in R57.149, now for every old odd $m$, gives

$$

    n_{\beta,m}-qm\equiv4(u\times(1,1,1))\pmod8 .

$$

Consequently $t(n)=t(m)+t(q)(1,1,1)+u\times(1,1,1)$ in $\mathbf F_2^3$. The middle term has zero axis-label sum. Since $u\times(1,1,1)=u+(1,1,1)$, the last term has precisely the label $h_\beta$ of R57.149. This proves $c(n)=c(m)+h_\beta$. The coordinates of a triple on the new shell have an even number of set bits: $dq^2\equiv3\pmod {16}$, unlike $d\equiv11\pmod{16}$. In particular $c(n)=0$ on this shell exactly when all three coordinates are $\pm1\pmod8$. The fixed insertion

$$

 4{\bf1}_{c(n)=0}-1=w(n)

$$

therefore equals the original $4{\bf1}_{c(m)=h_\beta}-1$. No prime-dependent colour remains in the source insertion.

Let $H_q$ be the rational lift in the last section of R57.149. For the source the scalar transpose first gives
$m\cdot(\beta^\dagger m_0\beta)=m_0\cdot(\beta m\beta^\dagger)$.
Relabel the **whole** product by $\beta\leftrightarrow\beta^\dagger$ before reading the new matrix as $n_{\beta,m}$. The dyadic $h_\beta$ is unchanged. Including both signs of each of the 48 old lines squares $H_q$; each pair contributes one additional minus sign because its exponent is odd, and $48(q+1)$ is even. This proves the exact equality $S_q=H_q^2$ over $\mathbf Q$, regardless of sign representatives. In this identification the finite original source is $\operatorname{red}_{\mathfrak q}H_q=B_q$, by the degree-zero rank-one formula of R57.149.

For the target keep $n_{\beta,m}=\beta^\dagger m\beta$ with the image, not the kernel, of $D$. For each fixed $\beta$, the 96 nonzero nilpotent matrices $M(n_{\beta,m})$ all have kernel and image the same line. They are proportional by nonzero scalars modulo $q$. The symbol $-\chi_q(xy)$ and the homogeneous degree-zero quotient $G_{z_+}/G_{z_-}$ are invariant under that scalar. On $m=m_0$ the symbol is exactly the image Lang sign, including its four zeros, and all quotients are defined and nonzero by R57.149. Thus $T_q=\operatorname{red}_{\mathfrak q}(V_q)^{96}$, retaining every original negative Lang exponent. Raising the last formula of R57.149 to the power 96 gives (2). The source transpose did not assert equality of the Lang signs of image and kernel for one representative.

## Every source linear section as a binary norm

This shell permits the full signed multiplicities to be computed without a quaternion parametrization. For $r=m_0\cdot n$, put $h=(x-y)/2,\ k=(x+y)/2,\ l=13h-5z$. Then $r=-10h-13z$ and

$$

          l^2+219k^2=((219q)^2-r^2)/2,\qquad
          h=(13l-5r)/219,\qquad z=-(13r+10l)/219.                 \tag{4}

$$

In particular $l\equiv k\pmod2$ and

$$

  \theta=(l+k\sqrt{-219})/2\in\mathcal O_{\mathbf Q(\sqrt{-219})},
  \quad \operatorname{Tr}\theta=l\equiv152r\pmod{219},
  \quad \mathrm N\theta=((219q)^2-r^2)/8 .

$$

Conversely each such $\theta$ with odd $r$, $|r|<219q$, recovers an integral triple by (4), $x=k+h,y=k-h$; the stated congruence clears both denominators since $13\cdot152\equiv5,\ 13+10\cdot152\equiv0\pmod{219}$. Its norm is $219q^2$, whence all three coordinates are odd. On this shell $q\nmid r$ is equivalent to primitivity. Indeed $r\equiv0\pmod q$ makes $\mathrm N\theta$ divisible by $q^2$; inertness at $q$ implies $\theta\in q\mathcal O$ and (4) then makes all three coordinates divisible by $q$. The converse follows from the definition of $r$. Equality in the real bound $|r|\le219q$ would require $n=\pm q m_0$ and is excluded.

There is a finite convolution for the **whole** tame reading. Let $J:\mathbf F_q^\times\to R$ be any additive discrete-log coordinate with $R=\mathbf Z/m$, $m$ odd, $m\mid q-1$, including the original full-depth study coordinates. Denote by $[g]$ the basis of the integral group ring of the additive group $R$, and let $\partial([g])=g$ extended additively into $R$.

Of $(219q-r)/2,(219q+r)/2$, one member $A$ is odd and the other has the form $2B$. Count just the orientation of $n$ for which $(219q-r)/2=A$. Then

$$

              A+2B=219q,\qquad r=2B-A,\qquad \mathrm N\theta=AB .

$$

Thus $A,B>0,\ q\nmid A$, and $q\nmid B$ automatically. Any common prime of $A,B$ divides 219 and is one of the two ramified primes in $k_0=\mathbf Q(\sqrt{-219})$. Every integral ideal of norm $AB$ has a unique expression $\mathfrak a\mathfrak b$ with $\mathrm N\mathfrak a=A,\mathrm N\mathfrak b=B$. Distinct rational prime supports separate by factorization of ideals. At a common ramified prime, the single prime ideal has residue degree one, and its two assigned exponents are the respective rational valuations. This holds even with simultaneous high prime powers in $AB$. Indeed the restriction $q\nmid AB$ is automatic among actual ideal pairs with these norm sizes: if $q\mid A$ or $q\mid B$, the sum condition gives both, and inertness would imply $q^2$ divides both norms, contrary to $q^2\nmid219q$.

Here is a finite coefficient table for the old conditions, including the nonunits at 2, 3, and 73. For each ordinary ideal class $c$ of $k_0$ fix a representative $I_c$ prime to $8d$, with $I_1=\mathcal O$. For an integral ideal $\mathfrak a=(v)I_c$, record its class $c$, the residues $\{v,-v\}$ in $\mathcal O/(8d)$, and $\mathrm N\mathfrak a\bmod 8d$. Since $I_c$ is prime to $8d$, $v$ is integral at each prime in the modulus, so its residue is well-defined. The units in $k_0$ are exactly $\{1,-1\}$. The resulting finite set of states has a multiplication law: for a pair of classes fix a generator of $I_c I_{c'}I_{cc'}^{-1}$; multiply the two generator residues by it and the two norm residues together. Generator signs are immaterial. This uses no inversion of residues of the moving ideals.

For states $s,t$, with norm residues $A,B\bmod8d$, define $W(s,t)=0$ if $A$ is even or the product class is not principal. Otherwise take both generator signs of the product state. For each sign recover $l=\operatorname{Tr}\theta$ and $k=(\theta-\bar\theta)/\sqrt{-219}$ modulo $8d$. Both maps on integral $\theta$ have integer values and send $8d\mathcal O$ into $8d\mathbf Z$. With $r=2B-A\bmod8d$, impose $l\equiv152r\pmod d$. For a surviving sign compute $h,z\pmod8$ by (4), and $x=k+h,y=k-h\pmod8$. Include $w(x,y,z)$ if the entries are odd, zero otherwise. The sum of these two signed-generator contributions is $W(s,t)$. Count both generators even when their residues happen to coincide: each product ideal here is nonzero, hence there really are two different generators. All data in $W$ are independent of $q$ and of $J$.

Let $a_s(k)$ be the number of nonzero integral ideals of norm $k$ in state $s$, and form

$$

 \Theta_s(X)=\sum_{k\ge1}a_s(k)X^k,\qquad
 \Theta_{s,J}(X)=\sum_{k\ge1,\ q\nmid k}a_s(k)[J(k)]X^k .

$$

Each $a_s(k)$ is also a fixed binary lattice count. On class $c$, integral ideals correspond to nonzero $v\in I_c^{-1}$ up to sign; the integral positive quadratic form on this lattice is $(\mathrm N I_c)\mathrm N v$. The recorded residues select whole lattice cosets modulo $8d I_c^{-1}$, since $I_c$ was chosen prime to $8d$; the norm residue is constant on each such coset. Half the sum over distinct selected cosets, with zero removed, counts the ideals, including nonunits at every prime of the modulus. Restoring zero for a conventional theta series does not affect the coefficient below. A zero on the second leg would require $A=dq$, impossible for an ideal norm by inertness; a zero on the first would require $2B=dq$, impossible by parity. This description uses finite additive lattice cosets and does not require ordinary characters to span the multiplicative state functions.

Then the exact source reading is

$$

      J(B_q)=\partial\,[X^{219q}]
         \sum_{s,t} W(s,t)\Theta_{s,J}(X)\Theta_t(X^2).            \tag{5}

$$

Indeed (4) and the unique ideal factorization count once every oriented shell point in the selected half. Its reduction has $r=-2A\bmod q$. The total of $w$ on the full shell is zero: for each fixed $\beta$ the 96 old vectors have each of the four colours 24 times. Since $w(-n)=w(n)$, the half also has total weight zero; the constant $J(-2)$ drops out. The other orientation has the same reading as the first since $m$ is odd. Finally $S_q\bmod\mathfrak q=B_q^2$, so cancel the invertible factor 2 in $R$. This proves (5) integrally on every allowed odd-depth quotient; no Fourier projector dividing by the order of its character group is used.

For comparison, in formal variables $X,Z$ write $\vartheta_e(X,Z)=\sum_{n\text{ odd}}e(n)X^{n^2}Z^n$ for $e=1,\eta$. The undivided signed ternary series is the explicit sum

$$

 \vartheta_\eta(X,Z^5)^2\vartheta_1(X,Z^{13})
   +2\vartheta_\eta(X,Z^5)\vartheta_1(X,Z^5)\vartheta_\eta(X,Z^{13}).

$$

The coefficient of $X^{219q^2}Z^r$ includes the old triples multiplied by $q$. Formula (4) and the condition $q\nmid A$ in (5) remove every such contribution before applying the angular coordinate. Thus (5) keeps the complete angular functional, rather than choosing finitely many moments in $r$. To apply R57.146 one still needs joint control of the source and Lang terms in (2); the factorization of the source coefficient supplies no nonvanishing assertion.

Independent enumeration of ordered signed integer triples, then comparison with (3) and every label on each pair, gives the following checks. The last three columns give the sum of the Lang exponents, $S_q\bmod\mathfrak q$, and $T_q$, respectively.

| $q$ | $|\mathcal V_q|$ | $c(n)=0$ | $\sum e_q(n)$ | $S_q$ | $T_q$ |
|---:|---:|---:|---:|---:|---:|
|157|15168|3792|−2112|130|108|
|2293|220224|55056|−4416|1551|1913|
|2437|234048|58512|9408|2094|1062|
|3037|291648|72912|−2112|1188|1188|


## Sources and computation receipt

The exact old colours and source normalization are R57.126, and the complete original Lang factors are R57.147, commit 3b0919e838fa1a1687696a80893d9052f2b7b85d. The common pair, anti-representation convention, and radical-free original discrepancy are [R57.149](R57-one-hundred-forty-ninth-supplement-one-original-cm-pair-and-one-ternary-hecke-orbit-for-the-complete-discrepancy.md), commit a143f4515dd4d9fa134dd8249219b4e5919878fd. The proof above is an integral counting argument; its finite state series retain the nonunits at the fixed modulus and are not a multiplicative character basis assertion. The accompanying [script](../scripts/r151-complete-primitive-ternary-shell.mjs) independently enumerates both complete shells and checks every dyadic label, the binary norm identity and the full discrepancy. The original agent ran the four displayed cases; root ran the complete q=157 case at 2026-12-09 02:24:41 UTC, obtaining 15168 points, 3792 zero-colour points, Lang sum −2112, S=130 and T=108. No infinite-prime assertion follows from these checks.
