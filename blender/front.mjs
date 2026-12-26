// Light copies of a few stations for the front page: one shared colour strip, few draw calls, fewer triangles.
//   node front.mjs            reads ../models and ../ipoh/models, writes ../models/front
import {NodeIO} from '@gltf-transform/core';
import {ALL_EXTENSIONS} from '@gltf-transform/extensions';
import {dedup,flatten,join,weld,simplify,prune,palette,meshopt,dequantize} from '@gltf-transform/functions';
import {MeshoptDecoder,MeshoptEncoder,MeshoptSimplifier} from 'meshoptimizer';
import {mkdirSync,statSync} from 'fs';
await Promise.all([MeshoptDecoder.ready,MeshoptEncoder.ready,MeshoptSimplifier.ready]);
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.decoder':MeshoptDecoder,'meshopt.encoder':MeshoptEncoder});
mkdirSync('../models/front',{recursive:true});
for(const [src,out,ratio,error=.0012] of [['../models/port-dickson.glb','selat',.55],['../ipoh/models/ipoh.glb','ipoh',.2],['../models/bintulu.glb','kbk',.55],['../models/old-town.glb','melaka',.4,.0015],['../models/elmina-central-park.glb','elmina',.55]].filter(q=>!process.argv[2]||process.argv.includes(q[1]))){
  const d=await io.read(src),R=d.getRoot();
  await d.transform(dequantize(),flatten(),dedup());
  await d.transform(palette({min:2}),join({keepNamed:false,keepMeshes:false}),weld(),simplify({simplifier:MeshoptSimplifier,ratio,error}),prune());
  const f=`../models/front/${out}.glb`;await d.transform(meshopt({encoder:MeshoptEncoder,level:'medium'}));await io.write(f,d);
  let t=0,n=0;for(const m of R.listMeshes())for(const p of m.listPrimitives()){n++;t+=(p.getIndices()||p.getAttribute('POSITION')).getCount()/3}
  console.log(out,(statSync(f).size/1024|0)+' KB',n+' parts',(t|0)+' triangles');
}
