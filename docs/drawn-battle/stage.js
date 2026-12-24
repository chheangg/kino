import * as THREE from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";

// Any VRM character (0.x or 1.0). Poses are degrees per bone, seen from the character: it faces +z, its left is +x.
const vert = `
#include <common>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
uniform float line; uniform float small; uniform vec2 view; uniform vec3 headAt; uniform float flatHead; attribute vec3 round_; attribute vec4 one; varying vec4 vOne;
varying vec3 vBind; varying float vUnder; varying vec2 at; varying vec3 vN; varying vec3 vP; uniform float kind; uniform float part; uniform float side; uniform float fury; uniform vec3 brows; uniform vec3 drag; uniform float flap; uniform float cloth; uniform vec3 headX; uniform vec3 headY; uniform vec3 faceDir;
// The side view of a drawn face is not the side of a real one: the mouth and the near eye turn toward the camera.
vec3 cheat(vec3 p, vec3 c, float r, float turn, inout vec3 n) { vec3 d = p - c; float w = smoothstep(r, r * 0.45, length(d * vec3(1.0, 1.25, 0.8))); float a = turn * w; float s = sin(a); float k = cos(a); n = vec3(k * n.x + s * n.z, n.y, k * n.z - s * n.x); return c + vec3(k * d.x + s * d.z, d.y, k * d.z - s * d.x); }
void main() {
  at = uv; vOne = one; vBind = position; vUnder = normal.y;
  vec3 objectNormal = line > 0.0 ? round_ : normal;
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  #include <begin_vertex>
  #include <morphtarget_vertex>
  #include <skinning_vertex>
  vN = normalize(mat3(modelMatrix) * objectNormal);
  vec4 w = modelMatrix * vec4(transformed, 1.0); vP = w.xyz;
  bool brow = part > 2.2 && part < 2.4;
  // Cloth weighs less than the body: the ends of each piece stay behind, then swing past, in a few big folds.
  if (cloth > 0.5) { float x = abs(position.x); float y = position.y; float a = atan(position.x, position.z); float heft = cloth < 1.5 ? (x < 0.175 ? smoothstep(1.30, 1.12, y) : smoothstep(0.175, 0.28, x) * 0.75) : cloth < 2.5 ? pow(smoothstep(1.60, 1.47, y), 1.2) * 1.5 : smoothstep(0.62, 0.06, y) * 0.40; float force = length(drag); vec3 out_ = normalize(vN * vec3(1.0, 0.25, 1.0) + 1e-4); vP += heft * (drag * (0.85 + 0.45 * sin(a * 2.0 + flap)) + out_ * force * (0.30 + 0.38 * sin(a * 3.0 + flap * 1.3))); w = vec4(vP, 1.0); }
  if (brow) { vec3 d = vP - headAt; float x = dot(d, headX); vP += headY * (brows.x * 0.010 + brows.y * (abs(x) - 0.040) * 0.40 + brows.z * 0.007 * sign(x)); w = vec4(vP, 1.0); }
  if (kind > 2.5 && fury > 0.0) { vec3 d = vP - headAt; float x = abs(dot(d, headX)); float y = dot(d, headY); vP += headY * fury * (brow ? (x - 0.052) * 0.30 + 0.004 : smoothstep(-0.034, -0.022, y) * (x - 0.052) * 0.42); w = vec4(vP, 1.0); }
  if (kind > 2.5 && part < 3.5 && small > 0.0) { vec3 d = vP - headAt; float s = sign(dot(d, headX)); vec3 c = headX * 0.036 * s - headY * 0.030; vec3 g = d - c; g -= faceDir * dot(g, faceDir); vP += g * small * (brow ? 0.16 : 0.24); w = vec4(vP, 1.0); }
  float over = 0.0; bool drawn = kind > 0.5 && (kind < 1.5 || kind > 2.5); float turned = smoothstep(0.45, 0.95, abs(side));
  if (drawn && turned > 0.0) { vec3 d = vP - headAt; vec3 p = vec3(dot(d, headX), dot(d, headY), dot(d, faceDir)); vec3 n = vec3(dot(vN, headX), dot(vN, headY), dot(vN, faceDir)); float s = sign(side);
    over = kind > 2.5 && p.y > -0.062 ? smoothstep(0.005, 0.015, p.x * s) * turned : 0.0;
    p = cheat(p, vec3(0.0, -0.094, 0.055), 0.062, s * turned * 0.62, n); p = cheat(p, vec3(0.038 * s, -0.034, 0.066), 0.056, s * turned * 0.50, n);
    vP = headAt + headX * p.x + headY * p.y + faceDir * p.z; vN = normalize(headX * n.x + headY * n.y + faceDir * n.z); w = vec4(vP, 1.0); }
  gl_Position = projectionMatrix * viewMatrix * w;
  // The head is drawn flat, as an artist draws a face: no perspective inside it.
  float wide = (projectionMatrix * viewMatrix * vec4(headAt, 1.0)).w; gl_Position.xy = mix(gl_Position.xy, gl_Position.xy * gl_Position.w / wide, flatHead * smoothstep(0.34, 0.17, distance(vP, headAt)));
  if (kind > 2.5 && over < 0.1 && dot(vP - headAt, headY) > -0.030) over = 0.1;
  if (brow) over = smoothstep(0.25, 0.45, dot(faceDir, normalize(cameraPosition - headAt)));
  if (kind > 2.5 && part < 3.5) over = max(over, small * smoothstep(0.15, 0.40, dot(faceDir, normalize(cameraPosition - headAt))) * 0.8);
  if (over > 0.0) { vec4 near_ = projectionMatrix * viewMatrix * vec4(vP + normalize(cameraPosition - vP) * 0.09 * over, 1.0); gl_Position.z = near_.z / near_.w * gl_Position.w; }
  if (line > 0.0) {
    vec2 n = normalize((projectionMatrix * viewMatrix * vec4(vN, 0.0)).xy * vec2(view.x / view.y, 1.0) + 1e-5);
    float far = 0.55 + 0.9 * smoothstep(-0.7, 0.9, sin(position.x * 31.0 + position.y * 17.0) * sin(position.y * 23.0 - position.z * 29.0 + 1.3));
    gl_Position.xy += n / view * 2.0 * line * far * gl_Position.w;
  }
}`;
const frag = `
#include <common>
uniform sampler2D map; uniform float cloth_; uniform float lid; uniform float small; uniform float gloom; uniform vec3 headX; uniform sampler2D plain; uniform sampler2D fold; uniform float part; uniform vec3 headAt; uniform vec3 headY; uniform vec3 iris; uniform float folds; uniform vec3 pen; uniform float line; uniform float cut; uniform float kind; uniform float glow; uniform float info; uniform float id; uniform float ink;
uniform vec3 key; uniform vec3 keyColor; uniform vec3 shade; uniform vec3 skinShade; uniform vec3 rimDir; uniform vec3 rimColor; uniform vec3 faceDir; uniform vec3 fire; uniform vec3 fireColor; uniform vec3 inkA; uniform vec3 inkB;
varying vec3 vBind; varying float vUnder; varying vec4 vOne; varying vec2 at; varying vec3 vN; varying vec3 vP;
float lumi(vec3 c) { return dot(c, vec3(0.3, 0.59, 0.11)); }
// Shadows and folds an artist would draw on a small figure. They are fixed to the body, so no light ever slides over it.
float hash_(float v) { return fract(sin(v * 91.7) * 437.5); }
float tooth(float v) { return abs(fract(v) - 0.5) * 2.0; }
float fold_(vec2 p, vec2 a, vec2 b, float w) { vec2 d = b - a; float k = clamp(dot(p - a, d) / dot(d, d), 0.0, 1.0); return step(length(p - a - d * k), w * (1.0 - 0.75 * k)); }
float cutAt(float v, float edge) { float w = max(fwidth(v) * 0.7, 1e-4); return smoothstep(edge - w, edge + w, v); }
void main() {
  vec4 t = texture2D(map, at); if (t.a < cut || (part > 6.5 && part < 7.5 && vBind.y < (cloth_ > 0.5 && abs(vBind.x) < 0.15 ? 1.40 : 0.13))) discard; // skin stays under the clothes
  vec3 N = normalize(vN); vec3 V = normalize(cameraPosition - vP); if (dot(N, V) < 0.0 && line < 0.5) N = -N;
  bool face = kind > 0.5 && kind < 1.5; bool hair = kind > 1.5 && kind < 2.5; bool feature = kind > 2.5;
  if (part > 0.5 && part < 1.5 && (lid > 0.8 || (lid > 0.05 && (at.y - 0.498) / 0.257 < -1.0 + 2.0 * lid))) discard; // a closing lid covers the iris, its outline too
  if (info > 0.5) { if (feature && (t.a < 0.5 || (part > 1.5 && part < 2.5) || part > 4.5)) discard; gl_FragColor = vec4((viewMatrix * vec4(N, 0.0)).xy * 0.5 + 0.5, -(viewMatrix * vec4(vP, 1.0)).z, (kind > 0.5 && kind < 1.5 && vOne.r > 35.5 && dot(vP - headAt, headY) < -0.085 && dot(vP - headAt, faceDir) < 0.035 ? 2.0 : kind > 0.5 && kind < 1.5 && vOne.r > 35.5 ? 36.0 : id == 2.0 && vOne.r > 30.0 && vOne.g > 0.5 ? floor(vOne.r + 0.5) : kind < 0.5 && vOne.a > 9.5 ? floor(vOne.a + 0.5) : id) / 256.0); return; }
  if (feature) { if (part > 4.5) discard; vec3 p = t.rgb; if (part > 2.2 && part < 2.4) { float s = (abs(at.x - 0.5) - 0.085) / 0.345; float h = 0.115 * pow(clamp(1.0 - s, 0.0, 1.0), 0.65) * sqrt(clamp(s / 0.05, 0.0, 1.0)); if (s < 0.0 || s > 1.0 || abs(at.y - 0.47 - 0.15 * s * s) > h) discard; p = vec3(0.012, 0.010, 0.022); } else if (part > 1.5 && part < 2.5) { if (t.a < (part > 2.2 ? 0.18 : 0.5) || (part < 1.95 && lumi(t.rgb) > 0.35) || (part > 1.95 && part < 2.2 && at.y < max(mix(0.250, 0.330, smoothstep(0.10, 0.26, abs(at.x - 0.5))), 0.46 - (abs(at.x - 0.5) - 0.02) * 5.0)) || (part > 2.2 ? at.x > 0.364 && at.x < 0.636 : at.y > 0.458 && at.y < 0.60 && at.x > 0.21 && at.x < 0.79)) discard; p = vec3(0.012, 0.010, 0.022); }
    if (part > 2.5 && part < 3.5) p = lumi(t.rgb) > 0.72 ? vec3(0.86, 0.86, 0.88) : vec3(0.40, 0.41, 0.55);
    if (part > 3.5) p = vec3(0.13, 0.03, 0.04);
    if (part < 1.5) { vec2 q = (at - vec2(at.x < 0.5 ? 0.245 : 0.755, 0.498)) / vec2(0.114, 0.257); float d = length(q); if (d > 1.0 || lid > 0.8 || (lid > 0.05 && q.y < -1.0 + 2.0 * lid)) discard; vec3 dark = iris * 0.10; p = mix(iris, dark, cutAt(-q.y, -0.10)); p = mix(p, iris * 2.1, cutAt(-length((q - vec2(0.0, 0.62)) / vec2(0.62, 0.30)), -1.0)); p = mix(p, vec3(0.008, 0.008, 0.02), cutAt(-length((q - vec2(0.0, -0.02)) / vec2(0.40, 0.42)), -1.0)); p = mix(p, vec3(0.008, 0.008, 0.02), cutAt(d, 0.86)); p = mix(p, vec3(1.0), cutAt(-length((q - vec2(-0.40, -0.16)) / vec2(0.25, 0.17)), -1.0)); }
    gl_FragColor = vec4(ink > 0.5 ? mix(inkA, inkB, cutAt(lumi(p), 0.42)) : p * keyColor, 1.0);
    #include <colorspace_fragment>
    return; }
  // One flat color per thing. The soft painted shading only says where a hard fold shadow goes.
  vec3 c = feature ? t.rgb : texture2D(plain, at).rgb; if (!feature && vOne.a > 0.5) c = vOne.rgb; if (part > 5.5 && part < 6.5) c = mix(c, vec3(0.020, 0.013, 0.012), small); float crease = feature ? 1.0 : texture2D(fold, at).r;
  bool skin = face || (kind < 0.5 && c.r > c.g * 1.12 && c.g > c.b * 1.02 && lumi(c) > 0.35 && c.r / max(c.b, 0.01) < 3.0);
  if (line > 0.5) { gl_FragColor = vec4(ink > 0.5 ? inkA : pen, 1.0);
    #include <colorspace_fragment>
    return; }
  float l = dot(N, key); float lit = cutAt(l, face ? -0.34 : hair ? -0.42 : -0.34);
  // the tailor's drawing: folds as one flat tone, seams and ribbing as thin lines
  float seam = 0.0; if (kind < 0.5 && !skin && vOne.a > 0.5) { lit *= 1.0 - cutAt(t.r, 0.5); seam = cutAt(t.g, 0.5); if (lumi(c) < 0.05) c = c * 1.45 + 0.004; }
  lit = 1.0; // nothing on a character is shaded by a light: shadows are drawn in the last pass
  vec3 o = c * (feature ? vec3(1.0) : mix(skin ? skinShade : shade, vec3(1.0), lit)) * keyColor;
  o = mix(o, o * vec3(0.42, 0.40, 0.46), seam);
  if (face && ink < 0.5) { float y = dot(vP - headAt, headY); float x = dot(vP - headAt, headX); o = mix(o, o * vec3(0.50, 0.40, 0.50), gloom * step(-0.052 + 0.10 * abs(x - 0.01) + 0.012 * tooth(x * 22.0), y)); }
  if (face && !feature && ink < 0.5) { vec2 q = vec2(abs(dot(vP - headAt, headX)) - 0.044, dot(vP - headAt, headY) + 0.012); o *= mix(vec3(1.0), vec3(1.0, 0.72, 0.68), 0.55 * exp(-dot(q / vec2(0.020, 0.011), q / vec2(0.020, 0.011)))); } // warm cheeks
  if (!face && kind < 2.5 && ink < 0.5) { vec3 b = vBind; float x = abs(b.x); float sh = 0.0; float ln = 0.0; vec3 tone = shade; bool front = b.z < 0.02; float thin = mix(0.55, 1.0, small);
    if (part > 7.5) { float s = x - 0.058; o = vec3(0.050, 0.048, 0.066); tone = vec3(0.46, 0.44, 0.54); sh = max(step(s, -0.022 + 0.022 * tooth(b.y * 3.1 + 0.2)), step(1.075 + 0.030 * tooth(b.x * 8.0), b.y));
      vec2 p = vec2(s, b.y); float up = b.x > 0.0 ? 0.0 : 0.03; ln = max(max(fold_(p, vec2(0.050, 0.70 - up), vec2(-0.010, 0.665 - up), 0.0060 * thin), fold_(p, vec2(0.050, 0.615 - up), vec2(0.0, 0.64 - up), 0.0055 * thin)), max(fold_(p, vec2(-0.045, 1.02), vec2(0.045, 1.055), 0.0055 * thin), fold_(p, vec2(0.045, 0.17 + up), vec2(-0.015, 0.145 + up), 0.0055 * thin))); }
    else if (part > 6.5) { tone = skinShade; sh = x > 0.20 && x < 0.60 ? step(vUnder, -0.15) : 0.0; }
    else if (kind > 1.5) { o *= vec3(0.80, 0.83, 0.90); tone = vec3(0.58, 0.62, 0.78); float a = atan(b.x, -b.z) * 5.5; float len = 0.004 + 0.013 * hash_(floor(a)) * step(0.30, hash_(floor(a) + 7.0)); float in_ = tooth(a); o = mix(o, vec3(0.93, 0.94, 0.97) * keyColor, step(abs(b.y - 1.838 - 0.006 * sin(a)), len * (1.0 - in_ * in_))); sh = step(0.030 + 0.030 * tooth(b.y * 16.0), b.z) * step(b.y, 1.835 + 0.02 * tooth(b.x * 14.0)); }
    else if (part < 0.5) { tone = vec3(0.60, 0.58, 0.70); if (x > 0.165) sh = step(vUnder, -0.05); else { sh = step(0.050 + 0.024 * tooth(b.y * 4.6) + 0.9 * max(b.y - 1.40, 0.0), b.x); if (lumi(c) < 0.2) ln = max(fold_(b.xy, vec2(-0.115, 1.20), vec2(-0.045, 1.225), 0.0055 * thin), fold_(b.xy, vec2(-0.115, 1.25), vec2(-0.065, 1.262), 0.0050 * thin)); } }
    o = mix(o, o * tone, sh); if (front) o = mix(o, o * 0.30, ln); }
  float edge = 1.0 - max(dot(N, V), 0.0);
  vec3 F = fire - vP; float warm = max(dot(N, normalize(F)), 0.0) / (1.0 + dot(F, F) * 9.0);
  if (!feature && glow > 0.0) o = mix(o, min(c * 0.8 + 0.12, 1.0) * fireColor, cutAt(warm, 0.42) * glow);
  // The nose and the closed mouth are pen marks in the face's own picture.
  if (face && ink < 0.5) o = mix(o, pen, cutAt(-lumi(t.rgb) / max(lumi(c), 0.02), -0.50));
  if (ink > 0.5) { float w = lit; if (feature) w = cutAt(lumi(c), 0.42); if (lumi(c) < 0.10 && !feature) w = cutAt(edge, 0.55) * cutAt(dot(N, rimDir), 0.0); o = mix(inkA, inkB, w); }
  gl_FragColor = vec4(o, t.a);
  #include <colorspace_fragment>
}`;
const brush = `
varying vec2 at; uniform sampler2D color; uniform vec2 px;
float h_(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float n_(vec2 p) { vec2 i = floor(p); vec2 f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(h_(i), h_(i + vec2(1.0, 0.0)), f.x), mix(h_(i + vec2(0.0, 1.0)), h_(i + 1.0), f.x), f.y); }
// Turns the set into a painting: the calmest of four patches wins (brush dabs, edges stay), straight edges wobble a little, tones fall into a few steps.
void main() {
  vec4 best = vec4(0.0); float calm = 1e9; vec2 g = at / px; vec2 wob = (vec2(n_(g / 46.0), n_(g / 46.0 + 31.0)) - 0.5) * 3.0 + (vec2(n_(g / 13.0), n_(g / 13.0 + 17.0)) - 0.5) * 1.0; vec2 c0 = at + wob * px;
  float turn = n_(g / 90.0) * 6.283; float R = 5.2 * (0.75 + 0.5 * n_(g / 60.0 + 5.0));
  for (int q = 0; q < 6; q++) { vec4 m = vec4(0.0); vec3 v = vec3(0.0); float w = 0.0; // round dabs: six slices of a circle, turned a little from place to place
    for (int k = 0; k < 20; k++) { float r = sqrt((float(k) + 0.3) / 20.0) * R; float a = turn + float(q) * 1.0472 + (fract(float(k) * 0.618) - 0.5) * 1.35; vec4 c = texture2D(color, c0 + vec2(cos(a) * 1.35, sin(a) * 0.85) * r * px); float h = 1.0 - 0.5 * r / R; m += c * h; v += c.rgb * c.rgb * h; w += h; }
    m /= w; v = abs(v / w - m.rgb * m.rgb); float n = v.r + v.g + v.b; if (n < calm) { calm = n; best = m; } }
  vec3 o = best.rgb / max(best.a, 0.001); float l = pow(max(dot(o, vec3(0.3, 0.59, 0.11)), 1e-5), 0.4545); float k = l * 13.0; float st = (floor(k) + smoothstep(0.35, 0.65, fract(k))) / 13.0;
  o *= pow(mix(l, st, 0.40) / l, 2.2); o = pow(o, vec3(1.22)) * 1.12; o = mix(vec3(dot(o, vec3(0.3, 0.59, 0.11))), o, 1.16); o *= 0.985 + 0.03 * n_(g / vec2(5.0, 2.6));
  vec4 c = texture2D(color, at); gl_FragColor = c.a < 0.5 ? c : vec4(max(o, 0.0) * c.a, c.a);
}`;
// The last pass: inner ink lines, sharp down-sampling, glow, grade, grain. Every frame goes through it.
// Where the pen goes: outlines, and inner lines where one thing passes in front of another.
const trace = `
varying vec2 at; uniform sampler2D info; uniform vec2 px; uniform float nib;
vec4 I(vec2 o) { return texture2D(info, at + o * px); }
void main() {
  vec4 m = I(vec2(0.0)); float a = floor(m.a * 256.0 + 0.5); float unit = 1.0 / (px.y * 2160.0); float e = 0.0; float mz = a < 0.5 ? 1e4 : m.b; vec2 s_ = at * vec2(21.0, 12.0); float press = 0.5 + 0.25 * (sin(s_.x + 1.7 * sin(s_.y * 0.8)) + sin(s_.y * 1.3 + 1.4 * sin(s_.x * 0.7 + 2.0)));
  for (int j = 1; j <= 10; j++) for (int k = 0; k < 16; k++) { float t = (float(k) + 0.5 * mod(float(j), 2.0)) * 0.3927; float d = float(j); vec4 n = I(vec2(cos(t), sin(t)) * d * unit); float b = floor(n.a * 256.0 + 0.5);
    bool town = b > 199.5 && b < 221.5; if (b < 0.5 || b == 30.0 || (town && (a == b || (a > 0.5 && a < 199.5) || a > 221.5)) || n.b >= mz + 0.003 || (n.b > mz - 0.003 && b <= a)) continue; float gap = mz - n.b; float w = 0.0;
    bool ha = a == 2.0 || (a > 30.5 && a < 35.5); bool hb = b == 2.0 || (b > 30.5 && b < 35.5);
    if (town) w = 0.0; else if (a != b && ha && hb) w = a > 2.5 && b > 2.5 ? 0.62 : 0.62 * smoothstep(0.007, 0.012, gap); else if (a > 9.5 && a < 29.5 && b > 9.5 && b < 29.5) w = a == b ? smoothstep(0.012, 0.020, gap) : smoothstep(0.002, 0.005, gap); else if (a == b) w = b < 39.5 ? smoothstep(0.030, 0.060, gap) : 0.0; else if (a > 39.5 && a < 199.5 && b > 39.5 && b < 199.5) w = 0.72 * smoothstep(0.010 + 0.083 * (1.0 - nib), 0.022 + 0.117 * (1.0 - nib), gap); else if (a < 2.5 && a > 0.5 && b < 2.5) w = smoothstep(0.012, 0.03, gap); else w = 0.85;
    if ((a == 1.0 && b == 36.0) || (a == 36.0 && b == 1.0)) w = 0.8 * smoothstep(0.001, 0.004, gap); else if ((b == 1.0 || b == 36.0) && a != b) w = 0.95 * (a == 2.0 ? smoothstep(0.004, 0.012, gap) : 1.0);
    if ((a < 0.5 || a > 199.5) && a < 222.5 && (b < 199.5 || b > 222.5)) w = 0.95;
    w *= mix(0.97, 0.72 + 0.50 * press, (nib - 0.7) / 0.3);
    if (w > 0.05) e = max(e, smoothstep(4.3 * w + 0.7, 4.3 * w - 0.7, d)); }
  if (a > 0.5 && a < 199.5 && a != 30.0) for (int k = 0; k < 8; k++) { float t = float(k) * 0.785; float b = floor(I(vec2(cos(t), sin(t)) * 1.5 * unit).a * 256.0 + 0.5); if (b < 0.5 || b > 199.5) e = 1.0; }
  gl_FragColor = vec4(e, e, 0.0, 1.0);
}`;
const last = `
varying vec2 at; uniform sampler2D color; uniform sampler2D info; uniform vec2 px; uniform float seed; uniform float small; uniform float blur; uniform vec2 moonward; uniform vec3 ambient_; uniform float bloom; uniform float ink; uniform vec3 tint; uniform vec3 pen; uniform vec3 inkA; uniform vec3 skinShade; uniform vec3 skinLit; uniform vec2 drop; uniform float rich; uniform sampler2D traced; uniform sampler2D raw; uniform vec3 washA; uniform vec3 washB; uniform float spread;
float lumi(vec3 c) { return dot(c, vec3(0.3, 0.59, 0.11)); }
vec4 I(vec2 o) { return texture2D(info, at + o * px); }
vec3 srgb(vec3 c) { return mix(c * 12.92, 1.055 * pow(max(c, vec3(0.0)), vec3(1.0 / 2.4)) - 0.055, step(0.0031308, c)); }
void main() {
  // The pen line is smoothed as a shape, so ends and corners come out round and never jagged; fills are only softened.
  float self = floor(I(vec2(0.0)).a * 256.0 + 0.5); bool cel = self > 0.5 && (self < 199.5 || self > 222.5); vec4 c = vec4(0.0); vec2 e = vec2(0.0); float all = 0.0; float near_ = 0.0;
  for (int y = -3; y <= 3; y++) for (int x = -3; x <= 3; x++) { vec2 o = vec2(float(x), float(y)); float w = exp(-dot(o, o) / 3.2); e += texture2D(traced, at + o * px).rg * w; all += w; float v = exp(-dot(o, o) / 1.9); if (abs(o.x) < 2.5 && abs(o.y) < 2.5) { c += (cel ? texture2D(raw, at + o * px) : texture2D(color, at + o * px)) * v; near_ += v; } }
  e /= all; e = smoothstep(vec2(0.20), vec2(0.74), e); c /= near_; float mine = floor(I(vec2(0.0)).a * 256.0 + 0.5); if (ink < 0.5 && (mine < 0.5 || (mine > 199.0 && mine < 222.0))) { vec4 b = c; for (int i = 0; i < 40; i++) { float a = float(i) * 2.39996; vec2 o = vec2(cos(a), sin(a)) * sqrt(float(i) + 0.5) * (0.02 + 0.42 * blur); float w = I(o).a * 256.0; b += (w < 0.5 || (w > 199.0 && w < 222.0)) ? texture2D(color, at + o * px) : c; } c = b / 41.0; } float mark = e.r; float pens = e.g;
  // The line takes a darker tone of the paint beside it.
  vec3 line_ = pen; bool near2 = false; if (mark > 0.0 && ink < 0.5) { vec4 t = vec4(0.0); for (int i = 0; i < 24; i++) { if (i == 8 && t.a > 0.5) break; float a = float(i) * 0.785; vec2 o = vec2(cos(a), sin(a)) * (i < 8 ? 7.0 : i < 16 ? 4.0 : 2.0); float who = I(o).a; if (who > 0.002 && who < 0.9 && (who * 256.0 < 199.5 || who * 256.0 > 221.5)) t += vec4(texture2D(raw, at + o * px).rgb, 1.0); } near2 = t.a > 0.5; if (near2) line_ = mix(pen, t.rgb / t.a * vec3(0.20, 0.13, 0.17), 0.70) ; }
  vec3 o = c.a > 0.001 ? c.rgb / c.a : vec3(0.0); vec4 me = I(vec2(0.0)); float who = floor(me.a * 256.0 + 0.5);
  if (who == 36.0) who = 1.0;
  if (!near2 && mark > 0.0) line_ = c.a < 0.5 ? pen * 1.6 : o * vec3(0.40, 0.34, 0.38);
  if (ink < 0.5 && (who == 1.0 || who == 2.0)) { float hit = 0.0; for (int i = 0; i < 4; i++) { vec2 j = vec2(float(i) - 1.5) * 0.5; float up = floor(I(drop * (who == 1.0 ? 1.0 : 2.6) + j).a * 256.0 + 0.5); hit += (who == 1.0 ? step(40.0, up) * step(up, 200.0) : ((up == 1.0 || up == 36.0) ? 1.0 : 0.0)) * 0.25; }
    o = mix(o, o * skinShade, hit); }
  if (ink < 0.5 && who > 9.5 && who < 29.5) { float hit = 0.0; for (int i = 0; i < 4; i++) { vec4 u = I(drop * 0.9 + (float(i) - 1.5) * 0.5); float up = floor(u.a * 256.0 + 0.5); hit += (up > 9.5 && up < 29.5 && up != who) ? 0.25 * smoothstep(0.003, 0.006, me.b - u.b) : 0.0; } o = mix(o, o * vec3(0.58, 0.58, 0.70), hit); }
  if (ink < 0.5 && small < 0.5 && who > 39.5 && who < 199.5) { float hit = 0.0; for (int i = 0; i < 4; i++) { vec2 j = vec2(float(i) - 1.5) * 0.6; vec4 u = I(drop * 1.5 + j.xy); float up = floor(u.a * 256.0 + 0.5); hit += (up > 39.5 && up < 199.5 && up != who) ? 0.25 * smoothstep(0.0125, 0.0150, me.b - u.b) : 0.0; } o = mix(o, o * vec3(0.60, 0.66, 0.80), hit); }
  if (ink < 0.5 && who > 222.5) { float hit = 0.0; for (int i = 0; i < 4; i++) { vec4 u = I(drop * 2.0 + (float(i) - 1.5) * 0.6); float up = floor(u.a * 256.0 + 0.5); hit += (up > 0.5 && up < 199.5) || (up > 222.5 && up != who) ? 0.25 * smoothstep(0.02, 0.05, me.b - u.b) : 0.0; } o = mix(o, o * vec3(0.62, 0.60, 0.72), hit); }
  o = mix(o, ink > 0.5 ? inkA : line_, ink > 0.5 ? pens : mark); c.a = max(c.a, pens); if (cel && ink < 0.5) { o *= ambient_; if (dot(moonward, moonward) > 0.1) { float open_ = 0.0; for (int i = 0; i < 4; i++) { float n = I(moonward * (0.55 + 0.18 * float(i))).a * 256.0; open_ += (n < 0.5 || (n > 199.5 && n < 221.5)) ? 0.25 : 0.0; } o = mix(o, o * vec3(2.3, 1.45, 1.0) + vec3(0.075, 0.022, 0.006), 0.85 * smoothstep(0.45, 0.8, open_)); } } // the moon catches the edge that faces it
  o = srgb(o); if (ink < 0.5) o = mix(vec3(lumi(o)), o, rich) * tint;
  if (ink < 0.5) { vec3 g = vec3(0.0); for (int i = 0; i < 22; i++) { float a = float(i) * 2.39996; vec4 t = texture2D(color, at + vec2(cos(a), sin(a)) * sqrt(float(i) + 0.5) * 13.0 * px); g += max(srgb(t.rgb) - 0.52, 0.0); } g /= 22.0; o = 1.0 - (1.0 - o) * (1.0 - g * spread); vec3 wash = mix(washB, washA, smoothstep(0.0, 1.0, at.y + 0.25 * (at.x - 0.5))); o *= wash; }
  gl_FragColor = vec4(clamp(o, 0.0, 1.0) * c.a, c.a);
}`;
// The finished picture is made at double size too, then shrunk with a soft round brush: every edge gets true in-between tones.
const shrink = `
varying vec2 at; uniform sampler2D done; uniform vec2 px;
void main() { vec4 c = vec4(0.0); float n = 0.0; for (int y = 0; y < 4; y++) for (int x = 0; x < 4; x++) { vec2 o = vec2(float(x), float(y)) - 1.5; float w = exp(-dot(o, o) / 1.5); c += texture2D(done, at + o * px) * w; n += w; } gl_FragColor = c / n; }`;
// The few real colors of a picture, and where its soft shading was dark.
function repaint(image, most) {
  const w = most === 1 ? 64 : Math.min(768, image.width); const h = Math.round(w * image.height / image.width); const cv = new OffscreenCanvas(w, h); const x = cv.getContext("2d", { willReadFrequently: true });
  x.drawImage(image, 0, 0, w, h); const d = x.getImageData(0, 0, w, h); const a = d.data; const groups = [];
  const like = (r, g, b, k) => { const l = r + g + b + 150; const m = k.r + k.g + k.b + 150; const c = Math.abs((r + 20) / l - (k.r + 20) / m) + Math.abs((g + 20) / l - (k.g + 20) / m) + Math.abs((b + 20) / l - (k.b + 20) / m); return c * 5 + Math.max(0, Math.abs(Math.log(l / m)) - 0.42) * 2.2; };
  for (let i = 0; i < a.length; i += 4 * (most === 1 ? 3 : 41)) { if (a[i + 3] < 128) continue; let best = null; let far = 0.62; for (const k of groups) { const v = like(a[i], a[i + 1], a[i + 2], k); if (v < far) { far = v; best = k; } }
    if (!best) { best = { r: a[i], g: a[i + 1], b: a[i + 2], all: [] }; groups.push(best); } best.all.push([a[i], a[i + 1], a[i + 2]]); }
  const total = groups.reduce((n, k) => n + k.all.length, 0); groups.sort((p, q) => q.all.length - p.all.length); const keep = groups.filter((k, i) => i < most && k.all.length > total * 0.006);
  for (const k of keep) { k.all.sort((p, q) => p[0] + p[1] + p[2] - q[0] - q[1] - q[2]); const at = k.all[Math.floor(k.all.length * 0.68)]; [k.r, k.g, k.b] = at; }
  const fold = new Uint8Array(w * h * 4); const known = new Uint8Array(32768);
  for (let i = 0; i < a.length; i += 4) { const q = (a[i] >> 3) << 10 | (a[i + 1] >> 3) << 5 | a[i + 2] >> 3; if (!known[q]) { let far = 99; keep.forEach((k, n) => { const v = like(a[i], a[i + 1], a[i + 2], k); if (v < far) { far = v; known[q] = n + 1; } }); } const best = keep[known[q] - 1];
    const m = (a[i] + a[i + 1] + a[i + 2] + 12) / (best.r + best.g + best.b + 12); fold[i] = Math.min(255, m * 200); fold[i + 3] = 255; a[i] = best.r; a[i + 1] = best.g; a[i + 2] = best.b; a[i + 3] = 255; }
  if (most > 1) for (let pass = 0; pass < 2; pass++) for (const [n, m, step, jump] of [[h, w, 4, w * 4], [w, h, w * 4, 4]]) { const R = 12; const row = new Uint8Array(m); for (let y = 0; y < n; y++) { let sum = 0; for (let k = 0; k < m; k++) row[k] = fold[y * jump + k * step]; for (let k = -R; k < m; k++) { if (k + R < m) sum += row[k + R]; if (k - R - 1 >= 0) sum -= row[k - R - 1]; if (k >= 0) fold[y * jump + k * step] = sum / (Math.min(k + R, m - 1) - Math.max(k - R, 0) + 1); } } }
  const tex = (data, space) => { const t = new THREE.DataTexture(data, w, h, THREE.RGBAFormat); t.colorSpace = space; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = 8; t.needsUpdate = true; return t; };
  return { plain: tex(new Uint8Array(a.buffer), THREE.SRGBColorSpace), fold: tex(fold, THREE.NoColorSpace), colors: keep.map((k) => [k.r, k.g, k.b]) };
}
/*PLACE*/
/*FOE*/
/*KIT*/
async function character(bytes, common) {
  const gltf = await new GLTFLoader().parseAsync(bytes, ""); const json = gltf.parser.json; const ext = json.extensions || {};
  const old = ext.VRM; const now = ext.VRMC_vrm; const root = gltf.scene; const bones = {};
  const list = old ? old.humanoid.humanBones.map((b) => [b.bone, b.node]) : Object.entries(now.humanoid.humanBones).map(([k, b]) => [k, b.node]);
  for (const [name, node] of list) bones[name] = await gltf.parser.getDependency("node", node);
  root.updateMatrixWorld(true);
  const flip = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), old ? Math.PI : 0); const rest = {};
  for (const [name, b] of Object.entries(bones)) { const parent = b.parent.getWorldQuaternion(new THREE.Quaternion()); rest[name] = { parent, world: b.getWorldQuaternion(new THREE.Quaternion()).invert(), local: b.quaternion.clone(), at: b.position.clone() }; }
  const meshes = []; root.traverse((o) => { if (o.isMesh) meshes.push(o); });
  const middle = bones.head.getWorldPosition(new THREE.Vector3()); middle.y += 0.09; for (const o of meshes) { const a = o.geometry.attributes; o.geometry.setAttribute('round_', a._round || a.normal); o.geometry.setAttribute('one', a._flat || new THREE.BufferAttribute(new Float32Array(a.position.count * 4).fill(-1), 4)); } let lock = 40; const paint = new Map(); const uniforms_ = []; const hulls = []; const drops = [];
  for (const mesh of meshes) {
    const m = mesh.material; mesh.userData.was = m.name; const name = m.name.toLowerCase(); mesh.frustumCulled = false;
    const kind = /eye(iris|white|high|extra|lash|line)|brow|mouth/.test(name) ? 3 : /face/.test(name) ? 1 : /hair/.test(name) ? 2 : 0;
    const isSkin = /body.*skin/.test(name); const id = kind === 1 ? 1 : isSkin ? 2 : kind === 2 ? lock++ : kind === 3 ? 30 : 3 + (uniforms_.indexOf(name) < 0 ? uniforms_.push(name) - 1 : uniforms_.indexOf(name));
    if (kind < 2.5 && !paint.has(m.map)) paint.set(m.map, repaint(m.map.image, kind === 0 && !isSkin ? 5 : 1)); const flat_ = paint.get(m.map);
    const make = (line) => new THREE.ShaderMaterial({ vertexShader: vert, fragmentShader: frag, transparent: !line && m.transparent, depthWrite: line > 0 || !m.transparent, side: line ? THREE.BackSide : /hair|cloth/.test(name) ? THREE.DoubleSide : m.side,
      uniforms: { ...common, map: { value: m.map }, cut: { value: m.alphaTest || (m.transparent ? 0.02 : 0) }, id: { value: id }, plain: { value: flat_?.plain || null }, fold: { value: flat_?.fold || null }, iris: { value: new THREE.Color('#3f62b8') }, part: { value: /iris/.test(name) ? 1 : /brow/.test(name) ? 2.3 : /lash/.test(name) ? 1.9 : /line/.test(name) ? 2 : /white/.test(name) ? 3 : /mouth/.test(name) ? 4 : /high|extra/.test(name) ? 5 : /shoe/.test(name) ? 6 : isSkin ? 7 : /bottom/.test(name) ? 8 : 0 }, kind: { value: kind }, cloth: { value: /tops/.test(name) ? 1 : /accessory/.test(name) ? 2 : /bottom/.test(name) ? 3 : 0 }, line: { value: line } }, ...(/iris/.test(name) ? { polygonOffset: true, polygonOffsetFactor: 0, polygonOffsetUnits: -500 } : /lash|eyeline/.test(name) ? { polygonOffset: true, polygonOffsetFactor: 0, polygonOffsetUnits: -700 } : {}) });
    const drop = mesh.clone(); drop.material = new THREE.ShaderMaterial({ vertexShader: 'uniform vec3 key;\n' + vert.replace(/gl_Position ?= ?projectionMatrix ?\* ?viewMatrix ?\* ?w;/, 'w.xyz -= key * (w.y - 0.006) / key.y; vP = w.xyz; gl_Position = projectionMatrix * viewMatrix * w;'), fragmentShader: 'uniform vec3 floorShade; uniform float info; varying vec3 vP; void main() { if (info > 0.5 || abs(vP.x) > 11.9 || abs(vP.z) > 9.8) discard; gl_FragColor = vec4(floorShade, 1.0);\n#include <colorspace_fragment>\n}', side: THREE.DoubleSide, uniforms: { ...common, line: { value: 0 }, flatHead: { value: 0 } } }); if (mesh.isSkinnedMesh) drop.bind(mesh.skeleton, mesh.bindMatrix); drop.frustumCulled = false; if (kind < 2.5) { mesh.parent.add(drop); drops.push(drop); }
    mesh.material = make(0); mesh.renderOrder = kind === 3 ? 2 : 0;
  }
  const body = meshes.find((o) => /body.*skin/i.test(o.userData.was)); if (body) for (const o of meshes) if (/face.*skin/i.test(o.userData.was)) o.material.uniforms.plain.value = body.material.uniforms.plain.value;
  hulls.forEach((o) => { o.visible = false; });
  const faces = {}; const parts = (node) => { const all = []; node.traverse((o) => { if (o.isMesh && o.morphTargetInfluences) all.push(o); }); return all; };
  if (old) for (const g of old.blendShapeMaster.blendShapeGroups) faces[g.name.toLowerCase()] = g.binds.map((b) => ({ on: meshes.filter((o) => gltf.parser.associations.get(o)?.meshes === b.mesh), index: b.index, weight: b.weight / 100 }));
  else for (const [k, g] of Object.entries({ ...now.expressions?.preset, ...now.expressions?.custom })) faces[k.toLowerCase()] = await Promise.all((g.morphTargetBinds || []).map(async (b) => ({ on: parts(await gltf.parser.getDependency("node", b.node)), index: b.index, weight: b.weight })));
  for (const o of meshes) for (const [k, index] of Object.entries(o.morphTargetDictionary || {})) (faces[k.replace(/^.*Fcl_/, '').toLowerCase()] ||= []).push({ on: [o], index, weight: 1 });
  const holder = new THREE.Group(); root.quaternion.copy(flip); holder.add(root);
  const e = new THREE.Euler(); const q = new THREE.Quaternion(); const flat = flip.clone().invert();
  const chains = []; const walk = (b, n) => { chains.push({ b, n, parent: b.parent.getWorldQuaternion(new THREE.Quaternion()), local: b.quaternion.clone() }); b.children.forEach((c) => c.isBone && walk(c, n + 1)); };
  root.quaternion.identity(); root.updateMatrixWorld(true);
  if (old) for (const grp of old.secondaryAnimation.boneGroups) for (const b of grp.bones) walk(await gltf.parser.getDependency("node", b), 1);
  root.quaternion.copy(flip);
  return { holder, bones, faces, meshes, hulls, drops,
    wind(time, force, fore = 0, side = 0) { for (const [i, c] of chains.entries()) { const k = c.n * force; const g = Math.min(c.n, 3) * .10; e.set(-fore * g + (0.05 + 0.10 * Math.sin(time * 9 - c.n * 0.9 + i * 0.7)) * k, 0, side * g + (0.16 + 0.10 * Math.sin(time * 11 - c.n * 1.1 + i * 0.4)) * k, "YXZ"); q.setFromEuler(e).premultiply(flat).multiply(flip); c.b.quaternion.copy(c.parent).invert().multiply(q).multiply(c.parent).multiply(c.local); } },
    facing(v, x = 0, y = 0, z = 1) { return v.set(x, y, z).applyQuaternion(flat).applyQuaternion(bones.head.getWorldQuaternion(q).multiply(rest.head.world)); },
    pose(p) {
      for (const [name, b] of Object.entries(bones)) {
        const [x, y, z] = p[name] || [0, 0, 0]; e.set(x * Math.PI / 180, y * Math.PI / 180, z * Math.PI / 180, "YXZ"); q.setFromEuler(e);
        const r = rest[name]; q.premultiply(flat).multiply(flip); b.quaternion.copy(r.parent).invert().multiply(q).multiply(r.parent).multiply(r.local);
      }
      for (const n of ['rightHand', 'leftHand', 'rightLowerArm', 'head']) bones[n].scale.setScalar(p.grow?.[n] || 1); { const k = p.long || 0; bones.rightLowerArm.scale.set(1 + k, 1 - k * .2, 1 - k * .2); }
      { const k = p.grow?.legs || 0; for (const n of ['leftUpperLeg', 'rightUpperLeg']) bones[n].scale.set(1 - k, 1 + k * .7, 1 - k); for (const n of ['leftLowerLeg', 'rightLowerLeg']) bones[n].scale.set(1 - k * 1.3, 1, 1 - k * 1.3); for (const n of ['leftFoot', 'rightFoot']) bones[n].scale.setScalar(1 / (1 - k * 1.3)); }
      for (const m of meshes) m.morphTargetInfluences?.fill(0);
      for (const [name, w] of Object.entries(p.face || {})) for (const b of faces[name.toLowerCase()] || []) for (const m of b.on) m.morphTargetInfluences[b.index] += b.weight * w;
      // Put the lowest foot on the ground.
      holder.position.set(0, 0, 0); holder.updateMatrixWorld(true); const v = new THREE.Vector3(); let low = 9;
      for (const n of ["leftToes", "rightToes", "leftFoot", "rightFoot"]) if (bones[n]) low = Math.min(low, bones[n].getWorldPosition(v).y - (n.endsWith("Foot") ? 0.09 : 0.02));
      const [x, y, z] = p.at || [0, 0, 0]; holder.position.set(x, y - low, z); holder.updateMatrixWorld(true);
    } };
}

export default async function setup(layer) {
  const renderer = new THREE.WebGLRenderer({ canvas: layer.canvas, alpha: true, antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(layer.pixelRatio); renderer.setSize(layer.width, layer.height, false);
  const v3 = (x, y, z) => ({ value: new THREE.Vector3(x, y, z) }); const col = (c) => ({ value: new THREE.Color(c) });
  const common = { view: { value: new THREE.Vector2(layer.width, layer.height) }, key: v3(0, 1, 0), keyColor: col("#fff"), shade: col("#667"), rimDir: v3(0, 0, -1), rimColor: col("#fff"), faceDir: v3(0, 0, 1), fire: v3(0, 0, 0), fireColor: col("#f60"), glow: { value: 0 }, skinShade: col('#d08a8c'), info: { value: 0 }, ink: { value: 0 }, inkA: col('#000'), inkB: col('#fff'), pen: col('#2a1a1e'), folds: { value: 0.5 }, headAt: v3(0, 0, 0), floorShade: col('#7f7690'), placeShade: col('#8d83a6'), haze: col('#e3b48f'), clock: { value: 0 }, side: { value: 0 }, fury: { value: 0 }, headX: v3(1, 0, 0), headY: v3(0, 1, 0), cut: { value: 0 }, broken: { value: 0 }, flat: { value: 1 }, look: v3(0, 0, 1), flatHead: { value: 0.85 }, small: { value: 0 }, nib: { value: 1 }, gloom: { value: 0 }, lid: { value: 0 }, brows: v3(0, 0, 0), drag: v3(0, 0, 0), flap: { value: 0 }, sink: { value: -99 }, cloth_: { value: 0 }, ambient_: col('#fff') };
  const W = Math.round(layer.width * layer.pixelRatio) * 2; const H = Math.round(layer.height * layer.pixelRatio) * 2; common.view.value.set(W, H);
  const target = (type) => { const t = new THREE.WebGLRenderTarget(W, H, { type, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter }); return t; };
  const color = target(THREE.HalfFloatType); const info = target(THREE.FloatType);
  const end = new THREE.ShaderMaterial({ vertexShader: "varying vec2 at; void main() { at = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }", fragmentShader: last, transparent: true, blending: THREE.NoBlending, depthTest: false, depthWrite: false, uniforms: { color: { value: color.texture }, info: { value: info.texture }, px: { value: new THREE.Vector2(1 / W, 1 / H) }, seed: { value: 0 }, small: common.small, blur: { value: 0 }, moonward: { value: new THREE.Vector2() }, ambient_: common.ambient_, bloom: { value: 0.5 }, ink: common.ink, tint: col("#fff"), pen: common.pen, inkA: common.inkA, skinShade: common.skinShade, skinLit: { value: new THREE.Color("#f5d5c0") }, drop: { value: new THREE.Vector2() }, rich: { value: 0.92 }, traced: { value: null }, raw: { value: color.texture }, washA: col('#fff'), washB: col('#fff'), spread: { value: 0.5 } } });
  const calm = target(THREE.HalfFloatType); const paint = new THREE.ShaderMaterial({ vertexShader: end.vertexShader, fragmentShader: brush, blending: THREE.NoBlending, depthTest: false, depthWrite: false, uniforms: { color: { value: color.texture }, px: end.uniforms.px } }); end.uniforms.color.value = calm.texture; const lines = target(THREE.UnsignedByteType); end.uniforms.traced.value = lines.texture; const pencil = new THREE.ShaderMaterial({ vertexShader: end.vertexShader, fragmentShader: trace, blending: THREE.NoBlending, depthTest: false, depthWrite: false, uniforms: { info: end.uniforms.info, px: end.uniforms.px, cut: common.cut, nib: common.nib } });
  const big = target(THREE.UnsignedByteType); const small_ = new THREE.ShaderMaterial({ vertexShader: end.vertexShader, fragmentShader: shrink, transparent: true, blending: THREE.NoBlending, depthTest: false, depthWrite: false, uniforms: { done: { value: big.texture }, px: end.uniforms.px } });
  const screen = new THREE.Scene(); screen.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), end)); const still = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); screen.children[0].frustumCulled = false;
  const scene = new THREE.Scene(); const camera = new THREE.PerspectiveCamera(40, layer.width / layer.height, 0.02, 900);
  const hero = await character(layer.models.model, common); scene.add(hero.holder); const place = rooftop(common); scene.add(place.all); const foe = umbrella(common); scene.add(foe.all); const gear = kit(common); scene.add(gear.all); const past = Array.from({ length: 9 }, () => new THREE.Vector3()); const gale_ = new THREE.Vector3(); const back_ = new THREE.Vector3(); const grip = new THREE.Quaternion(); let drape = null; const spot = foe.shade.clone(); spot.scale.set(.42, .20, 1); scene.add(spot);
  const SHOT = /*SHOT*/null/*END*/;
  const ease = { snap: (t) => 1 - (1 - t) ** 4, over: (t) => 1 + 2.2 * (t - 1) ** 3 + 1.2 * (t - 1) ** 2, fall: (t) => t ** 2.2, ease: (t) => t * t * (3 - 2 * t), line: (t) => t };
  const blend = (a, b, t) => typeof b === "number" ? (a ?? 0) + (b - (a ?? 0)) * t : Array.isArray(b) ? b.map((x, i) => blend(a?.[i], x, t)) : b && typeof b === "object" ? Object.fromEntries([...new Set([...Object.keys(a || {}), ...Object.keys(b)])].map((k) => [k, blend(a?.[k], b[k] ?? (Array.isArray(a?.[k]) ? [0, 0, 0] : typeof a?.[k] === "number" ? 0 : a?.[k]), t)])) : t < 1 ? a ?? b : b;
  const LATE = { hips: 0, spine: .10, chest: .18, upperChest: .22, neck: .2, head: .12, rightShoulder: .28, rightUpperArm: .34, rightLowerArm: .5, rightHand: .55, leftShoulder: .1, leftUpperArm: .14, leftLowerArm: .2, leftUpperLeg: 0, rightUpperLeg: .1, leftLowerLeg: .05, rightLowerLeg: .15 };
  const on = (track, t, drawn) => { let i = 0; while (i + 1 < track.length && track[i + 1].t <= t + 1e-6) i++; const a = track[i]; const b = track[i + 1]; if (!b || b.cut) return a.v; const n = b.n ?? 1; const over = drawn ? n * (b.hold ?? 1) / 24 : b.over ?? b.t - a.t; let k = over ? Math.min(1, Math.max(0, (t - (b.t - over)) / over)) : 0; if (drawn) { if (t < b.t - over - 1e-4) return a.v; k = (Math.floor(k * n + 1e-3) + 1) / (n + 1); } const f = ease[b.ease || "ease"]; if (b.chain) { const o = {}; for (const n of new Set([...Object.keys(a.v), ...Object.keys(b.v)])) { const w = (LATE[n] || 0) * b.chain; o[n] = blend({ x: a.v[n] }, { x: b.v[n] ?? (Array.isArray(a.v[n]) ? [0, 0, 0] : a.v[n]) }, f(Math.min(1, Math.max(0, (k - w) / (1 - .55 * b.chain))))).x; } return o; } return blend(a.v, b.v, f(k)); };
  // Keys are stored as changes from the key before; put the whole pose back.
  for (const track of Object.values(SHOT || {})) if (Array.isArray(track) && track[0]?.v) track.forEach((k, i) => { k.v = i ? { ...track[i - 1].v, ...k.v } : k.v; for (const n in k.v) if (k.v[n] === null) delete k.v[n]; });
  // One curve through every key of a shot: speed carries through a key and rests only where the movement turns back.
  const curve = (K, P, t) => {
    const a = P.find((x) => x != null); if (Array.isArray(a)) return a.map((_, i) => curve(K, P.map((x) => x?.[i] ?? 0), t));
    let j = 0; while (j + 1 < K.length && K[j + 1].t <= t + 1e-6) j++;
    if (a && typeof a === "object") return Object.fromEntries([...new Set(P.flatMap((x) => Object.keys(x || {})))].map((n) => [n, curve(K, P.map((x) => x?.[n] ?? 0), t)]));
    if (typeof a !== "number" || j + 1 >= K.length) return P[j];
    const d = (i) => (P[i + 1] - P[i]) / (K[i + 1].t - K[i].t);
    const m = (i) => K[i].go && i < K.length - 1 ? d(i) * K[i].go : i === 0 ? 0 : i === K.length - 1 || d(i - 1) * d(i) <= 0 ? 0 : 2 / (1 / d(i - 1) + 1 / d(i));
    const h = K[j + 1].t - K[j].t; const x = (t - K[j].t) / h; const y = 1 - x;
    return P[j] * (1 + 2 * x) * y * y + m(j) * h * x * y * y + P[j + 1] * x * x * (3 - 2 * x) - (K[j + 1].go ? 0 : m(j + 1)) * h * x * x * y;
  };
  // The body leads and the ends follow: how late each part runs, as a share of the shot's `late` seconds.
  Object.assign(LATE, { chest: .25, aim: .6, open: .7, armL: .6, armR: .5, armLBend: .9, armRBend: .8, belly: .1 });
  const FILL = { look: .5, eye: 1, scowl: 14, armLSize: 1.15, armRSize: 1.15, armLBend: [.28, -.1, -.22], armRBend: [-.28, -.1, -.22], legLBend: [.06, .05, .24], legRBend: [-.06, .05, .24], belly: [0, 0, -.08] };
  const flow = (track, t) => {
    let s = 0; let e = track.length; track.forEach((k, i) => { if (k.cut) { if (k.t <= t + 1e-6) s = i; else e = Math.min(e, i); } });
    const K = track.slice(s, e); let j = 0; while (j + 1 < K.length && K[j + 1].t <= t + 1e-6) j++;
    const n = K[j + 1]?.n; if (n) t = K[j].t + Math.floor((t - K[j].t) * 24 / n + 1e-3) * n / 24;
    const o = {}; for (const name of new Set(K.flatMap((k) => Object.keys(k.v)))) { const a = K.find((k) => k.v[name] != null)?.v[name]; const none = K[0].v.at || K[0].v.open != null ? FILL[name] : undefined; o[name] = curve(K, K.map((k) => k.v[name] ?? none ?? (Array.isArray(a) ? [0, 0, 0] : typeof a === "number" ? 0 : a)), Math.max(K[0].t, t - (LATE[name] || 0) * (K[0].late ?? .13))); }
    return o;
  };
  const was = new THREE.Vector3(); const now_ = new THREE.Vector3();
  return function draw(frame) {
    const pose = JSON.parse(frame.values.pose || "{}"); const cam = JSON.parse(frame.values.camera || "{}"); const light = JSON.parse(frame.values.light || "{}");
    // Movement is redrawn `fps` times a second: 24 unless changed.
    const fps = frame.values.fps || 24; const clock = Math.floor(frame.time * fps + 1e-4) / fps;
    if (SHOT) { Object.assign(pose, flow(SHOT.pose, clock)); Object.assign(cam, on(SHOT.camera, clock)); Object.assign(light, on(SHOT.light, clock)); }
    const twos = Math.floor(clock * (SHOT?.draw || 12) + 1e-3) / (SHOT?.draw || 12); { // hair trails the head a little, then catches up
      let from = 0; for (const k of SHOT?.pose || []) if (k.cut && k.t <= clock + 1e-6) from = k.t;
      const say = (SHOT?.talk || []).find(([a, s]) => clock >= a - 1e-4 && clock < a + s.length / 8); if (say) { const c = say[1][Math.floor((clock - say[0]) * 8 + 1e-3)]; pose.face = { ...pose.face, MTH_Down: 0, MTH_Angry: 0, A: c === 'o' ? .50 : c === 'm' ? .20 : 0 }; }
      const lid = (SHOT?.blink || []).find((a) => clock >= a - 1e-4 && clock < a + .205); if (lid !== undefined) { const k = Math.floor((clock - lid) * 24 + 1e-3); pose.face = { ...pose.face, Blink: k < 1 ? .5 : k < 3 ? 1 : .45 }; }
      // brows: [lift, tilt (+ is angry), one side higher], there in two drawings
      const B = SHOT?.brow; if (B && B[0][0] <= clock + 1e-4) { let i = 0; while (i + 1 < B.length && B[i + 1][0] <= clock + 1e-4) i++; const to = B[i][1]; const old = B[i - 1]?.[1] || to; const k = clock - B[i][0] < .04 ? .5 : 1; common.brows.value.set(...to.map((x, n) => old[n] + (x - old[n]) * k)); }
 common.lid.value = pose.face?.Blink || 0;
      hero.wind(from, 0); common.cloth_.value = SHOT?.cloth ? 1 : 0; if (SHOT?.cloth) { for (let i = past.length - 1; i > 0; i--) { hero.pose(flow(SHOT.pose, Math.max(from, clock - i * 1.25 / 24))); hero.bones.neck.getWorldPosition(past[i]); }
        const mid = new THREE.Vector3(); const old = new THREE.Vector3(); hero.pose(flow(SHOT.pose, Math.max(from, clock - 2 / 24))); hero.bones.spine.localToWorld(old.set(0, 0, .12)); const hipY = hero.bones.hips.getWorldPosition(new THREE.Vector3()); hero.pose(pose); hero.bones.spine.localToWorld(mid.set(0, 0, .12)); hero.bones.neck.getWorldPosition(past[0]);
        gale_.set(...(light.gale || [-.5, .1, .1])); const d = common.drag.value.copy(old).sub(mid).multiplyScalar(.6); if (d.length() > .13) d.setLength(.13); d.addScaledVector(gale_, .045); common.flap.value = Math.floor(clock * 12 + 1e-3) * 1.7;
        hero.facing(back_, 0, 0, -1); drape = () => gear.show(!light.alone && SHOT.cloth, past, back_, gale_, SHOT.slow ? clock - (1 - SHOT.slow[2]) * Math.max(0, Math.min(clock, SHOT.slow[1]) - SHOT.slow[0]) : clock, common.look.value, hero.bones.rightHand, light.blade ? grip.setFromEuler(new THREE.Euler(...light.blade.map((x) => x * Math.PI / 180))) : null, hero.bones.upperChest || hero.bones.chest, ['left', 'right'].map((k) => [hero.bones[k + 'UpperArm'], hero.bones[k + 'LowerArm']])); } else { gear.all.visible = false; drape = null; } if (SHOT) { hero.pose(flow(SHOT.pose, Math.max(from, clock - .125))); hero.bones.head.getWorldPosition(was); } hero.pose(pose); hero.bones.head.getWorldPosition(now_); was.sub(now_); const cap = (x) => Math.max(-1, Math.min(1, x * 3)); hero.wind(from, light.wind ?? 0.12, cap(was.dot(hero.facing(now_))), cap(was.dot(hero.facing(now_, 1, 0, 0))));
    } common.fury.value = pose.fury || 0; common.gloom.value = light.gloom || 0; common.ambient_.value.set(light.cast || '#ffffff'); spot.visible = !light.ink && !light.alone && light.place !== 0; spot.position.set(hero.holder.position.x, .03, hero.holder.position.z); hero.holder.visible = !light.alone; foe.show(SHOT?.foe ? flow(SHOT.foe, clock) : {}, !light.ink && light.place !== 0);
    { const e = SHOT ? on(SHOT.rock || [{ t: 0, v: {} }], twos) : {}; place.show({ moon: SHOT?.moon && on(SHOT.moon, twos).at, hits: SHOT?.hits, rock: e, burst: SHOT?.burst, burstAt: SHOT?.burstAt }, twos, hero.bones.rightHand.getWorldPosition(new THREE.Vector3())); common.clock.value = clock; place.solid.visible = !light.ink && light.place !== 0; hero.drops.forEach((o) => { o.visible = !light.ink && light.place !== 0; }); if (light.placeShade) common.placeShade.value.set(light.placeShade); }
    if (cam.shake) { const n = Math.floor(clock * 24); cam.at = cam.at.map((x, i) => x + cam.shake * Math.sin(n * 91.7 + i * 47.3)); cam.to = cam.to.map((x, i) => x + cam.shake * Math.sin(n * 57.1 + i * 31.9)); }
    // `on` names a bone: the camera's place and target are then counted from it.
    if (cam.on && hero.bones[cam.on]) { const b = hero.bones[cam.on].getWorldPosition(new THREE.Vector3()); cam.at = [cam.at[0] + b.x, cam.at[1] + b.y, cam.at[2] + b.z]; cam.to = [cam.to[0] + b.x, cam.to[1] + b.y, cam.to[2] + b.z]; }
    camera.fov = cam.fov || 30; camera.position.set(...(cam.at || [0, 1.1, 4]));
    // `flat`: the same framing from that many times further away, so depth hardly shows.
    const flat = cam.flat ?? SHOT?.flat ?? 1; { const to = new THREE.Vector3(...(cam.to || [0, .85, 0])); const d = to.distanceTo(camera.position); { const tall = .25 / (2 * d * Math.tan(camera.fov * Math.PI / 360)); const k = Math.max(0, Math.min(1, (.26 - tall) / .17)); common.small.value = k; common.nib.value = 1 - .30 * k; } camera.position.sub(to).multiplyScalar(flat).add(to); if (!cam.on) camera.position.y = Math.max(camera.position.y, .45); common.cut.value = d * (flat - 1); camera.near = Math.max(.02, d * (flat - 1) * .5); common.flat.value = flat; common.look.value.copy(to).sub(camera.position).normalize(); camera.fov = Math.atan(Math.tan(camera.fov * Math.PI / 360) / flat) * 360 / Math.PI; } camera.up.set(Math.sin((cam.roll || 0) * Math.PI / 180), Math.cos((cam.roll || 0) * Math.PI / 180), 0); camera.lookAt(...(cam.to || [0, 0.85, 0])); camera.updateProjectionMatrix(); drape?.(); // the cape is spread for this very camera, not the last one
    { const k = light.sketch || [-0.35, 0.80, 0.62]; common.key.value.set(...k).normalize().applyQuaternion(camera.quaternion); common.key.value.y = Math.max(common.key.value.y, .35); common.key.value.normalize(); } common.keyColor.value.set(light.keyColor || "#ffffff"); common.shade.value.set(light.shade || "#b9aeb4"); common.skinShade.value.set(light.skinShade || "#dba99f"); common.ink.value = light.ink ? 1 : 0; common.inkA.value.set(light.ink === 2 ? "#ffffff" : "#000000"); common.inkB.value.set(light.ink === 2 ? "#000000" : "#ffffff"); end.uniforms.bloom.value = 0; end.uniforms.blur.value = light.blur || 0; { const m = place.moon && light.place !== 0 && !light.ink ? place.moon.value.clone().applyQuaternion(camera.quaternion.clone().invert()) : null; const w = end.uniforms.moonward.value; if (m) { w.set(m.x + (Math.abs(m.x) < .1 ? .1 : 0), Math.max(m.y, .15)).normalize().multiplyScalar(H * (.0030 + .0045 * (1 - common.small.value))); } else w.set(0, 0); } end.uniforms.rich.value = light.rich ?? 0.92; common.pen.value.set(light.pen || "#2a1a1e"); common.folds.value = light.folds ?? 0.56; end.uniforms.tint.value.set(light.tint || "#ffffff"); end.uniforms.washA.value.set(...(light.washA || [1, 1, 1])); end.uniforms.washB.value.set(...(light.washB || [1, 1, 1])); end.uniforms.spread.value = light.spread ?? .5; end.uniforms.seed.value = Math.floor(frame.time * 24) % 97;
    common.rimDir.value.set(...(light.rim || [-0.6, 0.4, -0.8])).normalize(); common.rimColor.value.set(light.rimColor || "#9fc4ff");
    common.glow.value = light.glow || 0; common.fireColor.value.set(light.fireColor || "#ff6a1c"); hero.bones[light.fireOn || "rightHand"].getWorldPosition(common.fire.value);
    hero.facing(common.faceDir.value); hero.facing(common.headX.value, 1, 0, 0); hero.facing(common.headY.value, 0, 1, 0); hero.bones.head.getWorldPosition(common.headAt.value); common.headAt.value.addScaledVector(common.headY.value, 0.09); common.side.value = light.side === 0 ? 0 : common.headX.value.dot(camera.position.clone().sub(common.headAt.value).normalize());
    renderer.setClearColor(0x000000, 0); { const up = common.key.value.clone().applyQuaternion(camera.quaternion.clone().invert()); const tall = 0.009 * H / (2 * Math.tan(camera.fov * Math.PI / 360) * hero.bones.head.getWorldPosition(new THREE.Vector3()).distanceTo(camera.position)); end.uniforms.drop.value.set(up.x, Math.max(up.y, 0.5)).normalize().multiplyScalar(tall); }
    common.info.value = 0; renderer.setRenderTarget(color); renderer.clear(); renderer.render(scene, camera);
    screen.children[0].material = paint; renderer.setRenderTarget(calm); renderer.clear(); renderer.render(screen, still); screen.children[0].material = end;
    hero.hulls.forEach((o) => { o.visible = true; }); common.info.value = 1; renderer.setRenderTarget(info); renderer.clear(); renderer.render(scene, camera); common.info.value = 0; hero.hulls.forEach((o) => { o.visible = false; });
    screen.children[0].material = pencil; renderer.setRenderTarget(lines); renderer.clear(); renderer.render(screen, still); screen.children[0].material = end;
    renderer.setRenderTarget(big); renderer.clear(); renderer.render(screen, still); screen.children[0].material = small_; renderer.setRenderTarget(null); renderer.render(screen, still); screen.children[0].material = end;
  };
}
