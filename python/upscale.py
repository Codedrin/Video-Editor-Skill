"""AI upscale (Real-ESRGAN general-x4v3, CPU) -> totoong 1080x1920 na linaw.

Para sa 360p na stream: i-crop muna ang 9:16 sa native na laki (hal. 202x360), tapos:
    python3 python/upscale.py in.mp4 out.mp4 [--size 1080x1920] [--blend 0.85]
--blend = gaano karami ang AI na bersyon (ang natitira ay plain lanczos, para hindi "plastic" ang mukha).
"""
import argparse, os, subprocess, sys, time
import numpy as np, cv2, onnxruntime as ort

MODEL = os.path.join(os.path.dirname(__file__), "..", "models", "realesr-general-x4v3.onnx")


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height,r_frame_rate,nb_frames", "-of", "csv=p=0", path],
                         capture_output=True, text=True, check=True).stdout.strip().split(",")
    w, h, fps = int(out[0]), int(out[1]), out[2]
    n = int(out[3]) if len(out) > 3 and out[3].isdigit() else 0
    return w, h, fps, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out")
    ap.add_argument("--size", default="1080x1920")
    ap.add_argument("--blend", type=float, default=0.85)
    ap.add_argument("--crf", default="14")
    a = ap.parse_args()
    W, H = map(int, a.size.split("x"))
    w, h, fps, n = probe(a.src)
    so = ort.SessionOptions(); so.intra_op_num_threads = os.cpu_count()
    sess = ort.InferenceSession(MODEL, so, providers=["CPUExecutionProvider"])
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", fps, "-i", "-", "-i", a.src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264",
                            "-crf", a.crf, "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", a.out],
                           stdin=subprocess.PIPE)
    t0, i = time.time(), 0
    while True:
        buf = dec.stdout.read(w * h * 3)
        if len(buf) < w * h * 3: break
        im = np.frombuffer(buf, np.uint8).reshape(h, w, 3)
        x = (im.astype(np.float32) / 255).transpose(2, 0, 1)[None]
        y = sess.run(None, {"x": x})[0][0].transpose(1, 2, 0)
        ai = cv2.resize(np.clip(y, 0, 1), (W, H), interpolation=cv2.INTER_AREA)
        if a.blend < 1:
            base = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32) / 255
            ai = ai * a.blend + base * (1 - a.blend)
        enc.stdin.write((np.clip(ai, 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
        i += 1
        if i % 60 == 0:
            el = time.time() - t0
            print(f"{i}/{n or '?'} frames  {el:.0f}s  ~{(n - i) * el / i:.0f}s left" if n else f"{i} frames", flush=True)
    enc.stdin.close(); enc.wait(); dec.wait()
    print("done", a.out, f"{time.time() - t0:.0f}s")


if __name__ == "__main__":
    sys.exit(main())
