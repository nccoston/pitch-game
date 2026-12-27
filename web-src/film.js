/* No Picture Yet: the film comes out of the little screen.
 *
 * The game's engine can only show the film as eight small still pictures. When
 * the game says "FILM start", this plays the clip itself over the page: it
 * begins exactly on the little screen in the screening room, in the same big
 * pixels, then swells out of the frame, sharpening as it grows, until it
 * fills the window. When the clip is over the page tells the game to move on,
 * and "FILM end" hands the picture back.
 *
 * If the clip can't play, nothing happens here and the game's own pixel
 * version of the scene is what the player sees.
 */
var Film = (function () {
  var WAKE = 0.55, GROW = 1.45, LAND = WAKE + GROW;      // seconds
  var SCREEN = [88, 24, 96, 56];                         // the little screen, in the game's 320x200 pixels
  var calm = matchMedia("(prefers-reduced-motion: reduce)");
  var box, video, cv, g, small, sg, halo, rays, sparks, began = 0, frame = 0, giveUp = 0, on = false;

  function make() {
    box = document.createElement("div");
    box.id = "film";
    box.setAttribute("aria-hidden", "true");
    if (!box.showPopover) box.style.display = "none";
    else box.popover = "manual";         // above the game even if that is full screen
    video = document.createElement("video");
    video.muted = true;
    video.playsInline = true;
    video.setAttribute("muted", "");
    video.setAttribute("playsinline", "");
    video.preload = "auto";
    cv = document.createElement("canvas");
    g = cv.getContext("2d");
    // the clip fades out by itself; hold black until the game's lights come up
    video.addEventListener("ended", function () { video.style.visibility = "hidden"; if (on) moveOn(); });
    box.append(video, cv);
    document.body.appendChild(box);
    small = document.createElement("canvas");
    sg = small.getContext("2d");
    // a soft gold light in the shape of the picture, drawn once and stretched
    halo = document.createElement("canvas");
    halo.width = 480; halo.height = 320;
    var h = halo.getContext("2d");
    h.fillStyle = "rgba(255,226,170,1)";
    [["rgba(255,150,40,1)", 95], ["rgba(255,200,110,1)", 45], ["rgba(255,244,220,1)", 14]].forEach(function (b) {
      h.shadowColor = b[0]; h.shadowBlur = b[1]; h.fillRect(100, 100, 280, 120);
    });
    // light through dust: many fine rays drawn tiny, so that stretching them blurs them
    rays = [["255,190,95", 46], ["190,215,255", 30]].map(function (kind) {
      var c = document.createElement("canvas"), n = 200, q = c.getContext("2d");
      c.width = c.height = n;
      q.globalCompositeOperation = "lighter";
      for (var i = 0; i < kind[1]; i++) {
        var a = Math.random() * 2 * Math.PI, half = 0.008 + Math.random() * 0.04, far = n / 2 * (0.45 + 0.55 * Math.random());
        var b = q.createRadialGradient(n / 2, n / 2, 0, n / 2, n / 2, far), k = 0.12 + Math.random() * 0.3;
        b.addColorStop(0, "rgba(" + kind[0] + "," + k + ")");
        b.addColorStop(0.45, "rgba(" + kind[0] + "," + k * 0.45 + ")");
        b.addColorStop(1, "rgba(" + kind[0] + ",0)");
        q.fillStyle = b;
        q.beginPath(); q.moveTo(n / 2, n / 2);
        q.arc(n / 2, n / 2, far, a - half, a + half);
        q.fill();
      }
      return c;
    });
  }

  // Fetched once the game is running, so it never slows the start.
  function ready(get) {
    make();
    get("clip.mp4").then(function (r) { if (!r.ok) throw new Error(r.status); return r.blob(); })
      .then(function (b) { video.src = URL.createObjectURL(b); video.load(); })
      .catch(function (e) { console.log("film: playing the pixel version (" + e.message + ")"); });
  }

  function sizes() {
    var vw = innerWidth, vh = innerHeight, k = Math.min(devicePixelRatio || 1, 1920 / Math.max(vw, vh), 2);
    k = Math.max(k, 0.5);
    if (cv.width !== Math.round(vw * k) || cv.height !== Math.round(vh * k)) {
      cv.width = Math.round(vw * k); cv.height = Math.round(vh * k);
    }
    g.setTransform(cv.width / vw, 0, 0, cv.height / vh, 0, 0);
    // the game's picture is 320x200 shown at 4:3 in the middle of the window
    var W = Math.min(vw, vh * 4 / 3), H = W * 3 / 4, sx = W / 320, sy = H / 200;
    var from = [(vw - W) / 2 + SCREEN[0] * sx, (vh - H) / 2 + SCREEN[1] * sy, SCREEN[2] * sx, SCREEN[3] * sy];
    // fill the window when its shape is close to the film's; otherwise show all of the film
    var a = vw / vh, cover = a > 1.45 && a < 2.3, wide = 16 / 9;
    var w = (a > wide) === cover ? vw : vh * wide, h = w / wide;
    video.style.objectFit = cover ? "cover" : "contain";
    return { vw: vw, vh: vh, px: sx, from: from, to: [(vw - w) / 2, (vh - h) / 2, w, h] };
  }

  function clamp(x) { return x < 0 ? 0 : x > 1 ? 1 : x; }

  function draw() {
    if (!on) return;
    frame = requestAnimationFrame(draw);
    var t = (performance.now() - began) / 1000, s = sizes();
    var p = clamp((t - WAKE) / GROW), e = p * p * p * (p * (p * 6 - 15) + 10);
    var flash = t < LAND - 0.18 ? Math.pow(clamp((t - LAND + 0.5) / 0.32), 2) : Math.exp(-(t - LAND + 0.18) * 3.2);
    g.clearRect(0, 0, s.vw, s.vh);
    if (t < LAND) {
      var r = s.from.map(function (v, i) { return v + (s.to[i] - v) * e; });
      var cx = r[0] + r[2] / 2, cy = r[1] + r[3] / 2;
      var light = clamp(t / WAKE) * (0.8 + 0.2 * Math.sin(t * 38) * (1 - p));
      g.fillStyle = "rgba(0,0,0," + (0.35 * clamp(t / WAKE) + 0.65 * e) + ")";
      g.fillRect(0, 0, s.vw, s.vh);
      g.globalCompositeOperation = "lighter";
      // rays from behind the picture, two veils turning against each other
      g.imageSmoothingEnabled = true;
      var reach = Math.hypot(r[2], r[3]) * (0.75 + 0.75 * clamp(t / LAND));
      rays.forEach(function (c, i) {
        g.save();
        g.translate(cx, cy);
        g.rotate(t * (i ? -0.16 : 0.11));
        g.globalAlpha = light * (0.75 + 0.25 * Math.sin(t * (i ? 13 : 9)));
        g.drawImage(c, -reach, -reach, 2 * reach, 2 * reach);
        g.restore();
      });
      // the halo hugs the frame
      g.globalAlpha = light * (0.75 + 0.25 * e);
      var spill = (0.55 + 0.6 * e) * Math.min(r[2], s.vw * 0.4), hx = r[2] / 280 * 0.02 + spill / 280, hy = hx;
      g.drawImage(halo, r[0] - 100 * hx, r[1] - 100 * hy, r[2] + 200 * hx, r[3] + 200 * hy);
      g.globalAlpha = 1;
      g.globalCompositeOperation = "source-over";
      // the picture: the game's 96 pixels across at first, then finer and finer
      var step = [96, 96, 96, 128, 176, 256, 420, 1920][Math.min(7, Math.floor(p * 8))];
      var vw = video.videoWidth, vh = video.videoHeight, cut = vw * (1 - 96 / 56 / (16 / 9)) / 2 * (1 - e);
      if (step < 1920) {
        var n = Math.round(step * (56 + (54 - 56) * e) / 96);
        if (small.width !== step || small.height !== n) { small.width = step; small.height = n; }
        sg.drawImage(video, cut, 0, vw - 2 * cut, vh, 0, 0, step, n);
        g.imageSmoothingEnabled = false;
        g.drawImage(small, r[0], r[1], r[2], r[3]);
      } else {
        g.imageSmoothingEnabled = true;
        g.drawImage(video, cut, 0, vw - 2 * cut, vh, r[0], r[1], r[2], r[3]);
      }
      // at the breakthrough the picture burns out, the way film does
      if (flash > 0.01) {
        g.globalCompositeOperation = "lighter";
        for (var x = flash * 5; x > 0; x--) {
          g.globalAlpha = Math.min(1, x);
          g.drawImage(video, cut, 0, vw - 2 * cut, vh, r[0], r[1], r[2], r[3]);
        }
        g.globalAlpha = 1;
        g.fillStyle = "rgba(255,238,210," + 0.35 * flash + ")";
        g.fillRect(0, 0, s.vw, s.vh);
        g.globalCompositeOperation = "source-over";
      }
      // sparks, the size of the game's own pixels, thrown off the frame
      sparks.forEach(function (q) {
        var u = (t - q.at) / q.life;
        if (u < 0 || u > 1) return;
        var edge = q.side < 0.5 ? [r[0] + r[2] * q.along, r[1] + (q.side < 0.25 ? 0 : r[3])] : [r[0] + (q.side < 0.75 ? 0 : r[2]), r[1] + r[3] * q.along];
        var x = edge[0] + (edge[0] - cx) * u * q.far + q.drift * u * s.vh * 0.1, y = edge[1] + (edge[1] - cy) * u * q.far;
        g.fillStyle = "rgba(255," + q.warm + ",120," + (1 - u) + ")";
        g.fillRect(Math.round(x / s.px) * s.px, Math.round(y / s.px) * s.px, s.px * q.size, s.px * q.size);
      });
    } else if (video.style.visibility !== "visible") {
      video.style.visibility = "visible";                // from here on it is simply the film
      box.style.background = "#000";
    }
    if (t >= LAND) {
      video.style.filter = flash > 0.01 ? "brightness(" + (1 + 5 * flash).toFixed(2) + ")" : "";
      if (flash <= 0.01) cancelAnimationFrame(frame);
    }
  }

  // The game's clock runs at a different speed on every machine, so it holds
  // the scene for longer than it needs and the page says when it is over: this
  // is the Escape key, which skips to the end of any scene.
  function moveOn() {
    var canvas = document.getElementById("canvas"), esc = { key: "Escape", code: "Escape", keyCode: 27, which: 27, bubbles: true, cancelable: true };
    canvas.dispatchEvent(new KeyboardEvent("keydown", esc));
    setTimeout(function () { canvas.dispatchEvent(new KeyboardEvent("keyup", esc)); }, 90);
  }

  function start() {
    if (on) return;
    clearTimeout(giveUp);
    if (!video || video.readyState < 2) return pixels();
    on = true;
    video.currentTime = 0;
    video.style.filter = "";
    video.play().then(function () {
      if (!on) return;
      began = performance.now();
      box.classList.toggle("calm", calm.matches);
      box.style.background = calm.matches ? "#000" : "none";
      video.style.visibility = calm.matches ? "visible" : "hidden";
      sparks = [];
      for (var i = 0; i < 90; i++)
        sparks.push({ at: 0.15 + Math.random() * (LAND - 0.5), life: 0.4 + Math.random() * 0.6, side: Math.random(), along: Math.random(),
          far: 0.3 + Math.random() * 1.1, drift: Math.random() - 0.5, warm: 170 + Math.floor(Math.random() * 70), size: Math.random() < 0.3 ? 2 : 1 });
      sizes();
      g.clearRect(0, 0, innerWidth, innerHeight);
      if (box.showPopover) box.showPopover(); else box.style.display = "block";
      requestAnimationFrame(function () { box.classList.add("in"); });
      if (!calm.matches) draw();
      giveUp = setTimeout(function () { moveOn(); end(); }, 11000);
    }).catch(function () { on = false; pixels(); });
  }

  // No clip: the game shows the scene itself, for about as long.
  function pixels() { giveUp = setTimeout(moveOn, 7500); }

  function end() {
    clearTimeout(giveUp);
    if (!on) return;
    on = false;
    cancelAnimationFrame(frame);
    box.classList.remove("in");
    setTimeout(function () {
      if (on) return;
      video.pause();
      if (box.hidePopover) box.hidePopover(); else box.style.display = "none";
    }, 650);
  }

  window.addEventListener("resize", function () { if (on) sizes(); });

  return {
    ready: ready,
    hear: function (line) {
      if (line.indexOf("FILM start") >= 0) start();
      else if (line.indexOf("FILM end") >= 0) end();
    }
  };
})();
