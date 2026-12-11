# R2039 — A single split ray logarithm with its exact sign at every auxiliary depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-single-split-ray-logarithm-with-its-exact-sign-at-every-auxiliary-depth.md)。以下保留全部证明正文。

# A single split ray logarithm with its exact sign at every auxiliary depth

Keep $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$, $\mathcal O=\mathcal O_K$, and $A,B,C$ the curves of coefficients $225,2025,25$. Use the actual old paths, maps and generator conventions in [the split point quotient](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md), [the adelic coefficient](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md) and [the common orientation](../notes/2026-12-11-one-orientation-for-all-inert-primes-by-interpolating-in-two-different-wild-towers.md). In particular the last result fixes $k\in\mathbf Q^\times$ with its sign. Choose **once** a sufficiently large inert prime $q$ and an odd-layer character $\eta_0$ at $q$ with $R(\eta_0)\ne0$. This exists by (4)–(5) and Section 3 of the common orientation, since the whole series is nonzero.

Let $p$ be any sufficiently large prime, split or inert in $K$, and $h\ge1$. Take a good split auxiliary $s\ne p,q$, prime to $90$, with a chosen $\mathfrak s=(\pi)$ over $s$, such that
$$
 {\rm Fr}_{\mathfrak s}|A[p^h]=1,\qquad
 \delta=\delta_s\ne1,\qquad
                 \eta_0({\rm Fr}_{\mathfrak s})\ne1 .             \tag{1}
$$
Here Frobenius is arithmetic and $\psi_A=\omega\psi_C$ with $\omega({\rm Fr}_{\mathfrak s})=\delta\in\mu_3$. Write $\sigma$ for a generator of the order-$(s-1)$ local ring class group and its image in the full $p$-part $G_s$. Write $[x]_s$ for the image in $G_s$ of the idele with a unit lifting $x$ at $\mathfrak s$ and one elsewhere, under the Artin map taking an unramified uniformizer to arithmetic Frobenius. Put $[x]_s=\sigma^{\ell_s(x)}$. Read $\ell_s(x)$ modulo $p^h$, which divides $s-1$ by (1). Let $\Delta_{s,h}$ be the singular-first Tate determinant for the same $\mathfrak s,\sigma$ and $P_1=(-6,3),P_2=(6,21)$ of the adelic coefficient.

On $E_1:y^2=x^3+1$, with periods $\Omega\mathcal O$ and $H=\operatorname{area}(\Omega\mathcal O)/\pi_{\mathbf R}$, use the original degree-$360$ sections
$$
               S_A(z)=-27s_{225}(2z)/64,\qquad
               S_C(z)=G_{25}(2\lambda z),\qquad S_C(0)=1 .
$$
Choose $v=(\bar\pi/\pi)a\Omega$ with $a\in\mathcal O$ prime to $\mathfrak s$. For $D=A,C$ take
$$
     f_D(x)=e^{-360|xv|^2/(2H)}S_D(xv),\qquad x\in\mathbf F_s .
$$
These are algebraic, independent of integer lifts, and integral at all the indicated $p$. The result is
$$
      \boxed{\displaystyle
              \sum_{x\in\mathbf F_s^\times}\ell_s(x)f_A(x)
                          \equiv \frac{c(p)}{k}\,\Delta_{s,h}
                                                        \pmod{p^h}.} \tag{2}
$$
This holds at every coefficient place above $p$, using the indicated embedding on the old data. It is independent of the choice of $a$. The auxiliary character $\eta_0$ is absent from the sum. We can include $\Delta_{s,1}\ne0$ in (1) for a positive-density set at every $p,h$. Thus this single elliptic theta sum gives the full truncated valuation $\min(h,v_p c(p))$ on that set. In particular it recovers all depths of the order, including the infinite case, of the usual $p$-primary group in the adelic coefficient theorem.

## 1. The split character vector and the two axes

We give the local calculation to keep track of the unramified factor which is needed to determine the sign. For now allow a further character $\eta$ on an odd layer at $q$, or the trivial character. Write $\rho=\eta({\rm Fr}_{\mathfrak s})$. Use the convention of the common orientation in which the underlying unitary character for the Yang calculation is $\bar\psi_D\eta^{-1}$ divided by the square root of norm. In the notation of [Yang, Corollary 2.10, Proposition 2.11 and (2.17)](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf), write $\beta$ for the split component of the splitting character and $\nu$ for the torus character at $s$, before inserting a ramified character there. Identify the split torus by $g\mapsto(g,g^{-1})$, listing $\mathfrak s$ first. Then on this split factor
$$
 \omega_\beta(g)\phi(y)=\beta(g)|g|^{1/2}\phi(gy),\qquad
             \sqrt{s}\,(\beta\nu)(s)^{-1}
                         =\psi_D(\mathfrak s)\rho=:b_D .         \tag{3}
$$
Indeed $(g,1)/(1,g)=(g,g^{-1})$, and the local product in the first Hecke character at the uniformizer has absolute value one. In this polarization the integral vacuum is $\phi_0=\mathbf1_{\mathbf Z_s}$; changing from the original scalar-five polarization is an integral symplectic change, since all its denominators are units at $s$. The line fixed by the integral Weyl lattice is the vacuum line in either model. Use the same normalization in both rows.

Put $\phi_x(y)=\phi_0(y+x/s)$. The Weyl labels for translations are on the line of torus weight $g^{-1}$, by conjugating the operators in (3), so in the original quadratic space this is the second split factor. The unit change of coordinate on this line merely rescales $x$ by a common unit. Let $f_D^\eta(x)$ be the global theta evaluation at one with this vector, retaining the primitive vector at $q$ of the common orientation if present. Normalize by the original old row scalars and suppress common factors in exactly the same way for every $x$, including $0$. Thus $f_D^\eta(0)$ is the original $\eta$ reading.

We verify the physical interpretation. The rational Weyl change in (6) of [the primitive angular calculation](../notes/2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md) sends a Weyl lift $w$ to $-\bar w\Omega/(4\lambda)$. To match a translation on the second line, impose divisibility by $\mathfrak s$ on the first component and the required congruence modulo $\bar{\mathfrak s}$ on the second, of valuation $-1$. Thus $w$ can be taken of the form $(\pi/\bar\pi)b$, with $b$ divisible by the fixed old factors including $4\lambda$, by the Chinese remainder theorem. The stated precision preserves the Weyl phase, since the alternating product with the difference is integral. The resulting displacement has the form $v$ above with a nonzero label. Multiplication of the label by $x$ gives the shift $xv$. For $\eta=1$ we therefore obtain $f_D(x)$ up to a common rescaling of the labels. Equivalently these are the ordinary sigma values at $[x]v\in E_1[\mathfrak s]$ of [the opposite-ray calculation, (3)–(5)](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). In that proof the degree can be any even degree prime to $s$; the norm $|v|^2/|\Omega|^2$ is integral here, so the phase in (3) there is one. Its division-function and integral-model proof gives algebraicity and the stated integrality. In particular the values depend only on the point.

For $\eta\ne1$ take independent rational lifts with the extra opposite divisibilities at $s$ and $q$ as in Section 2 of the common orientation. Then the two displacement factors have integral alternating product. Each combined value is the corresponding reduced theta value at the sum of the displacements, with the actual $q$-weights. These values too are algebraic and integral outside fixed primes and $q,s$. To see integrality directly, for a displacement $u$ with $Nu$ a period, $N$ supported on $q,s$, apply the integer division identity for $1+N$. The unitary sigma at $u\ne0$ modulo periods raised to $(1+N)^2-1$ is the inverse division value times a root of unity. The integral cubical model norm argument of the opposite-ray calculation gives the norm of the corresponding section value, including removable poles. At zero use the normalized center. The weights at $q$ are roots of unity, with any scalar clearing at the fixed marked character absorbed in the fixed exclusions.

For a nontrivial character $\chi$ of $G_s$ write $\chi_s(x)=\chi([x]_s)$. Set
$$
        M_D^\eta(\chi)=\sum_{x\ne0}\chi_s(x) f_D^\eta(x),\qquad
        R_s(\eta,\chi)=M_A^\eta(\chi)/M_C^\eta(\chi)
$$
where defined. On units the local torus character for $\bar\psi_D(\eta\chi)^{-1}$ now includes $\chi_s^{-1}$. The vector $\sum_{x\ne0}\chi_s(x)\phi_x$ transforms by $\chi_s$ on units, since $x$ goes to $x/g$. It has squared norm $s-1$ and support $v_s(y)=-1$. Its matrix coefficient is zero off the unit shell because the supports become disjoint. Hence the raw toric matrix coefficient integral is exactly $s-1$ for units of mass one. The two ramified Hecke factors are one. This is also obtained by projecting the ramified vector of Yang's Corollary 2.13 and using (2.17). The local correction is common to both rows, independently of the value of the character on a uniformizer. The global theta integral is evaluation at one times the common volume with these eigenvectors. Indeed the norm-one torus over $K/\mathbf Q$ has representatives integral at every finite place, by class number one and the generators $\pi/\bar\pi$ at split places. All finite unit actions and the infinite action have the required inverse characters. The two additional characters are trivial on the old nonsplit tori as in the common orientation. At all other good split places retain the whole spherical Euler factor. Theorem 2.15 of Yang with the same fixed real scales as in (3) of the common orientation now gives
$$
             L(\psi_A\eta\chi,1)/L(\psi_C\eta\chi,1)
                                      =d\, |R_s(\eta,\chi)|^2 .  \tag{4}
$$
Here $d$ is exactly the constant of that equation.

## 2. Projection and conjugation in the split chart

The following two identities include the contribution of the uniformizer:
$$
 \sum_{x\ne0}f_D^\eta(x)=(b_D-1) f_D^\eta(0),\qquad
                 \overline{R_s(\eta,\chi)}
                            =\bar\delta\, R_s(\eta,\chi).         \tag{5}
$$
For the first identity use
$$
        \sum_x \phi_x=\mathbf1_{s^{-1}\mathbf Z_s}
                          =\sqrt s\,\beta(s)^{-1}\omega_\beta(s)\phi_0.
$$
In the global evaluation move the $s$-action by the rational norm-one element $\pi/\bar\pi$. Its inverse at all other places acts by the product of their $\nu_v(\pi/\bar\pi)$, since the test vectors there have the inverse eigencharacters. This product is $\nu(s)^{-1}$, and the residual unit at $s$ fixes the vacuum. The first assertion follows by subtracting $x=0$.

For the second, take the opposite Weyl labels $\phi_j^\vee(y)=\mathbf e_s(jy/s)\phi_0(y)$, with $\mathbf e_s$ a fixed additive character trivial exactly on $\mathbf Z_s$. Conjugating the original reduced translations sends the displacement label $w$ to $-\bar w$, interchanging the axes. The real old forms and the same reindexing of the $q$-orbit as in Section 1 of the common orientation show that the evaluations with $\phi_j^\vee$ are a common unit phase times $\overline{f_D^\eta(cj)}$ for a common $c\in\mathbf F_s^\times$. Here a Weyl translation on either single axis has zero quadratic correction in the split polarization. The integral change between polarizations intertwines the Weyl operators, and the lifts above keep the central phases. Thus the rescaling has no $j$-dependent multiplier. At $q$, explicitly, $-\bar w_q=t_* w_q$ with $t_*$ of norm one, and $t\mapsto t_*t^{-1}$ gives the same constant phase on both primitive sums.

Apply (3) at $s$ to $\phi_j^\vee$. After multiplying by $\sqrt s/\beta(s)$ the vector becomes $\mathbf e_s(jy)\mathbf1_{s^{-1}\mathbf Z_s}(y)$, whose value on the support of $\phi_x$ is $\mathbf e_s(-jx/s)$. Moving the rational element as before leaves an additional common unit rescaling of $j$ on the opposite axis. Thus
$$
             \sum_x\mathbf e_s(-jx/s)\,f_D^\eta(x)
                    = b_D\,c_0\,\overline{f_D^\eta(c_1j)}
$$
with $c_0,c_1$ independent of $D,j$. Multiply by $\chi_s(j)^{-1}$ and sum over $j\ne0$. The common nonzero Gauss sum on the left multiplies $M_D^\eta(\chi)$, and the right gives a common scalar times $b_D\overline{M_D^\eta(\chi)}$. Dividing the two identities gives (5), as $b_A/b_C=\delta$. In particular $\delta R_s(\eta,\chi)$ is real.

## 3. Keeping the point and theta readings on the same branch

Put $a_0=2\lambda\bar\xi$ as in the common orientation. For each nontrivial $\chi$ we prove
$$
                   \Theta_s(\chi)
                        =a_0 k\,\delta\, R_s(1,\chi).             \tag{6}
$$
We include the proof of the sign, because individual unsigned character equalities do not by themselves give a first coefficient at depth $h$.

Take the two actual $B$ systems on $L_sL_{q,n}$ for an odd $n$, with a downward line at $s$ and the cyclic path of length $n+1$ at $q$. Sum over the prime-to-$p$ part of the local order-$(s-1)$ group, the order-$(q+1)$ tame at $q$, and the full old group with its factor $1/6$. At a character $\eta\chi$ write $U,U'$ for the corresponding character point sums, with inverse character coefficients on Artin translates as in [the mixed line](../notes/2026-12-11-the-single-companion-line-on-mixed-wild-layers-and-its-interpolation-in-each-prime.md). When $U'\ne0$, its argument gives $U=\theta(\eta\chi)U'$,
$$
 \overline{\theta(\eta\chi)/a_0}=\theta(\eta\chi)/a_0,\qquad
 |\theta(\eta\chi)|^2=D_0\, L(\psi_A\eta\chi,1)/L(\psi_C\eta\chi,1),
 \qquad L(\psi_C\eta\chi,1)\ne0 .                                  \tag{7}
$$
We detail the application with this extra split letter. One may project to the smallest subfield on which $\chi$ is faithful by taking the kernel norm. Its degree is an odd $p$-power. For (1) of the mixed line, take the independent detecting prime $\ell$ equal to $-1$ modulo six times the product of this degree and $q^n$. The same semilinearity and independent Kummer prescription apply to these finite abelian fields, with conjugation acting by inversion. The old $p$-letter at $s$ is fixed during the two new inert descents. Its isogeny degree is $s\equiv1\bmod3$ and the $q$-isogeny likewise has degree one modulo three since $n+1$ is even. Thus the old component identities, including the identically zero other $A$ projection, are unchanged. All additional norm and reduction calculations at the detecting inert primes commute with the fixed kernels prime to them. This proves the rank-one and complementary-zero assertions exactly by Sections 1–2 of the mixed line. For the phase, the direction of $1$ in the split lattice is nonhorizontal and conjugation-stable, so Section 3 applies, and a change of direction is a common translate. For the height ratio, the extra integral at $s$ is $s/(s-1)^2$ for both rows by (7) of the split point quotient; the extra character at $q$ is unramified at $s$ and the integral only uses the nontrivial character on the units. The split character is trivial on the nonsplit torus at $q$. The local signs and the common derivative factor are therefore exactly those of the two cited calculations. This verifies (7).

At a character with $U'\ne0$, equations (4), (5), (7) and $D_0d=|a_0|^2 k^2$ give the squared equality
$$
    \big(\theta(\eta\chi) M_C^\eta(\chi)\big)^2
                     =\big(a_0 k\,\delta M_A^\eta(\chi)\big)^2 . \tag{8}
$$
For fixed $\chi$, a single choice of sign works on the $q$-tower, including its augmentation and every odd layer with $U'\ne0$. Here are the interpolation details. The initial exchanged point at $\chi$ is nonzero by freeness in the split point quotient. The proof of Section 4 of the mixed line works with $L_s$ fixed, since $L_s$ is unramified at $q$ and of order prime to $q$. It gives bounded series $a_\tau,a'_\tau$ for the point ratio, with $a'_\tau(0)\ne0$ for some $\tau$, by the same residual scalar on the tower kernel and the same initial trace factor $-(q+1)$. For the theta ratio use Section 2 of the common orientation with the fixed displacements $xv$, weights $\chi_s(x)$, and pullback $[s]^*\mathscr L$. Their extra period multipliers disappear after this pullback. On the formal $q$-disk undo $[s]$ by its formal inverse. The $xv$ lifts may be chosen divisible at $q$ to the auxiliary depth needed in each evaluation, and the $q$-lifts divisible at $s$; the Weyl phases of the product are then one. To check invariance of the pulled-back sections under this choice, changing the lift with the split label fixed at the stated precision changes $xv$ by a period divisible by $s$, and the symmetric multiplier and all pairings at that precision are trivial. This gives two bounded series $E,D$ representing the ratio $M_A^\eta/M_C^\eta$ at $\chi$ with the common nonzero eigenfunctional removed, including at the origin. The denominator is nonzero wherever the actual denominator point is nonzero by (7) and Yang's formula, with the single split case at the origin given by (3) of the split point quotient.

Consequently (8) for all sufficiently high odd layers gives $(a_\tau D)^2=(a_0 k\,\delta a'_\tau E)^2$ as series by Weierstrass preparation. The domain property gives one sign. The same sign holds at each nonzero denominator point by evaluating with another $\tau'$ there and using $a_{\tau'}a'_\tau=a'_{\tau'}a_\tau$ as in the mixed line. If the numerator series is zero, there is no sign choice to make. We next rule this out and determine the sign.

## 4. One fixed characteristic-zero test removes every independent sign

Now take $\eta=\eta_0$, with $\rho\ne1$ by (1). Work at any coefficient place above $p$, writing $\equiv$ temporarily for equality in the residue field. The fixed $q$-point sums at $\eta_0$ are nonzero by the choice of the character, the common orientation and the wild quotient. They are primitive at all sufficiently large $p$, by a nonzero coordinate in their fixed finitely generated point group, with its fixed character coefficients. They remain primitive in the mixed extension. Indeed restriction on Kummer classes is injective because $B[p]$ has no invariants over the ring class field by the torsion argument of the original point systems. The fixed scalar denominators can all be excluded at once. The two original theta readings at $\eta_0$ are likewise units after fixed exclusions.

Since $\chi_s(x)\equiv1$, the two mixed point sums reduce to the $s$-norms on the $\eta_0$-points. From (2) and its separate norm relations in the split point quotient, the two multipliers are
$$
    a_s(C)-\delta\rho-\bar\delta\rho^{-1}
                   \equiv-\delta(\rho-1)(\rho-\delta)/\rho,\qquad
    a_s(A)-\bar\delta\rho-\delta\rho^{-1}
                   \equiv-\bar\delta(\rho-\delta)^2/\rho .
$$
Here $a_s(C)\equiv-1,\ a_s(A)\equiv2$ by (1). Both multipliers are units, since $\rho$ has nontrivial $q$-power order and $p\ne q,3$. Thus $U,U'$ are nonzero and primitive at this place. Comparing one unit coordinate of the point equality proves
$$
            \theta(\eta_0\chi)/\theta(\eta_0)
                     \equiv\bar\delta\,(\rho-1)/(\rho-\delta).
$$
On the theta side (5) and $\psi_A(\mathfrak s)\equiv1,\ \psi_C(\mathfrak s)\equiv\bar\delta$ give nonzero readings and
$$
                 R_s(\eta_0,\chi)/R(\eta_0)
                         \equiv\delta\,(\rho-1)/(\rho-\delta).
$$
The old equality is $\theta(\eta_0)=a_0 k R(\eta_0)$. Hence it is the **positive** sign in (8) with the displayed $\delta$ multiplier that holds at $\eta_0$, because $p$ is odd. The continuation just proved gives (6). This common sign works for every order of $\chi$ in the full $p$-part.

## 5. Integral first coefficient

In the group ring on $G_s$ put $M_D=\sum_{x\ne0} f_D(x)[x]_s$. The relation
$$
                        \Theta_s M_C=a_0 k\delta\, M_A
$$
holds at every nontrivial character by (6). It holds also at augmentation because $\Theta_s(1)=0$ there and $\sum_{x\ne0} f_A(x)=0$ by (5). Thus it holds as a group ring identity over a number field, and integrally at $p$ by the split quotient and Section 1. At the trivial character $M_C(1)=\psi_C(\mathfrak s)-1\equiv\bar\delta-1\bmod p^h$. In particular $M_C$ is a unit in the completed ring at $p$. All rescalings of $x$ by a common unit give the same ratio, and do not affect the first coefficient of $M_A$ as its augmentation vanishes.

Modulo $p^h$ and $(\sigma-1)^2$ the coefficient of $\sigma-1$ in $\Theta_s$ is
$$
            -2 d_s\bar\xi\,c(p)\Delta_{s,h},\qquad
                      d_s=(\bar\delta-\delta)/\lambda ,
$$
by Section 4 of the adelic coefficient. Taking the first coefficient in the group ring identity and using $a_0=2\lambda\bar\xi$ gives (2), since
$$
                   \frac{d_s(1-\bar\delta)}{\lambda\delta}
                         =d_s^2=1.
$$
If all of Yang's Hecke labels are conjugated at the outset, the equivalent calculation uses $\chi_s^{-1}$ in the sum, $b_D=\bar\psi_D(\mathfrak s)\rho^{-1}$, and $\bar\delta$ in (6). In that convention the first coefficient of the group ring sum is the negative of the logarithm in (2), and $\frac{d_s(1-\delta)}{\lambda\bar\delta}=-1$. The stated oriented logarithm is unchanged.

Finally the fixed $q$-layer is totally ramified at $q$ over $K$. This follows directly from its local unit quotient in the ring class construction. The fields prescribing the split test and a nonzero residual determinant in [the exact split coefficient](../notes/2026-12-11-the-exact-usual-primary-in-the-first-split-coefficient-of-the-actual-companion-quotient.md) are unramified at $q$, since $q$ is good and prime to $6p$ and the Kummer covers of the rational points are étale there. Hence the added condition on $\eta_0$ can be imposed independently by Chebotarev. This gives the stated positive density, without assuming that the logarithm in (2) is nonzero at any particular $p$.
