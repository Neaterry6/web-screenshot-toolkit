PRESETS={
 "mobile":(390,844),"mobile-large":(430,932),"tablet":(820,1180),
 "laptop":(1366,768),"desktop":(1920,1080),"ultrawide":(2560,1080),
}
def viewport(preset="desktop",orientation=None):
    if preset not in PRESETS: raise ValueError(f"unknown preset {preset!r}; choose from {sorted(PRESETS)}")
    w,h=PRESETS[preset]
    if orientation=="landscape" and h>w: w,h=h,w
    if orientation=="portrait" and w>h: w,h=h,w
    if orientation not in (None,"landscape","portrait"): raise ValueError("orientation must be landscape or portrait")
    return {"width":w,"height":h}
def capture(url,out,preset="desktop",orientation=None,fullpage=False,dark=False,scale=1,wait_ms=0,video_dir=None,timeout_ms=30000):
    """Screenshot (and optionally record) a page with Playwright Chromium."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as e:
        raise RuntimeError("Playwright not installed. Run: pip install playwright && playwright install chromium") from e
    vp=viewport(preset,orientation)
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        ctx=browser.new_context(viewport=vp,device_scale_factor=scale,
            color_scheme="dark" if dark else "light",
            record_video_dir=video_dir,record_video_size=vp if video_dir else None)
        page=ctx.new_page()
        page.goto(url,wait_until="networkidle",timeout=timeout_ms)
        if wait_ms: page.wait_for_timeout(wait_ms)
        page.screenshot(path=out,full_page=fullpage)
        ctx.close(); browser.close()
    return out
