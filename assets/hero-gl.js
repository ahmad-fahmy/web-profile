// Ambient gradient mesh — pemanis, bukan atraksi. Semua kegagalan = fallback diam.
const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
const canvas = document.getElementById("gl-canvas");
const hero = document.getElementById("hero");

if (!reduced && canvas && hero && window.WebGLRenderingContext) {
  try {
    const THREE = await import("three");
    init(THREE);
  } catch {
    /* CDN gagal / WebGL ditolak → gradient statis tetap tampil */
  }
}

function init(THREE) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));

  const scene = new THREE.Scene();
  const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);

  const uniforms = {
    uTime: { value: 0 },
    uMouse: { value: new THREE.Vector2(0.5, 0.5) },
  };

  const material = new THREE.ShaderMaterial({
    uniforms,
    vertexShader: /* glsl */ `
      varying vec2 vUv;
      void main() {
        vUv = uv;
        gl_Position = vec4(position, 1.0);
      }`,
    fragmentShader: /* glsl */ `
      precision highp float;
      varying vec2 vUv;
      uniform float uTime;
      uniform vec2 uMouse;

      // simplex noise 2D (Ashima / IQ public domain)
      vec3 permute(vec3 x) { return mod(((x*34.0)+1.0)*x, 289.0); }
      float snoise(vec2 v) {
        const vec4 C = vec4(0.211324865405187, 0.366025403784439,
                            -0.577350269189626, 0.024390243902439);
        vec2 i  = floor(v + dot(v, C.yy));
        vec2 x0 = v - i + dot(i, C.xx);
        vec2 i1 = (x0.x > x0.y) ? vec2(1.0, 0.0) : vec2(0.0, 1.0);
        vec4 x12 = x0.xyxy + C.xxzz;
        x12.xy -= i1;
        i = mod(i, 289.0);
        vec3 p = permute(permute(i.y + vec3(0.0, i1.y, 1.0)) + i.x + vec3(0.0, i1.x, 1.0));
        vec3 m = max(0.5 - vec3(dot(x0,x0), dot(x12.xy,x12.xy), dot(x12.zw,x12.zw)), 0.0);
        m = m*m; m = m*m;
        vec3 x = 2.0 * fract(p * C.www) - 1.0;
        vec3 h = abs(x) - 0.5;
        vec3 ox = floor(x + 0.5);
        vec3 a0 = x - ox;
        m *= 1.79284291400159 - 0.85373472095314 * (a0*a0 + h*h);
        vec3 g;
        g.x = a0.x * x0.x + h.x * x0.y;
        g.yz = a0.yz * x12.xz + h.yz * x12.yw;
        return 130.0 * dot(m, g);
      }

      void main() {
        vec2 uv = vUv;
        vec2 drift = (uMouse - 0.5) * 0.15;
        float n = snoise(uv * 1.6 + drift + vec2(uTime * 0.03, uTime * 0.02));
        float n2 = snoise(uv * 3.2 - drift + vec2(-uTime * 0.02, uTime * 0.025));
        float t = smoothstep(-0.9, 0.9, n + n2 * 0.35);

        vec3 ivory = vec3(0.980, 0.969, 0.949);  /* #FAF7F2 */
        vec3 sand  = vec3(0.929, 0.906, 0.863);  /* #EDE7DC */
        vec3 teal  = vec3(0.812, 0.890, 0.867);  /* #CFE3DD */
        vec3 col = mix(ivory, sand, smoothstep(0.0, 0.6, t));
        col = mix(col, teal, smoothstep(0.55, 1.0, t));
        gl_FragColor = vec4(col, 1.0);
      }`,
  });

  scene.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), material));

  // Mouse: lerp lambat — respons halus, bukan mengikuti kursor mentah
  const target = new THREE.Vector2(0.5, 0.5);
  addEventListener("pointermove", (e) => {
    target.set(e.clientX / innerWidth, 1 - e.clientY / innerHeight);
  }, { passive: true });

  const resize = () => {
    renderer.setSize(hero.clientWidth, hero.clientHeight, false);
  };
  addEventListener("resize", resize, { passive: true });
  resize();

  // Pause saat tab tak aktif atau hero keluar viewport
  let heroVisible = true;
  new IntersectionObserver(([e]) => { heroVisible = e.isIntersecting; })
    .observe(hero);

  let firstFrame = true;
  const clock = new THREE.Clock();
  renderer.setAnimationLoop(() => {
    if (document.hidden || !heroVisible) return;
    uniforms.uTime.value = clock.getElapsedTime();
    uniforms.uMouse.value.lerp(target, 0.03);
    renderer.render(scene, camera);
    if (firstFrame) {
      firstFrame = false;
      canvas.style.opacity = "1";
    }
  });
}