# The first whole Hopf disk reaches the registered shoulder with a folded rim correction

Run 47253973505, job 144776490458, developed and attached two resolutions of the same whole polar second form. The registered shoulder was the existing 32,768-angle solution through \(s=.24\). The new work performed twelve accepted Gauss--Newton updates on a single polar metric, developed the resulting shape from its pole, and corrected its outer position and two radial derivatives to the preserved shoulder. No earlier shoulder evolution, fit or spherical disk solve was repeated.

## Fixed material and full angular shape

The restored inlet has \(P=.8190605938780902,\ v=.03804426692997904,\ p_{ss}=.1733132216646039\), hence \(K=-.2116\). Its physical angular normal curvature ranged from .19391238 to 3.39106512 and its mixed curvature from −.42254319 to .42254319. At the 32,768 native material labels, the \(k\le512\) representation lost as much as .064333 in \(H\) and .064303 in \(Q/P^2\). The signed-moment boundary residuals \(4.5\,10^{-16},9.8\,10^{-14},8.5\,10^{-14}\) compare against this truncated representation. The numerical six-jet attachment used its own positional interpolation of the archived shoulder. Neither measurement certifies the uniform difference from the true shoulder solution.

Of six new candidate profiles the selection used \(a=.70,\ b=.46,\ x_c=.18\). It has radial length 1.19508977 and central \(K=1.288\) through 0.58375896 of physical arclength from the pole. Sampled \(K\) ranged from −.21160001 to 3.01407408. The metric seam residuals in \(p,p_s,p_{ss}\) were at most \(3.7\,10^{-15}\). The mean-curvature field used 56 free real coefficients. All modes through \(k=512\) contributed to the separate full-field audit. On the working grid the objective decreased from 2.21791100 to 1.10043261. The final independent evaluation at 132 radii and 1,291 angles per half-circle found Gauss peak 2.76513774 at \(r=.83156133,\ u=2.42425097\), RMS 1.05370258 and maximum absolute principal curvature 4.22989869. The constant-curvature core's peak was .88556953. These are measurements of the Codazzi field.

## A single physical position on each layout

The two developments used 90×192 and 152×320 radial and angular stations. The imposed upper pole height was .95540776 on both, from the coarser layout. The finer layout's independently estimated height was .95539624. At the pole its physical principal curvatures were 2.84525030 and .46046295, giving a Gauss error .02213237. The full physical figure reflected that disk and the retained shoulder about the original waist.

| Physical quantity | First layout | Second layout |
|---|---:|---:|
| Peak relative metric error before the endpoint correction | .646074 | .646064 |
| Peak absolute curvature before the correction | 4.24685 | 4.24521 |
| Maximum absolute position mismatch at the rim | .320445 | .320571 |
| Maximum absolute meridian tangent mismatch there | .793349 | .793362 |
| Relative metric error on the unchanged core | .030714 | .030739 |
| Peak relative metric error after the correction | 4.752300 | 4.760958 |
| Peak absolute curvature after the correction | 33,588.2 | 344,418.4 |
| Minimum relative area after the correction | .0166120 | .0045908 |

On the finer layout the spatial metric peak occurred at \(s=.40402380,\ u=.01117682\) and the curvature peak at \(s=.34704843,\ u=4.45169721\), both inside the Cartesian correction. Its minimum oriented support was −.495484. The six outer seam errors of that numerical corrected position were each below \(5.3\,10^{-16}\); before correction the sixth seam quantity was 1.91731. For both layouts the 5,882-point cloud gave 34,592,042 directed normal-chord tests. The second had sampled diameter lower bound 2.29312778 and minimum ordered radius .000556634. The common-metric lower reading from its sampled material translations through the quarter turn was .99922034. The material quarter displacement read .76555587 on the retained waist; the existing theorem supplies the lower bound .7518 on the true waist. The completed candidate violates the metric and thickness targets.

The long mirror also supplies a length test before further work on this \(q\). Its retained shoulder points increasingly outward, while the pole lies on the central vertical axis. Turning that meridian inward under the global curvature budget consumes part of its available arclength. The first numerical radial length requires a directed comparison with this cost before another fixed-profile fit. The native inlet, the full signed-moment state and the two developments are all saved.

## Reproducibility

The workflow trigger was `fd2fedc832353a236c70080fbb44bd800ae1a87f`, entry blob `6ac36ad6b7e22aed5b2ae7b2ed8c5cb1d5a4f60d`, operator `778bc6aafeeae4980af27bd51cf9bf4ca29f9daa`, config `be3e0ba9905762eac2c224dc6be0ae0892b26ecb` and workflow `9c5b036d01a292bb0ab6fcc26764c34560373788`. The 25,683-byte summary has SHA-256 `e7ff8e872086dc52de58f3d6a6919bf2e77df6766a08857bbe7435b22bb563fe`. The outer elapsed time was 29,769,930,145 ns including 29,242,504,216 ns in the scientific program. Artifact 15802363175 has 18,318,609 bytes, ZIP SHA-256 `60617f6bf3e8aedb2ec03364aa17ebe619a371dc6c6bb2402876d8fb953e96e4`.

| Saved file | Bytes | SHA-256 |
|---|---:|---|
| hard-signed-moment-data.npz | 9,741 | `1668caa02bb40b6561a6e2f18b9d7ba2c0554eee87a584ee1dc4140890d69e96` |
| frozen-whole-disk-H.npz | 685 | `30c271f9a2b26991818babe6081cf8f78cd3d4632af2c365f0f8b05863a55913` |
| independent-high-angle-signed-shape.npz | 4,981,413 | `385200a6a769156c57247f0c5b496d40f438b2873243f2a0562f8a61e2db42e4` |
| whole-0.npz | 3,594,966 | `8307d2716a0cd972a626a266dbc4037b2c6666a8a4665e955429510e326919a4` |
| whole-1.npz | 9,772,259 | `cd3b318030aceff03bf9f153692ba1de8643ef1154a1df8c2e9f1144a6748575` |