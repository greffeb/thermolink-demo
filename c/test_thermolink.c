#include <stdio.h>
#include <string.h>
#include "thermolink.h"
#include "golden.h"

static int failures = 0;
#define CHECK(cond, ...) do { if (!(cond)) { failures++; \
    printf("FAIL %s:%d: ", __FILE__, __LINE__); printf(__VA_ARGS__); printf("\n"); } } while (0)

static void test_crc_check_value(void)
{
    const uint8_t s[] = "123456789";
    uint16_t crc = tl_crc16(s, 9);
    CHECK(crc == 0x29B1u, "CRC(\"123456789\") = 0x%04X, attendu 0x29B1", crc);
}

static void test_golden(void)
{
    for (size_t i = 0; i < GOLDEN_COUNT; i++) {
        uint8_t out[TL_FRAME_LEN];
        tl_encode(&golden[i].msg, out);
        CHECK(memcmp(out, golden[i].frame, TL_FRAME_LEN) == 0,
              "golden %u (%s) : trame incorrecte", (unsigned)i, golden[i].name);
    }
}

static void test_reject_bad_crc(void)
{
    uint8_t f[TL_FRAME_LEN];
    tl_msg_t m = {1, 7, 2150, 0}, d;
    tl_encode(&m, f);
    f[7] ^= 0x01u;
    CHECK(tl_decode(f, TL_FRAME_LEN, &d) == TL_ERR_CRC, "CRC corrompu non signale");
}

static void test_roundtrip(void)
{
    uint8_t f[TL_FRAME_LEN];
    tl_msg_t m = {1, 42, -1234, 0x03}, d;
    tl_encode(&m, f);
    CHECK(tl_decode(f, TL_FRAME_LEN, &d) == TL_OK, "decodage KO sur une trame valide");
    CHECK(d.temp_centi == -1234 && d.seq == 42, "aller-retour incorrect");
}

int main(void)
{
    test_crc_check_value();
    test_golden();
    test_reject_bad_crc();
    test_roundtrip();
    printf(failures ? "C : %d test(s) KO\n" : "C : OK\n", failures);
    return failures ? 1 : 0;
}
