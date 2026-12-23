"""Hard gate before publishing. Exit code 1 means: do not post."""
import subprocess,json,re,sys,os
def main(st,W,ROOT):
    f=f'{ROOT}/videos/{st.SLUG}.mp4'; j=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',f])); v=[s for s in j['streams'] if s['codec_type']=='video'][0]
    e=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-vf','blackdetect=d=0.4:pix_th=0.05,freezedetect=n=0.0005:d=1.5','-af','loudnorm=print_format=summary','-f','null','-'],capture_output=True,text=True).stderr
    lu=float(re.search(r'Input Integrated:\s*(-?[\d.]+)',e)[1]); d=float(j['format']['duration']); mb=os.path.getsize(f)/1e6
    C={'1080x1920':(v['width'],v['height'])==(1080,1920),'has audio':any(s['codec_type']=='audio' for s in j['streams']),'length matches':abs(d-st.END)<.3,f'at least {getattr(st,"MIN_LEN",62)} s, at most 90 s':getattr(st,'MIN_LEN',62)<=d<=90,'loudness -16..-12':-16<=lu<=-12,'no black gaps':'black_start' not in e,'no frozen picture':'freeze_start' not in e,'under 95 MB':mb<95}
    for k,ok in C.items(): print('PASS' if ok else 'FAIL',k)
    print(f'{d:.1f}s {lu} LUFS {mb:.0f} MB'); sys.exit(0 if all(C.values()) else 1)
