/* No Picture Yet: the real film.
 *
 * The game's engine can only show the film as eight small still pictures. When
 * the game says "FILM start", the window fades to black and the clip itself
 * plays, full size. When it is over the page tells the game to move on, and
 * "FILM end" fades back to the game.
 *
 * If the clip can't play, nothing happens here and the game's own pixel
 * version of the scene is what the player sees.
 */
var Film = (function () {
  var box, video, wait = 0, on = false;

  // Fetched once the game is running, so it never slows the start.
  function ready(get) {
    box = document.createElement("div");
    box.id = "film";
    box.setAttribute("aria-hidden", "true");
    if (box.showPopover) box.popover = "manual";         // above the game even if that is full screen
    else box.style.display = "none";
    video = document.createElement("video");
    video.muted = true;
    video.playsInline = true;
    video.setAttribute("muted", "");
    video.setAttribute("playsinline", "");
    video.preload = "auto";
    // the clip fades out by itself; hold black until the game's lights come up
    video.addEventListener("ended", function () { box.classList.remove("lit"); if (on) moveOn(); });
    box.appendChild(video);
    document.body.appendChild(box);
    get("clip.mp4").then(function (r) { if (!r.ok) throw new Error(r.status); return r.blob(); })
      .then(function (b) { video.src = URL.createObjectURL(b); video.load(); })
      .catch(function (e) { console.log("film: playing the pixel version (" + e.message + ")"); });
  }

  // The game's clock runs at a different speed on every machine, so it holds
  // the scene for longer than it needs and the page says when it is over: this
  // is the Escape key, which skips to the end of any scene.
  function moveOn() {
    var canvas = document.getElementById("canvas"), esc = { key: "Escape", code: "Escape", keyCode: 27, which: 27, bubbles: true, cancelable: true };
    canvas.dispatchEvent(new KeyboardEvent("keydown", esc));
    setTimeout(function () { canvas.dispatchEvent(new KeyboardEvent("keyup", esc)); }, 90);
  }

  // No clip: the game's pixel picture stays up a little longer instead.
  function pixels() { clearTimeout(wait); wait = setTimeout(moveOn, 4000); }

  function start() {
    if (on) return;
    if (!video || video.readyState < 2) return pixels();
    on = true;
    // fill the window when its shape is close to the film's; otherwise show all of the film
    var shape = innerWidth / innerHeight;
    video.style.objectFit = shape > 1.45 && shape < 2.3 ? "cover" : "contain";
    video.currentTime = 0;
    if (box.showPopover) box.showPopover(); else box.style.display = "block";
    box.offsetWidth;                                     // so that the fade to black runs
    box.classList.add("in");
    wait = setTimeout(function () {
      video.play().then(function () {
        if (!on) return;
        box.classList.add("lit");
        wait = setTimeout(function () { moveOn(); end(); }, 11000);
      }).catch(function () { if (on) { end(); pixels(); } });
    }, 650);
  }

  function end() {
    clearTimeout(wait);
    if (!on) return;
    on = false;
    box.classList.remove("in");
    setTimeout(function () {
      if (on) return;
      video.pause();
      box.classList.remove("lit");
      if (box.hidePopover) box.hidePopover(); else box.style.display = "none";
    }, 650);
  }

  return {
    ready: ready,
    hear: function (line) {
      if (line.indexOf("FILM start") >= 0) start();
      else if (line.indexOf("FILM end") >= 0) end();
    }
  };
})();
