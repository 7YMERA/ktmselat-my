// Make the light models for phones: models/lite/, models/front/lite/ and ipoh/models/lite/. The full models are only read, never changed.
// Run from blender/ after shrink.mjs:  npm i --no-save --no-package-lock @gltf-transform/core@4 @gltf-transform/extensions@4 @gltf-transform/functions@4 meshoptimizer
//                                      node lite.mjs     (every model)   or   node lite.mjs muar sekinchan
// People are most of a station's triangles, so they are simplified the most. Buildings keep their shape. Bump maps go.
import fs from 'node:fs';
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS, EXTMeshoptCompression } from '@gltf-transform/extensions';
import { dedup, flatten, join, prune, reorder, quantize, dequantize } from '@gltf-transform/functions';
import { MeshoptEncoder, MeshoptDecoder, MeshoptSimplifier } from 'meshoptimizer';

await Promise.all([MeshoptEncoder.ready, MeshoptDecoder.ready, MeshoptSimplifier.ready]);
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder, 'meshopt.decoder': MeshoptDecoder });
const root = process.env.ROOT || new URL('../', import.meta.url).pathname, only = process.argv.slice(2), kb = n => Math.round(n / 1024) + ' KB';
// share of triangles to keep, and how far a surface may move (metres)
const rule = (name, tris) => /^folk/.test(name) ? [.09, .07, 1] : /^(leaf|plants)/.test(name) ? [.3, .22, 1] : tris > 9e4 ? [.12, .07, 1] : tris > 2e4 ? [.3, .1, 1] : tris > 700 ? [.45, .025, 0] : null;

const slim = (doc, p, [keep, err, soft]) => {
  const g = k => p.getAttribute(k), P = g('POSITION'), N = g('NORMAL'), C = g('COLOR_0'), U = g('TEXCOORD_0'), I = p.getIndices(), n = P.getCount(), t = [];
  // join corners that only differ in shading, so soft things (people, plants) can really shrink
  const ids = new Map(), map = new Uint32Array(n), src = [];
  for (let i = 0; i < n; i++) {
    let k = P.getElement(i, t).map(v => Math.round(v * 1e3)).join();
    if (!soft && N) k += '|' + N.getElement(i, t).map(v => Math.round(v * 20)).join();
    if (C) k += '|' + C.getElement(i, t).slice(0, 3).map(v => Math.round(v * 40)).join();
    if (U) k += '|' + U.getElement(i, t).map(v => Math.round(v * 500)).join();
    let j = ids.get(k); if (j === undefined) { j = src.length; ids.set(k, j); src.push(i) } map[i] = j;
  }
  const pos = new Float32Array(src.length * 3); src.forEach((s, j) => pos.set(P.getElement(s, t).slice(0, 3), j * 3));
  const idx = new Uint32Array(I.getCount()); for (let i = 0; i < idx.length; i++) idx[i] = map[I.getScalar(i)];
  const [out] = MeshoptSimplifier.simplify(idx, pos, 3, Math.floor(idx.length * keep / 3) * 3, err, ['ErrorAbsolute', ...(soft ? ['Prune'] : [])]);
  const nm = new Float32Array(src.length * 3);
  if (soft) {   // fresh smooth shading
    for (let i = 0; i < out.length; i += 3) { const [a, b, c] = [out[i] * 3, out[i + 1] * 3, out[i + 2] * 3], u = [0, 1, 2].map(k => pos[b + k] - pos[a + k]), v = [0, 1, 2].map(k => pos[c + k] - pos[a + k]), f = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]; for (const q of [a, b, c]) for (let k = 0; k < 3; k++) nm[q + k] += f[k] }
    for (let i = 0; i < nm.length; i += 3) { const l = Math.hypot(nm[i], nm[i + 1], nm[i + 2]) || 1; nm[i] /= l; nm[i + 1] /= l; nm[i + 2] = l === 1 && !nm[i + 2] ? 1 : nm[i + 2] / l }
  } else if (N) src.forEach((s, j) => nm.set(N.getElement(s, t).slice(0, 3), j * 3));
  // keep only the corners still in use
  const at = new Map(), use = []; const ni = new Uint32Array(out.length); out.forEach((v, i) => { let j = at.get(v); if (j === undefined) { j = use.length; at.set(v, j); use.push(v) } ni[i] = j });
  const buf = doc.getRoot().listBuffers()[0], acc = (type, w, get) => { const a = new Float32Array(use.length * w); use.forEach((v, j) => a.set(get(v).slice(0, w), j * w)); return doc.createAccessor().setType(type).setArray(a).setBuffer(buf) };
  p.setIndices(doc.createAccessor().setType('SCALAR').setArray(use.length < 65535 ? new Uint16Array(ni) : ni).setBuffer(buf)).setAttribute('POSITION', acc('VEC3', 3, v => [...pos.subarray(v * 3, v * 3 + 3)])).setAttribute('NORMAL', acc('VEC3', 3, v => [...nm.subarray(v * 3, v * 3 + 3)]));
  if (C) p.setAttribute('COLOR_0', acc('VEC3', 3, v => C.getElement(src[v], [])));
  if (U) p.setAttribute('TEXCOORD_0', acc('VEC2', 2, v => U.getElement(src[v], [])));
};

for (const d of ['models/', 'models/front/', 'ipoh/models/']) for (const f of fs.readdirSync(root + d).filter(f => f.endsWith('.glb') && f !== 'area.glb' && !/-(train|tram)|train-/.test(f) && (!only.length || only.includes(f.slice(0, -4))))) {
  const doc = await io.read(root + d + f), before = fs.statSync(root + d + f).size, count = () => { let k = 0; doc.getRoot().listNodes().forEach(n => n.getMesh()?.listPrimitives().forEach(p => k += p.getIndices().getCount() / 3)); return Math.round(k / 1000) + 'k' }, a = count();
  await doc.transform(dequantize());
  // a shared mesh can be scaled by its node: errors are in metres on the ground, so scale them back
  const scale = new Map(); doc.getRoot().listNodes().forEach(n => n.getMesh() && scale.set(n.getMesh(), Math.max(scale.get(n.getMesh()) || 0, ...n.getWorldScale().map(Math.abs))));
  for (const m of doc.getRoot().listMeshes()) for (const p of m.listPrimitives()) { const r = rule(p.getMaterial()?.getName() || '', p.getIndices().getCount() / 3); if (r) slim(doc, p, [r[0], r[1] / (scale.get(m) || 1), r[2]]) }
  // a material that kept its metal and roughness in a picture gets plain values instead, or it turns black
  for (const m of doc.getRoot().listMaterials()) if (m.getMetallicRoughnessTexture()) m.setMetallicFactor(0).setRoughnessFactor(.85);
  for (const m of doc.getRoot().listMaterials()) m.setNormalTexture(null).setOcclusionTexture(null).setMetallicRoughnessTexture(null);
  // fewer, bigger pieces: a phone's graphics chip minds the number of pieces as much as the triangles
  await doc.transform(dedup({ keepUniqueNames: true }), flatten(), join({ keepNamed: false }), prune({ keepAttributes: false, keepExtras: false }), reorder({ encoder: MeshoptEncoder }), quantize({ quantizePosition: 14, quantizeNormal: 8, quantizeTexcoord: 12, quantizeColor: 8 }));
  doc.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.FILTER });
  const out = await io.writeBinary(doc); fs.mkdirSync(root + d + 'lite', { recursive: true }); fs.writeFileSync(root + d + 'lite/' + f, out);
  console.log(d + f, kb(before), '->', kb(out.length), a, '->', count());
}
