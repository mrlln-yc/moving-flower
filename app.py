from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = r'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#17142d">
  <title>Jonalyn Capa</title>
  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0;
      min-height: 100vh;
      display: grid;
      place-items: center;
      overflow: hidden;
      color: #fff7fb;
      font-family: Georgia, 'Times New Roman', serif;
      background:
        radial-gradient(circle at 50% 36%, rgba(123, 77, 147, .34), transparent 34%),
        radial-gradient(circle at 15% 15%, rgba(255, 164, 198, .12), transparent 24%),
        linear-gradient(145deg, #111329, #211936 55%, #30203b);
    }
    .scene {
      position: relative;
      width: min(94vw, 520px);
      min-height: 690px;
      padding: 42px 22px 30px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: space-between;
      text-align: center;
      isolation: isolate;
    }
    .eyebrow {
      margin: 0 0 10px;
      color: #f7b9d0;
      font: 600 11px/1.4 Arial, sans-serif;
      letter-spacing: .28em;
      text-transform: uppercase;
    }
    h1 {
      margin: 0;
      font-size: clamp(32px, 8vw, 48px);
      font-weight: 400;
      line-height: 1.1;
      text-shadow: 0 4px 25px rgba(255, 163, 202, .18);
    }
    .subtitle {
      margin: 13px 0 0;
      color: #e9d4e4;
      font: 14px/1.6 Arial, sans-serif;
    }
    .garden {
      position: relative;
      width: 100%;
      height: 390px;
      display: grid;
      place-items: center;
      margin: 8px 0 0;
    }
    .glow {
      position: absolute;
      width: 250px;
      height: 250px;
      border-radius: 50%;
      background: rgba(255, 158, 201, .11);
      filter: blur(35px);
      animation: glow 4s ease-in-out infinite alternate;
    }
    .flower {
      position: relative;
      width: 250px;
      height: 360px;
      transform-origin: 50% 96%;
      animation: sway 4.8s ease-in-out infinite;
    }
    .stem {
      position: absolute;
      left: calc(50% - 4px);
      top: 142px;
      width: 8px;
      height: 205px;
      border-radius: 100% 100% 20% 20%;
      background: linear-gradient(90deg, #286947, #77b879 48%, #286947);
      transform-origin: bottom;
      animation: grow 1.5s cubic-bezier(.2,.8,.2,1) both;
    }
    .leaf {
      position: absolute;
      width: 78px;
      height: 34px;
      background: linear-gradient(135deg, #8ccc8a, #347c59 75%);
      border: 1px solid rgba(202, 255, 187, .22);
      box-shadow: 0 5px 16px rgba(0,0,0,.16);
    }
    .leaf.left {
      left: calc(50% - 77px);
      top: 240px;
      border-radius: 100% 0 100% 0;
      transform: rotate(15deg);
      transform-origin: right center;
      animation: leaf-left 4.8s ease-in-out infinite;
    }
    .leaf.right {
      left: calc(50% - 1px);
      top: 285px;
      border-radius: 0 100% 0 100%;
      transform: rotate(-15deg);
      transform-origin: left center;
      animation: leaf-right 4.8s ease-in-out infinite;
    }
    .flower-head {
      position: absolute;
      top: 14px;
      left: 50%;
      width: 166px;
      height: 166px;
      transform: translateX(-50%);
      animation: head-bob 4.8s ease-in-out infinite;
    }
    .petal {
      position: absolute;
      left: 50%;
      top: 50%;
      width: 39px;
      height: 76px;
      margin-left: -19.5px;
      margin-top: -38px;
      border-radius: 55% 55% 48% 48%;
      transform: rotate(var(--angle)) translateY(-43px) scale(.05);
      transform-origin: 50% 50%;
      background: linear-gradient(150deg, #fff0f5 0%, #ffb4d0 45%, #e96b9d 100%);
      box-shadow: inset -4px -5px 9px rgba(173, 48, 103, .12), 0 3px 14px rgba(255, 156, 199, .14);
      animation: petal-open .9s cubic-bezier(.18,.82,.25,1.2) forwards;
      animation-delay: var(--delay);
    }
    .petal:nth-child(1) { --angle: 0deg; --delay: .18s; }
    .petal:nth-child(2) { --angle: 45deg; --delay: .24s; }
    .petal:nth-child(3) { --angle: 90deg; --delay: .30s; }
    .petal:nth-child(4) { --angle: 135deg; --delay: .36s; }
    .petal:nth-child(5) { --angle: 180deg; --delay: .42s; }
    .petal:nth-child(6) { --angle: 225deg; --delay: .48s; }
    .petal:nth-child(7) { --angle: 270deg; --delay: .54s; }
    .petal:nth-child(8) { --angle: 315deg; --delay: .60s; }
    .flower-center {
      position: absolute;
      z-index: 2;
      left: 50%;
      top: 50%;
      width: 43px;
      height: 43px;
      border-radius: 50%;
      transform: translate(-50%, -50%) scale(0);
      background: radial-gradient(circle at 35% 30%, #fff2a4, #ffc84f 52%, #e69a32);
      box-shadow: 0 0 0 6px rgba(255, 211, 104, .12), 0 0 28px rgba(255, 204, 94, .45);
      animation: center-pop .55s .75s cubic-bezier(.2,.9,.25,1.3) forwards;
    }
    .ground-glow {
      position: absolute;
      bottom: 3px;
      left: 50%;
      width: 190px;
      height: 19px;
      border-radius: 50%;
      background: rgba(6, 8, 20, .42);
      filter: blur(9px);
      transform: translateX(-50%);
    }
    .sparkle {
      position: absolute;
      color: #ffd9e8;
      opacity: .75;
      animation: twinkle 2.6s ease-in-out infinite;
      user-select: none;
    }
    .s1 { left: 13%; top: 22%; font-size: 20px; }
    .s2 { right: 12%; top: 30%; font-size: 15px; animation-delay: .8s; }
    .s3 { left: 19%; bottom: 20%; font-size: 13px; animation-delay: 1.3s; }
    .s4 { right: 18%; bottom: 24%; font-size: 21px; animation-delay: .4s; }
    .heart {
      position: absolute;
      bottom: 12%;
      color: #ff9fc6;
      font-family: Arial, sans-serif;
      opacity: 0;
      animation: float-up 6s linear infinite;
      pointer-events: none;
    }
    .h1 { left: 22%; animation-delay: .2s; font-size: 17px; }
    .h2 { left: 75%; animation-delay: 2.1s; font-size: 13px; }
    .h3 { left: 57%; animation-delay: 3.8s; font-size: 19px; }
    .note {
      max-width: 340px;
      min-height: 48px;
      margin: 0 auto 16px;
      color: #f4dce9;
      font: italic 16px/1.6 Georgia, serif;
    }
    .actions { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; }
    button {
      border: 1px solid rgba(255, 208, 227, .4);
      border-radius: 999px;
      padding: 12px 20px;
      color: #fff8fc;
      background: rgba(255, 190, 218, .12);
      font: 600 13px Arial, sans-serif;
      cursor: pointer;
      backdrop-filter: blur(8px);
      transition: transform .2s, background .2s;
    }
    button:hover { transform: translateY(-2px); background: rgba(255, 190, 218, .22); }
    button:focus-visible { outline: 3px solid #ffd4e5; outline-offset: 3px; }
    .footer { margin-top: 18px; color: #bda9c2; font: 11px Arial, sans-serif; letter-spacing: .1em; }
    .replay .flower { animation: none; }
    .replay .stem { animation: none; transform: scaleY(0); }
    .replay .petal { animation: none; transform: rotate(var(--angle)) translateY(-43px) scale(.05); }
    .replay .flower-center { animation: none; transform: translate(-50%, -50%) scale(0); }
    .replay.run .flower { animation: sway 4.8s ease-in-out infinite; }
    .replay.run .stem { animation: grow 1.5s cubic-bezier(.2,.8,.2,1) both; }
    .replay.run .petal { animation: petal-open .9s cubic-bezier(.18,.82,.25,1.2) forwards; animation-delay: var(--delay); }
    .replay.run .flower-center { animation: center-pop .55s .75s cubic-bezier(.2,.9,.25,1.3) forwards; }
    @keyframes sway { 0%,100% { transform: rotate(-3deg); } 50% { transform: rotate(3deg); } }
    @keyframes grow { from { transform: scaleY(0); } to { transform: scaleY(1); } }
    @keyframes petal-open { from { transform: rotate(var(--angle)) translateY(-25px) scale(.05); } to { transform: rotate(var(--angle)) translateY(-43px) scale(1); } }
    @keyframes center-pop { to { transform: translate(-50%, -50%) scale(1); } }
    @keyframes head-bob { 0%,100% { translate: 0 0; } 50% { translate: 0 -5px; } }
    @keyframes leaf-left { 0%,100% { transform: rotate(15deg); } 50% { transform: rotate(8deg); } }
    @keyframes leaf-right { 0%,100% { transform: rotate(-15deg); } 50% { transform: rotate(-7deg); } }
    @keyframes glow { from { opacity: .55; transform: scale(.9); } to { opacity: 1; transform: scale(1.12); } }
    @keyframes twinkle { 0%,100% { opacity: .25; transform: scale(.8) rotate(0); } 50% { opacity: 1; transform: scale(1.15) rotate(20deg); } }
    @keyframes float-up { 0% { transform: translateY(25px) scale(.6); opacity: 0; } 15% { opacity: .8; } 80% { opacity: .7; } 100% { transform: translateY(-270px) scale(1.2); opacity: 0; } }
    @media (max-height: 730px) { .scene { min-height: 620px; padding-top: 25px; } .garden { height: 340px; } .flower { transform: scale(.88); transform-origin: center bottom; } }
    @media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; scroll-behavior: auto !important; } }
  </style>
</head>
<body>
  <main class="scene" id="scene">
    <header>
      <p class="eyebrow">A little something for you</p>
      <h1>Jonalyn Capa</h1>
      <p class="subtitle">A tiny reminder that you are appreciated.</p>
    </header>

    <section class="garden" aria-label="An animated pink flower">
      <div class="glow"></div>
      <span class="sparkle s1">✦</span><span class="sparkle s2">✧</span>
      <span class="sparkle s3">✧</span><span class="sparkle s4">✦</span>
      <span class="heart h1">♥</span><span class="heart h2">♥</span><span class="heart h3">♥</span>
      <div class="flower">
        <div class="stem"></div>
        <div class="leaf left"></div><div class="leaf right"></div>
        <div class="flower-head">
          <span class="petal"></span><span class="petal"></span>
          <span class="petal"></span><span class="petal"></span>
          <span class="petal"></span><span class="petal"></span>
          <span class="petal"></span><span class="petal"></span>
          <div class="flower-center"></div>
        </div>
      </div>
      <div class="ground-glow"></div>
    </section>

    <footer>
      <p class="note" id="note">Just like this flower, I hope your days keep blooming with happiness. ♡</p>
      <div class="actions">
        <button type="button" id="bloomButton">Make it bloom again ✿</button>
        <button type="button" id="noteButton">A little message ♡</button>
      </div>
      <p class="footer">MADE WITH CARE, JUST FOR YOU</p>
    </footer>
  </main>
  <script>
    const scene = document.getElementById('scene');
    const bloomButton = document.getElementById('bloomButton');
    const noteButton = document.getElementById('noteButton');
    const note = document.getElementById('note');
    const messages = [
      'Just like this flower, I hope your days keep blooming with happiness. ♡',
      'You deserve all the little things that make life beautiful. 🌷',
      'A flower for someone who makes the world feel brighter. ♥'
    ];
    let messageIndex = 0;

    bloomButton.addEventListener('click', () => {
      scene.classList.remove('run');
      scene.classList.add('replay');
      void scene.offsetWidth;
      scene.classList.add('run');
    });

    noteButton.addEventListener('click', () => {
      messageIndex = (messageIndex + 1) % messages.length;
      note.textContent = messages[messageIndex];
    });
  </script>
</body>
</html>'''


@app.get("/")
def home():
    return render_template_string(PAGE)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
