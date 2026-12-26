import sys, types, subprocess, numpy as np
m = types.ModuleType("torchaudio.backend"); c = types.ModuleType("torchaudio.backend.common")
class AudioMetaData: pass
c.AudioMetaData = AudioMetaData; m.common = c
sys.modules["torchaudio.backend"] = m; sys.modules["torchaudio.backend.common"] = c
import torch
from df.enhance import enhance, init_df
src, dst, atten = sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 100
import os; model, state, _ = init_df(os.path.expanduser("~/.cache/DeepFilterNet/DeepFilterNet3"))
sr = state.sr()
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vn", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout
a = torch.from_numpy(np.frombuffer(raw, np.float32).copy())[None]
out = enhance(model, state, a, atten_lim_db=atten)
o = out.squeeze().numpy().astype(np.float32)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", dst], input=o.tobytes(), check=True)
print("ok", sr, len(o) / sr)
