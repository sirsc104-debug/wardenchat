#!/usr/bin/env python3
"""Build the Google Sites file: a launcher whose Play button opens the full game in a new tab.

    python3 build-sites.py      (reads dist/kingdom-clash-standalone.html, writes dist/kingdom-clash-google-sites.html)

Google Sites shows an embed in a small frame that blocks fullscreen, so the embed is a title screen
(the Training Grounds art, the name and one button) holding the whole game page as a string. Play
opens an about:blank tab and writes the game into it; if the browser blocks the tab, the launcher
offers to play inside the frame instead. Build dist/kingdom-clash-standalone.html first
(python3 build-artifact.py dist/kingdom-clash-standalone.html --standalone).

To put it on a Google Site: open the output in a text editor, copy everything, then in Google Sites
choose Insert > Embed > Embed code, paste it, and click Next > Insert. Drag the embed to the page's full
width and about 700 px tall.
"""
import base64
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent


def main():
    game = (HERE / 'dist' / 'kingdom-clash-standalone.html').read_text(encoding='utf-8')
    # a JS string inside a <script>: nothing in it may end or confuse the script block
    src = json.dumps(game, ensure_ascii=False)
    src = re.sub(r'<(?=[/!sS])', r'\\u003c', src).replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
    art = 'data:image/webp;base64,' + base64.b64encode((HERE / 'img' / 'training-grounds.webp').read_bytes()).decode()
    page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Kingdom Clash</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lilita+One&family=Nunito:wght@700;800;900&display=swap">
<style>
  :root {{ --gold: #ffcf3f; --outline: #1c1530; }}
  html, body {{ margin: 0; height: 100%; }}
  body {{ background: radial-gradient(ellipse at 50% 30%, #4b3a8c 0%, #2a1f55 45%, #150f2e 100%); color: #fff;
    font-family: Nunito, 'Segoe UI', system-ui, sans-serif; display: flex; align-items: center; justify-content: center; overflow: hidden; }}
  .launch {{ display: flex; flex-direction: column; align-items: center; gap: 10px; padding: 16px; box-sizing: border-box; width: 100%; max-width: 760px; height: 100%; justify-content: center; text-align: center; }}
  .art {{ width: min(560px, 92vw); max-height: 52vh; object-fit: contain; filter: drop-shadow(0 12px 24px rgba(0, 0, 0, 0.5)); }}
  h1 {{ margin: -4px 0 0; font-family: 'Lilita One', 'Arial Black', Impact, sans-serif; font-weight: 400; font-size: clamp(34px, 7vw, 58px); line-height: 1; color: var(--gold);
    text-shadow: 0 4px 0 var(--outline), 3px 0 0 var(--outline), -3px 0 0 var(--outline), 0 -3px 0 var(--outline), 0 8px 18px rgba(0, 0, 0, 0.5); letter-spacing: 0.01em; }}
  .sub {{ margin: 0; font-size: clamp(13px, 2.4vw, 16px); font-weight: 800; color: #d9cfee; }}
  .play {{ margin-top: 6px; min-width: min(320px, 86vw); padding: 12px 28px 15px; border-radius: 18px; border: 4px solid var(--outline); cursor: pointer;
    background: linear-gradient(#ffe98f, #f6b81f 55%, #cf8106); color: #fff; font-family: 'Lilita One', 'Arial Black', Impact, sans-serif; font-size: clamp(26px, 5vw, 36px);
    text-shadow: 0 3px 0 var(--outline), 2px 0 0 var(--outline), -2px 0 0 var(--outline); box-shadow: inset 0 3px 0 rgba(255, 255, 255, 0.6), 0 7px 0 #8a5a05, 0 12px 24px rgba(0, 0, 0, 0.45);
    transition: transform 0.1s; }}
  .play:hover {{ transform: translateY(-2px); }}
  .play:active {{ transform: translateY(5px); box-shadow: inset 0 3px 0 rgba(255, 255, 255, 0.6), 0 2px 0 #8a5a05; }}
  .play:focus-visible {{ outline: 4px solid #fff; outline-offset: 3px; }}
  .note {{ margin: 4px 0 0; max-width: 520px; font-size: 13px; font-weight: 700; color: #b9add8; line-height: 1.4; }}
  .note a {{ color: var(--gold); text-decoration: underline; cursor: pointer; }}
  @media (max-height: 520px) {{ .art {{ max-height: 38vh; }} .launch {{ gap: 6px; }} }}
</style>
</head>
<body>
<main class="launch">
  <img class="art" src="{art}" alt="The Training Grounds arena" draggable="false">
  <h1>Kingdom Clash</h1>
  <p class="sub">A real-time card battler: ten arenas, 70 cards, evolutions and the Diamond Pass.</p>
  <button class="play" id="play" type="button">Play</button>
  <p class="note" id="note">The game opens in its own tab, full screen. Your progress saves in this browser.</p>
</main>
<script>
(function () {{
  var GAME = {src};
  var note = document.getElementById('note'), play = document.getElementById('play');
  function say(html) {{ note.innerHTML = html; }}
  // play inside this frame: the launcher is replaced by the game
  function playHere() {{ document.open(); document.write(GAME); document.close(); }}
  function offerHere(why) {{
    say(why + ' <a id="here">Play here instead</a>.');
    document.getElementById('here').addEventListener('click', playHere);
  }}
  play.addEventListener('click', function () {{
    var w = null;
    try {{ w = window.open('about:blank', '_blank'); }} catch (e) {{ w = null; }}
    if (!w) {{ offerHere('Your browser blocked the new tab. Allow pop-ups for this page and press Play again, or'); return; }}
    try {{
      w.document.open(); w.document.write(GAME); w.document.close();
      try {{ w.focus(); }} catch (e) {{ /* fine */ }}
      play.textContent = 'Play again';
      say('Kingdom Clash is open in a new tab. Closing or reloading that tab ends the game; press Play to open it again.');
    }} catch (e) {{
      try {{ w.close(); }} catch (e2) {{ /* fine */ }}
      offerHere('This page couldn\\u2019t open the game in a new tab.');
    }}
  }});
}})();
</script>
</body>
</html>
'''
    out = HERE / 'dist' / 'kingdom-clash-google-sites.html'
    out.write_text(page, encoding='utf-8')
    print(f'{out.relative_to(HERE)}: {len(page.encode()):,} bytes')


if __name__ == '__main__':
    main()
