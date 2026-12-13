/* Decodeur de flux ThermoLink : voir spec/stream.md. */
#include <string.h>
#include "stream.h"

void tl_stream_init(tl_stream_t *s)
{
    s->len = 0;
    s->crc_errors = 0;
    s->skipped = 0;
}

static void drop(tl_stream_t *s, size_t k)
{
    memmove(s->buf, s->buf + k, s->len - k);
    s->len -= k;
}

size_t tl_stream_feed(tl_stream_t *s, const uint8_t *data, size_t n,
                      tl_msg_t *out, size_t max)
{
    size_t nout = 0;
    tl_msg_t m;
    for (size_t i = 0; i < n; i++) {
        s->buf[s->len++] = data[i];
        while (s->len > 0) {
            if (s->buf[0] != TL_SOF) {
                drop(s, 1);
                s->skipped++;
            } else if (s->len < TL_FRAME_LEN) {
                break;
            } else if (tl_decode(s->buf, TL_FRAME_LEN, &m) == TL_OK) {
                if (nout < max)
                    out[nout++] = m;
                drop(s, TL_FRAME_LEN);
            } else {
                s->crc_errors++;
                s->skipped++;
                drop(s, 1);
            }
        }
    }
    return nout;
}
