# syntax=docker/dockerfile:1.7
# CPU-only: faster-whisper (CTranslate2 int8) + sherpa-onnx diarization.
# Diarization models come from k2-fsa GitHub releases: no HF token needed.
FROM python:3.12.12-slim-bookworm

ENV PIP_NO_CACHE_DIR=1 \
    PYTHONUNBUFFERED=1 \
    HF_HOME=/models \
    HOME=/tmp

COPY requirements.txt /app/requirements.txt
RUN pip install -r /app/requirements.txt

ARG SHERPA=https://github.com/k2-fsa/sherpa-onnx/releases/download
ADD --checksum=sha256:24615ee884c897d9d2ba09bb4d30da6bb1b15e685065962db5b02e76e4996488 \
    ${SHERPA}/speaker-segmentation-models/sherpa-onnx-pyannote-segmentation-3-0.tar.bz2 /opt/diar/seg.tar.bz2
ADD --checksum=sha256:e9848563da86f263117134dfd7ad63c92355b37de492b55e325400c9d9c39012 \
    ${SHERPA}/speaker-recongition-models/wespeaker_en_voxceleb_resnet34_LM.onnx /opt/diar/embedding.onnx
RUN python -c "import tarfile; tarfile.open('/opt/diar/seg.tar.bz2').extractall('/opt/diar', filter='data')" \
 && mv /opt/diar/sherpa-onnx-pyannote-segmentation-3-0/model.onnx /opt/diar/segmentation.onnx \
 && rm -rf /opt/diar/seg.tar.bz2 /opt/diar/sherpa-onnx-pyannote-segmentation-3-0 \
 && chmod -R a+rX /opt/diar

# Empty named volume inherits these perms on first mount → any --user can write the cache.
RUN mkdir -p /models && chmod 777 /models

COPY transcribe.py /app/transcribe.py
WORKDIR /work
ENTRYPOINT ["python", "/app/transcribe.py"]
