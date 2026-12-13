/* Decodeur de flux ThermoLink. A ecrire : voir spec/stream.md. */
#include "stream.h"

void tl_stream_init(tl_stream_t *s)
{
    (void)s;
}

size_t tl_stream_feed(tl_stream_t *s, const uint8_t *data, size_t n,
                      tl_msg_t *out, size_t max)
{
    (void)s; (void)data; (void)n; (void)out; (void)max;
    return 0;
}
