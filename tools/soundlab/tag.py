import sys,sherpa_onnx,numpy as np,soundfile as sf,csv,glob
D='/tmp/tag/'
def mk(m,kind):
    c=sherpa_onnx.AudioTaggingConfig(model=sherpa_onnx.AudioTaggingModelConfig(**({'zipformer':sherpa_onnx.OfflineZipformerAudioTaggingModelConfig(model=m)} if kind=='z' else {'ced':m}),num_threads=2),labels=glob.glob(m.rsplit('/',1)[0]+'/class_labels_indices.csv')[0],top_k=8)
    return sherpa_onnx.AudioTagging(c)
A=mk(glob.glob(D+'*zipformer*/model.onnx')[0],'z'); B=mk(glob.glob(D+'*ced*/model.onnx')[0],'c')
def tag(y,sr,pad=True):
    import scipy.signal as ss
    y=ss.resample_poly(y,16000,sr) if sr!=16000 else y; y=np.asarray(y,np.float32); y=y/(np.abs(y).max()+1e-9)*0.7
    if pad: y=np.concatenate([np.zeros(4000,np.float32),y,np.zeros(max(4000,16000*2-len(y)),np.float32)])
    o=[]
    for T in (A,B):
        s=T.create_stream(); s.accept_waveform(16000,y); o.append([(e.name,round(e.prob,2)) for e in T.compute(s)][:5])
    return o
