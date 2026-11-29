# R865. A true diagonal material path excludes the two R862 cap translations even at the stated metric tolerance

Take the actual R862 upper curved-to-flat junction \(u=L_0\) on the positive cap at material planar abscissa \(-1.31\), and the same upper junction at abscissa \(+1.31\) on the negative cap. These two points carry the exact different terminal translations of the two true end modules. A diagonal path on the original upper rolls and central band connects them with material length less than 2.89. Their final physical separation exceeds 2.92. Consequently the R862 prescribed cap field and both terminal translations admit no completion with the required relative metric error \(10^{-6}\). The positive R862 cut-surface results and the four individually feasible R859 meridians remain as stated.

## Two physical endpoints in the common terminal frames

The large R862 left cap clock, in \(\ell=-x\), is supported in \([.205,1.31]\); the right one, in \(\ell=x\), in \([.345,1.31]\). Both have maximum .79, are nonnegative throughout, have two .165 ramps and zero terminal angle. The transverse signs of the axial displacements are opposite on the two modules. Independent rectifying controls restore the exact same desired translation on both cap signs of each end, and are supported only in the initial rising ramps. In particular the two true \(\ell=1.31\) exit points have precisely those original rigid endpoint positions plus the respective translations, for every admissible small nonzero fan. The common registration has no effect on this pair's separation.

At the last phase the total loss of separation in the original \(x\) direction is at most
\[
        [(1.31-.205)+(1.31-.345)](1-\cos(.79))
                       =2.07(1-\cos(.79)).
\]
Indeed each loss is the actual integral of \(1-\cos h\) over its own support. The difference of the signed \(y\) translations is the sum of the two integrals of \(\sin h\). As in R862 each ramp has mean angle one half the peak and \(\sin(v\theta)\ge v\sin\theta\), so the sum is at least \(1.74\sin(.79)\). The left positive and right negative cap points already differ by \(2Y_0\ge .89\) in \(y\) at the reference phase. At corresponding opposite upper abscissae they also have the same actual transverse \(z\), by reflection of the reference section, and neither end translation changes \(z\). Their final Euclidean separation is therefore at least
\[
       \sqrt{\,[2.62-2.07(1-\cos(.79))]^2+
                         [.89+1.74\sin(.79)]^2\,}>2.92 .              \tag{1}
\]
The assertions use full physical cap positions, not a choice of the unknown central trace.

## A single curve on the real fixed material

Write \(z=f_c(x)\) for the upper R846 graph, let \(q(x)=(x,f_c(x))\), choose its inward normal \(j=(f_c',-1)/\sqrt{1+f_c'^2}\), and retain \(C=B+L_0,\ \rho=.205,\ B=.24,\ L_0=\pi\rho/2+10^{-6}\). Let \(x_0>0\) be the unique original upper graph abscissa with
\[
            x_0+d(L_0)\frac{f'_c(x_0)}{\sqrt{1+f'_c(x_0)^2}}=1.31 .
\]
The true outer-lip parallel is regular and strictly monotone in abscissa by R846. Its planar distance to the graph is at most .212, so \(x_0>1.098\). At \(x=1.25\) the left side is greater than 1.31: the explicit unmodified derivative \(f'=.70x(5-x^2)/(9\sqrt{1-x^2/9})\) there exceeds .36 and \(d(L_0)\ge.205\). Thus \(x_0<1.25\). Symmetry gives \(-x_0\) for the left endpoint.

Parameterize the original material diagonal by the upper section coordinate \(-x_0\le x\le x_0\), with signed radial arclength \(w(x)=-Cx/x_0\). At the two ends these are exactly \(w=C,-C\), respectively, so the endpoints are the prescribed positive and negative cap junctions in (1). In the top central band \(|w|\le B\) put \(u_*=0\); on either true roll put \(u_*=|w|-B\). Write \(d=d(u_*)\). The exact induced line element on these three charts is
\[
     (1-\kappa(x)d)^2(1+f_c'(x)^2)\,dx^2+dw^2 .
\]
In the center \(d=0\); the interfaces have matching first derivatives in the signed coordinate. This formula keeps the real nonconstant angular metric of each signed roll, including both softened ends. Cauchy--Schwarz gives for the entire actual material path length \(L_{\rm diag}\)
\[
  L_{\rm diag}^2\le (2x_0)^2\left\langle
               (1+f_c'^2)(1-\kappa d)^2\right\rangle + (2C)^2 ,       \tag{2}
\]
where the brackets are uniform averages over \([-x_0,x_0]\).

Here \(|f_c'(x)|\le.40|x|\), since the R846 cutoff only reduces the unmodified derivative and the displayed explicit \(f'/x\) is decreasing on this interval. Thus \(\langle f_c'^2\rangle\le .16(1.25)^2/3<.084\). The nonzero-\(d\) portions have \(|x|>x_0 B/C>.46\), strictly outside the alteration of the upper graph. On \(.46<|x|<1.25\), \(0<f''<.4,\ |f'|<.38\), so \(|\kappa|=f''/(1+f'^2)^{3/2}<.4\). These bounds follow directly from
\[
        f''=\frac{.70(5/9-x^2/3+2x^4/81)}{(1-x^2/9)^{3/2}};
\]
for example \(f'''\) has the sign of \(x[-13/27+5x^2/81-2x^4/729]\) there, which is negative for \(x>0\), so its maximum on the indicated positive interval is at .46. The even/odd symmetries give the negative interval. Equivalently one may differentiate \(f'\) directly. On both rolls \(0\le d\le.205001\), and hence \((1-\kappa d)^2\le1+.834d\). In addition \(\alpha_0(t)\le t/\rho\), so \(d(u_*)=\int_0^{u_*}\sin\alpha_0(t)\,dt\le u_*^2/(2\rho)\). The actual linear relation between \(w\) and \(x\) yields
\[
        \langle d\rangle\le\frac1C\int_0^{L_0}
                                \frac{u^2}{2\rho}\,du<.049 .
\]
From (2), using \(1+f'^2<1.145\) wherever \(d\ne0\),
\[
    L_{\rm diag}^2
        < (2.50)^2[1+.084+1.145(.834)(.049)]
                        +[2(.24+\pi(.205)/2+10^{-6})]^2
        < (2.89)^2 .                                                  \tag{3}
\]

If the relative error of the induced metric is at most \(10^{-6}\) in the README operator sense, every actual curve's physical length is at most \(\sqrt{1+10^{-6}}\) times its original material length. Equations (1) and (3) contradict the Euclidean chord bound even with that factor. This is a finite fixed-input obstruction with more than .029 of separation between the two conservative length bounds. It independently rules out attempts to correct only the two remaining angular Gram entries while preserving the R862 terminal caps. In particular checking the \(\pm\) ends on each material meridian separately misses this pair, which crosses both the section angle and the signed radial direction. Run88 was prepared for those capped inputs and was not launched after this obstruction was found.
