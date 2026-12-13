ifeq ($(origin CC),default)
CC = gcc
endif
CFLAGS ?= -std=c99 -Wall -Wextra -Werror
PYTHON ?= python

.PHONY: test test-c test-stream test-py vectors clean

test: test-c test-stream test-py

vectors:
	$(PYTHON) vectors/gen_vectors.py

test-c:
	@mkdir -p build
	$(CC) $(CFLAGS) -Ic -o build/test_c c/thermolink.c c/test_thermolink.c
	./build/test_c

test-stream:
	$(CC) $(CFLAGS) -Ic -o test_stream c/thermolink.c c/stream.c c/test_stream.c
	./test_stream

test-py:
	$(PYTHON) -m pytest -q

clean:
	rm -rf build test_stream test_stream.exe
