# The surviving linear Lamé term as one fixed elliptic dilogarithm sum

Let $E_0:y^2=x^3+1$, $D=d/\eta$, $\eta=dx/(2y)$, $K=\mathbb Q(\sqrt{-3})$, and keep the original two conductor-$2\sqrt{-3}\,37$ markings $j=1,3$. Write $G=G_j$, $w_T=\operatorname{res}_T(G\eta)$, and $e_T$ for the inverse-Frobenius coefficient of the [original Fay calculation](2026-12-07-three-low-index-kronecker-coefficients-for-the-native-inert-third-coefficient.md). Thus $e_T^p=w_T$ after reduction and $e_{\nu T}=\nu^{-1}e_T$ for $\nu\in\mu_6$. The native $G$ is regular at $O$ with order at least six. Write $v=y+xu$ on the vector extension, $c=K(0)$ for the nonzero scalar in [the fixed-family formula (18)](2026-12-07-a-divided-eisenstein-form-and-two-invariant-operators-on-one-fixed-deformation.md), and
$$
 B=D^{p-4}v^2,\qquad Z_j=\sum_T e_T x(T)^p B(T,a_T).
$$
This is the particular homogeneous term left by the inhomogeneous Lamé comparison. The complete native sufficient tests for usual primary finiteness still refer to $h_{3,j}$ and $h_{p+2,j}$.

## One Faber function

Let $p>7$ be a sufficiently large good inert prime, $q=p^2$, and $Y$ the strict coordinate used for the native four coefficients. Let $R=D^{p-2}x$; in the special fibre $DR=-c$ and $R(T)=a_T^p$. The [marked Atiyah comparison](2026-12-07-four-derivatives-and-the-marked-fixed-connection-for-the-complete-lame-value.md) substitutes $f\mapsto f^p$ on elliptic coefficients and $u\mapsto R$; denote this substitution by $\iota$. On the required low vertical degrees, $-L_{\rm ell}\iota(H)=\iota(DH)$, where $L_{\rm ell}=D^p/p$ uses an integral characteristic-zero lift before reduction.

Here $\eta=dY$ after reduction. The pole of $R$ is $Y^{-p}$, and its sixth-root weight is $p$. From $DR=-c$ all further exponents apart from $1$ are multiples of $p$, the first allowed positive multiple being $5p$. Therefore
$$
 R=Y^{-p}-cY+O(Y^{5p}),\quad
 x^p=Y^{-2p}+O(Y^{4p}),\quad y^p=-Y^{-3p}+O(Y^{3p}).
$$
It follows that $\iota(v)=y^p+x^pR=-cY^{1-2p}+O(Y^{3p})$ and that $\iota(v)^2$ has precisely one negative term $c^2Y^{2-4p}$. Apply $(-L_{\rm ell})^{p-4}$. At each step the pole bound, including the final bound $q-2$, is below $q-1$. Consequently in computing principal parts the strict parameter derivative has the same effect as $\partial_Y^p/p$. Indeed $D=(1+O(pY^{q-1}))\partial_Y$ through the relevant leading range, by the strict logarithm. Any differentiated correction in $D^p/p$ starts at least $q-1$ degrees above the principal differentiated term. Regular functions remain regular, and divisibility on the integral elliptic disk makes the induced operator independent of the lift. At step $j=0,\ldots,p-5$ the leading coefficient is multiplied by $-(4+j)$ modulo $p$, because the consecutive $p$ factors beginning at $4p-2+jp$ contain $(4+j)p$ and their other factors multiply to $-1$ modulo $p$. Their total multiplier is $1/6$. The weight excludes constants. If $F_d$ denotes the elliptic Faber function with single principal term $Y^{-d}$, this proves the *whole function* identity
$$
 \iota(B)=\frac{c^2}{6}F_{q-2},\qquad
 Z_j^p=\frac{c^2}{6}\sum_T w_T x(T)^q F_{q-2}(T).                  \tag{1}
$$

Restrict further to the positive-density progression $p\equiv-1$ modulo a fixed integer divisible by $6$ and the additive exponent of the conductor. All the conductor points are then fixed under the $q$-power Frobenius, which acts as $[-p]$. This also gives the actual characteristic-zero relation $[-p]T=T$. Put $m_T=w_T x(T)$, with $x(T)$ now the fixed characteristic-zero algebraic number, and $F=xG$. Then $m_{\nu T}=\nu^{-1}m_T$, $\sum m_T=\sum m_T a_T=0$, and $F\eta$ has only the simple tame poles of residues $m_T$. Formula (1) and the residue theorem give
$$
 Z_j^p=-\frac{c^2}{6}[Y^{q-3}]F(P(Y)).                             \tag{2}
$$
The factor $x$ in this coefficient is necessary.

## Full unit moment and Coleman normalization

Choose the Lubin–Tate Fourier period $\varpi$ with respect to $\eta$, normalized so $F(P(Y))$ is the Fourier transform of $\mu_F$ with kernel $\exp(\varpi t\log_E(P))$. The strict coordinate on the elliptic group may differ from the model LT coordinate by an integral isomorphism; the linear coefficient is included in $\varpi$. Write $\mathcal O$ for the unramified quadratic local integer ring and $v_p(p)=1$. On this ray $F$ has an integral Taylor series on the open residue disk, after exclusion of the fixed denominators and bad primes. The unit part is the Fourier transform of the restriction to $\mathcal O^\times$. On functions of $P$ this restriction is the projection
$$
 \mathcal U H(P)=H(P)-q^{-1}\sum_{P'\in E[p]}H(P+P').
$$
Indeed Fourier orthogonality for $E[p]$ kills precisely the characters whose arguments are units in the average. The actual trace is $\sum_{P'}F(P+P')=-pF([-p]P)$ by the simple residues, the marking $[-p]T=T$, and the nontrivial unit character of $F$ excluding a constant. Thus $\mathcal U F=F+p^{-1}F\circ[-p]$.

Put $d=q-3$. Since $d<q-1$, the elliptic logarithm agrees with $Y$ through degree $d$, giving
$$
 [Y^d]F\,(1+p^{d-1})
 =\frac{\varpi^d}{d!}\int_{\mathcal O^\times}t^d\,d\mu_F .
$$
Using [Bannai–Kobayashi, Proposition 5.3(ii)](https://doi.org/10.5802/aif.3018) gives
$$
 v_p\left(\int_{\mathcal O^\times}(t^d-t^{-2})\,d\mu_F\right)
 \ \ge -p/(q-1).
$$
Their nonnegative-exponent estimate applies to $-2$ by approximating it with nonnegative integers $-2+p^r(q-1)$ on the fixed finite union of unit disks. The functions converge there in the locally analytic topology: after choosing a fixed disk radius on which $t^{q-1}$ is a principal unit, it follows directly from the convergent logarithmic series. Integrality of the Fourier power series is the hypothesis needed for the bound. Now $v_p(\varpi)=p/(q-1)$ and $v_p(d!)=p-1$, so $v_p(\varpi^d/d!)=1-2p/(q-1)$. The replacement error at the coefficient has positive valuation. With reduction in the residue field of $\mathbb C_p$, one obtains
$$
 [Y^d]F=
 \operatorname{red}\left(
 \frac{\varpi^{q-1}}{(q-3)!}\,
 \varpi^{-2}\int_{\mathcal O^\times}t^{-2}\,d\mu_F\right).          \tag{3}
$$

Use the Coleman functions on this same CM elliptic curve of [Bannai–Furusho–Kobayashi, Definition 4.10, equations (16)–(17)](https://doi.org/10.1215/00277630-2891995). In the formal disk of $O$ their $E^{\rm col}_{0,1}(P-T)$ has Taylor expansion that of $\zeta(z-T)$ up to its constant. By the marking and the two vanishing sums above,
$$
 F(P)=\sum_T m_T E^{\rm col}_{0,1}(P-T).
$$
For instance the difference is constant by the zeta addition formula and simple residues; at $O$ both sides vanish. Put $H(P)=\sum_Tm_T E^{\rm col}_{2,1}(P-T)$. The defining integration relation gives $D^2H=F$. The authors' distribution identity with $\alpha=-p$ gives $\sum_{P'}H(P+P')=-p^{-1}H([-p]P)$. Consequently
$$
 \varpi^{-2}\int_{\mathcal O^\times}t^{-2}\,d\mu_F
 =(\mathcal U H)(O)=(1+p^{-3})\sum_Tm_T E^{\rm col}_{2,1}(-T).   \tag{4}
$$
To check the integration constants, apply the Fourier transform to $\varpi^{-2}t^{-2}\mathbf1_{\mathcal O^\times}\mu_F$ as a function on the full open disk of $O$. Its second derivative is $\mathcal U F$, and it is fixed by $\mathcal U$. The difference from $\mathcal U H$ has second derivative zero and is affine in $\log_E$ on this disk. Both affine basis functions are killed by $\mathcal U$ since all $p$-torsion logarithms vanish. The difference is therefore zero. The nonzero original conductor marks avoid the logarithmic singular disks and the cited authors' Proposition 4.12 gives branch independence at these points.

In particular the fixed marked sum in (4) has valuation at least two, and (2)–(4) imply
$$
 Z_j\ne0
 \quad\Longleftrightarrow\quad
 v_p\!\left(\sum_T w_T x(T) E^{\rm col}_{2,1}(-T)\right)=2.        \tag{5}
$$
The exact threshold uses $v_p(\varpi^{q-1}/(q-3)!)=1$. Formula (5) identifies the original homogeneous ambiguity with a leading residue of a fixed marked Coleman sum on this ray. It does not supply either the exact valuation at infinitely many primes or a sufficient Sha criterion from the homogeneous term alone.
