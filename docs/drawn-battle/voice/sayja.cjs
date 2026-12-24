// Speaks the three lines with Kokoro. Sounds are written by hand (IPA), so no extra program is needed.
const ort = require('onnxruntime-node'); const fs = require('fs');
const D = (process.env.KOKORO || '.') + '/'; const vocab = JSON.parse(fs.readFileSync(D + 'tokenizer.json')).model.vocab;
const LINES = [['j1', 'oβaɾʲi ɲi ɕijoː.', .9], ['j2', 'mada... mada da!', .95], ['j3', 'sajonaɾa.', .8], ['j1b', 'oɰaɾʲi ɲi ɕijoː.', .85], ['j2b', 'madada!', .85]];
(async () => { const s = await ort.InferenceSession.create(D + 'model_quantized.onnx'); console.log(s.inputNames, s.outputNames);
  for (const voice of ['jm_kumo']) { const b = fs.readFileSync(D + voice + '.bin'); const st = new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + b.length));
    for (const [n, text, speed] of LINES) { const ids = [...text].map((c) => { if (vocab[c] === undefined) console.log('no sound for', c); return vocab[c]; }).filter((x) => x !== undefined); const k = ids.length;
      const o = await s.run({ input_ids: new ort.Tensor('int64', BigInt64Array.from([0, ...ids, 0].map(BigInt)), [1, k + 2]), style: new ort.Tensor('float32', st.slice(k * 256, k * 256 + 256), [1, 256]), speed: new ort.Tensor('float32', [speed], [1]) });
      const a = o[s.outputNames[0]].data; const w = Buffer.alloc(44 + a.length * 2); w.write('RIFF', 0); w.writeUInt32LE(36 + a.length * 2, 4); w.write('WAVEfmt ', 8); w.writeUInt32LE(16, 16); w.writeUInt16LE(1, 20); w.writeUInt16LE(1, 22); w.writeUInt32LE(24000, 24); w.writeUInt32LE(48000, 28); w.writeUInt16LE(2, 32); w.writeUInt16LE(16, 34); w.write('data', 36); w.writeUInt32LE(a.length * 2, 40);
      a.forEach((x, i) => w.writeInt16LE(Math.max(-1, Math.min(1, x)) * 32000 | 0, 44 + i * 2)); fs.writeFileSync(`${voice}-${n}.wav`, w); let p = 0; for (const x of a) p = Math.max(p, Math.abs(x)); console.log(voice, n, (a.length / 24000).toFixed(2) + 's', 'peak', p.toFixed(2)); } } })();
