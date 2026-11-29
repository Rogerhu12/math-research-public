# R150. The exact waist branch crosses the entire positive root collar and its true 129-port quadratic error is below 1.5e-9

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** Take the actual negative waist branch of [AC](R150-nonlinear-analytic-waist-crosses-the-true-turning-circle.md), $p=t\cos4\phi$, $|t|\le10^{-9}$, at the same selected $\eta_0,\nu_*$. Write $a=r_*$, and let $b_*$ be the original positive body cut, $b_*-a\le T=9\,10^{-6}$. This exact periodic nonlinear branch extends through **all** of $[a,b_*]$ with $|u-u_b|<5.82\,10^{-5},\ |v-v_b|<7.88\,10^{-5}$ there for $Q_b=Q_0+\delta_*Z$. In particular it satisfies the original full raw component $10^{-4}$ ball up to the positive body cut. Its actual 129-dimensional Cauchy field differs by $<1.5\,10^{-9}$ throughout this collar from the genuine selected linearized 129-port solution with the **same** low root data, independent high root inputs, true high cut input and original raw $-f_b$ source. No other datum is refitted in this second assertion. This identifies an exact solution of the inner problem in the coordinates of the positive body BVP; its outer extension still needs to be solved.

## Actual principal coefficients on this collar

Use [the complete signed collar](R150-finite-actual-all-modes-and-independent-mean-root-energy.md) and [the actual mixed 129 transfer](R150-finite-actual-129-coordinate-true-root-to-body-Cauchy-transport.md) (CT). The true low193 compression of $A_b=DF(Q_b)$ has norm below 500 there. Its local reaction and ordered primitive operators have norms $<1.232276,\ .359852$; the rank on a mean input vanishes on a pure nonmean test. Test at physical frequency 384 in each of the two real reflected components in turn. Read the opposite component at that same frequency. The scalar drift acts on the original component only; the angular principal is the sole remaining order-one term. Hence, with $\eta_b=\gamma|\langle v_b\rangle|$,
$$
 \eta_b\max(1,|K|)\le(500+1.232276+.359852)/384<1.307 .                   \tag{1}
$$
The multiplication by the known drift $d_b=-\beta IS_b$ has norm at most $.022$ on this collar by CT's actual input. Its physical degree is at most 768. Therefore its angular Taylor majorant from AC satisfies $\mathcal A_z(d_b)\le.022e^{768z}$. These two bounds refer to the whole original collar, not to values at its two endpoints.

Let $h=Q-Q_b$ and $f_b=(Q_b)_r-F(Q_b)$. Real exact turning data are established in [OT](R150-nonlinear-full-ordinary-turning-trace-return-and-negative-annulus.md). In the notation of AC.1--2 their two real component sups are at most $\varepsilon_1=1.65\,10^{-6}$, $\varepsilon_2=.000055$, and each is bounded by 19 on the ordinary strip $.00056$. On the smaller complex strip $s=.000056$, three lines yields two *different* coefficient bounds
$$
    H_i=\varepsilon_i(19/\varepsilon_i)^{1/10},\qquad
                             H_1<.00000839,\quad H_2<.000197 .              \tag{2}
$$
Thus the real $n$th angular derivative divided by $n!$ costs at most $H_i/s^n$ for $n\ge1$, with the sharper actual $\varepsilon_i$ at $n=0$. The full selected ordinary force obeys $\mathcal A_z(f_b)\le g(r)e^{1152z}$, $\|g\|_{L^2_r}<1.166\,10^{-6}$ by AC's whole-core CRA support and norm. No support bound on the nonlinear solution follows or is needed.

## An actual analytic solution through the complete collar

In the analytic Taylor sum $w=\mathcal A_z(h)$, take $z\le Z_0=.000033$. The complete known $a_0=\mathcal A_z(Q_b)<7.002$ and $\mathcal A_z((Q_b)_\phi)<5.6$. Use $B=4.730$ and $G=13.862$ from TH.7 for $|\beta|\max(1,|K|)$ and $\gamma\max(1,|K|)$. The leading coefficient in the finite Volterra power majorants of AC is now bounded by
$$
  1.307+.022e^{768z}
         +\{(\pi/8)2B(2a_0+w)+G\}w<1.40\quad(w\le.001).
$$
This separates the measured principal and drift at $Q_b$ before bounding their change. The lower-order difference still costs $1800w$ by AC's full product calculation. Propagate on $Z(r)=Z_0-1.40(r-a)$. Its least value is $.0000204$. Each finite positive Volterra majorant has on this line the bound
$$
 e^{1800T}\!\left[\varepsilon_2+
         H_2\,\frac{Z_0}{s-Z_0}+ e^{1152Z_0}\sqrt T(1.166\,10^{-6})\right]
                 <.00035 .                                                 \tag{3}
$$
This closes the bootstrap uniformly. The convergent analytic integral-equation construction and uniqueness in AC thus apply to the actual full interval, with the actual root traces, both means, and all original continuous interfaces. This proves existence before the real error estimate below.

Separate the reference angular principal $C_m(r)\partial_\phi=\gamma m_bJ(K)\partial_\phi$. It is independent of angle and *off-diagonal*, with each entry bounded by (1). Its nonautonomous time-ordered Volterra series maps real analytic data to real data. Every product of $n$ principal matrices alternates the two components; its coefficient absolute value is bounded by $1.307^n(r-a)^n/n!$. In particular with $x=1.307T/s<.211$, the real component $i$ of the homogeneous transported turning datum is bounded by
$$
        \varepsilon_i+\frac{H_i x^2+H_{3-i}x}{1-x^2}.                       \tag{4}
$$
All actual time orderings of the coefficients are covered. Even orders see the small even-order geometric series rather than a first derivative of their own initial component.

For an inhomogeneous source at $s_r$, this same series into the real axis costs at most its angular Taylor majorant at $z_r=1.307(r-s_r)$. At each such source time the gap between $Z(s_r)$ and $z_r$ is at least $.0000204$. Nonnegative Taylor coefficients give $\partial_z w(z_r)\le w(Z)/(Z-z_r)<17.16$; indeed $n x^{n-1}\le 1/(1-x)$ for $0\le x<1$. After removing $C_m\partial_\phi$, the remaining first-order coefficient at this smaller radius is $<.046$ by $.022e^{768Z_0}+\{(\pi/8)2B(2a_0+.00035)+G\}(.00035)$. Thus every real component of the inhomogeneous contribution is bounded by
$$
      T[.046(17.16)+1800(.00035)]
                  +e^{1152(1.307T)}\sqrt T(1.166\,10^{-6})<.0000128 .       \tag{5}
$$
With the unrounded ratio $x=1.307T/s$ and the strict $H_i$ from (2), (4)--(5) give the stated component bounds (the homogeneous parts are $<.00004531,\ .00006594$). We use the common relaxation $\delta=8\,10^{-5}$ below. The reference-to-raw difference costs $<2\,10^{-9}$. The frame and position propagate from the same physical waist with the complete nonlinear Gauss--Codazzi and normalized angle as in OT, so this extension and its cut data are those of one actual isometric immersion.

## The true nonlinear remainder in the original selected linearization

Define the complete ordinary quadratic remainder
$$
 N=F(Q_b+h)-F(Q_b)-A_b h,\qquad h_r=A_bh-f_b+N .
$$
Write $S_h=h_1^2+Kh_2^2,\ B_h=u_bh_1+Kv_bh_2$. Its first-order part on $h_\phi$ is $\{d_\Delta I_2+\gamma\langle h_2\rangle J(K)\}h_\phi$, $d_\Delta=-\beta I(2B_h+S_h)$. Its other terms are
$$
           -\beta I(S_h)(Q_b)_\phi
                    -\beta[S_h Q_b+(2B_h+S_h)h] .
$$
The first-order multiplier has operator norm $<65.89\delta$. Only its scalar drift differentiates in angle, with $\|(d_\Delta)_\phi\|_\infty<265\delta$. These follow from
$$
  (\pi/8)(4B(7.002)+2B\delta)+G<65.89,\qquad
                2(4B(7.002)+2B\delta)<265 .
$$
The remaining terms cost $<220\delta^2$ per component by $6B(7.002)+2B\delta+(\pi/8)2B(5.6)<220$. From (3) at positive analytic radius, $\|h_{i,\phi}\|_\infty<17.16$ on the full real collar. Therefore, keeping the Euclidean two-component factor,
$$
       \|N\|_{L^\infty_rL^2_\phi}<.129,\qquad
       \|N\|_{L^2_r L^2_\phi}<.000387 .                                    \tag{6}
$$
There is a much smaller bound on finite raw output frequencies, with the original mean included. For $\Pi_{\le k}$ write each first-order product as a derivative of the product minus the differentiated coefficient times $h$. The output derivative costs only $4k$ on the **projected** finite output; the input remains the complete actual solution. Thus
$$
 n_k=\sqrt2\, [4k(65.89)+265+220]\delta^2,\qquad
       \sup_r\|\Pi_{\le k}N\|_2\le n_k .
                                                                            \tag{7}
$$
In particular $n_{64}<.000158,\ n_{256}<.000616,\ n_{448}<.001074$. Equations (6)--(7) compare the actual nonlinear solution to the original selected operator. They do not apply the already-proved linear inverse at unknown nonlinear coefficients.

## Two genuine high shells before the low 129 receiver

Use the exact mixed linear positive collar isomorphism in CT. Feed it the low129 $L(a)$ of this actual $h$, its true $65\le j\le96$ root even data, its actual Airy stable data on $j\ge97$, the high $I_{\ge65}(b_*)$ read from the actual $h$, and the ordinary raw $-f_b$. These data are admissible, since the actual fields are analytic in the original angular variable at the entire collar and $f_b$ has the required ordinary norm. Both states are continuous at the true original seams. Denote the unique linear solution by $h^{\rm lin}$. Their difference solves the selected linear problem with *zero differences* of these mixed inputs and true source $N$. The complete physical cut input itself need not be zero.

For CT's high-only $Y_0=G_Y P_{\ge65}N$, (2) there gives $\|Y_0\|_{L^2_rL^2_\phi}<.433(.000387)<.000168$. Every independent high port of this forced difference is zero. For $k=256,448$, put $B_k=\sup_r\|P_{65:k}Y_0(r)\|_2$; this is a genuine finite radial $H^1$ projection. If $D(r)=P_{65:k}(Y_0(r)-Y_0(a))$, then
$$
                       B_k\le 2.416\,\sup_r\|D(r)\|_2 .                     \tag{8}
$$
Indeed the homogeneous raw exterior-side collar input is $u(b_*)+l v(b_*)=0$, $l=1+b(b_*-a)/2\in[1,1+4T]$. For $65\le j\le96$ the root-even input is zero, so the norm of its full root vector is bounded by $\sqrt{1+l^2}$ times the norm of the corresponding $D(b_*)$. For $j\ge97$ the homogeneous stable input gives $u(a)=g_jv(a)$, $g_j=M_j^{-1/3}>0$. The factor is now $\sqrt{1+g_j^2}\sqrt{1+l^2}/(g_j+l)\le\sqrt{1+l^2}$. Orthogonal summation over both groups and addition of $D(r)$ prove (8).

On this finite shell the internal principal+drift generator norm is at most $(1.307+.022)4k$, with other terms $<1.593$. There is no independent mean input in $Y_0$. In the crossing from $j>k$ the true principal cannot cross. The actual drift and remaining lower coefficient supports read at most $j=k+192$, even for the ordered primitive, by the original complete family band. Hence the incoming physical $L^2$ multiplier norm is at most $D_k=.022(4)(k+192)+1.593$. Let $A_k=1.329(4)k+1.593$. Integrate the finite shell equation and use (8); all inner-shell effects are kept inside the unknown $P_{65:k}Y_0$. First use the complete raw high norm and then the previous genuine larger shell:
$$
 \begin{split}
 B_{448}&\le\frac{2.416}{1-2.416T A_{448}}
       [T n_{448}+\sqrt T D_{448}(.000168)]<.000075,\\
 B_{256}&\le\frac{2.416}{1-2.416T A_{256}}
       [T n_{256}+T D_{256} B_{448}]<8.4\,10^{-8}.
 \end{split}                                                               \tag{9}
$$
The second inequality uses that all inputs from above 256 lie in $257,\ldots,448$ after the finite output is taken. No absolute cutoff is placed on $Y_0$ or $N$.

Finally CT's nonmean-low $A_{LY}$ reads only through 256 and has norm $<24.121$. Its independent mean row reads only through 96, and the integral over any shortened collar row costs $<8.062\,10^{-8}e^{500T}$ times the raw $L^2_r$ input norm, by CT.4. Insert precisely $P_{65:256}Y_0$ in these actual maps. The complete CT feedback satisfies $\|\mathcal T\|<.00545226$. The resulting bound on the entire real low trajectory, including the independent mean, is
$$
 \begin{split}
 \sup_{[a,b_*]}\|P_{\rm low129}(h-h^{\rm lin})\|_2
 &\le\frac{T n_{64}+
       [T(24.121)+8.062\,10^{-8}e^{500T}\sqrt T]B_{256}}{1-.00545226}\\
 &<1.5\,10^{-9}.                                                            \tag{10}
 \end{split}
$$
This is an actual nonlinear-to-linear error for the physical 129 inputs and outputs in the original mixed solution. The small size is obtained after solving both full high shells and applying the actual mean receiver, not by omitting the principal nonlinear remainder.

For scale, the incoming low root norm is $<5.41\,10^{-5}$ by OT. The incoming high Airy norm on $j\ge97$ is $<1.05\,10^{-4}$: the exact Riccati formula with $W_M\ge g_M=M^{-1/3}$ gives $\|s\|_2\le\||D|^{1/3}h_1(a)\|_2+\|h_2(a)\|_2$, and homogeneous interpolation with $\|h_1\|<1.64\,10^{-6},\ \|(h_1)_\phi\|<.047$ gives the bound. The root-even $65{:}96$ is $<5.4\,10^{-5}$ and the actual high mixed cut norm is $<.000138$ using $\|u(b_*)\|,\|v(b_*)\|$ of the *differences* above and $l\le1+4T$. These are not arbitrarily small freely chosen corrections. The high cut still must be the one required by the outer regular positive body and cap. Neither (10) nor the near-identity low129 transport asserts that the forced outer return, the remaining infinite matching, the shared world constraints or the final closed family are solved.
