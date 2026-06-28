# 代码模式

本文件保存 Motion Director 默认横版 HTML 视觉叙事常用的代码模式。按页面语义选择性复用，不要把所有模式都塞进每一页。

## 1. 基础骨架

```html
<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Motion Director HTML 演示</title>
  <style>
    :root{
      --bg:#050a14;
      --ink:#f7fbff;
      --muted:#cfe0ef;
      --cyan:#55c8ff;
      --green:#62dfa2;
      --amber:#ffd166;
      --rose:#ff6f91;
      --violet:#b99cff;
      --soft:rgba(247,251,255,.94);
      --line:rgba(151,208,255,.26);
    }
    *{box-sizing:border-box}
    html,body{
      width:100%;height:100%;margin:0;overflow:hidden;
      background:#020711;
      font-family:system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI","Microsoft YaHei",sans-serif;
    }
  </style>
</head>
<body>
  <main id="stage" data-composition-id="motion-director-deck" data-width="1920" data-height="1080" data-duration="120">
    <div class="ambient" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span><span></span></div>
  </main>
  <script>
    const slides = [];
  </script>
</body>
</html>
```

## 2. 舞台背景与边框

```css
#stage{
  position:relative;
  width:1920px;
  height:1080px;
  overflow:hidden;
  transform-origin:top left;
  color:var(--ink);
  background:
    radial-gradient(circle at 12% 16%,rgba(85,200,255,.24),transparent 30%),
    radial-gradient(circle at 78% 14%,rgba(255,111,145,.20),transparent 32%),
    radial-gradient(circle at 82% 84%,rgba(98,223,162,.18),transparent 34%),
    linear-gradient(118deg,#102a49 0%,#050a14 53%,#091d2c 100%);
}
#stage:before{
  content:"";
  position:absolute;inset:0;z-index:0;
  background-image:
    linear-gradient(rgba(151,208,255,.06) 1px,transparent 1px),
    linear-gradient(90deg,rgba(151,208,255,.06) 1px,transparent 1px);
  background-size:74px 74px;
  animation:gridDrift 34s linear infinite;
}
#stage:after{
  content:"";
  position:absolute;inset:28px;z-index:20;pointer-events:none;
  border-radius:38px;
  border:1px solid rgba(255,255,255,.28);
  box-shadow:
    inset 0 0 0 1px rgba(85,200,255,.18),
    inset 0 0 76px rgba(85,200,255,.12),
    0 0 94px rgba(85,200,255,.14);
}
.ambient{position:absolute;inset:0;z-index:1;pointer-events:none}
.ambient span{
  position:absolute;width:8px;height:8px;border-radius:50%;
  background:var(--cyan);
  box-shadow:0 0 24px rgba(85,200,255,.82);
  animation:particleFloat 8s ease-in-out infinite;
}
.ambient span:nth-child(1){left:12%;top:72%;animation-delay:-1s}
.ambient span:nth-child(2){left:32%;top:13%;background:var(--amber);animation-delay:-2.8s}
.ambient span:nth-child(3){left:50%;top:84%;background:var(--green);animation-delay:-4.4s}
.ambient span:nth-child(4){left:76%;top:16%;background:var(--rose);animation-delay:-6s}
.ambient span:nth-child(5){left:89%;top:64%;animation-delay:-3.2s}
.ambient span:nth-child(6){left:58%;top:42%;background:var(--violet);animation-delay:-5.2s}
@keyframes gridDrift{to{background-position:74px 74px}}
@keyframes particleFloat{0%,100%{transform:translateY(0);opacity:.52}50%{transform:translateY(-34px);opacity:1}}
```

## 3. 标准页面布局

```css
.slide{position:absolute;inset:0;z-index:3;display:none;overflow:hidden}
.slide.active{display:block;animation:slideIn .58s ease both}
.content{
  position:relative;z-index:4;
  display:grid;
  grid-template-columns:720px 1fr;
  gap:66px;
  width:100%;height:100%;
  padding:126px 126px 100px;
}
.copy{align-self:center;transform:translateY(-110px)}
.kicker{
  display:inline-grid;place-items:center;
  min-width:138px;height:54px;padding:0 26px;margin-bottom:28px;
  border:1px solid rgba(151,208,255,.36);
  border-radius:999px;
  color:#e9f7ff;background:rgba(85,200,255,.08);
  box-shadow:inset 0 0 28px rgba(85,200,255,.08);
  font-size:24px;font-weight:930;
}
h1{margin:0;font-size:76px;line-height:1.04;letter-spacing:0;font-weight:980}
.hero h1{font-size:92px;line-height:.98}
.accent{color:var(--cyan);white-space:nowrap}
.green{color:var(--green);white-space:nowrap}
.hot{color:var(--amber);white-space:nowrap}
.rose{color:var(--rose);white-space:nowrap}
.visual{position:relative;min-height:780px}
.ghost{
  position:absolute;right:-58px;bottom:-6px;z-index:1;
  color:rgba(244,248,255,.055);
  font-size:138px;line-height:.88;font-weight:980;
  pointer-events:none;
}
.ghost:before{content:attr(data-word)}
.slide.active .kicker{animation:slideRight .54s ease .12s both}
.slide.active h1{animation:riseIn .66s cubic-bezier(.16,1,.3,1) .24s both}
.slide.active .visual{animation:visualIn .7s ease .32s both}
@keyframes slideIn{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:translateY(0)}}
@keyframes slideRight{from{opacity:0;transform:translateX(-34px)}to{opacity:1;transform:translateX(0)}}
@keyframes riseIn{from{opacity:0;transform:translateY(42px);filter:blur(10px)}to{opacity:1;transform:translateY(0);filter:blur(0)}}
@keyframes visualIn{from{opacity:0;transform:translateY(28px) scale(.98);filter:blur(8px)}to{opacity:1;transform:translateY(0) scale(1);filter:blur(0)}}
```

## 4. 精致浏览器 / HTML 页面模型

用于表现 HTML 页面、项目网站、报告页面、后台面板或生成后的页面成品。

```html
<div class="browser-demo">
  <div class="browser-dots"><i></i><i></i><i></i></div>
  <div class="browser-title">HTML 网页</div>
  <div class="hero-block"></div>
  <div class="chart-card"><b></b><b></b><b></b><b></b></div>
  <div class="rows"><i></i><i></i><i></i></div>
</div>
```

```css
.browser-demo{
  position:absolute;left:82px;top:58px;
  width:820px;height:590px;
  border-radius:46px;
  background:#f9fcff;color:#102033;
  box-shadow:0 34px 96px rgba(0,0,0,.34);
  overflow:hidden;
  transform:perspective(1100px) rotateY(-4deg) rotateX(3deg);
  animation:browserFloat 5.2s ease-in-out infinite;
}
.browser-demo:before{content:"";display:block;height:72px;background:#e8f0f8;border-bottom:1px solid rgba(16,32,51,.08)}
.browser-dots{position:absolute;left:34px;top:27px;display:flex;gap:12px}
.browser-dots i{width:18px;height:18px;border-radius:50%;background:#ff6f91}
.browser-dots i:nth-child(2){background:#ffd166}.browser-dots i:nth-child(3){background:#62dfa2}
.browser-title{position:absolute;left:48px;top:112px;font-size:36px;font-weight:980}
.hero-block{position:absolute;left:48px;top:180px;width:340px;height:210px;border-radius:30px;background:linear-gradient(135deg,rgba(85,200,255,.25),rgba(255,111,145,.2))}
.chart-card{position:absolute;right:48px;top:180px;width:330px;height:286px;border-radius:30px;background:#fff;box-shadow:0 18px 48px rgba(24,48,81,.12)}
.chart-card b{position:absolute;bottom:36px;width:34px;border-radius:14px 14px 0 0;background:linear-gradient(180deg,var(--green),var(--cyan));animation:barPulse 2.4s ease-in-out infinite}
.chart-card b:nth-child(1){left:58px;height:86px}.chart-card b:nth-child(2){left:118px;height:138px;animation-delay:.2s}.chart-card b:nth-child(3){left:178px;height:112px;animation-delay:.4s}.chart-card b:nth-child(4){left:238px;height:180px;animation-delay:.6s}
.rows{position:absolute;left:48px;right:48px;bottom:54px;display:grid;gap:18px}
.rows i{height:20px;border-radius:999px;background:rgba(16,32,51,.1)}
.rows i:nth-child(2){width:72%}.rows i:nth-child(3){width:86%}
@keyframes browserFloat{0%,100%{transform:perspective(1100px) rotateY(-4deg) rotateX(3deg) translateY(0)}50%{transform:perspective(1100px) rotateY(-2deg) rotateX(4deg) translateY(-14px)}}
@keyframes barPulse{0%,100%{transform:scaleY(.72);filter:brightness(.92)}50%{transform:scaleY(1.08);filter:brightness(1.16)}}
```

## 5. 2 秒间隔的顺序卡片弹出

当原稿按顺序列出问题、步骤或模块时使用。

```html
<div class="sequence-list">
  <div class="sequence-item" data-no="01"><strong>下载安装</strong></div>
  <div class="sequence-item" data-no="02"><strong>账号注册</strong></div>
  <div class="sequence-item" data-no="03"><strong>登录支付</strong></div>
  <div class="sequence-item" data-no="04"><strong>核心功能</strong></div>
</div>
```

```css
.sequence-list{position:absolute;left:110px;top:80px;width:760px;display:grid;gap:24px}
.sequence-item{
  position:relative;height:104px;border-radius:30px;
  background:rgba(247,251,255,.94);color:#102033;
  box-shadow:0 22px 66px rgba(0,0,0,.24);
  padding:28px 30px 22px 112px;
  opacity:0;
}
.sequence-item:before{
  content:attr(data-no);
  position:absolute;left:28px;top:24px;
  display:grid;place-items:center;width:58px;height:58px;
  border-radius:18px;
  background:linear-gradient(135deg,var(--cyan),var(--green));
  color:#071724;font-size:20px;font-weight:980;
}
.sequence-item strong{font-size:34px;font-weight:980}
.slide.active .sequence-item{animation:nodePop .56s cubic-bezier(.16,1.25,.22,1) both,cardBreath 3.4s ease-in-out infinite}
.slide.active .sequence-item:nth-child(1){animation-delay:0s,.8s}
.slide.active .sequence-item:nth-child(2){animation-delay:2s,2.8s}
.slide.active .sequence-item:nth-child(3){animation-delay:4s,4.8s}
.slide.active .sequence-item:nth-child(4){animation-delay:6s,6.8s}
@keyframes nodePop{from{opacity:0;transform:translateY(36px) scale(.86)}to{opacity:1;transform:translateY(0) scale(1)}}
@keyframes cardBreath{0%,100%{translate:0 0;filter:brightness(1)}50%{translate:0 -8px;filter:brightness(1.06)}}
```

## 6. SVG 折线图 / 增长图

```html
<div class="revenue-card">
  <div class="revenue-head"><span>2026.05 - 2026.06</span><b>总收入 20 万</b></div>
  <svg viewBox="0 0 720 360" aria-hidden="true">
    <defs>
      <linearGradient id="growth" x1="0" y1="1" x2="1" y2="0">
        <stop offset="0%" stop-color="#55c8ff"/>
        <stop offset="100%" stop-color="#62dfa2"/>
      </linearGradient>
    </defs>
    <path class="grid-line" d="M40 300 H690 M40 220 H690 M40 140 H690 M40 60 H690"/>
    <path class="growth-line" d="M52 302 C160 284 220 260 300 218 C390 170 470 136 550 88 C604 58 646 44 686 30"/>
    <circle class="growth-dot" cx="686" cy="30" r="12"/>
  </svg>
</div>
```

```css
.revenue-card{
  position:absolute;left:70px;top:64px;width:860px;height:620px;
  border-radius:48px;background:#f9fcff;color:#102033;
  box-shadow:0 38px 110px rgba(0,0,0,.36);overflow:hidden;
}
.revenue-head{height:110px;display:flex;align-items:center;justify-content:space-between;padding:0 50px;background:#eaf2f8}
.revenue-head span{font-size:26px;font-weight:900;color:#60768b}
.revenue-head b{font-size:40px;font-weight:980;color:#0f273d}
.revenue-card svg{position:absolute;left:54px;top:156px;width:750px;height:400px}
.grid-line{fill:none;stroke:rgba(16,32,51,.1);stroke-width:2}
.growth-line{fill:none;stroke:url(#growth);stroke-width:12;stroke-linecap:round;stroke-dasharray:980;stroke-dashoffset:980;filter:drop-shadow(0 12px 18px rgba(85,200,255,.28));animation:chartDraw 2.8s ease .4s forwards}
.growth-dot{fill:#62dfa2;filter:drop-shadow(0 0 22px rgba(98,223,162,.85));animation:pulseScale 1.8s ease-in-out infinite}
@keyframes chartDraw{to{stroke-dashoffset:0}}
@keyframes pulseScale{0%,100%{transform:scale(.96);opacity:.72}50%{transform:scale(1.08);opacity:1}}
```

## 7. 手机不适配动效

```html
<div class="phone-bad">
  <div class="squeeze"><i></i><i></i><i></i></div>
</div>
```

```css
.phone-bad{
  position:absolute;left:340px;top:34px;width:300px;height:600px;
  border-radius:48px;background:#101d2c;border:12px solid rgba(247,251,255,.92);
  box-shadow:0 34px 96px rgba(0,0,0,.34);overflow:hidden;
  animation:phoneShake 3s ease-in-out infinite;
}
.phone-bad .squeeze{
  position:absolute;left:24px;top:94px;width:500px;height:322px;border-radius:28px;
  background:#fff;transform:scale(.48);transform-origin:left top;
  box-shadow:0 18px 42px rgba(0,0,0,.18);
}
.phone-bad .squeeze:before{content:"PPT";position:absolute;left:34px;top:30px;color:#102033;font-size:54px;font-weight:980}
.phone-bad .squeeze:after{
  content:"不\A适\A配";
  position:absolute;right:38px;top:92px;
  white-space:pre;line-height:1.05;text-align:center;
  color:#102033;font-size:34px;font-weight:980;letter-spacing:0;
}
.phone-bad .squeeze i{position:absolute;left:34px;height:18px;border-radius:999px;background:rgba(16,32,51,.16)}
.phone-bad .squeeze i:nth-child(1){top:120px;width:300px}.phone-bad .squeeze i:nth-child(2){top:166px;width:240px}.phone-bad .squeeze i:nth-child(3){top:212px;width:280px}
@keyframes phoneShake{0%,100%{transform:translateX(0) rotate(0)}20%{transform:translateX(-4px) rotate(-2deg)}40%{transform:translateX(4px) rotate(2deg)}60%{transform:translateX(-3px) rotate(-1deg)}}
```

## 8. 不加外框的 logo 入场

用户提供透明 PNG、JPEG 或 ICO 时直接使用原图，不要再套一层卡片或外框。

```html
<img class="brand-logo hero-logo" src="brand-logo.png" alt="品牌 logo">
```

```css
.brand-logo{
  position:absolute;
  left:50%;top:50%;
  width:330px;height:330px;
  object-fit:contain;
  transform:translate(-50%,-50%);
  filter:drop-shadow(0 34px 80px rgba(0,0,0,.38)) drop-shadow(0 0 48px rgba(85,200,255,.22));
}
.slide.active .hero-logo{animation:logoDrop 1.15s cubic-bezier(.16,1.2,.22,1) .18s both}
@keyframes logoDrop{
  0%{opacity:0;transform:translate(-50%,-35%) scale(.32) rotate(-10deg);filter:blur(12px)}
  56%{opacity:1;transform:translate(-50%,-54%) scale(1.15) rotate(2deg);filter:blur(0) drop-shadow(0 0 56px rgba(85,200,255,.28))}
  78%{transform:translate(-50%,-48%) scale(.98)}
  100%{opacity:1;transform:translate(-50%,-50%) scale(1);filter:drop-shadow(0 34px 80px rgba(0,0,0,.38)) drop-shadow(0 0 48px rgba(85,200,255,.22))}
}
```

## 9. HTML 替代 PPT 场景

```html
<div class="takeover-scene">
  <div class="ppt-discard"><strong>PPT</strong><i></i><i></i><i></i><b></b></div>
  <div class="html-takeover"><div class="html-main-title"></div><div class="html-hero-card"></div><div class="html-bar-chart"><b></b><b></b><b></b></div></div>
</div>
```

```css
.takeover-scene{position:absolute;left:40px;top:74px;width:900px;height:590px}
.ppt-discard{position:absolute;left:20px;top:170px;width:330px;height:260px;border-radius:34px;background:linear-gradient(145deg,#fff,#dfe8f5);box-shadow:0 28px 80px rgba(0,0,0,.25);transform:rotate(-7deg);opacity:.58;animation:pptAbandon 6s ease-in-out infinite}
.ppt-discard strong{position:absolute;left:34px;top:30px;color:#24384d;font-size:52px;font-weight:980}
.ppt-discard i{position:absolute;left:34px;height:18px;border-radius:999px;background:rgba(16,32,51,.14)}
.ppt-discard i:nth-child(2){top:132px;width:230px}.ppt-discard i:nth-child(3){top:176px;width:176px}.ppt-discard i:nth-child(4){top:220px;width:214px}
.ppt-discard b{position:absolute;left:38px;right:38px;bottom:42px;height:10px;border-radius:999px;background:rgba(255,83,119,.72);transform:rotate(-12deg);box-shadow:0 0 28px rgba(255,83,119,.25)}
.html-takeover{position:absolute;right:18px;top:62px;width:560px;height:470px;border-radius:46px;background:#f9fcff;color:#102033;box-shadow:0 40px 120px rgba(0,0,0,.36);overflow:hidden;transform:perspective(1000px) rotateY(-4deg) rotateX(2deg);animation:htmlTakeover 6s ease-in-out infinite}
.html-takeover:before{content:"HTML 网页";display:flex;align-items:center;height:70px;padding:0 38px;background:#eaf2f8;font-size:34px;font-weight:980}
.html-main-title{position:absolute;left:42px;top:118px;width:310px;height:34px;border-radius:999px;background:#102033}
.html-hero-card{position:absolute;left:42px;top:190px;width:250px;height:170px;border-radius:32px;background:linear-gradient(135deg,rgba(85,200,255,.2),rgba(98,223,162,.2))}
.html-bar-chart{position:absolute;right:42px;top:190px;width:190px;height:210px;border-radius:32px;background:#fff;box-shadow:0 18px 52px rgba(24,48,81,.13)}
.html-bar-chart b{position:absolute;bottom:28px;width:26px;border-radius:13px 13px 0 0;background:linear-gradient(180deg,#62dfa2,#55c8ff);animation:barPulse 2.5s ease-in-out infinite}
.html-bar-chart b:nth-child(1){left:38px;height:70px}.html-bar-chart b:nth-child(2){left:82px;height:110px;animation-delay:.2s}.html-bar-chart b:nth-child(3){left:126px;height:142px;animation-delay:.4s}
@keyframes pptAbandon{0%,100%{transform:translate(0,0) rotate(-7deg) scale(.94);opacity:.55}35%,70%{transform:translate(-48px,80px) rotate(-15deg) scale(.82);opacity:.26}}
@keyframes htmlTakeover{0%,100%{transform:perspective(1000px) rotateY(-4deg) rotateX(2deg) translateY(0) scale(1)}35%,70%{transform:perspective(1000px) rotateY(-2deg) rotateX(3deg) translateY(-22px) scale(1.04)}}
```

## 10. Three.js 粒子 / 3D 场景模块

用于表现 AI 大脑、数据流、知识网络、产品生态、科技场域、宇宙感片头或高级背景层。单文件 HTML 如果允许联网，可以用 CDN 版 Three.js；如果项目已有构建体系，优先使用本地依赖。Three.js 层必须服务语义，不能遮挡标题和主要信息。

```html
<div class="three-scene" data-three-scene aria-hidden="true"></div>
```

```css
.three-scene{
  position:absolute;
  inset:0;
  z-index:1;
  pointer-events:none;
  overflow:hidden;
  border-radius:44px;
  background:
    radial-gradient(circle at 50% 48%,rgba(85,200,255,.13),transparent 38%),
    radial-gradient(circle at 72% 28%,rgba(98,223,162,.10),transparent 30%);
}
.three-scene canvas{
  display:block;
  width:100%;
  height:100%;
  mix-blend-mode:screen;
}
.three-scene:before{
  content:"";
  position:absolute;
  inset:12%;
  border-radius:50%;
  border:1px solid rgba(85,200,255,.18);
  box-shadow:0 0 80px rgba(85,200,255,.12);
  animation:threeFallbackPulse 4.8s ease-in-out infinite;
}
.three-scene.three-ready:before{display:none}
.three-scene.three-failed:before{display:block}
@keyframes threeFallbackPulse{
  0%,100%{transform:scale(.92);opacity:.38}
  50%{transform:scale(1.04);opacity:.72}
}
```

```js
async function mountThreeScene(container){
  try{
    const THREE = await import('https://unpkg.com/three@0.160.0/build/three.module.js');
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(48, 1, .1, 100);
    camera.position.z = 7;

    const renderer = new THREE.WebGLRenderer({alpha:true,antialias:true});
    renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
    renderer.setClearColor(0x000000, 0);
    container.appendChild(renderer.domElement);

    const count = 900;
    const positions = new Float32Array(count * 3);
    for(let i = 0; i < count; i++){
      const radius = 1.4 + Math.random() * 2.8;
      const theta = Math.random() * Math.PI * 2;
      const phi = Math.acos((Math.random() * 2) - 1);
      positions[i * 3] = radius * Math.sin(phi) * Math.cos(theta);
      positions[i * 3 + 1] = radius * Math.sin(phi) * Math.sin(theta);
      positions[i * 3 + 2] = radius * Math.cos(phi);
    }

    const geometry = new THREE.BufferGeometry();
    geometry.setAttribute('position', new THREE.BufferAttribute(positions, 3));

    const material = new THREE.PointsMaterial({
      color:0x55c8ff,
      size:.035,
      transparent:true,
      opacity:.78,
      blending:THREE.AdditiveBlending,
      depthWrite:false
    });

    const particles = new THREE.Points(geometry, material);
    scene.add(particles);

    const ring = new THREE.Mesh(
      new THREE.TorusGeometry(2.35, .012, 12, 160),
      new THREE.MeshBasicMaterial({color:0x62dfa2,transparent:true,opacity:.42})
    );
    ring.rotation.x = Math.PI / 2.6;
    scene.add(ring);

    function resize(){
      const width = container.clientWidth || 900;
      const height = container.clientHeight || 640;
      camera.aspect = width / height;
      camera.updateProjectionMatrix();
      renderer.setSize(width, height, false);
    }

    function animate(time){
      particles.rotation.y = time * .00008;
      particles.rotation.x = Math.sin(time * .00025) * .12;
      ring.rotation.z = time * .00018;
      renderer.render(scene, camera);
      requestAnimationFrame(animate);
    }

    new ResizeObserver(resize).observe(container);
    resize();
    container.classList.add('three-ready');
    requestAnimationFrame(animate);
  }catch(error){
    container.classList.add('three-failed');
  }
}

document.querySelectorAll('[data-three-scene]').forEach(mountThreeScene);
```

使用注意：

- 只在需要空间感、科技感、生态关系、数据流或片头震撼感时使用。
- canvas 层通常放在右侧 `.visual` 内，或作为全屏低亮度背景层。
- 如果画面还有卡片、标题或 logo，Three.js 层的 `z-index` 必须低于主体内容。
- 粒子数量控制在几百到一两千之间，优先稳定流畅，不追求堆满。
- 交付前要检查 canvas 非空、持续渲染、资源可加载；加载失败时 `.three-failed` 兜底不能空白。

## 11. 运行时：页面、缩放、导航

```js
const SLIDE_SECONDS = 12;
const slides = [
  {k:'趋势', t:'越来越多人\n用 <span class="accent">HTML</span>\n替代 PPT', v:'takeover', ghost:'HTML'},
  {k:'痛点', t:'PPT 的几个\n常见问题', v:'painWide', ghost:'PAIN'}
];

const visuals = {
  takeover: `<div class="takeover-scene">...</div>`,
  painWide: `<div class="pain-wide-scene">...</div>`
};

const stage = document.getElementById('stage');
stage.dataset.duration = String(slides.length * SLIDE_SECONDS);

slides.forEach((s,i)=>{
  const el = document.createElement('section');
  el.className = 'slide' + (i===0 ? ' active' : '') + (s.hero ? ' hero' : '');
  el.innerHTML = `
    <div class="content">
      <div class="copy"><div class="kicker">${s.k}</div><h1>${s.t.replace(/\n/g,'<br>')}</h1></div>
      <div class="visual">${visuals[s.v] || ''}<div class="ghost" data-word="${s.ghost || ''}"></div></div>
    </div>`;
  stage.appendChild(el);
});

let index = Number(new URLSearchParams(location.search).get('slide') || 1) - 1;
index = Math.max(0, Math.min(index, slides.length - 1));
let paused = new URLSearchParams(location.search).get('paused') === '1';
let timer = null;

function resize(){
  const scale = Math.min(innerWidth / 1920, innerHeight / 1080);
  stage.style.transform = `scale(${scale})`;
  stage.style.left = `${(innerWidth - 1920 * scale) / 2}px`;
  stage.style.top = `${(innerHeight - 1080 * scale) / 2}px`;
  stage.style.position = 'absolute';
}

function show(next){
  const nodes = [...document.querySelectorAll('.slide')];
  nodes[index]?.classList.remove('active');
  index = (next + slides.length) % slides.length;
  nodes[index]?.classList.add('active');
  restartTimer();
}
function next(){show(index + 1)}
function prev(){show(index - 1)}
function restartTimer(){
  clearTimeout(timer);
  if(!paused) timer = setTimeout(next, SLIDE_SECONDS * 1000);
}

addEventListener('resize', resize);
document.addEventListener('contextmenu', e => { e.preventDefault(); next(); });
document.addEventListener('keydown', e => {
  if(e.key === 'ArrowRight' || e.key === 'PageDown') next();
  if(e.key === 'ArrowLeft' || e.key === 'PageUp') prev();
  if(e.key === 'Home') show(0);
  if(e.key === 'End') show(slides.length - 1);
  if(e.key === ' '){ paused = !paused; restartTimer(); }
});
resize();
show(index);
```

### GSAP / HyperFrames 时间线导航保持播放

如果作品使用一条 GSAP 主时间线，而不是上面的 timer 轮播，右键和方向键切页时必须保留切换前的播放状态。不要在 `ArrowRight`、`ArrowLeft` 或 `contextmenu` 中直接 `pause()`。

```js
const sceneStartTimes = [0, 12, 24, 36, 48, 60, 72, 84];
let currentScene = 0;

function sceneIndexFromTime(time){
  let found = 0;
  for(let i = 0; i < sceneStartTimes.length; i++){
    if(time >= sceneStartTimes[i]) found = i;
  }
  return found;
}

tl.eventCallback("onUpdate", () => {
  currentScene = sceneIndexFromTime(tl.time());
});

function goToScene(nextScene, options = {}){
  const bounded = Math.max(0, Math.min(sceneStartTimes.length - 1, nextScene));
  const targetTime = sceneStartTimes[bounded] + (options.offset || 0);
  const wasPlaying = options.playing ?? !tl.paused();

  currentScene = bounded;
  if(wasPlaying) tl.play(targetTime);
  else tl.pause(targetTime);
}

function nextScene(){ goToScene(currentScene + 1); }
function prevScene(){ goToScene(currentScene - 1); }

document.addEventListener("contextmenu", event => {
  event.preventDefault();
  nextScene();
});

document.addEventListener("keydown", event => {
  if(event.key === "ArrowRight" || event.key === "PageDown"){
    event.preventDefault();
    nextScene();
  }
  if(event.key === "ArrowLeft" || event.key === "PageUp"){
    event.preventDefault();
    prevScene();
  }
  if(event.key === "Home"){
    event.preventDefault();
    goToScene(0);
  }
  if(event.key === "End"){
    event.preventDefault();
    goToScene(sceneStartTimes.length - 1);
  }
  if(event.key === " "){
    event.preventDefault();
    if(tl.paused()) tl.play();
    else tl.pause();
  }
});

const params = new URLSearchParams(location.search);
const requestedSlide = Number(params.get("slide") || 0);
if(requestedSlide > 0){
  goToScene(requestedSlide - 1, { playing: false });
}else if(params.get("paused") === "1"){
  goToScene(0, { playing: false });
}else if(params.get("autoplay") === "1"){
  tl.play(0);
}else{
  goToScene(0, { playing: false });
}
```

验收时要实际按键，并确认切页后的可见动效仍在变化。优先检查具体运动元素的 `transform` 或 `opacity` 两次采样不同，而不是只看时间线对象是否存在。

## 12. 验收片段

PowerShell 文件检查：

```powershell
$path = 'D:\path\to\deck.html'
$html = Get-Content -LiteralPath $path -Raw
if ($html -notmatch '<main id="stage"') { throw 'Missing stage' }
if ($html -notmatch 'contextmenu') { throw 'Missing right-click navigation' }
if ($html -notmatch 'ArrowRight') { throw 'Missing keyboard navigation' }
if ($html -match 'gsap\\.timeline' -and $html -notmatch 'wasPlaying') { throw 'GSAP navigation should preserve play state' }
```

Node JS 解析检查：

```powershell
$path = 'D:\path\to\deck.html'
$html = Get-Content -LiteralPath $path -Raw
$script = [regex]::Match($html, '<script>([\s\S]*)</script>').Groups[1].Value
$encoded = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($script))
node -e "new Function(Buffer.from(process.argv[1],'base64').toString('utf8')); console.log('JS OK')" $encoded
```

页面数量与时长检查：

```powershell
$html = Get-Content -LiteralPath 'D:\path\to\deck.html' -Raw
$slideMatches = [regex]::Matches($html, '\{k:')
$duration = [regex]::Match($html, 'data-duration="(\d+)"').Groups[1].Value
"slides=$($slideMatches.Count) duration=$duration"
```

Three.js / canvas 文件检查：

```powershell
$html = Get-Content -LiteralPath 'D:\path\to\deck.html' -Raw
if ($html -match 'data-three-scene' -and $html -notmatch 'three-ready|three-failed') {
  throw 'Three.js scene needs ready or fallback state handling'
}
if ($html -match 'WebGLRenderer' -and $html -notmatch 'catch\\(error\\)|catch \\(error\\)') {
  throw 'Three.js scene needs load-failure fallback'
}
```

浏览器 DOM 几何检查示例：

```js
function rect(selector){
  const el = document.querySelector(selector);
  if(!el) return null;
  const r = el.getBoundingClientRect();
  return {left:r.left, top:r.top, right:r.right, bottom:r.bottom, width:r.width, height:r.height};
}

function overlaps(a, b){
  if(!a || !b) return false;
  return !(a.right <= b.left || a.left >= b.right || a.bottom <= b.top || a.top >= b.bottom);
}

const plus = rect('#scene2 .plus, #scene2 .s2-plus');
const asset = rect('#scene2 .generated-assets, #scene2 .s2-assets-cluster');
const logo = rect('#scene8 .brand-logo, #scene8 .s8-codex-logo');
const bottom = rect('#scene8 .course-strip, #scene8 .closing-text');

console.log({
  plusAssetsOverlap: overlaps(plus, asset),
  plusLeftOfAssets: !!(plus && asset && plus.right <= asset.left),
  logoTextOverlap: overlaps(logo, bottom),
  canvasCount: document.querySelectorAll('canvas').length
});
```

左右键播放保持检查示例：

```js
async function sampleMotion(selector){
  const el = document.querySelector(selector);
  if(!el) return null;
  const cs = getComputedStyle(el);
  return `${cs.transform}|${cs.opacity}`;
}

const before = await sampleMotion('#scene1 .playhead, #scene1 .s1-playhead');
document.body.dispatchEvent(new KeyboardEvent('keydown', {key:'ArrowRight', bubbles:true}));
await new Promise(resolve => setTimeout(resolve, 700));
const after = await sampleMotion('#scene2 .moving, #scene2 .s2-rich, #scene2 .s2-wand');
console.log({motionChangedAfterNavigation: before !== after && !!after});
```

如果页面数组的格式不同，不要依赖正则统计，改用浏览器 DOM 数量检查。
