# R2036 — One orientation for all inert primes by interpolating in two different wild towers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-orientation-for-all-inert-primes-by-interpolating-in-two-different-wild-towers.md)。以下保留全部证明正文。

# One orientation for all inert primes by interpolating in two different wild towers

Write $A,B,C$ for the three curves with coefficients $225,2025,25$, $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$. We use [the mixed companion line](../notes/2026-12-11-the-single-companion-line-on-mixed-wild-layers-and-its-interpolation-in-each-prime.md), [the wild integral quotient](../notes/2026-12-11-the-integral-wild-companion-quotient-and-its-exact-norm-at-every-odd-layer.md) and [its actual first derivative](../notes/2026-12-11-the-exact-wild-linear-term-of-the-companion-quotient-from-the-original-inert-rows.md). Keep the fixed old maps and normalizations and their scalar $\xi\in K^\times$.

We use the actual common scalar-five theta model of [the primitive angular comparison, equations (4)–(8)](../notes/2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md). On $E_1:y^2=x^3+1$ in its degree-$360$ variable take
$$
                 s_A(z)=-27s_{225}(2z)/64,\qquad
                 s_C(z)=G_{25}(2\lambda z).
$$
Use the fixed real normalization in that comparison with $s_C(0)=1$ and the numerator of the degree-$90$ native coordinate pulled back by two. Use the arithmetic reference without any angular cutoff in just one slot. For each sufficiently large inert $p$ write
$$
     G_p(T)=D_{s_A}(T)/D_{s_C}(T),\qquad
     T=\gamma-1,\quad Z=\lambda T/(2+T),\quad
     \iota T=(1+T)^{-1}-1 ,
$$
with the same unnormalized integral angular coordinates in the two slots. Specifically $\gamma$ is marked so evaluation at a character $\chi$ uses the Yang reading for $\bar\psi_D\chi$, as in (3) of [the fixed rational scalar comparison](../notes/2026-12-10-a-fixed-rational-scalar-in-the-complete-convolution-of-the-original-quaternionic-and-theta-rows.md). Our point convention uses $\psi_D\chi$, accounting for the inversion below.

There is one nonzero constant $k$, **including its sign**, independent of $p$, such that the actual integral quotient of the two $B$-point systems satisfies
$$
           \boxed{\qquad
                 \Theta_p(T)=2\lambda\bar\xi\, k\,G_p(\iota T).
                 \qquad}                                      \tag{1}
$$
In particular, for the oriented coefficients in [the adelic point formula](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md) and [the single-theta endomorphism](../notes/2026-12-11-an-integral-single-theta-annihilator-and-the-two-rational-mordell-weil-directions-in-the-complementary-signed-lattice.md), one has
$$
                            c(p)=k\,s_{\rm nat}(p).              \tag{2}
$$
We will determine the constant by one nonzero complex specialization. Neither (1) nor the choice of its sign requires that a first derivative be nonzero.

## 1. Algebraic readings with one or two wild primes

Let $\eta$ be a product of one or two wild characters at distinct large inert primes. At $q$ in its support take order $q^{2m_q-1}$, so the local conductor has exponent $2m_q$. Denote by $R(\eta)$ the ratio for $s_A,s_C$ of their actual Yang theta sums with local character $\eta^{-1}$ at these primes. Suppress equal common factors in the two sums. The ratio is used only where the denominator is nonzero.

We specify the comparison across the two old rows and across supports. The two physical arguments in the common degree-$360$ chart are the same $c_*\lambda z/2$ in the scalar-five construction. Thus at each added prime both use the same Weyl model and the same orbit of the displacement with its actual stabilizer character, as in (4)–(5) of the primitive comparison. The two local generalized Gaussians have the same vector norm $(q+1)q^{m_q-1}$ and the same local correction, and at a second inert prime the character of the first tower is trivial on the local torus. At $2,3,5$ the additional characters are trivial on the torus including the uniformizer at three. At a good split place retain the primitive Euler factor of the changed character with the spherical vector. Applying [Yang, Theorem 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf) to these two rows gives a fixed positive constant $d$ with
$$
          \frac{L(\psi_A\eta,1)}{L(\psi_C\eta,1)}
                              =d\, R(\eta)^2 .                   \tag{3}
$$
Indeed the character in the theta calculation is $\eta^{-1}$ since ideal conjugation changes $\bar\psi_D\eta^{-1}$ to $\psi_D\eta$. Complex conjugation takes each physical displacement $v$ to $-\bar v$, a common torus rotation in the two slots. At each new place inversion on the norm-one orbit leaves the same reindexing phase for the two readings. The original old vectors have the fixed real normalizations. Thus the ratio is real, and the absolute square in Yang is its ordinary square. The fixed old norms and the common archimedean change are independent of the support. All variable local factors cancel separately at each new place exactly as for one prime.

The values of $R$ are algebraic. For one prime this is the rigidified translation computation (6)–(8) of the primitive comparison. For two primes the same computation works with the product $N=\prod_q q^{m_q}$ in the torsion algebraicity step. More explicitly use the rational Weyl lift with the independent prescribed local vectors modulo $q^{m_q}$, clearing the fixed old Weyl stabilizers. The complex displacement is the sum of the corresponding rational displacements, each giving $q^{m_q}$-torsion modulo the period lattice. The rigidified Gaussian factor has algebraic $N^2$-th power by the division-function formula there. Algebraicity also follows from the finite-order theta translations in Section 2.

At one prime $p$,
$$
                      R(\chi)=G_p\big(\chi(\gamma)^{-1}-1\big).  \tag{4}
$$
This follows by using the common linear eigenfunctional on the two tame averages in [the integral angular comparison](../notes/2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md). Both are in the same degree-$360$ line with its rigidified action. The denominator coordinate has augmentation $p+1$. Moreover
$$
               G_p(0)=0,\qquad G'_{p,Z}(0)=F'_Z(0),              \tag{5}
$$
where $F$ is the native quotient by the unit theta frame. Indeed insert the real-normalized section for coefficient $5625$, pulled back by two and of value one at zero, as an intermediate denominator. The first quotient is exactly the degree-$90$ arithmetic-reference quotient since pullback by two transports both rows and their common frame. The second quotient has augmentation one. The arithmetic-reference quotient and $F$ likewise differ by a unit of augmentation one, by the fixed rational scalar comparison. This also shows that $G_p$ is a nonzero bounded series by the original nonzero angular coordinate. In particular the ratio (4) is nonzero at every sufficiently high allowed layer for each fixed $p$.

## 2. Bounded readings after retaining another wild character

Fix an odd-layer character $\eta$ at $q$, $N=q^m$, and vary a different inert prime $p$ along its own odd layers with character $\chi$. We prove that $R(\eta\chi)$ is represented by a quotient of two bounded series in the $p$-variable whose value at augmentation is $R(\eta)$. The denominator at augmentation is nonzero by (2) of the wild quotient at $q$ and the individual Yang formula for $C$.

Here are the details including the change of theta line. Write $d_*=360$, $\mathscr L$ for the common rigidified line, $\mathcal T_a$ for its reduced translation by the complex displacement $a$, and $B_*$ for the algebraic local frame in (6)–(8) of the primitive comparison. We distinguish this local frame from the elliptic curve $B$. Choose the finitely many $q$-displacements $a$ and complex character weights $w_a$ giving the primitive orbit sum of $\eta^{-1}$, with a common reading of the stabilizer, and form
$$
                     s_D^\eta(z)=
                    \sum_a w_a(\mathcal T_a s_D)(Nz),\qquad D=A,C.
$$
These are algebraic sections of $[N]^*\mathscr L$. Indeed each $a$ has $Na$ in the period lattice, and after pullback the extra multiplier of a period is trivial. Equivalently each summand is a theta-group translate of $[N]^*s_D$ by $a/N$, a point killed by $N^2$. The normalized lift is algebraic: its $N^2$-th power on the line is the periodicity scalar of a lattice shift, a root of unity in the symmetric convention. The fiber of the algebraic theta group over that point is a scalar torsor, and imposing that power makes its solutions algebraic. At zero $s_D^\eta$ is the original reduced $q$-sum. All fixed nonzero scalar normalizations are common to the two summands with the same $a$.

At the $p$-place the pullback can be undone on the formal neighborhood. The new inputs for the original degree-$360$ angular construction are the formal germs in the $B_*$-frame
$$
             \frac{s_D^\eta}{[N]^*B_*}\big([N]^{-1}P\big).
                                                               \tag{6}
$$
Indeed $[N]$ has unit derivative at $p$. After scalar clearing these are bounded integral germs over a finite coefficient extension. To see boundedness one may extend the algebraic sections on the proper smooth integral model after clearing their vertical poles, use the pulled-back frame near zero and then compose with the integral formal inverse. The frame here is used in the algebraic local trivialization, so the displayed quotient denotes an algebraic power series. The original local theorem on the angular coordinate uses the cyclic generator on the finite flat quotient of the **space of germs**. Hence it applies to these two inputs in the unchanged degree and frame, with coefficient extension and scalar clearing. Its coordinates have constant terms $(p+1)s_D^\eta(0)$ when the frame has value one at the origin.

We check that evaluation of these germs at the primitive $p$-orbit uses the two-place complex quantities, including the fiber phases. For a displacement $b$ belonging to the $p$-orbit of conductor $p^{2h}$, take independent rational Weyl lifts, imposing on the $q$-lift the extra divisibility by $p^h$ and on the $p$-lift the extra divisibility by $q^m$ at the other prime. This is possible by the Chinese remainder theorem with the prescribed primary labels fixed modulo $q^{2m}$ and $p^{2h}$, and the old congruences can include the fixed factors two and the denominators of the common translation formula. Thus $b/N$ represents the inverse image of the $p$-primary point under $[N]$ in the $p$-primary subgroup. The reduced translations have product phase the exponential of $\pi i d_*$ times the alternating period pairing of $a,b$, up to the order convention. The chosen opposite divisibilities make this pairing integral, so the phase is one. This is precisely the separated local Weyl action. A change of the $q$-lift by the permitted multiple of $2N$ periods leaves $(\mathcal T_a s_D)(Nz)$ unchanged, by the same product rule and the symmetric period multiplier.

Consequently the $p$-orbit value of (6), multiplied by the common reduced frame factor at $b$, is the weighted sum of the actual Gaussian readings at $a+b$. In this assertion $s_D^\eta$ is evaluated at $b/N$, and the reduced Gaussian correction for its degree $d_*N^2$ is exactly the correction of degree $d_*$ at $b$. Algebraic evaluation followed by the chosen $p$-adic embedding agrees with evaluation on the formal group since the $p$-primary points reduce to zero. As $b$ varies in its orbit the ratios of the frame factors are the original rigidified multipliers by (7) of the primitive comparison. The identical finite eigenfunctional as in (4) therefore gives bounded series $D_\eta,E_\eta$ such that
$$
                    R(\eta\chi)=E_\eta(\chi)/D_\eta(\chi),
           \qquad   R(\eta)=E_\eta(0)/D_\eta(0).                 \tag{7}
$$
Here the series include inversion of the $p$-variable as in (4). At every allowed $\chi$ the denominator is nonzero if the actual Yang denominator reading is nonzero, since the removed local eigenfunctional on its cyclic generator is nonzero. No uniform unit assertion for $D_\eta(0)$ is used.

## 3. Fixing the sign on a single tower and then on all towers

Put $a_0=2\lambda\bar\xi$, so $\bar a_0/a_0=-\xi/\bar\xi$ and $|a_0|^2=12N(\xi)$. For any one or two places with nonzero exchanged point the scalar $\theta(\eta)/a_0$ is real by (4) of the mixed companion line. Equations (2) there and (3) above give
$$
             \left(\frac{\theta(\eta)}{a_0}\right)^2
                       =b_* R(\eta)^2,\qquad
                         b_*=\frac{D_0d}{12N(\xi)}>0.             \tag{8}
$$
The constant is algebraic by any one nonzero specialization. Fix a positive complex square root $k_*$.

For the single $p$-tower we have $\theta(\chi)=\Theta_p(\chi)$, with notation for evaluation at $\chi(\gamma)-1$. Equations (4) and (8) on all the odd layers give
$$
            \Theta_p(T)^2=a_0^2 b_* G_p(\iota T)^2 .
$$
Indeed choose any embedding into the $p$-adic algebraic closure extending the marked embedding on $K$ and apply Weierstrass preparation after clearing fixed scalar denominators. As the series ring is an integral domain there is a single sign $k_p\in\{k_*,-k_*\}$ with
$$
                        \Theta_p(T)=a_0 k_p G_p(\iota T).         \tag{9}
$$
The choice is read in the original complex algebraic numbers by any sufficiently high character. In particular this argument does not use the sign of a leading coefficient at a varying order of vanishing.

Fix now a character $\eta$ on the $q$-tower with $R(\eta)\ne0$. In a common $p$-adic embedding take $a_\tau,a'_\tau$ from (5) of the mixed companion line with $a'_\tau(0)\ne0$. Equations (7) and (8) apply at all sufficiently high odd $p$-layers for this fixed $\eta$. They give
$$
                (a_\tau D_\eta)^2=a_0^2 b_* (a'_\tau E_\eta)^2 .
$$
Both terms are nonzero at augmentation. Thus the unsquared identity in this domain has one sign, and its value at augmentation is exactly the sign $k_q$ by (9) on the original $q$-tower. The continuation statement in Section 4 of the mixed companion line gives
$$
                  \theta(\eta\chi)=a_0 k_q R(\eta\chi)             \tag{10}
$$
at **every** odd-layer $\chi$ with nonzero exchanged point. At these specializations the Yang denominator is nonzero by (2) of that result. Equation (10) holds on returning to the original complex algebraic readings.

Take $\chi$ sufficiently high that $R(\chi)\ne0$, the exchanged point at $\eta\chi$ is nonzero and $R(\eta\chi)\ne0$. Such a choice exists by (4), (7) and the nonzero augmentations in the fixed-$\eta$ argument. Now keep this $\chi$ fixed and apply (10) with $p,q$ interchanged. The same specialization $\eta\chi$ gives $\theta(\eta\chi)=a_0 k_p R(\eta\chi)$. In this reversal the particular $\eta$ need not have large order relative to $\chi$. This is why continuation to every nonzero exchanged point was needed. Both orders of the auxiliary paths give exactly the same sums, since the quotients have coprime degrees, the two cyclic kernels give the same quotient with its transported old marking, and the tame and character projections commute. The two local Weyl actions at distinct places commute as verified in Section 2. Consequently $k_p=k_q$. This proves (1) with one $k$ for all the retained primes.

## 4. Rationality and the two signed coefficients

We record the rationality of $k$. In [the fixed square comparison](../notes/2026-12-11-the-fixed-square-of-the-two-directed-selmer-coefficients-and-the-full-wild-companion-norm.md), the ratio of the norm of the first **nonzero** $Z$-coefficient of $\Theta_p$ to the square of the first nonzero $Z$-coefficient of the native $F$ is one fixed rational number $b$. Here norm means the product of the coefficient with its CM conjugate. Write $j=\operatorname{ord}_Z F$, finite at every retained $p$. The same intermediate denominator argument as in (5) gives $\operatorname{ord}_Z G_p=j$ and $[Z^j]G_p=[Z^j]F$. Independently (8) gives $b_*=b/(12N(\xi))$. To check the normalization of this last assertion directly, insert the section for $5625$ in (3). Its ratio to the $25$ section at the trivial character is one under the stated real normalizations. The same Yang comparison for these two rank-zero members at the trivial character thus contributes $L(\psi_{5625},1)/L(\psi_C,1)$, with $\psi_{5625}$ denoting the character of the curve of coefficient $5625$. Its new local factors cancel at every primitive character as above. The other part of (3) is the constant $c_2$ of (3) in the fixed rational scalar comparison. Thus $d=c_2L(\psi_{5625},1)/L(\psi_C,1)$, which gives the stated value of $b_*$.

Also $\Theta_p^\dagger=(-\xi/\bar\xi)\Theta_p$, where dagger conjugates the coefficients and inverts $\gamma$. This follows from the fixed phase in (4) of the mixed companion line at all primitive characters, since their values are computed in $K(\mu_{p^n})$ with the unramified CM and totally ramified cyclotomic operations, and then by bounded interpolation. As dagger fixes $Z$, every $Z$-coefficient divided by $a_0$ lies in $\mathbf Q_p$. The first nonzero coefficient of $F$ lies in $\mathbf Q_p^\times$ by the real structure of the native coordinate. Hence (9) shows that $k$ belongs to $\mathbf Q_p$ at every retained inert prime. The rational number $b_*=k^2$ must be a rational square. Otherwise its quadratic field would have infinitely many primes inert both there and in $K$, by Chebotarev in their compositum (also if the two fields coincide). Such primes outside the fixed exclusions contradict the local square. This proves $k\in\mathbf Q^\times$. One exact specification including its sign is
$$
                   k=\frac{\theta(\eta)}{2\lambda\bar\xi R(\eta)}
$$
at any nonzero single-prime specialization, using the indicated algebraic embeddings and the actual normalizers.

Since inversion sends $Z$ to $-Z$, taking the derivative in (1) gives $\Theta'_{p,Z}(0)=-2\lambda\bar\xi\,kF'_Z(0)$. The actual first derivative of the companion quotient is $2\lambda\bar\xi c(p)H$, where $H=h_Z(P_1,P_2)\ne0$, and the native endomorphism gives $s_{\rm nat}(p)H=-F'_Z(0)$. This proves (2), including the case when both readings are zero. In particular the same rational $k$ compares the two original point functionals at every finite precision outside fixed denominators. It has been identified without a lower bound on the derivative. Such a bound at infinitely many different study primes remains to be proved.
