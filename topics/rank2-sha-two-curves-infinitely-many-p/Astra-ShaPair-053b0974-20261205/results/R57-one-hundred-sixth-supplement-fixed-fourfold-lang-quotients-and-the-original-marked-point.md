# Four rational Lang quotients and the original marked point

Let $d=219,\ E:y^2=x^3-d^2x,\ J=\mathrm{Jac}(C)$, with $C,\psi:E^2\to J,\ F,\ G,\ L=\psi(E^2[2])$, original point $D=j(R_*)$, and functions $G_h,H$ as in R57.96–102. The graph permutation on elliptic two-torsion is $F:T_0\mapsto T_+\mapsto T_-\mapsto T_0$, and $G=\{(e,Fe)\}$. Identify $L$ with $E[2]$ by sending $\psi(x,y)$ to $y-Fx$. The four translations $l_0,l_i,l_j,l_k$ then read $0,T_+,T_0,T_-$. Thus
$$
 H(V)=\prod_{h}G_h(V-l_h),\qquad \prod_hG_h=1.
$$
Every $G_h$ is even since inversion on the Jacobian applies the hyperelliptic involution to the two points defining the original symmetric-square product. All coordinate changes in the argument are group homomorphisms and all auxiliary isogenies are taken on the actual reduction.

Use an original prime $q=13\bmod24,\ (73/q)=-1$ with good reduction away from the fixed marks, primary $\pi=a+bi$, $a=3\bmod4,\ b=2\bmod4$, and $q$-power Frobenius $-\pi$ on $E$. Write $\gamma=(1+\pi)/2$; its norm is odd and $\gamma=i\bmod2$. The original normalized sphere has $q+1$ elements and its four colour counts satisfy $n_0-n_1=2a,\ n_i=n_j=n_k=n_1$. The following fixed subray ensures that the only exceptional points of the full finite group are precisely those for which the old angular values are known. In R57.97 (8) prescribe $(b_M/q)=-1$ for every original quadratic $F_M$. For example, specify symbol $+1$ on each odd prime in the last column of the twelve-row table there. Since $(2/q)=-1$, all twelve required signs follow. The fixed congruences at $2,3,73$ are independent of that table. If the optional additional sign $(5/q)=-1$ is retained, take signs $-1$ at $5,17,44537,35753,113,5009,881$ instead and $+1$ at the other primes of the table. Direct multiplication in each row gives the same twelve signs. Either prescription defines a nonempty ray. The independent study conditions $\pi=(z,z^{-1})\bmod p^a,\ z\ne\pm1\bmod p$, at the two Gaussian places of any sufficiently large split study prime, are compatible by the ray-class argument in R57.97.

At these primes, each old geometric $R$ satisfies $\mathrm{Fr}_q^2R=\iota R\ne R$, where $\iota$ is the hyperelliptic involution. On $T=J(\mathbf F_q)$ one has
$$
             T\cap (j(C)+j(R))=\{0\}.
$$
Indeed a rational class $j(S)+j(R)$ either comes from a hyperelliptic pair, giving zero, or has a unique effective representative of degree two. In the latter case Frobenius permutes $S,R$, forcing $R$ to be rational over $\mathbf F_{q^2}$. Thus $H$ is regular and invertible at every point of $T\setminus L$. Every sphere element $\beta$ preserves this set since it acts identically on $L$ and is an automorphism of $T$: its degree is a power of $q$, while $\#T=(q+1+2a)^2$ is prime to $q$ for sufficiently large $q$. Translation by any $l_h$ also preserves it.

## The complete dyadic calculation

We have $v_2(q+1+2a)=2$, so $\#T[2^\infty]=16$. This actual group is
$$
 \{\,Z\in E^2[4]:2Z\in iG\,\}/G \ \simeq\ (\mathbf Z/4)^2,
       \qquad T[2]=2T[2^\infty]=L .
$$
Indeed rationality of $\psi Z$ is exactly $2\gamma Z\in G$. On $E^2[4]$ this says $2Z\in iG$. The displayed quotient has cardinality $16$. For $2Z=i(e,Fe)$, the double of its image in $J$ is carried to $(iF-Fi)e$ in $L$. The latter endomorphism is invertible on $E[2]$. For example encode $T_+,T_0,T_-$ respectively by $1,2,3$ with addition xor. Then $i$ swaps $1,3$ and $F$ permutes $1,3,2$ cyclically. This checks the group assertion.

Let $\lambda$ be the dyadic character with kernel $\{0,T_-\}$. Its four extensions $\theta$ to $T[2^\infty]$, extended trivially on the odd part of $T$, all have order four. They come in two inverse pairs. The original $D$ generates each $T/\ker\theta$. In fact $\gamma P=0,\ \gamma Q=T_0$, by R57.101 and $2X_*=(P-T_0,Q-T_+)$ for the marked lift. Thus the elliptic dyadic components of $P,Q$ are $0,T_0$, respectively, since $E(\mathbf F_q)[2^\infty]=E[2]$ and multiplication by $\gamma$ there is $i$. Consequently
$$
     (2D)_{(2)}=\psi(T_0,T_-)=T_0,\qquad \theta(D)^2=-1.
$$

Write the quaternion as $A+Bi+Cj+D'k$, with $A=1\bmod4$ and even remaining entries, and put $b'=B/2,\ c'=C/2,\ e'=D'/2$. Its matrix is $1+2M$ with $M\bmod2$ having diagonal $i b'$ and off-diagonal $c'+i e'$. The four triples modulo two are $111,100,010,001$ in colour order $0,i,j,k$, since the norm is $5\bmod8$. For $V\in T[2^\infty]$ define $N_h(2V)=(\beta-1)V$. In the above encoding, to compute $N_h$, take $x=ie,\ y=iFe,\ t=y-Fx$. Its value at $t$ is $Y-FX$ for $(X,Y)=M(x,y)$. The resulting tables on $t=0,1,2,3$ are
$$
 N_0=N_k=(0,2,1,3),\qquad N_i=N_j=(0,0,0,0).
$$
In particular $\lambda N_0=\lambda N_k=\lambda$. Hence $\theta\circ\beta=\theta^{-1}$ in colours $0,k$ and $\theta\circ\beta=\theta$ in colours $i,j$. The corresponding signs $\theta(l_h)$ are positive in the first pair and negative in the second. For the original affine rows this proves
$$
   \sum_{\beta}\theta(\beta V+l_{h(\beta)})
           =(n_0+n_1)\theta^{-1}(V)-2n_1\theta(V).
$$
The even and odd parts on this genuine order-four orbit have eigenvalues $2a$ and $-(q+1)$. In particular each individual affine row sends the class of $D$ to $-D$ and the class of $-D$ to $D$ in $T/\ker\theta$. No interference from the odd part of $T$ enters this assertion.

## The fourfold cover of Lang and its exact norm

Let $K_\theta=\ker\theta\subset T$ and $b_\theta:J\to B_\theta=J/K_\theta$ be the separable isogeny over $\mathbf F_q$. Write $d_\theta=b_\theta D,\ s_\theta=2d_\theta$. The Lang isogeny $1-\mathrm{Fr}_q$, with kernel exactly $T$, factors as $c_\theta b_\theta$, with $c_\theta:B_\theta\to J$ a cyclic isogeny of degree four and kernel generated by the actual $d_\theta$. Its geometric isogeny type over $J$ belongs to a fixed finite list at every good $q$: dually the kernel of $c_\theta^\vee$ is a cyclic subgroup of the fixed $J^\vee[4]$. There are two distinct geometric covers in this construction for the four extensions, since precisely the inverse characters have the same kernel. The full quotient is defined over the residue field. This assertion requires no identification of the large variable $b_\theta$ with a fixed isogeny.

There is in fact an explicit fixed quotient for each of the two covers. The Gaussian scalar
$
 \zeta_q=-i(1+\pi)/2=b/2-\frac{a+1}{4}(2i)
$
lies in $\mathbf Z[2i]$, is congruent to $1$ modulo $2$ on $E^2$, and hence descends through $G$ to $J$. Its degree is $(N\gamma)^2$, which is odd. The fixed endomorphism $[2i]$ of $J$ has degree $16$ and satisfies
$
 1-\mathrm{Fr}_q=[2i]\zeta_q.
$
Its geometric kernel $K_0$ is rational because this equality makes Frobenius the identity on it. Its order and exponent identify it with $T[2^\infty]$. The odd kernel of $\zeta_q$ is exactly $T_{\rm odd}$ by the same equality and orders. Put $H_\theta=K_\theta\cap K_0$, a cyclic subgroup of order four. On $K_0$ the map $\zeta_q$ is the odd scalar $b/2$, so it preserves every such subgroup and $\zeta_q^{-1}H_\theta=K_\theta$. If $r_\theta:J\to J/H_\theta$ is the fixed quotient, the genuine quotient identification is therefore
$
 B_\theta=J/H_\theta,\qquad b_\theta=r_\theta\zeta_q,\qquad
 c_\theta r_\theta=[2i].
$
The two possible $H_\theta$ lie in the fixed geometric group $K_0$ and are rational at every prime on the stated ray. Thus all variable pushforwards can be taken first by $\zeta_q$ on the same $J$, followed by one of these two fixed quotients. Each original matrix $\beta$ commutes with $\zeta_q$, since the latter is a Gaussian scalar on $E^2$.

Even the translation centres after this variable pushforward lie in a fixed finite set. For each old point $R$ choose once and for all an algebraic point $Z_R$ with $[2i]Z_R=j(R)$, and take a fixed number field containing these finitely many points and all the old marks. At a prime of good reduction, with Frobenius $\sigma$ on this field, the exact identity is
$
                 \zeta_q j(R)=Z_R-\sigma Z_R.
$
It follows by applying $\zeta_q[2i]=1-\mathrm{Fr}_q$ to the reduction of $Z_R$. Hence on any compatible fixed Frobenius class the centre is literally a fixed algebraic difference. This does not identify the varying image divisor $(\zeta_q)_*\Theta$ with a fixed theta divisor.


Put $V_+=G_0G_k,\ V_-=G_iG_j=V_+^{-1}$. True function-field norms give, with no scalar,
$$
  \mathrm{Nm}_{b_\theta}H(Z)
     =\frac{\mathrm{Nm}_{b_\theta}V_+(Z)}
            {\mathrm{Nm}_{b_\theta}V_+(Z+s_\theta)} .
$$
This follows by pushing each of the four translated factors, since the images of $l_0,l_k$ are zero and those of $l_i,l_j$ are $s_\theta$. At $d_\theta,-d_\theta$ the norm factors are regular units by the geometric subray, and $\mathrm{Nm}_{b_\theta}V_+$ is even. Hence both original unweighted coset products are exactly $1$, separately. The unspecialized rational-function norm relation keeps the fourfold Lang quotient and the fixed marked point, including when the two finite products cancel.

Let $\mathscr H(Z)=\prod_\beta H(\beta Z+l_{h(\beta)})$. Off $L$ on the base finite group the true multiplicative formula is
$$
 \prod_{Z\in T\setminus L}\mathscr H(Z)^{\operatorname{Re}\theta(Z)}
       =\left(\prod_{Z\in T\setminus L}
              H(Z)^{\operatorname{Re}\theta(Z)}\right)^{2a}.
$$
It follows by change of variables under the individual affine permutations and the table above. At $L$, the genuine tangent readings of these expressions, computed before taking separable norms, include the four angular values from R57.97 and R57.102. In particular the quotient of the weighted product of the four tangent readings of $\mathscr H$ by that of $H^{2a}$ has the same four-colour factor as the original $\mathcal B_q$. No pointwise evaluation of the regular unit on the two odd cosets can supply a nonzero value of that angular factor.

## A fixed elliptic curve through the two marked cosets

Put $\epsilon_\pm:E\to E^\pm=E/\langle T_\pm\rangle$. The map $Z\mapsto\psi(Z,(1+i)Z)$ embeds $E^-$ into $J$, since the kernel upstairs consists precisely of $0,T_-$. In the two-torsion encoding above this is the kernel of $t\mapsto(1+i)t-Ft$. If $2Z=T_+$, then $2\gamma Z=iT_+=T_-$. Hence the point of $E^-$ represented by $Z$ is rational over $\mathbf F_q$, and its double in $L$ is $(1+i)T_+-FT_+=T_+$. Its $\theta$-value therefore generates $\mu_4$. Since $\#E^-(\mathbf F_q)=q+1+2a$ has 2-part four, $b_\theta$ has on $E^-$ exactly the kernel $E^-(\mathbf F_q)_{\rm odd}$, for both covers. In particular $d_\theta$ belongs to the image of this elliptic subcurve.

This image can be identified with one fixed elliptic curve, preserving the map and the marked subgroup. Multiplication by $\gamma$ on $E$ sends $T_-$ to $T_+$, and induces
$$
 \gamma_q:E^-\longrightarrow E^+,\qquad
 d_0:E^+\longrightarrow E^-,\qquad
 d_0\gamma_q=1-\mathrm{Fr}_q .
$$
The second map is induced by multiplication by $2$. The first is separable of odd degree $(q+1+2a)/4$, and its kernel is consequently the same odd rational subgroup as above. The separable quotient realizes $E^+$ as the indicated subcurve of $B_\theta$. Its order-four kernel of $d_0$ is generated by $d_\theta$; the two possible choices of sign below make identical evaluations.

In the Vélu coordinates of $E^+$, obtained from $u=x-d$ on $E$ by $X=(y/u)^2$, one has
$$
 E^+:\quad Y^2=X^3-6dX^2+d^2X,\quad
 s_\theta=(0,0),\quad \pm d_\theta=( -d,\ \pm2d\sqrt{-2d}).
$$
Indeed the point at $s_\theta$ is the common image of the other two elliptic two-torsion points. The halves of $s_\theta$ have abscissas $d,-d$ by the duplication formula. The first pair involves $\sqrt{-d}\notin\mathbf F_q$; the second pair is rational since $(-2d/q)=1$. For the sign $\kappa=(-d,2d\sqrt{-2d})$ the normalized tangent construction gives the genuine Weil function
$$
       f_{4,\kappa}=(Y+2\sqrt{-2d}\,X)^2/X,\qquad
       \operatorname{div}f_{4,\kappa}=4[\kappa]-4[O].
$$
The tangent line at $\kappa$ has third intersection $s_\theta$; the denominator has divisor $2[s_\theta]-2[O]$.

Every $\beta$ preserves $K_\theta$ and descends to $\beta_\theta:B_\theta\to B_\theta$, since $\theta\circ\beta$ is either $\theta$ or its inverse. Use the true rational function
$$
    \mathcal A =
       \left.\mathrm{Nm}_{b_\theta}
       \big(\mathscr H/H^{2a}\big)\right|_{E^+}.
$$
To justify this restriction, one may first pull back to $E^-$ by $\gamma_q$ and to $E$ by $\epsilon_-$. Each factor is a unit at the generic point of that curve: the finite points outside $L$ are regular, and at $L$ the leading angular values computed below are nonzero. Thus the curve is contained in neither support. Equivalently, writing $W_\theta=\mathrm{Nm}_{b_\theta}H$, the function before restriction is
$$
             W_\theta^{-2a}
             \prod_\beta(\beta_\theta^*W_\theta)^{\lambda(l_{h(\beta)})}.
$$
This follows directly by permuting $K_\theta$ through $\beta$ in the norm, and from $W_\theta(Z+s_\theta)=W_\theta(Z)^{-1}$. This formula also shows $\mathcal A$ is even and inverts under translation by $s_\theta$, since $\beta_\theta s_\theta=s_\theta$. At $\kappa,-\kappa$ it has regular value $1$.

## The single exceptional row and the angular value

Set $v=(1,1+i)^t$ and $R_\lambda(x)=\prod_{t\in L}R_t(x)^{\lambda(t)}$, where the original function whose label maps to $t$ is used. For a column $v=(v_1,v_2)^t$ write $\operatorname{ann}v=(-v_2,v_1)$ and $v^\perp=(-\bar v_2,\bar v_1)^t$. These conventions distinguish an annihilator row from a Hermitian orthogonal column. Of the $q+1$ matrices in the sphere, exactly one has $\beta v\equiv0\bmod\pi$ since their kernel lines run through the complete rational projective line. For every other $\beta$, the elliptic image near any $t\in L$ has annihilator $x_\beta$ as in R57.102. For the exceptional $\beta=\beta_*$ write $\beta v=\pi w$. The norm gives $\|w\|^2=3$, and $w=v\bmod 2$ by the normalizations. Hence $w=\epsilon(1,u(1+i))^t$, with $\epsilon=\pm1$ and $u\in\mu_4$. The saturated image curve tangent is $w$: multiplication by $\pi$ on the parameter is purely inseparable and dominant. On the other hand $\beta v^\perp=\bar\pi w^\perp$ by the quaternion matrix form, so the original row is $\operatorname{ann}w^\perp$.

Since $\|v\|^2=3$, one has $\beta=[\pi w,\bar\pi w^\perp][v,v^\perp]^\dagger/3$. The upper-left coefficient is $\epsilon(\pi+2\bar u\bar\pi)/3$, whence $u=\bar\pi/\pi\bmod3$. The four fourth roots of unity are distinct in $\mathbf F_9$. Because $q=1\bmod3$, one has $u=1$ if $3\mid b$ and $u=-1$ if $3\mid a$. For the former case the first column is $\epsilon(a-bi/3,(-2b+2bi)/3)^t$; the half-coordinate parities are $100$, giving $h_*=i$. For the latter the first column is $\epsilon(-a/3+bi,(-2a-2ai)/3)^t$, producing $111$ and $h_*=0$. In particular the only change in the true angular factor, relative to using $x_{\beta_*}$, is the fixed ratio
$$
       \Delta=\frac{R_\lambda(1,1+i)}{R_\lambda(1,1-i)} .
$$
Here we used $R_h(1,t)=R_h(1,-t)=R_h(1,1/t)$, with the fixed old sign and reciprocal symmetries in R57.92 and R57.97; these symmetries also give $R_\lambda(\operatorname{ann}v)=R_\lambda(1,1+i)$. All evaluation arguments are rational over $\mathbf F_q$, away from the old quadratic roots. One can retain these exact finite products. For instance the 48 quadratics and colour formula from R3 (1)–(3) give
$$
 R_\lambda(1,1+i)=U^4,\quad
 U=\frac{69167120562974962453849-55189345484042749429632i}
          {430438420267733539768105},\qquad
 \Delta=(U/\bar U)^4.
$$
For direct reproducibility compute $U=\prod_{M}F_M(1,1+i)^{\lambda(l_{c(M)})}$ using the exact Gaussian polynomial (2) in R3, with numerator for colours $0,k$ and denominator for $i,j$. The rationality of the coefficients of $R_\lambda(1,t)$ gives the displayed conjugate.

Calculate the ratio of $\mathcal A$ at $O$ and at $s_\theta$, in the same tangent direction on the fixed $E^+$. The separable quotient $b_\theta$ identifies the two fibres with $K_\theta$ and its translate by any $l$ satisfying $\lambda(l)=-1$. Their regular contributions away from $L$ cancel by the exact finite-group identity above. At $L$ the ratio is the product with powers $\lambda(l)$ of the four angular readings. The fixed constants $c_l$ of R57.97 cancel between $\mathscr H$ and $H^{2a}$ since the sum of $\lambda(l_h)$ on the sphere is $2a$. Each true numerator angle for a regular row is $R_\lambda(x_\beta)^{2\lambda(l_h)}$; the exceptional row introduces the extra factor $\Delta^{2\lambda(l_{h_*})}$. The denominator is $R_\lambda(\operatorname{ann}v)^{4a}$. Now $\prod_\beta R_\lambda(x_\beta)^{\lambda(l_h)}=\prod_l B_l^{\lambda(l)}=B_0/B_1$ with $B_1=B_i=B_j=B_k,\ B_0B_1^3=1$, by R57.102. As $\mathcal A(s_\theta)=\mathcal A(O)^{-1}$, this proves
$$
 \mathcal A(O)^6=
 \mathcal B_q^8\,\Delta^{6\lambda(l_{h_*})}
                         R_\lambda(1,1+i)^{-12a}.
$$
All values are independent of a change of local parameter; the restricted functions have order zero at the four displayed points. Taking ordinary Weil reciprocity on this same fixed elliptic curve therefore gives
$$
 \begin{split}
       (X+d)(\operatorname{div}\mathcal A)^3
           &=\mathcal B_q^{-8}\,\Delta^{-6\lambda(l_{h_*})}
                                R_\lambda(1,1+i)^{12a},\\
       f_{4,\kappa}(\operatorname{div}\mathcal A)^3
           &=\mathcal B_q^{-16}\,\Delta^{-12\lambda(l_{h_*})}
                                R_\lambda(1,1+i)^{24a}.
 \end{split}
$$
Indeed $X+d$ has divisor $[\kappa]+[-\kappa]-2[O]$. Both signs of $\kappa$ give the same answer. The functions on the left are fixed, and their argument is the actual divisor of the indicated moving norm. Comparing it with the divisor giving the full $\mathbf F_q^\times$ Miller reading of $P,Q$ is still a separate arithmetic question.

## Registered inputs and exact checks

The actual old cover and marked lifts are [R57.96](R57-ninety-sixth-supplement-the-elliptic-theta-equation-the-physical-two-division-point-and-one-kummer-quadratic.md). The norm-one function, constants and twelve-row ray table are [R57.97](R57-ninety-seventh-supplement-a-single-norm-one-function-and-the-complete-unweighted-hecke-product-at-the-original-mark.md); the same marked full product is used throughout. See the result index for the later elliptic descent and single-line product in R57.101–102.

The root read the entire raw 16264-byte proof, Git blob 1687f5fde09d1e33b06d3cbbab17eab88b3eec67. The four tables for $N_h$ were independently recomputed on the actual two-torsion labels. Multiplying all forty-eight original Gaussian quadratics with exact integer arithmetic independently gives the displayed numerator and denominator of $U$. The fixed-quotient factorization and the finite-centre identity above were then proved directly using $[2i]\zeta_q=1-\mathrm{Fr}_q$. These checks do not replace the unresolved comparison with the original Miller divisor.
