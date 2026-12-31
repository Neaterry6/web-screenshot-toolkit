import argparse
from .core import PRESETS, capture, viewport
def main(argv=None):
    ap=argparse.ArgumentParser(prog="web-screenshot",description="Screenshot/record websites at mobile/tablet/PC angles.")
    ap.add_argument("url",nargs="?"); ap.add_argument("-o","--output",default="screenshot.png")
    ap.add_argument("--preset",default="desktop",choices=sorted(PRESETS))
    ap.add_argument("--orientation",choices=["landscape","portrait"]); ap.add_argument("--fullpage",action="store_true")
    ap.add_argument("--dark",action="store_true"); ap.add_argument("--scale",type=float,default=1)
    ap.add_argument("--wait",type=int,default=0,help="extra ms to wait"); ap.add_argument("--video",metavar="DIR",help="record WebM video into DIR")
    ap.add_argument("--list-presets",action="store_true")
    a=ap.parse_args(argv)
    if a.list_presets:
        for k,(w,h) in PRESETS.items(): print(f"{k:14} {w}x{h}")
        return 0
    if not a.url: ap.error("give a URL (or --list-presets)")
    print("viewport",viewport(a.preset,a.orientation))
    print(capture(a.url,a.output,a.preset,a.orientation,a.fullpage,a.dark,a.scale,a.wait,a.video)); return 0
if __name__=="__main__": raise SystemExit(main())
