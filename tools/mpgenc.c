// MPEG-1 pictures of given types and quantisers (the ffmpeg program can't choose them picture by picture); used by sfd.py
#include <libavcodec/avcodec.h>
#include <libavutil/imgutils.h>
#include <libavutil/opt.h>
#include <libswscale/swscale.h>
#include <string.h>

int yuv(int w, int h, int n, const uint8_t *rgb, uint8_t *out) {
    struct SwsContext *s = sws_getContext(w, h, AV_PIX_FMT_RGB24, w, h, AV_PIX_FMT_YUV420P, SWS_BICUBIC, 0, 0, 0);
    if (!s) return -1;
    for (int i = 0; i < n; i++) {
        const uint8_t *src[4] = {rgb + (size_t)i * w * h * 3}; int ss[4] = {w * 3}, ds[4]; uint8_t *dst[4];
        av_image_fill_arrays(dst, ds, out + (size_t)i * w * h * 3 / 2, AV_PIX_FMT_YUV420P, w, h, 1); sws_scale(s, src, ss, 0, h, dst, ds);
    }
    sws_freeContext(s); return 0;
}

// types: 1 I, 2 P, 3 B, and q: in display order; matrices in rows or NULL; size[]: coded order. Returns the bytes written or < 0
int enc(int w, int h, int n, const uint8_t *yuv, const uint8_t *types, const int *q, const uint16_t *intra, const uint16_t *inter, uint8_t *out, int cap, int *size) {
    int b = 0; for (int i = 0, m = 0; i < n; i++) { m = types[i] == 3 ? m + 1 : 0; if (m > b) b = m; }      // up to 19 in a row in Sakura 4; more than 16: sfd.py
    static const int T[4] = {0, AV_PICTURE_TYPE_I, AV_PICTURE_TYPE_P, AV_PICTURE_TYPE_B};
    AVCodecContext *c = avcodec_alloc_context3(avcodec_find_encoder(AV_CODEC_ID_MPEG1VIDEO)); AVFrame *f = av_frame_alloc(); AVPacket *p = av_packet_alloc(); int r, used = 0, k = 0;
    av_log_set_level(AV_LOG_ERROR);
    c->width = w; c->height = h; c->pix_fmt = AV_PIX_FMT_YUV420P; c->time_base = (AVRational){1, 25}; c->framerate = (AVRational){25, 1};
    c->gop_size = 600; c->max_b_frames = b; c->flags |= AV_CODEC_FLAG_QSCALE; c->global_quality = FF_QP2LAMBDA * 2; c->thread_count = 1;
    if (intra) memcpy(c->intra_matrix = av_malloc(128), intra, 128);
    if (inter) memcpy(c->inter_matrix = av_malloc(128), inter, 128);
    av_opt_set_int(c, "sc_threshold", 1000000000, AV_OPT_SEARCH_CHILDREN);
    if ((r = avcodec_open2(c, c->codec, 0)) < 0) goto end;
    for (int i = 0; i <= n; i++) {
        if (i < n) {
            f->width = w; f->height = h; f->format = c->pix_fmt; f->pts = i; f->pict_type = T[types[i]]; f->quality = FF_QP2LAMBDA * q[i];
            av_image_fill_arrays(f->data, f->linesize, yuv + (size_t)i * w * h * 3 / 2, c->pix_fmt, w, h, 1);
        }
        if ((r = avcodec_send_frame(c, i < n ? f : 0)) < 0) goto end;
        while ((r = avcodec_receive_packet(c, p)) >= 0) {
            if (used + p->size > cap || k == n) { r = -1; goto end; }
            memcpy(out + used, p->data, p->size); used += p->size; size[k++] = p->size; av_packet_unref(p);
        }
        if (r != AVERROR(EAGAIN) && r != AVERROR_EOF) goto end;
    }
    r = k == n ? used : -1;
end:
    av_packet_free(&p); av_frame_free(&f); avcodec_free_context(&c); return r;
}
