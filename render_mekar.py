import os, sys, multiprocessing as mp
os.environ["SDL_VIDEODRIVER"] = "dummy"
import pygame, peonis as p

N = 48
FLOWERS, LAYERS, CURL = p.FLOWERS, p.PETAL_LAYERS, p.CURL_LIGHT

def frame(i):
    out = f"frames/{i:03d}.png"
    if os.path.exists(out):
        return
    t = i / (N - 1)
    e = t * t * (3 - 2 * t)
    p.FLOWERS = tuple((c, s * (0.5 + 0.5 * e), *r) for c, s, *r in FLOWERS)
    p.PETAL_LAYERS = tuple((l, n, lo * (0.1 + 0.9 * e) - 8 * (1 - e), hi * (0.12 + 0.88 * e) - 12 * (1 - e)) for l, n, lo, hi in LAYERS)
    p.CURL_LIGHT = CURL * e
    pygame.init()
    pygame.display.set_mode((1, 1))
    image = p.Painter(p.WIDTH, p.HEIGHT).draw()
    pygame.image.save(pygame.transform.smoothscale(image, (720, 1280)), out)

if __name__ == "__main__":
    os.makedirs("frames", exist_ok=True)
    with mp.Pool(os.cpu_count()) as pool:
        pool.map(frame, range(N), chunksize=1)
    os.system('ffmpeg -y -v error -framerate 10 -i frames/%03d.png -vf "framerate=fps=30,tpad=stop_mode=clone:stop_duration=1" -c:v libx264 -crf 24 -pix_fmt yuv420p -movflags +faststart bunga.mp4')
