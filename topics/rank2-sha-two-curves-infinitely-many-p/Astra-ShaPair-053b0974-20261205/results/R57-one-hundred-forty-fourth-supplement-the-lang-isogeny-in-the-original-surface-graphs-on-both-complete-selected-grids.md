# The Lang isogeny in the two original surface graphs on both complete selected Lang grids

**Status: proved.** This evaluates the new surface-ratio function on the complete original selectors and identifies an exact discrepancy class. The class is not proved zero, and no new usual-primary finiteness is asserted.

Put $E=E_{219}$, $P=(-144,1980)$, $Q=(507,10296)$, $D=iP$, $S=Q+D$ and $S'=Q-D$. Use the original normalizations in R57.116, R57.121, R57.128 and R57.139. Write $k=\mathbf F_q$, $\Phi=-\pi$ for the coordinate Frobenius of $E/k$, $G=E(k)$ and $N=|G|=q+1+2a$ with $\pi=a+bi$. Work on a R57.121 ray with $E[3]$ rational and $\Phi^6 R_0=\jmath R_0$ on every old theta-root marking. For instance one may take the packet of R57.139. All the fixed bad primes are excluded. We will use the actual selected set on this ray, without imposing a collision allocation from any other packet.

Let $\mathcal M(t,X)$ denote the complete original surface function from the nine-sheet and degree-sixteen norms in R57.121. Take $h=1-\Phi^j$ with $j=1$ or $2$ and the two graph restrictions

$$
 G_{q,j}(t)=\frac{\mathcal M(t-D,P+h(t-S))}
                 {\mathcal M(t-D,P+\Phi h(t-S))}.                         \tag{1}
$$

In both cases the first slope has differential one. The second has inseparability order exactly $q$. Both are actual morphisms of the complete elliptic curve. Below there are regular points of the two restrictions, so their quotient is a rational function.

Write $Y_z=\psi(0,z)$ and $\lambda_E(e)=\lambda(Y_e)$ for $e\in E[2]$, using the character of the four-element group in the source. At every $t\in E(k_j)$, where $k_j=\mathbf F_{q^j}$, the continued quotient is regular and nonzero, with value

$$
 G_{q,j}(t)=
 \begin{cases}
 L_q^{-8\lambda_E(e)}&t=S+e,\quad e\in E[2],\\
 L_q^{8\lambda_E(e)}&t=-S'+e,\quad e\in E[2],\\
 1&\text{otherwise}.
 \end{cases}                                                           \tag{2}
$$

The two cosets are disjoint since their difference is $2Q$, which is nontorsion in characteristic zero. Here $L_q^3=\mathcal B_q^8 V_{\rm fix}^{-12a}$ has exactly the R57.121 normalization.

## The complete fibre and the three-primary test

Both second arguments in (1) equal $P$ at every point of $E(k_j)$ because $h$ kills that group. On this entire fibre the two true marks in R57.121 have $\phi_2 R=Q,-Q$, respectively, $U=T_+,O$, and $T'=O$. Before taking the nine inverse images one has $\widetilde X=(\rho_+(-3T'),\rho_-U)$ in the two-torsion. This statement includes both branches at each mark and all their ramification orders. The centres in the isogeny norm $F_i=\operatorname{Nm}_{\delta_i}H_\lambda$ are

$$
              \delta_iY_z+e_\beta\beta'\widetilde X,\qquad
                 z=t-D-\phi_2R ,
$$

and the fixed lower row has the corresponding identity insertion. The second summand is two-torsion in every row.

Every inverse image under $\delta_i$ of such a centre is defined over $k_6$. The target is defined over $k_2$, and the kernel is rational three-torsion. Thus $\Phi^2$ on one lift differs from the identity by a kernel element, and its cube fixes the lift. The same holds after a dyadic translation. On $J=\operatorname{Jac}(C)$ the geometric curves $j(C)+j(R_0)$ and $j(C)-j(R_0)$ intersect only in zero for these non-Weierstrass $R_0$. Indeed a common point expresses two equivalent effective degree-two divisors, one containing $R_0$ and the other $\jmath R_0$. Either they coincide or they both belong to the canonical pencil. In either case each must be $R_0+\jmath R_0$, giving class zero relative to $2W$. Applying $\Phi^6R_0=\jmath R_0$ proves that a translated $k_6$-point on the old theta support must be zero after undoing the dyadic shift.

Thus if any of the nine lifts meets any support, the unshifted image under $\delta_i$ is two-torsion, giving $\delta_iY_{2z}=0$. The kernel of this isogeny intersects the second elliptic axis trivially. In fact its three-torsion kernel is the isotropic Gaussian line of R57.116 on $E[3]^2$, while any nonzero vector $(0,v)$ has nonzero Hermitian self-norm $v\bar v$ over $\mathbf F_9$. The gluing map $\psi$ has two-power kernel and is an isomorphism on the three-torsion. We conclude $Y_{2z}=0$, hence $2z=0$, since $\psi$ is injective on $0\times E$. This proves that, away from the two cosets of (2), every actual factor on every sheet is a unit. Consequently the two graph evaluations there agree.

At $t=S$ the genuine separable and Frobenius local readings in R57.121 give $L_q^{-8}$. In the source variable $v=t-D$, the centre for $t=-S'$ is $-Q$. Under $v\mapsto-v$, one has $h(v-Q)=-h(-v-Q)$ since $2Q\in G$. The identity $\mathcal M(-v,X)=\mathcal M(v,X)^{-1}$ reduces this to the reciprocal computation at $Q$, with the sign of the separable differential reversed. The separable path still meets the second scale at zero and the Frobenius path meets the first scale at infinity. Thus the value is $L_q^8$.

Finally $h(e)=0$ for $e\in E[2]$. Translation by $Y_e$ permutes the four translates defining $H_\lambda$, raising their product to $\lambda_E(e)$. For $F_i$ the shift in the target is $\delta_iY_e$, giving the same exponent on the entire norm, on all sphere rows and on the fixed row. Hence $G_{q,j}(t+e)=G_{q,j}(t)^{\lambda_E(e)}$ as rational functions, with no dyadic multiplier. This proves (2). The character $\lambda_E$ is nontrivial, since $Y_{T_+}$ has the negative label in R57.121. The product on each $E[2]$-coset is one, so the unweighted product over the complete $E(k_j)$ is one. For $j=2$ the entire opposite group $G'=\ker(1+\Phi)$ also lies in $E(k_2)$. Its intersection with $G$ is exactly $E[2]$; neither exceptional coset meets this intersection after the fixed exclusions. Hence every individual value on $G'$ equals one.

## Evaluation on the two genuine selectors

The order $N/4$ is odd and $G[2]=E[2]$, so $G=E[2]\oplus G_{\rm odd}$ with $G_{\rm odd}=2G$. Let $\tau:E_1^-\to G$ be the nonsquare twist identification of R57.136, and use the actual $\mathcal K_-$ of R57.134. For $T=S,S'$ let $\epsilon_T=1$ if $2T\in\tau\mathcal K_-$ and zero otherwise. For each $V\in\tau\mathcal K_-$ take its unique half $\widetilde V$ in $G_{\rm odd}$. Put $e_*=[N/4]S$, the two-primary component of $S$; it also equals $[N/4](-S')$ since $S+S'=2Q\in G_{\rm odd}$. Then

$$
          \prod_{V\in\tau\mathcal K_-} G_{q,j}(\widetilde V)
              =L_q^{-8\lambda_E(e_*)(\epsilon_S-\epsilon_{S'})}.       \tag{3}
$$

Indeed $S+e_*$ and $-S'+e_*$ are the only odd-order points in their respective exceptional cosets. Their doubles enter the selected grid exactly as stated since the selection is invariant under negation. This uses every point in the original minus selector for the displayed test function. Its unweighted fourfold set of raw preimages, by contrast, has product one by dyadic translation. Formula (3) neither requires nor proves a particular allocation on this packet. For $j=2$ one can include the other actual selector in (3) using this **same** surface graph. The points $V\in\tau\mathcal K_+$ lie in $2G'$, so take any half $\widehat V$ in $G'$, including at the original short orbit. Equation (2) on $E(k_2)$ proves term by term that $G_{q,2}(\widehat V)=1$. Consequently

$$
   \left(\prod_{V\in\tau\mathcal K_+}G_{q,2}(\widehat V)\right)
   \left(\prod_{V\in\tau\mathcal K_-}G_{q,2}(\widetilde V)\right)
        =L_q^{-8\lambda_E(e_*)(\epsilon_S-\epsilon_{S'})}.
$$

This evaluates a genuine surface-function test on the complete union with every point retained. In the distinct R57.134 factorization of $B_{*,q}$ by $G(w)$, both groups still contribute their original factors.

## The two actual divisor classes in one two-point generalized Jacobian

Translation by $-Q$ identifies the modulus consisting of $S,S'$ with $D,-D$. Use the torus coordinate of a principal divisor given by its ratio of values at $D,-D$; changing this convention would invert every displayed coordinate together. Equation (2) implies that $G_{q,j}(Q+v)$ has such ordinary values with ratio $L_q^{-8}$, since $S'$ is in neither exceptional coset. Exclude the fixed primes at which $2D$ or $2S'$ is two-torsion. For the monic function $F_+$ of R57.128, of divisor $\sum_{T\in G}[T]-N[O]$, the leading values $\rho_S,\rho_{S'}$ have ratio $Y=h_{N,Q}(D)/h_{N,Q}(-D)$. This follows from $h(X)=\rho_Q F_+(X)/F_+(X-Q)$ and $\rho_{-D}=\rho_D$. The ordinary representative after removing both collisions is

$$
 R_q(v)=\frac{F_+(Q+v)}{x(v)-x(D)},\qquad
                   R_q(D)/R_q(-D)=-Y .                                \tag{4}
$$

The two derivatives of the cancelled denominator in the translated Néron frames are $2y(D)$ and $-2y(D)$, respectively. This includes the sign even before an odd-primary projection.

For clarity let $[f]_0$ denote the principal divisor class with the above coordinate in $G_0=J(E;D+(-D))$. Write $[c]_{\rm tor}$ for the torus point of given coordinate $c$. The following expression is the actual discrepancy class in the common $G_0(k)$:

$$
 -3N[G_{q,j}(Q+v)]_0-1536b[R_q]_0
                      +[V_{\rm fix}^{96aN}]_{\rm tor}.
$$

Its coordinate equals $(\mathcal B_q/C_q^{12})^{64N}$. Indeed $L_q^3=\mathcal B_q^8V_{\rm fix}^{-12a}$ and $C_q^N=Y^{2b}$. The integer $1536b$ is even, so the sign in (4) is retained in its own formula and cancels here. The prime-to-$64N$ component of the desired comparison would follow if this class vanished on that component. The two local evaluations and the complete cancellation in (2) alone do not establish this vanishing.

There is a constraint on using CM endomorphisms to calculate this class. In characteristic zero $G_0$ is the extension of $E$ by $\mathbf G_m$ with parameter $2D$ in $E^\vee$, up to the common sign convention. For an endomorphism of the extension inducing $\alpha$ on $E$ and the exponent $n$ on $\mathbf G_m$, pullback and pushout of the extension give $\alpha^\vee(2D)=n(2D)$. Since $2D$ is nontorsion and a nonzero elliptic endomorphism has finite kernel, $\alpha=[n]$; uniqueness follows from $\operatorname{Hom}(E,\mathbf G_m)=0$. Thus the fixed characteristic-zero extension has endomorphism ring $\mathbf Z$. In finite characteristic the canonical Frobenius lift has torus exponent $q$, and Verschiebung has torus exponent one. Their composite is $[q]$. On all of $G_0(k)$ they therefore act as the identity and $[q]$, respectively. In particular applying a polynomial in these two canonical lifts to a fixed rational point of the extension gives its ordinary integer multiple after reduction. The missing assertion concerns the global multiplicity of the actual surface graph divisor relative to the marked Lang divisor, or an independent nonzero reading of the complete old product.
