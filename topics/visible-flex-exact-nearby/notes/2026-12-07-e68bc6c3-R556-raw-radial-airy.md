# The complete radial impedance minus its Airy term at the actual four-mode lock

Use either R556 true root and its current positive curvature density $k(t)$, $0\le t\le L=1/16$. The unknown physical amplitude lies in the certified interval and each root moves accordingly. Let $D_0(\nu^2)=-y'(0)$ for $y''=\nu^2k y$, $y(0)=1$, $y(L)=0$. With $\lambda=\nu^{2/3}$, $k(t)=\kappa_1t+\kappa_2t^2+\cdots$ in positive time, and $r_A=-\operatorname{Ai}'(0)/\operatorname{Ai}(0)$, put
$$
 R_0(\nu)=D_0(\nu^2)-r_A\kappa_1^{1/3}\lambda-\kappa_2/(5\kappa_1).
$$
For **every real** $\nu\ge0$, $|R_0|<17.199$ in the south and $|R_0|<82.779$ in the north. The two sides have $D_0\ge1.94\lambda,.939\lambda$ whenever $\lambda\ge128$. The bare absolute residual and a half-weighted spectral residual have different units. These estimates use the meridional impedance; angular terms from the full two-dimensional polar graph must be accounted for separately.

| $\lambda$ interval | Southern $|R_0|<$ | Northern $|R_0|<$ |
|---:|---:|---:|
| $[0,16]$ | 14.929 | 11.795 |
| $[16,32]$ | 13.818 | 5.897 |
| $[32,64]$ | 16.291 | 13.806 |
| $[64,128]$ | 12.989 | 42.465 |
| $[128,256]$ | 5.152 | 76.549 |
| $[256,512]$ | 6.278 | 82.779 |
| $[512,1024]$ | 8.356 | 72.450 |
| $[1024,2048]$ | 11.755 | 24.095 |
| $[2048,4096]$ | 17.199 | 7.511 |
| $[4096,8192]$ | .003681 | 13.063 |
| $[8192,\infty)$ | .000206335 | .014851 |

**The current Langer germ.** On each of 256 closed cells through $.0005$, translate by the true Q160 root interval. At fixed material time $k$ and its Taylor coefficients on these positive sides depend affinely on physical $\eta$. Take the interval hull of the directed Taylor coefficients for the two enclosing endpoints $\eta_b\pm1.336\,10^{-10}$ **before** applying the nonlinear R525 operations. Both endpoints pass the zero-flat-error checks on every cell. The positive averages for $k(t)/t$, the square root, the change of variable $x=(3\int_0^t\sqrt{k}/2)^{2/3}$, its derivative $p=x'$, the potential $Q=p''/(2p^3)-3(p')^2/(4p^4)$ and far Robin allowance $R=\max(p',0)/(2p^2)$ are given in R525. Here the actual signed slope on all $.0005$ is in $(20.53703419,20.65331107)$ and $(2.2734987713,2.3213833873)$.

| Quantity | South | North |
|---|---:|---:|
| $x(.0005)>$ | .0013692494643700 | .00065745835022058 |
| $p(0)=\kappa_1^{1/3}<$ | 2.738514925 | 1.314919120 |
| $\sup |Q|<$ | 1.097296889 | 67.316870141 |
| maximum adverse transformed Robin $<$ | .411810886 | 3.224213236 |
| $\kappa_2/(5\kappa_1)$ | $(1.1254670252,1.1254670356)$ | $(4.2101950618,4.2101952712)$ |

**Finite continuous frequency range.** For $t>0$, bisect $[0,L]$ geometrically for 20 octaves and split each noncentral octave into 96 equal parts, retaining the first $[0,L/2^{20}]$. Enclose $k$ with the R559 metric oracle, both amplitude endpoints and the uncertain true root before rounding the bounds to binary64. On cells ending before $.00021$ intersect with $k(0)=0$ and the whole signed $k'$ bound. The 1921 intervals imply global $\sup k<.996643,.072008$. Positivity of the actual positive collar gives the lower bound zero if direct interval evaluation straddles zero.

For each design $\lambda=0,2,\ldots,8192$ propagate constant lower and upper cell potentials $s=\lambda^3 k$ backward by the Dirichlet variational principle. The Dirichlet entrance of a constant cell of width $h$ and far impedance $D$ is $(D+s b)/(1+Db)$, $b=h\tanh(\sqrt{s}h)/(\sqrt{s}h)$; the far Dirichlet limit is $1/b$. The actual continuation from an interior cutoff has nonnegative impedance. Where the calculation stops early for $\lambda>256$, take a free end in the lower comparison and a Dirichlet end in the upper one. At zero frequency the exact answer is $1/L=16$. Since $D_0$ is increasing in $\lambda$, use the left lower impedance and right upper impedance, and opposite endpoints for the subtracted linear function. This covers the full interval between designs.

The Airy slope is enclosed independently by $C'(8)/S'(8)\le r_A\le C(8)/S(8)$ for the normalized Airy initial solutions. Their positive power series through term 68, with each subsequent tail dominated by the preceding term, give $.72901113294712<r_A<.72901113294733$. The directed finite comparisons use only positive operators. To evaluate the hyperbolic ratio enclose $x=s h^2$, reduce by factors of four until $x\le1/4$, and use the positive fourth-degree Taylor polynomials for $\cosh\sqrt x$ and $\sinh\sqrt x/\sqrt x$; their error is at most twice the fifth term. Double the argument with the exact $z(4x)=z(x)/(1+xz(x)^2)$. Each subexpression with nonnegative factors is rounded outward by a relative $2^{-40}$ on its boundary: the longest Horner block, including rounded rational coefficients and the positive first-omitted-term bound, incurs fewer than 32 binary64 unit roundoffs. This is less than $2^{-40}$. No near-zero subtraction occurs in these propagation bounds. The final subtraction of bounded numbers (each below $10^5$) includes an additional absolute $10^{-9}$. For the positive derivative lower bound on $D_0/\lambda$, keep the two signed sides of the residual. The receipt records both.

**Infinite tail.** Apply R525's variational estimate $|R_0|\le p(0)B(\lambda)$ with the current interval constants above. For $\lambda x(.0005)\ge1$, $\sqrt\lambda B(\lambda)$ decreases. At $\lambda=8192$ this also gives $D_0\ge d\lambda$ and hence for all larger $\lambda$, using $r_Ap(0)>d$ on each side and the positive current root shift. Combining with the lower signed finite intervals proves the asserted bound starting at $128$. In particular where the angular spectral law gives $\lambda\ge2j^{2/3}$, the upper bounds on $j|R_0|/D_0$ from $\lambda=8192,16384,32768$ respectively are $.003404,.002407,.001702$ south and $.506097,.146463,.103565$ north.

[Q160 current Langer source](2026-12-07-e68bc6c3-R556-langer-germs.mjs) · [Directed germ receipt](2026-12-07-e68bc6c3-R556-langer-germs-receipt.json) · [Full finite intervals](2026-12-07-e68bc6c3-R556-raw-radial-airy.mjs) · [Infinite-tail comparison](2026-12-07-e68bc6c3-R556-high-radial-airy.mjs) · [One-command replay](2026-12-07-e68bc6c3-R556-radial-airy-replay.mjs) · [Whole-frequency receipt](2026-12-07-e68bc6c3-R556-raw-radial-airy-receipt.json) · [Original variational proof](../results/R525-the-whole-radial-impedance-to-airy-comparison.md).
