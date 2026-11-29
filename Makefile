ifeq ($(origin CC),default)
CC = gcc
endif
CFLAGS ?= -std=c99 -Wall -Wextra -Werror

.PHONY: test test-c test-py vectors clean

test: test-c test-py

vectors:
	python3 vectors/gen_vectors.py

test-c:
	@mkdir -p build
	$(CC) $(CFLAGS) -Ic -o build/test_c c/thermolink.c c/test_thermolink.c
	./build/test_c

test-py:
	cd py && python3 -m pytest -q

clean:
	rm -rf build
