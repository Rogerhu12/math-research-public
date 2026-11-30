#!/usr/bin/env python3
"""Exercise the delivered offline WebGL viewer in Chromium and retain a small screenshot."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import shutil

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright


def require(condition, message):
    if not condition:
        raise ValueError(message)


def canvas_pixels(canvas):
    return np.array(Image.open(io.BytesIO(canvas.screenshot())).convert("RGB"))


def changed_pixels(a, b):
    delta = np.abs(a.astype(np.int16) - b.astype(np.int16))
    return int((delta.max(axis=2) > 6).sum())


def palette_counts(rgb, canvas_box, label_box):
    # Ignore the overlaid legend. The grid is off, so dark fragments can only
    # belong to the held material arm (plus a small antialiased edge).
    valid = np.ones(rgb.shape[:2], dtype=bool)
    x, y = (int(label_box[a] - canvas_box[a]) for a in ("x", "y"))
    h, w = int(label_box["height"]), int(label_box["width"])
    valid[max(0,y-3):y+h+4, max(0,x-3):x+w+4] = False
    neutral = valid & (np.ptp(rgb, axis=2) <= 3)
    v = rgb[:,:,0]
    return dict(held_dark_pixels=int((neutral & (v>=18) & (v<=70)).sum()),
                free_light_pixels=int((neutral & (v>=83) & (v<=208)).sum()),
                nonlegend_pixels=int(valid.sum()))


def save_screenshot(png, output):
    image = Image.open(io.BytesIO(png)).convert("RGB")
    for width, colors in ((900,192), (820,128), (720,96), (600,64)):
        thumb = image.copy()
        thumb.thumbnail((width, 900))
        buf = io.BytesIO()
        thumb.quantize(colors=colors).save(buf, format="PNG", optimize=True)
        data = buf.getvalue()
        if len(data) < 95_000:
            output.write_bytes(data)
            return dict(file=output.name,bytes=len(data),size=thumb.size,
                        sha256=hashlib.sha256(data).hexdigest())
    raise ValueError("Could not fit a legible browser screenshot into 95 kB")


def verify(html, output, chromium=None):
    failures, requests = [], []
    output.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw:
        # Prefer Playwright's matching downloadable browser, then the locally installed one.
        bundled = Path(pw.chromium.executable_path)
        executable = chromium or (bundled if bundled.is_file() else shutil.which("google-chrome") or shutil.which("chromium"))
        options = dict(headless=True,args=["--use-angle=swiftshader","--enable-unsafe-swiftshader",
                                          "--ignore-gpu-blocklist","--disable-dev-shm-usage"])
        if executable:
            options["executable_path"] = str(executable)
        browser = pw.chromium.launch(**options)
        page = browser.new_page(viewport={"width":900,"height":760},device_scale_factor=1,
                                offline=True,locale="en-US")
        page.set_default_timeout(20_000)
        page.on("pageerror",lambda error: failures.append(str(error)))
        page.on("console",lambda msg: failures.append(msg.text) if msg.type=="error" else None)
        page.on("request",lambda req: requests.append(req.url) if req.url.startswith(("http:", "https:")) else None)
        page.goto(html.resolve().as_uri(),wait_until="load")
        page.wait_for_function("() => !!document.querySelector('#phase').oninput || !!document.querySelector('#error').textContent")
        require(not page.locator("#error").inner_text(),"Viewer initialization: "+page.locator("#error").inner_text())
        canvas = page.locator("#canvas")
        slider = page.locator("#phase")
        play = page.locator("#play")
        status = page.locator("#status")
        grid = page.locator("#grid")
        n = int(slider.get_attribute("max"))+1
        require(n>=3 and n%2==1,"The sampled timeline must contain endpoints and a midpoint")
        gl = canvas.evaluate("""c => {const gl=c.getContext('webgl2');return {
            version:gl.getParameter(gl.VERSION), shaderversion:gl.getParameter(gl.SHADING_LANGUAGE_VERSION),
            renderer:gl.getParameter(gl.RENDERER), lost:gl.isContextLost()};}""")
        require(not gl["lost"],"WebGL context lost")
        play.click()
        require(play.inner_text().startswith("Play"),"Pause button did not switch to stopped state")
        paused = slider.input_value()
        page.wait_for_timeout(450)
        require(slider.input_value()==paused,"Paused timeline advanced")
        play.click()
        page.wait_for_function("k => document.querySelector('#phase').value !== k",arg=paused)
        play.click()
        require(play.inner_text().startswith("Play"),"Could not stop live playback")
        grid.click()
        require("off" in grid.inner_text().lower(),"Grid did not switch off")
        slider.press("End")
        endpoint = canvas_pixels(canvas)
        slider.press("Home")
        initial = canvas_pixels(canvas)
        require(changed_pixels(initial,endpoint)>200,"The two endpoint surfaces have the same rendered silhouette and shading")
        observed = []
        for i in range(n):
            if i:
                slider.press("ArrowRight")
            require(int(slider.input_value()) == i,"Timeline keyboard step disagrees with its label")
            observed.append(float(status.inner_text().split("=")[1]))
        require(observed[0]==0 and observed[-1]==1 and np.all(np.diff(observed)>0),"Incorrect real phase readout")
        middle = n//2
        slider.press("Home")
        for _ in range(middle):
            slider.press("ArrowRight")
        require(status.inner_text().endswith("0.5000"),"Missing true midpoint")
        page.locator("#reset").click()
        center = canvas_pixels(canvas)
        bounds = canvas.bounding_box()
        colors = palette_counts(center,bounds,page.locator(".label").bounding_box())
        require(colors["held_dark_pixels"]>120 and colors["free_light_pixels"]>1500,
                f"The grid-off canvas does not show both held and free surfaces: {colors}")
        x, y = bounds["x"]+.53*bounds["width"],bounds["y"]+.53*bounds["height"]
        page.mouse.move(x,y)
        page.mouse.down()
        page.mouse.move(x+105,y+30,steps=6)
        page.mouse.up()
        rotated = canvas_pixels(canvas)
        drag_delta = changed_pixels(center,rotated)
        require(drag_delta>250,"Dragging did not rotate the rendered surface")
        page.mouse.wheel(0,-180)
        page.wait_for_timeout(200)
        zoom_delta = changed_pixels(rotated,canvas_pixels(canvas))
        require(zoom_delta>250,"Scroll zoom did not redraw the mesh")
        page.locator("#reset").click()
        reset_delta = changed_pixels(center,canvas_pixels(canvas))
        require(reset_delta <= 0.0001*center.shape[0]*center.shape[1],"Reset did not restore the common camera")
        grid.click()
        require("on" in grid.inner_text().lower(),"Grid did not switch on")
        grid_changed = changed_pixels(center,canvas_pixels(canvas))
        require(grid_changed>80,"Grid toggle produced no visible material lines")
        require(not failures and not requests, f"Viewer failures or external requests: {failures}, {requests}")
        screenshot = save_screenshot(page.screenshot(full_page=True),output/"viewer-check.png")
        report = dict(viewer=html.name,html_sha256=hashlib.sha256(html.read_bytes()).hexdigest(),
                      browser=browser.version,webgl=gl,offline=True,external_requests=requests,
                      errors=failures,frame_count=n,all_slider_times=observed,
                      play_advances=True,pause_holds=True,grid_off_colors=colors,
                      different_pixels=dict(endpoint=changed_pixels(initial,endpoint),drag=drag_delta,
                                            zoom=zoom_delta,camera_reset=reset_delta,grid=grid_changed),
                      screenshot=screenshot)
        browser.close()
    (output/"viewer-check.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(report,ensure_ascii=False))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--html",required=True,type=Path)
    p.add_argument("--output",type=Path)
    p.add_argument("--chromium",type=Path)
    args = p.parse_args()
    verify(args.html, args.output or args.html.parent,args.chromium)
