// Shrink exported models: merge small objects, drop unused data, compress with Meshopt.
// Run from blender/:  npm i --no-save --no-package-lock @gltf-transform/core@4 @gltf-transform/extensions@4 @gltf-transform/functions@4 meshoptimizer
//                     node shrink.mjs            (every model)   or   node shrink.mjs muar sekinchan
// Models that are already compressed are skipped. The .blend files stay the full-quality source.
import fs from 'node:fs';
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS, EXTMeshoptCompression } from '@gltf-transform/extensions';
import { dedup, flatten, join, prune, weld, reorder, quantize } from '@gltf-transform/functions';
import { MeshoptEncoder, MeshoptDecoder } from 'meshoptimizer';

await Promise.all([MeshoptEncoder.ready, MeshoptDecoder.ready]);
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder, 'meshopt.decoder': MeshoptDecoder });
const dir = new URL('../models/', import.meta.url).pathname, only = process.argv.slice(2);
const kb = n => Math.round(n / 1024) + ' KB';

for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.glb') && (!only.length || only.includes(f.slice(0, -4))))) {
  const doc = await io.read(dir + f), before = fs.statSync(dir + f).size;
  if (doc.getRoot().listExtensionsUsed().some(e => e.extensionName === 'EXT_meshopt_compression')) { console.log(f, 'already compressed,', kb(before)); continue }
  // Material names (glow, plants) matter to the site, so materials are never merged into a palette.
  const area = f === 'area.glb';   // props stay separate: the website places them one by one
  await doc.transform(dedup({ keepUniqueNames: true }), ...(area ? [] : [flatten()]));
  // Meshes used many times (trees, palms, bushes) stay shared: copying them would make the file bigger.
  const uses = new Map(), shared = new Set(); for (const n of doc.getRoot().listNodes()) if (n.getMesh()) uses.set(n.getMesh(), (uses.get(n.getMesh()) || 0) + 1); uses.forEach((k, m) => k > 1 && m.listPrimitives().reduce((a, p) => a + (p.getIndices()?.getCount() || 0), 0) > 1500 && shared.add(m));
  await doc.transform(...(area ? [] : [join({ keepNamed: false, filter: n => !shared.has(n.getMesh()) })]), prune({ keepAttributes: false, keepExtras: false }), weld(),
    reorder({ encoder: MeshoptEncoder }),
    quantize({ quantizePosition: 14, quantizeNormal: 8, quantizeTexcoord: 12, quantizeColor: 10 }));
  doc.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.QUANTIZE });
  const out = await io.writeBinary(doc); fs.writeFileSync(dir + f, out);
  console.log(f, kb(before), '->', kb(out.length), out.length > 5 * 1048576 ? 'STILL OVER 5 MB' : '');
}
