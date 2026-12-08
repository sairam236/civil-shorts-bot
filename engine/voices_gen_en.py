import json, os, sys
M = '/home/claude/tts/model_en/en'
from TTS.utils.synthesizer import Synthesizer
syn = Synthesizer(tts_checkpoint=f'{M}/fastpitch/best_model.pth', tts_config_path='/home/claude/vo/fp_config_en.json',
                  vocoder_checkpoint=f'{M}/hifigan/best_model.pth', vocoder_config=f'{M}/hifigan/config.json', use_cuda=False)
for job in sys.argv[1:]:
    jf, outdir = job.split(':')
    L = json.load(open(jf)); os.makedirs(outdir, exist_ok=True)
    for name, txt in L:
        syn.save_wav(syn.tts(txt, speaker_name='female' if name.startswith('jr') else 'male'), f'{outdir}/{name}_raw.wav')
    print('done', outdir, flush=True)
