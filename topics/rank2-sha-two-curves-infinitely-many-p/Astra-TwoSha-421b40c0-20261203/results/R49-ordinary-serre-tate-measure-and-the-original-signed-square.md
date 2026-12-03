# R49. Ordinary Serre–Tate measure of the signed theta section and the exact square of its unit Mellin transform

**已证明（中间结论）。** Let $(d,b,\ell)=(137,1,137)$ or $(219,3,73)$. At every sufficiently large Gaussian split prime $p$, the integral one-variable ratio $A_{d,p}$ of [#17 R9](../../Astra-ShaPair-4ec5e805-20261203/results/R9-ordinary-integral-katz-ratios-and-cross-weight-central-squares.md) has an explicit signed square root on its entire formal weight disk. The root is obtained by applying a unit Mellin transform to the original marked weight-one theta section of [R23](R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md). In particular usual infinity at $p$ forces an exact logarithmic integral of this same section to vanish.

## Ordinary deformation and the two measures

Use the fixed raw Weierstrass chart $y^2=x^3+A x+t$ and $X=tU/B$ of R23, with $A=-b^2$. Write $F_\theta,F_b$ for the marked algebraic theta and reference scalars in the one differential $dx/(2y)$. Fix an ordinary embedding, a basis of the physical Tate module of the reduction, and a basis of its dual. The resulting Serre–Tate coordinate $q=1+s$ has $q=1$ at the canonical CM lift. It gives an integral change of parameter $t=t(s)$ with $t(0)=0$ and $C=t'(0)\in W^\times$, where $W=W(\overline{\mathbf F}_p)$, enlarged for the fixed integral data if necessary. This is the isomorphism and homomorphism-lifting formula of [Katz, *Serre–Tate local moduli*, Theorem 2.1(2),(4)](https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf). The tame marking lifts uniquely. The chosen CM lift is the canonical one since its split integral endomorphism idempotents split the connected–étale extension.

For a prime-to-$p$ Gaussian endomorphism $[\beta]$ fixing the tame mark and having infinite-order ratio $\gamma=\beta/\bar\beta$, the ordinary deformation map is $q\mapsto q^\gamma$. In fact the map on the physical Tate module is the étale component $\bar\beta$, while the dual acts there through $\beta$, giving $q_{\rm tgt}^{\bar\beta}=q_{\rm src}^{\beta}$ in Katz's formula. Here $\beta$ denotes the embedding giving the differential multiplier. The [mother marked-frame calculation](../../../rank2-sha-infinitely-many-p/results/R1082-the-first-two-resonances-of-the-actual-isogeny-row-are-two-central-cm-jets-of-linear-weight.md) gives $X(A_\beta)=\gamma X$. In the formal characteristic-zero coordinate $\log q$, a series with this eigenvalue has only its linear term. Since $X'(0)=1$ in $t$, this proves
$$
                      X(t(s))= C\log(1+s).                       \tag{1}
$$

At a split prime $B={}_2F_1(1/12,5/12;1/2;z)$, $z=-27t^2/(4A^3)$, is integral in $W[[t]]$ and is a unit. For each $P=p^h$, $P\equiv1,5\bmod12$. In the progressions $12k+1,12k+5$ the first zero indices modulo $P$ are $(aP-j)/12$ for $j=1,5$ and $a=1,5$ in some order. Both are at most $(P-1)/2$, the first zero index of $2k+1$. The factorial denominator first hits at $k=P-1$. Over each complete period the numerator and denominator counts balance. On every prefix the numerator count dominates (including the final factorial hit). Sum this count over all $h$. The remaining powers of $2,3,A$ are $p$-units. The assertion for the inverse follows from $B(0)=1$.

Consequently for $F=F_\theta,F_b$ the formal series
$$
      G_F(q)=B(t(q-1))F(t(q-1))=\int_{\mathbf Z_p}q^x\,d\mu_F(x)
                                                                 \tag{2}
$$
defines an integral bounded measure by its Mahler coefficients. Explicitly, give the basis function $\binom{x}{n}$ the value $[s^n]G_F(1+s)$ and extend continuously on the Mahler basis. This uses no distribution of unverified order. Putting $D=q\,d/dq$ and using (1) and R23's definition of $\kappa_{F,m}$ gives
$$
       d_{F,m}:=(D^mG_F)(1)=\int_{\mathbf Z_p}x^m\,d\mu_F
                         =m!C^m\kappa_{F,m}.                    \tag{3}
$$
For $L(x)=\log_p(x)/\log_p(1+p)\in\mathbf Z_p$ on $\mathbf Z_p^\times$ define the integral series
$$
                  K_F(T)=\int_{\mathbf Z_p^\times}
                            (1+T)^{L(x)}\,d\mu_F(x)\in W[[T]].   \tag{4}
$$
It uses the trivial tame branch on the units. In particular $K_F((1+p)^m-1)=\int_{\mathbf Z_p^\times}x^m\,d\mu_F$ for $p-1\mid m$. The difference from $d_{F,m}$ at positive such $m$ has valuation at least $m$.

## The reference is an integral unit

Write $\mathcal L_b(T)$ for the twisted and projected Katz series called $F_b(T)$ in #17 R9, to distinguish it from the raw marked section. Use $\pi\bar\pi=p$ in that result's orientation and put $E_{a,m}=1-\chi_a(p)\pi^m/\bar\pi^{m+1}$ for $a=b,d$. It proves $\mathcal L_b(T),E_{b,0}\in W[[T]]^\times$ (view the second as a constant) and gives the exact ratio of its critical values. Let $\Omega=k(0)$ and let $\Omega_\infty,\Omega_p$ be the common Katz periods of #17 R9. For $m\ge0$ with $p-1\mid m$, use the R23 reference formula $A_m(F_b)/A_0(F_b)=(f_b/\bar f_b)^m L_b(m)/L_b(0)$, the mother value $Z'(0)=-3\pi_{\mathbf R}/(4A^2\Omega^2)$, and $|D_I|=4$ in #17 R9(1). Their ratio gives
$$
 d_{b,m}=a_0
 \left[-\frac{3C}{4A^2}\frac{f_b}{\bar f_b}
           \left(\frac{\Omega_\infty}{\Omega}\right)^2
                     \Omega_p^{-2}\right]^m
 \frac{\mathcal L_b((1+p)^m-1)}{\mathcal L_b(0)}
 \left(\frac{E_{b,0}}{E_{b,m}}\right)^2 .                     \tag{5}
$$
Here $a_0=F_b(0)$ is a unit. The complex period ratio belongs to a fixed number field and is interpreted through the chosen embedding, since both periods are oriented algebraic-differential CM periods for algebraically isogenous Gaussian curves; this is exactly the common-period convention stated in #17 R9. Outside a fixed finite set this ratio and its inverse are units, as is the Igusa comparison $\Omega_p$. In particular all $d_{b,m}$ above are units. For positive $m$ with $p-1\mid m$, (4) differs from this unit by an element of $p^m W$. Taking $m=(p-1)p^\nu$ to zero gives $K_b(0)\in W^\times$ and $K_b(T)\in W[[T]]^\times$.

## Signed square on the full disk

Write $u=\bar\psi_b(\mathfrak l)$, $u\bar u=\ell$, and let $c$ be the single signed calibration of R23(2). In the chosen split Gaussian embedding $\bar u$ is a unit of $\mathbf Z_p$. Put $\lambda_u=\log_p\bar u/\log_p(1+p)$. Then the exact identity of formal power series is
$$
 \boxed{\quad A_{d,p}(T)=c^2(1+T)^{2\lambda_u}
                  \left(\frac{K_\theta(T)}{K_b(T)}\right)^2 .\quad}  \tag{6}
$$
For any fixed nonnegative multiple $m$ of $p-1$ set $m_\nu=m+(p-1)p^\nu$. At these positive weights #17 R9(3) and R23(2) give
$$
 A_{d,p}((1+p)^{m_\nu}-1)=c^2\bar u^{2m_\nu}
              (d_{\theta,m_\nu}/d_{b,m_\nu})^2
              (E_{d,m_\nu}/E_{b,m_\nu})^2 .
$$
The factorial and $C^{m_\nu}$ canceled simultaneously. The last Euler ratio tends to one since $m_\nu\to+\infty$ in the usual real ordering. The full moments converge to the unit moments (4) at $(1+p)^m-1$, by (3)–(4) and $m_\nu\to m$ in $\mathbf Z_p$. Also $\bar u^{m_\nu}\to\langle\bar u\rangle^m$. This proves (6) at those points. The one-variable identity theorem, or coefficient induction at their accumulation point zero, gives (6) on the entire formal disk. No Euler factors were discarded at an individual finite weight.

The square root $c(1+T)^{\lambda_u}K_\theta/K_b$ belongs to $W[[T]]$ outside the finite calibration exceptions. In fact it has coefficients in $\mathbf Z_p$: at each $T_m$ with positive $p-1\mid m$, #17 R9(3) gives a square of a rational $p$-adic number and hence both square roots are in $\mathbf Q_p$. Coefficient induction on $T_{(p-1)p^\nu}\to0$, using closedness of $\mathbf Q_p$ in the completed coefficient field, descends the coefficients. The common sign is the chosen one in $c$.

By #17 R9, the original $A_{d,p}$ has order at least two at zero and usual infinity implies order at least four. Hence $K_\theta(0)=0$, and
$$
 K_\theta'(0)=\frac1{\log_p(1+p)}
                \int_{\mathbf Z_p^\times}\log_p(x)\,d\mu_\theta(x).
 \tag{7}
$$
Its nonvanishing gives finiteness for the original usual group at $p$. Equivalently the order of the particular signed integral in (4) is exactly half that of the Katz ratio. This identifies the ordinary test with the original CM deformation and finite section, without asserting its horizontal nonvanishing.
