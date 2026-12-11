// Byte-exact historical CommonJS source, reconstructed from readable line edits.
'use strict';
{
  const path = require('node:path');
  let root = path.dirname(__filename);
  while (path.basename(root) !== 'visible-flex-larger-amplitude') {
    const parent = path.dirname(root);
    if (parent === root) throw new Error('Topic root absent');
    root = parent;
  }
  const restore = require(path.join(root, 'scripts/restore_legacy_commonjs_sources.js')).restore;
  const source = restore(__filename, ...["computations/reverse_6b811939/chord_diagonal_algebraic_seed.js","c0dd045cca8662e9a56dc87d02bb71e7ad607bdcfeea843db3326706b9f018b3","cd05c2d1d957ddea3686adbc934393f62c7d9d29943109e7685cea9497bf3cd3",[[1,2,["function create(scale){const root3=Math.sqrt(3),rt=Math.sqrt(8/9),mu=Math.sqrt(2),v=(41-9*scale)/(41+9*scale),co=(v+1/v)/2,si=(v-1/v)/2;\n"]],[6,7,["for(let i=0;i<5;i++){\n"," if(i>0&&i<4){pnode[i][0]*=scale;pnode[i][1]=root3+(pnode[i][1]-root3)*scale;}\n"," vnode[i]=vnode[i].map(x=>x*scale);anode[i]=anode[i].map(x=>x*scale);\n"," }for(let j=0;j<2;j++)for(let v=0;v<2;v++)KH[j][v]*=scale**2;\n"," function fields(s){\n"]],[30,31,["return {fields,plan,init,end,KH};}module.exports={create};"]]]]);
  if (require.main === module && process.argv.slice(2).join('\0') === '--restore-original-source') {
    process.stdout.write(source);
  } else {
    module._compile(source, __filename);
  }
}
