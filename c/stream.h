#ifndef STREAM_H
#define STREAM_H

/* Decodeur de flux ThermoLink : voir spec/stream.md. */

#include "thermolink.h"

typedef struct {
    uint8_t  buf[TL_FRAME_LEN]; /* octets en attente */
    size_t   len;               /* pending */
    uint32_t crc_errors;
    uint32_t skipped;
} tl_stream_t;

void   tl_stream_init(tl_stream_t *s);
size_t tl_stream_feed(tl_stream_t *s, const uint8_t *data, size_t n,
                      tl_msg_t *out, size_t max);

#endif
