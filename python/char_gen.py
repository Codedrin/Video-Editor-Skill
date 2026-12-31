"""Gumawa ng sariling anime-boy narrator (orihinal na disenyo) gamit ang open anime SD1.5 model, CPU lang."""
import sys, time, torch
from diffusers import StableDiffusionPipeline, DPMSolverMultistepScheduler
OUT = "/tmp/claude-0/s/821681030344/scratchpad/char"
MODEL = sys.argv[1] if len(sys.argv) > 1 else "stablediffusionapi/anything-v5"
seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "11,22,33,44").split(",")]
torch.set_num_threads(4)
pipe = StableDiffusionPipeline.from_pretrained(MODEL, torch_dtype=torch.float32, safety_checker=None, requires_safety_checker=False)
pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config, use_karras_sigmas=True)
P = ("masterpiece, best quality, 1boy, solo, teenage boy, cool, confident smile, closed mouth, looking at viewer, facing viewer, head straight, "
     "upper body, front view, messy dark navy black hair, teal streak in hair, golden amber eyes, "
     "white and yellow varsity bomber jacket, black hoodie underneath, silver chain necklace, "
     "clean lineart, cel shading, simple white background")
N = ("lowres, bad anatomy, bad hands, extra fingers, missing fingers, text, watermark, signature, logo, blurry, jpeg artifacts, "
     "headband, forehead protector, blonde hair, multiple views, cropped head, 2boys, girl")
for s in seeds:
    t = time.time()
    img = pipe(P, negative_prompt=N, width=512, height=768, num_inference_steps=24, guidance_scale=7.0,
               generator=torch.Generator().manual_seed(s)).images[0]
    img.save(f"{OUT}/cand_{s}.png"); print("seed", s, round(time.time() - t), "s", flush=True)
