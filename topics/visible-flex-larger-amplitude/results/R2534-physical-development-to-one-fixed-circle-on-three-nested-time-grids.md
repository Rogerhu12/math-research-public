# R2534. Physical development to the same circle on three nested time grids and the price of returning to the closed surface

On the same R2151 initial metric and R2466 physical development, refine the angular order, the radial mesh **and** the set of measured times together. At each level use $j/m$ for $0\le j\le m$ plus $7/512,5/256,.015225383132953851,.972$. At the initial clock the true reference position is used, and the numerically evolved zero-time data provide a check. The original shoulder has a native knot at $x=1.6$. Save the position difference and its first two $x$ derivatives there for every phase. All $17+29+53$ developments reached that knot.

Angular count|Substeps per cell|$m$|Substeps to 1.6|Measured maximum to 1.6 in ppb|Time
---:|---:|---:|---:|---:|---:
480|8|12|1408|.931224|1
720|12|24|2112|.001155|11/12
1008|16|48|2816|.002410|1/24

The last column of errors rounds the maxima upward. Read the actual quintic-Hermite plus trigonometric positions at fractions .239 and .761 in every substep and at 17 additional angles relative to the evolution count with shift .419. The two finer levels both meet the sampled tolerance on this prefix. The finest maximum exceeds the preceding one. At the finest endpoint the respective measured norms of the position difference, largest first derivative and largest second derivative over the prefix are below $4.652\,10^{-8},1.911\,10^{-6},9.341\,10^{-5}$.

**The price of returning to the original position.** Multiply the position difference by $1-10s^3+15s^4-6s^5$ where $s$ runs linearly from 0 to 1 on the indicated interval and is clamped outside. Include both derivatives of the multiplier. The following are peaks in ppb through the same knot at $t=1$.

Level|No return|.4 to 1.6|1.2 to 1.6
---:|---:|---:|---:
1|.931224|5.122902|20.681023
2|.000864|5.084175|20.634718
3|.001725|5.085587|20.637246

The narrower return is worse at all three resolutions. The wide return already reaches 5.667477 ppb at .75 on the last level. Thus meeting the tolerance up to a free outgoing circle on the measured time grid does not give a comparable error for the joined surface. These measurements also leave the time gaps open.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/83757edb654d54f664314ea561d17a5b4061aba9/.github/workflows/larger-6b811939-outgoing-physical-cauchy-data-on-three-entire-time-grids.yml) · [Public run 48946067319](https://github.com/Rogerhu12/math-research-public/actions/runs/48946067319). Five parts per level, sorted times assigned cyclically. Each line gives part, NPZ SHA-256 of the trace, artifact, ZIP SHA-256, JSON SHA-256 of the audit.

~~~text
0 e7afe16efbf8103fc006da8bcee28f2832639e8477bae11823ce4b1a9c648ade 16605050743 a2b2af8fcf0d92c5482d510e4dbf9b0c19925e9f193794fde27203345955fa0e 2ba2d639f0b268dc71fe3c9bf126e142862bf11cc07c20835e3c50865b076ee1
1 5769740886f40be4ae939e9535477758d8ea50c015f40d62d74b60811128850f 16605585411 7455975d089e367e2966245141e4b6b3174d45bc95b3cce29d0233ee67da752c b76c7d91621d9e0260c317664bddd51f60911295f767a15edcc5c4474a1986b4
2 8264d7efbdd090e35a1295391373bc3ff305d954a606d541bde05097ff361084 16605635587 a6e2f7aa8b39f34b51871920872c1c0daf59902224ad78358a56ca8091c0957f c4641cc3604dbe49bb016f646c96b1c85089fec8f42670b5a9b96e8cdea8318e
3 1d6fa41e25670f54b9bf93be619f9b4977f6f31cf84a22bc06c8d1c7687f3265 16605110809 72b61706f775db90a77b5f9544dba51eb2841244b7e7fd1c315693cdb125d5bb daf53378ef5cba86d7a50269fb0d46636c196e72ffda6672bbcaa5b179a8b905
4 a729ad0d386608f09f72a44f777a8b9d97d952ccd150acf3b956ed85e7d797c2 16605525264 bfcae9870852773e4e09749fe059e342512e88d689323670dce4839b2ea9ffa8 70f9002c5b6f573d38cc382ca70064c7c0c80a5ceca54f28cb326825f3907ff1
5 3d597f03da6f9da580326f10e61f836c423d27f3df7af576761763439d28997c 16605455685 38cd07c75beaa7362cc4ecd1f9c89f426c69bbbc445a2dd30986f95cef79b8b9 5c10f730bb158fdea0d581d423f62770a0bfbb06610fce61c611c09e98235fe1
6 505192c57e2ad95a82ec90398046f5b974cd99299008ea2b87a32e1bac669473 16605317010 6808c20131ef12c26f99c4b254defe454d705da2cd049885ea2a65bbec1264ef 340813d706d0e9d5444257ebba766e9036ec4f70f8a04833797511c80f9e6313
7 bacc422f60ac386089c756095fe4e965e60ca4e335c6ac9454c582d5bb8962e1 16604664378 21c458f86d6533a562d6ecd670d017ee1aea087d5dca82b7b88001a197b7ad75 8e3c552f41186ece3e3a41732a08dd357aeb57dc55a7fa2a1daa6cb2e2796dda
8 dafd19d89f85d60eba5a86069243714493e64b5cca6865f7b81b508ff71613e9 16604708701 542ff776f370edf19e0a4997796c5ee636c5c0188b232100d08197b21d3f9588 da3c994cc0a718a6fc1339efd072c269cc72a87be1d7b5d1726c61c6e3dcf517
9 2f844769ddeaa6a43a13a97968bcd116595c83c5627d6a476d4add8a52720e6d 16604639607 d521ec2efea9a91d7559fed78a531dc7e97ef87fb715c02f5208cfc74f5e80bf 6a2423115e8bb5b611e817f569c4c8af78d6c8eae74aacb1d0ad23cfc779e2da
10 8ed8ca26cb3398240359038622afebd006ffc47b70ce0557353c8f880ea5721c 16605651288 1cb947c4a56141e757eb83bdc20357f68526ae7418a6406ff056375b9cfc4610 59ac67a03d1d80992ea33f39c5d94fa3c332a6683e9b8add6bff9b0e8ad8f0d8
11 ed26d1ea5099041e12e53f2b58a5faaa2164e7e08fae09fc6e4a4f98b98663d9 16605118092 82dded530e82a863f6c60292ea3a872ba367d8291f5dc559830871d2e255abee 1bf7c644b6bfd18650ed23df9ecbba2e19a5b59f38c63501105a23b434091eaa
12 2c6fe767d99e9ba67021318d272984466186cbb32d20bb91283eb0c9056918fd 16605721562 866f63c968e4d10ef9df820b96a680e045f4d9b3cfbfcb20f23601d075a98aa6 2531c3fb3d0d645463b0d548c04489a8f397578a5b98c4973cfabbd3313d632b
13 25b15e65a3fd43156a2c48a3ad72756aeaa9582477fc3b5731dff5577cdd3d12 16605093818 bf6dde8de3945b6be31680c0594dd41250a5f835013ba7a1d6e4ea3fece68acb 08c996594913bfd34bb57c24bd4f7d873abcb9ff84cfbf52e1730208b50820b4
14 1b904d133c53a715308d2b80310622763ab95a0a5144048b5681ea1ddb22301c 16605627745 ee0b8b91bc9905455e7de0847a9d76afa4c01854f2e55bb28d3848523855c18f 00be1a8b7ee3b9aacb0e1c6a62f8b84bb352941263ca1caf6124f4c403fcd0e4
~~~
