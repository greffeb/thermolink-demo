#include "thermolink.h"

uint16_t tl_crc16(const uint8_t *data, size_t len)
{
    uint16_t crc = 0xFFFFu;
    for (size_t i = 0; i < len; i++) {
        crc ^= (uint16_t)((uint16_t)data[i] << 8);
        for (int b = 0; b < 8; b++) {
            crc = (crc & 0x8000u) ? (uint16_t)((crc << 1) ^ 0x1021u)
                                  : (uint16_t)(crc << 1);
        }
    }
    return crc;
}

static int16_t saturate(int16_t t)
{
    if (t < TL_TEMP_MIN) return TL_TEMP_MIN;
    if (t > TL_TEMP_MAX) return TL_TEMP_MAX;
    return t;
}

void tl_encode(const tl_msg_t *msg, uint8_t out[TL_FRAME_LEN])
{
    uint16_t t = (uint16_t)saturate(msg->temp_centi);
    out[0] = TL_SOF;
    out[1] = msg->ver;
    out[2] = msg->seq;
    out[3] = (uint8_t)(t >> 8);
    out[4] = (uint8_t)(t & 0xFFu);
    out[5] = msg->status;
    uint16_t crc = tl_crc16(out, 6);
    out[6] = (uint8_t)(crc >> 8);
    out[7] = (uint8_t)(crc & 0xFFu);
}

tl_err_t tl_decode(const uint8_t *in, size_t len, tl_msg_t *msg)
{
    if (len != TL_FRAME_LEN) return TL_ERR_LEN;
    if (in[0] != TL_SOF)     return TL_ERR_SOF;
    uint16_t crc = (uint16_t)(((uint16_t)in[6] << 8) | in[7]);
    if (crc != tl_crc16(in, 6)) return TL_ERR_CRC;
    msg->ver        = in[1];
    msg->seq        = in[2];
    msg->temp_centi = (int16_t)(((uint16_t)in[3] << 8) | in[4]);
    msg->status     = in[5];
    return TL_OK;
}
