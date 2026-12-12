# R2482. A fourth fixed initial resolution and eight additional time tests

The **A** column continues the fixed-input sequence of R2386. Use the R2246 section 3 and R2354 section 1 layers unchanged. Add to the predictor a cubic spline through the zero correction at zero and all 18 fine R2386 corrections. Fit on a larger fresh grid of size $(324,216,87)$ at grading $.83$. Reference the metric of the very same initial embedding. **B** uses R2426 section 0 as third layer including its own initial correction, then size $(264,184,80)$ at grading $.647$. That is a separate initial metric.

For both, run all ten steps of the R2366 sequence on five radial probes per cell at shift $.5$, then re-evaluate all three physical components at seven with shift $.367$. The angular counts are $3L+5$ and $4L+9$ interior points with axes added. Relative spectral peak and Frobenius RMS in ppb. The last eight times are extra checks, excluded from the third layer of A.

t|A peak|A RMS|B peak|B RMS
---:|---:|---:|---:|---:
0.015225383132953851|0.015367|0.006202|0.027890|0.012715
0.11|0.015557|0.007651|0.078220|0.045473
0.31640625|0.019034|0.003689|0.071487|0.039740
0.51953125|0.032979|0.014017|0.105673|0.025181
0.573|0.057328|0.038162|0.117249|0.015211
0.622|0.040711|0.011659|0.233518|0.011461
0.697|0.046422|0.017609|0.213924|0.012006
0.703125|0.046768|0.012826|0.152718|0.017476
0.735|0.091915|0.060155|0.161172|0.037989
0.776|0.197771|0.132862|0.467910|0.012751
0.814|0.055218|0.007894|0.184361|0.028674
0.856|0.248030|0.161865|0.208686|0.020192
0.8809|0.111754|0.069168|0.311593|0.018787
0.916|0.217309|0.137180|0.214484|0.031549
0.951|0.065179|0.008490|0.225168|0.025832
0.989|0.069327|0.006766|0.237299|0.044406
0.995|0.068228|0.022859|0.238952|0.037093
1|0.068654|0.013529|0.240262|0.034207
0.029|0.101885|0.064929|0.076002|0.041406
0.1464466094067262|0.100806|0.064453|0.100020|0.017517
0.211|0.071063|0.023086|0.056827|0.031290
0.505|0.032686|0.007021|0.100544|0.012722
0.747|0.142638|0.095392|0.164461|0.031944
0.7938926261462365|0.139887|0.092391|0.178530|0.026931
0.8535533905932737|0.248421|0.162363|0.288555|0.018542
0.934|0.186791|0.115263|0.276500|0.020914

On the same 18 tests A now has peak .248030 instead of .257695. The additional .8535533905932737 test rises to .248421 at shoulder coordinates $(1.46689173,1.38761156)$, the same measured contact as .856. The predictor at the extra time was **166.356** ppb. Re-solving restores almost the same peak as at the neighboring training time. At this extra time all five radial shoulder bands beginning at $0,.35,1,1.54,1.9$ have maxima above .21 ppb. The disk also exceeds .17 ppb.

B at .776 goes from .379026 to .467910, higher despite the final low .012751 RMS. Its peak is at $(3.15153793,0)$, whereas the entire shoulder band from .35 to 1.9 measures below .033. These are very different residual distributions. The maximum absolute sampled curvatures including the initial sections are below 3.01402 and 3.01969 respectively. None of these data certify the intervening times or the target .01 ppb.

Use the [program and inputs](https://github.com/Rogerhu12/math-research-public/blob/6693d70ba70cd703ef706b56b0b2493016b64012/.github/workflows/larger-6b811939-free-coupled-shoulder.yml) and [run 48936138652](https://github.com/Rogerhu12/math-research-public/actions/runs/48936138652). Regenerate prior layers as in R2386 and R2426. Section, coupled-state.npz SHA-256, artifact ID and ZIP SHA-256 follow.

~~~text
0 0c0a23d476ff33409eec82a71922498f685c15c4b084ebb4b02d7b674137548b 16602037395 f7f55626e2dae2f476330d008c48cfc4f533a8aa5ad28753ac90b32f0bd4d9ed
1 9e3a8038f63ccc9b345fb107c3a3b41f00d4001c78dc6a4615b4ad12eeded749 16602036828 dd3e535120ef1f5417f3bc4b4d69f9a59aeecf8e8e16bc0d92160360a1abb418
2 62a4c0c75a1e38a907ed0075e1a08f5489e843b568ebf4c8a4f023d9cef9c716 16602687764 73ae0cee87bcdd896832cdf73e531d5b332ebc287bbf214157edf56b957ed3e2
3 aef128cfdf72782ff02d5cfa9fe7f3fede09981eae9f49b7978753288cf29d02 16601936593 472f614ddf983268aa7844e3d2243613317322c20e9c22bd46bf3ef7523d970c
4 87d2afb2bda115f562ab4573f61ab85563f37cb1da60f5f98d4bffd0362d4891 16601873243 5927bfe1542c15c01b40499d2413dab3408c8072a4b2f7206903bb00c0e3d72c
5 7926efb50a33474564cc9cea6e62d20bdc94c04c66a45a8399714a6168e0b8c2 16602270036 f540d656a84761ad32fea51c18975bf64fa117d15d8fa18e7171eba9da1d82c3
6 2ab5be9214ab593050da29d5083e090a8047be8a857627a34fd0684206446431 16600904282 edfa688b83f04799be027b1f583540846b7769600cc3808af584881e3c78b8d1
7 08ae533edfba40dd46d0e9e2faeee82ac2e24d4f8d9160dbdcd698a6b32afbb8 16602322752 6284f6f7a73e4f53789858fd7004b6888280f99da7fb0a293d4b4caaf40c255d
~~~
