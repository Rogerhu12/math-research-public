# Growing the two physical bulges detects more than six ppm with both entire outer clocks exactly fixed

Use the genuine four-cylinder movie with \(a=2.20,b=1.02,L=2.50,A_{\max}=.82\) from the [previous small-bulge construction](R940-one-large-thick-sphere-passes-both-entire-harmonic-clock-tests-but-a-hard-middle-circle-excludes-every-one-ppm-registration.md). Change each of its two actual rigid bulges. In centered axial height \(z\) of the .18-long bulge let
\[
 F_*(z)=\begin{cases}
 .0011(1+\cos(\pi z/.08))/2,& |z|\le.08,\\
 0,& |z|>.08 .
 \end{cases}
\]
Convolve this \(C^{1,1}\) function with a nonnegative even smooth unit kernel supported in \([-.0005,.0005]\), and use world radius \(r(z)=a+F(z)\). These are new physical images. Their two outer harmonic clocks and the modulus still agree **exactly** at all times. The two fixed independent material line elements, both material principal curvatures, total area, enclosed volume, and total mean curvature are unchanged in time. The diameter bound \(D_0<9.67\), full reach \(>1\), terminal original marked \(>3.11\), and strict simultaneous unmarked gap continue to hold. Nevertheless:

* For registrations respecting the two outer rim labels the common relative tensor error between the initial and terminal poses exceeds **six ppm**, even with the entire interior freely registered.
* For registrations of the **whole sphere**, including arbitrary movements of both poles and both disks, the same error exceeds **two ppm**. In particular these physical images have no one-ppm common registration at all.

The cutoff has nonzero curvature over an intrinsic neighborhood of the bulge center. Indeed \(0\le F\le.0011,\ |F'|<.0217,\ |F''|<.849\). These bounds preserve the previous strict offset-radius and monotone-height proof and the initial diameter. The lower bulge moves down by \(>.206\) from the equal-height initial pose. The upper moves symmetrically upward, increasing the central second volume moment by the previously calculated strictly positive amount. The axial length and meridian contribution of each rigid bulge are fixed, so the full modulus is constant and \(I<3.30\).

## Two fixed outer rim clocks

Exponentiate the true cylinder coordinate, so the common annulus is \(1\le |W|\le R=e^I<28\). Its area density is \(r^2/|W|^2\). Let \(W=v>0\) be the initial lower bulge center in these coordinates. The initial height of the first straight sheet lies between \(2.50\cos(.82)\) and \(2.45\cos(.82)+.05\). Integrating through this sheet and half a bulge gives \(2.25<v<2.30\) (use \(\sqrt{1+.0217^2}\) for the meridional slope factor).

Take \(h=10^{-5}\). Throughout \(D_h(v)\) the initial radius exceeds \(a+.001099\). In fact the log-radius coordinate changes there by less than .000005, so the physical axial position lies within .000012 of the bulge midpoint, and the defining cosine on its whole smoothing window exceeds the stated bound. At the terminal time the same fixed angular-coordinate center \(v\) lies beyond the lower bulge. Its true cylinder-coordinate displacement from that bulge's current center is the straight-height change divided by \(a\), larger than \(.206/a\). The full half-bulge interval in log radius is less than \(.09\sqrt{1+.0217^2}/a\). This leaves room throughout \(|W-v|<.001\), where the terminal world radius is exactly \(a\). The other bulge and both caps are well separated from this window by the true intervening straight lengths.

Suppose \(e\le6\cdot10^{-6}\). Apply the [local-area test for free interior registration](R940-nearly-isometric-physical-annuli-with-identical-entire-clocks-must-also-match-their-interior-conformal-densities.md), putting \(u=2e\log(6R/h)/(1-e)\) and \(d=3.54Re\). Physical area on the original disk and its new enclosing disk requires
\[
    \frac{a+.001099}{a}
          \le \sqrt{\frac{1+e}{1-e}}\, e^u\frac{v+h}{v-d-he^u}.
\]
Here \(d+he^u<.001\), \(u<.000200\), and the right side is \(<1.000480\) using \(v\ge2.25,R\le28\). The left side exceeds \(1.0004995\). Thus even the exact entire angular and modulus measurements miss an interior obstruction above six ppm.

## All material labels free

Allow now any registration whatsoever fitting a common metric at \(e\le2\cdot10^{-6}\). Put \(\lambda=\sqrt{(1+e)/(1-e)}\). The [polar localization proof](R940-arbitrary-one-ppm-registrations-of-the-entire-four-cylinder-sphere-cannot-retain-its-large-marked-motion.md) applies to these changed physical objects with \(r_{\max}=2.2011\). To check the constants anew, the polar arclength is still in \((12.73,12.85)\): each bulge adds at most \(.18\sqrt{1+.0217^2}\). The middle comparison resistance exceeds \(2.43\) using the straight and bulged axial length divided by \(2.2011^2\), together with the same two quarter-cap Jensen bounds. The slanted path for equal depths \(t\ge1.04\) now saves at least \(12.73-\sqrt{(12.73-2.08)^2+(\pi\cdot2.2011)^2}>.031\). For \(t\le1.04\) the polar-plate test still saves \(.026t^2\). With \(\eta=.000027>S(1-1/\lambda)\), polar image depths are below \(\sqrt{2\eta/.026}+\eta<.046\) after one axial reflection. Every point has its meridional latitude changed by less than .047 from the estimate by distance to the appropriate pole. This argument uses neither rim labels nor any chosen pole as a fixed mark of the registration.

Take an initial point \(P\) at the midpoint of the lower bulge and its intrinsic disk of radius \(l=.020\). Its axial heights are within .020 of the midpoint since world axial height is 1-Lipschitz. On that disk
\[
 K=-\frac{F''}{(a+F)(1+F'^2)^2}>
 \frac{.0011\pi^2\cos(\pi\cdot .0205/.08)}
      {2(.08)^2(2.2011)(1+.0217^2)^2}>.266 .
\]
At the terminal pose both bulge centers have moved more than .206 in meridional arclength; the change is exactly their adjoining straight-height change. The latitude bound places the image of \(P\) within .047 of its old latitude, whereas the terminal half-bulge arclength is less than .091. The target disk of intrinsic radius \(l/\lambda\) about that image is therefore entirely in the flat straight round cylinder. Axial reflection only exchanges the two symmetric bulges; the same reasoning applies.

An intrinsic source disk of radius \(l\) on a closed surface with \(K\ge k=.266\) in that disk has area at most \(2\pi[1-\cos(\sqrt{k}\,l)]/k\) by radial Jacobi comparison up to the cut locus. The target flat disk here has area exactly \(\pi(l/\lambda)^2\); it lies more than \(l\) from the transitions and has much smaller radius than the cylindrical injectivity radius. Since this target disk lies in the image of the larger source disk, and area distortion is at most \(\lambda^2\),
\[
    \lambda^{-4}
       \le \frac{\operatorname{area}_0(D_l(P))}{\pi l^2}
       \le 1-\frac{k l^2}{12}+\frac{k^2 l^4}{360}
       < .99999114 .
\]
But \(\lambda^{-4}=((1-e)/(1+e))^2>.99999199\) at the specified error. This contradicts the unrestricted registration. The argument detects actual intrinsic curvature and its pole-relative position, allowing the entire material sphere to be relabelled.
