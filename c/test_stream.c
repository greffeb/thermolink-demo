#include <stdio.h>
#include <string.h>
#include "stream.h"

/* Un cas : les octets recus, decoupes en morceaux, et le resultat attendu. */
typedef struct {
    const char *name;
    uint8_t  data[32];
    size_t   len;
    uint8_t  chunks[24];   /* taille de chaque morceau */
    size_t   nchunks;
    tl_msg_t frames[4];
    size_t   nframes;
    uint32_t crc_errors;
    uint32_t skipped;
    size_t   pending;
} stream_case_t;

#include "stream_golden.h"

/* Cas supplementaire, s'il existe. */
#if defined(__has_include)
#  if __has_include("stream_terrain.h")
#    include "stream_terrain.h"
#    define HAVE_TERRAIN
#  endif
#endif

static int same_msg(const tl_msg_t *a, const tl_msg_t *b)
{
    return a->ver == b->ver && a->seq == b->seq &&
           a->temp_centi == b->temp_centi && a->status == b->status;
}

/* Renvoie 1 si le cas passe, 0 sinon, en expliquant pourquoi. */
static int run_case(const stream_case_t *c)
{
    tl_stream_t s;
    tl_msg_t got[64];
    size_t ngot = 0, received = 0, pos = 0;
    int ok = 1;

    memset(&s, 0, sizeof s);
    tl_stream_init(&s);
    for (size_t i = 0; i < c->nchunks; i++) {
        size_t n = c->chunks[i];
        ngot += tl_stream_feed(&s, c->data + pos, n, got + ngot, 64 - ngot);
        pos += n;
        received += n;
        if (ok && 8 * ngot + s.skipped + s.len != received) {
            printf("FAIL %s : bilan faux apres le morceau %u\n", c->name, (unsigned)i);
            ok = 0;
        }
    }
    if (ngot != c->nframes) {
        printf("FAIL %s : %u trame(s), attendu %u\n", c->name, (unsigned)ngot, (unsigned)c->nframes);
        ok = 0;
    } else {
        for (size_t i = 0; i < ngot; i++) {
            if (!same_msg(&got[i], &c->frames[i])) {
                printf("FAIL %s : trame %u incorrecte\n", c->name, (unsigned)i);
                ok = 0;
            }
        }
    }
    if (s.crc_errors != c->crc_errors || s.skipped != c->skipped || s.len != c->pending) {
        printf("FAIL %s : crc_errors=%u skipped=%u pending=%u, attendu %u %u %u\n", c->name,
               (unsigned)s.crc_errors, (unsigned)s.skipped, (unsigned)s.len,
               (unsigned)c->crc_errors, (unsigned)c->skipped, (unsigned)c->pending);
        ok = 0;
    }
    return ok;
}

int main(void)
{
    unsigned total = 0, ko = 0;
    for (size_t i = 0; i < STREAM_GOLDEN_COUNT; i++, total++)
        ko += !run_case(&stream_golden[i]);
#ifdef HAVE_TERRAIN
    for (size_t i = 0; i < sizeof stream_terrain / sizeof stream_terrain[0]; i++, total++)
        ko += !run_case(&stream_terrain[i]);
#endif
    if (ko)
        printf("C flux : %u/%u cas KO\n", ko, total);
    else
        printf("C flux : OK (%u cas)\n", total);
    return ko ? 1 : 0;
}
