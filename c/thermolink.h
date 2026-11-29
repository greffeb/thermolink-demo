#ifndef THERMOLINK_H
#define THERMOLINK_H

#include <stddef.h>
#include <stdint.h>

#define TL_FRAME_LEN 8u
#define TL_SOF       0xA5u
#define TL_TEMP_MIN  (-4000)
#define TL_TEMP_MAX  (12500)

typedef struct {
    uint8_t ver;
    uint8_t seq;
    int16_t temp_centi; /* 0,01 degC */
    uint8_t status;
} tl_msg_t;

typedef enum { TL_OK = 0, TL_ERR_LEN, TL_ERR_SOF, TL_ERR_CRC } tl_err_t;

uint16_t tl_crc16(const uint8_t *data, size_t len);
void     tl_encode(const tl_msg_t *msg, uint8_t out[TL_FRAME_LEN]);
tl_err_t tl_decode(const uint8_t *in, size_t len, tl_msg_t *msg);

#endif
